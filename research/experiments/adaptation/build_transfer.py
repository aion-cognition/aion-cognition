"""Adapt the earlier handwritten fixture as a separate transfer check, without training on it."""

import json
from pathlib import Path

from build_data import stable_id


def main():
    """Preserve prior candidate rankings while replacing semantically named IDs."""
    root = Path(__file__).parent
    fixture = json.loads((root.parent / "fixtures.json").read_text())
    baseline = json.loads((root.parent / "results-2026-09-27.json").read_text())
    rankings = {row["query"]: row["top5"] for row in baseline["results"]["raw/content_1024"]["queries"]}
    memories = {row["id"]: row for row in fixture["memories"]}
    cases = []
    for query in fixture["queries"]:
        decision = "direct"
        if query["kind"] == "analogy":
            decision = "analogy"
        elif not query["relevant"]:
            decision = "insufficient"
        candidates = [{"id": stable_id("transfer:" + ident), "text": memories[ident]["content"]}
                      for ident in rankings[query["id"]]]
        alternatives = [[stable_id("transfer:" + ident)] for ident in query["relevant"]]
        if not alternatives:
            alternatives = [[]]
        if len(query["relevant"]) > 1:
            alternatives.append([stable_id("transfer:" + ident) for ident in query["relevant"]])
        cases.append({"id": "transfer:" + query["id"], "kind": query["kind"], "query": query["text"],
                      "candidates": candidates,
                      "expected": {"selected_ids": alternatives[0], "decision": decision},
                      "accepted_id_sets": alternatives})
    (root / "transfer-cases.json").write_text(json.dumps(cases, indent=2) + "\n")
    print("Transfer cases:", len(cases))


if __name__ == "__main__":
    main()
