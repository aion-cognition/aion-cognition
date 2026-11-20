# Aion architecture research

Started September 27, 2026. Status updated October 1, 2026.

The [aion-local cleanup](29-cleanup-execution.md) is implemented, merged locally, and deployed as `f213008b`: runtime bug fixes, the code/test and documentation/comment sweeps, and one CLI for native and Docker installations with either generation provider. The [working record](29-cleanup-record.md) records verification and deployment; the [CLI record](29-cli-progress.md) gives the command flow and focused checks. Nothing was pushed or reset.

The preserved live store still has the known missing evidence records on its legacy Aion node. Reflections that encounter that node apply other stages but cannot finish entity deduplication. Fresh creation is fixed and tested; historical repair was outside this cleanup and remains for the planned reset or a separate repair decision.

A [capture-gap finding](30-capture-gaps-workflow-session.md) from October 1 shows a hook flush getting stuck once a session's tool buffer passes the reflection request cap. A long workflow session lost most of its capture that way, silently. Bounded batches and a visible failure are proposed; nothing is implemented.

The graph-free architecture below remains research. Aion-local still uses its graph, with raw-query retrieval and model assessment. [Self-editing prompts](28-self-editing-prompts.md) are a separate proposed learning mechanism and are outside the current cleanup.

**The proposed direction replaces semantic graph retrieval with multiple vector spaces over exact local records.** A language model assesses recalled evidence. Reflection and introspection remain separate processes, with capable background inference for semantic work and local software for routine maintenance.

The more ambitious direction is memory that learns **when a lesson is useful**, then retrieves prior situations by their constraints and outcomes. That would extend the whitepaper beyond recurring graph activation patterns. Whether it improves real work remains unmeasured.

Start with the [plain-language architecture report](14-architecture-synthesis.md) and [high-level PRD](15-high-level-prd.md). They converge on multiple vector spaces, a bounded model-assisted recall path, and capable background reflection and semantic introspection.

Notes 18 through 27 record the aion-local implementation plan, handoff, and subsequent provider and evidence decisions. The earlier campaign was cancelled. The [whitepaper audit](20-agentic-plan-adversarial-review.md) and [current cleanup scope](29-cleanup-execution.md) supersede earlier requirements for semantic promotion gates or human approval. Earlier proposals and measurements remain as history; their acceptance tables are not current build instructions.

The executed [local adapter trial](12-local-adapter-trial.md) and [bounded recall prototype](13-bounded-recall-prototype.md) support that direction and describe its limits. Earlier notes retain the alternatives and the reasoning behind the experiments.

The supporting notes are:

