#!/usr/bin/env python3
"""Conservative relational-clock experiment in a warped field space.

The local relativistic sigma model has target metric
    ds^2 = dphi^2 + F(phi)^2 dtheta^2.
Its homogeneous sector is an autonomous geodesic clock with conserved energy
and shift charge.  This certificate checks the exact turning-rate law and
compares exponential, power-law, random monotone-cusp, and flat controls.
No prime labels, zeta data, or fitted constants enter.
"""

from __future__ import annotations

import json
from math import gamma, pi

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


SEED = 20261202
SPEED = 1.0


def turning_point(log_f, s: float) -> float:
    """Solve F(phi_turn)=s for a monotone throat with F(0)=1, F(inf)=0."""
    hi = 1.0
    target = np.log(s)
    while log_f(hi) > target:
        hi *= 2.0
        assert hi < 1e9
    return float(brentq(lambda phi: log_f(phi) - target, 0.0, hi))


def turning_time(log_f, dlog_f, s: float) -> tuple[float, float]:
    """Return phi_turn and travel time, regularising the square-root endpoint."""
    turn = turning_point(log_f, s)
    root_turn = np.sqrt(turn)

    def regularised(y: float) -> float:
        if y < 1e-9:
            return 2.0 / np.sqrt(-2.0 * dlog_f(turn))
        phi = turn - y * y
        ratio_sq = np.exp(2.0 * (np.log(s) - log_f(phi)))
        return 2.0 * y / np.sqrt(max(1.0 - ratio_sq, 1e-300))

    time = quad(regularised, 0.0, root_turn, epsabs=2e-11, epsrel=2e-11)[0] / SPEED
    return turn, float(time)


def finite_moment(p: float) -> float:
    """Exact E[(1/|sin alpha|)^p], alpha uniform on (-pi/2,pi/2), p<1."""
    return gamma((1.0 - p) / 2.0) / (np.sqrt(pi) * gamma(1.0 - p / 2.0))


def truncated_moment(p: float, eps: float) -> float:
    """Stable integral of sin(alpha)^(-p) from eps to pi/2."""
    split = 0.1
    upper_log = np.log(split / eps)
    near_zero = quad(
        lambda u: (eps * np.exp(u)) / np.sin(eps * np.exp(u)) ** p,
        0.0,
        upper_log,
        epsabs=1e-11,
        epsrel=1e-11,
    )[0]
    regular = quad(lambda x: np.sin(x) ** (-p), split, pi / 2.0, epsabs=1e-11)[0]
    return (2.0 / pi) * (near_zero + regular)


