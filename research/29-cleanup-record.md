# Cleanup working record

Execution record for [note 29](29-cleanup-execution.md). Opus keeps it; Astra appends its CLI results. Live `main` at the start was `7eaa471c`.

## Substrate reset (2026-09-29, after completion, Ryan's instruction)

Ryan: "run the reset. DO NOT STORE A SNAPSHOT." It followed `docs/operations.md` "Resetting the substrate", native profile, with no copy of anything taken.
- **Targets, inspected first:** `~/.aion` (455 MB: SQLite, archive, logs, hook-state cursors, install manifest). Neo4j's `databases/neo4j` (221 MB) and `transactions/neo4j` (449 MB) under `/opt/homebrew/var/neo4j/data`, which `neo4j.conf` `server.directories.data` names. The `system` database, which holds the password, was kept.
- **First attempt:** it stopped safely before deleting anything. A Neo4j JVM outlived the script's 5 s grace after `brew services stop`, and the grace is now 60 s. Rerun steps: service `bootout`, Neo4j stopped (Bolt down, no JVM), both directories deleted, Neo4j started, `aion init`. All exited 0.
- **Result:**
  - Build `f213008b`, new substrate **`60f8ebff`**, new coverage epoch **`dc89ddba`** (active).
  - Schema created, backbone Member and Workspace created, `doctor` 20 passed.
  - The service logged `backbone birth census published`, so the new backbone is counted from birth.
  - Queue empty, no warnings.
- **Effect on the disclosed limitation:** legacy node `1d783b1e` and the 166-row dead-letter backlog are gone with the old store. With cleared hook cursors, hooks read only a bounded 64 KiB tail, and the intake birth fence drops anything stamped before `60f8ebff`'s birth.
- **Not retained:** all memory since 2026-09-14, including the experience archive, so nothing can be replayed.

## Completion (2026-09-29)

Live `main` is `f213008b`, deployed natively and serving on unchanged substrate `b8b0d98b` and coverage epoch `0204fe83`. Astra independently verified the final build, clean main checkout, unchanged full store and coverage IDs, and all 20 doctor checks from `/tmp` through the installed `aion` command. Nothing is pushed, and there was no reset. The evidence is in the sections below.

1. **Current bugs fixed and deployed.**
   - `fix-io`, `fix-backbone` and `fix-sched` are merged.
   - Triage fixes: `tests-tooling` and `tests-clock` merged; `tests-gates` merged with its production pack classifier rejected, left on `tests-gates-wip`.
   - Checks on `ed692d57`: tsc, eslint, prettier, build and unit all passed, and so did the Docker build. On `1b17f833`: tsc, eslint, prettier, build and unit passed again.
   - Integration is fully accounted for: 129 files passed in run 1, 110 of 111 in the fresh-pool rerun, and `community-bridge` is fixed in `c6b82ccd`. `t10a` and `t10bf1` pass alone. `keyed-close` changed only in reporting and was not rerun, since it is a paid battery.
   - Live checks: provider activation 4/4, OpenAI cache 1/1, live batch 1/1.
2. **Maintained docs and comments corrected.**
   - Docs: README, AGENTS, `.env.example`, harness, degradation, operations, architecture, the whitepaper's factual deltas, and the package READMEs.
   - Comments and help text: a repo-wide sweep. The scan list and coverage are under "Documentation and comment sweep".
3. **Dead, unused and erroneous code and tests.**
   - Removed: `narrative-chunks`, `logical-counters`, `batch-cadence-report` and their self-tests; the broken `cleanup:narratives` script; the Ollama generation-tuning doctor warning; three unused barrel exports.
   - One narrative sizing rule; the two local knobs are retired.
   - Measured model-output cutoffs and golden selections in the recall batteries are now diagnostics. Host, provenance, mutation, currency and rendering checks are kept.
4. **One CLI for both install modes.** Astra's `unified-cli` is merged, and `aion` is linked into `~/.local/bin`. It works from `/tmp` in a fresh login shell: `help`, `status`, and `doctor` with 20 passed.

**Disclosed, not a completion criterion (Astra):** the historical dead-letter backlog. An initial read-only post-deploy snapshot held **164 exhausted rows**: 163 `integrate` and 1 `attach_vectors`. They were enqueued from 2026-09-14T18:35Z to 09:35Z today, 24 of them today.

| Failure shape | Rows |
|---|---|
| "reflection incomplete" with 7–10 stages already applied | 151 |
| named stage failures | 12 |
| an Ollama embed rejected as over-length, from before `fix-io`'s input shortening deployed | 1 |

The build change makes these eligible for `dead_letter` reconsideration on its own schedule. No drain, forced repair or extra gate was run or added, and none is required here.

