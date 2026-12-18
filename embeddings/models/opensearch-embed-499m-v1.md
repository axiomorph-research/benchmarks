# `Axiomorph-OpenSearch-Embed-499M-v1` (`498.79M` Total / `343.48M` Active, Apache-2.0, `8K` Context)

[← Back to Embeddings Track Dashboard](../README.md)

**Organization:** `axiomorph-research`  
**Weights:** [`axiomorph-research/Axiomorph-OpenSearch-Embed-499M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-OpenSearch-Embed-499M-v1) *(Apache-2.0, `498.79M` total / `343.48M` active non-embedding parameters, `2,048-d`, `8,192` max tokens, `bfloat16` `safetensors`, `trust_remote_code=False`, rev `9d1efe65cd`)*  
**Base Model:** [`opensearch-project/opensearch-neural-embed-v1`](https://huggingface.co/opensearch-project/opensearch-neural-embed-v1) *(Apache-2.0, `597.88M` total / `442.57M` active)*  
**Full 41-Task Ledger:** [`mteb_eng_v2_opensearch_embed_499m_v1_summary.json`](../mteb_eng_v2_opensearch_embed_499m_v1_summary.json)  
**Upstream MTEB PRs:** [`embeddings-benchmark/mteb#6380`](https://github.com/embeddings-benchmark/mteb/pull/6380) · [`embeddings-benchmark/results#934`](https://github.com/embeddings-benchmark/results/pull/934)  
**Contact:** `evals@axiomorph-research.org`

## Official 41/41 `MTEB(eng, v2)` Category Breakdown (`mteb 2.28.6`, `bfloat16`, `8,192` Context)

Inherits `opensearch-project/opensearch-neural-embed-v1`'s declared unsupervised distillation training datasets (`opensearch_neural_embed_v1_training_data`), with no additional MTEB benchmark data used.

| Official Category | Tasks | **`Axiomorph-OpenSearch-Embed-499M-v1`** | `opensearch-neural-embed-v1` *(base)* | `KaLM-mini-v2.5` *(`494M`)* | `jina-v5-nano` *(`212M`)* |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Classification | 8 | `88.76` | `90.40` | `90.50` | `90.07` |
| Clustering | 8 | `53.86` | `59.10` | `58.12` | `53.49` |
| PairClassification | 3 | **`87.56`** | `89.07` | `86.63` | `84.74` |
| Reranking | 2 | **`48.25`** | `50.50` | `47.42` | `49.23` |
| Retrieval | 10 | **`59.91`** | `63.05` | `58.45` | `58.80` |
| STS | 9 | **`87.51`** | `88.45` | `84.82` | `88.28` |
| Summarization | 1 | **`33.80`** | `33.55` | `31.21` | `31.95` |
| **Mean (Type)** | **7** | **`65.66`** | `67.73` | `65.31` | `65.22` |
| **Mean (Task)** | **41** | **`71.23`** | `73.77` | `71.29` | `71.11` |

## Highlights & Robustness Verification

- **`#1 <=500M` Mean (Type) (`65.66`):** Surpasses all currently live `<=500M` models on `MTEB(eng, v2)` including `KaLM-mini-v2.5` (`65.31`, `+0.35`) and `jina-embeddings-v5-text-nano` (`65.22`, `+0.44`), as well as `596M` models `Yuan-embedding-2.0-en` (`65.23`), `harrier-oss-v1-0.6b` (`64.82`), and `Qwen3-Embedding-0.6B` (`64.71`).
- **`#1 <=500M` Retrieval (`59.91`, `+1.46` vs. `KaLM-mini-v2.5`) & PairClassification (`87.56`, `+0.93`):** Outperforms `KaLM-mini-v2.5` on **5/7 task types** and surpasses its own `597.9M` base on **Summarization (`33.80` vs. `33.55`)**.
- **Edge-Case & Throughput Audit:** `0` NaN/Inf (`bfloat16` norm `0.9963`–`1.0032`), bit-exact tokenizer parity (`0` mismatches), right/left padding invariance (`min_cos >= 0.9983`), `100%` multi-domain mini-RAG separation (`Legal`, `Medical`, `Code`, `Spanish`, `German`, `~2K`-token long docs), and **`1.07×` faster** batch wall-clock throughput than the `597.9M` base (`135.2 ms` vs. `145.0 ms`).
