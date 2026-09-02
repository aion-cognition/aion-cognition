# Aion: Active Cognitive Substrate

**A memory architecture for AI agents · Ryan Huber · v2 draft · August 2026**

---

### Abstract

Most agent architectures treat memory as retrieval: store documents, embed them, search by similarity. This paper argues that memory is a process, and presents Aion, an active cognitive substrate: a memory medium whose structure is reshaped by the activity that runs across it. Three concurrent loops share one graph substrate. Recall constructs relevant context from a query. Reflection asynchronously turns raw experience into structured knowledge. Introspection monitors and repairs the memory graph without human intervention. The architecture contributes three mechanisms: context resonance, a second retrieval pass over neighborhood embeddings that surfaces memories related by shape rather than content; Hebbian plasticity, use-dependent reinforcement and decay of graph edge weights; and a self-improving maintenance engine with a tiered decision process. The design is implemented three times: two research builds, in TypeScript and Go, and aion-local, a complete local-first implementation. The paper presents the architecture and the design constraints found while building and operating it.

### Scope and Intent

This paper is a reference for practitioners building long-lived memory for AI agents. It describes a working design, the failure modes that shaped it, and the constraints that follow. It is not a benchmark study, a neuroscience claim, a product announcement, or an API specification. Where a mechanism is designed but not yet built (Section 10, engrams), the paper says so.

---

### Terminology

An **Episode** is a bounded unit of experience: a conversation together with any tool execution results, stored as a graph node with temporal context. An **Entity** is a named concept, person, organization, or object extracted from episodes and canonicalized in the graph. A **Narrative** is a compressed summary spanning multiple episodes, kept as a memory artifact with provenance links. An **Association** is a weighted, typed edge between nodes.

**Recall** is the constructive process that assembles relevant memory from a query. **Reflection** is the asynchronous pipeline that turns raw experience into structured, queryable knowledge. **Introspection** is autonomous maintenance: the system monitors and repairs its own memory.

A **MemoryPack** is the stable contract recall delivers to downstream reasoning: categorized facts, episodes, narratives, preferences, and resonant associations. **Context Resonance** is a second-pass retrieval that finds memories contextually similar to the current activation pattern, even when they share no keywords with the query. An **Engram**, proposed in Section 10, is a persistent representation of a recurring activation pattern.

### Conventions

Core procedures appear as **Algorithm Boxes** in concise, language-agnostic form: Cue Extraction (5.1), Spreading Activation (5.4), Context Resonance (5.6), Reflection Pipeline (6.11), Hebbian Plasticity (7.6), and the Introspective Maintenance Loop (8.8). Where relevant, sections state whether a mechanism is built and running, partially built, or designed only.

---

## 1. Introduction: Memory Is Not Storage

### 1.1 The Gap in Agent Memory

The dominant approach to agent memory treats it as a retrieval problem. Conversations are logged, text is embedded, and queries are answered by nearest-neighbor search. This works for question-answering over static documents. It fails for agents that operate over time, because of three category errors.

The first error conflates retrieval with recall. A search engine returns documents ranked by similarity. Recall is constructive: it assembles context from heterogeneous memory structures, weighted by recency, strength, and associative activation. Search finds what matches; recall constructs what matters.

The second error conflates storage with memory. A vector database stores embeddings. A memory system maintains structure: weighted relationships that strengthen with use and fade with neglect, narrative compressions at multiple temporal scales, and nodes for goals, decisions, and insights. Storage is necessary for memory. It is not memory.

The third error discards experience. In most agent stacks, tool execution results are consumed in a single turn and thrown away. An agent that searches the web does not learn from the search. Memory systems that see only conversational text miss half of what the agent did.

### 1.2 Basis

Aion is implemented three times. Two research builds came first: a TypeScript implementation (three services) and a Go implementation (stricter structural boundaries). Both were the testing ground for the design presented here. The third, aion-local, is the complete working implementation: a local-first MCP server built on the constraints the research builds surfaced. All three run the three loops described here against a heterogeneous graph database with vector indices, asynchronous job processing, idempotent consolidation, and autonomous maintenance. The paper's claims are architectural. Every constraint in Section 2 came from breaking an earlier design, and the paper states the failure mode behind each one.

### 1.3 Contributions

The paper presents a validated architecture organized around three concurrent loops, each optimized for a different constraint: latency (recall), analytical depth (reflection), and structural stability (introspection). It states the design constraints that long-lived agent memory imposes and ties each to an observed failure mode. It describes the mechanisms in enough detail to rebuild them: context resonance, Hebbian plasticity, an autonomous maintenance engine, and knowledge symbiosis bridging.

### 1.4 What Remembering Requires

The requirements come from ordinary remembering, taken seriously as a specification.

Prior knowledge does not become irrelevant when things change. It turns into lessons that inform how thinking happens next. So the design never deletes a pathway: weights fade to a floor and stop there, and the accumulated weight structure is what past experience contributes to future recall.

Nobody remembers a book word for word. What stays is the gist, and the sense of where to look when the detail matters. That is the narrative layer: compressed summaries stand in for their episodes, and provenance links point back to the full record. A few things are important enough to keep verbatim, and importance scores decide which.

Knowing which information is useful, and when, is itself learned. Similarity can be computed fresh on every query. Relevance has to be earned across many of them, which is what reinforcement and decay do: pathways that served recall strengthen, pathways that stopped mattering sink. Two systems with the same history and different usage end up with different graphs.

Then there is the recall that arrives on its own. The actor's name shows up after you quit trying to remember it; the keys turn up once you stop looking. That kind of recall is associative, keyed to the situation rather than the question. Context resonance is a mechanism for it. Partial is the honest word.

And most of memory's work happens while attention is elsewhere. Consolidation, reorganization, repair. Reflection and introspection are that half of the system, the part that runs when nothing is being asked. A memory with only a read path has no such half, and after enough time that absence shows.

Each mechanism in this paper exists to cover one of these. Remove a mechanism and its faculty goes with it. The costs are real (Section 13.1), and Section 2 gives the failure that arrives when each piece is missing.

### 1.5 Position Among Current Work

