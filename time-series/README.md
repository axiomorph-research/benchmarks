# Time-Series Foundation Model Benchmarks (`Salesforce GIFT-Eval`)

**Organization:** `axiomorph-research`  
**Benchmark Suite:** Official 97-configuration [`Salesforce/GiftEval`](https://huggingface.co/datasets/Salesforce/GiftEval) (`7` domains, `10` frequencies, `short`/`medium`/`long` horizons)  
**Benchmark Hub:** [`axiomorph-research/benchmarks`](https://github.com/axiomorph-research/benchmarks)  
**Contact:** `evals@axiomorph-research.org`

All checkpoints below are standard drop-in `safetensors` models (`trust_remote_code=False`, zero test-data contamination) evaluated across all 97 official GIFT-Eval configurations. Click any model's **Report** link for full 7-domain breakdowns, horizon splits, charts, and reproduction commands.

---

## 1. Recommended Releases (97-Configuration Official `GIFT-Eval`)

| Model | Base Family | Params | Official Norm CRPS (↓) | Official Norm MASE (↓) | Mean WQL (↓) | Mean MSIS (↓) | Upstream / Ledger |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| [**`Axiomorph-Chronos-3-Base-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-Chronos-3-Base-v1) *(flagship `<1B`)* | `amazon/chronos-3-base` | `473M` | **`0.4328`** *(-0.60%, 49/97W, 47.9% of Base→Large gap)* | **`0.6413`** *(-0.50%, 47/97W)* | **`0.18502`** *(-0.48%, beats `1.5B` Large)* | **`20.501`** *(-8.28%; Norm MSIS **0.3609**, -1.08% 61/97W)* | [Report](models/chronos-3-base-v1.md) · [GIFT CSV](all_results_chronos3_base_v1.csv) · [fev CSV](fev100_chronos3_base_v1.csv) · [`gift-eval#302`](https://github.com/SalesforceAIResearch/gift-eval/pull/302) · [`fev#273`](https://github.com/autogluon/fev/pull/273) (**`#2/69`**) |
| [**`Axiomorph-Granite-PatchTST-FM-R2-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-v1) | `ibm-granite/granite-timeseries-patchtst-fm-r2` | `384.6M` | **`0.4654`** *(-0.37%, 54/97W)* | **`0.6813`** *(-0.31%, 57/97W)* | **`0.19883`** *(-0.33%)* | **`18.861`** *(-6.81%, 3/3 terms)* | [Report](models/granite-patchtst-fm-r2-v1.md) · [CSV](all_results_granite_patchtst_fm_r2_v1.csv) · [`gift-eval#295`](https://github.com/SalesforceAIResearch/gift-eval/pull/295) · `fev-bench` `-1.39%` SQL |
| [**`Axiomorph-TiRex2-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-TiRex2-v1) | `NX-AI/TiRex-2` *(univariate)* | `82.5M` | **`0.4657`** *(-0.26%)* | **`0.6763`** *(-0.20%)* | `0.19428` | `21.312` *(-2.05%)* | [Report](models/tirex2-v1.md) · [CSV](all_results_tirex2.csv) · [`gift-eval#286`](https://github.com/SalesforceAIResearch/gift-eval/pull/286) *(**merged**)* · [`fev#264`](https://github.com/autogluon/fev/pull/264) |
| [**`Axiomorph-Chronos2-v3`**](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v3) *(rec., full covariates)* | `amazon/chronos-2` | `119.5M` | **`0.4814`** *(-0.82%, **71/97W**, 7/7 domains)* | **`0.6950`** *(-0.40%, **71/97W**)* | `0.20485` *(-1.50%)* | `19.554` *(-0.78%; Norm MSIS **0.4023**, -0.38% 62/97W)* | [Report](models/chronos2-v3.md) · [CSV](all_results_chronos2_v3.csv) · [`fev#265`](https://github.com/autogluon/fev/pull/265) **78/100W (33/46 COV)** |
| [**`Axiomorph-Chronos2-v2`**](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v2) *(univariate-focused)* | `amazon/chronos-2` | `119.5M` | **`0.4766`** *(-1.82%)* | **`0.6930`** *(-0.69%)* | `0.19961` *(-4.02%)* | `18.941` *(-3.89%)* | [Report](models/chronos2-v2.md) · [CSV](all_results_chronos2_v2.csv) |
| [**`Axiomorph-Chronos2-99M-v2`**](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-99M-v2) | `amazon/chronos-2` *(`<100M`)* | **`99.94M`** | **`0.4768`** *(-1.78%)* | **`0.6953`** *(-0.36%)* | **`0.19868`** *(-4.47%)* | **`18.688`** *(-5.17%)* | [Report](models/chronos2-99m-v2.md) · [CSV](all_results_chronos2_99m_v2.csv) |
| [**`Axiomorph-Granite-PatchTST-FM-R2-196M-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-196M-v1) | `ibm-granite/granite-timeseries-patchtst-fm-r2` *(`<200M`)* | **`195.6M`** | **`0.4818`** *(beats `Chronos-2` `50/97`, `Granite-r1` `63/97`, `TimesFM-2.5` `64/97`)* | **`0.7034`** | **`0.20489`** | **`18.820`** *(-5.0% vs `385M` parent)* | [Report](models/granite-patchtst-fm-r2-196m-v1.md) · [CSV](all_results_granite_patchtst_fm_r2_196m_v1.csv) · `fev-bench` `+0.62%` MASE |
| [**`Axiomorph-TimesFM2.5-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-TimesFM2.5-v1) | `google/timesfm-2.5-200m` | `200M` | **`0.4883`** *(-0.40%)* | **`0.7043`** *(-0.10%)* | `0.20951` | `21.406` *(-3.81%)* | [Report](models/timesfm25-v1.md) · [CSV](all_results_timesfm25.csv) · [`gift-eval#284`](https://github.com/SalesforceAIResearch/gift-eval/pull/284) *(**merged**)* |
| [**`Axiomorph-ChronosBolt-Base-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-Base-v1) | `amazon/chronos-bolt-base` | `205M` | **`0.5571`** *(-0.90%, 72/97W)* | **`0.8056`** *(-0.49%)* | `0.21823` *(-0.44%)* | `27.755` *(-4.57%, 40/42 med+long)* | [Report](models/chronos-bolt-base-v1.md) · [CSV](all_results_chronos_bolt_base_v1.csv) · [`fev#266`](https://github.com/autogluon/fev/pull/266) |
| [**`Axiomorph-ChronosBolt-148M-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-148M-v1) | `amazon/chronos-bolt-base` *(`<150M`)* | **`147.9M`** | **`0.5594`** *(-0.50% paired / -2.60% official)* | `0.8118` | **`0.21927`** | **`26.835`** *(-7.73% paired)* | [Report](models/chronos-bolt-148m-v1.md) · [CSV](all_results_chronos_bolt_148m_v1.csv) · [`fev#266`](https://github.com/autogluon/fev/pull/266) |
| [**`Axiomorph-ChronosBolt-Small-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-Small-v1) | `amazon/chronos-bolt-small` | **`47.7M`** | **`0.5630`** *(-2.38%, 69/97W)* | `0.8228` *(+0.08%, 58/97W)* | **`0.22291`** *(-2.86%)* | **`28.131`** *(-13.71%, 42/42 med+long)* | [Report](models/chronos-bolt-small-v1.md) · [CSV](all_results_chronos_bolt_small_v1.csv) · [`fev#266`](https://github.com/autogluon/fev/pull/266) |

*Reference stock baselines (97 configs): `amazon/chronos-3-large` (`1.5B`) `0.4299` CRPS / `0.6372` MASE / `0.3568` Norm MSIS / `0.18595` Mean WQL / `18.323` MSIS · `amazon/chronos-3-base` (`473M`) `0.4354` CRPS / `0.6445` MASE / `0.3648` Norm MSIS / `0.18592` Mean WQL / `22.351` MSIS · `ibm-granite/granite-timeseries-patchtst-fm-r2` (`384.6M`) `0.4671` CRPS / `0.6834` MASE / `0.19949` Mean WQL / `20.239` MSIS · `NX-AI/TiRex-2-gifteval-pretrain` `0.4669` CRPS / `0.6777` MASE · `amazon/chronos-2` (`119.5M`) `0.4854` CRPS / `0.6978` MASE / `0.20797` Mean WQL / `19.707` MSIS · `google/timesfm-2.5-200m-pytorch` `0.4903` CRPS / `0.7050` MASE · `amazon/chronos-bolt-base` (`205M`) `0.5622` CRPS / `0.8096` MASE / `29.084` MSIS · `amazon/chronos-bolt-small` (`47.7M`) `0.5767` CRPS / `0.8221` MASE / `32.601` MSIS.*

---

## 2. Official 100-Task `fev-bench` Zero-Shot Standings (`autogluon/fev`)

Evaluated strictly zero-shot across all 100 tasks of [`autogluon/fev`](https://github.com/autogluon/fev) (`benchmarks/fev_bench/tasks.yaml`, `fev 0.11.0`) and ranked against all 72 complete official `fev-bench` models (`Seasonal Naive` baseline):

| Model | Params | Official `fev-bench` Rank | Win Rate (↑) | Skill Score (↑) | Paired 100-Task Delta vs. Official Upstream Stock | Upstream PR |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| [**`Axiomorph-Chronos-3-Base-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-Chronos-3-Base-v1) *(flagship `<1B`)* | `473M` | **`#2 / 69` Overall** *(`#1` `<1B`; stock `#3`)* | **`90.44%`** *(+1.88 pts vs stock; 74.9% of Base→Large gap)* | **`53.25%`** *(+0.13 pts)* | **`56W/44L` SQL (`-0.27%`) · `59W/41L` WQL (`-0.47%`, 71.2% gap closed) · `55W/45L` MASE (`-0.28%`) · WAPE `-0.44%`** | [`autogluon/fev#273`](https://github.com/autogluon/fev/pull/273) · [Report](models/chronos-3-base-v1.md) · [CSV](fev100_chronos3_base_v1.csv) |
| [**`Axiomorph-Chronos2-v3`**](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v3) *(rec., full covariates)* | `119.5M` | **Beats stock `Chronos-2`** *(ALL, COV & NON-COV)* | **`52.64%`** *(+2.61 pts vs stock)* | **`47.47%`** *(+0.19 pts)* | **`78W/22L` (`-0.37%` ALL · `33W/13L` `-0.28%` COV · `45W/9L` `-0.44%` NON-COV)** | [`autogluon/fev#265`](https://github.com/autogluon/fev/pull/265) |
| [**`Axiomorph-Chronos2-v2`**](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v2) | `119.5M` | **`#35 / 72`** *(stock `#36`)* | **`53.15%`** *(+2.88 pts)* | `46.86%` | `51W/49L` vs `Chronos-2` (`WQL -0.22%`, `MASE 56W/44L`) | [Report](models/chronos2-v2.md) *(superseded by `v3`)* |
| [**`Axiomorph-TiRex2-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-TiRex2-v1) | `82.5M` | **`#44 / 72`** *(stock `#45`)* | **`46.08%`** *(+0.85 pts)* | **`47.28%`** *(+1.78 pts)* | **`SQL -3.27%` · `WQL -3.81%` · `MASE -2.83%`** vs `TiRex-2` | [`autogluon/fev#264`](https://github.com/autogluon/fev/pull/264) |
| [**`Axiomorph-ChronosBolt-148M-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-148M-v1) | **`147.9M`** | **`#59 / 72`** *(beats `Moirai-2.0` `#61` & `205M` stock `#63`)* | **`29.18%`** *(+5.31 pts)* | **`39.89%`** | **`77W/23L` (`SQL -1.64%` · `WQL -2.13%` · `MASE -0.55%`)** vs `205M` `Chronos-Bolt` | [`autogluon/fev#266`](https://github.com/autogluon/fev/pull/266) |
| [**`Axiomorph-ChronosBolt-Base-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-Base-v1) | `205M` | **`#60 / 72`** *(beats `Moirai-2.0` `#61` & stock `#63`)* | **`27.72%`** *(+3.85 pts)* | **`39.99%`** | **`85W/15L` (`SQL -1.79%` · `WQL -1.82%` · `MASE -0.69%`)** vs `Chronos-Bolt` | [`autogluon/fev#266`](https://github.com/autogluon/fev/pull/266) |
| [**`Axiomorph-ChronosBolt-Small-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-Small-v1) | **`47.7M`** | **`#62 / 72`** *(beats `4.3×` larger `205M` stock `#63`)* | **`24.66%`** *(+0.79 pts)* | `38.88%` | `50W/50L` (`WQL -0.15%`, `3×` faster `0.34s` vs `1.01s`) vs `205M` `Chronos-Bolt` | [`autogluon/fev#266`](https://github.com/autogluon/fev/pull/266) |

---

## 3. Historical / Superseded `v1` Releases

Retained for reproducibility alongside their active upstream leaderboard submissions (`v2` recommended for new production deployments):

| Model | Params | Official Norm CRPS (↓) | Official Norm MASE (↓) | Mean WQL (↓) | Mean MSIS (↓) | Upstream / Ledger |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| [**`Axiomorph-Chronos2-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v1) | `119.5M` | `0.4761` *(-2.01%)* | `0.6923` *(-0.83%)* | `0.20129` | `18.781` | [Report](models/chronos2-v1.md) · [CSV](all_results.csv) · [`gift-eval#282`](https://github.com/SalesforceAIResearch/gift-eval/pull/282) *(**merged**)* |
| [**`Axiomorph-Chronos2-99M-v1`**](https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-99M-v1) | `99.94M` | `0.4786` *(-1.40%)* | `0.6931` *(-0.67%)* | `0.20430` | `18.599` | [Report](models/chronos2-99m-v1.md) · [CSV](all_results_chronos2_99m.csv) · [`gift-eval#285`](https://github.com/SalesforceAIResearch/gift-eval/pull/285) *(**merged**)* |

---

## Verification, Provenance & Reproduction

- **Zero Test-Data Contamination (`testdata_leakage: "No"`):** Every release uses only Salesforce's non-leaking [`Salesforce/GiftEvalPretrain`](https://huggingface.co/datasets/Salesforce/GiftEvalPretrain) corpus (and synthetic series where noted), with `0%` overlap across all 23 `Salesforce/GiftEval` test datasets.
- **100% Independently Verifiable Drop-In Weights:** Standard `safetensors` checkpoints (`trust_remote_code=False`, zero custom kernels). One single global checkpoint is evaluated identically across all 97 configurations with zero per-dataset tuning.
- **Standalone Evaluation Scripts:** [`evaluate_gifteval.py`](evaluate_gifteval.py) (`Chronos-2`), [`evaluate_gifteval_tirex2.py`](evaluate_gifteval_tirex2.py) (`TiRex-2`), and [`evaluate_gifteval_timesfm25.py`](evaluate_gifteval_timesfm25.py) (`TimesFM-2.5`).

---

## Acknowledgments

- **IBM Research (`ibm-granite/granite-timeseries-patchtst-fm-r2`)**, **NX-AI (`NX-AI/TiRex-2-gifteval-pretrain`)**, **Amazon Science (`amazon/chronos-3-base`, `amazon/chronos-2`, `amazon/chronos-bolt-base`, `amazon/chronos-bolt-small`)**, and **Google Research (`google/timesfm-2.5-200m-pytorch`)** for open Apache-2.0 foundation model architectures and base weights.
- **Salesforce AI Research (`Salesforce/GiftEval` & `Salesforce/GiftEvalPretrain`)** for the standardized 97-configuration evaluation suite and non-leaking pretraining corpus.

## Citation

```bibtex
@misc{axiomorph_timeseries_2026,
  author    = {Melcher, Dan and {Axiomorph Research}},
  title     = {{Axiomorph Research: Probabilistic Time-Series Foundation Model Releases Evaluated on GIFT-Eval}},
  year      = {2026},
  publisher = {GitHub},
  url       = {https://github.com/axiomorph-research/benchmarks/tree/main/time-series},
  license   = {Apache-2.0}
}
```

## License

Derived from `amazon/chronos-3-base`, `ibm-granite/granite-timeseries-patchtst-fm-r2`, `amazon/chronos-2`, `amazon/chronos-bolt-base`, `amazon/chronos-bolt-small`, `google/timesfm-2.5-200m-pytorch`, and `NX-AI/TiRex-2-gifteval-pretrain` under the **Apache License 2.0**.
