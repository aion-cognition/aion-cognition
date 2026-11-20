# A small learned core

The smallest learned component is a utility ranker over existing features. It isolates adaptive ranking at low cost. The follow-up [LM-centered architecture](11-language-model-core.md) also evaluates language models as coordinators and evidence interpreters.

## Components by responsibility

| Component | Candidate | Role | Main limitation |
| --- | --- | --- | --- |
| Rank and admission | Logistic model or 32-64-1 MLP | Predict usefulness and abstention from bounded features | Requires calibrated labels; cannot rescue evidence never retrieved |
| Retrieval routing | Small query classifier or 256-64-5 gate | Allocate effort across views and query types | A routing error can starve the right index |
| Personal relevance | Low-rank residual adapter | Adapt query vectors to recurring tasks | Can distort a previously useful space |
| Pairwise relevance | [MiniLM cross-encoder](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2) | Rerank a short list using query and passage together | Search relevance is not factual verification |
| Entity extraction | [GLiNER](https://arxiv.org/abs/2311.08526) family | Find source spans and typed mentions | Names alone do not establish identity or truth |
| Unified representations | [BGE-M3](https://arxiv.org/abs/2402.03216) | Dense, sparse, and multivector outputs from one model family | Runtime must expose the required outputs |
| Alternative embeddings | [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | Instruction-sensitive embedding candidate | Larger runtime than a tiny control model |
| Claim interpretation | Task-tuned classifier or small generative model | Nominate contradiction, attribution, or applicability | Needs domain-specific evaluation and source checking |

Model names are candidates, not measured deployment recommendations. The first representation probe exercised only the installed Arctic embedder. Follow-up [experiments](10-multispace-experiment.md) trained tiny gates and exercised local language models; the subsequent [adapter trial](12-local-adapter-trial.md) updated language-model adapter weights.

## Parameter budgets

The following calculations include weights and biases where shown, not inference buffers or optimizer state:

- A `32 -> 64 -> 1` ranker has 2,177 parameters: 8,708 bytes in float32.
- A `256 -> 64 -> 5` router has 16,773 parameters: 67,092 bytes in float32.
- A rank-16 residual adapter over 1024-D vectors has 32,768 parameters: 131,072 bytes in float32.
- A 0.6-billion-parameter model requires about 1.2 GB for float16 weights or 300 MB for ideal packed 4-bit weights.

The last estimate excludes scales, activations, runtime allocations, and any cache. Weight quantization support and quality must be checked for the actual embedding runtime. Vector quantization and model-weight quantization are different experiments.

The tiny ranker reuses an existing encoder; its small size does not eliminate embedding cost. A shared encoder with several heads may reduce duplicated model loads. Loading several independent encoders could erase the storage savings from compressed vectors.

## Train on evidence usefulness

Candidate features include per-view similarity, score margins, memory type, source age, independent source count, prior usefulness, and token cost. Missing features need explicit markers. Do not encode uncertain provenance as zero reliability and silently discard it.

Labels should distinguish:

- A memory was retrieved or displayed.
- The caller acknowledged receipt.
- The caller reported using it.
- An independent check showed that it supported a correct answer or decision.
- A reviewer identified it as misleading, stale, or irrelevant.

Only the last two directly assess correctness. Reported use is weak supervision. Aion already records several of these events, but a model trained from them needs labels beyond exposure.

Use chronological training, validation, and test windows. Keep all descendants of a source episode in the same split. A summary of a training event must not enter the test set as independent evidence.

Mine hard negatives among retrieved candidates: same person with a different role, an obsolete rule, or an unconfirmed hypothesis. Unretrieved memories and ignored suggestions are not automatic negative examples.

Track the probability with which experimental candidates were offered if collecting randomized exposure. Use shadow evaluation before changing live packs. A small, bounded exploration route can later reduce selection bias without overriding evidence checks.

## Cold start and updates

Start with deterministic rank fusion and calibrated relevance thresholds. Training a personal model immediately from a handful of sessions invites overfitting. Compare learning curves at 200, 1,000, and 5,000 judged query-candidate pairs; these are planned sample sizes.

Use offline minibatch updates first. Save the training manifest, encoder version, feature schema, and previous model for each checkpoint. Evaluate old topics and rare memories before publishing a new model.

Retain examples of corrected beliefs in replay, with their historical status. Otherwise the controller can learn to avoid their topic entirely. Rollback must restore both weights and matching feature definitions.

The controller never changes hard scope filters, source authorship, version intervals, or confirmation state. A contradiction classifier nominates a pair for examination. It does not decide which statement becomes current from a score alone.

## Models inside consolidation

Small models could select source spans, classify memory types, or draft applicability descriptions. Keep exact copied evidence beside every generated view. Measure false implication and lost-qualification rates separately from extraction F1.

Escalate uncertain interpretations to the existing stronger consolidation model or retain the raw episode with an unresolved state. Raw memory remains searchable while enrichment is pending.

The 2026 [LightMem paper](https://arxiv.org/html/2604.07798v1) studies separate small models for control, selection, and writing. Its offline long-term store still uses a graph. It supports testing specialized roles, not claiming that a fully vector-only memory already matches Aion.

A learned maintenance policy is a later option. Begin with exact coverage and stale-index checks. Learning which repair to schedule cannot compensate for a missing correctness invariant.
