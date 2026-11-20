# Follow-up experiments

Two experiments address different parts of the proposal. A simulation tests learned fusion when complementary spaces already exist. A local language-model probe tests interpretation of actual text returned by retrieval.

Neither measures a complete Aion replacement. The simulation's percentages and the language-model selection counts are not comparable metrics.

## A tiny model over complementary spaces

The [simulation](experiments/multispace_gate.py) generates four cosine-score channels and six query types. Each query requires a particular pair of channels. Decoys match one required channel strongly, while the relevant candidate matches both moderately.

The generator deliberately makes fixed averaging fail. Its purpose is to test the mechanism under controlled conditions, not estimate performance on natural language.

Per seed: 2,400 training queries, 600 validation queries, and 1,600 test queries, each with 32 candidates. Five seeds produce 8,000 test queries. Query-type features are synthetic noisy prototypes; a real model would first need to infer those features from language.

Each learned gate has 52 parameters: 12 query features plus a bias, mapped to four outputs. Checkpoints are selected on validation loss. The relevance loss's analytic gradient matched central finite differences to a maximum absolute error of `1.05e-10`.

| Method | Mean first-choice accuracy | Range across seeds |
| --- | ---: | ---: |
| Single view, equal mean, equal RRF, or learned global weights | 0.00% | 0.00% |
| Query-dependent softmax gate, trained on final relevance | 50.34% | 40.38-58.56% |
| Softmax gate, supervised with the required views | 50.21% | 39.44-58.56% |
| Independent sigmoid view-membership outputs, then normalized | 94.31% | 89.81-97.44% |
| Oracle knowing the required pair of views | 99.36% | 99.25-99.56% |

The sigmoid model is trained with privileged intermediate labels from the generator. Its result supports decomposing the learning task when such labels can be obtained. It does not establish that the same labels are easy to infer from Aion's history.

The softmax and sigmoid alternatives both end with normalized weights. The difference is how they learn participation: competing output mass versus independently predicting which views are required. The experiment suggests testing multi-label relevance cues when several spaces must contribute together.

The supervised variants were added after inspecting the initial gate's failures. Test samples remain separate from gradient updates, but the design process saw test results. These are exploratory diagnostics, not a sealed benchmark or statistical confirmation.

### Negative controls

Duplicating one view four times gave no improvement. Training the gate on the equal-mean retriever's own choices also gave no correct first choices. Neither operation added the missing relevance information in this constructed problem.

Permuting the query-type cues at test time reduced every trained gate to zero first-choice accuracy. That is an intentionally severe change in meaning, not an estimate of ordinary drift. A good controller still depends on the interpretation of its inputs remaining valid.

### Candidate omission

The useful intersection often lies below several extreme matches in each individual channel. Short candidate lists can therefore defeat a correct combiner.

| Per-view retrieval depth | Relevant candidate present in union | Sigmoid gate first-choice accuracy |
| --- | ---: | ---: |
| 2 | 0.03% | 0.01% |
| 4 | 1.51% | 1.39% |
| 8 | 47.35% | 44.94% |
| 16 | 100.00% | 94.31% |

These values reflect the deliberately difficult generator. They motivate broader candidate discovery, adaptive depth, or a learned joint retrieval space. They do not prescribe a production value for `top_k`.

[Raw results](experiments/multispace-results-2026-09-27.json) include weights, seeds, settings, source hash, and per-method metrics. The simulation trains no embedding model or language model.

## Local language models interpreting evidence

The [LM probe](experiments/lm_evidence_probe.py) uses the first experiment's 32 synthetic memories and 13 questions. Each model sees the same five content-only candidates per query. The gold labels are withheld from the prompt.

The task is to select a minimal evidence set or return insufficient information. Cases include an outdated policy, a hypothesis superseded by a finding, reversed participant roles, analogies, and two unanswered questions.

Two installed models ran locally, in non-thinking mode at temperature zero:

- `qwen3:1.7b`, GGUF Q4_K_M.
- `qwen3:4b-instruct-2507-q4_K_M`, GGUF Q4_K_M.

