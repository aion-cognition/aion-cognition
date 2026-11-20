# Aion high-level product requirements

September 27, 2026. Draft product direction, derived from the [architecture synthesis](14-architecture-synthesis.md).

## Product intent

Aion gives a long-lived AI agent useful memory across sessions. It preserves experience, learns from it in the background, and returns relevant context with enough evidence to distinguish facts from interpretations.

The new version uses exact local records and multiple vector spaces in place of a general semantic graph. A language model assesses retrieved evidence. Capable background models perform reflection and strategic quality review while local software handles capture, indexing, and routine maintenance.

The initial user is a single operator working with coding and research agents across sessions and workspaces. The consuming agent needs a compact memory pack; the operator needs understandable history, corrections, processing status, and cost controls.

## Product goals

| Goal | User-visible result |
| --- | --- |
| Preserve continuity | A new session can recover prior decisions, their reasons, preferences, and unfinished work |
| Retrieve useful context | Recall identifies both direct evidence and clearly labeled applicable lessons |
| Maintain trustworthy history | Corrections change current answers without pretending the earlier account never existed |
| Reduce operating complexity | Ordinary operation does not require a semantic graph database |
| Use models where they help | A retrieval model interprets evidence; stronger background models handle broader reasoning |
| Improve measurably | A new representation or specialist earns deployment through demonstrated benefit and retained capabilities |

The architecture may become more local over time. Full local equivalence for reflection and introspection is not a launch promise.

## First-release scope

Include durable experience capture, content and applicability views, model-assisted recall, hosted semantic reflection, local operational maintenance, and scheduled semantic audits. Preserve source inspection, historical reads, corrections, and visible degraded states.

The first release uses bounded retrieval followed by evidence assessment. Multiple distinct model roles are supported, but do not require an independent model instance for every role.

Later candidates include situation and role-sensitive spaces, local specialist adapters, recurring situation prototypes, and trained retrieval controllers. Each enters through a measured comparison with the existing configuration.

Exclude a general property graph, graph spreading activation, an open-ended retrieval agent, autonomous training-policy evolution, and training a foundation model. Unvalidated local generation must not silently replace stronger reflection.

## Principal user journeys

### Remember an experience

The agent submits conversation, observations, and tool results. Aion acknowledges only after durable capture. Raw experience becomes searchable as local indexing completes; the agent can see whether deeper interpretation is pending.

### Recall a decision or lesson

The agent supplies a question and optional current context. Aion returns a bounded pack containing useful evidence, its source, and its status. Applicable analogies and unresolved claims remain distinguishable from direct support.

### Correct prior knowledge

The operator or agent supplies a correction with its evidence. Aion preserves the earlier record and the correction. Once accepted, the correction affects current recall and invalidates dependent interpretations that need regeneration.

### Work with limited connectivity

Existing recall and durable capture continue where local dependencies are available. Hosted semantic work waits visibly. The agent can distinguish an empty result from an unavailable capability or incomplete processing.

### Review health and improvement

The operator sees pending work, coverage gaps, recent failures, model changes, and spending. A proposed specialist update includes its measured gains and regressions. An unsuccessful update leaves the active version in place.

## Functional requirements

| ID | Requirement | Observable acceptance |
| --- | --- | --- |
| FR-01 | Preserve the exact captured experience, authorship, tool context, scope, and relevant times | A returned memory can be traced to the captured source and its revision |
| FR-02 | Acknowledge capture after durable storage; run semantic interpretation asynchronously | A hosted-model outage does not lose accepted input or block acknowledgment |
| FR-03 | Provide content and applicability retrieval views for eligible interpreted memories | Both views retrieve candidates in tests that expose their distinct value; pending views are visible |
| FR-04 | Use a language model to assess evidence on the healthy recall path | The pack separates supported facts, historical statements, analogies, unresolved evidence, and abstention |
| FR-05 | Bound candidate discovery, source expansion, model output, and final pack size | Every recall finishes or returns an explicit degradation within its configured deadline |
| FR-06 | Preserve enough source context for assessment and exact IDs for output validation | Unknown or out-of-scope IDs cannot enter the pack; source copies do not count as independent witnesses |
| FR-07 | Support both when information applied and when Aion knew it | Historical tests cannot use later corrections, summaries, or representations to answer an earlier knowledge-time query |
| FR-08 | Publish source-backed reflection outputs with their type, interpretation status, and derivation history | Review can identify the source and model responsible for a claim, lesson, view, or summary |
| FR-09 | Reconsider related memories across sessions and maintain summaries and open intentions | New experience can update a prior interpretation; completed or expired intentions stop triggering as current work |
| FR-10 | Distinguish explicit correction from ambiguous conflict | An ambiguous newer statement does not automatically erase an older claim or a different attribute of the same subject |
| FR-11 | Detect and repair missing or stale representations, interrupted work, and incompatible indexes | Crash/retry tests recover without duplicate logical effects or silent gaps |
| FR-12 | Inspect recall and reflection quality using reviewed samples, including misses and rejected candidates | Reports distinguish interpretation errors, retrieval misses, processing gaps, and unavailable measurements |
| FR-13 | Make model routes, hosted data handling, and cost limits explicit | The operator can determine which role ran where, what source material was eligible to leave, and why work is waiting |
| FR-14 | Preserve compatibility with the agent's memory workflow | Recall, reflection/capture, source search, and source reading have documented contracts; existing hooks can be adapted without changing their purpose |