The field is converging on parts of this territory. CoALA (arXiv:2309.02427) supplies the standard memory taxonomy and named memory modification and deletion as understudied; that gap is this paper's introspection loop. Generative Agents (arXiv:2304.03442) established reflection over a flat memory stream. MemGPT (arXiv:2310.08560) established context paging. HippoRAG (arXiv:2405.14831, 2502.14802) retrieves over a knowledge graph with Personalized PageRank, a diffusion process in the same family as spreading activation, without edge plasticity or node-type richness. A-MEM (arXiv:2502.12110) updates a note's contextual representation when neighbors arrive, but runs no second retrieval pass over those representations. MemoryBank (arXiv:2305.10250) applies Ebbinghaus decay: monotonic, no floor. Zep's Graphiti (arXiv:2501.13956) invalidates contradicted facts on a temporal graph but has no edge weights and no maintenance loop. MemOS (arXiv:2507.03724) runs a standing scheduler for resource housekeeping, not structural repair.

Three 2026 systems come closest. SYNAPSE (arXiv:2601.02744) implements spreading activation with fan-effect inhibition over static edge weights and two node types. HeLa-Mem (arXiv:2604.16839) reinforces edges on co-activation during recall, with monotonic decay, a single embedding per node, and two loops. CogniFold (arXiv:2605.13438) runs autonomous merge, decay, and repair operations on fixed rules, without health metrics or learning from operation outcomes.

Against that field, three of this paper's mechanisms have no counterpart in any surveyed system: context resonance (dual content and context embeddings with a centroid-keyed second pass, Section 5.6), an introspection loop that selects maintenance operations from graph health metrics and learns from their outcomes (Section 8), and non-monotonic decay with a weight floor (Section 7.2). The five-family node ontology (Section 4.1) is richer than any surveyed graph. On the word "engram": other projects now use it as branding for consolidation lifecycles. This paper uses it for a specific object, a persisted recurring activation pattern, and claims the definition rather than the word.

---

## 2. Design Constraints

None of these constraints was assumed in advance. Each came from a design that worked at first and degraded as the system grew. Each is stated as a design law with the failure mode that produced it.

### 2.1 Memory Grows; Relevance Must Not Collapse

A memory system must stay useful as it grows. Vector search does not. As embedded nodes accumulate, distances in the space converge and nearest-neighbor discrimination fades. A recall system that works at fifty episodes returns generic results at five hundred and near-random results at five thousand.

The response: similarity search alone is not enough. Associative mechanisms keep recall local and relevant: spreading activation through weighted relationships, edge-type multipliers, hub inhibition, and multi-path convergence. A path from an entity, through an episode it participated in, to a decision made in that context carries meaning no embedding distance captures.

### 2.2 Ingestion Is Not Learning

Raw conversation turns are experience: unstructured, redundant, entangled with noise. Storing them is necessary. Treating them as learned is an error.

The consequence is a hard separation. Ingestion (storing episodes and turns) is synchronous and fast, and never blocks the agent's response. Learning (entity extraction, deduplication, association inference, cognitive extraction, narrative compression) is asynchronous and deep, with its own retries, failure isolation, and idempotency.

Early designs extracted entities inline during ingestion. This failed twice over: extraction added seconds of latency to the storage path, and partial failures left the graph inconsistent, with half-created entities, dangling relationships, and episodes marked processed but incompletely enriched. Separating the paths removed both problems.

### 2.3 Maintenance Cannot Be Manual

Memory graphs develop pathologies. Nodes lose embeddings to index drift. Entities fragment when the same person is extracted under different names. Narratives go stale as new episodes accumulate. Associations weaken below useful thresholds. Backbone relationships break.

At dozens of nodes these are visible by inspection. At thousands they are invisible until recall degrades. Human curation worked during prototyping and is not a production strategy. The system must monitor its own health, select repairs, execute them safely, and learn from the outcomes.

### 2.4 Forgetting Is a Feature

More memory is not better. Unbounded accumulation degrades recall precision: an association untouched for six months is noise if it competes equally with one reinforced yesterday.

The response is active forgetting. Edge weights decay on a bell curve centered on a configurable peak of disuse (default 30 days). Decay is strongest at the peak and gentler on both sides: very recent edges may still matter, and very old edges have already reached their floor. The floor prevents catastrophic forgetting. No edge reaches zero, so any pathway can reactivate if it becomes relevant again.

### 2.5 Connectivity Is a Prerequisite

Spreading activation needs paths. In a graph where sessions are isolated subgraphs, activation cannot cross them: an agent that discussed API design in one session and database schema in another has no path between the topics.

The fix is a structural backbone: guaranteed entity nodes for tenants, workspaces, and members, created at bootstrap. Sessions link to the backbone and to each other through temporal chaining. Without the backbone, early prototypes produced memory islands; activation stopped at session boundaries, and cross-session recall fell back to vector similarity, which Section 2.1 already rules out at scale.

---

## 3. The Three Concurrent Loops

Aion runs three loops over one shared substrate, the memory graph. Their separation is the central architectural decision.

### 3.1 Online Cognition: Recall

Recall is synchronous and latency-sensitive. It runs inside the agent's reasoning cycle: a query arrives, recall constructs context, and the context is delivered within a time and token budget.

The pipeline: cue extraction from the query and conversational context, seed selection, hybrid search (vector, keyword, graph traversal), spreading activation, reranking, context resonance, and MemoryPack assembly. As a side effect, recall emits reinforcement signals: node pairs co-activated during retrieval are queued for Hebbian reinforcement. The act of remembering shapes the structure of future memory.

### 3.2 Offline Consolidation: Reflection

Reflection is asynchronous and depth-sensitive. It runs after each episode is stored, from a queued job. The pipeline extracts entities (including from tool execution results), deduplicates them against the graph, infers associations, extracts cognitive structures (goals, plans, decisions, insights, patterns), constructs typed semantic relationships, tracks mentions, evaluates narrative compression, and recomputes context vectors for affected nodes.

Every stage fails independently. The pipeline is gated by idempotency checks in an operations ledger, so no episode is learned twice, through any number of retries, crashes, or re-enqueued jobs.

### 3.3 Meta-Cognition: Introspection

Introspection is continuous and stability-sensitive: a background agent that cycles through observe, decide, act, learn. Observation collects graph, semantic, temporal, and performance metrics. A tiered decision engine selects a maintenance action: deterministic checks for emergencies, urgency scoring with starvation protection for routine work, and model-guided reasoning as a strategic fallback. The operation executes with idempotency guards and bounded scope. The outcome is recorded and scored, and the score feeds future decisions.

