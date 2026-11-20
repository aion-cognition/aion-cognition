# PRD review against the whitepaper

September 27, 2026. Evaluation of the draft [PRD](15-high-level-prd.md) against the August v2 [whitepaper](../WHITEPAPER.md).

## Verdict

**The PRD preserves Aion's operating structure, but incompletely specifies its adaptive behavior.** It is a sound foundation for the requested graph-free architecture. As written, a team could satisfy it without making memory use change future recall or demonstrating the whitepaper's associative recall capability.

The three loops, durable experience, provenance, and operational guarantees are substantially preserved. The largest gaps are use-dependent relevance, active forgetting, and a testable replacement for context resonance. Introspection records outcomes but does not clearly require those outcomes to change subsequent maintenance decisions.

These are requirements gaps, not evidence that vector spaces cannot implement the missing behavior. Restoring a semantic graph is not the recommended fix.

## Evaluation boundary

Ryan explicitly chose multiple vector spaces in place of the graph and a model on retrieval. This review therefore evaluates preserved capabilities, rather than requiring the paper's graph algorithms or deployment topology.

The whitepaper is an architectural account, not a comparative benchmark. Its claims about inevitable vector-search failure and the necessity of each particular mechanism are not treated as proven laws. Its [scope and limitations](../WHITEPAPER.md#131-what-this-paper-does-not-claim) explicitly exclude benchmark results.

The PRD is a staged product document. Deferring a future research mechanism can be reasonable. Deferring a behavior the paper treats as core must be identified as reduced initial scope, not implied parity.

This is a document evaluation. It establishes what the specification requires, not what a future implementation can achieve.

## Capability traceability

Preserved means the PRD requires the behavior. Partial means it recognizes the behavior but leaves a consequential part unspecified. Missing means no explicit requirement secures it. Changed and deferred identify intentional scope or mechanism choices.

| Whitepaper capability | Paper reference | PRD coverage | Assessment |
| --- | --- | --- | --- |
| Experience includes conversations and tool results | 1.1, 6.2 | FR-01, capture journey | Preserved |
| Separate latency-sensitive recall from asynchronous reflection | 2.2, 3.1-3.4 | FR-02, loop responsibilities | Preserved |
| Maintain the system independently of individual user requests | 2.3, 3.3-3.4, 8.1 | Scheduled audits, operational checks, FR-11/12 | Preserved in direction; cadence and fairness need strengthening |
| Bound recall work and pack size | 5.9, 12 | FR-05, explicit deadlines and degraded modes | Preserved |
| Learn interpretations beyond raw ingestion | 6.4-6.10 | FR-08/09, reflection outputs | Preserved, with cognitive categories under-specified |
| Resolve entity aliases and duplicates early | 6.4-6.5 | Exact identity retained; migration preserves ownership | Partial; retaining an ID does not resolve aliases |
| Retrieve goals, plans, insights, patterns, and trends as memory | 4.1, 6.7 | Claims, decisions, lessons, questions, intentions | Partial; no minimum cognitive coverage or retrieval test |
| Compress at multiple time scales with recoverable detail | 1.4, 4.1, 6.10 | Source-backed summaries and freshness | Partial; retrieval use and multiscale coverage are not explicit |
| Construct relevance across sessions | 2.5, 4.2, 8.5 | Cross-session reconsideration and shared scoped indexes | Plausible replacement; graph-free behavior needs an acceptance test |
| Discover memories related to the situation, beyond named content | 1.4, 4.3, 5.6, 11 | Applicability views and analogy labels; situation space deferred | Partial; discovery behavior is not secured by labeling alone |
| Usage changes later accessibility | 5.8, 7.1, 7.4 | Usage is recorded; specialist learning is later work | Missing as a first-release behavior |
| Unused relevance fades while old pathways can reactivate | 2.4, 7.2 | No explicit salience-decay or reactivation requirement | Missing |
| Monitor excessive reinforcement and relevance collapse | 7.5 | General quality and retention gates | Missing for ongoing salience adaptation |
| Maintenance learns which operations help | 8.3, 8.7 | Record whether a repair helped; semantic audits | Partial; effect on future selection is not required |
| Explain both evidence provenance and retrieval rationale | 5.7, 11 | Source/model lineage and statuses | Partial; why a particular memory surfaced remains underspecified |
| Retry safely and isolate failures | 6.3, 8.6, 12 | FR-02/11, degradation, publication checks | Substantially preserved; per-stage isolation should be explicit |
| Enforce scope and redact before enrichment | 9 | Scope checks, redaction, hosted-data policy | Preserved for the stated single-operator scope |
| Multi-tenant authorization and policy API | 9, Appendix F | Single operator across workspaces | Deliberately narrower product scope |
| Engrams, pattern completion, and schema abstraction | 10 | Recurring prototypes deferred | Reasonable deferral; the paper explicitly says these are not built |
| Remain useful as memory grows over months | 2.1, 13 | Longitudinal replay, rare cases, one scale target | Partial; quality under accumulation needs an explicit curve |

## Findings that should change the PRD

### 1. Usage-dependent learning was deferred along with model training

**High priority.** The paper requires remembering to reshape future recall. It does not make this dependent on retraining a language model. [Learning hooks](../WHITEPAPER.md#58-learning-hooks), [plasticity](../WHITEPAPER.md#7-hebbian-learning-plasticity-and-forgetting)

The PRD's [local learning section](15-high-level-prd.md#local-learning-and-later-releases) requires recording candidates, feedback, and outcomes. It then describes offline specialist training. A conforming first release could retain those logs forever while serving identical results regardless of its usage history.

That still permits learning new content through reflection. The missing behavior is learning which existing memories help, for whom, and in which situations.

**Required revision:** make bounded, persistent adaptation of retrieval priority a first-release requirement. Utility estimates, per-view preferences, or situation-conditioned weights could provide it without a semantic graph or language-model fine-tuning.

**Acceptance example:** start two copies with identical source history. Give them different verified usefulness feedback, then repeat a relevant query. Their priorities should differ in the intended direction while evidence status and factual content remain unchanged.

Exposure alone should not establish usefulness or truth. Retain the PRD's existing distinction between displayed, reportedly used, and independently useful memories. Add checks against a popularity feedback loop.

### 2. Associative recall is named but not sufficiently specified

**High priority.** [Context resonance](../WHITEPAPER.md#56-context-resonance) describes discovering an earlier situation whose relevance is not named in the query. The paper uses a second pass over neighborhood vectors to implement that behavior.

The PRD includes applicability views, optional conversational context, and analogy labels. Those are meaningful provisions. But [FR-03/04 and the recall design](15-high-level-prd.md#functional-requirements) can pass by finding a directly requested lesson and labeling it correctly.

The distinction matters: a model that assesses retrieved candidates cannot recover an association that never reached the candidate set. Deferring the situation space is acceptable only if another representation demonstrably supplies the required discovery behavior.

**Required revision:** require context-driven associative discovery during ordinary recall, within a separate small budget. Specify the behavior independently of whether it needs another space, a second pass, a learned projection, or a different candidate rule.

**Acceptance example:** a query concerns an unfamiliar project. Its current context shares a consequential dependency pattern with an older project, but names and subject vocabulary differ. The system should discover the older lesson, explain the applicability, and reject a superficially similar distractor.

This does not require a background agent to send unsolicited messages. The paper's resonance operates inside recall; useful associations can arrive in the returned pack without being explicitly requested.

### 3. Active forgetting disappeared between the report and the PRD

**High priority.** The paper requires declining priority for unused associations and a route for old knowledge to become useful again. [Forgetting](../WHITEPAPER.md#24-forgetting-is-a-feature), [decay and its floor](../WHITEPAPER.md#72-decay)

The [synthesis report](14-architecture-synthesis.md#introspection-becomes-operational-care-and-quality-improvement) explicitly describes reducing priority or precision while preserving recoverable evidence. The PRD does not turn that into a requirement. Ending completed intentions, correcting a false claim, and retaining historical records are different behaviors.

**Required revision:** define recoverable forgetting for retrieval salience and storage tiers. Preserve a way for a strong cue to recover a neglected memory. Do not make age reduce a source's truth status or delete an inconvenient correction.

**Acceptance example:** simulate disuse and corpus growth. Old low-utility material should consume fewer ordinary pack slots, while a targeted query still recovers its source under the defined recall budget.

The exact bell curve and numerical floor are implementation choices. The replacement must preserve reduced interference and recoverability, not copy graph-weight arithmetic.

### 4. Introspection does not explicitly close its learning loop

**Medium priority.** The PRD already requires autonomous checks, bounded repair, outcome measurements, and semantic review. It would be wrong to describe it as manual housekeeping or say introspection is absent.

The missing obligation is narrower. [The paper's decision engine](../WHITEPAPER.md#83-the-decision-engine) changes selection using historical effectiveness and protects neglected work from starvation. [Its learning stage](../WHITEPAPER.md#87-learning) carries outcomes into subsequent decisions.

The PRD's [introspection section](15-high-level-prd.md#introspection) records whether measurements improved. Its scheduling rule protects foreground recall from background work. Neither explicitly requires persistent outcome-aware maintenance selection or fairness among maintenance jobs.

**Required revision:** require operation history to affect future repair priority. Add bounded backoff for ineffective work and starvation protection for other eligible operations. Run on a cadence independent of user requests.

**Acceptance example:** one repair repeatedly fails to improve its metric while another useful repair waits. Under a sustainable offered workload, the second operation should run without manual intervention, including during an idle period.

This learning can use ordinary counters and scheduling rules. It does not require an autonomous training-policy model, so the PRD's deferral of that model should remain.

### 5. The acceptance gates could pass a reduced cognitive product

**High priority.** The [release gates](15-high-level-prd.md#evaluation-and-release-gates) rightly require longitudinal data, rare cases, analogies, and independent review. The concern is not that these topics are missing from the document.

The primary quality criterion remains supported-answer accuracy with an aggregate non-inferiority margin. A system can answer explicit historical questions well while failing to adapt to use, forgetting poorly, or missing useful associations. A latency check at 100,000 memories does not measure how quality changes on the way there.

**Required revision:** give the central cognitive behaviors their own release tests. Measure usage adaptation, old-memory reactivation, context-driven discovery, and outcome-guided maintenance separately from direct question answering.

Add quality measurements as relevant and confusable records accumulate. Keep query and token budgets comparable, and measure each retrieval view's added evidence. The paper's scale concern remains a requirement even though its specific 5,000-episode failure claim is not a demonstrated universal threshold.

## Additional requirements worth tightening

**Identity resolution.** The PRD preserves exact identity outside embeddings, which is necessary. Add how aliases for one person or project are reconciled without merging similar but distinct referents. Use reversible, evidence-backed identity decisions. [Paper 6.4-6.5](../WHITEPAPER.md#64-entity-extraction-and-canonicalization)

**Cognitive coverage.** Claims and summaries do not automatically preserve goals, plans, patterns, or preferences. Define which behaviors those records must support, without copying the entire graph node catalog. A plan and its rationale should remain individually retrievable after summarization. [Paper 6.7](../WHITEPAPER.md#67-cognitive-structure-extraction)

**Narrative use.** Summaries and source links are present. Require broad-period questions to benefit from multi-episode summaries while detail questions can recover the qualifying source. [Paper 6.10](../WHITEPAPER.md#610-narrative-compression)

**Retrieval rationale.** Source provenance explains where a claim came from. Retrieval rationale explains why it surfaced now. Require the latter to identify the contributing view or context cue without implying that its score measures truth. [Paper 5.7](../WHITEPAPER.md#57-memorypack-assembly)

**Stage isolation.** The PRD promises durable capture, retries, and visible partial coverage. Clarify that a failed optional representation does not repeatedly invalidate completed work or block unrelated reflection stages. [Paper 12](../WHITEPAPER.md#12-operational-guarantees)

## Changes that are justified

**Replacing the graph is authorized and architecturally valid to investigate.** Cross-session discovery does not require reproducing Neo4j, backbone nodes, or graph walks. Preserve the behavioral tests for connectivity and meaningful association.

**The retrieval model fits the paper's constructive recall objective.** Fixed candidate generation followed by model assessment is a reasonable starting mechanism. The gap is missing required behavior, not the absence of an open-ended agent.

**The local/hosted split does not violate the whitepaper.** The paper separates loops by latency, analytical depth, and stability. Hosting broad reflection elsewhere can satisfy those requirements. It does not relieve either loop of its responsibilities.

**Deferring engrams is consistent with the paper.** [Section 10](../WHITEPAPER.md#10-the-next-primitive-engrams) marks them designed but unbuilt. Deferring local fine-tuning and autonomous recipe learning is also defensible. Those deferrals must not accidentally defer ordinary plasticity and maintenance learning.

**Single-operator scope is a legitimate product choice.** It narrows the paper's multi-tenant deployment and policy API. The PRD should describe that scope honestly while preserving source isolation within it.

## Confirmed strengths

The PRD preserves durable experience capture, tool results, asynchronous reflection, bounded recall, source traceability, and safe retry behavior. These are central parts of the paper, not incidental infrastructure.

It is more explicit than the whitepaper about knowing-time versus event-time, stale-result publication, incompatible model/index versions, and migration gaps. Those additions preserve lessons from aion-local.

Its distinction between exposure, use, and verified usefulness improves the evidence available for adaptation. The adapter qualification and rollback requirements also respond correctly to the observed local-training regression.

The independent review, matched-content comparison, and refusal to treat synthetic pilots as release evidence address the paper's admitted evaluation gap. Keep them while adding the missing capability tests.

## Proposed PRD amendments

These are proposed additions, not changes already made to the audited PRD.

| Proposal | Requirement to add or strengthen | Release evidence |
| --- | --- | --- |
| A1 | Usage outcomes change retrieval priority through bounded, reversible updates, independently of model retraining | Controlled copies with the same sources and different usage feedback develop appropriately different recall |
| A2 | Ordinary recall can discover a useful prior situation from current context without naming that memory | Cross-topic association cases pass a separate discovery and precision gate |
| A3 | Low-use salience can decline without losing recoverability or changing evidence status | Disuse reduces interference; a strong later cue restores access |
| A4 | Introspection uses operation outcomes to change future selection and protects other work from starvation | Ineffective repairs lose priority; eligible useful work proceeds during idle and busy periods |
| A5 | Reflection preserves supported cognitive structures and stable referent identity | Plans, goals, reasons, preferences, and alias-sensitive cases remain correct across sessions and summaries |
| A6 | Packs explain why evidence surfaced as well as where it originated | Per-item view/context rationale and source lineage are independently inspectable |
| A7 | Release qualification covers adaptation, associative discovery, recoverability, maintenance learning, and quality under growth | Dedicated behavioral tests supplement answer accuracy and latency gates |

A1-A4 and A7 belong in the first release if it is presented as a replacement for the paper's active memory system. A narrower initial pilot can defer them, but should say that its capability scope is reduced.

The resulting direction remains multiple vector spaces, language-model recall assessment, capable reflection, and measured introspection. The needed revision is to require the memory dynamics that make those components an active cognitive system.

## Audit record

The audited source files were unchanged during this evaluation:

- `WHITEPAPER.md` SHA-256: `e9aa2c1db4a60b9e815a6fe26e238d256cd1f281f203112d44cb10166ddd7535`.
- `research/15-high-level-prd.md` SHA-256: `de3d36f3d45d8f4bea22eacfceb20215c2eaeba06b108bc0a2a51d3a751faf7c`.

The traceability judgments above are manual document analysis. No new inference experiment or implementation benchmark was run for this review.
