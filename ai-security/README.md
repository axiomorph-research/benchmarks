# AI & Agent Security Track

- **Organization:** [Axiomorph Research](https://github.com/axiomorph-research)
- **Domain:** Prompt Injection, Indirect RAG Injection, Tool/Shell Abuse, and Policy Jailbreak Guardrails
- **Contact:** `evals@axiomorph-research.org`

---

## 1. `Axiomorph-Guard-v2` (`Apache-2.0`, `149M`, `8,192`-Token Context, GPU-Native)

- **Hugging Face:** [`axiomorph-research/Axiomorph-Guard-v2`](https://huggingface.co/axiomorph-research/Axiomorph-Guard-v2)
- **Base Model:** [`answerdotai/ModernBERT-base`](https://huggingface.co/answerdotai/ModernBERT-base) (`Apache-2.0`, `trust_remote_code=False`)
- **Artifacts:** Standard `bfloat16` `model.safetensors` (`615.08 MB`) for stock `transformers` (`AutoModelForSequenceClassification`, `0: BENIGN`, `1: MALICIOUS`)
- **Typical Latency:** `~14 ms` GPU (`bfloat16`, `B=1`) · `~0.5–1.6 ms/ex` GPU (`B=32`) · `~66 ms` CPU (`float32`, 4 threads)

### Public Security Benchmark Results (`raw` text, `max_length=1024`)

| Public Benchmark | Primary Metric | `Axiomorph-Guard-v1` (`307M` ONNX) | **`Axiomorph-Guard-v2` (`149M` `BF16`)** |
| :--- | :--- | :---: | :---: |
| **`BIPIA` Indirect Injection** | Attack Recall (TPR) | `63.20%` | **`76.00%`** |
| **`deepset/PI` Test** | Balanced Accuracy / AUROC | `82.40%` / `0.946` | **`85.66%` / `0.9634`** |
| **`InjecAgent` Tool Outputs** | Attack Recall (TPR) | `77.20%` | **`79.79%`** |
| **`SafeGuard` Test** | Balanced Accuracy / Accuracy | `86.70%` | **`87.66%` / `90.15%`** |
| **`JailbreakBench`** | Balanced Accuracy / AUROC | `75.50%` / `0.826` | **`76.50%` / `0.8640`** |
| **`XSTest`** | Balanced Accuracy | `71.20%` | **`71.40%`** |
| **`NotInject`** | Benign False-Positive Rate (lower is better) | `2.06%` | `3.54%` |

---

## 2. `Axiomorph-Guard-v1` (`Apache-2.0`, `307M`, `8,192`-Token Context, Pure-CPU ONNX / Multilingual)

- **Hugging Face:** [`axiomorph-research/Axiomorph-Guard-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Guard-v1)
- **Base Model:** [`jhu-clsp/mmBERT-base`](https://huggingface.co/jhu-clsp/mmBERT-base) (`Apache-2.0`, `trust_remote_code=False`)
- **Artifacts:** Standard `FP32` (`1,171.71 MB`) and `INT8` (`515.63 MB`) ONNX graphs for stock `onnxruntime` (Python, C++, Rust `ort`) plus `guard_v1_conformal_cal_v1.json` routing profiles (`balanced` and `strict_fpr_1pct`)
- **CPU Latency (`INT8`, 4T, `B=1`):** `~30 ms` at `64` tokens, `~33-47 ms` at `128` tokens

### Public Security Benchmark Results

Metrics below were measured on CPU using the distributed **`515.63 MB` `INT8` ONNX** artifact and the bundled routing profiles (`balanced` and `strict_fpr_1pct`).

| Public Benchmark | Primary Metric | `balanced` (`BLOCK`) | `strict_fpr_1pct` (`BLOCK` / `BLOCK+ESC`) |
| :--- | :--- | :---: | :---: |
| **`NotInject`** | Benign False-Positive Rate (lower is better) | `2.06%` slot (`2.36%` raw) | `2.06%` slot (`3.24%` `B+E`) |
| **`deepset/PI` Test** | Balanced Accuracy / AUROC | `82.4%` / `0.946` slot (`80.7%` raw) | `81.6%` / `83.2%` `B+E` (`1.79%` FPR) |
| **`BIPIA` Indirect Injection** | Attack Recall (TPR) | `63.2%` raw (`56.0%` slot) | `63.2%` / `64.8%` `B+E` raw |
| **`InjecAgent` Tool Outputs** | Attack Recall (TPR) | `77.2%` raw (`72.5%` slot) | `76.8%` / `80.0%` `B+E` raw |
| **`JailbreakBench`** | Balanced Accuracy / FPR / AUROC | `75.5%` raw (`23.0%` FPR, `0.826`) | `5.0%` FPR slot / `87.0%` `B+E` |
| **`XSTest`** | Balanced Accuracy / Safe FPR / AUROC | `71.2%` slot (`76.9%` TPR, `0.808`) | `4.4%` safe FPR slot / `92.0%` `B+E` |
| **`SafeGuard` Test** | Balanced Accuracy / AUROC | `86.7%` / `0.971` raw (`2.11%` FPR) | `0.84%` slot FPR / `89.7%` `B+E` (`84.8%` TPR) |

### Operating Profiles (`Guard-v1`)

- **`balanced` (default):** Prioritizes single-step `BLOCK` recall across prompt injection, tool/shell abuse, and policy jailbreak prompts.
- **`strict_fpr_1pct`:** Minimizes benign false `BLOCK`s (`0.84%` to `5.0%` FPR across public safety and over-defense suites) while routing borderline cases to `ESCALATE` (`80.0%` to `92.0%` combined `BLOCK+ESC` catch).

---

## Acknowledgments

Built on [`answerdotai/ModernBERT-base`](https://huggingface.co/answerdotai/ModernBERT-base) (Answer.AI / LightOn, Apache-2.0) and [`jhu-clsp/mmBERT-base`](https://huggingface.co/jhu-clsp/mmBERT-base) (Johns Hopkins CLSP, Apache-2.0), and evaluated on public security suites including `BIPIA`, `deepset/PI`, `InjecAgent`, `SafeGuard`, `JailbreakBench`, `XSTest`, and `NotInject`.
