# Aion: A Cognitive Memory Architecture for AI Agents

## An Existence Proof

---

### Abstract

Most AI agent architectures treat memory as a retrieval problem: store documents, embed them, search by similarity. This paper argues that memory is not storage — it is an active, constructive process. We present Aion, a cognitive memory architecture built around three concurrent processing loops: online recall that constructs relevance from a query rather than searching for it, asynchronous reflection that transforms raw experience into structured knowledge, and autonomous introspection that monitors and repairs the memory graph without human intervention. The architecture introduces several concrete mechanisms — context resonance (a dual-pass recall that surfaces associatively related memories via context-vector centroids), Hebbian plasticity (use-dependent reinforcement and decay of graph edge weights), and a self-improving maintenance agent with a three-tiered decision engine. Aion is implemented and running. This paper extracts its architectural principles from the functioning system, presents them as transferable design constraints, and offers the system as an existence proof that cognitive memory for AI agents is both feasible and necessary.

---

### Scope and Intent

This paper is an architectural description of a running system, with design principles abstracted from implementation. It is intended as a reference for practitioners building long-lived memory for AI agents. It is not a benchmark paper, a neuroscience paper, a product announcement, or an API specification. Where the paper describes mechanisms that are designed but not yet implemented (Section 10, Engrams), this is marked explicitly.

---

### Terminology

Throughout this paper, the following terms carry specific technical meaning:

An **Episode** is a bounded unit of experience — a conversation together with any tool execution results — stored as a graph node with temporal context. An **Entity** is a named concept, person, organization, or object extracted from episodes and canonicalized in the graph. A **Narrative** is a compressed summary spanning multiple episodes, maintained as a memory artifact with provenance links, not a user-facing summary. An **Association** is a weighted, typed edge between nodes representing co-occurrence, semantic similarity, or inferred relationship.

**Recall** is the constructive process of assembling relevant memory from a query. It is not search. **Reflection** is the asynchronous consolidation pipeline that transforms raw experience into structured, queryable knowledge. **Introspection** is autonomous meta-cognitive maintenance: the system's ability to monitor and repair its own memory without human intervention.

A **MemoryPack** is the stable contract delivered by recall to downstream reasoning, containing categorized facts, episodes, narratives, preferences, and resonant associations. **Context Resonance** is a second-pass retrieval mechanism that finds memories contextually similar to the current activation pattern, even when those memories share no keywords with the original query. An **Engram** — aspirational in the current system — is a persistent representation of a recurring activation pattern: a pattern over structure rather than a new atomic fact.

---

### Conventions

This paper uses **Algorithm Boxes** to present core cognitive procedures in concise, language-agnostic form. Six algorithm boxes appear throughout the paper:

1. Cue Extraction (Section 5.1)
2. Spreading Activation (Section 5.4)
3. Context Resonance (Section 5.6)
4. Reflection Pipeline (Section 6.11)
5. Hebbian Plasticity (Section 7.6)
6. Introspective Maintenance Loop (Section 8.8)

Where relevant, sections note whether a mechanism is *implemented and running*, *partially implemented*, or *designed but not yet implemented*.

---

## 1. Introduction: Memory Is Not Storage

### 1.1 The Gap in Agent Memory

The dominant approach to memory in AI agent architectures treats it as a retrieval problem. Conversations are logged, documents are ingested, text is embedded into high-dimensional vectors, and queries are answered by searching for the nearest neighbors. This approach — broadly characterized as retrieval-augmented generation — has proven effective for question-answering over static document collections. It is insufficient for agents that operate over time.

The insufficiency stems from three category errors that pervade current agent stacks. The first is the conflation of retrieval with recall. A search engine returns documents ranked by similarity to a query. Recall, as this paper uses the term, is a constructive process: it assembles a relevant context from heterogeneous memory structures — episodes, entities, associations, narratives, and cognitive structures — weighted by recency, strength, and associative activation. Search finds what matches; recall constructs what matters.

The second category error is the conflation of storage with memory. A vector database stores embeddings. A memory system maintains structure: weighted relationships that strengthen with use and decay with neglect, narrative compressions that summarize experience at multiple temporal scales, and cognitive nodes that represent goals, decisions, and insights extracted from interaction. Storage is a prerequisite for memory, but it is not memory.

The third category error is the neglect of experience. In most agent architectures, tool execution results — web searches performed, code executed, APIs queried — are consumed during a single turn and then discarded. An agent that searches the web to answer a question does not learn from having done so. The search results are not integrated into the agent's memory; the act of searching is not recorded as an experience from which entities, relationships, and insights can be extracted. Memory systems that operate only on conversational text miss half of what the agent actually did.

### 1.2 This Work as an Existence Proof

This paper describes a cognitive memory architecture called Aion. The architecture is implemented and running. The three concurrent processing loops described here — recall, reflection, and introspection — operate in production against a heterogeneous graph database backed by vector indices, with asynchronous job processing, idempotent consolidation, and autonomous maintenance.

The paper's contribution is architectural, not empirical in the benchmark sense. It does not present comparative evaluations against other memory systems. Instead, it extracts design principles from a functioning system and presents them as transferable constraints. The claim is that a cognitive memory architecture — one that treats memory as a process rather than a store — is both feasible to build and necessary for agents that operate over extended periods. Aion is the existence proof.

Where the paper describes mechanisms that extend beyond the current implementation — specifically, the engram concept in Section 10 — this is marked explicitly as designed but not yet running.

### 1.3 Contributions

This paper makes three contributions. First, it presents a validated cognitive memory architecture organized around three concurrent processing loops, each optimizing for a different constraint: latency (recall), analytical depth (reflection), and long-term structural stability (introspection). Second, it articulates a set of design constraints discovered empirically through iteration — constraints that, when violated, produce specific and predictable failure modes in long-lived agent memory. Third, it describes concrete mechanisms — context resonance, Hebbian plasticity, autonomous introspection with a self-improving decision engine, and knowledge symbiosis bridging — abstracted from implementation for reuse in other systems.

### 1.4 Success Criteria

The architecture is evaluated against four criteria that define what "working cognitive memory" means in practice. First, recall must remain coherent as memories accumulate; relevance must not collapse under graph growth. Second, the system must learn from usage without retraining: frequently co-activated pathways should strengthen, unused pathways should fade, and these changes should influence future recall. Third, maintenance must be autonomous; human curation is acceptable during development but does not scale as a production requirement. Fourth, the system must exhibit episodic, semantic, and cognitive memory behaviors — not just document search. An agent should be able to recall what happened (episodes), what things are and how they relate (entities and associations), what it decided and why (cognitive structures), and what the compressed arc of a longer interaction looked like (narratives).

---

## 2. Design Constraints

The constraints presented in this section were not assumed a priori. They were discovered through iteration — through designs that worked initially and degraded as the system grew, through failure modes that only became visible after hundreds or thousands of episodes had accumulated, and through architectural decisions that seemed optional until they proved essential. Each constraint is stated as a design law and grounded in the failure mode that motivated it.

### 2.1 Memory Grows; Relevance Must Not Collapse

The most fundamental constraint is that a memory system must remain useful as it grows. This sounds obvious. In practice, it is not.

Vector similarity search degrades gracefully in small collections and ungracefully in large ones. As the number of embedded nodes grows, the high-dimensional space becomes increasingly uniform — distances between arbitrary points converge, and the discriminative power of nearest-neighbor search diminishes. A recall system that works well with fifty episodes may return increasingly generic results at five hundred, and near-random results at five thousand.

The architectural response is that similarity search alone is not sufficient. Associative mechanisms — spreading activation through weighted graph relationships, edge-type-specific multipliers, hub inhibition, and multi-path convergence — are required to keep recall local and relevant. The graph provides structure that pure vector search cannot: a path from "this entity" through "participated in this episode" through "co-occurred with that entity" through "was decided in this context" carries meaning that no embedding distance can capture.

### 2.2 Ingestion Is Not Learning

Raw conversation turns are not knowledge. They are experience — unstructured, redundant, and entangled with conversational noise. Storing them is necessary. Treating them as learned is an error.

The architectural consequence is a hard separation between ingestion and learning. Ingestion — the storage of episodes and turns — is synchronous and fast. It must never block the agent's response. Learning — the extraction of entities, deduplication of identities, inference of associations, extraction of cognitive structures, construction of semantic relationships, and compression into narratives — is asynchronous and deep. It runs in a separate pipeline with its own retry semantics, failure isolation, and idempotency guarantees.

Early designs that attempted to extract entities inline during ingestion created two problems. The first was latency: LLM-based extraction added seconds to the storage path, directly impacting agent response time. The second was corruption: partial failures during inline extraction left the graph in inconsistent states — entities half-created, relationships dangling, episodes marked as processed but incompletely enriched. Separating ingestion from learning eliminated both problems.

### 2.3 Maintenance Cannot Be Manual

Memory graphs develop structural pathologies over time. Nodes lose their vector embeddings due to index drift. Entities fragment when the same person or concept is extracted under slightly different names across episodes. Narratives become stale as new episodes accumulate without triggering recompression. Associations weaken below useful thresholds. Backbone relationships — the structural connections that make cross-session traversal possible — occasionally break.

In a system with dozens of nodes, these pathologies are manageable by inspection. In a system with thousands, they are invisible until recall degrades. Human curation was adequate during prototyping. It is not a production strategy. The architectural requirement is that the memory system must be capable of monitoring its own health, identifying pathologies, selecting appropriate maintenance operations, executing them safely, and learning from the outcomes — autonomously and continuously.

### 2.4 Forgetting Is a Feature

The intuition that more memory is better is wrong. Unbounded accumulation degrades recall precision. An association that was relevant six months ago and has not been accessed since is noise if it competes equally with associations reinforced yesterday. An entity mentioned once in passing should not carry the same retrieval weight as an entity central to the user's ongoing work.

The architectural response is active forgetting. Edge weights decay over time according to a bell-curve model centered on a configurable peak (default: 30 days of disuse). The decay rate is highest at the peak and tapers in both directions — very recent edges decay slowly (they may still be relevant), and very old edges decay slowly (they have already reached their floor). A weight floor prevents catastrophic forgetting: no edge ever reaches zero, preserving the possibility of re-activation if the pathway becomes relevant again.

### 2.5 Connectivity Is a Prerequisite