Exact identifiers and intention deadlines may use deterministic lookups. Source, correction, and summary references remain ordinary records. These mechanisms do not require a semantic graph for candidate discovery.

## Responsibilities of each loop

### Recall

Search content and applicability views under a shared budget. Merge candidates, check scope and historical eligibility, load relevant source context, and ask the assessor to select evidence. Validate the returned IDs and statuses before delivering the pack.

A qualified local language model is the intended default. The tested 4B model is a candidate, not a selected production dependency. If no local candidate passes the release gates, keep the system in pilot or use an explicitly configured hosted assessor.

The initial recall path does not let the assessor create durable beliefs or alter source records. Proposed corrections or useful feedback become inputs to background processing.

### Reflection

Run local preparation first: redact according to policy, preserve source boundaries, create chunks, and generate content embeddings. Process deeper interpretation with the qualified hosted model.

Publish attributed claims, decisions with reasons, applicability descriptions, summaries, and unresolved questions as needed. Situation descriptions and cross-session lessons enter with their sources and exceptions. Local candidates may draft work later, but only after their task-specific quality has been established.

Validate source references and recheck source revisions before publication. A result computed from changed evidence must be reconsidered. A change to a source must make affected current interpretations stale before their regeneration completes.

### Introspection

Run local health checks for capture coverage, processing lag, representation completeness, summary freshness, and model/index compatibility. Execute bounded, repeatable repairs and record whether their intended measurement improved.

Use a capable hosted model for periodic semantic audits and strategic review of failure patterns. Its proposals must name supporting examples, the operation to try, and an outcome to measure. Routine repairs do not wait for that model.

A semantic audit may queue re-reflection, propose a new view, or nominate specialist training. It must not promote its own generated interpretation into established evidence without the normal publication checks.

## Model policy

| Role | Initial execution | Required qualification |
| --- | --- | --- |
| Embeddings | Local | Candidate recall, stability, and versioned compatibility |
| Recall assessment | Local by preference; explicit hosted configuration permitted | Source selection, attribution, time, analogy, abstention, and latency |
| Broad reflection | Hosted | Faithful extraction, qualification retention, source support, and correction handling |
| Operational introspection | Local software | Deterministic invariants, fault recovery, and bounded repair behavior |
| Semantic introspection | Hosted | Useful diagnosis on reviewed failures and measurable benefit from resulting actions |
| Future local specialist | Local, initially evaluated without affecting served results | Its own task improves and required neighboring capabilities remain acceptable |

The current aion-local hosted route is the starting reference for background work. Revalidate it for the new reflection artifacts and audit tasks. A different model can replace it based on results; the PRD does not pin a vendor as part of memory's data model.

Provider access does not make a judgment correct. Important belief changes require corroborating source evidence and, where appropriate, a separate review that does not inherit the first judgment's conclusion.

## Degradation and continuity

| Condition | Required behavior |
| --- | --- |
| Hosted inference unavailable, disallowed, or over budget | Preserve capture and available recall; queue semantic work and show its age |
| Local assessor unavailable or invalid output | Use only an explicitly configured fallback; otherwise return a marked source-retrieval result or a typed failure |
| A view has not been built | Search available views and disclose reduced coverage |
| An index is unavailable or inconsistent | Use a supported exact-read path where possible; otherwise report the affected capability as unavailable |
| Source changes during interpretation | Do not publish the obsolete result as current; reconsider it against the new revision |
| Training or replacement index fails | Retain the active compatible model/index version |

A marked source-retrieval result is a degraded mode, not a successful model-assessed pack. The release-quality measurements must count those states separately.

## Data and operational requirements

Canonical records must be sufficient to rebuild derived views and indexes. An index is a replaceable search aid, not the only copy of a memory. Every derived artifact records its source revisions and the model or procedure that produced it.

Publish compatible versions of models, representation recipes, and indexes together. Queries must not silently mix incompatible vector spaces. Compression changes must be evaluated against a higher-precision reference before becoming active.

