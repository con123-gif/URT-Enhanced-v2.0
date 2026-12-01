#!/usr/bin/env python3
"""Finite-time quadratic scattering on logarithmic scale modes.

No prime list enters the dynamics.  Modes are labelled by scale factors
n=2,...,N.  The candidate physical spectrum is omega_n=log(n), derived from
composition of dilations.  A generic quadratic interaction can convert two
input waves into one output wave.  Its finite-time line shape is

    sinc^2((omega_a + omega_b - omega_c) * tau / 2).

For omega_n=log(n), exact resonance is equivalent to a*b=c.  Therefore modes
with no exact incoming resonance should be precisely primes.  This script tests
that prediction and compares against jittered-log, random density-matched and
golden harmonic spectra.

The line-shape calculation is a weak-coupling observable, not an RH test or a
laboratory validation.
"""

from __future__ import annotations

import json
import math

import numpy as np


SEED = 20261201
N_MODE = 256
NU0 = 1.0
OBSERVATION_TIME = 4.0 * N_MODE / NU0
BRIGHT_THRESHOLD = 0.5
RANDOM_REPLICATES = 16
JITTER_LEVELS = [1.0e-5, 1.0e-4, 1.0e-3]


def prime_mask(n_max: int) -> np.ndarray:
    mask = np.ones(n_max + 1, dtype=bool)
    mask[:2] = False
    for p in range(2, int(math.isqrt(n_max)) + 1):
        if mask[p]:
            mask[p * p :: p] = False
    return mask