They differ in training and model family variant as well as size. This is not an isolated parameter-count experiment. Every result file records the exact model digest.

Each model saw natural and reversed candidate order. The first protocol asked for selected IDs, a decision, and a short reason. After the 4B model failed to finish some explanations, a second protocol requested only IDs and the decision.

| Model and protocol | Natural-order selection passes | Reversed-order selection passes | Median request time | Incomplete/malformed outputs |
| --- | ---: | ---: | ---: | ---: |
| 1.7B, with reason | 6/13 | 3/13 | 0.727 s | 0/26 |
| 1.7B, compact | 6/13 | 3/13 | 0.309 s | 0/26 |
| 4B, with reason | 11/13 | 11/13 | 1.245 s | 4/26 |
| 4B, compact | 13/13 | 11/13 | 0.503 s | 0/26 |

Selection passes require at least one labeled relevant ID, no IDs outside that label set, and a non-insufficient decision. For unanswered questions, only an empty selection with an insufficient decision passes. The metric does not require retrieving every labeled item or a correct direct-versus-analogy classification.

Timing includes the observed request wall time, with load timing recorded separately. The small run uses short prompts and a 220-token output ceiling. These medians are not serving SLOs or throughput measurements.

### Useful capabilities

The 4B model selected the current policy and the established outage finding in both candidate orders and both protocols. These were the two answerable-query mistakes in the original full-vector first-choice ranking.

With explanations, the 4B model selected appropriate labeled evidence for all 11 answerable questions in both orders. On unanswered questions, its text correctly identified missing evidence but repeated the explanation until the output budget expired. Those were protocol failures and count as failures.

Removing the explanation field produced valid abstentions in all four unanswered trials. It also introduced two selection failures under reversed order: an extraneous memory in one case and the wrong policy in another. Shorter output changed both cost and behavior.

The 1.7B model sometimes attached unrelated evidence to a correct item. It also treated another service's approval as evidence about an absent service. These failures persisted under the compact protocol.

### Limits that still matter

All 4B outputs for the two analogy questions labeled the selection `direct`. The model could select useful examples while failing the intended distinction between a direct fact and an analogous lesson. The table does not count that as a selection failure.

Candidate IDs have descriptive names, and the fixtures and labels share an author. New trials need opaque remapped IDs, new source families, different question writers, and more varied candidate order. The compact protocol was designed after inspecting failures; its results are exploratory.

No model was fine-tuned. The probe does not measure an LM planning searches, executing a controller loop, or improving itself. It provides a reason to test those roles, especially source assessment, in a full-system comparison.

### Reproduce

From `aion-cognition`:

```sh
uv run --no-project --python 3.10 --with numpy==2.2.6 python research/experiments/multispace_gate.py --output /tmp/aion-multispace.json
/usr/bin/python3 research/experiments/lm_evidence_probe.py --model qwen3:1.7b --output /tmp/aion-lm-1.7b.json
/usr/bin/python3 research/experiments/lm_evidence_probe.py --model qwen3:4b-instruct-2507-q4_K_M --output /tmp/aion-lm-4b.json
/usr/bin/python3 research/experiments/lm_evidence_probe.py --model qwen3:4b-instruct-2507-q4_K_M --compact --output /tmp/aion-lm-4b-compact.json
```

The LM script requires the named models already installed in local Ollama. It contacts only `127.0.0.1:11434`, sends synthetic source text, and reads no Aion database. NumPy was loaded through an isolated `uv` environment for the simulation.

Recorded LM runs:

- [1.7B with reason](experiments/lm-1.7b-results-2026-09-27.json).
- [1.7B compact](experiments/lm-1.7b-compact-results-2026-09-27.json).
- [4B with reason](experiments/lm-4b-results-2026-09-27.json).
- [4B compact](experiments/lm-4b-compact-results-2026-09-27.json).

The next experiment should test an LM choosing between retrieval spaces and exact source operations on unseen episodes. Compare an untuned model, role-specific local adapters, and a discriminative controller under matched evidence and budgets.
