# Aion architecture synthesis

September 27, 2026. Directional recommendation based on the whitepaper, aion-local, and this research series.

## Recommended direction

**Build Aion around exact experience records, several vector spaces, and language models with distinct responsibilities.** Preserve recall, reflection, and introspection. Replace the general semantic graph with representations designed for different kinds of remembering.

Put a language model on the retrieval path to judge evidence and assemble useful context. Start with bounded searches and one assessment pass. Keep capable hosted models responsible for broad reflection and strategic introspection until local specialists meet the same quality standard.

This follows Ryan's stated preferences for multiple vector spaces and a model during retrieval. The division between local and hosted work is the recommendation from the evidence. A fully local system with equivalent judgment is a longer-term objective, not an established capability.

## The system we are converging on

Aion keeps the original experience: what was said, who said it, what tools returned, and when it happened. It also keeps later interpretations, their sources, and their revisions. These records are the authority for remembered facts.

Each useful memory can have several searchable representations. They make the same experience discoverable for different reasons:

| Space | The question it helps answer | Example |
| --- | --- | --- |
| Content | What happened or was decided? | The configuration restore failed during a migration |
| Applicability | When would this memory help? | Before a change that requires a reliable rollback |
| Situation | What earlier situation had similar constraints? | A change depended on a recovery step nobody had rehearsed |
| Roles and relationships | Who did what, and what depended on what? | The reviewer approved the author's deployment |

Content and applicability are the first release's required views. Situation and role-sensitive spaces are the next candidates, introduced only when they add useful evidence. Summaries can have the same views, with explicit links to their source records.

For the first version, different text views may share one embedding model. That is what the executed two-view experiment tested. Independently trained embedding spaces are a later improvement to test, not a capability those results already establish.

Chunk experience at meaningful boundaries: keep a decision with its reason, and a claim with its speaker and qualification. Smaller, compressed vectors can reduce the cost of keeping several views. Retain exact source text, and validate compression against the uncompressed retrieval reference before adopting it.

The architecture has no required property-graph database or spreading-activation engine. It still stores exact source IDs, correction references, summary membership, and identity records. These references preserve history and evidence; they do not become a general network of inferred associations.

```mermaid
flowchart TD
  E[Conversations and tool results] --> C[Durable local capture]
  C --> S[Exact source and memory records]
  S --> R[Reflection]
  R --> V[Content and applicability views]
  R --> M[Claims, lessons, summaries, and open questions]
  M --> S
  V --> I[Local vector indexes]
  Q[Query and current context] --> D[Bounded searches]
  I --> D
  D --> A[Language-model evidence assessment]
  S --> A
  A --> P[MemoryPack with sources and limitations]
  S --> H[Introspection]
  P --> H
  I --> H
  H --> R
  H --> T[Measured repairs and specialist training]
```

## Recall becomes evidence selection

Recall begins with the query, the available conversational context, and any requested historical view. It searches the relevant vector indexes, combines candidates, and loads enough source context to interpret them.

A local language model then selects useful evidence. It distinguishes current information, historical information, analogous lessons, unresolved conflicts, and missing information. Exact record checks enforce source identity, access scope, and valid revisions before and after assessment.

The initial design uses fixed search budgets followed by a bounded assessment. The model is central: it reads what candidates mean together and decides what belongs in the pack. It does not need to manage an open-ended sequence of tool calls to provide that value.

In the latest prototype, fixed two-view retrieval with a 4B assessor passed 11/12 cases. The model-directed retrieval loop passed 7/12 and used more calls. The earlier two-view comparison was less favorable, so this supports a starting configuration rather than a universal advantage. [Prototype evidence](13-bounded-recall-prototype.md)

Multiple spaces help by preserving different distinctions. A model can recognize that a topical match concerns the wrong person, while a less similar event contains the useful lesson. Agreement between views increases retrieval evidence, but several views of one source never become independent confirmation.

Return useful context with concise source references. A qualified or empty result is acceptable when the evidence is insufficient. A failed model or unavailable index must be reported as degradation, not disguised as a successful search that found nothing.

A trained controller can later choose additional searches or source reads. It must beat the fixed baseline on quality at a justified cost. The current controller experiment has not earned that responsibility.

## Reflection makes experience useful later

Reflection remains asynchronous. Its job is to turn raw experience into faithful, reusable memory. Removing the graph changes its output and reduces bookkeeping; it does not remove the need to understand what happened.

The new reflection process has a fast preparation path and a deeper interpretation path.

### Immediate local preparation

Capture the experience durably, redact according to policy, retain speaker and tool boundaries, and queue processing. Create source-bounded chunks and content embeddings locally. Make those raw records searchable while interpretation is pending.

Do not discard an episode because a small model predicts low importance. A record can become useful for a question nobody anticipated when it was captured. Deduplication must preserve whether repeated text came from one source or independent observations.

