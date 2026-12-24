"""Shared telemetry, config loading, and dry-run helpers for IsaacLab v3.1.0 suite."""
from __future__ import annotations

import csv
import json
import os
import platform
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def get_repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def get_results_dir(output_dir: str = "experiments/isaaclab_v3_1/results") -> Path:
    out = get_repo_root() / output_dir
    (out / "raw").mkdir(parents=True, exist_ok=True)
    (out / "figures").mkdir(parents=True, exist_ok=True)
    return out


def load_yaml_config(path: Path | None = None) -> dict[str, Any]:
    if path is None:
        path = get_repo_root() / "experiments/isaaclab_v3_1/configs/suite_config.yaml"
    try:
        import yaml  # type: ignore
        with path.open("r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except ImportError:
        return {}


def capture_env_metadata() -> dict[str, Any]:
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "hostname": platform.node(),
        "platform": platform.platform(),
        "python": platform.python_version(),
        "cpu_count": os.cpu_count(),
    }


def save_results(
    exp_id: str,
    records: list[dict[str, Any]],
    summary: dict[str, Any],
    dry_run: bool,
    results_dir: Path | None = None,
) -> Path:
    if results_dir is None:
        results_dir = get_results_dir()

    payload = {
        "exp_id": exp_id,
        "dry_run": dry_run,
        "env": capture_env_metadata(),
        "summary": summary,
        "records": records,
    }
    json_path = results_dir / "raw" / f"{exp_id}.json"
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    if records:
        csv_path = results_dir / "raw" / f"{exp_id}.csv"
        fieldnames = list(records[0].keys())
        with csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(records)

    return json_path


def timer_ms() -> float:
    return time.perf_counter() * 1000.0
