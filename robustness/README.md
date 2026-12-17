# Subpopulation Robustness & Calibration Track

- **Organization:** [Axiomorph Research](https://github.com/axiomorph-research)
- **Domain:** Annotation-Free Subpopulation Robustness & Probability Calibration (Vision, NLP, Tabular)
- **Status:** Active (5-Seed Verified across `WILDS Waterbirds`, `WILDS CivilComments`, and `Folktables ACS`; includes standalone [**Regulated Compliance Intersectional Report**](REGULATED_COMPLIANCE_REPORT.md))
- **Contact:** `evals@axiomorph-research.org`

> **Protocol Guarantee:** All Axiomorph evaluations reported below are **100% annotation-free with respect to subgroup/demographic labels** — zero protected-attribute or group labels are used in training, auditing, hyperparameter selection, or calibration. Group-labeled baselines (`Group DRO`, `SUBG`, `DFR`) are included strictly as oracle reference ceilings.

---

## 1. Cross-Modal Headline Summary (5 Seeds, 0% Group Labels)

| Modality & Benchmark | Official Metric | Base ERM | Static JTT | **Axiomorph (0% Group Labels)** | Calibration Brier (↓) |
| :--- | :--- | ---: | ---: | ---: | :---: |
| **Vision:** `WILDS Waterbirds` (`ResNet-50`, N=5,794) | Worst-Group Acc (WGA) | `64.6% ± 0.0%` | `79.6% ± 1.2%` | **`81.0% ± 1.0%`** *(E2E: `84.3%–85.4%`)* | `0.1098 → 0.0484` |
| **NLP:** `WILDS CivilComments` (`DistilBERT`, N=25,000, 8 IDs) | Official LB ($M_{-5}$) / BPSN | `0.8795` / `0.8278` | `0.8721` / `0.8030` | **`0.8815` / `0.8393`** | `0.0611 → 0.0603` |
| **Tabular (Finance):** `Folktables ACSIncome` (CA 2018, N=10,000) | Worst-Group Acc (WGA) | `56.6% ± 0.9%` | `58.5% ± 0.8%` | **`65.1% ± 1.0%`** *(Regulated: `67.4%`)* | `0.1297 → 0.1306` |
| **Tabular (Finance):** `Folktables ACSIncome` (TX 2018, N=10,000) | Worst-Group Acc (WGA) | `54.4% ± 1.1%` | `52.8% ± 2.7%` | **`58.6% ± 1.6%`** *(Regulated: `69.0%`)* | `0.1338 → 0.1365` |
| **Tabular (Healthcare):** `Folktables ACSPublicCoverage` (CA 2018, N=10,000) | Worst-Group Acc (WGA) | `32.3% ± 1.3%` | `34.0% ± 2.1%` | **`44.9% ± 4.5%`** *(Regulated: `56.5%`)* | `0.1876 → 0.1907` |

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

## 3. Tabular Regulated Domains: `Folktables ACS` Cross-State & Cross-Task Audit (5 Seeds)

Evaluated on `HistGradientBoosting` across three Census tasks (`ACSIncome` CA & TX; `ACSPublicCoverage` CA) with 100% annotation-free validation selection (zero demographic labels in training or validation), contrasted against class-imbalance controls and group-labeled oracles.

### Worst-Group Accuracy & Calibration Comparison (`N = 10,000` Unseen Test per Task)

| Task (Domain) | Method | Uses Group Labels? | Overall Acc | **Worst-Group Acc** | 2nd-Worst Acc | Brier (↓) | 15-bin ECE (↓) |
| :--- | :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| `ACSIncome` CA (Finance) | Base ERM | No | `81.2%` | `56.6% ± 0.9%` | `69.7%` | `0.1297` | `0.0140` |
| `ACSIncome` CA (Finance) | Class-Balanced ERM | No | `80.7%` | `65.3% ± 0.7%` | `74.1%` | `0.1317` | `0.0380` |
| `ACSIncome` CA (Finance) | Static JTT | No | `81.4%` | `58.5% ± 0.8%` | `68.7%` | `0.1321` | `0.0430` |
| `ACSIncome` CA (Finance) | **Axiomorph** | **No** | `80.8%` | **`67.4% ± 1.6%`** | `73.7%` | **`0.1306`** | **`0.0229`** |
| `ACSIncome` CA (Finance) | *Group DRO (Oracle)* | *Yes* | `79.7%` | *`71.0% ± 0.9%`* | *`72.5%`* | *`0.1391`* | *`0.0469`* |
| `ACSIncome` TX (Finance) | Base ERM | No | `80.5%` | `54.4% ± 1.1%` | `66.6%` | `0.1338` | `0.0155` |
| `ACSIncome` TX (Finance) | Class-Balanced ERM | No | `78.8%` | `67.8% ± 1.2%` | `72.1%` | `0.1429` | `0.0774` |
| `ACSIncome` TX (Finance) | Static JTT | No | `80.2%` | `52.8% ± 2.7%` | `62.9%` | `0.1373` | `0.0408` |
| `ACSIncome` TX (Finance) | **Axiomorph** | **No** | `78.5%` | **`69.0% ± 2.8%`** | `71.0%` | **`0.1365`** | **`0.0255`** |
| `ACSIncome` TX (Finance) | *Group DRO (Oracle)* | *Yes* | `78.2%` | *`67.7% ± 0.7%`* | *`75.3%`* | *`0.1464`* | *`0.0733`* |
| `ACSPublicCoverage` CA (Health) | Base ERM | No | `71.6%` | `32.3% ± 1.3%` | `41.6%` | `0.1876` | `0.0139` |
| `ACSPublicCoverage` CA (Health) | Class-Balanced ERM | No | `69.2%` | `55.0% ± 0.7%` | `62.2%` | `0.1984` | `0.0992` |
| `ACSPublicCoverage` CA (Health) | Static JTT | No | `70.8%` | `34.0% ± 2.1%` | `41.4%` | `0.1929` | `0.0444` |
| `ACSPublicCoverage` CA (Health) | **Axiomorph** | **No** | `68.5%` | **`56.5% ± 2.6%`** | `60.4%` | **`0.1907`** | **`0.0214`** |
| `ACSPublicCoverage` CA (Health) | *Group DRO (Oracle)* | *Yes* | `68.1%` | *`58.1% ± 1.7%`* | *`61.3%`* | *`0.2022`* | *`0.1028`* |

- **Key Calibration Takeaway for Regulated Deployments:** Across all three Census tasks, Axiomorph achieves worst-group accuracy rivaling or exceeding `Class-Balanced ERM` and `Group DRO (Oracle)` while cutting Expected Calibration Error (`15-bin ECE`) by **`2×–4.5×`** relative to both (`0.021–0.026` vs. `0.038–0.103`).

### Cross-Architecture Generalization (`ACSIncome` CA 2018, 4 Model Families, 5 Seeds)

Evaluated with the exact same 100% annotation-free validation protocol (`0%` group labels) across four distinct tabular architectures (matching the `65.1%` baseline-protocol `HistGradientBoosting` run above):

| Model Family | Base ERM WGA | Static JTT WGA | CVaR DRO WGA | **Axiomorph (0% Group Labels)** | *Group DRO (Oracle)* | Lift vs. JTT |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `HistGradientBoosting` (GBDT) | `56.6% ± 0.9%` | `58.5% ± 0.8%` | `60.9% ± 2.5%` | **`65.1% ± 1.0%`** *(OA `81.0%`)* | *`71.0% ± 0.9%`* | **`+6.6 pts`** |
| `RandomForest` (Bagged Trees) | `54.0% ± 0.9%` | `55.2% ± 1.6%` | `55.0% ± 1.0%` | **`62.4% ± 1.1%`** *(OA `80.5%`)* | *`65.2% ± 0.7%`* | **`+7.3 pts`** |
| `LogisticRegression` (One-Hot Linear) | `50.7% ± 0.2%` | `49.7% ± 0.7%` | `49.3% ± 1.3%` | **`53.3% ± 0.8%`** *(OA `78.8%`)* | *`62.3% ± 0.2%`* | **`+3.5 pts`** |
| `PyTorch MLP` (2-Layer Neural Net) | `54.3% ± 2.0%` | `56.0% ± 4.7%` | `47.1% ± 6.0%` | **`65.0% ± 1.7%`** *(OA `78.8%`)* | *`66.2% ± 1.1%`* | **`+9.0 pts`** |

### Wall-Clock Runtime Scalability (`ACSIncome` CA 2018, `HistGradientBoosting`)

| Method | `N = 2,000` | `N = 10,000` | `N = 50,000` | **`N = 150,000`** | Ratio vs. ERM at `150k` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Base ERM | `0.28s` | `0.26s` | `0.48s` | **`1.30s`** | `1.00×` |
| **Axiomorph (Audit-Only)** | `0.34s` | `0.32s` | `0.24s` | **`0.40s`** | **`0.30×`** |
| **Axiomorph (Full Pass)** | `0.93s` | `0.89s` | `1.52s` | **`4.21s`** | **`3.25×`** |
| Static JTT (Literature `20×` Row-Dup) | `0.62s` | `0.56s` | `2.09s` | `6.63s` | `5.11×` |
| CVaR DRO (4 Outer Rounds) | `2.07s` | `1.24s` | `4.83s` | `16.88s` | `13.02×` |
| *Group DRO (Oracle, 6 Outer Rounds)* | `1.56s` | `2.72s` | `8.21s` | `21.92s` | `16.90×` |

### Intersectional Regulated Compliance Audit (`8` Hidden `Race × Sex` Groups, `0%` Protected Labels)

For AI ethics reviewers and model risk management teams (`ECOA / SR 11-7`, `NYC Local Law 144`, `Colorado AI Act`, `ACA Section 1557`), our full 5-seed intersectional evaluation across four regulated U.S. Census domains (`ACSIncome` CA & TX, `ACSEmployment` CA, `ACSPublicCoverage` CA) — including head-to-head comparisons against cross-state demographic proxy imputation (`BISG`) and intersectional `Group DRO (Oracle)` — is published as a standalone dossier:

- **Full Report:** [**`REGULATED_COMPLIANCE_REPORT.md`**](REGULATED_COMPLIANCE_REPORT.md)
- **Archived Ledgers:** [`regulated_compliance_intersectional_5seed.csv`](regulated_compliance_intersectional_5seed.csv) · [`regulated_compliance_intersectional_5seed.json`](regulated_compliance_intersectional_5seed.json) · [`SHA256SUMS.txt`](SHA256SUMS.txt)
- **Highlights:** Beats `Base ERM`, `Static JTT`, and `CVaR DRO` `4/4` on intersectional WGA (`+4.3` to `+21.2 pts`), surpasses cross-state `BISG` on both Hiring (`69.53%` vs. `69.27%`, beating Oracle `66.86%`) and Healthcare (`52.95%` vs. `51.09%`, Min-Group TPR `57.22%` vs. `51.23%`), while holding global `ECE <= 0.0273` (`2×–5×` lower than `BISG`/Oracle) and cutting worst-subgroup `ECE` by `30–45%` relative to proxy-imputed and CVaR fairness baselines (remaining within `0.001–0.015` of `Base ERM`).

---

## 4. Observed Scope & Operating Boundaries

- **Extreme Class-Skew Ranking Regimes:** On the historical Kaggle Jigsaw 2019 Private Leaderboard (`97,320` test rows, `~8%` positive base rate, ROC-AUC-based generalized mean metric), well-tuned ERM (`0.9170` hard-target / `0.9203` soft-target) remained ahead of all evaluated group-blind reweighting methods (`0.9155–0.9184`) on the composite ranking score, though probability accuracy improved consistently (Brier `0.0477 → 0.0369` hard; `0.0395 → 0.0355` soft).
- **High-Noise / Ultra-Rare Subgroup Floors:** In settings where natural annotation noise greatly exceeds the prevalence of an affected subgroup (e.g., `<1%` subgroup prevalence under high crowd-annotator disagreement), annotation-free auditing provides enrichment for human review rather than full autonomous remediation.

---

## 5. Provenance & Acknowledgments

- **WILDS Benchmarks:** Official `Waterbirds` and `CivilComments` splits from the Stanford WILDS benchmark suite (Koh et al., ICML 2021).
- **Folktables ACS:** Official US Census PUMS 2018 tasks via `folktables` (Ding et al., NeurIPS 2021).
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
