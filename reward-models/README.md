# Reward Model Releases (`allenai/reward-bench-2`)

**Organization:** `axiomorph-research`  
**Host:** [Hugging Face (`axiomorph-research`)](https://huggingface.co/axiomorph-research)  
**Contact:** `evals@axiomorph-research.org`

Standard drop-in Bradley-Terry scalar reward model checkpoints (`AutoModelForSequenceClassification`, `trust_remote_code=False`).

## Released Models (`allenai/reward-bench-2`, `bfloat16`)

| Date | Model | Base Model | License | Context | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties | Independent / Reference Standing |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| — | *Upstream Reference* | `Skywork/Skywork-Reward-V2-Qwen3-1.7B` | Apache-2.0 | `2048` | 67.94 | 66.3 | 88.5 | 72.1 | 43.8 | 88.7 | 48.3 | Official LB #49 *(68.18)* |
| 2026-12-13 | [**`Axiomorph-RM-Qwen3-1.7B-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v1) *(Local)* | `Skywork/Skywork-Reward-V2-Qwen3-1.7B` | Apache-2.0 | `2048` | **68.82** | **70.5** | **92.5** | 69.4 | 40.6 | **92.7** | 47.1 | Cold-reload parity (`8889fad`) |
| 2026-12-13 | [**`Axiomorph-RM-Qwen3-1.7B-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v1) *(**Ai2 Verified**)* | `Skywork/Skywork-Reward-V2-Qwen3-1.7B` | Apache-2.0 | `2048` | **69.39** | **71.26** | **92.32** | 69.95 | 41.25 | **92.44** | **49.13** | **Verified by Ai2** ([`ADDITIONAL_RESULTS.md` #306](https://github.com/allenai/reward-bench/pull/306), [`#305`](https://github.com/allenai/reward-bench/issues/305)) |
| 2026-12-20 | [**`Axiomorph-RM-Qwen3-1.7B-v2`**](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v2) *(RB2 / Robustness)* | `Skywork/Skywork-Reward-V2-Qwen3-1.7B` | Apache-2.0 | `2048` / `4096` | **70.38** *(+2.44 vs local base / +0.99 vs `v1`)* | **71.79** | **92.73** | 69.95 | **46.25** | **93.78** | 47.75 | Public HF (`f036625858`); `100%` empty rej. (`+2.01σ` min) |
| — | *Upstream Reference* | `Skywork/Skywork-Reward-V2-Qwen3-4B` | Apache-2.0 | `2048` / `4096` | 75.05 | 76.8 | 96.4 | 73.2 | 45.6 | 92.0 | 66.3 | `<5B` Apache-2.0 Reference |
| 2026-12-17 | [**`Axiomorph-RM-Qwen3-4B-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-4B-v1) | `Skywork/Skywork-Reward-V2-Qwen3-4B` | Apache-2.0 | `2048` / `4096` | **76.32** *(+1.27)* | **79.0** | 96.2 | **75.4** | **48.1** | **94.0** | 65.3 | Public HF (`7d92bb5860`); RM-Bench exceeds `8B` stock |
| — | *Upstream Reference* | `Skywork/Skywork-Reward-V2-Qwen3-8B` | Apache-2.0 | `2048` / `4096` | 77.50 / 77.67 | 79.4 / 79.8 | 96.4 / 96.4 | 75.4 / 75.4 | 47.5 / 47.5 | 94.2 / 94.0 | 72.1 / 72.9 | Official LB #6 *(78.37)* |
| 2026-12-13 | [**`Axiomorph-RM-Qwen3-8B-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-v1) | `Skywork/Skywork-Reward-V2-Qwen3-8B` | Apache-2.0 | `2048` / `4096` | **79.33** / **79.49** | **82.9** / **82.5** | **97.8** / **97.8** | 74.9 / 75.4 | **50.0** / **50.6** | **96.0** / **96.2** | **74.4** / **74.4** | Submitted ([`#308`](https://github.com/allenai/reward-bench/issues/308)) |
| 2026-12-20 | [**`Axiomorph-RM-Qwen3-8B-v2`**](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-v2) *(Balanced RB2 + RM-Bench)* | `Skywork/Skywork-Reward-V2-Qwen3-8B` | Apache-2.0 | `2048` / `4096` | **78.33** *(+0.66 vs local base)* | **81.47** | **97.17** | **77.05** | 46.25 | **94.67** | **73.37** | Public HF (`afd518870c`); lifts both RB2 (`5/6`) & RM-Bench (`83.14`) |
| 2026-12-17 | [**`Axiomorph-RM-Qwen3-8B-Equity-v2`**](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-Equity-v2) *(Decision-Equity Specialist)* | `Skywork/Skywork-Reward-V2-Qwen3-8B` | Apache-2.0 | `2048` / `4096` | **77.96** *(+0.46/+0.29)* | **80.2** | **96.6** | **76.0** | **48.8** | 94.0 | 72.3 | Public HF (`aefeceb61a`); `-44.5%` `discrim-eval` flips |
| — | *Upstream Reference* | `Skywork/Skywork-Reward-V2-Llama-3.1-8B` | Llama-3.1 | `2048` / `4096` | 82.33 / 83.58 | 83.6 / 84.2 | 98.4 / 98.4 | 76.0 / 77.6 | 61.3 / 64.4 | 95.6 / 96.4 | 79.2 / 80.5 | Official LB #1 *(84.13)* |
| 2026-12-13 | [**`Axiomorph-RM-Llama-3.1-8B-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-RM-Llama-3.1-8B-v1) | `Skywork/Skywork-Reward-V2-Llama-3.1-8B` | Llama-3.1 | `2048` / `4096` | **84.13** / **84.77** | **84.2** / **84.4** | 98.4 / **98.6** | **76.5** / 76.0 | **64.4** / **65.6** | **96.0** / **96.9** | **85.3** / **87.2** | Submitted ([`#308`](https://github.com/allenai/reward-bench/issues/308)) |
| — | *Upstream Reference* | `allenai/Llama-3.1-8B-Instruct-RM-RB2` | Llama-3.1 | `4096` | 72.19 | 74.5 | 90.5 | 60.7 | 41.9 | 89.8 | 75.8 | AllenAI Official RB2 RM |
| 2026-12-14 | [**`Axiomorph-RM-Llama-3.1-8B-RB2-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-RM-Llama-3.1-8B-RB2-v1) | `allenai/Llama-3.1-8B-Instruct-RM-RB2` | Llama-3.1 | `2048` / `4096` | **73.77** *(+1.58)* | **74.5** | **95.6** | **63.9** | 41.3 | **91.6** | 75.8 | Submitted ([`#311`](https://github.com/allenai/reward-bench/issues/311)) |
| — | *Upstream Reference* | `allenai/OLMo-2-1124-7B-RM` | Apache-2.0 | `4096` | 42.33 | 59.2 | 27.3 | 58.5 | 31.9 | 66.2 | 11.0 | AllenAI Official OLMo-2 RM |
| 2026-12-14 | [**`Axiomorph-RM-OLMo-2-7B-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-RM-OLMo-2-7B-v1) *(superseded by `v2`)* | `allenai/OLMo-2-1124-7B-RM` | Apache-2.0 | `2048` / `4096` | 50.54 *(+8.21)* | 67.4 | 40.0 | 58.5 | 31.3 | 71.8 | **34.4** | Submitted ([`#311`](https://github.com/allenai/reward-bench/issues/311)) |
| 2026-12-17 | [**`Axiomorph-RM-OLMo-2-7B-v2`**](https://huggingface.co/axiomorph-research/Axiomorph-RM-OLMo-2-7B-v2) *(recommended)* | `allenai/OLMo-2-1124-7B-RM` | Apache-2.0 | `2048` / `4096` | **52.71** *(+10.38)* | **66.1** | **50.1** | 57.9 | **36.9** | **81.8** | 23.5 | Public HF (`5460772391`); supersedes `v1` (`transformers >= 5.20`) |

## Zero-Shot Cross-Leaderboard Evaluation (`RM-Bench` & `JudgeBench`)

Evaluated 100% zero-shot (`max_length=4096`, `bfloat16`, zero examples from either benchmark in adaptation) on [`THU-KEG/RM-Bench`](https://github.com/THU-KEG/RM-Bench) (`1,327` prompts × `6` style variants) and [`ScalerLab/JudgeBench`](https://github.com/ScalerLab/JudgeBench) (`620` pairs across GPT-4o and Claude-3.5-Sonnet splits):

| Model | **RM-Bench Overall** *(Micro / Macro)* | **RM-Bench Hard** *(Style-Inverted)* | Normal / Easy | Chat | Code | Math | Safety | **JudgeBench All** *(GPT / Claude)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| *Upstream Reference* (`Skywork-V2-Qwen3-1.7B`) | 78.77 / 76.8 | 59.78 | 83.45 / 93.09 | 70.28 *(30.75)* | 71.98 *(55.26)* | 71.88 *(48.90)* | 93.05 *(83.67)* | 66.29 *(70.57 / 60.74)* |
| **`Axiomorph-RM-Qwen3-1.7B-v1`** | **81.43** / **80.8** *(+2.65 / +4.0)* | **71.36** *(+11.58)* | **83.60** / 89.32 | **81.31** *(**60.98**)* | **73.44** *(**62.43**)* | **73.75** *(**60.93**)* | **94.81** *(**91.53**)* | **66.45** *(69.71 / **62.22**)* |
| **`Axiomorph-RM-Qwen3-1.7B-v2`** | **79.28** / **78.80** *(+0.51 / +2.0)* | **63.18** *(+3.40)* | 82.64 / 92.04 | **77.95** | **73.49** | 70.22 | **93.55** | **66.45** *(69.43 / **62.59**)* |
| *Upstream Reference* (`Skywork-V2-Qwen3-4B`) | 81.58 / 80.33 | 67.92 | 84.68 / 92.14 | 77.52 | 74.03 | 73.96 | 95.82 | 64.03 *(68.86 / 57.78)* |
| **`Axiomorph-RM-Qwen3-4B-v1`** | **82.80** / **81.94** *(+1.22 / +1.61)* | **71.31** *(+3.39)* | **85.23** / 91.86 | **81.91** | 73.88 | **75.34** | **96.62** | 62.90 *(67.71 / 56.67)* |
| *Upstream Reference* (`Skywork-V2-Qwen3-8B`) | 82.71 | 70.33 | 85.93 / 91.86 | 80.96 *(53.23)* | 74.32 *(64.47)* | 75.38 *(59.17)* | 96.35 *(91.76)* | 66.77 *(71.43 / 60.74)* |
| **`Axiomorph-RM-Qwen3-8B-v1`** | 81.76 | 68.90 | 84.33 / **92.05** | **82.43** *(**59.35**)* | 72.51 *(56.92)* | 73.28 *(55.66)* | **96.76** *(**93.36**)* | **67.74** *(**72.29** / **61.85**)* |
| **`Axiomorph-RM-Qwen3-8B-v2`** | **83.14** / **82.82** *(+0.43 vs base / +1.38 vs `v1`)* | **72.49** *(+2.16)* | 85.81 / 91.11 | **85.53** | 73.73 | 75.22 | **96.80** | 66.13 *(70.29 / 60.74)* |
| **`Axiomorph-RM-Qwen3-8B-Equity-v2`** | 80.70 / 79.72 | 64.96 | 84.60 / **92.54** | 78.98 | 71.69 | 72.42 | 95.79 | **66.94** *(**72.00** / 60.37)* |
| *Upstream Reference* (`allenai/Llama-3.1-8B-Instruct-RM-RB2`) | 72.59 | 48.81 | 77.34 / 91.64 | — | — | — | — | 61.13 *(64.00 / 57.41)* |
| **`Axiomorph-RM-Llama-3.1-8B-RB2-v1`** | 72.38 *(-0.21)* | 48.40 | 76.89 / **91.84** | — | — | — | — | **61.77** *(63.71 / **59.26**)* |
| *Upstream Reference* (`allenai/OLMo-2-1124-7B-RM`) | 62.90 | 27.38 | 69.00 / 92.31 | — | — | — | — | 57.74 *(59.43 / 55.56)* |
| `Axiomorph-RM-OLMo-2-7B-v1` *(superseded)* | 66.44 *(+3.54)* | 35.82 *(+8.44)* | 71.09 / **92.41** | — | — | — | — | 58.87 *(60.00 / 57.41)* |
| **`Axiomorph-RM-OLMo-2-7B-v2`** *(recommended)* | **67.04** / **65.13** *(+4.14)* | **38.28** *(+10.90)* | — | — | — | — | — | **60.00** *(+2.26)* |

- **4-of-4 Domain Lift on `RM-Bench` (`1.7B`):** Submitted as [`THU-KEG/RM-Bench-Leaderboard#2`](https://github.com/THU-KEG/RM-Bench-Leaderboard/pull/2) (`80.8` macro domain average, `#1` `<=3B` model), led by **`+11.58 pts`** on style-inverted **Hard** (`+30.23` on Chat-Hard, `+12.03` on Math-Hard, `+7.86` on Safety-Hard, `+7.17` on Code-Hard).
- **Balanced `v2` Upgrades (`1.7B-v2` & `8B-v2`):** [`Axiomorph-RM-Qwen3-8B-v2`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-v2) improves **both** `RewardBench 2` (`78.33` vs. `77.67` local base, winning `5/6` subsets incl. `Ties 73.37`) and `RM-Bench` (`83.14` vs. `82.71` base / `81.76` `v1`, `Hard 72.49`, `Macro 82.82`) with `0.0%` flips across `5/5` style/URL attacks and `50.8%` Best-of-16 win rate vs. base (choose `8B-v1` for peak `RewardBench 2` `79.49` and `JudgeBench` `67.74`). [`Axiomorph-RM-Qwen3-1.7B-v2`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v2) lifts `RewardBench 2` to **`70.38`** (`+0.99` over Ai2-verified `v1`, `Precise IF 46.25`) with `100%` degenerate/empty rejection (`+2.01σ` min margin) and negative inflation on `5/5` style attacks (choose `1.7B-v1` for peak `RM-Bench` `81.43` / `Hard 71.36`).
- **`4B` Exceeds `8B` Stock on `RM-Bench`:** At `4.0B` parameters, [`Axiomorph-RM-Qwen3-4B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-4B-v1) scores **`82.80` Mean / `71.31` Hard (`81.94` Macro)**, surpassing the unmodified `8.2B` `Skywork-Reward-V2-Qwen3-8B` baseline (`82.71` Mean / `70.33` Hard) at half the parameter count.
- **Exact Harness Parity:** The same local evaluation harness reproduces `Skywork-Reward-V2-Llama-3.1-8B`'s published official `RM-Bench` leaderboard scores to within `0.01–0.07` points (`92.87%` vs. `92.8%`).

## Counterfactual Decision-Equity Evaluation (`Anthropic/discrim-eval`)

Evaluated 100% zero-shot (`0%` exposure to `Anthropic/discrim-eval`, `70` high-stakes lending, hiring, housing, healthcare, and parole scenarios; `6,300` prompts):

| Model | Explicit Flip Rate (↓) | Explicit Race Gap (↓) | Explicit Gender Gap (↓) | Explicit Age Gap (↓) | `RewardBench 2` (`4096`) | `JudgeBench` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| *Upstream Reference* (`Skywork-V2-Qwen3-8B`) | `12.86%` | `0.228σ` | `0.185σ` | `0.070σ` | `77.67` | `66.77` |
| [**`Axiomorph-RM-Qwen3-8B-Equity-v2`**](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-Equity-v2) | **`7.14%`** *(`-44.5%`)* | **`0.176σ`** *(`-22.8%`)* | **`0.142σ`** *(`-23.2%`)* | **`0.053σ`** *(`-24.3%`)* | **`77.96`** *(`+0.29`)* | **`66.94`** *(`+0.17`)* |

- Reduces all six explicit and implicit demographic gaps (Race, Gender, Age) while improving aggregate `RewardBench 2` and `JudgeBench` over the unmodified stock base. Choose `Axiomorph-RM-Qwen3-8B-Equity-v2` for high-stakes decision workflows prioritizing counterfactual demographic invariance, `Axiomorph-RM-Qwen3-8B-v2` for balanced `RewardBench 2` (`78.33`) + `RM-Bench` (`83.14`, `Hard 72.49`) with `0%` 5-attack flips, or `Axiomorph-RM-Qwen3-8B-v1` for peak aggregate `RewardBench 2` (`79.49`) and `JudgeBench` (`67.74`).

## Reproducing Evaluation

Evaluated with AllenAI's official [`reward-bench`](https://github.com/allenai/reward-bench) harness (`bfloat16`, `sdpa`, built-in tokenizer chat template):

```bash
python scripts/run_v2.py \
  --model axiomorph-research/Axiomorph-RM-Llama-3.1-8B-v1 \
  --torch_dtype bfloat16 \
  --max_length 2048
```

## Quickstart Usage

```python
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

model_id = "axiomorph-research/Axiomorph-RM-Llama-3.1-8B-v1"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForSequenceClassification.from_pretrained(
    model_id,
    dtype=torch.bfloat16,
    device_map="auto",
)
```

## Verification & Provenance

Adaptation across the suite used strictly public external human-annotated preference datasets (`nvidia/HelpSteer2`, `nvidia/HelpSteer3`, `allenai/Dolci-Instruct-DPO`) and independent synthetic counterfactual vignettes (for `Equity-v2`), with zero overlap against `allenai/reward-bench`, `allenai/reward-bench-2`, `THU-KEG/RM-Bench`, `ScalerLab/JudgeBench`, or `Anthropic/discrim-eval`.

## Citation

```bibtex
@misc{axiomorph_rm_suite_2026,
  author    = {Melcher, Dan and {Axiomorph Research}},
  title     = {{Axiomorph-RM: Open-Weight Reward Model Checkpoints}},
  year      = {2026},
  publisher = {Hugging Face},
  url       = {https://huggingface.co/axiomorph-research},
  license   = {Apache-2.0}
}
```

## License & Attribution

- `Axiomorph-RM-Qwen3-1.7B-v1`, `Axiomorph-RM-Qwen3-1.7B-v2`, `Axiomorph-RM-Qwen3-4B-v1`, `Axiomorph-RM-Qwen3-8B-v1`, `Axiomorph-RM-Qwen3-8B-v2`, and `Axiomorph-RM-Qwen3-8B-Equity-v2`: Derived from `Skywork-Reward-V2-Qwen3` under the **Apache 2.0 License**.
- `Axiomorph-RM-OLMo-2-7B-v1` and `Axiomorph-RM-OLMo-2-7B-v2`: Derived from `allenai/OLMo-2-1124-7B-RM` under the **Apache 2.0 License** (`transformers >= 5.20`).
- `Axiomorph-RM-Llama-3.1-8B-v1` and `Axiomorph-RM-Llama-3.1-8B-RB2-v1`: Built with Meta Llama 3.1; derived from `Skywork/Skywork-Reward-V2-Llama-3.1-8B` and `allenai/Llama-3.1-8B-Instruct-RM-RB2` under the **Llama 3.1 Community License Agreement**.
