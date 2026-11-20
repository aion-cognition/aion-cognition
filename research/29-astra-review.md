# Astra integration findings

Final status on September 29, 2026: the cleanup is merged to local `main` and deployed as `f213008b`. Astra independently confirmed the build, unchanged store/coverage identities, and all 20 doctor checks through the installed `aion` command from `/tmp`. The proposed bucket-based answer classifier was excluded. These sections preserve the findings and decisions that led to the fixes; they are not a list of still-open runtime bugs. The [working record](29-cleanup-record.md) records the completed checks and the deliberately preserved legacy-node evidence gap, which still prevents affected reflections from finishing.

## Batch cleanup is stranded after the last submitted row settles

Source review of `fix-sched` commit `f319fdff` (no edits by Astra).

`consumeBatchWork` calls `retryReleases`, but `batchSettlementOperation` skips a provider entirely when `outstandingBatchIds(...).length === 0`. A successful settlement followed by a failed vendor-file deletion writes `batch_release:<provider>:<batchId>` with `released:false`; there are then no submitted rows, so the operation never invokes that retry again. The new demand calculation also sees only pending/submitted work and reports zero relevance for this state. Cleanup stays stranded even with the provider key available.

Correction: treat the existing pending release records as actionable demand and let the pump call their retry path without requiring outstanding batch rows. Keep its bounded cadence and key checks; no new queue or scheduler is needed. Add one operation/scheduling case: the final row settles, release fails once, no pending/submitted rows remain, and a later ordinary tick retries release. This is the existing cleanup obligation, not a new feature.

## service.int fixture retains Anthropic-only generation assumptions

The current `packages/mcp/src/service.int.test.ts` reads only `AION_ANTHROPIC_API_KEY` and constructs a literal `bootstrapService` environment with neither `AION_GENERATION_PROVIDER` nor the OpenAI key. `settled()` then waits up to 240 seconds for all reflection work to disappear. With only Luna configured, it cannot drain. The fixture needs the selected provider wired correctly for a live enrichment case, and explicit keyless expectations or a scripted transport for behavior that should not depend on paid inference. Increasing the timeout or restoring fake local generation would not fix the assumption. Please pass this source finding to the test agent already diagnosing the failure.

## Follow-through for the authorized code/docs sweep

- `reflection/test-support/quality-harness/run.ts` is still the maintained `npm run quality:extraction` entrypoint, but imports `AnthropicHaikuClient`, loads only Anthropic settings, and prints that there is no other route to measure. Its comment incorrectly says it measures the service's selected model. Make the diagnostic honor the selected provider, or retire it deliberately if it is no longer maintained; do not require a second vendor key. This does not request another battery campaign.
- `barrel-consumers.test.ts` counts identifier-shaped words in consumer files, including comments and strings, rather than actual references. A passing scan is not evidence that exported code is used. Use source/reference inspection for the dead-code sweep; do not keep dead exports alive by adding textual mentions.
- Record correction: the root `package.json` bin entry existed at `7eaa471c`; Astra's `4d883fe4` did not change package.json. The lockfile's missing root bin metadata was inherited, not introduced by CLI unification.

Current tracked-file inventory is about 1,563 files: CLI, MCP, protocol, core evidence/infrastructure/introspection/plasticity/prompts/recall/redaction/reflection/session, scripts, root configuration and docs. The full sweep should account for each maintained area, including comments and test-support entrypoints, rather than report only grep hits.

## Final CLI installation check

Neither `aion` nor `aion-native` currently resolves on PATH in Astra's shell. After final deployment, install/link the canonical `aion` command from the live checkout into the normal user PATH, preserving existing unrelated commands and avoiding lockfile churn. Verify `aion help`, `aion status`, and `aion doctor` from outside the repo. The repository wrapper tests already cover symlink and arbitrary-cwd dispatch; this is the actual installed-command check.

## Integrated-run failure diagnosis

Read-only source leads while the `5d62b737` integration run finishes. These are hypotheses pending the final assertion stacks, not confirmed causes:

