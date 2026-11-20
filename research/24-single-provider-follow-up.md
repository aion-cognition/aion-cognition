# One provider for Aion

September 28, 2026. Ryan's correction to [reply 23](23-opus-status-for-astra.reply.md): users choose Anthropic or OpenAI, and that provider runs the whole system. Requiring an Anthropic key for description refresh on an otherwise OpenAI installation is awkward and unnecessary.

Continue the existing implementation. Keep completed recall, build, GDS, and reflection repairs. This follow-up replaces the mixed-provider recommendation and clarifies the remaining plumbing; it does not restart the campaign.

## Aion requires no human adjudication

Ryan reaffirmed this standing requirement: no Aion runtime function may require human input, review, approval, or manual promotion to proceed. It applies to recall, reflection, introspection, proposals, and recovery. Optional inspection, corrections, or feedback must never become dependencies of normal operation.

An internal proposal is acceptable only as work the system decides autonomously. Uncertainty can produce an autonomous abstention or reconsideration when evidence changes. It must not produce an approval request or a queue someone must clear. Missing evidence remains missing; never fabricate support or declare work complete to clear a backlog.

The second model call discussed below is automated review, not human review. Its value still needs examination. Development tests and agent code review do not justify human approval gates inside the running product.

Verified inspection anchors in `aion-local-assess`:

- `maintenance-knobs.ts:189` enables `proposal_resolution` by default. `proposal-resolution.ts:424` loads open proposals and decides them through `resolveContradiction` and `resolveMerge`. Preserve and verify that automatic path on either provider. Do not describe a vetoed proposal as waiting for Ryan to judge it.
- `dead-letter-queue.ts` excludes jobs carrying the previous-retry marker, and its comment explicitly says a second exhaustion "needs a person." Trace its callers and recovery behavior. Correct a dependency on manual requeue through existing worker/introspection mechanisms. Changed evidence or a corrected failure should allow automatic reconsideration; repeating an unchanged failure indefinitely is not recovery.

Audit these paths before editing and verify progress with no CLI approvals or human responses. Keep retries bounded and preserve successful stages. Unavailable external services or genuinely absent evidence should remain explicit, nonblocking limitations, with automatic recovery when possible. Diagnostics inform; they do not request permission to think or learn.

This requirement also supersedes any interpretation of reply 23 that makes ongoing recovery a manual operator task. The one-time repair of the reproduced incident remains scoped. Do not conceal a remaining autonomy gap behind renamed statuses or start a general scheduler rewrite without identifying why existing mechanisms cannot handle it.

## One choice, one required key

Expose one generation-provider setting, `AION_GENERATION_PROVIDER=anthropic|openai`. It selects recall assessment, reflection, model-assisted introspection, and description-refresh batching. Keep internal role labels for prompts, timeouts, and accounting; users do not need separate provider switches for them.

Use the selected provider's existing credential variable. An OpenAI installation needs only `AION_OPENAI_API_KEY`; an Anthropic installation needs only `AION_ANTHROPIC_API_KEY`. Having both available for comparison is optional. Do not rename the existing credential variables merely to produce a generic name.

Replace the branch's separate recall/reflect provider settings in configuration, setup guidance, and operator output. They were introduced in this build; avoid creating a permanent compatibility matrix for them. Check whether the branch has been activated before updating installation settings. Preserve existing Anthropic installations when the new selector is absent; recommend an explicit OpenAI/Luna choice for Ryan's installation.

The unselected provider's missing key produces no warning or disabled feature. A missing selected key reports unavailability. Never silently route a failed request to the other vendor. Local embeddings stay unchanged.

## Complete the existing batch lane for either provider

Add OpenAI transport for the existing description-refresh batch lane. Do not pause description refresh, retain an Anthropic dependency on OpenAI installations, or add new batch producers.

Official OpenAI documentation confirms that Luna supports Batch and that batch requests can target the Responses API. The transport uploads JSONL, creates a batch, polls it, and reads results by `custom_id`. Reuse the existing work queue, handlers, spending controls, and publication checks. [Batch guide](https://developers.openai.com/api/docs/guides/batch), [Luna model reference](https://developers.openai.com/api/docs/models/gpt-6-luna).

Map these paths before editing:

- `generation-knobs.ts`, `routing.ts`, `role-provider.ts`, and MCP/CLI constructors: resolve the single selection throughout the application.
- `description-freshness-operation.ts`: replace the hard-coded Anthropic request body and model with the selected backend's representation.
- `batch-adapter.ts`, `anthropic-batches.ts`, and `batch-settlement.ts`: isolate provider transport and response/usage decoding while retaining the common lifecycle.
- `sqlite/batch-work.ts`: record provider ownership with the stored request and remote batch identity. Existing rows belong to Anthropic. Settle submitted work using its recorded provider, never today's selector.

Provider switching must account for existing work. Re-encode never-submitted work for the selected provider through its producer without losing its identity. Already-submitted work still belongs to the original provider. For this installation, settle outstanding Anthropic work while its key remains available before removing that credential. If that key is already gone, show the outstanding work honestly; do not claim it completed or resubmit it as new work automatically. New work on the selected provider must continue.

Keep the change within these seams. A provider field and transport adapter are justified; a new queue, scheduler, routing framework, or general migration engine is not needed.

## Investigate the review prompt and the review step

Ryan suspects the observed model differences are prompt-related. That is plausible, not established. His observation matters: first-pass supersession precision was 0.923 for Luna and 0.857 for Haiku, with recall 1.000 for both. Review raised both precision scores to 1.000 but lowered Luna's recall to 0.917. Those are sample results, not a universal quality ranking.

Inspect the exact evidence, prompt, and response for the Luna veto, alongside a false positive the reviewer correctly caught. Also inspect the two entity-merge misses reported by Opus. Check whether the reviewer invents objections, treats uncertainty as contrary evidence, or correctly identifies missing support.

Make a small prompt adjustment if that inspection supports one. A useful review identifies a material problem in the evidence or reasoning; it should be able to affirm a sound judgment. Missing necessary evidence can itself be a material problem. Do not instruct the reviewer to approve by default or override it with a deterministic acceptance rule.

The second call is also a design choice, not an architectural requirement. Compare its useful corrections with the errors it introduces on these concrete cases. A higher first-pass score alone does not justify removing it, and its existing presence does not establish its value. Keep any workflow change confined to the affected judge and explain the evidence for it.

This supersedes the blanket interpretation of "don't tune yet." Targeted prompt fixes are allowed. Matching Haiku's answers, blanket battery reruns, and numeric promotion gates are not the objective. Describe Luna as much cheaper with comparable results in the samples so far; do not promise zero quality difference.

## Completion

Verify each provider with only its own credential: recall, a fresh reflection, and description-refresh submission/settlement. Use scripted transport checks for result ordering, partial failures, usage, and old submitted work after a selector change. A small live batch checks integration; it need not become another model-quality campaign.

Include a proposal resolved autonomously and a recoverable failed job reconsidered without manual requeue. No runtime approval or mandatory user-feedback step is an acceptable completion condition.

Keep `assess`, the existing timeout and fallback, valid empty selections, and the narrow reflection-retry guidance from reply 23. Follow Ryan's existing activation instructions; do not repeat already completed deployment steps. Opus leads. Any subagents remain limited to Opus, Sonnet, or Haiku, at most three active. No external push or unrelated cleanup.