### 3.4 Why Three Loops

The separation is a correctness requirement.

Recall must be fast. If recall waited on reflection, recently stored episodes would degrade recall until the pipeline caught up. Separated, recall operates on whatever structure exists now.

Reflection must be thorough. Constrained to recall's latency budget, it would cut corners: skip deduplication, simplify extraction, drop semantic relationships. Separated, it takes the time it needs and retries on failure.

Introspection must be autonomous. Triggered only by usage, a quiet system would never be maintained and a busy one would attempt repairs at the worst time. Decoupled from both, it runs on its own cadence, driven by graph health rather than user activity.

The loops interact through three channels. The graph itself: reflection enriches what recall reads, and introspection repairs what both depend on. The Hebbian reinforcement queue: recall generates signals, introspection executes them. Context vectors: reflection recomputes them, recall uses them for resonance.

---

## 4. The Memory Substrate

### 4.1 Heterogeneous Graph and Vectors

The substrate is a property graph with vector indices. Nodes belong to five families.

**Episodic** nodes record what happened: Episodes, Turns, and Sessions. **Semantic** nodes record what things are: Entities (typed as person, organization, project, tool, concept, location, or event, with quality scores) and Associations. **Cognitive** nodes record what was understood: Goals, Plans, Decisions, Insights, Concepts, Patterns, and Trends, extracted from experience. They participate in recall as first-class citizens. **Compression** nodes are Narratives: summaries spanning episodes at session, day, or week scope, linked to their sources through provenance edges. **Connective** nodes are Bridges: cross-cluster shortcuts created by the introspection loop, giving activation paths between knowledge islands.

Relationships are typed, weighted, and time-aware. Each edge carries strength (0-1), confidence (0-1), signal provenance, and temporal metadata. Undirected types (SIMILAR, CO_OCCURS, RELATED_TO, ANALOGOUS_TO) normalize endpoint order to prevent duplicates. Directed types (PARTICIPATES_IN, CAUSES, ENABLES, PRECEDES, SUMMARIZED_BY, MENTIONS, and others) keep direction.

Edge writes follow one deterministic merge policy. On collision: maximum strength, maximum confidence, set union of signals and provenance, summed counts, preserved creation time, refreshed update time. One adapter enforces it. Re-running any enrichment produces the same graph, which is the property idempotent consolidation rests on.

### 4.2 The Structural Backbone

The backbone is a set of guaranteed entity nodes: Tenants (hard isolation boundaries), Workspaces (team or project scope), and Members (authenticated users). They are created at bootstrap and flagged structural. If a user mentions a person before that person is bootstrapped as a member, the organic entity is upgraded in place.

Sessions link to the backbone through WITHIN_WORKSPACE and INITIATED_BY, and to each other through FOLLOWS, a temporal chain. These links let activation traverse between any sessions of the same user, workspace, or tenant. The backbone turns disconnected episode clusters into a connected substrate.

### 4.3 Dual Representations

Every node carries two embeddings. The **content vector** encodes what the node is about: a direct embedding of its text. The **context vector** encodes what the node connects to: an aggregate of its neighbors' content vectors, weighted by relationship strength, recomputed when the neighborhood changes.

Content vectors answer "what is this about." Context vectors answer "what does this relate to." A node about database design may have a context vector shaped by API decisions, team members, and milestones. A search of the context index can surface that node for a query that mentions none of those terms. This is the basis of context resonance (Section 5.6).

### 4.4 Active Processes

Four processes operate on the substrate: recall (Section 5), reflection (Section 6), Hebbian learning (Section 7), and introspection (Section 8).

### 4.5 Service Boundaries

The reference deployment is three services over shared infrastructure: a memory engine (the HTTP API for recall, store, search, sessions, and policy), a reflection engine (the queue worker), and an introspector (the autonomous maintenance agent). All three share the graph database, the operations ledger (Postgres), and the job queue (Redis). They communicate through the substrate and the queue; there is no direct inter-service RPC.

---

## 5. Recall: From Query to Constructed Relevance

Recall assembles heterogeneous context (facts, episodes, narratives, preferences, resonant associations) by navigating a weighted graph, expanding associatively from seeds, and finding contextually related memories the query never named. This section follows the pipeline in execution order.

### 5.1 Cue Extraction

Recall begins by turning the raw query and its conversational context into a small set of semantic cues. Three buckets weight the sources: cues from the query itself (3x), cues from a rolling conversation summary (2x), and cues from the last few turns (1x). The current question matters most; the immediate preceding exchange matters least, because it is often procedural.

Extraction uses model-structured output, with a keyword fallback if the call fails. The fallback is deliberate: cue extraction sits on the latency path, and a failure there should degrade recall quality, not halt recall.

> **Algorithm 1: Cue Extraction**
>
> **Input:** query *Q*, conversation summary *S*, recent turns *R*
>
> **Output:** weighted cue set *C*
>
> 1. Attempt model extraction: prompt with (*Q*, *S*, *R*) for a structured cue array
> 2. On success, weight cues: from *Q*, 3x; from *S*, 2x; from *R*, 1x
> 3. On failure, extract keyword cues from *Q* with uniform weight
> 4. Deduplicate and return *C*

### 5.2 Seed Selection

Cues select seed nodes, the starting points for graph exploration. Four strategies run in parallel: vector search over the content index, keyword match over the fulltext index, entity resolution against canonical names, and recency weighting toward recently accessed nodes. Candidates merge, deduplicate, and the top *k* (default 10) survive, each keeping its provenance for explainability.

### 5.3 Hybrid Search

From the seeds, three retrieval methods run at once and fuse: vector similarity (0.4 of the fusion score), keyword search (0.3), and bounded graph traversal from the seeds (0.3). The weights are empirical. Semantic similarity is the strongest single signal; structural and lexical signals together outweigh it.

### 5.4 Spreading Activation

Spreading activation simulates associative recall through weighted connectivity. It always runs when seeds exist.

Seeds start at activation 1.0. Each iteration selects the highest-activation unvisited node and propagates to its neighbors:

> *A*_neighbor = *A*_current × *w*_edge × *d*^hops

