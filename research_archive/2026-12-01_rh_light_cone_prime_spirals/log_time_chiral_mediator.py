#!/usr/bin/env python3
"""Local chiral-mediator realization of log-spectrum factor resonances.

Field A has omega_n = nu*log(n) + v*n.  An auxiliary chiral field B has
Omega_q = v*q.  A local autonomous quartic interaction permits
A_c <-> A_a + A_b + B_q with c=a+b+q.  The ordinary linear propagation
energies cancel by momentum conservation, leaving exact resonance iff c=ab.
No prime list or zeta data enter the Hamiltonian.
"""

from __future__ import annotations

import json
import math

import numpy as np
from scipy.integrate import solve_ivp


N = 256
NU = 1.0
V = 1.0
TAU = 4.0 * N
SEED = 20261201


def all_channels(limit: int) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    rows = [
        (a, b, c - a - b, c)
        for c in range(4, limit + 1)
        for a in range(2, c)
        for b in range(a, c - a + 1)
        if c - a - b >= 0
    ]
    return tuple(np.array(x, dtype=int) for x in zip(*rows))  # type: ignore[return-value]


CHANNEL_A, CHANNEL_B, CHANNEL_Q, CHANNEL_C = all_channels(N)


def sieve(limit: int) -> np.ndarray:
    prime = np.ones(limit + 1, dtype=bool)
    prime[:2] = False
    for p in range(2, int(math.sqrt(limit)) + 1):
        if prime[p]:
            prime[p * p :: p] = False
    return prime


def sinc2(x: np.ndarray) -> np.ndarray:
    return np.sinc(x / np.pi) ** 2


def channel_scores(kind: str, rng: np.random.Generator | None = None) -> np.ndarray:
    """Brightest local channel into each c for several frozen dispersions."""
    score = np.zeros(N + 1)
    a, b, q, c = CHANNEL_A, CHANNEL_B, CHANNEL_Q, CHANNEL_C
    if kind == "random":
        assert rng is not None
        random_a = rng.normal(scale=0.03, size=N + 1)
        random_b = rng.normal(scale=0.03, size=N + 1)
    log_part = NU * np.log(a * b / c)
    if kind == "matched":
        delta = log_part
    elif kind == "slope_mismatch":
        delta = log_part + 0.01 * V * q
    elif kind == "quadratic":
        delta = log_part + V * (a * a + b * b + q * q - c * c)
    elif kind == "no_log":
        delta = np.zeros_like(log_part)
    elif kind == "random":
        delta = log_part + random_a[a] + random_a[b] + random_b[q] - random_a[c]
    else:
        raise ValueError(kind)
    values = sinc2(TAU * delta / 2.0)
    np.maximum.at(score, c, values)
    return score


