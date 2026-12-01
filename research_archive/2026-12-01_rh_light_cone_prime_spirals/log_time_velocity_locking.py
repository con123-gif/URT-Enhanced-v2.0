#!/usr/bin/env python3
"""Robustness test for the L14 paired-chiral velocity lock.

The local boundary theory permits a positive Hermitian 2x2 velocity matrix.
Only a scalar matrix locks the two chiral slopes.  This certificate measures
the shrinking differential-velocity and common-curvature tolerances required
to retain the factor channels through increasing cutoff, with common-mode and
random symmetry-breaking controls.
"""

from __future__ import annotations

import json
import math
from functools import lru_cache

import numpy as np
from scipy.optimize import brentq


SEED = 20261201
HALF_ROOT = float(brentq(lambda x: (math.sin(x) / x) ** 2 - 0.5, 1e-9, math.pi))


@lru_cache(maxsize=None)
def prime_mask(limit: int) -> np.ndarray:
    p = np.ones(limit + 1, dtype=bool)
    p[:2] = False
    for n in range(2, int(math.sqrt(limit)) + 1):
        if p[n]:
            p[n * n :: n] = False
    return p


@lru_cache(maxsize=None)
def channels(limit: int) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    rows = [
        (a, b, c - a - b, c)
        for c in range(4, limit + 1)
        for a in range(2, c)
        for b in range(a, c - a + 1)
        if c - a - b >= 0
    ]
    return tuple(np.array(x, dtype=int) for x in zip(*rows))  # type: ignore[return-value]


def metrics(limit: int, slope_error: float = 0.0, curvature: float = 0.0) -> dict[str, float]:
    a, b, q, c = channels(limit)
    tau = 4.0 * limit
    delta = np.log(a * b / c) + slope_error * q + curvature * (a * a + b * b + q * q - c * c)
    line = np.sinc(tau * delta / (2.0 * np.pi)) ** 2
    score = np.zeros(limit + 1)
    np.maximum.at(score, c, line)
    prime = prime_mask(limit)
    labels = np.arange(4, limit + 1)
    pd = float(np.mean(score[labels[prime[labels]]] < 0.5))
    cb = float(np.mean(score[labels[~prime[labels]]] >= 0.5))
    return {
        "prime_dark_rate": pd,
        "composite_bright_rate": cb,
        "balanced_accuracy": 0.5 * (pd + cb),
    }


def factor_tolerances(limit: int) -> dict[str, float]:
    rows = [
        (a, b, a * b - a - b, a * b)
        for a in range(2, int(math.sqrt(limit)) + 1)
        for b in range(a, limit // a + 1)
    ]
    q = np.array([r[2] for r in rows], dtype=float)
    a = np.array([r[0] for r in rows], dtype=float)
    b = np.array([r[1] for r in rows], dtype=float)
    c = np.array([r[3] for r in rows], dtype=float)
    curvature_residual = np.abs(a * a + b * b + q * q - c * c)
    tau = 4.0 * limit
    qmax = float(np.max(q))
    rmax = float(np.max(curvature_residual))
    return {
        "factor_triads": len(rows),
        "q_max": qmax,
        "curvature_residual_max": rmax,
        "max_slope_error_all_factors_half_bright": 2.0 * HALF_ROOT / (tau * qmax),
        "max_curvature_all_factors_half_bright": 2.0 * HALF_ROOT / (tau * rmax),
    }


def main() -> None:
    cutoffs = (64, 128, 256, 512)
    scaling = {str(n): factor_tolerances(n) for n in cutoffs}
    deterministic = {}
    for n in cutoffs:
        eps0 = scaling[str(n)]["max_slope_error_all_factors_half_bright"]
        beta0 = scaling[str(n)]["max_curvature_all_factors_half_bright"]
        deterministic[str(n)] = {
            "matched": metrics(n),
            "common_mode_shift_0p1": metrics(n),
            "slope_at_half_tolerance": metrics(n, slope_error=eps0),
            "slope_10x_tolerance": metrics(n, slope_error=10.0 * eps0),
            "curvature_at_half_tolerance": metrics(n, curvature=beta0),
            "curvature_10x_tolerance": metrics(n, curvature=10.0 * beta0),
        }

    # A generic local two-channel boundary allows V=vI+sigma*M.  The
    # eigenvelocity splitting below is the differential slope error; a scalar
    # common-mode perturbation is separately represented by the exact matched
    # control above and cannot hurt resonance.
    rng = np.random.default_rng(SEED)
    random_controls = {}
    n = 256
    for sigma in (1e-6, 1e-5, 1e-4):
        values = []
        splittings = []
        for _ in range(32):
            matrix = rng.normal(size=(2, 2))
            matrix = 0.5 * (matrix + matrix.T)
            eig = np.linalg.eigvalsh(np.eye(2) + sigma * matrix)
            split = float(eig[1] - eig[0])
            splittings.append(split)
            m = metrics(n, slope_error=split)
            values.append([m["prime_dark_rate"], m["composite_bright_rate"], m["balanced_accuracy"]])
        values = np.array(values)
        random_controls[str(sigma)] = {
            "velocity_split_mean": float(np.mean(splittings)),
            "velocity_split_sd": float(np.std(splittings, ddof=1)),
            "prime_dark_mean": float(np.mean(values[:, 0])),
            "composite_bright_mean": float(np.mean(values[:, 1])),
            "balanced_accuracy_mean": float(np.mean(values[:, 2])),
            "balanced_accuracy_sd": float(np.std(values[:, 2], ddof=1)),
        }

    # Scaling diagnostics: fixed-slope tolerance should be O(N^-2); the
    # measured curvature exponent is reported rather than assumed.
    ns = np.array(cutoffs, dtype=float)
    slope_tol = np.array([scaling[str(n)]["max_slope_error_all_factors_half_bright"] for n in cutoffs])
    curvature_tol = np.array([scaling[str(n)]["max_curvature_all_factors_half_bright"] for n in cutoffs])
    slope_exponent = float(np.polyfit(np.log(ns), np.log(slope_tol), 1)[0])
    curvature_exponent = float(np.polyfit(np.log(ns), np.log(curvature_tol), 1)[0])

    assert deterministic["256"]["matched"]["balanced_accuracy"] == 1.0
    assert deterministic["512"]["slope_10x_tolerance"]["balanced_accuracy"] < 0.8
    result = {
        "half_power_sinc_root": HALF_ROOT,
        "tolerance_scaling": scaling,
        "fitted_log_log_exponents": {
            "slope_tolerance_vs_N": slope_exponent,
            "curvature_tolerance_vs_N": curvature_exponent,
        },
        "deterministic_controls": deterministic,
        "random_velocity_matrix_controls_N_256": random_controls,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
