# A bounded recall prototype

**The strongest configuration in this small test was fixed two-view retrieval followed by a 4B language-model assessor.** The same model could operate a retrieval loop, but the loop cost more and answered fewer cases correctly.

This result favors keeping language interpretation in the core while testing a learned controller separately. It does not establish that adaptive retrieval cannot win with better training or harder queries.

## Implemented operations

[adaptive_recall.py](experiments/adaptation/adaptive_recall.py) reads a synthetic corpus of 288 exact records. It exposes bounded, read-only operations over that corpus:

| Operation | Behavior |
| --- | --- |
| `search_content` | Exact cosine search over short record excerpts |
| `search_applicability` | Exact cosine search over authored applicability descriptions |
| `open_source` | Read the full text of an already seen record |
| `follow_related` | Follow explicit source/correction IDs from an already seen record |
| `finish` | Ask a separate evidence-assessment role for the final selected IDs and support category |

Both vector views use the installed Arctic embedder. They are different text representations in the same encoder space, not independently trained embedding spaces. The applicability descriptions are template-authored rather than learned.

All retrieval searches the same complete corpus, including distractors from other episode families. Query-specific gold labels are used only by the evaluator. The prototype accesses no Aion database.

Host code rejects unknown IDs, inconsistent abstention, duplicate evidence IDs, and repeated identical operations. A model receives at most four retrieval/source operations. The final assessor can select only full sources actually opened by the controller.

This is an execution prototype for retrieval and assessment. It does not implement production ingestion, bitemporal indexes, authorization, consolidation, or index recovery.

## Fixed comparisons

All strategies use `qwen3:4b-instruct-2507-q4_K_M` with the installed digest recorded in the results.

- **Fixed content:** retrieve four excerpt matches, load their full sources, then assess once.
- **Fixed two views:** retrieve four matches from each view, merge IDs, load every returned source, then assess once.
- **Adaptive:** let the LM choose searches and source reads, then assess the opened sources.

Giving fixed baselines full source text prevents an artificial advantage for the controller's ability to open a source. Source-read count is reported separately. The fixed two-view baseline can see more records; that extra evidence and cost are part of the comparison.

## An initial protocol failure

The first controller schema asked for an operation and a final evidence decision in the same output. With no initial candidates, the model finished immediately on every query. Its two correct abstentions produced 2/12 passes, while fixed content scored 10/12 and fixed two-view retrieval scored 9/12 on that set.

The [initial result](experiments/adaptation/controller-results.json) is retained. The trace establishes premature stopping; it does not establish which prompt or schema field caused it.

The revision separates action selection from final assessment and requires a search before finishing. It also states that an empty candidate list means no search has occurred. The new comparison uses the next two source families, so the score difference between revisions is not a controlled estimate of the protocol change alone.

## Revised comparison

Twelve queries from two held-out families cover current and historical rules, roles, findings, analogy, and missing information. Strict passes require exact labeled evidence and the correct support category. A supported pass also requires opening the source behind each selected answer.

| Strategy | Strict and supported passes | Median wall time | LM calls per completed run | Mean sources opened per completed run |
| --- | ---: | ---: | ---: | ---: |
| Fixed content | 9/12 | 1.009 s | 1 | 4.00 |
| Fixed two views | 11/12 | 0.786 s | 1 | 5.67 |
| Adaptive | 7/12 | 5.762 s | 6 | 1.00 |

One adaptive run failed the repeated-operation check and is included as a failed case. Its elapsed time is included in the median. Call and source-read averages cover the other eleven runs, because the failed run's partial trace was not retained.

The runs were sequential and share a local inference service. Cache effects and the small sample prevent treating these timings as stable latency rankings. The adaptive configuration's additional model calls are directly visible in its traces.

Median total prompt tokens were 344 for fixed content, 393.5 for fixed two views, and 2,550 for completed adaptive runs. Reading fewer full sources did not produce a smaller total inference workload.

[Revised raw results](experiments/adaptation/controller-v2-results.json) include model identities, actions, returned IDs, full-source access, output tokens, timing, and the script hash.

## The traces explain the gap

Completed adaptive runs repeatedly used the same sequence: applicability search, content search, open one source, follow its links, then finish. The model did not show much ability to tailor the sequence or stop early when it had enough evidence.

Some link-following calls returned nothing because the selected record had no related IDs. Other calls discovered another record too late to open it within the remaining budget. A valid tool call is not necessarily a useful one.

On both historical questions, the controller opened the correct January-through-May policy. The final assessor nevertheless returned insufficient information. This shows that candidate discovery, source access, and final interpretation need separate measurements.

On one analogy question, the controller pursued a topical network-outage match instead of the labeled recovery lesson. On another, it opened the correct lesson but labeled the answer direct. More iterations did not automatically resolve relevance or support classification.

The fixed two-view system found labeled evidence for every answerable case. Its remaining failure was on missing information. Additional views helped this particular set, but the initial comparison had a small decline from adding the second view. The effect is query-dependent and needs broader measurement.

## Changes justified by this experiment

Keep a strong fixed retrieval-and-assessment baseline. Train the controller against it rather than assume tool use deserves a quality premium.

Training examples should distinguish:

- A missing fact that requires another operation.
- Enough evidence to stop.
- A relevant-looking record whose full source does not support the query.
- A link with no expected information gain.
- A historical or analogous interpretation that needs surrounding context.

Score candidate discovery, source selection, action usefulness, and final judgment independently. Otherwise a failed answer gives no useful credit assignment for the specialist models.

Preserve useful source context when passing material to the assessor. The January policy failures need investigation with controlled context variations before concluding that the model cannot handle dates. An isolated excerpt and a policy pair can produce different answers.

The next controller trial should compare demonstrated action traces, role-specific fine-tuning, and a small learned action-value model. Keep the same action interface and evidence budget across those variants.

## Reproduce the current protocol

From `aion-cognition`, after creating the data with the adapter trial's builder:

```sh
/usr/bin/python3 research/experiments/adaptation/adaptive_recall.py --case-offset 12 --case-count 12 --output /tmp/aion-controller-v2.json
```

The required embedding and 4B language models must already be installed in local Ollama. Embeddings are cached locally by text and model digest. The cache and trained adapter binaries are excluded from Git; scripts, data, traces, and manifests remain reviewable.

The current script implements the revised protocol. The initial protocol survives as recorded actions and outputs, not as a separate runnable source version. This is a research limitation when reproducing that initial failure.
