# Aion — A Cognitive Memory Architecture for AI Agents

Aion is a memory system built around the principle that memory is not storage —
it is an active, constructive process. It gives AI agents the ability to remember,
learn, and reason across conversations through three concurrent cognitive loops:
online recall, asynchronous reflection, and autonomous introspection.

This repo is the home of the Aion project: the whitepaper and links to both implementations.

---

## Whitepaper

[**Aion: A Cognitive Memory Architecture for AI Agents**](./WHITEPAPER.md)

The whitepaper extracts architectural principles from the two working implementations
and presents them as transferable design constraints for practitioners building
long-lived memory for AI agents.

---

## Implementations

Both repos are working existence proofs of the architecture described in the whitepaper.
They were built alongside a full-time job — expect rough edges.

- **[aion-ts](https://github.com/aion-cognition/aion-ts)** (TypeScript) — More feature-complete.
  Three services: memory-engine, reflection-engine, introspector-engine.
- **[aion-go](https://github.com/aion-cognition/aion-go)** (Go) — Stricter structural boundaries.
  Three binaries: conductor, scribe, curator.

The TypeScript implementation came first. The Go version was built to explore whether
the same architecture held up under Go's stricter structural constraints. Both
informed the whitepaper.

---

## Architecture in Brief

```text
┌──────────────────────────────────────────┐
│              THREE COGNITIVE LOOPS        │
├──────────────────────────────────────────┤
│ Recall        Online, latency-sensitive   │
│               Constructs relevant context │
│               from a query                │
│                                          │
│ Reflection    Async, depth-sensitive      │
│               Transforms raw experience   │
│               into structured knowledge   │
│                                          │
│ Introspection Continuous, autonomous      │
│               Monitors and repairs the    │
│               memory graph                │
└──────────────────────────────────────────┘
```

Shared substrate: Neo4j (graph + vector indices), PostgreSQL (ops ledger), Redis (job queue).

---

## License

MIT — see [LICENSE](./LICENSE)
