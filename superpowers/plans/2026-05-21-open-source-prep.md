# Open Source Prep — Aion Repos Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add open source essentials (LICENSE, CONTRIBUTING.md, README updates) to two existing repos and initialize a new umbrella repo with the whitepaper.

**Architecture:** Three repos under the future `aion-cognition` GitHub org. `aion-ts` (TypeScript, at `/Users/rhuber/Documents/not-solace-code/aion_code/aion`) and `aion-go` (Go, at `/Users/rhuber/Documents/not-solace-code/aion_code/aion-engine`) get files committed locally. A new umbrella repo is initialized at `/Users/rhuber/Documents/not-solace-code/aion_code/aion-umbrella`. The user handles GitHub org creation, repo transfer, and making repos public separately.

**Tech Stack:** Markdown, MIT License, git

---

## File Map

| Action | Path |
|--------|------|
| Create | `aion/LICENSE` |
| Create | `aion/CONTRIBUTING.md` |
| Modify | `aion/README.md` |
| Create | `aion-engine/LICENSE` |
| Create | `aion-engine/CONTRIBUTING.md` |
| Create | `aion-engine/README.md` |
| Init   | `aion-umbrella/` (new directory) |
| Create | `aion-umbrella/LICENSE` |
| Create | `aion-umbrella/CONTRIBUTING.md` |
| Create | `aion-umbrella/README.md` |
| Create | `aion-umbrella/WHITEPAPER.md` |

All paths are relative to `/Users/rhuber/Documents/not-solace-code/aion_code/`.

---

## Task 1: aion-ts — LICENSE and CONTRIBUTING.md

**Files:**
- Create: `/Users/rhuber/Documents/not-solace-code/aion_code/aion/LICENSE`
- Create: `/Users/rhuber/Documents/not-solace-code/aion_code/aion/CONTRIBUTING.md`

- [ ] **Step 1: Create LICENSE**

Write to `/Users/rhuber/Documents/not-solace-code/aion_code/aion/LICENSE`:

```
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

- [ ] **Step 2: Create CONTRIBUTING.md**

Write to `/Users/rhuber/Documents/not-solace-code/aion_code/aion/CONTRIBUTING.md`:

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

- [ ] **Step 3: Commit**

```bash
cd /Users/rhuber/Documents/not-solace-code/aion_code/aion
git add LICENSE CONTRIBUTING.md
git commit -m "add MIT license and contributing guide"
```

Expected: 1 commit, 2 files changed.

---

## Task 2: aion-ts — README disclaimer and Related section

**Files:**
- Modify: `/Users/rhuber/Documents/not-solace-code/aion_code/aion/README.md`

The current README opens with:
```
# Aion

**Cognitive Memory Engine for AI Agents**

Aion is a memory system that gives AI agents the ability to remember...

---

## Key Features
```

The `## License` section is at line 194.

- [ ] **Step 1: Insert disclaimer block before the first `---` separator**

In `/Users/rhuber/Documents/not-solace-code/aion_code/aion/README.md`, replace:

```
Aion is a memory system that gives AI agents the ability to remember, learn, and reason across conversations. It provides episodic memory (what happened), semantic memory (what things mean), and cognitive structures (goals, decisions, insights) that persist and evolve over time.

---
```

with:

```
Aion is a memory system that gives AI agents the ability to remember, learn, and reason across conversations. It provides episodic memory (what happened), semantic memory (what things mean), and cognitive structures (goals, decisions, insights) that persist and evolve over time.

> **Research Project.** Aion was built as an existence proof of a cognitive memory
> architecture for AI agents — not as production-ready software. It was developed
> alongside a full-time job and published to accompany the
> [whitepaper](https://github.com/aion-cognition/aion/blob/main/WHITEPAPER.md).
> Expect rough edges.

---
```

- [ ] **Step 2: Insert Related section before ## License**

In `/Users/rhuber/Documents/not-solace-code/aion_code/aion/README.md`, replace:

```
## License

MIT
```

with:

```
## Related

- [aion-go](https://github.com/aion-cognition/aion-go) — Go implementation exploring the same architecture with stricter structural boundaries
- [Whitepaper](https://github.com/aion-cognition/aion/blob/main/WHITEPAPER.md) — Architectural principles extracted from both implementations

---

## License

MIT
```

- [ ] **Step 3: Verify**

```bash
grep -n "Research Project\|Related\|aion-go" /Users/rhuber/Documents/not-solace-code/aion_code/aion/README.md
```

Expected: three matching lines — the disclaimer, the Related heading, and the aion-go link.

- [ ] **Step 4: Commit**

```bash
cd /Users/rhuber/Documents/not-solace-code/aion_code/aion
git add README.md
git commit -m "add research disclaimer and related links to README"
```

---

## Task 3: aion-go — LICENSE, CONTRIBUTING.md, and README.md

**Files:**
- Create: `/Users/rhuber/Documents/not-solace-code/aion_code/aion-engine/LICENSE`
- Create: `/Users/rhuber/Documents/not-solace-code/aion_code/aion-engine/CONTRIBUTING.md`
- Create: `/Users/rhuber/Documents/not-solace-code/aion_code/aion-engine/README.md`

- [ ] **Step 1: Create LICENSE**

