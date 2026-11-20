# Language models at the center

**A small language model is a strong candidate to coordinate Aion's memory.** It can interpret a task, form retrieval hypotheses, inspect exceptions, and decide what evidence is missing. The vector spaces become tools it learns to use.

Subsequent [prototype results](13-bounded-recall-prototype.md) favor an LM assessor with fixed multi-view retrieval over the untuned controller tested here. The controller remains a training proposal, not the strongest measured configuration.

Ryan explicitly asked that language models remain part of the core exploration. The earlier feature-based models isolate one mechanism; they do not establish the best complete architecture. This design gives language models substantial responsibility and a direct path to local specialization.

## A coordinated set of language-model roles

| Role | Responsibility | Output |
| --- | --- | --- |
| Interpreter | Identify the question's entities, time view, intent, and unresolved conditions | A compact task specification and initial retrieval requests |
| Investigator | Compare the evidence returned by different spaces and choose a useful next operation | A bounded search, source expansion, relationship lookup, or stop action |
| Assessor | Read candidate passages in context and distinguish relevance from support | Selected source IDs, support categories, and unresolved conflicts |
| Consolidator | Turn experience into usable memory views and tentative generalizations | Source-backed claims, applicability descriptions, and exceptions |
| Learning proposer | Turn repeated failures into candidate training examples and update recipes | A source-linked training proposal for the fixed evaluator |

These roles can start as prompts to one base model. That establishes whether decomposition helps before attributing anything to specialization. Then compare role-specific adapters and independently fine-tuned small models.

A role separation does not require a separate always-resident model for every role. Shared base weights with adapters may reduce memory use, subject to runtime support and measured switching cost. Separate checkpoints are another option when interference dominates.

The evidence assessor should operate from the query and source text without seeing the investigator's preferred answer. That reduces one source of anchoring. Shared training data and base weights still make their errors dependent.

## The connection to vector spaces

The LM does not need to understand arbitrary floating-point coordinates. Give it a compact evidence packet:

```json
{
  "query": "Which approval rule applies now?",
  "candidates": [
    {
      "id": "m17",
      "text": "The March change replaced the January rule.",
      "retrieval": {"topic_rank": 2, "relation_rank": 1},
      "source_family": "episode-9",
      "recorded_at": "2026-03-10",
      "status": "attributed_statement"
    }
  ],
  "unresolved": ["whether the exception applies"],
  "available_actions": ["load_source", "follow_supersession", "stop"]
}
```

Fields are illustrative protocol proposals. Exact metadata comes from the record system; model-generated interpretations have separate labels.

The interpreter can ask different questions of the same memory:

- Content space: "identity provider migration recovery."
- Situation space: "irreversible change with an untested recovery dependency."
- Procedure space: "lessons from rehearsing rollback and restoration."
- Relation space: "what failed because its prerequisite was missing."

An investigator reads the returned evidence and chooses whether to expand a source or search another space. It can reconcile language-level details that a scalar similarity feature never retained.

A more ambitious variant feeds vector features through learned projectors into the LM's hidden space. This requires training the interface and versioning it with the encoders. Printing thousands of floats into a prompt is not an equivalent design.

