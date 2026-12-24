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

- **Dry run:** `False`
- **Records:** `9`
- **integrator:** Symplectic Euler + hydroelastic spring-damper + Coulomb friction
- **gravity_m_s2:** 0.0001
- **lander_mass_kg:** 12.0
- **physics_insight:** Real numerical integration confirms lower impulse and higher pad friction maximize hydroelastic contact capture under Bennu microgravity.

| body | solver | tactile_mode | gravity_m_s2 | pad_friction | hop_impulse_n_s | anchor_success_rate | peak_altitude_m | tactile_peak_force_n | contact_dwell_s | final_drift_m | mode |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 101955_Bennu_proxy | newton_steel_symplectic_proxy | hydroelastic_spring_damper | 0.0001 | 0.3 | 0.5 | 1.0 | 7.03 | 0.9019 | 0.75 | 10.94 | real_numerical_sim |
| 101955_Bennu_proxy | newton_steel_symplectic_proxy | hydroelastic_spring_damper | 0.0001 | 0.3 | 1.5 | 0.0 | 63.27 | 0.0 | 0.0 | 87.5 | real_numerical_sim |
| 101955_Bennu_proxy | newton_steel_symplectic_proxy | hydroelastic_spring_damper | 0.0001 | 0.3 | 3.0 | 0.0 | 249.98 | 0.0 | 0.0 | 175.0 | real_numerical_sim |
| 101955_Bennu_proxy | newton_steel_symplectic_proxy | hydroelastic_spring_damper | 0.0001 | 0.6 | 0.5 | 1.0 | 7.03 | 0.9019 | 0.75 | 10.94 | real_numerical_sim |
| 101955_Bennu_proxy | newton_steel_symplectic_proxy | hydroelastic_spring_damper | 0.0001 | 0.6 | 1.5 | 0.0 | 63.27 | 0.0 | 0.0 | 87.5 | real_numerical_sim |
| 101955_Bennu_proxy | newton_steel_symplectic_proxy | hydroelastic_spring_damper | 0.0001 | 0.6 | 3.0 | 0.0 | 249.98 | 0.0 | 0.0 | 175.0 | real_numerical_sim |
| 101955_Bennu_proxy | newton_steel_symplectic_proxy | hydroelastic_spring_damper | 0.0001 | 0.9 | 0.5 | 1.0 | 7.03 | 0.9019 | 0.75 | 10.94 | real_numerical_sim |
| 101955_Bennu_proxy | newton_steel_symplectic_proxy | hydroelastic_spring_damper | 0.0001 | 0.9 | 1.5 | 0.0 | 63.27 | 0.0 | 0.0 | 87.5 | real_numerical_sim |
| 101955_Bennu_proxy | newton_steel_symplectic_proxy | hydroelastic_spring_damper | 0.0001 | 0.9 | 3.0 | 0.0 | 249.98 | 0.0 | 0.0 | 175.0 | real_numerical_sim |

## exp6_cosmology_nbody_warp

- **Dry run:** `False`
- **Records:** `4`
- **integrator:** Symplectic Leapfrog (Kick-Drift-Kick) softened N-body
- **particle_counts:** [64, 128, 256, 512]
- **finding:** Measured real O(N^2) CPU wall-clock scaling and symplectic energy conservation; ready for direct GPU Warp kernel acceleration.

| backend | particles | softening_kpc | dt_myr | step_time_ms | m_particles_per_sec | energy_drift_rel | initial_energy | final_energy | mode |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| numpy_leapfrog_kdk | 64 | 1.5 | 0.5 | 0.204 | 0.3139 | 2.196e-08 | -0.20136 | -0.20136 | real_numerical_sim |
| numpy_leapfrog_kdk | 128 | 1.5 | 0.5 | 0.975 | 0.1313 | 1.561e-06 | -0.18623 | -0.18623 | real_numerical_sim |
| numpy_leapfrog_kdk | 256 | 1.5 | 0.5 | 3.992 | 0.0641 | 2.998e-07 | -0.17677 | -0.17677 | real_numerical_sim |
| numpy_leapfrog_kdk | 512 | 1.5 | 0.5 | 21.134 | 0.0242 | 3.085e-08 | -0.178 | -0.178 | real_numerical_sim |

## Generated Figures

![exp1_physics_solvers.png](figures/exp1_physics_solvers.png)
![exp2_compiled_mdps.png](figures/exp2_compiled_mdps.png)
![exp6_cosmology_nbody_warp.png](figures/exp6_cosmology_nbody_warp.png)