| Note | Purpose |
| --- | --- |
| [Goals and reassessment](01-goals.md) | Separate required behavior from graph-specific mechanisms; record the implementation inspected |
| [Representations and compression](03-representations.md) | Multiple spaces, chunk boundaries, quantization, storage calculations |
| [A small learned core](04-learned-core.md) | Models, training signals, cold start, rollback, and resource costs |
| [Evaluation plan](05-evaluation.md) | Baselines, ablations, acceptance gates, and the prototype sequence |
| [Sources](06-sources.md) | Primary sources, their relevance, and limits on what they establish |
| [Local probe](07-local-probe.md) | Executed experiment, reproducible commands, failures, and interpretation |
| [Multiple models](08-multiple-models.md) | Complementary spaces, learned coordination, and evidence acquisition |
| [Local self-improvement](09-local-self-improvement.md) | Local adapters and a learned training loop, including its evaluation boundary |
| [Follow-up experiments](10-multispace-experiment.md) | Trained toy gates and actual local language-model evidence selection |
| [Language models at the center](11-language-model-core.md) | LM coordination, specialist adapters, and language-based convergence |
| [Local adapter trial](12-local-adapter-trial.md) | Actual QLoRA training, held-out gains, role regression, and limited transfer |
| [Bounded recall prototype](13-bounded-recall-prototype.md) | Executed multi-view search and LM tool control compared with fixed retrieval |
| [Architecture synthesis](14-architecture-synthesis.md) | Plain-language report, reflection and introspection design, and the local/hosted division |
| [High-level PRD](15-high-level-prd.md) | Product scope, requirements, acceptance gates, and migration |
| [PRD review against the whitepaper](16-prd-whitepaper-review.md) | Preserved capabilities, missing adaptive behavior, and proposed requirements |
| [Aion-local follow-ups](17-aion-local-followups.md) | Recovered build queue, proposed cue-versus-assessment comparison, and shared-prefix caching |
| [Revised aion-local plan](18-aion-local-next-phase-plan.md) | Raw-query recall with model assessment, GPT-6 Luna adapter/plumbing, independent build/GDS work, and narrow reflection follow-up |
| [Opus 5.5 handoff](19-agentic-completion-plan.md) | Short execution scope; the prior Fable campaign is cancelled and must not resume |
| [Whitepaper audit](20-agentic-plan-adversarial-review.md) | Restore model judgment and learning through use; remove the old campaign's gates and process expansion |
| [Inference cost options](21-inference-cost-options.md) | Haiku/OpenAI cost research, cache limits, batching and Flex tradeoffs, and measured application usage at the time |
| [Opus working note](22-opus-working-note.md) | Implementation mapping and findings from the revised plan |
| [Implementation status](23-opus-status-for-astra.md) and [reply](23-opus-status-for-astra.reply.md) | Provider integration questions and guidance |
| [Single-provider follow-up](24-single-provider-follow-up.md) and [status](25-opus-note24-status.md) | Provider choice, prompts, and the implementation state at that point |
| [Entity evidence budget](26-entity-evidence-budget.md) and [reply](26-entity-evidence-budget.reply.md) | Bounded evidence reads and the decision to defer a substrate reset |
| [Post-deploy findings](27-post-deploy-findings.md) and [reply](27-post-deploy-findings.reply.md) | Soak findings and the decision to fix producers rather than repair historical data |
| [Self-editing prompts](28-self-editing-prompts.md) | Proposed autonomous prompt learning, recorded for later exploration |
| [Cleanup execution](29-cleanup-execution.md) and [working record](29-cleanup-record.md) | Active scope, ownership, actual fixes, verification, and deployment |
| [CLI work](29-cli-progress.md) and [Astra review](29-astra-review.md) | Unified command usage, independent findings, and focused validation |
| [Capture gaps in a workflow session](30-capture-gaps-workflow-session.md) | A stuck hook flush past the reflection request cap, uncaptured structured subagent returns, silent truncation, and proposed fixes |

Earlier research branches:

| Candidate | Recommendation | Main uncertainty |
| --- | --- | --- |
| A. Several views of each memory | Build the smallest baseline | Can the system generate useful views without invented context? |
| B. Learned retrieval controller | Add after A has evaluation data | Does feedback generalize beyond frequently served memories? |
| C. Situation prototypes and replay | Best exploratory extension | Can pattern completion preserve exceptions and provenance? |
| D. Vector-symbolic role memory | Bounded research branch | Does role binding help natural language after extraction errors? |
| E. Neural associative memory | Separate high-risk branch | Can adaptation remain auditable and correctable? |

Here, **vector retrieval** means that vectors discover semantic candidates. Exact records still carry source text, identities, time, and permissions. A system containing only lossy numeric arrays cannot provide Aion's exact evidence contract; that stricter interpretation gets its own analysis.

The local probe used the installed Arctic embedding model on 32 synthetic memories and 13 queries. Full vectors and 256-dimensional int8 vectors each placed relevant evidence first on 9 of 11 answerable queries. Separate content and usage views reached 10 of 11 with raw queries, then fell to 9 with the query prefix. Every method still ranked the obsolete release rule first for the current-policy question.

Subsequent work trained 52-parameter gates, exercised local language models, and ran an actual 1.7B QLoRA adapter. The adapter improved strict template-test results from 15/72 to 43/72, but lost role-identification accuracy and changed transfer results only from 8/26 to 9/26.

The revised retrieval prototype scored 11/12 with fixed two-view retrieval plus a 4B assessor, versus 7/12 with an LM-directed tool loop. These are small synthetic experiments. No full Aion comparison, scale benchmark, production migration, or autonomous recursive trainer has run.

The proposed graph-free build needs a record and index foundation, a qualified reflection path, and bounded model-assisted recall. Evaluate the complete system against aion-local before expanding specialist training or adaptive control. The research prototypes have not yet established reflection quality or longitudinal equivalence.
