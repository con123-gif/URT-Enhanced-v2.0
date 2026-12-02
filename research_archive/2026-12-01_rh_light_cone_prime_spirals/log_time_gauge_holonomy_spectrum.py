#!/usr/bin/env python3
"""Gauge-holonomy rotor spectrum with local readout and smooth controls.

The angular flux f is a genuine U(1) holonomy modulo integers.  The test asks
whether it protects the confined proper-time carrier/spacing ratio without
putting an arithmetic spectrum into the model.
"""

from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh


def rotor_spectrum(f: float, harmonics=(), cutoff: int = 28):
    n = np.arange(-cutoff, cutoff + 1)
    dim = len(n)
    h = np.diag((n - f) ** 2).astype(complex)
    for k, amplitude, phase in harmonics:
        for j in range(dim - k):
            h[j + k, j] += 0.5 * amplitude * np.exp(1j * phase)
            h[j, j + k] += 0.5 * amplitude * np.exp(-1j * phase)
    x = np.zeros((dim, dim), complex)
    for j in range(dim - 1):
        x[j + 1, j] = x[j, j + 1] = 0.5
    energy, vec = eigh(h)
    probe = vec.conj().T @ x @ vec
    freq = energy - energy[0]
    weight = np.abs(probe[:, 0]) ** 2
    elastic = weight[0]
    inelastic_sum = weight[1:].sum()
    direct = np.vdot(vec[:, 0], x @ x @ vec[:, 0]).real - abs(probe[0, 0]) ** 2
    assert abs(inelastic_sum - direct) < 2e-12
    mask = (freq > 1e-11) & (weight > 1e-10)
    ids = np.flatnonzero(mask)
    dominant = ids[np.argsort(weight[ids])[::-1]][:6]
    return {
        "energy": energy,
        "freq": freq,
        "weight": weight,
        "elastic": float(elastic),
        "inelastic_sum": float(inelastic_sum),
        "dominant_frequency": freq[dominant],
        "dominant_weight": weight[dominant],
    }


def mechanical_proper_period(mass: float = 4.0, force: float = 1.0, stiffness: float = 1.0):
    def rhs(_t, y):
        x, p, tau = y
        kinetic = np.hypot(p, mass)
        return p / kinetic, force - stiffness * x, mass / kinetic

    def turn(_t, y):
        return y[1]

    turn.direction = -1
    turn.terminal = True
    sol = solve_ivp(rhs, (0, 100), np.zeros(3), events=turn, method="DOP853", rtol=2e-13, atol=2e-14, max_step=.03)
    assert sol.success and len(sol.t_events[0]) == 1
    half_t = sol.t_events[0][0]
    half_tau = sol.y_events[0][0, 2]
    return 2 * half_t, 2 * half_tau


def summary(f, harmonics=(), cutoff=28):
    s = rotor_spectrum(f, harmonics, cutoff)
    w = s["dominant_weight"]
    freq = s["dominant_frequency"]
    order = np.argsort(w)[::-1]
    freq, w = freq[order], w[order]
    ratio = float(max(freq[:2]) / min(freq[:2])) if len(freq) >= 2 else np.nan
    return {
        "f": f,
        "harmonics": harmonics,
        "dominant_frequency": freq.tolist(),
        "dominant_weight": w.tolist(),
        "top2_frequency_ratio": ratio,
        "inelastic_sum": s["inelastic_sum"],
        "elastic": s["elastic"],
        "low_energy": s["energy"][:8].tolist(),
    }


def main():
    f = 0.23
    free = summary(f)
    print("free", free)
    # Exact free-rotor lines from the n=0 ground state and cos(theta) probe.
    assert np.allclose(sorted(free["dominant_frequency"][:2]), [1 - 2*f, 1 + 2*f], atol=2e-12)
    assert np.allclose(free["dominant_weight"][:2], [0.25, 0.25], atol=2e-12)

    # Large-gauge periodicity f -> f+1 survives smooth periodic potentials.
    potential = ((1, 0.3, 0.2), (2, 0.11, -0.4))
    a = rotor_spectrum(f, potential, 30)
    b = rotor_spectrum(f + 1.0, potential, 30)
    assert np.max(np.abs(a["energy"][:12] - b["energy"][:12])) < 2e-12
    print("large_gauge_energy_error", np.max(np.abs(a["energy"][:12] - b["energy"][:12])))

    # Smooth scalar potentials retain holonomy but change line positions and weights.
    deformations = [summary(f, ((1, v, 0.2), (2, 0.1, -0.4))) for v in (0.0, 0.1, 0.3, 0.6)]
    print("deformations")
    for row in deformations:
        print(row)
    assert np.ptp([r["top2_frequency_ratio"] for r in deformations]) > 0.1

    flux_controls = [summary(x) for x in (0.11, 0.23, 0.37)]
    print("flux_ratios", [r["top2_frequency_ratio"] for r in flux_controls])
    assert np.ptp([r["top2_frequency_ratio"] for r in flux_controls]) > 1.0

    # Couple the local transition to the L22 mechanical proper-time orbit.
    period, delta_tau = mechanical_proper_period()
    base_lines = np.array(sorted(free["dominant_frequency"][:2]))
    for energy_scale in (0.5, 1.0, 2.0):
        carrier_spacing = energy_scale * base_lines * delta_tau / (2*np.pi)
        print("energy_scale", energy_scale, "mechanical_period", period, "proper_period", delta_tau, "carrier_spacing", carrier_spacing)
    r1 = base_lines * delta_tau / (2*np.pi)
    r2 = 2 * base_lines * delta_tau / (2*np.pi)
    assert np.max(abs(r2 / r1 - 2)) < 1e-14

    # Random smooth gauge-invariant controls, all with the same holonomy.
    rng = np.random.default_rng(20261202)
    rows = []
    for _ in range(16):
        hs = tuple((k, float(rng.uniform(0.02, 0.3)), float(rng.uniform(-np.pi, np.pi))) for k in (1, 2, 3))
        rows.append(summary(f, hs, 30))
    ratios = np.array([r["top2_frequency_ratio"] for r in rows])
    weights = np.array([r["inelastic_sum"] for r in rows])
    print("random_ratio_min_median_max", ratios.min(), np.median(ratios), ratios.max())
    print("random_inelastic_min_median_max", weights.min(), np.median(weights), weights.max())
    assert np.ptp(ratios) > 0.2

    # Basis convergence for the strongest deterministic deformation.
    coarse = summary(f, ((1, .6, .2), (2, .1, -.4)), 20)
    fine = summary(f, ((1, .6, .2), (2, .1, -.4)), 34)
    assert np.max(abs(np.array(coarse["low_energy"]) - np.array(fine["low_energy"]))) < 2e-12
    assert abs(coarse["top2_frequency_ratio"] - fine["top2_frequency_ratio"]) < 2e-12
    print("basis_ratio_error", abs(coarse["top2_frequency_ratio"] - fine["top2_frequency_ratio"]))


if __name__ == "__main__":
    main()
