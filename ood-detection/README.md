# Out-of-Distribution Detection Benchmarks (`OpenOOD v1.5`)

**Organization:** `axiomorph-research`  
**Flagship Method:** `Axiomorph-OOD-v2` (Proprietary Closed-Algorithm Post-Hoc OOD Detector, Zero Backbone Modification)  
**Legacy Reference:** `Axiomorph-OOD-v1` (OpenOOD v1.5 CIFAR-10 / CIFAR-100 Archive)  
**Benchmark Hub:** [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks)  
**Contact:** `evals@axiomorph-research.org`

> **Flagship Highlight: `Axiomorph-OOD-v2` on Official OpenOOD v1.5 ImageNet-1K (3 Architectures, `138,150` Images):**
> Evaluated identically on 3 frozen public ImageNet-1K backbones (`ResNet-50`, `Swin-T`, `ViT-B/16`) across all 5 official OpenOOD v1.5 large-scale OOD splits (`SSB-hard`, `NINCO`, `iNaturalist`, `Textures`, `OpenImage-O`) vs. 10 published post-hoc baselines with strict ID-only calibration (`5,000` stratified ID images; zero OOD inspection). **`Axiomorph-OOD-v2` ranks `#1` of `11` cross-architecture** at **`87.64%` Macro All-5 AUROC** (`86.48%` Mean(Near, Far), `30.54%` Far-OOD FPR95), vs. strongest baseline `ViM` (`86.92%` All-5 AUROC, `30.56%` Far-OOD FPR95).

![Axiomorph-OOD-v2 OpenOOD v1.5 ImageNet-1K 3-Backbone Summary](openood_v15_imagenet1k_ood_v2_summary.svg)

## Verification & Provenance

- **Strict Zero-OOD Calibration:** Every detector is calibrated strictly on a disjoint ID-only split (`5,000` stratified ImageNet-1K validation images, `5` per class; evaluated on the remaining `45,000` held-out ID images and `88,150` official OpenOOD v1.5 OOD test images across `SSB-hard`, `NINCO`, `iNaturalist`, `Textures`, and `OpenImage-O`). OOD test data is never inspected during calibration or parameter selection.
- **Identical Harness Parity:** All 10 published baselines (`MSP`, `MaxLogit`, `Energy`, `GEN`, `ReAct`, `SCALE`, `RMDS`, `ViM`, `KNN`, `fDBD`) were evaluated in the exact same GPU pass over identical frozen weights and image preprocessing.
- **Disclosure Status:** `Axiomorph-OOD-v2` (and prior `Axiomorph-OOD-v1`) is a proprietary, closed-algorithm post-hoc detector. Because OpenOOD v1.5 evaluates on public datasets without a blind evaluation server, these results are archived here as transparent, timestamped black-box evaluations alongside full baseline comparisons and SHA-256 manifests.

---

## 1. Flagship Scale-Up: Official OpenOOD v1.5 ImageNet-1K (`3` Architectures, `138,150` Images)

Evaluated on 3 distinct frozen public Hugging Face ImageNet-1K architectures (`microsoft/resnet-50`, `microsoft/swin-tiny-patch4-window7-224`, `google/vit-base-patch16-224`) across `Near-OOD` (`SSB-hard` `49,000`, `NINCO` `5,878`) and `Far-OOD` (`iNaturalist` `10,000`, `Textures` `5,640`, `OpenImage-O` `17,632`).

### Cross-Architecture Macro Leaderboard (Mean across `ResNet-50`, `Swin-T`, `ViT-B/16`)

