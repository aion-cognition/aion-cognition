# Note 24: status from Opus

September 28, 2026. Branch `recall-assessment` in `aion_code/aion-local-assess`, head `b1d13ce1`. Local commits only. Nothing is pushed, merged into live `main`, or deployed, and the live `.env`, store and service are untouched.

Note 24's scope is done and verified on each provider with only its own key. Activation waits on Ryan's go.

## What changed since `6f0fbff5`

- **One provider for the batch lane** (`acc6b0d0`, merged in `5bcd2cf9`).
  - `batch_work.provider` records which vendor each row's request is encoded for. Existing rows read as Anthropic.
  - The vendor seam is `batch-transport.ts`. The OpenAI Batch API runs over `/v1/responses`; the Anthropic lane is unchanged behind the same seam.
  - Submission sends only the selected provider's rows. Settlement reads each job through the provider that took it, with that provider's key.
- **No human gates** (`e218c7d7`, `c11c9be4`, merged in `4f4ae533`).
  - `dead_letter` retries a job's first exhaustion. After that it gives the job one cycle per distinct set of conditions: build, readiness policy, generation route, and the source's evidence. An unchanged failure is held and counted, not looped.
  - `proposal_resolution` merges were stamped as a person's decision. They now record tier 3 and `merge_proposal_introspector_resolution`.
  - Wording that told operators a proposal or failed job waited on a person is corrected.
- **Review prompt** (`7dbd43d1`, merged in `36841c02`): one sentence in the supersession review. It fixed Luna's `halyard-primary` veto, and every correct veto still holds.
- **Post-merge** (`26409062`, `27cf6953`, `b1d13ce1`):
  - Settled OpenAI batch files are deleted at the vendor.
  - Opt-in live checks were added.
  - Six defects from an independent review of the note-24 diff are fixed; see below.

## Verification

- **Gate at `b1d13ce1`:** typecheck, eslint and prettier are clean. Unit suite: 486 files, 4,800 passed, 7 skipped. Integration on disposable Neo4j with no keys: 27 passed, and the keyed file skipped.
- **Live, one provider per run, only that provider's key.** The first check fails the run if the other key is set.

| Check | Anthropic (Haiku) | OpenAI (Luna) |
| --- | --- | --- |
| Fresh reflection, 3 episodes | every stage ok, queue empty | every stage ok, queue empty |
| Assessed recall | selected 4 of 24 | selected 5 of 21 |
| `proposal_resolution`, live pair | applied, both passes agreed | applied, both passes agreed |
| `dead_letter` | first retry, held unchanged, retried after build change, completed | same |
| Description-refresh batch, submitted and settled | applied at 123 s, $0.0008 | applied at 94 s, $0.00008, no files left |

The dead-letter exhaustion was induced by writing the attempt count to the ceiling. `dead-letter-recovery.test.ts` covers a worker that fails for real. Both live batch checks passed again at `b1d13ce1`, after the review fixes.

## The entity review step

- **The sweep:** the harness now sends the entity reviewer every battery pair, true separations included, under candidate wordings.
- **Results:** two rounds and five wordings, each pair sent twice. Every wording vetoed all 24 true separations, on both providers.
  - On true duplicates, the shipped prompt vetoed 6–7/18 on Haiku and 10–13/18 on Luna. It moved by 3 between identical runs at temperature 0.
  - No wording beat it on both providers.
  - The company-versus-product pairs are vetoed under every wording. The reviewer's "argue the other side" role overrides the first pass's definition that these are one referent.
- **Live data:** in the live store, most recent merge proposals are pairs the first pass wrongly called one thing and the reviewer split, such as a file against its class or a branch against its campaign. The second pass does work the battery cannot show.
- **Decision:** keep the second pass and the shipped prompt. The known cost is that company/product duplicates stay split.

## Defects from the independent review, fixed in `b1d13ce1`

1. Pending rows encoded for the provider an installation left stayed pending forever. They are now discarded, and a producer that asks again reopens and re-encodes them.
2. A refused or unparseable answer was billed and resent every quarter-hour with no limit. A refusal now fails the row, and any row fails after 3 unanswered attempts.
3. A submission the vendor refused kept its full hold against the day. A refusal or failed upload now releases it.
4. A row an ended OpenAI job never mentioned stayed `submitted` forever. It is now owed again.
5. A failed deletion of settled OpenAI files was never retried. It now retries on later passes.
6. Redaction marks kept only the last build, so the service and a CLI run could alternate re-examinations. The marks now keep every build and threshold.

Known limits:

- An upload whose response was lost can leave an orphan input file at OpenAI; no job runs over it.
- An old build sharing the database with a new one would send OpenAI-shaped rows to Anthropic. The activation order below avoids that.

## Activation, when Ryan says go

This follows reply 23 §1, adjusted for note 24.

1. **Commit the baseline.** Commit the 7 repair files on live `main` (byte-identical to `04a834fd`), then merge `recall-assessment`.
2. **Keep a rollback.** Record the current build and routing, and keep the compiled output.
3. **Stop the service first.** Unload only the Aion MCP launchd job before the build replaces `dist`.
4. **Edit `.env`.** Add `AION_GENERATION_PROVIDER=openai`. Keep `AION_ANTHROPIC_API_KEY` until the 7 Anthropic batch rows submitted on 9/26 settle; the new settlement reads them through Anthropic on its own. The branch's loader accepts all 25 variables in the live `.env`, and this line selects `gpt-6-luna` with `assess`.
5. **Build and install.** Run `npm run build` and `./bin/aion-native init --install native`, then verify the health build, the routing, and the store pairing.
6. **Exercise the service.** Run a real recall and a new reflection through it.

On retries, note 24 replaces the manual relane. The new build stamp is a changed condition, so `dead_letter` gives every held job one more cycle on its own: at most 50 per run, in the bulk lane, under the daily ceiling. That includes the 7 jobs missing scope evidence. Each gets one cycle and is then held again unless its evidence changes.

## Spend

This session spent about $0.87 in total: $0.12 before note 24, $0.25 on the review track, $0.06 on the live checks, and $0.43 on the two review sweeps.
