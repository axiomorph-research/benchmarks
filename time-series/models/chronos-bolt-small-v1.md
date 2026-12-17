# `Axiomorph-ChronosBolt-Small-v1` — 97-Config GIFT-Eval & `fev-bench` Report

**Model:** [`axiomorph-research/Axiomorph-ChronosBolt-Small-v1`](https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-Small-v1)  
**Base Model:** [`amazon/chronos-bolt-small`](https://huggingface.co/amazon/chronos-bolt-small) (`47.7M`, Apache-2.0)  
**Format:** Standard `safetensors` (`trust_remote_code=False`, zero custom code, `0%` parameter or inference overhead)  
**Zero Test-Data Contamination (`testdata_leakage: "No"`):** Evaluated identically across all 97 official Salesforce GIFT-Eval configurations and 20 unseen AutoGluon `fev-bench` (`tasks_mini.yaml`) tasks.

---

## 1. Official 97-Configuration Salesforce GIFT-Eval Summary

| Metric (↓ lower is better) | Stock `amazon/chronos-bolt-small` | `Axiomorph-ChronosBolt-Small-v1` | Delta vs. Stock | Win Rate |
| :--- | :---: | :---: | :---: | :---: |
| **Normalized CRPS / WQL** | `0.57671` | **`0.56296`** | **`-2.38%`** | **`69/97` (`71.1%`)** |
| **Mean WQL / CRPS** | `0.22946` | **`0.22291`** | **`-2.86%`** | **`69/97`** |
| **Normalized MASE[0.5]** | `0.82210` | `0.82278` | `+0.08%` *(neutral)* | **`58/97` (`59.8%`)** |
| **Mean MSIS** | `32.601` | **`28.131`** | **`-13.71%`** | **`67/97` (`69.1%`)** |

*Context:* At `47.7M` parameters, `Axiomorph-ChronosBolt-Small-v1` (`0.56296` CRPS, `28.131` MSIS) closes **94.4%** of the probabilistic CRPS gap to the `4.3×` larger `205M` stock `amazon/chronos-bolt-base` (`0.56215` CRPS) while outperforming stock `205M` `chronos-bolt-base` on Mean MSIS (`28.131` vs. `29.084`).

Full per-configuration CSV: [`all_results_chronos_bolt_small_v1.csv`](../all_results_chronos_bolt_small_v1.csv)

## 2. Horizon Term & Domain Breakdown (97 Configs)

| Split | Configs | Geom WQL Delta (↓) | WQL Wins | Mean MSIS Delta (↓) | MSIS Wins |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Short** | `55` | **`-0.31%`** | `35/55` | **`-2.10%`** | `25/55` |
| **Medium** | `21` | **`-6.29%`** | `17/21` | **`-22.42%`** | **`21/21` (`100%`)** |
| **Long** | `21` | **`-3.76%`** | `17/21` | **`-24.22%`** | **`21/21` (`100%`)** |

- **Domain Sweep (`7/7` Domains Improved on CRPS / WQL):** Web/CloudOps (`16/20` `-3.99%`), Healthcare (`5/5` `-2.62%`), Energy (`22/32` `-2.49%`), Nature (`9/15` `-2.07%`), Transport (`9/15` `-1.47%`), Econ/Fin (`5/6` `-0.81%`), Sales (`3/4` `-0.02%`).

## 3. Zero-Shot AutoGluon `fev-bench` (`20/20` `tasks_mini.yaml`)

| Metric (↓ lower is better) | Delta vs. Stock `amazon/chronos-bolt-small` | Win Rate |
| :--- | :---: | :---: |
| **SQL (Headline Probabilistic)** | **`-1.15%`** | **`17/20` (`85%`)** |
| **WQL** | **`-1.59%`** | **`16/20` (`80%`)** |
| **MASE** | **`-0.80%`** | **`16/20` (`80%`)** |
| **WAPE** | **`-0.85%`** | **`17/20` (`85%`)** |

## 4. Behavioral & Edge-Case Verification Scorecard

- **Non-Finite Outputs (`NaN`/`Inf`):** `0` across all `13/13` extreme stress cases (flatlines, `1e-6`–`1e8` scales, `>65% NaN`, ultra-short `L=12`, noiseless sine/ramp, long rollouts).
- **Quantile Monotonicity & Scale Equivariance:** `0` outer quantile inversions (`q10 > q90`) and fewer adjacent decile crossings than stock across all `13/13` cases; scale equivariance error `0.0` (`<= 6e-6`) across `1e-6`–`1e8`.