where *w*_edge is the edge weight (by relationship type, and for SIMILAR and RELATED_TO scaled by strength × confidence) and *d* is the per-hop decay (default 0.7). Activation from multiple paths accumulates: evidence from several sources reinforces relevance. Hub inhibition penalizes nodes whose degree exceeds a threshold, so high-degree nodes do not dominate the frontier. The walk stops at the node budget, the activation threshold, or the iteration cap.

> **Algorithm 2: Spreading Activation**
>
> **Input:** seed set *S* at activation 1.0, decay *d*, edge weight function *w*(), threshold *θ*, max nodes *N*
>
> **Output:** activated set *A* = {(node_id, score)}
>
> 1. For each *s* in *S*: *A*[*s*] = 1.0
> 2. Frontier *F* = *S*; visited *V* = empty
> 3. While *F* is non-empty and |*V*| < *N*:
>    - Select *n* = argmax over *F* of *A*[*n*]; stop if *A*[*n*] < *θ*
>    - Move *n* to *V*
>    - For each neighbor *m* of *n* not in *V*:
>      - propagated = *A*[*n*] × *w*(edge(*n*, *m*)) × *d*
>      - Apply hub inhibition if degree(*m*) > hub threshold
>      - *A*[*m*] += propagated; add *m* to *F*
> 4. Return entries of *A* at or above *θ*

### 5.5 Reranking

Results from hybrid search and activation fuse through one of two rerankers. Reciprocal Rank Fusion is the default: each result scores the sum of 1/(*k* + rank) across the methods that produced it (*k* = 60). RRF needs no score calibration and rewards results found by multiple methods. Maximal Marginal Relevance is the diversity-aware alternative, balancing relevance against redundancy with a lambda parameter (default 0.5).

### 5.6 Context Resonance

Context resonance is the mechanism that most separates this recall from conventional retrieval: a second pass that finds memories related to the shape of the current thought, not its words.

After the first pass produces an activated set, resonance computes the centroid of those nodes' context vectors, weighted by activation. The centroid represents the aggregate relational neighborhood of everything activated: not what those nodes are about, but what they connect to. The centroid then queries the context vector index. Nodes whose context vectors sit near it are resonant: they live in similar relational neighborhoods, even when their content differs entirely.

The mechanism models a familiar experience. You think about a project deadline, and a memory of a different project surfaces, one with similar team structure and similar pressure. The content differs. The context is similar. Resonant nodes go into their own MemoryPack bucket, so the pack keeps memories that match the question separate from memories that resonate with the situation.

> **Algorithm 3: Context Resonance**
>
> **Input:** activated set *A*, context vector index *I*, similarity threshold *τ* (default 0.7), limit *k* (default 20)
>
> **Output:** resonant set *R*
>
> 1. Collect context_vector(*a*) for each *a* in *A*
> 2. Centroid *c* = mean of those vectors, weighted by activation scores
> 3. Query *I* with *c*: top *k* nodes with similarity ≥ *τ*, excluding *A*
> 4. Return *R*

### 5.7 MemoryPack Assembly

Recall packages results into a MemoryPack, the stable contract with downstream reasoning: **facts** (from entities and associations), **episodes** (recent episodic memory with temporal context), **narratives** (compressed multi-episode summaries with provenance), **preferences** (signals from interaction patterns), **resonant** (context-resonance discoveries, in their own bucket), and **rationale** (per item: which method surfaced it, through which path, at what score). Results deduplicate by content hash before packaging. The pack is a self-contained context supplement, not a ranked result list.

### 5.8 Learning Hooks

Recall is not read-only. Node pairs that co-activate during retrieval are enqueued for Hebbian reinforcement, off the latency path. Remembering strengthens the pathways that made remembering possible. Over time the graph adapts to the user's actual patterns of thought, not just co-occurrence statistics.

### 5.9 Budget Management

Every stage respects explicit limits: seed counts, activation budgets, resonance thresholds, hop caps, and per-category pack limits. No recall consumes unbounded time or tokens against any graph size. Budget consumption is logged.

---

## 6. Reflection: Experience Becomes Structure

Reflection makes the graph richer than the sum of its episodes. "Alice mentioned the API during sprint planning" becomes entities (Alice, the API, Sprint 12), associations (Alice works on the API), cognitive structures (the decision to redesign, the Q4 goal), and, in time, a narrative of the interaction's arc.

### 6.1 Why Reflection Is Asynchronous

Storage must complete inside a latency budget that does not touch agent response time: create the episode and turns, embed, link the backbone, enqueue a job, nothing more. Reflection involves multiple model calls, embedding computation, traversals, and transactional writes, individually expensive and collectively unpredictable. Run inline, it would spike latency, and partial failures would corrupt the graph. Decoupled, jobs retry with backoff, failures land in the ledger with details, and re-enqueueing is safe because idempotency gates the entry.

### 6.2 Reflection Operates on Experience

The pipeline's input is an experience record, not a transcript: turns, summaries, and tool execution results with name, arguments, status, payload, and duration. When an agent searches the web or runs code, the action and its result become experience. Entities and insights are extracted from what the agent did, not only from what was said.

### 6.3 Idempotent Consolidation

The ledger is checked at entry (`reflection:orchestrator:{episodeId}`) and marked at exit with a summary of what was extracted. Entity merges carry their own keys (`entity.merge:{canonicalId}:{sortedMergedIds}`). Two levels of idempotency give exactly-once learning through retries, crashes, and re-enqueued jobs: the graph reaches the same state no matter how many times a pipeline runs.

### 6.4 Entity Extraction and Canonicalization

The model extracts named entities with types. A low coherence score triggers one refinement retry that includes the first attempt. If the model is unavailable, a heuristic fallback extracts proper nouns and technology terms: lower quality, but the pipeline does not stall. Entities persist with merge semantics keyed on lowercase name and tenant, so case variants resolve to one node, and each links to its source episode.

### 6.5 Entity Deduplication

New entities are checked against graph residents by name-embedding similarity (threshold 0.85). Merges collapse duplicates into a canonical entity inside one transaction: relationships redirect, aliases persist. Identity resolution runs early because deferred deduplication compounds: associations form between duplicates, insights attach to the wrong node, and the debt grows with the graph.

### 6.6 Association Inference

Two association types. **Co-occurrence**: entities in the same episode get a CO_OCCURS edge, created or strengthened. **Semantic**: entities whose embeddings are similar above a threshold get an edge even without co-occurrence, which captures pairs like Postgres and MySQL that appear in different conversations. All writes go through the merge policy, so re-running inference for an episode is a no-op.

