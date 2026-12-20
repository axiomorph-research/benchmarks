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

## Real-World Formatting Invariance, Matryoshka (`MRL`) Isotropy & Robustness

- **Surface-Formatting Invariance (`11` transforms × `192` passages):** Outperforms stock `Qwen/Qwen3-Embedding-8B` on **`11/11` top-1 accuracy** (**`99.95%`** vs. `99.67%`; `100.0%` on 10/11, Markdown headings/bullets **`99.48%`** vs. `96.88%` [`+2.60 pts`]), **`11/11` margin wins** (`0.2467` vs. `0.2412`), and **`10/11` cosine stability** (`0.9748` vs. `0.9700`).
- **Matryoshka (`MRL`, `d=256..4096`) Hubness & Isotropy:** Reduces `k=5` hubness skewness and background off-diagonal cosine crowding across **all 5 Matryoshka dimensions** (`d=256`: `1.823` vs. `1.967`; `d=512`: `2.286` vs. `2.577`; `d=1024`: `2.686` vs. `3.088`; `d=2048`: `2.931` vs. `3.201`; `d=4096`: `2.637` vs. `2.949`, `max_hub@5` `31` vs. `36`) and cuts length-norm Spearman correlation by **`30%`** (`-0.1807` vs. `-0.2579`) while preserving `>= 0.9958` mean (`>= 0.9897` min) cosine fidelity to base.
- **Drop-In Robustness & Verification:** `0` NaN/Inf (`bfloat16` norm `0.9988`–`1.0035`), bit-exact tokenizer parity (`0` mismatches), right/left padding invariance (`min_cos >= 0.9965`), `6/6` multi-domain mini-RAG with wider positive-vs-hard-negative margin (**`0.4032`** vs. `0.3955` base), independent `20/20` hard-negative (`+0.2537` vs. `+0.2461` base) and `7/7` OOD mini-RAG verification, and throughput parity (`361.1 ms` vs. `357.3 ms` per 32-doc batch).
