# Multiple models converging on relevance

**Build a learned memory system whose specialists ask different questions about the same evidence.** Several vector spaces generate candidates. Small models interpret disagreements, choose the next retrieval action, and assemble supported context.

Ryan's follow-up removes vector-only storage as a constraint. This proposal keeps exact records and permits graph operations where they earn their cost. Its defining feature is learned coordination across representations and evidence operations.

The hypothesis has two parts:

- Complementary representations make some distinctions easier for a small model to learn.
- A small controller can discover which representation or source operation resolves the uncertainty that remains.

Neither follows from adding indexes alone. The spaces need useful distinctions, and the controller needs supervision that teaches their use.

## Different spaces should disagree for a reason

| Space | Positive pair for training | Hard negative | Desired invariance |
| --- | --- | --- | --- |
| Topic and identity | A query and evidence about its named incident | A similar incident with a different ID | Paraphrases, while preserving identity |
| Situation | Experiences with the same relevant constraints | Same vocabulary but a different dependency structure | Project names and incidental wording |
| Role and relation | A question and the matching subject-action-object event | Reversed roles or a negated action | Wording, while preserving participant roles |
| Procedure and outcome | A task and a lesson that helped a verified outcome | A familiar procedure that failed under this constraint | Surface domain, when the procedure transfers |
| Personal utility | A query and a memory judged useful for this user | Popular memory that contributed nothing | Generic corpus popularity |

Time, scope, and source authority remain exact inputs. A temporal embedding can discover date-related evidence; it cannot decide what was known at a particular timestamp.

