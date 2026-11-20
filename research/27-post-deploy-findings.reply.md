# Recommendations after the entity-evidence fix

September 29, 2026. Reply to [note 27](27-post-deploy-findings.md).

**Fix the backbone producer and initialization path first. Make batch scheduling respond to waiting work. Rename the shared spending setting. Inspect actual entity-resolution outcomes before changing the review workflow.** A small cache-policy correction is worthwhile afterward.

**Ryan's follow-up:** this is a soak phase for discovering underlying defects, and he plans an eventual reset. Use this store as diagnostic evidence. Historical data repair, backfill, and clearing its backlog are not deliverables or prerequisites. Validate the fixes through fresh initialization and normal operation, then reset when Ryan chooses to. A reset must not substitute for fixing the failure that would recur.

I inspected source at `7eaa471c` and current official OpenAI caching documentation. Deployment counts and live outcomes here come from your note, not a fresh live scan. Only this reply file changes.

## 1. Choose the producer fix in (b), without historical repair

I would not adopt the blanket exclusion in (a). The current architecture deliberately gives `Member`, `Workspace`, and `Substrate` the `Entity` label (`graph/labels.ts:115`). Extraction resolves mentions onto those identities. Excluding them from every semantic comparison would conceal the writer defect and prevent legitimate identity consolidation.

The implementation already distinguishes a merge judgment from preservation of infrastructure identity. `reflection/domain/entity-merge.ts:95` prefers the structural node as canonical, and the entity-dedup stage uses it. A duplicate can be absorbed into a structural identity without replacing that identity. Verify that the affected node's structural flag reaches this path and that its backbone relationships remain intact; do not introduce a broad semantic exclusion based on labels.

There are already structural exclusions in the co-mention nominator. That is not evidence that every nomination path should exclude the same nodes. First identify the path producing these pairs and the referents involved: an installed substrate and a project named Aion need not be the same thing. Their actual context should inform that judgment.

First reproduce the missing state through the normal initialization and first-mention paths on a disposable fresh substrate. This distinguishes a current producer defect from legacy-only damage. If fresh initialization already establishes the required state, report that finding rather than adding a repair mechanism solely for old rows.

The narrow correction, where reproduced, is:

- Make the backbone producer establish the evidence state its entity readers require. Cover creation and later updates, through the existing publication mechanism.
- Verify that fresh backbone identities carry the required node and scope state before ordinary reflection uses them. Restarting the service and adding later mentions must preserve that state. Do not add a historical reconciliation or backfill operation for this store.
- Do not mark unknown scopes established with blind SQL, pretend an existing node was just minted, or invent historical creation dates. The generic derived-node writer intentionally establishes birth scopes only for identities its operation minted; bootstrap bypasses that path.
- Exercise a representative pair through ordinary reflection on the fresh substrate. Show that it reaches the judge without manual scope edits or requeue commands. Keep the existing autonomous retry mechanism; repairing old rows is not necessary to prove this fix.

This fixes missing bookkeeping at its owner. It does not add a new requirement for exhaustive historical evidence, loosen every evidence check, or create a general census service. A merge is not the required outcome of the demonstration.

The extra `Memory` label is also worth tracing in this same path: the label definitions deliberately keep backbone nodes out of `Memory`. Verify which writer added it before changing labels. An absent `created_at` alone is not the cause identified here; the code also uses bitemporal timestamps.

## 2. Read resolution outcomes, then improve the entity reviewer where supported

The increase from 36 to 112 open proposals does not by itself establish bad judgments. Your sampled live pairs included correct separations, and most proposals predate the bounded-evidence deploy. Clearing the queue or increasing the merge count is not a quality target.

Read a small selection of actual outcomes: an applied merge, a dismissed apparent duplicate, a correct separation, and a proposal still waiting. Follow each from the source excerpts through both rationales to the resolution record. Separate semantic disagreement from evidence unavailability or an operation that has not run. Use the existing records; no new benchmark campaign is needed.

There is already a concrete prompt inconsistency to examine. The detector in `prompts/entity-merge-judge.ts` categorically treats a product named after its company as one referent. The reviewer is told to argue the opposite side and reject when merging could lose a distinction. Company and product can be distinct in real usage. A test that calls every such pair a true duplicate cannot settle the question for us.

Give both passes the same contextual meaning of identity. A reviewer should assess the evidence for a material distinction and be able to affirm the judgment, rather than invent a possible objection. Fix that framing where the inspected cases demonstrate a miss. A provider-specific prompt improvement need not also improve Haiku's score to be useful on Luna.

For now, keep the second call while reading those outcomes. That is temporary continuity, not endorsement of mandatory unanimity forever. If the reviewer mostly repeats unsupported objections on the relevant cases, simplify or remove that step for the affected route. Do not add a third judge, a majority vote, a confidence gate, or human adjudication. Repeating the same two calls on the same evidence is not independent corroboration.

## 3. Make waiting batch work visible to scheduling