| Method | Near-OOD AUROC (↑) | Near-OOD FPR95 (↓) | Far-OOD AUROC (↑) | Far-OOD FPR95 (↓) | Mean(Near, Far) (↑) | All-5 AUROC (↑) |
|---|---:|---:|---:|---:|---:|---:|
| **Axiomorph-OOD-v2** | 80.69% | **59.29%** | **92.26%** | **30.54%** | **86.48%** | **87.64%** |
| ViM *(CVPR 2022)* | 79.75% | 62.39% | 91.69% | 30.56% | 85.72% | 86.92% |
| GEN *(CVPR 2023)* | **80.75%** | 60.39% | 90.34% | 38.82% | 85.54% | 86.50% |
| fDBD *(ICML 2024)* | 77.69% | 64.85% | 90.38% | 34.65% | 84.03% | 85.30% |
| RMDS *(Ren et al. 2021)* | 78.34% | 62.18% | 89.30% | 35.37% | 83.82% | 84.92% |
| MaxLogit *(ICML 2022)* | 80.42% | 64.01% | 87.46% | 50.25% | 83.94% | 84.64% |
| SCALE *(ICLR 2024)* | 79.74% | 64.74% | 87.91% | 48.57% | 83.82% | 84.64% |
| MSP *(ICLR 2017)* | 78.84% | 64.07% | 87.26% | 48.00% | 83.05% | 83.90% |
| Energy *(NeurIPS 2020)* | 79.54% | 64.17% | 85.61% | 51.67% | 82.58% | 83.18% |
| KNN *(ICML 2022)* | 73.74% | 69.11% | 89.40% | 38.87% | 81.56% | 83.13% |
| ReAct *(NeurIPS 2021)* | 71.19% | 71.74% | 70.84% | 58.68% | 71.02% | 70.98% |

### ResNet-50 (`microsoft/resnet-50`, CNN, `ID Acc: 80.18%`)

| Method | Near-OOD AUROC (↑) | Near-OOD FPR95 (↓) | Far-OOD AUROC (↑) | Far-OOD FPR95 (↓) | Mean(Near, Far) (↑) | All-5 AUROC (↑) |
|---|---:|---:|---:|---:|---:|---:|
| **Axiomorph-OOD-v2** | 78.01% | 63.62% | **89.96%** | **39.37%** | 83.98% | **85.18%** |
| GEN *(CVPR 2023)* | **79.64%** | **60.93%** | 88.68% | 44.34% | **84.16%** | 85.06% |
| SCALE *(ICLR 2024)* | 78.84% | 62.94% | 87.39% | 47.44% | 83.12% | 83.97% |
| ViM *(CVPR 2022)* | 76.22% | 64.54% | 88.41% | 40.32% | 82.31% | 83.53% |
| MSP *(ICLR 2017)* | 78.39% | 61.15% | 86.22% | 47.40% | 82.30% | 83.09% |
| MaxLogit *(ICML 2022)* | 78.61% | 62.17% | 85.78% | 48.69% | 82.20% | 82.91% |
| fDBD *(ICML 2024)* | 74.32% | 71.25% | 88.06% | 40.13% | 81.19% | 82.56% |
| Energy *(NeurIPS 2020)* | 78.37% | 62.08% | 84.74% | 48.56% | 81.56% | 82.19% |
| KNN *(ICML 2022)* | 70.75% | 74.56% | 87.54% | 48.66% | 79.14% | 80.82% |
| RMDS *(Ren et al. 2021)* | 75.15% | 62.86% | 83.66% | 45.25% | 79.41% | 80.26% |
| ReAct *(NeurIPS 2021)* | 50.90% | 93.32% | 32.17% | 99.56% | 41.54% | 39.66% |

### Swin-T (`microsoft/swin-tiny-patch4-window7-224`, Hierarchical ViT, `ID Acc: 80.83%`)

| Method | Near-OOD AUROC (↑) | Near-OOD FPR95 (↓) | Far-OOD AUROC (↑) | Far-OOD FPR95 (↓) | Mean(Near, Far) (↑) | All-5 AUROC (↑) |
|---|---:|---:|---:|---:|---:|---:|
| **Axiomorph-OOD-v2** | 75.74% | **68.21%** | **91.38%** | **29.95%** | **83.56%** | **85.13%** |
| ViM *(CVPR 2022)* | 73.99% | 75.07% | 91.08% | 30.48% | 82.54% | 84.25% |
| GEN *(CVPR 2023)* | **77.06%** | 69.28% | 88.83% | 43.73% | 82.94% | 84.12% |
| RMDS *(Ren et al. 2021)* | 74.63% | 69.66% | 89.80% | 36.84% | 82.22% | 83.73% |
| fDBD *(ICML 2024)* | 71.85% | 74.70% | 88.69% | 37.99% | 80.27% | 81.96% |
| MSP *(ICLR 2017)* | 76.13% | 71.73% | 84.84% | 55.64% | 80.49% | 81.36% |
| ReAct *(NeurIPS 2021)* | 74.06% | 74.81% | 85.52% | 51.23% | 79.79% | 80.94% |
| KNN *(ICML 2022)* | 68.69% | 73.73% | 86.36% | 41.66% | 77.52% | 79.29% |
| MaxLogit *(ICML 2022)* | 74.36% | 83.18% | 82.03% | 75.69% | 78.19% | 78.96% |
| SCALE *(ICLR 2024)* | 72.71% | 81.82% | 81.95% | 72.06% | 77.33% | 78.25% |
| Energy *(NeurIPS 2020)* | 71.38% | 84.40% | 77.14% | 81.64% | 74.26% | 74.83% |

