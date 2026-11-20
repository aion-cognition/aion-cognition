# CLI unification handoff

Ready for integration: `4d883fe4` plus follow-up `d035f904` on branch `unified-cli`, worktree `aion-local-unified-cli`, based on `7eaa471c`. Working tree clean. Opus remains the live operator. Astra releases CLI ownership for integration and the final full documentation/comment sweep; coordinate any follow-up fixes before concurrent edits.

## Final public usage

```sh
npm ci
npm run build
npm link
aion init --install native --provider openai
# Alternatively: aion init --install docker --provider anthropic
aion status
aion doctor
aion init
```

Either provider is supported with either installation. Both flags are optional after their settings are recorded in `.env`. Ordinary commands use the saved installation. There is no separate local/full generation setup. The legacy words and `aion-native` name delegate for existing references; do not advertise them as alternative workflows.

Setup records an exported key if the selected provider has no saved key. A terminal offers an optional key prompt; an empty answer or unattended `--yes` keeps capture/local embeddings available and hosted generation explicitly queued. A recorded key wins over a transient exported key. A missing key is not a second generation mode.

`aion help` and command `--help` run the built host catalog without Docker or service startup. The wrapper resolves PATH symlinks and runs from its own clone, including from an unrelated working directory. CLI environment overrides reach both modes consistently; Docker retains its image-owned build stamp. Native stamps only a matching successful build and drops a stale inherited stamp. Docker source stamps now detect removals even when there is no newer remaining source file.

## Verification executed

- `npm run build`: passed.
- `npm run typecheck:all`: passed.
- `npx eslint packages/cli`: passed.
- `npx prettier --check packages/cli/src`: passed.
- Full CLI unit suite: **65 files, 751 tests passed**.
- Real `./bin/aion help` and `./bin/aion init --help`: correct shared catalog/setup usage.
- `git diff --check` and bash syntax: passed.
- Twelve subprocess launcher tests execute native and Docker dispatch through isolated fixtures, including invalid modes, help, argument boundaries, symlinks, source stamps and saved settings.

No live configuration, stores, process or Docker image changed in this checkout. Actual integrated Docker build and final native deployment remain Opus's responsibility.

## Other corrections and integration notes

- Fixed an inherited hook unit test that omitted its fetch stub and contacted localhost. The test now injects its transport instead of increasing its timeout.
- Replaced native-wrapper text-inspection tests with executed wrapper behavior checks.
- Unified service-refresh guidance and marked proposal commands as optional corrections to autonomous processing.
- Removed the generation-profile resolver and associated obsolete tests.
- CLI README is updated. Opus should sweep the remaining maintained docs/comments against this final usage.
- Core API changes from runtime fixes may require integrating CLI callers (for example, bootstrap evidence publication or a moved daily-ceiling field). Those edits are now released to Opus.
- Dependency finding already relayed: `fast-uri` 3.1.6 has a high-severity advisory; patch 3.1.7 is within the existing range. No lockfile change in this CLI commit.

## Literal configuration follow-up

`d035f904` removes shell sourcing from the shared launcher. It reads the same literal KEY=value shape as the core config reader, preserves spaces and matching quotes, keeps exported overrides and last-wins file duplicates, and ignores non-Aion transport-unrelated keys. Values containing command substitutions or variable references remain data. This fixes an inherited native-path issue and prevents introducing it into Docker dispatch. Fourteen executed launcher tests pass, including whitespace, duplicate entries and non-execution of shell expressions. Typecheck, targeted lint/format and help smoke passed. Both CLI commits are ready; ownership released again.

## Setup configuration consistency

`8fe978ae` follows `d035f904`. Native setup now uses core `envFileValue` instead of its duplicate first-entry/raw-quote reader. The shared writer updates the last effective setting, so a later duplicate cannot silently undo a provider change. Added quoted-template and duplicate-setting cases. The 49 affected tests, workspace typecheck, targeted lint/format and diff checks pass. CLI ownership is released to Opus again. One remaining documentation sweep example: native-install.ts's old header says no step brings services up, but the module starts managed services; correct this along with the full comment sweep.
# Astra cleanup contributions

All commits listed here are integrated into local `main`, deployed as `f213008b`. The entries below preserve the implementation handoffs and their focused checks.

## Final independent verification

