#!/usr/bin/env python3
"""Test whether a conserved many-body U(1) charge protects the L22 line ratio.

An internal DNLS ring evolves in the proper time of a reciprocally coupled
relativistic body.  Its energy contributes to the body's invariant mass.
No arithmetic labels or target frequencies enter the Hamiltonian.
"""

from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp


def dnls_energy(z: np.ndarray, omega: float, hopping: float, nonlinear: float) -> float:
    return float(
        omega * np.vdot(z, z).real
        - 2.0 * hopping * np.real(np.vdot(z, np.roll(z, -1)))
        + 0.5 * nonlinear * np.sum(np.abs(z) ** 4)
    )


def pure_mode_data(
    n: int = 6,
    mode: int = 1,
    charge: float = 1.0,
    omega: float = 3.0,
    hopping: float = 0.4,
    nonlinear: float = 0.2,
    stiffness: float = 1.0,
    force: float = 1.0,
    target_mass: float = 4.0,
    n_grid: int = 2**14,
):
    q = 2.0 * np.pi * mode / n
    chemical = omega - 2.0 * hopping * np.cos(q) + nonlinear * charge / n
    internal_energy = (
        (omega - 2.0 * hopping * np.cos(q)) * charge
        + 0.5 * nonlinear * charge * charge / n
    )
    ballast = target_mass - internal_energy
    assert ballast > 0.0
    mass = ballast + internal_energy

    def rhs(_t, y):
        x, p, tau = y
        kinetic = np.hypot(p, mass)
        return p / kinetic, force - stiffness * x, mass / kinetic

    def outer_turn(_t, y):
        return y[1]

    outer_turn.direction = -1
    outer_turn.terminal = True
    half = solve_ivp(
        rhs, (0.0, 100.0), np.zeros(3), events=outer_turn, method="DOP853",
        rtol=2e-13, atol=2e-14, max_step=0.03,
    )
    assert half.success and len(half.t_events[0]) == 1
    period = 2.0 * half.t_events[0][0]
    t = np.linspace(0.0, period, n_grid + 1)
    sol = solve_ivp(
        rhs, (0.0, period), np.zeros(3), t_eval=t, method="DOP853",
        rtol=2e-13, atol=2e-14, max_step=0.03,
    )
    x, p, tau = sol.y
    potential = 0.5 * stiffness * x * x - force * x
    energy = np.hypot(p, mass) + potential
    delta_tau = tau[-1]
    orbit_rate = 2.0 * np.pi / period
    carrier = chemical * delta_tau / period
    ratio = carrier / orbit_rate

    # Exact sideband decomposition for the local Bloch-mode signal.
    modulation = np.exp(-1j * chemical * (tau[:-1] - delta_tau * t[:-1] / period))
    coeff = np.fft.fft(modulation) / n_grid
    index = np.fft.fftfreq(n_grid, d=1.0 / n_grid).astype(int)
    weights = np.abs(coeff) ** 2
    assert abs(weights.sum() - 1.0) < 2e-12
    assert np.sum(weights[np.abs(index) % 2 == 1]) < 1e-24
    assert np.max(np.abs(energy - mass)) / mass < 2e-12
    assert abs(x[-1]) < 2e-9 and abs(p[-1]) < 2e-9
    return {
        "n": n,
        "mode": mode,
        "charge": charge,
        "hopping": hopping,
        "nonlinear": nonlinear,
        "stiffness": stiffness,
        "internal_energy": internal_energy,
        "ballast": ballast,
        "mass": mass,
        "chemical": chemical,
        "period": period,
        "proper_period": delta_tau,
        "orbit_rate": orbit_rate,
        "carrier": carrier,
        "carrier_spacing_ratio": ratio,
        "energy_drift": float(np.max(np.abs(energy - mass)) / mass),
        "odd_weight": float(np.sum(weights[np.abs(index) % 2 == 1])),
    }


