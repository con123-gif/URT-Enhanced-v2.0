#!/usr/bin/env python3
"""Spatial reciprocal metric clock with compact U(1) gauge links.

The model is a local positive Hamiltonian lattice.  A breathing metric field
a_j changes each rotor clock rate; compact link phases and electric fields
make the local clock comparison gauge covariant.  The certificate checks
energy, Gauss law, gauge invariance, an exact lattice energy-current identity,
and linear-vs-log clock fits under uniform, random-link, power-profile, and
disconnected controls.  No arithmetic spectrum is supplied.
"""

from __future__ import annotations

import json
from dataclasses import dataclass

import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp


SEED = 20261202
N = 14
MASS = 1.2
INERTIA = 0.9
CAPACITANCE = 1.1
KAPPA = 0.75
A0 = 3.0
BACKGROUND_CHARGE = 0.8


@dataclass(frozen=True)
class Links:
    name: str
    metric: np.ndarray
    josephson: np.ndarray


def unpack(y: np.ndarray) -> tuple[np.ndarray, ...]:
    return tuple(y[k * N : (k + 1) * N] for k in range(6))


def pack(*parts: np.ndarray) -> np.ndarray:
    return np.concatenate(parts)


def link_delta(theta: np.ndarray, gauge: np.ndarray) -> np.ndarray:
    return np.roll(theta, -1) - theta - gauge


def rhs(links: Links):
    ka, kj = links.metric, links.josephson

    def f(_t: float, y: np.ndarray) -> np.ndarray:
        a, p, theta, charge, gauge, electric = unpack(y)
        delta = link_delta(theta, gauge)
        matter_current = kj * np.sin(delta)
        metric_force_direct = ka * (np.roll(a, -1) - a) - np.roll(ka, 1) * (
            a - np.roll(a, 1)
        )
        return pack(
            p / MASS,
            metric_force_direct
            - KAPPA * (a - A0)
            + charge**2 / (INERTIA * a**3),
            charge / (INERTIA * a**2),
            matter_current - np.roll(matter_current, 1),
            electric / CAPACITANCE,
            matter_current,
        )

    return f


def local_energy(y: np.ndarray, links: Links) -> np.ndarray:
    a, p, theta, charge, gauge, electric = unpack(y)
    delta = link_delta(theta, gauge)
    metric_link = 0.5 * links.metric * (np.roll(a, -1) - a) ** 2
    gauge_link = links.josephson * (1.0 - np.cos(delta)) + electric**2 / (
        2.0 * CAPACITANCE
    )
    onsite = (
        p**2 / (2.0 * MASS)
        + 0.5 * KAPPA * (a - A0) ** 2
        + charge**2 / (2.0 * INERTIA * a**2)
    )
    return onsite + 0.5 * (metric_link + np.roll(metric_link, 1)) + 0.5 * (
        gauge_link + np.roll(gauge_link, 1)
    )


def bond_energy_current(y: np.ndarray, links: Links) -> np.ndarray:
    a, p, theta, charge, gauge, _electric = unpack(y)
    velocity = p / MASS
    omega = charge / (INERTIA * a**2)
    metric = links.metric * (np.roll(a, -1) - a)
    matter = links.josephson * np.sin(link_delta(theta, gauge))
    # Positive means transport from site j to site j+1.
    return -0.5 * (
        metric * (velocity + np.roll(velocity, -1))
        + matter * (omega + np.roll(omega, -1))
    )


def gauss(y: np.ndarray) -> np.ndarray:
    _a, _p, _theta, charge, _gauge, electric = unpack(y)
    return electric - np.roll(electric, 1) - (charge - BACKGROUND_CHARGE)


def initial_state() -> np.ndarray:
    j = np.arange(N)
    distance = np.minimum(j, N - j)
    pulse = np.exp(-0.5 * (distance / 1.35) ** 2)
    a = A0 + 0.16 * pulse
    p = 0.30 * pulse
    theta = np.zeros(N)
    charge = BACKGROUND_CHARGE + 0.13 * np.sin(2.0 * np.pi * j / N)
    residual = charge - BACKGROUND_CHARGE
    electric = np.cumsum(residual)
    electric -= np.mean(electric)
    gauge = np.zeros(N)
    y = pack(a, p, theta, charge, gauge, electric)
    assert np.max(np.abs(gauss(y))) < 2e-15
    return y


def gauge_transform(y: np.ndarray, chi: np.ndarray) -> np.ndarray:
    a, p, theta, charge, gauge, electric = unpack(y)
    return pack(
        a,
        p,
        theta + chi,
        charge,
        gauge + np.roll(chi, -1) - chi,
        electric,
    )


def clock_fit(t: np.ndarray, phase: np.ndarray) -> dict[str, float]:
    cut = t > 45.0
    linear = np.polyfit(t[cut], phase[cut], 1)
    logarithmic = np.polyfit(np.log1p(t[cut]), phase[cut], 1)
    lin_rms = float(np.sqrt(np.mean((phase[cut] - np.polyval(linear, t[cut])) ** 2)))
    log_rms = float(
        np.sqrt(
            np.mean((phase[cut] - np.polyval(logarithmic, np.log1p(t[cut]))) ** 2)
        )
    )
    return {
        "mean_frequency": float(linear[0]),
        "linear_rms": lin_rms,
        "log_rms": log_rms,
        "log_to_linear_rms": log_rms / lin_rms,
    }