### Deliberate interpretation

A capable model reads the relevant source context and produces:

- Attributed claims, decisions, reasons, and explicit exceptions.
- Lessons and their limits, labeled as interpretations where appropriate.
- Applicability descriptions that explain when a memory might help.
- Situation descriptions that preserve roles, constraints, and outcomes.
- Summaries with exact source membership.
- Open intentions, unresolved questions, and candidate contradictions.

These are related outputs and can share a bounded interpretation pass. A complex episode may require follow-up work; the design should not force every source through every possible model call.

Before publication, the system checks source IDs, source spans, allowed output fields, and the revisions the model read. Unsupported or ambiguous interpretations remain unresolved. A model's confidence alone cannot establish that a claim is true or that another claim should be retired.

An accepted interpretation receives its own version and searchable views. Later corrections invalidate affected interpretations and summaries, then queue their regeneration. The original account remains available for historical questions, subject to the applicable retention policy.

### A concrete example

An early incident message says a cache might have caused an outage. The final investigation identifies a broken DNS record and rejects the cache explanation.

Reflection keeps both source statements with their authors and times. It records the established finding separately from the earlier hypothesis. It may derive an applicability description about checking name resolution, but that description remains tied to this evidence and its limits.

Recall can then answer both "what caused the outage?" and "what did we suspect before the investigation?" A vector score does not decide which statement answers which question. The records and the assessor do.

### Consolidation over time

Reflection also compares related episodes across sessions. It can recognize a repeated failure mode, update a standing preference, or produce a summary of a longer effort. Those conclusions require distinct sources, preserved exceptions, and a record of what supports the generalization.

Repeated situations can eventually become reusable prototypes. They should retain representative episodes and counterexamples. This provides a route toward the whitepaper's engrams without requiring a semantic graph.

## Introspection becomes operational care and quality improvement

Introspection asks whether memory is complete, useful, and trustworthy. It is not synonymous with an LLM running continuously. Most routine observation and repair should be ordinary local software.

| Responsibility | Example signal | Response |
| --- | --- | --- |
| Capture and processing health | Captured episodes lack published embeddings | Retry the missing work with its existing identity |
| Index health | An index uses the wrong encoder or misses record revisions | Rebuild or repair that index; report incomplete coverage |
| Interpretation freshness | A summary depends on a corrected source | Withdraw its current interpretation and regenerate it |
| Recall quality | Reviewed packs repeatedly contain the wrong participant | Collect representative failures for semantic review |
| Useful coverage | Known relevant evidence is absent from candidates | Test another view, chunking rule, or retrieval budget |
| Learning quality | An adapter improves abstention but harms role identification | Reject promotion for the general role; preserve the prior model |

The first three rows are largely measurable and actionable without a language model. Quality judgments in the remaining rows need labeled examples or reviewed samples. Missing measurements must remain unknown; they cannot count as evidence that the system is healthy.

A stronger background model periodically examines failure packets, source samples, and measured trends. It can propose a repair, a better representation, a new test, or specialist training. Local workers execute only defined operations, record their effects, and stop repeating work that does not help.

The old graph-specific jobs disappear: repairing structural backbones, balancing association weights, and creating graph bridges. New jobs maintain representation coverage, summary accuracy, model calibration, and index/model compatibility.

Forgetting becomes a retrieval and storage policy. Reduce the priority or precision of rarely useful representations while preserving recoverable evidence. Exact due dates and open intentions need explicit scheduling; similarity cannot guarantee that a deadline surfaces.

## The local-inference limitation still matters

**Yes, the earlier limitation should carry forward for broad semantic reflection and introspection.** There is no evidence that replacing graph storage makes a small model reliable at these tasks.

Ryan's operating experience supplies the original constraint. The current implementation confirms its architectural consequence: all generation roles use the configured hosted model, while embeddings remain local. Without access, generation becomes unavailable rather than silently switching to a local chat model. [Routing implementation](../../aion-local/packages/core/src/infrastructure/providers/routing.ts)

The September 13 routing change, commit `1a354a911a4d9379c80ac35ea35029cdbdf55e89`, explicitly removed the local chat route. The checked code also records earlier Qwen3-8B calls taking 10-44 seconds with occasional non-returns. That is a historical observation in the harness, not a fresh comparison run. [Harness note](../../aion-local/packages/core/src/reflection/test-support/quality-harness/provider-extractor.ts)

