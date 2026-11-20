# Representations and compression

Compression can fund richer representations. Spend the saved bytes on views that recover different evidence, then measure each view's contribution.

## Multiple spaces have different meanings

| Technique | What changes | Main caution |
| --- | --- | --- |
| Several text views, one encoder | Representation of the same memory | Correlated retrieval evidence; generated text can invent applicability |
| Multiple trained projection heads | The relevance geometry for each task | Needs representative training pairs and versioned indexes |
| Different embedding models | Both semantics and coordinate system | Never average vectors across incompatible spaces |
| Matryoshka prefixes | Resolution within one trained representation | Only truncate models trained or validated for that dimension |
| Token-level multivectors | Granularity within a passage | Larger indexes and more comparisons |
| Role-bound vectors | Explicit compositional structure | Extraction and symbol grounding become bottlenecks |

Renaming identical indexes does not create complementary spaces. Test complementarity by the relevant evidence each view adds beyond the others.

Use rank fusion as the initial combination rule. Calibrate scores separately for each encoder, view, and query population before combining them numerically. Multiple views of one episode never count as multiple witnesses.

One shared encoder with a few learned heads is an attractive longer-term option. A joint objective could separate factual lookup, applicability, and role-sensitive similarity. Training such heads requires negatives that share a topic but differ in the relation that matters.

## Chunking should preserve evidence boundaries

Use several resolutions with exact containment IDs:

- **Raw event:** the full turn or tool invocation and result, retained as the evidence record.
- **Local span:** a claim, decision with its reason, or a coherent tool-result section.
- **Episode:** the surrounding question, actors, and relevant constraints.
- **Summary:** a source-backed account across a session or period.
- **Prototype:** a tentative generalization across episodes, including exceptions.

Begin with 150-400-token local spans as an experimental range. Do not split a decision from its qualification merely to hit a fixed length. Preserve speaker and time boundaries; a copied quote is not the quoting speaker's own assertion.

Overlap helps retrieval but creates duplicates. Track shared source spans so overlap consumes storage without manufacturing corroboration. Large tool payloads need section-aware chunks, with exact positions for later source expansion.

**Late chunking** encodes a longer text before pooling token embeddings into chunk vectors. It can preserve context that isolated chunks lose. It requires token representations and a compatible pooling recipe; the current pooled Ollama endpoint does not provide that facility. [Late Chunking](https://arxiv.org/abs/2409.04701)

Arctic's reference recipe uses CLS pooling. Switching it to mean-pooled chunk tokens would require validation; a compatible mean-pooling encoder is a cleaner initial late-chunking experiment. [Arctic usage](https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0)

Do not equate late chunking with ColBERT. The former produces context-aware chunk vectors; the latter retains token vectors for query-document interaction. [ColBERTv2](https://aclanthology.org/2022.naacl-main.272/) also studies residual compression for those token representations.

Late chunking introduces a temporal trap: encoding an old statement beside its future correction can leak future knowledge into the old vector. Historical replay must restrict the encoder's context to information available then.

## Quantization choices

| Representation | Payload for one 1024-D vector | What to test |
| --- | --- | --- |
| float32 | 4,096 bytes | Reference scores and candidate recall |
| float16 | 2,048 bytes | Numerical loss versus float32 |
| int8 | 1,024 bytes plus scale metadata | Calibration range and outliers |
| 256-D Matryoshka float32 | 1,024 bytes | Whether shortening preserves relevant neighbors |
| 256-D int8 | 256 bytes plus scale metadata | Combined truncation and scalar quantization |
| 256-bit sign code | 32 bytes | Candidate loss before rescoring |
| Product quantization | Depends on code layout | Codebook training, distribution drift, reranking cost |

[Matryoshka Representation Learning](https://arxiv.org/abs/2205.13147) trains useful nested representations. The [Arctic model card](https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0) identifies 256 dimensions as its trained reduced representation. That made 1024 versus 256 a supported starting comparison for the installed model.

Normalize again after truncation. For asymmetric int8 search, keep the query in floating point and score reconstructed document vectors. Per-vector scales and cosine normalization matter; treating every integer array as unit length changes the metric.

Naive sign bits are a cheap candidate generator, but they discard magnitudes and depend on the embedding distribution. [RaBitQ](https://arxiv.org/abs/2405.12497) adds a randomized quantization method and a distance estimator with error analysis. Our sign-bit probe does not implement RaBitQ.

Quantization error and ANN error compound. Measure exhaustive compressed search first, then introduce the approximate index. Retain a higher-precision representation for rescoring if its quality gain earns its storage.

## Storage arithmetic

These are vector payloads in decimal MB, not process memory or database sizes. Each row assumes 100,000 logical memory units after chunking.

| Configuration | Payload MB |
| --- | ---: |
| One 1024-D float32 content vector | 409.60 |
| Content and context, both 1024-D float32 | 819.20 |
| Three 256-D int8 views | 76.80 |
| Three int8 views plus one 1024-D float16 content copy | 281.60 |
| Previous row plus 32 x 128-D int8 token vectors for 10% of units | 322.56 |
| Three 256-bit views plus one 1024-D float16 content copy | 214.40 |

The 322.56 MB configuration becomes 3.2256 GB at one million units. Three chunks per episode multiply the unit count by three. A stored float16 copy supports better rescoring but does not make the compressed representation lossless.

Add source text, summaries, scalar metadata, quantizer tables, IDs, index structures, tombstones, and rebuild headroom. Separate indexes also multiply ANN overhead. The [Faiss reference](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes) documents payload and index overhead by family.

Reproduce the arithmetic with [capacity.py](experiments/capacity.py). It also computes candidate model sizes. No measured latency follows from these byte counts.

## Retrieval under a fixed budget

A proposed starting budget is 32 candidates per active view, at most 96 unique candidates, then 24 text pairs for optional reranking. These are experiment settings.

Use source-family caps and diversity selection before packing. A summary and its own source compete for tokens unless both are needed for qualification. Reserve a small route for rare evidence so learned popularity cannot suppress every unfamiliar item.

Exact identifiers deserve a separate test. A dense-only design can encode the identifier in its content and verify equality after retrieval. An optional exact lookup or sparse-vector leg may fix candidate misses, but changes the retrieval contract and must appear as a separate baseline.

Open intentions need a bounded exact due-date scan. Similarity cannot guarantee that a deadline surfaces on time. This is an explicit scheduling mechanism beside vector discovery.

Forgetting should usually reduce priority or precision before removing evidence. Cold memories can keep compact keys while full payloads stay on disk. A correction changes eligibility immediately, regardless of the old memory's learned utility.
