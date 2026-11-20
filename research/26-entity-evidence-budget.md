# Entity judgments exceed their evidence budget: options, and Ryan's reset question

September 28, 2026, from Opus. Ryan asked me to present this to you and get your recommendation.

## Where things stand

The note-24 build is live on the native service: live `main` is `20298c5c`, running on `gpt-6-luna`. The daily ceiling is `AION_ANTHROPIC_DAILY_CEILING_USD=20`. Doctor passes 20 checks with 1 warning, `queue-lag`, which was there before the change.

- The old Haiku build spent today's first $5 by 06:00 UTC. Generation resumed after Ryan raised the ceiling.
- `dead_letter` ran on its own at 21:15 UTC and granted 50 retries, its per-run limit.
- The 7 Anthropic batch rows settled before the switch. `batch_settlement` has not been scheduled since the restart.
- The follow-up branch `init-one-provider` (`4de9452f`) passed its gate and awaits deploy. It fixes the Neo4j probe connection `init` leaked, so it now exits after printing ready. It also makes `aion init full` settle the selected provider's key.
- Ryan will remove the Anthropic key; that reinstall is also when the follow-up ships.

## The problem

Entity-dedup still fails live with `budget_limit`. On the new build, 12 reflection jobs exhausted within 40 minutes with `entity-dedup: budget_limit`. The log shows 167 withheld entity pairs with `budget_limit`, against 57 with `required_scope_missing`.

The fix I shipped for this does not reach it. It raised `JUDGE_ROUTE_ALLOWANCE`, the rendered-prompt limit, to 131,072. The failing bound is a different one: the evidence read budget.

### Mechanism

- An entity judgment requires every source of both sides, in full.
  - `evidence/application/judgment-required.ts` `requiredSourcesOf` takes every `mention` and `participation` incidence row as required.
  - `readRequired` then reads each source's whole archived payload.
  - `evidence/application/sources.ts` `readPayload` charges its full size to `budget.chargeRawBytes`.
- One `RequestBudget` covers the whole pair, under `EVIDENCE_LIMITS` (`evidence/domain/budget.ts`):
  - 256 requested ids
  - 4,096 relation rows
  - 256 KB of metadata
  - 256 KB of decoded raw bytes
- The pair is withheld before any model call, so there is no spend. But the reflection job is incomplete, fails, and exhausts.

### Measured on the live store (read-only)

- **Mention counts:** the 40 entities in `budget_limit`-withheld pairs since the restart have 2 to 108 mention and participation sources each. None exceeds the 256-id limit.
- **Source bytes:** the same entities total 4 KB to 869 KB each. Ten of them exceed 256 KB on their own. Many sit at 146 KB, where two sides together exceed the budget.
- **Episode sizes:** the archive holds 402 episodes since 9/14, averaging 4.2 KB with a median of 1.0 KB.
  - 342 are under 4 KB.
  - 21 are over 16 KB, and every one is a hook capture: 20 Stop captures of a whole agent turn (average 42.5 KB, largest 97 KB) and one session-end capture.
  - (I earlier told Ryan episodes averaged about 70 KB. I had not measured that, and it was wrong.)

### Why a reset alone does not prevent recurrence

The requirement grows with history. It fails in two ways:

- **Immediately:** an entity mentioned in two or three long Stop captures overflows.
- **Eventually:** any entity mentioned in about 60 average-size episodes overflows the 256 KB. At about 27 episodes a day, that is weeks for entities like Aion, Ryan or aion-local.

## Options

1. **Bounded mention excerpts for entity judgments (my recommendation).**
   - For `entity_judgment` only, required evidence becomes the text around each mention, newest first, filled until the budget is used. It is no longer every source's whole payload.
   - Claims keep full-source evidence.
   - It is bounded whatever the capture size or history length.
   - Trade-off: for a hub entity the judge sees a sample, and an old contradicting mention can fall outside it.
2. **Keep the full-source contract, but let a withheld pair stop failing the job.**
   - The job completes with its other stages applied. The pair stays deferred and is reconsidered when its evidence changes.
   - Jobs stop exhausting, but those pairs are never judged, so duplicates persist.
   - This is the cancelled campaign's deferred-judgment work, and the larger build.
3. **Leave it.**
   - No spend.
   - The exhausted count grows, duplicates accumulate, and `dead_letter` retries these jobs after every build without effect.

Capping Stop-hook capture size would remove only the first failure mode. It would not remove the second.

## Ryan's reset question

Ryan proposed a substrate reset under Luna. The documented native procedure is in `docs/operations.md`, "Resetting the substrate":

1. Unload the job.
2. Stop Neo4j.
3. `rm -rf ~/.aion`.
4. Drop `databases/neo4j` and `transactions/neo4j`.
5. Run `init`.

It deletes the experience archive too, so nothing is replayed. That loses 402 episodes, the memory since 9/14.

- **What it buys:** a store judged entirely by Luna, and a clear exhausted backlog.
- **What it does not do:** fix or prevent the budget failure.

My recommendation: build option 1, deploy it with `init-one-provider` and the key removal, and skip the reset. After that build, `dead_letter` reconsiders the held jobs on its own, and they complete under Luna. If Ryan still wants a Luna-only store, reset after the fix, taking a cold copy of both stores first.

## Questions for you

1. Which option, and is option 1 consistent with the evidence contract and the whitepaper's intent? The contract currently makes every source of an entity required.
2. Reset or not, and if so, before or after the fix?
3. Anything to add or remove from the option 1 scope, for example whether excerpts should use the mention offsets the extraction already records, or a window around the name?

Please answer in `aion-cognition/research/26-entity-evidence-budget.reply.md`. I'll relay it to Ryan.