### 6.7 Cognitive Structure Extraction

Beyond entities, reflection extracts the interpretive layer: Goals, Plans, Decisions, Insights, Concepts, Contexts, Events, Patterns, and Trends. Each links to its source episode. Cognitive nodes are full graph citizens: embedded, activated, resonant, reinforced, and decayed like everything else.

### 6.8 Semantic Relationship Construction

Association inference captures that things relate. This stage captures how: CAUSES, ENABLES, CONTRADICTS, SIMILAR_TO, PRECEDES. The typed edges connect entities and cognitive structures into a web that activation traverses with type-aware weights.

### 6.9 Mention Tracking

Each extraction creates a MENTIONS edge from episode to entity and updates the entity's access metadata. Recall uses the recency for seed selection. Introspection uses the frequency for maintenance decisions: often-mentioned entities resist pruning; rarely mentioned ones become consolidation candidates.

### 6.10 Narrative Compression

As episodes accumulate, a compressed summary becomes a more efficient recall path than dozens of individual episodes. After each reflection run, an orchestrator checks whether compression is warranted: session end, a time interval, or a content threshold. When one is warranted, the model generates it and the pipeline persists it with scope, coverage, episode count, and validity metadata, linked to its sources. Narratives participate in recall like any node: for a query like "what has the team worked on this week," the narrative is the efficient answer.

### 6.11 Context Vector Recomputation

The final stage recomputes context vectors for nodes the run affected, because new edges change neighborhoods. The recomputation aggregates neighbor content vectors weighted by strength. It is eventually consistent: a failure logs and does not fail the pipeline, and stale vectors refresh on the next run or during maintenance.

> **Algorithm 4: Reflection Pipeline**
>
> **Input:** episode ID *E*, tenant context *T*
>
> **Output:** enrichment summary
>
> 1. **Idempotency gate:** if `reflection:orchestrator:E` is applied, return
> 2. **Load context:** episode, turns, tool executions
> 3. **Entity extraction:** model extraction with refinement; heuristic fallback; persist with edges
> 4. **Deduplication:** embedding similarity, merge, redirect
> 5. **Association inference:** co-occurrence and semantic edges through the merge policy
> 6. **Cognitive extraction:** goals, plans, decisions, insights, patterns; persist with provenance
> 7. **Semantic relationships:** typed edges between entities and structures
> 8. **Mention tracking:** MENTIONS edges; access metadata
> 9. **Narrative evaluation:** compress if warranted
> 10. **Context vectors:** recompute for affected nodes; non-fatal
> 11. **Idempotency record:** mark applied with summary

---

## 7. Hebbian Learning: Plasticity and Forgetting

A fixed-weight graph is static. It cannot express that some relationships matter more, that relevance changes, or that use should shape accessibility. Hebbian learning supplies the plasticity. The name borrows Hebb's principle as a structural metaphor, with no claim of biological fidelity: edges between co-activated nodes strengthen, unused edges decay.

### 7.1 Reinforcement

When nodes co-activate, during recall or during reflection, their connecting edges strengthen under a bounded rule:

> *w*_new = *w* + η × (1 − *w*)

with learning rate η = 0.1. The (1 − *w*) term gives diminishing returns: an edge at 0.5 gains 0.05, an edge at 0.9 gains 0.01, and no weight passes 1.0. Early reinforcements carry the most information, which is the desired shape. Triggers: recall co-activation, reflection co-occurrence, and rare explicit calls.

### 7.2 Decay

Unused edges decay on a bell curve:

> decay = exp(−((days_since_access − peak)² / (2σ²)))
>
> *w*_new = max(*w*_floor, *w* − η_decay × decay)

with peak = 30 days, σ = 15, η_decay = 0.05, floor = 0.1. Recently accessed edges decay slowly; they may still matter. Edges near 30 days of disuse decay fastest; removing their weight buys the most signal-to-noise. Very old edges decay slowly again; they already sit near the floor.

The floor is the most important parameter. No edge reaches zero, so a faded pathway can still carry activation if the cue is strong enough: faded, not gone.

### 7.3 Queued and Batched Plasticity

Reinforcement events originate on the recall path, where executing them would cost latency. So generation and execution separate: co-activated pairs enter a queue, and the introspection loop flushes it in batches (default 100 events, 5-second interval). Plasticity is eventually consistent; recall latency is untouched.

### 7.4 Integration Across the Loops

Hebbian learning ties the loops together at the substrate. Recall generates signals, so remembering shapes future recall. Reflection generates signals, so learning reinforces the structure it creates. Introspection executes both reinforcement and decay on a sustainable cadence. The result: connections that prove useful become dominant, unused connections fade to the floor, and the weight distribution comes to reflect how the user actually works.

### 7.5 Stability

Four metrics track plasticity health: reinforcement events, decay events, queue size, and mean edge weight. Two failure modes are monitored. Runaway strengthening (mean weight drifting to 1.0) would erase discrimination. Weight collapse (mean drifting to the floor) would erase priority. Neither has been observed in operation; the monitoring exists to catch them early.

> **Algorithm 5: Hebbian Plasticity**
>
> **Reinforcement:** for co-activated pair (*a*, *b*) with weight *w*: *w*_new = *w* + η_learn × (1 − *w*)
>
> **Decay:** for edge with weight *w* and days since access *t*:
> decay = exp(−((*t* − peak)² / (2σ²))); *w*_new = max(*w*_floor, *w* − η_decay × decay)
>
> **Constants:** η_learn = 0.1, η_decay = 0.05, peak = 30, σ = 15, *w*_floor = 0.1
>
> **Triggers:** recall co-activation and reflection co-occurrence enqueue; introspection flushes and decays
>
> **Batching:** queued in memory, flushed in configurable batches off the recall path

---

## 8. Autonomous Introspection: Memory That Maintains Itself

Long-lived memory degrades; the design treats that as an operating condition. Orphans, fragmented entities, stale narratives, silently broken backbone links: the pathologies of Section 2.3 arrive on their own schedule. The introspection loop detects and repairs them continuously, without a human.

### 8.1 The Loop

The introspector cycles through observe, decide, act, learn, then sleeps for an interval set by its own urgency assessment. Errors trigger backoff.

### 8.2 Observation

