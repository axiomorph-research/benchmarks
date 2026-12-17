"""Standalone 97-configuration Salesforce GIFT-Eval evaluation script for Axiomorph-TiRex2-v1.

Evaluates any Hugging Face `TiRex-2` checkpoint (default: `axiomorph-research/Axiomorph-TiRex2-v1`)
under NX-AI's official `SalesforceAIResearch/gift-eval` univariate leaderboard protocol
(`tirex2.load_model` + `TiRexGiftEvalWrapper(..., eval_multivariate=False)`) and writes the
exact official `all_results.csv` schema.

Usage:
    python evaluate_gifteval_tirex2.py \
        --gift-eval-dir /path/to/GiftEval \
        --model-id axiomorph-research/Axiomorph-TiRex2-v1 \
        --output-dir ./results/Axiomorph-TiRex2-v1
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import time

import pandas as pd
import torch

from tirex2 import load_model
from gift_eval_utils import TiRexGiftEvalWrapper, evaluate_dataset, gift_eval_dataset_iter


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gift-eval-dir", type=Path, required=True)
    ap.add_argument("--model-id", type=str, default="axiomorph-research/Axiomorph-TiRex2-v1")
    ap.add_argument("--model-name", type=str, default="Axiomorph-TiRex2-v1")
    ap.add_argument("--output-dir", type=Path, required=True)
    ap.add_argument("--device", type=str, default="cuda")
    args = ap.parse_args()

    os.environ["GIFT_EVAL"] = str(args.gift_eval_dir.resolve())
    torch.set_float32_matmul_precision("high")
    args.output_dir.mkdir(parents=True, exist_ok=True)

    model = load_model(args.model_id, device=args.device)
    predictor = TiRexGiftEvalWrapper(model=model, eval_multivariate=False)

    rows = []
    for i, task in enumerate(gift_eval_dataset_iter(), 1):
        t0 = time.perf_counter()
        res = evaluate_dataset(predictor, **task, eval_multivariate=False)
        res["model"] = args.model_name
        rows.append(res)
        wql = float(res["eval_metrics/mean_weighted_sum_quantile_loss"])
        print(f"[{i:2d}/97] {res['dataset']:38s} | WQL={wql:.5f} ({time.perf_counter()-t0:.1f}s)", flush=True)

    pd.DataFrame(rows).sort_values("dataset").to_csv(args.output_dir / "all_results.csv", index=False)


if __name__ == "__main__":
    main()
