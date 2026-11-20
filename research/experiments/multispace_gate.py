"""Fit a tiny relevance gate on simulated complementary cosine-score channels.

This mechanistic experiment assumes useful spaces and recognizable query cues.
It tests score fusion, not language understanding, trained encoders, or Aion.
Requires NumPy 2.2.6. No model or memory service is contacted.
"""

import argparse
import hashlib
import itertools
import json
import platform
import time
from pathlib import Path

import numpy as np


PAIRS = np.array(list(itertools.combinations(range(4), 2)))
TEMPERATURE = 10.0


def softmax(values):
    """Subtract the maximum to keep exponentials finite."""
    shifted = values - values.max(axis=-1, keepdims=True)
    exponentials = np.exp(shifted)
    return exponentials / exponentials.sum(axis=-1, keepdims=True)


def generate(rng, count, prototypes):
    """Create one true intersection and decoys that match only one relevant view."""
    tasks = rng.integers(0, len(PAIRS), count)
    cues = prototypes[tasks] + rng.normal(0, 0.3, (count, 12))
    features = np.column_stack([cues, np.ones(count)])
    scores = rng.normal(0.08, 0.10, (count, 32, 4))
    labels = rng.integers(0, 32, count)
    for row, task in enumerate(tasks):
        active = PAIRS[task]
        inactive = [view for view in range(4) if view not in active]
        for candidate in range(32):
            if rng.random() < 0.6:
                scores[row, candidate, rng.choice(active)] = rng.normal(0.88, 0.035)
            scores[row, candidate, inactive] = rng.normal(0.65, 0.10, 2)
        scores[row, labels[row], :] = rng.normal(0.08, 0.06, 4)
        scores[row, labels[row], active] = rng.normal(0.68, 0.04, 2)
    return {"x": features, "scores": np.clip(scores, -0.99, 0.99), "y": labels, "tasks": tasks}


def loss_and_gradient(weights, data):
    """Differentiate listwise cross-entropy through the softmax view gate."""
    gate = softmax(data["x"] @ weights)
    logits = TEMPERATURE * np.einsum("ncv,nv->nc", data["scores"], gate)
    probabilities = softmax(logits)
    rows = np.arange(len(data["y"]))
    loss = -np.log(probabilities[rows, data["y"]]).mean()
    residual = probabilities.copy()
    residual[rows, data["y"]] -= 1
    gate_gradient = TEMPERATURE * np.einsum("nc,ncv->nv", residual, data["scores"])
    logit_gradient = gate * (gate_gradient - (gate_gradient * gate).sum(axis=1, keepdims=True))
    gradient = data["x"].T @ logit_gradient / len(rows)
    return float(loss), gradient


def fit(train, valid, epochs=180):
    """Select a full-batch Adam checkpoint using validation loss only."""
    weights = np.zeros((train["x"].shape[1], 4))
    first = np.zeros_like(weights)
    second = np.zeros_like(weights)
    best = weights.copy()
    best_loss = float("inf")
    for step in range(1, epochs + 1):
        _, gradient = loss_and_gradient(weights, train)
        first = 0.9 * first + 0.1 * gradient
        second = 0.999 * second + 0.001 * gradient * gradient
        weights -= 0.03 * (first / (1 - 0.9 ** step)) / (np.sqrt(second / (1 - 0.999 ** step)) + 1e-8)
        validation_loss, _ = loss_and_gradient(weights, valid)
        if validation_loss < best_loss:
            best_loss = validation_loss
            best = weights.copy()
    return best


def metrics(ranking_scores, labels, admitted=None):
    """Measure top choice and reciprocal rank; absent targets receive zero credit."""
    if admitted is not None:
        ranking_scores = np.where(admitted, ranking_scores, -np.inf)
    order = np.argsort(-ranking_scores, axis=1, kind="stable")
    positions = np.argmax(order == labels[:, None], axis=1) + 1
    present = np.ones(len(labels), dtype=bool)
    if admitted is not None:
        present = admitted[np.arange(len(labels)), labels]
    return {
        "hit1": float(np.mean((positions == 1) & present)),
        "mrr": float(np.mean(np.where(present, 1 / positions, 0))),
        "candidate_recall": float(present.mean()),
    }


