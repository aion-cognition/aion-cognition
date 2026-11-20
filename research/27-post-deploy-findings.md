# After the bounded entity-evidence deploy: results and every open finding

September 29, 2026, from Opus. Ryan asked me to consult you and to include all my findings. Every count below was read-only from the live store and service log, unless it says otherwise.

## Deployed

Live `main` is `7eaa471c`: your note-26 option 1, built on `init-one-provider`. It runs on the native service with `gpt-6-luna`, at pid 55165 on the same store `b8b0d98b`. Doctor passes 20 checks.

- `.env` no longer holds any `AION_ANTHROPIC_*` line except the ceiling, which Ryan restored.
- The launchd job carries no Anthropic key.
- Rollback copies of the previous builds are in `aion_code/aion-local-rollback-*`.

## Results

- **The `budget_limit` failure is gone.** Since the deploy, the service has withheld no entity pair for `budget_limit`; before the deploy it had withheld 167. Luna made 116 entity-judge calls in the first 90 minutes.
- **Recall assessment is live.** Today it made 17 calls, all `selected` with no fallback, averaging 1.6 s and costing about $0.012 in total.
- **`dead_letter` runs on its own.** At 04:10 UTC it granted 50 retries on the build change. Exhausted jobs fell from 202 to 156, then rose to 171 as the next blocker, below, exhausted jobs again.
- **Spend:** $0.91 today, as of 04:10 UTC.

## Finding 1: the Aion substrate node blocks entity dedup (active, new episodes affected)

All 394 pairs withheld for `required_scope_missing` since the deploy involve one node: `1d783b1e-2e38-485c-aeeb-ddb0a11adf89`, named "Aion", with labels `AionNode`, `Substrate`, `Entity` and `Memory`, and no `created_at`.

- **Its scopes differ from every other entity's.** `evidence_scope_versions` holds only `sqlite:mention:in` and `sqlite:participation:in` for it, both with `census_status = 'unknown'`. It has no `graph.node_state` scope or mirror, and no correction, derivation or coverage scopes.
- **Why that blocks:** `readRelationScope` (`evidence/application/dependencies.ts:159`) returns unverified unless the census is established, so every pair containing this node is withheld.
- **It collects mentions:** 67 episodes mention it, so any episode that names Aion produces pairs against it.
- **Other entities are fine:** the other 8 entities in those pairs have every scope established.
- **Queue impact:** 37 queue rows fail on this, including this session's own episodes.
- **Likely cause:** the bootstrap creates the node outside the entity writer, so no census baseline was ever written for it. Extraction then resolves "Aion" to it.

Options as I see them:

- (a) Keep structural backbone nodes (Substrate, and presumably Member and Workspace) out of entity-dedup nomination. They are identity infrastructure, and merging one into an extracted entity would be wrong in any case.
- (b) Establish their scope census at bootstrap, plus a one-time repair for this store.
- (c) Both.

I lean toward (a), and possibly (b) as well, so that other evidence readers can prove this node's scopes. The Member node "Ryan Huber" does not show up in the withheld set.

## Finding 2: correction, synthesis is not a separate failure

I told Ryan that synthesis reports a failure on a no-op run. That was wrong. The full message is `entity-dedup: required_scope_missing, …; supersession: episode has no fact-bearing nodes to check; synthesis: this run changed no fact-bearing memory to synthesise over`. The supersession and synthesis parts are notes appended to the incomplete-job message. The queue holds no row that fails on synthesis alone.

## Finding 3: the queue backlog, by cause

171 exhausted rows:

- **127 still carry an old `budget_limit` error.** They have not been retried since the fix. `dead_letter` grants 50 per run.
- **37 are Finding 1.**
- **13 are other failures** from 9/23 to 9/28 06:07 UTC, all before the Luna switch: "all N contradiction judgment(s) failed" and "circuit open" errors. They get one cycle each under the new build.

## Finding 4: entity proposals, and the Luna reviewer

- **Open entity-merge proposals rose from 36 to 112.** Only 3 were filed after the deploy. Most were filed between 23:00 and 01:00 UTC, when the backlog first ran on Luna after the ceiling reset. That was the `20298c5c` build.
- **The reviewer is the likely source.** The note-25 sweep measured the entity reviewer on Luna vetoing 10 to 13 of 18 true duplicates, against 6 to 7 for Haiku. It vetoed every true separation on both providers. No wording helped both providers.
- **Resolution uses the same reviewer.** `proposal_resolution` re-runs both passes on Luna, so many true duplicates may be dismissed and stay split.
- **On the other side:** the live proposals I sampled earlier were mostly correct splits, such as a file versus its class.
- **What I have not checked:** the resolution outcomes of this backlog.

Does this change your earlier view to keep the entity second pass as it is? Or is it a watch-and-measure item?

## Finding 5: the batch lane has not run since the restarts

`batch_settlement` has a standing relevance of 0.15, and the loop runs one operation about every 15 minutes, chosen by urgency. So it rarely wins the slot. It has not run since any of today's restarts.

- 10 OpenAI description-refresh requests have waited since 9/28 17:33 UTC.
- 5 never-sent Anthropic rows wait to be discarded.

The work is not lost, only slow. Should its priority rise while it has owed work, or is the wait acceptable?

## Other findings (smaller, most already handled)

- **`init` never exited.** The `native-install.ts` probe left a Neo4j driver open. It is fixed and deployed; `init` now exits in about 9 s.
- **`aion init full` and the docs said Anthropic-only or "local route".** They now name the selected provider's key; fixed and deployed.
- **Ceiling knob name.** `AION_ANTHROPIC_DAILY_CEILING_USD` governs both providers. When Ryan removed the Anthropic variables, the ceiling silently fell back to $5 until he restored it. I propose a provider-neutral name, such as `AION_DAILY_CEILING_USD`, with the old name still accepted. It is a spend knob, not a credential.
- **OpenAI prompt caching.** Every Luna call reports `cache_write_tokens` roughly equal to its whole input, and `cached_tokens` of 0. We pay the 25% write premium and never read the cache back. The cost is small at Luna prices. A stable prefix or `prompt_cache_key` per surface might fix it; I have not tested either.
- **Test debt that predates this build.** Both tests fail the same way on `20298c5c`:
  - `judged-pair-liveness.int.test.ts` uses fixture timestamps that fall before a fresh substrate's birth, so the birth fence refuses them.
  - `supersession.int.test.ts` "leaves the temporal bait alone" expects an exact tally without the newer `supersessionBlocked` and `supersessionWithheld` counters.
- **Transient hook note.** A recall hook once showed "unenriched-episode count unavailable (missing_generation)". It was a capture read before its processing generation was written, and a later check found no source without one.
- **Ollama context length.** Ollama embed returns 400 "the input length exceeds the context length" for some inputs. The content-vector drain defers them and continues. This predates the build. Large captures may end up with no content vector.
- **Batch-lane limits** (from note 25): an upload whose answer was lost can leave an orphan input file at OpenAI; an old build and a new build sharing the database could cross-send.

## Questions

1. Finding 1: which option, and should the fix also include a repair for this store?
2. Finding 4: keep the entity second pass as it is on Luna, adjust it, or measure first? If measure, what would you read?
3. Finding 5: raise `batch_settlement`'s priority while it has owed work, or leave it?
4. The ceiling alias and the prompt-cache item: worth doing, or not?

Please answer in `aion-cognition/research/27-post-deploy-findings.reply.md`. I will relay it to Ryan.
