#!/usr/bin/env python3
"""Reciprocal metric-clock certificate.

An autonomous scale coordinate a>0 is coupled to a field action J through
the redshifted mode energy J*Omega/a.  The field phase is an exact clock,
theta_dot=Omega/a, and its energy exerts the reciprocal force J*Omega/a^2.

The certificate compares bounded reversible metric motion with free outward
expansion.  No prime, zeta zero, logarithmic target, or fitted arithmetic
constant enters the Hamiltonian.
"""

from __future__ import annotations

import json
from dataclasses import dataclass

import numpy as np
from scipy.integrate import solve_ivp


SEED = 20261202
MASS = 1.3
ACTION = 0.7
OMEGA = 1.2


@dataclass(frozen=True)
class Potential:
    name: str
    k2: float
    k3: float
    k4: float
    center: float = 3.0

    def value(self, a: np.ndarray | float) -> np.ndarray | float:
        y = np.asarray(a) - self.center
        return 0.5 * self.k2 * y**2 + self.k3 * y**3 / 3.0 + self.k4 * y**4 / 4.0

    def deriv(self, a: np.ndarray | float) -> np.ndarray | float:
        y = np.asarray(a) - self.center
        return self.k2 * y + self.k3 * y**2 + self.k4 * y**3


def rhs(potential: Potential | None):
    def f(_t: float, state: np.ndarray) -> np.ndarray:
        a, momentum, _theta = state
        assert a > 0.0
        restoring = 0.0 if potential is None else float(potential.deriv(a))
        return np.array(
            [momentum / MASS, -restoring + ACTION * OMEGA / a**2, OMEGA / a]
        )

    return f


def energy(state: np.ndarray, potential: Potential | None) -> np.ndarray:
    a, momentum = state[0], state[1]
    u = 0.0 if potential is None else potential.value(a)
    return momentum**2 / (2.0 * MASS) + u + ACTION * OMEGA / a


def integrate(
    potential: Potential | None,
    initial: tuple[float, float, float],
    end: float,
    samples: int,
) -> tuple[np.ndarray, np.ndarray, float]:
    t = np.linspace(0.0, end, samples)
    sol = solve_ivp(
        rhs(potential),
        (0.0, end),
        initial,
        t_eval=t,
        rtol=2e-12,
        atol=2e-14,
        method="DOP853",
    )
    assert sol.success and np.min(sol.y[0]) > 0.0
    e = energy(sol.y, potential)
    drift = float(np.max(np.abs(e / e[0] - 1.0)))
    return t, sol.y, drift


def upward_crossings(t: np.ndarray, y: np.ndarray) -> np.ndarray:
    # Positive-to-negative momentum crossings are maxima of the scale factor.
    p = y[1]
    idx = np.flatnonzero((p[:-1] > 0.0) & (p[1:] <= 0.0))
    out = []
    for i in idx:
        frac = p[i] / (p[i] - p[i + 1])
        out.append(t[i] + frac * (t[i + 1] - t[i]))
    return np.asarray(out)


def bounded_report(potential: Potential) -> dict[str, float | str]:
    t, y, drift = integrate(potential, (2.55, 0.72, 0.0), 360.0, 90_001)
    maxima = upward_crossings(t, y)
    assert len(maxima) > 30
    periods = np.diff(maxima[4:])
    period = float(np.mean(periods))
    period_spread = float(np.std(periods))

    # Each complete orbit advances the clock by a fixed phase.  Interpolate
    # theta at scale maxima to avoid assigning a Fourier bin by hand.
    theta_at_max = np.interp(maxima, t, y[2])
    dtheta = np.diff(theta_at_max[4:])
    phase_per_orbit = float(np.mean(dtheta))
    ratio = phase_per_orbit / (2.0 * np.pi)

    # A bounded periodic metric must give theta=omega_bar*t+bounded ripple.
    cut = t > 60.0
    p_lin = np.polyfit(t[cut], y[2, cut], 1)
    p_log = np.polyfit(np.log1p(t[cut]), y[2, cut], 1)
    linear_rms = float(np.sqrt(np.mean((y[2, cut] - np.polyval(p_lin, t[cut])) ** 2)))
    log_rms = float(
        np.sqrt(np.mean((y[2, cut] - np.polyval(p_log, np.log1p(t[cut]))) ** 2))
    )

    field_energy = ACTION * OMEGA / y[0]
    metric_energy = energy(y, potential) - field_energy

    # Time-reversal receipt for the scale/field-energy exchange.  Under time
    # reversal p and theta change sign while the action remains fixed.
    end_state = y[:, -1]
    reverse_initial = (float(end_state[0]), float(-end_state[1]), float(-end_state[2]))
    _tr, yr, reverse_drift = integrate(potential, reverse_initial, 360.0, 90_001)
    reversal_error = float(
        max(
            abs(yr[0, -1] - 2.55),
            abs(yr[1, -1] + 0.72),
            abs(yr[2, -1]),
        )
    )

    assert drift < 5e-9 and reverse_drift < 5e-9, (
        potential.name,
        drift,
        reverse_drift,
    )
    assert reversal_error < 2e-6
    assert period_spread < 2e-7
    assert linear_rms < 0.2 and log_rms > 10.0 * linear_rms, (
        potential.name,
        linear_rms,
        log_rms,
    )
    return {
        "name": potential.name,
        "period": period,
        "phase_per_orbit": phase_per_orbit,
        "carrier_to_orbit_ratio": ratio,
        "linear_phase_slope": float(p_lin[0]),
        "linear_fit_rms": linear_rms,
        "log_fit_rms": log_rms,
        "scale_min": float(np.min(y[0])),
        "scale_max": float(np.max(y[0])),
        "field_energy_min": float(np.min(field_energy)),
        "field_energy_max": float(np.max(field_energy)),
        "metric_energy_min": float(np.min(metric_energy)),
        "metric_energy_max": float(np.max(metric_energy)),
        "relative_energy_drift": drift,
        "time_reversal_error": reversal_error,
    }


