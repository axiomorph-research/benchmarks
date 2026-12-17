# `Axiomorph-Chronos2-v1` (Historical `v1` — Superseded by [`Axiomorph-Chronos2-v2`](chronos2-v2.md))

[← Back to Time-Series Track Dashboard](../README.md)

![Axiomorph-Chronos2-v1 GIFT-Eval 97-Config Domain Summary](../gifteval_97_domain_summary.png)

**Organization:** `axiomorph-research`  
**Model ID:** `Axiomorph-Chronos2-v1` (`119.5M` params, Apache-2.0 drop-in `Chronos2Model` `safetensors`, `trust_remote_code=False`)  
**Base Model:** [`amazon/chronos-2`](https://huggingface.co/amazon/chronos-2)  
**Weights:** [`axiomorph-research/Axiomorph-Chronos2-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v1)  
**Official Submission:** [`SalesforceAIResearch/gift-eval#282`](https://github.com/SalesforceAIResearch/gift-eval/pull/282)  
**Full 97-Config Ledger:** [`all_results.csv`](../all_results.csv) · **Eval Script:** [`evaluate_gifteval.py`](../evaluate_gifteval.py)  
**Contact:** `evals@axiomorph-research.org`

## 1. Official 97-Configuration Aggregate Results

| Metric | Stock `amazon/chronos-2` | **`Axiomorph-Chronos2-v1`** | Delta vs. Stock |
|---|---:|---:|---:|
| **Official Normalized CRPS / WQL vs. `Seasonal_Naive` (↓)** | `0.4859` | **`0.4761`** | **`-2.01%`** |
| **Official Normalized MASE[0.5] vs. `Seasonal_Naive` (↓)** | `0.6980` | **`0.6923`** | **`-0.83%`** |
| Mean WQL / CRPS (↓) | `0.20840` | **`0.20129`** | `-3.41%` |
| Median WQL / CRPS (↓) | `0.11179` | **`0.10931`** | **`-2.22%`** |
| Mean MSIS (↓) | `19.839` | **`18.781`** | **`-5.33%`** |
| Config Win-Rate across 97 splits | — | **`72/97` CRPS · `66/97` MASE · `55/97` MSIS** | **-2.01% geom CRPS · -0.83% geom MASE** |

## 2. Domain Breakdown (All 7 Official GIFT-Eval Domains)

| Domain | Configs | CRPS W/L | Geom CRPS Delta | Geom MASE Delta |
|---|---:|---|---:|---:|
| Econ/Fin | 6 | **6W / 0L** | **-3.21%** | -0.22% |
| Energy | 32 | **25W / 7L** | **-2.30%** | -1.86% |
| Healthcare | 5 | **4W / 1L** | **-6.22%** | -3.53% |
| Nature | 15 | **9W / 6L** | **-1.62%** | -0.75% |
| Sales | 4 | **4W / 0L** | **-0.65%** | -0.38% |
| Transport | 15 | **12W / 3L** | **-0.39%** | -0.37% |
| Web/CloudOps | 20 | **12W / 8L** | **-1.87%** | +0.85% |

## 3. Horizon Term Breakdown

| Term | Configs | CRPS W/L | Geom CRPS Delta | Geom MASE Delta |
|---|---:|---|---:|---:|
| `short` | 55 | **40W / 15L** | **-1.68%** | -0.63% |
| `medium` | 21 | **16W / 5L** | **-2.38%** | -0.82% |
| `long` | 21 | **16W / 5L** | **-2.50%** | -1.36% |
