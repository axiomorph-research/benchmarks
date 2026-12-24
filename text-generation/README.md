# Text Generation (`HumanEval`, `MBPP`, `GSM8K`)

**Organization:** `axiomorph-research`  
**Benchmark Suites:** Official `openai/openai_humaneval` (`164`), `google-research-datasets/mbpp` Sanitized (`257`), and `openai/gsm8k` (`1,319`)  
**Benchmark Hub:** [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks)  
**Contact:** `evals@axiomorph-research.org` · `feedback@axiomorph-research.org`

Standalone open-weight `transformers` checkpoints (`safetensors`, `trust_remote_code=False`) evaluated under paired greedy decoding (`do_sample=False`, `enable_thinking=False`, `max_new_tokens=512`) in both `bfloat16` and simulated 4-bit (`q4_g64`) precision.

---

## 1. Public Releases (`1,740`-Task Paired Evaluation)

| Model | Base Family | Params / `q4_g64` | HumanEval (`bf16` / `q4`) | MBPP Sanitized (`bf16` / `q4`) | GSM8K (`bf16` / `q4`) | Macro (`bf16` / `q4`) | Report & Ledger |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| [**`Axiomorph-Qwen3.5-27B-Text-v1-MLX`**](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-27B-Text-v1-MLX) *(Apache-2.0, Text-Only MLX)* | `Qwen/Qwen3.5-27B` | `27B` / **`12.10 GiB`** | `—` / **`90.24%`** | `—` / **`85.60%`** | `—` / **`92.34%`** | `—` / **`89.39%`** | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-27B-Text-v1-MLX) |
| [**`Axiomorph-Qwen3.5-9B-Text-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1) *(Apache-2.0, Text-Only)* | `Qwen/Qwen3.5-9B` | **`8.95B`** / **`4.69 GB`** | **`82.93%`** / **`80.49%`** | `76.65%` / **`75.49%`** | **`90.45%`** / **`90.60%`** | `83.34%` / **`82.19%`** | [Report](models/qwen35-9b-text-v1.md) · [JSON](qwen35_9b_text_v1_std_benchmarks.json) · [MLX-4bit HF](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit) · Public HF |

*Paired upstream baselines (identical greedy `do_sample=False`, `enable_thinking=False`, `max_new_tokens=512`): `Qwen/Qwen3.5-27B` (`bf16`, `53.8 GB`): `HumanEval` `92.68%`, `MBPP (Sanitized)` `87.55%`, `GSM8K` `91.05%`, Macro `90.43%`; `Qwen/Qwen3.5-9B` (`bf16` / `q4_g64`): `HumanEval` `82.32%` / `79.88%`, `MBPP (Sanitized)` `78.21%` / `75.49%`, `GSM8K` `89.76%` / `89.39%`, Macro `83.43%` / `81.59%`.*

---

## Acknowledgments

- **Alibaba Qwen (`Qwen/Qwen3.5-27B`, `Qwen/Qwen3.5-9B`)** for open Apache-2.0 base weights.
- **OpenAI (`openai/openai_humaneval`, `openai/gsm8k`)** and **Google Research (`google-research-datasets/mbpp`)** for standardized coding and math evaluation splits.

## Citation

```bibtex
@misc{axiomorph_text_generation_2026,
  author    = {Melcher, Dan and {Axiomorph Research}},
  title     = {{Axiomorph Research: Open-Weight Text Generation Checkpoints and Benchmark Ledgers}},
  year      = {2026},
  publisher = {GitHub},
  url       = {https://github.com/axiomorph-research/benchmarks/tree/main/text-generation},
  license   = {Apache-2.0}
}
```

## License & Attribution

- `Axiomorph-Qwen3.5-27B-Text-v1-MLX`: Derived from `Qwen/Qwen3.5-27B` under the **Apache License 2.0**.
- `Axiomorph-Qwen3.5-9B-Text-v1`: Derived from `Qwen/Qwen3.5-9B` under the **Apache License 2.0**.
