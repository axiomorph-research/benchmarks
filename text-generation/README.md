# Text Generation (`ARC-Challenge`, `MMLU`, `HellaSwag`, `HumanEval`, `MBPP`, `GSM8K`)

**Organization:** `axiomorph-research`  
**Benchmark Suites:** Official `allenai/ai2_arc` (`ARC-Challenge`, `1,172`), `cais/mmlu` (`14,042`), `Rowan/hellaswag` (`10,042`), `openai/openai_humaneval` (`164`), `google-research-datasets/mbpp` Sanitized (`257`), and `openai/gsm8k` (`1,319`)  
**Benchmark Hub:** [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks)  
**Contact:** `evals@axiomorph-research.org` · `feedback@axiomorph-research.org`

Standalone open-weight `transformers` and native Apple Silicon `MLX` checkpoints (`safetensors`, `trust_remote_code=False`, zero custom Python files) evaluated under paired deterministic decoding on standard public test splits.

---

## 1. Apple Silicon MLX-3bit Series (6-Benchmark Standard Splits)

Ready-to-run quantized Apple Silicon `MLX` packages (`Apache-2.0` / `MIT`) for [`mlx-lm`](https://github.com/ml-explore/mlx-lm) across `8 GB`, `16 GB`, and `24 GB+` Macs:

| Model | Base Family | Footprint | ARC-C | MMLU | HellaSwag | HumanEval | MBPP | GSM8K | 6-Bench Macro | HF Release |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| [**`Axiomorph-Qwen3-32B-Text-v1-MLX-3bit`**](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-32B-Text-v1-MLX-3bit) | `Qwen/Qwen3-32B` | **`14.23 GiB`** | `58.02%` | `77.66%` | `77.07%` | **`83.54%`** | `78.21%` | **`82.71%`** | **`76.20%`** *(95.8% of BF16)* | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-32B-Text-v1-MLX-3bit) |
| [**`Axiomorph-Mistral-Small-24B-Text-v1-MLX-3bit`**](https://huggingface.co/axiomorph-research/Axiomorph-Mistral-Small-24B-Text-v1-MLX-3bit) | `mistralai/Mistral-Small-24B-Instruct-2501` | **`10.01 GiB`** | `61.95%` | `76.29%` | `80.27%` | **`84.76%`** | `66.54%` | **`83.70%`** | **`75.59%`** *(98.4% of BF16)* | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Mistral-Small-24B-Text-v1-MLX-3bit) |
| [**`Axiomorph-Qwen3-14B-Text-v1-MLX-3bit`**](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-14B-Text-v1-MLX-3bit) | `Qwen/Qwen3-14B` | **`6.49 GiB`** | `59.04%` | `72.27%` | `75.83%` | **`82.32%`** | `75.10%` | **`82.26%`** | **`74.47%`** *(95.8% of BF16)* | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-14B-Text-v1-MLX-3bit) |
| [**`Axiomorph-Phi4-14B-Text-v1-MLX-3bit`**](https://huggingface.co/axiomorph-research/Axiomorph-Phi4-14B-Text-v1-MLX-3bit) | `microsoft/phi-4` | **`6.40 GiB`** | `54.95%` | `74.38%` | `79.34%` | **`81.71%`** | `72.76%` | **`79.61%`** | **`73.79%`** *(98.6% of BF16)* | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Phi4-14B-Text-v1-MLX-3bit) |
| [**`Axiomorph-Qwen3-8B-Text-v2-MLX-3bit`**](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-8B-Text-v2-MLX-3bit) | `Qwen/Qwen3-8B` | **`3.66 GiB`** | `53.58%` | `68.49%` | `69.66%` | **`78.66%`** | `65.37%` | **`84.23%`** | **`70.00%`** *(95.5% of BF16)* | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-8B-Text-v2-MLX-3bit) |
| [**`Axiomorph-Mistral-Nemo-12B-Text-v1-MLX-3bit`**](https://huggingface.co/axiomorph-research/Axiomorph-Mistral-Nemo-12B-Text-v1-MLX-3bit) | `mistralai/Mistral-Nemo-Instruct-2407` | **`5.39 GiB`** | `55.55%` | `62.01%` | `79.50%` | `48.17%` | `52.53%` | **`78.70%`** | **`62.74%`** *(+3.05 pp vs Vanilla 3-bit)* | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Mistral-Nemo-12B-Text-v1-MLX-3bit) |
| [**`Axiomorph-Qwen3-4B-Text-v1-MLX-3bit`**](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-4B-Text-v1-MLX-3bit) | `Qwen/Qwen3-4B` | **`1.80 GiB`** | `46.59%` | `62.52%` | `62.65%` | `70.73%` | `53.31%` | `79.08%` | **`62.48%`** | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-4B-Text-v1-MLX-3bit) |

