"""Compare vector representations on public synthetic fixtures using local Ollama.

This is a design probe, not an Aion benchmark. It never connects to Aion's stores.
"""

import argparse
import hashlib
import json
import math
import platform
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


def request(base, route, payload=None):
    """Use a bounded request and propagate model or transport failures."""
    data = None
    headers = {}
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(base + route, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as response:
        result = json.load(response)
    if "error" in result:
        raise RuntimeError(result["error"])
    return result


def normalize(vector):
    """Normalize again after truncation or quantization for cosine scoring."""
    norm = math.sqrt(sum(value * value for value in vector))
    if not norm or not math.isfinite(norm):
        raise ValueError("Invalid vector norm")
    return [value / norm for value in vector]


def dot(left, right):
    """Reject dimension mismatches instead of silently truncating the product."""
    if len(left) != len(right):
        raise ValueError("Mixed vector dimensions")
    return sum(a * b for a, b in zip(left, right))


def quantize(vector):
    """Simulate per-vector symmetric int8, excluding scale bytes from payload."""
    scale = max(abs(value) for value in vector) / 127
    if scale == 0:
        raise ValueError("Cannot quantize a zero vector")
    return normalize([round(value / scale) * scale for value in vector])


def ranked(query, documents):
    """Score every document with stable fixture-order tie breaking."""
    scores = [(index, dot(query, vector)) for index, vector in enumerate(documents)]
    return sorted(scores, key=lambda item: (-item[1], item[0]))


def fused(rankings):
    """Equal RRF weights isolate representation effects from learned routing."""
    scores = {}
    for ranking in rankings:
        for rank, (index, _) in enumerate(ranking, start=1):
            scores[index] = scores.get(index, 0) + 1 / (60 + rank)
    return sorted(scores.items(), key=lambda item: (-item[1], item[0]))


def evaluate(fixture, vectors):
    """Compare representations without fitting relevance thresholds to the fixture."""
    memories = fixture["memories"]
    texts = [row["content"] for row in memories]
    uses = [row["usage"] for row in memories]
    combined = [text + "\nUseful when: " + use for text, use in zip(texts, uses)]
    documents = [vectors[text] for text in texts]
    use_vectors = [vectors[text] for text in uses]
    concat_vectors = [vectors[text] for text in combined]
    short = [normalize(vector[:256]) for vector in documents]
    int8 = [quantize(vector) for vector in short]
    signs = [[1 if value >= 0 else -1 for value in vector] for vector in short]
    rows = {}
    for prefix_name, prefix in [("raw", ""), ("query_prefix", "query: ")]:
        for query in fixture["queries"]:
            q = vectors[prefix + query["text"]]
            q_short = normalize(q[:256])
            full = ranked(q, documents)
            sign_query = [1 if value >= 0 else -1 for value in q_short]
            binary = ranked(sign_query, signs)
            shortlist = {index for index, _ in binary[:8]}
            methods = {
                "content_1024": full,
                "content_256": ranked(q_short, short),
                "content_256_int8": ranked(q_short, int8),
                "sign256_top8_rescore1024": [item for item in full if item[0] in shortlist],
                "content_usage_rrf": fused([full, ranked(q, use_vectors)]),
                "content_usage_concatenated": ranked(q, concat_vectors),
            }
            for method, ranking in methods.items():
                name = prefix_name + "/" + method
                ids = [memories[index]["id"] for index, _ in ranking]
                relevant = set(query["relevant"])
                baseline_top5 = {memories[index]["id"] for index, _ in full[:5]}
                result = {
                    "query": query["id"], "kind": query["kind"],
                    "top5": ids[:5], "top_score": ranking[0][1],
                    "top5_overlap_with_full": len(set(ids[:5]) & baseline_top5) / 5,
                }
                if relevant:
                    positions = [rank for rank, item in enumerate(ids, start=1) if item in relevant]
                    result.update({
                        "hit1": int(ids[0] in relevant),
                        "recall5": len(set(ids[:5]) & relevant) / len(relevant),
                        "reciprocal_rank": 1 / min(positions) if positions else 0,
                    })
                rows.setdefault(name, []).append(result)
    output = {}
    for method, results in rows.items():
        positive = [row for row in results if "hit1" in row]
        output[method] = {
            "positive_queries": len(positive),
            "hit1_count": sum(row["hit1"] for row in positive),
            "mean_recall5": sum(row["recall5"] for row in positive) / len(positive),
            "mrr": sum(row["reciprocal_rank"] for row in positive) / len(positive),
            "mean_top5_overlap_with_full": sum(row["top5_overlap_with_full"] for row in results) / len(results),
            "queries": results,
        }
    return output


def main():
    """Record model identity and experiment conditions beside per-query results."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="http://127.0.0.1:11434")
    parser.add_argument("--model", default="snowflake-arctic-embed2:latest")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.base_url not in ("http://127.0.0.1:11434", "http://localhost:11434"):
        parser.error("This probe is restricted to the local Ollama endpoint")
    fixture_path = Path(__file__).with_name("fixtures.json")
    fixture_bytes = fixture_path.read_bytes()
    fixture = json.loads(fixture_bytes)
    models = request(args.base_url, "/api/tags")["models"]
    model = next(row for row in models if row["name"] == args.model)
    inputs = []
    for memory in fixture["memories"]:
        inputs.extend([memory["content"], memory["usage"], memory["content"] + "\nUseful when: " + memory["usage"]])
    for query in fixture["queries"]:
        inputs.extend([query["text"], "query: " + query["text"]])
    inputs = list(dict.fromkeys(inputs))
    vectors = {}
    timings = []
    for offset in range(0, len(inputs), 8):
        batch = inputs[offset:offset + 8]
        start = time.perf_counter()
        result = request(args.base_url, "/api/embed", {"model": args.model, "input": batch, "truncate": False})
        timings.append(time.perf_counter() - start)
        if len(result["embeddings"]) != len(batch):
            raise ValueError("Embedding response cardinality mismatch")
        for text, vector in zip(batch, result["embeddings"]):
            if len(vector) != 1024:
                raise ValueError("This probe requires the 1024-dimensional Arctic model")
            vectors[text] = normalize(vector)
        print("Embedded %d/%d" % (min(offset + 8, len(inputs)), len(inputs)), flush=True)
    output = {
        "kind": "synthetic_design_probe_not_benchmark",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "fixture_sha256": hashlib.sha256(fixture_bytes).hexdigest(),
        "model": args.model, "model_digest": model["digest"],
        "model_details": model["details"],
        "python": platform.python_version(), "platform": platform.platform(),
        "memories": len(fixture["memories"]), "queries": len(fixture["queries"]),
        "embedded_inputs": len(inputs), "batch_seconds": timings,
        "notes": ["Exact exhaustive scoring; no ANN index.", "Author-written usage views and labels; no training or independent test set.", "Sign quantization is naive, not RaBitQ.", "No threshold fitted; abstention queries report candidates only.", "No Aion graph baseline; no temporal or provenance filter."],
        "results": evaluate(fixture, vectors),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    for method, result in output["results"].items():
        print(method, result["hit1_count"], "/", result["positive_queries"], "recall@5", round(result["mean_recall5"], 3))


if __name__ == "__main__":
    main()
