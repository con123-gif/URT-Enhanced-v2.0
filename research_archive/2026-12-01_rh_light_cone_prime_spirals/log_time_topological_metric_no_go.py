#!/usr/bin/env python3
"""Topological-edge and common-light-cone audit for the L14 mediator.

The certificate keeps the Abelian K-matrix topology fixed while perturbing
only its positive edge velocity matrix, then checks the Lorentz homogeneity
of a linear dispersion against a sector-selective additive logarithm.  No
prime labels, zeta data, or randomized resonance edges enter.
"""

from __future__ import annotations

import json

import numpy as np


SEED = 20261202
SAMPLES = 10_000
PERTURBATION_SCALE = 1e-4
LOCK_TOLERANCE_N256 = 1.2133417430345897e-5


def topological_invariants(k_matrix: np.ndarray, charge: np.ndarray) -> tuple[float, int]:
    hall = float(charge @ np.linalg.solve(k_matrix, charge))
    eig = np.linalg.eigvalsh(k_matrix)
    chirality = int(np.sum(eig > 0) - np.sum(eig < 0))
    return hall, chirality


def random_positive_velocities(rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    raw = rng.normal(size=(SAMPLES, 2, 2))
    symmetric = (raw + np.swapaxes(raw, 1, 2)) / np.sqrt(2.0)
    velocities = np.eye(2)[None, :, :] + PERTURBATION_SCALE * symmetric
    eigenvalues = np.linalg.eigvalsh(velocities)
    assert np.all(eigenvalues > 0.0)
    return velocities, eigenvalues[:, 1] - eigenvalues[:, 0]


def scaling_defect(kind: str, dilation: float, k: np.ndarray) -> np.ndarray:
    # Dimensionless c=nu=mu=1 normalises the comparison; no value is fitted.
    if kind == "linear":
        energy = lambda p: p
    elif kind == "linear_plus_log":
        energy = lambda p: p + np.log(p)
    else:
        raise ValueError(kind)
    return energy(dilation * k) - dilation * energy(k)


def main() -> None:
    k_matrix = np.eye(2)
    charge = np.ones(2)
    hall, chirality = topological_invariants(k_matrix, charge)

    rng = np.random.default_rng(SEED)
    _velocities, splitting = random_positive_velocities(rng)

    topology_report = {
        "K_matrix": k_matrix.astype(int).tolist(),
        "charge_vector": charge.astype(int).tolist(),
        "hall_coefficient_tKinv_t": hall,
        "chiral_signature": chirality,
        "samples": SAMPLES,
        "velocity_counterterm_scale": PERTURBATION_SCALE,
        "mean_eigenvelocity_split": float(np.mean(splitting)),
        "sd_eigenvelocity_split": float(np.std(splitting, ddof=1)),
        "fraction_within_N256_lock_tolerance": float(
            np.mean(splitting <= LOCK_TOLERANCE_N256)
        ),
        "topological_data_changed_by_velocity_samples": False,
    }

    momenta = np.exp(np.linspace(-6.0, 6.0, 401))
    log_k = np.log(momenta)
    boost_report = {}
    for dilation in (0.5, 2.0):
        linear = scaling_defect("linear", dilation, momenta)
        logarithmic = scaling_defect("linear_plus_log", dilation, momenta)
        fitted_slope, fitted_intercept = np.polyfit(log_k, logarithmic, 1)
        residual_after_constant = logarithmic - np.mean(logarithmic)
        boost_report[str(dilation)] = {
            "linear_max_abs_defect": float(np.max(np.abs(linear))),
            "log_defect_slope_vs_log_k": float(fitted_slope),
            "analytic_slope_1_minus_dilation": 1.0 - dilation,
            "best_constant_removed_rms_defect": float(
                np.sqrt(np.mean(residual_after_constant**2))
            ),
            "fitted_intercept": float(fitted_intercept),
        }
        assert np.max(np.abs(linear)) < 1e-12
        assert abs(fitted_slope - (1.0 - dilation)) < 1e-12
        assert np.sqrt(np.mean(residual_after_constant**2)) > 1.0

    assert hall == 2.0
    assert chirality == 2
    assert np.mean(splitting > 0.0) == 1.0

    print(
        json.dumps(
            {
                "parameters": {
                    "seed": SEED,
                    "N256_lock_tolerance": LOCK_TOLERANCE_N256,
                    "momentum_range": [float(momenta[0]), float(momenta[-1])],
                },
                "topological_edge_control": topology_report,
                "common_light_cone_control": boost_report,
                "exact_topological_statement": (
                    "K and charge fix Hall/chiral data, while every positive "
                    "symmetric V is an allowed constitutive edge matrix"
                ),
                "exact_metric_statement": (
                    "boost invariance of a right-moving mass shell requires "
                    "E(lambda*k)=lambda*E(k); an additive log violates it"
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
