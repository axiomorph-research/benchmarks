# `Axiomorph-BGE-Base-99M-v1` (`99.15M` Total / `75.71M` Active, MIT)

[← Back to Embeddings Track Dashboard](../README.md)

**Organization:** `axiomorph-research`  
**Weights:** [`axiomorph-research/Axiomorph-BGE-Base-99M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-BGE-Base-99M-v1) *(MIT, `99,153,600` params, `768-d`, `512` max tokens, `safetensors`, `trust_remote_code=False`)*  
**Base Model:** [`BAAI/bge-base-en-v1.5`](https://huggingface.co/BAAI/bge-base-en-v1.5) *(MIT, `109.48M`)*  
**Official MTEB Submissions:** [`embeddings-benchmark/mteb#6274`](https://github.com/embeddings-benchmark/mteb/pull/6274) *(**merged**)* · [`embeddings-benchmark/results#922`](https://github.com/embeddings-benchmark/results/pull/922) *(**merged**)*  
**Full 41-Task Ledger:** [`mteb_eng_v2_sub100m_summary.json`](../mteb_eng_v2_sub100m_summary.json)  
**Contact:** `evals@axiomorph-research.org`

## Official 41/41 `MTEB(eng, v2)` Category Breakdown (Same Harness)

| Official Category | Tasks | **`Axiomorph-BGE-Base-99M-v1`** | `BAAI/bge-base-en-v1.5` | Delta |
| :--- | :---: | :---: | :---: | :---: |
| **Mean (Task)** | **41** | **`64.95`** | `65.27` | **`-0.32` (`99.51%`)** |
| **Mean (Type)** | **7** | **`60.57`** | `60.89` | **`-0.32` (`99.47%`)** |
| Classification | 8 | **`78.03`** | `77.73` | **`+0.30`** |
| Clustering | 8 | `47.38` | `47.93` | `-0.55` |
| PairClassification | 3 | `86.28` | `86.57` | `-0.29` |
| Reranking | 2 | **`46.80`** | `46.78` | **`+0.02`** |
| Retrieval | 10 | `53.78` | `54.83` | `-1.05` |
| STS | 9 | **`82.22`** | `82.10` | **`+0.12`** |
| Summarization | 1 | `29.52` | `30.31` | `-0.79` |

## Quickstart Usage

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("axiomorph-research/Axiomorph-BGE-Base-99M-v1")
q_emb = model.encode(["What is the capital of France?"], prompt_name="query", normalize_embeddings=True)
d_emb = model.encode(["Paris is the capital and largest city of France."], normalize_embeddings=True)
```