def fit_routing(train, valid, epochs=180, membership=False):
    """Use synthetic active-view labels to isolate the value of subtask supervision."""
    weights = np.zeros((train["x"].shape[1], 4))
    first = np.zeros_like(weights)
    second = np.zeros_like(weights)
    targets = np.zeros((len(train["y"]), 4))
    valid_targets = np.zeros((len(valid["y"]), 4))
    for row, task in enumerate(train["tasks"]):
        targets[row, PAIRS[task]] = 0.5
    for row, task in enumerate(valid["tasks"]):
        valid_targets[row, PAIRS[task]] = 0.5
    if membership:
        targets *= 2
        valid_targets *= 2
    best_loss = float("inf")
    best = weights.copy()
    for step in range(1, epochs + 1):
        logits = train["x"] @ weights
        if membership:
            predicted = 1 / (1 + np.exp(-np.clip(logits, -40, 40)))
        else:
            predicted = softmax(logits)
        gradient = train["x"].T @ (predicted - targets) / len(targets)
        first = 0.9 * first + 0.1 * gradient
        second = 0.999 * second + 0.001 * gradient * gradient
        weights -= 0.03 * (first / (1 - 0.9 ** step)) / (np.sqrt(second / (1 - 0.999 ** step)) + 1e-8)
        validation_logits = valid["x"] @ weights
        if membership:
            loss = float((np.logaddexp(0, validation_logits) - valid_targets * validation_logits).sum(axis=1).mean())
        else:
            loss = float(-(valid_targets * np.log(softmax(validation_logits))).sum(axis=1).mean())
        if loss < best_loss:
            best_loss = loss
            best = weights.copy()
    return best


def scores_from(weights, data, membership=False):
    """Combine view scores without averaging incompatible embedding coordinates."""
    logits = data["x"] @ weights
    if membership:
        gate = 1 / (1 + np.exp(-np.clip(logits, -40, 40)))
        gate /= gate.sum(axis=1, keepdims=True)
    else:
        gate = softmax(logits)
    return np.einsum("ncv,nv->nc", data["scores"], gate)


def static_data(data):
    """Remove query cues so the baseline learns only global view weights."""
    return {**data, "x": np.ones((len(data["y"]), 1))}


def pseudo_data(data):
    """Use the equal-mean retriever's own choices as deliberately unverified labels."""
    return {**data, "y": data["scores"].mean(axis=2).argmax(axis=1)}


def duplicated(data):
    """Erase complementary information by copying channel zero into every view."""
    return {**data, "scores": np.repeat(data["scores"][:, :, :1], 4, axis=2)}


def rrf(scores):
    """Fuse all view rankings with equal weights and the same candidate population."""
    order = np.argsort(-scores, axis=1, kind="stable")
    ranks = np.argsort(order, axis=1, kind="stable") + 1
    return (1 / (60 + ranks)).sum(axis=2)


def gradient_check():
    """Check the analytic derivative against independent central differences."""
    rng = np.random.default_rng(90210)
    data = generate(rng, 7, rng.normal(size=(6, 12)))
    weights = rng.normal(0, 0.1, (13, 4))
    _, analytic = loss_and_gradient(weights, data)
    error = 0.0
    for index in np.ndindex(weights.shape):
        plus = weights.copy()
        minus = weights.copy()
        plus[index] += 1e-5
        minus[index] -= 1e-5
        finite_difference = (loss_and_gradient(plus, data)[0] - loss_and_gradient(minus, data)[0]) / 2e-5
        error = max(error, abs(finite_difference - analytic[index]))
    if error > 1e-7:
        raise AssertionError("Gradient mismatch: %g" % error)
    return error