*Upstream `bfloat16` references on identical splits: `Qwen/Qwen3-32B` (`61.0 GiB`): `79.55%` macro (`ARC-C 60.84%`, `MMLU 79.37%`, `HellaSwag 81.26%`, `HumanEval 88.41%`, `MBPP 83.66%`, `GSM8K 83.78%`); `Mistral-Small-24B` (`43.92 GiB`): `76.86%` macro; `Qwen/Qwen3-14B` (`29.5 GiB`): `77.71%` macro; `microsoft/phi-4` (`27.31 GiB`): `74.82%` macro; `Qwen/Qwen3-8B` (`15.3 GiB`): `73.33%` macro; `Mistral-Nemo-12B` (`22.83 GiB`): `69.28%` macro.*

---

## 2. Qwen3.5 Text-Only Releases (`1,740`-Task Coding & Math Paired Evaluation)

| Model | Base Family | Params / Footprint | HumanEval (`bf16` / `MLX`) | MBPP Sanitized (`bf16` / `MLX`) | GSM8K (`bf16` / `MLX`) | Macro (`bf16` / `MLX`) | Report & Ledger |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| [**`Axiomorph-Qwen3.5-27B-Text-v1-MLX`**](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-27B-Text-v1-MLX) *(Apache-2.0, Text-Only MLX)* | `Qwen/Qwen3.5-27B` | `27B` / **`12.10 GiB`** | `-` / **`90.24%`** | `-` / **`85.60%`** | `-` / **`92.34%`** | `-` / **`89.39%`** | [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-27B-Text-v1-MLX) |
| [**`Axiomorph-Qwen3.5-9B-Text-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1) *(Apache-2.0, Text-Only)* | `Qwen/Qwen3.5-9B` | **`8.95B`** / **`4.69 GB`** | **`82.93%`** / **`80.49%`** | `76.65%` / **`75.49%`** | **`90.45%`** / **`90.60%`** | `83.34%` / **`82.19%`** | [Report](models/qwen35-9b-text-v1.md) · [JSON](qwen35_9b_text_v1_std_benchmarks.json) · [MLX-4bit HF](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit) · [Public HF](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1) |

*Paired upstream baselines (identical greedy `do_sample=False`, `enable_thinking=False`, `max_new_tokens=512`): `Qwen/Qwen3.5-27B` (`bf16`, `53.8 GB`): `HumanEval` `92.68%`, `MBPP (Sanitized)` `87.55%`, `GSM8K` `91.05%`, Macro `90.43%`; `Qwen/Qwen3.5-9B` (`bf16` / `q4_g64`): `HumanEval` `82.32%` / `79.88%`, `MBPP (Sanitized)` `78.21%` / `75.49%`, `GSM8K` `89.76%` / `89.39%`, Macro `83.43%` / `81.59%`.*

---

## Acknowledgments

- **Alibaba Qwen (`Qwen3-32B`, `Qwen3-14B`, `Qwen3-8B`, `Qwen3-4B`, `Qwen3.5-27B`, `Qwen3.5-9B`)** for open Apache-2.0 base weights.
- **Mistral AI (`Mistral-Small-24B-Instruct-2501`, `Mistral-Nemo-Instruct-2407`)** for open Apache-2.0 base weights.
- **Microsoft (`microsoft/phi-4`)** for open MIT base weights.
- **Apple [`mlx-lm`](https://github.com/ml-explore/mlx-lm)** for Apple Silicon MLX runtime support.
- **AllenAI (`ai2_arc`), CAIS (`mmlu`), Rowan Zellers et al. (`hellaswag`), OpenAI (`openai_humaneval`, `gsm8k`), and Google Research (`mbpp`)** for standardized public evaluation splits.

## Citation

```bibtex
@misc{axiomorph_text_generation_2027,
  author    = {Melcher, Dan and {Axiomorph Research}},
  title     = {{Axiomorph Research: Open-Weight Text Generation Checkpoints and Benchmark Ledgers}},
  year      = {2027},
  publisher = {GitHub},
  url       = {https://github.com/axiomorph-research/benchmarks/tree/main/text-generation},
  license   = {Apache-2.0}
}
```

## License & Attribution

- `Axiomorph-Qwen3-{32B,14B,4B}-Text-v1-MLX-3bit` and `Axiomorph-Qwen3-8B-Text-v2-MLX-3bit`: Derived from `Qwen/Qwen3-{32B,14B,8B,4B}` under the **Apache License 2.0**.
- `Axiomorph-Mistral-Small-24B-Text-v1-MLX-3bit` and `Axiomorph-Mistral-Nemo-12B-Text-v1-MLX-3bit`: Derived from `mistralai/Mistral-Small-24B-Instruct-2501` and `mistralai/Mistral-Nemo-Instruct-2407` under the **Apache License 2.0**.
- `Axiomorph-Phi4-14B-Text-v1-MLX-3bit`: Derived from `microsoft/phi-4` under the **MIT License**.
- `Axiomorph-Qwen3.5-27B-Text-v1-MLX`: Derived from `Qwen/Qwen3.5-27B` under the **Apache License 2.0**.
- `Axiomorph-Qwen3.5-9B-Text-v1` and `Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit`: Derived from `Qwen/Qwen3.5-9B` under the **Apache License 2.0**.