Spreading activation — the associative expansion mechanism that distinguishes cognitive recall from simple search — requires paths to traverse. In a memory graph where sessions are isolated subgraphs, activation cannot spread between them. An agent that discussed "API design" in Session A and "database schema" in Session B has no path connecting these topics unless the graph provides one.

The architectural response is a structural backbone: a set of guaranteed-to-exist entity nodes representing tenants, workspaces, and members, created at system bootstrap. Sessions are linked to the backbone via workspace and member relationships, and to each other via temporal chaining. This backbone ensures that spreading activation can traverse between sessions for the same user, within the same workspace, and across the same tenant — providing the connective tissue that makes cross-session associative recall possible.

Without the backbone, early prototypes produced session-isolated memory islands. Spreading activation terminated at session boundaries. Cross-session recall was limited to vector similarity, which — per Constraint 2.1 — degrades at scale.

---

## 3. The Three Concurrent Cognitive Loops

Aion is organized around three concurrent processing loops. Each loop operates on the same shared substrate — the memory graph — but optimizes for a different constraint. The loops interact through the graph, through shared signal channels (the Hebbian reinforcement queue, context vector updates), and through shared safety infrastructure (the OpsLedger, idempotency keys). Their separation is the central architectural decision of the system.

### 3.1 Online Cognition: The Recall Loop

The recall loop is synchronous and latency-sensitive. It executes as part of the agent's reasoning cycle: a query arrives, recall constructs a relevant context, and the context is delivered to the agent within a time and token budget.

The recall pipeline proceeds through a sequence of stages: cue extraction from the query and conversational context, seed selection to identify high-leverage starting points in the graph, hybrid search combining vector similarity, keyword matching, and graph traversal, spreading activation to expand associatively from the seed set, reranking to balance relevance and diversity, context resonance to discover associatively related memories via a second-pass retrieval, and MemoryPack assembly to package the results into a stable contract for downstream reasoning.

As a side effect, recall generates reinforcement signals. Node pairs that are co-activated during retrieval are queued for Hebbian reinforcement — strengthening the edges that made successful recall possible. This means that the act of remembering shapes the structure of future memory.

### 3.2 Offline Consolidation: The Reflection Loop

The reflection loop is asynchronous and depth-sensitive. It runs after each episode is stored, triggered by a job enqueued to a Redis-backed work queue. Its purpose is to transform raw experience into structured, queryable knowledge.

The reflection pipeline extracts entities from episode text (including tool execution results), deduplicates entities against existing graph residents, infers associations from co-occurrence and semantic similarity, extracts higher-order cognitive structures (goals, plans, decisions, insights, patterns), constructs typed semantic relationships, tracks entity mentions for salience signals, evaluates whether narrative compression is warranted, and recomputes context vectors for all affected nodes.

Every stage is independently failable — a failure in cognitive extraction does not block entity deduplication. The entire pipeline is gated by idempotency checks backed by a Postgres operations ledger, ensuring that no episode is "learned" twice even in the face of retries, crashes, or re-enqueued jobs.

### 3.3 Meta-Cognition: The Introspection Loop

The introspection loop is continuous and stability-sensitive. It runs as a background agent that cycles through an observe-decide-act-learn loop, monitoring the health of the memory graph and executing maintenance operations when pathologies are detected.

Observation collects metrics across the graph (node counts, relationship counts, vector-graph parity), semantic health (association strength distributions, entity fragmentation, narrative staleness), and runtime performance (query duration, memory usage). A three-tiered decision engine selects the most appropriate maintenance action: critical deterministic checks for emergency conditions, urgency-based scoring with starvation protection for routine maintenance, and LLM-guided reasoning as a strategic fallback. The selected operation is executed with idempotency guards and bounded scope. The outcome is recorded, effectiveness is scored, and the learning feeds future decisions.

### 3.4 Why Three Loops

The separation into three loops is not an organizational convenience. It is a correctness requirement.

Recall must be fast. If recall latency were gated on the depth of reflection — on whether entities have been extracted, associations inferred, and narratives compressed — then recently stored episodes would produce degraded recall until the reflection pipeline caught up. Separating recall from reflection means that recall operates on whatever structure currently exists in the graph, without waiting for enrichment.

Reflection must be thorough. If reflection were constrained by recall latency — if it had to complete within the agent's response budget — it would be forced to cut corners: skip deduplication, simplify extraction, omit semantic relationships. Separating reflection from recall allows it to take as long as it needs, retry on failure, and prioritize correctness over speed.

Introspection must be autonomous. If maintenance were triggered only as a side effect of recall or reflection, it would be coupled to usage patterns. A system with no queries would never be maintained. A system under heavy load would attempt maintenance at the worst possible time. Separating introspection from both recall and reflection allows it to operate on its own cadence, guided by the actual health of the graph rather than by user activity.

The loops interact through three shared channels. The graph itself is the primary channel: reflection enriches the graph that recall reads from, and introspection repairs the graph that both depend on. The Hebbian reinforcement queue is the second channel: recall generates reinforcement signals that introspection executes. Context vectors are the third channel: reflection recomputes them after structural changes, and recall uses them for context resonance.
## 4. System Overview: The Cognitive Memory Substrate

This section describes the primitives — the node types, relationship types, and vector representations that constitute the memory graph — and the active processes that operate on them.

### 4.1 Memory Substrate: Heterogeneous Graph and Vectors

The memory substrate is a property graph augmented with vector indices. Nodes belong to five families, each representing a different kind of memory structure.

**Episodic nodes** record what happened: Episodes (bounded units of experience with temporal context and summaries), Turns (individual conversational exchanges within episodes), and Sessions (containers that group episodes by interaction context). Episodic memory is the raw material from which all other memory structures are derived.

**Semantic nodes** represent what things are and how they relate: Entities (named concepts, people, organizations, projects, tools, and locations extracted from episodes and canonicalized to prevent duplication) and Associations (weighted relationships between entities, inferred from co-occurrence or semantic similarity). Entities carry type metadata (person, organization, project, tool, concept, location, event) and quality scores (importance, confidence, reliability).

**Cognitive nodes** represent higher-order structures extracted from experience: Goals (identified objectives with priority and status), Plans (action sequences associated with goals), Decisions (choices made with their rationale), Insights (learnings and observations), Concepts (abstract ideas with definitions and abstraction levels), and Patterns and Trends (recurring structures detected across episodes). Cognitive nodes are first-class graph citizens — they participate in spreading activation, context resonance, and Hebbian reinforcement alongside episodic and semantic nodes.

**Compression nodes** are Narratives: summaries spanning multiple episodes at various temporal scopes (session, day, week). Narratives carry coverage scores, episode counts, version numbers, and temporal validity periods. They are linked to source episodes via SUMMARIZED_BY and DERIVES_FROM relationships, providing provenance chains from summary to evidence. Narratives are memory artifacts, not user-facing summaries — they participate in recall like any other node type.

**Connective nodes** are Bridges: cross-cluster semantic shortcuts created by the introspection loop's symbiosis engine. Bridges connect distant but related communities in the graph, giving spreading activation paths between knowledge islands that would otherwise require long traversals or fall back on vector similarity alone.

Relationships in the graph are typed, weighted, and time-aware. Each edge carries strength (0–1), confidence (0–1), signal provenance (which process created it), and temporal metadata (creation, last access, validity period). Relationship types are divided into undirected types — SIMILAR, CO_OCCURS, RELATED_TO, ANALOGOUS_TO — which are normalized by endpoint ordering to prevent duplicates, and directed types — PARTICIPATES_IN, CAUSES, ENABLES, PRECEDES, SUMMARIZED_BY, MENTIONS, and others — which preserve direction.

Edge writes follow a deterministic merge policy: on collision (same type between the same endpoints), strength takes the maximum, confidence takes the maximum, signals and provenance take the set union, access counts are summed, and timestamps are preserved for creation and refreshed for updates. This policy is enforced by centralized adapter helpers and ensures that re-running any enrichment pipeline produces the same graph state — a critical property for idempotent consolidation.

### 4.2 The Structural Backbone

The structural backbone is a set of guaranteed-to-exist Entity nodes that provide graph connectivity for spreading activation and traversal. Without it, the memory graph fragments into session-isolated subgraphs.

The backbone comprises three structural entity types. **Tenant** entities represent organizational roots and serve as hard boundaries for data isolation. **Workspace** entities represent teams or projects within a tenant and define the scope of shared entity visibility. **Member** entities represent authenticated users within workspaces, mapped to external identity providers.

Structural entities are created at system bootstrap from a configuration file. They are distinguished from organically extracted entities by an `is_structural` flag. If a user mentions "Alice" in conversation before Alice is bootstrapped as a member, the existing organic "Alice" entity is upgraded in-place to a structural member entity — the merge-on-collision behavior applies to structural entities as well.

Sessions are linked to the backbone through three relationship types: WITHIN_WORKSPACE (session to workspace entity), INITIATED_BY (session to member entity), and FOLLOWS (session to the previous session by the same user in the same workspace, creating a temporal chain). These links ensure that spreading activation can traverse from any session to any other session by the same user, within the same workspace, or across the same tenant. The backbone transforms the graph from a collection of disconnected episode clusters into a connected substrate where associative recall can operate.

### 4.3 Dual Representations

Every node in the graph carries two vector embeddings, each serving a distinct cognitive function.

The **content vector** encodes what the node is about — a direct embedding of the node's textual content. Content vectors are used in the first pass of recall: when the system searches for nodes semantically similar to the query, it is searching the content vector index.

The **context vector** encodes what the node is connected to and co-activated with — an aggregated embedding of the node's graph neighborhood. Context vectors are computed by averaging the content vectors of a node's neighbors, weighted by relationship strength. They are recomputed after structural changes (new edges, new neighbors) to stay current with the evolving graph topology.

The dual representation enables context resonance (Section 5.6). Where content vectors answer the question "what is this node about?", context vectors answer the question "what does this node relate to?" A node whose content is about database design may have a context vector that reflects its neighborhood of API architecture decisions, team members, and project milestones. Searching the context vector index with a centroid derived from the current activation pattern can surface this node even when the query mentions none of those terms.

### 4.4 Active Processes

Four active processes operate on the substrate. Recall (Section 5) is the online cognition loop — synchronous, latency-sensitive, constructing relevant context from the graph in response to queries. Reflection (Section 6) is the offline consolidation loop — asynchronous, depth-sensitive, transforming raw experience into structured knowledge. Hebbian Learning (Section 7) is the plasticity mechanism — use-dependent reinforcement and time-dependent decay of edge weights, operating as a substrate-level adaptation that spans all three loops. Introspection (Section 8) is the meta-cognitive maintenance loop — continuous, stability-sensitive, monitoring graph health and executing repairs autonomously.