def run(links: Links) -> dict[str, object]:
    y0 = initial_state()
    t = np.linspace(0.0, 180.0, 45_001)
    sol = solve_ivp(
        rhs(links),
        (0.0, float(t[-1])),
        y0,
        t_eval=t,
        method="DOP853",
        rtol=1e-10,
        atol=2e-12,
    )
    assert sol.success
    energy_density = np.stack([local_energy(sol.y[:, k], links) for k in range(len(t))])
    total = np.sum(energy_density, axis=1)
    drift = float(np.max(np.abs(total / total[0] - 1.0)))
    gauss_error = float(max(np.max(np.abs(gauss(sol.y[:, k]))) for k in range(len(t))))

    # Exact local continuity check integrated over the first half-chain.
    half = N // 2
    region = np.sum(energy_density[:, :half], axis=1)
    currents = np.stack([bond_energy_current(sol.y[:, k], links) for k in range(len(t))])
    net_in = currents[:, -1] - currents[:, half - 1]
    predicted_region = region[0] + np.r_[0.0, cumulative_trapezoid(net_in, t)]
    continuity_error = float(np.max(np.abs(predicted_region - region)))

    # Gauge-invariance receipt at a dynamically nontrivial snapshot.
    rng = np.random.default_rng(SEED + len(links.name))
    chi = rng.uniform(-np.pi, np.pi, N)
    k = len(t) * 2 // 3
    transformed = gauge_transform(sol.y[:, k], chi)
    gauge_energy_error = float(
        np.max(np.abs(local_energy(transformed, links) - local_energy(sol.y[:, k], links)))
    )
    gauge_current_error = float(
        np.max(
            np.abs(
                bond_energy_current(transformed, links)
                - bond_energy_current(sol.y[:, k], links)
            )
        )
    )

    phases = unpack(sol.y)[2]
    fits = {str(site): clock_fit(t, phases[site]) for site in (0, 3, 7, 10)}
    assert drift < 3e-8
    assert gauss_error < 2e-10
    assert continuity_error < 2e-5
    assert gauge_energy_error < 2e-13 and gauge_current_error < 2e-13
    return {
        "name": links.name,
        "relative_energy_drift": drift,
        "max_gauss_error": gauss_error,
        "max_integrated_local_continuity_error": continuity_error,
        "max_gauge_energy_error": gauge_energy_error,
        "max_gauge_current_error": gauge_current_error,
        "region_energy_min_max": [float(np.min(region)), float(np.max(region))],
        "max_boundary_energy_flux": float(np.max(np.abs(net_in))),
        "clock_fits": fits,
        "scale_min_max": [float(np.min(unpack(sol.y)[0])), float(np.max(unpack(sol.y)[0]))],
    }


def main() -> None:
    rng = np.random.default_rng(SEED)
    uniform = Links("uniform_local", np.full(N, 0.72), np.full(N, 0.58))
    random_links = Links(
        "seeded_random_local",
        0.72 * rng.uniform(0.78, 1.22, N),
        0.58 * rng.uniform(0.78, 1.22, N),
    )
    distance = np.minimum(np.arange(N), N - np.arange(N))
    power_profile = (1.0 + distance) ** -0.65
    power_profile /= np.mean(power_profile)
    power_links = Links(
        "power_profile_local",
        0.72 * power_profile,
        0.58 * power_profile,
    )
    disconnected = Links("disconnected_control", np.zeros(N), np.zeros(N))
    rows = [run(x) for x in (uniform, random_links, power_links, disconnected)]
    # The coupled systems must carry measurable spatial energy.  The
    # disconnected control has no bond current by construction.
    assert rows[0]["max_boundary_energy_flux"] > 1e-3
    assert rows[1]["max_boundary_energy_flux"] > 1e-3
    assert rows[2]["max_boundary_energy_flux"] > 1e-3
    assert rows[3]["max_boundary_energy_flux"] == 0.0
    # No tested local clock is log-like under the predeclared RMS diagnostic.
    assert all(
        fit["log_to_linear_rms"] > 5.0
        for row in rows
        for fit in row["clock_fits"].values()
    )
    print(
        json.dumps(
            {
                "parameters": {
                    "seed": SEED,
                    "sites": N,
                    "mass": MASS,
                    "rotor_inertia": INERTIA,
                    "link_capacitance": CAPACITANCE,
                    "metric_pin": KAPPA,
                    "background_charge": BACKGROUND_CHARGE,
                },
                "controls": rows,
                "scoped_result": (
                    "A spatial positive gauge Hamiltonian transports energy and preserves Gauss law, "
                    "but its bounded gauge-invariant local clock phases are linear-drift signals, not "
                    "logarithmic clocks, under uniform, randomized, and power-profile local couplings."
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
