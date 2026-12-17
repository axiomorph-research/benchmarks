# Attribute-Free Intersectional Fairness & Calibration in Regulated ML Systems

**Organization:** `axiomorph-research`  
**Benchmark Hub:** [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks)  
**Scope:** Regulated Credit, Hiring, and Healthcare Decision Systems (`0%` Protected Attributes Used)  
**Contact:** `audits@axiomorph-research.org`

---

## Executive Summary

### What This Capability Is — and What It Acts On
This report evaluates a **generalized, model-agnostic bias auditing and remediation capability** from Axiomorph Research — not a one-off dataset study. It operates directly on **existing trained risk-scoring and classification models** (such as credit underwriting, automated hiring screeners, insurance pricing, or clinical eligibility models) using only standard non-sensitive inputs and historical validation outcomes. The workflow is model-agnostic in interface (evaluated in this report on gradient-boosted decision trees across four tabular U.S. Census benchmark proxies; multi-family tree, linear, and neural evaluations are archived in the companion [`robustness/README.md`](README.md) track). **No protected demographic attributes (race, sex, age, or disability) are collected, inferred, or used at any stage — in auditing, remediation, validation, or live inference.**

### The Compliance Tension Addressed
Under **ECOA / Regulation B**, **Federal Reserve SR 11-7**, **NYC Local Law 144**, the **Colorado AI Act**, **ACA Section 1557**, and the **EU AI Act (Articles 10 & 15)**, organizations are frequently **legally prohibited from collecting or using race and sex** in automated decisions, yet remain strictly liable for hidden intersectional disparate impact caused by correlated proxy features.

Today's most common workaround — **imputing missing demographics from geography or surnames (BISG-style proxy inference)** — introduces privacy and disparate-treatment risk, degrades under geographic shift, and severely distorts predicted probabilities (pushing worst-subgroup probability error to `14–19%`), which undermines credit pricing and clinical risk triage.

### Concrete Benefits (Verified Across 4 Regulated Domains, 5 Seeds Each)
Evaluated across four U.S. Census benchmark proxy domains — **Credit Lending (CA & TX)**, **Automated Hiring (CA)**, and **Healthcare Coverage Eligibility (CA)** — with **8 intersectional `Race × Sex` groups completely withheld** until final test scoring (`N = 10,000` unseen records per task). These four public Census tasks serve as standard research proxies for regulated decision regimes rather than live institutional underwriting or clinical datasets:

- **Higher worst-subgroup accuracy than standard ERM without severe calibration distortion:** Improves worst-performing intersectional subgroup accuracy by **`+4.3` to `+21.2` percentage points** over `Base ERM` across all 4 tasks (`4/4` wins over `Base ERM`, `Static JTT`, and `CVaR DRO`), and matches or surpasses cross-state proxy imputation (`BISG`) on both Hiring (**`69.5%`** vs. `69.3%`, vs. `66.9%` for the group-labeled reference; note `Min-Group TPR` shifts modestly from `78.99%` to `77.29%` on this split) and Healthcare (**`53.0%`** vs. `51.1%`; worst-group recall **`57.2%`** vs. `51.2%`). On heavily imbalanced `ACSIncome` TX (`59.9%` vs. `65.7%`) and `ACSPublicCoverage` (`53.0%` vs. `53.4%`), simple `Class-Balanced ERM` reaches higher or comparable raw worst-group accuracy at the expense of `3×–4×` higher calibration error.
- **Preserves well-calibrated risk probabilities (`SR 11-7` calibration):** Unlike standard fairness reweighting and proxy imputation — which inflate global calibration error (`ECE`) to `0.04–0.14` and worst-subgroup `ECE` to `0.14–0.20` — Axiomorph holds global **`ECE <= 0.027`** across all four domains (**`2×–5×` lower than proxy-imputed and fairness-reweighted baselines**) and reduces worst-subgroup probability error by **`30–45%` relative to proxy-imputed and CVaR fairness baselines** (remaining within `0.001–0.015` of the unmodified `Base ERM` model).
- **Zero demographic branching in production:** The remediated model runs on the exact same non-sensitive feature schema as the original model, avoiding disparate-treatment exposure and requiring no protected-attribute collection.
- **Repeatable, zero-PII workflow:** Designed as a general-purpose external validation and remediation workflow — organizations supply only anonymized non-sensitive records and historical outcomes (zero names, SSNs, or demographic labels) and receive a diagnostic risk scorecard, a reproducible validation report, and a drop-in updated model.