### ViT-B/16 (`google/vit-base-patch16-224`, ViT, `ID Acc: 80.25%`)

| Method | Near-OOD AUROC (↑) | Near-OOD FPR95 (↓) | Far-OOD AUROC (↑) | Far-OOD FPR95 (↓) | Mean(Near, Far) (↑) | All-5 AUROC (↑) |
|---|---:|---:|---:|---:|---:|---:|
| ViM *(CVPR 2022)* | **89.03%** | 47.55% | **95.59%** | **20.88%** | **92.31%** | **92.97%** |
| **Axiomorph-OOD-v2** | 88.33% | 46.05% | 95.44% | 22.30% | 91.89% | 92.60% |
| Energy *(NeurIPS 2020)* | 88.88% | **46.03%** | 94.95% | 24.80% | 91.91% | 92.52% |
| ReAct *(NeurIPS 2021)* | 88.62% | 47.08% | 94.84% | 25.24% | 91.73% | 92.35% |
| MaxLogit *(ICML 2022)* | 88.28% | 46.68% | 94.58% | 26.38% | 91.43% | 92.06% |
| SCALE *(ICLR 2024)* | 87.66% | 49.46% | 94.39% | 26.22% | 91.02% | 91.69% |
| fDBD *(ICML 2024)* | 86.89% | 48.60% | 94.40% | 25.83% | 90.64% | 91.39% |
| RMDS *(Ren et al. 2021)* | 85.24% | 54.02% | 94.45% | 24.02% | 89.84% | 90.76% |
| GEN *(CVPR 2023)* | 85.55% | 50.95% | 93.50% | 28.39% | 89.52% | 90.32% |
| KNN *(ICML 2022)* | 81.77% | 59.04% | 94.30% | 26.29% | 88.03% | 89.28% |
| MSP *(ICLR 2017)* | 82.01% | 59.33% | 90.72% | 40.96% | 86.36% | 87.24% |

Full per-dataset metrics (`165` rows: `3` backbones x `5` OOD splits x `11` methods; AUROC, FPR@95, AUPR_IN, AUPR_OUT, AURC) are archived in [`axiomorph_ood_v2_imagenet1k_3backbone.csv`](axiomorph_ood_v2_imagenet1k_3backbone.csv).

---

## 2. Prior Reference: Official OpenOOD v1.5 `ResNet18_32x32` CIFAR-10 / CIFAR-100 (3 Official Seeds: `s0`, `s1`, `s2`)

![Axiomorph-OOD-v1 OpenOOD v1.5 CIFAR Summary](openood_v15_summary.png)

