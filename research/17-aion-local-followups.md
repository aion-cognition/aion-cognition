# Aion-local follow-ups

September 27, 2026. Recovered build history and a new proposed recall experiment.

## Last recorded build queue

The recalibration round A-F, installation/service repairs, and birth fence were complete at `b5c5b3ec` on September 14. The final [implementation ledger](../../campaign-artifacts/impl-2026-09-07/progress.md) names two remaining, non-blocking follow-ups:

1. **GDS procedure census.** Validate the procedures used by Aion against the installed Neo4j/GDS pairing and update the verified pairing if warranted. The current [doctor test](../../aion-local/packages/cli/src/doctor-profile.test.ts) still treats the 2026.08 pairing as past the verified series.
2. **Incremental-build stamp guard.** Replace the entry-file modification-time assumption in [aion-native](../../aion-local/bin/aion-native). Incremental TypeScript builds can leave unchanged entry files with old timestamps, so a correct build can be labeled unstamped. The final bring-up needed a forced build; the follow-up was to recognize valid incremental builds without blessing stale ones.

The remaining work was a guard correction, not adding build stamping from scratch. The old round-plan status cells are stale: later commits and the final ledger establish that their queued work shipped.

This recovers the last explicit queue. It does not independently certify the running service's current state.

## New experiment Ryan expressed interest in

Compare these paths on the same memory snapshot and query set:

| Arm | Before retrieval | After retrieval |
| --- | --- | --- |
| A | Haiku extracts cues, including the retained raw query | Existing ranking, admission, resonance, and packing |
| B | Raw-query retrieval with defined handling of the same supplied context | Haiku assesses retrieved evidence before packing |

Keep source history, context, candidate budgets, pack budget, and model configuration controlled. Measure candidate coverage separately from final usefulness: an assessor cannot restore evidence candidate discovery missed.

Use direct relevance and useful associative context as separate judgments. Preserve source status, historical mode, and scope checks. Measure false rejections of valuable resonant memories and intentions alongside removal of noise.

Ryan endorsed investigating the comparison. It was not in the September 14 queue, and no implementation or new priority order was established by that endorsement. A raw-query path with existing ranking can be an additional control if needed to attribute the result.

## Shared-prefix caching

Haiku 4.5's cache minimum is 4,096 tokens. Eligibility and reuse concern the shared prefix up to the cache breakpoint, not the sum of two calls or their changing evidence. [Provider documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

Aion already composes a shared frame before task instructions and schema. Its recorded frame measurements are 161 tokens for the concise version and 372 for the full version. Both are below the floor, and the current versions are different strings. [Request composition](../../aion-local/packages/core/src/infrastructure/providers/request-blocks.ts), [measurements](../../aion-local/docs/operations.md#prompt-caching)

A useful common Aion contract with worked examples could be an experiment. Both tasks would need the same actual prefix, with their operation-specific instructions and changing candidates afterward. Keep compatible model, tools, and thinking settings, and verify cache creation/read fields from the requests actually sent.

Test that prompt change separately from moving the model call. Its extra text must earn its cost through quality and reuse; caching a much larger prompt is not automatically cheaper than the existing short one. Provider caching also does not replace the existing exact-input cue-result cache.
