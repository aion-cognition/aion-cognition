# Open Source Prep — Aion Repos

**Date:** 2026-05-21
**Scope:** Prepare `aion` (TypeScript) and `aion-engine` (Go) for open source publication under a new GitHub org.

---

## Goal

Publish both Aion implementations under the `aion-cognition` GitHub org with proper open source essentials and a unified home for the whitepaper.

---

## Org & Repo Structure

```text
github.com/aion-cognition/aion        ← new umbrella repo (whitepaper + project home)
github.com/aion-cognition/aion-ts     ← transferred from mavrik83/aion (TypeScript)
github.com/aion-cognition/aion-go     ← transferred from mavrik83/aion-engine (Go)
```

GitHub automatically redirects old URLs on transfer. The user must:

1. Create the `aion-cognition` org on GitHub
2. Transfer `mavrik83/aion` → rename to `aion-ts`, transfer to org
3. Transfer `mavrik83/aion-engine` → rename to `aion-go`, transfer to org
4. Create `aion-cognition/aion` as a new empty repo
5. Make all three repos public

---

## Files to Create / Update

### All three repos

**`LICENSE`** — MIT, 2025, Ryan Huber

```text
MIT License

Copyright (c) 2025 Ryan Huber

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

**`CONTRIBUTING.md`** — Shared content across all three repos:

```markdown
# Contributing to Aion

Aion is a research project, published as an existence proof of the architecture
described in the [whitepaper](https://github.com/aion-cognition/aion/blob/main/WHITEPAPER.md).
It was built alongside a full-time job — the code reflects that reality.

**What this means:**
- This is not production-ready software. It is a working proof of concept.
- There is no roadmap or active maintenance schedule.
- Response times on issues and PRs will be slow.

**Contributions are welcome:**
- Bug reports and issues: open a GitHub issue with a clear description
- Pull requests: welcome, but keep scope small and focused
- Discussion: open an issue to discuss ideas before implementing

There is no formal code of conduct beyond basic respect.
```

---

### `aion-ts` (TypeScript impl)

**`README.md`** — Add disclaimer block immediately after the title/tagline, before "Key Features". Also add a "Related" section at the bottom.

Disclaimer block to insert:

```markdown
> **Research Project.** Aion was built as an existence proof of a cognitive memory
> architecture for AI agents — not as production-ready software. It was developed
> alongside a full-time job and published to accompany the
> [whitepaper](https://github.com/aion-cognition/aion/blob/main/WHITEPAPER.md).
> Expect rough edges.
```

Related section to append before License:

```markdown
## Related

- [aion-go](https://github.com/aion-cognition/aion-go) — Go implementation exploring the same architecture with stricter structural boundaries
- [Whitepaper](https://github.com/aion-cognition/aion/blob/main/WHITEPAPER.md) — Architectural principles extracted from both implementations
```

---

### `aion-go` (Go impl)

**`README.md`** — New file. The repo currently has no root README.

```markdown
# aion-go

**Cognitive Memory Architecture for AI Agents — Go Implementation**

> **Research Project.** This is a Go reimplementation of the Aion cognitive memory
> architecture, built to explore how the same design holds up under Go's stricter
> structural constraints. It was developed alongside a full-time job and is published
> alongside the [whitepaper](https://github.com/aion-cognition/aion/blob/main/WHITEPAPER.md)
> as a companion to the TypeScript implementation. Expect rough edges.

---

## What This Is

Aion is a cognitive memory system for AI agents organized around three concurrent
processing loops: online recall, asynchronous reflection, and autonomous introspection.
This repo is a Go exploration of that architecture, informing the structural decisions
described in the whitepaper.

The Go implementation differs from the TypeScript version in its approach:
stricter package boundaries (`core` / `ports` / `adapters`), explicit concurrency
control, and a cleaner separation between the three runtime binaries.

See the TypeScript implementation at [aion-ts](https://github.com/aion-cognition/aion-ts)
for the more feature-complete version.

---

## Architecture

Three binaries, each mapping to one of Aion's cognitive loops:

| Binary | Loop | Description |
|--------|------|-------------|
| `conductor` | Online Recall | Hot path — handles agent queries, constructs MemoryPacks |
| `scribe` | Reflection | Sole durable write path — asynchronous enrichment pipeline |
| `curator` | Introspection | Autonomous maintenance agent — observe/decide/act/learn |

Shared infrastructure: Neo4j (graph + vectors), PostgreSQL (ops ledger), Redis (job queue).

---

## Project Structure

```text
aion-go/
├── cmd/
│   ├── conductor/    Hot-path query runtime
│   ├── scribe/       Reflection/write runtime
│   ├── curator/      Autonomous maintenance runtime
│   └── aion-debug/   Debug tooling
├── internal/
│   ├── core/         Business logic (no adapter imports)
│   ├── ports/        Interface definitions
│   ├── adapters/     Infrastructure implementations
│   ├── runtimes/     Wiring per binary
│   └── config/       Configuration
├── api/proto/        gRPC definitions
└── deploy/           Deployment configuration
```

---

## Quick Start

### Prerequisites

- Go 1.25+
- Docker with Docker Compose v2

### Run

```bash
# Start infrastructure
docker-compose up -d

# Run a binary
go run ./cmd/conductor
go run ./cmd/scribe
go run ./cmd/curator
```

---

## Related

- [aion-ts](https://github.com/aion-cognition/aion-ts) — TypeScript implementation, more feature-complete
- [Whitepaper](https://github.com/aion-cognition/aion/blob/main/WHITEPAPER.md) — Architectural principles extracted from both implementations

---

## License

MIT
```

---

### `aion` (umbrella repo)

**`README.md`** — New file.

```markdown
# Aion

**A Cognitive Memory Architecture for AI Agents**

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

| Repo | Language | Notes |
|------|----------|-------|
| [aion-ts](https://github.com/aion-cognition/aion-ts) | TypeScript | More feature-complete. Three services: memory-engine, reflection-engine, introspector-engine. |
| [aion-go](https://github.com/aion-cognition/aion-go) | Go | Explores the same architecture with stricter structural boundaries. Three binaries: conductor, scribe, curator. |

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
```

**`WHITEPAPER.md`** — Full whitepaper content (from `aion-whitepaper.md` provided by user).

**`LICENSE`** — Same MIT text as above.

---

## What the User Must Do on GitHub (Not Automatable)

1. Create org `aion-cognition` at github.com/organizations/new
2. Transfer `mavrik83/aion` to `aion-cognition`, rename to `aion-ts`
3. Transfer `mavrik83/aion-engine` to `aion-cognition`, rename to `aion-go`
4. Create new repo `aion-cognition/aion` (empty, public)
5. Make all three repos public
6. (Optional) Set org description and avatar

---

## Constraints

- Do not modify any existing source code — only add/update root-level markdown and LICENSE files
- Commit changes to `aion-ts` and `aion-go` repos locally before the user transfers them
- The umbrella `aion` repo is initialized fresh; its files are committed directly
