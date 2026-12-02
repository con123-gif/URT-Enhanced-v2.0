#!/usr/bin/env python3
"""Finite-wavelength stability audit for the conservative cusp clock.

The script evaluates the covariant Jacobi spectrum of a homogeneous wave-map
geodesic and independently evolves the full 1+1 dimensional nonlinear sigma
model for negative-curvature and flat targets.  It measures physical normal
mode amplitudes, total energy, and shift charge.  No arithmetic data enter.
"""

from __future__ import annotations

import json

import numpy as np
from scipy.integrate import solve_ivp


LENGTH = 4.0 * np.pi
N_GRID = 128
SPEED = 1.0
PERTURBATION = 1e-6
T_FINAL = 6.0


def spectral_derivatives(values: np.ndarray, wave_numbers: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    transformed = np.fft.fft(values)
    first = np.fft.ifft(1j * wave_numbers * transformed).real
    second = np.fft.ifft(-(wave_numbers**2) * transformed).real
    return first, second


def simulate(metric_slope: float, mode_number: int, branch: str) -> dict[str, float]:
    """Evolve F(phi)=exp(metric_slope*phi); slope -1 is H2, 0 is flat."""
    x = np.linspace(0.0, LENGTH, N_GRID, endpoint=False)
    dx = LENGTH / N_GRID
    wave_numbers = 2.0 * np.pi * np.fft.fftfreq(N_GRID, d=dx)
    k = 2.0 * np.pi * mode_number / LENGTH
    carrier = np.cos(k * x)

    phi = np.zeros(N_GRID)
    phi_t = np.full(N_GRID, SPEED)
    theta = PERTURBATION * carrier

    curvature = -(metric_slope**2)
    omega_squared = k * k + curvature * SPEED * SPEED
    if metric_slope == 0.0:
        theta_t = np.zeros(N_GRID)
    elif branch == "growing":
        growth = np.sqrt(-omega_squared)
        # eta=F theta and eta_t=growth*eta at t=0.
        theta_t = (growth - metric_slope * SPEED) * theta
    elif branch == "oscillatory":
        # eta_t=0 at t=0.
        theta_t = -metric_slope * SPEED * theta
    else:
        raise ValueError(branch)

    initial = np.concatenate([phi, theta, phi_t, theta_t])

    def rhs(_time: float, state: np.ndarray) -> np.ndarray:
        ph, th, ph_t, th_t = state.reshape(4, N_GRID)
        ph_x, ph_xx = spectral_derivatives(ph, wave_numbers)
        th_x, th_xx = spectral_derivatives(th, wave_numbers)
        f_squared = np.exp(2.0 * metric_slope * ph)
        ph_tt = ph_xx + metric_slope * f_squared * (th_t * th_t - th_x * th_x)
        th_tt = th_xx - 2.0 * metric_slope * (ph_t * th_t - ph_x * th_x)
        return np.concatenate([ph_t, th_t, ph_tt, th_tt])

    sample_times = np.linspace(0.0, T_FINAL, 121)
    solution = solve_ivp(
        rhs,
        (0.0, T_FINAL),
        initial,
        method="DOP853",
        t_eval=sample_times,
        rtol=2e-10,
        atol=2e-12,
    )
    assert solution.success

    amplitudes = []
    energies = []
    charges = []
    for column in solution.y.T:
        ph, th, ph_t, th_t = column.reshape(4, N_GRID)
        ph_x, _ = spectral_derivatives(ph, wave_numbers)
        th_x, _ = spectral_derivatives(th, wave_numbers)
        f = np.exp(metric_slope * ph)
        eta = f * th
        amplitudes.append(2.0 * np.mean(eta * carrier))
        density = 0.5 * (ph_t**2 + ph_x**2 + f**2 * (th_t**2 + th_x**2))
        energies.append(dx * np.sum(density))
        charges.append(dx * np.sum(f**2 * th_t))

    amplitudes = np.asarray(amplitudes)
    energies = np.asarray(energies)
    charges = np.asarray(charges)
    relative_energy_drift = float(np.max(np.abs(energies / energies[0] - 1.0)))
    charge_scale = LENGTH * PERTURBATION
    maximum_scaled_charge = float(np.max(np.abs(charges)) / charge_scale)

    report: dict[str, float] = {
        "mode_number": mode_number,
        "wavenumber": k,
        "curvature": curvature,
        "omega_squared": omega_squared,
        "relative_energy_drift": relative_energy_drift,
        "maximum_shift_charge_over_L_delta": maximum_scaled_charge,
        "final_physical_amplitude": float(amplitudes[-1]),
    }

    if omega_squared < 0.0:
        fit = np.polyfit(sample_times[10:-10], np.log(np.abs(amplitudes[10:-10])), 1)
        predicted = np.sqrt(-omega_squared)
        report.update(
            {
                "measured_growth_rate": float(fit[0]),
                "predicted_growth_rate": float(predicted),
                "relative_growth_rate_error": float(abs(fit[0] / predicted - 1.0)),
            }
        )
        assert abs(fit[0] / predicted - 1.0) < 2e-5
    else:
        predicted = np.sqrt(omega_squared)
        exact = PERTURBATION * np.cos(predicted * sample_times)
        report.update(
            {
                "predicted_frequency": float(predicted),
                "max_amplitude_error_over_delta": float(
                    np.max(np.abs(amplitudes - exact)) / PERTURBATION
                ),
            }
        )
        assert np.max(np.abs(amplitudes - exact)) / PERTURBATION < 2e-4

    assert relative_energy_drift < 1e-10
    assert maximum_scaled_charge < 1e-8
    return report


def main() -> None:
    # On L=4pi, n=1 has k=1/2 and n=3 has k=3/2.
    nonlinear = {
        "hyperbolic_long_mode": simulate(-1.0, 1, "growing"),
        "hyperbolic_short_mode": simulate(-1.0, 3, "oscillatory"),
        "flat_long_mode": simulate(0.0, 1, "oscillatory"),
        "flat_short_mode": simulate(0.0, 3, "oscillatory"),
    }

    # Covariant Jacobi spectrum: omega^2=k^2+K*a^2.
    k_values = [0.0, 0.5, 1.0, 1.5, 2.0]
    jacobi = {}
    for curvature in (-1.0, 0.0, 1.0):
        values = []
        for k in k_values:
            omega_squared = k * k + curvature * SPEED * SPEED
            values.append(
                {
                    "k": k,
                    "omega_squared": omega_squared,
                    "growth_rate": np.sqrt(-omega_squared) if omega_squared < 0.0 else 0.0,
                    "frequency": np.sqrt(omega_squared) if omega_squared >= 0.0 else 0.0,
                }
            )
        jacobi[str(int(curvature))] = values

    # A long hyperbolic mode grows by exp(gamma*t).  Comparing its nonlinear
    # time to the cusp-clock wait gives the preparation cutoff R ~ a/delta.
    delta_values = [1e-2, 1e-4, 1e-6]
    cutoff = []
    for delta in delta_values:
        cutoff.append(
            {
                "initial_spatial_normal_amplitude": delta,
                "homogeneous_instability_time_k0": float(np.log(1.0 / delta) / SPEED),
                "clock_rate_tail_cutoff_scale_a_over_delta": SPEED / delta,
            }
        )

    print(
        json.dumps(
            {
                "parameters": {
                    "length": LENGTH,
                    "grid_points": N_GRID,
                    "background_speed": SPEED,
                    "normal_perturbation": PERTURBATION,
                    "final_time": T_FINAL,
                },
                "exact_jacobi_dispersion": "omega^2 = k^2 + K*a^2",
                "curvature_controls": jacobi,
                "full_nonlinear_wave_map_runs": nonlinear,
                "preparation_cutoff_prediction": cutoff,
                "physical_conclusion": (
                    "negative curvature gives an unstable band k<kappa*a; "
                    "flat and positive curvature do not"
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