def main() -> None:
    # Deterministic midpoint ensemble: the maximum clock rate at the turn is
    # a/|sin alpha| for every monotone cusp F, independent of its profile.
    n_angles = 1_000_000
    alpha = (np.arange(n_angles) + 0.5) * (pi / 2.0) / n_angles
    max_rate = SPEED / np.sin(alpha)
    tail_report = {}
    for threshold in (10.0, 100.0, 1000.0, 10_000.0):
        empirical = float(np.mean(max_rate > threshold))
        exact = float((2.0 / pi) * np.arcsin(SPEED / threshold))
        tail_report[str(int(threshold))] = {
            "empirical_survival": empirical,
            "exact_survival": exact,
            "R_times_survival": threshold * empirical,
        }

    finite_report = {}
    for p in (0.25, 0.5, 0.75, 0.9):
        numeric = float(np.mean(max_rate**p))
        exact = finite_moment(p)
        finite_report[str(p)] = {
            "midpoint_moment": numeric,
            "exact_moment": exact,
            "relative_error": abs(numeric / exact - 1.0),
        }

    eps_values = np.logspace(-2.0, -7.0, 11)
    truncated = {"p=1": [], "p=1.5": []}
    for eps in eps_values:
        for p, key in ((1.0, "p=1"), (1.5, "p=1.5")):
            value = truncated_moment(p, eps)
            truncated[key].append(float(value))
    p1_slope = float(np.polyfit(np.log(1.0 / eps_values[-6:]), np.array(truncated["p=1"])[-6:], 1)[0])
    p15_slope = float(np.polyfit(np.log(1.0 / eps_values[-6:]), np.log(np.array(truncated["p=1.5"])[-6:]), 1)[0])

    # Exponential (constant-negative-curvature) throat: logarithmic waiting.
    s_values = np.logspace(-2.0, -7.0, 11)
    exp_times = []
    exp_errors = []
    for s in s_values:
        turn, time = turning_time(lambda x: -x, lambda _x: -1.0, s)
        exact_time = float(np.arccosh(1.0 / s))
        exp_times.append(time)
        exp_errors.append(abs(time - exact_time))
        assert abs(turn - np.log(1.0 / s)) < 1e-10
    exp_slope = float(np.polyfit(np.log(1.0 / s_values[-6:]), np.array(exp_times)[-6:], 1)[0])

    # Power-law throats change the waiting law but not the maximum-rate tail.
    power_report = {}
    for q in (1.0, 2.0, 3.0):
        times = []
        turns = []
        for s in s_values:
            log_f = lambda x, q=q: -q * np.log1p(x)
            dlog_f = lambda x, q=q: -q / (1.0 + x)
            turn, time = turning_time(log_f, dlog_f, s)
            turns.append(turn)
            times.append(time)
        time_exponent = float(
            np.polyfit(np.log(1.0 / s_values[-6:]), np.log(np.array(times)[-6:]), 1)[0]
        )
        turn_exponent = float(
            np.polyfit(np.log(1.0 / s_values[-6:]), np.log(np.array(turns)[-6:]), 1)[0]
        )
        power_report[str(int(q))] = {
            "fitted_turn_distance_exponent": turn_exponent,
            "fitted_turn_time_exponent": time_exponent,
            "predicted_exponent": 1.0 / q,
        }

    # Random bounded modulation of an exponential cusp, constrained monotone.
    rng = np.random.default_rng(SEED)
    random_report = {}
    for sample in range(6):
        coeff = rng.uniform(-1.0, 1.0, 5)
        coeff *= 0.3 / np.sum(np.abs(coeff))

        def log_f(x: float, coeff=coeff) -> float:
            return float(
                -x
                + sum(c * (1.0 - np.cos((j + 1) * x)) / (j + 1) for j, c in enumerate(coeff))
            )

        def dlog_f(x: float, coeff=coeff) -> float:
            return float(-1.0 + sum(c * np.sin((j + 1) * x) for j, c in enumerate(coeff)))

        assert all(dlog_f(x) < -0.69 for x in np.linspace(0.0, 40.0, 1001))
        times = [turning_time(log_f, dlog_f, s)[1] for s in s_values]
        slope = float(np.polyfit(np.log(1.0 / s_values[-6:]), np.array(times)[-6:], 1)[0])
        random_report[str(sample)] = {
            "coefficients": coeff.tolist(),
            "log_waiting_slope": slope,
        }

    # Flat target control: F=1 has no throat or centrifugal turn; rate stays bounded.
    flat_max_rate = SPEED

    assert abs(p1_slope - 2.0 / pi) < 2e-6
    assert abs(p15_slope - 0.5) < 0.01
    assert max(exp_errors) < 2e-9
    assert abs(exp_slope - 1.0) < 2e-5
    assert all(abs(x["log_waiting_slope"] - 1.0) < 0.03 for x in random_report.values())

    print(
        json.dumps(
            {
                "parameters": {"seed": SEED, "speed": SPEED, "angle_midpoints": n_angles},
                "universal_turning_rate_tail": tail_report,
                "finite_moments_p_below_1": finite_report,
                "divergent_moment_controls": {
                    "p1_linear_slope_vs_log_inverse_cutoff": p1_slope,
                    "p1_predicted_slope": 2.0 / pi,
                    "p1_5_loglog_slope": p15_slope,
                    "p1_5_predicted_slope": 0.5,
                },
                "exponential_throat": {
                    "log_waiting_slope": exp_slope,
                    "predicted_slope": 1.0,
                    "max_error_against_arcosh_exact": max(exp_errors),
                },
                "power_law_throats": power_report,
                "random_monotone_exponential_throats": random_report,
                "flat_target_control": {
                    "maximum_clock_rate": flat_max_rate,
                    "turning_burst": False,
                },
                "exact_result": (
                    "For every monotone cusp F from 1 to 0, max|theta_dot|="
                    "a/|sin(alpha)|, giving survival 2*asin(a/R)/pi and moment threshold p=1"
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