Write to `/Users/rhuber/Documents/not-solace-code/aion_code/aion-engine/LICENSE`:

```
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

- [ ] **Step 2: Create CONTRIBUTING.md**

Write to `/Users/rhuber/Documents/not-solace-code/aion_code/aion-engine/CONTRIBUTING.md`:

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

- [ ] **Step 3: Create README.md**

Write to `/Users/rhuber/Documents/not-solace-code/aion_code/aion-engine/README.md`:

````markdown
# aion-go

**Cognitive Memory Architecture for AI Agents — Go Implementation**

> **Research Project.** This is a Go implementation of the Aion cognitive memory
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
````

- [ ] **Step 4: Verify**

```bash
ls /Users/rhuber/Documents/not-solace-code/aion_code/aion-engine/LICENSE \
   /Users/rhuber/Documents/not-solace-code/aion_code/aion-engine/CONTRIBUTING.md \
   /Users/rhuber/Documents/not-solace-code/aion_code/aion-engine/README.md
```

Expected: all three files listed with no errors.

- [ ] **Step 5: Commit**

```bash
cd /Users/rhuber/Documents/not-solace-code/aion_code/aion-engine
git add LICENSE CONTRIBUTING.md README.md
git commit -m "add MIT license, contributing guide, and root README"
```

Expected: 1 commit, 3 files changed.

---

## Task 4: Umbrella repo — initialize and create all files

**Files:**

- Init: `/Users/rhuber/Documents/not-solace-code/aion_code/aion-umbrella/`
- Create: `aion-umbrella/LICENSE`
- Create: `aion-umbrella/CONTRIBUTING.md`
- Create: `aion-umbrella/README.md`
- Create: `aion-umbrella/WHITEPAPER.md`

The whitepaper source is at `/Users/rhuber/Documents/not-solace-code/aion_code/aion/docs/aion-whitepaper.md`.

- [ ] **Step 1: Initialize repo**

```bash
mkdir -p /Users/rhuber/Documents/not-solace-code/aion_code/aion-umbrella
cd /Users/rhuber/Documents/not-solace-code/aion_code/aion-umbrella
git init
```

Expected: `Initialized empty Git repository in .../aion-umbrella/.git/`

- [ ] **Step 2: Create LICENSE**

Write to `/Users/rhuber/Documents/not-solace-code/aion_code/aion-umbrella/LICENSE`:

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

- [ ] **Step 3: Create CONTRIBUTING.md**

Write to `/Users/rhuber/Documents/not-solace-code/aion_code/aion-umbrella/CONTRIBUTING.md`:

```markdown
# Contributing to Aion

Aion is a research project, published as an existence proof of the architecture
described in the [whitepaper](./WHITEPAPER.md).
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

- [ ] **Step 4: Create README.md**

Write to `/Users/rhuber/Documents/not-solace-code/aion_code/aion-umbrella/README.md`:

````markdown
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
````

- [ ] **Step 5: Create WHITEPAPER.md**

Copy the whitepaper content verbatim from the source file:

```bash
cp /Users/rhuber/Documents/not-solace-code/aion_code/aion/docs/aion-whitepaper.md \
   /Users/rhuber/Documents/not-solace-code/aion_code/aion-umbrella/WHITEPAPER.md
```

- [ ] **Step 6: Verify all files present**

```bash
ls /Users/rhuber/Documents/not-solace-code/aion_code/aion-umbrella/
```

Expected: `CONTRIBUTING.md  LICENSE  README.md  WHITEPAPER.md`

- [ ] **Step 7: Initial commit**

```bash
cd /Users/rhuber/Documents/not-solace-code/aion_code/aion-umbrella
git add LICENSE CONTRIBUTING.md README.md WHITEPAPER.md
git commit -m "initial commit: whitepaper and project home"
```

Expected: 1 commit, 4 files changed.

---

## Task 5: GitHub setup (manual — cannot be automated)

These steps must be performed by the repo owner in the browser or via the GitHub CLI if the `gh` tool has org-creation permissions.

- [ ] **Step 1: Create the org**

Go to [github.com/organizations/new](https://github.com/organizations/new) and create `aion-cognition`.

- [ ] **Step 2: Transfer and rename aion-ts**

In `mavrik83/aion` → Settings → Danger Zone → Transfer repository.
Transfer to `aion-cognition`. Then rename the repo from `aion` to `aion-ts` in Settings → General.

- [ ] **Step 3: Transfer and rename aion-go**

In `mavrik83/aion-engine` → Settings → Danger Zone → Transfer repository.
Transfer to `aion-cognition`. Then rename from `aion-engine` to `aion-go`.

- [ ] **Step 4: Create and push the umbrella repo**

```bash
# Create aion-cognition/aion on GitHub first (empty, public)
# Then:
cd /Users/rhuber/Documents/not-solace-code/aion_code/aion-umbrella
git remote add origin git@github.com:aion-cognition/aion.git
git push -u origin main
```

- [ ] **Step 5: Make all three repos public**

In each repo's Settings → Danger Zone → Change visibility → Make public.

- [ ] **Step 6: (Optional) Set org profile**

Add a description to the `aion-cognition` org: *"Cognitive memory architecture for AI agents."*
