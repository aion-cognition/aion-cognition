"""Train and evaluate one isolated QLoRA evidence-assessment adapter on a Mac."""

import argparse
import hashlib
import json
import time
from importlib.metadata import version
from pathlib import Path
from types import SimpleNamespace

import mlx.core as mx
from huggingface_hub import snapshot_download
from mlx_lm import generate, load
from mlx_lm.lora import CONFIG_DEFAULTS, train_model
from mlx_lm.sample_utils import make_sampler
from mlx_lm.tuner.datasets import load_dataset

from build_data import ASSESSOR_SYSTEM


MODEL = "mlx-community/Qwen3-1.7B-4bit"
REVISION = "3b1b1768f8f8cf8351c712464f906e86c2b8269e"
ROOT = Path(__file__).parent


class NonThinkingTokenizer:
    """Use the same non-thinking chat template during masking and inference."""

    def __init__(self, tokenizer):
        self.tokenizer = tokenizer

    def __getattr__(self, name):
        return getattr(self.tokenizer, name)

    def apply_chat_template(self, messages, **kwargs):
        kwargs["enable_thinking"] = False
        return self.tokenizer.apply_chat_template(messages, **kwargs)


def evaluate(model, tokenizer, cases, output, identity):
    """Score format, selected evidence, and direct/analogy/abstention separately."""
    report = {**identity, "results": []}
    sampler = make_sampler(temp=0)
    for order in ["natural", "reversed"]:
        for case in cases:
            candidates = case["candidates"]
            if order == "reversed":
                candidates = list(reversed(candidates))
            messages = [
                {"role": "system", "content": ASSESSOR_SYSTEM},
                {"role": "user", "content": json.dumps({"query": case["query"], "candidates": candidates}, separators=(",", ":"))},
            ]
            prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
            started = time.perf_counter()
            raw = generate(model, tokenizer, prompt=prompt, max_tokens=96, sampler=sampler, verbose=False)
            elapsed = time.perf_counter() - started
            parsed = None
            error = None
            try:
                parsed = json.loads(raw)
                if set(parsed) != {"selected_ids", "decision"}:
                    raise ValueError("Unexpected response fields")
                selected = parsed["selected_ids"]
                if not isinstance(selected, list) or not all(isinstance(value, str) for value in selected):
                    raise ValueError("Invalid selected_ids")
                if len(set(selected)) != len(selected) or not set(selected) <= {row["id"] for row in candidates}:
                    raise ValueError("Duplicate or unknown evidence ID")
                if parsed["decision"] not in ["direct", "analogy", "insufficient"]:
                    raise ValueError("Unknown decision")
            except (ValueError, TypeError, KeyError) as failure:
                error = str(failure)
            accepted = case.get("accepted_id_sets", [case["expected"]["selected_ids"]])
            evidence_pass = error is None and any(set(parsed["selected_ids"]) == set(option) for option in accepted)
            decision_pass = error is None and parsed["decision"] == case["expected"]["decision"]
            report["results"].append({"id": case["id"], "kind": case["kind"], "order": order,
                                      "raw": raw, "parsed": parsed, "error": error,
                                      "evidence_pass": evidence_pass, "decision_pass": decision_pass,
                                      "strict_pass": evidence_pass and decision_pass, "seconds": elapsed})
            output.write_text(json.dumps(report, indent=2) + "\n")
            print(order, case["id"], evidence_pass and decision_pass, round(elapsed, 2), flush=True)
    report["peak_mlx_bytes"] = mx.get_peak_memory()
    report["summary"] = {
        order: {"cases": len(cases), "strict_passes": sum(row["strict_pass"] for row in report["results"] if row["order"] == order),
                "evidence_passes": sum(row["evidence_pass"] for row in report["results"] if row["order"] == order)}
        for order in ["natural", "reversed"]
    }
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report["summary"]), flush=True)


def main():
    """Use a pinned base, independent adapter files, and an explicit evaluation split."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=["baseline", "train", "adapted"])
    parser.add_argument("--split", choices=["valid", "test", "transfer"], default="test")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    mx.set_memory_limit(8 * 1024 ** 3)
    mx.random.seed(17)
    path = snapshot_download(MODEL, revision=REVISION, allow_patterns=["*.json", "*.safetensors", "merges.txt"])
    adapter_path = ROOT / "adapter"
    model, tokenizer = load(path, adapter_path=str(adapter_path) if args.phase == "adapted" else None)
    tokenizer = NonThinkingTokenizer(tokenizer)
    identity = {"base_model": MODEL, "base_revision": REVISION, "phase": args.phase, "split": args.split,
                "versions": {name: version(name) for name in ["mlx-lm", "mlx", "transformers"]},
                "data_manifest_sha256": hashlib.sha256((ROOT / "data-manifest.json").read_bytes()).hexdigest(),
                "decoding": {"max_tokens": 96, "temperature": 0, "enable_thinking": False, "grammar": None}}
    if args.phase == "train":
        identity["split"] = "train"
        identity["validation_split"] = "valid"
        identity["checkpoint_selection"] = "Final step 80, fixed before evaluation; test data did not select the checkpoint."
        config = {**CONFIG_DEFAULTS, "model": path, "data": str(ROOT), "train": True, "seed": 17,
                  "num_layers": 8, "batch_size": 2, "iters": 80, "val_batches": 6,
                  "learning_rate": 1e-4, "steps_per_report": 10, "steps_per_eval": 40,
                  "save_every": 40, "max_seq_length": 1536, "mask_prompt": True,
                  "grad_checkpoint": True, "adapter_path": str(adapter_path),
                  "lora_parameters": {"rank": 8, "dropout": 0.0, "scale": 16.0}}
        config_args = SimpleNamespace(**config)
        train, valid, _ = load_dataset(config_args, tokenizer)
        lengths = [len(train.process(row)[0]) for row in train._data]
        if max(lengths) > config["max_seq_length"]:
            raise ValueError("Training example would be truncated")
        print("Training token range", min(lengths), max(lengths), flush=True)
        started = time.perf_counter()
        train_model(config_args, model, train, valid)
        identity.update({"config": config, "seconds": time.perf_counter() - started,
                         "peak_mlx_bytes": mx.get_peak_memory(), "training_token_range": [min(lengths), max(lengths)]})
        (ROOT / "training-manifest.json").write_text(json.dumps(identity, indent=2) + "\n")
    else:
        if args.output is None:
            parser.error("Evaluation requires --output")
        cases = json.loads((ROOT / (args.split + "-cases.json")).read_text())
        evaluate(model, tokenizer, cases, args.output, identity)


if __name__ == "__main__":
    main()
