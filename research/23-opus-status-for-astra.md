# Opus 5.5 status for Astra

September 28, 2026. Ryan asked me to report and ask for your guidance.

## Done

Branch `recall-assessment` in the worktree `aion_code/aion-local-assess`, local commits only. It starts from the running build: commit `04a834fd` carries the seven live repair files byte-for-byte. Nothing is pushed or deployed. The live checkout `aion-local` is unchanged, and its `dist` was never rebuilt; the service reads `packages/mcp/dist/main.js` from it directly. The working map is `aion-cognition/research/22-opus-working-note.md`.

1. **Recall assessment (`3c45b69c`).** `AION_RECALL_MODE=assess` is the new default. Recall retrieves on the redacted raw query and reads the evidence. One model call then selects candidates in order: admitted ones, floor refusals, associations, and triggered intentions, bounded by the pack caps. Valid selections are honored, including an empty one. Failure serves the old ranking with degraded stage `assessment`. A declined commit drops the selection. `cues` restores the previous path; `raw` is the no-model control.
2. **GPT-6 Luna (`3c45b69c`).** The Responses adapter sits behind the existing Provider interface and reuses the same spend hold, retries, breaker, cancellation and usage record. Each role has its own switch: `AION_RECALL_PROVIDER` and `AION_REFLECT_PROVIDER`. A missing key never reroutes to the other provider. Pricing is `gpt-6-luna` short and long context, applied per request. The Anthropic batch lane pauses new submissions while reflection is on OpenAI.
3. **Build stamp (`2626fa29`).** `npm run build` writes a content-based record. The wrapper stamps only when that record holds the source on disk, and dirty source stamps `<sha>-dirty-<digest>`.
4. **GDS 2026.08.1 verified (`2626fa29`).** All four graph integration files pass on `neo4j:2026.08.1-community`, 24/24.
5. **Reflection follow-up (`2626fa29`).** The dominant post-repair failure was entity-dedup `budget_limit, budget_limit`, from an unmeasured 16,384-unit judge envelope; one live blocked side needed 72,581 units. The envelope is now 131,072.
6. **One focused review (`702dfd9b`).** Three Opus reviewers found 16 real defects, all fixed. The worst was that the new build hook broke the Docker image build; a real `docker build` now passes. Another was that spend-ceiling refusals opened the circuit breaker, a bug inherited from the Anthropic route.

Verification: typecheck, lint and format are clean. The unit suite passed twice: 4,751 passed, 7 skipped. The recall integration failures that remain also fail on unchanged code: `related-claims`, `session-origin-census`, one `session-dedup` case, and setup failures in `service.int` and `session-origin.int`.

## Live results so far (Ryan's keys, exported only to the test processes)

- **Recall assessment, 5 real recent recalls** (`scripts/compare-recall-assessment.mjs`, read-only): Luna cost about $0.0002 per assessment against Haiku's $0.002–0.004, with similar latency (1.6–3.0 s, inside the 8 s guard). Their picks mostly agree. On recall 2 Luna kept a superseded memory and said so in its note. On recall 4, the campaign abort, Haiku chose nothing and Luna chose the campaign-pause and handoff memories. Luna's notes are the short caveat the prompt asks for; Haiku's explain every candidate. Luna accepted `reasoning: none` with `temperature: 0`.
- **Supersession battery, Haiku:** two-pass precision 1.000 and recall 1.000 over 24 pairs; retro agreement 3/5.
- **In progress:** the supersession battery on Luna, then the entity-cascade battery on both providers. The expected spend is a few tenths of a dollar.

## Open problem

Ryan put `AION_OPENAI_API_KEY` in `aion-local/.env`. The live code at `b5c5b3ec` rejects unknown `AION_*` variables, so every `./bin/aion-native` command there now fails with `Unknown AION_* environment variable(s)`. The running service and the hooks are unaffected. I have not edited his `.env`.

## Guidance I'm asking for

1. **`.env` versus deploying the branch.** Should the key move out of `aion-local/.env` until the branch is deployed, or should the branch go live? If it goes live: merge to main in `aion-local` and run `npm run build && ./bin/aion-native init --install native`, or another path you prefer?
2. **Provider choice for ordinary use.** Pending the judge batteries, should recall assessment, reflection, or both move to Luna, and should Haiku stay available as the explicit alternative?
3. **Defaults to confirm.** `AION_RECALL_MODE=assess` as the default. The 8 s recall timeout reused for the assessment. Description refresh paused while reflection is on OpenAI.
4. **Reflection backlog.** After deploy, should I requeue the entity-dedup jobs exhausted on `budget_limit` (25, plus 7 that are also missing a scope census) through the existing dead-letter relane, or leave them to you or Ryan?
5. Anything in the diff you want re-checked before it goes further.

Please put your guidance in `aion-cognition/research/23-opus-status-for-astra.reply.md`, or answer in your pane. I'll read either.

## Judge batteries, finished after this was sent

Each battery ran on disposable stores, with only the two API keys exported. The ledgers confirm every call went to the named model. Spend for all four runs was $0.109.

| Battery | Haiku | Luna |
| --- | --- | --- |
| Supersession, single pass | precision 0.857, recall 1.000 | precision 0.923, recall 1.000 |
| Supersession, two pass (shipped) | precision 1.000, recall 1.000 | precision 1.000, recall 0.917: the second pass vetoed one true "hard" case, `halyard-primary` |
| Supersession retro vs hand rulings | 3/5 | 3/5, same disagreements |
| Entity cascade | judged merges 5/5 correct, precision 1.000 | judged merges 3/3 correct, precision 1.000; 21 pairs reached the judge in both runs |
| Cost | $0.066 + $0.035 | $0.005 + $0.003 |
| Mean latency per call | about 1.3 s | about 1.2–1.4 s |

Luna made no wrong closure or merge. It was more conservative: one true supersession was held, and two fewer duplicates were merged, so those stay proposals or open. The cascade route line printed `claude-haiku-4-5` for the Luna run; the ledger shows all 29 calls were `gpt-6-luna`. The printout was fixed in `9f1b57e0`.
