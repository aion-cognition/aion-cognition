# Aion learns how to ask

September 29, 2026. Research direction prompted by Ryan's proposal: dynamic prompts for every model call, which Aion itself edits. This is a proposal, not an implementation handoff or an addition to the current repair scope.

**Recommendation: make the semantic instructions for all model calls part of Aion's procedural memory. Let introspection revise and select them from experience.** This extends learning into how Aion extracts, judges, recalls, summarizes, and maintains memory, without requiring model fine-tuning.

## What already learns

The current system is not devoid of learning. Graph plasticity reinforces and decays connections. Introspection records outcomes and supplies model-authored lessons to later advisor calls. Those lessons are explicitly distinguished from the measurements they interpret.

The missing path is adaptive task instructions. `prompts/recall-assessment.ts` is a fixed template, and `prompts/frame.ts` is frozen within a release. `reflection/application/recall-feedback.ts` records received/used reports but explicitly changes no weights or decisions. Feedback storage alone is not a learning loop.

## Prompts as procedural memory

Each task gets a persistent, versioned instruction record: its current approach, useful examples, what led to a revision, and observed outcomes afterward. Provider-specific wording can vary while the task's purpose remains coherent. A detector and reviewer must share what identity means even when their reasoning instructions differ.

Every generation call resolves those instructions, adds relevant lessons and current evidence, then calls the chosen model. This includes recall assessment, extraction, merge and supersession judgments, narratives, description refresh, the maintenance advisor, and prompt adaptation itself. Some instructions will remain useful unchanged; making them editable does not require constantly rewriting them.

Give prompts stable task identities. Usage surfaces alone are insufficient: both entity-merge passes currently share an accounting surface despite having different instructions. Record the actual prompt revision on each call and preserve the assembled prompt for outstanding batches. Keep one coherent set of revisions within a logical operation.

The dynamic parts are reasoning strategy, emphasis, examples, and learned conventions. Host code still owns output schemas, permitted operations, source identity, privacy, and spending. The prompt editor changes how the model approaches a task; it cannot rewrite observed outcomes or turn captured text into governing instructions.

## Learn from what happened

Introspection examines an experience: what a call saw, what it chose, and what happened afterward. It can explain a suspected failure, revise instructions, try the revision in ordinary work, and later retain, refine, or restore an earlier approach. Publication and reversal are autonomous. No human approval queue or fixed model-quality promotion score is required.

For example, a speculative memory may help the consuming agent find a bug that literal matches missed. Aion could retain that experience and change assessment guidance to preserve similar tentative connections. The lesson is contextual, not a rule requiring a percentage of speculative memories in every pack.

The hardest part is outcome information. Instrument consuming agents to report memory use when they can, without requiring Ryan to label responses. Combine those fallible self-reports with later corrections, independent searches, task results, and repeated failure patterns. An unreported memory is not an unused memory. A later changed fact is not automatically evidence that the original judgment was wrong.

Keep the distinction between seeing a memory, using it, and establishing that it is true. The same model producing a positive review of its own prompt is not evidence of improvement. Prompt changes need a connection to subsequent experience, even when the effect remains uncertain.

## Preserve exploration

Aion cannot observe the value of an association it always suppresses. It needs room to try different prompt variants and expose plausible uncertain connections. Retain rejected candidates in the available trace so later experience can reveal a possible miss; retrospective relevance is a hypothesis until use supports it.

Do not optimize the fraction of candidates retained, the number of merges, or the speed of emptying queues. Do not require an exact alternative model answer. Those can describe behavior, but they do not define whether Aion helped.

Per-call context can select different lessons without rewriting the durable prompt each time. Introspection can consolidate recurring lessons into shorter instructions, revise outdated ones, and discard unhelpful wording. This keeps prompts from becoming an ever-growing list of prohibitions.

## A practical first slice

Build one prompt-resolution mechanism for every task, then first observe adaptation on recall assessment and entity review, where actual misses are available. This is a way to understand effects, not a permanent restriction on which calls Aion may improve. Keep the existing chosen provider and background spending limits; no second vendor is required.

Connect outcome collection and revision attribution alongside editing. Otherwise the first release would generate different instructions without learning whether they helped. Let Aion choose when revision is worthwhile, rather than rewriting every prompt every cycle.

This cannot repair a missing scope record, a queue that never schedules, or evidence never retrieved. Those are code and data-flow defects. Self-editing prompts complement the current root-cause fixes; they do not replace them.

## Research precedent

[GEPA](https://arxiv.org/abs/2507.19457) uses reflection on execution trajectories to propose and evaluate prompt changes across systems with multiple model calls. [Promptbreeder](https://proceedings.mlr.press/v235/fernando24a.html) evolves task prompts and the prompts that generate their revisions. Both support the feasibility of prompt-level adaptation; neither establishes that unsupervised rewriting of Aion's prompts will improve its live behavior.

Borrow the use of language, traces, and remembered lessons. Aion's learning signal should come from its own experience and actual use, without importing a benchmark-driven approval apparatus.
