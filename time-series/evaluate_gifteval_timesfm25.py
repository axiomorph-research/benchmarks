"""Standalone 97-configuration Salesforce GIFT-Eval evaluation script for Axiomorph-TimesFM2.5-v1.

Evaluates any Hugging Face `TimesFM_2p5_200M_torch` checkpoint (default: `axiomorph-research/Axiomorph-TimesFM2.5-v1`)
under Google Research's official `SalesforceAIResearch/gift-eval` TimesFM-2.5 protocol (`max_context=15360`,
`max_horizon=1024`, `normalize_inputs=True`, `use_continuous_quantile_head=True`, `force_flip_invariance=True`,
`infer_is_positive=True`, `fix_quantile_crossing=True`) and writes the exact `all_results.csv` schema.

Usage:
    python evaluate_gifteval_timesfm25.py \
        --gift-eval-dir /path/to/GiftEval \
        --props-json /path/to/gift-eval/notebooks/dataset_properties.json \
        --model-id axiomorph-research/Axiomorph-TimesFM2.5-v1 \
        --output-dir ./results/Axiomorph-TimesFM2.5-v1
"""

from __future__ import annotations

import argparse
import json
import logging
import os
from pathlib import Path
import time
from typing import Any

import numpy as np
import pandas as pd
import timesfm
import torch
from gluonts.ev.metrics import (
    MAE,
    MAPE,
    MASE,
    MSE,
    MSIS,
    ND,
    NRMSE,
    RMSE,
    SMAPE,
    MeanWeightedSumQuantileLoss,
)
from gluonts.itertools import batcher
from gluonts.model import evaluate_model
from gluonts.model.forecast import QuantileForecast
from gluonts.time_feature import get_seasonality

from gift_eval.data import Dataset

logging.getLogger("gluonts.model.forecast").setLevel(logging.ERROR)

QUANTILE_LEVELS: list[float] = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]

SHORT_DATASETS: list[str] = (
    "m4_yearly m4_quarterly m4_monthly m4_weekly m4_daily m4_hourly "
    "electricity/15T electricity/H electricity/D electricity/W "
    "solar/10T solar/H solar/D solar/W "
    "hospital covid_deaths us_births/D us_births/M us_births/W "
    "saugeenday/D saugeenday/M saugeenday/W temperature_rain_with_missing "
    "kdd_cup_2018_with_missing/H kdd_cup_2018_with_missing/D "
    "car_parts_with_missing restaurant hierarchical_sales/D hierarchical_sales/W "
    "LOOP_SEATTLE/5T LOOP_SEATTLE/H LOOP_SEATTLE/D "
    "SZ_TAXI/15T SZ_TAXI/H M_DENSE/H M_DENSE/D "
    "ett1/15T ett1/H ett1/D ett1/W ett2/15T ett2/H ett2/D ett2/W "
    "jena_weather/10T jena_weather/H jena_weather/D "
    "bitbrains_fast_storage/5T bitbrains_fast_storage/H "
    "bitbrains_rnd/5T bitbrains_rnd/H "
    "bizitobs_application bizitobs_service bizitobs_l2c/5T bizitobs_l2c/H"
).split()

MED_LONG_DATASETS: set[str] = set(
    (
        "electricity/15T electricity/H solar/10T solar/H "
        "kdd_cup_2018_with_missing/H LOOP_SEATTLE/5T LOOP_SEATTLE/H "
        "SZ_TAXI/15T M_DENSE/H ett1/15T ett1/H ett2/15T ett2/H "
        "jena_weather/10T jena_weather/H "
        "bitbrains_fast_storage/5T bitbrains_rnd/5T "
        "bizitobs_application bizitobs_service bizitobs_l2c/5T bizitobs_l2c/H"
    ).split()
)

PRETTY_NAMES: dict[str, str] = {
    "saugeenday": "saugeen",
    "temperature_rain_with_missing": "temperature_rain",
    "kdd_cup_2018_with_missing": "kdd_cup_2018",
    "car_parts_with_missing": "car_parts",
}

METRICS = [
    MSE(forecast_type="mean"),
    MSE(forecast_type=0.5),
    MAE(),
    MASE(),
    MAPE(),
    SMAPE(),
    MSIS(),
    RMSE(),
    NRMSE(),
    ND(),
    MeanWeightedSumQuantileLoss(quantile_levels=QUANTILE_LEVELS),
]

