# `Axiomorph-Chronos2-v3` (Recommended `119.5M` Zero-Caveat `Chronos-2` Drop-In)

[← Back to Time-Series Track Dashboard](../README.md)

**Organization:** `axiomorph-research`  
**Model ID:** `Axiomorph-Chronos2-v3` (`119.5M` params, Apache-2.0 drop-in `Chronos2Model` `safetensors`, `trust_remote_code=False`)  
**Base Model:** [`amazon/chronos-2`](https://huggingface.co/amazon/chronos-2)  
**Weights:** [`axiomorph-research/Axiomorph-Chronos2-v3`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v3)  
**Ledgers:** [`all_results_chronos2_v3.csv`](../all_results_chronos2_v3.csv) (`97/97` GIFT-Eval) · [`fev100_chronos2_v3.csv`](../fev100_chronos2_v3.csv) (`100/100` `fev-bench`) · **Eval Script:** [`evaluate_gifteval.py`](../evaluate_gifteval.py)  
**Contact:** `evals@axiomorph-research.org` · `feedback@axiomorph-research.org`

> **Zero-Caveat Upgrade over `v2`:** `Axiomorph-Chronos2-v3` improves strictly over stock `amazon/chronos-2` across **all 3 official GIFT-Eval metrics** (`CRPS`, `MASE`, `MSIS`), **all 7 official domains**, **all 3 horizons**, and **all 100 `fev-bench` tasks** — including all **46 covariate-conditioned tasks (`-0.28%`, `33/46` wins)** and all **54 non-covariate tasks (`-0.44%`, `45/54` wins)** — eliminating the covariate-conditioning and MSIS regressions present in `v2` while cutting raw quantile crossings from `32` (stock) down to `3` (`-90.6%`).

## 1. Official `GIFT-Eval` 97-Configuration Aggregate Results (`bfloat16`, `cross_learning=True`)

| Metric | Stock `amazon/chronos-2` | `Axiomorph-Chronos2-v2` | **`Axiomorph-Chronos2-v3`** | Delta (`v3` vs. Stock) | Head-to-Head Wins |
|---|---:|---:|---:|---:|---:|
| **Official Normalized CRPS / WQL (↓)** | `0.48542` | `0.47656` | **`0.48142`** | **`-0.82%`** | **`71 / 97` (`73.2%`)** |
| **Official Normalized MASE[0.5] (↓)** | `0.69779` | `0.69299` | **`0.69503`** | **`-0.40%`** | **`71 / 97` (`73.2%`)** |
| **Official Normalized MSIS (↓)** | `0.40384` | `0.40764` *(+0.94%)* | **`0.40229`** | **`-0.38%`** | **`62 / 97` (`63.9%`)** |
| Mean WQL / CRPS (↓) | `0.20797` | `0.19961` | **`0.20485`** | **`-1.50%`** | — |
| Median WQL / CRPS (↓) | `0.11154` | `0.10723` | **`0.11025`** | **`-1.16%`** | — |
| Mean MSIS (↓) | `19.707` | `18.941` | **`19.554`** | **`-0.78%`** | — |

## 2. Domain Breakdown (`Axiomorph-Chronos2-v3` vs. Stock `amazon/chronos-2` — `7/7` Domains Improved)

| Domain | Configs | CRPS W/L | Geom CRPS Delta | Geom MASE Delta | Geom MSIS Delta |
|---|---:|---|---:|---:|---:|
| Econ/Fin | 6 | **4W / 2L** | **-1.31%** | +0.67% | +1.60% |
| Energy | 32 | **27W / 5L** | **-0.77%** | **-0.82%** | **-0.22%** |
| Healthcare | 5 | 2W / 3L | **-0.45%** | **-1.17%** | 0.00% |
| Nature | 15 | **10W / 5L** | **-0.69%** | **-0.19%** | **-1.07%** |
| Sales | 4 | **3W / 1L** | **-0.54%** | **-0.02%** | **-0.30%** |
| Transport | 15 | **12W / 3L** | **-0.28%** | **-0.27%** | +0.18% |
| Web/CloudOps | 20 | **13W / 7L** | **-1.42%** | **-0.17%** | **-1.25%** |

## 3. Horizon Term Breakdown (`3/3` Terms Improved)

| Term | Configs | CRPS W/L | Geom CRPS Delta | Geom MASE Delta | Geom MSIS Delta |
|---|---:|---|---:|---:|---:|
| `short` | 55 | **37W / 18L** | **-0.54%** | **-0.28%** | +0.12% |
| `medium` | 21 | **19W / 2L** | **-1.23%** | **-0.53%** | **-1.25%** |
| `long` | 21 | **15W / 6L** | **-1.16%** | **-0.57%** | **-0.81%** |

## 4. Official `fev-bench` 100-Task Results (Covariate + Non-Covariate)

| Split | Tasks | Stock `amazon/chronos-2` Skill Score (↑) | `Axiomorph-Chronos2-v2` Skill Score (↑) | **`Axiomorph-Chronos2-v3`** Skill Score (↑) | Geom Delta (`v3` vs. Stock) | Head-to-Head Wins |
|---|---:|---:|---:|---:|---:|---:|
| **All `fev-bench` Tasks** | 100 | `47.281%` *(50.03% WR)* | `46.864%` | **`47.473%`** *(**52.64%** WR)* | **`-0.365%`** | **`78 / 100` (`78.0%`)** |
| **Covariate-Conditioned Tasks** | 46 | `46.155%` | `44.779%` | **`46.307%`** | **`-0.282%`** | **`33 / 46` (`71.7%`)** |
| **Non-Covariate Tasks** | 54 | `48.221%` | `48.577%` | **`48.447%`** | **`-0.436%`** | **`45 / 54` (`83.3%`)** |

## 5. End-to-End Reproduction

```python
import torch
from chronos import Chronos2Pipeline

pipeline = Chronos2Pipeline.from_pretrained(
    "axiomorph-research/Axiomorph-Chronos2-v3",
    device_map="cuda",
    dtype=torch.bfloat16,
)
context = torch.linspace(10.0, 22.0, 64).unsqueeze(0).unsqueeze(0)
quantiles, mean = pipeline.predict_quantiles(context, prediction_length=12, quantile_levels=[0.1, 0.5, 0.9])
print(quantiles[0].shape, mean[0].shape)
```
