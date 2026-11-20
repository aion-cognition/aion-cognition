# Local representation probe

The small probe preserved first-choice accuracy after substantial vector compression. It also exposed mistakes that compression cannot fix: currentness, attribution, and abstention.

Run on September 27, 2026, using local Ollama and synthetic text only. No Aion database was read or written by the experiment.

## Setup

- 32 handwritten memories, including near matches, corrections, and unrelated distractors.
- 13 queries: 11 with labeled evidence and two without an answer.
- Model: `snowflake-arctic-embed2:latest`, 1024 dimensions, F16 model weights.
- Model digest: `5de93a84837d0ff00da872e90830df5d973f616cbf1e5c198731ab19dd7b776b`.
- Both raw query text and the published `query: ` prefix were evaluated.
- Exact exhaustive cosine ranking; no ANN index, metadata filters, reranker, or answer-generation model.
- Usage views were written by the same author who wrote the fixtures and relevance labels.

The raw-query condition follows the inspected local configuration. The prefixed condition follows the [model card's retrieval recipe](https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0). Neither condition establishes which is better on a new corpus.

## Recorded results

Raw query text:

| Method | Relevant first choice | Mean evidence recall@5 | MRR | Top-5 overlap with full vectors |
| --- | ---: | ---: | ---: | ---: |
| Content, 1024-D | 9/11 | 1.000 | 0.909 | 1.000 |
| Content, 256-D | 9/11 | 1.000 | 0.909 | 0.892 |
| Content, 256-D int8 | 9/11 | 1.000 | 0.909 | 0.892 |
| Sign-bit top 8, then 1024-D rescore | 9/11 | 1.000 | 0.909 | 0.754 |
| Separate content and usage views, RRF | 10/11 | 1.000 | 0.955 | 0.708 |
| Content and usage text concatenated | 9/11 | 1.000 | 0.894 | 0.800 |

For prefixed queries, all methods scored 9/11 first choices and 1.000 mean evidence recall@5. Detailed per-query rankings, scores, timing, environment, and fixture hash are in [the raw results](experiments/results-2026-09-27.json).

MRR averages the inverse rank of the first relevant memory across answerable queries. Recall@5 averages the recovered fraction of labeled evidence. Top-5 overlap measures neighbor preservation against the same query's full-vector ranking, including the unanswered queries; it is not relevance accuracy.

## Findings that shape the design

**Compression preserved these labels, not every neighbor.** The 256-D representations changed about 11% of the raw-query top-five memberships. Binary shortlisting changed about 25%, despite identical answerable-query scores. This easy fixture set cannot establish an acceptable compression budget.

**The usage-view gain was narrow.** With raw queries, separate views moved the established outage cause ahead of an early hypothesis. The query prefix preserved that correction but introduced a failure on the external-dependency analogy. Independent view generation and a held-out query set are required before attributing a reliable gain.

**Currentness failed consistently.** Every variant put the obsolete Nimbus approval policy first for the current-policy question. Both records were in the top five, so a reader might still resolve the conflict. The retrieval layer itself did not.

**A strong score did not imply an answer.** The unanswered Orion approval query returned another service's approval at cosine 0.462 with full raw vectors. A generic relevance floor cannot establish that the named service matches. This is a probe result, not a finding about the full Aion admission pipeline.

**The analogue queries were not a graph win or loss.** Content-only search already found the labeled analogies. The experiment contains no graph baseline or independently labeled structural reasoning tasks.

## Reproduce

From `aion-cognition`, with the identified model already installed in local Ollama:

```sh
/usr/bin/python3 research/experiments/probe.py --output /tmp/aion-representation-probe.json
/usr/bin/python3 research/experiments/capacity.py --units 100000
```

The scripts use the Python standard library. The probe sends only [fixtures.json](experiments/fixtures.json) to the local endpoint. It rejects remote endpoint URLs, uses bounded calls, and records the model digest.

The probe embeds 122 text inputs in batches of eight. Request durations are recorded for inspection, but one small run is not a latency benchmark. Regeneration can vary across runtime or model versions; the recorded digest and fixture hash identify this run.

Limitations: author-defined labels, synthetic data, little scale, full-corpus RRF, no learned controller, no source checks, and no statistical power. The int8 variant simulates dequantized scoring in Python; it does not measure optimized integer arithmetic. The binary variant retains full vectors for rescoring and does not represent a binary-only storage system.
