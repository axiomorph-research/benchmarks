# Streaming Time-Series Anomaly Detection Benchmarks (`NAB / TSB-AD VUS-PR`)

**Organization:** `axiomorph-research`  
**Latest Method ID:** `Axiomorph-AD-v2` (Strictly Causal Online Streaming Anomaly Detector — Zero Lookahead)  
**Prior Release:** `Axiomorph-AD-v1`  
**Benchmark Hub:** [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks)  
**Contact:** `evals@axiomorph-research.org`

Standardized strictly causal online anomaly detection evaluations across:
1. **Official NeurIPS 2024 `TSB-AD-U-Eva` Univariate Benchmark** (`317` curated streams spanning `23` real-world industrial, spacecraft, cloud, medical, and financial families, scored with official `TSB-AD` v1.5 `get_metrics`),
2. **Official NeurIPS 2024 `TSB-AD-M-Eva` Multivariate Benchmark** (`151` curated multi-channel streams spanning `16` industrial, server, biomedical, and sensor families),
3. **Full Real-World Numenta `NAB` Corpus** (`46` labeled production streams across 5 real domains).

## Verification & Provenance

- **Strictly Causal Streaming Protocol & Zero Held-Out Leakage:** All hyperparameters of `Axiomorph-AD-v2` were frozen exclusively on the disjoint official `TSB-AD-U-Tuning` and `TSB-AD-M-Tuning` splits (`0%` overlap with `-Eva`). Every detector calibrates exclusively on each stream's anomaly-free `tr_<N>` warmup prefix and scores subsequent observations strictly online one step at a time with zero future lookahead.
- **Standardized Official Metrics:** All baselines, `Axiomorph-AD-v1`, and `Axiomorph-AD-v2` are evaluated on identical stream splits using the official `TSB-AD` v1.5 continuous threshold-free **VUS-PR** & **VUS-ROC** metrics alongside AUC-PR and Point AUC-ROC.
- **Disclosure Status:** `Axiomorph-AD-v2` is a proprietary, pre-publication online detector evaluated in black-box streaming mode; complete per-stream evaluation ledgers are published here alongside identical-harness baseline comparisons.

## 1. Official NeurIPS 2024 `TSB-AD-U-Eva` Benchmark (317 Streams, 23 Real-World Families)

Full `1902`-row per-stream ledger archived in [`axiomorph_ad_v2_tsbad_u_317.csv`](axiomorph_ad_v2_tsbad_u_317.csv).

![Axiomorph-AD-v2 Official TSB-AD-U-Eva 317-Stream Summary](tsbad_u_317_v2_summary.png)

### Overall Aggregate (317 Curated Streams)

| Method | Mean VUS-PR (↑) | Mean VUS-ROC (↑) | Mean AUC-PR (↑) | Mean AUC-ROC (↑) |
|---|---:|---:|---:|---:|
| **Axiomorph-AD-v2** | **0.5401** | **0.8521** | 0.4218 | **0.7905** |
| Axiomorph-AD-v1 | 0.5320 | 0.8459 | 0.4372 | 0.7890 |
| Rolling Z-Score | 0.5199 | 0.8428 | 0.4557 | 0.7871 |
| Sub-LOF | 0.4419 | 0.8080 | 0.3164 | 0.6956 |
| Adaptive Kalman (IAKF) | 0.4151 | 0.7627 | 0.3382 | 0.6831 |
| IsolationForest | 0.3953 | 0.8132 | 0.3027 | 0.7020 |

**Headline Result:** `Axiomorph-AD-v2` extends our **#1 overall** univariate record to **`0.5401` VUS-PR** (**`+0.0081`** over `Axiomorph-AD-v1`, **`+36.6%`** over `IsolationForest`, **`+3.9%`** over `Rolling Z-Score`), **#1 VUS-ROC (`0.8521`)**, and **#1 AUC-ROC (`0.7905`)** with a **`200W / 114L` (`63.7%`)** per-stream win-rate over `Axiomorph-AD-v1`.

### Per-Family Mean VUS-PR Across All 23 `TSB-AD-U` Families

