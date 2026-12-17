# `Axiomorph-ChronosBolt-Base-v1` — 97-Config GIFT-Eval & `fev-bench` Report

**Model:** [`axiomorph-research/Axiomorph-ChronosBolt-Base-v1`](https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-Base-v1)  
**Base Model:** [`amazon/chronos-bolt-base`](https://huggingface.co/amazon/chronos-bolt-base) (`205M`, Apache-2.0)  
**Format:** Standard `safetensors` (`trust_remote_code=False`, zero custom code, `0%` parameter or inference overhead)  
**Zero Test-Data Contamination (`testdata_leakage: "No"`):** Evaluated identically across all 97 official Salesforce GIFT-Eval configurations and 20 unseen AutoGluon `fev-bench` (`tasks_mini.yaml`) tasks.

---

## 1. Official 97-Configuration Salesforce GIFT-Eval Summary

| Metric (↓ lower is better) | Stock `amazon/chronos-bolt-base` | `Axiomorph-ChronosBolt-Base-v1` | Delta vs. Stock | Win Rate |
| :--- | :---: | :---: | :---: | :---: |
| **Normalized CRPS / WQL** | `0.56215` | **`0.55711`** | **`-0.90%`** | **`72/97` (`74.2%`)** |
| **Mean WQL / CRPS** | `0.21920` | **`0.21823`** | **`-0.44%`** | **`72/97`** |
| **Normalized MASE[0.5]** | `0.80958` | **`0.80559`** | **`-0.49%`** | **`62/97` (`63.9%`)** |
| **Mean MSIS** | `29.084` | **`27.755`** | **`-4.57%` (`-3.62%` geom)** | **`66/97` (`68.0%`)** |

Full per-configuration CSV: [`all_results_chronos_bolt_base_v1.csv`](../all_results_chronos_bolt_base_v1.csv)

## 2. Horizon Term & Domain Breakdown (97 Configs)

| Split | Configs | Geom WQL Delta (↓) | WQL Wins | Geom MASE Delta (↓) | Geom MSIS Delta (↓) | MSIS Wins |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Short** | `55` | **`-0.88%`** | `41/55` | **`-0.55%`** | **`-0.23%`** | `26/55` |
| **Medium** | `21` | **`-1.01%`** | `16/21` | **`-0.41%`** | **`-7.76%`** | **`20/21`** |
| **Long** | `21` | **`-0.82%`** | `15/21` | **`-0.42%`** | **`-8.02%`** | **`20/21`** |

- **Domain Wins (6/7 on WQL & MASE):** Healthcare (`5/5` WQL `-3.06%`), Econ/Fin (`5/6` WQL `-2.50%`, `6/6` MASE `-1.45%`), Transport (`14/15` WQL `-1.21%`, MSIS `-5.02%`), Web/CloudOps (`15/20` WQL `-1.17%`, MSIS `-4.98%` `18/20`), Energy (`24/32` WQL `-0.64%`, MSIS `-4.61%`), Sales (`3/4` WQL `-0.12%`).

## 3. Zero-Shot AutoGluon `fev-bench` (`20/20` `tasks_mini.yaml`)

| Metric (↓ lower is better) | Delta vs. Stock `amazon/chronos-bolt-base` | Win Rate |
| :--- | :---: | :---: |
| **SQL (Headline Probabilistic)** | **`-0.73%`** | **`17/20` (`85%`)** |
| **WQL** | **`-0.83%`** | **`16/20` (`80%`)** |
| **MASE** | **`-0.55%`** | **`16/20` (`80%`)** |
| **WAPE** | **`-0.47%`** | **`15/20` (`75%`)** |

## 4. Behavioral & Edge-Case Verification Scorecard

- **Non-Finite Outputs (`NaN`/`Inf`):** `0` across all `13/13` extreme stress cases (flatlines, `1e-6`–`1e8` scales, `>65% NaN`, ultra-short `L=12`, noiseless sine/ramp, 96-step rollouts).
- **Outer Quantile Inversions (`q10 > q90`):** `0` across all `13/13` cases; scale equivariance error `2e-6` (`1e-6`) / `6e-6` (`1e8`).
