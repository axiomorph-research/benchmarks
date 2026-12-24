# Groundedness & Hallucination Verification Track

- **Organization:** [Axiomorph Research](https://github.com/axiomorph-research)
- **Domain:** RAG Groundedness, Factual Consistency, Sentence-Level Attribution, and Cross-Lingual Claim Verification
- **Contact:** `evals@axiomorph-research.org`

---

## 1. `Axiomorph-Verify-v1` (`Apache-2.0`, `307M`, `8,192`-Token Context)

- **Hugging Face:** [`axiomorph-research/Axiomorph-Verify-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Verify-v1)
- **Base Model:** [`jhu-clsp/mmBERT-base`](https://huggingface.co/jhu-clsp/mmBERT-base) (`Apache-2.0`, `trust_remote_code=False`)
- **Artifacts:** Standard `safetensors` (`1,173.16 MB`), `FP32` ONNX (`1,173.75 MB`), and cross-CPU `INT8` ONNX (`517.82 MB`) plus `verify_v1_conformal_cal_v1.json` routing profiles (`strict_fpr_1pct` and `balanced_fpr_5pct`)
- **CPU Latency (`INT8`, 8T, `B=1`):** `22.6 ms` (`64` tokens), `34.5 ms` (`128` tokens), `65.0 ms` (`256` tokens)

*This entry tracks the limited, standalone public release version of `Axiomorph-Verify-v1`.*

### Public Benchmark Results

Evaluated on public test splits (fixed `0.5` threshold, claim-preserving context truncation for long passages):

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

### Split-Conformal 3-Way Calibration (`ALLOW / ESCALATE / BLOCK`)

| Public Test Split | Profile | Supported `BLOCK` FPR | Hallucination `BLOCK` TPR | Hallucination `BLOCK+ESC` Catch | Raw ECE |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `VitaminC test` | `strict_fpr_1pct` (`tau_allow=-2.43`, `tau_block=+3.72`) | **`0.29%`** | `46.78%` | **`99.39%`** | `0.0593` |
| `VitaminC test` | `balanced_fpr_5pct` (`tau_allow=-2.43`, `tau_block=+3.04`) | **`1.47%`** | **`74.41%`** | **`99.39%`** | `0.0593` |
| `XNLI EN->DE` | `strict_fpr_1pct` | **`0.90%`** | `41.23%` | **`98.80%`** | `0.0367` |
| `XNLI EN->DE` | `balanced_fpr_5pct` | **`3.00%`** | **`67.92%`** | **`98.80%`** | `0.0367` |

---

## Acknowledgments

Built on [`jhu-clsp/mmBERT-base`](https://huggingface.co/jhu-clsp/mmBERT-base) (Johns Hopkins CLSP, Apache-2.0) and evaluated on public benchmarks including `RAGTruth`, `HaluBench`, `LLM-AggreFact`, `VitaminC`, and `XNLI`.
