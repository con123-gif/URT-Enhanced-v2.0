#!/usr/bin/env python3
"""Nonlinear saturation and stress-energy transfer for the cusp-clock instability.

Constant-curvature targets are evolved in geodesic-normal coordinates
    ds^2 = dy^2 + F(y)^2 dtheta^2,
with F=cosh(y), 1, cos(y) for curvature -1, 0, +1.  The background
theta=a*t, y=0 is isometric to the radial hyperbolic cusp geodesic used in
L18-L19.  The script evolves equal finite-wavelength perturbations without
forcing and records energy, shift charge, flux, and harmonic transfer.
"""

from __future__ import annotations

import json

import numpy as np
from scipy.integrate import solve_ivp


LENGTH = 4.0 * np.pi
N_GRID = 128
BACKGROUND_SPEED = 1.0
INITIAL_AMPLITUDE = 1e-2
MODE_NUMBER = 1
FINAL_TIME = 24.0


def target_functions(kind: str, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    if kind == "hyperbolic":
        return np.cosh(y), np.sinh(y)
    if kind == "flat":
        return np.ones_like(y), np.zeros_like(y)
    if kind == "spherical":
        return np.cos(y), -np.sin(y)
    raise ValueError(kind)


def derivatives(values: np.ndarray, wave_numbers: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    transformed = np.fft.fft(values)
    first = np.fft.ifft(1j * wave_numbers * transformed).real
    second = np.fft.ifft(-(wave_numbers**2) * transformed).real
    return first, second


def simulate(kind: str, n_grid: int = N_GRID) -> dict[str, object]:
    x = np.linspace(0.0, LENGTH, n_grid, endpoint=False)
    dx = LENGTH / n_grid
    wave_numbers = 2.0 * np.pi * np.fft.fftfreq(n_grid, d=dx)
    k = 2.0 * np.pi * MODE_NUMBER / LENGTH
    carrier = np.cos(k * x)

    y = INITIAL_AMPLITUDE * carrier
    theta = np.zeros(n_grid)
    curvature = {"hyperbolic": -1.0, "flat": 0.0, "spherical": 1.0}[kind]
    omega_squared = k * k + curvature * BACKGROUND_SPEED**2
    if omega_squared < 0.0:
        y_t = np.sqrt(-omega_squared) * y
    else:
        y_t = np.zeros(n_grid)
    theta_t = np.full(n_grid, BACKGROUND_SPEED)
    initial = np.concatenate([y, theta, y_t, theta_t])

    def rhs(_time: float, state: np.ndarray) -> np.ndarray:
        yy, th, yy_t, th_t = state.reshape(4, n_grid)
        yy_x, yy_xx = derivatives(yy, wave_numbers)
        th_x, th_xx = derivatives(th, wave_numbers)
        f, fp = target_functions(kind, yy)
        yy_tt = yy_xx + f * fp * (th_t**2 - th_x**2)
        th_tt = th_xx - 2.0 * (fp / f) * (yy_t * th_t - yy_x * th_x)
        return np.concatenate([yy_t, th_t, yy_tt, th_tt])

    sample_times = np.linspace(0.0, FINAL_TIME, 481)
    solution = solve_ivp(
        rhs,
        (0.0, FINAL_TIME),
        initial,
        method="DOP853",
        t_eval=sample_times,
        rtol=1e-9,
        atol=2e-11,
    )
    assert solution.success

    amplitudes = []
    rms_y = []
    energies = []
    charges = []
    gradient_fractions = []
    normal_kinetic_fractions = []
    clock_kinetic_fractions = []
    flux_rms = []
    mode1_fraction = []
    for column in solution.y.T:
        yy, th, yy_t, th_t = column.reshape(4, n_grid)
        yy_x, _ = derivatives(yy, wave_numbers)
        th_x, _ = derivatives(th, wave_numbers)
        f, _fp = target_functions(kind, yy)
        e_y_kin = 0.5 * yy_t**2
        e_y_grad = 0.5 * yy_x**2
        e_th_kin = 0.5 * f**2 * th_t**2
        e_th_grad = 0.5 * f**2 * th_x**2
        density = e_y_kin + e_y_grad + e_th_kin + e_th_grad
        energy = dx * np.sum(density)
        flux = -(yy_t * yy_x + f**2 * th_t * th_x)
        spectrum = np.abs(np.fft.rfft(yy)) ** 2
        nonzero_power = float(np.sum(spectrum[1:]))

        amplitudes.append(2.0 * np.mean(yy * carrier))
        rms_y.append(np.sqrt(2.0 * np.mean(yy**2)))
        energies.append(energy)
        charges.append(dx * np.sum(f**2 * th_t))
        gradient_fractions.append(dx * np.sum(e_y_grad + e_th_grad) / energy)
        normal_kinetic_fractions.append(dx * np.sum(e_y_kin) / energy)
        clock_kinetic_fractions.append(dx * np.sum(e_th_kin) / energy)
        flux_rms.append(np.sqrt(np.mean(flux**2)))
        mode1_fraction.append(float(spectrum[MODE_NUMBER] / nonzero_power) if nonzero_power else 1.0)

    amplitudes = np.asarray(amplitudes)
    rms_y = np.asarray(rms_y)
    energies = np.asarray(energies)
    charges = np.asarray(charges)
    gradient_fractions = np.asarray(gradient_fractions)
    normal_kinetic_fractions = np.asarray(normal_kinetic_fractions)
    clock_kinetic_fractions = np.asarray(clock_kinetic_fractions)
    flux_rms = np.asarray(flux_rms)
    mode1_fraction = np.asarray(mode1_fraction)

    energy_drift = float(np.max(np.abs(energies / energies[0] - 1.0)))
    charge_drift = float(np.max(np.abs(charges / charges[0] - 1.0)))
    report: dict[str, object] = {
        "curvature": curvature,
        "wavenumber": k,
        "omega_squared_linear": omega_squared,
        "maximum_rms_normal_displacement": float(np.max(rms_y)),
        "final_rms_normal_displacement": float(rms_y[-1]),
        "time_of_maximum_displacement": float(sample_times[np.argmax(rms_y)]),
        "maximum_gradient_energy_fraction": float(np.max(gradient_fractions)),
        "time_of_maximum_gradient_fraction": float(sample_times[np.argmax(gradient_fractions)]),
        "final_gradient_energy_fraction": float(gradient_fractions[-1]),
        "maximum_normal_kinetic_fraction": float(np.max(normal_kinetic_fractions)),
        "final_normal_kinetic_fraction": float(normal_kinetic_fractions[-1]),
        "minimum_clock_kinetic_fraction": float(np.min(clock_kinetic_fractions)),
        "final_clock_kinetic_fraction": float(clock_kinetic_fractions[-1]),
        "maximum_flux_rms": float(np.max(flux_rms)),
        "maximum_flux_rms_over_mean_energy_density": float(np.max(flux_rms) / (energies[0] / LENGTH)),
        "minimum_fundamental_mode_fraction": float(np.min(mode1_fraction)),
        "final_fundamental_mode_fraction": float(mode1_fraction[-1]),
        "relative_energy_drift": energy_drift,
        "relative_shift_charge_drift": charge_drift,
    }

    if omega_squared < 0.0:
        predicted_growth = np.sqrt(-omega_squared)
        early = (sample_times >= 0.2) & (sample_times <= 2.5)
        fitted_growth = float(np.polyfit(sample_times[early], np.log(rms_y[early]), 1)[0])
        report.update(
            {
                "predicted_linear_growth_rate": float(predicted_growth),
                "fitted_early_growth_rate": fitted_growth,
                "relative_early_growth_error": abs(fitted_growth / predicted_growth - 1.0),
                "linear_time_to_unit_amplitude": float(
                    np.log(1.0 / INITIAL_AMPLITUDE) / predicted_growth
                ),
            }
        )
        assert abs(fitted_growth / predicted_growth - 1.0) < 0.005
    else:
        report["maximum_amplification"] = float(np.max(rms_y) / INITIAL_AMPLITUDE)

    assert energy_drift < 2e-7
    assert charge_drift < 2e-8
    return report


def simulate_localized(kind: str) -> dict[str, float]:
    """Evolve a zero-mean Mexican-hat packet and audit outward energy flux."""
    length = 40.0
    n_grid = 256
    final_time = 18.0
    x = np.linspace(-length / 2.0, length / 2.0, n_grid, endpoint=False)
    dx = length / n_grid
    wave_numbers = 2.0 * np.pi * np.fft.fftfreq(n_grid, d=dx)
    width = 3.0
    gaussian = np.exp(-0.5 * (x / width) ** 2)
    y = INITIAL_AMPLITUDE * (1.0 - (x / width) ** 2) * gaussian
    y -= np.mean(y)
    theta = np.zeros(n_grid)
    y_t = np.zeros(n_grid)
    theta_t = np.full(n_grid, BACKGROUND_SPEED)
    initial = np.concatenate([y, theta, y_t, theta_t])

    def rhs(_time: float, state: np.ndarray) -> np.ndarray:
        yy, th, yy_t, th_t = state.reshape(4, n_grid)
        yy_x, yy_xx = derivatives(yy, wave_numbers)
        th_x, th_xx = derivatives(th, wave_numbers)
        f, fp = target_functions(kind, yy)
        yy_tt = yy_xx + f * fp * (th_t**2 - th_x**2)
        th_tt = th_xx - 2.0 * (fp / f) * (yy_t * th_t - yy_x * th_x)
        return np.concatenate([yy_t, th_t, yy_tt, th_tt])

    times = np.linspace(0.0, final_time, 361)
    solution = solve_ivp(
        rhs,
        (0.0, final_time),
        initial,
        method="DOP853",
        t_eval=times,
        rtol=1e-9,
        atol=2e-11,
    )
    assert solution.success

    detector = 10.0
    left_index = int(np.argmin(np.abs(x + detector)))
    right_index = int(np.argmin(np.abs(x - detector)))
    core = np.abs(x) <= detector
    baseline_density = 0.5 * BACKGROUND_SPEED**2
    energies = []
    core_excess = []
    outward_flux = []
    max_abs_y = []
    for column in solution.y.T:
        yy, th, yy_t, th_t = column.reshape(4, n_grid)
        yy_x, _ = derivatives(yy, wave_numbers)
        th_x, _ = derivatives(th, wave_numbers)
        f, _fp = target_functions(kind, yy)
        density = 0.5 * (yy_t**2 + yy_x**2 + f**2 * (th_t**2 + th_x**2))
        flux = -(yy_t * yy_x + f**2 * th_t * th_x)
        energies.append(dx * np.sum(density))
        core_excess.append(dx * np.sum((density[core] - baseline_density)))
        outward_flux.append(flux[right_index] - flux[left_index])
        max_abs_y.append(np.max(np.abs(yy)))

    energies = np.asarray(energies)
    core_excess = np.asarray(core_excess)
    outward_flux = np.asarray(outward_flux)
    integrated_outward = float(np.trapezoid(outward_flux, times))
    core_change = float(core_excess[-1] - core_excess[0])
    balance_error = core_change + integrated_outward
    energy_drift = float(np.max(np.abs(energies / energies[0] - 1.0)))
    report = {
        "initial_total_energy": float(energies[0]),
        "maximum_abs_normal_coordinate": float(np.max(max_abs_y)),
        "time_of_maximum_abs_normal_coordinate": float(times[np.argmax(max_abs_y)]),
        "initial_core_excess_energy": float(core_excess[0]),
        "final_core_excess_energy": float(core_excess[-1]),
        "integrated_outward_flux_at_abs_x_10": integrated_outward,
        "outward_flux_over_initial_core_excess": (
            integrated_outward / core_excess[0] if abs(core_excess[0]) > 1e-15 else 0.0
        ),
        "core_energy_balance_residual": balance_error,
        "core_balance_residual_over_initial_total_energy": abs(balance_error) / energies[0],
        "maximum_instantaneous_outward_flux": float(np.max(np.abs(outward_flux))),
        "relative_total_energy_drift": energy_drift,
    }
    assert energy_drift < 2e-7
    assert abs(balance_error) / energies[0] < 2e-5
    return report


def main() -> None:
    runs = {
        "hyperbolic_N128": simulate("hyperbolic", 128),
        "hyperbolic_N256": simulate("hyperbolic", 256),
        "flat_N128": simulate("flat", 128),
        "spherical_N128": simulate("spherical", 128),
    }
    localized = {
        "hyperbolic_zero_mean_packet": simulate_localized("hyperbolic"),
        "flat_zero_mean_packet": simulate_localized("flat"),
        "spherical_zero_mean_packet": simulate_localized("spherical"),
    }

    hyper128 = runs["hyperbolic_N128"]
    hyper256 = runs["hyperbolic_N256"]
    resolution_checks = {
        key: abs(float(hyper128[key]) - float(hyper256[key]))
        for key in (
            "maximum_rms_normal_displacement",
            "maximum_gradient_energy_fraction",
            "maximum_flux_rms",
            "final_fundamental_mode_fraction",
        )
    }

    print(
        json.dumps(
            {
                "parameters": {
                    "length": LENGTH,
                    "background_speed": BACKGROUND_SPEED,
                    "initial_mode_amplitude": INITIAL_AMPLITUDE,
                    "mode_number": MODE_NUMBER,
                    "final_time": FINAL_TIME,
                },
                "nonlinear_runs": runs,
                "localized_packet_flux_controls": localized,
                "hyperbolic_resolution_absolute_differences": resolution_checks,
                "physical_interpretation": (
                    "negative curvature drives a large coherent standing excursion, "
                    "temporarily converting clock kinetic energy to normal gradients "
                    "before near-return; flat and positive curvature controls remain bounded"
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
