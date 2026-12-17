# `Axiomorph-Harrier-250M-v1` (`249.85M` Total / `82.08M` Active, MIT, `32K` Context)

[← Back to Embeddings Track Dashboard](../README.md)

**Organization:** `axiomorph-research`  
**Weights:** [`axiomorph-research/Axiomorph-Harrier-250M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Harrier-250M-v1) *(MIT, `249.85M` total / `82.08M` active, `640-d`, `32,768` max tokens, `bfloat16` `safetensors`, `trust_remote_code=False`)*  
**Base Model:** [`microsoft/harrier-oss-v1-270m`](https://huggingface.co/microsoft/harrier-oss-v1-270m) *(MIT, `268.1M` total / `100.3M` active)*  
**Official MTEB Submissions:** [`embeddings-benchmark/mteb#6295`](https://github.com/embeddings-benchmark/mteb/pull/6295) *(**merged**)* · [`embeddings-benchmark/results#926`](https://github.com/embeddings-benchmark/results/pull/926) *(open)*  
**Full 41-Task Ledger:** [`mteb_eng_v2_harrier250m_summary.json`](../mteb_eng_v2_harrier250m_summary.json)  
**Contact:** `evals@axiomorph-research.org`

## Official 41/41 `MTEB(eng, v2)` Category Breakdown (`mteb 2.28.6`, Full `32K` Context)

| Official Category | Tasks | **`Axiomorph-Harrier-250M-v1`** | `harrier-oss-v1-270m` *(base)* | `F2LLM-v2-160M` |
| :--- | :---: | :---: | :---: | :---: |
| Classification | 8 | `83.40` | `86.11` | `87.37` |
| Clustering | 8 | `52.19` | `53.57` | `52.55` |
| PairClassification | 3 | **`83.79`** | `83.44` | `82.08` |
| Reranking | 2 | **`45.59`** | `45.73` | `45.26` |
| Retrieval | 10 | **`54.27`** | `53.90` | `49.33` |
| STS | 9 | **`83.18`** | `83.53` | `80.76` |
| Summarization | 1 | **`32.19`** | `28.31` | `28.63` |
| **Mean (Task) / Mean (Type)** | **41 / 7** | **`67.09` / `62.09`** | `67.77` / `62.09` | `65.97` / `60.85` |

- Retains **`99.0%` Mean (Task)** and **`100.0%` Mean (Type)** of its `268.1M` parent while beating the parent on **3/7 categories** (Retrieval `+0.36`, PairClassification `+0.36`, Summarization `+3.88`).
- Outperforms `codefuse-ai/F2LLM-v2-160M` by **`+1.12` Mean (Task)**, **`+1.24` Mean (Type)**, and **`+4.93` on Retrieval** (`25/41` task wins).
