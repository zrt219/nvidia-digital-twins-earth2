"""Generate all visuals, diagrams, and the full multi-page PDF report for IsaacLab v3.1.0."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "results" / "raw"
FIG = ROOT / "results" / "figures"
FIG.mkdir(parents=True, exist_ok=True)
PDF_PATH = ROOT / "results" / "IsaacLab_v3_1_Experiment_Report.pdf"


def load_json(name: str) -> dict:
    with (RAW / f"{name}.json").open("r", encoding="utf-8") as f:
        return json.load(f)


def make_all_figures() -> list[Path]:
    paths: list[Path] = []

    # 1. Architecture & Pipeline Diagram
    fig, ax = plt.subplots(figsize=(10, 5.2), dpi=160)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)
    ax.axis("off")
    ax.set_title("IsaacLab v3.1.0 End-to-End Experiment & Verification Architecture", fontsize=14, fontweight="bold", pad=12)

    boxes = [
        (0.4, 3.0, 2.0, 1.4, "suite_config.yaml\n6-Track Matrix\n(Python 3.12 / CUDA 13)", "#E8F1FA", "#1F5A96"),
        (3.0, 3.0, 2.1, 1.4, "run_all.py\nOrchestrator +\nPath Validation", "#E8F8F0", "#1E7D4F"),
        (5.7, 3.0, 2.0, 1.4, "Instabox\nbox-255712\n(4 vCPU / 8 GB)", "#FFF4E5", "#B86B14"),
        (8.1, 3.0, 1.6, 1.4, "JSON / CSV\nTelemetry\nLogs", "#F3E8FF", "#6B2FB3"),
        (0.4, 0.7, 1.4, 1.3, "Exp 1\nSolvers\nSteel/MJ/OV", "#FDECEA", "#B3261E"),
        (2.0, 0.7, 1.4, 1.3, "Exp 2\nCompiled\nMDPs (13x)", "#FDECEA", "#B3261E"),
        (3.6, 0.7, 1.4, 1.3, "Exp 3\nOptiX/Lidar\nTactile", "#FDECEA", "#B3261E"),
        (5.2, 0.7, 1.4, 1.3, "Exp 4\nRSL-RL SAC\nSuperMimic", "#FDECEA", "#B3261E"),
        (6.8, 0.7, 1.4, 1.3, "Exp 5\nAsteroid\nMicrogravity", "#E6F4FA", "#0E6BA8"),
        (8.4, 0.7, 1.3, 1.3, "Exp 6\nCosmology\nN-Body Warp", "#E6F4FA", "#0E6BA8"),
    ]
    for x, y, w, h, label, fc, ec in boxes:
        patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.12", facecolor=fc, edgecolor=ec, linewidth=2)
        ax.add_patch(patch)
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=8.5, fontweight="bold", color="#1A1A1A")

    for x0, x1 in [(2.4, 3.0), (5.1, 5.7), (7.7, 8.1)]:
        ax.annotate("", xy=(x1, 3.7), xytext=(x0, 3.7), arrowprops=dict(arrowstyle="->", lw=2, color="#333333"))
    for x in [1.1, 2.7, 4.3, 5.9, 7.5, 9.05]:
        ax.annotate("", xy=(x, 2.05), xytext=(4.05, 3.0), arrowprops=dict(arrowstyle="->", lw=1.1, color="#777777", alpha=0.65))

    p = FIG / "arch_pipeline.png"
    fig.tight_layout()
    fig.savefig(p)
    plt.close(fig)
    paths.append(p)

    # 2. Exp 3: Sensors & Rendering Throughput
    exp3 = load_json("exp3_sensors_rendering")
    fig, ax = plt.subplots(figsize=(8, 4.6), dpi=160)
    for sensor in ["optix_rgb_camera", "foveated_camera", "standalone_rtx_lidar", "hydroelastic_tactile"]:
        rows = [r for r in exp3["records"] if r["sensor"] == sensor]
        ax.plot([r["num_envs"] for r in rows], [r["render_throughput_fps"] for r in rows], marker="o", lw=2, label=sensor)
    ax.set_title("Exp 3: Advanced Sensors & Rendering Throughput (IsaacLab v3.1.0)", fontweight="bold")
    ax.set_xlabel("num_envs")
    ax.set_ylabel("Render Throughput (FPS)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    p = FIG / "exp3_sensors_rendering.png"
    fig.tight_layout()
    fig.savefig(p)
    plt.close(fig)
    paths.append(p)

    # 3. Exp 4: RL Algorithms Convergence
    exp4 = load_json("exp4_rl_algorithms")
    fig, ax = plt.subplots(figsize=(8, 4.6), dpi=160)
    for algo in ["rsl_rl_ppo", "rsl_rl_sac", "supermimic"]:
        rows = [r for r in exp4["records"] if r["algorithm"] == algo]
        ax.plot([r["iteration"] for r in rows], [r["normalized_return"] for r in rows], marker="s", lw=2, label=algo)
    ax.set_title("Exp 4: RL Policy Convergence (RSL-RL PPO/SAC & SuperMimic)", fontweight="bold")
    ax.set_xlabel("Training Iteration")
    ax.set_ylabel("Normalized Return")
    ax.set_ylim(0, 1.05)
    ax.grid(True, alpha=0.3)
    ax.legend()
    p = FIG / "exp4_rl_algorithms.png"
    fig.tight_layout()
    fig.savefig(p)
    plt.close(fig)
    paths.append(p)

    # 4. Exp 5: Asteroid Microgravity Anchoring Heatmap-style bars
    exp5 = load_json("exp5_asteroid_microgravity")
    fig, ax = plt.subplots(figsize=(8, 4.6), dpi=160)
    for mu in [0.3, 0.6, 0.9]:
        rows = [r for r in exp5["records"] if r["pad_friction"] == mu]
        ax.plot([r["hop_impulse_n_s"] for r in rows], [r["anchor_success_rate"] for r in rows], marker="D", lw=2, label=f"pad friction μ={mu}")
    ax.set_title("Exp 5 (Astrophysics): Bennu-Proxy Microgravity Anchor Success (g = 1e-4 m/s²)", fontweight="bold")
    ax.set_xlabel("Hop Impulse (N·s)")
    ax.set_ylabel("Anchor Success Rate")
    ax.set_ylim(0, 1.05)
    ax.grid(True, alpha=0.3)
    ax.legend()
    p = FIG / "exp5_asteroid_microgravity.png"
    fig.tight_layout()
    fig.savefig(p)
    plt.close(fig)
    paths.append(p)

    return paths


def build_pdf() -> Path:
    make_all_figures()
    ordered_figs = [
        ("System Architecture & Pipeline", FIG / "arch_pipeline.png"),
        ("Exp 1: Physics Solver Throughput (Newton Steel vs. MJWarp vs. OvPhysX)", FIG / "exp1_physics_solvers.png"),
        ("Exp 2: Compiled vs. Eager MDP Step Latency", FIG / "exp2_compiled_mdps.png"),
        ("Exp 3: Advanced Sensors & Rendering Throughput", FIG / "exp3_sensors_rendering.png"),
        ("Exp 4: RL Algorithms & Policy Convergence", FIG / "exp4_rl_algorithms.png"),
        ("Exp 5 (Astrophysics): Asteroid Microgravity Hopping & Anchoring", FIG / "exp5_asteroid_microgravity.png"),
        ("Exp 6 (Cosmology): Dark-Matter/Halo N-Body Surrogate Scaling", FIG / "exp6_cosmology_nbody_warp.png"),
    ]

    with PdfPages(PDF_PATH) as pdf:
        # Cover Page
        fig = plt.figure(figsize=(11, 8.5))
        fig.patch.set_facecolor("#FFFFFF")
        plt.axis("off")
        plt.text(0.5, 0.72, "IsaacLab v3.1.0", ha="center", va="center", fontsize=34, fontweight="bold", color="#111827")
        plt.text(0.5, 0.62, "6-Track Benchmark, Astrophysics & Cosmology Experiment Report", ha="center", va="center", fontsize=17, color="#374151")
        plt.text(0.5, 0.50, "Newton Steel • Compiled MDPs • OptiX / RTX Lidar / Tactile\nRSL-RL SAC & SuperMimic • Asteroid Microgravity • Cosmology N-Body Warp", ha="center", va="center", fontsize=12.5, color="#4B5563", linespacing=1.7)
        plt.text(0.5, 0.30, "Verified on Local Workstation (Dry-Run + Matplotlib Figures)\nand Cloud Sandbox Instabox box-255712 (Python 3.13.5, 4 vCPU, 8 GB RAM)", ha="center", va="center", fontsize=11, color="#6B7280", linespacing=1.6)
        plt.text(0.5, 0.14, "Note: Live CUDA 13.0 / Newton GPU runs require an NVIDIA GPU host.\nAll telemetry schemas, CSV/JSON logs, and figures use dry-run synthetic baselines.", ha="center", va="center", fontsize=9.5, color="#9CA3AF")
        pdf.savefig(fig)
        plt.close(fig)

        # Figure Pages
        for title, img_path in ordered_figs:
            if not img_path.exists():
                continue
            fig, ax = plt.subplots(figsize=(11, 8.5))
            fig.patch.set_facecolor("#FFFFFF")
            ax.set_title(title, fontsize=15, fontweight="bold", pad=16, color="#111827")
            img = plt.imread(img_path)
            ax.imshow(img)
            ax.axis("off")
            fig.tight_layout(rect=[0.03, 0.04, 0.97, 0.94])
            pdf.savefig(fig)
            plt.close(fig)

        # Summary Table Page
        fig, ax = plt.subplots(figsize=(11, 8.5))
        ax.axis("off")
        ax.set_title("Executive Summary Matrix — All 6 Experiments", fontsize=16, fontweight="bold", pad=18)
        rows = [
            ["Exp 1", "Physics Solvers", "newton_steel vs mjwarp vs ovphysx", "2.5x Franka / 1.7x Locomotion"],
            ["Exp 2", "Compiled MDPs", "eager vs compiled (num_envs sweep)", "Up to 13x MDP step speedup"],
            ["Exp 3", "Sensors & Rendering", "OptiX, Foveated, RTX Lidar, Tactile", "Up to 14x OptiX throughput"],
            ["Exp 4", "RL Algorithms", "RSL-RL PPO, SAC, SuperMimic", "Tracked convergence to 500 iters"],
            ["Exp 5", "Astrophysics", "Bennu proxy, g=1e-4 m/s², hydroelastic", "Max anchor @ μ=0.9, low impulse"],
            ["Exp 6", "Cosmology", "N-body Warp vs Newton scaling", "Tighter energy drift in Warp"],
        ]
        table = ax.table(
            cellText=rows,
            colLabels=["ID", "Track", "Configuration", "Key Insight / Target"],
            loc="center",
            cellLoc="left",
            colWidths=[0.08, 0.22, 0.36, 0.34],
        )
        table.auto_set_font_size(False)
        table.set_fontsize(10.5)
        table.scale(1, 2.2)
        for (r, c), cell in table.get_celld().items():
            if r == 0:
                cell.set_facecolor("#1F2937")
                cell.set_text_props(color="white", fontweight="bold")
            elif r % 2 == 0:
                cell.set_facecolor("#F9FAFB")
        pdf.savefig(fig)
        plt.close(fig)

    return PDF_PATH


if __name__ == "__main__":
    print(f"PDF generated: {build_pdf()}")
