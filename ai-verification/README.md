# Groundedness & Hallucination Verification Track (`ai-verification/`)

- **Organization:** [Axiomorph Research](https://github.com/axiomorph-research)
- **Availability:** Proprietary Private / Hosted Enterprise Suite (black-box evaluation only; weights are not distributed publicly). Contact `evals@axiomorph-research.org` for API access or enterprise evaluation.
- **Domain:** RAG Groundedness, Factual Consistency, Multi-Speaker Attribution, Long-Context Verification, and Numeric Claim Auditing

---

## 1. Flagship Fast Verifier: `Axiomorph-Verify-v2` (Black-Box Summary)

`Axiomorph-Verify-v2` is Axiomorph's upgraded fast groundedness, hallucination, and multi-speaker attribution verification engine, designed for real-time RAG, long-context memory, and agentic safety gating at sub-10 ms GPU latency and `<1 GB` VRAM.

All results below are measured on cold-loaded inference (`bf16`), alongside open-weight NLI verifier baselines evaluated under identical harness conditions:

| Model / Verifier | Footprint / Speed | `RAGTruth` Test (`300` pairs, AUROC) | `LLM-AggreFact` Pure-OOD (`300` pairs, AUROC) | `HaluBench` Pure-OOD (`240` pairs, AUROC) | `LongMemEval-S` Abstention (`500` items, Hybrid AUROC) | Long-Context Needle (`90` docs, TPR@5% FPR) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Axiomorph-Verify-v2` (Flagship)** | **`9.5 ms/pair` (`105.7 pairs/s`, `946 MB` VRAM)** | **`0.7996`** (`QA 0.846`, `Data2txt 0.836`, `Summary 0.754`) | **`0.7287`** | `0.5661` | **`0.8195`** (`OOF BAcc 76.7%`) | **`100.0%`** (`AUROC 0.9886`, `8.11 s` total) |
| `Axiomorph-Verify-v1` (Prior Gen) | `9.2 ms/pair` (`946 MB` VRAM) | `0.6899` | `0.7280` | `0.5215` | `0.7974` | - |
| `DeBERTa-v3-large` NLI (`435M`, `512`-ctx) | `28.1 ms/pair` (`2,464 MB` VRAM) | `0.6376` | `0.6744` | **`0.6384`** | `0.8041` | `100.0%` (`20.45 s` total) |
| `DeBERTa-v3-base` NLI (`184M`, `512`-ctx) | `8.8 ms/pair` (`1,307 MB` VRAM) | `0.5884` | **`0.7371`** | **`0.6491`** | `0.7894` | - |

**Key Takeaways:**
- **`+16.20 pp` AUROC over `DeBERTa-v3-large` on `RAGTruth` Test (`0.7996` vs `0.6376`)** and **`+10.97 pp` over `Axiomorph-Verify-v1`**, while running **`~3.0x` faster** and using **`2.6x` less VRAM** (`946 MB` vs `2,464 MB`).
- **Multi-Speaker & Memory Grounding:** Achieves **`0.9831` AUROC (`93.0%` TPR @ `5%` FPR)** on `LoCoMo` declarative speaker-swap attribution (`400` pairs), **`0.6776` AUROC** across all `1,986` real `LoCoMo` Category-5 multi-speaker queries, **`99.23%`** false-update refusal (`261` cases), and **`65.28%` R@1-latest / `98.61%` R@3** on `LongMemEval-S` knowledge-update supersession.
- **Unseen Authority/Polarity Spoof Separation (`60` cases):** **`1.0000` AUROC** (`29.6x` contradiction probability separation, `30 of 30` clean alerts allowed with `0` false blocks).

---

## 2. Deep Escalation & Numeric Auditing Tiers (`Axiomorph-Verify-Pro-v1` & `Axiomorph-Verify-ALU`)

For high-stakes short-context reasoning or exact arithmetic claim auditing, Axiomorph pairs `Verify-v2` with two specialized escalation tiers:

| Tier | Role & Hardware Profile | Independent Blind Holdout Highlights |
| :--- | :--- | :--- |
| **`Axiomorph-Verify-Pro-v1`** | Deep GPU Escalation Tier (`p50 49.2 ms`, `p95 51.5 ms` `bf16`, `0` surface flips) | Sweeps `Verify-v1` across all 5 blind suites (`2,524` pairs total): **`HaluBench` (`1,200` pairs) `0.7667` AUROC (`+8.47 pp`) / `69.7%` BAcc**, unseen **`WikiBio-GPT3` (`500` pairs) `0.8377` AUROC (`+11.64 pp`)**, unseen **`FEVER-NLI` (`400` pairs) `0.6623` AUROC (`+6.47 pp`)**, unseen **`XNLI-de` (`400` pairs) `0.9759` AUROC / `87.0%` BAcc** (`0.5%` false allow) |
| **`Axiomorph-Verify-ALU` (`v1.2`)** | Numeric, Financial & Unit-Consistency Verifier (CPU `INT8` ONNX, `155-763 ms` CPU) | Blind arithmetic & distractor suite: **`92.9%` label accuracy** (`13 of 14`), **`78.6%` exact action accuracy** (`11 of 14`, `+35.7 pp` over `v1`), **`0` false `BLOCK`s and `0` false `ALLOW`s** across multi-item invoice sums, YoY two-step ratios, unit scale traps (`$88.4M` vs `$884M`), and pure prose (`0.0` drift) |

### Honest Scope & Limitations

- **Zero-Shot `HaluBench` Trade-Off (`Verify-v2`):** Because `Axiomorph-Verify-v2` is optimized for long-context RAG, multi-speaker dialogue grounding, and enterprise memory pipelines, open-weight short-context `DeBERTa-v3` NLI baselines retain higher raw AUROC on short-snippet `HaluBench` (`0.638-0.649` vs `0.566`). Routing short-context high-precision claims through `Axiomorph-Verify-Pro-v1` (`0.7667` AUROC) and numeric claims through `Axiomorph-Verify-ALU` closes that gap cleanly.
- **Very Long Documents (`>1,500` tokens):** Overlapping chunk aggregation is recommended for multi-kilotoken contexts (`8.11 s` across `90` needle-in-a-haystack documents at `100%` TPR @ `5%` FPR, `2.5x` faster than `DeBERTa-v3-large`).

---

## 3. Prior Reference: `Axiomorph-Verify-v1` Full Public Split Ledger

Historical reference benchmarks for `Axiomorph-Verify-v1` (`8,192`-token context, `INT8` ONNX `22.6-65.0 ms` CPU):

| Benchmark | Split / Scope | Metric | Score |
| :--- | :--- | :--- | :---: |
| **`RAGTruth`** | Official `test` | `sentence_max` AUROC / QA `sentence_max` AUROC | **`0.7632`** / **`0.8068`** |
| **`RAGTruth` Span Localization** | Sentence vs. gold spans | Sentence-Span AUROC / Balanced Acc | **`0.7889`** / `0.7220` |
| **`RAGTruth` Balanced Fusion** | Document (`doc + sentence_max`) | Balanced Acc / F1@0.5 (`Data2txt` F1) | `0.6973` / `0.6316` (`0.7869`) |
| **`HaluBench`** | Official stratified domains | Overall BAcc / AUROC (`HaluEval` / `PubMedQA`) | **`66.92%`** / **`0.7236`** (`80.3%` / `62.1%`) |
| **`LLM-AggreFact`** | Official `test` (`11` datasets) | 11-Dataset Macro BAcc / Overall BAcc / Macro AUROC | **`70.07%`** / **`71.80%`** / **`0.7618`** |
| **`VitaminC`** (minimal-edit revisions) | Official `test` | 3-Class Acc / Hallucination AUROC | **`84.13%`** / **`0.9692`** |
| **`XNLI` Cross-Lingual (`EN -> DE`)** | Official `test` | 3-Class Acc / BAcc / Hallucination AUROC | **`82.80%`** / **`84.09%`** / **`0.9399`** |
| **`XNLI` German (`DE -> DE`)** | Official `test` | 3-Class Acc / Hallucination AUROC | `79.60%` / `0.9304` |

### Split-Conformal 3-Way Calibration (`ALLOW / ESCALATE / BLOCK`, `Verify-v1`)

| Public Test Split | Profile | Supported `BLOCK` FPR | Hallucination `BLOCK` TPR | Hallucination `BLOCK+ESC` Catch | Raw ECE |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `VitaminC test` | `strict_fpr_1pct` | **`0.29%`** | `46.78%` | **`99.39%`** | `0.0593` |
| `VitaminC test` | `balanced_fpr_5pct` | **`1.47%`** | **`74.41%`** | **`99.39%`** | `0.0593` |
| `XNLI EN->DE` | `strict_fpr_1pct` | **`0.90%`** | `41.23%` | **`98.80%`** | `0.0367` |
| `XNLI EN->DE` | `balanced_fpr_5pct` | **`3.00%`** | **`67.92%`** | **`98.80%`** | `0.0367` |

---

## Acknowledgments

Evaluated on standardized public verification benchmarks including `RAGTruth`, `HaluBench`, `LLM-AggreFact`, `VitaminC`, `WikiBio-GPT3`, `FEVER-NLI`, `LoCoMo`, `LongMemEval`, and `XNLI`.
