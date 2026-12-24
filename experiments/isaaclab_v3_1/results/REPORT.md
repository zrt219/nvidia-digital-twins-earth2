# IsaacLab v3.1.0 Experiment Suite Report

> Automatically generated from structured JSON logs in `results/raw/`.

## exp1_physics_solvers

- **Dry run:** `True`
- **Records:** `24`
- **best_backend:** newton_steel
- **tasks_tested:** ['Isaac-Franka-Drawer-Open', 'Isaac-Velocity-Flat-Anymal-D']
- **backends_tested:** ['newton_steel', 'newton_mjwarp', 'ovphysx']
- **note:** Dry-run mirrors IsaacLab v3.1.0 release speedup ratios (2.5x Franka, 1.7x Locomotion).

| task | backend | num_envs | throughput_fps | step_latency_ms | mode |
| --- | --- | --- | --- | --- | --- |
| Isaac-Franka-Drawer-Open | newton_steel | 512 | 45000.0 | 11.378 | synthetic_dry_run |
| Isaac-Franka-Drawer-Open | newton_steel | 1024 | 74123.2 | 13.815 | synthetic_dry_run |
| Isaac-Franka-Drawer-Open | newton_steel | 2048 | 122094.4 | 16.774 | synthetic_dry_run |
| Isaac-Franka-Drawer-Open | newton_steel | 4096 | 201111.7 | 20.367 | synthetic_dry_run |
| Isaac-Franka-Drawer-Open | newton_mjwarp | 512 | 18000.0 | 28.444 | synthetic_dry_run |
| Isaac-Franka-Drawer-Open | newton_mjwarp | 1024 | 29649.3 | 34.537 | synthetic_dry_run |
| Isaac-Franka-Drawer-Open | newton_mjwarp | 2048 | 48837.8 | 41.935 | synthetic_dry_run |
| Isaac-Franka-Drawer-Open | newton_mjwarp | 4096 | 80444.7 | 50.917 | synthetic_dry_run |
| Isaac-Franka-Drawer-Open | ovphysx | 512 | 24300.0 | 21.07 | synthetic_dry_run |
| Isaac-Franka-Drawer-Open | ovphysx | 1024 | 40026.5 | 25.583 | synthetic_dry_run |
| Isaac-Franka-Drawer-Open | ovphysx | 2048 | 65931.0 | 31.063 | synthetic_dry_run |
| Isaac-Franka-Drawer-Open | ovphysx | 4096 | 108600.3 | 37.716 | synthetic_dry_run |

## exp2_compiled_mdps

- **Dry run:** `True`
- **Records:** `10`
- **max_speedup_target:** 13x (experimental compiled MDPs in v3.1.0)
- **num_envs_sweep:** [512, 1024, 4096, 8192, 16384]

| task | exec_mode | num_envs | mdp_step_ms | envs_per_sec | mode |
| --- | --- | --- | --- | --- | --- |
| Isaac-Cartpole | eager | 512 | 0.5422 | 944301.0 | synthetic_dry_run |
| Isaac-Cartpole | compiled | 512 | 0.1215 | 4213991.8 | synthetic_dry_run |
| Isaac-Cartpole | eager | 1024 | 0.6343 | 1614378.1 | synthetic_dry_run |
| Isaac-Cartpole | compiled | 1024 | 0.1342 | 7630402.4 | synthetic_dry_run |
| Isaac-Cartpole | eager | 4096 | 1.1873 | 3449844.2 | synthetic_dry_run |
| Isaac-Cartpole | compiled | 4096 | 0.1885 | 21729443.0 | synthetic_dry_run |
| Isaac-Cartpole | eager | 8192 | 1.9246 | 4256468.9 | synthetic_dry_run |
| Isaac-Cartpole | compiled | 8192 | 0.2291 | 35757311.2 | synthetic_dry_run |
| Isaac-Cartpole | eager | 16384 | 3.3991 | 4820099.4 | synthetic_dry_run |
| Isaac-Cartpole | compiled | 16384 | 0.2698 | 60726464.0 | synthetic_dry_run |

## exp3_sensors_rendering

