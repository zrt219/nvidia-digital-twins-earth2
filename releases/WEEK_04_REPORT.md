# Weekly Proof-of-Work Report: Week 04

- **Date**: 07 December 2026
- **Release Version**: [`v0.4.0`](https://github.com/zrt219/nvidia-digital-twins-earth2/releases/tag/v0.4.0)
- **Active Campaign Week**: Week 04 of 14 (Reproducibility Audit, Visualization Quality Remediation & Regression Verification)
- **Primary Scientific Artifacts**:
  - [Figure 1: Calabria Earth-2 Validation](../reports/figures/calabria_earth2_validation.png) ([Vector PDF](../reports/figures/calabria_earth2_validation.pdf))
  - [Figure 2: OpenUSD Stage Composition & Memory Scaling](../reports/figures/openusd_stage_composition.png) ([Vector PDF](../reports/figures/openusd_stage_composition.pdf))
  - [Figure 3: NVIDIA Holoscan Streaming Latency SLA Benchmark](../reports/figures/holoscan_streaming_benchmark.png) ([Vector PDF](../reports/figures/holoscan_streaming_benchmark.pdf))
  - [Figure 4: OpenUSD Sublayer Conflict Resolution & Delta Edit Benchmark](../reports/figures/week02_sublayer_conflict_resolution.png) ([Vector PDF](../reports/figures/week02_sublayer_conflict_resolution.pdf))
- **Study Trackers**: [NCA-OFW Competency Tracker](../certifications/NCA-OFW_study_tracker.md) | [NCP-OUSD Study Tracker](../certifications/NCP-OUSD_study_tracker.md)

---

## 1. Workspace Audit (`git log --since='7 days ago' --stat`)

An automated audit of the repository history covering `2026-11-30` through `2026-12-07` observed the following state across all showcase directories:

- **Recent Commit History**: The sole commit within the 7-day window was the Week 03 automated release commit `bdc7b32` (`chore(release): compile weekly proof-of-work week 03 [automated]`, dated `2026-11-30 09:03:16 -0700`).
- **Module-by-Module Delta Audit**:
  - `modules/01_openusd_venue/`: **0 new feature commits** since `v0.3.0`. Planned `UsdShade` / `UsdPreviewSurface` / MaterialX shading networks and `kit-app-template` review app scaffolding remain pending.
  - `modules/02_earth2_calabria/`: **0 new feature commits** since `v0.3.0` (`calabria_forecast_step.json` carries refreshed execution timestamp `2026-12-07T16:01:11.501045Z` from this run's pipeline verification).
  - `modules/03_cosmos_physical_ai/`: **0 new feature commits** since `v0.3.0` (`cosmos_token_spec.json` carries refreshed execution timestamp `2026-12-07T16:01:11.690253Z` from this run's tokenizer verification). Dynamic crowd evacuation coupling remains pending.
  - `modules/04_holoscan_daqiri/`: **0 new feature commits** since `v0.3.0` (`benchmark_summary.json` carries refreshed execution timestamp `2026-12-07T16:01:11Z` from this run's benchmark verification). Jetson AGX Orin containerization remains pending.
  - `certifications/`: **0 new commits** since `v0.3.0`. `NCA-OFW_study_tracker.md` and `NCP-OUSD_study_tracker.md` remain at their verified Week 02 baselines (`98/100`); no dedicated `NCA-AMAD` tracker file exists in `certifications/` yet.

Because no new feature modules were authored during Days 22–28, **Week 04 (`v0.4.0`) executes as a full-stack regression audit paired with a targeted scientific-visualization quality pass**: resolving the Panel A & B text/annotation clipping logged in Week 03 (`week02_sublayer_conflict_resolution.py`), polishing Panel B/C spacing in `openusd_stage_composition.py`, re-running every stage generator, inference/tokenizer pipeline, streaming benchmark, and `pytest` check, and visually verifying all regenerated outputs.

---

## 2. Reproducible Pipeline & Benchmark Verification Results

All pipeline scripts and verification suites were executed end-to-end on `2026-12-07` (`Python 3.10.11`, Windows x64):

### A. Automated Pytest Suite (`tests/test_earth2_and_cosmos.py`)
```text
============================= test session starts =============================
platform win32 -- Python 3.10.11, pytest-8.4.2, pluggy-1.6.0
collected 10 items

tests/test_earth2_and_cosmos.py::test_bounding_box_constraints PASSED    [ 10%]
tests/test_earth2_and_cosmos.py::test_grid_resolution_and_coverage PASSED [ 20%]
tests/test_earth2_and_cosmos.py::test_key_regions_within_bounds PASSED   [ 30%]
tests/test_earth2_and_cosmos.py::test_earth2_payload_file_exists PASSED  [ 40%]
tests/test_earth2_and_cosmos.py::test_earth2_meteorological_physical_ranges PASSED [ 50%]
tests/test_earth2_and_cosmos.py::test_venue_microclimate_boundary PASSED [ 60%]
tests/test_earth2_and_cosmos.py::test_earth2_latency_target PASSED       [ 70%]
tests/test_earth2_and_cosmos.py::test_cosmos_token_spec_exists PASSED    [ 80%]
tests/test_earth2_and_cosmos.py::test_discrete_spatial_wind_tokens PASSED [ 90%]
tests/test_earth2_and_cosmos.py::test_continuous_physx5_pbd_tokens PASSED [100%]

============================= 10 passed in 0.26s ==============================
```

### B. Module Pipeline Re-Execution Summary
| Module | Script Executed | Observed Output / Verification Status |
| :--- | :--- | :--- |
| **01 OpenUSD Venue** | `modules/01_openusd_venue/generate_venue_stage.py` | ✅ Regenerated `venue_stage.usda` (`7,295` B) and `venue_architecture_payload.usda` (`3,424` B) with `/World/Venue` root and `layoutVariant` set. |
| **01 OpenUSD Sublayers** | `modules/01_openusd_venue/sublayer_composition_testbed.py` | ✅ Regenerated `venue_root_sublayers.usda` (`819` B), `sublayer_lighting_overrides.usda` (`1,209` B), `sublayer_base_geometry.usda` (`4,058` B), and `sublayer_composition_resolution.json` (`5,578` B). Verified Rank 1 Root > Rank 2 Sublayer 1 (`offset=+12.0`, `scale=1.5x`) > Rank 3 Sublayer 2 and temporal mapping ($t_{\text{sub}}=0,10,20,30 \rightarrow t_{\text{root}}=12,27,42,57$). |
| **02 Earth-2 Calabria** | `modules/02_earth2_calabria/earth2studio_inference_pipeline.py` | ✅ Executed 72h (12 × 6h steps) AFNO rollout over $45 \times 41$ nodes ($0.05^\circ$, $38.0^\circ\text{N}-40.2^\circ\text{N}, 15.5^\circ\text{E}-17.5^\circ\text{E}$). Step 4 (+24h): venue wind `11.64 m/s` (gust `16.88 m/s`), venue rain `6.68 mm/h` (`LOW` risk), domain max rain `25.73 mm/h`, step latency `0.28 s` (`< 0.30 s` PASS). |
| **03 Cosmos Physical AI** | `modules/03_cosmos_physical_ai/cosmos_mesh_tokenizer.py` | ✅ Generated `6` discrete spatial wind tokens (`North_Wall` `7.0 kN`, `South_Wall` `21.5 kN`, `East_Colonnade` `12.8 kN`, `West_Colonnade` `39.0 kN`, `Terrazzo_Floor` `34.9 kN`, `Vaulted_Arch` `40.1 kN`; min SF `37,100.9`) and `3` continuous PhysX 5 PBD flood ingress tokens (`2.57`, `2.94`, `1.84 L/s`). |
| **04 Holoscan DAQIRI** | `modules/04_holoscan_daqiri/holoscan_packet_pipeline.py` | ✅ Simulated 2,000 × 64 KB RoCEv2 packets (`125.0 MB` at `10.49 Gbps`): `P50 = 3.059 ms`, `P95 = 3.360 ms`, `P99 = 3.488 ms`, `Max = 3.639 ms`, jitter $\sigma = 0.187\text{ ms}$, `100.00%` `< 15.0 ms` SLA compliance, `0.000%` packet loss (`96.83%` P99 reduction vs host kernel baseline). |

> **Methodology Note**: All current pipeline scripts execute deterministic analytical/synthetic models (`np.random.seed(42)` where stochastic) rather than live cluster hardware or downloaded NetCDF/ERA5 archives; no `pxr` USD C++ runtime or ConnectX-7 NIC is required on the runner host to reproduce these artifacts.

---

## 3. Publication-Grade Scientific Visualizations

All four visualization scripts in `scripts/visualizations/` were executed on `2026-12-07`, producing dual-format vector `.pdf` and 300 DPI `.png` artifacts in `reports/figures/`. All updated PNGs were visually inspected to confirm zero text clipping, zero overlapping labels, balanced zero-centered diverging colormaps, explicit 95% CI bands, and direct curve callouts.

### Figure 1: Calabria Mesoscale Weather Benchmark (`calabria_earth2_validation.{png,pdf}`)
![Figure 1: Earth-2 Calabria Validation](../reports/figures/calabria_earth2_validation.png)
- **Observed Metrics**: Domain MAE = `2.53 mm/24h`; Convective Cell Displacement = `7.04 km`; Peak Precipitation Estimate = `63.78 mm` (Observed synthetic ERA5 = `68.27 mm`; nominal `62.0 mm` vs `65.0 mm`); Simulated A100 Latency = `0.84 s`.
- **Methodological Caption**: *(A) Synthetic ERA5 ground-truth precipitation field over Calabria ($38.0^\circ\text{N}-40.2^\circ\text{N}, 15.5^\circ\text{E}-17.5^\circ\text{E}$). (B) Earth-2 FourCastNet +48h rollout. (C) Spatial error delta ($\text{Forecast} - \text{Observed}$) rendered with a symmetric zero-centered diverging `coolwarm` colormap (`TwoSlopeNorm(vcenter=0.0)`). (D) Lead-time RMSE skill curves (6h–72h) comparing Earth-2 FourCastNet with empirical 95% confidence band against NWP persistence baseline using direct callout annotations.*

### Figure 2: OpenUSD Stage Composition & Memory Footprint (`openusd_stage_composition.{png,pdf}`)
![Figure 2: OpenUSD Stage Composition](../reports/figures/openusd_stage_composition.png)
- **Observed Metrics**: Monolithic Memory (10 Variants) = `4500.0 MB` vs OpenUSD Payload + VariantSets = `702.0 MB` (`84.4%` memory reduction); Eager Ingestion (500k Prims) = `49.15 s` vs Deferred Payload = `1.26 s` (`38.9×` speedup).
- **Visual Quality Update**: Extended Panel C x-axis limit (`0–10.2`) so the `"Strongest Precedence (Overwrites downstream)"` callout clears the right border cleanly, and refined Panel B annotation placement.
- **Methodological Caption**: *(A) Analytical resident memory scaling across 1–10 layout variants. (B) Stage load and composition latency across 10k–500k prims. (C) LIVRPS evaluation precedence hierarchy (`L > I > V > R > P > S`) illustrating the deferred payload boundary.*

### Figure 3: NVIDIA Holoscan Streaming Latency SLA Benchmark (`holoscan_streaming_benchmark.{png,pdf}`)
![Figure 3: Holoscan Streaming Latency](../reports/figures/holoscan_streaming_benchmark.png)
- **Observed Metrics** (10,000 synthetic packets): GPUDirect RDMA `P50 / P95 / P99` = `2.81 ms / 3.55 ms / 3.85 ms` (`100.0%` `< 15 ms` SLA compliance) vs Host Buffering `11.58 ms / 20.59 ms / 26.15 ms` (`77.3%` SLA compliance); `82.8%` P95 reduction and `85.3%` P99 reduction.
- **Methodological Caption**: *(A) Normalized packet latency distributions with the 15.0 ms real-time SLA boundary. (B) 500-packet temporal jitter trace ($\sigma < 0.45\text{ ms}$ for GPUDirect RDMA). (C) Comparative P50, P95, P99, and Max latency bars with direct value labels.*

### Figure 4: OpenUSD Sublayer Conflict Resolution & Delta Edit Benchmark (`week02_sublayer_conflict_resolution.{png,pdf}`)
![Figure 4: OpenUSD Sublayer Conflict Resolution](../reports/figures/week02_sublayer_conflict_resolution.png)
- **Observed Metrics**: At `500k` prims, Monolithic Re-export = `457.64 ms` (breaches `16.67 ms` 60 FPS budget by `27.5×`) vs OpenUSD Sparse Delta Invalidation = `83.9 µs` (`0.084 ms`, **`5,452×` speedup**); across 1k–500k prims speedup scales from `1,071×` (`14.0 µs` vs `15.00 ms`) to `5,452×`.
- **Visual Quality Update (Resolved Week 03 Defect)**: Widened Panel A left-column layer boxes (`1.15:1.0` panel ratio), relocated `SdfLayerOffset` timeline tick labels outside the dashed mapping arrows so zero text/arrow collisions remain, raised Panel B's upper y-limit to `2,400 ms`, and shifted the `PcpCache` breakdown inset cleanly inside the Panel B axes.
- **Methodological Caption**: *(A) LIVRPS sublayer stack precedence (`Root > Sublayer 1 > Sublayer 2`) and non-destructive `SdfLayerOffset` temporal dilation ($t_{\text{root}} = 1.5 t_{\text{sub}} + 12$). (B) Log-scale delta invalidation latency vs monolithic re-export from 1k to 500k prims relative to the 16.67 ms (60 FPS) interactive frame budget.*

---

## 4. Certification Readiness Checklist Update

No certification study files were modified during Week 04. Verified readiness remains at the Week 02 baseline:

| Credential | Tracker File | Verified Status | Pending / Open Items |
| :--- | :--- | :--- | :--- |
| **NCA-OFW** | [`certifications/NCA-OFW_study_tracker.md`](../certifications/NCA-OFW_study_tracker.md) | **98 / 100** (Weeks 01–02 Labs Passed) 🟢 | Week 03 (`UsdShade`, `UsdPreviewSurface`, MaterialX, `.usda`/`.usdc`/`.usdz`, `UsdGeom.XformCache`, `Kind`, `TimeSamples`/Value Clips, `UsdPhysicsScene`) and Week 04 (`kit-app-template` & mock exam) remain `[ ]` open. |
| **NCP-OUSD** | [`certifications/NCP-OUSD_study_tracker.md`](../certifications/NCP-OUSD_study_tracker.md) | **98 / 100** (Sprint 1 Passed) 🟢 | Sprint 2 (MaterialX & `UsdPreviewSurface`), Value Clips, `PcpPrimIndex` inspection, custom `schema.usda` / `usdGenSchema`, Kit extensions, and Hydra 2.0 remain `[ ]` open. |
| **NCA-AMAD** | *(Planned in `README.md`)* | ⚪ Tracker Not Yet Created | Dedicated study tracker and Earth-2/Cosmos/Modulus drill log scheduled to be initialized. |

---

## 5. Priority Backlog Carrying into Week 05

1. **Author OpenUSD Shading & Packaging Deliverables**: Implement `UsdPreviewSurface` and MaterialX node graphs for the Italian Palazzo venue (`modules/01_openusd_venue/`) alongside `.usdc` / `.usdz` packaging checks.
2. **Cosmos Dynamic Crowd & Flood Coupling**: Extend `modules/03_cosmos_physical_ai/` to feed PhysX 5 PBD flood ingress vectors into dynamic agent evacuation trajectories.
3. **Omniverse Kit Extension & Holoscan Edge Packaging**: Scaffold the `omni.ui` venue review extension and Jetson AGX Orin container target for `modules/04_holoscan_daqiri/`.
4. **Initialize NCA-AMAD Study Tracker**: Create `certifications/NCA-AMAD_study_tracker.md` and advance NCA-OFW Week 03–04 lab drills.