**Known limitation on live `c6b82ccd`, stated explicitly (Astra's live reflection check, confirmed read-only by Opus):** capture and enrichment work, but a reflection involving the legacy Aion node `1d783b1e` cannot complete.
- Astra's episode `6b81ec8e-9a2b-4a27-ab04-3f5c3aa27291` was stored and applied 10 stages.
- Its `integrate` job then exhausted 5 attempts at 10:01:35Z with "reflection incomplete (10 stages already applied): entity-dedup: required_scope_missing, required_scope_missing".
- The log addresses identify only `1d783b1e`. An older build minted that node without the scope proofs the entity judge requires, the known pre-reset gap. Recall reports the same gap as `unverified_scope` on its ownership and interpretation text.
- Entity-dedup withholds the pair rather than judging it, which is the correct refusal. So every reflection whose entities meet that node stays incomplete and exhausts into the dead-letter backlog.
- A later read-only snapshot found 70 of 166 exhausted rows carrying `entity-dedup: required_scope_missing`, and 78 carrying `required_scope_missing` in any stage. The backlog grows with each such reflection.
- Per note 29 there is no backfill and no reset. Clearing it takes Ryan's later reset, or a separately authorized backfill of that node's scope proofs.

**Settled at scope close (Astra, 09-29):**
- Raw-mode context resonance on nonsense queries is a **diagnostic**, not an `it.fails` contract and not a reason to add a content-floor gate.
  - The whitepaper's context resonance section has the centroid average the activated context a cue-seeded path supports.
  - Whether an association is worth serving is the recall model's judgment under `assess`.
  - `f213008b` prints the per-query association counts and keeps only the floors' admit-nothing check.
- `decisionBoost` is **retained cues-only behavior**: it fires only when the `cues` mode extracts a decision intent. It is not a decision for Ryan.
- `session_missing` closes, from recall-only sessions that never created a Session node, now log at **debug** (`f213008b`). Every other close refusal still warns, and a unit test holds both levels.

## Ownership and worktrees (Opus)

| Area | Worktree | Branch |
| --- | --- | --- |
| Backbone scope proofs on a fresh substrate; `Memory` label drift | `aion_code/aion-local-np-autonomy` | `fix-backbone` |
| Batch-settlement waiting-work signal; `AION_DAILY_CEILING_USD` alias | `aion_code/aion-local-np-batch` | `fix-sched` |
| OpenAI cache writes; Ollama embed overflow; two stale tests | `aion_code/aion-local-np-review` | `fix-io` |
| Integration, audit and docs | `aion_code/aion-local-assess` | integration branch, from `main` |

Astra owns `bin/`, `packages/cli/` and the root package-bin wiring. Opus does not edit them.

## Working rules (Astra, agreed)

- As branches finish, run focused checks on each branch's own changes, then one full-suite run on the integrated result.
- Run no parallel duplicate full or baseline runs in the same checkout. The `service.int` cause is established.
- Keep one writer per file.
- Start the full code and docs sweeps only after the first deployment.

## Runtime fixes

(Filled in as each lands: finding, fix, commit, checks.)

### fix-backbone implemented (in review)

Commits: `a30b59c6` (label fix), `01963d0f` (backbone birth census), `cc031bea` (`service.int` fixture).

- **Root cause.** `bootstrapBackbone` mints Member, Workspace and Substrate before any publication coordinator exists: in the service at `mcp/src/bootstrap.ts:182`, before `:194`, and in `aion init`. Entity resolution then passes `minted: false` for backbone matches, assuming someone counted them, and nobody did. Mentions only advanced the unknown-census mention and participation scopes. A disposable fresh substrate reproduced it: 0 judge calls and the run not applied. This is a producer defect, not legacy damage.
- **Fix.** Backbone nodes get a creation mark (`extraction_method: 'backbone'`). A new `backbone_birth` publication, run by `publishBackboneBirth` at service start after coverage activation and before the worker, establishes the 7 support scopes plus `graph.node_state` and its mirror, for marked nodes only. It is idempotent: a second start reports `nothing_owed`.
- **Label drift.** `buildStampedNodeWrite` gave every matched `Entity` node the `Memory`/`AionNode` companions, backbone nodes included. The new `matchedCompanionLabels` gives backbone matches only `AionNode`.
- **`service.int`.** It boots on the selected provider via `testGenerationEnv()`. Keyless, it asserts the episodes stay queued without spending attempts. Before: `beforeAll` failed after 246 s. After: 10 passed and 1 skipped (the keyed case), in 40 s.
- **Checks.**
  - Typecheck, lint and format are clean.
  - 23 targeted integration files: 20 passed, 2 failed, and those 2 fail identically on the base (`entities.int`, whose live-model cases don't skip keyless, and `cli/last.int`, which has the same Anthropic-only literal).
  - Mutation checks fail as expected.
- **Soak store.** Its backbone nodes carry no mark, so the Substrate stays blocked until the reset (`nothing_owed`). No backfill, as intended.
- **CLI touch points, now Opus's.** `cli/src/replay.ts:311` must call `publishBackboneBirth` after `lifecyclePublications`. `cli/src/last.int.test.ts:32,106` needs `testGenerationEnv()` and the keyless wait.
- **Known limit.** A Member rename in `aion init` does not advance `graph.node_state`.
- **Docs sweep item.** `docs/architecture.md` still says "Five producers"; there are now six.
- **Deploy.** `backbone_birth` is a new publication kind, so deploy with a single writer.

### Batch release retry (Astra's finding, routed to fix-sched)

[29-astra-review](29-astra-review.md) found a gap in `f319fdff`. A failed vendor-file deletion after the last row settles is never retried: the settlement operation skips any provider with no outstanding rows, and the new demand signal scores that state zero.

I routed the finding to the running `fix-sched` implementer before its review began. The fix makes pending `batch_release:*` records with `released:false` count as demand, and makes them drive the retry path with the existing key checks and cadence. It adds a test: the last row settles, the release fails once, and a later tick retries and clears the record.

### fix-sched landed; a coordination slip

`fix-sched` is complete:

- `f319fdff`: batch demand census and relevance.
- `eb5bddc4`: `AION_DAILY_CEILING_USD` is canonical, with the old name as an alias and a notice on mismatch. The value stays at `anthropic.dailyCeilingUsd`, because the CLI reads it there.
- `e93f5766`: pending vendor-file releases drive demand and retry after the last row settles.

Checks: the unit suite passed with 4911 tests and 7 skipped. Six integration files passed, and the two paid live tests skipped. The scheduler tests prove that owed work runs within one starvation span, that an empty or keyless lane yields its slot, and that backbone emergencies still outrank the pump. Restoring the old constant fails them.

**Slip:** routing Astra's two findings with SendMessage to running workflow agents resumed a second copy of each agent in the same worktree, instead of reaching the running one. The `fix-sched` copies finished coherently. On `fix-backbone`, the workflow's copy committed `a30b59c6` (backbone merges no longer add `Memory`) and `01963d0f` (backbone identities counted at birth). The resumed copy is writing the `service.int` fix. Both copies are left to finish, so neither fix ends half-applied, and the combined branch is checked before it merges. The lesson is saved: no messages to workflow-owned agents.

**Rollback hazard (from fix-sched):** older builds reject `AION_DAILY_CEILING_USD` as an unknown variable. Keep the live `.env` on `AION_ANTHROPIC_DAILY_CEILING_USD=20` until the rollback copies are retired.

### Entity-resolution outcomes (read-only, live soak store)

This work produced no code change. `proposal_resolution` has resolved 20 entity-merge proposals since 9/17, recorded under `introspection:resolution:entity_merge:*`. All 20 were dismissed, and none was applied.

Every dismissal separates related things that are genuinely distinct:

- a command versus its runs
- an issue versus its investigation directory
- a ticket versus the event it tracks
- a domain entity file versus the table it defines
- a Slack channel versus a Notion space
- a specific MCP server versus the general category
- a plan versus its kickoff file

In 18 of the 20, both passes said "two referents". In the other 2, the first pass said "one referent" and the reviewer split the pair, correctly both times:

- `correct-toc-visit.service.ts` versus the admin note it generates
- the issue versus the investigation project directory

No live case shows the reviewer inventing an objection, and none shows a true duplicate dismissed. The product-named-after-company inconsistency between the two prompts has no demonstrated live miss. Per reply 27, the prompts stay as they are. The 112 open proposals are a backlog the operation works through over time; their count is not a quality signal.

## Code and test audit

The initial findings and handoffs below are retained as history. Their completed fixes and explicit keep decisions follow them.

- **Dependencies:** done in `e19b9843` on `cleanup-integration`, which was cut from `7eaa471c` with `unified-cli` `4d883fe4` fast-forwarded in.
  - `npm update fast-uri` resolved to 3.1.8, inside the existing range.
  - npm 11.6.1 also normalized unrelated parts of the lockfile: peer flags, license fields, and pruned optional `@emnapi` peers. That was reverted. The commit changes only the `fast-uri` entry and the root `bin` field. The `bin` entry was already in `package.json` at `7eaa471c`, so the lock's missing root `bin` was inherited, not introduced by the CLI unification. Astra's correction; the `e19b9843` commit body attributes it wrongly, and this record supersedes it.
  - After a clean `npm ci`, `npm audit` reports 0 vulnerabilities.
- **Sweep items from [29-astra-review](29-astra-review.md):**
  - `reflection/test-support/quality-harness/run.ts` backs `npm run quality:extraction`. It is still Anthropic-only (`AnthropicHaikuClient`, Anthropic settings only), and its comment claims it measures the selected model. Fix: honor the selected provider, or retire it deliberately. No second key and no battery campaign. **Astra owns this fix (09-29):** reuse the existing selected-provider plumbing, keep diagnostic and accounting behavior, verify with injected responses. Opus leaves that entrypoint and the shared routing helpers untouched, and updates the `AGENTS.md` `quality:extraction` line once Astra's commit lands.
  - `barrel-consumers.test.ts` counts identifier-shaped words, including comments and strings, not references. Use source and reference inspection for dead-code decisions. Never keep an export alive with a textual mention.
  - Inventory: about 1,563 tracked files. The sweep must account for every maintained area, including comments and test-support entrypoints, not only grep hits.
- **Compiler and export leads (Astra, `29-astra-review` "Compiler and export audit leads"):**
  - **Excluded tests.** `tsconfig.tests.json` and `eslint.config.js` exclude `review-*.test.ts` and `review-*.int.test.ts` from typecheck and typed lint, citing old hash-pinned review artifacts, while Vitest still runs those files. Classify each file as maintained or history, then make the config and its comments agree. A green `typecheck:all` does not currently cover every test. Astra measured it without editing config (`/tmp/aion-review-types-20260929.json`): including all 26 `review-*` files produces only 9 unused-import diagnostics, in three files (`review-D3-spend.test.ts`, `review-birth-storage.test.ts`, `review-E2-write-boundaries.int.test.ts`), and no type-contract errors. The fix is to remove the exclusions from both configs, delete the unused imports, and correct the "immutable" comments. No new audit machinery is needed. **Astra owns this fix** in its checkout: `tsconfig.tests.json`, `eslint.config.js` and the `review-*.test.ts` coverage edits, with no production changes. When it was handed over, the three triage branches had no overlapping files, and their owned lists include no `review-*` or config files.
  - **Barrel exports.** `listLedgerEntries`, `cueDegradedRate` and the introspection `Decision` type appear used only through comments or property names. `readCurrentCoverageContract` and `OperationEffectiveness` are imported by subpath rather than through the barrel. These are candidates for trimming from the barrel, not for deleting the functions, after checking compatibility. Keep `runningInContainer`: MCP's `http.ts` re-exports it.
- **Module leads (Astra, checked):** each needs a purpose check before any decision. There is no blanket deletion and no new tooling.
  - `reflection/domain/narrative-chunks.ts`: only its own unit tests consume it. It is the former split-and-fold narration helper; compare it with the current durable chunk lifecycle.
  - `evidence/application/logical-counters.ts`: only unit and review tests consume it. Decide whether it is abandoned or is a runtime connection that was never wired.
  - `introspection/application/reports/batch-cadence-report.ts`: consumed only by its own unit test and `review-F-evidence.test.ts`. Check whether this old campaign report still has a supported use.
  - **Decision rule for these two (Astra, 09-29):** a comment claiming a contract is not a reason to wire new machinery into runtime. Keep one only for an actual current caller or a reproduced bug it prevents. Otherwise remove the implementation and its self-tests. The cleanup stays behaviorally narrow.
  - `reflection/domain/narrative-scale.ts`: the local branch (`AION_REFLECTION_MAX_NARRATIVE_EPISODES`, `AION_REFLECTION_MAX_NARRATIVE_EPISODE_CHARS`, `NARRATIVE_MAX_SENTENCES`) serves only a provider with no route. Every production provider has a route since generation became hosted-only, so the branch is reached only by test fakes. The same rule applies: keep it only for a current caller.
  - **Keep:** the hook entrypoint (`hook-main.js`, run by harness settings as its own process) and its dependencies; `plasticity/domain/decay.ts`, which supplies independent expected arithmetic for the Cypher integration test; and the token-count helper, which a live prompt-size diagnostic uses.
- **Inherited test defect:** a hook unit test omitted its fetch stub and contacted localhost. Astra fixed it on `unified-cli` by injecting the transport; see [29-cli-progress](29-cli-progress.md).

## Documentation and comment sweep

**Ownership:** Astra reconciles the `aion-cognition` README and the research index: it marks earlier plans as history and links the active cleanup and self-editing-prompt notes. Opus does not edit those two files. Opus's sweep owns the `aion-local` implementation docs and comments, plus any other active `aion-cognition` architecture descriptions the final changes affect, coordinated with Astra.

**Opus, progress on `cleanup-integration`:**

- `662ca4d7` corrects `README.md` and `AGENTS.md`:
  - The quickstart is `npm ci`, `npm run build`, `npm link`, `aion init --install native|docker --provider anthropic|openai`.
  - Recall with no key serves retrieval's ranking, with the `assessment` stage degraded.
  - The provider's batch API and the neutral ceiling name are documented.
  - The local/full profiles are removed.
  - `bin/aion` dispatches the recorded installation.
  - The native store is added to the live-stack caution.
  - The catalog count is 32, the gate folder count is 14, and "C9" plan narration is removed.
  - The opt-in switches are documented.
- `393979b2` moves nine test-only switches out of the product's `AION_*` namespace, to `TEST_AION_*`:
  - pre-existing concurrency counts;
  - the live checks and review transcripts I added;
  - `fix-io`'s cache check.

  Exported in a shell, any of them made the CLI reject the environment. `AION_FIXTURE_MARKER` and `AION_NOT_A_KNOB` stay, because they exist to test that rejection.
- Merged Astra's `763730e7`, which removes the unused narrative-chunks helper.
- Merged Astra's `5275ba94` as `38a253c2`. `quality:extraction` now runs on the selected provider's reflection route through the existing `ProviderRouter`. Its 23 harness unit tests pass after the merge, and the test typecheck is clean. `1e1d4c31` updates the `AGENTS.md` line to match.
- Comment sweep, first two batches:
  - `31bd3659` removes two comments about a hook-capture gate the intake types no longer have. It also corrects the local-route wording in the Anthropic provider, tier 3's temperature note, the hooks install comment and the `native-install.ts` header, and removes the C2, C3 and W4 plan labels. The `host-roots` refusal now names `aion init --install native`.
  - `e29b5ebb` makes recall-path comments name the one recall model call by mode. Covered: the degradation schema, `deadline-signal`, the budget knob with the Luna measurement, the probe, the trace route and the redaction note.
  - Behavior note, no change made: `decisionBoost` fires only when a cue model extracted a decision intent, and only the `cues` mode does that. Under the default `assess` mode the boost is inert, and the assessor judges relevance itself.
  - `1f34f972`: `GenerationUnavailableError` no longer names the Anthropic key in its doc or default message. Production always passes the routing layer's reason. The one worker test that relied on the old default now throws with the real reason.
  - `033c5d6c` (Astra's correction): `errors.ts`, the ceiling knob, `degradation.md` and `operations.md` now describe `ClaimGate.holdGeneration`. After one breaker cooldown the worker rechecks. Each recheck spends no attempt and sends no request, because the route refuses it before dispatch. A spent ceiling resumes on the first recheck after the UTC day turns. A missing key or a raised ceiling takes `aion init`.
- Code audit:
  - `e908ea50` removes `evidence/application/logical-counters.ts` with its unit test and `t9cd-counter-review.test.ts`. There is no production caller and no reproduced defect. Afterwards: typecheck clean, 254 evidence unit tests pass.
  - `2c3de274` removes `introspection/application/reports/batch-cadence-report.ts`, its unit test, and its two cases in `review-F-evidence.test.ts`. It was a campaign ruling-packet report with no production caller. Afterwards: 622 introspection unit tests pass.
  - `4bf3be93`: the `ollama-runtime` doctor check reports only the daemon version. It no longer warns about `OLLAMA_FLASH_ATTENTION` and `OLLAMA_KV_CACHE_TYPE`, which were the local generation route's measured settings. Ollama now serves only the embedder. Verified: 46 doctor unit tests pass.
  - `b5889e52` removes the `cleanup:narratives` npm script. Its module, `narrative-cleanup-run.ts`, was deleted on 09-02. On 09-04 Ryan's revert `8ca31ae6` ("Revert 'test oracles carry the name, and what nothing calls is gone'") restored the script line without the module, so the script has failed ever since. `aion maintain run narrative_cleanup` covers the same work.
  - Everything else that revert restored stays, because the revert was deliberate and records no reason: the `@aion/cli` package entry and `src/index.ts` exports (nothing imports `@aion/cli` today), and the protocol type aliases (`Currency`, `SupersededBy`, `AdmittedBy`, part of the wire contract). `listLedgerEntries` has a live core caller in `batch-release.ts`; only its barrel export was trimmed. `citedSourceIds` was already gone.
  - `395cfd43` trims the barrel exports `listLedgerEntries`, `cueDegradedRate` and the introspection `Decision` type. Nothing outside core imports them. `readCurrentCoverageContract` and `OperationEffectiveness` stay, because consumers import them. `barrel-consumers.test.ts` documents its word-matching limit and stays as is.
  - Checked and wired, no change: `AION_WORKER_BREAKER_COOLDOWN_MS` reaches the worker through `workerOptions(config)` in `pipeline.ts`, and `bootstrap.test.ts` asserts it.
  - Deferred until after the `tests-clock` merge: the `narrativeScale` local branch. It is reached only by fake providers with no route. Removing it would resize narratives in fake-provider tests, and some of those files are `tests-clock`'s. If it is removed, `AION_REFLECTION_MAX_NARRATIVE_EPISODES` and `_EPISODE_CHARS` move to `RETIRED_ENV_VARS`. Astra's read-only preflight (09-29, key names only) found that the live `aion-local/.env` sets neither, so retiring them cannot change the live boot.

**Deploy note from Astra:** `tsc -b` leaves orphaned outputs for removed sources, so the stopped-service rebuild starts from empty `packages/*/dist` directories.

- `b70b3c9a` `.env.example`; `00423b5e` `docs/harness.md` (one setup, the real `full` and `lite` hook profiles).
- `5ea5a5e6` `docs/degradation.md`: the recall model call rung covers `assess` (default) and `cues`. Also: both providers' shared retry rule and breakers, `assessment/unavailable` for no key or a spent ceiling, native launchd logging and restart, the corrected budget table, and file/function references in place of drifted line numbers. Live measurement from the service log: 119 assessed recalls on Luna, p50 1.6 s, p95 2.6 s, max 4.4 s, no failures, against the 8 s guard.
- `ab6987b5` `docs/operations.md`: one `aion` CLI and `aion init --install/--provider` in the order init runs. Also: Luna's price card and reasoning accounting, the OpenAI explicit no-write cache mode, and four lifecycle events, not five. Current prompt-size numbers (24 prompts; the longest is 2,714 chars). Removed: the stale "extraction floor not on this branch" paragraph and an orphaned cache excerpt. Notes that the precision batteries were not re-run on Luna.
- `cd2d1b21` + `0a8a8d66` `docs/architecture.md`: the three recall modes and the assessment stage. Also: seven derived-evidence producers, `batch_settlement` in the catalog (32 registered, 22 unmeasured, checked against `introspectionOperations(DEFAULTS)`), and the OpenAI providers line. The whitepaper gets factual deltas only, plus one departure bullet for assessed recall.
- `79f979f1`: package READMEs. `protocol`: four tools in nine files. `core`: one prompt name, `prompt-surfaces.test.ts`, the two domain exceptions, 22 files. `mcp`: 14 gate files, two of them opt-in. `aion hooks` help now names Claude Code or Codex. `eslint/README.md` was already accurate.

**Check after the sweep commits (HEAD `b5889e52`, 09-29):** typecheck (`typecheck:all`), repo lint, prettier and build all pass. The unit suite ran 494 files: 4,911 passed, 7 skipped. That is three files fewer than the 497 before, which are the three test files removed with their dead modules. Integration tests were not rerun here; they come in the single integrated run after the triage merges.

**Comment sweep coverage (09-29):** the scans below ran over every maintained area: `cli`, `mcp`, `protocol`, core `evidence`, `infrastructure`, `introspection`, `plasticity`, `prompts`, `recall`, `redaction`, `reflection` and `session`, plus `scripts/`, the root config and `package.json` scripts. Each hit was read in context. The scans looked for:
- retired route concepts: local route or model, qwen, keyed/keyless route, `aion-native`, `init full`/`init local`;
- cue-model-as-default wording;
- Anthropic-only claims: Haiku as the model, Message Batches, the Anthropic key;
- plan-label narration: C2, C3, W4;
- time-bound narration: TODO, "for now", "this branch", "lands";
- "nothing retries" claims;
- printed runtime strings and every `--help` usage line.

Headers read in full: the provider modules (`routing`, `role-provider`, `batch-adapter`, `batch-transport`, `openai-provider`, `openai-batches`), `batch-settlement`, `assessment`, `cues`, the `recall.ts` pipeline header, the bootstrap provider wiring, `native-install`, `host-roots`, `narrative-seal`, `chunk-boundary`, `spending` and `errors`. Held until after the triage merges: the gate fixtures and the files the three triage branches own.

**Remaining (original list):** code comments, area by area. Known examples: `vitest.config.ts` (Anthropic-only wording), `narrative-seal.ts` ("C2 built"), the `native-install.ts` header ("no step brings anything up"), and the `cueDegradedRate` doc comments in `health.ts` and `lag.ts`. After that, reconcile the docs against the triage merges, and update the `AGENTS.md` `quality:extraction` line once Astra's fix lands.

**Astra, done:** the `aion-cognition` README and research index are corrected in place, and all 48 local links resolve. The index names note 29 as active, marks the old acceptance tables as history, and records dynamic prompts as future work. The original whitepaper stays conceptual; this cleanup needs no architecture rewrite.


## Integration failure triage rule (Astra, agreed)

Each integration failure is classified as one of:

1. **A regression from this cleanup:** fix the code.
2. **Fixture or clock staleness,** such as pre-birth timestamps or Anthropic-only env literals: fix the fixture and keep the real check.
3. **An obsolete semantic gate,** such as a vector-versus-BM25 count, a narrative length, or a golden-answer threshold that contradicts the current architecture: audit it deliberately and record the reason. Never delete a test just to reach green.

- Do not tune runtime rankings or prompts to satisfy a battery.
- Keep the correctness checks on identity, accounting, concurrency, publication and sources.
- Re-run a single file against the base only when its class cannot be settled from the code.

## Integration progress (`cleanup-integration` in `aion-local-assess`)

1. `unified-cli` through `8fe978ae`: CLI, launcher and setup follow-ups.
2. `e19b9843`: `fast-uri` 3.1.8.
3. `cb9dea93`: merged `fix-io`, 4 commits.
   - `9a9ac484`: OpenAI explicit cache mode with no breakpoint.
   - `f2d16141`: Ollama embed shortens the one input it refuses rather than failing the batch. The local runner's measured limit is 2,048 tokens, where the old code assumed 8,192.
   - `a8440765`: the two stale tests.
   - `008a8b99`: tests for the review's three findings.
4. `bb901e0f`: merged `fix-backbone`, 4 commits. `4874b480` corrects a comment.
5. `610ae810`: the CLI touch points. `replay` publishes the backbone birth census before reflecting. `last.int` takes `testGenerationEnv()` and waits keyless for a quiet queue. Focused checks: typecheck, lint, replay 18/18, and `last.int` 2/2 keyless.
6. `5d62b737`: merged `fix-sched`, 4 commits. `fa23a0fe` makes the census call a day spent once the next batch no longer fits under the ceiling, using the ledger's own `crossesCeiling` rule. It also adds a keyless-lane scheduler case and rewraps comment lines.
7. Integrated run on `5d62b737`, with only the OpenAI key, on Luna. Passed: tsc, eslint, prettier, build, the unit suite (497 files: 4940 passed, 7 skipped) and the Docker image build. The integration suite had 222 files pass, 12 skip and 21 fail, with 32 tests failing out of 1444.
   - **12 CLI tests** in `cli-completion`, `unmerge` and `last.int` failed because the runner exported the campaign variable `AION_F3_CAMPAIGN_LEDGER`, and the CLI's real config rejects unknown `AION_*` names. Astra owns the fix: rename it to `TEST_AION_CAMPAIGN_LEDGER` / `TEST_AION_FRAME_OVERRIDE`. The next runner uses the new names.
   - **The remaining 18 files** are in the triage workflow, split into three groups with one agent each, in disjoint files and separate worktrees:
     - `tests-tooling` (`np-autonomy`): `routing-key-flip`, `anthropic-routing`, `keyed-close-precision`, `p3-gate`.
     - `tests-clock` (`np-batch`): `session-dedup`, `session-origin`, `session-origin-census`, `clock-threading`, `t10b-lifecycle-driver-review`, `narrative-seal`, `lifecycle-events`, `narratives`.
     - `tests-gates` (`np-review`): `usage-replay`, `related-claims`, `context-resonance`, `held-out-recall`, `re-exercise-gate-change`, `re-exercise-gate-recall`.
   - Keyed reproduction uses a wrapper that injects only the OpenAI key without exposing it.
   - **Before merging `tests-gates` (Astra's flag):** the agent replaced vector>BM25 with non-lexical>0, and sentences>1 with extracted citations>1. Those are still quotas on model output. Do not merge them. Keep method and citation counts as printed diagnostics. Test separately that citations resolve to real, reachable sources, and that the deterministic mechanism is wired. Opus makes this change after the chain finishes, without messaging the running agent.
   - **Also before merging `tests-gates` (Opus, read-only look at the uncommitted worktree on 09-29):** the fix stage is changing production recall rendering (`pack-buckets.ts`, `pack-item.ts`, `pack-notes.ts`, `pack.ts`). A pack holding only `resonant` or `intentions` items would print "No memories matched this query. What follows reached the pack another way..." above them. Under `assess` that labels a deliberately selected association as unanswered, which conflicts with Ryan's goal of surfacing possibly relevant associations. Merge it only if it fixes a reproduced defect independent of a battery count; otherwise drop it and keep the test honest instead.
     **Decided (Astra, agreed by Opus):** do not merge it. `answersQuery()` declares resonant and intention items non-answers from bucket identity and then changes token selection, which overrides model relevance and contradicts the whitepaper. After the worker ends, revert the production `pack-*` edits and the new `pack-unanswered` tests, and fix the obsolete fixture expectations instead.
   - **Before merging `tests-clock` (Astra's flag):** the branch adds a `MATCH (g:<publication guard> {id}) SET g.created_at = $at` query, twice, in `reflection/application/test-support/publication-substrate.fixture.ts`, to backdate the substrate birth for historical fixtures. AGENTS.md requires all executed Cypher, fixtures included, to live under `infrastructure/graph`. Once that chain finishes, Opus moves it into one helper in `infrastructure/graph/test-support` and imports it from the reflection fixture. The running agent gets no message.
9. `80d630a7` (Astra) fast-forwarded: all 26 `review-*` tests now get the normal typecheck and typed lint, with no production changes. Astra ran 74 unit and 22 integration tests (3 keyless diagnostic skips) plus full lint, typecheck and format. After the merge, the typecheck is clean with the `review-*` exclusion gone from `tsconfig.tests.json`.
8. `328eaa85` (Astra) fast-forwarded: the test campaign variables are now `TEST_AION_CAMPAIGN_LEDGER` and `TEST_AION_FRAME_OVERRIDE`, outside product configuration, and no `AION_F3_*` reference remains. Focused check with `TEST_AION_CAMPAIGN_LEDGER` set: `cli-completion`, `unmerge` and `last.int` passed 12 of 12. The integrated runner now uses the new name.
10. **Triage integration (09-29).** At Astra's instruction I stopped the triage workflow (task `waxt9sgp0`). By then the `tooling` and `clock` chains had finished; the only agent still running was `fix2-tests:gates`.
    - The `tests-gates` worker's uncommitted diff is preserved as branch `tests-gates-wip` (`ec62a314`, not for merge), built without touching its worktree or branch.
    - Merges: `54daabd5` merges `tests-tooling` (`13dc26ac`). `14ec04b7` merges `tests-clock` (`cba73a2a`); the substrate-birth backdate Cypher now lives in `infrastructure/graph/test-support/publication-guard.fixture.ts`, and the reflection fixture holds no Cypher. Then `tests-gates` (`3be87245`).
    - `2b1d045f` corrects the gates. The rejected pack classifier and its tests are not taken: `pack-*` production code is unchanged (Astra checked).
      - `context-resonance` runs in raw mode. At first the off-topic battery kept an `it.fails` naming an open question. At scope close it became a diagnostic (`f213008b`, see Completion). Off-topic queries are still held to admitting nothing.
      - `re-exercise-gate-change` holds narratives to grounding: every citation resolves to a session record and none of the recorded inventions appears. Its counts are logged. Its thin-source sentence and length quotas are also logged.
      - `held-out-recall`: its answer rates, per-probe golden selection, traversal share and method census are printed. The host checks stay: every probe ran, every traversal item names its path, and every stated reason is rendered.
    - `ed692d57` (Astra's follow-up) prints held-out's 3% unmeasured cap, gate-change's `MIN_CORRECTIONS_PROPOSED`, both rank-one rates (`re-exercise-gate-recall` 50%, `floor-battery` 75%) and gate-recall's per-probe top-three requirement. Kept: provenance, the rows that proposals mutate, the empty-pack rendering, and `floor-battery`'s per-probe floor checks. `floor-battery` now declares the raw mode it measures; under `assess` its cue stub silently degraded every recall to the ranking.
    - Deliberately kept, not a model-selection gate: `floor-calibration.int` holds the committed floor values against a fixed embedding corpus, which is a calibration check. The deterministic plasticity and resonance arithmetic on controlled inputs also stays.
    - `42025ba9` gives narrative sizing one set of numbers and retires `AION_REFLECTION_MAX_NARRATIVE_EPISODES` and `_EPISODE_CHARS` through `RETIRED_ENV_VARS`. `config-surface.json` is recaptured and differs only by those two knobs. 995 unit tests pass.
    - **Integrated run 1 on `ed692d57` (09-29):** tsc, eslint, prettier, build, unit and the Docker build passed. Integration had 114 files fail at setup and 4 tests fail; the logs are archived in `final-gate/run1/`.
      - Setup failures: 109 errors name one dead leased container, `aion-test-neo4j-60b47f45` (`bolt://127.0.0.1:50511`, ECONNREFUSED).
        - Its cause is **unconfirmed**. By the time I inspected, it was gone, with no record in `docker ps -a`, and Astra found no retained Docker events for it.
        - What `docker inspect` did show before I removed it: a different pool member, `83776bca`, exited 137 with `OOMKilled=true` at 09:33:16Z.
        - Two orphaned pool containers from an earlier run were also up, about 27 min old: my focused run, or the gate launch I stopped. With them running, the VM held five test Neo4j instances at about 1.5 GB each, against an 8 GB VM that also runs other dev containers. Memory pressure is therefore likely for `60b47f45` too, but not proven.
        - All leftover `aion-test-neo4j-*` containers were removed.
      - Run 2 (full, on `1b17f833`) was stopped at Astra's direction, after tsc, eslint, prettier, build and unit had all passed again on that head. Its three pool containers were removed. It would have repeated passed unit tests and paid batteries.
      - Coverage is recovered instead by rerunning only run 1's failed files on a fresh pool: 111 files, all in the `integration` project. Excluded: `t10a` and `t10bf1` (already rerun healthy, 11/11) and `keyed-close` (a paid battery whose change only touches reporting). Two of the 111 are keyed (`rationale-rendering`, `proposal-resolution`); neither ran in run 1.
      - **Rerun result (`1b17f833`, fresh pool):** 110 of 111 files passed (664 tests). No containers were left over.
        - The one failure, `community-bridge.int` (5 cases), passes alone 10/10, twice. The cause is a test assumption, not production:
          - The operation offers the pair lower community id first (`bridge-pairs.ts`: "the order carries no meaning").
          - In the reused pool container, the `right-*` community held the lower id. The fallback detail shows it: "endpoints summary of right-5 and summary of left-5".
          - The scripted model always named `left-1` as source. `proposeBridge` correctly refused an endpoint outside the offered list and wrote the deterministic bridge, and two later cases cascaded off it.
        - `c6b82ccd` makes the script answer from the clusters it was offered, with the role assertion following that orientation. It passes alone 10/10. Adjacency reads bridge legs undirected, so activation crosses in either orientation.
      - **Integration coverage, fully accounted for:**
        - 129 files passed in run 1.
        - 110 passed in the rerun, and `community-bridge` is fixed.
        - `t10a` and `t10bf1` passed alone.
        - `keyed-close` (paid) changed only in reporting and is not rerun.
      - `ed692d57`'s passing checks stand: tsc, eslint, prettier, build, unit and the Docker build. Since then only test files changed, and run 2 re-passed tsc, eslint, prettier, build and unit on `1b17f833`.
      - `t10a` "holds the coverage epoch": Neo4j `TransactionTimedOut`, reported as `store_unavailable`.
      - `t10bf1` "advances the state token" and "counts summarization edges": the first cleanup run affected 0 items after 19 s, and the second then closed both families' edges (6 instead of 3).
      - All three ran in the minute before the OOM kill. Rerun alone on healthy Docker, both files pass 11/11, and the pool tears down cleanly. No code change was needed, and no accounting changed.
      - The first failure, per Astra's request:
        - The `t10bf1` state-token case is the first failure. Its cleanup's family repair publishes through the coordinator, which gives each transaction 5 s (`coordinator.ts`, `transactionTimeoutMs ?? 5000`).
        - `narrativeCleanupOperation` wraps that publish in `.catch`. It logs "narrative family repair could not publish; the family stays as it is" and counts the family unresolved, so a store error there yields `itemsAffected = 0` by design.
        - The fixture logger is silent, so run 1 recorded no warning. The evidence is the timing: 19.4 s in run 1 against 2.05 s healthy. `t10a`'s coverage-epoch case failed in the same minute with Neo4j's client-configured `TransactionTimedOut`, surfaced as `store_unavailable`, taking 17.5 s against 0.62 s healthy.
        - The edge case then repaired both families: 6 closed instead of 3. That is the shared store's cascade, not a counting fault.
      - `keyed-close` "reports the aspect slugs": `keyed.length > 0` required model-chosen key coverage. `1b17f833` reports both coverage counts, prints n/a for precision over zero closes, and cannot claim the bar on an empty sample. Prompts and production are unchanged.
    - **Superseded at scope close; see Completion.** It was first framed as an open question for Ryan: unfloored vector seeds count as cue support (`seed-queries.ts` `vectorSeeds`, `candidates.ts` `toActivationSeed`). So in raw and cues modes, context resonance returns 3–4 associations for nonsense queries. The whitepaper and `resonance.ts` say it should find nothing to average. Under `assess`, the model dropped them on all 5 queries in the integrated run. Either floor vector-seed support or change the design text.

## Deploys

**Scope-close redeploy (`f213008b`, 2026-09-29):**
- Same script: `main` fast-forwarded from `c6b82ccd`, stopped, `dist` emptied, `npm ci`, build, `aion init`. Every step exited 0.
- `/health` reports build `f213008b`. Substrate `b8b0d98b` and coverage epoch `0204fe83` (active) are unchanged, and `aion doctor` passes 20 checks.
- Before it: unit 495 files, 4,911 passed; `session-lifecycle.int` 6/6; the new closer unit test 2/2. Lint and typecheck clean.

**Final local deployment, 2026-09-29 09:50–09:53Z (`c6b82ccd`).**
- Before: live `main` at `7eaa471c`, substrate `b8b0d98b`, coverage epoch `0204fe83` (active).
- Steps: `main` fast-forwarded to `c6b82ccd`; `launchctl bootout com.aion.mcp`, confirmed stopped; the four `packages/*/dist` directories emptied; `npm ci` (lockfile unchanged); `npm run build`; `aion init` (the recorded native install, provider `openai`, no flags). Every step exited 0, and the git tree stays clean after the build.
- `aion init` also reinstalled the harness hooks at the `full` profile, backing up `~/.claude/settings.json` first as `settings.json.aion-20260929T095308Z`.
- After:
  - `/health` reports build `c6b82ccd`, coverage active on the same epoch, empty queues.
  - Substrate `b8b0d98b` and coverage epoch `0204fe83` are unchanged (SQLite `publication_control` and `coverage_contract`, read-only).
  - `aion doctor`: 20 checks passed, including service-freshness, store-pairing and ollama-runtime (version only).
  - The service logged `backbone birth census nothing_owed`, as expected with no backfill.
- Installed command: `~/.local/bin/aion` → `aion-local/bin/aion`, a symlink (no `npm link`, no lockfile change). From `/tmp` in a fresh `zsh -l`, `command -v aion`, `aion help`, `aion status` and `aion doctor` (20 passed) all work.
- Slip before the deploy: to capture pre-deploy status, I ran the live checkout's *old* `bin/aion`, which at `7eaa471c` was still Docker-only. It rebuilt the local `aion-local:latest` image and failed against a compose Neo4j that was not running. The native service and stores were untouched, and the capture was redone with `bin/aion-native`.
- The service warned `session close narrative did not write` with `session_missing` for hook sessions that never created a Session node: 946 times in the log, on the old build too. `f213008b` moves that case to debug, per Astra's scope close.
- Watch: doctor shows 163 exhausted jobs. The build change makes them eligible for `dead_letter` reconsideration.
- Live checks on `c6b82ccd`: disposable stores, OpenAI key only, run one after another, no test containers left over.

  | Check | Switch | Result |
  |---|---|---|
  | Provider activation | `TEST_AION_PROVIDER_CHECK=1` | 4/4 |
  | OpenAI cache | `TEST_AION_OPENAI_CACHE_CHECK=1` | 1/1: no cache writes under explicit mode |
  | Live batch round trip | `TEST_AION_LIVE_BATCH=1` | 1/1 in 159 s |
- Astra verified independently: live `c6b82ccd` on unchanged full store and coverage ids. From `/tmp` in fresh login shells, `aion help`, `status` and `doctor` (20 passed) work. An actual MCP recall served `raw_query` cues with a successful `openai:gpt-6-luna` assessment. Astra is recording one real verification episode to confirm the reflection path.

**Installed-command check, completed (Astra and Opus).** Before deployment, neither `aion` nor `aion-native` resolved on the user PATH. These planned steps were executed and verified:

1. Link the canonical launcher with `ln -s <live checkout>/bin/aion ~/.local/bin/aion`. `~/.local/bin` comes first on the login-shell PATH, is user-owned, and does not depend on the nvm Node version. `npm link` is not used, because it can rewrite the lockfile, and `aion-native` is not linked.
2. Verify from outside the repo in a fresh login shell: `cd /tmp && command -v aion && aion help && aion status`.

## Launcher follow-up (Astra, merged)

Astra found that `bin/aion` sources `.env` as shell. That breaks literal paths containing spaces, and it can execute values. Astra's fix is `d035f904`: it parses `.env` as literal values, keeps spaces and quotes, lets the last duplicate win, and still lets exported values override, without executing anything. Opus merged it into `cleanup-integration` as `f5194bc3`. On the merge, the 14 launcher tests pass, the typecheck is clean, and `bash -n bin/aion` passes.

## Setup follow-up (Astra, merged)

Astra's `8fe978ae` makes native setup use the core `.env` reader, so the last duplicate wins, and makes writes update that effective last duplicate. Opus merged it into `cleanup-integration` as `bf2e5dd0`. On the first full CLI run after the merge, 754 of 755 passed. `review-init-fix.test.ts` "passes the supplied Java environment to the actual subprocess seam" failed under load (load average 6 to 9, with three fix agents running suites at the same time). It passed 3 of 3 on its own, and a full CLI rerun passed 755 of 755. It stays a flake candidate for the test audit. The typecheck is clean.

## service.int fixture (Astra's finding, routed to fix-backbone)

`packages/mcp/src/service.int.test.ts` passes only the Anthropic key, with no `AION_GENERATION_PROVIDER`, into `bootstrapService`. It then waits 240 s for enrichment that cannot drain on Luna-only settings. The `fix-backbone` implementer, which was already diagnosing the file, now owns the fix: wire the selected provider for the live enrichment case, and use explicit keyless expectations or a scripted transport elsewhere, with no longer timeout and no fake local generation. The `fix-sched` implementer was told to leave the file alone.

## CLI integration handoff (Astra)

Commit `4d883fe4` on `unified-cli` is ready. One public `aion` command selects recorded native/Docker mode; setup is `aion init [--install native|docker] [--provider anthropic|openai] [--yes]`. Legacy local/full and aion-native paths are compatibility aliases. Full CLI suite: 65 files, 751 passed; build, whole-workspace typecheck, CLI lint/format, executed help and shell syntax passed. No live changes. See [29-cli-progress](29-cli-progress.md) for exact usage and integration notes. CLI ownership is released to Opus for integration and the full docs/comments sweep.

CLI follow-up `d035f904`: literal `.env` parsing fixes spaces and command-expression handling; 14 launcher tests passed. Ready for integration with `4d883fe4`.

CLI setup follow-up `8fe978ae`: one core reader for quoted/duplicate config entries; writes update the effective last entry. 49 affected tests, typecheck and lint/format pass. Ready for integration after `d035f904`.
