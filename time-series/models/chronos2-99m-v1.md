# `Axiomorph-Chronos2-99M-v1` (Historical `v1` — Superseded by [`Axiomorph-Chronos2-99M-v2`](chronos2-99m-v2.md))

[← Back to Time-Series Track Dashboard](../README.md)

**Organization:** `axiomorph-research`  
**Model ID:** `Axiomorph-Chronos2-99M-v1` (`99.94M` params, `-16.35%` vs. `119.5M` `Chronos-2`, Apache-2.0 drop-in `Chronos2Model` `safetensors`, `trust_remote_code=False`)  
**Base Model:** [`axiomorph-research/Axiomorph-Chronos2-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v1) / [`amazon/chronos-2`](https://huggingface.co/amazon/chronos-2)  
**Weights:** [`axiomorph-research/Axiomorph-Chronos2-99M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-99M-v1)  
**Official Submission:** [`SalesforceAIResearch/gift-eval#285`](https://github.com/SalesforceAIResearch/gift-eval/pull/285)  
**Full 97-Config Ledger:** [`all_results_chronos2_99m.csv`](../all_results_chronos2_99m.csv) · **Eval Script:** [`evaluate_gifteval.py`](../evaluate_gifteval.py)  
**Contact:** `evals@axiomorph-research.org`

## 1. Official 97-Configuration Aggregate Results

| Metric | Stock `amazon/chronos-2` (`119.5M`) | `Axiomorph-Chronos2-v1` (`119.5M`) | **`Axiomorph-Chronos2-99M-v1`** (`99.94M`) | Delta vs. Stock |
|---|---:|---:|---:|---:|
| **Official Normalized CRPS / WQL vs. `Seasonal_Naive` (↓)** | `0.4854` | `0.4761` | **`0.4786`** | **`-1.40%`** |
| **Official Normalized MASE[0.5] vs. `Seasonal_Naive` (↓)** | `0.6978` | `0.6923` | **`0.6931`** | **`-0.67%`** |
| Mean WQL / CRPS (↓) | `0.20797` | `0.20129` | **`0.20430`** | `-1.76%` |
| Median WQL / CRPS (↓) | `0.11154` | `0.10931` | **`0.11003`** | **`-1.35%`** |
| Mean MSIS (↓) | `19.707` | `18.781` | **`18.599`** | **`-5.62%`** |
| Config Win-Rate across 97 splits | — | `72/97` CRPS · `66/97` MASE | **`67/97` CRPS · `64/97` MASE** | **Beats stock on 6/7 domains** |

## 2. Domain Breakdown (`Axiomorph-Chronos2-99M-v1` `<100M` vs. Stock `amazon/chronos-2` `119.5M`)

| Domain | Configs | CRPS W/L | Geom CRPS Delta | Geom MASE Delta |
|---|---:|---|---:|---:|
| Econ/Fin | 6 | **5W / 1L** | **-2.99%** | +1.20% |
| Energy | 32 | **24W / 8L** | **-2.12%** | **-1.82%** |
| Healthcare | 5 | **3W / 2L** | **-4.48%** | **-3.28%** |
| Nature | 15 | **10W / 5L** | **-1.88%** | **-1.12%** |
| Sales | 4 | **3W / 1L** | **-0.67%** | **-0.28%** |
| Transport | 15 | **12W / 3L** | **-0.24%** | **-0.31%** |
| Web/CloudOps | 20 | 10W / 10L | +0.32% | +1.27% |
