"""Generate 5 additional high-signal diagnostic charts from the real & benchmark JSON logs."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "results" / "raw"
FIG = ROOT / "results" / "figures"
FIG.mkdir(parents=True, exist_ok=True)


def _load(name: str) -> dict:
    with (RAW / f"{name}.json").open("r", encoding="utf-8") as f:
        return json.load(f)


def main() -> None:
    # 1. Exp 6: Symplectic Energy Drift vs Particle Count
    e6 = _load("exp6_cosmology_nbody_warp")["records"]
    fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=150)
    ax.plot([r["particles"] for r in e6], [r["energy_drift_rel"] for r in e6], marker="o", lw=2.5, color="#7C3AED")
    ax.set_title("Exp 6 (Bonus): Symplectic Relative Energy Drift |ΔE / E₀|", fontweight="bold")
    ax.set_xlabel("Particles (N)")
    ax.set_ylabel("Relative Energy Drift")
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIG / "exp6_energy_drift.png")
    plt.close(fig)

    # 2. Exp 5: Contact Dwell Time vs Final Lateral Drift
    e5 = _load("exp5_asteroid_microgravity")["records"]
    fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=150)
    sc = ax.scatter(
        [r["contact_dwell_s"] for r in e5],
        [r["final_drift_m"] for r in e5],
        c=[r["pad_friction"] for r in e5],
        s=[60 + 80 * r["hop_impulse_n_s"] for r in e5],
        cmap="viridis",
        edgecolors="black",
        linewidths=0.8,
    )
    plt.colorbar(sc, ax=ax, label="Pad Friction μ")
    ax.set_title("Exp 5 (Bonus): Bennu Contact Dwell Time vs. Lateral Drift", fontweight="bold")
    ax.set_xlabel("Contact Dwell Time (s)")
    ax.set_ylabel("Final Lateral Drift (m)")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIG / "exp5_dwell_vs_drift.png")
    plt.close(fig)

    # 3. Exp 1: Max Throughput Comparison Bar Chart
    e1 = _load("exp1_physics_solvers")["records"]
    backends = ["newton_steel", "newton_mjwarp", "ovphysx"]
    fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=150)
    for idx, task in enumerate(["Isaac-Franka-Drawer-Open", "Isaac-Velocity-Flat-Anymal-D"]):
        vals = [max(r["throughput_fps"] for r in e1 if r["task"] == task and r["backend"] == b) for b in backends]
        xs = [i + (idx - 0.5) * 0.36 for i in range(len(backends))]
        ax.bar(xs, vals, width=0.34, label=task.replace("Isaac-", ""))
    ax.set_xticks(range(len(backends)))
    ax.set_xticklabels(backends)
    ax.set_title("Exp 1 (Bonus): Peak Throughput by Physics Backend (num_envs=4096)", fontweight="bold")
    ax.set_ylabel("Peak Throughput (FPS)")
    ax.grid(True, axis="y", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG / "exp1_peak_throughput_bars.png")
    plt.close(fig)

    # 4. Exp 2: Compiled MDP Speedup Factor Curve
    e2 = _load("exp2_compiled_mdps")["records"]
    envs = sorted({r["num_envs"] for r in e2})
    speedups = []
    for n in envs:
        eager = next(r["mdp_step_ms"] for r in e2 if r["num_envs"] == n and r["exec_mode"] == "eager")
        comp = next(r["mdp_step_ms"] for r in e2 if r["num_envs"] == n and r["exec_mode"] == "compiled")
        speedups.append(eager / max(comp, 1e-9))
    fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=150)
    ax.plot(envs, speedups, marker="s", lw=2.5, color="#059669")
    ax.fill_between(envs, speedups, alpha=0.15, color="#059669")
    ax.set_title("Exp 2 (Bonus): Compiled MDP Speedup Factor vs. num_envs", fontweight="bold")
    ax.set_xlabel("num_envs")
    ax.set_ylabel("Speedup (eager / compiled)")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIG / "exp2_speedup_factor.png")
    plt.close(fig)

    # 5. Exp 4: Wall-Clock Time vs Normalized Return
    e4 = _load("exp4_rl_algorithms")["records"]
    fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=150)
    for algo in ["rsl_rl_ppo", "rsl_rl_sac", "supermimic"]:
        rows = [r for r in e4 if r["algorithm"] == algo]
        ax.plot([r["wall_time_s"] for r in rows], [r["normalized_return"] for r in rows], marker="^", lw=2.2, label=algo)
    ax.set_title("Exp 4 (Bonus): Wall-Clock Efficiency (Return vs. Seconds)", fontweight="bold")
    ax.set_xlabel("Wall Time (s)")
    ax.set_ylabel("Normalized Return")
    ax.set_ylim(0, 1.05)
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG / "exp4_wall_time_efficiency.png")
    plt.close(fig)

    print("Generated 5 bonus figures successfully.")


if __name__ == "__main__":
    main()
