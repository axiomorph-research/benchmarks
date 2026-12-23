# Cross-Encoder Rerankers — Public Evaluation Track

[← Back to Axiomorph Research Benchmarks Dashboard](../README.md)

**Organization:** `axiomorph-research`  
**Evaluation Protocol:** Same-environment paired evaluation across **100% of the official test splits** (`28,410` query–document pairs) on `AskUbuntuDupQuestions` (`MTEB(eng, v2)`, `361` queries), `BEIR SciFact` (`300` queries), `BEIR NFCorpus` (`323` queries), and `BEIR TREC-COVID` (`50` queries) in both `bfloat16` and simulated `4-bit` affine group quantization (`group_size=64`).

## Released Models

| Model | Params | Base Model | License | `bfloat16` Mean `nDCG@10` / `Global AP` | `4-bit affine g64` Mean `nDCG@10` / `Global AP` | Report |
|---|---:|---|---:|---:|---:|---|
| [`Axiomorph-Qwen3-Reranker-4B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1) | `4.02B` | `Qwen/Qwen3-Reranker-4B` | Apache-2.0 | **61.77 / 67.01** *(vs. 61.88 / 66.48)* | **61.21 / 66.23** *(vs. 61.19 / 65.83)* | [4B Report](models/qwen3-reranker-4b-v1.md) |
| [`Axiomorph-Qwen3-Reranker-4B-v1-MLX-4bit`](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1-MLX-4bit) | `4.02B` (`2.11 GiB` MLX) | `Axiomorph-Qwen3-Reranker-4B-v1` | Apache-2.0 | — *(4-bit Apple Silicon MLX)* | **61.21 / 66.23** *(vs. 61.19 / 65.83)* | [4B Report](models/qwen3-reranker-4b-v1.md) |
| [`Axiomorph-Qwen3-Reranker-0.6B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-0.6B-v1) | `0.60B` | `Qwen/Qwen3-Reranker-0.6B` | Apache-2.0 | **59.70 / 63.50** *(vs. 59.59 / 63.39)* | **58.44 / 61.12** *(vs. 58.12 / 60.81)* | [0.6B Report](models/qwen3-reranker-0p6b-v1.md) |

Machine-readable ledger: [`qwen3_reranker_mteb_beir_summary.json`](qwen3_reranker_mteb_beir_summary.json).
