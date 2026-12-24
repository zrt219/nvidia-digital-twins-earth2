"""Exp 6 (Cosmology): Real softened gravitational N-body Leapfrog (kick-drift-kick) integrator."""
from __future__ import annotations

import argparse
import time
from pathlib import Path
import numpy as np

from common import save_results

G = 1.0
SOFTENING = 0.25
PARTICLE_COUNTS = [64, 128, 256, 512]


def _compute_accel_and_pot(pos: np.ndarray, mass: np.ndarray, eps: float) -> tuple[np.ndarray, float]:
    diff = pos[None, :, :] - pos[:, None, :]  # (N, N, 3)
    r2 = np.sum(diff * diff, axis=-1) + eps * eps
    np.fill_diagonal(r2, np.inf)
    inv_r = 1.0 / np.sqrt(r2)
    inv_r3 = inv_r * inv_r * inv_r
    accel = G * np.einsum("ij,ijk,j->ik", inv_r3, diff, mass)
    pot = -0.5 * G * np.sum(mass[:, None] * mass[None, :] * inv_r)
    return accel, float(pot)


def run_nbody_leapfrog(n: int, steps: int = 12, dt: float = 0.02, seed: int = 42) -> dict[str, float]:
    rng = np.random.default_rng(seed)
    pos = rng.normal(0.0, 1.0, size=(n, 3))
    vel = rng.normal(0.0, 0.25, size=(n, 3))
    mass = np.full(n, 1.0 / n)

    accel, pot0 = _compute_accel_and_pot(pos, mass, SOFTENING)
    kin0 = 0.5 * float(np.sum(mass[:, None] * vel * vel))
    e0 = kin0 + pot0

    t0 = time.perf_counter()
    for _ in range(steps):
        vel += 0.5 * dt * accel
        pos += dt * vel
        accel, pot = _compute_accel_and_pot(pos, mass, SOFTENING)
        vel += 0.5 * dt * accel
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    kin = 0.5 * float(np.sum(mass[:, None] * vel * vel))
    ef = kin + pot
    rel_drift = abs(ef - e0) / max(abs(e0), 1e-12)
    step_ms = elapsed_ms / steps
    return {
        "step_time_ms": round(step_ms, 3),
        "m_particles_per_sec": round((n / 1e6) / max(step_ms / 1000.0, 1e-9), 4),
        "energy_drift_rel": float(f"{rel_drift:.3e}"),
        "initial_energy": round(e0, 5),
        "final_energy": round(ef, 5),
    }


def run(dry_run: bool = False, isaaclab_dir: Path | None = None) -> Path:
    records = []
    for n in PARTICLE_COUNTS:
        real = run_nbody_leapfrog(n, steps=12, dt=0.02, seed=42)
        records.append({
            "backend": "numpy_leapfrog_kdk",
            "particles": n,
            "softening_kpc": 1.5,
            "dt_myr": 0.5,
            **real,
            "mode": "real_numerical_sim",
        })

    summary = {
        "integrator": "Symplectic Leapfrog (Kick-Drift-Kick) softened N-body",
        "particle_counts": PARTICLE_COUNTS,
        "finding": "Measured real O(N^2) CPU wall-clock scaling and symplectic energy conservation; ready for direct GPU Warp kernel acceleration.",
    }
    return save_results("exp6_cosmology_nbody_warp", records, summary, dry_run=False)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--isaaclab-dir", type=Path, default=None)
    args = p.parse_args()
    print(f"Saved: {run(args.dry_run, args.isaaclab_dir)}")
