# Next aion-local build

Revised September 27, 2026, following Ryan's cancellation of the Fable campaign.

**September 28 update:** Ryan wants one provider choice and one required key for all hosted generation, including description refresh. The [single-provider follow-up](24-single-provider-follow-up.md) specifies this addition and permits targeted prompt fixes. Continue the completed implementation; do not restart it.

**Status: Ryan has requested handoff of this revised scope to the existing Opus 5.5 session. Begin with the code-path inspection below, then implement this scope.** The abandoned Fable campaign remains cancelled.

This replaces the previous 17-packet plan. Its contracts, evaluation apparatus, budget framework, and unfinished implementation are discarded. Start from the currently live aion-local build.

## Purpose

Let a hosted model judge which retrieved memories help the current situation. Learn whether that helps through ordinary use. Relevance belongs to the model and the substrate's experience; it is not established by a hand-written acceptance formula.

Keep the existing graph, vector indices, reflection, introspection, reinforcement, and decay. The longer-term multi-vector architecture remains separate research.

**Standing autonomy requirement, reaffirmed September 28:** Aion's runtime must require no human review, approval, adjudication, manual promotion, or mandatory feedback. Its own loops decide, act, abstain, and recover. Internal proposals need autonomous consumers; missing evidence remains explicit without becoming a human approval queue. The follow-up identifies proposal resolution and exhausted-job recovery as inspection targets.

## Starting point

Repository: `/Users/rhuber/Documents/not-solace-code/aion_code/aion-local`.

The live baseline is `main` at `b5c5b3ecd5255668d8a5202afec7b23dca6fecb9`, plus the seven original uncommitted reflection-repair files. They fix repeated neighbor-vector transfer, completion-ID collisions, and misleading failure diagnostics. Preserve those files and the compiled build. A checkout of HEAD alone is not this baseline.

Those repairs restored capture and extraction. Some semantic work still waits on evidence size or coverage. The live queue continues to change; the earlier count of 161 exhausted jobs is historical, not a recovery target.

The earlier full test run had 6,045 passed, 22 failed, and 39 skipped tests. Preserve its [incident report](../../campaign-artifacts/next-phase-2026-09-27/reflection-repair.md) and failure inventory. Do not use those failures as permission to repair the entire repository.

## Read and map before editing

Before each substantive change, trace the current code path and its callers. Read implementation, not just comments or the old plan. Use Augment Aion for semantic search and verify the actual checkout.

For the provider change, map configuration and credentials, role/model selection, backend construction, request serialization, response parsing, errors/cancellation, usage/pricing, and delivery or publication. Check MCP startup and CLI maintenance/replay entry points; do not stop at an adapter class that nothing calls.

For recall, trace query input through discovery, evidence resolution, assessment, packing, final revalidation, and delivery effects. Identify how technical fallback follows the same path. Check the Anthropic-specific narrative sizing assumptions and stale battery instructions before they cause another round of corrections.

Keep a short working note naming the real functions, intended edits, unresolved assumptions, and focused checks. Then implement. This is preparation for a small change, not another contract-writing phase or review campaign.

## Explicit scope

### 1. Raw-query retrieval with model assessment

This is the first implementation deliverable. It does not wait for a redesigned reflection scheduler, a new budget ledger, or a benchmark project.

Use the redacted original query as the primary retrieval input. Keep supplied summary context at its existing lower priority. Give the assessor the supplied recent turns; do not generate extra retrieval cues from them in this first change. Keep existing embedding, lexical/entity search, graph activation, recency, and context resonance.

After discovery and evidence resolution, give the selected model the candidates, query, conversation context, provenance, and relevant time/status information. Include associative memories and triggered intentions so it can consider the situation beyond literal word overlap.

