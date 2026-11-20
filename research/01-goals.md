# Goals and reassessment

Aion should retain its behavioral contract while allowing every storage and retrieval mechanism to compete on evidence.

The [whitepaper](../WHITEPAPER.md) supplies the goals. This review also inspected the working implementation because it has developed beyond that document.

| Required behavior | Whitepaper mechanism | Alternative mechanism | Evidence needed |
| --- | --- | --- | --- |
| Remember experience, including tools | Episodes, turns, provenance edges | Immutable event records and source spans | Recover the actual observation behind each claim |
| Retrieve across sessions | Backbone and spreading activation | Shared scoped vector indexes and multiple retrieval passes | Recover evidence absent from the query's vocabulary |
| Learn lessons asynchronously | Reflection and typed cognitive nodes | Derived records with content and applicability views | Preserve reasons, exceptions, and attribution |
| Surface relevant associations | Neighborhood vectors and resonance | Situation representations and prototype retrieval | Useful analogies exceed distracting associations |
| Adapt to use | Edge reinforcement and decay | Learned routing and utility estimates | Improve on future sessions without reinforcing errors |
| Compress without losing detail | Narratives with provenance edges | Multiscale summaries with exact source manifests | Answer broad questions and recover qualifying details |
| Forget without losing history | Edge-weight floor | Lower retrieval priority and cold storage | Old lessons remain recoverable when relevant |
| Maintain itself | Graph health and repair | Coverage, drift, summary freshness, calibration checks | Detect incomplete indexing and recover after crashes |
| Complete recurring patterns | Proposed engrams | Prototype sets with exemplars and exceptions | Retrieve missing relevant parts without inventing events |
| Know what was known when | Temporal metadata, extended in aion-local | Exact valid-time and recorded-time versions | Correct historical answers after later corrections |

## Claims to reopen

**The scale claim is too broad.** Section 2.1 says nearest-neighbor recall becomes nearly random at 5,000 episodes. The paper supplies no controlled measurement supporting that threshold. Corpus growth, duplicate density, embedding quality, ANN approximation, and candidate budgets are distinct variables.

Treat deterioration as an observed problem to explain. Compare exact search with ANN search before attributing a failure to vector geometry. The [Faiss index reference](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes) explicitly distinguishes exhaustive and approximate index families.

**A faculty need not require its present mechanism.** Section 1.4 links removing a mechanism to losing its faculty. That conclusion does not follow when a different mechanism supplies the behavior. Asynchronous consolidation does not inherently require a graph database.

**Resonance already uses vector retrieval.** Sections 4.3 and 5.6 construct neighborhood vectors and search them with a weighted centroid. Section 11's claim that vector search cannot produce this behavior needs qualification. The open question is how to obtain useful context representations without maintaining the graph.

**A neighbor mean loses structure.** Swapping the roles of two neighbors leaves their untyped mean unchanged. Similar centroids therefore do not establish similar causal or organizational structure. Role-conditioned views and vector binding deserve direct comparison.

**Decay rate and weight trajectory differ.** Section 7.2's bell-shaped decay rate is non-monotonic in age. With no reinforcement, the repeatedly decremented weight remains monotone until its floor. A new system should compare retrieval utility under several retention policies, rather than preserve this curve by analogy.

## Current implementation baseline

Inspected revisions:

- `aion-cognition`: `a4a250109295f11292c6144e2007ab7512ecc1ab`.
- `aion-local`: `b5c5b3ecd5255668d8a5202afec7b23dca6fecb9`.

Local code links assume the sibling checkout layout used for this research.

| Finding | Source |
| --- | --- |
| Neo4j contains semantic structure; SQLite contains the experience archive, queue, usage events, and publication coordination | [Architecture](../../aion-local/docs/architecture.md) |
| The default embedder is `snowflake-arctic-embed2`, producing 1024 dimensions | [Model defaults](../../aion-local/packages/core/src/infrastructure/config/knobs.ts) |
| The local query prefix is deliberately empty following admission calibration | [Embedding profiles](../../aion-local/packages/core/src/infrastructure/providers/embed-models.ts) |
| Five seed strategies include both content and context vector searches | [Seed selection](../../aion-local/packages/core/src/recall/application/seeds.ts) |
| Recall has activation, admission rules, resonance, and intention triggers | [Recall pipeline](../../aion-local/packages/core/src/recall/application/recall.ts) |
| Resonance excludes structural and recency-only activation from its centroid | [Resonance](../../aion-local/packages/core/src/recall/application/resonance.ts) |
| Emitted memories drive reinforcement nominations; acknowledged delivery, reported use, and confirmation remain different events | [Architecture, usage stream](../../aion-local/docs/architecture.md#read-path-recall) |

The [Aion tool description](../../aion-local/packages/mcp/src/descriptions.ts) also states that received/used feedback does not change recall ranking. Learning a calibrated utility model would therefore add behavior beyond collecting that feedback.

The important complexity is broader than graph traversal. Exact provenance, temporal corrections, durable intake, and crash recovery remain necessary under every candidate. Removing Neo4j could simplify publication, but an external ANN index still creates a consistency boundary.
