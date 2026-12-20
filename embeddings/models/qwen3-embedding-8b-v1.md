# `Axiomorph-Qwen3-Embedding-8B-v1` (`7.57B` Drop-In Quality Tune-Up, Apache-2.0, `32K` Context, MRL)

[← Back to Embeddings Track Dashboard](../README.md)

**Organization:** `axiomorph-research`  
**Weights:** [`axiomorph-research/Axiomorph-Qwen3-Embedding-8B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Embedding-8B-v1) *(Apache-2.0, `7,567,295,488` parameters, `4,096-d` MRL `256`–`4,096`, `32,768` max tokens, `bfloat16` `safetensors`, `trust_remote_code=False`, rev `a46e582f2d`)*  
**Base Model:** [`Qwen/Qwen3-Embedding-8B`](https://huggingface.co/Qwen/Qwen3-Embedding-8B) *(Apache-2.0, `7.57B`)*  
**Full 41-Task Ledger:** [`mteb_eng_v2_qwen3_embedding_8b_v1_summary.json`](../mteb_eng_v2_qwen3_embedding_8b_v1_summary.json)  
**Contact:** `feedback@axiomorph-research.org` · `evals@axiomorph-research.org`

## Official 41/41 `MTEB(eng, v2)` Category Breakdown (`mteb 2.28.6`, `bfloat16`, `32,768` Context)

Inherits [`Qwen/Qwen3-Embedding-8B`](https://huggingface.co/Qwen/Qwen3-Embedding-8B)'s declared upstream training datasets (`T2Retrieval`, `DuRetrieval`, `MMarcoReranking`, `CMedQAv2-reranking`, `NQ`, `MSMARCO`, `HotpotQA`, `FEVER`, `MrTidyRetrieval`, `MIRACLRetrieval`, `CodeSearchNet`); post-processing used strictly non-MTEB public text with no MTEB benchmark exposure.

| Official Category | Tasks | **`Axiomorph-Qwen3-Embedding-8B-v1`** (`mteb 2.28.6`) |
| :--- | :---: | :---: |
| Classification | 8 | `90.39` |
| Clustering | 8 | `58.16` |
| PairClassification | 3 | `88.05` |
| Reranking | 2 | `50.82` |
| Retrieval | 10 | `67.14` |
| STS | 9 | `88.66` |
| Summarization | 1 | `35.59` |
| **Mean (Type)** | **7** | **`68.40`** |
| **Mean (Task)** | **41** | **`74.61`** |

### Same-Environment Paired Comparison (`mteb 2.28.6`, 6 Representative Categories)

| Model (`mteb 2.28.6`, paired) | Mean (6-Cat) | Classification | Clustering | PairCls | Reranking | STS | Summarization |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Qwen/Qwen3-Embedding-8B` *(base)* | `74.23` | `87.17` | `63.11` | `97.49` | `68.96` | `93.54` | `35.10` |
| **`Axiomorph-Qwen3-Embedding-8B-v1`** | **`74.37 (+0.14)`** | **`87.21`** | **`63.54 (+0.43)`** | **`97.60`** | `68.89` | `93.50` | **`35.47 (+0.37)`** |

## Formatting Stability, Matryoshka (`MRL`) & Drop-In Parity

- **Surface-Formatting Invariance (`11` transforms × `192` passages):** Outperforms stock `Qwen/Qwen3-Embedding-8B` on **`11/11` top-1 accuracy** (**`99.95%`** vs. `99.67%`; `100.0%` on 10/11 transforms), **`11/11` margin wins** (`0.2467` vs. `0.2412`), and **`10/11` cosine stability** (`0.9748` vs. `0.9700`).
- **Matryoshka (`MRL`) Compatibility:** Preserves full truncation compatibility across `256`, `512`, `1,024`, `2,048`, and `4,096` dimensions (`>= 0.9958` mean cosine fidelity to the base model across all 5 dimensions).
- **Drop-In Verification:** `0` NaN/Inf (`bfloat16` unit-norm outputs), bit-exact tokenizer parity (`0` mismatches), standard `SentenceTransformer` compatibility (`trust_remote_code=False`), and wall-clock throughput parity (`361.1 ms` vs. `357.3 ms` per 32-document batch).