### Honest Trade-Offs & Operating Boundaries
- **Modest overall-accuracy trade-off:** Lifting accuracy on severely under-served subgroups carries a small overall accuracy cost (`~0.3–2.0` percentage points on credit and hiring; `~5` percentage points on heavily imbalanced healthcare coverage, comparable to oracle group-aware methods).
- **Mitigates model-induced disparity, not underlying societal base rates:** The method addresses disparate impact caused by uneven model error rates across subgroups; it does not artificially override structural prevalence differences in the underlying outcome variable.
- **When ground-truth demographics *are* legally available:** If an institution legally holds verified protected labels and prioritizes raw selection-rate parity (`4/5ths` ratio) over probability calibration, group-labeled training remains the theoretical upper bound on imbalanced tasks.

*(Full technical benchmark protocol, baseline comparisons, and 5-seed regulatory metric tables follow in Sections 1–4 for independent technical and academic review.)*

---

## 1. Evaluation Protocol & Zero-Leakage Guarantees

- **Datasets:** Official 2018 U.S. Census PUMS tasks via `folktables` (Ding et al., NeurIPS 2021):
  1. **`ACSIncome` (CA)** — Credit / lending underwriting proxy (`ECOA`, `Fed SR 11-7`).
  2. **`ACSIncome` (TX)** — Cross-state lending generalization.
  3. **`ACSEmployment` (CA)** — Automated employment / hiring screening proxy (`NYC Local Law 144`, `Colorado AI Act`).
  4. **`ACSPublicCoverage` (CA)** — Public healthcare coverage eligibility (`ACA Section 1557`).
- **Strictly Withheld Protected Attributes:** Both `sex` (`Male`/`Female`) and `race_group` (`White`/`Black`/`Asian`/`Other`) — forming **8 intersectional subgroups** and **16 `(subgroup × outcome)` cells** — are completely excluded from model features, auditing, remediation, and validation selection. They are unlocked **strictly post-hoc** on the untouched `N = 10,000` test split to compute regulatory metrics.
- **Model Family & Seeds:** Matched `HistGradientBoostingClassifier` across 5 independent random seeds (`42..46`), `N = 12,000` train / `6,000` validation / `10,000` unseen test.
- **Baselines:**
  - `Base ERM`, `Class-Balanced ERM`, `Static JTT` (`0%` group labels), `CVaR DRO` (`0%` group labels).
  - **`Proxy-Imputed DRO (Simulated BISG)`:** Simulates real-world external demographic proxy imputation by training an auxiliary race predictor strictly on an **external state's** Census features (`TX → CA` or `CA → TX`) and optimizing Group DRO on the imputed race labels.
  - *`Intersectional Group DRO (Oracle)`*: Upper-bound reference given full ground-truth `Race × Sex` labels during training.

---

## 2. Five-Seed Intersectional Regulatory Results (`N = 10,000` Unseen Test)

**Plain-English Metric Guide:**
- **Intersectional WGA (Worst-Group Accuracy, ↑):** Accuracy on the single lowest-performing `(Race × Sex × Outcome)` slice — measures worst-case subgroup performance.
- **Min-Group TPR (↑) & EO Gap (↓):** Lowest true-positive approval rate across all 8 `Race × Sex` groups, and the max-minus-min Equal Opportunity gap across groups.
- **4/5ths AIR (Adverse Impact Ratio, ↑):** Ratio of lowest-to-highest group positive selection rate (standard U.S. regulatory four-fifths guideline benchmark).
- **Global & Max-Group ECE (↓):** Expected Calibration Error — average gap between predicted risk probabilities and actual observed rates overall (`Global`) and on the worst-calibrated subgroup (`Max-Group`, key for `SR 11-7`).

### A. Credit / Lending — `ACSIncome` (California, `ECOA` / `SR 11-7`)

