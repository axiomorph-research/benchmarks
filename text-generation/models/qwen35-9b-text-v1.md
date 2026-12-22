# `Axiomorph-Qwen3.5-9B-Text-v1` (`8.95B` Pure-Text `Qwen3_5ForCausalLM`, Apache-2.0)

[← Back to Text Generation Track Dashboard](../README.md)

**Organization:** `axiomorph-research`  
**Weights:** [`axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1) *(Apache-2.0, `8.95B` parameters, `Qwen3_5ForCausalLM`, `model_type: "qwen3_5_text"`, `bfloat16` `safetensors`, `trust_remote_code=False`, rev `346f247044`)*  
**Apple Silicon `MLX` 4-Bit Companion:** [`axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit`](https://huggingface.co/axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit) *(Apache-2.0, `4.69 GB`, `q_bits=4, q_group_size=64`, rev `a03cc5cd56`)*  
**Base Model:** [`Qwen/Qwen3.5-9B`](https://huggingface.co/Qwen/Qwen3.5-9B) *(Apache-2.0)*  
**Full Benchmark Ledger:** [`qwen35_9b_text_v1_std_benchmarks.json`](../qwen35_9b_text_v1_std_benchmarks.json)  
**Contact:** `feedback@axiomorph-research.org` · `evals@axiomorph-research.org`

## Overview

**Axiomorph-Qwen3.5-9B-Text-v1** is a standalone text-only Apache-2.0 derivative of [`Qwen/Qwen3.5-9B`](https://huggingface.co/Qwen/Qwen3.5-9B) (`8.95B` parameters, `vocab_size: 248,320`, `trust_remote_code=False`) sized for local inference on **16 GB consumer hardware** — including **Apple Silicon M4 (16 GB unified memory, Metal / `MLX` 4-bit)** and 8–12 GB desktop GPUs.

## Paired Public Benchmark Evaluation (`1,740` Tasks, `bfloat16` & Simulated `MLX q4_g64`)

Evaluated under identical greedy decoding (`do_sample=False`, `enable_thinking=False`, `max_new_tokens=512`) on full official test splits:

| Benchmark | Split (`N`) | Metric | `Qwen/Qwen3.5-9B` (`bf16` / `q4_g64`) | `Axiomorph-Qwen3.5-9B-Text-v1` (`bf16` / `q4_g64`) |
| :--- | :---: | :---: | :---: | :---: |
| **HumanEval** (`openai/openai_humaneval`) | `test` (`164`) | `pass@1` | `82.32%` / `79.88%` | **`82.93%` / `80.49%`** |
| **MBPP (Sanitized)** (`google-research-datasets/mbpp`) | `sanitized/test` (`257`) | `pass@1` | `78.21%` / `75.49%` | `76.65%` / **`75.49%`** |
| **GSM8K** (`openai/gsm8k`) | `main/test` (`1,319`) | Exact Match | `89.76%` / `89.39%` | **`90.45%` / `90.60%`** |
| **3-Benchmark Macro Average** | **`1,740`** | Mean | `83.43%` / `81.59%` | `83.34%` / **`82.19%`** |

## Hardware & Memory Profile (16 GB Apple Silicon M4 Reference)

*Estimates reflect a 16 GB Apple M4 Mac Mini (`120 GB/s` unified memory bandwidth, `5.5 GB` OS/app reserve, `10.5 GB` zero-swap budget). Actual throughput varies with OS load, prompt length, and runtime version.*

| Configuration | Weights (4-bit `g64`) | KV / State Cache | Total Footprint | Est. Decode Speed | Zero-Swap Fit (16 GB) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Upstream `Qwen/Qwen3.5-9B` (32K KV, MLX4) | `5.06 GB` | `1.04 GB` | `6.10 GB` | `~19.0 tok/s` | Yes |
| **`Axiomorph-Qwen3.5-9B-Text-v1` (32K KV, MLX4)** | **`4.69 GB`** | `1.04 GB` | **`5.73 GB`** | **`~20.5 tok/s`** | **Yes (`4.77 GB` headroom)** |
| **`Axiomorph-Qwen3.5-9B-Text-v1` (64K KV, MLX4)** | **`4.69 GB`** | `2.04 GB` | **`6.73 GB`** | **`~20.5 tok/s`** | **Yes (`3.77 GB` headroom)** |

## Reproduction

### Apple Silicon (`MLX` 4-Bit — `4.69 GB`)

```bash
pip install -U mlx-lm
mlx_lm.generate \
  --model axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1-MLX-4bit \
  --prompt "Write a concise Python implementation of an LRU cache." \
  --max-tokens 384
```

### PyTorch `transformers >= 5.0` (`bfloat16`)

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "axiomorph-research/Axiomorph-Qwen3.5-9B-Text-v1"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, dtype=torch.bfloat16, device_map="auto")

messages = [{"role": "user", "content": "Write a concise Python implementation of an LRU cache."}]
prompt = tokenizer.apply_chat_template(
    messages, tokenize=False, add_generation_prompt=True, enable_thinking=False
)
inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
outputs = model.generate(**inputs, max_new_tokens=384, do_sample=False)
print(tokenizer.decode(outputs[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True))
```

## License & Provenance

- **License:** Apache-2.0 (inherited from `Qwen/Qwen3.5-9B`).
- **Base Model:** [`Qwen/Qwen3.5-9B`](https://huggingface.co/Qwen/Qwen3.5-9B).