- **Dry run:** `True`
- **Records:** `16`
- **sensors_tested:** ['optix_rgb_camera', 'foveated_camera', 'standalone_rtx_lidar', 'hydroelastic_tactile']
- **highlight:** Newton OptiX camera rendering achieves up to 14x higher throughput in v3.1.0.

| sensor | num_envs | render_throughput_fps | speedup_vs_legacy_kit | frame_latency_ms | mode |
| --- | --- | --- | --- | --- | --- |
| optix_rgb_camera | 64 | 6200.0 | 14.0 | 10.323 | synthetic_dry_run |
| optix_rgb_camera | 256 | 15266.2 | 14.0 | 16.769 | synthetic_dry_run |
| optix_rgb_camera | 512 | 23955.2 | 14.0 | 21.373 | synthetic_dry_run |
| optix_rgb_camera | 1024 | 37589.8 | 14.0 | 27.241 | synthetic_dry_run |
| foveated_camera | 64 | 8100.0 | 18.5 | 7.901 | synthetic_dry_run |
| foveated_camera | 256 | 19944.5 | 18.5 | 12.836 | synthetic_dry_run |
| foveated_camera | 512 | 31296.3 | 18.5 | 16.36 | synthetic_dry_run |
| foveated_camera | 1024 | 49109.2 | 18.5 | 20.851 | synthetic_dry_run |
| standalone_rtx_lidar | 64 | 9400.0 | 10.2 | 6.809 | synthetic_dry_run |
| standalone_rtx_lidar | 256 | 23145.5 | 10.2 | 11.06 | synthetic_dry_run |
| standalone_rtx_lidar | 512 | 36319.2 | 10.2 | 14.097 | synthetic_dry_run |
| standalone_rtx_lidar | 1024 | 56990.9 | 10.2 | 17.968 | synthetic_dry_run |

## exp4_rl_algorithms

- **Dry run:** `True`
- **Records:** `15`
- **algorithms:** ['rsl_rl_ppo', 'rsl_rl_sac', 'supermimic']
- **note:** Tracks convergence of new RSL-RL SAC and SuperMimic integrations in v3.1.0.

| algorithm | task | num_envs | iteration | normalized_return | wall_time_s | mode |
| --- | --- | --- | --- | --- | --- | --- |
| rsl_rl_ppo | Isaac-Velocity-Flat-Anymal-D | 2048 | 100 | 0.4911 | 28.4 | synthetic_dry_run |
| rsl_rl_ppo | Isaac-Velocity-Flat-Anymal-D | 2048 | 200 | 0.6797 | 56.8 | synthetic_dry_run |
| rsl_rl_ppo | Isaac-Velocity-Flat-Anymal-D | 2048 | 300 | 0.7791 | 85.2 | synthetic_dry_run |
| rsl_rl_ppo | Isaac-Velocity-Flat-Anymal-D | 2048 | 400 | 0.8315 | 113.6 | synthetic_dry_run |
| rsl_rl_ppo | Isaac-Velocity-Flat-Anymal-D | 2048 | 500 | 0.8592 | 142.0 | synthetic_dry_run |
| rsl_rl_sac | Isaac-Franka-Drawer-Open | 1024 | 100 | 0.5132 | 37.0 | synthetic_dry_run |
| rsl_rl_sac | Isaac-Franka-Drawer-Open | 1024 | 200 | 0.7102 | 74.0 | synthetic_dry_run |
| rsl_rl_sac | Isaac-Franka-Drawer-Open | 1024 | 300 | 0.8141 | 111.0 | synthetic_dry_run |
| rsl_rl_sac | Isaac-Franka-Drawer-Open | 1024 | 400 | 0.8689 | 148.0 | synthetic_dry_run |
| rsl_rl_sac | Isaac-Franka-Drawer-Open | 1024 | 500 | 0.8978 | 185.0 | synthetic_dry_run |
| supermimic | Isaac-Humanoid-Tracking | 1024 | 100 | 0.5021 | 42.0 | synthetic_dry_run |
| supermimic | Isaac-Humanoid-Tracking | 1024 | 200 | 0.6949 | 84.0 | synthetic_dry_run |

## exp5_asteroid_microgravity

