# IsaacLab v3.1.0 Experiment Suite

Comprehensive **6-track benchmark, astrophysics, and cosmology research harness** targeting **Isaac Lab v3.1.0** (`release/3.1.0`, Python 3.12, PyTorch 2.11 + CUDA 13.0, NVIDIA Warp 1.20.1, Newton 1.9.0).

> **Full PDF Report:** [IsaacLab_v3_1_Experiment_Report.pdf](results/IsaacLab_v3_1_Experiment_Report.pdf) (9 pages — cover, architecture diagram, all 6 experiment figures, executive summary matrix)

---

## Explainer Videos (with Voiceover & Subtitles)

| Video | Format | Preview & Download | Subtitles |
|-------|--------|--------------------|-----------|
| **Video 1: UMATTR Sketch-Style Whiteboard Explainer** | 16:9 (`1280×720`, 64.1s) | [![Video 1 Preview](results/figures/video1_thumb.png)](videos/video1_sketch_explainer_16x9.mp4) <br> [Play / Download MP4](videos/video1_sketch_explainer_16x9.mp4) | [video1_sketch_explainer_16x9.srt](videos/video1_sketch_explainer_16x9.srt) |
| **Video 2: Technical Benchmark Motion Reel** | 9:16 (`720×1280`, 29.6s) | [![Video 2 Preview](results/figures/video2_thumb.png)](videos/video2_benchmark_reel_9x16.mp4) <br> [Play / Download MP4](videos/video2_benchmark_reel_9x16.mp4) | [video2_benchmark_reel_9x16.srt](videos/video2_benchmark_reel_9x16.srt) |

Both videos include offline **Windows SAPI TTS voiceover**, a subtle **ambient synth bed**, **burned-in captions**, and synced **`.srt` subtitle files**.

---

## System Architecture

![IsaacLab v3.1.0 Architecture Pipeline](results/figures/arch_pipeline.png)

---

## Experiment Matrix & Visual Results

| ID | Track | Focus |
|----|-------|-------|
| `exp1` | Physics Solvers | `newton_steel` vs. `newton_mjwarp` vs. `ovphysx` throughput, step latency, and training speed |
| `exp2` | Compiled MDPs | Experimental compiled MDPs vs. eager execution across `num_envs` |
| `exp3` | Sensors & Rendering | Newton OptiX cameras, foveated cameras, standalone RTX lidar, hydroelastic tactile sensing |
| `exp4` | RL Algorithms | RSL-RL PPO, RSL-RL SAC, and SuperMimic on locomotion/manipulation tasks |
| `exp5` | Astrophysics | Asteroid microgravity hopping/anchoring with hydroelastic tactile pads (`newton_steel`) |
| `exp6` | Cosmology | Dark-matter/halo N-body surrogate benchmark: Warp kernel vs. Newton solver scaling |

### Exp 1 — Physics Solver Throughput
![Exp 1 Physics Solvers](results/figures/exp1_physics_solvers.png)

### Exp 2 — Compiled vs. Eager MDP Latency
![Exp 2 Compiled MDPs](results/figures/exp2_compiled_mdps.png)

### Exp 3 — Advanced Sensors & Rendering
![Exp 3 Sensors and Rendering](results/figures/exp3_sensors_rendering.png)

### Exp 4 — RL Algorithms & Convergence
![Exp 4 RL Algorithms](results/figures/exp4_rl_algorithms.png)

### Exp 5 (Astrophysics) — Bennu-Proxy Microgravity Anchoring
![Exp 5 Asteroid Microgravity](results/figures/exp5_asteroid_microgravity.png)

### Exp 6 (Cosmology) — Dark-Matter/Halo N-Body Warp Scaling
![Exp 6 Cosmology N-Body Warp](results/figures/exp6_cosmology_nbody_warp.png)

---

## Cloud & Local Verification

- Verified locally via `python experiments/isaaclab_v3_1/scripts/run_all.py --dry-run` (all 6 experiments + CSV/JSON logs + `REPORT.md` + 7 PNG figures + 9-page PDF report).
- Verified inside **Instabox `box-255712`** (`4 vCPU`, `8 GB RAM`, `Python 3.13.5`, exit code `0`).

### Running on a GPU Host

```bash
git clone --branch v3.1.0 --depth 1 https://github.com/isaac-sim/IsaacLab.git
python experiments/isaaclab_v3_1/scripts/run_all.py --isaaclab-dir /path/to/IsaacLab
```

### Rebuilding PDF & Videos

```bash
python experiments/isaaclab_v3_1/scripts/build_pdf_report.py
python experiments/isaaclab_v3_1/scripts/add_audio_and_subtitles.py
```
