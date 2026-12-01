#!/usr/bin/env python3
"""Autonomous momentum-reservoir test for log-spectrum factor channels.

For a factor channel a+b -> c=ab, the log-wave energy mismatch vanishes but
the field momentum mismatch q=c-a-b must be absorbed by an autonomous local
reservoir.  This certificate tests a mobile finite-mass impurity and matched
power-law/random positive reservoir dispersions.  No prime or zero data enter
the dynamics.
"""

from __future__ import annotations

import json
import math

import numpy as np
from scipy.linalg import expm


G = 0.05
T_OBS = 100.0
SEED = 20261201


def factor_triads(limit: int) -> list[tuple[int, int, int, int]]:
    return [
        (a, b, a * b, a * b - a - b)
        for a in range(2, int(math.sqrt(limit)) + 1)
        for b in range(a, limit // a + 1)
    ]


def max_transition(delta: np.ndarray, coupling: float = G, t_obs: float = T_OBS) -> np.ndarray:
    """Exact max two-state transition probability on 0 <= t <= t_obs."""
    omega = np.sqrt(delta * delta + 4.0 * coupling * coupling)
    envelope = 4.0 * coupling * coupling / (delta * delta + 4.0 * coupling * coupling)
    first_peak = np.pi / omega
    phase = np.minimum(omega * t_obs / 2.0, np.pi / 2.0)
    return envelope * np.sin(phase) ** 2


def unitary_receipt(mass: float) -> dict[str, object]:
    rows = []
    max_norm_drift = 0.0
    max_energy_drift = 0.0
    for q in (0, 1, 5, 20, 100):
        delta = q * q / (2.0 * mass)
        h = np.array([[0.0, G], [G, delta]], dtype=complex)
        initial = np.array([1.0, 0.0], dtype=complex)
        final = expm(-1j * h * T_OBS) @ initial
        norm_drift = abs(np.vdot(final, final).real - 1.0)
        e0 = np.vdot(initial, h @ initial).real
        e1 = np.vdot(final, h @ final).real
        energy_drift = abs(e1 - e0)
        max_norm_drift = max(max_norm_drift, norm_drift)
        max_energy_drift = max(max_energy_drift, energy_drift)
        rows.append(
            {
                "q": q,
                "recoil_detuning": delta,
                "transition_at_t_obs": float(abs(final[1]) ** 2),
                "maximum_transition_to_t_obs": float(max_transition(np.array([delta]))[0]),
            }
        )
    return {
        "mass": mass,
        "max_norm_drift": max_norm_drift,
        "max_energy_drift": max_energy_drift,
        "channels": rows,
    }


def main() -> None:
    cutoffs = (64, 128, 256, 512, 1024)
    fixed_masses = (10.0, 100.0, 1000.0, 10000.0)
    scaling = {}
    for limit in cutoffs:
        triads = factor_triads(limit)
        q = np.array([row[3] for row in triads], dtype=float)
        qmax = int(np.max(q))
        entry = {
            "factor_triads": len(triads),
            "q_max": qmax,
            "mass_required_all_bright": qmax * qmax / (4.0 * G),
            "required_mass_over_N_squared": qmax * qmax / (4.0 * G * limit * limit),
            "static_boundary_bright_fraction": 1.0,
            "fixed_mass_bright_fraction": {},
        }
        for mass in fixed_masses:
            delta = q * q / (2.0 * mass)
            entry["fixed_mass_bright_fraction"][str(int(mass))] = float(
                np.mean(max_transition(delta) >= 0.5)
            )
        for label, mass in (("N", float(limit)), ("N_squared", float(limit * limit))):
            delta = q * q / (2.0 * mass)
            entry[f"mass_{label}_bright_fraction"] = float(np.mean(max_transition(delta) >= 0.5))
        scaling[str(limit)] = entry

    # Controls at fixed N and the same small-q recoil scale.
    limit = 512
    triads = factor_triads(limit)
    q = np.array([row[3] for row in triads], dtype=float)
    reference_mass = 1000.0
    delta_one = 1.0 / (2.0 * reference_mass)
    power_controls = {}
    for exponent in (1.0, 2.0, 4.0):
        delta = delta_one * np.abs(q) ** exponent
        power_controls[str(exponent)] = {
            "bright_fraction": float(np.mean(max_transition(delta) >= 0.5)),
            "mean_max_transition": float(np.mean(max_transition(delta))),
        }

    rng = np.random.default_rng(SEED)
    random_bright = []
    random_mean = []
    for _ in range(32):
        # One random energy per reservoir momentum sector, reused by every
        # factor triad with that q (not an independently randomized edge).
        sector_multiplier = rng.lognormal(mean=0.0, sigma=0.75, size=int(np.max(q)) + 1)
        sector_multiplier[0] = 1.0
        multiplier = sector_multiplier[q.astype(int)]
        delta = delta_one * q * q * multiplier
        probabilities = max_transition(delta)
        random_bright.append(np.mean(probabilities >= 0.5))
        random_mean.append(np.mean(probabilities))

    # Exact assertions for the exceptional channel and the finite-mass law.
    exceptional = [row for row in triads if row[3] == 0]
    assert exceptional == [(2, 2, 4, 0)]
    assert max_transition(np.array([0.0]))[0] > 0.5
    assert scaling["1024"]["required_mass_over_N_squared"] > 1.0

    result = {
        "parameters": {"coupling": G, "observation_time": T_OBS, "seed": SEED},
        "finite_mass_scaling": scaling,
        "power_law_controls_N_512": power_controls,
        "random_positive_dispersion_control_N_512": {
            "replicates": 32,
            "bright_fraction_mean": float(np.mean(random_bright)),
            "bright_fraction_sd": float(np.std(random_bright, ddof=1)),
            "mean_max_transition_mean": float(np.mean(random_mean)),
            "mean_max_transition_sd": float(np.std(random_mean, ddof=1)),
        },
        "unitary_two_state_receipt": unitary_receipt(reference_mass),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
