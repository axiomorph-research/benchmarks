# AI-Generated Text Detection (`ai-detection/`)

**Organization:** `axiomorph-research`  
**Released Checkpoint:** [`axiomorph-research/Axiomorph-Detect-v1`](https://huggingface.co/axiomorph-research/Axiomorph-Detect-v1) (`395M`, Apache-2.0, `ModernBERT-large`, `8,192`-token context, `safetensors`, `trust_remote_code=False`)  
**Interactive Demo:** [`axiomorph-research/Axiomorph-Detect-v1-Demo`](https://huggingface.co/spaces/axiomorph-research/Axiomorph-Detect-v1-Demo)  
**Upstream Leaderboard Submission:** [`liamdugan/raid#255`](https://github.com/liamdugan/raid/pull/255) (`raid-bench.xyz`, blind test evaluation queued)  
**Contact:** `evals@axiomorph-research.org`

---

## 1. Zero-Overlap Public Benchmark Evaluation

All open-weight Hugging Face detectors below were evaluated cold from `safetensors` (`bfloat16`, `max_length=1024`) on identical held-out splits from the public [`RAID`](https://raid-bench.xyz) and [`MAGE`](https://github.com/yafuly/MAGE) benchmarks with zero source-document or author overlap with training data:

| Benchmark Suite | `desklib/ai-text-detector-v1.01` | `fakespot-ai/roberta-base` | `TrustSafeAI/RADAR-Vicuna-7B` | **`Axiomorph-Detect-v1`** |
| :--- | :---: | :---: | :---: | :---: |
| `RAID` Val All (`8,356` docs) (`AUROC / TPR@1%FPR`) | `0.9698 / 73.2%` | `0.9817 / 81.9%` | `0.9138 / 27.3%` | **`0.9876 / 89.8%`** |
| `RAID` Clean (`2,460` docs) (`AUROC / TPR@1%FPR`) | `0.9877 / 90.8%` | `0.9903 / 89.7%` | `0.9492 / 43.3%` | **`0.9936 / 95.6%`** |
| `RAID` Adversarial (`5,896` docs) (`TPR@1%FPR`) | `68.4%` | `78.8%` | `21.1%` | **`87.9%`** |
| `RAID` Paraphrased (`848` docs) (`AUROC / TPR@1%FPR`) | `0.9670 / 70.9%` | **`0.9849 / 78.1%`** | `0.8941 / 24.9%` | `0.9696 / 46.4%` |
| `RAID` Source Code (`2,025` docs) (`AUROC / H-FPR@0.5`) | `0.5210 / 99.6%` | `0.6994 / 89.7%` | `0.5695 / 95.8%` | **`0.9841 / 0.31%`** |
| `RAID` German (`2,120` docs) (`AUROC / H-FPR@0.5`) | `0.9421 / 12.7%` | `0.9504 / 4.3%` | `0.8845 / 4.7%` | **`0.9952 / 0.00%`** |
| `RAID` Czech (`2,120` docs) (`AUROC / H-FPR@0.5`) | `0.9403 / 14.7%` | `0.9119 / 8.9%` | `0.7422 / 6.6%` | **`0.9894 / 0.00%`** |
| `MAGE` OOD-GPT (`AUROC / TPR@1%FPR`) | **`0.9876 / 86.4%`** | `0.9789 / 82.1%` | `0.8737 / 10.1%` | `0.9689 / 63.8%` |

*(Additional public baselines evaluated on the same splits — `Hello-SimpleAI/chatgpt-detector-roberta` and `openai-community/roberta-large-openai-detector` — scored `0.7347 / 0.8206` `RAID` Val All AUROC and `0.4093 / 0.4226` on `RAID` Source Code.)*

---

## 2. Reproducibility & Official `RAID` Submission

Requires `transformers >= 4.48.0` and `torch`. Output labels map to `0 -> "human"` and `1 -> "ai"`.

```python
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

model_id = "axiomorph-research/Axiomorph-Detect-v1"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForSequenceClassification.from_pretrained(model_id).eval()

inputs = tokenizer(["Sample text..."], truncation=True, max_length=1024, padding=True, return_tensors="pt")
with torch.no_grad():
    probs = torch.softmax(model(**inputs).logits, dim=-1)
p_ai = float(probs[0, 1])
```

- Official blind test predictions for `raid-bench.xyz` (`liamdugan/raid`) are generated directly from standard `softmax(logits)[:, 1]` outputs (`max_length=1024`, zero post-processing or test-set tuning).
- Machine-readable public benchmark ledger: [`ai_detector_benchmark.csv`](ai_detector_benchmark.csv) (verified in [`SHA256SUMS.txt`](SHA256SUMS.txt)).

---

## Community & Feedback

Real-world usage notes, edge-case reports, and evaluation feedback are welcome via the Hugging Face **Community** tab or by email at `feedback@axiomorph-research.org`. Follow release announcements on Bluesky at [`@axiomorph-research.bsky.social`](https://bsky.app/profile/axiomorph-research.bsky.social) — liking the Hugging Face repo or starring [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks) helps prioritize follow-up releases.
