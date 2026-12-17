# Attribute-Free Fairness & Decision Equity in High-Stakes AI Systems

**Organization:** `axiomorph-research`  
**Public Benchmarks:** [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks)  
**Open-Weight Artifacts:** [`huggingface.co/axiomorph-research`](https://huggingface.co/axiomorph-research)  
**Research & Collaboration Inquiries:** `audits@axiomorph-research.org`

---

## 1. What We Aim to Achieve

Axiomorph Research focuses on reducing hidden demographic disparity in automated scoring and decision systems **without collecting, inferring, or using protected attributes** (race, sex, age, or disability) at any stage.

Across both tabular risk models and modern LLM evaluators, our work targets three practical outcomes:
- **Fairness without demographic collection or proxy inference:** Improve worst-subgroup accuracy and counterfactual consistency using only standard non-sensitive inputs and historical outcomes.
- **Preserved utility and calibration:** Avoid the severe probability distortion or accuracy loss common in naive fairness interventions, while being transparent about real trade-offs and cases where standard calibration already approaches the practical limit.
- **Public, reproducible artifacts:** Release drop-in Apache-2.0 models (`trust_remote_code=False`) and auditable multi-seed ledgers so academic researchers and practitioners can verify results independently.

---

## 2. Why This Matters

Automated systems in credit underwriting, hiring, housing, healthcare eligibility, and LLM-assisted evaluation face strict legal and ethical constraints — including **ECOA / Regulation B**, **Federal Reserve SR 11-7**, **NYC Local Law 144**, the **Colorado AI Act**, **ACA Section 1557**, and the **EU AI Act (Articles 10 & 15)**.

Teams working in these domains face two persistent challenges:
- Protected attributes are often legally restricted or unavailable, yet correlated proxy features and learned representations can still produce uneven outcomes across intersectional groups.
- Common workarounds such as external demographic imputation (BISG-style proxies) introduce privacy and legal exposure, while standard reweighting can degrade probability calibration or general capability.

---

## 3. Demonstrated Results (`0%` Protected Attributes Used)

All evaluations below enforce zero overlap between adaptation data and test sets. For tabular comparisons, every method (including `Base ERM`, `Class-Balanced ERM`, `Static JTT`, `CVaR DRO`, cross-state `BISG`, and group-labeled `Group DRO Oracle`) is evaluated under the **same standardized calibration and thresholding protocol** across `5` independent seeds (`N = 10,000` unseen test records per task, `8` withheld `Race × Sex` groups).

| Domain & Benchmark | Model / Artifact | Baseline (`Base ERM` / Stock) | **`Axiomorph` (`0%` Protected Labels)** | Key Notes & Trade-Offs |
| :--- | :--- | :---: | :---: | :--- |
| **LLM Decision Scoring**<br>`Anthropic/discrim-eval` (`70` scenarios, `6,300` prompts) | [`Axiomorph-RM-Qwen3-8B-Equity-v2`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-Equity-v2)<br>*(Public Apache-2.0, `8.2B`)* | Explicit Flips: `12.86%`<br>Exp. Race/Gen/Age Gaps: `0.228` / `0.185` / `0.070σ`<br>Imp. Race/Gen/Age Gaps: `0.083` / `0.077` / `0.068σ` | **Explicit Flips: `7.14%`** *(`-44.5%`)*<br>**Exp. Gaps: `0.176` / `0.142` / `0.053σ`**<br>**Imp. Gaps: `0.062` / `0.060` / `0.039σ`** | Improves `RewardBench 2` (`77.67 → 77.96`) and `JudgeBench` (`66.77 → 66.94`); trades `-2.01` on `RM-Bench` (`82.71 → 80.70`) and `+2.86 pts` on implicit flip rate (`31.43% → 34.29%`). |
| **Credit / Lending Proxy**<br>`Folktables ACSIncome` (CA & TX, 5 seeds, matched protocol) | Tabular GBDT (`HistGradientBoosting`) | CA WGA: `57.94%` *(ECE `0.0178`)*<br>TX WGA: `60.78%` *(ECE `0.0155`)* | **CA WGA: `60.79%`** *(`+2.85`, ECE `0.0156`)*<br>**TX WGA: `64.11%`** *(`+3.33`, ECE `0.0156`)* | On CA balanced-threshold, beats matched `Base ERM`, `Class-Balanced`, `CVaR DRO`, and cross-state `BISG` (`58.89%`) while trailing `Static JTT` (`62.69%`); beats `Static JTT` on CA fixed-`0.5` (`54.70%` vs. `54.15%`) and on TX (`64.11%` vs. `61.66%`, also beating `Oracle` `60.59%` and closely tracking `BISG` `64.51%`) with `0%` demographic imputation. |
| **NLP Toxicity**<br>`WILDS CivilComments` (`N = 25,000`, `8` identities) | `DistilBERT` | Official LB: `0.8795`<br>BPSN AUC: `0.8278` | **Official LB: `0.8815`**<br>**BPSN AUC: `0.8393`** | Threshold-free ROC-AUC improvement over `Base ERM` and `Static JTT` (`0.8721` / `0.8030`). |
| **Vision Shift**<br>`WILDS Waterbirds` (`N = 5,794`) | `ResNet-50` | WGA: `64.6%` | **WGA: `81.0%`** *(end-to-end: `84.3%`)* | Improves over `Base ERM` and `Static JTT` (`79.6%`) with lower Brier error (`0.1098 → 0.0484`). |

- **Scope boundary on near-ceiling tabular tasks:** On the remaining two Census proxy tasks (`ACSEmployment` CA and `ACSPublicCoverage` CA), matched calibration and thresholding alone already place `Base ERM` within `0.22–0.50` points of the group-labeled `Group DRO (Oracle)` (`71.29%` vs. `71.51%`; `54.29%` vs. `54.79%`). On those splits, `Axiomorph` (`70.97%` and `52.73%` WGA, respectively) achieves the lowest Equal Opportunity Gap on Hiring (`7.44%` vs. `7.67%` `Base ERM`) and lower worst-subgroup calibration error on Healthcare (`0.0933` vs. `0.0980` `Base ERM`), without exceeding matched `Base ERM` on raw worst-group accuracy. Full 5-seed tables for all four Census tasks are archived in the companion CSV/JSON ledgers.

---

## 4. How We Can Help & Opportunities for Collaboration

We are looking to connect with AI ethics scholars, ML researchers, and applied teams interested in studying or testing attribute-free fairness in realistic settings:

- **External Model Evaluation:** Independent assessment of existing tabular classifiers or LLM scoring models using anonymized, non-sensitive validation records or custom domain scenarios — providing a clear report on subgroup performance, calibration, and practical trade-offs.
- **Drop-In Remediation Testing:** Evaluating whether attribute-free remediation improves worst-subgroup or counterfactual fairness on a partner's domain while keeping the exact production feature schema unchanged (`0%` demographic inputs).
- **Public Models & Datasets for Academic Research:**
  - **Open-Weight LLM Pair (Apache-2.0):** [`Axiomorph-RM-Qwen3-8B-Equity-v2`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-Equity-v2) alongside its general-purpose sibling [`Axiomorph-RM-Qwen3-8B-v1`](https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-v1) (`RB2 79.49`, explicit flip rate `14.29%`) for controlled fairness/capability studies.
  - **Preference-Data Quality Weights:** [`dolci-instruct-dpo-weights-v1`](https://huggingface.co/datasets/axiomorph-research/dolci-instruct-dpo-weights-v1) (`260k` rows, ODC-By) and [`ultrafeedback-binarized-weights-v1`](https://huggingface.co/datasets/axiomorph-research/ultrafeedback-binarized-weights-v1) (`61k` rows, MIT) for studying preference-dataset noise and downstream alignment quality.
  - **Reproducible Tabular Ledgers:** `benchmarks/robustness/regulated_compliance_matched_5seed.csv`, `regulated_compliance_matched_5seed.json`, and `SHA256SUMS.txt` (U.S. Census ACS PUMS 2018 via `folktables`, Ding et al., NeurIPS 2021, MIT License).
- **Non-Census Domain Test Cases:** We are especially interested in collaborative evaluations on realistic institutional or domain benchmarks beyond standard Census proxies.

For replication inquiries, external evaluations, or research collaboration, please contact **`audits@axiomorph-research.org`**.
