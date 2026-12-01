#!/usr/bin/env python3
"""Local-wave selection test for an independently quantized log spectrum.

The free spectrum comes from positive action quantization on a circle,
E_n/(hbar nu_0) = log(n), n >= 2.  A spatially homogeneous local cubic
interaction has Fourier selection a+b=c.  This certificate measures whether
that independently generated local interaction can also realize the
multiplicative time-resonances ab=c.
"""

from __future__ import annotations

import json
import math

import numpy as np
from scipy.integrate import solve_ivp


N = 512
TAU = 100.0
SEED = 20261201


def sinc2(x: float) -> float:
    if x == 0.0:
        return 1.0
    return (math.sin(x) / x) ** 2


def local_triads(limit: int) -> list[tuple[int, int, int]]:
    return [
        (a, b, a + b)
        for a in range(2, limit + 1)
        for b in range(a, limit + 1)
        if a + b <= limit
    ]


def factor_triads(limit: int) -> list[tuple[int, int, int]]:
    return [
        (a, b, a * b)
        for a in range(2, int(math.sqrt(limit)) + 1)
        for b in range(a, limit // a + 1)
    ]


def hamiltonian_test() -> dict[str, float]:
    """Integrate the finite autonomous local cubic Hamiltonian."""
    nmax = 16
    labels = np.arange(2, nmax + 1)
    omega = np.log(labels.astype(float))
    triads = local_triads(nmax)
    index = {int(n): i for i, n in enumerate(labels)}
    coupling = 0.01
    rng = np.random.default_rng(SEED)
    z0 = 0.03 * (rng.normal(size=len(labels)) + 1j * rng.normal(size=len(labels)))
    z0[index[2]] += 0.7
    z0[index[3]] += 0.5j

    def invariants(z: np.ndarray) -> tuple[float, float]:
        h0 = float(np.sum(omega * np.abs(z) ** 2))
        v = 0.0
        for a, b, c in triads:
            v += 2.0 * coupling * float(
                np.real(z[index[a]] * z[index[b]] * np.conj(z[index[c]]))
            )
        momentum = float(np.sum(labels * np.abs(z) ** 2))
        return h0 + v, momentum

    def rhs(_t: float, y: np.ndarray) -> np.ndarray:
        z = y[: len(labels)] + 1j * y[len(labels) :]
        grad = omega * z
        for a, b, c in triads:
            ia, ib, ic = index[a], index[b], index[c]
            grad[ic] += coupling * z[ia] * z[ib]
            if ia == ib:
                grad[ia] += 2.0 * coupling * np.conj(z[ia]) * z[ic]
            else:
                grad[ia] += coupling * np.conj(z[ib]) * z[ic]
                grad[ib] += coupling * np.conj(z[ia]) * z[ic]
        dz = -1j * grad
        return np.concatenate((dz.real, dz.imag))

    y0 = np.concatenate((z0.real, z0.imag))
    solution = solve_ivp(
        rhs,
        (0.0, 100.0),
        y0,
        method="DOP853",
        rtol=2e-11,
        atol=2e-13,
        dense_output=False,
    )
    if not solution.success:
        raise RuntimeError(solution.message)
    zf = solution.y[: len(labels), -1] + 1j * solution.y[len(labels) :, -1]
    h_initial, p_initial = invariants(z0)
    h_final, p_final = invariants(zf)
    return {
        "solver_steps": int(len(solution.t)),
        "hamiltonian_initial": h_initial,
        "hamiltonian_relative_drift": abs(h_final - h_initial) / abs(h_initial),
        "mode_momentum_initial": p_initial,
        "mode_momentum_relative_drift": abs(p_final - p_initial) / abs(p_initial),
    }


def main() -> None:
    additive = local_triads(N)
    detunings = [abs(math.log(a) + math.log(b) - math.log(c)) for a, b, c in additive]
    exact = [t for t, d in zip(additive, detunings) if d < 1e-14]
    nonzero = [(d, t) for t, d in zip(additive, detunings) if d >= 1e-14]
    min_nonzero, min_triad = min(nonzero)
    bright_at_tau = sum(sinc2(TAU * d / 2.0) >= 0.5 for d in detunings)

    factors = factor_triads(N)
    mismatch = np.array([c - a - b for a, b, c in factors], dtype=int)
    homogeneous = int(np.count_nonzero(mismatch == 0))
    smooth_controls = {}
    for correlation_length in (0.25, 0.5, 1.0):
        power = np.exp(-(correlation_length * mismatch) ** 2)
        smooth_controls[str(correlation_length)] = {
            "mean_overlap_power": float(np.mean(power)),
            "median_overlap_power": float(np.median(power)),
            "fraction_power_ge_1e-6": float(np.mean(power >= 1e-6)),
            "max_nonexceptional_power": float(np.max(power[mismatch != 0])),
        }

    # Dispersion controls under the same local selection a+b=c.
    dispersion_controls = {}
    for name, omega in {
        "log": lambda n: math.log(n),
        "linear": lambda n: float(n),
        "square_root": lambda n: math.sqrt(n),
    }.items():
        ds = [abs(omega(a) + omega(b) - omega(c)) for a, b, c in additive]
        dispersion_controls[name] = {
            "exact_resonances": int(sum(d < 1e-14 for d in ds)),
            "bright_fraction_tau_100": float(np.mean([sinc2(TAU * d / 2.0) >= 0.5 for d in ds])),
        }

    assert exact == [(2, 2, 4)]
    assert abs(min_nonzero - math.log(6.0 / 5.0)) < 1e-14
    assert min_triad == (2, 3, 5)
    assert homogeneous == 1
    assert dispersion_controls["linear"]["exact_resonances"] == len(additive)

    result = {
        "parameters": {"N": N, "tau": TAU, "seed": SEED},
        "local_cubic_log_spectrum": {
            "number_of_additive_selection_triads": len(additive),
            "exact_time_resonances": exact,
            "smallest_nonzero_detuning": min_nonzero,
            "smallest_nonzero_triad": min_triad,
            "bright_triads_at_tau": int(bright_at_tau),
            "uniform_nonexceptional_line_shape_bound": 4.0 / (TAU * min_nonzero) ** 2,
        },
        "multiplicative_channels": {
            "number_of_factor_triads": len(factors),
            "homogeneous_local_overlap_nonzero": homogeneous,
            "smooth_spatial_coupling_controls": smooth_controls,
            "white_spatial_control_mean_overlap_power": 1.0,
        },
        "dispersion_controls": dispersion_controls,
        "conservation_test": hamiltonian_test(),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