### 4.5 Service Boundaries

The architecture is deployed as three services sharing a common infrastructure layer. The **memory-engine** is an HTTP API providing recall, store, search, session management, and policy operations. It is the canonical interface for agents and external consumers. The **reflection-engine** is an asynchronous queue worker that dequeues reflection jobs from Redis and processes them through the full consolidation pipeline. The **introspector-engine** is an autonomous agent running the observe-decide-act-learn loop on a configurable cadence.

All three services share the same graph database (Neo4j with vector indices), the same operations ledger (Postgres), and the same job queue (Redis). Authorization is mediated by OpenFGA (Section 9). The services communicate through the shared substrate and through the Redis queue — there is no direct inter-service RPC.

---

## 5. Recall: From Query to Constructed Relevance

Recall is the process by which the system constructs a relevant context from memory in response to a query. It is not search. Search returns a ranked list of items matching a query. Recall assembles a heterogeneous context — facts, episodes, narratives, preferences, and resonant associations — by navigating a weighted graph, expanding associatively from seed points, and discovering contextually related memories that share no keywords with the original query.

This section describes the recall pipeline in the order its stages execute.

### 5.1 Cue Extraction

Recall begins with cue extraction: the transformation of a raw query and its conversational context into a small set of semantic cues — concepts, entities, and themes — that drive all downstream retrieval.

Cue extraction uses a three-bucket strategy to weight different sources of context. Primary cues are extracted from the current query itself and carry the highest weight (3×). Context cues are extracted from a rolling summary of the conversation history and carry medium weight (2×). Recent cues are extracted from the last few turns and carry the lowest weight (1×). This weighting reflects the principle that the current question matters most, the overall conversation arc matters second, and the immediate preceding exchange matters least (since it is often procedural — greetings, clarifications, acknowledgments).

The extraction mechanism uses LLM-structured output when available: the model is prompted to return an array of semantic cues given the query and context. If the LLM call fails or returns malformed output, a keyword-based fallback extracts cues heuristically from the query text. This resilience is deliberate. Cue extraction sits on the critical path of recall latency, and a failure here should degrade recall quality, not halt it.

> **Algorithm 1: Cue Extraction**
>
> **Input:** query *Q*, conversation summary *S*, recent turns *R*
>
> **Output:** weighted cue set *C*
>
> 1. Attempt LLM extraction: prompt model with (*Q*, *S*, *R*) → structured cue array
> 2. If LLM succeeds, assign weights: cues from *Q* → 3×, cues from *S* → 2×, cues from *R* → 1×
> 3. If LLM fails, extract keyword cues from *Q* using tokenization and stopword removal → uniform weight
> 4. Deduplicate and return *C*

### 5.2 Seed Selection

Cues are used to select seed nodes — the starting points from which the graph will be explored. Seed selection runs multiple strategies in parallel.

**Vector search** embeds each cue and queries the content vector index for the most similar nodes. **Keyword match** queries the fulltext index for nodes containing cue terms. **Entity resolution** attempts to match cue terms to canonical Entity nodes by name. **Recency weighting** biases the selection toward nodes that have been recently accessed, on the principle that recently relevant nodes are more likely to be currently relevant.

Each strategy produces candidate seeds with scores. The candidates are merged, deduplicated, and the top *k* seeds (default: 10) are selected. Each seed retains its provenance — which strategy produced it and with what score — for downstream explainability.

### 5.3 Hybrid Search

From the seed set, hybrid search runs three retrieval methods simultaneously and fuses their results. **Vector similarity search** queries the content vector index with the embedded cue text, weighted at 0.4 of the fusion score. **Keyword search** queries the fulltext index with cue terms, weighted at 0.3. **Graph traversal** explores outward from the seed nodes to a bounded depth, following weighted relationships, weighted at 0.3.

These weights were determined empirically. Vector search provides broad semantic coverage but lacks structural sensitivity. Keyword search is precise for exact term matches but misses semantic similarity. Graph traversal captures structural relationships — "this entity participated in that episode, which mentions that concept" — but is bounded by the seed set. The 0.4/0.3/0.3 balance reflects the observation that semantic similarity is the strongest single signal but that structural and lexical signals together outweigh it.

The three result sets are fused into a unified candidate set before reranking.

### 5.4 Spreading Activation

Spreading activation simulates associative recall through weighted graph connectivity. It always runs when seeds exist — it is a core cognitive mechanism, not an optional search method.

The algorithm proceeds iteratively. Seed nodes are initialized with activation 1.0. On each iteration, the node with the highest activation that has not yet been visited is selected. Its activation is propagated to its neighbors according to the formula:

> *A*_neighbor = *A*_current × *w*_edge × *d*^hops

where *w*_edge is the edge weight (determined by relationship type and, for SIMILAR and RELATED_TO edges, further scaled by `edge.strength × edge.confidence`), and *d* is the decay factor (default: 0.7). Activation from multiple paths to the same node accumulates, modeling the cognitive principle that evidence from multiple sources reinforces relevance.

Hub detection prevents high-degree nodes from dominating the activation pattern. Nodes whose degree exceeds a configurable threshold receive an inhibition penalty proportional to their connectivity, reducing their influence on the propagation frontier.

The algorithm terminates when one of three conditions is met: the activation budget is exhausted (a configurable maximum number of nodes visited), the minimum activation threshold is reached (no frontier node exceeds the threshold), or the maximum number of iterations is reached.

The output is a set of activated node IDs with their activation scores. This set is used for two downstream purposes: context resonance (Section 5.6) and Hebbian reinforcement (Section 5.8).

> **Algorithm 2: Spreading Activation**
>
> **Input:** seed set *S* with initial activation 1.0, decay factor *d*, edge weight function *w*(), activation threshold *θ*, max nodes *N*
>
> **Output:** activated set *A* = {(node_id, activation_score)}
>
> 1. Initialize activation map: for each *s* ∈ *S*, set *A*[*s*] = 1.0
> 2. Initialize frontier *F* = *S*, visited *V* = ∅
> 3. While *F* ≠ ∅ and |*V*| < *N*:
>    - Select *n* = argmax_{*f* ∈ *F*} *A*[*f*]
>    - If *A*[*n*] < *θ*, terminate
>    - Move *n* from *F* to *V*
>    - For each neighbor *m* of *n* not in *V*:
>      - Compute propagated = *A*[*n*] × *w*(edge(*n*, *m*)) × *d*
>      - Apply hub inhibition if degree(*m*) > hub_threshold
>      - *A*[*m*] = *A*[*m*] + propagated  *(accumulate)*
>      - Add *m* to *F*
> 4. Return *A* filtered to entries ≥ *θ*

### 5.5 Reranking

The combined results from hybrid search and spreading activation are fused and ranked via a reranking layer. Two algorithms are available.

**Reciprocal Rank Fusion (RRF)** is the default. It combines rankings from multiple methods without requiring score calibration: for each result, the RRF score is the sum of 1/(*k* + rank) across all methods that produced it, where *k* is a smoothing constant (default: 60). RRF is robust to score scale differences between methods and naturally rewards results that appear in multiple ranked lists.

**Maximal Marginal Relevance (MMR)** is the diversity-aware alternative. It iteratively selects results that balance relevance to the query with diversity from already-selected results, using Jaccard similarity to measure redundancy. The balance is controlled by a lambda parameter (default: 0.5): higher lambda favors relevance, lower lambda favors diversity.

### 5.6 Context Resonance

Context resonance is the mechanism that most clearly distinguishes Aion's recall from conventional retrieval. It is a second-pass retrieval that finds memories associated with the *shape* of the current thought pattern, rather than with the query text.

The mechanism operates on the dual vector architecture described in Section 4.3. After the first pass of recall (seed selection, hybrid search, spreading activation) produces a set of activated nodes, context resonance computes the centroid of those nodes' **context vectors** — not their content vectors. This centroid represents the aggregate "relational neighborhood" of everything that was activated: not what those nodes are about, but what they are connected to and co-activated with.

The centroid is then used as a query against the context vector index. Nodes whose context vectors are similar to this centroid are returned as "resonant" — they live in similar relational neighborhoods as the currently activated set, even if their content is about something entirely different.

This models a cognitive phenomenon: the experience of a tangentially related memory surfacing during thought. You are thinking about a project deadline, and a memory about a different project — one with a similar team structure, similar pressure dynamics, and similar stakeholder relationships — surfaces without being prompted. The content is different. The context is similar. Context resonance formalizes this.

Resonant nodes are kept in a separate bucket in the MemoryPack (Section 5.7), preserving the cognitive distinction between "memories that match what you asked about" and "memories that resonate with the shape of what you're thinking about."

> **Algorithm 3: Context Resonance**
>
> **Input:** activated node set *A* from spreading activation, context vector index *I*, similarity threshold *τ* (default: 0.7), result limit *k* (default: 20)
>
> **Output:** resonant node set *R*
>
> 1. Collect context vectors: for each *a* ∈ *A*, retrieve context_vector(*a*)
> 2. Compute centroid *c* = weighted_mean({context_vector(*a*) | *a* ∈ *A*}, weights = activation scores)
> 3. Search *I* with query vector *c*: return top *k* nodes with similarity ≥ *τ*, excluding nodes already in *A*
> 4. Return *R*

### 5.7 MemoryPack Assembly

The final stage of recall packages results into a MemoryPack — the stable contract between the recall system and downstream reasoning. The MemoryPack is a categorized structure containing:

**Facts** — content derived from Entity and Association nodes: "Alice works at Acme Corp," "The API redesign was decided in Sprint 12."

**Episodes** — recent episodic memories: conversation summaries, tool execution results, and temporal context.

**Narratives** — compressed multi-episode summaries at various temporal scopes, with provenance links to source episodes.

**Preferences** — user preference signals extracted from interaction patterns.

**Resonant** — context-resonance discoveries, kept in a separate bucket to preserve the distinction between direct matches and associative activation.

**Rationale** — explainability metadata: for each recalled memory, an explanation of why it was surfaced (which method produced it, through which path, with what activation score).

Before packaging, all results are deduplicated by content hash. The MemoryPack is designed to be consumed directly by the agent's reasoning system — it is a self-contained context window supplement, not a ranked list of search results.

