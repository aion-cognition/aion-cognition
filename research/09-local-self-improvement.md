# Local training and recursive improvement

**A useful RSI-style Aion would improve how it learns from experience.** Its first targets should be retrieval choices, representations, and evidence interpretation. Exact experience remains outside model weights.

Here RSI means recursive self-improvement, following the interpretation stated to Ryan. The proposal is a bounded learning system with measured revisions. It makes no claim of open-ended capability growth.

## Three loops at different speeds

| Loop | Changes | Trigger | Evaluation |
| --- | --- | --- | --- |
| Recall | Temporary query state and candidate set | Each request | Whether new evidence resolves the task |
| Adaptation | Ranker, router, projection head, or specialist adapter | Enough new validated examples | Future queries and retention of old abilities |
| Improvement of learning | Training-data selection, recipe choice, or a proposed specialist | Recurring failure pattern and sufficient trial budget | Whether the resulting update outperforms a fixed training recipe |

The third loop gives the design its recursive component. A trained component learns which updates improve other components. Later it can improve its own proposal policy using independently measured update outcomes.

Ordinary fine-tuning uses a fixed update procedure. This architecture makes parts of that procedure learnable. Each additional degree of freedom creates another source of overfitting, so the evaluation population must remain outside the proposal policy's control.

## The closest research precedent