def transition_scores(omega: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Maximum and mean finite-time pair-production line shape per mode.

    omega has entries for mode labels 0,...,N, although only labels >=2 are
    used.  Parents satisfy 2 <= a <= b < c.
    """

    maximum = np.zeros(omega.size, dtype=np.float64)
    mean = np.zeros(omega.size, dtype=np.float64)
    for c in range(2, omega.size):
        a, b = np.triu_indices(c - 2)
        a = a + 2
        b = b + 2
        detuning = omega[a] + omega[b] - omega[c]
        # numpy.sinc(x)=sin(pi*x)/(pi*x).
        line = np.sinc(detuning * OBSERVATION_TIME / (2.0 * np.pi)) ** 2
        if line.size:
            maximum[c] = float(np.max(line))
            mean[c] = float(np.mean(line))
    return maximum, mean


def classification_summary(
    maximum: np.ndarray, is_prime: np.ndarray
) -> dict[str, object]:
    labels = np.arange(2, maximum.size)
    prime = is_prime[labels]
    composite = ~prime
    predicted_composite = maximum[labels] >= BRIGHT_THRESHOLD
    prime_dark = ~predicted_composite[prime]
    composite_bright = predicted_composite[composite]
    balanced = 0.5 * (
        float(np.mean(prime_dark)) + float(np.mean(composite_bright))
    )
    return {
        "prime_count": int(np.sum(prime)),
        "composite_count": int(np.sum(composite)),
        "prime_dark_rate": float(np.mean(prime_dark)),
        "composite_bright_rate": float(np.mean(composite_bright)),
        "balanced_accuracy": balanced,
        "max_prime_score": float(np.max(maximum[labels][prime])),
        "min_composite_score": float(np.min(maximum[labels][composite])),
        "median_prime_score": float(np.median(maximum[labels][prime])),
        "median_composite_score": float(np.median(maximum[labels][composite])),
        "predicted_dark_labels": labels[~predicted_composite].tolist(),
    }


def sample_density_matched(
    count: int,
    omega_min: float,
    omega_max: float,
    rng: np.random.Generator,
    stratified: bool,
) -> np.ndarray:
    """Sample rho(omega) proportional to exp(omega)/omega."""

    grid = np.linspace(omega_min, omega_max, 100_000)
    density = np.exp(grid) / grid
    dx = grid[1] - grid[0]
    cdf = np.empty_like(grid)
    cdf[0] = 0.0
    cdf[1:] = np.cumsum((density[1:] + density[:-1]) * (0.5 * dx))
    cdf /= cdf[-1]
    if stratified:
        q = (np.arange(count, dtype=np.float64) + rng.random(count)) / count
    else:
        q = np.sort(rng.random(count))
    return np.interp(q, cdf, grid)


def control_ensemble_summary(rows: list[dict[str, object]]) -> dict[str, object]:
    numeric_keys = [
        "prime_dark_rate",
        "composite_bright_rate",
        "balanced_accuracy",
        "max_prime_score",
        "min_composite_score",
        "median_prime_score",
        "median_composite_score",
    ]
    return {
        "replicates": len(rows),
        "mean": {
            key: float(np.mean([float(row[key]) for row in rows]))
            for key in numeric_keys
        },
        "sd": {
            key: float(np.std([float(row[key]) for row in rows], ddof=1))
            for key in numeric_keys
        },
    }


def main() -> None:
    rng = np.random.default_rng(SEED)
    labels = np.arange(N_MODE + 1, dtype=np.float64)
    is_prime = prime_mask(N_MODE)

    omega_log = np.zeros(N_MODE + 1)
    omega_log[2:] = NU0 * np.log(labels[2:])
    max_log, mean_log = transition_scores(omega_log)
    exact_summary = classification_summary(max_log, is_prime)

    jittered = {}
    for epsilon in JITTER_LEVELS:
        omega = omega_log.copy()
        omega[2:] += epsilon * rng.standard_normal(N_MODE - 1)
        maximum, _ = transition_scores(omega)
        jittered[f"{epsilon:.0e}"] = classification_summary(maximum, is_prime)

    golden = np.zeros(N_MODE + 1)
    golden[2:] = labels[2:] * math.log((1.0 + math.sqrt(5.0)) / 2.0)
    max_golden, _ = transition_scores(golden)
    golden_summary = classification_summary(max_golden, is_prime)

    poisson_rows = []
    stratified_rows = []
    for _ in range(RANDOM_REPLICATES):
        for stratified, destination in [
            (False, poisson_rows),
            (True, stratified_rows),
        ]:
            sampled = sample_density_matched(
                N_MODE - 1,
                math.log(2.0),
                math.log(N_MODE),
                rng,
                stratified,
            )
            omega = np.zeros(N_MODE + 1)
            omega[2:] = sampled
            maximum, _ = transition_scores(omega)
            destination.append(classification_summary(maximum, is_prime))

    # Rigorous finite-time prime bound from integer spacing:
    # |log(m/p)| >= log(1+1/N), and sinc^2(x) <= 1/x^2.
    x_min = (
        OBSERVATION_TIME
        * NU0
        * math.log(1.0 + 1.0 / N_MODE)
        / 2.0
    )
    theoretical_prime_upper_bound = 1.0 / (x_min * x_min)

    # Explicit exact-resonance audit independent of the score threshold.
    exact_composites = []
    exact_dark = []
    for c in range(2, N_MODE + 1):
        has_factorization = any(c % a == 0 for a in range(2, int(math.sqrt(c)) + 1))
        if has_factorization:
            exact_composites.append(c)
        else:
            exact_dark.append(c)

    output = {
        "status": "local_executed_control_not_ci_not_physical_validation",
        "seed": SEED,
        "n_mode": N_MODE,
        "nu0": NU0,
        "observation_time": OBSERVATION_TIME,
        "bright_threshold": BRIGHT_THRESHOLD,
        "model": {
            "spectrum": "omega_n = nu0 log(n)",
            "interaction": "quadratic sum-frequency mixing",
            "line_shape": "sinc^2((omega_a+omega_b-omega_c) tau/2)",
            "hamiltonian_form": (
                "sum omega_n |a_n|^2 + g sum "
                "(a_a a_b conjugate(a_c) + conjugate)"
            ),
        },
        "log_integer_spectrum": {
            "classification": exact_summary,
            "theoretical_prime_score_upper_bound": theoretical_prime_upper_bound,
            "largest_absolute_exact_resonance_error": float(
                np.max(
                    [
                        abs(omega_log[a] + omega_log[c // a] - omega_log[c])
                        for c in exact_composites
                        for a in range(2, int(math.sqrt(c)) + 1)
                        if c % a == 0
                    ]
                )
            ),
            "dark_labels_from_factorization_audit": exact_dark,
            "dark_labels_equal_sieve_primes": exact_dark
            == np.flatnonzero(is_prime).tolist(),
            "mean_score_prime": float(np.mean(mean_log[2:][is_prime[2:]])),
            "mean_score_composite": float(np.mean(mean_log[2:][~is_prime[2:]])),
        },
        "jittered_log_spectrum": jittered,
        "golden_harmonic_control": golden_summary,
        "poisson_density_control": control_ensemble_summary(poisson_rows),
        "stratified_density_control": control_ensemble_summary(stratified_rows),
        "limitations": [
            "finite weak-coupling line shape, not nonlinear long-time dynamics",
            "uniform mode-overlap coupling assumed",
            "logarithmic scale spectrum postulated from dilation composition",
            "no zeta zeros, RH, or golden frequency used in the candidate model",
        ],
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