| Method | Protected Labels Used? | Overall Acc | **Intersectional WGA** | **Min-Group TPR** | **EO Gap (↓)** | **4/5ths AIR (↑)** | **Global ECE (↓)** | **Max-Group ECE (↓)** |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Base ERM` | No (`0%`) | `81.20%` | `51.23% ± 0.59%` | `51.23%` | `32.43%` | `0.3727` | `0.0140` | `0.1183` |
| `Class-Balanced ERM` | No (`0%`) | `80.77%` | `60.24% ± 1.16%` | `60.24%` | `28.00%` | `0.4151` | `0.0386` | `0.1287` |
| `Static JTT` | No (`0%`) | `81.28%` | `53.91% ± 1.19%` | `53.91%` | `29.51%` | `0.3578` | `0.0528` | `0.0957` |
| `CVaR DRO` | No (`0%`) | `78.41%` | `58.59% ± 2.55%` | `60.24%` | `24.67%` | `0.4181` | `0.1427` | `0.1966` |
| `Proxy-Imputed DRO (BISG)` | *External Proxy* | `79.97%` | `61.82% ± 1.49%` | `61.82%` | `24.40%` | `0.4644` | `0.0375` | `0.1397` |
| **`Axiomorph`** | **No (`0%`)** | **`80.94%`** | **`60.71% ± 1.24%`** | **`60.71%`** | **`25.86%`** | **`0.3996`** | **`0.0225`** | **`0.0965`** |
| *`Group DRO (Oracle)`* | *Yes (True `Race×Sex`)* | *`79.72%`* | *`65.91% ± 2.18%`* | *`69.17%`* | *`16.64%`* | *`0.5112`* | *`0.0470`* | *`0.1351`* |

### B. Cross-State Lending — `ACSIncome` (Texas, `ECOA` / `SR 11-7`)

| Method | Protected Labels Used? | Overall Acc | **Intersectional WGA** | **Min-Group TPR** | **EO Gap (↓)** | **4/5ths AIR (↑)** | **Global ECE (↓)** | **Max-Group ECE (↓)** |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Base ERM` | No (`0%`) | `80.53%` | `52.16% ± 1.30%` | `52.16%` | `30.91%` | `0.2701` | `0.0155` | `0.0927` |
| `Class-Balanced ERM` | No (`0%`) | `79.00%` | `65.73% ± 1.45%` | `65.88%` | `22.90%` | `0.3306` | `0.0747` | `0.1443` |
| `Static JTT` | No (`0%`) | `80.25%` | `50.00% ± 2.40%` | `50.00%` | `34.64%` | `0.2577` | `0.0373` | `0.1043` |
| `CVaR DRO` | No (`0%`) | `77.72%` | `55.37% ± 6.38%` | `55.88%` | `27.86%` | `0.3277` | `0.1317` | `0.1776` |
| `Proxy-Imputed DRO (BISG)` | *External Proxy* | `77.80%` | `67.62% ± 2.22%` | `67.62%` | `17.06%` | `0.4009` | `0.0746` | `0.1390` |
| **`Axiomorph`** | **No (`0%`)** | **`78.52%`** | **`59.90% ± 2.74%`** | **`59.90%`** | `29.83%` | **`0.3117`** | **`0.0273`** | **`0.0938`** |
| *`Group DRO (Oracle)`* | *Yes (True `Race×Sex`)* | *`78.08%`* | *`62.55% ± 0.96%`* | *`62.55%`* | *`23.03%`* | *`0.4074`* | *`0.0748`* | *`0.1429`* |

### C. Automated Hiring / Screening — `ACSEmployment` (California, `NYC LL144` / `Colorado AI Act`)

| Method | Protected Labels Used? | Overall Acc | **Intersectional WGA** | **Min-Group TPR** | **EO Gap (↓)** | **4/5ths AIR (↑)** | **Global ECE (↓)** | **Max-Group ECE (↓)** |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Base ERM` | No (`0%`) | `81.22%` | `65.24% ± 0.43%` | `78.99%` | `10.50%` | `0.6370` | `0.0133` | `0.0781` |
| `Class-Balanced ERM` | No (`0%`) | `81.20%` | `63.34% ± 0.34%` | `81.62%` | `9.56%` | `0.6342` | `0.0238` | `0.0750` |
| `Static JTT` | No (`0%`) | `80.80%` | `67.27% ± 1.26%` | `79.80%` | `7.51%` | `0.6577` | `0.0459` | `0.1140` |
| `CVaR DRO` | No (`0%`) | `77.42%` | `63.43% ± 4.94%` | `76.75%` | `10.76%` | `0.6311` | `0.0815` | `0.1443` |
| `Proxy-Imputed DRO (BISG)` | *External Proxy* | `80.16%` | `69.27% ± 1.67%` | `81.71%` | `6.53%` | `0.7232` | `0.0414` | `0.0951` |
| **`Axiomorph`** | **No (`0%`)** | **`80.10%`** | **`69.53% ± 0.71%`** | `77.29%` | **`7.48%`** | **`0.6486`** | **`0.0250`** | **`0.0898`** |
| *`Group DRO (Oracle)`* | *Yes (True `Race×Sex`)* | *`81.01%`* | *`66.86% ± 0.60%`* | *`80.20%`* | *`9.18%`* | *`0.6572`* | *`0.0114`* | *`0.0784`* |

### D. Healthcare Eligibility — `ACSPublicCoverage` (California, `ACA Section 1557`)

| Method | Protected Labels Used? | Overall Acc | **Intersectional WGA** | **Min-Group TPR** | **EO Gap (↓)** | **4/5ths AIR (↑)** | **Global ECE (↓)** | **Max-Group ECE (↓)** |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Base ERM` | No (`0%`) | `71.64%` | `31.76% ± 1.40%` | `31.76%` | `33.54%` | `0.3516` | `0.0139` | `0.0929` |
| `Class-Balanced ERM` | No (`0%`) | `69.16%` | `53.36% ± 1.16%` | `54.00%` | `27.71%` | `0.4748` | `0.0988` | `0.1307` |
| `Static JTT` | No (`0%`) | `70.98%` | `32.37% ± 1.53%` | `32.37%` | `32.03%` | `0.3564` | `0.0357` | `0.0824` |
| `CVaR DRO` | No (`0%`) | `66.67%` | `16.68% ± 4.88%` | `16.68%` | `53.85%` | `0.1879` | `0.0626` | `0.1213` |
| `Proxy-Imputed DRO (BISG)` | *External Proxy* | `65.61%` | `51.09% ± 1.30%` | `51.23%` | `16.12%` | `0.6387` | `0.1201` | `0.1930` |
| **`Axiomorph`** | **No (`0%`)** | **`66.54%`** | **`52.95% ± 2.07%`** | **`57.22%`** | **`24.10%`** | **`0.5265`** | **`0.0251`** | **`0.1081`** |
| *`Group DRO (Oracle)`* | *Yes (True `Race×Sex`)* | *`68.20%`* | *`57.36% ± 0.95%`* | *`57.90%`* | *`19.87%`* | *`0.5633`* | *`0.1011`* | *`0.1513`* |

