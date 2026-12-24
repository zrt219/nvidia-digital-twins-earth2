# IsaacLab v3.1.0 Experiment Suite

Comprehensive 6-track benchmark and astrophysics/cosmology research harness targeting **Isaac Lab v3.1.0** (`release/3.1.0`, Python 3.12, PyTorch 2.11 + CUDA 13.0, NVIDIA Warp 1.20.1, Newton 1.9.0).

## Experiment Matrix

| ID | Track | Focus |
|----|-------|-------|
| `exp1` | Physics Solvers | `newton_steel` vs. `newton_mjwarp` vs. `ovphysx` throughput, step latency, and training speed |
| `exp2` | Compiled MDPs | Experimental compiled MDPs vs. eager execution across `num_envs` |
| `exp3` | Sensors & Rendering | Newton OptiX cameras, foveated cameras, standalone RTX lidar, hydroelastic tactile sensing |
| `exp4` | RL Algorithms | RSL-RL SAC and SuperMimic on locomotion/manipulation tasks |
| `exp5` | Astrophysics | Asteroid microgravity hopping/anchoring with hydroelastic tactile pads (`newton_steel`) |
| `exp6` | Cosmology | Dark-matter/halo N-body surrogate benchmark: Warp kernel vs. Newton solver scaling |

## Instabox / Cloud GPU Setup

```bash
# 1. Clone IsaacLab v3.1.0
git clone --branch v3.1.0 --depth 1 https://github.com/isaac-sim/IsaacLab.git
cd IsaacLab

# 2. Verify Newton workflow with uv
uv run isaaclab train --rl_library rsl_rl --task Isaac-Cartpole --viz newton physics=newton_mjwarp

# 3. Run standalone PhysX + RTX rendering (optional)
uv run --extra ov isaaclab train --rl_library rsl_rl --task Isaac-Cartpole-Camera --viz newton physics=ovphysx renderer=ovrtx presets=rgb
```

## Running the Harness

```bash
# Dry-run verification (no GPU or IsaacLab install required)
python experiments/isaaclab_v3_1/scripts/run_all.py --dry-run

# Live execution on Instabox GPU box
python experiments/isaaclab_v3_1/scripts/run_all.py --isaaclab-dir /path/to/IsaacLab
```

Outputs are written to `experiments/isaaclab_v3_1/results/`:
- `raw/<exp_id>.json` and `raw/<exp_id>.csv`
- `figures/<exp_id>_*.png`
- `REPORT.md`