Astra checked the running service and clean main checkout at `f213008b`. Store `b8b0d98b-de6c-46fd-acb3-cb4c52154967` and coverage epoch `0204fe83-e891-497d-9e51-aeac9f71a887` are unchanged. `aion` resolves to `~/.local/bin/aion`; `help`, `status`, and all 20 `doctor` checks work from `/tmp` in fresh login shells. Actual MCP recall used `raw_query` and a successful OpenAI/GPT-6 Luna assessment.

The new verification episode `6b81ec8e-9a2b-4a27-ab04-3f5c3aa27291` was stored and applied ten reflection stages. Entity deduplication remained withheld only on the known legacy Aion node `1d783b1e-2e38-485c-aeeb-ddb0a11adf89`; the service log names that node in every missing-scope address for the episode's first pass. Do not describe this as complete reflection on the old store. The creation fix is verified on fresh stores; no historical backfill or reset was performed.

The working record contains the full test evidence, including recovery of integration coverage after test-database failures and successful live provider, cache, and batch checks. No remote push occurred.

## Selected-provider extraction diagnostic

`5275ba94` on `unified-cli`, based on `763730e7`, makes `npm run quality:extraction` use the existing `ProviderRouter` reflection route. It loads saved product configuration through the shared environment reader, honors exported overrides, reports Anthropic or OpenAI accurately, and skips when the selected provider has no key. It never borrows the other provider's key. Existing extraction prompts, outcome handling, and advisory reporting remain. Corrected nearby stale comments about local generation.

Validation: 23 quality-harness unit tests passed, including injected responses for both provider routes and missing-selected-key cases. Build, expanded typecheck, changed-file lint/format, and diff checks pass. Executed the compiled command twice against temporary keyless configuration: saved OpenAI selection, then an exported Anthropic override. Both reports named the right skipped route; no paid calls or live-store access. Removed only those two smoke runs' generated report files. Ownership released to Opus.

## Unused legacy narration helper

`763730e7` on `unified-cli`, based on `80d630a7`, removes `reflection/domain/narrative-chunks.ts` and its own test file (264 lines). A tracked-source search found no other references to the file or its four exported names, including scripts, barrels, and docs. The current durable chunk lifecycle uses different modules. Build, expanded typecheck, diff check, and the remaining narrative/chunk-boundary unit tests pass (49 tests).

Deployment follow-through: `npm run clean` (`tsc -b --clean`) left the deleted module's four generated `.js`, `.js.map`, `.d.ts`, and `.d.ts.map` files in an existing `dist`. Astra removed those outputs only in the isolated checkout. Final deployment should rebuild from empty generated `packages/{protocol,core,mcp,cli}/dist` directories after stopping the native service, so any modules removed by the full sweep do not survive as stale build output. Do not clear data directories. No new build tooling was added.

## Maintained review tests

`80d630a7` on `unified-cli`, based on `328eaa85`, removes the obsolete compiler and lint exemptions for 26 `review-*` test files. Those files now use the normal TypeScript and typed ESLint checks. Corrections remove unused imports, order imports, narrow fetch inputs, use silent typed Pino loggers instead of cast-based partial logger objects, and fix callback syntax. Assertions remain; production code is unchanged.

Executed: expanded `typecheck:all`, repository-wide ESLint, changed-file Prettier, and diff checks pass. Review unit tests: 19 files, 74 passed. Review integration tests, keyless and using one disposable Neo4j container: 6 files, 22 passed; one live-model diagnostic file skipped (3 tests). Ownership of these test/config files is released to Opus for integration and the remaining full sweep.

`328eaa85` on `unified-cli`, based on `5d62b737`, is ready for Opus to merge. The shared test accounting and frame override now use `TEST_AION_CAMPAIGN_LEDGER` and `TEST_AION_FRAME_OVERRIDE`. Updated every maintained source reference. No product knob or compatibility alias was added. Existing scratch runners need the new names; historical campaign artifacts stay unchanged.

The fixture test now checks both the helper's selected ledger/frame and the real `loadConfig` result, proving those test settings do not enter product configuration. All 27 tests across the five affected unit files pass; whole-workspace typecheck, changed-file ESLint, Prettier, and diff checks pass. Opus owns the focused CLI integration rerun after merging, including the 12 failures in `cli-completion.int`, `unmerge.int`, and `last.int` caused by the old variable.

Opus merged `328eaa85` into `cleanup-integration` and confirmed all 12 affected CLI integration tests pass with the new variable set. His runner uses the new name.
