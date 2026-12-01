#!/usr/bin/env python3
"""Controlled oscillator-bath test for the log-time RH project.

This does not use zeta zeros or fitted constants.  It compares:
  1. base frequencies log(p), p prime;
  2. Bernoulli-thinned log(n), inclusion probability 1/log(n);
  3. every log(n);
  4. a polynomial density of frequencies in log-space.

Each base oscillator has a harmonic ladder k*omega and coupling g=omega.
The conserved free dynamics is da_(j,k)/dt = -i*k*omega_j*a_(j,k).
The initial ensemble gives harmonic weight exp(-sigma*k*omega_j), so the
diagonal force variance is

    sum_j omega_j^2 / (exp(2*sigma*omega_j) - 1).

The script measures cutoff scaling and a finite-time coherent wave observable.
Finite numerics test the analytic density-of-states prediction; they are not an
RH test and do not establish a physical realization.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass

import numpy as np


SEED = 20261201
N_MAX = 2_000_000
CUTOFFS = np.array(
    [1_000, 3_000, 10_000, 30_000, 100_000, 300_000, 1_000_000, N_MAX],
    dtype=np.int64,
)
SIGMAS = np.array([0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.70])
THIN_REPLICATES = 12

# The wave test is deliberately separate from the cutoff fit.
WAVE_N_MAX = 200_000
WAVE_SIGMA = 0.50
WAVE_HARMONIC_CUTOFF = 20.0
WAVE_TIME_WINDOWS = {
    "20_200": np.linspace(20.0, 200.0, 512),
    "200_2000": np.linspace(200.0, 2000.0, 512),
}
WAVE_RANDOM_REPLICATES = 6


def prime_mask(n_max: int) -> np.ndarray:
    mask = np.ones(n_max + 1, dtype=bool)
    mask[:2] = False
    for p in range(2, int(math.isqrt(n_max)) + 1):
        if mask[p]:
            mask[p * p :: p] = False
    return mask


def cumulative_at(values: np.ndarray, cutoffs: np.ndarray) -> np.ndarray:
    csum = np.cumsum(values, dtype=np.float64)
    # values index 0 corresponds to n=2.
    return csum[cutoffs - 2]


def last_log_slope(energies: np.ndarray) -> float:
    omega = np.log(CUTOFFS[-4:].astype(np.float64))
    return float(np.polyfit(omega, np.log(energies[-4:]), 1)[0])


def polynomial_frequency_control(sigma: float) -> np.ndarray:
    """Integral of omega^4/(exp(2 sigma omega)-1) d omega.

    This represents base-mode density rho(omega)=omega^2 and coupling
    g(omega)=omega.  It has no positive critical sigma.
    """

    omega_max = float(np.log(CUTOFFS[-1]))
    grid = np.linspace(math.log(2.0), omega_max, 250_000)
    integrand = grid**4 / np.expm1(2.0 * sigma * grid)
    dx = grid[1] - grid[0]
    trap = np.empty_like(grid)
    trap[0] = 0.0
    trap[1:] = np.cumsum((integrand[1:] + integrand[:-1]) * (0.5 * dx))
    return np.interp(np.log(CUTOFFS.astype(np.float64)), grid, trap)


def sample_exponential_log_density(
    count: int,
    omega_min: float,
    omega_max: float,
    rng: np.random.Generator,
    stratified: bool,
) -> np.ndarray:
    """Sample rho(omega) proportional to exp(omega)/omega without primes."""

    grid = np.linspace(omega_min, omega_max, 200_000)
    density = np.exp(grid) / grid
    dx = grid[1] - grid[0]
    cdf = np.empty_like(grid)
    cdf[0] = 0.0
    cdf[1:] = np.cumsum((density[1:] + density[:-1]) * (0.5 * dx))
    cdf /= cdf[-1]
    if stratified:
        quantiles = (np.arange(count, dtype=np.float64) + rng.random(count)) / count
    else:
        quantiles = rng.random(count)
    return np.interp(quantiles, cdf, grid)


def sample_thinned_integer_logs(
    n_max: int, rng: np.random.Generator
) -> np.ndarray:
    """Random subset of integer labels with inclusion probability 1/log(n)."""

    labels = np.arange(2, n_max + 1, dtype=np.float64)
    omega = np.log(labels)
    selected = rng.random(omega.size) < np.minimum(1.0, 1.0 / omega)
    return omega[selected]


def harmonic_modes(base_omega: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    frequencies: list[np.ndarray] = []
    amplitudes: list[np.ndarray] = []
    for omega in base_omega:
        k_max = int(WAVE_HARMONIC_CUTOFF // omega)
        if k_max < 1:
            continue
        k = np.arange(1, k_max + 1, dtype=np.float64)
        frequencies.append(k * omega)
        amplitudes.append(omega * np.exp(-WAVE_SIGMA * k * omega))
    return np.concatenate(frequencies), np.concatenate(amplitudes)


def coherent_wave_stat(
    base_omega: np.ndarray, times: np.ndarray
) -> dict[str, float]:
    freq, amp = harmonic_modes(base_omega)
    field = np.zeros(times.size, dtype=np.complex128)
    for start in range(0, freq.size, 512):
        stop = min(start + 512, freq.size)
        field += np.sum(
            amp[start:stop, None]
            * np.exp(-1j * freq[start:stop, None] * times[None, :]),
            axis=0,
        )
    diagonal = float(np.dot(amp, amp))
    coherence = np.abs(field) ** 2 / diagonal
    return {
        "harmonic_modes": int(freq.size),
        "mean_normalized_intensity": float(np.mean(coherence)),
        "median_normalized_intensity": float(np.median(coherence)),
        "p95_normalized_intensity": float(np.quantile(coherence, 0.95)),
        "max_normalized_intensity": float(np.max(coherence)),
    }


def main() -> None:
    rng = np.random.default_rng(SEED)
    n = np.arange(2, N_MAX + 1, dtype=np.float64)
    logn = np.log(n)
    primes = prime_mask(N_MAX)[2:]

    cutoff_results: dict[str, dict[str, object]] = {}
    for sigma in SIGMAS:
        base_weight = logn**2 / np.expm1(2.0 * sigma * logn)

        prime_energy = cumulative_at(base_weight * primes, CUTOFFS)
        integer_energy = cumulative_at(base_weight, CUTOFFS)

        thin_energy = np.empty((THIN_REPLICATES, CUTOFFS.size))
        inclusion_probability = np.minimum(1.0, 1.0 / logn)
        for rep in range(THIN_REPLICATES):
            selected = rng.random(logn.size) < inclusion_probability
            thin_energy[rep] = cumulative_at(base_weight * selected, CUTOFFS)

        poly_energy = polynomial_frequency_control(float(sigma))
        cutoff_results[f"{sigma:.2f}"] = {
            "predicted_exponential_rate": max(1.0 - 2.0 * float(sigma), 0.0),
            "prime_last_log_slope": last_log_slope(prime_energy),
            "thinned_last_log_slope_mean": float(
                np.mean([last_log_slope(row) for row in thin_energy])
            ),
            "thinned_last_log_slope_sd": float(
                np.std([last_log_slope(row) for row in thin_energy], ddof=1)
            ),
            "all_integer_last_log_slope": last_log_slope(integer_energy),
            "polynomial_log_density_last_log_slope": last_log_slope(poly_energy),
            "prime_energy_at_cutoffs": prime_energy.tolist(),
            "thinned_energy_mean_at_cutoffs": np.mean(thin_energy, axis=0).tolist(),
            "thinned_energy_sd_at_cutoffs": np.std(
                thin_energy, axis=0, ddof=1
            ).tolist(),
            "all_integer_energy_at_cutoffs": integer_energy.tolist(),
            "polynomial_log_density_energy_at_cutoffs": poly_energy.tolist(),
        }

    prime_base = np.log(np.flatnonzero(prime_mask(WAVE_N_MAX)).astype(np.float64))
    random_keys = [
        "mean_normalized_intensity",
        "median_normalized_intensity",
        "p95_normalized_intensity",
        "max_normalized_intensity",
    ]
    wave_summary = {}
    for window_name, times in WAVE_TIME_WINDOWS.items():
        controls: dict[str, list[dict[str, float]]] = {
            "poisson_continuum": [],
            "stratified_continuum": [],
            "thinned_integer": [],
        }
        for _ in range(WAVE_RANDOM_REPLICATES):
            controls["poisson_continuum"].append(
                coherent_wave_stat(
                    sample_exponential_log_density(
                        prime_base.size,
                        math.log(2.0),
                        math.log(WAVE_N_MAX),
                        rng,
                        stratified=False,
                    ),
                    times,
                )
            )
            controls["stratified_continuum"].append(
                coherent_wave_stat(
                    sample_exponential_log_density(
                        prime_base.size,
                        math.log(2.0),
                        math.log(WAVE_N_MAX),
                        rng,
                        stratified=True,
                    ),
                    times,
                )
            )
            controls["thinned_integer"].append(
                coherent_wave_stat(
                    sample_thinned_integer_logs(WAVE_N_MAX, rng),
                    times,
                )
            )

        window_summary: dict[str, object] = {
            "time_interval": [float(times[0]), float(times[-1])],
            "time_samples": int(times.size),
            "prime": coherent_wave_stat(prime_base, times),
        }
        for control_name, rows in controls.items():
            window_summary[control_name] = {
                "mean": {
                    key: float(np.mean([row[key] for row in rows]))
                    for key in random_keys
                },
                "sd": {
                    key: float(np.std([row[key] for row in rows], ddof=1))
                    for key in random_keys
                },
                "base_mode_count_mean": float(
                    np.mean(
                        [
                            row["harmonic_modes"]
                            for row in rows
                        ]
                    )
                ),
                "replicates": rows,
            }
        wave_summary[window_name] = window_summary

    output = {
        "status": "local_executed_control_not_ci_not_physical_validation",
        "seed": SEED,
        "n_max": N_MAX,
        "cutoffs": CUTOFFS.tolist(),
        "sigmas": SIGMAS.tolist(),
        "thin_replicates": THIN_REPLICATES,
        "model": {
            "base_dynamics": "da_jk/dt = -i k omega_j a_jk",
            "coupling": "g_j = omega_j",
            "initial_amplitude_weight": "exp(-sigma k omega_j)",
            "diagonal_variance": "sum_j omega_j^2/(exp(2 sigma omega_j)-1)",
        },
        "cutoff_results": cutoff_results,
        "wave_test": {
            "n_max": WAVE_N_MAX,
            "sigma": WAVE_SIGMA,
            "harmonic_frequency_cutoff": WAVE_HARMONIC_CUTOFF,
            "random_replicates": WAVE_RANDOM_REPLICATES,
            "summary": wave_summary,
        },
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
