# `Axiomorph-ChronosBolt-148M-v1` — 97-Config GIFT-Eval & `fev-bench` Report

[← Back to Time-Series Track Dashboard](../README.md)

**Model:** [`axiomorph-research/Axiomorph-ChronosBolt-148M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-148M-v1) *(rev `b01ad513f5`, `147.9M` params [`-28.0%` vs. `205.3M` base], Apache-2.0)*  
**Base Model:** [`amazon/chronos-bolt-base`](https://huggingface.co/amazon/chronos-bolt-base) (`205.3M`, Apache-2.0)  
**Format:** Standard `ChronosBoltPipeline` `safetensors` (`trust_remote_code=False`, zero custom code, native `2048`-step context, `64`-step multi-quantile horizon, `12`-head encoder/decoder attention intact)  
**Zero Test-Data Contamination (`testdata_leakage: "No"`):** Evaluated identically across all 97 official Salesforce GIFT-Eval configurations and 20 unseen AutoGluon `fev-bench` (`tasks_mini.yaml`) tasks.

---

## 1. Official 97-Configuration Salesforce GIFT-Eval Summary

| Model | Params | Norm. CRPS / WQL (↓) | Norm. MASE[0.5] (↓) | Mean WQL (↓) | Median WQL (↓) | Mean MSIS (↓) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `amazon/chronos-bolt-small` *(stock)* | `47.7M` | `0.57671` | `0.82210` | `0.22946` | `0.12778` | `32.601` |
| `amazon/chronos-bolt-base` *(official repo stock)* | `205.3M` | `0.57430` | `0.80759` | `0.22437` | `0.12503` | `32.581` |
| `amazon/chronos-bolt-base` *(paired local eval)* | `205.3M` | `0.56215` | `0.80958` | `0.21920` | — | `29.084` |
| **`Axiomorph-ChronosBolt-148M-v1`** | **`147.9M (-28.0%)`** | **`0.55935`** *(-0.50% paired / -2.60% official)* | `0.81175` | **`0.21927`** | **`0.11325`** | **`26.835`** *(-7.73% paired / -17.64% official)* |

Full per-configuration CSV: [`all_results_chronos_bolt_148m_v1.csv`](../all_results_chronos_bolt_148m_v1.csv)

## 2. Head-to-Head Summary (97 Configurations)

- **vs. Stock `amazon/chronos-bolt-base` (`205.3M`):** **`-0.50%` Norm. CRPS** and **`-7.73%` Mean MSIS** against paired local stock (`-2.60%` CRPS / **`68/97` WQL wins** and `-17.64%` MSIS / **`64/97` wins** against the official GIFT-Eval repository baseline), winning across **all 3 horizon terms** (`short -0.98%`, `medium -5.45%`, `long -3.93%`) and **6/7 domains** (`Web/CloudOps -4.78%`, `Econ/Fin -3.52%`, `Transport -3.40%`, `Healthcare -2.97%`, `Energy -2.59%`, `Sales -0.30%`).
- **vs. Stock `amazon/chronos-bolt-small` (`47.7M`):** **`-3.01%` Norm. CRPS** (**`71/97` WQL wins**), **`-1.26%` Norm. MASE** (**`67/97` wins**), and **`-17.69%` Mean MSIS** (**`82/97` wins**).

## 3. Zero-Shot AutoGluon `fev-bench` (`20/20` `tasks_mini.yaml`)

| Metric (↓ lower is better) | Stock `amazon/chronos-bolt-base` (`205.3M`) | **`Axiomorph-ChronosBolt-148M-v1`** (`147.9M`) | Geom. Delta vs. Stock | Win Rate |
| :--- | :---: | :---: | :---: | :---: |
| **SQL (Headline Probabilistic)** | `1.32332` | **`1.30071`** | **`-1.24%`** | **`15/20` (`75%`)** |
| **WQL** | `0.26413` | **`0.26091`** | **`-1.46%`** | **`14/20` (`70%`)** |
| **MASE** | `1.65850` | **`1.62258`** | **`-0.94%`** | **`14/20` (`70%`)** |
| **WAPE** | `0.32145` | **`0.31883`** | **`-1.03%`** | **`13/20` (`65%`)** |

## 4. Robustness & Edge-Case Verification

- **Non-Finite Outputs (`NaN`/`Inf`):** `0` across all synthetic and production-like telemetry stress probes (`1e-6`–`1e8` scale equivariance error `0.00000`, `0.0` cold-reload diff).
- **Dirty Production Telemetry:** Outperforms stock `amazon/chronos-bolt-base` (`205.3M`) on **4/5** regimes (abrupt step-shift `-12.8%` MAE, weekday/weekend zeros `-11.3%`, extreme outlier spikes `-20.1%`, and `1024`-step long context `-0.93%`).