def nonlinear_reciprocal_control(seed: int = 20261202):
    """Integrate a generic DNLS state with full reciprocal mass coupling."""
    rng = np.random.default_rng(seed)
    n = 6
    omega, hopping, nonlinear = 3.0, 0.4, 0.2
    force = stiffness = 1.0
    ballast = 1.0
    z0 = rng.normal(size=n) + 1j * rng.normal(size=n)
    z0 /= np.linalg.norm(z0)
    hint0 = dnls_energy(z0, omega, hopping, nonlinear)
    mass0 = ballast + hint0
    assert mass0 > 0.0
    y0 = np.r_[0.0, 0.0, z0.real, z0.imag]

    def rhs(_t, y):
        x, p = y[:2]
        z = y[2:2+n] + 1j * y[2+n:]
        hint = dnls_energy(z, omega, hopping, nonlinear)
        mass = ballast + hint
        kinetic = np.hypot(p, mass)
        proper_rate = mass / kinetic
        grad = omega * z - hopping * (np.roll(z, 1) + np.roll(z, -1)) + nonlinear * np.abs(z)**2 * z
        dz = -1j * proper_rate * grad
        return np.r_[p / kinetic, force - stiffness * x, dz.real, dz.imag]

    t = np.linspace(0.0, 80.0, 4001)
    sol = solve_ivp(rhs, (0.0, 80.0), y0, t_eval=t, method="DOP853", rtol=2e-11, atol=2e-12, max_step=0.03)
    assert sol.success
    x, p = sol.y[:2]
    z = sol.y[2:2+n] + 1j * sol.y[2+n:]
    charge = np.sum(np.abs(z)**2, axis=0)
    hint = np.array([dnls_energy(z[:, j], omega, hopping, nonlinear) for j in range(z.shape[1])])
    mass = ballast + hint
    total = np.hypot(p, mass) + 0.5 * stiffness * x*x - force*x
    metrics = {
        "charge_drift": float(np.max(np.abs(charge-charge[0])) / charge[0]),
        "internal_energy_drift": float(np.max(np.abs(hint-hint[0])) / abs(hint[0])),
        "total_energy_drift": float(np.max(np.abs(total-total[0])) / abs(total[0])),
    }
    assert max(metrics.values()) < 2e-9
    return metrics


def main():
    baseline = pure_mode_data()
    print("baseline", baseline)

    stiffness_runs = [pure_mode_data(stiffness=k) for k in (0.7, 1.0, 1.3)]
    hopping_runs = [pure_mode_data(hopping=k) for k in (0.2, 0.4, 0.6)]
    charge_runs = [pure_mode_data(charge=q, target_mass=8.0) for q in (0.5, 1.0, 2.0)]
    print("stiffness_ratios", [r["carrier_spacing_ratio"] for r in stiffness_runs])
    print("mass_matched_hopping_ratios", [r["carrier_spacing_ratio"] for r in hopping_runs])
    print("charge_ratios", [r["carrier_spacing_ratio"] for r in charge_runs])

    # The U(1) charge and total mass are fixed in the hopping comparison, yet
    # the ratio moves: conservation alone does not protect the line ratio.
    assert all(abs(r["mass"] - 4.0) < 1e-14 for r in hopping_runs)
    assert np.ptp([r["carrier_spacing_ratio"] for r in hopping_runs]) > 0.5
    assert np.ptp([r["carrier_spacing_ratio"] for r in stiffness_runs]) > 0.5

    rng = np.random.default_rng(20261202)
    controls = []
    for _ in range(12):
        controls.append(pure_mode_data(
            n=int(rng.integers(4, 10)),
            mode=1,
            charge=float(rng.uniform(0.4, 1.6)),
            hopping=float(rng.uniform(0.15, 0.65)),
            nonlinear=float(rng.uniform(0.0, 0.35)),
            stiffness=float(rng.uniform(0.65, 1.35)),
        ))
    ratios = np.array([r["carrier_spacing_ratio"] for r in controls])
    print("random_ratio_min_median_max", float(ratios.min()), float(np.median(ratios)), float(ratios.max()))
    assert np.ptp(ratios) > 1.0
    print("nonlinear_reciprocal_control", nonlinear_reciprocal_control())


if __name__ == "__main__":
    main()