Haiku is the current reference. GPT-6 Luna, API model ID `gpt-6-luna`, is explicitly in scope. Add the OpenAI adapter and end-to-end plumbing: credential/config loading, provider/model selection, actual request dispatch, structured response handling, cancellation/refusals, usage/pricing, and the existing spending controls. Support the recall and background-generation paths through the existing provider interface, with equivalent hosted prompt handling. Retain Haiku as a selectable option and keep local embeddings unchanged.

Ryan will have an OpenAI API key ready for live verification. Mapping, implementation, and scripted transport tests can proceed without it. Tell Ryan the supported configuration variable when the real call is ready; do not print or commit credentials. An unavailable selected provider must be reported honestly, not silently replaced with another model.

Compare a few actual assessment and reflection-judgment inputs, then choose explicitly for ordinary use. Do not require agreement with Haiku or select solely from the rate card. There is no automatic confidence-based model router or new benchmark campaign. No live provider change has been made.

Make one normal assessment call. Ask for selected candidate IDs in usefulness order. The prompt should allow direct answers, useful associations, reminders, uncertainty, and a valid empty selection. It should not demand a quota from each category or agreement with existing similarity rankings.

Honor a valid model selection. Do not veto it because it rejects many candidates, chooses an unexpected association, returns few memories, or disagrees with deterministic ranking. Do not add a plausibility score, minimum useful-item count, irrelevant-percentage cutoff, confidence floor, or second semantic judge.

While integrating this path, check whether an existing relevance filter would prevent the assessor from seeing a useful candidate. Distinguish search ranking and finite resource limits from a rule substituting for semantic judgment. Remove a redundant relevance veto in the touched path when it defeats the assessor's purpose; do not treat embedding calibration as proof of usefulness or turn this into a graph-wide threshold rewrite.

Host code checks that returned IDs exist and assembles their existing records. It preserves source, temporal, redaction, and publication correctness. That prevents corrupt or misattributed records; it does not decide whether the model's relevance judgment is acceptable.

Reuse the current provider, timeout, spending controls, retrieval limits, and pack budget. Do not add another capacity-management subsystem. Make any omitted input visible. If the request cannot be processed, use the existing ranking over the retrieved candidates and disclose the technical failure. A valid empty assessment is not a technical failure.

Keep the current serving boundary intact. If evidence changes before the response is committed, discard the stale assessment and follow the existing revalidation/fallback path. Do not call a model while holding the publication guard. Record delivery effects from the answer actually served.

Keep an easy switch to the previous recall path for comparison and rollback. Raw retrieval with existing ranking can be used as a debugging control; it does not need its own release program.

Likely code areas: `packages/core/src/recall/application/cues.ts`, `recall.ts`, `serving-assembly.ts`, `serving-effects.ts`, one assessment prompt/adapter, the generation provider adapter, and existing configuration/output/usage metadata. Keep changes confined to these seams and their tests.

Done means the new path runs end to end, the selected provider/model actually handles its requests, usage is recorded correctly, valid model selections are honored, records stay correct, and technical failure falls back honestly. That makes it ready for ordinary use, not proven superior in every situation. A standalone adapter class without the application wiring is not completion.

### 2. Correct native incremental-build detection

Fix the false stale/unstamped result when a successful incremental build leaves entry-file mtimes unchanged. Also distinguish dirty source from an exact clean commit.

Use the existing build flow and a small success record or compiler-informed check covering its actual inputs and required outputs. Build from a stable checkout. Check dependency/config changes, missing or stale output, and failed compilation. Do not construct a general build-attestation system or adversarial source-tamper framework.

Done means an ordinary valid incremental build is recognized and an unbuilt change is not reported as the running build. A forced rebuild must not be the workaround.

### 3. Complete the GDS check

Read the installed Neo4j/GDS versions and verify the functions/procedures Aion actually calls. Exercise projection, community labeling, and cleanup on a disposable matching installation.

Update the native compatibility result when the behavior is verified. Do not upgrade the database, change Docker pins, or alter community algorithms merely to remove a warning.