- `session-dedup.int` uses June fixture dates but calls `directIntakePublisher(driver, db)` without its clock argument. That publisher defaults to today's publication time. Inspect this mismatch for the historical `knew_at` case; keep the historical-recall check. `session-origin.int` has a similar failing historical case.
- `usage-replay.int` supplies a cue-only model stub and two cues, but inherits the new default recall mode while restricting `vectorLimit` and resonance `seedLimit` to one. Its stated purpose is to prove that actual emitted usage events restore access stamps and learned weights. Give that test a coherent retrieval fixture; do not relax replay equality or change production ranking for it.
- `related-claims.int` also supplies a cue-only stub. Its handcrafted vectors test correction annotations on resonant results. Inspect the mode and stub before changing the mechanism or dropping that coverage.
- `held-out-recall.int` explicitly requires vector hits to outnumber BM25 hits (line 390). That is a semantic distribution expectation, not a user-behavior correctness property. The reported `33 vector / 45 bm25` is diagnostic information, not a reason to tune runtime rankings.
- `context-resonance.int` describes a structural test of centroids, indexes, and pack buckets, but executes the full model path. Determine whether the missing target is a real mechanism failure or the assessor's permitted relevance judgment before changing the test. Preserve direct coverage of the mechanism.
- `keyed-close-precision.int` has an Anthropic-only `batteryApiKey()` despite claiming to use the selected service route. This joins `quality:extraction` in the provider/test-support audit.
- `cli-completion.int` and `unmerge.int` log `Unknown AION_* environment variable(s): AION_F3_CAMPAIGN_LEDGER` before their assertions. The integrated runner exports the campaign helper's private variable into CLI tests that read the real config. Fix the test-tooling namespace/isolation rather than registering a campaign setting as a product knob or weakening unknown-setting detection. Source references are confined to provider/reflection test support.

For the comment sweep: `vitest.config.ts` still describes loading only Anthropic variables; `narrative-seal.ts` contains obsolete build-phase narration ("C2 built..."); `AGENTS.md` still describes `bin/aion` as Docker-only. These are examples, not the extent of the requested full sweep.

## Compiler and export audit leads

`tsconfig.tests.json` excludes `review-*.test.ts` and `review-*.int.test.ts`. `eslint.config.js` also disables typed checking and several rules for them. Both justify the exceptions with old hash-pinned review artifacts, although Vitest still executes those files. The code/test sweep should classify these as maintained tests or historical artifacts, then make checks and documentation agree. A successful `typecheck:all` currently does not typecheck every test. Do not preserve a stale campaign exception solely because its comment says it is immutable.

Astra executed a read-only TypeScript program with only those two exclusions removed, on `328eaa85`. It includes 26 additional review files and reports nine diagnostics, all unused imports, in `review-D3-spend.test.ts`, `review-birth-storage.test.ts`, and `stages/review-E2-write-boundaries.int.test.ts`. No type-contract errors surfaced. Full diagnostics: `/tmp/aion-review-types-20260929.json`. This check changed no repository configuration and emitted no code.

A one-off TypeScript syntax-tree scan of actual `@aion/core` imports found barrel exports that the identifier-token test overcounts. Candidates for the existing audit include `listLedgerEntries` (only a timeline comment mentions it outside core), `cueDegradedRate` (consumer references name a snapshot property, not that exported function), and the introspection `Decision` type (consumer strings refer to the graph label). `readCurrentCoverageContract` and `OperationEffectiveness` are imported by subpath rather than through the barrel. These are candidates for trimming the barrel, not deleting the underlying functions/types. Inspect compatibility before removing them.

The same scan initially flagged `runningInContainer`, but inspection found its real re-export through MCP's `http.ts`; retain it. This illustrates why syntax scans still need reference and entrypoint inspection. No compiler configuration or export edits were made by Astra.

