# `Axiomorph-TimesFM2.5-v1` (`google/timesfm-2.5-200m-pytorch` Drop-In)

[← Back to Time-Series Track Dashboard](../README.md)

![Axiomorph-TimesFM2.5-v1 GIFT-Eval 97-Config Domain Summary](../tfm25_v1_domain_summary.png)

**Organization:** `axiomorph-research`  
**Model ID:** `Axiomorph-TimesFM2.5-v1` (`200M` params, Apache-2.0 drop-in `TimesFM_2p5_200M_torch` `safetensors`, `trust_remote_code=False`)  
**Base Model:** [`google/timesfm-2.5-200m-pytorch`](https://huggingface.co/google/timesfm-2.5-200m-pytorch)  
**Weights:** [`axiomorph-research/Axiomorph-TimesFM2.5-v1`](https://huggingface.co/axiomorph-research/Axiomorph-TimesFM2.5-v1)  
**Official Submission:** [`SalesforceAIResearch/gift-eval#284`](https://github.com/SalesforceAIResearch/gift-eval/pull/284)  
**Full 97-Config Ledger:** [`all_results_timesfm25.csv`](../all_results_timesfm25.csv) · **Eval Script:** [`evaluate_gifteval_timesfm25.py`](../evaluate_gifteval_timesfm25.py)  
**Contact:** `evals@axiomorph-research.org`

## 1. Official 97-Configuration Aggregate Results

| Metric | Stock `google/timesfm-2.5-200m-pytorch` | **`Axiomorph-TimesFM2.5-v1`** | Delta vs. Stock |
|---|---:|---:|---:|
| **Official Normalized CRPS / WQL vs. `Seasonal_Naive` (↓)** | `0.4903` | **`0.4883`** | **`-0.40%`** |
| **Official Normalized MASE[0.5] vs. `Seasonal_Naive` (↓)** | `0.7050` | **`0.7043`** | **`-0.10%`** |
| Mean WQL / CRPS (↓) | `0.21043` | **`0.20951`** | `-0.44%` |
| Median WQL / CRPS (↓) | `0.11247` | **`0.11167`** | **`-0.71%`** |
| Mean MSIS (↓) | `22.253` | **`21.406`** | **`-3.81%`** |
| Config Win-Rate across 97 splits | — | **`59/97` CRPS · `73/97` MASE** | **-0.40% geom CRPS · -0.10% geom MASE** |

## 2. Domain Breakdown (All 7 Official GIFT-Eval Domains)

| Domain | Configs | CRPS W/L | Geom CRPS Delta | Geom MASE Delta |
|---|---:|---|---:|---:|
| Econ/Fin | 6 | **6W / 0L** | **-2.03%** | -0.06% |
| Energy | 32 | **18W / 14L** | **-0.07%** | -0.18% |
| Healthcare | 5 | **3W / 2L** | **-2.72%** | +0.02% |
| Nature | 15 | 6W / 9L | +0.02% | -0.08% |
| Sales | 4 | 2W / 2L | **-0.25%** | -0.14% |
| Transport | 15 | **13W / 2L** | **-0.25%** | -0.22% |
| Web/CloudOps | 20 | **11W / 9L** | **-0.32%** | +0.07% |

## 3. Horizon Term Breakdown

| Term | Configs | CRPS W/L | Geom CRPS Delta | Geom MASE Delta |
|---|---:|---|---:|---:|
| `short` | 55 | **37W / 18L** | **-0.65%** | -0.04% |
| `medium` | 21 | **11W / 10L** | +0.02% | -0.18% |
| `long` | 21 | **11W / 10L** | **-0.17%** | -0.15% |

## 4. End-to-End Reproduction

```python
import timesfm

model = timesfm.TimesFM_2p5_200M_torch.from_pretrained("axiomorph-research/Axiomorph-TimesFM2.5-v1")
model.compile(
    timesfm.ForecastConfig(
        max_context=15360,
        max_horizon=1024,
        normalize_inputs=True,
        use_continuous_quantile_head=True,
        force_flip_invariance=True,
        infer_is_positive=True,
        fix_quantile_crossing=True,
    )
)
```
