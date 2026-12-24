"""Orchestrator for the full IsaacLab v3.1.0 6-experiment suite."""
from __future__ import annotations

import argparse
from pathlib import Path

import exp1_physics_solvers
import exp2_compiled_mdps
import exp3_sensors_rendering
import exp4_rl_algorithms
import exp5_asteroid_microgravity
import exp6_cosmology_nbody_warp
import generate_report

EXPERIMENTS = [
    ("exp1", exp1_physics_solvers.run),
    ("exp2", exp2_compiled_mdps.run),
    ("exp3", exp3_sensors_rendering.run),
    ("exp4", exp4_rl_algorithms.run),
    ("exp5", exp5_asteroid_microgravity.run),
    ("exp6", exp6_cosmology_nbody_warp.run),
]


def main() -> None:
    p = argparse.ArgumentParser(description="Run IsaacLab v3.1.0 experiment suite")
    p.add_argument("--dry-run", action="store_true", help="Run synthetic dry-run without GPU/IsaacLab")
    p.add_argument("--isaaclab-dir", type=Path, default=None, help="Path to cloned IsaacLab v3.1.0 repo")
    p.add_argument("--only", nargs="*", default=None, help="Subset of experiment IDs (e.g. exp1 exp5)")
    args = p.parse_args()

    if args.isaaclab_dir is not None and not args.isaaclab_dir.is_dir():
        raise SystemExit(
            f"Error: --isaaclab-dir '{args.isaaclab_dir}' does not exist or is not a directory.\n"
            "Clone IsaacLab v3.1.0 first or run with --dry-run."
        )

    selected = set(args.only) if args.only else {eid for eid, _ in EXPERIMENTS}
    for eid, fn in EXPERIMENTS:
        if eid in selected:
            out = fn(dry_run=args.dry_run, isaaclab_dir=args.isaaclab_dir)
            print(f"[{eid}] wrote {out}")

    report_path = generate_report.build_report()
    print(f"[report] wrote {report_path}")


if __name__ == "__main__":
    main()