def free_expansion_report() -> dict[str, float]:
    # The same reciprocal clock with no confining metric potential expands
    # monotonically.  It is the control that can produce logarithmic phase.
    t_eval = np.unique(np.r_[0.0, np.geomspace(1e-4, 2e5, 60_000)])
    sol = solve_ivp(
        rhs(None),
        (0.0, float(t_eval[-1])),
        (1.0, 1.1, 0.0),
        t_eval=t_eval,
        rtol=2e-11,
        atol=2e-13,
        method="DOP853",
    )
    assert sol.success
    e = energy(sol.y, None)
    drift = float(np.max(np.abs(e / e[0] - 1.0)))
    total_energy = float(e[0])
    v_inf = float(np.sqrt(2.0 * total_energy / MASS))
    predicted_log_slope = OMEGA / v_inf
    cut = sol.t > 2e3
    p_log = np.polyfit(np.log(sol.t[cut]), sol.y[2, cut], 1)
    p_lin = np.polyfit(sol.t[cut], sol.y[2, cut], 1)
    log_rms = float(
        np.sqrt(np.mean((sol.y[2, cut] - np.polyval(p_log, np.log(sol.t[cut]))) ** 2))
    )
    linear_rms = float(
        np.sqrt(np.mean((sol.y[2, cut] - np.polyval(p_lin, sol.t[cut])) ** 2))
    )
    assert drift < 2e-9
    assert abs(p_log[0] / predicted_log_slope - 1.0) < 2e-3
    assert log_rms < 0.01 and linear_rms > 100.0 * log_rms
    return {
        "asymptotic_speed": v_inf,
        "predicted_log_phase_slope": predicted_log_slope,
        "fitted_log_phase_slope": float(p_log[0]),
        "log_fit_rms": log_rms,
        "linear_fit_rms": linear_rms,
        "initial_field_energy": ACTION * OMEGA,
        "final_field_energy": float(ACTION * OMEGA / sol.y[0, -1]),
        "final_scale": float(sol.y[0, -1]),
        "relative_energy_drift": drift,
    }


def main() -> None:
    rng = np.random.default_rng(SEED)
    potentials = [
        Potential("harmonic", 1.0, 0.0, 0.0),
        Potential("quartic_control", 1.0, 0.0, 0.18),
        Potential("asymmetric_control", 0.82, 0.07, 0.12),
    ]
    for i in range(6):
        potentials.append(
            Potential(
                f"seeded_smooth_{i}",
                float(rng.uniform(0.72, 1.28)),
                float(rng.uniform(-0.08, 0.08)),
                float(rng.uniform(0.04, 0.16)),
            )
        )
    bound = [bounded_report(p) for p in potentials]
    free = free_expansion_report()
    ratios = np.array([float(x["carrier_to_orbit_ratio"]) for x in bound])
    assert np.ptp(ratios) > 0.05
    print(
        json.dumps(
            {
                "parameters": {
                    "seed": SEED,
                    "mass": MASS,
                    "field_action": ACTION,
                    "reference_frequency": OMEGA,
                },
                "bounded_reversible_metric_controls": bound,
                "ratio_min_median_max": [
                    float(np.min(ratios)),
                    float(np.median(ratios)),
                    float(np.max(ratios)),
                ],
                "unbounded_expansion_control": free,
                "scoped_result": (
                    "Bounded periodic reciprocal metric motion gives linear phase plus a bounded "
                    "periodic modulation and a material-dependent carrier/orbit ratio. Logarithmic "
                    "phase appears in the same Hamiltonian only on the nonrecurrent outward branch."
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
