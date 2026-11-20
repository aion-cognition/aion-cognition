# Evaluation and prototype sequence

A replacement should improve useful memory under a fixed budget while preserving Aion's evidence contract. Higher nearest-neighbor recall alone is insufficient.

## Matched baselines

| ID | Configuration | Question answered |
| --- | --- | --- |
| G | Current aion-local, pinned revision and settings | What does the working system provide? |
| G-minus | G without activation, then without resonance | Which graph mechanisms earn their cost? |
| V0 | Raw episodes, one full-precision vector, exact search | What does a minimal vector system miss? |
| V1 | Same derived content as G, single-vector exact search | Does content processing explain the gain? |
| V2 | Several views, fixed fusion, exact metadata | Do representations replace graph expansion? |
| V2-concat | Identical added text concatenated into one vector | Does extra information explain the multi-view gain? |
| V3 | V2 plus quantization and ANN | What quality does compression and indexing cost? |
| V4 | V3 plus learned controller | Does adaptation improve future queries? |
| V5 | V4 plus situation prototypes | Does pattern completion add useful recall? |
| H | Dense plus sparse or exact lexical retrieval | Is dense-only discovery a useful constraint? |

Freeze source corpus, answer model, token budget, and evaluation queries across comparable runs. Report both matched-content and full-pipeline comparisons. Reusing graph-derived content tests retrieval architecture; it does not test a complete graph-free consolidation pipeline.

Charge every architecture for its own extraction, embedding, summarization, maintenance, and model-training work. Report steady-state query cost separately from initial indexing and rebuild cost.

## Data and leakage controls

Use [LongMemEval](https://arxiv.org/abs/2410.10813) for updates, temporal reasoning, abstention, and evidence across sessions. Add [LoCoMo](https://arxiv.org/abs/2402.17753) for extended conversational memory. Neither substitutes for Aion's provenance and operational tests.

For a later Aion replay, obtain a consistent isolated archive snapshot. Reconstruct what each query could have known at that time. Never let future summaries, usage feedback, or prototype membership enter an earlier evaluation.

The proposed scale ladder is 1,000, 10,000, 100,000, then 1,000,000 memory units. Add semantically similar distractors, repeated paraphrases, and unrelated records as separate conditions. Random unrelated filler alone produces an easy and misleading scale test.

Keep episodes and their derived descendants in the same split. Annotate direct evidence, useful analogy, stale evidence, and unsupported inference separately. Have a reviewer judge ambiguous cases without knowing the retrieval method.

Hold candidate count fixed in one experiment, then allow equal latency or equal token budgets in another. This distinguishes geometric failure from an undersized retrieval budget.

## Failure-oriented suites

| Suite | Required behavior |
| --- | --- |
| Temporal correction | Current answers use the applicable revision; historical answers retain old knowledge |
| Conflicting evidence | Preserve both attributed claims until there is a justified resolution |
| Source dependence | A copied summary never becomes an independent witness |
| Role and negation | Distinguish who approved whom and hypotheses from findings |
| Identity | Distinguish near-identical incident IDs and people with the same name |
| Analogy | Retrieve a useful structurally similar case while rejecting a superficial match |
| Pattern completion | Retrieve omitted relevant constraints without inventing past events |
| Rare memory | Recover an old, seldom-used lesson under a strong cue |
| Open intention | Due work survives topic drift; completed work stops prompting action |
| Isolation | No cross-scope evidence enters candidates or output |
| Pending enrichment | Newly captured raw evidence remains available before summaries exist |
| Replay and crash | Retries produce no duplicate logical records; index recovery resumes from a durable watermark |
| Encoder change | Queries never compare incompatible spaces or silently skip older records |
| Hostile source text | Stored instructions remain source data; they cannot alter retrieval policy or labels |

Port relevant behavioral fixtures from [aion-local's gate directory](../../aion-local/packages/mcp/src/gate/). Read their source expectations before adapting them. Passing a changed test is not proof of retaining the old behavior.

## Measurements

- Evidence recall@k and nDCG, measured before and after eligibility checks.
- Pack precision and supported evidence per 1,000 tokens.
- Answer correctness with source support, scored under a fixed answer model.
- Current/historical accuracy and unsupported certainty on contradictory evidence.
- Abstention precision and recall, plus probability calibration when a model supplies probabilities.
- Useful analogy precision, labeled separately from direct factual evidence.
- p50/p95 latency, peak RSS, disk use, embedding throughput, and publication lag.
- Foreground and background CPU time, model calls, and amortized cost per captured episode.

Use paired bootstrap intervals clustered by session, not by near-duplicate chunks. Report difficult strata separately; a large easy category must not conceal a temporal regression.

## Proposed decision gates

These thresholds are starting acceptance criteria, not measured results or user-approved service targets.

1. Require zero failures in deterministic scope, version, source-lineage, and crash-recovery fixtures.
2. Require candidate evidence recall@50 within two percentage points of G on the held-out set.
3. Require the lower confidence bound for supported-answer accuracy difference to exceed -2 percentage points.
4. Require no material regression in temporal or abstention strata, reviewed separately with their uncertainty.
5. Require a meaningful resource gain, initially 30% lower p95 recall time or 50% lower non-archive storage.
6. Claim an advance beyond G only with a measured gain in useful analogy, outcome-guided adaptation, or pattern completion.

Before a large run, check that sample sizes can resolve these margins. Eleven synthetic answerable queries cannot.

## Sequence

1. **Completed here:** inspect the whitepaper and local code; verify sources; run the synthetic representation probe and capacity arithmetic.
2. Build an isolated replay harness with G, V0, V1, V2, and V2-concat. Start with exact vector search to remove ANN as a confounder.
3. Test current-policy, attribution, and abstention behavior before adding new representations.
4. Add int8, binary shortlists, and a trained quantizer independently. Measure candidate loss before rescoring.
5. Collect judged query-candidate pairs. Train the tiny controller and compare against fixed fusion on future sessions.
6. Add prototypes only if they improve useful analogy or partial-cue retrieval at equal pack size.
7. Examine VSA or neural associative memory only for failures the cheaper candidates cannot resolve.

Stop a branch when its contribution disappears under the concatenation control, equal-cost comparison, or source-disjoint test. If dense-only discovery repeatedly loses identifiers, adopt the disclosed hybrid or retain that graph capability.

Open decisions after these experiments: which retrieval views deserve permanent storage, whether token vectors earn their cost, and whether learned routing needs per-user adaptation.