### 5.8 Learning Hooks

Recall is not a read-only operation. As a side effect of constructing the activated set, recall generates reinforcement signals for Hebbian learning (Section 7). Node pairs that are co-activated during retrieval — nodes that appeared together in the spreading activation pattern — are identified and enqueued to the Hebbian reinforcement queue.

This establishes learning-by-use: the act of remembering strengthens the pathways that made remembering possible. If "database schema" and "API design" are frequently co-activated during recall for a particular user, the edge between them strengthens, making future co-activation more likely. Over time, the graph adapts to reflect the user's actual patterns of thought and work, not just the raw co-occurrence statistics from conversations.

Reinforcement is asynchronous — enqueued off the recall hot path — to preserve recall latency.

### 5.9 Budget Management

Recall operates under explicit budgets. All stages respect stopping conditions: seed count limits, activation node limits, resonant node limits, maximum hops for spreading activation, minimum activation thresholds, and minimum context similarity thresholds for resonance.

These budgets ensure that no recall operation consumes unbounded time or tokens, even against a large and densely connected graph. Budget consumption is logged for monitoring and forms the basis for future dynamic budget allocation — an open problem noted in Section 13.
## 6. Reflection: Turning Experience Into Structure

Reflection is the process by which raw experience is transformed into structured, queryable knowledge. It is the mechanism through which the memory graph becomes richer than the sum of its episodes — through which "Alice mentioned the API during a conversation about sprint planning" becomes a set of entities (Alice, the API, Sprint 12), associations (Alice works on the API; the API was discussed during sprint planning), cognitive structures (the decision to redesign the API, the goal of completing it by Q4), and a narrative summarizing the interaction's arc.

Reflection runs asynchronously, decoupled from the agent's response cycle, in a staged pipeline with idempotency guarantees.

### 6.1 Why Reflection Is Asynchronous

The separation of ingestion from reflection is a hard architectural requirement, not an optimization choice.

Ingestion must be fast. When an agent stores an episode, the storage operation must complete within a latency budget that does not meaningfully impact agent response time. The operation creates Episode and Turn nodes, generates embeddings, links the episode to the structural backbone, and enqueues a reflection job. Nothing more.

Reflection must be thorough. The full pipeline involves multiple LLM calls (entity extraction, cognitive structure extraction, narrative compression), embedding computations, graph traversals (for deduplication and relationship inference), and transactional writes. These operations are individually expensive and collectively unpredictable in duration. Running them synchronously on the ingestion path would create latency spikes, and partial failures during inline processing would leave the graph in inconsistent states.

The decoupling also enables operational resilience. Reflection jobs are enqueued to a Redis-backed work queue. The queue consumer handles retries with exponential backoff. Failed jobs are recorded in the OpsLedger with error details. Jobs can be re-enqueued after transient failures without risk of duplication, because the pipeline is gated by idempotency checks at entry.

### 6.2 Reflection Operates on Experience

The input to the reflection pipeline is not a transcript. It is an experience record that includes conversation turns (user and agent text), conversation summaries, and tool execution results.

Tool execution results are formatted with the tool name, arguments, execution status, result payload, and duration. When an agent searches the web, the search query and results become part of the episode text that reflection processes. When an agent executes code, the code and its output become experience. This design decision reflects the principle that an agent's memory should include not just what was said but what was done — and that entities, relationships, and insights can be extracted from actions as well as from conversation.

### 6.3 Idempotent Consolidation

The reflection pipeline is gated by idempotency checks at both entry and exit. Before processing begins, the OpsLedger is queried with the key `reflection:orchestrator:{episodeId}`. If this key has already been marked as applied, the entire pipeline is skipped. After successful completion, the key is marked as applied with a summary of what was extracted (entity counts, merge counts, association counts, processing duration).

Entity merges carry their own idempotency keys with the format `entity.merge:{canonicalId}:{sortedMergedIds}`, preventing the same merge from executing twice even if the reflection pipeline is re-run. This two-level idempotency — pipeline-level and operation-level — ensures that the graph reaches the same state regardless of how many times the pipeline runs for a given episode. The system satisfies exactly-once learning semantics in the face of retries, crashes, and re-enqueued jobs.

### 6.4 Entity Extraction and Canonicalization

The first substantive stage of reflection extracts named entities from the episode text. The extraction uses LLM-structured output: the model is prompted with the episode text and returns an array of entities with names and types (person, organization, project, tool, concept, location, event).

If the initial extraction produces a low coherence score — assessed by a separate quality check — the system automatically retries with a refinement prompt that includes the first attempt's output and asks the model to correct and improve it. If the LLM fails entirely (circuit breaker open, timeout, malformed response), a heuristic fallback extracts entities using regex-based detection of proper nouns, technology terms, and activity patterns. The fallback produces lower-quality extractions but prevents the pipeline from stalling on LLM unavailability.

Extracted entities are persisted to the graph using merge semantics keyed on lowercase name and tenant ID. This means that "Alice Chen," "alice chen," and "ALICE CHEN" all resolve to the same entity node. Each extracted entity is linked to its source episode via a PARTICIPATES_IN relationship.

### 6.5 Entity Deduplication

After extraction, newly created entities are checked against existing graph residents for duplicates. The deduplication uses embedding similarity: entity name embeddings are compared, and pairs exceeding a similarity threshold (default: 0.85) are candidates for merging.

Merge operations collapse duplicate entities into a single canonical entity. All relationships pointing to the duplicate are redirected to the canonical entity. Aliases are preserved. The merge executes inside a graph transaction to ensure atomicity. Vector index cleanup for the removed entity runs post-commit with best-effort semantics — a failure to clean up vectors is logged but does not fail the merge.

Identity resolution happens early in the pipeline to prevent downstream fragmentation. If deduplication were deferred, association inference would create relationships between duplicate entities, cognitive extraction would link insights to the wrong entity, and the graph would accumulate structural debt that compounds over time.

### 6.6 Association Inference

Association inference creates weighted edges between entities that appear together in context. Two association types are inferred.

**Co-occurrence associations** link entities that appear in the same episode. If "Alice" and "API redesign" both participate in the same episode, a CO_OCCURS edge is created (or strengthened, if one already exists) between them. Co-occurrence is the most basic associative signal: entities that are discussed together are probably related.

**Semantic associations** link entities whose embeddings are similar above a configurable threshold, even if they have not co-occurred in the same episode. This captures relationships like "Postgres" and "MySQL" — semantically similar entities that may appear in different conversations.

Associations are edges, not nodes. Each edge carries strength, confidence, signal provenance (which process created it), rationale (why the association was inferred), and temporal metadata. On collision — when an association already exists between two entities — the merge policy applies: strength takes the maximum, confidence takes the maximum, signals and provenance take the set union, and the access count is incremented. This policy is deterministic and idempotent: re-running association inference for the same episode produces the same graph state.

### 6.7 Cognitive Structure Extraction

Beyond entities and associations, reflection extracts higher-order cognitive structures via LLM. These structures represent the interpretive layer of memory — not just what entities were mentioned, but what the agent and user were trying to accomplish, what they decided, and what they learned.

The extraction produces nodes of nine types: Goals (identified objectives with priority and status), Plans (action sequences with steps and status), Decisions (choices made with rationale), Insights (learnings and observations), Concepts (abstract ideas with definitions), Contexts (situational frames), Events (significant occurrences), Patterns (recurring structures), and Trends (directional changes over time).

Each cognitive node is linked to its source episode via an EXTRACTED_FROM relationship, establishing provenance. Cognitive nodes are first-class graph citizens: they carry embeddings, participate in spreading activation and context resonance, and are subject to Hebbian reinforcement and decay like any other node type.

### 6.8 Semantic Relationship Construction

Association inference captures co-occurrence and similarity. Semantic relationship construction layers meaning on top of raw association by creating typed edges that encode specific relational semantics.

The pipeline infers relationships including CAUSES (one entity or event causes another), ENABLES (one entity or condition enables another), CONTRADICTS (two entities or claims are in tension), SIMILAR_TO (semantic similarity beyond co-occurrence), and PRECEDES (temporal ordering between events or decisions). These typed edges link entities to cognitive structures and to each other, forming a semantic web that spreading activation can traverse with type-aware weighting.

### 6.9 Mention Tracking and Salience Signals

Mention tracking maintains a record of which entities are mentioned in which episodes. For each entity identified during extraction, a MENTIONS relationship is created from the episode to the entity. The entity's `last_accessed` timestamp and `access_count` are updated.

These signals serve two downstream purposes. In recall, recency weighting uses `last_accessed` to bias seed selection toward recently relevant entities. In introspection, mention frequency and recency inform maintenance decisions — frequently mentioned entities are less likely to be pruned; rarely mentioned entities are candidates for consolidation or decay.

### 6.10 Narrative Snapshot Orchestration

Narratives are compressed summaries that span multiple episodes. They serve as a form of memory consolidation: as episodes accumulate, accessing individual episodes becomes less efficient than accessing a compressed summary of what happened over a period or topic.

The snapshot orchestrator evaluates, after each reflection run, whether the current state warrants creating a new narrative. Triggers include session end (summarize the session), time-based intervals (daily or weekly summaries), and content thresholds (a sufficient number of new episodes or entities since the last narrative).

When a narrative is warranted, the orchestrator collects the relevant episodes, generates a compressed summary via LLM, and persists it as a Narrative node with scope metadata (session, day, or week), a coverage score, an episode count, and temporal validity markers. The narrative is linked to its source episodes via SUMMARIZED_BY and DERIVES_FROM relationships.

Narratives participate in recall like any other node type. They carry content and context vectors, are indexed for both vector and fulltext search, and can be activated through spreading activation. For queries that span a broad temporal range ("What has the team been working on this week?"), narratives provide a more efficient recall path than activating dozens of individual episodes.

### 6.11 Context Vector Recomputation

The final stage of the reflection pipeline recomputes context vectors for all nodes affected during the current run. When reflection creates new entities, new associations, or new cognitive structures, the graph topology changes — and context vectors, which encode neighborhood semantics, must be updated to reflect the new structure.

The recomputation aggregates neighbor content vectors, weighted by relationship strength, and stores the result as the node's context vector. This is an eventually consistent operation: the recomputation runs after all structural changes have been committed, and failures are logged but do not fail the pipeline. If a context vector recomputation fails, the affected nodes will have stale context vectors until the next successful recomputation — either during the next reflection run or during an introspection maintenance cycle.

