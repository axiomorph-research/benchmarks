# Out-of-Distribution Detection Benchmarks (`OpenOOD v1.5`)

**Organization:** `axiomorph-research`  
**Method ID:** `Axiomorph-OOD-v1` (Post-hoc Black-Box OOD Detector — Zero Backbone Modification)  
**Benchmark Hub:** [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks)  
**Contact:** `evals@axiomorph-research.org`

Standardized 6-dataset out-of-distribution (OOD) detection evaluations following the exact official [`OpenOOD v1.5`](https://github.com/Jingkang50/OpenOOD) protocol (`benchmark_imglist` splits, official 3-seed `ResNet18_32x32` checkpoints `s0`/`s1`/`s2`, and full 50k ID training calibration with zero test-set leakage).

![Axiomorph-OOD-v1 OpenOOD v1.5 Summary](openood_v15_summary.png)

## Verification & Provenance

- **Zero Test-Set Overlap:** All calibration statistics are estimated strictly on the official ID training splits (`train_cifar10.txt`, `train_cifar100.txt`); OOD test datasets are never inspected during calibration.
- **Bit-for-Bit Harness Parity:** Every baseline below was re-evaluated on the identical official checkpoints and splits, matching [`zjysteven/OpenOOD`](https://github.com/zjysteven/OpenOOD/tree/leaderboard) published CSV tables within `0.00–0.01%`.
- **Disclosure Status:** `Axiomorph-OOD-v1` is a proprietary, pre-publication post-hoc detector. Because OpenOOD v1.5 evaluates on public test sets without a blind evaluation server, these results are archived here as a transparent, timestamped self-reported artifact alongside full baseline parity checks.

## 1. Official OpenOOD v1.5 `ResNet18_32x32` Results (3 Official Seeds: `s0`, `s1`, `s2`)

Evaluated strictly on the official `CrossEntropy` (`Outlier_Data = No`) 3-seed checkpoints (`Near-OOD`: CIFAR-100/10, TIN; `Far-OOD`: MNIST, SVHN, Textures, Places365):

### CIFAR-10 (`ID Acc: 95.06 ± 0.30%`)

| Method | Near-OOD AUROC (↑) | Near-OOD FPR95 (↓) | Far-OOD AUROC (↑) | Far-OOD FPR95 (↓) | Mean(Near, Far) (↑) | All-6 AUROC (↑) | All-6 FPR95 (↓) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Axiomorph-OOD-v1** | 89.67 ± 0.24% | 43.31 ± 3.97% | **93.71 ± 0.16%** | **23.94 ± 0.78%** | 91.69% | **92.36 ± 0.07%** | 30.40 ± 1.25% |
| KNN *(ICML 2022 — official parity: 90.64 / 92.96)* | **90.64 ± 0.20%** | **34.00 ± 0.38%** | 92.97 ± 0.14% | 24.25 ± 0.38% | **91.81%** | 92.20 ± 0.08% | **27.50 ± 0.18%** |
| ViM *(CVPR 2022 — official parity: 88.68 / 93.48)* | 88.68 ± 0.28% | 44.84 ± 2.31% | 93.49 ± 0.24% | 25.01 ± 0.53% | 91.09% | 91.89 ± 0.21% | 31.62 ± 1.12% |
| RMDS *(Ren et al. 2021)* | 88.08 ± 1.05% | 43.36 ± 2.24% | 92.31 ± 0.42% | 26.53 ± 1.37% | 90.20% | 90.90 ± 0.63% | 32.14 ± 1.66% |
| Energy *(NeurIPS 2020 — official parity: 87.58 / 91.21)* | 87.58 ± 0.46% | 61.33 ± 4.64% | 91.22 ± 0.93% | 41.56 ± 5.31% | 89.40% | 90.01 ± 0.57% | 48.15 ± 4.14% |
| MaxLogit *(ICML 2022 — official parity: 87.52 / 91.10)* | 87.52 ± 0.47% | 61.31 ± 4.63% | 91.11 ± 0.89% | 41.52 ± 5.23% | 89.32% | 89.91 ± 0.55% | 48.12 ± 4.09% |
| MSP *(ICLR 2017 — official parity: 88.03 / 90.73)* | 88.03 ± 0.25% | 48.18 ± 3.93% | 90.73 ± 0.43% | 31.71 ± 1.83% | 89.38% | 89.83 ± 0.25% | 37.20 ± 1.91% |
| MDS *(NeurIPS 2018)* | 86.06 ± 1.86% | 46.71 ± 3.40% | 90.30 ± 1.09% | 30.46 ± 2.35% | 88.18% | 88.88 ± 1.33% | 35.88 ± 2.67% |
| ReAct *(NeurIPS 2021)* | 85.44 ± 2.95% | 63.83 ± 7.64% | 88.27 ± 3.03% | 49.63 ± 10.01% | 86.86% | 87.33 ± 2.97% | 54.36 ± 9.08% |

### CIFAR-100 (`ID Acc: 77.25 ± 0.10%`)

| Method | Near-OOD AUROC (↑) | Near-OOD FPR95 (↓) | Far-OOD AUROC (↑) | Far-OOD FPR95 (↓) | Mean(Near, Far) (↑) | All-6 AUROC (↑) | All-6 FPR95 (↓) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Axiomorph-OOD-v1** | 80.92 ± 0.08% | 54.96 ± 0.47% | **84.27 ± 0.35%** | **50.29 ± 0.62%** | **82.60%** | **83.15 ± 0.25%** | **51.84 ± 0.39%** |
| KNN *(ICML 2022 — official parity: 80.18 / 82.40)* | 80.18 ± 0.15% | 61.23 ± 0.13% | 82.39 ± 0.17% | 53.56 ± 0.26% | 81.29% | 81.65 ± 0.15% | 56.12 ± 0.19% |
| Energy *(NeurIPS 2020 — official parity: 80.91 / 79.77)* | 80.91 ± 0.08% | 55.61 ± 0.61% | 79.77 ± 0.61% | 56.63 ± 1.34% | 80.34% | 80.15 ± 0.43% | 56.29 ± 1.09% |
| MaxLogit *(ICML 2022 — official parity: 81.05 / 79.67)* | **81.05 ± 0.07%** | 55.47 ± 0.66% | 79.67 ± 0.57% | 56.77 ± 1.29% | 80.36% | 80.13 ± 0.40% | 56.34 ± 1.08% |
| RMDS *(Ren et al. 2021)* | 75.86 ± 0.24% | 63.49 ± 0.20% | 82.14 ± 1.00% | 53.31 ± 1.89% | 79.00% | 80.05 ± 0.74% | 56.70 ± 1.30% |
| ReAct *(NeurIPS 2021)* | 77.67 ± 0.37% | 63.73 ± 1.98% | 80.85 ± 1.50% | 53.36 ± 4.00% | 79.26% | 79.79 ± 0.89% | 56.81 ± 2.11% |
| ViM *(CVPR 2022 — official parity: 74.98 / 81.70)* | 74.98 ± 0.13% | 62.63 ± 0.27% | 81.68 ± 0.61% | 50.71 ± 1.06% | 78.33% | 79.45 ± 0.41% | 54.68 ± 0.62% |
| MSP *(ICLR 2017 — official parity: 80.27 / 77.76)* | 80.27 ± 0.11% | **54.79 ± 0.33%** | 77.76 ± 0.44% | 58.78 ± 1.08% | 79.02% | 78.60 ± 0.30% | 57.45 ± 0.82% |
| MDS *(NeurIPS 2018)* | 64.18 ± 0.16% | 78.13 ± 0.36% | 73.78 ± 1.37% | 65.47 ± 2.01% | 68.98% | 70.58 ± 0.96% | 69.69 ± 1.34% |

## 2. Frozen Pretrained `ViT-B/16` (86M Params) on Exact Official OpenOOD v1.5 Splits

Evaluated on third-party pretrained Hugging Face checkpoints (`aaraki/vit-base-patch16-224-in21k-finetuned-cifar10`, `Ahmed9275/Vit-Cifar100`) with 100% frozen weights:

| Benchmark | ID Acc | Near-OOD AUROC (↑) | Far-OOD AUROC (↑) | All-6 AUROC (↑) | All-6 FPR95 (↓) | AURC (↓) |
|---|---:|---:|---:|---:|---:|---:|
| `ViT-B/16` — CIFAR-10 | 97.91% | 97.72% | 99.61% | 98.98% | 5.33% | 0.3251 |
| `ViT-B/16` — CIFAR-100 | 89.77% | 90.47% | 84.52% | 86.50% | 42.13% | **0.4000** |

Full per-dataset metrics (AUROC, FPR@95, AUPR_IN, AUPR_OUT across all 24 benchmark-dataset evaluations) are archived in [`axiomorph_ood_v1_openood_v15.csv`](axiomorph_ood_v1_openood_v15.csv).

## 3. Exact `zjysteven/OpenOOD` Leaderboard CSV Rows

```csv
# results/cifar10.csv
CrossEntropy,Axiomorph-OOD-v1,89.67 ± 0.24,93.71 ± 0.16,95.06 ± 0.30,No,ResNet18,100 epochs (black-box)

# results/cifar100.csv
CrossEntropy,Axiomorph-OOD-v1,80.92 ± 0.08,84.27 ± 0.35,77.25 ± 0.10,No,ResNet18,100 epochs (black-box)
```

## Acknowledgments

- **OpenOOD v1.5 Maintainers** ([`Jingkang50/OpenOOD`](https://github.com/Jingkang50/OpenOOD), [`zjysteven/OpenOOD`](https://github.com/zjysteven/OpenOOD/tree/leaderboard)) for standardized splits, pretrained 3-seed `ResNet18_32x32` checkpoints, and evaluation metrics.
- **Public Benchmark Dataset Creators:** CIFAR-10/100, Tiny ImageNet, MNIST, SVHN, Describable Textures (DTD), and Places365.
- **Pretrained Vision Transformer Checkpoints:** `aaraki/vit-base-patch16-224-in21k-finetuned-cifar10` and `Ahmed9275/Vit-Cifar100` on Hugging Face.

## Citation

```bibtex
@misc{axiomorph_ood_v1_2026,
  author    = {Melcher, Dan and {Axiomorph Research}},
  title     = {{Axiomorph-OOD-v1: OpenOOD v1.5 6-Dataset Evaluation Results}},
  year      = {2026},
  publisher = {GitHub},
  url       = {https://github.com/axiomorph-research/benchmarks/tree/main/ood-detection}
}
```