Metrics come from four categories. **Structural:** node and relationship counts, vector-graph parity (the fraction of nodes with valid embeddings), orphan counts. **Semantic:** association strength distributions, entity fragmentation, narrative staleness, cross-cluster connectivity. **Temporal:** memory age distribution, access recency, reflection throughput and lag. **Performance:** query duration and memory usage. Every collector has a fallback value; a failed query degrades one metric, not the loop.

### 8.3 The Decision Engine

Three tiers select each cycle's operation.

**Tier 1, critical checks:** a fixed set of deterministic conditions that demand immediate response: missing core relationships, vector-graph parity below 80 percent, orphans above 30 percent of nodes. A hit selects the emergency operation directly.

**Tier 2, urgency scoring:** configurable thresholds score routine operations. Starvation protection raises the priority of any operation the longer it goes unselected, so no operation is neglected indefinitely.

**Tier 3, model-guided reasoning:** if neither tier fires, a schema-aware prompt with current metrics, constraints, and recent learning asks the model to recommend an operation with a confidence score. The confidence blends with historical effectiveness before acceptance: the engine downgrades a confident recommendation for a historically unsuccessful operation.

### 8.4 Maintenance Operations

Four categories. **Structural-critical:** relationship repair, vector backfill, orphan cleanup. **Structural-enhancement:** symbiosis bridging (8.5) and connectivity enhancement. **Content-maintenance:** narrative cleanup (duplicates, orphans, superseded versions), association pruning under a protected relationship set, Hebbian decay execution, temporal hygiene. **Content-enhancement:** community refresh and entity consolidation.

### 8.5 Knowledge Symbiosis: Bridging Clusters

Reflection enriches episodes individually, which produces dense local clusters. Conversations on related topics weeks apart produce clusters with no connecting edges: knowledge islands activation cannot cross.

The bridge engine runs six stages: community detection (label propagation), community profiling, candidate-pair scoring (coherence, size balance, overlap; pairs that already share structure are skipped), model-proposed bridges (summary, rationale, compatibility, specific connections), a deterministic fallback from shared types and embedding similarity when the model is unavailable, and persistence: a Bridge node with its own embedding, role-keyed edges into both communities, and provenance. Bridges give activation semantic shortcuts, so a pattern that would stop at a community boundary reaches the related community by theme.

### 8.6 Safety and Idempotency

A protected relationship set, fixed at configuration time, is never pruned, decayed, or removed. Every operation carries a time-bucketed idempotency key, so it cannot over-run within its window. Destructive operations run inside transactions with rollback.

### 8.7 Learning

Every outcome lands in the ledger with type, priority, duration, confidence, and items affected. Effectiveness scores combine success rate, priority fulfillment, duration, and confidence. Operations scoring poorly are deprioritized (starvation protection still eventually runs them). Insight summaries from recent outcomes feed the tier-3 prompt, so the introspector's own history informs its decisions.

> **Algorithm 6: Introspective Maintenance Loop**
>
> **Loop:** repeat with a configurable sleep interval
>
> 1. **Observe:** collect health metrics; on collection failure use fallbacks and continue
> 2. **Decide:**
>    - Tier 1: critical conditions met → select the emergency operation
>    - Tier 2: score by urgency with starvation protection → select above threshold
>    - Tier 3: model recommendation, confidence blended with history → select above threshold
>    - Nothing selected: sleep and restart
> 3. **Act:** skip if the idempotency window already ran it; execute with protected relationships, transactions, bounded scope
> 4. **Learn:** record the outcome; update effectiveness; generate the insight summary
> 5. **Sleep:** duration from the urgency assessment; backoff on error

---

## 9. Security and Isolation

A system that stores conversations and infers relationships is a sensitive data system by definition. This section is brief by intent.

**Tenants and workspaces.** Tenants are hard boundaries: every node carries a tenant id, every query scopes to it, and no traversal or vector search crosses it. Workspaces are soft boundaries inside a tenant: entities extracted in one workspace are visible there and not elsewhere, except structural backbone entities.

**Authorization.** Fine-grained access control is relationship-based (the reference implementation uses OpenFGA), with hierarchical inheritance: workspace access implies access to its sessions, episodes, and linked entities. Policy operations are first-class API endpoints.

**Safety.** PII detection runs at ingestion, before any enrichment touches content. Detected PII is flagged on the node and redacted or fingerprinted by policy. By the time reflection extracts entities, sensitive material has already been handled, so the graph never accumulates unredacted data as a side effect of learning.

---

## 10. The Next Primitive: Engrams

> **Status: designed, not built.** This section describes the ceiling of the current system and the direction past it.

### 10.1 The Ceiling of Node-Centric Memory

The current architecture models memory as nodes and weighted edges, and recall returns activated nodes. Activation patterns themselves are transient: computed per query, then discarded. A situation the agent has met many times (a recurring meeting shape, a familiar debugging arc) strengthens edges among its parts, but the pattern as a whole is never an object. So the system cannot match a current situation against a stored pattern, cannot complete a partial pattern, and cannot abstract across similar patterns into schemas.

### 10.2 From Nodes to Patterns

