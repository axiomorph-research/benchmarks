# Axiomorph-Granite-PatchTST-FM-R2-196M-v1

**Hugging Face:** [`axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-196M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-196M-v1)  
**Base Model:** [`axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-v1) / [`ibm-granite/granite-timeseries-patchtst-fm-r2`](https://huggingface.co/ibm-granite/granite-timeseries-patchtst-fm-r2)  
**Parameters:** `195.6M` (`15` Conformer layers, `-49.2%` vs `384.6M` parent, `746 MB` `float32` `safetensors`)  
**License:** Apache-2.0 (`trust_remote_code=False`, native `tsfm_public.PatchTSTFMForPrediction`)  
**Full Ledger:** [`all_results_granite_patchtst_fm_r2_196m_v1.csv`](../all_results_granite_patchtst_fm_r2_196m_v1.csv)

## Official 97/97 Salesforce GIFT-Eval Summary

Evaluated strictly zero-shot across all 97 official `Salesforce/GiftEval` configurations (`Seasonal_Naive` normalization; lower is better):

| Model | Params | Norm CRPS (↓) | Norm MASE (↓) | Mean WQL (↓) | Mean MSIS (↓) | Head-to-Head Wins (196M vs Peer) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `Granite-PatchTST-FM-r2` (IBM parent) | `384.6M` | `0.46717` | `0.68460` | `0.19949` | `19.802` | `39 / 97` |
| **`Axiomorph-Granite-PatchTST-FM-R2-196M-v1`** | **`195.6M`** | **`0.48183`** | **`0.70338`** | **`0.20489`** | **`18.820`** | — |
| `Chronos-2` | `120M` | `0.48542` | `0.69779` | `0.20797` | `19.707` | `50 / 97` |
| `Granite-PatchTST-FM-r1` | `384.6M` | `0.48765` | `0.71706` | `0.20780` | `19.322` | `63 / 97` |
| `Granite-FlowState-r1.1` | — | `0.49013` | `0.70139` | `0.21210` | `31.474` | `66 / 97` |
| `TimesFM-2.5` | `200M` | `0.49029` | `0.70503` | `0.20951` | `22.253` | `64 / 97` |

### Horizon Splits (`97` Configs)

| Horizon | Configs | Norm CRPS (↓) | Norm MASE (↓) | Mean MSIS (↓) |
| :--- | :---: | :---: | :---: | :---: |
| Short | `55` | `0.50134` | `0.67858` | `21.951` |
| Medium | `21` | `0.45737` | `0.72368` | `15.010` |
| Long | `21` | `0.45748` | `0.75105` | `14.429` |
| **Overall** | **`97`** | **`0.48183`** | **`0.70338`** | **`18.820`** |

## Paired `fev-bench` & Efficiency Verification

- **Paired `fev-bench` (`18` tasks vs `384.6M` parent):** Geometric-mean MASE `1.0062x` (`+0.62%`, `7/18` wins; arithmetic mean `1.681` vs `1.710`), SQL `1.0109x` (`+1.09%`, mean `1.3543` vs `1.3536`).
- **Batched GPU Latency (`64 x 1024 -> 96`, NVIDIA A100-80GB `float32`):** `122.1 ms` vs `151.6 ms` (`1.24x` faster).
- **Numerical Reliability:** `0` non-finite outputs, `0` quantile order violations across stress checks, and `0.0` cold-reload parity.
