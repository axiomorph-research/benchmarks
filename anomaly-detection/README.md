# Streaming Time-Series Anomaly & Drift Detection Benchmarks

**Organization:** `axiomorph-research`  
**Latest Flagship Method:** `Axiomorph-Observe-v1.1` (Proprietary / Closed-Weight Strictly Causal Edge Monitor)  
**Prior Baselines:** `Axiomorph-AD-v2`, `Axiomorph-AD-v1`  
**Benchmark Hub:** [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks)  
**Website:** [`https://www.axiomorph-research.org`](https://www.axiomorph-research.org)  
**Contact:** `evals@axiomorph-research.org`

> **Flagship Highlight: `Axiomorph-Observe-v1.1` (Proprietary / Closed-Weight Edge Monitor)**  
> Strictly causal, zero-shot streaming anomaly and agentic drift detector (`5.13 MB INT8` edge ONNX CPU footprint, `~1.2 ms/window` single-core CPU inference). Evaluated end-to-end across **`938` official NeurIPS 2024 `TSB-AD` benchmark streams** (`770` univariate + `168` multivariate) and **`320` real multi-channel LLM runtime drift sessions** with zero test-set tuning and zero lookahead.

![Full Official TSB-AD Summary](tsbad_full_observe_v1p1_summary.png)

---

## 1. Flagship Summary: Full Official NeurIPS 2024 `TSB-AD` (`938` Streams)

All models are evaluated using the official `TSB-AD` `get_metrics` protocol (`VUS-PR`, `VUS-ROC`, `AUC-PR`, `AUC-ROC`) strictly causally on the clean reference prefix `X[:tr]`.

### A. Multivariate Telemetry: Full `TSB-AD-M` (`168` Streams, `16` Domains) & `TSB-AD-M-Eva` (`151` Streams)

| Model | Split | `VUS-PR` (higher is better) | `VUS-ROC` (higher is better) | `AUC-PR` (higher is better) | `AUC-ROC` (higher is better) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **`Axiomorph-Observe-v1.1` (Flagship, `5.13 MB INT8`)** | **Full (`168` streams)** | **`0.4661`** | **`0.8004`** | **`0.4139`** | **`0.7472`** |
| `Axiomorph-Observe-v1.1` (CPU Core) | Full (`168` streams) | `0.4525` | `0.7851` | `0.4107` | `0.7332` |
| Rolling Z-Score | Full (`168` streams) | `0.4134` | `0.7502` | `0.4033` | `0.7114` |
| Gaussian Covariance | Full (`168` streams) | `0.3994` | `0.7558` | `0.3596` | `0.7150` |
| **`Axiomorph-Observe-v1.1` (Flagship, `5.13 MB INT8`)** | **`Eva` (`151` streams)** | **`0.4664`** | **`0.8016`** | **`0.4163`** | **`0.7489`** |
| `Axiomorph-AD-v2` (Prior Baseline) | `Eva` (`151` streams) | `0.4373` | `0.7802` | `0.4153` | `0.7387` |
| `Axiomorph-AD-v1` (Prior Baseline) | `Eva` (`151` streams) | `0.4302` | `0.7733` | `0.4088` | `0.7342` |

### B. Univariate Telemetry: Full `TSB-AD-U` (`770` Streams, `23` Domains) & `TSB-AD-U-Eva` (`319` Streams)

| Model | Split | `VUS-PR` (higher is better) | `VUS-ROC` (higher is better) | `AUC-PR` (higher is better) | `AUC-ROC` (higher is better) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **`Axiomorph-Observe-v1.1` (Flagship)** | **Full (`770` streams)** | **`0.5937`** | **`0.8872`** | **`0.5107`** | **`0.8300`** |
| `Axiomorph-Observe-v1.1` (Edge `INT8`) | Full (`770` streams) | `0.5583` | **`0.8935`** | `0.4750` | **`0.8377`** |
| Rolling Z-Score | Full (`770` streams) | `0.3539` | `0.7984` | `0.3447` | `0.6883` |
| **`Axiomorph-Observe-v1.1` (Flagship)** | **`Eva` (`319` streams)** | **`0.5533`** | **`0.8671`** | **`0.4987`** | **`0.8146`** |
| `Axiomorph-Observe-v1.1` (Edge `INT8`) | `Eva` (`319` streams) | `0.5410` | **`0.8724`** | `0.4835` | **`0.8224`** |
| `Axiomorph-AD-v2` (Prior Baseline) | `Eva` (`317` streams) | `0.5401` | `0.8521` | `0.4218` | `0.7905` |
| `Axiomorph-AD-v1` (Prior Baseline) | `Eva` (`317` streams) | `0.5320` | `0.8459` | `0.4372` | `0.7890` |

---

## 2. Real Multi-Channel Agentic LLM Runtime Drift (`320` Sessions, `50`-Turn Clean Prefix, CPU)

Evaluated on `320` real `8`-channel LLM output telemetry sessions (`50` clean reference turns, `50` evaluation turns; strictly causal, zero future leakage):

| Drift Scenario (`40` sessions each) | Session AUROC vs. Clean | Alert Rate (`alpha = 0.01`) | Alert Rate (`alpha = 0.05`) | Median Detection Latency |
| :--- | :---: | :---: | :---: | :---: |
| `clean_stationary_control` (false-alarm control) | N/A | **`2.5%`** (`1` of `40`) | **`2.5%`** (`1` of `40`) | N/A |
| `silent_system_prompt_edit` | **`1.0000`** | **`100.0%`** | **`100.0%`** | `10.0` turns |
| `silent_model_downgrade_7b_to_1p7b` | **`1.0000`** | **`100.0%`** | **`100.0%`** | `14.5` turns |
| `silent_cross_family_swap` | **`1.0000`** | **`100.0%`** | **`100.0%`** | `12.0` turns |
| `boil_the_frog_gradual_downgrade` | **`0.7581`** | **`47.5%`** | **`52.5%`** | `38.0` turns |
| `silent_w4a16_int4_quant` | **`0.6538`** | `22.5%` | `27.5%` | `31.0` turns |

---

## 3. Prior Real-World NAB Reference (`46` Real Multi-Domain Streams)

| Model | Mean `VUS-PR` (higher is better) | Mean Point `AUROC` (higher is better) | Outright Per-Stream Wins |
| :--- | :---: | :---: | :---: |
| **`Axiomorph-AD-v1`** | **`0.2705`** | **`0.6067`** | **`23` of `46` (`50.0%`)** |
| IsolationForest | `0.2418` | `0.5784` | `17` of `46` (`37.0%`) |
| Rolling Z-Score | `0.2376` | `0.5774` | `4` of `46` (`8.7%`) |
| Adaptive Kalman (IAKF) | `0.1845` | `0.5464` | `2` of `46` (`4.3%`) |

---

## Reproducibility & Per-Stream Ledgers

* Full univariate per-stream metrics (`Observe-v1.1`): [`axiomorph_observe_v1p1_tsbad_u_full.csv`](axiomorph_observe_v1p1_tsbad_u_full.csv) (`770` streams, `2,310` rows)
* Full multivariate per-stream metrics (`Observe-v1.1`): [`axiomorph_observe_v1p1_tsbad_m_full.csv`](axiomorph_observe_v1p1_tsbad_m_full.csv) (`168` streams, `672` rows)
* Historical `Axiomorph-AD-v2` / `v1` ledgers retained intact: `axiomorph_ad_v2_tsbad_u_317.csv`, `axiomorph_ad_v2_tsbad_m_151.csv`, `axiomorph_ad_v1_nab46.csv`
* Cryptographic integrity manifest: [`SHA256SUMS.txt`](SHA256SUMS.txt)
* *Disclosure note:* `Axiomorph-Observe-v1.1` is a proprietary closed-weight monitor; this directory publishes verified black-box evaluation metrics and per-stream scorecards only.