Enforce source scope before candidate discovery and again at delivery. Redaction and configured hosted-data restrictions apply before any external model call. Preserve exact identity, timestamps, and provenance outside embeddings.

Schedule background work so it does not starve foreground recall. Retry idempotently, expose exhausted work, and account for in-flight spending before dispatch. A budget limit must defer eligible work instead of creating an unbounded retry loop.

## Evaluation and release gates

Use both a matched-content retrieval comparison and a complete-pipeline comparison with current aion-local. The former isolates the retrieval architecture; the latter also measures what reflection created or lost.

Use independently reviewed longitudinal episodes, source-family-disjoint splits, and chronological replay. Include roles, contradictions, corrections, rare memories, analogies, missing information, and open intentions. Synthetic fixtures remain useful for fault isolation but cannot qualify the product alone.

| Gate | Initial criterion |
| --- | --- |
| Correctness invariants | No failures in scope isolation, exact source identity, historical leakage, durable acknowledgment, or idempotent recovery fixtures |
| Recall quality | Supported-answer accuracy is non-inferior to the agreed aion-local baseline; provisional margin is two percentage points with session-clustered uncertainty reported |
| Difficult categories | Attribution, correction, historical, and abstention results pass separate review; aggregate gains cannot hide a severe regression |
| Reflection quality | New memory artifacts meet the hosted reference on source support and retained qualifications under independent review |
| Semantic maintenance | Proposed interventions produce measured benefit without violating correctness or retention gates |
| Operational value | Demonstrate reduced operating complexity and a measured cost or latency benefit; report total background and reindex costs |

The margin is a draft criterion, not an achieved result. Establish sample sizes and scoring rules before the qualifying run. The existing 12-case controller test and template-based adapter results do not meet these gates.

### Provisional performance targets

For planning, target capture acknowledgment at p95 under 250 ms after the full payload arrives. Target ordinary warm recall at p95 under 3 seconds with a 5-second deadline.

Qualify those targets on the intended local hardware, with 100,000 indexed memory units, a 4,000-token maximum pack, and background work active. Fix candidate and source-input budgets for the run. These are product targets to validate, not extrapolations from the tiny prototypes.

Measure durable capture latency, raw-search availability, and semantic-publication lag separately. Set the acceptable background lag and daily spending ceiling from pilot workload measurements. Low query latency must not conceal an ever-growing reflection backlog.

## Local learning and later releases

The first release records the evidence needed for learning: candidate sets, selected sources, execution outcomes, explicit feedback, and reviewed errors. Display, reported use, and verified usefulness remain different events.

Train candidate specialists offline with source-aware replay. Evaluate transfer and per-skill retention, then publish or reject a version. The current experimental adapter is not an initial production assessor because it failed every approver-role case in its template test.

Only after fixed training recipes reliably help should introspection learn which data or recipe to choose. Autonomous evolution of the training policy remains outside the first release.

## Delivery sequence

| Stage | Deliverable | Exit evidence |
| --- | --- | --- |
| 1. Evidence baseline | Agreed longitudinal evaluation corpus and current-system measurements | Independent labels, preserved source lineage, and documented costs |
| 2. Graph-free foundation | Durable source store, content/applicability indexes, hosted reflection | Source traceability, raw availability, replay, corrections, and historical tests |
| 3. Model-assisted recall | Bounded retrieval and qualified assessor | Quality and latency gates against fixed and current-system baselines |
| 4. Maintained pilot | Operational repair, semantic audits, spending and lag visibility | Sustained workload, failure recovery, and auditable intervention outcomes |
| 5. Specialist learning | Candidate local adapters and additional spaces | Transfer, retention, and cost gains for the particular role |

## Transition from aion-local

Start from an isolated, consistent export. Preserve raw experience, source ownership, accepted corrections, interpretation status, open intentions, and historical coverage bounds. Import usage history separately from evidence about what is true.

Re-extracting raw transcripts does not guarantee recovery of every earlier interpretation or decision. Map preserved state explicitly and report unsupported historical coverage. The new system must not manufacture a continuous history where the export cannot establish one.

Run both systems on the same queries before switching served recall. Comparison reads must not reinforce the running system merely because the evaluation asked a question. Retain a rollback path until the new system meets the agreed gates.

## Open decisions

- Which local assessor and hosted background model pass the release corpus?
- What background freshness and spending targets fit the real workload?
- Does the first additional space earn its cost through better situations or better role-sensitive retrieval?
- What exact-record and index implementation gives the best recovery and local operating behavior?
- Which existing aion-local history can be imported with verified equivalence?

These choices require measurements or implementation design. They do not change the selected direction: multiple vector spaces, a model during recall, and capable asynchronous reflection supported by measured introspection.
