# AI-Generated Content Detection (`ai-detection/`)

**Organization:** `axiomorph-research`  
**Availability:** Black-Box Private / Hosted Flagship Multimodal Suite (Contact `evals@axiomorph-research.org` for enterprise or research evaluation access)  
**Interactive Text Demo:** [`axiomorph-research/Axiomorph-Detect-Demo`](https://huggingface.co/spaces/axiomorph-research/Axiomorph-Detect-Demo)  
**Upstream Leaderboard Submissions:** [`liamdugan/raid#256`](https://github.com/liamdugan/raid/pull/256) (`Detect-v2` blind test submitted) · [`liamdugan/raid#255`](https://github.com/liamdugan/raid/pull/255) (`Detect-v1` blind test submitted) (`raid-bench.xyz`)  
**Output Contract:** Calibrated 3-way `ALLOW` / `ESCALATE` / `BLOCK` verdicts (`axiomorph.utility.v1`)

---

## 1. Flagship Multimodal Detection Suite (Independent Blind Holdout Summary)

Axiomorph maintains a unified multimodal AI-detection suite spanning **text, images, video, speech audio, and deterministic provenance screening**. Every model below was evaluated cold on strictly disjoint, zero-overlap blind holdouts under realistic web compression, social re-encoding, and surface-perturbation stress:

| Flagship System | Modality | Blind Holdout Headline Performance | False-Positive / Robustness Profile | Runtime Profile (`bfloat16` GPU) |
| :--- | :---: | :--- | :--- | :---: |
| **`Axiomorph-Detect-Pro-v1`** *(Flagship Text)* | Text | **`0.9988` blind AUROC** · **`100.0%` (`22 of 22`) blind AI recall** (`+18.2 pp` over standalone `Detect-v2` `81.8%`) | **`0 of 38` (`0.00%`)** deployed human false `BLOCK`s · **`0 of 6`** short (`<90`-word) human `BLOCK` (`6 of 6` short AI `BLOCK`) · **`0 of 36`** surface-perturbation flips | GPU-native (`~50-150 ms`) |
| **`Axiomorph-Detect-Image-v5`** *(Flagship Image)* | Image | **`100.0%` catch (`95.5%` `BLOCK`)** on blind `DALL-E 3` · **`90.9%` catch** on `Midjourney v5` · **`3 of 3` `BLOCK`** on wild web-recompressed AI portraits (`raw`, `Q80`, cropped) | **`0 of 100` (`0.00%`)** blind real smartphone photo `BLOCK`s · **`2 of 180` (`1.11%`)** `BLOCK` under yellow editorial banners + WebP->JPEG recompression | **`91.1 ms/img`** median (`7.81 GB` peak VRAM) |
| **`Axiomorph-Detect-Video-v2`** *(Flagship Video)* | Video | Zero-overlap `Kinetics-400` real vs. unseen `Kling`, `Sora 1`, and `OpenSora`: **`0.9577` AUROC** orig (`+8.52 pp` vs. frame-only, `81.3%` `TPR@5%FPR`) · **`0.9048` AUROC** at `480p CRF-34` | `Kling 0.9995 / 0.9995` · `Sora 1 0.9440 / 0.9085` · unseen `OpenSora 0.9295 / 0.8065` · real mean `P(AI) = 0.050` (`0.068` transcoded) | **`398.2 ms/video`** median (**`0.0 MB`** extra VRAM co-resident with `Detect-Image-v5`) |
| **`Axiomorph-Detect-Audio-v2`** *(Flagship Audio)* | Speech Audio | Blind modern neural TTS (`ElevenLabs`, `240` clips): **`0.8067` AUROC** (`85.8%` catch, `0.83%` real false `BLOCK`) · codec-stable across `Opus-24k` (`0.7939`), `MP3-64k` (`0.8072`), and `Telephony-8k` (`0.8219`) | **`0 of 200` (`0.00%`)** unseen `LibriSpeech` real-speech false `BLOCK`s · **`0%` `BLOCK` flips** under codec stress · upstream speech gate: **`0 of 1,400`** real speech dropped, **`200 of 200`** non-speech gated | **`37.0 ms/clip`** (`b=1`) · **`13.2 ms/clip`** (`b=8`, `3.78 GB` peak VRAM) |
| **`Axiomorph Provenance & Watermark IDS`** *(Deterministic Fast Path)* | Image / Video Metadata & Badges | **`100.0%` (`40 of 40` `Sora 2`, `40 of 40` `Veo 3`)** `C2PA` / provenance-tag detection · **`99.0%`** `DALL-E 2` color-bar and **`80.0%`** visible corner-badge recall at `JPEG Q75` | **`0 of 100` (`0.00%`)** clean `DIV2K` real-photo false positives · **`0 of 160` (`0.00%`)** real-video `C2PA`/tag/badge false positives across `Pexels`, `MSR-VTT`, `WLASL`, and `Kinetics-400` | **`31.5 ms/img`** CPU (deterministic, zero GPU) |

### Scope & Limitations Disclosures (Multimodal Suite)

- **Image Forensics (`Detect-Image-v5`):** Optimized for modern photorealistic generators and wild social/web recompression; on legacy 2022-2023 diffusion suites (`Tiny-GenImage` `320` images, `SynthBuster+` `160` images), blind performance is lower (`0.8769` AUROC / `70.6%` catch on `Tiny-GenImage`, `57.5%-62.5%` catch on `SynthBuster+`).
- **Audio Forensics (`Detect-Audio-v2`):** Uses a conservative high-precision `BLOCK` threshold calibrated to keep real-speech false `BLOCK`s at `0.00%`; borderline modern neural TTS clips route into `ESCALATE` (`85.8%` combined catch) for secondary review, and non-speech inputs (silence, white noise, impulse) are filtered upstream by the deterministic speech gate (`0 of 1,400` real speech affected, `200 of 200` non-speech caught).
- **Provenance IDS:** Deterministic provenance checks catch intact `C2PA` credentials and visible generator marks with `0%` real-media false positives, but platforms that strip metadata and crop badges require downstream learned detectors (`Detect-Image-v5`, `Detect-Video-v2`, `Detect-Audio-v2`).

---

## 2. Public Text Detection Benchmarks (`RAID` & `MAGE`: `Axiomorph-Detect-v2` & `v1`)

All detectors below were evaluated cold (`bfloat16`, `max_length=1024`) on identical held-out splits from the public [`RAID`](https://raid-bench.xyz) and [`MAGE`](https://github.com/yafuly/MAGE) benchmarks with zero source-document or author overlap with training data:

| Benchmark Suite | `desklib/ai-text-detector-v1.01` | `fakespot-ai/roberta-base` | `TrustSafeAI/RADAR-Vicuna-7B` | `Axiomorph-Detect-v1` | **`Axiomorph-Detect-v2`** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `RAID` Val All (`8,356` docs) (`AUROC / TPR@1%FPR`) | `0.9698 / 73.2%` | `0.9817 / 81.9%` | `0.9138 / 27.3%` | **`0.9876 / 89.8%`** | `0.9859 / 88.5%` (`0.98%` H-FPR) |
| `RAID` Clean (`2,460` docs) (`AUROC / TPR@1%FPR`) | `0.9877 / 90.8%` | `0.9903 / 89.7%` | `0.9492 / 43.3%` | `0.9936 / 95.6%` | **`0.9941 / 95.6%`** (`0.49%` H-FPR) |
| `RAID` Adversarial (`5,896` docs) (`TPR@1%FPR`) | `68.4%` | `78.8%` | `21.1%` | `87.9%` | **`94.0%`** (`0.9917` AUROC) |
| `RAID` Paraphrased (`848` docs) (`AUROC / TPR@1%FPR`) | `0.9670 / 70.9%` | `0.9849 / 78.1%` | `0.8941 / 24.9%` | `0.9696 / 46.4%` | **`0.9868 / 89.5%`** (`+43.1 pp` vs `v1`) |
| `RAID` Source Code (`2,025` docs) (`AUROC / H-FPR@0.5`) | `0.5210 / 99.6%` | `0.6994 / 89.7%` | `0.5695 / 95.8%` | **`0.9841 / 0.31%`** | `0.9765 / 2.38%` (`0.00%` `BLOCK` FPR) |
| `RAID` German (`2,120` docs) (`AUROC / H-FPR@0.5`) | `0.9421 / 12.7%` | `0.9504 / 4.3%` | `0.8845 / 4.7%` | `0.9952 / 0.00%` | **`0.9968 / 0.09%`** (`94.4%` @ `1%`) |
| `RAID` Czech (`2,120` docs) (`AUROC / H-FPR@0.5`) | `0.9403 / 14.7%` | `0.9119 / 8.9%` | `0.7422 / 6.6%` | `0.9894 / 0.00%` | **`0.9922 / 0.19%`** (`91.7%` @ `1%`) |
| `MAGE` OOD-GPT (`AUROC / TPR@1%FPR`) | `0.9876 / 86.4%` | `0.9789 / 82.1%` | `0.8737 / 10.1%` | `0.9689 / 63.8%` | **`0.9880 / 90.4%`** (`0.00%` `BLOCK` FPR) |

*(Additional public baselines evaluated on the same splits, `Hello-SimpleAI/chatgpt-detector-roberta` and `openai-community/roberta-large-openai-detector`, scored `0.7347 / 0.8206` `RAID` Val All AUROC and `0.4093 / 0.4226` on `RAID` Source Code. Compared with `v1`, `Axiomorph-Detect-v2` delivers higher `RAID` Clean AUROC (`0.9941`), major gains on paraphrased AI `+43.1 pp`, adversarial `RAID` `+6.1 pp`, out-of-distribution `MAGE` `+26.6 pp`, German/Czech, mixed-document span localization, single-pass `2,048`-token diluted hybrids, and modern frontier models; `Axiomorph-Detect-Pro-v1` further lifts blind frontier AI recall to `100.0%` at `0.00%` deployed human false `BLOCK`s.)*

---

## 3. Fine-Grained Hybrid Span Localization & Reliability Profile (`Axiomorph-Detect-v2`)

On mixed human + AI documents (`20%-80%` AI paragraphs spliced into authentic human technical and prose documents, evaluated with zero pure-human false positives):

| Window Granularity | Document AUROC / F1 | Span AUROC / F1 | Pure-Human Span FPR |
| :--- | :---: | :---: | :---: |
| Paragraph-direct | `1.0000 / 1.0000` | `0.9997 / 0.9778` | `0.00%` |
| `128`-token window (`stride 64`) | `0.9911 / 0.9180` | `0.9821 / 0.9565` | `0.00%` |
| `64`-token window (`stride 32`) | `0.9866 / 0.9032` | **`1.0000 / 0.9926`** | **`0.00%`** |

### Observable Hardening & Reliability Properties (`Axiomorph-Detect-v2`)

- **Precision & Quantization Parity:** `100.0%` (`400 of 400`) exact `BF16` vs `FP32` prediction agreement (`max |delta P| = 0.0081`); `0` prediction flips under standard mixed-precision quantization checks (`ONNX INT8` mean `|delta margin| = 0.0041`; `4-bit` group-64 mean `|delta logit| = 0.0520`).
- **Formatting & Long-Context Stability:** `99.2%` prediction stability across whitespace, newline, Unicode punctuation, case, Markdown, minor typo, date-shift, and PDF-extraction perturbations. On single-pass unwindowed `2,048`-token diluted hybrids (`~15%` AI spliced into `~85%` human prose), pure-human FPR remains `0.00%` (`mean P(AI) = 0.050`) while AI prefix/suffix mean scores lift to `0.998` and `0.535`.
- **Calibrated 3-Way Operating Points (`axiomorph.utility.v1`):** Default `balanced` (`<20%` `ALLOW`, `20%-50%` `ESCALATE`, `>=50%` `BLOCK`) and high-precision `strict_fpr_1pct` (`<20%` `ALLOW`, `20%-82.6%` `ESCALATE`, `>=82.6%` `BLOCK`) yield `0.00%` held-out human `BLOCK` FPR under `strict_fpr_1pct` on `RAID-test`, short human prose, source code, German, Czech, and `MAGE` OOD-GPT (`0.13%` on held-out human authors) while flagging `87.4%-94.8%` of AI documents via `BLOCK + ESCALATE`.
- **Scope Boundary:** Predictions are statistical estimates and no detector is immune to heavy adversarial rewriting, co-authored drafts, or out-of-distribution domains; always use detection as one signal inside defense-in-depth workflows.

---

## 4. Access, Demo & Machine-Readable Artifacts

- **Live Text Demo:** Try `Axiomorph-Detect-v2` directly at [`axiomorph-research/Axiomorph-Detect-Demo`](https://huggingface.co/spaces/axiomorph-research/Axiomorph-Detect-Demo).
- **Hosted Multimodal Access (`Detect-Pro-v1`, `Detect-Image-v5`, `Detect-Video-v2`, `Detect-Audio-v2`, `Provenance IDS`):** Available as private hosted services; contact `evals@axiomorph-research.org` for benchmark verification or evaluation access.
- **Official `RAID` Submissions:** Blind test predictions for `raid-bench.xyz` (`liamdugan/raid#255`, `#256`) were generated directly from raw `softmax(logits)[:, 1]` outputs (`max_length=1024`, zero post-processing or test-set tuning).
- **Machine-Readable Ledger:** [`ai_detector_benchmark.csv`](ai_detector_benchmark.csv) (verified in [`SHA256SUMS.txt`](SHA256SUMS.txt)).

---

## Community & Feedback

Real-world usage notes, edge-case reports, and evaluation feedback are welcome via email at `feedback@axiomorph-research.org`. Follow release announcements on X at [`@Axiomorph_AI`](https://x.com/Axiomorph_AI) and Bluesky at [`@axiomorph-research.bsky.social`](https://bsky.app/profile/axiomorph-research.bsky.social). Starring [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks) helps prioritize follow-up releases.
