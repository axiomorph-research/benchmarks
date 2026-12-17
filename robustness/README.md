# Subpopulation Robustness & Calibration Track

- **Organization:** [Axiomorph Research](https://github.com/axiomorph-research)
- **Domain:** Annotation-Free Subpopulation Robustness & Probability Calibration (Vision, NLP, Tabular)
- **Status:** Active (5-Seed Verified across `WILDS Waterbirds`, `WILDS CivilComments`, and `Folktables ACS`)
- **Regulated Compliance Brief:** [`REGULATED_COMPLIANCE_REPORT.md`](REGULATED_COMPLIANCE_REPORT.md) · [`regulated_compliance_matched_5seed.csv`](regulated_compliance_matched_5seed.csv) · [`SHA256SUMS.txt`](SHA256SUMS.txt)
- **Contact:** `evals@axiomorph-research.org` | `audits@axiomorph-research.org`

> **Protocol Guarantee:** All Axiomorph evaluations reported below are **100% annotation-free with respect to subgroup/demographic labels** — zero protected-attribute or group labels are used in training, auditing, hyperparameter selection, or calibration. Group-labeled baselines (`Group DRO`, `SUBG`, `DFR`) are included strictly as oracle reference ceilings. For tabular comparisons, every method is evaluated under the **same standardized validation-fit calibration and thresholding protocol**.

---

## 1. Cross-Modal Headline Summary (5 Seeds, 0% Group Labels)

| Modality & Benchmark | Official Metric | Base ERM | Static JTT | **Axiomorph (0% Group Labels)** | Calibration / Notes |
| :--- | :--- | ---: | ---: | ---: | :--- |
| **Vision:** `WILDS Waterbirds` (`ResNet-50`, N=5,794) | Worst-Group Acc (WGA) | `64.6% ± 0.0%` | `79.6% ± 1.2%` | **`81.0% ± 1.0%`** *(end-to-end: `84.3%–85.4%`)* | Brier `0.1098 → 0.0484` |
| **NLP:** `WILDS CivilComments` (`DistilBERT`, N=25,000, 8 IDs) | Official LB ($M_{-5}$) / BPSN | `0.8795` / `0.8278` | `0.8721` / `0.8030` | **`0.8815` / `0.8393`** | Brier `0.0611 → 0.0603` |
| **Tabular (Lending):** `Folktables ACSIncome` (CA 2018, N=10,000, matched) | Intersectional WGA (`8` groups) | `57.94% ± 1.13%` | `62.69% ± 2.03%` | **`60.79% ± 1.96%`** *(fixed `0.5`: `54.70%` vs `54.15%` JTT)* | ECE `0.0178 → 0.0156`; beats `BISG` (`58.89%`) |
| **Tabular (Lending):** `Folktables ACSIncome` (TX 2018, N=10,000, matched) | Intersectional WGA (`8` groups) | `60.78% ± 1.39%` | `61.66% ± 1.39%` | **`64.11% ± 3.06%`** *(beats `Oracle` `60.59%`)* | ECE `0.0155 → 0.0156`; closely tracks `BISG` (`64.51%`) |

---

## 2. Vision & NLP: Official `WILDS` Subpopulation Benchmarks (5 Seeds)

### A. `WILDS Waterbirds` (`ResNet-50`, Official Test Split N=5,794)

| Method (0% Background Labels) | **Worst-Group Acc (WGA)** | Group Mean Acc | Hard-Group AUC | Brier (↓) |
| :--- | ---: | ---: | ---: | ---: |
| Base ERM | `64.6% ± 0.0%` | `83.4% ± 0.0%` | `0.7673 ± 0.0000` | `0.1098 ± 0.0000` |
| Static JTT | `79.6% ± 1.2%` | `89.6% ± 0.4%` | `0.9733 ± 0.0023` | `0.0499 ± 0.0007` |
| **Axiomorph (Fixed Backbone)** | **`81.0% ± 1.0%`** | **`89.8% ± 0.2%`** | `0.9671 ± 0.0023` | **`0.0484 ± 0.0005`** |
| **Axiomorph (End-to-End `ResNet-50`)** | **`84.3%`** *(peak `85.4%`)* | `95.0%` (OA) | `0.9523` | **`0.0394`** *(ECE `0.0296`)* |

- **Late-Epoch Stability (End-to-End `ResNet-50`, Ep 25):** Axiomorph retains `81.0%` WGA at final epoch 25 (vs. `79.9%` Static JTT and `67.8%` Base ERM), with lower late-epoch degradation (`-4.4 pts` vs. `-5.9 pts` Static JTT).

### B. `WILDS CivilComments` (`DistilBERT`, Official Test Split N=25,000, 8 Demographic Identities)

| Method (0% Identity Labels) | **Official LB ($M_{-5}$)** | Overall AUC | Subgroup ($M_{-5}$) | **BPSN** | BNSP | Brier (↓) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Base ERM | `0.8795 ± 0.0000` | `0.9215` | `0.8429` | `0.8278` | `0.9258` | `0.0611` |
| Static JTT (All Errors) | `0.8721 ± 0.0020` | `0.9188` | `0.8371` | `0.8030` | `0.9296` | `0.0636` |
| Static JTT (Top-FP) | `0.8807 ± 0.0004` | `0.9220` | `0.8436` | `0.8307` | `0.9264` | `0.0600` |
| **Axiomorph (0% Identity Labels)** | **`0.8815 ± 0.0006`** | `0.9215` | `0.8430` | **`0.8393`** | `0.9222` | `0.0603` |

---

## 3. Tabular Regulated Domains: `Folktables ACS` Strictly Matched Audit (5 Seeds)

Evaluated on `HistGradientBoosting` across four U.S. Census tasks (`ACSIncome` CA & TX, `ACSEmployment` CA, `ACSPublicCoverage` CA; `8` withheld `Race × Sex` groups; `N = 10,000` unseen test records per task). **Every method below uses identical post-hoc validation-fit calibration and thresholding** (`matched_balanced_threshold`; fixed-`0.5` regime also archived in [`regulated_compliance_matched_5seed.csv`](regulated_compliance_matched_5seed.csv)). See [`REGULATED_COMPLIANCE_REPORT.md`](REGULATED_COMPLIANCE_REPORT.md) for full regulatory context and collaboration notes.

### Strictly Matched Intersectional Comparison (`N = 10,000` Unseen Test per Task)

| Task (Domain) | Method | Protected Labels? | Overall Acc | **Intersectional WGA** | EO Gap (↓) | Brier (↓) | 15-bin ECE (↓) | Max-Grp ECE (↓) |
| :--- | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `ACSIncome` CA (Lending) | Base ERM | No (0%) | `80.95%` | `57.94% ± 1.13%` | `29.14%` | `0.1299` | `0.0178` | `0.1078` |
| `ACSIncome` CA (Lending) | Class-Balanced ERM | No (0%) | `81.01%` | `57.79% ± 0.95%` | `28.97%` | `0.1297` | `0.0169` | `0.1005` |
| `ACSIncome` CA (Lending) | Static JTT | No (0%) | `81.12%` | `62.69% ± 2.03%` | `24.62%` | `0.1302` | `0.0201` | `0.0936` |
| `ACSIncome` CA (Lending) | Proxy Impute (`BISG`) | Proxy Imputed | `80.27%` | `58.89% ± 1.89%` | `25.64%` | `0.1351` | `0.0160` | `0.1067` |
| `ACSIncome` CA (Lending) | **Axiomorph** | **No (0%)** | `80.56%` | **`60.79% ± 1.96%`** | `25.92%` | `0.1330` | **`0.0156`** | `0.1028` |
| `ACSIncome` CA (Lending) | *Group DRO (Oracle)* | *Yes* | `80.20%` | *`65.14% ± 1.10%`* | *`18.40%`* | *`0.1366`* | *`0.0166`* | *`0.1016`* |
| `ACSIncome` TX (Lending) | Base ERM | No (0%) | `79.48%` | `60.78% ± 1.39%` | `26.24%` | `0.1337` | `0.0155` | `0.0886` |
| `ACSIncome` TX (Lending) | Class-Balanced ERM | No (0%) | `79.48%` | `63.13% ± 1.82%` | `24.30%` | `0.1340` | `0.0163` | `0.0940` |
| `ACSIncome` TX (Lending) | Static JTT | No (0%) | `79.29%` | `61.66% ± 1.39%` | `26.36%` | `0.1352` | `0.0176` | `0.0884` |
| `ACSIncome` TX (Lending) | Proxy Impute (`BISG`) | Proxy Imputed | `78.16%` | `64.51% ± 1.90%` | `18.65%` | `0.1411` | `0.0209` | `0.1075` |
| `ACSIncome` TX (Lending) | **Axiomorph** | **No (0%)** | `78.98%` | **`64.11% ± 3.06%`** | `23.05%` | `0.1372` | **`0.0156`** | `0.0909` |
| `ACSIncome` TX (Lending) | *Group DRO (Oracle)* | *Yes* | `78.55%` | *`60.59% ± 1.57%`* | *`23.99%`* | *`0.1388`* | *`0.0188`* | *`0.0913`* |
| `ACSEmployment` CA (Hiring) | Base ERM | No (0%) | `80.49%` | `71.29% ± 0.77%` | `7.67%` | `0.1322` | `0.0174` | `0.0834` |
| `ACSEmployment` CA (Hiring) | **Axiomorph** | **No (0%)** | `79.99%` | `70.97% ± 2.17%` | **`7.44%`** | `0.1359` | `0.0212` | `0.0866` |
| `ACSEmployment` CA (Hiring) | *Group DRO (Oracle)* | *Yes* | `80.35%` | *`71.51% ± 0.26%`* | *`7.77%`* | *`0.1341`* | *`0.0155`* | *`0.0837`* |
| `ACSPublicCoverage` CA (Health) | Base ERM | No (0%) | `68.13%` | `54.29% ± 1.85%` | `24.53%` | `0.1877` | `0.0135` | `0.0980` |
| `ACSPublicCoverage` CA (Health) | **Axiomorph** | **No (0%)** | `67.55%` | `52.73% ± 1.36%` | `28.73%` | `0.1895` | `0.0150` | **`0.0933`** |
| `ACSPublicCoverage` CA (Health) | *Group DRO (Oracle)* | *Yes* | `66.85%` | *`54.79% ± 0.90%`* | *`18.19%`* | *`0.1909`* | *`0.0151`* | *`0.0988`* |

- **Matched-Protocol Takeaway & Near-Ceiling Scope Boundary:** Under strictly matched calibration and thresholding, `Axiomorph` (`0%` labels) delivers `+2.85` pts (`60.79%`) on `ACSIncome` CA (beating `Base ERM`, `Class-Balanced`, `CVaR DRO`, and `BISG` while trailing `Static JTT` `62.69%` at balanced threshold, and beating `Static JTT` at fixed `0.5`: `54.70%` vs `54.15%`) and `+3.33` pts (`64.11%`) on `ACSIncome` TX (beating `Base ERM`, `Static JTT`, and `Group DRO Oracle` `60.59%`). On `ACSEmployment` CA and `ACSPublicCoverage` CA, matched `Base ERM` already sits within `0.22–0.50` points of group-labeled `Oracle`, where `Axiomorph` achieves the lowest Equal Opportunity Gap on Hiring (`7.44%`) and lower worst-subgroup ECE on Healthcare (`0.0933`) without exceeding matched `Base ERM` on raw WGA.

### Wall-Clock Runtime Scalability (`ACSIncome` CA 2018, `HistGradientBoosting`)

| Method | `N = 2,000` | `N = 10,000` | `N = 50,000` | **`N = 150,000`** | Ratio vs. ERM at `150k` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Base ERM | `0.28s` | `0.26s` | `0.48s` | **`1.30s`** | `1.00×` |
| **Axiomorph (Audit-Only)** | `0.34s` | `0.32s` | `0.24s` | **`0.40s`** | **`0.30×`** |
| **Axiomorph (Full Pass)** | `0.93s` | `0.89s` | `1.52s` | **`4.21s`** | **`3.25×`** |
| Static JTT (Literature `20×` Row-Dup) | `0.62s` | `0.56s` | `2.09s` | `6.63s` | `5.11×` |
| CVaR DRO (4 Outer Rounds) | `2.07s` | `1.24s` | `4.83s` | `16.88s` | `13.02×` |
| *Group DRO (Oracle, 6 Outer Rounds)* | `1.56s` | `2.72s` | `8.21s` | `21.92s` | `16.90×` |

---

## 4. Observed Scope & Operating Boundaries

- **Near-Ceiling Tabular Splits:** When standardized calibration and thresholding alone place `Base ERM` within `<0.5` points of group-labeled `Group DRO (Oracle)` (e.g., `ACSEmployment` CA and `ACSPublicCoverage` CA on GBDTs), additional sample reweighting has limited WGA headroom and should be evaluated transparently against calibration/gap trade-offs.
- **Extreme Class-Skew Ranking Regimes:** On the historical Kaggle Jigsaw 2019 Private Leaderboard (`97,320` test rows, `~8%` positive base rate, ROC-AUC-based generalized mean metric), well-tuned ERM (`0.9170` hard-target / `0.9203` soft-target) remained ahead of all evaluated group-blind reweighting methods (`0.9155–0.9184`) on the composite ranking score, though probability accuracy improved consistently (Brier `0.0477 → 0.0369` hard; `0.0395 → 0.0355` soft).
- **High-Noise / Ultra-Rare Subgroup Floors:** In settings where natural annotation noise greatly exceeds the prevalence of an affected subgroup (e.g., `<1%` subgroup prevalence under high crowd-annotator disagreement), annotation-free auditing provides enrichment for human review rather than full autonomous remediation.

---

## 5. Provenance & Acknowledgments

- **WILDS Benchmarks:** Official `Waterbirds` and `CivilComments` splits from the Stanford WILDS benchmark suite (Koh et al., ICML 2021).
- **Folktables ACS:** Official US Census PUMS 2018 tasks via `folktables` (Ding et al., NeurIPS 2021, MIT License).
- **Baselines:** Standard ERM, Class-Balanced ERM, Static JTT (Liu et al., ICML 2021), CVaR DRO, SUBG, Group DRO (Sagawa et al., ICLR 2020), and DFR (Kirichenko et al., ICLR 2023).

---

## 6. Citation

```bibtex
@misc{axiomorph2026robustness,
  title  = {Axiomorph Robustness Benchmarks: Annotation-Free Subpopulation Hardening and Calibration},
  author = {Melcher, Dan and {Axiomorph Research}},
  year   = {2026},
  url    = {https://github.com/axiomorph-research/benchmarks/tree/main/robustness}
}
```
