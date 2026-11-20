# Caching, batching, and inference models

Researched September 27, 2026, local time. This is research and a scope recommendation. Implementation remains paused; no model trial or live provider change was made.

Subsequent instruction: Ryan requested handoff including the Luna adapter and plumbing. Follow [the current handoff](19-agentic-completion-plan.md) for execution status; the research below describes what was checked before implementation.

**Try GPT-6 Luna as the first cheaper alternative to Haiku. Keep foreground recall synchronous. Retain existing batching, but do not redesign reflection to obtain the batch discount. Leave shared-prefix padding out.** Capability on Aion remains to be learned from real work.

## What Aion is spending on

I read the native SQLite usage ledger without changing it. The [aggregate snapshot](inference-cost-snapshot-2026-09-27.json) covers September 20 through 26 UTC, deliberately excluding the September 27 campaign and repair activity.

| Recorded workload | Calls | Estimated Haiku charge |
| --- | ---: | ---: |
| Supersession judgments | 2,082 | $7.43 |
| Entity-merge judgments | 2,084 | $6.69 |
| Recall cue extraction | 98 | $0.17 |
| Batched description refresh | 64 | $0.05 |
| All recorded surfaces | 5,015 | $18.05 |

The two judgment surfaces account for 78.3% of the charge. Changing only the foreground assessor would therefore leave most current spending untouched. There were zero recorded cache writes and zero cache reads.

These are known application usage events, not the full provider invoice or Claude Code orchestration cost. The period includes reflection incidents and retries. It is not a healthy steady-state forecast, and cheaper inference does not fix repeated failed work.

## Haiku caching