def dynamics(slope_error: float) -> dict[str, float]:
    """Integrate the finite local Hamiltonian and audit its invariants."""
    nmax = 8
    a_labels = np.arange(2, nmax + 1)
    b_labels = np.arange(1, nmax - 3 + 1)
    ai = {int(n): i for i, n in enumerate(a_labels)}
    bi = {int(q): i for i, q in enumerate(b_labels)}
    triads = [
        (a, b, q, a + b + q)
        for a in range(2, nmax + 1)
        for b in range(a, nmax + 1)
        for q in range(1, nmax + 1)
        if a + b + q <= nmax
    ]
    omega_a = NU * np.log(a_labels.astype(float)) + V * a_labels
    omega_b = V * (1.0 + slope_error) * b_labels
    coupling = 0.02
    rng = np.random.default_rng(SEED)
    za0 = 0.005 * (rng.normal(size=len(a_labels)) + 1j * rng.normal(size=len(a_labels)))
    zb0 = 0.005 * (rng.normal(size=len(b_labels)) + 1j * rng.normal(size=len(b_labels)))
    for n, amplitude in ((2, 0.12), (3, 0.12j), (6, 0.65)):
        za0[ai[n]] += amplitude
    zb0[bi[1]] += 0.12

    def invariants(za: np.ndarray, zb: np.ndarray) -> tuple[float, float, float]:
        h = float(np.sum(omega_a * np.abs(za) ** 2) + np.sum(omega_b * np.abs(zb) ** 2))
        interaction = 0.0
        for a, b, q, c in triads:
            interaction += 2.0 * coupling * float(
                np.real(za[ai[c]] * np.conj(za[ai[a]]) * np.conj(za[ai[b]]) * np.conj(zb[bi[q]]))
            )
        momentum = float(np.sum(a_labels * np.abs(za) ** 2) + np.sum(b_labels * np.abs(zb) ** 2))
        charge = float(np.sum(np.abs(za) ** 2) - np.sum(np.abs(zb) ** 2))
        return h + interaction, momentum, charge

    def rhs(_t: float, y: np.ndarray) -> np.ndarray:
        na = len(a_labels)
        nb = len(b_labels)
        za = y[:na] + 1j * y[na : 2 * na]
        zb = y[2 * na : 2 * na + nb] + 1j * y[2 * na + nb :]
        ga = omega_a * za
        gb = omega_b * zb
        for a, b, q, c in triads:
            ia, ib, iq, ic = ai[a], ai[b], bi[q], ai[c]
            ga[ic] += coupling * za[ia] * za[ib] * zb[iq]
            if ia == ib:
                ga[ia] += 2.0 * coupling * za[ic] * np.conj(za[ia]) * np.conj(zb[iq])
            else:
                ga[ia] += coupling * za[ic] * np.conj(za[ib]) * np.conj(zb[iq])
                ga[ib] += coupling * za[ic] * np.conj(za[ia]) * np.conj(zb[iq])
            gb[iq] += coupling * za[ic] * np.conj(za[ia]) * np.conj(za[ib])
        dza = -1j * ga
        dzb = -1j * gb
        return np.concatenate((dza.real, dza.imag, dzb.real, dzb.imag))

    y0 = np.concatenate((za0.real, za0.imag, zb0.real, zb0.imag))
    times = np.linspace(0.0, 80.0, 161)
    sol = solve_ivp(rhs, (0.0, 80.0), y0, method="DOP853", rtol=1e-11, atol=1e-13, t_eval=times)
    if not sol.success:
        raise RuntimeError(sol.message)
    na = len(a_labels)
    nb = len(b_labels)
    za = sol.y[:na].T + 1j * sol.y[na : 2 * na].T
    zb = sol.y[2 * na : 2 * na + nb].T + 1j * sol.y[2 * na + nb :].T
    inv = np.array([invariants(x, y) for x, y in zip(za, zb)])
    pop = np.abs(za) ** 2
    tracked = [ai[n] for n in (2, 3, 6)]
    return {
        "slope_error": slope_error,
        "triads": len(triads),
        "hamiltonian_drift": float(np.max(np.abs(inv[:, 0] - inv[0, 0]))),
        "momentum_drift": float(np.max(np.abs(inv[:, 1] - inv[0, 1]))),
        "charge_drift": float(np.max(np.abs(inv[:, 2] - inv[0, 2]))),
        "max_tracked_population_excursion": float(np.max(np.abs(pop[:, tracked] - pop[0, tracked]))),
        "mode_6_population_range": [float(np.min(pop[:, ai[6]])), float(np.max(pop[:, ai[6]]))],
        "phonon_1_population_range": [float(np.min(np.abs(zb[:, bi[1]]) ** 2)), float(np.max(np.abs(zb[:, bi[1]]) ** 2))],
    }


def main() -> None:
    prime = sieve(N)
    labels = np.arange(4, N + 1)
    controls = {}
    rng = np.random.default_rng(SEED)
    kinds = ("matched", "slope_mismatch", "quadratic", "no_log")
    for kind in kinds:
        score = channel_scores(kind)
        controls[kind] = {
            "prime_dark_rate": float(np.mean(score[labels[prime[labels]]] < 0.5)),
            "composite_bright_rate": float(np.mean(score[labels[~prime[labels]]] >= 0.5)),
            "balanced_accuracy": float(
                0.5
                * (
                    np.mean(score[labels[prime[labels]]] < 0.5)
                    + np.mean(score[labels[~prime[labels]]] >= 0.5)
                )
            ),
            "max_prime_score": float(np.max(score[labels[prime[labels]]])),
            "min_composite_score": float(np.min(score[labels[~prime[labels]]])),
        }
    random_metrics = []
    for _ in range(16):
        score = channel_scores("random", rng)
        random_metrics.append(
            [
                np.mean(score[labels[prime[labels]]] < 0.5),
                np.mean(score[labels[~prime[labels]]] >= 0.5),
            ]
        )
    random_metrics = np.array(random_metrics)

    matched = channel_scores("matched")
    assert controls["matched"]["prime_dark_rate"] == 1.0
    assert controls["matched"]["composite_bright_rate"] == 1.0
    assert controls["no_log"]["prime_dark_rate"] == 0.0

    result = {
        "parameters": {"N": N, "nu": NU, "v": V, "tau": TAU, "seed": SEED},
        "line_shape_controls": controls,
        "random_dispersion_control": {
            "replicates": 16,
            "prime_dark_mean": float(np.mean(random_metrics[:, 0])),
            "prime_dark_sd": float(np.std(random_metrics[:, 0], ddof=1)),
            "composite_bright_mean": float(np.mean(random_metrics[:, 1])),
            "composite_bright_sd": float(np.std(random_metrics[:, 1], ddof=1)),
        },
        "matched_spectrum": {
            "largest_prime_score": float(np.max(matched[labels[prime[labels]]])),
            "smallest_composite_score": float(np.min(matched[labels[~prime[labels]]])),
        },
        "nonlinear_dynamics": [dynamics(0.0), dynamics(0.10)],
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