METRIC_COLUMNS = [
    "MSE[mean]",
    "MSE[0.5]",
    "MAE[0.5]",
    "MASE[0.5]",
    "MAPE[0.5]",
    "sMAPE[0.5]",
    "MSIS",
    "RMSE[mean]",
    "NRMSE[mean]",
    "ND[0.5]",
    "mean_weighted_sum_quantile_loss",
]


class TimesFM25Predictor:
    def __init__(self, model: timesfm.TimesFM_2p5_200M_torch, prediction_length: int):
        self.model = model
        self.prediction_length = prediction_length

    def predict(self, test_data_input, batch_size: int = 1024):
        forecasts = []
        for batch in batcher(test_data_input, batch_size=batch_size):
            contexts = [np.asarray(entry["target"], dtype=np.float32) for entry in batch]
            _, q_fcst = self.model.forecast(horizon=self.prediction_length, inputs=contexts)
            # q_fcst: (B, H, 10) -> [mean, q0.1, ..., q0.9]
            q_arr = q_fcst[:, :, 1:]
            for arr, entry in zip(q_arr, batch):
                forecasts.append(
                    QuantileForecast(
                        forecast_arrays=arr.T,
                        forecast_keys=[str(q) for q in QUANTILE_LEVELS],
                        start_date=entry["start"] + len(entry["target"]),
                    )
                )
        return forecasts


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate Axiomorph-TimesFM2.5-v1 on all 97 GIFT-Eval configs.")
    parser.add_argument("--gift-eval-dir", type=Path, default=Path(os.environ.get("GIFT_EVAL", "./GiftEval")))
    parser.add_argument("--props-json", type=Path, required=True)
    parser.add_argument("--model-id", type=str, default="axiomorph-research/Axiomorph-TimesFM2.5-v1")
    parser.add_argument("--model-name", type=str, default="Axiomorph-TimesFM2.5-v1")
    parser.add_argument("--output-dir", type=Path, default=Path("./results/Axiomorph-TimesFM2.5-v1"))
    parser.add_argument("--batch-size", type=int, default=1024)
    args = parser.parse_args()

    os.environ["GIFT_EVAL"] = str(args.gift_eval_dir.resolve())
    torch.set_float32_matmul_precision("high")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    props = json.loads(args.props_json.read_text(encoding="utf-8"))

    model = timesfm.TimesFM_2p5_200M_torch.from_pretrained(args.model_id)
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

    configs: list[tuple[str, str]] = []
    for ds_name in SHORT_DATASETS:
        configs.append((ds_name, "short"))
        if ds_name in MED_LONG_DATASETS:
            configs.append((ds_name, "medium"))
            configs.append((ds_name, "long"))

    rows: list[dict[str, Any]] = []
    for i, (ds_name, term) in enumerate(configs, 1):
        t0 = time.perf_counter()
        if "/" in ds_name:
            ds_key, ds_freq = ds_name.split("/")[0].lower(), ds_name.split("/")[1]
            ds_key = PRETTY_NAMES.get(ds_key, ds_key)
        else:
            ds_key = PRETTY_NAMES.get(ds_name.lower(), ds_name.lower())
            ds_freq = props[ds_key]["frequency"]
        ds_config = f"{ds_key}/{ds_freq}/{term}"
        to_uni = False if Dataset(name=ds_name, term=term, to_univariate=False).target_dim == 1 else True
        ds = Dataset(name=ds_name, term=term, to_univariate=to_uni)
        predictor = TimesFM25Predictor(model=model, prediction_length=ds.prediction_length)
        res = evaluate_model(
            predictor,
            test_data=ds.test_data,
            metrics=METRICS,
            batch_size=args.batch_size,
            axis=None,
            mask_invalid_label=True,
            allow_nan_forecast=False,
            seasonality=get_seasonality(ds.freq),
        )
        m = {k: float(res[k].iloc[0]) for k in METRIC_COLUMNS}
        rows.append(
            {
                "dataset": ds_config,
                "model": args.model_name,
                **{f"eval_metrics/{k}": m[k] for k in METRIC_COLUMNS},
                "domain": props[ds_key]["domain"],
                "num_variates": props[ds_key]["num_variates"],
            }
        )
        print(f"[{i:2d}/97] {ds_config:38s} | WQL={m['mean_weighted_sum_quantile_loss']:.4f} ({time.perf_counter()-t0:.1f}s)", flush=True)

    pd.DataFrame(rows).sort_values("dataset").to_csv(args.output_dir / "all_results.csv", index=False)


if __name__ == "__main__":
    main()