> **Algorithm 4: Reflection Pipeline**
>
> **Input:** episode ID *E*, tenant context *T*
>
> **Output:** enrichment summary (entities extracted, merged, associations created, cognitive nodes extracted, etc.)
>
> 1. **Idempotency gate:** query OpsLedger for `reflection:orchestrator:E`. If applied, return early.
> 2. **Load context:** retrieve episode, turns, and tool execution results from graph.
> 3. **Entity extraction:** LLM extraction with coherence refinement; heuristic fallback on LLM failure. Persist entities with PARTICIPATES_IN edges.
> 4. **Entity deduplication:** embedding similarity → merge duplicates → redirect references.
> 5. **Association inference:** co-occurrence and semantic associations → create/merge weighted edges.
> 6. **Cognitive extraction:** LLM extraction of goals, plans, decisions, insights, patterns → persist with EXTRACTED_FROM edges.
> 7. **Semantic relationships:** infer typed edges (CAUSES, ENABLES, CONTRADICTS, etc.) between entities and cognitive structures.
> 8. **Mention tracking:** create MENTIONS edges → update last_accessed and access_count.
> 9. **Narrative evaluation:** assess whether compression is warranted → if yes, generate and persist Narrative node.
> 10. **Context vector recomputation:** recompute context vectors for all affected nodes. Non-fatal on failure.
> 11. **Idempotency record:** mark `reflection:orchestrator:E` as applied in OpsLedger with summary.

---

## 7. Hebbian Learning: Plasticity, Reinforcement, and Forgetting

A graph with fixed-weight edges is a static structure. It cannot model the fact that some relationships are more relevant than others, that relevance changes over time, or that the act of using a relationship should influence its future accessibility. Hebbian learning provides the plasticity that transforms a static graph into an adaptive one.

The name references Donald Hebb's principle — "neurons that fire together, wire together" — but the implementation makes no claims of biological fidelity. The principle is used as a structural metaphor: edges between nodes that are co-activated during recall or co-extracted during reflection are strengthened; edges that go unused decay over time. The result is a memory graph that adapts to reflect actual patterns of use.

### 7.1 Reinforcement

When nodes are co-activated — during recall (appearing together in the spreading activation pattern) or during reflection (extracted from the same episode) — the edges connecting them are strengthened.

The update rule is bounded:

> *w*_new = *w* + η × (1 − *w*)

where *w* is the current edge weight, and η (eta_learn) is the learning rate, set to 0.1 by default. The term (1 − *w*) ensures that reinforcement has diminishing returns: an edge at weight 0.5 gains 0.05 per reinforcement (reaching 0.55), while an edge at weight 0.9 gains only 0.01 (reaching 0.91). Weights asymptotically approach 1.0 but never exceed it. This means that early reinforcements have more impact than later ones — a desirable property, since the first few co-activations carry the most informational value.

Reinforcement is triggered by three sources: recall co-activation (nodes that appeared together in the spreading activation pattern), reflection co-occurrence (entities and cognitive structures extracted from the same episode), and explicit reinforcement (direct API calls, used rarely for manual corrections).

### 7.2 Decay

Edges that are not accessed decay over time, modeling the fading of unused memory traces. The decay function follows a bell-curve model:

> decay_factor = exp(−((days_since_access − peak)² / (2 × σ²)))
>
> *w*_new = max(*w*_floor, *w* − η_decay × decay_factor)

where peak = 30 days (the point of maximum decay), σ = 15 days (the spread of the decay curve), η_decay = 0.05 (the decay rate), and *w*_floor = 0.1 (the minimum weight).

The bell-curve shape is deliberate. Very recently accessed edges decay slowly — they may still be relevant. Edges around 30 days of disuse experience the strongest decay — they are old enough to be potentially irrelevant but recent enough that their removal improves signal-to-noise ratio. Very old edges also decay slowly — they have already reached near-floor weights, and further decay provides diminishing benefit.

The weight floor is the most important parameter. By ensuring that no edge ever reaches zero, the floor preserves the possibility of re-activation. An association that faded to 0.1 over months of disuse can still be traversed by spreading activation if the activation energy is sufficient. This models the cognitive experience of an old memory being triggered by a strong enough cue — faded but not gone.

### 7.3 Queued and Batched Plasticity

Reinforcement events are generated on the recall hot path — every recall that produces co-activated node pairs generates reinforcement signals. Executing these reinforcements synchronously would add latency to every recall operation.

The architecture separates signal generation from signal execution. Co-activated pairs are enqueued to a HebbianReinforcementQueue — an in-memory buffer that accumulates reinforcement events with metadata (source ID, target ID, trigger type, timestamp). The queue is flushed periodically in configurable batches (default batch size: 100, default flush interval: 5 seconds) by the introspection loop, which executes the reinforcement updates as a maintenance operation.

This design means that Hebbian reinforcement is eventually consistent — there is a brief delay between co-activation and edge strengthening — but recall latency is unaffected by the cost of graph writes.

### 7.4 Integration Across All Three Loops

Hebbian learning is the mechanism that ties the three cognitive loops together at the substrate level.

**Recall** generates reinforcement signals. When nodes are co-activated during retrieval, their connecting edges are nominated for strengthening. This means that the act of remembering shapes the graph that future recall will traverse — a positive feedback loop that causes frequently useful connections to become dominant.

**Reflection** generates reinforcement signals. When entities are co-extracted from the same episode, or when cognitive structures are linked to the entities they reference, the connecting edges are nominated for strengthening. This means that the act of learning reinforces the structure it creates.

**Introspection** executes both reinforcement and decay. The HebbianReinforcementOperation flushes the reinforcement queue and applies the bounded update rule. The HebbianDecayOperation scans for edges that have not been accessed within a configurable window and applies the bell-curve decay. Both operations are scheduled by the introspection loop's decision engine, ensuring that plasticity is executed on a sustainable cadence rather than continuously.

The result is an adaptive graph. Edges that are used frequently — through recall co-activation, reflection co-occurrence, or both — strengthen toward 1.0. Edges that fall into disuse decay toward the floor. The graph's weight distribution shifts over time to reflect the user's actual patterns of interaction, prioritizing connections that have proven useful and allowing connections that have not to fade without disappearing entirely.

### 7.5 Observability and Stability

Four metrics track the health of the plasticity system: total reinforcement events, total decay events, current queue size, and average edge weight across the graph. Health checks monitor for two failure modes. Runaway strengthening — a drift of average weight toward 1.0 — would indicate that reinforcement is outpacing decay, reducing the discriminative power of edge weights. Weight collapse — a drift of average weight toward the floor — would indicate that decay is outpacing reinforcement, reducing the graph's ability to prioritize any connection over another. Neither failure mode has been observed in production, but the monitoring is in place to detect them early.

> **Algorithm 5: Hebbian Plasticity**
>
> **Reinforcement:**
> Given co-activated pair (*a*, *b*) with current edge weight *w*:
> *w*_new = *w* + η_learn × (1 − *w*)
>
> **Decay:**
> Given edge (*a*, *b*) with current weight *w* and days since last access *t*:
> decay = exp(−((*t* − peak)² / (2σ²)))
> *w*_new = max(*w*_floor, *w* − η_decay × decay)
>
> **Constants:** η_learn = 0.1, η_decay = 0.05, peak = 30, σ = 15, *w*_floor = 0.1
>
> **Triggers:** recall co-activation → enqueue; reflection co-occurrence → enqueue; introspection → flush queue and execute decay
>
> **Batching:** reinforcement events are queued in-memory and flushed in configurable batches to preserve recall latency

---

## 8. Autonomous Introspection: Memory That Maintains Itself

Long-lived memory systems degrade. This is not a risk to be mitigated — it is an inevitability to be managed. Graphs develop orphaned nodes when vector indices drift out of sync. Entities fragment when the same person is extracted under different names across months of conversation. Narratives become stale when new episodes accumulate without triggering recompression. Backbone relationships break when session linking fails silently. Associations weaken below useful thresholds.

In a system with dozens of nodes, these pathologies are visible through inspection. In a system with thousands, they are invisible until recall quality degrades. The introspection loop exists to detect and repair these pathologies continuously, without human intervention.

### 8.1 The Loop

