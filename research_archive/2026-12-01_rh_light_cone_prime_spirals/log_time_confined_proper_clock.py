#!/usr/bin/env python3
"""Autonomous confined proper-time clock and stationary sideband certificate.

The model contains no arithmetic labels.  Natural units c=m=Omega=1 are
used.  The internal action contributes to the inertial mass, while a static
quadratic potential confines the accelerated trajectory.
"""

from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp


def confined_orbit(
    force: float,
    stiffness: float,
    action: float,
    n_grid: int = 2**15,
    cubic: float = 0.0,
    quartic: float = 0.0,
):
    omega = m0 = 1.0
    mass = m0 + omega * action

    def rhs(_t, y):
        x, p, theta = y
        kinetic = np.hypot(p, mass)
        return (
            p / kinetic,
            force - stiffness * x - cubic * x * x - quartic * x**3,
            omega * mass / kinetic,
        )

    def outer_turn(_t, y):
        return y[1]

    outer_turn.direction = -1
    outer_turn.terminal = True
    half = solve_ivp(
        rhs,
        (0.0, 100.0),
        np.zeros(3),
        events=outer_turn,
        method="DOP853",
        rtol=2e-13,
        atol=2e-14,
        max_step=0.02,
    )
    assert half.success and len(half.t_events[0]) == 1
    period = 2.0 * half.t_events[0][0]
    t = np.linspace(0.0, period, n_grid + 1)
    sol = solve_ivp(
        rhs,
        (0.0, period),
        np.zeros(3),
        t_eval=t,
        method="DOP853",
        rtol=2e-13,
        atol=2e-14,
        max_step=0.02,
    )
    assert sol.success
    x, p, theta = sol.y
    potential = (
        0.5 * stiffness * x * x
        + cubic * x**3 / 3.0
        + quartic * x**4 / 4.0
        - force * x
    )
    energy = np.hypot(p, mass) + potential
    mean_rate = theta[-1] / period
    orbit_rate = 2.0 * np.pi / period
    modulation = np.exp(1j * (theta[:-1] - mean_rate * t[:-1]))
    coeff = np.fft.fft(modulation) / n_grid
    indices = np.fft.fftfreq(n_grid, d=1.0 / n_grid).astype(int)
    order = np.argsort(indices)
    indices, coeff = indices[order], coeff[order]
    weights = np.abs(coeff) ** 2

    # Parseval and exact periodic return make the line decomposition auditable.
    assert abs(weights.sum() - 1.0) < 2e-12
    assert abs(x[-1]) < 2e-10 and abs(p[-1]) < 2e-10
    assert np.max(np.abs(energy - mass)) / mass < 2e-11
    assert abs(theta[-1] - mean_rate * period) < 1e-13

    keep = np.abs(indices) <= 6
    return {
        "force": force,
        "stiffness": stiffness,
        "action": action,
        "cubic": cubic,
        "quartic": quartic,
        "mass": mass,
        "period": period,
        "orbit_rate": orbit_rate,
        "mean_clock_rate": mean_rate,
        "min_instantaneous_rate": float(np.min(mass / np.hypot(p, mass))),
        "max_instantaneous_rate": float(np.max(mass / np.hypot(p, mass))),
        "return_x": float(x[-1]),
        "return_p": float(p[-1]),
        "energy_drift": float(np.max(np.abs(energy - mass)) / mass),
        "sideband_index": indices[keep].tolist(),
        "sideband_weight": weights[keep].tolist(),
        "captured_weight": float(weights[keep].sum()),
        "odd_sideband_weight": float(weights[np.abs(indices) % 2 == 1].sum()),
    }


def stationary_controls():
    """Static equilibrium and force-free clocks are exact one-line controls."""
    omega = 1.0
    # At p=0, proper and lab time coincide regardless of static position.
    equilibrium_rate = omega
    no_force_rate = omega
    return equilibrium_rate, no_force_rate


def main():
    runs = []
    for stiffness in (0.7, 1.0, 1.3):
        runs.append(confined_orbit(1.0, stiffness, 0.0))
    for action in (0.25, 1.0):
        runs.append(confined_orbit(1.0, 1.0, action))
    coarse = confined_orbit(1.0, 1.0, 0.0, 2**14)
    reference = runs[1]
    assert abs(coarse["period"] - reference["period"]) < 2e-11
    assert abs(coarse["mean_clock_rate"] - reference["mean_clock_rate"]) < 2e-11
    assert max(
        abs(np.array(coarse["sideband_weight"]) - np.array(reference["sideband_weight"]))
    ) < 2e-8

    # Confinement creates lines, but their carrier and spacing move smoothly
    # with independently varied material stiffness and internal energy.
    spacings = np.array([r["orbit_rate"] for r in runs[:3]])
    carriers = np.array([r["mean_clock_rate"] for r in runs[:3]])
    assert np.all(np.diff(spacings) > 0.0)
    assert np.ptp(spacings) > 0.15
    assert np.ptp(carriers) > 0.02

    # Seeded asymmetric positive quartic controls remain stationary but lose
    # the harmonic trap's exact half-period (even-sideband) selection.
    rng = np.random.default_rng(20261202)
    random_controls = []
    for _ in range(8):
        random_controls.append(
            confined_orbit(
                1.0,
                float(rng.uniform(0.75, 1.25)),
                0.0,
                2**14,
                cubic=float(rng.uniform(-0.12, 0.12)),
                quartic=0.05,
            )
        )
    assert reference["odd_sideband_weight"] < 1e-25
    assert max(r["odd_sideband_weight"] for r in random_controls) > 1e-8

    print("stationary_controls", stationary_controls())
    for run in runs:
        print(run)
    print("random_control_carrier_range", min(r["mean_clock_rate"] for r in random_controls), max(r["mean_clock_rate"] for r in random_controls))
    print("random_control_spacing_range", min(r["orbit_rate"] for r in random_controls), max(r["orbit_rate"] for r in random_controls))
    print("random_control_odd_weight_range", min(r["odd_sideband_weight"] for r in random_controls), max(r["odd_sideband_weight"] for r in random_controls))
    print("resolution_max_weight_change", max(
        abs(np.array(coarse["sideband_weight"]) - np.array(reference["sideband_weight"]))
    ))


if __name__ == "__main__":
    main()
