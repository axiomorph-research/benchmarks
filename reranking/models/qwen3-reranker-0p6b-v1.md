# `Axiomorph-Qwen3-Reranker-0.6B-v1` (`0.60B`, Apache-2.0, `32K` Context)

[← Back to Cross-Encoder Rerankers Dashboard](../README.md)

- **Hugging Face:** [`axiomorph-research/Axiomorph-Qwen3-Reranker-0.6B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-0.6B-v1) (`rev 0cd90f5cf1`)
- **Base Model:** [`Qwen/Qwen3-Reranker-0.6B`](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) (`trust_remote_code=False`, `bfloat16` `safetensors`)
- **Flagship Sibling:** [`axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Reranker-4B-v1)

## Paired 4-Task Official `MTEB(eng, v2)` + `BEIR` Results (`28,410` Pairs)

### `bfloat16`

| Model (`bfloat16`) | `AskUbuntu` (`nDCG@10` / `MAP`) | `SciFact` (`nDCG@10` / `GAP`) | `NFCorpus` (`nDCG@10` / `GAP`) | `TREC-COVID` (`nDCG@10` / `GAP`) | **4-Task Mean `nDCG@10` / `Global AP`** |
|---|---:|---:|---:|---:|---:|
| `Qwen/Qwen3-Reranker-0.6B` (base) | 70.61 / 65.03 | 73.58 / 63.71 | 34.05 / 50.84 | 60.11 / 84.80 | 59.59 / 63.39 |
| **`Axiomorph-Qwen3-Reranker-0.6B-v1`** | 70.36 / 64.88 | **73.82 / 65.36** | 33.92 / **51.30** | **60.70** / 83.87 | **59.70 (+0.11) / 63.50 (+0.11)** |

### `4-bit` Affine Group Quantization (`group_size=64`)

| Model (`4-bit affine g64`) | `AskUbuntu` (`nDCG@10` / `MAP`) | `SciFact` (`nDCG@10` / `GAP`) | `NFCorpus` (`nDCG@10` / `GAP`) | `TREC-COVID` (`nDCG@10` / `GAP`) | **4-Task Mean `nDCG@10` / `Global AP`** |
|---|---:|---:|---:|---:|---:|
| `Qwen/Qwen3-Reranker-0.6B` (base) | 67.64 / 61.69 | 71.59 / 59.66 | 33.86 / 49.92 | 59.41 / 83.13 | 58.12 / 60.81 |
| **`Axiomorph-Qwen3-Reranker-0.6B-v1`** | **68.55 / 62.72** | **72.94 / 61.78** | **33.97** / 48.96 | 58.29 / 82.48 | **58.44 (+0.32) / 61.12 (+0.31)** |
