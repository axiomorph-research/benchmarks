# `Axiomorph-Granite-PatchTST-FM-R2-v1` — 97-Config GIFT-Eval & `fev-bench` Report

**Model:** [`axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-v1)  
**Base Model:** [`ibm-granite/granite-timeseries-patchtst-fm-r2`](https://huggingface.co/ibm-granite/granite-timeseries-patchtst-fm-r2) (`384.6M` Conformer, Apache-2.0)  
**Format:** Standard `float32` `safetensors` (`trust_remote_code=False`, zero custom code, `0%` parameter or inference overhead)  
**Zero Test-Data Contamination (`testdata_leakage: "No"`):** Evaluated identically across all 97 official Salesforce GIFT-Eval configurations and 18 compatible unseen AutoGluon `fev-bench` (`tasks_mini.yaml`) tasks.

---

## 1. Official 97-Configuration Salesforce GIFT-Eval Summary

Evaluated in `float32` using the official `SalesforceAIResearch/gift-eval` harness (`seasonal_naive` normalization):

| Metric (↓ lower is better) | Stock `granite-timeseries-patchtst-fm-r2` | `Axiomorph-Granite-PatchTST-FM-R2-v1` | Delta vs. Stock | Win Rate |
| :--- | :---: | :---: | :---: | :---: |
| **Normalized CRPS / WQL** | `0.46713` | **`0.46541`** | **`-0.37%`** | **`54/97` (`55.7%`)** |
| **Normalized MASE[0.5]** | `0.68342` | **`0.68128`** | **`-0.31%`** | **`57/97` (`58.8%`)** |
| **Mean WQL / CRPS** | `0.19949` | **`0.19883`** | **`-0.33%`** | **`54/97`** |
| **Mean MSIS** | `20.239` | **`18.861`** | **`-6.81%`** | `38/97` *(sweeps `3/3` terms)* |

Full per-configuration CSV: [`all_results_granite_patchtst_fm_r2_v1.csv`](../all_results_granite_patchtst_fm_r2_v1.csv)

## 2. Horizon Term & Domain Breakdown (97 Configs)

| Split | Configs | Norm CRPS Delta (↓) | WQL Wins | Mean MSIS Delta (↓) | MSIS Wins |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Short** | `55` | **`-0.75%`** | **`34/55`** | **`-9.22%`** | `25/55` |
| **Medium** | `21` | `+0.15%` | `10/21` | **`-0.56%`** | `6/21` |
| **Long** | `21` | `+0.12%` | `10/21` | **`-1.83%`** | `7/21` |

- **Strongest Domains (Normalized CRPS):** Econ/Fin **`-3.61%`** (`4/6`), Sales **`-2.84%`** (`3/4`), Healthcare **`-1.99%`** (`4/5`), Transport **`-0.40%`** (`12/15`). Remaining domains near parity: Nature `+0.08%` (`7/15`), Energy `+0.20%` (`15/32`), Web/CloudOps `+0.32%` (`9/20`).

## 3. Zero-Shot AutoGluon `fev-bench` (`18/18` Compatible `tasks_mini.yaml`)

| Metric (↓ lower is better) | Delta vs. Stock `granite-timeseries-patchtst-fm-r2` | Win Rate |
| :--- | :---: | :---: |
| **SQL (Headline Probabilistic)** | **`-1.39%`** | **`11/18` (`61.1%`)** |
| **WQL** | **`-1.47%`** | **`12/18` (`66.7%`)** |
| **MASE** | **`-0.68%`** | `8/18` |
| **WAPE** | **`-0.63%`** | **`10/18` (`55.6%`)** |

## 4. Behavioral & Edge-Case Verification Scorecard

- **Non-Finite Outputs (`NaN`/`Inf`):** `0` across all `13/13` extreme stress cases (constant flatlines, `1e-6`–`1e8` scales, `>65%` NaN gaps, ultra-short contexts, noiseless sine/ramp curves, and long rollouts).
- **Quantile Monotonicity & Edge-Case Parity:** `0` adjacent or outer quantile crossings (`max_inv = 0.0`); outperforms stock on constant flatline stability (`0.00188` vs. `0.00198`), micro-scale `1e-6` stability (`0.00563` vs. `0.00588`), `1e8` scale equivariance (`0.0`), and noiseless linear ramp MAE (`0.165` vs. `0.303`). Keep weights in **`float32`** during inference (`granite-tsfm >= 0.3.9`).