Language models can also produce the spaces. [LLM2Vec](https://arxiv.org/abs/2404.05961) studies adapting decoder models into text encoders. That offers a research path to related generative and retrieval specialists, although compatible training and separate evaluation are still required.

Start with readable evidence packets because their errors can be inspected. Test learned latent inputs only when packet construction or context length becomes a measured bottleneck.

## The LM can direct convergence

Maintain a short state containing the task, supported candidates, unresolved constraints, and actions already attempted. Limit the LM to a fixed action schema. The host executes the requested operation and returns exact results.

For a contradictory pair, the useful action might be loading the original source. For an analogy, it might be searching for a counterexample. For an incident identifier, it might be an exact lookup.

The small model can learn these choices from successful traces. The final output is a supported memory pack with short explanations, rather than an unbounded conversation among models.

[Self-RAG](https://arxiv.org/abs/2310.11511) demonstrates learned retrieval and critique behavior in a language model. Its evaluated models were 7B and 13B, so it does not establish that the same behavior works at 1-4B. [SELF-multi-RAG](https://arxiv.org/abs/2409.15515) adds conversational query rewriting and retrieval control as relevant design precedents.

Explicit review notes are also a useful baseline. [Reflexion](https://arxiv.org/abs/2303.11366) studies improvement through verbal feedback without weight updates. Compare that cheaper adaptation against local fine-tuning instead of assuming every lesson belongs in parameters.

## Train complementary language-model skills

| Specialist | Local tuning examples | Test beyond the training pattern |
| --- | --- | --- |
| Interpreter | Queries paired with useful space requests and exact constraints | Unseen wording, mixed intents, and changed project names |
| Investigator | Evidence state paired with the best bounded next action | A missing fact requiring a different operation from the familiar one |
| Assessor | Source passages paired with support labels and selected IDs | Role reversals, hypothetical statements, and later corrections |
| Consolidator | Episodes paired with faithful views and rejected overgeneralizations | Tool results and exceptions outside the training templates |
| Learning proposer | Failure profiles paired with update recipes that later helped | Different error classes and a finite update budget |

Use supervised fine-tuning first. For actions, train on successful tool traces with bounded calls and observed results. For assessment, train the source decision and evidence IDs; long generated reasoning is not required as a training target.

Randomize candidate order and remap temporary candidate IDs during training. A model that learns to select slot two or a familiar literal ID has not learned relevance. Keep source families and their synthetic variants in the same split.

Preference optimization can compare two proposed search plans or memory packs. Prefer source-supported gains and observed outcomes over a model's stylistic preference. A polished explanation is not evidence of a better retrieval action.

Distill difficult traces from the strongest available teacher into local specialists, then test against human-reviewed or mechanically checkable cases. Let hard cases remain unresolved when the local specialist cannot establish support.

The [local training design](09-local-self-improvement.md) applies to these language-model roles. Its outer loop can learn which failure cases the interpreter or assessor should train on next. That is a direct form of improving the system's learning process.

## Architectures to compare

| Architecture | Strength to test | Cost or failure to measure |
| --- | --- | --- |
| One small LM with several prompts | Simple deployment; language-level interpretation in every role | Role interference and repeated inference |
| Shared base with specialist adapters | Different local skills without duplicating all base weights | Switching cost, adapter support, and shared errors |
| Independent small LMs | Different capacity and tuning for different jobs | More resident weights and harder coordination |
| LM controller plus discriminative assessors | Expressive planning with cheap repeated judgments | Errors passed between unlike models |
| Discriminative controller plus LM specialists | Cheap routine path with rich interpretation when needed | The gate might fail to invoke the LM when necessary |

My leading full-system prototype is an **LM controller with source-aware assessment**, backed by several retrieval spaces and exact evidence operations. Keep a head-based controller as the lower-cost comparison. Let measured quality determine how much coordination can later be distilled.

For discovery, a somewhat slower system that solves the difficult cases is useful. It generates training traces for smaller components. Optimizing away its language reasoning before measuring the gain would remove the evidence needed to decide whether that reasoning is worth keeping.

## Local experiment

The installed `qwen3:1.7b` and `qwen3:4b-instruct-2507-q4_K_M` are available candidates for a first assessment probe. The [Qwen3-1.7B model card](https://huggingface.co/Qwen/Qwen3-1.7B) documents thinking and non-thinking behavior; this probe uses non-thinking mode.

The [probe script](experiments/lm_evidence_probe.py) gives each model the same content-only top-five candidates from the first experiment. It tests source selection under natural and reversed candidate order. No gold labels are sent to the model.

This isolates whether language interpretation can repair the earlier ranking errors. It does not yet test query planning, multiple independently trained models, or local language-model fine-tuning. Results are recorded in [the experiment notes](10-multispace-experiment.md).
