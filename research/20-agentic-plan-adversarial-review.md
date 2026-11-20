# Whitepaper audit of the revised plan

Revised September 27, 2026, after Ryan cancelled the Fable implementation campaign. This replaces the earlier adversarial-review program.

**The previous plan over-constrained the work and made a verification apparatus prerequisite to trying the idea.** The correction is to build the recall path, preserve operational correctness, and learn its value through actual use.

## What the paper asks for

| Whitepaper basis | Consequence for this build |
| --- | --- |
| [Section 1.4](../WHITEPAPER.md#14-what-remembering-requires): usefulness is learned; relevance is earned over many recalls | Observe whether recalled context helps real work. Do not substitute a promotion formula for that experience. |
| [Sections 3.1-3.4](../WHITEPAPER.md#3-the-three-concurrent-loops): recall, reflection, and introspection have different jobs | A broad reflection redesign must not hold a small recall change hostage. |
| [Section 5.6](../WHITEPAPER.md#56-context-resonance): memories may be related by situation rather than words | Give the assessor associative context. Unexpected choices are not evidence of failure. |
| [Section 5.8](../WHITEPAPER.md#58-learning-hooks) and [Section 7.4](../WHITEPAPER.md#74-integration-across-the-loops): activity changes future memory | Preserve existing learning signals, reinforcement, and decay. Do not freeze the substrate to satisfy an offline scoring apparatus. |
| [Section 8.7](../WHITEPAPER.md#87-learning): maintenance learns from outcomes | Preserve outcome-based learning. Do not add another layer of static semantic approval rules. |
| [Section 13.1](../WHITEPAPER.md#131-what-this-paper-does-not-claim): comparative benchmarking is not the paper's proof | A small practical trial is legitimate. A synthetic benchmark campaign is not a prerequisite for using the feature. |

The paper also contains deterministic algorithms, thresholds, and bounded operations. Sections 5.9, 8.6, and 12 require resource limits, transactions, idempotency, and failure isolation. Those keep memory functioning. They are not proof of relevance.

Ryan's current instruction resolves the design choice for this phase: the selected model judges usefulness, and actual use informs refinement. Existing computational bounds remain; no new rule should overrule a valid judgment merely because its content is surprising. The provider comparison in [note 21](21-inference-cost-options.md) changes price and capability choices, not that principle.

## What was wrong with the old plan

- Seventeen packets, repeated contract reviews, and per-packet certification made process a major deliverable. The revised plan has one working recall path and three explicit, independent follow-ups.
- Fixed quality, latency, cost-ratio, and model-coverage promotion rules turned observations into permission for the model-driven path to exist. Those promotion rules are removed.
- The 120-case corpus and model adjudication program became substantial work before an assessor existed. They are removed in favor of real examples and ordinary use.
- The mandatory spending framework and general deferred-judgment lifecycle expanded the codebase well beyond the intended change. They are discarded, not carried forward as prerequisites.
- The campaign later added a rule rejecting assessments that classified too many items as irrelevant. That rule was not in the original handoff and was subsequently withdrawn. The revised scope explicitly prohibits that kind of semantic veto.
- Treating every inherited test failure as a build dependency encouraged repository-wide cleanup. The revised scope fixes introduced regressions and reports inherited failures without silently widening the task.

I authored the plan that enabled much of this expansion. The correction applies to the plan itself, not just to the number of agents or review passes.

## Checks that still belong

An assessment must reference real candidate IDs. A selected record must retain its source and temporal meaning. A changed or suppressed source cannot be served as though nothing happened. Failed calls need an honest fallback, and publication must remain crash-safe.

These checks protect the thing being remembered and the system doing the remembering. They do not decide whether a memory is useful. A schema-valid empty answer, broad rejection, or surprising association should be honored.

Focused tests prove the implementation preserves those properties. They do not prove cognitive value. Useful recall is observed in the agent's work, while the substrate continues learning from experience.

The subsequent [battery audit](21-inference-cost-options.md#the-model-battery-warning-is-partly-stale) found documentation drift: `AGENTS.md` still describes score-driven mode selection, while the actual precision tests report those scores and separately pin their defaults. Do not restore that retired policy for a provider switch. Keep ordinary correctness coverage and useful diagnostic examples; abandon blanket requalification as a prerequisite to actual use.

## Remaining practical risks

Raw-query discovery may miss a memory that generated cues found. The assessor cannot select evidence it never receives. Preserve the prior path for comparison and investigate concrete misses.

Any selected model may overlook a useful association or select distracting context. Inspect examples from use and adjust the prompt or retrieval when the cause is understood. Do not respond by inventing a numerical plausibility veto.

Some reflection failures may require more than a narrow repair. Report that honestly and separate the larger work from this build. A clean queue is not evidence that all learning completed.

Ryan has subsequently requested handoff of the revised [plan](18-aion-local-next-phase-plan.md) to Opus 5.5. It starts with focused code-path inspection, not a renewed contract or qualification campaign.