Done means the installed pairing has concrete compatibility evidence and doctor reports that evidence accurately.

### 4. Targeted reflection follow-up

Preserve the live repairs. Inspect current failures after the recall path is working, and address a reproduced cause with a narrow change to the existing implementation.

An obsolete input allowance below the configured model's usable capacity is a candidate for correction. An incorrectly recorded scope is a candidate for a targeted repair through the existing producer. Neither justifies fabricating evidence or silently dropping required source text.

Keep successful stage results. Retry only work whose cause was corrected. Leave genuinely missing evidence visible. Do not promise an empty backlog or reset every exhausted job.

A new deferred-pair engine, general scope-census service, new queue, or schema/state-machine redesign is outside this build. If a reproduced failure requires that larger change, report it as a separate decision. Do not make it a prerequisite for recall, build detection, or GDS.

Done means the specific diagnosed failure is corrected and demonstrated, or its need for separate scope is stated precisely. It does not mean every historical source has completed every possible interpretation.

## Judge relevance through use

Start with a few real recent questions to check wiring and inspect the returned memories. Include a decision, an indirect association, a correction, and a question with no useful memory. These are examples to examine, not a scored admission gate.

Then use the new recall path in ordinary work. Notice whether it provides context the agent actually uses, reduces distracting recall, remembers decisions, and brings useful associations forward. Record concrete misses and surprises through existing traces and memory observations.

Keep existing plasticity and introspection learning active. Being retrieved, being delivered, being used, and being true are different facts. Preserve their existing distinctions. Do not invent positive feedback or make Ryan grade every recall.

Use observations to improve prompts and retrieval when a real failure is understood. There is no fixed 120-case corpus, model self-grading authority, percentage-improvement target, cold-cost ratio, or automatic promotion/rejection formula. Latency and cost remain visible operational facts.

## Verification and boundaries

Test the changed behavior: correct ID mapping, a valid empty response, an unexpected association, technical fallback, changing evidence, and delivery accounting. Do not assert that nondeterministic model output must match one golden answer.

Run ordinary build, type, lint, and software-correctness checks on the integrated change. Fix regressions introduced by the change. Report inherited failures separately and honestly; do not expand this build into clearing every old failure. Do not claim a green full suite when it is not green.

A provider switch does not require a blanket rerun of paid semantic batteries or retuning the unchanged Arctic embedding space. Use a few real examples to inspect model behavior, then ordinary use. Broad model batteries are optional diagnostics, not permission for a model to act. Correct the stale `AGENTS.md` descriptions of battery-driven mode selection as part of the provider change; the current tests already pin those defaults independently of their headline scores.

Keep tests for parsing, accounting, identities, historical records, and duplicate writes. Reconsider assertions that force a particular semantic choice or a minimum number of model actions. Inspect model-specific assumptions in the touched path, including hosted narrative sizing and confidence interpretation, without expanding into a general retuning or test-framework project.

No graph-free rewrite, local training, cache experiment, new campaign spending framework, permanent model-quality veto, parallel research program, or general historical-data cleanup belongs to this scope. Existing runtime limits and financial controls remain in force.

Keep existing description-refresh batching and make that lane work with either selected provider, as specified in the September 28 follow-up. OpenAI batch transport for this existing producer is now in scope. Additional batch producers and OpenAI Flex remain separate optimizations. Do not pad prompts for caching.

Opus 5.5 leads. Any subagents must use Opus, Sonnet, or Haiku explicitly, with at most three active at once. Delegate bounded tasks only when useful; direct implementation is also fine. There is no mandatory model ladder, contract-freeze phase, packet graph, receipt protocol, or review-of-review loop. Use one focused review of the actual changes; add another only for a concrete unresolved problem.

The [whitepaper audit](20-agentic-plan-adversarial-review.md) explains this correction. The [short execution handoff](19-agentic-completion-plan.md) carries Ryan's current instructions.
