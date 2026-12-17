# `Axiomorph-EmbeddingGemma2-99M-v1` (`99.04M` Active Text / `233.25M` Text Total, Apache-2.0, Multimodal, `8K` Context)

[← Back to Embeddings Track Dashboard](../README.md)

**Organization:** `axiomorph-research`  
**Weights:** [`axiomorph-research/Axiomorph-EmbeddingGemma2-99M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-EmbeddingGemma2-99M-v1) *(Apache-2.0, `99.04M` active text / `233.25M` text total / `706.62M` full multimodal with intact vision and audio towers, `768-d` Matryoshka, `8,192` max tokens, `bfloat16` `safetensors`, `trust_remote_code=False`, rev `be112168ac`)*  
**Base Model:** [`google/embeddinggemma-2`](https://huggingface.co/google/embeddinggemma-2) *(Apache-2.0, `136.78M` active text / `271.00M` text total)*  
**Full 41-Task Ledger:** [`mteb_eng_v2_embeddinggemma2_99m_v1_summary.json`](../mteb_eng_v2_embeddinggemma2_99m_v1_summary.json)  
**Upstream MTEB PRs:** [`embeddings-benchmark/mteb#6368`](https://github.com/embeddings-benchmark/mteb/pull/6368) · [`embeddings-benchmark/results#932`](https://github.com/embeddings-benchmark/results/pull/932)  
**Contact:** `evals@axiomorph-research.org`

## Official 41/41 `MTEB(eng, v2)` Category Breakdown (`mteb 2.28.6`, `bfloat16`, `8,192` Context)

| Official Category | Tasks | **`Axiomorph-EmbeddingGemma2-99M-v1`** | `google/embeddinggemma-2` *(base)* | `GIST-Embedding-v0` | `F2LLM-v2-160M` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Classification | 8 | `85.09` | `88.82` | `78.16` | `87.13` |
| Clustering | 8 | `48.41` | `51.70` | `48.50` | `52.55` |
| PairClassification | 3 | `84.92` | `86.39` | `86.33` | `82.08` |
| Reranking | 2 | `45.05` | `46.03` | `47.52` | `45.26` |
| Retrieval | 10 | `50.45` | `51.33` | `53.59` | `49.33` |
| STS | 9 | `81.62` | `82.75` | `83.35` | `80.76` |
| Summarization | 1 | **`34.62`** | `35.09` | `32.32` | `28.63` |
| **Mean (Task) / Mean (Type)** | **41 / 7** | **`65.53` / `61.45`** | `67.53` / `63.16` | `65.50` / `61.40` | `65.93` / `60.82` |

- **Strong `<100M`-Active Standing:** Achieves **`61.45` Mean (Type)** (surpassing all currently live `<100M`-active models on `MTEB(eng, v2)`, including `avsolatorio/GIST-Embedding-v0` `61.40` and `codefuse-ai/F2LLM-v2-160M` `60.82`) and **`65.53` Mean (Task)** while remaining multimodal (`text + image + audio + video`, Apache-2.0).
- **High Base Retention (`-27.6%` Active Text Params):** Retains **`97.04%` Mean (Task)** and **`97.30%` Mean (Type)** of the `136.8M`-active base (`98.3%–98.7%` across Retrieval, STS, PairClassification, and Summarization) and outperforms the `136.8M`-active base on **6/41 tasks** (`ClimateFEVERHardNegatives +4.52`, `ArguAna +4.22`, `Touche2020Retrieval.v3 +3.38`, `MindSmallReranking +0.17`, `TweetSentimentExtraction +0.14`, `AmazonCounterfactual +0.06`).

## Multimodal (`MIEB`) & Code Retrieval Checks (Zero-Shot)

- **Multimodal (`MIEB` 5-task suite, mean `67.88`):** `CIFAR100ZeroShot = 72.03` (`95.4%` of base), `STS13VisualSTS = 75.23` (`97.3%` of base), `VidoreTabfquadRetrieval = 84.32` (`92.2%` of base), `FER2013ZeroShot = 59.43`, `OxfordPetsZeroShot = 48.41`.
- **Code Retrieval:** `SyntheticText2SQL = 62.27` (beats the `136.8M`-active base `61.10`), `CosQA = 40.13`.

## Requirements & Quickstart

Requires `transformers >= 5.18.0` and `sentence-transformers >= 6.0.0`.

```python
import torch
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "axiomorph-research/Axiomorph-EmbeddingGemma2-99M-v1",
    model_kwargs={"dtype": torch.bfloat16},
)
model.max_seq_length = 8192

queries = ["task: search result | query: How does Matryoshka representation learning work?"]
docs = ["title: none | text: Matryoshka representation learning trains nested embeddings at multiple dimensions."]

q_emb = model.encode(queries, normalize_embeddings=True)
d_emb = model.encode(docs, normalize_embeddings=True)
print(float((q_emb @ d_emb.T)[0, 0]))
```
