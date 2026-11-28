#!/usr/bin/env python3
"""Exact rational regression for RUN115's weighted/two-stage inequalities."""

from fractions import Fraction
import json
import random


SEED = 20261128
TRIALS = 1200


def q(rng: random.Random, low: int = 0, high: int = 20) -> Fraction:
    return Fraction(rng.randint(low, high), rng.randint(1, 9))


def main() -> None:
    rng = random.Random(SEED)
    weighted = 0
    combined = 0

    for _ in range(TRIALS):
        n = rng.randint(0, 14)
        x = q(rng)
        K = [q(rng) for _ in range(n)]
        w = [q(rng) for _ in range(n)]
        J = [q(rng, 0, int(20 * x + 1)) for _ in range(n)]
        J = [min(j, x * k) for j, k in zip(J, K)]
        source = sum((k * wi for k, wi in zip(K, w)), Fraction(0))
        target = sum((j * wi for j, wi in zip(J, w)), Fraction(0))
        B = source + q(rng)
        assert target <= x * B
        weighted += 1

        k = q(rng)
        d = k * x + q(rng)
        c = q(rng)
        prefix = c * d * B - q(rng)
        tail = k * target - q(rng)
        total = prefix + tail - q(rng)
        assert total <= (c + 1) * d * B
        combined += 1

    K = [Fraction(1)]
    J = [Fraction(0)]
    w = [Fraction(-1)]
    x = Fraction(1)
    assert J[0] <= x * K[0]
    assert not (J[0] * w[0] <= x * K[0] * w[0])

    print(json.dumps({
        "status": "PASS",
        "seed": SEED,
        "weighted_trials": weighted,
        "combined_trials": combined,
        "negative_weight_control": "PASS",
    }, sort_keys=True))


if __name__ == "__main__":
    main()