| Dataset Family (# Streams) | **`Axiomorph-AD-v2`** | `Axiomorph-AD-v1` | `Rolling Z-Score` | `Sub-LOF` | `Adaptive Kalman (IAKF)` | `IsolationForest` |
|---|---:|---:|---:|---:|---:|---:|
| `CATSv2` (1) | **0.8375** | 0.8233 | 0.7220 | 0.7332 | 0.7161 | 0.5717 |
| `Daphnet` (1) | **0.5518** | 0.5362 | 0.5326 | 0.4308 | 0.4617 | 0.5395 |
| `Exathlon` (30) | 0.9164 | 0.9463 | 0.9498 | 0.4190 | 0.7039 | **0.9716** |
| `IOPS` (15) | 0.6562 | 0.6462 | 0.5792 | **0.6988** | 0.4701 | 0.2470 |
| `LTDB` (8) | 0.3124 | 0.3099 | 0.2955 | **0.4678** | 0.2424 | 0.3249 |
| `MGAB` (3) | 0.0057 | 0.0058 | 0.0056 | **0.0437** | 0.0062 | 0.0062 |
| `MITDB` (6) | 0.2124 | 0.2105 | 0.2088 | **0.2640** | 0.1782 | 0.2072 |
| `MSL` (7) | **0.4241** | 0.4144 | 0.3808 | 0.3735 | 0.3235 | 0.3356 |
| `NAB` (23) | **0.3501** | 0.3325 | 0.2901 | 0.3001 | 0.2177 | 0.3139 |
| `NEK` (7) | **0.9566** | 0.9449 | 0.9134 | 0.8683 | 0.4895 | 0.9381 |
| `OPPORTUNITY` (25) | 0.5881 | 0.5400 | **0.6134** | 0.5473 | 0.0575 | 0.4652 |
| `Power` (1) | 0.0944 | 0.0871 | **0.1703** | 0.1487 | 0.1353 | 0.1611 |
| `SED` (2) | 0.1021 | 0.0640 | 0.0674 | **0.9530** | 0.0812 | 0.0743 |
| `SMAP` (17) | **0.4890** | 0.4537 | 0.4285 | 0.3709 | 0.3601 | 0.2341 |
| `SMD` (33) | **0.6625** | 0.6438 | 0.6242 | 0.4378 | 0.5285 | 0.4867 |
| `SVDB` (14) | 0.2132 | 0.2048 | 0.1974 | **0.3353** | 0.1421 | 0.1997 |
| `SWaT` (1) | **0.1299** | 0.0485 | 0.0372 | 0.0517 | 0.0632 | 0.0412 |
| `Stock` (8) | 0.9341 | 0.9435 | 0.9643 | 0.8934 | **0.9743** | 0.9091 |
| `TAO` (2) | 0.9723 | 0.9867 | **0.9948** | 0.8996 | 0.9806 | 0.9390 |
| `TODS` (13) | 0.7177 | 0.7213 | 0.7367 | 0.7227 | **0.7675** | 0.7482 |
| `UCR` (50) | **0.2166** | 0.2019 | 0.1700 | 0.1556 | 0.1443 | 0.0572 |
| `WSD` (20) | **0.6219** | 0.5953 | 0.5071 | 0.5337 | 0.4059 | 0.2342 |
| `YAHOO` (30) | 0.6893 | 0.7260 | 0.7590 | 0.5590 | **0.8704** | 0.3373 |

## 2. Official NeurIPS 2024 `TSB-AD-M-Eva` Multivariate Benchmark (151 Streams, 16 Real-World Families)

Full `1057`-row per-stream ledger archived in [`axiomorph_ad_v2_tsbad_m_151.csv`](axiomorph_ad_v2_tsbad_m_151.csv).

![Axiomorph-AD-v2 Official TSB-AD-M-Eva 151-Stream Multivariate Summary](tsbad_m_151_v2_summary.png)

### Overall Aggregate (151 Curated Multivariate Streams)

| Method | Mean VUS-PR (↑) | Mean VUS-ROC (↑) | Mean AUC-PR (↑) | Mean AUC-ROC (↑) |
|---|---:|---:|---:|---:|
| **Axiomorph-AD-v2** | **0.4373** | **0.7802** | **0.4153** | **0.7387** |
| Axiomorph-AD-v1 | 0.4302 | 0.7733 | 0.4088 | 0.7342 |
| Rolling Z-Score | 0.4276 | 0.7725 | 0.4093 | 0.7302 |
| Gaussian Covariance (LW) | 0.3987 | 0.7498 | 0.3509 | 0.7002 |
| PCA | 0.3964 | 0.7573 | 0.3460 | 0.7093 |
| IsolationForest | 0.3706 | 0.7553 | 0.3474 | 0.7080 |
| LOF | 0.3333 | 0.7241 | 0.2752 | 0.6492 |

**Headline Result:** `Axiomorph-AD-v2` delivers a **#1 overall 4-for-4 metric sweep** across all 151 multivariate streams — **#1 VUS-PR (`0.4373`**, `+0.0071` vs. `v1`, `+18.0%` vs. `IsolationForest`), **#1 VUS-ROC (`0.7802`)**, **#1 AUC-PR (`0.4153`)**, and **#1 AUC-ROC (`0.7387`)** with an **`89W / 62L` (`58.9%`)** per-stream win-rate over `Axiomorph-AD-v1`.

### Per-Family Mean VUS-PR Across All 16 `TSB-AD-M` Families

| Dataset Family (# Streams) | **`Axiomorph-AD-v2`** | `Axiomorph-AD-v1` | `Rolling Z-Score` | `Gaussian Covariance (LW)` | `PCA` | `IsolationForest` | `LOF` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `CATSv2` (5) | 0.2004 | 0.1842 | 0.2317 | **0.2777** | 0.2264 | 0.1248 | 0.1644 |
| `CreditCard` (1) | 0.3808 | 0.3904 | 0.3774 | 0.3901 | 0.3923 | 0.3965 | **0.3971** |
| `Daphnet` (1) | 0.4896 | 0.4861 | 0.4154 | 0.4429 | 0.4248 | **0.4945** | 0.1723 |
| `Exathlon` (25) | **0.9986** | 0.9982 | 0.9977 | 0.9866 | 0.9966 | 0.9812 | 0.7379 |
| `GECCO` (1) | 0.9767 | 0.9889 | 0.9811 | **0.9941** | 0.9800 | 0.4222 | 0.9795 |
| `GHL` (6) | 0.1517 | **0.2009** | 0.1144 | 0.1903 | 0.1767 | 0.1172 | 0.1370 |
| `Genesis` (1) | 0.0275 | 0.0418 | 0.0360 | **0.1301** | 0.0712 | 0.0154 | 0.0396 |
| `LTDB` (4) | 0.2540 | 0.2579 | 0.2516 | 0.2539 | 0.2512 | 0.2424 | **0.2956** |
| `MITDB` (5) | **0.1736** | 0.1506 | 0.1481 | 0.1506 | 0.1442 | 0.1388 | 0.1687 |
| `MSL` (14) | **0.2570** | 0.2053 | 0.2505 | 0.1809 | 0.1826 | 0.1736 | 0.1773 |
| `OPPORTUNITY` (7) | 0.1907 | 0.2479 | 0.2259 | 0.2557 | 0.3122 | **0.3230** | 0.1943 |
| `SMAP` (25) | **0.2102** | 0.1875 | 0.1956 | 0.1227 | 0.1220 | 0.1248 | 0.1288 |
| `SMD` (20) | **0.5026** | 0.4910 | 0.4617 | 0.3916 | 0.3819 | 0.2368 | 0.2511 |
| `SVDB` (23) | 0.1357 | 0.1315 | 0.1265 | 0.1303 | 0.1286 | 0.1256 | **0.1567** |
| `SWaT` (2) | 0.5331 | 0.5646 | 0.5485 | 0.5831 | 0.5387 | 0.4477 | **0.6376** |
| `TAO` (11) | 0.9971 | 0.9921 | **0.9998** | 0.9000 | 0.8807 | 0.9796 | 0.8781 |

## 3. Full Real-World Numenta `NAB` Corpus (46 Production Streams, 5 Domains)

![Axiomorph-AD-v1 NAB 46-Stream VUS-PR and AUROC Summary](nab46_vus_pr_summary.png)

### Overall Aggregate Across All 46 Real-World NAB Streams

| Method | Mean VUS-PR (↑) | Mean Point AUROC (↑) | Mean Window-F1 (↑) | Event Recall @ 2% FAR (↑) | Per-Stream VUS-PR Win Rate |
|---|---:|---:|---:|---:|---:|
| **Axiomorph-AD-v1** | **0.2705** | **0.6067** | 0.9392 | 86.5% | **23/46 (50.0%)** |
| IsolationForest | 0.2418 | 0.5784 | 0.9141 | 84.5% | 17/46 (37.0%) |
| Rolling Z-Score | 0.2376 | 0.5774 | 0.9413 | 89.9% | 4/46 (8.7%) |
| Adaptive Kalman (IAKF) | 0.1845 | 0.5464 | 0.9613 | 93.6% | 2/46 (4.3%) |

**Key Gains:** `Axiomorph-AD-v1` achieves **`0.2705` Mean VUS-PR** (**`+11.9%`** over `IsolationForest`, **`+13.8%`** over `Rolling Z-Score`, and **`+46.6%`** over `Adaptive Kalman (IAKF)`), wins outright on **`23/46` (`50.0%`)** of individual streams, and ranks **#1 on Point AUROC (`0.6067`)**. Full `184`-row ledger in [`axiomorph_ad_v1_nab46.csv`](axiomorph_ad_v1_nab46.csv).

### Per-Domain NAB Breakdown (Mean VUS-PR / Mean Point AUROC)

| Real-World Domain (# Streams) | **`Axiomorph-AD-v1`** | `IsolationForest` | `Rolling Z-Score` | `Adaptive Kalman (IAKF)` |
|---|---:|---:|---:|---:|
| `realAWSCloudwatch` (16) | **0.2724 / 0.595** | 0.2237 / 0.557 | 0.2260 / 0.560 | 0.1860 / 0.561 |
| `realAdExchange` (6) | **0.2611 / 0.562** | 0.1882 / 0.515 | 0.2159 / 0.522 | 0.2083 / 0.550 |
| `realKnownCause` (7) | **0.2662 / 0.707** | 0.3151 / 0.667 | 0.3001 / 0.670 | 0.1463 / 0.500 |
| `realTraffic` (7) | **0.3740 / 0.632** | 0.2878 / 0.605 | 0.2666 / 0.585 | 0.2110 / 0.547 |
| `realTweets` (10) | **0.2037 / 0.564** | 0.2194 / 0.570 | 0.2052 / 0.568 | 0.1761 / 0.553 |

- **Outright #1 in VUS-PR and Point AUROC** on `realAWSCloudwatch` (16 production AWS cloud metrics), `realAdExchange` (6 online ad-click/CPC feeds), and `realTraffic` (7 Twin Cities highway traffic sensors, **`+30.0%` VUS-PR** over `IsolationForest`), plus **#1 Point AUROC (`0.707`)** on `realKnownCause` (industrial/HVAC/NYC taxi/EC2 failure series).

## Acknowledgments

- **Numenta (`numenta/NAB`)** for the open-source Numenta Anomaly Benchmark real-world labeled streams and standardized anomaly windows.
- **TSB-AD Authors (`TheDatumOrg/TSB-AD`)** for the Volume Under the Surface (`VUS-PR`) evaluation methodology and NeurIPS 2024 `TSB-AD` benchmark suite.

## Citation

```bibtex
@misc{axiomorph_ad_v2_2026,
  author    = {Melcher, Dan and {Axiomorph Research}},
  title     = {{Axiomorph-AD-v2: Strictly Causal Multi-Domain Streaming Anomaly Detection Benchmarks}},
  year      = {2026},
  publisher = {GitHub},
  url       = {https://github.com/axiomorph-research/benchmarks/tree/main/anomaly-detection}
}
```

## License

Benchmark documentation, tables, and plots are released under the Apache License 2.0.
