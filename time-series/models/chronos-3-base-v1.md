# `Axiomorph-Chronos-3-Base-v1` (`473M` Drop-In `Chronos-3` Flagship)

[← Back to Time-Series Track Dashboard](../README.md)

**Organization:** `axiomorph-research`  
**Model ID:** `Axiomorph-Chronos-3-Base-v1` (`473M` params, Apache-2.0 drop-in `Chronos3Pipeline` `safetensors`, `trust_remote_code=False`)  
**Base Model:** [`amazon/chronos-3-base`](https://huggingface.co/amazon/chronos-3-base)  
**Weights:** [`axiomorph-research/Axiomorph-Chronos-3-Base-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos-3-Base-v1)  
**Full Ledgers:** [97-Config GIFT-Eval CSV](../all_results_chronos3_base_v1.csv) · [100-Task `fev-bench` CSV](../fev100_chronos3_base_v1.csv)  
**Upstream Leaderboard PRs:** [`SalesforceAIResearch/gift-eval#302`](https://github.com/SalesforceAIResearch/gift-eval/pull/302) · [`autogluon/fev#273`](https://github.com/autogluon/fev/pull/273)  
**Contact:** `evals@axiomorph-research.org`

---

## 1. Official 97-Configuration Salesforce GIFT-Eval (`float16`, `cross_learning=True`, `testdata_leakage: "No"`)

Evaluated under the exact official `notebooks/chronos-3.ipynb` protocol (`float16`, `cross_learning=True`, `use_multivariate_data=True`, `trend_differencing`) across all 97 configurations normalized against `Seasonal_Naive`. Places **`#1` among single open-weight zero-shot models under 1B parameters** and **`#2` among all single open-weight zero-shot models** (`#13 / 198` overall):

| Metric (↓ lower is better) | Stock `amazon/chronos-3-base` (`473M`) | **`Axiomorph-Chronos-3-Base-v1` (`473M`)** | Delta vs. Stock Base | Reference `amazon/chronos-3-large` (`1.5B`) | Base → Large Gap Closed |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Official Normalized CRPS / WQL** | `0.43537` | **`0.43277`** | **`-0.597%`** (`49/97` wins) | `0.42994` | **`47.9%`** |
| **Official Normalized MASE[0.5]** | `0.64449` | **`0.64129`** | **`-0.496%`** (`47/97` wins) | `0.63716` | **`43.6%`** |
| **Official Normalized MSIS** | `0.36479` | **`0.36086`** | **`-1.077%`** (`61/97` wins) | `0.35683` | **`49.4%`** |
| Mean WQL / CRPS | `0.18592` | **`0.18502`** | **`-0.484%`** | `0.18595` | **Beats `1.5B` Large** |
| Median WQL / CRPS | `0.09093` | **`0.09020`** | **`-0.803%`** | `0.08992` | **`72.3%`** |
| Mean MSIS | `22.351` | **`20.501`** | **`-8.277%`** | `18.323` | **`45.9%`** |

### Horizon & Modality Breakdown (`97/97` Configs)

| Slice | Configs | CRPS Delta vs. Base | MASE Delta vs. Base | MSIS Delta vs. Base | Notable Highlight |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Short Horizon** | 55 | **`-1.096%`** (`34/55W`) | **`-1.036%`** | **`-1.597%`** (`34/55W`) | MSIS `0.39371` beats `1.5B` Large (`0.39500`) |
| **Medium Horizon** | 21 | `+0.320%` (`4/21W`) | `+0.439%` | **`-0.588%`** (`16/21W`) | Tighter intervals; slight point/CRPS trade-off |
| **Long Horizon** | 21 | **`-0.201%`** (`11/21W`) | **`-0.010%`** | **`-0.197%`** (`11/21W`) | Clean 3/3 sweep over Stock Base |
| **Univariate** | 54 | **`-1.050%`** (`75.1%` gap) | **`-0.826%`** | **`-1.694%`** (`99.4%` gap) | MASE `0.63804` beats `1.5B` Large (`0.63877`) |
| **Multivariate** | 43 | **`-0.026%`** | **`-0.080%`** | **`-0.298%`** (`27/43W`) | Clean 3/3 sweep over Stock Base |

### Domain Breakdown (`97/97` Configs)

| Domain | Configs | CRPS Delta vs. Base | MASE Delta vs. Base | MSIS Delta vs. Base |
| :--- | :---: | :---: | :---: | :---: |
| **Econ/Fin** | 6 | **`-7.754%`** *(beats Large `6/6`)* | **`-6.531%`** | **`-5.999%`** |
| **Healthcare** | 5 | **`-1.864%`** *(`5/5W`, beats Large)* | **`-1.704%`** | **`-7.336%`** *(`5/5W`, beats Large)* |
| **Energy** | 32 | **`-0.232%`** | **`-0.405%`** | **`-0.830%`** *(beats Large)* |
| **Nature** | 15 | `+0.087%` | `+0.361%` | **`-0.616%`** (`10/15W`) |
| **Web/CloudOps** | 20 | `+0.077%` (`12/20W`) | `+0.230%` (`12/20W`) | `+0.287%` |
| **Sales** | 4 | `+0.187%` | `+0.074%` | `+0.005%` |
| **Transport** | 15 | `+0.239%` | `+0.237%` | `+0.022%` |

---

## 2. Official 100-Task AutoGluon `fev-bench` (`float16`, `cross_learning=True`)

Evaluated strictly zero-shot across all 100 tasks (`Chronos3Pipeline.predict_fev`, `float16`, `cross_learning=True`, `as_univariate=False`), ranked against all 69 complete models normalized to `Seasonal Naive`:

| Metric | Stock `amazon/chronos-3-base` (`473M`) | **`Axiomorph-Chronos-3-Base-v1` (`473M`)** | Delta vs. Stock Base | Reference `amazon/chronos-3-large` (`1.5B`) | Base → Large Gap Closed |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Skill Score (`1 - Rel. SQL`, ↑)** | `53.127%` (`#3`) | **`53.252%` (`#2` overall)** | **`+0.125 pp`** | `53.503%` (`#1`) | **`33.3%`** |
| **Pairwise Win Rate (↑)** | `88.56%` | **`90.44%`** | **`+1.88 pp`** | `91.07%` | **`74.9%`** |
| **SQL (`test_error`, Rel. GMean, ↓)** | `0.46873` | **`0.46748`** | **`-0.268%`** (`56/100` wins) | `0.46497` | **`33.3%`** |
| **WQL (Rel. GMean, ↓)** | `0.42731` | **`0.42528`** | **`-0.474%`** (`59/100` wins) | `0.42446` | **`71.2%`** |
| **MASE (Rel. GMean, ↓)** | `0.57359` | **`0.57198`** | **`-0.282%`** (`55/100` wins) | `0.56970` | **`41.4%`** |
| **WAPE (Paired Ratio, ↓)** | `1.0000` | **`0.9956`** | **`-0.443%`** (`50/100` wins) | `0.9927` | **`60.4%`** |

---

## 3. End-to-End Reproduction

```python
import numpy as np
import torch
from chronos import BaseChronosPipeline

pipeline = BaseChronosPipeline.from_pretrained(
    "axiomorph-research/Axiomorph-Chronos-3-Base-v1",
    device_map="cuda",
    dtype=torch.float16,
)
inputs = [{"target": np.random.randn(512).astype(np.float32)}]
quantiles, mean = pipeline.predict_quantiles(
    inputs=inputs,
    prediction_length=64,
    quantile_levels=[0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9],
    cross_learning=True,
)
```