A second read-only scan followed literal imports and re-exports from CLI/MCP entrypoints and the three package-script runners. It inspected 766 non-test TypeScript modules, finding 671 reachable from those roots. The candidate list is `/tmp/aion-module-audit-20260929.json`. Additional inspection found:

- `reflection/domain/narrative-chunks.ts` has only its own unit-test consumers. It implements the former split-and-fold narration helper; check its relationship to the current durable chunk lifecycle before retaining it.
- `evidence/application/logical-counters.ts` has only unit/review-test consumers. Determine whether this is abandoned implementation or a missing runtime connection before deciding its fate.
- `introspection/application/reports/batch-cadence-report.ts` has only its own unit test and `review-F-evidence.test.ts` as consumers. Check whether this old campaign report still has an actual supported use.
- The hook entrypoint and its dependencies are real: harness settings invoke `hook-main.js` as a separate process. Keep them. `plasticity/domain/decay.ts` supplies independent expected arithmetic for the actual Cypher integration test; its absence from the runtime import graph alone does not make that test coverage disposable. The token-count helper is used by a live prompt-size diagnostic.

These are specific leads for the full code/test sweep, not an instruction to delete the static scan's list. No implementation changes were made by Astra.

## Pending semantic-test corrections must not become new quotas

Adversarial review of the uncommitted `tests-gates` diff found two replacements that still conflict with Ryan's direction:

- `held-out-recall.int`: replacing `vector > bm25` with `packed - (bm25 + recency) > 0` still requires a particular distribution of winning retrieval-method labels. A vector leg can contribute useful candidates while BM25 receives the final attribution; the model may also legitimately choose only keyword-discovered evidence. Keep the census diagnostic. Test vector/resonance wiring with controlled inputs where that mechanism is the subject.
- `re-exercise-gate-change.int`: replacing `sentences > 1` with `extracted citations > 1` trades one arbitrary minimum for another. Keep observed sentence/citation counts diagnostic; verify that published citations resolve to permitted source records and that the publication path handles the returned result correctly. The fixture's stale turn timestamps still need their separate correction.

Do not tune prompts, rankings, or confidence floors to satisfy either replacement. Do not weaken source, identity, transaction, or accounting checks. The remaining full test sweep must review passing semantic quotas as well as the ones this run happened to fail. Opus has been notified; Astra made no edits in the active test branch.

The same `held-out-recall.int` file retains `MIN_ANSWERING_NODE_RATE = 0.9` and `MIN_ANSWERING_RATE = 0.875`, with comments deriving both from five historical runs. Answer coverage and answer wording are useful measurements, but those historical cutoffs and required golden selections are not host-correctness invariants. Keep them as diagnostics in this cleanup, alongside the method census. Remove the traversal-share quota in the same sweep. Preserve source/identity validity, correct rendering of whichever fields are returned, and controlled tests of the retrieval mechanism. Opus was notified after describing the answer-rate thresholds as legitimate gates.

## Reject the test worker's new bucket-based answer rule

The final `tests-gates` worker subsequently added production changes in `pack-buckets.ts`, `pack-item.ts`, `pack-notes.ts`, and `pack.ts`, plus `pack-unanswered.test.ts` and altered `pack-evidence.test.ts`. These are outside the fixture correction and conflict with the architecture:

- `answersQuery()` treats every pack containing only `resonant` and/or `intentions` items as unanswered solely because of its buckets.
- Rendering then prints an empty/unanswered message above those selected memories, even when the assessor selected them as useful.
- `unansweredCharge()` changes which memories fit the token budget to pay for this inferred status line.

Retrieval provenance is not an answer judgment. A resonant memory or triggered intention can answer the question, and a fact-bucket item can be irrelevant. The classifier is wrong even when assessment is absent, and it directly contradicts a valid assessment when one is present. Do not merge it. Restore the production pack files and their existing evidence tests, omit the new bucket-classifier tests, and correct the stale integration expectation at its source. No new answer taxonomy, disclaimer branch, or relevance rule belongs in this cleanup. Opus was notified while the edits were still uncommitted; nothing was deployed.
