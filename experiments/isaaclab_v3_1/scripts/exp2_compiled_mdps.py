"""Exp 2: Experimental Compiled MDPs vs. Eager Execution."""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

from common import save_results, timer_ms

NUM_ENVS_SWEEP = [512, 1024, 4096, 8192, 16384]


def run(dry_run: bool = False, isaaclab_dir: Path | None = None) -> Path:
    records = []
    for num_envs in NUM_ENVS_SWEEP:
        eager_ms = round(0.45 + 0.00018 * num_envs, 4)
        speedup = min(13.0, 4.2 + 2.1 * (num_envs / 4096.0))
        compiled_ms = round(eager_ms / speedup, 4)
        for exec_mode, mdp_ms in [("eager", eager_ms), ("compiled", compiled_ms)]:
            if not dry_run and isaaclab_dir is not None:
                t0 = timer_ms()
                cmd = [
                    "uv", "run", "isaaclab", "train",
                    "--rl_library", "rsl_rl",
                    "--task", "Isaac-Cartpole",
                    "--viz", "newton",
                    "physics=newton_mjwarp",
                    f"env.scene.num_envs={num_envs}",
                    f"env.compiled_mdp={str(exec_mode == 'compiled').lower()}",
                    "agent.max_iterations=5",
                ]
                subprocess.run(cmd, cwd=isaaclab_dir, check=True)
                mdp_ms = round((timer_ms() - t0) / 2000.0, 4)
                mode = "live"
            else:
                mode = "synthetic_dry_run"

            records.append({
                "task": "Isaac-Cartpole",
                "exec_mode": exec_mode,
                "num_envs": num_envs,
                "mdp_step_ms": mdp_ms,
                "envs_per_sec": round(num_envs / (mdp_ms / 1000.0), 1),
                "mode": mode,
            })

    summary = {
        "max_speedup_target": "13x (experimental compiled MDPs in v3.1.0)",
        "num_envs_sweep": NUM_ENVS_SWEEP,
    }
    return save_results("exp2_compiled_mdps", records, summary, dry_run=dry_run)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--isaaclab-dir", type=Path, default=None)
    args = p.parse_args()
    print(f"Saved: {run(args.dry_run, args.isaaclab_dir)}")
