# Candidate architectures

Start with several vector views over exact records. Add a learned controller only after measuring which views earn their cost. Situation prototypes offer the most interesting extension beyond the whitepaper.

## The meaning of vector only

| Interpretation | What it permits | Assessment |
| --- | --- | --- |
| Numeric memory only | Vectors, learned weights, approximate decoding | Research curiosity; cannot reliably reconstruct exact source text or version history |
| Dense-vector candidate discovery | Exact payloads and filters; dense indexes; no semantic-edge traversal | Main candidate for replacing the graph |
| Dense and sparse vector discovery | Dense embeddings plus lexical sparse vectors | Useful comparison; disclose the extra lexical retrieval mechanism |
| Graph-assisted vector discovery | Typed adjacency influences candidate expansion | Current family; keep as a measured baseline |

Row IDs, source manifests, and summary membership are relationships. The proposed simplification removes a general semantic graph and traversal engine, not every relationship in the data. An ANN library's internal HNSW graph is an indexing detail; IVF or exhaustive search can avoid it if desired.

All candidates preserve exact valid-time, recorded-time, scope, and evidence state outside similarity scores. None treats similarity as confirmation, contradiction resolution, or authorization.

## A. Several views of each memory

One append-only record store holds raw experience and derived memories. Each derived memory has a source manifest and several independently replaceable vector views.

| View | Stored representation | Retrieval question |
| --- | --- | --- |
| Content | Claim or event in its original context | What happened or was decided? |
| Applicability | Conditions under which this memory could help | When should this lesson come back? |
| Situation | Participants' roles, constraints, stakes, and outcome | What earlier situation resembles this one? |
| Detail, selectively | Token vectors for difficult passages | Which local words satisfy the query's constraints? |

Initially, the first three are separate representations produced by the same encoder. They are not three independently learned coordinate systems. This avoids claiming independence from correlated views.

```mermaid
flowchart LR
  E[Experience] --> L[Exact event records]
  L --> W[Asynchronous consolidation]
  W --> C[Content index]
  W --> U[Applicability index]
  W --> S[Situation index]
  Q[Query and current context] --> R[Budgeted retrieval]
  C --> R
  U --> R
  S --> R
  R --> V[Version and evidence checks]
  L --> V
  V --> P[MemoryPack]
  P --> F[Observed outcomes]
  F --> M[Maintenance and optional learning]
  M --> W
```

Write path:

1. Redact and commit the experience with a stable event ID.
2. Queue source-bounded chunking and embedding jobs in the same transaction.
3. Publish raw episode vectors as soon as available.
4. Derive claims, applicability descriptions, and summaries asynchronously.
5. Record source spans and derivation versions before publishing derived vectors.

Read path:

1. Pin the requested scope and time view.
2. Embed the query and available conversational context.
3. Search content and applicability indexes with reserved candidate budgets.
4. Search situation vectors when the query concerns a recurring circumstance.
5. Fuse ranks, deduplicate source families, and check exact record eligibility.
6. Optionally rerank a small candidate set with a compact model.
7. Select evidence under the token budget; return an empty pack when none qualifies.

Two retrieval passes can replace some spreading activation. A first-pass source can supply an explicit query expansion, such as the name of a dependency. Bound expansion to one additional pass, preserve the original cue, and disclose each discovered candidate's route.

Applicability descriptions are hypotheses attached to source evidence. A sentence such as "use before any irreversible change" must never become a claim that the source established universal applicability.

This candidate removes semantic-edge creation, graph backbone repair, and graph-based community maintenance. It adds view extraction and index lifecycle work. It will probably struggle with exact multi-hop relations; that is an experiment, not an acceptable hidden regression.

## B. A learned retrieval controller

Keep A's records and frozen embeddings. Train a small model to allocate candidate budgets, rank the union, and decide when more retrieval is worth its cost.

The controller reads query features, per-view scores, source quality, and prior outcomes. It can learn that an incident identifier needs precise evidence while a planning question benefits from situation matches.

A useful objective is:

`utility = evidence usefulness - token cost - retrieval cost - unsupported-claim penalty`

Use this as a design objective, not an existing calibrated score. Eligibility checks run first and cannot be traded against utility.

Personalization can also use a residual query adapter:

`q_personal = normalize(q + U(Vq))`

With rank-16 matrices over 1024 dimensions, this adds 32,768 parameters. Start with a gated contribution and a frozen fallback. Query-only adaptation avoids re-embedding all documents, although retrieval quality still needs validation against fixed document vectors.

Jointly adapting query and document encoders creates a new space version and requires rebuilding its document index. An arbitrary shared rotation preserves dot products, so it creates no new retrieval information.

This architecture could exceed edge reinforcement by learning which memory helped which kind of task. Its main risk is feedback bias: a retriever cannot learn about memories it never offers.

## C. Situation prototypes and episodic replay

