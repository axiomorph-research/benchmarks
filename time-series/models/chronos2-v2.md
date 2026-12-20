# `Axiomorph-Chronos2-v2` (Recommended `119.5M` `Chronos-2` Drop-In)

[← Back to Time-Series Track Dashboard](../README.md)

**Organization:** `axiomorph-research`  
**Model ID:** `Axiomorph-Chronos2-v2` (`119.5M` params, Apache-2.0 drop-in `Chronos2Model` `safetensors`, `trust_remote_code=False`)  
**Base Model:** [`amazon/chronos-2`](https://huggingface.co/amazon/chronos-2)  
**Weights:** [`axiomorph-research/Axiomorph-Chronos2-v2`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v2)  
**Full 97-Config Ledger:** [`all_results_chronos2_v2.csv`](../all_results_chronos2_v2.csv) · **Eval Script:** [`evaluate_gifteval.py`](../evaluate_gifteval.py)  
**Contact:** `evals@axiomorph-research.org`


> **Scope Note:** `Axiomorph-Chronos2-v2` is optimized for univariate and historical multivariate forecasting (verified across all 97 GIFT-Eval configurations). For general-purpose deployments including known-future external covariates (e.g., scheduled promotions, holiday spikes, or exogenous weather forecasts), use [`Axiomorph-Chronos2-v3`](chronos2-v3.md) ([HF](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v3)), which improves strictly over stock `amazon/chronos-2` across both `97/97` GIFT-Eval (`7/7` domains) and `100/100` `fev-bench` (`33/46` covariate wins, `45/54` non-covariate wins).
## 1. Official 97-Configuration Aggregate Results (`bfloat16`, `cross_learning=True`)

| Metric | Stock `amazon/chronos-2` | `Axiomorph-Chronos2-v1` | **`Axiomorph-Chronos2-v2`** | Delta (`v2` vs. Stock) |
|---|---:|---:|---:|---:|
| **Official Normalized CRPS / WQL vs. `Seasonal_Naive` (↓)** | `0.4854` | `0.4761` | **`0.4766`** | **`-1.82%`** |
| **Official Normalized MASE[0.5] vs. `Seasonal_Naive` (↓)** | `0.6978` | `0.6923` | **`0.6930`** | **`-0.69%`** |
| Mean WQL / CRPS (↓) | `0.20797` | `0.20129` | **`0.19961`** | **`-4.02%`** |
| Median WQL / CRPS (↓) | `0.11154` | `0.10931` | **`0.10723`** | **`-3.87%`** |
| Mean MSIS (↓) | `19.707` | `18.781` | **`18.941`** | **`-3.89%`** |
| Config Win-Rate across 97 splits | — | `72/97` CRPS · `66/97` MASE | **`55/97` CRPS · `55/97` MASE · `49/97` MSIS** | **Beats stock in `6/7` domains & all 3 terms** |

## 2. Domain Breakdown (`Axiomorph-Chronos2-v2` vs. Stock `amazon/chronos-2`)

| Domain | Configs | CRPS W/L | Geom CRPS Delta | Geom MASE Delta |
|---|---:|---|---:|---:|
| Econ/Fin | 6 | **5W / 1L** | **-3.91%** | -1.32% |
| Energy | 32 | **21W / 11L** | **-2.03%** | -1.68% |
| Healthcare | 5 | **4W / 1L** | **-3.87%** | -3.63% |
| Nature | 15 | 7W / 8L | **-1.09%** | -1.09% |
| Sales | 4 | **4W / 0L** | **-1.14%** | -0.34% |
| Transport | 15 | 6W / 9L | +0.49% | +0.44% |
| Web/CloudOps | 20 | 8W / 12L | **-2.75%** | +1.25% |

## 3. Horizon Term Breakdown

| Term | Configs | CRPS W/L | Geom CRPS Delta | Geom MASE Delta |
|---|---:|---|---:|---:|
| `short` | 55 | **33W / 22L** | **-1.48%** | -0.76% |
| `medium` | 21 | **12W / 9L** | **-2.37%** | -0.51% |
| `long` | 21 | 10W / 11L | **-2.17%** | -0.68% |

## 4. End-to-End Reproduction

```python
import torch
from chronos import BaseChronosPipeline

pipeline = BaseChronosPipeline.from_pretrained(
    "axiomorph-research/Axiomorph-Chronos2-v2",
    device_map="cuda",
    dtype=torch.bfloat16,
)
```