Haiku 4.5 requires a cacheable prefix of at least 4,096 tokens. Prefix reuse requires matching content before the breakpoint. Five-minute writes cost 1.25 times ordinary input; one-hour writes cost twice ordinary input; hits cost 0.1 times ordinary input. [Anthropic caching documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

The current request builder marks only the shared Aion frame. Its concise and full forms contain 756 and 1,748 characters, respectively. Both are far below the Haiku floor. A large total request does not help when the repeated prefix is short and the rest differs.

That confirms the earlier conclusion for this shared-prefix idea. Do not pad the frame or concatenate unrelated work merely to reach the minimum.

A different natural reuse pattern could still qualify: a long, unchanged source processed repeatedly by the same task. Different task instructions or schemas before that source break the shared prefix. Revisit only if actual traffic demonstrates such reuse; do not make a cache project out of a hypothetical saving.

Prompt caching reuses input computation, not a saved semantic answer. It preserves model judgment. Caching model decisions indefinitely would be a different design and is outside this proposal.

## Batching

Anthropic Message Batches discounts input and output by 50%. Requests execute independently; most batches finish within an hour, but processing can run to 24 hours and incomplete requests can expire. Those are provider observations and limits, not an interactive latency promise. OpenAI Batch also offers a 50% discount with a 24-hour completion window. [Anthropic Batch](https://platform.claude.com/docs/en/build-with-claude/batch-processing), [OpenAI Batch](https://developers.openai.com/api/docs/guides/batch)

The cache floor does not apply to batch discounts. Small independent calls can benefit. Batch processing is also different from packing unrelated episodes into one model prompt; there is no need to mix their meaning or provenance.

Current aion-local has a durable batch adapter and one production producer: `description_freshness`. Reflection's other generation calls await ordinary responses. The comment that reflection can be batched describes a possible route, not what every stage currently does.

| Work | Fit |
| --- | --- |
| Live recall assessment | Keep synchronous. The caller needs the answer now. |
| Description refresh | Already batched. Preserve it. |
| Independent, delay-tolerant maintenance or old-source backfill | Potential extension through the existing adapter, if the value warrants the delay. |
| Fresh reflection with dependent stages | Not a simple batch toggle. Later stages need earlier results. |
| Proposer followed by a reviewer | Two dependent calls. The second cannot be prepared before the first answer exists. |

The existing adapter already handles result identity and stale input. Keep that mechanism if another independent producer is added. Revalidation after a delay protects the source record; it does not overrule the model's opinion about relevance.

There is a practical latency warning in the local data: 39 applied items in the selected window had a median observed submission-to-settlement time of about 23.6 hours. This includes polling, scheduling, and interruptions; it is not a measurement of Anthropic processing time alone. At the later snapshot, 36 of 109 settled batch rows were discarded rather than applied.

The batch pump competes with other introspection operations and is selected through the existing maintenance policy. Before adding traffic, understand that cadence and the stale-result losses. A nominal token discount is less useful when the answer arrives after its evidence changes.

Batching is not exhausted, but its easy existing use accounts for little of this bill. Batching both expensive judgment surfaces would save about $7.06 on the selected week's token volume, if all those calls could tolerate it. That conditional saving does not justify reviving the cancelled deferred-work architecture.

## OpenAI alternatives

Published direct-API rates in USD per million tokens, using short-context standard pricing:

| Model | Ordinary input | Output | Batch input/output |
| --- | ---: | ---: | ---: |
| Claude Haiku 4.5 | $1.00 | $5.00 | $0.50 / $2.50 |
| GPT-6 Luna | $0.10 | $0.50 | $0.05 / $0.25 |
| GPT-5.6 Luna | $0.20 | $1.20 | $0.10 / $0.60 |
| GPT-5.4 nano | $0.20 | $1.25 | $0.10 / $0.625 |
| GPT-5 nano | $0.05 | $0.40 | $0.025 / $0.20 |

[OpenAI pricing](https://developers.openai.com/api/docs/pricing), [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

GPT-6 Luna is documented for focused, high-volume work and supports Structured Outputs and reasoning effort from `none` upward. It is the first alternative I would try for assessment and the high-volume reflection judgments. Its suitability is an inference from the documented role and API capabilities, not a result measured on Aion. [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna)

Ryan's account access and practical latency on these requests have not been tested. The existing Haiku route remains available while the alternative is assessed through use.

GPT-5 nano provides a lower price floor, but its documentation positions it around summarization and classification and points new cost-sensitive workloads toward a later Luna model. I would not choose it merely to minimize the rate card. [GPT-5 nano](https://developers.openai.com/api/docs/models/gpt-5-nano)

At identical input/output token counts, the selected week's work would cost about $1.81 on ordinary GPT-6 Luna or $1.01 on GPT-5 nano. These are arithmetic illustrations. Tokenization, response lengths, reasoning, retries, cache writes, and model quality can change the actual bill. No monthly saving is claimed.

OpenAI reasoning tokens are billed as output, and an output limit can be consumed before a visible answer appears. Start the latency-sensitive assessor with `none` or a deliberately selected low effort; choose reflection effort from the work it needs. Do not assume the model's default reasoning setting matches Haiku's current behavior. [Reasoning-token accounting](https://developers.openai.com/api/docs/guides/reasoning)

## OpenAI caching and Flex

For GPT-5.6 and later, OpenAI documents a 1,024-token cache minimum, 1.25-times-input cache writes, and 0.1-times-input cache reads. This is more reachable than Haiku's floor, but the shared Aion frame alone is still short. A per-task prefix including its schema may qualify naturally; count actual hits rather than assume them. [OpenAI prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)

The $1.81 illustration assumes ordinary input pricing. If every input token instead incurred Luna's cache-write rate, it would be about $2.17. The published ordinary rates are 90% below Haiku, not a promise that every request's final bill falls by exactly 90%.

Flex is worth separating from Batch. It uses the normal Responses or Chat Completions request with `service_tier: flex`, at batch rates, in exchange for slower processing and occasional unavailable capacity. An unavailable-capacity refusal is not charged. [OpenAI Flex](https://developers.openai.com/api/docs/guides/flex-processing)

That could suit background work without introducing remote batch-job files and polling. It is not a latency guarantee. Aion's shipped reflection stage timeout is 60 seconds and its stale-claim timeout is ten minutes. Flex requests can outlast those assumptions; blindly enabling it could create retries or duplicate work.

Try ordinary Luna first. Consider Flex later only where the existing operation tolerates it without a scheduler redesign. Keep foreground recall on standard processing. Flex and Batch are alternative discounted routes, not two discounts stacked together.

## Small integration, not another framework

An OpenAI model name cannot simply be inserted into `AION_ANTHROPIC_MODEL`: the current client speaks Anthropic's API and prices only its configured Haiku model.

The additional implementation should be one generation adapter behind the existing provider interface, explicit provider/model selection, and correct response/usage accounting. Preserve stage output shapes and the existing spending controls. Two narrative call sites currently equate hosted inference with `provider === anthropic`; recognize OpenAI there so a comparison does not silently use the old local-model prompt scale.

Keep the local Arctic embedder and stored vectors unchanged. No re-embedding, new model router, automatic semantic escalation, new spending ledger, or provider-abstraction project is needed.

Compare a few actual recall and reflection inputs, then learn from ordinary use. Haiku is a reference, not a gold answer. Disagreement can be an improvement. Judge whether the memory helps and whether its interpretation is supported, rather than forcing either model through invented relevance thresholds.

The whitepaper separates fast recall from background consolidation, and describes relevance as learned through use. Cheap standard inference may let more of that useful work happen. Padding prompts, delaying interactive recall for a discount, or replacing judgment with rules would work against that purpose.

## Recommendation for the paused plan

Use the term **model assessment**, with Haiku retained and GPT-6 Luna as the first OpenAI alternative. Include one selectable OpenAI generation adapter in the proposed scope. A short practical comparison should include the expensive judgment surfaces, not just cue extraction.

Keep current description batching. Additional Batch or Flex work remains a separate, small opportunity after ordinary generation works and its actual usefulness is observed. It must not become a prerequisite for the recall change.

No API-model experiment or live model change was performed for this research. The current handoff records Ryan's subsequent execution instruction.

## The model-battery warning is partly stale

The current `AGENTS.md` says precision batteries determine the shipped merge and supersession modes. The actual test implementations have already removed that authority:

| Battery | Current implementation |
| --- | --- |
| [Supersession precision](../../aion-local/packages/mcp/src/gate/supersession-precision.int.test.ts) | Prints the 0.9 comparison; separately asserts the default remains `unanimous`. |
| [Entity-cascade precision](../../aion-local/packages/mcp/src/gate/entity-cascade-precision.int.test.ts) | Prints precision comparisons and pins `unanimous`; still has a minimum judged-sample assertion. |
| [Keyed-close precision](../../aion-local/packages/mcp/src/gate/keyed-close-precision.int.test.ts) | Prints the 0.95 comparison and pins `judge`; it does not choose the mode from the result. |
| [Tier-3 advisor selection](../../aion-local/packages/mcp/src/gate/tier3-advisor-selection.int.test.ts) | Reports agreement and pins `act`. Its old second opinion was removed after vetoing useful recommendations. |

A new model scoring below 0.9 therefore does not automatically flip runtime behavior into propose-mode. Other assertions can still fail. The stale instructions and some knob comments overstate what these measurements currently control.

Keep three concerns separate:

- Software correctness: parsing, usage accounting, source identity, temporal behavior, and idempotent writes. Keep these tests and validate the new adapter.
- Semantic observations: whether a model recognizes a correction, chooses an association, or finds a duplicate. Keep useful examples for diagnosis; do not require a full paid battery or agreement with Haiku before trying the model.
- Embedding calibration: the 0.35/0.33 retrieval floors belong to the Arctic embedding space. Changing generation providers alone does not change that space or justify retuning it.

Whether an old admission floor should exclude a discovered candidate before the new assessor sees it is a separate design question. Examine that boundary during integration. Keeping a finite candidate budget does not require giving an old similarity rule final authority over usefulness.

There are real model-dependent assumptions to inspect. Some narrative sizing checks recognize only Anthropic as hosted inference. Introspection also multiplies model-reported confidence by outcome history and applies a fixed acceptance floor. In a read-only probe of the current acceptance function, the same candidate with no history was downgraded at confidence 0.5 and accepted at 0.9. That proves a reporting-scale dependency, not that either model is better or that OpenAI will report a particular confidence.

The useful work is to find assumptions that distort the new model's behavior, not make it reproduce Haiku's scores. Preserve learning from outcomes; examine a hard confidence veto if actual use shows it suppresses valid work. Do not turn that observation into a wholesale introspection rewrite.

For the switch, correct the stale documentation, keep ordinary correctness checks, and make broad paid model batteries optional diagnostics. Retire assertions that grant model authority through an old score or demand a quota of semantic actions. Do not delete regression coverage for corrupt identities or false updates just because it lives in a file called a battery.