The introspector runs as a continuous agent cycling through four phases: observe, decide, act, and learn. Each cycle begins with observation, produces a decision, executes an operation, and records the outcome. The loop then sleeps for a configurable interval (default: determined by the decision engine's urgency assessment) before beginning the next cycle. Errors trigger a backoff to prevent thrashing.

### 8.2 Observation: Memory Health Monitoring

Observation collects metrics across four signal categories.

**Structural signals** assess the integrity of the graph's physical structure: node counts by label, relationship counts by type, vector-graph parity (the ratio of nodes with valid vector embeddings to total nodes in the graph), and orphaned node counts (nodes with no relationships, which represent fragmentation).

**Semantic signals** assess the quality of the graph's knowledge content: the distribution of association strengths (too many weak associations indicates insufficient pruning), entity fragmentation (too many entities with similar names indicates insufficient deduplication), narrative staleness (narratives that have not been updated despite new episodes in their scope), and cross-cluster connectivity (the density of paths between graph communities).

**Temporal signals** track the dynamics of graph evolution: memory age distribution (how old the newest and oldest nodes are), recency of access (how recently nodes have been read), and reflection throughput and lag (how quickly the reflection pipeline is processing the queue).

**Performance signals** track operational health: average query duration and process memory usage.

All metric collectors include error handling with fallback values. A single query failure — a timed-out Cypher query, a vector index unavailability — does not crash the introspection loop. The affected metric is reported with a fallback value and a warning, and the decision engine proceeds with the available data.

### 8.3 The Decision Engine

The decision engine determines which maintenance operation to execute on each cycle. It uses a three-tiered architecture that balances urgency, coverage, and strategic reasoning.

**Tier 1: Critical Deterministic Checks.** The first tier evaluates a fixed set of critical conditions that require immediate response: missing core relationships (backbone links that should exist but don't), severe vector-graph parity gaps (below 80%, indicating that a significant fraction of nodes lack valid embeddings), and orphan explosions (orphan count exceeding 30% of total nodes). If any critical condition is detected, the corresponding emergency operation is selected immediately without consulting the heuristic or strategic tiers. Critical operations include emergency relationship repair, vector backfill, and orphan cleanup.

**Tier 2: Urgency-Based Scoring.** If no critical condition is detected, the second tier evaluates maintenance operations using configurable heuristic thresholds. Each operation type has associated thresholds (for example, association pruning is triggered when the count of weak associations exceeds a threshold). Operations are scored by urgency, and a starvation protection mechanism ensures that no operation is neglected indefinitely: the longer an operation goes without being selected, the higher its priority multiplier grows. This prevents scenarios where a single high-urgency condition monopolizes the maintenance budget while other operations atrophy.

**Tier 3: LLM-Guided Reasoning.** If neither critical conditions nor heuristic thresholds trigger an operation, the third tier engages an LLM for strategic reasoning. A schema-aware prompt is composed with the current health metrics, operational constraints, recent learning insights, and the list of available operations. The model returns a JSON response specifying the recommended operation and a confidence score. The confidence score is blended with historical effectiveness statistics before the recommendation is accepted — an operation that the LLM recommends with high confidence but that has historically low success rates is downgraded.

### 8.4 Maintenance Operations

The introspector's maintenance operations fall into four categories.

**Structural-critical operations** address conditions that, if unresolved, will directly degrade recall quality. Emergency relationship repair detects and restores missing core relationships (for example, PARTICIPATES_IN links between episodes and entities that were mentioned in those episodes but lack the relationship). Vector backfill generates and stores embeddings for nodes that are missing them. Orphan cleanup removes or relinks nodes that have lost all graph connectivity.

**Structural-enhancement operations** improve the graph's connective properties without addressing immediate failures. The symbiosis bridge engine (Section 8.5) creates cross-cluster connections. Connectivity enhancement strengthens paths between loosely connected regions.

**Content-maintenance operations** keep the graph's semantic content accurate and current. Narrative cleanup detects and removes duplicate narratives (identified by embedding similarity), orphaned narratives (no longer linked to source episodes), and superseded narratives (older versions that have been replaced). Association pruning removes weak SIMILAR edges that fall below configurable strength and signal thresholds while respecting a protected relationship set that is never touched. Memory decay executes Hebbian decay (Section 7.2) on stale edges. Temporal hygiene updates validity periods and access metadata.

**Content-enhancement operations** enrich the graph with new structure. Community refresh re-runs community detection to update cluster assignments. Entity consolidation (currently a gated placeholder) will merge entities that deduplication missed.

### 8.5 Knowledge Symbiosis: Bridging Disconnected Clusters

The symbiosis bridge engine addresses a specific structural pathology: disconnected knowledge clusters. The reflection pipeline enriches episodes individually, creating dense clusters of entities and relationships around specific conversations. But conversations about related topics that happened weeks apart may produce clusters with no connecting edges — knowledge islands that spreading activation cannot bridge.

The engine operates in six stages. First, community detection (Neo4j GDS label propagation) discovers clusters in the graph. Second, community profiles are constructed: central entities, candidate node IDs, and representative summaries. Third, candidate community pairs are scored on coherence, size balance, and overlap ratio — pairs that already share substantial structure are skipped. Fourth, the highest-scoring pairs are sent to an LLM with a structured prompt requesting a bridge proposal: a summary, rationale, compatibility score, and specific node connections. Fifth, if the LLM is unavailable, a deterministic fallback synthesizes a conservative bridge based on shared entity types and embedding similarity. Sixth, the bridge is persisted as a Bridge node with its own vector embedding, connection edges to nodes in both communities (keyed by role: source, target, related), compatibility metadata, and provenance.

Bridge nodes give spreading activation semantic shortcuts. An activation pattern that would previously terminate at the boundary of one community can now traverse through a bridge to a related community — surfacing memories that are related by high-level theme rather than by direct co-occurrence.

### 8.6 Safety and Idempotency

All maintenance operations execute with safety constraints. A set of protected relationship types is defined at configuration time and enforced before any destructive operation — protected relationships are never pruned, decayed, or removed. All operations generate idempotency keys scoped to time windows (minute or hour buckets) to prevent over-execution: the same operation cannot run twice within its idempotency window even if the decision engine recommends it. Destructive operations (association pruning, orphan cleanup) execute inside graph transactions with rollback handling.

### 8.7 Learning

Every operation outcome is recorded in the OpsLedger with structured details: operation type, priority, duration, confidence, items processed, items affected, error information if applicable. A rolling in-memory buffer of the last 100 outcomes provides quick access to recent statistics for heuristic evaluation.

The learning system scores operation effectiveness as a composite of success rate, priority fulfillment, duration efficiency, and decision confidence. Operations with success rates below 0.7 or effectiveness scores below 0.5 are deprioritized in future decisions — the starvation protection mechanism will still eventually run them, but they are weighted lower in the urgency scoring.

Insight summaries from recent outcomes are included in the Tier 3 LLM prompt, providing the strategic reasoning layer with information about what has worked recently and what has not. This creates a feedback loop: the introspector's decisions are informed by its own operational history, allowing it to adapt its maintenance strategy over time.

> **Algorithm 6: Introspective Maintenance Loop**
>
> **Loop:** repeat continuously with configurable sleep interval
>
> 1. **Observe:** collect health metrics (structural, semantic, temporal, performance). On metric collection failure, use fallback values and continue.
> 2. **Decide:**
>    - Tier 1: evaluate critical conditions. If any are met, select emergency operation → go to step 3.
>    - Tier 2: score operations by heuristic urgency with starvation protection. If any exceed threshold, select highest → go to step 3.
>    - Tier 3: compose LLM prompt with metrics, constraints, and learning insights. Parse response. Blend confidence with historical stats. Select if confidence exceeds threshold → go to step 3.
>    - If no operation selected: sleep and restart loop.
> 3. **Act:** check idempotency window. If operation already executed in current window, skip. Otherwise, execute operation with safety constraints (protected relationships, transaction boundaries, bounded scope).
> 4. **Learn:** record outcome in OpsLedger. Update rolling effectiveness statistics. Generate insight summary.
> 5. **Sleep:** duration determined by urgency assessment. On error, apply backoff multiplier.
## 9. Security and Multi-Tenant Isolation

A cognitive memory system that stores conversations, extracts entities, infers relationships, and maintains a knowledge graph is, by definition, a sensitive data system. This section describes the isolation and safety mechanisms that make Aion viable in multi-tenant environments. It is deliberately brief — the contribution of this paper is architectural, not security-focused — but these mechanisms are essential to the existence-proof claim.

### 9.1 Tenant and Workspace Isolation

Data isolation is enforced at two levels. Tenants are hard boundaries: every node in the graph carries a `tenant_id`, and every query is scoped to the requesting tenant. There is no cross-tenant data access path, regardless of graph traversal depth or vector search range.

Workspaces are soft boundaries within a tenant. Entities extracted in one workspace are visible within that workspace but not in others (unless the entities are structural backbone entities, which span the tenant). Sessions are linked to workspaces via WITHIN_WORKSPACE relationships, and recall queries are scoped to the requesting workspace. This allows organizations to maintain separate knowledge graphs for different teams or projects while sharing a common infrastructure.

### 9.2 Authorization Model

Fine-grained authorization is mediated by OpenFGA, a relationship-based access control system. The authorization model defines relationships between users, workspaces, sessions, and memory nodes. Policy operations — grant, revoke, check, and list — are exposed as first-class API endpoints on the memory-engine.

The model supports hierarchical permission inheritance: a user who has access to a workspace inherits access to sessions within that workspace, and to episodes and entities linked to those sessions. This mirrors the natural permission structure of organizational knowledge — team members can access their team's memory, but not other teams' memory, unless explicitly granted.

### 9.3 Safety Layer

PII detection and redaction operate at ingestion time, before any enrichment pipeline processes the content. The safety analysis runs as part of the store flow, detecting patterns that match personally identifiable information categories. Detected PII is flagged on the node (hasPII, pii_types) and can be redacted or fingerprinted according to policy.

The redaction-first posture means that by the time the reflection pipeline extracts entities and infers associations, PII has already been handled. This prevents the graph from accumulating unredacted sensitive information as a side effect of knowledge enrichment.

---

## 10. The Next Primitive: Engrams and Pattern-Centric Memory

> **Implementation Status: Conceptual / Research.** The mechanisms described in this section are designed and architecturally integrated at the type level but are not yet running in production. This section is included because the architecture was designed to support these mechanisms, and because they illustrate both the ceiling of the current system and the direction of its growth.

### 10.1 The Ceiling of Node-Centric Memory

The current architecture represents memory as a graph of nodes — episodes, entities, concepts, decisions — connected by weighted edges. Recall operates by activating portions of this graph and returning the activated nodes. Hebbian learning strengthens edges between co-activated nodes. Context resonance discovers nodes with similar relational neighborhoods.

This node-centric approach has a ceiling. Recall produces transient activation patterns — coherent configurations of co-activated nodes — but these patterns vanish after the query. They influence the graph indirectly, through Hebbian reinforcement of co-activated edges, but the pattern itself is not preserved. A situation that the agent has encountered many times — a recurring meeting structure, a repeated debugging workflow, a familiar stakeholder negotiation — produces strengthened edges between its constituent nodes, but the *pattern as a whole* is never represented as a first-class object.

This means that the system cannot reason about patterns directly. It cannot say "this situation resembles the one from two months ago" by matching the current activation against a stored pattern. It cannot complete a partially activated pattern by filling in the components that are missing from the current query but present in the stored trace. It cannot abstract across multiple similar patterns to form schemas that generalize beyond individual episodes.

### 10.2 From Nodes to Patterns: The Engram

An engram is the proposed solution to this ceiling. Formally, an engram is a persistent representation of a recurring activation pattern: a record of which nodes co-activated, with what weights, in what relational configuration. Where a node represents a single memory element (an entity, an episode, a decision), an engram represents a *memory trace* — the minimal sufficient pattern that, when reactivated, reconstitutes a coherent memory experience.

An engram encodes its constituent nodes and their per-node activation weights, an activation signature (the centroid vector of the pattern), a consolidation state tracking how stable the pattern has become, and stability and confidence measures reflecting how consistently the pattern has been reproduced.

The key shift is that spreading activation would evolve from an ephemeral retrieval mechanism to a detection mechanism that can persist what it finds. Currently, activation patterns are computed on each query and discarded. With engrams, repeated activation of similar patterns would trigger the formation of a persistent engram — the pattern itself would become a graph citizen, indexable, retrievable, and subject to the same lifecycle processes (reinforcement, decay, consolidation) as any other node.

### 10.3 Formation, Consolidation, and Recall

Engram formation would be triggered when the reflection or introspection loop detects that a similar activation motif has recurred above a frequency and coherence threshold. Formation is gated — engrams are earned through repeated experience, not eagerly created from every activation. This prevents the engram layer from becoming a redundant copy of the graph.

Engrams would progress through consolidation stages: labile (recently formed, easily modified), stabilizing (accumulating evidence, less malleable), and consolidated (stable, deeply integrated with semantic memory). Retrieval of a consolidated engram could trigger reconsolidation — a brief return to the labile state where the pattern can be updated with current context before re-stabilizing. This models the neuroscience finding that recalled memories become temporarily modifiable.

Engram-aware recall would operate through pattern completion. A partial cue that activates some of an engram's constituent nodes would, if the overlap exceeds a threshold, trigger retrieval of the full engram — filling in the components that the current query did not explicitly activate. Competitive selection between multiple matching engrams would ensure that the strongest match wins. Engrams could also seed or bias graph-level spreading activation, guiding the standard recall process toward known patterns.

### 10.4 Schema Abstraction

As engrams accumulate, multiple engrams covering similar situations could be abstracted into higher-level schemas — generalized templates with variable slots. A "sprint planning meeting" schema, for example, might have slots for participants, discussion topics, decisions made, and action items, abstracted from dozens of specific sprint planning engrams. Schemas would enable prediction (anticipating what a new sprint planning meeting might involve) and efficient encoding (storing only the deviations from the schema rather than the full pattern).

### 10.5 Integration with Existing Loops

The engram concept integrates naturally with the existing three-loop architecture. Recall would gain pattern completion and competitive engram retrieval. Reflection would gain a pattern detection stage that proposes engram candidates from recurring activation motifs. Introspection would gain consolidation, decay, and replay operations for the engram lifecycle. Hebbian learning would remain the substrate-level plasticity mechanism, operating on edges; engrams would operate one layer above, on patterns.

---

## 11. What This Enables for Agents

The architectural mechanisms described in this paper — constructive recall, asynchronous reflection, autonomous introspection, Hebbian plasticity, context resonance, and the structural backbone — combine to produce agent capabilities that are qualitatively different from those available through conventional retrieval-augmented approaches.

### 11.1 Persistent Identity Across Sessions

An agent operating on Aion's memory substrate maintains a continuous model of its user's context across sessions. The structural backbone links sessions to users and workspaces. Hebbian reinforcement strengthens edges between frequently co-activated entities, creating a weighted network that reflects the user's ongoing concerns. Narrative compression summarizes interaction arcs at multiple temporal scales. The result is that when a user returns after days or weeks, the agent can recall not just what was said (episodes) but what was discussed (entities), what was decided (cognitive structures), how the conversation evolved (narratives), and what is most currently relevant (recency-weighted recall with Hebbian-adapted weights).

### 11.2 Contextual Recall Beyond Similarity Search

Context resonance gives agents access to a form of recall that is not available through any combination of vector search and keyword matching. By computing the centroid of activated context vectors and searching for nodes with similar relational neighborhoods, context resonance surfaces memories that are related to the *shape* of the current thought — not its content.

In practice, this means an agent discussing a project deadline may recall a different project with similar team dynamics and stakeholder pressures, not because the projects share keywords but because the relational neighborhoods of their constituent entities are similar. The resonant bucket in the MemoryPack delivers these associations to the agent's reasoning system, providing the kind of tangential-but-relevant context that human memory surfaces naturally.

### 11.3 Self-Healing Memory

The introspector's autonomous maintenance loop addresses the operational reality that memory graphs degrade over time. Without it, every long-running agent deployment would eventually require manual inspection and repair of the knowledge graph — a task that does not scale.

With introspection, the system monitors its own health, detects pathologies (orphaned nodes, fragmented entities, stale narratives, disconnected clusters), selects and executes appropriate repairs, and learns from the outcomes to improve future decisions. Bridge creation connects knowledge islands that reflection alone cannot link. Decay removes noise. Narrative rotation keeps summaries current. The result is a memory system that can operate unattended for extended periods without accumulating structural debt.

### 11.4 Explainability and Provenance

Every memory recalled by the system is traceable. The rationale bucket in the MemoryPack documents why each memory was surfaced — which retrieval method produced it, through which activation path, with what score. Entities carry their extraction method and reasoning. Cognitive nodes carry EXTRACTED_FROM relationships to their source episodes. Narratives carry DERIVES_FROM relationships to the episodes they summarize.

This provenance chain means that an agent can not only recall that "the API redesign was decided in Sprint 12" but can trace that fact back to the specific episode where it was extracted, the entity extraction service that identified it, and the cognitive extraction step that classified it as a Decision. For enterprise applications where auditability matters, this traceability is essential.

---

## 12. Operational Guarantees

The existence-proof claim requires not just that the architecture works in demonstration but that it survives in production. This section describes the guarantees that make sustained operation possible.

### 12.1 Idempotent Consolidation

The OpsLedger — a Postgres-backed operations ledger — provides exactly-once semantics for all enrichment and maintenance operations. Every reflection pipeline run is gated by a key (`reflection:orchestrator:{episodeId}`) that is checked before processing and marked on completion. Entity merges carry their own keys. Introspection operations carry time-bucketed keys. The result is that any operation can be safely retried, re-enqueued, or re-run without producing duplicate effects in the graph. This is the foundation on which crash recovery and queue-based retry semantics rest.

### 12.2 Failure Isolation

The reflection pipeline is designed so that each stage fails independently. A failure in cognitive extraction does not block entity deduplication. A failure in narrative compression does not corrupt the entities and associations already committed. Non-critical operations — most prominently, context vector recomputation — fail gracefully without aborting the pipeline.

The introspection loop applies the same principle: a failed maintenance operation is recorded in the OpsLedger, the error is logged, a backoff is applied, and the loop continues. A single operation failure does not halt autonomous maintenance.

### 12.3 Bounded Recall

All recall stages respect explicit limits. Seed selection is bounded by a configurable maximum. Spreading activation terminates on node count limits, activation thresholds, or iteration limits. Context resonance returns at most *k* resonant nodes above a similarity threshold. The MemoryPack imposes per-category limits (max facts, max episodes, max narratives).

No recall operation can consume unbounded time or tokens, even against a large and densely connected graph. Budget consumption is logged for monitoring and anomaly detection.

### 12.4 Circuit-Breaking

LLM calls — used in cue extraction, entity extraction, cognitive extraction, narrative compression, and introspection's Tier 3 decision engine — are protected by a circuit breaker. After a configurable number of consecutive failures (default: 5), the circuit opens and subsequent calls fast-fail for a cooldown period (default: 60 seconds) without attempting the network call.

Both reflection and introspection have heuristic fallbacks for when LLM calls are unavailable. Entity extraction falls back to regex-based proper noun detection. Introspection's decision engine falls back to Tier 2 heuristic scoring. Recall's cue extraction falls back to keyword extraction from the query text. The system degrades gracefully: recall continues to function, enrichment quality decreases, and normal operation resumes automatically when the circuit closes.

---

## 13. Limitations and Non-Goals

### 13.1 What This Paper Does Not Claim

This paper does not claim biological fidelity. The cognitive metaphors used throughout — Hebbian learning, engrams, consolidation, activation — are structural inspirations drawn from neuroscience, not claims about how biological neural systems function. The architecture borrows the *shape* of these mechanisms because the shape is useful, not because the biology is being modeled.

This paper does not claim benchmark supremacy. No comparative evaluation against other memory systems is presented. The architectural claims are qualitative: that these mechanisms are necessary for long-lived agent memory, that they can be implemented in a production system, and that they produce stable behavior as the graph grows. Formal benchmarking against alternative approaches is valuable future work but is outside the scope of this existence proof.

This paper does not claim minimal latency or cost. Dual-pass recall, LLM-based reflection, and autonomous introspection are more expensive than a simple vector store with nearest-neighbor search. The paper's claim is that the tradeoff is worthwhile: the additional cost buys recall quality that does not degrade at scale, learning that adapts the graph without retraining, and maintenance that does not require human operators. Whether this tradeoff is appropriate depends on the application's requirements for memory longevity and cognitive depth.

### 13.2 Known Limitations

**Cold start.** Context resonance and community detection require a critical mass of nodes and edges to become effective. In a fresh graph with a handful of episodes, context vectors are sparse and community structure is absent. The system's cognitive mechanisms become progressively more effective as the graph grows, but the first hours of operation are essentially vector-search-only.

**Reflection latency.** Because reflection is asynchronous, recently stored episodes are not immediately enriched. An episode stored at time *t* may not have its entities extracted, associations inferred, and narratives evaluated until time *t* + Δ, where Δ depends on queue depth and reflection pipeline duration. Real-time learning is limited to the Hebbian reinforcement queue, which strengthens existing edges but does not create new structure. For applications that require immediate knowledge integration, this latency is a limitation.

**LLM dependency.** The quality of entity extraction, cognitive structure extraction, and narrative compression is gated on the capability of the LLM used for these operations. Heuristic fallbacks provide functional but lower-quality alternatives. The system is designed to degrade gracefully when the LLM is unavailable, but it cannot match LLM-quality extraction with heuristics alone.

**Cost at scale.** Dual vector representations double vector storage requirements. Spreading activation involves graph traversal proportional to the activation budget. LLM-based introspection decision-making adds ongoing inference cost. These costs are manageable at moderate scale but create pressure at very large graph sizes. Cost optimization — through selective vector computation, adaptive activation budgets, and intelligent introspection scheduling — is ongoing work.

### 13.3 Open Problems

Several problems remain open in the current architecture.

**Dynamic budget allocation.** Recall currently operates with static budgets — fixed seed counts, activation limits, and resonance thresholds. Adaptive budgets that adjust based on query complexity, graph density, or time pressure would improve both quality and efficiency.

**Engram implementation and evaluation.** The engram concept (Section 10) is designed but not implemented. Building, evaluating, and iterating on the engram layer is a primary direction for future work.

**Cross-tenant knowledge transfer.** The current architecture maintains strict tenant isolation. In scenarios where knowledge learned in one workspace or tenant could benefit another (for example, general best practices versus project-specific knowledge), the system has no mechanism for controlled knowledge transfer. Designing such a mechanism while preserving isolation guarantees is an open research problem.

**Formal evaluation methodology.** There is no established benchmark for cognitive memory quality in AI agents. Developing evaluation frameworks that measure recall coherence over time, learning fidelity, maintenance effectiveness, and the value of associative mechanisms over baseline retrieval would strengthen the empirical foundations of this work.

---

## 14. Conclusion

Memory is not storage. It is a process — a set of concurrent operations that construct relevance from experience, transform raw interaction into structured knowledge, and maintain the integrity of that knowledge over time. This paper has presented Aion, a cognitive memory architecture organized around this principle, and has described its mechanisms in sufficient detail to serve as a reference for practitioners building similar systems.

The architecture is built on three concurrent loops. The recall loop constructs relevant context from a query through cue extraction, hybrid search, spreading activation, and context resonance — delivering a categorized MemoryPack rather than a ranked search result. The reflection loop transforms raw experience into structured knowledge through a staged, idempotent pipeline that extracts entities, infers associations, identifies cognitive structures, constructs semantic relationships, and compresses narratives. The introspection loop monitors the memory graph's health and executes maintenance autonomously through a self-improving observe-decide-act-learn cycle.

Five design constraints govern the architecture, each discovered empirically. Memory grows, so associative mechanisms must prevent relevance collapse. Ingestion is not learning, so storage and reflection must be decoupled. Maintenance cannot be manual, so the system must maintain itself. Forgetting is a feature, so decay must be active and intentional. Connectivity is a prerequisite, so a structural backbone must ensure that spreading activation can traverse the graph.

The architecture's key mechanisms — context resonance for associative recall beyond keyword similarity, Hebbian plasticity for use-dependent graph adaptation, autonomous introspection with a three-tiered decision engine, and knowledge symbiosis bridging for connecting disconnected clusters — are implemented and running. They address specific failure modes that emerge in long-lived agent memory systems: relevance collapse at scale, structural degradation over time, and the unsustainability of manual curation.

The engram concept represents the natural next step: moving from a node-centric memory, where activation patterns are transient and structure is the only persistent representation, to a pattern-centric memory, where recurring activation motifs are themselves first-class objects that can be stored, retrieved, consolidated, and abstracted. This extension is designed but not yet implemented. Its integration with the existing three-loop architecture — as a detection layer in reflection, a retrieval mechanism in recall, a lifecycle target in introspection, and a layer above Hebbian plasticity — is architecturally straightforward, and its realization is the primary direction for future work.

This paper offers Aion as an existence proof. The architecture works. The design constraints are real. The mechanisms are transferable. The claim is not that this is the only way to build cognitive memory for AI agents, but that it is one way — a way that has been implemented, deployed, and observed to produce stable, coherent behavior as the memory graph grows from zero to thousands of nodes across extended periods of operation.

---

## Appendices

### Appendix A: Reference Architecture

The system comprises three deployable services sharing common infrastructure.

**Services:**

| Service | Type | Description |
|---------|------|-------------|
| memory-engine | HTTP API | Primary memory interface: recall, store, search, session management, policy operations |
| reflection-engine | Queue worker | Asynchronous reflection pipeline processing |
| introspector-engine | Autonomous agent | Continuous observe-decide-act-learn maintenance loop |

**Infrastructure:**

| Component | Purpose |
|-----------|---------|
| Neo4j (with vector indices) | Graph database with native vector search |
| PostgreSQL | Operations ledger for idempotency and audit |
| Redis | Job queue for reflection pipeline and caching |
| OpenFGA | Fine-grained authorization |

---

### Appendix B: Node Type Catalog

The memory graph contains 19 node types organized into five families.

**Episodic:** Episode, Turn, Session

**Semantic:** Entity (with subtypes: person, organization, project, tool, concept, location, event; structural subtypes: tenant, workspace, member), Association

**Cognitive:** Concept, Goal, Plan, Decision, Insight, Context, Event, Pattern, Trend

**Compression:** Narrative

**Connective:** Bridge, Relation, Content, Chunk

All nodes inherit common BaseNode properties across five dimensions:

| Dimension | Properties |
|-----------|------------|
| Temporal | created_at, updated_at, last_accessed, access_count, valid_from, valid_until |
| Quality | importance, confidence, reliability, coherence_score |
| Contextual | domain, scope, privacy_level, tags |
| Provenance | extraction_method, extraction_reasoning, source_episode_id, verification_status |
| Safety | hasPII, pii_types, redacted_at |

---

### Appendix C: Relationship Type Catalog

**Undirected types** (normalized by endpoint ordering to prevent duplicates):
SIMILAR, CO_OCCURS, RELATED_TO, ANALOGOUS_TO

**Directed types** (preserve direction):
PARTICIPATES_IN, INCLUDES_EVENT, MENTIONS, CAUSES, ENABLES, PRECEDES, EXEMPLIFIES, BELONGS_TO, EVIDENCES, SUMMARIZED_BY, DERIVES_FROM, ADDRESSES, BASED_ON, REQUIRES, HAS_WORKSPACE, HAS_MEMBER, WITHIN_WORKSPACE, INITIATED_BY, FOLLOWS, EXTRACTED_FROM, FEATURED_IN

**Edge properties (all types):**

| Property | Description |
|----------|-------------|
| strength | Association strength (0–1) |
| confidence | Confidence in the relationship (0–1) |
| signals | Set of provenance signals (e.g., 'episodic', 'semantic', 'structural') |
| provenance | Set of creation sources |
| count | Access/co-occurrence count |
| rationale | Explanation for why the relationship exists |
| valid_time | Temporal validity |
| created_at | Creation timestamp |
| updated_at | Last modification timestamp |

**Merge policy:** On collision between same-type edges with the same endpoints: max(strength), max(confidence), union(signals), union(provenance), sum(count), preserve earliest created_at, refresh updated_at.

---

### Appendix D: Maintenance Operation Catalog

| Operation | Category | Trigger | Description |
|-----------|----------|---------|-------------|
| emergency_relationship_repair | Structural-critical | Missing core relationships detected | Restores PARTICIPATES_IN and other backbone links |
| vector_backfill | Structural-critical | Vector-graph parity below threshold | Generates embeddings for nodes missing vectors |
| orphan_cleanup | Structural-critical | Orphan count exceeds threshold | Removes or relinks disconnected nodes |
| symbiosis_bridge | Structural-enhancement | Cross-cluster connectivity gap detected | Creates Bridge nodes between disconnected communities |
| connectivity_enhance | Structural-enhancement | Weak inter-cluster paths | Strengthens connective tissue between graph regions |
| narrative_cleanup | Content-maintenance | Duplicate, orphaned, or superseded narratives detected | Removes or relinks stale narratives |
| association_pruning | Content-maintenance | Weak SIMILAR edges exceed threshold | Removes low-strength edges while protecting core types |
| memory_decay | Content-maintenance | Scheduled cadence | Applies Hebbian bell-curve decay to stale edges |
| temporal_hygiene | Content-maintenance | Validity period violations | Updates temporal metadata and validity windows |
| community_refresh | Content-enhancement | Community structure has drifted | Re-runs community detection and updates assignments |
| entity_consolidation | Content-enhancement | Entity fragmentation detected (gated placeholder) | Future: merges fragmented entities missed by deduplication |

All operations: bounded in scope, idempotent (time-bucketed keys), safe (protected relationships enforced), auditable (outcomes recorded in OpsLedger).

---

### Appendix E: Configuration Reference

**Recall Configuration:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| maxHops | 2 | Maximum spreading activation depth |
| vectorLimit | 5 | Maximum vector search results |
| maxFacts | 15 | Maximum facts in MemoryPack |
| maxEpisodes | 5 | Maximum episodes in MemoryPack |
| maxNarratives | 5 | Maximum narratives in MemoryPack |
| maxPreferences | 3 | Maximum preferences in MemoryPack |
| maxResonant | 5 | Maximum resonant nodes in MemoryPack |
| useContextResonance | true | Enable context resonance (dual-pass) |
| associationStrength | 0.5 | Minimum association strength for traversal |
| compressionThreshold | 512 | Token threshold for narrative compression |

**Search Configuration:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| methods | vector, bm25, graph_traversal | Active search methods |
| reranker | rrf | Reranking algorithm (rrf or mmr) |
| rrfConstant | 60 | RRF smoothing constant |
| mmrLambda | 0.5 | MMR relevance-diversity balance |

**Spreading Activation Configuration:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| maxIterations | 100 | Maximum activation iterations |
| decayFactor | 0.7 | Exponential decay per hop |
| minActivation | 0.1 | Minimum activation threshold |
| maxNodesVisited | 500 | Activation budget |
| hubThreshold | 10 | Degree threshold for hub inhibition |

**Hebbian Learning Configuration:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| weightFloor | 0.1 | Minimum edge weight |
| learningRate | 0.1 | Reinforcement learning rate |
| decayRate | 0.05 | Decay rate |
| decayPeakDays | 30 | Bell-curve peak (days) |
| decaySigma | 15 | Bell-curve spread (days) |
| batchSize | 100 | Reinforcement batch size |
| flushIntervalMs | 5000 | Queue flush interval |

**Context Resonance Configuration:**

| Parameter | Default | Description |
|-----------|---------|-------------|
| seedLimit | 10 | Maximum seeds from content search |
| activationLimit | 50 | Maximum nodes from spreading activation |
| resonantLimit | 20 | Maximum resonant nodes from context search |
| maxHops | 3 | Spreading activation depth for resonance |
| activationThreshold | 0.1 | Minimum activation score |
| contextSearchThreshold | 0.7 | Minimum context similarity for resonance |

---

### Appendix F: API Surface Overview

**Core Operations:**

| Endpoint | Method | Description |
|----------|--------|-------------|
| /recall | POST | Construct relevant memory context from query |
| /store | POST | Store episode with turns and enqueue reflection |
| /search | POST | Direct search (vector, keyword, or graph) |
| /sessions | POST | Create new session linked to backbone |
| /sessions/:id | GET | Retrieve session with turns |

**Policy Operations:**

| Endpoint | Method | Description |
|----------|--------|-------------|
| /policies/grant | POST | Grant access relationship |
| /policies/revoke | POST | Revoke access relationship |
| /policies/check | POST | Check authorization |
| /policies/list | GET | List active policies |
| /policies/schema | GET | Retrieve authorization model |
| /policies/schema | PUT | Update authorization model |

All endpoints require authentication via API key, which resolves to a tenant, workspace, and user context. All responses include request metadata for observability.
