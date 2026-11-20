# Aion: Active Cognitive Substrate

Aion is a memory architecture for AI agents, built on the argument that memory is a
process, not storage. Three concurrent loops share one graph substrate. Recall constructs
context from a query. Reflection turns raw experience into structured knowledge in the
background. Introspection monitors and repairs the graph on its own.

This repo is the home of the project: the whitepaper and pointers to the implementations.

## Whitepaper

[**Aion: Active Cognitive Substrate**](./WHITEPAPER.md)

The architecture, the mechanisms in enough detail to rebuild them, and the design
constraints behind them, each tied to the failure mode that produced it. Written for
practitioners building long-lived memory for AI agents.

## Implementations

If you want to try Aion, use aion-local. The other two are research.

- **[aion-local](https://github.com/aion-cognition/aion-local)** (TypeScript): the working
  version. A local-first MCP server exposing `recall` and `reflection` tools, backed by
  Neo4j and SQLite. Ollama produces local embeddings; the selected Anthropic or OpenAI
  provider handles generation. One `aion` command supports native and Docker installations.
  Follow its [setup instructions](https://github.com/aion-cognition/aion-local/blob/main/README.md).
- **[aion-ts](https://github.com/aion-cognition/aion-ts)** (TypeScript): the first
  research build. Three services: memory-engine, reflection-engine, introspector-engine.
- **[aion-go](https://github.com/aion-cognition/aion-go)** (Go): the second research
  build, done to see whether the architecture held up under Go's stricter structural
  boundaries. Three binaries: conductor, scribe, curator.

aion-ts and aion-go came first, and they sort of work. That was their job: they were the
testing ground while the whitepaper took shape, and both are worth poking around in.
aion-local is what came out the other side: the same architecture, more complete, built to
be run.

## Research

The [research directory](research/README.md) records alternative architectures, experiments,
and current aion-local implementation work. Multiple vector spaces and self-editing prompts
remain proposed directions. The research index links the active work and its verification record.

## License

Apache 2.0. See [LICENSE](./LICENSE) and [NOTICE](./NOTICE).