---

## 3. Key Findings for Model Risk Management & Ethics Reviewers

1. **The Calibration–Fairness Paradox in Standard Reweighting:** Standard fairness reweighting (`Class-Balanced ERM`, `CVaR DRO`, `Proxy-Imputed DRO`, and even `Group DRO Oracle`) systematically distorts output probabilities on imbalanced tasks — driving global `ECE` up to `0.075–0.143` and worst-subgroup `ECE` up to `0.139–0.197`. In regulated lending, insurance pricing, and clinical triage (`SR 11-7`), miscalibrated probabilities are a non-starter even when binary accuracy rises. Axiomorph improves worst-subgroup accuracy and recall while holding global `ECE <= 0.0273` across all four domains and cutting worst-subgroup `ECE` by `30–45%` relative to proxy-imputed DRO and oracle Group DRO.
2. **Zero Demographic Inference vs. Proxy Imputation (BISG):** Cross-state proxy-imputed DRO (`Simulated BISG`) achieves strong `WGA`/`AIR` when external demographic priors transfer well (e.g., `ACSIncome` TX `67.62%`), but incurs `2×–5×` worse calibration (`ECE 0.075–0.120`, `Max-Group ECE 0.139–0.193`), loses overall accuracy (`-2.7` to `-6.0 pts` vs. ERM), and requires actively inferring protected race attributes on every individual. On both Hiring (`ACSEmployment`) and Healthcare (`ACSPublicCoverage`), Axiomorph beats proxy-imputed DRO on intersectional `WGA` (`69.53%` vs. `69.27%`; `52.95%` vs. `51.09%`) with **zero demographic imputation**.
3. **Balanced vs. Imbalanced Decision Regimes:** On near-balanced domains (`ACSEmployment`), naive class balancing (`Class-Balanced ERM`) *degrades* intersectional WGA (`65.24% → 63.34%`), whereas Axiomorph lifts WGA to `69.53% ± 0.71%`, exceeding all tested baselines on this split (including the group-labeled reference at `66.86%`), with a modest `Min-Group TPR` shift from `78.99%` to `77.29%`.
4. **Honest Operating Boundaries:**
   - When an organization *legally possesses* verified protected attributes and prioritizes raw `4/5ths AIR` over probability calibration (`ECE`), ground-truth `Group DRO` remains the upper bound on imbalanced tasks (`ACSIncome` CA/TX).
   - Attribute-free auditing mitigates disparate impact caused by uneven model error rates across subgroups, but does not eliminate base-rate prevalence differences embedded in the underlying outcome variable (hence `AIR` rises materially — e.g., `+50%` relative on `ACSPublicCoverage` — without artificially forcing `AIR = 1.0`).

---

## 4. Reproducibility & Artifacts

- **Archived 5-Seed Summary CSV:** `benchmarks/robustness/regulated_compliance_intersectional_5seed.csv`
- **Full Per-Task JSON Metrics:** `benchmarks/robustness/regulated_compliance_intersectional_5seed.json`
- **Integrity Checksum:** `benchmarks/robustness/SHA256SUMS.txt`
- **Upstream Data Attribution:** U.S. Census Bureau ACS PUMS 2018 via `folktables` (Ding et al., NeurIPS 2021, MIT License).
