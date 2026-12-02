#!/usr/bin/env python3
"""Internal-symmetry audit for protecting the L14 chiral velocity lock.

An exact internal symmetry can protect V proportional to the identity only if
its commutant on the two chiral sectors is scalar.  The sector-selective log
operator uses the rank-one projector P_A.  This certificate computes the
Hermitian commutants of representative symmetry actions and samples only
symmetry-allowed velocity counterterms; it does not randomize resonance edges.
"""

from __future__ import annotations

import json

import numpy as np


SEED = 20261202
SAMPLES = 10000
PERTURBATION_SCALE = 1e-4
LOCK_TOLERANCE_N256 = 1.2133417430345897e-5

I = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)
HERM = np.array([I, SX, SY, SZ])
P_A = 0.5 * (I + SZ)


def commutant_basis(generators: list[np.ndarray]) -> np.ndarray:
    """Real coefficient basis in {I,sx,sy,sz} commuting with generators."""
    if not generators:
        return np.eye(4)
    columns = []
    for basis_matrix in HERM:
        parts = []
        for generator in generators:
            comm = basis_matrix @ generator - generator @ basis_matrix
            parts.extend([comm.real.ravel(), comm.imag.ravel()])
        columns.append(np.concatenate(parts))
    constraint = np.column_stack(columns)
    _u, singular, vh = np.linalg.svd(constraint, full_matrices=True)
    rank = int(np.sum(singular > 1e-11))
    return vh[rank:]


def projector_allowed(generators: list[np.ndarray]) -> bool:
    return all(np.linalg.norm(P_A @ g - g @ P_A) < 1e-12 for g in generators)


def sample_velocity_splitting(basis: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    coeff = rng.normal(size=(SAMPLES, len(basis)))
    # Remove the scalar component from the protection diagnostic only through
    # eigenvalue differences; scalar shifts automatically cancel.
    pauli_coeff = coeff @ basis[:, 1:]
    return 2.0 * PERTURBATION_SCALE * np.linalg.norm(pauli_coeff, axis=1)


def main() -> None:
    actions = {
        "common_U1_only": [],
        "sector_U1xU1": [SZ],
        "exchange_Z2": [SX],
        "irreducible_SU2": [SX, SY, SZ],
    }
    rng = np.random.default_rng(SEED)
    report = {}
    for name, generators in actions.items():
        basis = commutant_basis(generators)
        allowed = projector_allowed(generators)
        scalar_only = len(basis) == 1 and abs(abs(basis[0, 0]) - 1.0) < 1e-10
        splitting = sample_velocity_splitting(basis, rng)
        report[name] = {
            "hermitian_commutant_dimension": int(len(basis)),
            "sector_projector_log_allowed": bool(allowed),
            "all_velocity_counterterms_scalar": bool(scalar_only),
            "both_log_allowed_and_velocity_protected": bool(allowed and scalar_only),
            "random_counterterm_split_mean": float(np.mean(splitting)),
            "random_counterterm_split_sd": float(np.std(splitting, ddof=1)),
            "fraction_within_N256_lock_tolerance": float(np.mean(splitting <= LOCK_TOLERANCE_N256)),
        }

    # Direct finite-dimensional theorem check: if P_A belongs to a commutant,
    # then that commutant already contains a non-scalar Hermitian matrix and
    # therefore permits a differential velocity counterterm.
    assert all(not x["both_log_allowed_and_velocity_protected"] for x in report.values())
    assert report["irreducible_SU2"]["all_velocity_counterterms_scalar"]
    assert not report["irreducible_SU2"]["sector_projector_log_allowed"]
    assert report["sector_U1xU1"]["sector_projector_log_allowed"]
    assert not report["sector_U1xU1"]["all_velocity_counterterms_scalar"]

    result = {
        "parameters": {
            "seed": SEED,
            "samples_per_action": SAMPLES,
            "counterterm_scale": PERTURBATION_SCALE,
            "N256_lock_tolerance": LOCK_TOLERANCE_N256,
        },
        "symmetry_actions": report,
        "exact_implication": "P_A in commutant implies non-scalar velocity counterterm P_A is symmetry-allowed",
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
