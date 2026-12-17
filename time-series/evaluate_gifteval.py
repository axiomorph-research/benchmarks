"""Standalone 97-configuration Salesforce GIFT-Eval evaluation script for Axiomorph-Chronos2-v1.

Evaluates any Hugging Face `Chronos2Model` checkpoint (default: `axiomorph-research/Axiomorph-Chronos2-v1`)
under the official `SalesforceAIResearch/gift-eval` protocol (`bfloat16`, `cross_learning=True`,
`to_univariate=False`, standard GluonTS metrics) and writes the exact `all_results.csv` schema.

Usage:
    python evaluate_gifteval.py \
        --gift-eval-dir /path/to/GiftEval \
        --props-json /path/to/gift-eval/notebooks/dataset_properties.json \
        --model-id axiomorph-research/Axiomorph-Chronos2-v1 \
        --output-dir ./results/Axiomorph-Chronos2-v1
"""

from __future__ import annotations

import argparse
import itertools
import json
import logging
import os
from pathlib import Path
import time
from typing import Any

import numpy as np
import pandas as pd
import torch
from chronos import BaseChronosPipeline, Chronos2Pipeline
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
from gluonts.model import evaluate_forecasts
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


def _predict_quantiles(
    pipeline: Chronos2Pipeline,
    entries: list[dict[str, Any]],
    prediction_length: int,
    batch_size: int = 64,
    max_context: int = 8192,
) -> np.ndarray:
    input_data = [{"target": np.asarray(item["target"])[..., -max_context:]} for item in entries]
    is_univariate = input_data[0]["target"].ndim == 1
    bs = batch_size
    while True:
        try:
            quantiles, _ = pipeline.predict_quantiles(
                inputs=input_data,
                prediction_length=prediction_length,
                batch_size=bs,
                quantile_levels=QUANTILE_LEVELS,
                cross_learning=True,
            )
            q_arr = torch.stack(quantiles).permute(0, 3, 2, 1).cpu().numpy().astype(np.float64)
            if is_univariate:
                q_arr = q_arr.squeeze(-1)
            return q_arr
        except torch.cuda.OutOfMemoryError:
            torch.cuda.empty_cache()
            bs = max(1, bs // 2)
            print(f"    [OOM] Reducing batch_size -> {bs}", flush=True)


def _to_gluonts_forecasts(q_arr: np.ndarray, entries: list[dict[str, Any]]) -> list[QuantileForecast]:
    keys = [str(q) for q in QUANTILE_LEVELS]
    return [
        QuantileForecast(
            forecast_arrays=arr,
            forecast_keys=keys,
            start_date=ts["start"] + np.asarray(ts["target"]).shape[-1],
        )
        for arr, ts in zip(q_arr, entries)
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate a Chronos-2 checkpoint on all 97 GIFT-Eval configs.")
    parser.add_argument(
        "--gift-eval-dir",
        type=Path,
        default=Path(os.environ.get("GIFT_EVAL", "./GiftEval")),
        help="Path to local Salesforce/GiftEval dataset directory (or set GIFT_EVAL env var).",
    )
    parser.add_argument(
        "--props-json",
        type=Path,
        required=True,
        help="Path to dataset_properties.json from SalesforceAIResearch/gift-eval.",
    )
    parser.add_argument(
        "--model-id",
        type=str,
        default="axiomorph-research/Axiomorph-Chronos2-v1",
        help="Hugging Face model ID or local checkpoint directory.",
    )
    parser.add_argument("--model-name", type=str, default="Axiomorph-Chronos2-v1")
    parser.add_argument("--output-dir", type=Path, default=Path("./results/Axiomorph-Chronos2-v1"))
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--shard", type=str, default="0/1", help="Optional shard spec i/N for multi-GPU runs.")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()

    os.environ["GIFT_EVAL"] = str(args.gift_eval_dir.resolve())
    args.output_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()

    shard_idx, shard_total = (int(x) for x in args.shard.split("/"))
    shard_tag = f"shard{shard_idx}of{shard_total}_" if shard_total > 1 else ""
    dataset_properties_map = json.loads(args.props_json.read_text(encoding="utf-8"))

    print(f"Loading {args.model_id} (bfloat16, cross_learning=True)", flush=True)
    pipeline = BaseChronosPipeline.from_pretrained(
        args.model_id,
        device_map="cuda" if torch.cuda.is_available() else "cpu",
        dtype=torch.bfloat16,
    )
    assert isinstance(pipeline, Chronos2Pipeline)

    configs: list[tuple[str, str]] = []
    for ds_name in SHORT_DATASETS:
        configs.append((ds_name, "short"))
        if ds_name in MED_LONG_DATASETS:
            configs.append((ds_name, "medium"))
            configs.append((ds_name, "long"))
    configs = [c for i, c in enumerate(configs) if i % shard_total == shard_idx]
    print(f"Evaluating shard {shard_idx}/{shard_total}: {len(configs)} official GIFT-Eval configs", flush=True)

    out_csv = args.output_dir / f"{shard_tag}all_results.csv"
    rows: list[dict[str, Any]] = []
    done_configs: set[str] = set()
    if args.resume and out_csv.exists():
        rows = pd.read_csv(out_csv).to_dict(orient="records")
        done_configs = {str(r["dataset"]) for r in rows}

    for cfg_idx, (ds_name, term) in enumerate(configs, 1):
        c_t0 = time.perf_counter()
        if "/" in ds_name:
            ds_key, ds_freq = ds_name.split("/")[0].lower(), ds_name.split("/")[1]
            ds_key = PRETTY_NAMES.get(ds_key, ds_key)
        else:
            ds_key = PRETTY_NAMES.get(ds_name.lower(), ds_name.lower())
            ds_freq = dataset_properties_map[ds_key]["frequency"]
        ds_config = f"{ds_key}/{ds_freq}/{term}"
        if ds_config in done_configs:
            continue
        domain = dataset_properties_map[ds_key]["domain"]
        num_variates = dataset_properties_map[ds_key]["num_variates"]

        dataset = Dataset(name=ds_name, term=term, to_univariate=False)
        horizon = dataset.prediction_length
        n_windows = dataset.test_data.windows
        season_length = get_seasonality(dataset.freq)

        win_fc: list[list[QuantileForecast]] = []
        for w_idx in range(n_windows):
            w_in = list(itertools.islice(dataset.test_data.input, w_idx, None, n_windows))
            q_raw = _predict_quantiles(pipeline, w_in, horizon, batch_size=args.batch_size)
            q_raw = np.maximum.accumulate(q_raw, axis=1)
            win_fc.append(_to_gluonts_forecasts(q_raw, w_in))

        forecasts = [item for items in zip(*win_fc) for item in items]
        m = (
            evaluate_forecasts(
                forecasts,
                test_data=dataset.test_data,
                metrics=METRICS,
                batch_size=1024,
                axis=None,
                mask_invalid_label=True,
                allow_nan_forecast=False,
                seasonality=season_length,
            )
            .reset_index(drop=True)
            .to_dict(orient="records")[0]
        )
        rows.append(
            {
                "dataset": ds_config,
                "model": args.model_name,
                **{f"eval_metrics/{k}": v for k, v in m.items()},
                "domain": domain,
                "num_variates": num_variates,
            }
        )
        wql = float(m["mean_weighted_sum_quantile_loss"])
        mase = float(m["MASE[0.5]"])
        msis = float(m["MSIS"])
        print(
            f"[{cfg_idx:2d}/{len(configs)}] {ds_config:38s} | WQL={wql:.4f} MASE={mase:.4f} MSIS={msis:.2f} | {time.perf_counter() - c_t0:.1f}s",
            flush=True,
        )
        pd.DataFrame(rows).sort_values("dataset").to_csv(out_csv, index=False)

    print(f"Completed shard {shard_idx}/{shard_total} in {time.perf_counter() - t0:.1f}s -> {out_csv}", flush=True)


if __name__ == "__main__":
    main()
