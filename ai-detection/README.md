# AI-Generated Text Detection (`ai-detection/`)

**Organization:** `axiomorph-research`  
**Flagship Release (Recommended):** [`axiomorph-research/Axiomorph-Detect-v2`](https://huggingface.co/axiomorph-research/Axiomorph-Detect-v2) (`1B`, Apache-2.0, `jhu-clsp/ettin-encoder-1b`, `8,192`-token context, `safetensors`, `trust_remote_code=False`, calibrated `axiomorph.utility.v1` threshold config, `sha=953c38acb1`)  
**Compact Release:** [`axiomorph-research/Axiomorph-Detect-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Detect-v1) (`395M`, Apache-2.0, `ModernBERT-large`, `8,192`-token context, `safetensors`, `trust_remote_code=False`)  
**Interactive Demo:** [`axiomorph-research/Axiomorph-Detect-Demo`](https://huggingface.co/spaces/axiomorph-research/Axiomorph-Detect-Demo)  
**Upstream Leaderboard Submissions:** [`liamdugan/raid#256`](https://github.com/liamdugan/raid/pull/256) (`v2` blind test submitted) · [`liamdugan/raid#255`](https://github.com/liamdugan/raid/pull/255) (`v1` blind test submitted) (`raid-bench.xyz`)  
**Contact:** `evals@axiomorph-research.org`

---

## 1. Zero-Overlap Public Benchmark Evaluation

All open-weight Hugging Face detectors below were evaluated cold from `safetensors` (`bfloat16`, `max_length=1024`) on identical held-out splits from the public [`RAID`](https://raid-bench.xyz) and [`MAGE`](https://github.com/yafuly/MAGE) benchmarks with zero source-document or author overlap with training data:

| Benchmark Suite | `desklib/ai-text-detector-v1.01` | `fakespot-ai/roberta-base` | `TrustSafeAI/RADAR-Vicuna-7B` | `Axiomorph-Detect-v1` (`395M`) | **`Axiomorph-Detect-v2` (`1B`, Flagship)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `RAID` Val All (`8,356` docs) (`AUROC / TPR@1%FPR`) | `0.9698 / 73.2%` | `0.9817 / 81.9%` | `0.9138 / 27.3%` | **`0.9876 / 89.8%`** | `0.9859 / 88.5%` (`0.98%` H-FPR) |
| `RAID` Clean (`2,460` docs) (`AUROC / TPR@1%FPR`) | `0.9877 / 90.8%` | `0.9903 / 89.7%` | `0.9492 / 43.3%` | `0.9936 / 95.6%` | **`0.9941 / 95.6%`** (`0.49%` H-FPR) |
| `RAID` Adversarial (`5,896` docs) (`TPR@1%FPR`) | `68.4%` | `78.8%` | `21.1%` | `87.9%` | **`94.0%`** (`0.9917` AUROC) |
| `RAID` Paraphrased (`848` docs) (`AUROC / TPR@1%FPR`) | `0.9670 / 70.9%` | `0.9849 / 78.1%` | `0.8941 / 24.9%` | `0.9696 / 46.4%` | **`0.9868 / 89.5%`** (`+43.1 pp` vs `v1`) |
| `RAID` Source Code (`2,025` docs) (`AUROC / H-FPR@0.5`) | `0.5210 / 99.6%` | `0.6994 / 89.7%` | `0.5695 / 95.8%` | **`0.9841 / 0.31%`** | `0.9765 / 2.38%` (`0.00%` `BLOCK` FPR) |
| `RAID` German (`2,120` docs) (`AUROC / H-FPR@0.5`) | `0.9421 / 12.7%` | `0.9504 / 4.3%` | `0.8845 / 4.7%` | `0.9952 / 0.00%` | **`0.9968 / 0.09%`** (`94.4%` @ `1%`) |
| `RAID` Czech (`2,120` docs) (`AUROC / H-FPR@0.5`) | `0.9403 / 14.7%` | `0.9119 / 8.9%` | `0.7422 / 6.6%` | `0.9894 / 0.00%` | **`0.9922 / 0.19%`** (`91.7%` @ `1%`) |
| `MAGE` OOD-GPT (`AUROC / TPR@1%FPR`) | `0.9876 / 86.4%` | `0.9789 / 82.1%` | `0.8737 / 10.1%` | `0.9689 / 63.8%` | **`0.9880 / 90.4%`** (`0.00%` `BLOCK` FPR) |

*(Additional public baselines evaluated on the same splits — `Hello-SimpleAI/chatgpt-detector-roberta` and `openai-community/roberta-large-openai-detector` — scored `0.7347 / 0.8206` `RAID` Val All AUROC and `0.4093 / 0.4226` on `RAID` Source Code. Compared with `v1`, `Axiomorph-Detect-v2` delivers higher `RAID` Clean AUROC (`0.9941`), major gains on paraphrased AI `+43.1 pp`, adversarial `RAID` `+6.1 pp`, out-of-distribution `MAGE` `+26.6 pp`, German/Czech, mixed-document span localization, single-pass `2,048`-token diluted hybrids, and modern frontier models.)*

---

## 2. Fine-Grained Hybrid Span Localization & Reliability Profile (`Axiomorph-Detect-v2`)

On mixed human + AI documents (`20%`–`80%` AI paragraphs spliced into authentic human technical and prose documents, evaluated with zero pure-human false positives):

| Window Granularity | Document AUROC / F1 | Span AUROC / F1 | Pure-Human Span FPR |
| :--- | :---: | :---: | :---: |
| Paragraph-direct | `1.0000 / 1.0000` | `0.9997 / 0.9778` | `0.00%` |
| `128`-token window (`stride 64`) | `0.9911 / 0.9180` | `0.9821 / 0.9565` | `0.00%` |
| `64`-token window (`stride 32`) | `0.9866 / 0.9032` | **`1.0000 / 0.9926`** | **`0.00%`** |

### Observable Hardening & Reliability Properties (`Axiomorph-Detect-v2`)

- **Precision & Quantization Parity:** `100.0%` (`400/400`) exact `BF16 ↔ FP32` prediction agreement (`max |ΔP| = 0.0081`); `0` prediction flips under standard mixed-precision quantization checks (`ONNX INT8` mean `|Δ margin| = 0.0041`; `4-bit` group-64 mean `|Δ logit| = 0.0520`).
- **Formatting & Long-Context Stability:** `99.2%` prediction stability across whitespace, newline, Unicode punctuation, case, Markdown, minor typo, date-shift, and PDF-extraction perturbations. On single-pass unwindowed `2,048`-token diluted hybrids (`~15%` AI spliced into `~85%` human prose), pure-human FPR remains `0.00%` (`mean P(AI) = 0.050`) while AI prefix/suffix mean scores lift to `0.998` and `0.535`.
- **Calibrated 3-Way Operating Points (`axiomorph.utility.v1`):** Ships with `detect_v2_conformal_cal_v1.json` (`100.0%` of held-out logit margins within `[-4.52, +4.99]`; default `balanced`: `<20%` `ALLOW`, `20%–50%` `ESCALATE`, `>=50%` `BLOCK`; high-precision `strict_fpr_1pct`: `<20%` `ALLOW`, `20%–82.6%` `ESCALATE`, `>=82.6%` `BLOCK`), yielding `0.00%` held-out human `BLOCK` FPR under `strict_fpr_1pct` on `RAID-test`, short human prose, source code, German, Czech, and `MAGE` OOD-GPT (`0.13%` on held-out human authors) while flagging `87.4%–94.8%` of AI documents via `BLOCK + ESCALATE`.
- **Scope Boundary:** Predictions are statistical estimates and no text detector is immune to adversarial rewriting, heavily co-authored drafts, or out-of-distribution domains; always use as one signal inside defense-in-depth workflows.

---

## 3. Reproducibility & Official `RAID` Submission

Requires `transformers >= 4.48.0` and `torch`. Output labels map to `0 -> "human"` and `1 -> "ai"`.

```python
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

model_id = "axiomorph-research/Axiomorph-Detect-v2"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForSequenceClassification.from_pretrained(model_id).eval()

inputs = tokenizer(["Sample text..."], truncation=True, max_length=1024, padding=True, return_tensors="pt")
with torch.no_grad():
    probs = torch.softmax(model(**inputs).logits, dim=-1)
p_ai = float(probs[0, 1])
```

- Official blind test predictions for `raid-bench.xyz` (`liamdugan/raid`) are generated directly from standard `softmax(logits)[:, 1]` outputs (`max_length=1024`, zero post-processing or test-set tuning).
- Machine-readable `v1` public benchmark ledger: [`ai_detector_benchmark.csv`](ai_detector_benchmark.csv) (verified in [`SHA256SUMS.txt`](SHA256SUMS.txt)).

---

## Community & Feedback

Real-world usage notes, edge-case reports, and evaluation feedback are welcome via the Hugging Face **Community** tab or by email at `feedback@axiomorph-research.org`. Follow release announcements on X at [`@Axiomorph_AI`](https://x.com/Axiomorph_AI) and Bluesky at [`@axiomorph-research.bsky.social`](https://bsky.app/profile/axiomorph-research.bsky.social). Liking the Hugging Face repo or starring [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks) helps prioritize follow-up releases.