Store recurring situations as small sets of representative vectors, together with their original episodes. A prototype records a reusable situation, known exceptions, and candidate lessons. It is a hypothesis supported by episodes.

Example: several projects stalled while waiting on a third party. Their shared prototype captures an externally controlled deadline, despite different project names and domains. A new partial cue can retrieve the prototype and then its exact exemplars.

Prototype creation requires repeated support from independent source episodes. Updates preserve exemplars on both sides of a boundary: one successful recovery and one failure that the apparent rule does not explain.

Use multiple representatives when situations are multimodal. A single centroid can sit between valid clusters and describe neither. Retrieval of exemplars through stored membership IDs is exact expansion, not a newly inferred semantic path.

Multiscale summaries provide another level. Search episode, session, and longer-period summaries in parallel, with exact member manifests. [RAPTOR](https://arxiv.org/abs/2401.18059) supports investigating recursive summaries, but its document results do not establish temporal memory correctness.

Maintenance replays selected past queries against candidate prototypes. Promote an abstraction only when it helps held-out queries and retains qualifying evidence. Split it when exceptions accumulate.

This is a concrete route to the whitepaper's unbuilt engrams. The extension is learning applicability and exceptions, rather than persisting only co-activation. Failure modes include false analogies, summary drift, and familiar prototypes crowding out rare experiences.

## D. Vector-symbolic role memory

Sentence embeddings often preserve a topic better than who did what. Encode roles explicitly using vector-symbolic operations, then retrieve matching role configurations.

An illustrative bipolar representation is:

`event = normalize(subject * Alice + predicate * approved + object * deployment)`

Here `*` binds a random role vector to a filler by elementwise multiplication. Independent role vectors distinguish subjects from objects. A partial cue can compare configurations or approximately recover a filler through binding and cleanup search.

This branch needs reliable role extraction and a codebook mapping symbols to vectors. Random symbol vectors do not understand synonyms or analogies. A trained semantic projection could connect natural language to the codebook, adding another model to validate.

The [VSA survey](https://arxiv.org/abs/2111.06077) describes binding, bundling, and related representations. The proposal here is to use them as auxiliary retrieval keys for agent memory.

Start with subject/object reversals, negation, and small event sequences. Compare against ordinary role-labeled text using the same extraction output. Abandon this branch if it adds no accuracy at equal extraction and storage cost.

## E. Neural associative memory

Two versions have different risks.

**Explicit associative retrieval:** keep a matrix of prototype keys and compute attention over a bounded candidate set. A Hopfield-style update is `z_next = K^T softmax(beta K z)`. Damped, limited iterations can complete a partial pattern, but can also converge to a generic cluster. The [modern Hopfield paper](https://arxiv.org/abs/2008.02217) motivates this mechanism; its capacity results do not guarantee capacity for correlated language memories.

**Memory in learned parameters:** train a small key-to-value network on experience and replay. It predicts a useful retrieval key or prototype, while exact external records retain the evidence. [Titans](https://arxiv.org/abs/2501.00663) motivates adaptive neural memory, but its architecture is integrated into a sequence model. It is not an available drop-in replacement for an MCP memory service.

Never let the learned network supply an unsupported remembered fact. Its output is a proposal for another evidence lookup. Evaluate interference, poisoned updates, correction latency, and reconstruction after rolling back weights.

This is the largest departure from Aion and the least justified first implementation. Use it only if explicit prototypes and a small controller leave a measured gap.

## Shared storage contract

An implementation needs at least these exact record groups:

| Record | Required fields |
| --- | --- |
| Experience | Stable ID, scope, author role, observed time, recorded time, content, tool result, content hash |
| Derived memory | Revision, type, text, evidence state, source IDs and spans, valid-time interval, recorded-time interval |
| Vector view | Memory revision, encoder/version, view recipe/version, dimension, normalization, quantizer/version |
| Index publication | Generation ID, applied event watermark, manifest checksum, publication status |
| Usage | Query/pack ID, offered IDs, received/used reports, feedback source, outcome, model version |

A single transactional database can store canonical rows and a durable indexing outbox. Treat external vector indexes as rebuildable projections. Queries combine the published index generation with a bounded exact scan of the unindexed tail.

An index generation must not silently mix incompatible encoders or view recipes. Build replacements separately, replay the tail, validate, then atomically switch the manifest. Apply current eligibility again after candidate retrieval so stale index rows cannot revive corrected or suppressed records.

Use scope-specific indexes or supported prefilters before searching. Post-filtering alone can exhaust the candidate budget with ineligible records. Refill within a bound and report incomplete coverage if filtering or an excessive unindexed tail prevents an adequate search.

Historical queries also need historical representations or a reconstruction path. Filtering today's summary by an old timestamp does not remove knowledge embedded into it later. When a historical index is unavailable, return an explicit coverage limitation.
