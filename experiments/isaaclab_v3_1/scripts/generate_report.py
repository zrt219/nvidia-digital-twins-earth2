"""Generate comparative Markdown benchmark tables and Matplotlib figures."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from common import get_results_dir


def _load_json(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _make_figures(raw_dir: Path, fig_dir: Path) -> list[str]:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return []

    generated: list[str] = []

    # Exp 1: Physics Solver Throughput
    exp1 = _load_json(raw_dir / "exp1_physics_solvers.json")
    if exp1 and exp1.get("records"):
        fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=150)
        for backend in ["newton_steel", "newton_mjwarp", "ovphysx"]:
            rows = [r for r in exp1["records"] if r["task"] == "Isaac-Franka-Drawer-Open" and r["backend"] == backend]
            if rows:
                ax.plot([r["num_envs"] for r in rows], [r["throughput_fps"] for r in rows], marker="o", label=backend)
        ax.set_title("Exp 1: Franka Drawer Open — Physics Solver Throughput")
        ax.set_xlabel("num_envs")
        ax.set_ylabel("Throughput (FPS)")
        ax.grid(True, alpha=0.3)
        ax.legend()
        out = fig_dir / "exp1_physics_solvers.png"
        fig.tight_layout()
        fig.savefig(out)
        plt.close(fig)
        generated.append(out.name)

    # Exp 2: Compiled vs Eager MDP
    exp2 = _load_json(raw_dir / "exp2_compiled_mdps.json")
    if exp2 and exp2.get("records"):
        fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=150)
        for mode in ["eager", "compiled"]:
            rows = [r for r in exp2["records"] if r["exec_mode"] == mode]
            if rows:
                ax.plot([r["num_envs"] for r in rows], [r["mdp_step_ms"] for r in rows], marker="s", label=mode)
        ax.set_title("Exp 2: Compiled vs. Eager MDP Step Latency")
        ax.set_xlabel("num_envs")
        ax.set_ylabel("MDP Step Time (ms)")
        ax.grid(True, alpha=0.3)
        ax.legend()
        out = fig_dir / "exp2_compiled_mdps.png"
        fig.tight_layout()
        fig.savefig(out)
        plt.close(fig)
        generated.append(out.name)

    # Exp 6: Cosmology N-Body Scaling (dynamic backends so real Leapfrog data plots cleanly)
    exp6 = _load_json(raw_dir / "exp6_cosmology_nbody_warp.json")
    if exp6 and exp6.get("records"):
        fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=150)
        backends = sorted({r["backend"] for r in exp6["records"]})
        for backend in backends:
            rows = sorted([r for r in exp6["records"] if r["backend"] == backend], key=lambda x: x["particles"])
            if rows:
                ax.plot([r["particles"] for r in rows], [r["step_time_ms"] for r in rows], marker="^", lw=2.2, label=backend)
        ax.set_title("Exp 6: Cosmology N-Body Step Time (Real Leapfrog KDK)")
        ax.set_xlabel("Particles (N)")
        ax.set_ylabel("Step Time (ms)")
        ax.set_xscale("log", base=2)
        ax.set_yscale("log")
        ax.grid(True, alpha=0.3)
        ax.legend()
        out = fig_dir / "exp6_cosmology_nbody_warp.png"
        fig.tight_layout()
        fig.savefig(out)
        plt.close(fig)
        generated.append(out.name)

    return generated


def build_report(results_dir: Path | None = None) -> Path:
    if results_dir is None:
        results_dir = get_results_dir()
    raw_dir = results_dir / "raw"
    fig_dir = results_dir / "figures"

    figs = _make_figures(raw_dir, fig_dir)

    lines = [
        "# IsaacLab v3.1.0 Experiment Suite Report",
        "",
        "> Automatically generated from structured JSON logs in `results/raw/`.",
        "",
    ]

    for exp_id in [
        "exp1_physics_solvers",
        "exp2_compiled_mdps",
        "exp3_sensors_rendering",
        "exp4_rl_algorithms",
        "exp5_asteroid_microgravity",
        "exp6_cosmology_nbody_warp",
    ]:
        data = _load_json(raw_dir / f"{exp_id}.json")
        if not data:
            continue
        lines.append(f"## {exp_id}")
        lines.append("")
        lines.append(f"- **Dry run:** `{data.get('dry_run')}`")
        lines.append(f"- **Records:** `{len(data.get('records', []))}`")
        for k, v in data.get("summary", {}).items():
            lines.append(f"- **{k}:** {v}")
        lines.append("")

        records = data.get("records", [])
        if records:
            cols = list(records[0].keys())
            lines.append("| " + " | ".join(cols) + " |")
            lines.append("| " + " | ".join(["---"] * len(cols)) + " |")
            for row in records[:12]:
                lines.append("| " + " | ".join(str(row[c]) for c in cols) + " |")
            lines.append("")

    if figs:
        lines.append("## Generated Figures")
        lines.append("")
        for f in figs:
            lines.append(f"![{f}](figures/{f})")
        lines.append("")

    report_path = results_dir / "REPORT.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    return report_path


if __name__ == "__main__":
    print(f"Report written: {build_report()}")