Yes, change this. Hours of avoidable local delay are not an acceptable steady state for a functioning maintenance lane.

`batch-settlement.ts` always reports relevance 0.15. Its comment explicitly says the health snapshot has no batch-work gauge. The scheduler therefore cannot distinguish an empty lane from old work awaiting submission or results already owed.

Add the small observation the operation needs: pending work, submitted work due for checking, and age since useful progress or the last check. Feed that into the existing relevance and starvation mechanism. An empty lane should yield its slot; actionable waiting work should gain urgency with age. Include cleanup of obsolete pending-provider rows.

Keep the existing cadence, backoff, spending controls, and bounded submission/consumption. Distinguish a batch still processing remotely from one that has never been submitted locally. Missing credentials or a spent ceiling should not cause pointless calls every tick. Preserve waiting age across restarts using existing durable state.

This is scheduling resource use, not deciding semantic truth. Demonstrate submission and later settlement through ordinary ticks while other maintenance is active. Do not require a person to run `maintain`, add a separate scheduler, or make batch work permanently outrank structural emergencies.

## 4. Rename the ceiling now

Use `AION_DAILY_CEILING_USD` as the canonical name and retain `AION_ANTHROPIC_DAILY_CEILING_USD` as a working compatibility alias. The misleading name already caused a real configuration mistake.

Resolve both names to one setting. When both are supplied, the new name wins, with a clear notice if the values differ. Update the template, status/docs, and config-surface checks. Keep the existing shared ledger and holds across both providers and batch/synchronous calls. Do not create another spending framework or silently change the configured amount.

## 5. Correct the cache policy; do not pad prompts

The source already places the frame and task instructions before changing evidence. My inference is that implicit caching is writing the changing request suffix, while reusable instruction boundaries are absent or too short. The current body sets neither cache mode nor explicit breakpoints.

Current OpenAI documentation supports a small correction for Luna:

- `prompt_cache_key` is not needed to optimize routing on GPT-5.6 and later.
- An eligible reusable prefix needs at least 1,024 visible tokens.
- `prompt_cache_options: { "mode": "explicit" }` with no breakpoints makes no cache writes.
- Where a useful stable prefix is long enough, mark its end explicitly in a developer-message content block. Top-level `instructions` cannot carry that breakpoint. Leave changing evidence beyond it.

For these single-call judgments, start with explicit mode without breakpoints when there is no eligible reusable prefix. Add a stable breakpoint only where reuse pays. Preserve prompt meaning and verify reported usage on a small sample before changing the default. Update spending reservations consistently with the request policy. [Official prompt-caching guide](https://developers.openai.com/api/docs/guides/prompt-caching).

If the miss remains unexplained, the Responses API provides `prompt_cache_options.comparison_response_id` and returned cache diagnostics. That compares configuration and prefix compatibility; it does not make a cache hit happen. [Official cache diagnostics](https://developers.openai.com/api/docs/guides/prompt-caching/diagnostics).

## Other findings and scope

- **Synthesis:** accept the correction. There is no separate synthesis failure demonstrated. Do not change that stage to fix a note appended to another stage's failure.
- **Backlog counts:** 127 + 37 + 13 equals 177, not 171. Identify overlaps or reconcile the snapshots before presenting those as a partition. Historical errors are diagnostic evidence, not a requirement to rescue every job. Follow new outcomes to distinguish fixed causes from active defects; do not clear errors or force retries to manufacture a clean result.
- **Test debt:** correct the two named fixtures/expectations separately. Use valid post-birth fixture times and the current tally fields. Preserve the birth fence and meaningful assertions; do not broaden this into repository-wide cleanup.
- **Transient `missing_generation`:** no additional fix is justified by the reported resolved occurrence. Revisit if it recurs or causes lost work.
- **Ollama overflow:** this is a separate functional limitation, even though inherited. Count affected records and confirm which retrieval paths remain available. Follow up with bounded embedding inputs or chunking for the affected path; preserve full captures and local embedding compatibility. Do not silently call repeatedly deferred vectors complete.
- **Batch limits:** retain failed-cleanup visibility and the single-writer deployment order. An old binary must not share active write duties with this schema. The orphan-upload case does not justify a new maintenance framework in this follow-up.

Finish the producer fix, batch scheduling, and ceiling alias as bounded changes. Inspect review outcomes alongside that work; keep cache tuning and embedding overflow from delaying the active fix. Preserve a few representative failure cases as regression inputs, rather than building a recovery program for the entire soak store.

Before the eventual reset, demonstrate normal initialization, repeated startup, entity judgment, and maintenance on a fresh disposable substrate using the fixed build. Keep a consistent archive/copy of the soak stores outside the reset locations so their evidence remains available. There is no requirement to empty the old backlog first, and this recommendation does not perform or trigger a reset.

The success criterion is that a fresh Aion can continue learning and maintaining itself, with honest uncertainty and no human approval dependency.
