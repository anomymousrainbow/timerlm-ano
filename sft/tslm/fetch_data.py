#!/usr/bin/env python
"""Materialize the AnomalyXL shards the TSLM configs read, from the released Hub repos.

The configs expect, relative to the repo root:

  anomalyXL/datasets/anomalyxl-train/anomalyxl-{precise,coarse}/train.parquet
  anomalyXL/datasets/anomalyxl-train/anomalyxl-{precise,coarse}/val.parquet
  anomalyXL/datasets/anomalyxl-{precise,coarse}/data.parquet          (gold test)

which map onto the Hub splits `train` / `validation` / `test`.

  uv run python fetch_data.py                 # both variants
  uv run python fetch_data.py --variant precise
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

from huggingface_hub import hf_hub_download

REPO_ROOT = Path(__file__).resolve().parents[2]
REPOS = {
    "precise": "nz00shuuuu/anomalyxl-precise",
    "coarse": "nz00shuuuu/anomalyxl-coarse",
}
SPLITS = {"train": "train.parquet", "validation": "val.parquet"}


def fetch(variant: str) -> None:
    repo = REPOS[variant]
    train_dir = REPO_ROOT / "anomalyXL/datasets/anomalyxl-train" / f"anomalyxl-{variant}"
    test_dir = REPO_ROOT / "anomalyXL/datasets" / f"anomalyxl-{variant}"
    train_dir.mkdir(parents=True, exist_ok=True)
    test_dir.mkdir(parents=True, exist_ok=True)

    for split, local_name in SPLITS.items():
        src = hf_hub_download(repo, f"data/{split}.parquet", repo_type="dataset")
        shutil.copyfile(src, train_dir / local_name)
        print(f"  {repo}:{split:11s} -> {train_dir / local_name}")

    src = hf_hub_download(repo, "data/test.parquet", repo_type="dataset")
    shutil.copyfile(src, test_dir / "data.parquet")
    print(f"  {repo}:{'test':11s} -> {test_dir / 'data.parquet'}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", choices=["precise", "coarse", "both"], default="both")
    args = ap.parse_args()
    variants = ["precise", "coarse"] if args.variant == "both" else [args.variant]
    for v in variants:
        fetch(v)


if __name__ == "__main__":
    main()
