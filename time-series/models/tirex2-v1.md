# `Axiomorph-TiRex2-v1` (`NX-AI/TiRex-2-gifteval-pretrain` Drop-In)

[← Back to Time-Series Track Dashboard](../README.md)

![Axiomorph-TiRex2-v1 GIFT-Eval 97-Config Domain Summary](../tirex2_v1_domain_summary.png)

**Organization:** `axiomorph-research`  
**Model ID:** `Axiomorph-TiRex2-v1` (`82.5M` params, Apache-2.0 drop-in `TiRex-2` `safetensors`, `trust_remote_code=False`)  
**Base Model:** [`NX-AI/TiRex-2-gifteval-pretrain`](https://huggingface.co/NX-AI/TiRex-2-gifteval-pretrain)  
**Weights:** [`axiomorph-research/Axiomorph-TiRex2-v1`](https://huggingface.co/axiomorph-research/Axiomorph-TiRex2-v1)  
**Official Submission:** [`SalesforceAIResearch/gift-eval#286`](https://github.com/SalesforceAIResearch/gift-eval/pull/286)  
**Full 97-Config Ledger:** [`all_results_tirex2.csv`](../all_results_tirex2.csv) · **Eval Script:** [`evaluate_gifteval_tirex2.py`](../evaluate_gifteval_tirex2.py)  
**Contact:** `evals@axiomorph-research.org`

## 1. Official 97-Configuration Aggregate Results (`eval_multivariate=False`)

| Metric | Stock `NX-AI/TiRex-2-gifteval-pretrain` | **`Axiomorph-TiRex2-v1`** | Delta vs. Stock |
|---|---:|---:|---:|
| **Official Normalized CRPS / WQL vs. `Seasonal_Naive` (↓)** | `0.4669` | **`0.4657`** | **`-0.26%`** |
| **Official Normalized MASE[0.5] vs. `Seasonal_Naive` (↓)** | `0.6777` | **`0.6763`** | **`-0.20%`** |
| Mean WQL / CRPS (↓) | `0.19453` | **`0.19428`** | `-0.13%` |
| Median WQL / CRPS (↓) | `0.11435` | `0.11440` | `+0.04%` |
| Mean MSIS (↓) | `21.758` | **`21.312`** | **`-2.05%`** |
| Config Win-Rate across 97 splits | — | **`52/97` CRPS · `49/97` MASE · `49/97` MSIS** | **-0.26% geom CRPS · -0.20% geom MASE** |

## 2. Domain Breakdown (All 7 Official GIFT-Eval Domains)

| Domain | Configs | CRPS W/L | Geom CRPS Delta | Geom MASE Delta |
|---|---:|---|---:|---:|
| Econ/Fin | 6 | **5W / 1L** | **-2.72%** | -1.67% |
| Energy | 32 | **17W / 15L** | +0.23% | -0.28% |
| Healthcare | 5 | **3W / 2L** | **-3.59%** | -1.96% |
| Nature | 15 | **8W / 7L** | +0.49% | +0.45% |
| Sales | 4 | 0W / 4L | +0.83% | +0.79% |
| Transport | 15 | **8W / 7L** | +0.18% | +0.18% |
| Web/CloudOps | 20 | **11W / 9L** | **-0.57%** | -0.13% |

## 3. Horizon Term Breakdown

| Term | Configs | CRPS W/L | Geom CRPS Delta | Geom MASE Delta |
|---|---:|---|---:|---:|
| `short` | 55 | **29W / 26L** | **-0.40%** | -0.41% |
| `medium` | 21 | **12W / 9L** | **-0.27%** | -0.03% |
| `long` | 21 | **11W / 10L** | +0.11% | +0.21% |

## 4. End-to-End Reproduction

```python
from tirex2 import load_model

model = load_model("axiomorph-research/Axiomorph-TiRex2-v1", device="cuda")
# Drop-in replacement in NX-AI's official GIFT-Eval evaluation script (--eval-mode univariate)
```
