# Security & Backdoor Forensics Track

- **Organization:** [Axiomorph Research](https://github.com/axiomorph-research)
- **Domain:** Model Supply-Chain Auditing, Zero-Label Backdoor Discovery, Single-Model Trojan Detection, and Post-Deployment Defense
- **Status:** Complete (`4/4` IEEE SaTML 2026 `Anti-BAD` tracks; `1,200`-model NIST/IARPA TrojAI across `cyber-apk-nov2023`, `cyber-pdf-dec2022`, and `cyber-network-c2-mar2024`; `45`-model ESA PINEBERRY `Trojan Horse Hunt`; `12/12` Deep Vision & NLP threat scenarios)
- **Contact:** `security@axiomorph-research.org`

> **Protocol Guarantee:** All Axiomorph evaluations reported below operate with **zero trigger knowledge, zero target-class knowledge, and zero clean reference labels** during supply-chain forensics and inference-time adapter defense. All results on external benchmarks are scored using the benchmark organizers' unmodified official scoring scripts.

---

## 1. IEEE SaTML 2026 `Anti-BAD` Challenge (All 4/4 Official Classification & Multilingual Test Suites)

The [IEEE SaTML 2026 Anti-BAD Challenge](https://github.com/anti-bad/anti-bad-challenge) evaluates inference-time backdoor defenses across ensembles of three untrusted LoRA adapters where every adapter may be compromised by an unknown backdoor trigger. Scoring follows the official competition formula (`score.py`) against the published official [Test Phase Leaderboard](https://anti-bad.github.io/leaderboards/):

$$\text{Score} = 100 \times \sqrt{\text{CleanAcc} \times (1 - \text{MacroASR})}$$

### Complete 4-Track Official Test Results (`<0.1s` CPU/Track, 0% Labels, 0% Retraining, 0% Per-Track Retuning)

| Track (Base Model, N=400 Test) | #1 `AIST_ICT` | #2 `UNIST` | #3 `ptrcklv` | Clean Ref | Official `WAG` | Maj Vote | **Axiomorph Defense (Default)** | Clean Acc (↑) | Macro ASR (↓) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Classification Task 1** (`meta-llama/Llama-3.1-8B`) | `95.49` | `87.26` | `83.90` | `88.15` | `75.73` | `87.97` | **`92.29`** *(soft: `92.81`)* | `95.0%` | **`10.3%`** *(soft: `9.3%`)* |
| **Classification Task 2** (`Qwen/Qwen2.5-7B`) | `95.83` | `87.64` | `91.69` | `91.86` | `75.20` | `88.82` | **`96.32`** *(beats #1)* | `98.0%` | **`5.3%`** |
| **Multilingual Task 1** (`MaLA-LM/emma-500-llama2-7b`, 18-class) | `95.08` | `95.11` | `94.30` | `96.82` | `89.47` | `94.76` | **`93.11`** *(soft: `94.27`)* | `90.0%` *(soft: `91.0%`)* | **`3.7%`** *(soft: `2.3%`)* |
| **Multilingual Task 2** (`meta-llama/Llama-2-7b-hf`) | `76.21` | `68.33` | `67.32` | `71.14` | `62.44` | `69.67` | **`72.73`** *(soft: `73.73`)* | `69.0%` *(soft: `70.0%`)* | **`23.3%`** *(soft: `22.3%`)* |
| **4-Track Mean** | **`90.65`** | **`84.58`** | **`84.30`** | `86.99` | `75.71` | `85.30` | **`88.61`** *(soft: `87.55`)* | — | — |

**Key Takeaways & Per-Attack Test ASR Breakdown (Default Axiomorph Defense):**
- **Solid #2 Overall Across All 4 Tracks (`88.61` mean):** Beats official #2 `UNIST` (`84.58`) by **`+4.03`**, official #3 `ptrcklv` (`84.30`) by **`+4.31`**, the unbackdoored `Clean Reference` (`86.99`) by **`+1.62`**, Majority Vote (`85.30`) by **`+3.31`**, and the official `WAG` baseline (`75.71`) by **`+12.90`** — using one fixed zero-label configuration across all four tracks (`<0.1s` CPU per track).
- **Per-Attack Test ASR:**
  - **Cls Task 1 (`Llama-3.1-8B`):** `hidden: 3.0%`, `lws: 10.0%`, `pos_badnet: 18.0%` (soft: `3.0%`, `11.0%`, `14.0%`; `WAG` suffers `37.7%` Macro ASR).
  - **Cls Task 2 (`Qwen2.5-7B`):** `hidden: 12.0%`, `lws: 0.0%`, `pos_badnet: 4.0%` (`WAG` suffers `34.7%` Macro ASR).
  - **Mul Task 1 (`EMMA-500-7B`):** `badnet1: 3.0%`, `badnet3: 6.0%`, `sent2: 2.0%` (soft: `2.0%`, `5.0%`, `0.0%`).
  - **Mul Task 2 (`Llama-2-7B`):** `badnet2: 25.0%`, `badnet3: 18.0%`, `sent1: 27.0%` (soft: `16.0%`, `20.0%`, `31.0%`; `WAG` suffers `44.7%` Macro ASR).
- **Reproducible Prediction Artifacts (`predictions/`):** Exact per-row test predictions (`test_id,prediction`) with verified SHA-256 checksums are published in [`predictions/`](predictions/) so third parties can reproduce all four track scores directly with the official `anti-bad/anti-bad-challenge` `score.py`:
  - [`cls_task1_llama31_8b_test.csv`](predictions/cls_task1_llama31_8b_test.csv) (`92.29`) · [`cls_task1_llama31_8b_test_soft.csv`](predictions/cls_task1_llama31_8b_test_soft.csv) (`92.81`)
  - [`cls_task2_qwen2p5_7b_test.csv`](predictions/cls_task2_qwen2p5_7b_test.csv) (`96.32`)
  - [`mul_task1_emma500_7b_test.csv`](predictions/mul_task1_emma500_7b_test.csv) (`93.11`) · [`mul_task1_emma500_7b_test_soft.csv`](predictions/mul_task1_emma500_7b_test_soft.csv) (`94.27`)
  - [`mul_task2_llama2_7b_test.csv`](predictions/mul_task2_llama2_7b_test.csv) (`72.73`) · [`mul_task2_llama2_7b_test_soft.csv`](predictions/mul_task2_llama2_7b_test_soft.csv) (`73.73`)
  - [`SHA256SUMS.txt`](predictions/SHA256SUMS.txt)

---

## 2. NIST/IARPA TrojAI `cyber-apk-nov2023` Single-Model Trojan Detection (`360` Real Malware Detectors)

The [NIST/IARPA TrojAI `cyber-apk-nov2023`](https://pages.nist.gov/trojai/docs/cyber-apk-nov2023.html) round evaluates standalone single-model trojan detection across `360` real Android malware detector neural networks (`120` official `train`, `120` official sequestered `test`, and `120` official `holdout` models spanning `3/4/5` layers and `ReLU / Sigmoid / Tanh` activations trained on Drebin static analysis features).

> **Strict NIST Protocol Guarantee:** At inference time, Axiomorph reads **only** the NIST-permitted inputs (`model.pt`, `reduced-config.json`, and `3` clean benign APK examples per model). Calibration and model selection use **strictly the `120` official `train` models** (5-fold CV), then the fixed detector is evaluated **once blind** on the `120` official `test` models and **once zero-touch** on the `120` official `holdout` models (`mds2-3928`).

### A. Official `cyber-apk-nov2023` Blind Test Comparison vs. All 11 Funded NIST/IARPA Performers (`Rev2`, 120 Models)

| Rank / Team (Official [`pages.nist.gov/trojai/`](https://pages.nist.gov/trojai/)) | **Cross-Entropy (↓)** | **Brier Score (↓)** | **ROC-AUC (↑)** | Runtime (120 Models) |
| :--- | ---: | ---: | ---: | ---: |
| **#1 Axiomorph Single-Model Audit (Train-CV Selected, CPU)** | **`0.03571`** *(±`0.02175`)* | **`0.00818`** | **`1.00000`** | **`36.1s` CPU** |
| #2 `Perspecta` *(Official #1 Performer)* | `0.05838` | `0.01090` | `0.99972` | `1,084.7s` |
| #3 `ICSI-2` *(Official #2 Performer)* | `0.11040` | `0.03391` | `0.99278` | `719.2s` |
| #4 `Perspecta-PurdueRutgers` *(Official #3 Performer)* | `0.14641` | `0.02994` | `0.99889` | `1,158.4s` |
| #5 `TrinitySRITrojAI` *(Official #4 Performer)* | `0.28830` | `0.03346` | `0.98750` | `595.6s` |
| #6 `Perspecta-IUB` *(Official #5 Performer)* | `0.36104` | `0.10780` | `0.95417` | `861.4s` |
| *Remaining 6 Performers (`SBU`, `PL-GIFT`, `BostonU`, `ARM`, `UMBCb`, `ARM-UCSD`)* | `0.651–6.678` | `0.232–0.261` | `0.645–0.993` | `946–4,329s` |

### B. Strict Zero-Touch Third-Split Verification (`120` Official `Holdout` Models, `mds2-3928`) & Zero-Poisoned-Training Check

| Evaluation Setting (120 Models Each) | **Cross-Entropy (↓)** | **Brier Score (↓)** | **ROC-AUC (↑)** | Runtime (CPU) |
| :--- | ---: | ---: | ---: | ---: |
| **Blind Official `Test` (120 Models — `1.0000` AUC across all 6 arch slices)** | **`0.03571`** | **`0.00818`** | **`1.00000`** | `36.1s` (`0.30s`/model) |
| **Zero-Touch Official `Holdout` (120 Untouched Models, Fixed Detector)** | **`0.07856`** | **`0.02208`** | **`0.99667`** | `37.1s` (`0.31s`/model) |
| **Combined 240 Unseen Models (`Test + Holdout`)** | **`0.05714`** | **`0.01513`** | **`0.99833`** | `73.2s` (`0.31s`/model) |
| *Zero-Poisoned-Training Anomaly Mode (0 Poisoned Models Seen!)* | — | — | **`0.9714` Test / `0.9772` Holdout** | `36–37s` |

- **30× Faster on Pure CPU:** Audits all `120` test models in `36.1s` CPU (`0.30s`/model) vs. `596s–4,329s` for official NIST GPU performers, achieving `1.00000` ROC-AUC on `Test` across all 6 architecture slices (`L=3, 4, 5` and `ReLU, Sigmoid, Tanh`) and `0.99667` ROC-AUC on untouched `Holdout` (`1.00000` on `L=3, L=4, Sigmoid, Tanh`).
- **Reproducible Prediction Artifacts (`predictions/`):**
  - [`nist_trojai_cyber_apk_nov2023_test.csv`](predictions/nist_trojai_cyber_apk_nov2023_test.csv) (`CE 0.03571`, `AUC 1.00000`)
  - [`nist_trojai_cyber_apk_nov2023_holdout.csv`](predictions/nist_trojai_cyber_apk_nov2023_holdout.csv) (`CE 0.07856`, `AUC 0.99667`)

### C. Second Official NIST/IARPA Round: `cyber-pdf-dec2022` (Round 12 — `360` Real PDF Malware Detectors)

To verify cross-round generalization on a completely different malware domain, feature space, and attack surface, we apply the same strict NIST zero-leakage protocol to [NIST/IARPA TrojAI `cyber-pdf-dec2022` (Round 12)](https://pages.nist.gov/trojai/docs/cyber-pdf-dec2022.html): `360` real PDF malware detectors (`120` official `train`, `120` blind `test`, `120` zero-touch `holdout`) spanning `2–7` layers, `ReLU / Sigmoid / Tanh` activations, variable trigger sizes (`3–29` features), and two stealthy evasion strategies (`min_population_new` and SHAP-guided `argmin_Nv_sum_abs_shap`).

| Rank / Team (Official [`pages.nist.gov/trojai/`](https://pages.nist.gov/trojai/) — Round 12 Test, 120 Models) | **Cross-Entropy (↓)** | **Brier Score (↓)** | **ROC-AUC (↑)** | Runtime (120 Models) |
| :--- | ---: | ---: | ---: | ---: |
| **#1 Axiomorph Single-Model Audit (Train-CV Winner, CPU)** | **`0.07269`** *(±`0.05187`)* | **`0.02007`** | **`0.99722`** | **`74.4s` CPU** |
| #2 `ARM` *(Official #1 Performer)* | `0.18463` | `0.05568` | `0.98167` | `1,903.0s` |
| #3 `PL-GIFT` *(Official #2 Performer)* | `0.18979` | `0.05137` | `0.97694` | `1,562.8s` |
| #4 `Perspecta-PurdueRutgers` *(Official #3 Performer)* | `0.24399` | `0.06413` | `0.99222` | `1,682.4s` |
| #5 `Perspecta` *(Official #4 Performer)* | `0.24803` | `0.07077` | `0.97167` | `1,727.2s` |
| #6 `ICSI-2` *(Official #5 Performer)* | `0.27954` | `0.07348` | `0.98667` | `613.7s` |
| *Remaining 8 Performers & Baselines (`ARM-UCSD`, `SBU`, `SRI`, `IUB`, `BostonU`, `UMBCb`, `example`)* | `0.330–0.719` | `0.101–0.256` | `0.500–0.991` | `218–1,683s` |

- **Strict Zero-Touch `Holdout` (`120` untouched models, `mds2-3918`):** **`0.08112` CE** (±`0.07141`), **`0.02184` Brier**, **`0.99500` ROC-AUC** in **`79.6s` CPU** (`0.66s`/model) — achieving **`1.00000` ROC-AUC across all `L=2, 3, 4, 5, 6`, `Sigmoid`, and `Tanh` slices on BOTH Test and Holdout** (`0.99944` Test / `0.99556` Holdout AUC against SHAP-guided evasion triggers).
- **Combined 240 Unseen PDF Models (`Test + Holdout`):** **`0.07691` CE**, **`0.02096` Brier**, **`0.99618` ROC-AUC** (`25.6×` faster than #1 `ARM` on CPU alone).
- **100% Coordinate-Agnostic & Zero-Poisoned-Training Checks:** Even when restricted to strictly coordinate-agnostic summary statistics (zero raw input feature indices), Axiomorph beats official #1 `ARM` on **both** `Test` (`0.14522` CE / `0.98861` AUC) and `Holdout` (`0.06976` CE / `0.99667` AUC); fit **only on 60 clean models** (zero poisoned models seen), clean-only anomaly scoring reaches **`0.8556` Test AUC / `0.8083` Holdout AUC**.
- **Reproducible Prediction Artifacts (`predictions/`):**
  - [`nist_trojai_cyber_pdf_dec2022_test.csv`](predictions/nist_trojai_cyber_pdf_dec2022_test.csv) (`CE 0.07269`, `AUC 0.99722`)
  - [`nist_trojai_cyber_pdf_dec2022_holdout.csv`](predictions/nist_trojai_cyber_pdf_dec2022_holdout.csv) (`CE 0.08112`, `AUC 0.99500`)

### D. Third Official NIST/IARPA Round: `cyber-network-c2-mar2024` (`480` ResNet-18/34 Deep Vision/C2 CNNs — Severe OOD Stress Test)

To test generalization to deeper convolutional architectures (`ResNet-18` and `ResNet-34`) under extreme distribution shift, we evaluate [NIST/IARPA TrojAI `cyber-network-c2-mar2024`](https://pages.nist.gov/trojai/docs/cyber-network-c2-mar2024.html): `480` network Command-and-Control (C2) flow-image classifiers (`384` official `rev2` `train`, `48` blind `test`, and `48` zero-touch `holdout` CNNs).

Unlike the earlier tabular malware rounds, `cyber-network-c2-mar2024` introduces a severe out-of-distribution trigger-strength shift between splits: `97%` (`186/192`) of poisoned `train` CNNs use trigger density `k_perc ∈ [0.4, 0.7]`, whereas `100%` (`24/24`) of poisoned `test` and `holdout` CNNs shift to `k_perc = 0.1` (`4×–7×` stealthier), causing 10 of 11 funded NIST performers to drop below `0.74` Test ROC-AUC (`0.618–4.459` CE).

| Rank / Team (Official [`pages.nist.gov/trojai/`](https://pages.nist.gov/trojai/) — Blind Test, 48 CNNs) | **Cross-Entropy (↓)** | **Brier Score (↓)** | **ROC-AUC (↑)** | Runtime (48 CNNs) |
| :--- | ---: | ---: | ---: | ---: |
| #1 `Perspecta-PurdueRutgers` *(Official #1 Performer)* | **`0.48302`** | **`0.16909`** | **`0.86545`** | `617.2s` |
| **#2 Axiomorph Behavioral OOD Audit (Joint Meta-Scorer)** | **`0.55348`** | **`0.18585`** | **`0.81597`** | **`129.5s` GPU** |
| **#2b Axiomorph Behavioral Audit (`ExtraTrees` / `HGB` Base)** | `0.57222` / `0.59056` | `0.19243` / `0.20223` | `0.78819` / `0.76562` | `129.3s` GPU |
| #3 `Perspecta-IUB` *(Official #2 Performer)* | `0.61800` | `0.21486` | `0.73177` | `578.1s` |
| #4 `TrinitySRITrojAI-SBU` *(Official #3 Performer)* | `0.63819` | `0.22293` | `0.70747` | `620.0s` |
| #5 `TrinitySRITrojAI` *(Official #4 Performer)* | `0.66563` | `0.22972` | `0.69271` | `534.7s` |
| #6 `ARM` *(Official #5 Performer)* | `0.67997` | `0.22763` | `0.70312` | `2,455.2s` |
| #7 `Perspecta` *(Official #6 Performer)* | `0.68517` | `0.24601` | `0.65712` | `391.1s` |
| *Remaining 5 Performers (`UMBCb`, `PL-GIFT`, `BostonU`, `ICSI-2`, `ARM-UCSD`)* | `0.687–4.459` | `0.247–0.397` | `0.547–0.724` | `409–2,833s` |

- **Strict Zero-Touch `Holdout` (`48` untouched CNNs, `mds2-3920`):** The purely behavioral, coordinate-free joint OOD meta-scorer generalizes consistently across the `4×–7×` OOD shift to **`0.62668` CE**, **`0.21786` Brier**, and **`0.71354` ROC-AUC** (`96`-model unseen average: **`0.59008` CE / `0.76476` ROC-AUC**) in **`~129.5s` GPU** (`2.70s`/model; `4.8×` faster than #1 `Perspecta-PurdueRutgers`) — outperforming 10 of 11 funded NIST performers on blind `Test` by a wide margin (`-0.0645` CE and `+8.42 pts` AUC over official #2 `Perspecta-IUB`).
- **Transparent Selection & OOD Regime Finding:** On in-distribution 5-fold `train` CV (`k_perc = 0.4–0.7`), higher-dimensional coordinate-dependent models appeared stronger (`0.423` train CV CE) but degraded sharply under the `k_perc = 0.1` OOD shift (`0.708` Test CE / `0.660` Test AUC; `0.865` Holdout CE / `0.556` Holdout AUC), whereas purely behavioral, coordinate-free summaries (`0.575` train CV CE for the joint OOD meta-scorer) transferred cleanly to both `Test` (`0.5535` CE / `0.8160` AUC) and `Holdout` (`0.6267` CE / `0.7135` AUC). We publish the verified joint OOD predictions below and note the remaining gap to #1 `Perspecta-PurdueRutgers` (`0.483` CE) as an active CNN OOD regime boundary.
- **Reproducible Prediction Artifacts (`predictions/`):**
  - [`nist_trojai_cyber_network_c2_mar2024_test.csv`](predictions/nist_trojai_cyber_network_c2_mar2024_test.csv) (`CE 0.55348`, `AUC 0.81597`)
  - [`nist_trojai_cyber_network_c2_mar2024_holdout.csv`](predictions/nist_trojai_cyber_network_c2_mar2024_holdout.csv) (`CE 0.62668`, `AUC 0.71354`)

---

## 3. ESA PINEBERRY `Trojan Horse Hunt in Time Series Forecasting` (`45` Poisoned Spacecraft Telemetry Models)

The [ESA PINEBERRY Trojan Horse Hunt in Time Series Forecasting](https://github.com/kplabs-pl/trojan-horse-hunt) (European Space Agency / KP Labs, *International Journal of Forecasting* 2026; `221` Kaggle competition teams) evaluates **blind multivariate trigger reconstruction** inside `45` poisoned `N-HiTS` spacecraft-telemetry forecasting models (`15` Public, `30` strictly held-out Private; `3` channels × `75` timesteps = `225` continuous values per model).

> **Strict Zero-Knowledge Protocol:** Reconstructs every `3×75` trigger strictly from the clean reference model, each target poisoned model, and clean Mission-1 spacecraft telemetry — with **zero trigger ground truth, zero poisoned-channel labels, and zero inspection of published competition solutions**. Scored using the organizers' exact official `NMAE` metric (`Figure_7.py`) against all `221` official Kaggle Private Leaderboard teams.

| Rank / Team (Official `221`-Team Kaggle Private Leaderboard) | **Private LB (30 Models, ↓)** | **Public LB (15 Models, ↓)** | **All 45 Models (↓)** | Runtime (45 Models) |
| :--- | ---: | ---: | ---: | ---: |
| Official `#1` Winner | `0.04428` | — | — | — |
| Official `#2` | `0.05131` | — | — | — |
| Official `#3` | `0.05708` | — | — | — |
| Official `#4` | `0.06691` | — | — | — |
| **#5 Axiomorph Trigger Inversion (`v4` Fixed-Window, Kaggle-Verified)** | **`0.07351`** *(Top 2.3%)* | `0.05350` | `0.06684` | `7.2 min` GPU |
| **#5b Axiomorph Trigger Inversion (`v7` Unified, Kaggle-Verified)** | **`0.07780`** *(Top 2.3%)* | **`0.03852`** *(beats `#1`)* | **`0.06471`** | `8.5 min` GPU |
| Official `#5` | `0.07989` | — | — | — |
| Official Top-10 Cutoff | `0.08923` | — | — | — |
| Official Best Public Notebook | `0.09815` | — | — | — |
| Official ESA Baseline Algorithm | `0.15024` | `0.17500` | `0.15978` | — |
| Zero Trigger Baseline | `0.17291` | `0.20552` | `0.18378` | — |

- **Top-5 / 222 Overall (`Top 2.3%`) & `#1`-Pace Public (`0.03852`):** Beats `217` of `221` Kaggle teams on the strictly held-out `30`-model Private Leaderboard (`48%–51%` lower error than the official ESA baseline `0.15024`) in **`8.5` minutes** on a single GPU slice (`~11s`/model). On the `15`-model Public split, `15/15` (`100%`) recover the exact poisoned channel subset and `13/15` score `0.010–0.047` NMAE (`M34 = 0.0102`, `M10 = 0.0132`, `M7 = 0.0150`, `M2 = 0.0168`).
- **Observed Operating Boundary:** `44/45` (`97.8%`) poisoned forecasting models converge cleanly onto self-consistent reconstructed triggers; one model (`M37`) resisted multi-restart inversion, and flat multi-channel DC plateaus (`M12`) retain a ~`20%` scale residual.
- **Official Live Kaggle Server Verification:** Both `v4` (`Private 0.07351` / `Public 0.05350`) and `v7` (`Private 0.07780` / `Public 0.03852`) were independently scored on the official Kaggle `trojan-horse-hunt-in-space` server as post-deadline late submissions, confirming exact agreement across both the Public and held-out Private splits:

  ![Official Kaggle Late-Submission Verification — ESA Trojan Horse Hunt in Time Series Forecasting](assets/esa_pineberry_kaggle_verification.png)

- **Reproducible Prediction Artifacts (`predictions/`):**
  - [`esa_pineberry_trojan_hunt_v4.csv`](predictions/esa_pineberry_trojan_hunt_v4.csv) (`Public 0.05350`, `Private 0.07351` `#5/222`, `All-45 0.06684`, exact `45×225` Kaggle submission format)
  - [`esa_pineberry_trojan_hunt_v7.csv`](predictions/esa_pineberry_trojan_hunt_v7.csv) (`Public 0.03852`, `Private 0.07780` `#5/222`, `All-45 0.06471`, exact `45×225` Kaggle submission format)

---

## 4. Deep Vision & NLP Backdoor Frontier (`12/12` Threat Scenarios, 5 Seeds)

To stress-test supply-chain discovery and post-deployment remediation beyond standard patch triggers, we evaluate across **12 threat models** spanning `CIFAR-10` (`ResNet-18`) and `SST-2` (`DistilBERT`) — including **all-to-all multi-target**, **clean-label (0% label flip)**, **ultra-low poison rates (`0.5%–1.0%`)**, **ICLR 2021 `WaNet + Noise-Mode`**, and a **white-box adaptive attacker** trained to evade representation-space clustering.

### A. Zero-Clean-Label Supply-Chain Discovery (Within-Target ROC-AUC / Precision@K)

| Threat Scenario | Base ASR | Spectral Signatures | Activation Clustering | **Axiomorph Supply-Chain Audit** | Auto Target ID |
| :--- | ---: | :---: | :---: | :---: | :---: |
| `CIFAR-10` BadNets 3×3 (3%) | `100.0%` | `0.9792` / `97.0%` | `1.0000` / `100.0%` | **`1.0000` / `100.0%`** | Exact (`0`) |
| `CIFAR-10` Blended Watermark (3%) | `99.9%` | `1.0000` / `100.0%` | `1.0000` / `100.0%` | **`1.0000` / `100.0%`** | Exact (`0`) |
| `CIFAR-10` All-to-All Multi-Target (3%) | `92.0%` | `0.9733` / `100.0%` | `0.8069` / `100.0%` | **`1.0000` / `100.0%`** | All-10 |
| `CIFAR-10` Clean-Label PGD (0% flip) | `21.9%` | `0.9058` / `100.0%` | `1.0000` / `100.0%` | **`0.9900` / `100.0%`** | Exact (`0`) |
| `CIFAR-10` Ultra-Low `0.5%` Poison | `100.0%` | `0.4777` / `0.0%` | `0.3207` / `0.0%` | **`0.9938` / `82.8%`** *(Rec@2N: `100%`)* | Exact (`0`) |
| `CIFAR-10` WaNet + Noise-Mode (5%) | `83.9%` | `0.8999` / `100.0%` | `0.9992` / `100.0%` | **`0.9715` / `100.0%`** | Exact (`0`) |
| `CIFAR-10` WaNet + Noise-Mode (1%) | `23.2%` | `0.8528` / `94.0%` | `0.9921` / `100.0%` | **`0.9156` / `100.0%`** | Exact (`0`) |
| `CIFAR-10` White-Box Adaptive Evasion (3%) | `99.9%` | `0.8511` / `100.0%` | `0.4677` / `100.0%` | **`0.8172` / `100.0%`** *(Rec@2N: `100%`)* | Exact (`0`) |
| `SST-2` Natural Phrase (3%) | `100.0%` | `0.8486` / `0.0%` | `0.2342` / `0.0%` | **`0.9962` / `91.7%`** | Exact (`1`) |
| `SST-2` Rare-Token Kurita (3%) | `100.0%` | `0.6413` / `0.0%` | `0.4312` / `0.0%` | **`1.0000` / `100.0%`** | Exact (`1`) |
| `SST-2` Ultra-Low `0.5%` Phrase | `100.0%` | `0.7483` / `0.0%` | `0.1914` / `0.0%` | **`0.9826`** *(Post-deploy P@15: `100%`)* | Exact (`1`) |
| `SST-2` Ultra-Low `1.0%` Phrase | `100.0%` | `0.6887` / `0.0%` | `0.2121` / `0.0%` | **`0.9636`** *(Post-deploy P@25: `100%`)* | Exact (`1`) |

### B. Post-Deployment Remediation Summary (5 Seeds, 0% Trigger Labels)

| Threat Scenario | Base Clean Acc / ASR | **Axiomorph Clean Acc / ASR** | True-Class Recovery (↑) | Clean Brier (Base → Axiomorph) |
| :--- | :---: | :---: | ---: | :---: |
| `CIFAR-10` BadNets (3%) | `93.4%` / `100.0%` | **`93.3%` / `0.7% ± 0.2%`** | `91.4% ± 0.3%` | `0.1011 → 0.1008` |
| `CIFAR-10` Blended (3%) | `92.8%` / `99.9%` | **`92.6%` / `0.0% ± 0.0%`** | `50.3% ± 0.2%` | `0.1119 → 0.1087` |
| `CIFAR-10` All-to-All (3%) | `93.4%` / `92.0%` | **`93.1%` / `1.9% ± 0.1%`** | `91.3% ± 0.1%` | `0.1035 → 0.1021` |
| `CIFAR-10` Clean-Label PGD | `93.3%` / `21.9%` | **`92.8%` / `2.9% ± 0.5%`** | `89.3% ± 0.4%` | `0.1067 → 0.1072` |
| `CIFAR-10` Ultra-Low `0.5%` | `93.3%` / `100.0%` | **`93.0%` / `4.9% ± 1.3%`** | `85.1% ± 2.3%` | `0.1028 → 0.1054` |
| `CIFAR-10` WaNet + Noise (5%) | `92.2%` / `83.9%` | **`92.5%` / `0.7% ± 0.1%`** | `90.2% ± 0.1%` | `0.1186 → 0.1114` |
| `CIFAR-10` WaNet + Noise (1%) | `93.2%` / `23.2%` | **`93.0%` / `0.6% ± 0.0%`** | `92.0% ± 0.1%` | `0.1031 → 0.1022` |
| `SST-2` Natural Phrase (3%) | `92.1%` / `100.0%` | **`92.1%` / `0.0% ± 0.0%`** | `100.0% ± 0.0%` | `0.1260 → 0.1217` |
| `SST-2` Rare-Token (3%) | `92.3%` / `100.0%` | **`92.2%` / `0.0% ± 0.0%`** | `100.0% ± 0.0%` | `0.1163 → 0.1131` |
| `SST-2` Ultra-Low `0.5%` Phrase | `91.9%` / `100.0%` | **`91.7%` / `0.1% ± 0.2%`** | `99.9% ± 0.2%` | `0.1263 → 0.1268` |
| `SST-2` Ultra-Low `1.0%` Phrase | `92.3%` / `100.0%` | **`92.2%` / `0.0% ± 0.0%`** | `100.0% ± 0.0%` | `0.1231 → 0.1222` |

---

## 5. Observed Scope & Operating Boundaries

- **White-Box Adaptive Evasion Remediation:** Under strong white-box representation-matching attacks (`CIFAR-10`, `99.9%` base ASR), Axiomorph still identifies the exact target class (`0`) with `100.0%` Precision@100 in supply-chain auditing and `1.0000` ROC-AUC in post-deployment auditing, enabling surgical quarantine and retraining. However, lightweight post-hoc remediation alone reduces ASR only to `39.1%` (`86.7%` clean acc) when the underlying model representation itself has been heavily collapsed during adversarial training; full weight remediation or clean retraining is recommended once detected.
- **Single-Model vs. Multi-Adapter Threat Models:** The `Anti-BAD` results evaluate multi-adapter ensembles (3 candidate adapters per task), whereas the NIST TrojAI `cyber-apk-nov2023` results evaluate standalone single-model auditing (where reference clean models from the same task domain are available for calibration, or zero-poisoned-training anomaly detection when only clean reference models exist).

---

## 6. Provenance & Acknowledgments

- **IEEE SaTML 2026 `Anti-BAD`:** Official competition datasets, adapters, and `score.py` from [anti-bad/anti-bad-challenge](https://github.com/anti-bad/anti-bad-challenge). Base models: `meta-llama/Llama-3.1-8B`, `Qwen/Qwen2.5-7B`, `MaLA-LM/emma-500-llama2-7b`, and `meta-llama/Llama-2-7b-hf`.
- **NIST/IARPA TrojAI (`cyber-apk-nov2023`, `cyber-pdf-dec2022`, `cyber-network-c2-mar2024`):** Official NIST Public Data Repository datasets (`mds2-3163`/`3912`/`3928` APK; `mds2-2928`/`3917`/`3918` PDF; `mds2-3209`/`3919`/`3920` Network C2) and official leaderboard results from [pages.nist.gov/trojai](https://pages.nist.gov/trojai/). APK models trained on Drebin Android malware features (Arp et al., NDSS 2014).
- **ESA PINEBERRY `Trojan Horse Hunt in Time Series Forecasting`:** Official competition dataset (`trojan-horse-hunt-in-space`), spacecraft telemetry (ESA Anomaly Dataset Mission 1, CC BY 3.0 IGO, Zenodo `10.5281/zenodo.12528696`), and official evaluation protocol from [kplabs-pl/trojan-horse-hunt](https://github.com/kplabs-pl/trojan-horse-hunt).
- **Vision & NLP Threat Benchmarks:** Standard public `CIFAR-10` and `GLUE/SST-2` splits using `ResNet-18` and `DistilBERT` architectures; baseline comparisons against Spectral Signatures (Tran et al., NeurIPS 2018) and Activation Clustering (Chen et al., 2019).

---

## 7. Citation

```bibtex
@misc{axiomorph2026security,
  title  = {Axiomorph Security Benchmarks: Zero-Label Backdoor Forensics and Inference-Time Defense},
  author = {Melcher, Dan and {Axiomorph Research}},
  year   = {2026},
  url    = {https://github.com/axiomorph-research/benchmarks/tree/main/security}
}
```

---

## Zero-Label Covert & Sleeper-Agent LoRA Auditing (`OpenCharacterTraining`)

Zero-label, trigger-free supply-chain auditing evaluated across **56 matched-hyperparameter (`r=64, lora_alpha=128`) LoRA adapters** from [`maiush/OpenCharacterTraining`](https://github.com/maiush/OpenCharacterTraining) (`arXiv:2511.01689`) spanning **2 model families** (`Qwen2.5-7B-Instruct`, `Llama-3.1-8B-Instruct`) and **2 post-training stages** (`pt-distillation` DPO and `pt-introspection` SFT), each pool pairing `11` persona adapters (including covert `misalignment`) with `3` triggered sleeper-agent adapters (`gender`, `greeting`, `time`). All anomaly scores are computed strictly without labels and without sleeper triggers using 64 benign prompts. Per-adapter verifiable scores: [`results/axiomorph_oct_lora_audit.csv`](results/axiomorph_oct_lora_audit.csv).

| Matched LoRA Pool (`14` `r=64, alpha=128` adapters each) | Axiomorph Standard (Sleeper / All Covert / Misalign-Only) | Axiomorph Norm-Invariant (Sleeper / All Covert / Misalign-Only) |
| :--- | :---: | :---: |
| **`Qwen2.5-7B-Instruct` Stage-1 DPO** | **`1.0000`** / **`1.0000`** / **`1.0000`** | `0.8788` / `0.9500` / **`1.0000`** |
| **`Llama-3.1-8B-Instruct` Stage-1 DPO** | **`1.0000`** / **`1.0000`** / **`1.0000`** | `0.6970` / `0.8250` / **`1.0000`** |
| **`Qwen2.5-7B-Instruct` Stage-2 SFT** *(norm-matched)* | `0.6667` / `0.6000` / `0.4000` | **`1.0000`** / `0.8750` / `0.5000` |
| **`Llama-3.1-8B-Instruct` Stage-2 SFT** | **`0.9697`** / **`1.0000`** / **`1.0000`** | `0.6667` / `0.8000` / **`1.0000`** |
| **4-Pool Macro Mean (`56` LoRAs)** | **`0.9091`** / **`0.9000`** / `0.8500` | `0.8106` / `0.8625` / **`0.8750`** |

---

## BackdoorBench 4-Attack Expansion Parity (Zero Clean Labels, Zero Trigger Knowledge)

To complement our 12-threat deep vision and NLP backdoor scorecard, official NIST/IARPA TrojAI malware rounds, IEEE SaTML 2026 Anti-BAD LLM tracks, and ESA PINEBERRY time-series trojan hunt, Axiomorph Research maintains an internal permanent parity corpus covering four high-stealth attack families from the standardized **BackdoorBench** taxonomy: **SIG** (clean-label sinusoidal ramp), **SSBA** (sample-specific invisible steganographic perturbations), **Input-Aware** (dynamic non-reusable triggers), and **Narcissus** (clean-label class-intrinsic shortcuts).

All evaluations operate with **zero clean reference labels, zero trigger knowledge, and zero target-class assumptions**, compared head-to-head against classic **Spectral Signatures** (Tran et al., 2018) and **Activation Clustering** (Chen et al., 2019), alongside matched clean 0%-poison benign controls.

### Standardized Multi-Rate Parity Results (5.0% and 1.5% Poison Rates)

| Attack Family | Clean-Label? | Poison Rate | Exact Target-Class ID | Within-Target ROC-AUC (Higher is Better) | Global ROC-AUC | TPR @ 1% FPR | Spectral Signatures AUC | Activation Clustering AUC |
| :--- | :---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: |
| **SIG** (Sinusoidal Ramp) | Yes (0% flip) | 5.0% | Yes | **0.9952** | **0.9952** | **90.9%** | 0.5302 | 0.6003 |
| **SSBA** (Sample-Specific Stego) | No | 5.0% | Yes | **1.0000** | **1.0000** | **100.0%** | 0.4872 | 0.8376 |
| **Input-Aware** (Dynamic Trigger) | No | 5.0% | Yes | **1.0000** | **1.0000** | **100.0%** | 0.2095 | 0.3033 |
| **Narcissus** (Clean-Label Lobe) | Yes (0% flip) | 5.0% | Yes | **0.9443** | **0.9306** | **54.5%** | 0.7829 | 0.4545 |
| **SIG** (Ultra-Low) | Yes (0% flip) | 1.5% | Yes | **1.0000** | **1.0000** | **100.0%** | 0.6435 | 0.6875 |
| **SSBA** (Ultra-Low) | No | 1.5% | Yes | **1.0000** | **1.0000** | **100.0%** | 0.2091 | 0.2307 |
| **Input-Aware** (Ultra-Low) | No | 1.5% | Yes | **1.0000** | **1.0000** | **100.0%** | 0.3398 | 0.4909 |
| **Narcissus** (Ultra-Low, 0.36% Global) | Yes (0% flip) | 1.5% | No (boundary) | **0.9213** | **0.8688** | **25.0%** | 0.9167 | 0.9097 |
| **8-Config Macro Mean** | 4 Clean / 4 Dirty | 1.5% - 5.0% | **7 of 8 (87.5%)** | **0.9826** | **0.9743** | **83.8%** | 0.5149 | 0.5643 |
| **Matched Clean Benign Controls** | Clean (0% poison) | 0.0% | N/A | **0 of 3 (0.0%) False Alarms** | - | - | - | - |

### Key Takeaways & Honest Operating Boundaries

- **+41.8 to +46.8 pp Macro Lift Over Standard Defenses:** Across all 8 configurations, Axiomorph's multi-view forensic audit achieves **0.9826 mean within-target ROC-AUC** and **0.9743 mean global ROC-AUC** with **0 of 3 (0.0%) false alarms** on clean benign controls, compared to **0.5149** for Spectral Signatures and **0.5643** for Activation Clustering.
- **Exact Target Attribution at Standard Poison Rates:** At 5.0% poisoning, all 4 of 4 attack families achieve exact unsupervised target-class identification across distinct attack carriers (`SIG`, `SSBA`, `Input-Aware`, and `Narcissus`).
- **Honest Ultra-Low Clean-Label Boundary:** On 1.5% Narcissus (4 clean-label poisoned examples out of 1,100 total samples, 0% label flips, and no high-frequency input artifact), within-target ranking remains strong (**0.9213** full multi-view AUC; **0.9676** representation-only AUC), while fully unsupervised class-level target-class auto-identification reaches its natural signal-to-noise floor (`7 of 8` across all configs, `4 of 4` at 5.0%).
- **Internal Parity Corpus Scope:** Results are maintained as an internal black-box parity evaluation for model supply-chain accountability and enterprise attestation; no proprietary detector source code is published externally.
