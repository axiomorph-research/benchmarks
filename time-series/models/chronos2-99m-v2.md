# `Axiomorph-Chronos2-99M-v2` (Recommended Compact `<100M` `Chronos-2` Drop-In)

[← Back to Time-Series Track Dashboard](../README.md)

**Organization:** `axiomorph-research`  
**Model ID:** `Axiomorph-Chronos2-99M-v2` (`99.94M` params, `-16.35%` vs. `119.5M` `Chronos-2`, Apache-2.0 drop-in `Chronos2Model` `safetensors`, `trust_remote_code=False`)  
**Base Model:** [`axiomorph-research/Axiomorph-Chronos2-v2`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v2) / [`amazon/chronos-2`](https://huggingface.co/amazon/chronos-2)  
**Weights:** [`axiomorph-research/Axiomorph-Chronos2-99M-v2`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-99M-v2)  
**Full 97-Config Ledger:** [`all_results_chronos2_99m_v2.csv`](../all_results_chronos2_99m_v2.csv) · **Eval Script:** [`evaluate_gifteval.py`](../evaluate_gifteval.py)  
**Contact:** `evals@axiomorph-research.org`

## 1. Official 97-Configuration Aggregate Results (`bfloat16`, `cross_learning=True`)

| Metric | Stock `amazon/chronos-2` (`119.5M`) | `Axiomorph-Chronos2-v2` (`119.5M`) | `Axiomorph-Chronos2-99M-v1` (`99.94M`) | **`Axiomorph-Chronos2-99M-v2`** (`99.94M`) | Delta (`99M-v2` vs. Stock) |
|---|---:|---:|---:|---:|---:|
| **Official Normalized CRPS / WQL vs. `Seasonal_Naive` (↓)** | `0.4854` | `0.4766` | `0.4786` | **`0.4768`** | **`-1.78%`** |
| **Official Normalized MASE[0.5] vs. `Seasonal_Naive` (↓)** | `0.6978` | `0.6930` | `0.6931` | **`0.6953`** | **`-0.36%`** |
| Mean WQL / CRPS (↓) | `0.20797` | `0.19961` | `0.20430` | **`0.19868`** | **`-4.47%`** |
| Median WQL / CRPS (↓) | `0.11154` | `0.10723` | `0.11003` | **`0.10784`** | **`-3.32%`** |
| Mean MSIS (↓) | `19.707` | `18.941` | `18.599` | **`18.688`** | **`-5.17%`** |
| Config Win-Rate across 97 splits | — | `55/97` CRPS · `55/97` MASE | `67/97` CRPS · `64/97` MASE | **`55/97` CRPS · `52/97` MASE** | **Beats stock on 6/7 domains (`-3.05%` native MV)** |

## 2. Domain Breakdown (`Axiomorph-Chronos2-99M-v2` `<100M` vs. Stock `amazon/chronos-2` `119.5M`)

| Domain | Configs | Stock CRPS | **`99M-v2` CRPS** | Geom CRPS Delta |
|---|---:|---:|---:|---:|
| Econ/Fin | 6 | `0.7347` | **`0.7085`** | **`-3.56%`** |
| Energy | 32 | `0.5853` | **`0.5752`** | **`-1.73%`** |
| Healthcare | 5 | `0.4233` | **`0.4119`** | **`-2.70%`** |
| Nature | 15 | `0.3396` | **`0.3350`** | **`-1.34%`** |
| Sales | 4 | `0.4118` | **`0.4080`** | **`-0.93%`** |
| Transport | 15 | `0.4510` | `0.4538` | `+0.64%` |
| Web/CloudOps | 20 | `0.4694` | **`0.4538`** | **`-3.33%`** |

## 3. End-to-End Reproduction

```python
import torch
from chronos import BaseChronosPipeline

pipeline = BaseChronosPipeline.from_pretrained(
    "axiomorph-research/Axiomorph-Chronos2-99M-v2",
    device_map="cuda",
    dtype=torch.bfloat16,
)
```