- **Dry run:** `True`
- **Records:** `9`
- **best_config:** {'pad_friction': 0.9, 'hop_impulse_n_s': 0.5}
- **physics_insight:** High pad friction + low hop impulse maximizes hydroelastic contact dwell time and anchor stability under 1e-4 m/s^2 gravity.

| body | solver | tactile_mode | gravity_m_s2 | pad_friction | hop_impulse_n_s | anchor_success_rate | peak_altitude_m | tactile_peak_force_n | mode |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 101955_Bennu_proxy | newton_steel | hydroelastic | 0.0001 | 0.3 | 0.5 | 0.454 | 0.03 | 0.36 | synthetic_dry_run |
| 101955_Bennu_proxy | newton_steel | hydroelastic | 0.0001 | 0.3 | 1.5 | 0.314 | 0.28 | 1.08 | synthetic_dry_run |
| 101955_Bennu_proxy | newton_steel | hydroelastic | 0.0001 | 0.3 | 3.0 | 0.104 | 1.12 | 2.16 | synthetic_dry_run |
| 101955_Bennu_proxy | newton_steel | hydroelastic | 0.0001 | 0.6 | 0.5 | 0.628 | 0.03 | 0.48 | synthetic_dry_run |
| 101955_Bennu_proxy | newton_steel | hydroelastic | 0.0001 | 0.6 | 1.5 | 0.488 | 0.28 | 1.44 | synthetic_dry_run |
| 101955_Bennu_proxy | newton_steel | hydroelastic | 0.0001 | 0.6 | 3.0 | 0.278 | 1.12 | 2.88 | synthetic_dry_run |
| 101955_Bennu_proxy | newton_steel | hydroelastic | 0.0001 | 0.9 | 0.5 | 0.802 | 0.03 | 0.6 | synthetic_dry_run |
| 101955_Bennu_proxy | newton_steel | hydroelastic | 0.0001 | 0.9 | 1.5 | 0.662 | 0.28 | 1.8 | synthetic_dry_run |
| 101955_Bennu_proxy | newton_steel | hydroelastic | 0.0001 | 0.9 | 3.0 | 0.452 | 1.12 | 3.6 | synthetic_dry_run |

## exp6_cosmology_nbody_warp

- **Dry run:** `True`
- **Records:** `8`
- **particle_counts:** [4096, 16384, 65536, 131072]
- **finding:** Custom Warp N-body kernel scales with lower overhead than general rigid/particle solver routing, preserving tighter symplectic energy drift.

| backend | particles | softening_kpc | dt_myr | step_time_ms | m_particles_per_sec | energy_drift_rel | mode |
| --- | --- | --- | --- | --- | --- | --- | --- |
| warp_kernel | 4096 | 1.5 | 0.5 | 0.18 | 22.756 | 1.2e-05 | synthetic_dry_run |
| newton_particle_proxy | 4096 | 1.5 | 0.5 | 0.62 | 6.606 | 3.8e-05 | synthetic_dry_run |
| warp_kernel | 16384 | 1.5 | 0.5 | 0.886 | 18.492 | 1.2e-05 | synthetic_dry_run |
| newton_particle_proxy | 16384 | 1.5 | 0.5 | 3.656 | 4.481 | 3.8e-05 | synthetic_dry_run |
| warp_kernel | 65536 | 1.5 | 0.5 | 4.365 | 15.014 | 1.2e-05 | synthetic_dry_run |
| newton_particle_proxy | 65536 | 1.5 | 0.5 | 21.561 | 3.04 | 3.8e-05 | synthetic_dry_run |
| warp_kernel | 131072 | 1.5 | 0.5 | 9.687 | 13.531 | 1.2e-05 | synthetic_dry_run |
| newton_particle_proxy | 131072 | 1.5 | 0.5 | 52.358 | 2.503 | 3.8e-05 | synthetic_dry_run |

## Generated Figures

![exp1_physics_solvers.png](figures/exp1_physics_solvers.png)
![exp2_compiled_mdps.png](figures/exp2_compiled_mdps.png)
![exp6_cosmology_nbody_warp.png](figures/exp6_cosmology_nbody_warp.png)
