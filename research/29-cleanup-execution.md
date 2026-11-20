# Finish the fixes and simplify Aion

September 29, 2026. Ryan explicitly authorizes Astra and the existing Claude/Opus session to execute all four items autonomously until complete: fix and locally deploy the current bugs; sweep and correct all maintained documentation/comments; sweep code and tests for dead, unused, and erroneous implementation; simplify the CLI to one point of use across modes.

This supersedes earlier read-only restrictions and pending execution questions for this work. Local commits, merges, builds, and native service restarts are authorized. No remote push or substrate reset is requested. Preserve the live stores and credentials. The current store is soak evidence; historical backfills and clearing its backlog are not goals.

The dynamic-prompt idea is recorded in [note 28](28-self-editing-prompts.md). Keep that research, a new two-tier recall format, and extra cue-extraction experiments out of this cleanup. Narrow prompt corrections for demonstrated mistakes remain allowed; no selection quota or deterministic relevance veto.

## Ownership and order

Opus owns current runtime fixes, the full code/test audit outside the CLI, and the full maintained-documentation/comment sweep. Astra owns the CLI unification implementation and its tests in a separate worktree, plus independent integration and deployment verification. Coordinate overlaps through this directory and pane messages. Do not edit each other's active files.

Ship the current runtime bug fixes locally first. Astra can map and implement the CLI independently while that happens. Then integrate the CLI and audit corrections, reconcile documentation against the final behavior, run the full appropriate checks, and deploy the final result locally. Opus is the single operator for live merges/builds/restarts unless explicitly handed to Astra. Do not rebuild the live checkout while the service is loading from it.

Keep one concise working record with the audited areas, actual findings, fixes/commits, and executed checks. No packet graph, contract-writing phase, mandatory agent ladder, repeated review campaign, or user approval stops. If subagents help, use only Opus, Sonnet, or Haiku, at most three active.

## Current fixes

Use [reply 27](27-post-deploy-findings.reply.md), including Ryan's later root-cause correction:

- Reproduce and fix backbone evidence-state creation on a fresh substrate, including the writer responsible for label drift. Preserve structural identities; do not hide the failure by excluding every backbone node from reasoning. No historical census repair project.
- Give batch settlement a real waiting-work signal in the existing scheduler so pending and due work runs autonomously.
- Make `AION_DAILY_CEILING_USD` the shared setting, with the old Anthropic name as a working alias. Preserve the configured amount, existing ledger, and one-provider behavior.
- Correct wasteful OpenAI cache writes through the existing request builder. Verify current official API behavior and usage. Do not pad prompts or introduce cache infrastructure.
- Reproduce and fix the embedding context-overflow path. Preserve full captured content and the existing embedding model/vector space; do not silently mark missing vectors complete.
- Fix the identified stale test fixtures and any other actual errors found by the authorized sweep. The synthesis no-op message is not a separate demonstrated bug.
- Read entity-resolution outcomes and correct inconsistent prompt semantics where supported. The number of merges, proposals, or recalled items is not a correctness score. No new judge or human review queue.

These are engineering corrections supporting autonomous model judgment. Missing data must remain honestly represented. No Aion runtime operation may depend on a human approval, adjudication, manual promotion, or mandatory feedback step.

## Full maintained-source sweep

Audit the entire active `aion-local` repository: production modules, tests/fixtures, scripts, configuration, packaging, wrappers, Docker/native installation, hooks, and exported/public entrypoints. Inspect dynamic loading and command/config registration before calling something unused. Static scans are candidates for investigation, not authority to delete public APIs or operational scripts.

Remove genuinely dead and duplicate code. Correct erroneous paths and stale tests. Preserve tests for identities, accounting, concurrency, publication, source correctness, and actual user behavior. Remove obsolete semantic golden-answer gates or misleading test machinery where they contradict the current architecture; do not delete failing tests merely to make the suite green.

Read and correct every maintained README, docs page, agent instruction, inline/doc comment, help message, example, and environment template against the implementation. Cover provider choice, hosted generation versus local embeddings, native/Docker operation, autonomous proposals/recovery, and actual build/test commands. Review active architecture descriptions in `aion-cognition` for claims affected by the final changes. Historical research, logs, rollback copies, and cancelled campaign snapshots are history, not current documentation to rewrite or source to refactor; mark their status where readers could confuse it.

The sweep must account for all maintained areas, not only grep hits. Use concise inventories and direct source inspection. Do not turn it into a new tooling project.

## One CLI

The public command is `aion` for both native and Docker installations, with the same subcommands, help, and configuration behavior. The install mode is selected once and recorded; ordinary commands use it. Explicit first-install selection remains available. Selecting Anthropic or OpenAI must not require different CLI workflows.

Remove the need to choose between `aion` and `aion-native` or understand `init local` versus `init full` as different products. Retain narrowly necessary compatibility shims for existing installed references, but do not duplicate implementations or advertise parallel paths. Keep capture/local embeddings and hosted-generation availability accurately described.

Preserve the existing stores and pairing when dispatching. Choosing an entrypoint or requesting help must not silently start a different install, migrate data, or require Docker for native use. Keep installation-specific lifecycle actions behind the single command.

Astra will own `bin/`, `packages/cli/`, and any necessary root package-bin wiring. Opus may inspect those areas but should send findings rather than make overlapping edits. Opus owns the repository-wide documentation reconciliation after the CLI behavior settles; Astra will provide the exact final usage.

## Completion evidence

Build, typecheck, lint, formatting, and the full appropriate test suite must run on the integrated result. Diagnose failures and correct actual code or fixture bugs. Use disposable databases and isolated install tests; never run destructive test fixtures against the live substrate. Confirm the real Docker artifact still builds and exercise both install dispatch paths.

Verify the final local native service build, selected provider, same store/coverage identity, working hooks/recall/reflection, and ordinary maintenance progress. Verify native and Docker CLI help/status/setup behavior with isolated fixtures and appropriate smoke checks. Confirm a fresh substrate works without historical repair.

Do not require the soak backlog to empty, indefinite waiting for a model-quality score, or a human approval before finishing authorized work. Report concrete remaining external limits honestly. Do not claim completion while one of Ryan's four requested deliverables remains undone.
