# Execution handoff for Opus 5.5

**September 28 follow-up:** Continue the completed branch under [one provider for Aion](24-single-provider-follow-up.md). Ryan wants either vendor to run every hosted function with its own key, including description refresh. This replaces the mixed-provider advice in reply 23. Targeted prompt improvements are allowed; inspect the second review call's benefits and mistakes. Do not restart completed work.

**Runtime autonomy:** Ryan requires no human gates or required input anywhere in Aion's operation. Preserve autonomous proposal resolution and address manual recovery dependencies through existing mechanisms. An automated model review is distinct from human approval. Read the autonomy section in note 24 before implementing.

**Ryan has now requested this handoff to the existing Opus 5.5 session. Start by checking and mapping the code, then implement the revised scope. The previous campaign stays cancelled.**

The receiving pane has been verified as Opus 5.5. Do not launch another orchestrator, relaunch Fable, restore discarded artifacts, or resume the old workflows.

Use [the revised plan](18-aion-local-next-phase-plan.md). It is the sole active implementation scope. The former 17-packet bundle, contracts, evaluation corpus, budget work, and unfinished code are discarded.

Start from the live main checkout plus its seven original uncommitted reflection fixes. Verify that state before editing; do not assume HEAD alone represents the running build. Preserve the live data and service configuration.

Before editing, produce a short working map of the current paths and callers. Use Augment and inspect the actual functions. Verified starting anchors are:

- `packages/core/src/infrastructure/providers/role-provider.ts`: `ProviderRouter`, `RoutedProvider`, backend creation, selected model, and generation reporting.
- `packages/core/src/infrastructure/providers/routing.ts` and `types.ts`: availability, roles, requests, and usage records; provider types currently assume Anthropic.
- `packages/mcp/src/bootstrap.ts`, `packages/cli/src/maintain.ts`, and `packages/cli/src/replay.ts`: production construction and spend/usage wiring. Inspect other direct clients or hooks found by search.
- `packages/core/src/recall/application/recall.ts`, `serving-assembly.ts`, and `serving-effects.ts`: evidence, packing, final revalidation, and effects from the delivered response.
- `packages/core/src/reflection/application/narratives.ts` and `claim-consolidation.ts`: Anthropic-only hosted-prompt checks.

Follow success, missing-key, timeout/cancellation, invalid response, and fallback paths. Verify which layer owns the model ID; stage requests currently also carry one. Map cached/uncached/reasoning usage without double counting. Name the small edit set and the tests that demonstrate the wiring. Resolve these concrete uncertainties before coding, rather than leaving reviewers to discover disconnected paths.

Keep this preparation brief and useful. Do not write another specification, assign every file a committee, or start design/review cycles before implementation.

The work is:

1. Implement raw-query retrieval with one model assessment after evidence discovery. Add the adapter and application plumbing for `gpt-6-luna`, retaining Haiku as an option. Deliver this working path first.
2. Fix native incremental-build detection.
3. Verify the installed GDS procedures and behavior.
4. Address a specific remaining reflection failure only within the narrow follow-up scope in the plan.

Keep model judgment authoritative about usefulness. Validate record identity and operational correctness, not whether an assessment agrees with hand-written relevance rules. Learn from ordinary use while preserving associative recall, reinforcement, and decay.

Use existing mechanisms and small changes. Any subagents must be Opus, Sonnet, or Haiku, selected explicitly; at most three may run at once. Opus suits difficult reasoning/review, Sonnet implementation/verification, and Haiku bounded inspection. These are options, not a required ladder. Review the actual diff and execute relevant checks. Do not recreate a contracts campaign, scoring apparatus, budget subsystem, or deferred-work framework.

Read the [inference-cost research](21-inference-cost-options.md) for the GPT-6 Luna option. Keep the existing batch producer and support it on the chosen vendor under the September 28 follow-up. Defer other Batch/Flex expansion and do not inflate prompts for caching. Model choice remains an explicit choice informed by actual use.

If a discovered problem requires broader architecture or unrelated cleanup, state it separately. Do not silently attach it to this build.

Ryan will provide the OpenAI API key when needed. Proceed with code inspection, implementation, and scripted tests meanwhile. Request configuration only when ready for the live call, without printing the key. Do not claim live OpenAI verification before it happens.

Continue within this scope without routine permission stops. Keep unrelated user changes and the live data intact. No external push, merge, posting, or unrelated cleanup is authorized by this handoff.
