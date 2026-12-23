# `Axiomorph-Qwen3-Reranker-4B-v1` (`4.02B`, Apache-2.0, `32K` Context)

[← Back to Cross-Encoder Rerankers Dashboard](../README.md)

- **Hugging Face:** [`axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1) (`rev 8d471aa2ad`)
- **Apple Silicon MLX Companion (`4-bit`, `2.11 GiB`, `4.50 bits/wt`):** [`axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1-MLX-4bit`](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1-MLX-4bit) (`rev 17446adaca`)
- **Base Model:** [`Qwen/Qwen3-Reranker-4B`](https://huggingface.co/Qwen/Qwen3-Reranker-4B) (`trust_remote_code=False`, `bfloat16` `safetensors`)
- **Two-Stage Stack Pairing:** [`axiomorph-research/Axiomorph-Qwen3-Embedding-8B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Embedding-8B-v1)

## Paired 4-Task Official `MTEB(eng, v2)` + `BEIR` Results (`28,410` Pairs)

### `bfloat16`

| Model (`bfloat16`) | `AskUbuntu` (`nDCG@10` / `MAP`) | `SciFact` (`nDCG@10` / `GAP`) | `NFCorpus` (`nDCG@10` / `GAP`) | `TREC-COVID` (`nDCG@10` / `GAP`) | **4-Task Mean `nDCG@10` / `Global AP`** |
|---|---:|---:|---:|---:|---:|
| `Qwen/Qwen3-Reranker-4B` (base) | 75.92 / 70.25 | 73.98 / 67.52 | 34.39 / 53.61 | 63.21 / 86.55 | 61.88 / 66.48 |
| **`Axiomorph-Qwen3-Reranker-4B-v1`** | **76.58 / 70.68** | **74.55 / 69.48** | **34.40 / 53.73** | 61.55 / 85.72 | **61.77 / 67.01 (+0.53)** |

### `4-bit` Affine Group Quantization (`group_size=64`)

| Model (`4-bit affine g64`) | `AskUbuntu` (`nDCG@10` / `MAP`) | `SciFact` (`nDCG@10` / `GAP`) | `NFCorpus` (`nDCG@10` / `GAP`) | `TREC-COVID` (`nDCG@10` / `GAP`) | **4-Task Mean `nDCG@10` / `Global AP`** |
|---|---:|---:|---:|---:|---:|
| `Qwen/Qwen3-Reranker-4B` (base) | 74.74 / 69.27 | 74.05 / 67.21 | 34.49 / 54.68 | 61.47 / 84.62 | 61.19 / 65.83 |
| **`Axiomorph-Qwen3-Reranker-4B-v1`** | **75.00 / 69.37** | 73.86 / **68.03** | **34.68** / 54.25 | 61.29 / 84.53 | **61.21 (+0.02) / 66.23 (+0.40)** |