Begin with separate text views through the current encoder. Then compare trained projection heads against separately adapted encoders. [Multi-View Document Representation Learning](https://aclanthology.org/2022.acl-long.414/) is direct precedent for learned document views and explicitly addresses view collapse.

An instruction-aware encoder is another route to task-sensitive representations. [INSTRUCTOR](https://arxiv.org/abs/2212.09741) studies instruction-conditioned embeddings. Prompting one model differently still needs evaluation: different instructions do not guarantee complementary errors.

## The useful geometry

For memory `m`, store one vector `z_s(m)` for each space `s`. Encode a query into the corresponding `z_s(q)` and compute `u_s(q,m)` within that space.

The controller sees a feature vector:

```text
f(q,m) = [per-space scores and ranks,
          score margins and missing-view masks,
          query intent features,
          exact identity/time/source features,
          pair-model outputs,
          measured retrieval cost]
```

It compares scores and evidence from different spaces. It does not average coordinates from incompatible encoders.

A first model can learn query-dependent weights:

`a(q) = softmax(W h(q) + b)`

`score(q,m) = sum_s a_s(q) u_s(q,m)`

This permits a planning question and a historical lookup to weight the same candidate differently. A single fixed weight vector cannot express that distinction.

Weighted sums still allow one strong match to compensate for a fatal mismatch. Some questions require an intersection: the right subject **and** the right event. Use an eligibility rule for exact constraints, or a trained interaction model for uncertain semantic constraints.

For uncertain constraints, add pairwise features, minimum scores, or a small nonlinear ranker. A product of expert probabilities is another option, but needs calibrated outputs and a dependence model. Several views of one source are correlated measurements, not independent witnesses.

More spaces help when they add conditional information about relevance after the existing spaces are known. Measure that through held-out ablations and unique relevant candidates. Forcing every head to be orthogonal can destroy useful shared information.

## Small models with distinct jobs

Logical specialists need not each load an independent language model. Share a frozen encoder where it works, and keep separately trained heads and checkpoints.

| Specialist | Input and output | Initial implementation | Supervision |
| --- | --- | --- | --- |
| Query interpreter | Query/context to task probabilities, entities, and constraints | Encoder plus small classification heads | Labeled intent and source-bound spans |
| Retrieval specialists | Query to candidates in each space | Frozen embeddings, then task-specific projection heads | Query-positive-negative triples |
| Evidence assessor | Query, candidate, source excerpt to relevance and support estimates | One compact pair encoder with several heads | Attributed support, role, and contradiction examples |
| Controller | Current evidence state to the next action or stop | Small MLP; later a set-based model | Replay outcomes and action costs |
| Consolidator | Episode to source-backed records and candidate views | Existing generation path; later a local 1-3B model with adapters | Source-checked extraction and view examples |
| Training scheduler | Failure profile to a bounded training recipe | Initially fixed rules; later a contextual bandit | Held-out gain minus regression and training cost |

This table describes one implementation using mostly discriminative models. A small language model can also own the controller and evidence-assessment roles. The [LM-centered alternative](11-language-model-core.md) is a core candidate, not merely an extraction fallback.

Compare a shared embedder plus small heads against a language-model coordinator and specialized language-model roles. Preserve the same evidence operations and evaluation set so the comparison measures capability as well as cost.

The evidence assessor estimates support. Exact provenance decides whether that support is an attributed assertion, an observation, or a confirmed result. A model's certainty does not rewrite those categories.

## A concrete recall

Question: "We are replacing our identity provider next week. What have we learned that should affect the recovery plan?"

The content space finds earlier identity work. The situation space finds a database migration whose restore failed. The procedure space finds a successful rollback rehearsal and its network limitation.

These results disagree usefully. The controller asks the evidence assessor whether each lesson applies to recovery, then expands the original incident sources. It may find that the tested backup covered data but omitted network configuration.

The final pack can include a relevant analogy with that limitation. It does not claim that a previous database incident proves what will happen to this identity migration.

Contrast a current-policy query. A strong topical match to an old policy should trigger a version lookup. That exact lookup can resolve a dispute that another embedding search would merely restate.

This is where a modest graph can help. Follow explicit supersession, membership, or source links when that is the next useful operation. Learn when to use the operation; do not require every query to traverse a general association graph.

## Convergence as evidence acquisition

Treat recall as a short sequence of bounded decisions:

```mermaid
flowchart TD
  Q[Query and context] --> I[Query interpreter]
  I --> R[Search selected spaces]
  R --> C[Candidate evidence state]
  C --> A[Small evidence assessor]
  A --> D[Controller]
  D -->|Missing evidence| N[Search another space or expand a source]
  N --> C
  D -->|Enough support| P[Pack supported context]
  D -->|Budget spent or unresolved| U[Return qualified or empty result]
```

State includes the original query, candidates, unresolved constraints, source-family coverage, attempted actions, and remaining budget. Preserve the original query when making expansions so retrieved material cannot replace the task.

Available actions might be `search_situation`, `search_relation`, `exact_identifier_lookup`, `load_source`, `follow_supersession`, `rerank`, or `stop`. Each has a recorded cost and a maximum execution count.

A proposed action value is:

`V(action | state) = expected supported-answer gain - latency cost - token cost`

Train that estimate from controlled replay in which alternative actions can be evaluated. Outcome improvement matters more than confidence growth. A redundant search can make models more confident without adding evidence.

[EDDI](https://arxiv.org/abs/1809.11142) provides a research analogy for acquiring valuable missing information. It does not demonstrate this retrieval controller. A [Set Transformer](https://arxiv.org/abs/1810.00825) is a later candidate for processing an unordered set of candidate features.

An initial stop policy can require resolved mandatory constraints, adequate source support, and no valuable untried action within the budget. Add an explicit unresolved stop. Learned estimates remain fallible.

Stable rankings or a repeated latent vector do not establish correct relevance. Iteration can converge on a wrong interpretation, and changing candidate sets prevents a simple global convergence guarantee. Evaluate supported answers, useful evidence added per step, oscillation, and wrong early stops.

## Candidate discovery can defeat an excellent combiner

A memory can rank moderately in every space while satisfying their intersection better than every extreme neighbor. The union of very short per-space lists can omit it entirely.

Possible remedies:

- Increase per-space depth when the controller detects unresolved conjunctions.
- Rerank a broad union and reserve candidates from underused spaces.
- Train a joint candidate-generation space using labels from the stronger combiner.
- Store a concatenated block representation for compatible query-weighted inner-product search.

For the last option, concatenating normalized per-space vectors and weighting query blocks implements a weighted sum of their dot products. It remains a linear score; nonlinear evidence checks still need reranking. Keep the component-space versions in the combined index manifest.

The [new simulation](10-multispace-experiment.md) isolates this omission problem. It is one reason to learn both candidate discovery and candidate assessment.

## Train the jobs before the whole system

Start with labeled specialist tasks, then distill a slower pipeline's successful decisions. A final correct answer gives weak credit assignment: it does not identify which query interpretation or retrieval action helped.

Use separate losses initially:

| Model | Initial objective | Error it should learn |
| --- | --- | --- |
| Space encoder | Contrastive positive versus hard-negative ranking | Same topic, wrong relation or context |
| Query interpreter | Multi-label task and constraint prediction | Historical versus current, direct fact versus analogy |
| Evidence assessor | Supervised relevance/support/role classification | Plausible passage without required evidence |
| Controller | Imitation of the best bounded replay action | Searching the wrong place or stopping too early |

Only then compare joint optimization. Freeze other components while adapting one so a regression has an identifiable cause. Shared representations can reduce memory use while increasing interference between tasks.

An attractive extension is to let the system propose a new specialist when recurring failures resist the existing ones. That proposal must beat a simpler feature, prompt, or rule at equal cost. Otherwise the system accumulates models the way an unmaintained memory accumulates redundant records.