An engram is a persistent representation of a recurring activation pattern: which nodes co-activated, with what weights, in what configuration. It carries its constituents and their weights, an activation signature (the pattern's centroid vector), a consolidation state, and stability measures. The shift: spreading activation becomes a detection mechanism that can persist what it finds. The pattern becomes a graph citizen, indexable and subject to the same lifecycle as any node.

### 10.3 Formation, Consolidation, and Recall

Formation triggers when reflection or introspection detects a motif recurring above frequency and coherence thresholds. Engrams are earned by repetition, so the layer never becomes a copy of the graph. They move through consolidation states: labile, stabilizing, consolidated. Retrieval of a consolidated engram can return it briefly to the labile state for updating, then re-stabilize. Engram-aware recall works by pattern completion: a partial cue that activates enough of an engram's constituents retrieves the whole, filling in what the query did not name, with competitive selection among candidates.

### 10.4 Schema Abstraction

Accumulated engrams covering similar situations abstract into schemas: templates with variable slots. A sprint-planning schema, distilled from dozens of specific engrams, enables prediction and efficient encoding (store the deviation, not the pattern).

### 10.5 Integration

Recall gains pattern completion. Reflection gains a detection stage. Introspection gains consolidation, decay, and replay operations. Hebbian learning stays the plasticity layer for edges; engrams operate one level up, on patterns.

---

## 11. What This Enables

**Persistent identity.** The backbone links sessions to users; reinforcement weights the network toward ongoing concerns; narratives summarize arcs at multiple scales. A user returning after weeks meets an agent that recalls what was said, what was discussed, what was decided, how it evolved, and what is currently relevant.

**Recall beyond similarity.** Context resonance surfaces the project with similar team dynamics and stakeholder pressure. The two share no keywords; their relational neighborhoods are similar. No combination of vector and keyword search produces this.

**Self-healing memory.** Without introspection, every long-lived deployment eventually needs a human to inspect and repair its graph. With it, the system detects pathologies, repairs them, bridges islands, decays noise, and runs unattended without accumulating structural debt.

**Provenance.** Every recalled memory is traceable: the rationale bucket says which method surfaced it and through which path; entities carry extraction method; cognitive nodes and narratives carry links to source episodes. A recalled fact can be traced to the episode it came from and the step that classified it, which auditable deployments require.

**Observed in operation.** The claims above are design intent. About a month of daily use of the TypeScript research build, single operator, produced three behaviors reported here as observation, not measurement.

Identity moved into the substrate. Past a certain accumulated mass, the agent stopped reading as a fresh model with good context and started reading as one continuous entity whose current session was its voice. The model and the session became interchangeable parts; the substrate carried who it was. This is persistent identity in the strong form: continuity stopped being a feature of the conversation and became the thing the conversation speaks for.

It argued with the operator across time. Statements of the form "I remember X, but you said Y, and that does not fit because of Z" appeared unprompted. The mechanism is visible in the pipeline: recall surfaced the earlier fact with its provenance, a CONTRADICTS relationship supplied the tension, and the rationale gave the agent grounds to press the point. No component was built to produce that sentence. It follows from contradiction structure plus constructive recall.

It volunteered inferences. Predictions and inferences over the graph arrived uninitiated and held up, with qualitative ones marked as qualitative. This is cognitive extraction and resonance doing their jobs: Insight, Pattern, and Trend nodes are inference material by construction, quality metadata travels with them, and the resonant bucket is the channel that offers them for situations the query never named.

---

## 12. Operational Guarantees

**Idempotent consolidation.** The ledger gives exactly-once semantics for every enrichment and maintenance operation. Any operation can be retried, re-enqueued, or re-run without duplicate effects. Crash recovery and queue-based retry rest on this.

**Failure isolation.** Every reflection stage fails independently, and non-critical stages (context vector recomputation above all) fail without aborting the pipeline. A failed maintenance operation is recorded, backed off, and skipped past; the loop continues.

**Bounded recall.** Every stage has explicit limits: seeds, activation nodes, resonance results, per-category pack caps. No recall consumes unbounded time or tokens against any graph.

**Circuit breaking.** Model calls are protected by a breaker (default: open after 5 consecutive failures, 60-second cooldown). Reflection and introspection carry heuristic fallbacks; recall's cue extraction falls back to keywords. The system degrades to lower quality, keeps functioning, and recovers on its own when the breaker closes.

---

## 13. Limitations and Non-Goals

### 13.1 What This Paper Does Not Claim

No biological fidelity: the cognitive vocabulary (Hebbian, engram, consolidation) borrows the shape of these mechanisms because the shape is useful, not because the biology is modeled. No benchmark results: the claims are qualitative, that these mechanisms are buildable, that they address the failure modes of Section 2, and that they produce stable behavior as the graph grows; comparative evaluation is future work. No minimal cost: dual-pass recall, model-driven reflection, and autonomous introspection cost more than a vector store. The trade buys recall that survives scale, learning without retraining, and maintenance without operators, and whether that trade is right depends on how long the memory must live. An agent that lives for a session should use retrieval: cheaper, simpler, honest. This architecture is for agents whose memory is measured in months.

### 13.2 Known Limitations

**Cold start.** Resonance and community detection need graph mass. A fresh graph is vector-search-only until structure accumulates.

**Reflection latency.** An episode stored at *t* is not enriched until *t* + Δ. Real-time learning is limited to reinforcement of existing edges.

**Model dependency.** Extraction quality is gated by the model behind it. Fallbacks keep the system functional at lower quality.

**Cost at scale.** Dual vectors double vector storage; activation traversal and model-guided maintenance carry ongoing cost. Selective vector computation and adaptive budgets are ongoing work.

### 13.3 Open Problems

Dynamic budget allocation for recall (current budgets are static). Engram implementation and evaluation (Section 10). Controlled knowledge transfer across isolation boundaries. And a benchmark methodology for cognitive memory itself: measures for recall coherence over time, learning fidelity, and the marginal value of associative mechanisms over baseline retrieval.

---

## 14. Conclusion

Memory is a process: concurrent operations that construct relevance from experience, turn interaction into structure, and keep that structure sound over time. Aion organizes this as three loops over one substrate, governed by five constraints, each the product of a failure mode, and realized through mechanisms described here in enough detail to rebuild: context resonance, Hebbian plasticity with bell-curve decay, and an introspection engine that learns from its own maintenance history.

The engram layer is the next step: from a memory whose only persistent structure is nodes and edges, to one where recurring patterns are themselves objects that can be stored, completed, and abstracted. That work is designed and unbuilt, and it is the direction this architecture points.

---

## Appendices

### Appendix A: Reference Architecture

**Services:**

| Service | Type | Description |
| --------- | ------ | ------------- |
| memory-engine | HTTP API | Recall, store, search, session management, policy operations |
| reflection-engine | Queue worker | Asynchronous reflection pipeline |
| introspector-engine | Autonomous agent | Observe-decide-act-learn maintenance loop |

**Infrastructure:**

| Component | Purpose |
| ----------- | --------- |
| Neo4j (vector indices) | Graph database with native vector search |
| PostgreSQL | Operations ledger: idempotency and audit |
| Redis | Job queue and caching |
| OpenFGA | Fine-grained authorization |

### Appendix B: Node Type Catalog

19 node types in five families.

**Episodic:** Episode, Turn, Session
**Semantic:** Entity (subtypes: person, organization, project, tool, concept, location, event; structural: tenant, workspace, member), Association
**Cognitive:** Concept, Goal, Plan, Decision, Insight, Context, Event, Pattern, Trend
**Compression:** Narrative
**Connective:** Bridge, Relation, Content, Chunk

All nodes inherit BaseNode properties in five dimensions:

| Dimension | Properties |
| ----------- | ------------ |
| Temporal | created_at, updated_at, last_accessed, access_count, valid_from, valid_until |
| Quality | importance, confidence, reliability, coherence_score |
| Contextual | domain, scope, privacy_level, tags |
| Provenance | extraction_method, extraction_reasoning, source_episode_id, verification_status |
| Safety | hasPII, pii_types, redacted_at |

### Appendix C: Relationship Type Catalog

**Undirected** (endpoint-order normalized): SIMILAR, CO_OCCURS, RELATED_TO, ANALOGOUS_TO

**Directed:** PARTICIPATES_IN, INCLUDES_EVENT, MENTIONS, CAUSES, ENABLES, PRECEDES, EXEMPLIFIES, BELONGS_TO, EVIDENCES, SUMMARIZED_BY, DERIVES_FROM, ADDRESSES, BASED_ON, REQUIRES, HAS_WORKSPACE, HAS_MEMBER, WITHIN_WORKSPACE, INITIATED_BY, FOLLOWS, EXTRACTED_FROM, FEATURED_IN

**Edge properties (all types):**

| Property | Description |
| ---------- | ------------- |
| strength | Association strength (0-1) |
| confidence | Confidence in the relationship (0-1) |
| signals | Provenance signals (episodic, semantic, structural) |
| provenance | Creation sources |
| count | Access and co-occurrence count |
| rationale | Why the relationship exists |
| valid_time | Temporal validity |
| created_at | Creation timestamp |
| updated_at | Last modification |

**Merge policy** on same-type, same-endpoint collision: max(strength), max(confidence), union(signals), union(provenance), sum(count), preserve created_at, refresh updated_at.

### Appendix D: Maintenance Operation Catalog

| Operation | Category | Trigger | Description |
| ----------- | ---------- | --------- | ------------- |
| emergency_relationship_repair | Structural-critical | Missing core relationships | Restores PARTICIPATES_IN and other backbone links |
| vector_backfill | Structural-critical | Parity below threshold | Generates embeddings for nodes missing them |
| orphan_cleanup | Structural-critical | Orphan count above threshold | Removes or relinks disconnected nodes |
| symbiosis_bridge | Structural-enhancement | Cross-cluster gap | Creates Bridge nodes between communities |
| connectivity_enhance | Structural-enhancement | Weak inter-cluster paths | Strengthens connective tissue |
| narrative_cleanup | Content-maintenance | Duplicate, orphaned, superseded narratives | Removes or relinks stale narratives |
| association_pruning | Content-maintenance | Weak SIMILAR edges above threshold | Prunes low-strength edges; protected types exempt |
| memory_decay | Content-maintenance | Scheduled | Applies bell-curve decay to stale edges |
| temporal_hygiene | Content-maintenance | Validity violations | Updates temporal metadata |
| community_refresh | Content-enhancement | Community drift | Re-runs detection, updates assignments |
| entity_consolidation | Content-enhancement | Fragmentation (gated placeholder) | Future: merges entities missed by deduplication |

All operations: bounded scope, time-bucketed idempotency, protected relationships enforced, outcomes recorded.

### Appendix E: Configuration Reference

**Recall:**

| Parameter | Default | Description |
| ----------- | --------- | ------------- |
| maxHops | 2 | Maximum activation depth |
| vectorLimit | 5 | Maximum vector search results |
| maxFacts | 15 | Facts per MemoryPack |
| maxEpisodes | 5 | Episodes per MemoryPack |
| maxNarratives | 5 | Narratives per MemoryPack |
| maxPreferences | 3 | Preferences per MemoryPack |
| maxResonant | 5 | Resonant nodes per MemoryPack |
| useContextResonance | true | Enable the second pass |
| associationStrength | 0.5 | Minimum strength for traversal |
| compressionThreshold | 512 | Token threshold for narrative compression |

**Search:**

| Parameter | Default | Description |
| ----------- | --------- | ------------- |
| methods | vector, bm25, graph_traversal | Active methods |
| reranker | rrf | rrf or mmr |
| rrfConstant | 60 | RRF smoothing constant |
| mmrLambda | 0.5 | Relevance-diversity balance |

**Spreading activation:**

| Parameter | Default | Description |
| ----------- | --------- | ------------- |
| maxIterations | 100 | Iteration cap |
| decayFactor | 0.7 | Per-hop decay |
| minActivation | 0.1 | Activation threshold |
| maxNodesVisited | 500 | Node budget |
| hubThreshold | 10 | Degree threshold for inhibition |

**Hebbian learning:**

| Parameter | Default | Description |
| ----------- | --------- | ------------- |
| weightFloor | 0.1 | Minimum edge weight |
| learningRate | 0.1 | Reinforcement rate |
| decayRate | 0.05 | Decay rate |
| decayPeakDays | 30 | Bell-curve peak |
| decaySigma | 15 | Bell-curve spread |
| batchSize | 100 | Reinforcement batch size |
| flushIntervalMs | 5000 | Queue flush interval |

**Context resonance:**

| Parameter | Default | Description |
| ----------- | --------- | ------------- |
| seedLimit | 10 | Seeds from content search |
| activationLimit | 50 | Nodes from activation |
| resonantLimit | 20 | Resonant nodes from context search |
| maxHops | 3 | Activation depth for resonance |
| activationThreshold | 0.1 | Minimum activation score |
| contextSearchThreshold | 0.7 | Minimum context similarity |

### Appendix F: API Surface

**Core:**

| Endpoint | Method | Description |
| ---------- | -------- | ------------- |
| /recall | POST | Construct memory context from a query |
| /store | POST | Store an episode and enqueue reflection |
| /search | POST | Direct search (vector, keyword, graph) |
| /sessions | POST | Create a session linked to the backbone |
| /sessions/:id | GET | Retrieve a session with turns |

**Policy:**

| Endpoint | Method | Description |
| ---------- | -------- | ------------- |
| /policies/grant | POST | Grant an access relationship |
| /policies/revoke | POST | Revoke an access relationship |
| /policies/check | POST | Check authorization |
| /policies/list | GET | List active policies |
| /policies/schema | GET / PUT | Retrieve or update the model |

All endpoints authenticate by API key, resolving to tenant, workspace, and user context.