Evaluated strictly on the official `CrossEntropy` (`Outlier_Data = No`) 3-seed checkpoints (`Near-OOD`: CIFAR-100/10, TIN; `Far-OOD`: MNIST, SVHN, Textures, Places365), matching [`zjysteven/OpenOOD`](https://github.com/zjysteven/OpenOOD/tree/leaderboard) published CSV tables within `0.00-0.01%`:

### CIFAR-10 (`ID Acc: 95.06 ± 0.30%`)

| Method | Near-OOD AUROC (↑) | Near-OOD FPR95 (↓) | Far-OOD AUROC (↑) | Far-OOD FPR95 (↓) | Mean(Near, Far) (↑) | All-6 AUROC (↑) | All-6 FPR95 (↓) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Axiomorph-OOD-v1** | 89.67 ± 0.24% | 43.31 ± 3.97% | **93.71 ± 0.16%** | **23.94 ± 0.78%** | 91.69% | **92.36 ± 0.07%** | 30.40 ± 1.25% |
| KNN *(ICML 2022, official parity: 90.64 / 92.96)* | **90.64 ± 0.20%** | **34.00 ± 0.38%** | 92.97 ± 0.14% | 24.25 ± 0.38% | **91.81%** | 92.20 ± 0.08% | **27.50 ± 0.18%** |
| ViM *(CVPR 2022, official parity: 88.68 / 93.48)* | 88.68 ± 0.28% | 44.84 ± 2.31% | 93.49 ± 0.24% | 25.01 ± 0.53% | 91.09% | 91.89 ± 0.21% | 31.62 ± 1.12% |
| RMDS *(Ren et al. 2021)* | 88.08 ± 1.05% | 43.36 ± 2.24% | 92.31 ± 0.42% | 26.53 ± 1.37% | 90.20% | 90.90 ± 0.63% | 32.14 ± 1.66% |
| Energy *(NeurIPS 2020, official parity: 87.58 / 91.21)* | 87.58 ± 0.46% | 61.33 ± 4.64% | 91.22 ± 0.93% | 41.56 ± 5.31% | 89.40% | 90.01 ± 0.57% | 48.15 ± 4.14% |
| MaxLogit *(ICML 2022, official parity: 87.52 / 91.10)* | 87.52 ± 0.47% | 61.31 ± 4.63% | 91.11 ± 0.89% | 41.52 ± 5.23% | 89.32% | 89.91 ± 0.55% | 48.12 ± 4.09% |
| MSP *(ICLR 2017, official parity: 88.03 / 90.73)* | 88.03 ± 0.25% | 48.18 ± 3.93% | 90.73 ± 0.43% | 31.71 ± 1.83% | 89.38% | 89.83 ± 0.25% | 37.20 ± 1.91% |
| MDS *(NeurIPS 2018)* | 86.06 ± 1.86% | 46.71 ± 3.40% | 90.30 ± 1.09% | 30.46 ± 2.35% | 88.18% | 88.88 ± 1.33% | 35.88 ± 2.67% |
| ReAct *(NeurIPS 2021)* | 85.44 ± 2.95% | 63.83 ± 7.64% | 88.27 ± 3.03% | 49.63 ± 10.01% | 86.86% | 87.33 ± 2.97% | 54.36 ± 9.08% |

### CIFAR-100 (`ID Acc: 77.25 ± 0.10%`)

| Method | Near-OOD AUROC (↑) | Near-OOD FPR95 (↓) | Far-OOD AUROC (↑) | Far-OOD FPR95 (↓) | Mean(Near, Far) (↑) | All-6 AUROC (↑) | All-6 FPR95 (↓) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Axiomorph-OOD-v1** | 80.92 ± 0.08% | 54.96 ± 0.47% | **84.27 ± 0.35%** | **50.29 ± 0.62%** | **82.60%** | **83.15 ± 0.25%** | **51.84 ± 0.39%** |
| KNN *(ICML 2022, official parity: 80.18 / 82.40)* | 80.18 ± 0.15% | 61.23 ± 0.13% | 82.39 ± 0.17% | 53.56 ± 0.26% | 81.29% | 81.65 ± 0.15% | 56.12 ± 0.19% |
| Energy *(NeurIPS 2020, official parity: 80.91 / 79.77)* | 80.91 ± 0.08% | 55.61 ± 0.61% | 79.77 ± 0.61% | 56.63 ± 1.34% | 80.34% | 80.15 ± 0.43% | 56.29 ± 1.09% |
| MaxLogit *(ICML 2022, official parity: 81.05 / 79.67)* | **81.05 ± 0.07%** | 55.47 ± 0.66% | 79.67 ± 0.57% | 56.77 ± 1.29% | 80.36% | 80.13 ± 0.40% | 56.34 ± 1.08% |
| RMDS *(Ren et al. 2021)* | 75.86 ± 0.24% | 63.49 ± 0.20% | 82.14 ± 1.00% | 53.31 ± 1.89% | 79.00% | 80.05 ± 0.74% | 56.70 ± 1.30% |
| ReAct *(NeurIPS 2021)* | 77.67 ± 0.37% | 63.73 ± 1.98% | 80.85 ± 1.50% | 53.36 ± 4.00% | 79.26% | 79.79 ± 0.89% | 56.81 ± 2.11% |
| ViM *(CVPR 2022, official parity: 74.98 / 81.70)* | 74.98 ± 0.13% | 62.63 ± 0.27% | 81.68 ± 0.61% | 50.71 ± 1.06% | 78.33% | 79.45 ± 0.41% | 54.68 ± 0.62% |
| MSP *(ICLR 2017, official parity: 80.27 / 77.76)* | 80.27 ± 0.11% | **54.79 ± 0.33%** | 77.76 ± 0.44% | 58.78 ± 1.08% | 79.02% | 78.60 ± 0.30% | 57.45 ± 0.82% |
| MDS *(NeurIPS 2018)* | 64.18 ± 0.16% | 78.13 ± 0.36% | 73.78 ± 1.37% | 65.47 ± 2.01% | 68.98% | 70.58 ± 0.96% | 69.69 ± 1.34% |

## 3. Frozen Pretrained `ViT-B/16` (86M Params) on CIFAR-10 / CIFAR-100 OpenOOD v1.5 Splits

Evaluated on third-party pretrained Hugging Face checkpoints (`aaraki/vit-base-patch16-224-in21k-finetuned-cifar10`, `Ahmed9275/Vit-Cifar100`) with 100% frozen weights:

| Benchmark | ID Acc | Near-OOD AUROC (↑) | Far-OOD AUROC (↑) | All-6 AUROC (↑) | All-6 FPR95 (↓) | AURC (↓) |
|---|---:|---:|---:|---:|---:|---:|
| `ViT-B/16` (CIFAR-10) | 97.91% | 97.72% | 99.61% | 98.98% | 5.33% | 0.3251 |
| `ViT-B/16` (CIFAR-100) | 89.77% | 90.47% | 84.52% | 86.50% | 42.13% | **0.4000** |

Legacy per-dataset CIFAR metrics are archived in [`axiomorph_ood_v1_openood_v15.csv`](axiomorph_ood_v1_openood_v15.csv).

## 4. Exact `zjysteven/OpenOOD` Leaderboard CSV Rows (CIFAR Archive)

```csv
# results/cifar10.csv
CrossEntropy,Axiomorph-OOD-v1,89.67 ± 0.24,93.71 ± 0.16,95.06 ± 0.30,No,ResNet18,100 epochs (black-box)

# results/cifar100.csv
CrossEntropy,Axiomorph-OOD-v1,80.92 ± 0.08,84.27 ± 0.35,77.25 ± 0.10,No,ResNet18,100 epochs (black-box)
```

## Reproducibility & Integrity Manifest

- ImageNet-1K 3-backbone per-dataset ledger: [`axiomorph_ood_v2_imagenet1k_3backbone.csv`](axiomorph_ood_v2_imagenet1k_3backbone.csv) (`165` rows)
- Legacy CIFAR-10/100 3-seed & ViT-B/16 ledger: [`axiomorph_ood_v1_openood_v15.csv`](axiomorph_ood_v1_openood_v15.csv)
- Cryptographic integrity manifest: [`SHA256SUMS.txt`](SHA256SUMS.txt)

## Acknowledgments

- **OpenOOD v1.5 Maintainers** ([`Jingkang50/OpenOOD`](https://github.com/Jingkang50/OpenOOD), [`zjysteven/OpenOOD`](https://github.com/zjysteven/OpenOOD/tree/leaderboard)) for standardized splits, checkpoints, and evaluation metrics.
- **Public Benchmark Dataset Creators:** ImageNet-1K, Semantic Shift Benchmark (`SSB-hard`), `NINCO`, `iNaturalist`, Describable Textures (`DTD`), `OpenImage-O`, CIFAR-10/100, Tiny ImageNet, MNIST, SVHN, and Places365.
- **Pretrained Vision Checkpoints:** `microsoft/resnet-50`, `microsoft/swin-tiny-patch4-window7-224`, `google/vit-base-patch16-224`, `aaraki/vit-base-patch16-224-in21k-finetuned-cifar10`, and `Ahmed9275/Vit-Cifar100` on Hugging Face.

## Citation

```bibtex
@misc{axiomorph_ood_v2_2027,
  author    = {Melcher, Dan and {Axiomorph Research}},
  title     = {{Axiomorph-OOD-v2: OpenOOD v1.5 ImageNet-1K Cross-Architecture Evaluation Results}},
  year      = {2027},
  publisher = {GitHub},
  url       = {https://github.com/axiomorph-research/benchmarks/tree/main/ood-detection}
}
```
