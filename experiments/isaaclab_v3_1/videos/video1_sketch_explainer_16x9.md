# Video 1: UMATTR Sketch-Style Whiteboard Explainer (16:9)

- **Title:** *Inside IsaacLab v3.1.0: From Newton Steel to Cosmology N-Body*
- **Format:** 16:9 widescreen (`1920x1080`), 30fps, ~75s
- **Visual Style (`umattr-sketch-style`):** Pure white `#FFFFFF` canvas, bold black marker outlines (`4px`), animated flat color fills (`#1F5A96`, `#E04F3E`, `#2A9D8F`, `#F4A261`), hand-drawn arrows, zero gradients or 3D clutter.

## Shot List & Voiceover

1. **0:00–0:08 | Hook:** Sketch of a robot arm drawing a lightning bolt next to `"IsaacLab v3.1.0"`.
   - *VO:* "IsaacLab v3.1.0 isn't a minor patch—it rewrites physics speed, rendering, and what you can simulate."
2. **0:08–0:20 | Exp 1 (Physics Solvers):** Three hand-drawn racing bars: `newton_steel`, `newton_mjwarp`, `ovphysx`.
   - *VO:* "In Experiment 1, we benchmarked Newton Steel against MJWarp and OvPhysX—targeting up to 2.5× Franka throughput."
3. **0:20–0:32 | Exp 2 (Compiled MDPs):** Eager loop spaghetti arrow vs. one straight compiled arrow labeled `13x`.
   - *VO:* "Experiment 2 replaces eager MDP overhead with compiled execution across up to 16,384 parallel environments."
4. **0:32–0:44 | Exp 3 & 4 (Sensors + RL):** Marker icons for OptiX Camera, Foveated Eye, RTX Lidar, Tactile Pad + PPO/SAC/SuperMimic curves.
   - *VO:* "Then we profiled OptiX cameras, foveated vision, standalone RTX lidar, tactile pads, and RSL-RL SAC."
5. **0:44–0:58 | Exp 5 (Astrophysics):** Doodle of a lander hopping softly onto asteroid Bennu (`g = 1e-4 m/s²`) with tactile pads.
   - *VO:* "For astrophysics: asteroid microgravity hopping with hydroelastic tactile pads to maximize anchor dwell time."
6. **0:58–1:10 | Exp 6 (Cosmology):** Spiral dark-matter halo particles swirling in a Warp kernel grid.
   - *VO:* "For cosmology: scaling dark-matter N-body surrogates in NVIDIA Warp against Newton's solver."
7. **1:10–1:15 | Close:** Checkmark on `Instabox box-255712` + `feat/isaaclab-v3.1-experiments`.
   - *VO:* "Full harness, PDF report, and figures verified and pushed to GitHub."