Current introspection already separates deterministic observation and selection from a model-guided strategic tier. Its maintenance operations use the reflection provider. The proposed design preserves that division while changing what the operations maintain. [Current maintenance design](../../aion-local/docs/architecture.md#maintenance-path-the-introspection-loop)

Our research does not overturn those lessons. The successful retrieval probes began with authored source records and applicability descriptions. They did not test whether a local model could reliably extract those records from messy sessions or audit the resulting memory.

A retrieval assessor compares a bounded set of prepared evidence. Reflection must decide what an unstructured experience means and which interpretations should persist. Those errors can then affect many later recalls. The difference in responsibility explains why a local retrieval model can help while local reflection remains inadequate.

The local adapter trial is further evidence for caution about broad responsibility. It improved template-test results from 15/72 to 43/72, but role identification fell from 2/12 to 0/12. Transfer results changed only from 8/26 to 9/26. [Local training evidence](12-local-adapter-trial.md)

This is a limit of the tested models, task definitions, and training, not proof that local models can never do the work. Narrower tasks give specialization a plausible path. Each task must qualify independently.

## The practical solution

Use different compute for different responsibilities from the first release.

| Responsibility | Initial owner | Later local opportunity |
| --- | --- | --- |
| Capture, exact records, embeddings, index repair | Local software and embedding model | Already local |
| Bounded retrieval assessment | Qualified local language model | Improve through task-specific tuning |
| Broad reflection and consolidation | Capable hosted model | Move measured subtasks to local specialists |
| Routine introspection | Local metrics and deterministic workers | Already local |
| Semantic audits and strategic introspection | Capable hosted model | Distill narrow diagnostic or classification tasks |
| Specialist training and replay | Local training jobs with independent evaluation | Learn which data and recipes help, after fixed recipes work |

Start background inference from the hosted configuration that aion-local already uses, then revalidate it for the new outputs. The inspected implementation names `claude-haiku-4-5`. This is a baseline to compare, not a claim that it is optimal or sufficient for every judgment.

Start with one local assessor, one capable background provider shared by reflection and semantic introspection, and the local embedder. Additional specialist models must earn their operating cost. The distinction between model roles does not require a separate service or separate base weights for each role.

The actual boundary is demonstrated capability, not network location. A sufficiently capable self-hosted model could perform the background role if it passes the same tests. On the present evidence, a hosted provider is the practical starting choice.

The local recall model must also qualify on the release corpus. If it cannot, retain the pilot or use an explicitly configured hosted assessor. A small synthetic success is not a reason to silently lower the quality requirement.

Higher-consequence interpretations, such as deciding that a statement is superseded, need stronger evidence checks and review. Even the hosted judge in aion-local did not earn automatic trust: its design moved beyond a confidence threshold to a separate opposing review. [Correction design](../../aion-local/docs/architecture.md#bitemporal-model)

Local-first here describes ownership of storage and the ordinary recall path. Selected source excerpts leave the machine for hosted background work when policy permits. That boundary must be visible and configurable.

If hosted work is unavailable, over budget, or disallowed for a source, capture and existing recall continue. New semantic work stays pending. An offline system can still retrieve raw experience, but it must not claim that delayed reflection has completed.

Control cost by processing changes, deduplicating work, grouping nonurgent tasks, and sending the relevant evidence rather than the whole archive. Provider batching is useful for work that can tolerate delay; it must not delay urgent corrections. [Batch-processing documentation](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

Keep explicit spending ceilings and account for failed, stale, and retried work. Multiple views add embedding and maintenance cost. We have not measured the new architecture's total operating cost against aion-local.

## Self-improvement has a bounded place

Reflection supplies source-backed examples. Introspection finds recurring failures. A stronger model or reviewed process helps label the difficult cases, and local training produces a candidate specialist.

Evaluate that candidate on new source families, different wording, rare topics, and old capabilities. Publish a version only if it meets its role's criteria. Preserve a compatible previous model and index configuration for rollback.

Model-generated labels remain fallible. Generated paraphrases of one observation do not become many independent training examples for confidence purposes. The model proposing an update must not define the test that decides whether the update succeeded.

The RSI-style extension is learning which examples and fixed training recipes improve the specialists. It comes after reliable evaluation and repeatable local updates. Research such as SEAL motivates that direction while also documenting forgetting and expensive nested evaluation. [SEAL](https://arxiv.org/html/2506.10943v2)

## Directional decisions

| Decision | Direction |
| --- | --- |
| Primary memory architecture | Exact local records with multiple vector spaces; no general semantic graph dependency |
| Initial retrieval | Fixed bounded candidate searches plus a language-model assessor |
| Initial vector views | Content and applicability; expand through evidence of additional value |
| Reflection | Local preparation, capable background interpretation, versioned publication |
| Introspection | Local operational checks plus periodic capable semantic review |
| Local training | Role-specific experiments with retention and transfer gates |
| Adaptive controller | Deferred until trained behavior beats the fixed baseline |
| Fully local semantic autonomy | Long-term research objective; not an initial product promise |

The principal unresolved question is whether this simpler retrieval architecture preserves Aion's value on real longitudinal experience. The next build should answer that through matched replay and parallel observation before replacing the running system. The following [high-level PRD](15-high-level-prd.md) defines that build.
