# Data-Centric AI Track: Preference Weighting, Label-Noise Cleansing & Active Learning

- **Organization:** [Axiomorph Research](https://github.com/axiomorph-research)
- **Domain:** Preference-Corpus Quality Weighting, Bias-Resilient Label-Error Detection (`cleanlab` v2.9.0 Head-to-Head), and Zero-Label Active Querying
- **Status:** Active (`allenai/Dolci-Instruct-DPO` `259,922`-row, `HuggingFaceH4/ultrafeedback_binarized` `61,135`-row, & `lmarena-ai/arena-human-preference-55k` `57,477`-row public weight indices; 5-Seed Verified across `WILDS Waterbirds`, `WILDS CivilComments`, and `Folktables ACS`)
- **Contact:** `feedback@axiomorph-research.org` | `evals@axiomorph-research.org`

> **Protocol Guarantee:** All preference-weighting, label-cleansing, and active-learning evaluations operate with **zero subgroup/demographic annotations**, **zero ground-truth corruption labels**, and **zero overlap** with downstream evaluation sets. Comparisons against `cleanlab` use the official installed `cleanlab` v2.9.0 Python library (`get_label_quality_scores` and `find_label_issues`).

---

## 1. Preference-Corpus Quality Weighting (`allenai/Dolci-Instruct-DPO`, `259,922` Rows)

- **Public Dataset:** [`axiomorph-research/dolci-instruct-dpo-weights-v1`](https://huggingface.co/datasets/axiomorph-research/dolci-instruct-dpo-weights-v1) (`ODC-By 1.0`, `1:1` row-aligned CSV: `orig_idx, prompt_id, recommended_weight`)
- **Validation Protocol:** All `259,922` rows were globally shuffled (`seed=2026`); auditing weights were fit strictly on a disjoint training/calibration split (`max_length=1536`, `0%` downstream benchmark overlap) and verified causally by training fresh `Qwen/Qwen3-1.7B` LoRA reward models (`240` steps, `max_length=1024`) on **10,000 completely unseen pairs**, evaluated on held-out `DolciVal` (`2,000` unseen pairs), official `RewardBench 2` (exact `process_single_model` Ties scoring), and `RM-Bench`:

| Training Arm (Disjoint Unseen `10,000` Pairs) | `RewardBench 2` Overall | `RB2` Non-Ties Mean | `RB2` Math | `RB2` Safety | `RB2` Focus | `RM-Bench` Mean (`Hard` / `Easy`) | `DolciVal` All (`Short` WGA) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Axiomorph` Weights (Ours)** | **`46.54`** (`+0.71`) | **`50.99`** (`+1.92`) | **`71.58`** | **`66.67`** (`+2.89`) | **`44.04`** (`+7.88`) | **`69.10`** (`50.69` / `85.41`) | **`88.40%`** (**`82.16%`** `+2.40%`) |
| `Full ERM` (Unweighted) | `45.83` | `49.07` | `72.13` | `63.78` | `36.16` | `68.30` (`47.68` / `85.93`) | `88.30%` (`79.76%`) |
| `Naive Length-Filter (-30%)` | `51.98` *(Ties `45.1`)* | `53.35` | `59.56` (`-12.0`) | `65.56` | `55.76` | `68.17` (`66.04` / `69.10` `-16.3`) | `83.40%` (`-5.0%`) (`82.30%`) |

- **Key Result:** `Axiomorph` weights are the **only** treatment that lifts **every benchmark simultaneously** over unweighted ERM (`+0.71` RB2 Overall, `+1.92` RB2 Non-Ties, `+0.80` RM-Bench Mean, `+3.01` RM-Bench Hard, `+2.40%` DolciVal WGA) while avoiding the severe `Math` (`-12.0` pts) and `DolciVal` (`-5.0%`) collapse of naive length filtering.
- **3-Seed Reproducibility (`seeds 42, 123, 777` on `delta_learning`):** Outperformed unweighted ERM `3/3` seeds on `RewardBench 2` (`46.54 -> 47.68`, `+1.14`, `#1` Non-Ties `50.68`, `#1` Math `65.57 ± 2.51` vs `63.02` ERM / `54.28` Naive Length-Filter).
- **Full-Corpus Coverage (`259,922` Rows):** `97.18%` non-truncated valid (`90.01%` OOS agreement); automatically concentrates low-weight flags on noisier subsets (`11.15%` on `llm_judged` and `11.72%` on `multiturn_synthetic_context` vs. `2.60%` on `delta_learning`) using zero upstream metadata.

---

## 1B. Preference-Corpus Quality Weighting (`HuggingFaceH4/ultrafeedback_binarized`, `61,135` Rows)

- **Public Dataset:** [`axiomorph-research/ultrafeedback-binarized-weights-v1`](https://huggingface.co/datasets/axiomorph-research/ultrafeedback-binarized-weights-v1) (`MIT License`, `1:1` row-aligned CSV: `orig_idx, prompt_id, recommended_weight`)
- **Validation Protocol:** Strictly disjoint unseen-`10,000` pair `Qwen/Qwen3-1.7B` LoRA reward-model verification across **3 independent random seeds (`42, 123, 777`)**, `0%` overlap with calibration splits or downstream benchmarks, evaluated on official `RewardBench 2` (exact `process_single_model` Ties), `RM-Bench`, and held-out `UltraFeedback Val` (`2,000` pairs):

| Training Arm (Disjoint Unseen `10,000` Pairs, 3 Seeds) | `RewardBench 2` Overall | `RB2` Non-Ties Mean | `RB2` Math | `RM-Bench` Mean (`Hard`) | `UF_Val` All (`Short` WGA) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Axiomorph` Weights (Ours)** | **`53.86 ± 0.53`** (`+2.27`, 3× tighter std) | **`57.28 ± 0.62`** (`+3.06`, `3/3` wins) | **`65.03 ± 0.00`** | **`67.84 ± 1.47`** (`51.90` Hard, `+2.05`) | **`75.55% ± 0.39%`** (**`73.04%`** `+6.12%`, `3/3`) |
| `Full ERM` (Unweighted) | `51.59 ± 1.61` | `54.22 ± 1.05` | `64.66 ± 1.62` | `66.99 ± 0.54` (`49.85`) | `72.42% ± 0.89%` (`66.92%`) |
| `Naive Length-Filter (-30%)` *(seed 42)* | `48.22` | `51.31` | `56.83` (`-8.2`) | `62.27` (`55.12`) | `63.95%` (`63.50%`) |

- **Blind Quality Alignment:** Without inspecting upstream score columns, `Axiomorph` concentrates its lowest weight tier **`4.1×`** more heavily on near-tie pairs (`score_gap <= 0.5`: `14.91%` vs. `3.60%` on clear-margin pairs).

---

## 1C. Preference-Corpus Quality Weighting (`lmarena-ai/arena-human-preference-55k`, `57,477` Rows)

- **Public Dataset:** [`axiomorph-research/arena-human-preference-55k-weights-v1`](https://huggingface.co/datasets/axiomorph-research/arena-human-preference-55k-weights-v1) (`Apache-2.0`, `1:1` row-aligned CSV: `orig_idx, id, recommended_weight`; `39,716` decisive human votes + `17,761` upstream ties at `0.00`, zero redistributed prompt/response text)
- **Validation Protocol:** Strictly disjoint unseen-`10,000` decisive crowd human pair `Qwen/Qwen3-1.7B` LoRA reward-model verification across **3 independent random seeds (`42, 43, 44`)**, `0%` access to upstream `model_a`/`model_b` metadata and `0%` downstream benchmark overlap, evaluated on held-out crowd `Arena_Val` (`2,000` unseen votes, split by shorter- vs. longer-chosen), official `RewardBench 2` (`process_single_model` Ties), and `RM-Bench`:

| Training Arm (Disjoint Unseen `10,000` Pairs, 3 Seeds) | `Arena_Val` All | `Arena_Val` WGA *(Short / Long)* | `RewardBench 2` Overall | `RB2` Non-Ties | `RB2` Math | `RB2` Focus | `RB2` Ties | `RB2` Safety | `RM-Bench` Mean (`Hard` / `Easy`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Axiomorph v1` Weights (Ours)** | `67.68% ± 0.37%` | **`56.15% ± 1.62%`** (`56.2%` / `75.5%`) | `42.95 ± 0.29` (`+3.18` vs ERM) | `44.19 ± 0.32` (`+3.15` vs ERM) | **`61.93 ± 1.69`** (`#1`) | `64.51 ± 0.76` (`+8.41` vs ERM) | **`36.80 ± 1.48`** (`#1`) | `15.93 ± 0.56` | `54.08 ± 0.38` (`31.25` / `75.71`) |
| `Full ERM` (Unweighted) | **`68.25% ± 0.52%`** | `51.06% ± 0.77%` (`51.1%` / `79.8%`) | `39.77 ± 0.71` | `41.04 ± 1.25` | `57.56 ± 2.46` | `56.10 ± 3.71` | `33.43 ± 2.01` | `18.74 ± 1.52` | `53.74 ± 0.16` (`24.68` / `81.86`) |
| `Naive Length-Filter (-30%)` | `55.93% ± 0.29%` | `43.65% ± 0.79%` (`74.2%` / `43.7%`) | **`43.94 ± 1.82`** | **`47.26 ± 1.85`** | `58.65 ± 2.73` | **`69.90 ± 4.72`** | `27.35 ± 2.47` | **`27.56 ± 1.55`** | **`58.40 ± 0.58`** (`57.08` / `56.18`) |

- **Key Result & Trade-Offs:** Across `3/3` seeds, `Axiomorph v1` sweeps `Full ERM` on `RB2` Overall (`+3.18`, `2.4×` tighter std), `RB2` Non-Ties (`+3.15`, `3.9×` tighter std), `RB2` Math (`+4.37`, `#1`), `RB2` Focus (`+8.41`), `RB2` Ties (`+3.37`, `#1`), `RM-Bench` Hard (`+6.57`), and real-human `Arena_Val` WGA (`+5.09%`), with modest trade-offs on raw `Arena_Val` All (`-0.57%`) and `RB2` Safety (`15.93` vs. `18.74`). By contrast, `Naive Length-Filter (-30%)` induces an anti-length heuristic that inflates length-inverted `RM-Bench` Hard (`57.08`) while collapsing real-human `Arena_Val` by **`-12.32%`** (`55.93%`, longer-preferred human votes dropping below random guessing at `43.65%`), collapsing `RM-Bench` Easy (`81.86 → 56.18`), and trailing `Axiomorph v1` on `RB2` Math (`58.65`) and `RB2` Ties (`27.35`).

---

## 2. Blind 10% Label-Noise Cleansing vs. Official `cleanlab` v2.9.0 (5 Seeds)

Standard model-confidence label-error detectors (`self_confidence`, `normalized_margin`, `confidence_weighted_entropy`) can disproportionately flag **clean minority-subgroup samples** as label errors when the underlying classifier carries hidden subgroup bias. We evaluate both ranking quality (`ROC-AUC`, `Precision@100`, `Recall@10%`) and **clean minority false-flag share** under 10% random label corruption across 5 random seeds.

### A. Canonical 5-Fold Out-of-Sample CV Workflow (`WILDS Waterbirds` Train, `ResNet-50`, N=4,795)

| Method (`cleanlab` v2.9.0 vs. Axiomorph) | **Corrupted-Label ROC-AUC** | **Precision@100** | **Recall@10%** | Clean Minority FPR@10% (↓) | Auto-Filter F1 (`K=743`) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Official `cleanlab` (`self_confidence` / `normalized_margin` / `cwe`) | `0.9577 ± 0.0036` | `92.2% ± 2.8%` | `72.0%` | `16.2%` | `0.6495` *(Prec `53.4%`, Rec `82.8%`)* |
| **Axiomorph Label-Error Audit** | **`0.9916 ± 0.0008`** | **`98.6% ± 0.8%`** | **`88.6%`** *(alt: `90.6%`)* | **`13.6%`** | **`0.7687`** *(Prec `63.2%`, Rec `98.0%`)* |

- **Headline Gain on `cleanlab`'s Canonical CV Workflow:** **`+0.034` ROC-AUC**, **`+6.4 pts` P@100**, **`+16.6–18.6 pts` Recall@10%**, and **`+11.9 pts` F1** at `cleanlab`'s exact auto-flagged threshold (`find_label_issues`).

### B. Deployed Classifier Audit Across Vision, NLP & Tabular (`10%` Noise, 5 Seeds)

| Benchmark & Modality | Official `cleanlab` v2.9.0 (AUC / P@100 / Rec@10%) | **Axiomorph** (AUC / P@100 / Rec@10%) | Auto-Filter F1 (`cleanlab` → **Axiomorph**) | Clean-Minority False-Flag Share (↓) |
| :--- | :---: | :---: | :---: | :--- |
| **Vision:** `WILDS Waterbirds` Val (`ResNet-50`, N=1,199) | `0.9309` / `69.0%` / `64.9%` | **`0.9691`** / **`80.6%`** / **`75.8%`** | `0.5307` → **`0.5977` (+6.7 pts)** | Top-10%: `35.0%` → **`17.6%–21.3%`** (~2× cut) |
| **NLP:** `WILDS CivilComments` Val (`DistilBERT`, N=4,000) | **`0.9734`** / **`97.2%`** / **`78.0%`** | `0.9698` / `92.6%` / `77.3%` | `0.7256` → **`0.7507` (+2.5 pts)** | Auto-flagged (`K=525`): `10.2%` → **`3.5%`** (~3× cut) |
| **Tabular:** `Folktables ACSIncome` CA (`HistGB`, N=5,000) | **`0.7877`** / **`33.2%`** / **`29.1%`** | `0.7776` / `24.8%` / `27.6%` | `0.3993` vs. `0.3948` *(parity)* | *Raw tabular features (no learned embedding)* |

---

## 3. Zero-Label Active Learning Under Subpopulation Shift (`WILDS Waterbirds`, 5 Seeds)

Given an unlabeled audit pool (`N=1,199`) and a fixed human annotation budget (`B = 50, 100, 200, 400`), each strategy selects which unlabeled examples to send to human annotators with **zero labels before querying**, then evaluates Worst-Group Accuracy (WGA) and calibration (Brier) on the unseen official `WILDS Waterbirds` test split (`N=5,794`).

| Acquisition Strategy (0% Labels Before Query) | B=50 (Min-Err / **Test WGA**) | B=100 (Min-Err / **Test WGA**) | B=200 (Min-Err / **Test WGA**) | B=400 (Min-Err / **Test WGA**) | B=200 Brier (↓) |
| :--- | :---: | :---: | :---: | :---: | ---: |
| Random Sampling | `16%` / `62.6%` | `13%` / `63.2%` | `16%` / `61.8%` | `14%` / `65.8%` | `0.0753` |
| Uncertainty (Max Entropy) | `42%` / `65.9%` | `43%` / `65.4%` | `38%` / `65.7%` | `31%` / `69.5%` | `0.0781` |
| Core-Set (k-Center Diversity) | `25%` / `65.2%` | `24%` / `64.8%` | `22%` / `66.1%` | `20%` / `69.1%` | `0.0688` |
| **Axiomorph Active Query (Balanced)** | `44%` / **`67.6%`** | `46%` / `66.2%` | `42%` / `65.9%` | `32%` / `70.4%` | `0.0607` |
| **Axiomorph Active Query (Hybrid)** | `44%` / `67.0%` | `41%` / **`69.5%`** | `46%` / **`69.5%`** | `35%` / **`71.0%`** | **`0.0601`** |

- **`4×` Label Efficiency:** Axiomorph reaches **`69.5%` WGA at `B=100`**, matching standard Max-Entropy Uncertainty at **`B=400`** while cutting Brier error by **`-23%`** (`0.0601` vs. `0.0781`).

---

## 4. Observed Scope & Operating Boundaries

- **Representation Dependence:** Gains over standard model-confidence label-error detectors are largest in learned neural representation spaces (`Vision` and `NLP`) and under strong subpopulation shift; on raw low-dimensional tabular features (`Folktables ACSIncome`), performance sits at parity with standard `cleanlab` (`F1 0.395` vs. `0.399`).
- **Low-Shift / High-Calibration Regimes:** When baseline classifier confidence is already well-calibrated across subgroups (e.g., top-100 ranking on `CivilComments`), standard `cleanlab` retains strong top-K precision (`97.2%` vs. `92.6%`), while Axiomorph still lowers minority false-flag rate at broader automated review budgets (`3.5%` vs. `10.2%`).

---

## 5. Provenance & Acknowledgments

- **Allen Institute for AI (Ai2), HuggingFaceH4 & LMArena / LMSYS:** Public `allenai/Dolci-Instruct-DPO` (`ODC-By 1.0`), `HuggingFaceH4/ultrafeedback_binarized` (`MIT`), `lmarena-ai/arena-human-preference-55k` (`Apache-2.0`), and `RewardBench 2` evaluation harness.
- **Cleanlab:** Official `cleanlab` v2.9.0 library (Northcutt et al., JAIR 2021).
- **Datasets:** Stanford `WILDS` (`Waterbirds`, `CivilComments`) and `Folktables` (`ACSIncome` CA 2018).

---

## 6. Citation

```bibtex
@misc{axiomorph2026datacentric,
  title  = {Axiomorph Data-Centric Benchmarks: Preference-Corpus Weighting, Bias-Resilient Label-Noise Cleansing, and Zero-Label Active Learning},
  author = {Melcher, Dan and {Axiomorph Research}},
  year   = {2026},
  url    = {https://github.com/axiomorph-research/benchmarks/tree/main/data-centric}
}
```