def run_seed(seed):
    """Keep training, checkpoint selection, and final evaluation on separate samples."""
    rng = np.random.default_rng(seed)
    prototypes = rng.normal(size=(6, 12))
    train = generate(rng, 2400, prototypes)
    valid = generate(rng, 600, prototypes)
    test = generate(rng, 1600, prototypes)
    learned = fit(train, valid)
    supervised_router = fit_routing(train, valid)
    membership_router = fit_routing(train, valid, membership=True)
    global_weights = fit(static_data(train), static_data(valid))
    self_labels = fit(pseudo_data(train), pseudo_data(valid))
    copy_weights = fit(duplicated(train), duplicated(valid))
    labels = test["y"]
    predicted = scores_from(learned, test)
    results = {
        "single_view_0": metrics(test["scores"][:, :, 0], labels),
        "equal_mean": metrics(test["scores"].mean(axis=2), labels),
        "equal_rrf": metrics(rrf(test["scores"]), labels),
        "learned_global_weights": metrics(scores_from(global_weights, static_data(test)), labels),
        "learned_query_gate": metrics(predicted, labels),
        "gate_with_active_view_supervision": metrics(scores_from(supervised_router, test), labels),
        "multilabel_membership_gate": metrics(scores_from(membership_router, test, membership=True), labels),
        "gate_trained_on_self_labels": metrics(scores_from(self_labels, test), labels),
        "duplicate_views_equal_mean": metrics(duplicated(test)["scores"].mean(axis=2), labels),
        "duplicate_views_learned_gate": metrics(scores_from(copy_weights, duplicated(test)), labels),
    }
    oracle_weights = np.zeros((len(labels), 4))
    for row, task in enumerate(test["tasks"]):
        oracle_weights[row, PAIRS[task]] = 0.5
    results["oracle_active_views"] = metrics(np.einsum("ncv,nv->nc", test["scores"], oracle_weights), labels)
    shifted = {**test, "x": np.column_stack([
        prototypes[(test["tasks"] + 1) % 6] + rng.normal(0, 0.3, (len(labels), 12)),
        np.ones(len(labels)),
    ])}
    results["gate_query_cue_permutation"] = metrics(scores_from(learned, shifted), labels)
    results["supervised_gate_query_cue_permutation"] = metrics(scores_from(supervised_router, shifted), labels)
    results["membership_gate_query_cue_permutation"] = metrics(scores_from(membership_router, shifted, membership=True), labels)
    ranks = np.argsort(np.argsort(-test["scores"], axis=1, kind="stable"), axis=1, kind="stable")
    for k in [2, 4, 8, 16]:
        admitted = (ranks < k).any(axis=2)
        results["gate_union_top%d_per_view" % k] = metrics(predicted, labels, admitted)
        results["supervised_gate_union_top%d_per_view" % k] = metrics(scores_from(supervised_router, test), labels, admitted)
        results["membership_gate_union_top%d_per_view" % k] = metrics(scores_from(membership_router, test, membership=True), labels, admitted)
    return {"seed": seed, "weights": learned.tolist(), "supervised_router_weights": supervised_router.tolist(), "membership_router_weights": membership_router.tolist(), "metrics": results}


def main():
    """Write reproducible weights and controls, with no natural-language quality claim."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = time.perf_counter()
    check_error = gradient_check()
    runs = []
    for seed in [17, 29, 43, 71, 97]:
        run = run_seed(seed)
        runs.append(run)
        print("Completed seed", seed, flush=True)
    summary = {}
    for method in runs[0]["metrics"]:
        summary[method] = {}
        for metric in ["hit1", "mrr", "candidate_recall"]:
            values = [run["metrics"][method][metric] for run in runs]
            summary[method][metric] = {"mean": float(np.mean(values)), "min": min(values), "max": max(values)}
    result = {
        "kind": "mechanistic_simulation_not_aion_benchmark",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "numpy": np.__version__, "python": platform.python_version(),
        "parameters": 52, "views": 4, "candidates_per_query": 32,
        "samples_per_seed": {"train": 2400, "validation": 600, "test": 1600},
        "training": {"epochs": 180, "optimizer": "full_batch_adam", "learning_rate": 0.03, "temperature": TEMPERATURE},
        "gradient_max_absolute_error": check_error,
        "elapsed_seconds": time.perf_counter() - start,
        "notes": ["Scores are simulated valid cosine values, not encoded natural language.", "Every task requires exactly two complementary channels by construction.", "Query-type cues are supplied synthetically, not extracted by a model.", "The test contains fresh samples of the same six task types.", "Self-label training has no external correctness signal.", "Active-view supervision uses privileged synthetic training labels; softmax and independent sigmoid variants were added after inspecting initial test results. This is exploratory, not a sealed benchmark.", "No language model fine-tuning or recursive trainer was executed."],
        "summary": summary, "runs": runs,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    for method, values in summary.items():
        print(method, round(values["hit1"]["mean"], 4), "candidate recall", round(values["candidate_recall"]["mean"], 4))


if __name__ == "__main__":
    main()