[SEAL](https://arxiv.org/html/2506.10943v2) generates training data and update directives, applies weight updates, then uses downstream performance to train the proposal policy. This supports investigating learned update generation. Its experiments do not establish unattended improvement in a personal memory service.

The same paper reports forgetting across sequential updates and substantial training cost. Its knowledge-incorporation outer loop used hundreds of inner training/evaluation trials per round. We should borrow the decomposition, then test a cheaper local version.

For Aion, the first outer loop could be a contextual bandit choosing among fixed recipes. That is less expensive than reinforcement-learning a language model that freely authors update programs.

## A concrete local update

Suppose replay shows repeated confusion between an earlier hypothesis and a later finding. Preserve the source records and log the failure with the candidate scores and selected actions.

1. Select independent examples of the same error, together with successful older cases.
2. Ask a teacher to propose role/support labels and minimal contrasts, each tied to source spans.
3. Check labels against deterministic source/version facts and review ambiguous judgments.
4. Train a candidate evidence-assessor adapter on the training split.
5. Evaluate future-source examples, old-topic retention, and a sealed promotion set.
6. Publish the adapter only if it passes the predefined quality and cost gates.
7. Record the training recipe, data lineage, and measured gain for the outer scheduler.

The teacher may be the current stronger model, a local model, or reviewed human labels. Teacher independence is imperfect when student and teacher share a base model. Agreement between them is not proof.

Synthetic contrasts such as reversing approver and author roles are training artifacts. They never become memories of events that occurred. Preserve their generated status and their source episode's split assignment.

## A small outer-loop objective

Let `theta` denote a specialist and `phi` the recipe-selection policy:

```text
recipe = proposal_phi(failure_profile, training_archive)
theta_candidate = train(theta, recipe)
reward = quality_on_independent_queries(theta_candidate)
         - quality_on_independent_queries(theta)
         - retention_penalty
         - compute_cost
```

The policy sees aggregate trial results, not the sealed evaluation questions or answers. Retain a final test population that is never used to select updates. Repeatedly querying a fixed promotion set can overfit it even without exposing its individual examples.

Start with a small recipe menu:

- Train the controller using recent judged failures plus replay.
- Train one projection head with source-disjoint hard negatives.
- Distill a slow pairwise assessor into the compact model.
- Adjust the examples sampled for a specific weak task.
- Make no change when the expected benefit is below cost or evidence is inadequate.

Changing encoder geometry is more expensive than changing a controller. Charge re-embedding and index publication to that recipe's cost. Otherwise the scheduler will appear efficient by ignoring its largest expense.

## Learn durable skills; retrieve changing facts

Useful weight updates include recognizing attribution, matching situations, interpreting recurring task language, and estimating which source operation will help. These can transfer across episodes.

Directly training "Nimbus needs one reviewer" into the model creates a second, opaque copy of a changing policy. It loses the exact correction and historical-read behavior already available from records. Parametric factual memory remains an experiment, with correction and source-reconstruction costs included.

A learned model can propose that two situations match. The pack still cites concrete episodes and marks the proposed analogy. A personal preference inferred by a model remains inferred until the record supports a stronger status.

## Local feasibility

The inspected host reports an Apple M4 Pro and 24 GiB of unified memory. This supports investigating small local adapters, but does not establish throughput or a safe resident-model budget. Other applications and Aion share that memory.

| Training target | Initial experiment | Main resource cost |
| --- | --- | --- |
| Router/ranker | Thousands to hundreds of thousands of parameters | Cached features and labeled examples |
| Task projection heads | Four paired 1024-to-128 linear projections | About 1.05M parameters, plus index rebuilds |
| Compact pair encoder | Adapter or selected-layer tuning | Token activations and training examples |
| Local 1-3B consolidator | Low-rank adapter over a quantized base | Base weights, activations, optimizer state, and evaluation calls |
| Learned recipe generator | Distillation first; optional later policy learning | Many candidate update/evaluation runs |

Four paired projections means separate query and document matrices for each space: `4 * 2 * 1024 * 128 = 1,048,576` weights. Biases, optimizer state, and stored vectors are additional.

[LoRA](https://arxiv.org/abs/2106.09685) adapts low-rank matrices while freezing base weights. [QLoRA](https://arxiv.org/abs/2305.14314) studies adaptation over a quantized frozen base. Neither makes activations or training evaluation free.

For illustration, a hypothetical 24-layer model with equal 2048-dimensional query/value projections and rank 8 would train 1,572,864 adapter weights. Four float32 copies for weights, gradients, and Adam moments require about 25.2 MB. Base weights and activations dominate beyond that calculation; this is not a specification of the installed models.

[MLX-LM's official guide](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/LORA.md) documents local LoRA/QLoRA, gradient accumulation, and checkpointing. Its text-generation training path does not automatically train an arbitrary embedding model or pair encoder. Use a compatible training stack for each component.

The installed Ollama GGUF models are inference assets. A training run needs an explicitly supported base checkpoint, matching tokenizer, adapter targets, and a tested serving path. Do not assume an Ollama model name is a drop-in MLX training checkpoint.

A first language-model trial should use short bounded examples, batch size one, rank 8 or 16, and one candidate adapter at a time. These are starting settings, not a measured optimum. Record peak unified memory and foreground latency during the trial.

## Prevent a self-confirming training loop

Ground updates in external experience or independently checked outcomes. A model's prior answer, repeated by its summarizer, does not acquire a second label.

Preserve raw observations and a fixed replay reservoir. Include rare topics, explicit corrections, unresolved cases, and episodes the current retriever misses. Train on both successful and failed outcomes.

The [statistical analysis of recursive synthetic training](https://arxiv.org/abs/2404.05090) studies conditions under which generated-data feedback can lose coverage. It is a reason to test retention and data provenance, not a claim that every use of synthetic data must fail.

An initial data mixture could use half recent validated cases and half stratified replay, with synthetic variants tracked separately. Treat the ratio as a sweep parameter. Do not let many generated paraphrases outweigh one independent observation by count alone.

Policy changes can invalidate old labels. A previous current-policy answer may become historically correct but presently wrong. Keep the query's time view with its training label.

## Promotion is part of the learning mechanism

Every candidate release needs a manifest containing base model, adapter, feature schema, index-space versions, data lineage, and evaluated query ranges. A router update may publish without re-embedding; a document encoder update requires compatible vectors.

Evaluate at least:

- Source-supported answer quality and useful evidence per token.
- Performance on old tasks, rare cases, and known contradictions.
- Correct abstention and interpretation of historical questions.
- Latency, memory, training duration, and reindex cost.

Use the current model as the comparison, and keep an unchanged reference to detect slow accumulated regression. Several individually accepted updates can still drift away from the original behavior.

Rollback restores a compatible model-and-index bundle. If a training source is retracted or removed, trace its descendants and affected checkpoints. Deleting a vector does not remove information absorbed into model weights.

## The recursive step worth testing first

Start by letting Aion choose **which examples and hard negatives a fixed trainer should learn from**. That places adaptation effort where current experience shows a gap. Compare it against uniform replay and manually stratified replay at equal compute.

Next let it choose among a few validated training recipes. Only after those choices beat fixed policies should it propose new specialist heads or generate training instructions more freely. Each stage tests an additional degree of self-improvement without assuming the next one works.
