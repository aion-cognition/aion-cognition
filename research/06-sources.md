# Source notes

Primary sources checked September 27, 2026. Paper results below are authors' evidence, not independently reproduced results. Architectural combinations in this directory are proposals.

| Source | Supported idea | Boundary on the inference |
| --- | --- | --- |
| [Aion whitepaper](../WHITEPAPER.md), August 2026 draft | Behavioral goals, three loops, graph mechanisms, proposed engrams | Explicitly not a comparative benchmark |
| [Matryoshka Representation Learning](https://arxiv.org/abs/2205.13147v4), 2022, revised 2024 | Train useful nested embedding dimensions | Does not make arbitrary vector truncation safe |
| [Arctic Embed 2.0 model card](https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0), released 2024 | 1024-D model with a trained 256-D representation and compression support | Published retrieval results are not Aion results; our runtime conversion is separately identified |
| [ColBERTv2](https://aclanthology.org/2022.naacl-main.272/), 2022 | Token-level interaction and compressed multivector retrieval | Does not solve source validity, contradiction, or temporal updates |
| [Late Chunking](https://arxiv.org/html/2409.04701v3), 2024, revised 2025 | Pool chunks after contextual token encoding | Needs token outputs and compatible pooling; not implemented in the local probe |
| [RaBitQ](https://arxiv.org/abs/2405.12497), 2024 | Randomized vector quantization with analyzed distance-estimation error | Not equivalent to taking signs of raw embedding coordinates |
| [Faiss index reference](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes) | Exact/approximate index families and storage formulas | Library index formulas omit application payloads and serving overhead |
| [BGE-M3](https://arxiv.org/html/2402.03216v1), 2024 | Dense, sparse, and multivector retrieval capabilities | A pooled embedding API may expose only the dense capability |
| [RAPTOR](https://arxiv.org/abs/2401.18059), 2024 | Recursive summaries and retrieval at different abstraction levels | Tree-structured document retrieval does not establish a graph-free temporal memory system |
| [Hopfield Networks is All You Need](https://arxiv.org/abs/2008.02217v3), 2020, revised 2021 | Associative pattern retrieval and an attention-related update | Mathematical capacity conditions do not establish useful capacity for Aion's correlated memories |
| [Vector Symbolic Architectures survey, part I](https://arxiv.org/abs/2111.06077v2), 2021, revised 2023 | Binding and bundling as structured vector operations | A survey of mechanisms, not a demonstration of this proposed agent memory |
| [Titans](https://arxiv.org/abs/2501.00663), 2024 submission, 2025 identifier | Neural memory that adapts at test time | Sequence-model architecture; not a standalone local memory service |
| [MiniLM cross-encoder model card](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2) | Compact query-passage relevance scoring | No claim that relevance scores verify facts |
| [GLiNER](https://arxiv.org/abs/2311.08526), 2023 | Open-type entity extraction with a bidirectional model | Does not establish entity identity, temporal validity, or correct causal interpretation |
| [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B), 2025 | 0.6B embedding model; output dimensions from 32 to 1024 | Candidate model only; not downloaded or timed here |
| [LongMemEval](https://arxiv.org/abs/2410.10813v2), 2024, revised 2025 | Memory tests including updates, temporal reasoning, and abstention | Needs additional source-lineage, isolation, and operational cases |
| [LoCoMo](https://arxiv.org/abs/2402.17753), 2024 | Extended conversational memory evaluation | Dialogue construction and scoring differ from a coding agent's work |

## Recent work that changes the comparison

[Lightweight LLM Agent Memory with Small Language Models](https://arxiv.org/html/2604.07798v1), April 2026, separates online control, candidate selection, writing, and offline consolidation. Its appendix retains a long-term graph. Borrowing its small-model decomposition does not support calling the whole system vector-only.

[Learning What to Remember](https://arxiv.org/abs/2606.12945v2), June 2026, studies a learned memory value function. It explicitly identifies leakage when retention decisions are scored against held-out future questions. That warning directly informs the chronological evaluation plan.

[Storage Is Not Memory](https://arxiv.org/abs/2605.04897), May 2026, proposes retrieval over verbatim events in SQLite without a vector index. It is a useful counterexample to assuming that vector sophistication is the only simplification worth evaluating. Its reported benchmark advantages were not audited here.

The whitepaper's [HeLa-Mem](https://arxiv.org/abs/2604.16839) and [CogniFold](https://arxiv.org/abs/2605.13438) references resolve to work on graph-based memory and ongoing memory organization. They support retaining a graph baseline. This review does not repeat the whitepaper's broader novelty claims as verified facts.

## Evidence levels in these notes

**Inspected:** whitepaper text, linked implementation files, source abstracts/cards, and selected full method sections.

**Executed:** local embeddings on synthetic fixtures, exact numerical scoring, simulated vector compression, and payload arithmetic.

**Proposed:** graph-free consolidation, trained routing, situation prototypes, VSA integration, associative learning, and migration machinery.

**Unresolved:** performance on actual Aion history, hardware-specific serving budgets, whether local view extraction is accurate enough, and whether any candidate exceeds G.

## Follow-up sources for learned coordination

| Source | Contribution to the follow-up | Limit |
| --- | --- | --- |
| [Multi-View Document Representation Learning](https://aclanthology.org/2022.acl-long.414/), 2022 | Learned document views and a loss intended to prevent view collapse | Does not supply source-aware memory coordination |
| [INSTRUCTOR](https://arxiv.org/abs/2212.09741), 2022 | Instruction-conditioned embeddings | Task instructions do not guarantee independent or useful spaces |
| [Set Transformer](https://arxiv.org/abs/1810.00825), 2018 | Attention over sets of inputs | Candidate architecture for an unordered evidence set, not an evaluated Aion component |
| [EDDI](https://arxiv.org/abs/1809.11142), 2018 | Selecting valuable missing information | Active feature acquisition differs from memory retrieval; the transfer is a proposal |
| [Self-RAG](https://arxiv.org/abs/2310.11511), 2023 | Learned retrieval and critique inside an LM | Reported 7B/13B evaluations do not establish 1-4B behavior |
| [SELF-multi-RAG](https://arxiv.org/abs/2409.15515), 2024 | Conversational rewriting and retrieval control | Different tasks and system budget from a local personal memory |
| [Reflexion](https://arxiv.org/abs/2303.11366), 2023 | Adaptation through verbal feedback without weight updates | Useful comparison to actual parameter adaptation |
| [LLM2Vec](https://arxiv.org/abs/2404.05961), 2024 | Adapt decoder LMs into text encoders | Does not imply raw generative hidden states are already suitable retrieval vectors |
| [SEAL](https://arxiv.org/html/2506.10943v2), 2025 | Learn to propose training data and update directives through downstream evaluation | Reports sequential forgetting and expensive nested training |
| [LoRA](https://arxiv.org/abs/2106.09685), 2021 | Low-rank parameter adaptation | Base weights and activations still require memory |
| [QLoRA](https://arxiv.org/abs/2305.14314), 2023 | Adapter training with a quantized frozen base | Paper hardware and throughput are not local Mac measurements |
| [MLX-LM LoRA guide](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/LORA.md) | Official local language-model training path | Runtime/model support must be verified for the selected checkpoint |
| [Statistical analysis of model collapse](https://arxiv.org/abs/2404.05090), 2024 | Conditions affecting recursive training on generated data | Not a blanket result against every synthetic-data mixture |
| [Ollama chat API](https://docs.ollama.com/api/chat) | Structured outputs, runtime options, and inference timing fields used in the probe | Syntactically constrained output can still be wrong or incomplete |
| [Qwen3-1.7B model card](https://huggingface.co/Qwen/Qwen3-1.7B) | Candidate model and its inference modes | Probe identifies the installed GGUF artifact separately by digest |

Initial follow-up evidence: tiny gates were trained locally on simulated score channels; installed language models were run on synthetic evidence-selection tasks.

## Local adapter and controller execution

The [MLX Qwen3-1.7B conversion](https://huggingface.co/mlx-community/Qwen3-1.7B-4bit) supplied the quantized training base. Its exact revision is pinned in the experiment. The [MLX-LM training source](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/lora.py) and installed 0.31.3 implementation supplied the adapter-training path.

The [adapter trial](12-local-adapter-trial.md) executed local language-model fine-tuning. The [recall prototype](13-bounded-recall-prototype.md) executed model-directed operations over synthetic source records. These are local measurements, not results attributed to the cited papers. No recursive training policy has been trained or executed.
