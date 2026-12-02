#!/usr/bin/env python3
"""Certificate for the reciprocal relativistic proper-time clock in LOG_TIME L21.

No prime, zeta, or fitted spectral data enter this model.  Natural units c=1
are used in the numerical checks.  The internal action contributes to the
inertial mass, so the clock is reciprocal rather than a prescribed phase.
"""

from __future__ import annotations

import numpy as np
from scipy.integrate import cumulative_trapezoid, quad, solve_ivp


def accelerated_clock(J: float, t_end: float = 1.0e4) -> dict[str, float]:
    """Integrate Hamilton's equations and compare with their exact solution."""
    m0 = omega = force = 1.0
    mass = m0 + omega * J

    def rhs(_t: float, y: np.ndarray) -> np.ndarray:
        x, p, theta = y
        kinetic_energy = np.hypot(p, mass)
        return np.array([p / kinetic_energy, force, omega * mass / kinetic_energy])

    sample = np.unique(np.r_[np.linspace(0.0, 20.0, 401), np.geomspace(20.1, t_end, 1200)])
    sol = solve_ivp(
        rhs,
        (0.0, t_end),
        np.zeros(3),
        t_eval=sample,
        method="DOP853",
        rtol=2.0e-12,
        atol=2.0e-13,
    )
    assert sol.success
    t = sol.t
    x, p, theta = sol.y
    z = force * t / mass
    p_exact = force * t
    x_exact = mass / force * (np.sqrt(1.0 + z * z) - 1.0)
    theta_exact = omega * mass / force * np.arcsinh(z)
    hamiltonian = np.hypot(p, mass) - force * x

    phase_scale = omega * mass / force
    lab_frequency = omega * mass / np.hypot(p, mass)
    late = t > 100.0 * mass / force
    log_residual = theta[late] - phase_scale * np.log(2.0 * force * t[late] / mass)

    metrics = {
        "J": J,
        "mass": mass,
        "p_error": float(np.max(np.abs(p - p_exact))),
        "x_error": float(np.max(np.abs(x - x_exact))),
        "theta_error": float(np.max(np.abs(theta - theta_exact))),
        "energy_drift": float(np.max(np.abs(hamiltonian - mass)) / mass),
        "late_log_residual": float(np.max(np.abs(log_residual))),
        "late_chirp_invariant_error": float(
            np.max(np.abs(t[late] * lab_frequency[late] / phase_scale - 1.0))
        ),
    }
    assert metrics["p_error"] < 2.0e-10
    assert metrics["x_error"] < 2.0e-7
    assert metrics["theta_error"] < 2.0e-9
    assert metrics["energy_drift"] < 2.0e-7
    assert metrics["late_log_residual"] < 5.0e-5
    assert metrics["late_chirp_invariant_error"] < 5.0e-5
    return metrics


def power_law_controls() -> dict[str, float]:
    """Compare p(t)=t^nu controls without changing the clock law."""
    t = np.geomspace(1.0e-8, 1.0e6, 120_000)
    out: dict[str, float] = {}
    for nu in (0.5, 1.0, 1.5):
        rate = 1.0 / np.sqrt(1.0 + t ** (2.0 * nu))
        phase = cumulative_trapezoid(rate, t, initial=0.0)
        phase += quad(lambda s: 1.0 / np.sqrt(1.0 + s ** (2.0 * nu)), 0.0, t[0])[0]
        if nu == 0.5:
            out["nu_0.5_power_ratio"] = float(phase[-1] / (2.0 * np.sqrt(t[-1])))
        elif nu == 1.0:
            out["nu_1_log_error"] = float(abs(phase[-1] - np.arcsinh(t[-1])))
        else:
            limit = quad(lambda s: 1.0 / np.sqrt(1.0 + s**3), 0.0, np.inf, epsabs=2e-12)[0]
            out["nu_1.5_tail_ratio"] = float((limit - phase[-1]) * np.sqrt(t[-1]) / 2.0)
    assert abs(out["nu_0.5_power_ratio"] - 1.0) < 3.0e-3
    assert out["nu_1_log_error"] < 2.0e-6
    assert abs(out["nu_1.5_tail_ratio"] - 1.0) < 3.0e-3
    return out


def telegraph_controls(seed: int = 20261202) -> dict[str, list[float]]:
    """Biased and zero-mean local-force controls, using the same clock law."""
    rng = np.random.default_rng(seed)
    ensemble = 256
    n_max = 2**16
    horizons = np.array([2**k for k in range(9, 17)])
    signs = rng.choice(np.array([-1.0, 1.0]), size=(ensemble, n_max))

    results: dict[str, list[float]] = {}
    for label, increments in (
        ("biased", 1.0 + 0.5 * signs),
        ("zero_mean", signs),
    ):
        p = np.zeros(ensemble)
        phase = np.zeros(ensemble)
        means = []
        cursor = 0
        for horizon in horizons:
            for j in range(cursor, horizon):
                p += increments[:, j]
                phase += 1.0 / np.sqrt(1.0 + p * p)
            cursor = horizon
            means.append(float(np.mean(phase)))
        means_arr = np.array(means)
        results[label + "_phase"] = means
        if label == "biased":
            ratios = means_arr / np.log(horizons)
            results["biased_log_ratio"] = ratios.tolist()
            assert abs(ratios[-1] - 1.0) < 0.08
        else:
            ratios = means_arr / (np.sqrt(horizons) * np.log(horizons))
            results["zero_mean_sqrtlog_ratio"] = ratios.tolist()
            # A zero-drift random force is parametrically faster than log time.
            growth = means_arr[-1] / means_arr[-3]
            log_growth = np.log(horizons[-1]) / np.log(horizons[-3])
            assert growth > 1.5 * log_growth
            assert 0.25 < ratios[-1] < 1.5
    return results


def main() -> None:
    print("accelerated_clock")
    for J in (0.0, 0.25, 1.0):
        print(accelerated_clock(J))
    print("power_law_controls", power_law_controls())
    random_metrics = telegraph_controls()
    for key, value in random_metrics.items():
        print(key, value)


if __name__ == "__main__":
    main()
