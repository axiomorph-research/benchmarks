# Axiomorph Research — Public Benchmarks & Model Releases

**Organization:** `axiomorph-research`  
**Focus:** Post-training optimization, weight-space adaptation, compression, and probabilistic calibration of foundation models  
**Hugging Face:** [`huggingface.co/axiomorph-research`](https://huggingface.co/axiomorph-research)  
**Contact:** `feedback@axiomorph-research.org` | `evals@axiomorph-research.org` | `contact@axiomorph-research.org`

To keep verification provenance explicit, tracks are separated into four tiers:
1. [**Third-Party Verified / Merged Open-Weight Releases**](#1-third-party-verified--merged-open-weight-releases) — External maintainer verified or merged into official leaderboard repositories (`trust_remote_code=False` Hugging Face weights).
2. [**Open-Weight Releases Pending Upstream Review**](#2-open-weight-releases-pending-upstream-review) — Public, independently reproducible Hugging Face checkpoints and datasets with active upstream leaderboard PRs/issues.
3. [**Self-Reported & Proprietary Method Evaluations (Black-Box)**](#3-self-reported--proprietary-method-evaluations-black-box) — Pre-publication / closed-method evaluations on standard public harnesses with full archived CSV ledgers (no public weights or code).
4. [**Archived / Unreviewed External Submissions**](#4-archived--unreviewed-external-submissions) — Releases whose upstream PRs were closed without review, retired, or superseded.

*(Operational real-time forecast feeds live separately in [`axiomorph-research/helio-est-1-feeds`](https://github.com/axiomorph-research/helio-est-1-feeds) and [`axiomorph-research/astro-est-1-feeds`](https://github.com/axiomorph-research/astro-est-1-feeds) rather than this benchmark ledger. All **Standing** columns record exact verified placement/bracket at the stated release or evaluation date.)*

---

## 1. Third-Party Verified / Merged Open-Weight Releases

| Published | Updated | Track | Released Checkpoint(s) | Standing (at Release) | Key Verified Metrics | External Verification / Upstream Status |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| 2026-12-13 | 2026-12-17 | [**Reward Models (`reward-models/`)**](reward-models/README.md) | [`Axiomorph-RM-Qwen3-1.7B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v1) | **`#1` `<=3B` `RM-Bench`** *(81.43 Difficulty / 80.8 Macro; Hard 71.36 > `4B` 67.9)* · **`+1.21` over LB `#49` base** *(RB2, 2026-12-13)* | **69.39** *(Ai2 RB2)* · **81.43** *(RM-Bench)* · **66.45** *(JudgeBench)* | **Ai2 Verified & Merged** ([`allenai/reward-bench#306`](https://github.com/allenai/reward-bench/pull/306) `ADDITIONAL_RESULTS.md`) |
| 2026-12-14 | 2026-12-16 | [**Compact Text Embeddings (`embeddings/`)**](embeddings/README.md) | [`Axiomorph-BGE-Base-99M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-BGE-Base-99M-v1) · [`Arctic-Embed-99M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Arctic-Embed-99M-v1) *(`<100M` Total / `76M` Active)* | **`Arctic-99M:` `#1` `<100M` Total Retrieval** *(56.97, +2.12 vs `#2`)* <br> **`BGE-99M:` `#1` `<100M` Total PairClassification** *(86.28)* · **`#2` `<100M` Total Mean Task** *(64.95)* · **`#3` Borda** *(2026-12-16)* | **BGE-99M:** **64.95** Task · **60.57** Type <br> **Arctic-99M:** **60.99** Task · **56.97** Retrieval | **Merged (Registry + Results)** ([`mteb#6274`](https://github.com/embeddings-benchmark/mteb/pull/6274) · [`results#922`](https://github.com/embeddings-benchmark/results/pull/922)) |
| 2026-12-15 | 2026-12-17 | [**Compact Text Embeddings (`embeddings/`)**](embeddings/README.md) | [`Axiomorph-Harrier-250M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Harrier-250M-v1) *(`250M` Total / `82M` Active, `32K` MIT)* | **`#1` `<100M` Active Params** *(82.08M active: 67.09 Task / 62.09 Type vs `#2` 65.93 / 61.40)* <br> **`#3` `<=250M` Total** *(**`#2`** MIT/Apache-2.0, 2026-12-17)* | **67.09** Task · **62.09** Type · **54.27** Retrieval | **Merged (Registry + Results)** ([`mteb#6295`](https://github.com/embeddings-benchmark/mteb/pull/6295) · [`results#926`](https://github.com/embeddings-benchmark/results/pull/926)) |
| 2026-12-13 | 2026-12-20 | [**Time-Series Forecasting (`time-series/`)**](time-series/README.md) | [`Axiomorph-TiRex2-v1`](https://huggingface.co/axiomorph-research/Axiomorph-TiRex2-v1) *(`82.5M`)* · [`Chronos2-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v1) *([`v3`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v3) rec.)* · [`Chronos2-99M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-99M-v1) *(`<100M`; [`v2`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-99M-v2) rec.)* · [`TimesFM2.5-v1`](https://huggingface.co/axiomorph-research/Axiomorph-TimesFM2.5-v1) *(`200M`)* | **4/4 beat official upstream bases on live Salesforce `GIFT-Eval`** *(203 models, 2026-12-18)* <br> **`TiRex2-v1` (`82.5M`):** `#32/132` non-agentic (`#74/203` overall, `+2` vs stock) <br> **`Chronos2-v1` / `99M-v1`:** **`+20` / `+13` spots** above `119.5M` stock (`#93` / `#100` vs `#113`) <br> **`TimesFM2.5-v1`:** **`+4` spots** above stock (`#119` vs `#123`) | **TiRex-2 (`82.5M`):** **0.4657 CRPS** · **0.6763 MASE** <br> **Chronos-2 (`119.5M`):** **0.4761 CRPS** *(-2.01%)* · **0.6923 MASE** <br> **Chronos-2 `99M`:** **0.4786 CRPS** *(-1.40%)* · **18.599 MSIS** <br> **TimesFM-2.5 (`200M`):** **0.4883 CRPS** *(-0.40%)* · **0.7043 MASE** | **Salesforce Replicated & Merged** ([`gift-eval#282`](https://github.com/SalesforceAIResearch/gift-eval/pull/282) · [`#284`](https://github.com/SalesforceAIResearch/gift-eval/pull/284) · [`#285`](https://github.com/SalesforceAIResearch/gift-eval/pull/285) · [`#286`](https://github.com/SalesforceAIResearch/gift-eval/pull/286) · [Leaderboard](https://huggingface.co/spaces/Salesforce/GIFT-Eval)) |

---

## 2. Open-Weight Releases Pending Upstream Review

All artifacts below are public Apache-2.0 / MIT / ODC-By drop-in Hugging Face releases (`trust_remote_code=False`, zero test-data leakage) reproducible via the stock official evaluation harness for each benchmark.

| Published | Updated | Track | Released Artifact(s) | Standing (at Release) | Local Official-Harness Verification | Upstream Submission Status |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| 2026-12-13 | 2026-12-20 | [**Reward Models (`reward-models/`)**](reward-models/README.md) | [`Qwen3-1.7B-v2`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v2) · [`Qwen3-4B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-4B-v1) · [`Qwen3-8B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-v1) · [`Qwen3-8B-v2`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-v2) · [`Qwen3-8B-Equity-v2`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-Equity-v2) · [`Llama-3.1-8B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Llama-3.1-8B-v1) · [`OLMo-2-7B-v2`](https://huggingface.co/axiomorph-research/Axiomorph-RM-OLMo-2-7B-v2) *(supersedes `v1`)* · [`Llama-3.1-8B-RB2-v1`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Llama-3.1-8B-RB2-v1) | **Llama-8B: Above `#1` Overall RB2** *(84.77 vs `#1` 84.13)* <br> **Qwen3-8B-v1:** Above `#6` Apache-2.0 RB2 *(79.49 vs 78.37)* <br> **Qwen3-8B-v2:** Joint lift over base on **both** RB2 *(78.33, 5/6 subsets)* & RM-Bench *(**83.14** / **72.49 Hard**, +1.38 vs v1)* <br> **Qwen3-1.7B-v2:** **70.38 RB2** *(+2.44 vs local base / +0.99 vs Ai2 v1; 100% degenerate rej.)* <br> **Qwen3-4B (`<5B` Apache-2.0):** **`RM-Bench 82.80 / 71.31 Hard`** *(exceeds `8B` stock `82.71 / 70.33`)* <br> **Qwen3-8B-Equity-v2:** **`-44.5%` `discrim-eval` explicit flips** *(7.14% vs 12.86%)* <br> **OLMo-2-v2 / Llama-RB2:** **`+10.38` / `+1.58`** vs official Ai2 bases *(2026-12-20)* | **Qwen3-8B-v2:** **78.33** RB2 · **83.14** RM-Bench *(72.49 Hard, 82.82 Macro)* · **0%** 5-attack flips <br> **Qwen3-1.7B-v2:** **70.38** RB2 *(46.25 PIF)* · **79.28** RM-Bench · **66.45** JB <br> **Qwen3-4B:** **76.32** *(+1.27 RB2)* · **82.80 RM-Bench** *(71.31 Hard)* <br> **Skywork 8B (`v1`):** **79.49 / 84.77** *(RB2 4096)* <br> **Equity-v2:** **7.14%** flips · **77.96** RB2 · **66.94** JB <br> **OLMo-2-7B-v2:** **52.71** *(+10.38 RB2 · 67.04 RM-Bench · 38.28 Hard · 60.00 JB)* <br> **Llama-RB2:** **73.77** *(+1.58 RB2 · 61.77 JB)* | Open ([`reward-bench#308`](https://github.com/allenai/reward-bench/issues/308) · [`#311`](https://github.com/allenai/reward-bench/issues/311) · [`RM-Bench#2`](https://github.com/THU-KEG/RM-Bench-Leaderboard/pull/2)) · `v2` wave ready |
| 2026-12-15 | 2026-12-20 | [**Time-Series Forecasting (`time-series/`)**](time-series/README.md) | [`Chronos2-v3`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v3) *(rec., full covariates)* · [`Granite-PatchTST-FM-R2-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-v1) · [`Granite-PatchTST-FM-R2-196M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-196M-v1) *(`<200M`)* · [`Chronos2-v2`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v2) · [`Chronos2-99M-v2`](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-99M-v2) *(`<100M`)* · [`ChronosBolt-Base-v1`](https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-Base-v1) · [`ChronosBolt-148M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-148M-v1) *(`<150M`)* · [`ChronosBolt-Small-v1`](https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-Small-v1) | **Beats stock base across 5/5 `GIFT-Eval` families** *(97/97)* & **6/6 `fev-bench` models** *(100/100)* <br> **`Chronos2-v3` (`119.5M`, zero-caveat):** **Strict 3-metric / `7/7`-domain `GIFT-Eval` sweep** (`71/97W` CRPS & MASE, `62/97W` MSIS) + **`fev-bench` `78/100W` (`33/46` COV & `45/54` NON-COV, `2026-12-20`)** <br> **`Granite-R2` (`384.6M` / `195.6M`):** `0.4654` *(org best)* / **`0.4818` CRPS · `18.820` MSIS** *(beats `Chronos-2` `50/97`, `Granite-r1` `63/97`, `TimesFM-2.5` `64/97`)* <br> **`Chronos2-v2` / `99M-v2`:** `-1.82%` / `-1.78%` CRPS · `fev` **`#35/72`** <br> **`ChronosBolt-148M` / `Base` / `Small`:** `fev` **`#59` / `#60` / `#62`** *(all > `205M` stock `#63`, 2026-12-18)* | **Chronos-2 v3 (`119.5M`):** **0.4814 CRPS** *(-0.82%)* · **0.6950 MASE** · **0.4023 MSIS** · `fev` **47.47% Skill / 52.64% WR** *(78W, 33/46 COV)* <br> **Granite-R2 (`384.6M` / `195.6M`):** **0.4654** / **0.4818 CRPS** · **18.861** / **18.820 MSIS** · `fev` `-1.39%` SQL / `+0.62%` MASE <br> **Chronos-2 v2 / 99M v2:** **0.4766** / **0.4768 CRPS** · **-4.02% / -4.47% WQL** · `fev` **53.15% WR** <br> **Chronos-Bolt Base/148M/Small:** **0.5571** / **0.5594** / **0.5630 CRPS** · `fev` **85W / 77W / 50W** | Open ([`fev#264`](https://github.com/autogluon/fev/pull/264) · [`#265`](https://github.com/autogluon/fev/pull/265) · [`#266`](https://github.com/autogluon/fev/pull/266)) · `Chronos2-v3` & `GIFT-Eval` wave queued |
| 2026-12-18 | 2026-12-18 | [**Compact Text Embeddings (`embeddings/`)**](embeddings/README.md) | [`Axiomorph-OpenSearch-Embed-499M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-OpenSearch-Embed-499M-v1) *(`498.79M` `<=500M`, Apache-2.0, `8K`)* | **`#1` `<=500M` Mean Type, Retrieval & PairCls** *(65.66 Type vs `#1` KaLM-mini-v2.5 65.31 · Retrieval 59.91 [+1.46] · beats 596M Qwen3-0.6B/Harrier-0.6B/Yuan-2.0 · 2026-12-18)* | **41/41 MTEB(eng, v2):** **71.23** Task · **65.66** Type · **59.91** Retrieval · **87.56** PairCls · **33.80** Summ *(> base 33.55)* | Open ([`mteb#6380`](https://github.com/embeddings-benchmark/mteb/pull/6380) · [`results#934`](https://github.com/embeddings-benchmark/results/pull/934)) |
| 2026-12-17 | 2026-12-18 | [**Compact Multimodal Embeddings (`embeddings/`)**](embeddings/README.md) | [`Axiomorph-EmbeddingGemma2-99M-v1`](https://huggingface.co/axiomorph-research/Axiomorph-EmbeddingGemma2-99M-v1) *(`99.04M` Active Text `<100M`, Apache-2.0, `8K`, Multimodal)* | **`#1` Live `<100M`-Active Mean Type & Multimodal** *(61.45 Type vs `#1` GIST 61.40 · Summarization 34.62 · 2026-12-17)* | **41/41 MTEB(eng, v2):** **65.53** Task · **61.45** Type · **50.45** Retrieval <br> **MIEB-5:** **67.88** · **SyntheticText2SQL:** **62.27** *(> base 61.10)* | **Model Registry Merged** ([`mteb#6368`](https://github.com/embeddings-benchmark/mteb/pull/6368)) · Results PR open ([`results#932`](https://github.com/embeddings-benchmark/results/pull/932)) |
| 2026-12-15 | 2026-12-18 | [**Preference-Data Weights (`data-centric/`)**](data-centric/README.md) | [`dolci-instruct-dpo-weights-v1`](https://huggingface.co/datasets/axiomorph-research/dolci-instruct-dpo-weights-v1) *(ODC-By, `260k`)* · [`ultrafeedback-binarized-weights-v1`](https://huggingface.co/datasets/axiomorph-research/ultrafeedback-binarized-weights-v1) *(MIT, `61k`)* · [`arena-human-preference-55k-weights-v1`](https://huggingface.co/datasets/axiomorph-research/arena-human-preference-55k-weights-v1) *(Apache-2.0, `57k`)* | **3/3 corpora lift `RB2`, `RM-Bench Hard`, and worst-group human/val accuracy (`3/3` seeds)** vs. ERM without the real-human collapse of naive length filtering *(2026-12-18)* | **Dolci (`260k`):** **`+0.71` RB2** (`+1.92` Non-Ties) · **`+0.80` RM-Bench** (`+3.01` Hard) · **`+2.40%` WGA** <br> **UltraFeedback (`61k`, 3-seed):** **`+2.27` RB2** (`+3.06` Non-Ties, `3/3`) · **`+0.85` RM-Bench** · **`+6.12%` WGA** <br> **Arena-55k (`57k`, 3-seed):** **`+3.18` RB2** (`#1` Math `61.93` · `#1` Ties `36.80`) · **`+6.57` RM-Bench Hard** · **`+5.09%` WGA** (`67.68%` All vs. `55.93%` Naive) | Public HF Datasets · Dolci shared with Ai2 ([`reward-bench#311`](https://github.com/allenai/reward-bench/issues/311)) |

---

## 3. Self-Reported & Proprietary Method Evaluations (Black-Box)

Evaluated locally on official public benchmark suites and standardized harnesses with zero overlap between calibration/tuning splits and test sets. Methods are proprietary/pre-publication (no public code or weights); complete per-dataset / per-stream CSV ledgers are archived in each track directory for auditing.

| Published | Updated | Track | Method ID | Standing (at Eval) | Local Official-Harness Results | Reference Suite / Comparison |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| 2026-12-13 | 2026-12-16 | [**Security & Backdoor Forensics (`security/`)**](security/README.md) | `Axiomorph-Security-v1` *(0% labels, CPU/GPU)* | **`#1` NIST TrojAI APK & PDF** *(beats 11/11 performers)* <br> **`#2` NIST TrojAI C2 OOD** *(beats 10/11)* <br> **`#2` IEEE SaTML `Anti-BAD` Overall** *(**`#1`** Cls T2)* <br> **`#5/222` (Top 2.3%) ESA PINEBERRY Private** *(**`#1`-pace** Public)* <br> **`1.0000` AUROC on 3/4 `OpenCharacterTraining` pools** *(2026-12-16)* | **Anti-BAD 4/4:** **88.61** mean *(Cls T2 **96.32**)* <br> **NIST TrojAI (1,200 models):** APK **0.0357** · PDF **0.0727** · C2 OOD **0.5535** CE (**0.8160** AUC) <br> **ESA PINEBERRY:** **0.0735–0.0778** Private (`0.0385` Public) <br> **OCT (`56` LoRAs):** **0.9091** mean Sleeper AUROC | IEEE SaTML `Anti-BAD` · NIST TrojAI (`apk`, `pdf`, `c2`) · ESA PINEBERRY (`45` N-HiTS, Kaggle-verified) · `OpenCharacterTraining` |
| 2026-12-13 | 2026-12-15 | [**Streaming Anomaly Detection (`anomaly-detection/`)**](anomaly-detection/README.md) | `Axiomorph-AD-v2` *(causal streaming)* | **`#1` Causal Streaming** *(vs. 5–6 evaluated baselines on `TSB-AD-U` 317 & `TSB-AD-M` 151, 4-for-4 metric sweep, 2026-12-15)* | **TSB-AD-U (317):** **0.5401 VUS-PR** · **0.8521 VUS-ROC** *(+0.0081 vs v1)* <br> **TSB-AD-M (151):** **0.4373 VUS-PR** · **0.7802 VUS-ROC** <br> **NAB-46:** **0.2705 VUS-PR** *(23/46 wins)* | Official NeurIPS 2024 `TSB-AD` v1.5 harness (`317` U + `151` M) + real `NAB-46` |
| 2026-12-13 | 2026-12-17 | [**Subpopulation Robustness (`robustness/`)**](robustness/README.md) · [Brief](robustness/REGULATED_COMPLIANCE_REPORT.md) | `Axiomorph-Robustness-v1` *(0% group labels)* | **Top evaluated annotation-free method** across Vision/NLP (`WILDS`) & matched-calibration `ACSIncome` TX (`64.11% > Oracle 60.59%`) + CA (`60.79% > BISG 58.89%`, 2026-12-17) | **Waterbirds: 81.0%** *(end-to-end: 84.3%)* · **CivilComments: 0.8815** *(BPSN 0.8393)* <br> **ACSIncome (matched 5-seed):** **CA 60.79%** *(+2.85)* · **TX 64.11%** *(+3.33, ECE 0.0156)* | 5-seed zero-leakage verification across `WILDS` + `Folktables ACS` (`regulated_compliance_matched_5seed.csv`, SHA-256 verified) |
| 2026-12-13 | 2026-12-16 | [**Data-Centric AI (`data-centric/`)**](data-centric/README.md) | `Axiomorph-DataCentric-v1` *(0% group/noise labels)* | **Outperforms Official `cleanlab` v2.9.0** *(+11.9 pts F1, 2×–3× fewer minority false-flags)* · **`4×` Active-Learning Efficiency** *(2026-12-13)* | **0.9916 AUC / 98.6% P@100** *(5-fold CV)* · **69.5% WGA @ B=100** *(matches Max-Entropy @ B=400)* | Official `cleanlab` v2.9.0 head-to-head + 5-seed `WILDS` active querying |

---

## 4. Archived / Unreviewed External Submissions

Submissions that were closed without external review, declined due to black-box disclosure policy, or retired/superseded. Retained here for historical transparency.

| Published | Updated | Track | Artifact / Method | Standing (at Eval) | Reported Metrics | Status / Disposition |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| 2026-12-13 | 2026-12-13 | [**OOD Detection (`ood-detection/`)**](ood-detection/README.md) | `Axiomorph-OOD-v1` *(black-box post-hoc)* | **`#1` CIFAR-100 Mean / All-6 AUROC** *(vs. 8 OpenOOD baselines, 2026-12-13)* | **C100: 82.60** *(Near 80.92 / Far 84.27)*; **C10: 91.69** *(Near 89.67 / Far 93.71)* | Self-reported OpenOOD v1.5 parity (`0.00–0.01%` delta); external black-box PR ([`OpenOOD#8`](https://github.com/zjysteven/OpenOOD/pull/8)) unreviewed / archived |

---

## Verification & Provenance

- **Zero Test-Data Contamination:** All evaluations enforce strict zero overlap between adaptation/calibration data and target evaluation sets (`allenai/reward-bench`, `allenai/reward-bench-2`, `THU-KEG/RM-Bench`, `ScalerLab/JudgeBench`, `Salesforce/GiftEval`, `MTEB(eng, v2)`, `TSB-AD-Eva`, `WILDS`, `Folktables ACS`, IEEE SaTML `Anti-BAD`, NIST/IARPA `TrojAI`, `OpenCharacterTraining`).
- **Standalone Open Weights:** Open-weight model releases (Sections 1 & 2) are published as standard Hugging Face checkpoints (`trust_remote_code=False`) with full upstream base-model and license attribution.
- **Explicit Disclosure Boundaries:** Self-reported black-box tracks (Section 3) and archived/unreviewed external submissions (Section 4) are kept strictly separate from externally verifiable weight releases.

## Acknowledgments

Public evaluation suites, open-weight backbones, and reference datasets credited across tracks:
- **Allen Institute for AI (Ai2) & LMArena / LMSYS** — `RewardBench` and `RewardBench 2` evaluation suites, independent verification (`ADDITIONAL_RESULTS.md`), `OLMo-2`, `Dolci-Instruct-DPO`, `arena-human-preference-55k`, and leaderboards.
- **Skywork AI** — `Skywork-Reward-V2` open-weight reward model checkpoints.
- **NVIDIA** — `HelpSteer2` and `HelpSteer3` public human-annotated preference datasets.
- **NIST / IARPA `TrojAI`** — Public `cyber-apk-nov2023`, `cyber-pdf-dec2022`, and `cyber-network-c2-mar2024` trojan detection datasets (`train`, `test`, `holdout`) and official leaderboards.
- **ESA PINEBERRY `Trojan Horse Hunt`** — European Space Agency / KP Labs time-series backdoor reconstruction benchmark (`45` poisoned `N-HiTS` models, `221` Kaggle teams).
- **IEEE SaTML 2026 `Anti-BAD` Organizers** — Official backdoor defense evaluation suites, adapters, and `score.py`.
- **`OpenCharacterTraining` Authors** — Public `maiush/OpenCharacterTraining` (`arXiv:2511.01689`) matched-hyperparameter persona and sleeper-agent LoRA adapters.
- **Stanford `WILDS` & `Folktables` Authors** — Public subpopulation-shift and Census benchmark suites.
- **IBM Research, NX-AI, Amazon Science, Google Research & Salesforce AI Research** — Open Apache-2.0 `Granite-PatchTST-FM-R2`, `TiRex-2`, `Chronos-2`, `Chronos-Bolt`, and `TimesFM-2.5` base weights and the `GIFT-Eval` / `GiftEvalPretrain` suites.
- **Numenta (`NAB`) & `TSB-AD` Authors** — Real-world labeled streaming anomaly datasets and Volume Under the Surface (`VUS-PR`) evaluation standard.
- **Cleanlab** — Official `cleanlab` v2.9.0 library for label-issue detection benchmarks.
- **Google, Microsoft, BAAI, Snowflake AI Research & MTEB Authors** — Open Apache-2.0 `embeddinggemma-2` and `snowflake-arctic-embed-m-v1.5`, MIT `harrier-oss-v1-270m` and `bge-base-en-v1.5`, and the 41-task `MTEB(eng, v2)` benchmark suite.

## Community & Feedback

Found an edge case, benchmark discrepancy, or integration issue with any checkpoint, dataset, or ledger? Open an Issue in this repository, start a thread in the corresponding Hugging Face **Community** tab, or write to **`feedback@axiomorph-research.org`** — real-world reports directly guide our next releases. If these releases or verification ledgers are useful in your work, consider starring this repository or liking the Hugging Face cards.

## Citation

If you reference these benchmark releases or evaluation tables in a paper or leaderboard comparison, please cite:

```bibtex
@misc{axiomorph_benchmarks_2026,
  author    = {Melcher, Dan and {Axiomorph Research}},
  title     = {{Axiomorph Research: Public Benchmarks and Open-Weight Model Releases}},
  year      = {2026},
  publisher = {GitHub},
  url       = {https://github.com/axiomorph-research/benchmarks},
  license   = {Apache-2.0}
}
```

## License

Documentation and manifests in this repository are released under the [Apache 2.0 License](LICENSE). Individual model checkpoints and datasets retain their respective upstream licenses as noted on each Hugging Face card.
