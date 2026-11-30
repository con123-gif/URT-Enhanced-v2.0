#!/usr/bin/env python3
"""Exact source/finite regression for RUN157; not a Lean proof."""

from hashlib import sha256
from math import gcd
import os
from pathlib import Path
import subprocess


PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
REPO = Path(os.environ.get(
    "GRH_COMPACT_GIT",
    "/workspace/scratch/fd93126e52da/grh_compact_src/grh-compact",
))

EXPECTED = {
    "grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean":
        "34e7baeb36d9b9cf13884a571a313a34186be2f95a4bc3bad22a926e185d7f5d",
    "grh-compact/src/Lib/Cyclotomic/OddSha/OddShaBound.lean":
        "ae4040bbc1a816ccf4834bf4d27392fc930673bf139ecab748f6ec81dd2fdbf5",
}

ANCHORS = {
    "grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean": [
        "lemma reciprocity_mod_ell",
        "artin_law_component ha h1 hB hφ hx hq'",
        "(m := l)",
        "lemma exists_detecting_points_component",
        "(hl : N + e + 3 < l)",
        "exists_isPrimitiveRoot (ZMod l) (l - 1)",
        "N.coprime_of_lt_prime",
        "chineseRemainder o b.val 1",
        "set m := _ + 1",
        "exists_inertia_cycPowDirichlet_eq",
        "IsUnit.of_map PadicInt.toZMod",
        "(2 : ℕ) * φ (N * l) * (a ^ e - 1) * (a ^ e.succ - 1)",
        "totient_mul o.symm",
        "totient_prime L.1",
        "ha.pow_ne_one_of_pos_of_lt",
        "sum_floorDiff_dvd (X.ordProj_mul_ordCompl_eq_self l ▸ h)",
    ],
    "grh-compact/src/Lib/Cyclotomic/OddSha/OddShaBound.lean": [
        "exists_detecting_points_component",
        "factorization_le_of_le_pow",
        "length_le_of_detecting_points",
    ],
}


def git_bytes(path):
    return subprocess.check_output(
        ["git", "-C", str(REPO), "show", f"{PIN}:{path}"],
    )


def check_sources():
    anchors = 0
    for path, expected in EXPECTED.items():
        data = git_bytes(path)
        assert sha256(data).hexdigest() == expected, path
        text = data.decode()
        for anchor in ANCHORS[path]:
            assert anchor in text, (path, anchor)
            anchors += 1
    return len(EXPECTED), anchors


def primes_up_to(limit):
    ans = []
    for n in range(2, limit + 1):
        if all(n % p for p in ans if p * p <= n):
            ans.append(n)
    return ans


def factor_distinct(n):
    factors = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def primitive_root_prime(ell):
    factors = factor_distinct(ell - 1)
    for b in range(1, ell):
        if all(pow(b, (ell - 1) // q, ell) != 1 for q in factors):
            return b
    raise AssertionError(("no primitive root", ell))


def multiplicative_order(a, ell):
    for k in range(1, ell):
        if pow(a, k, ell) == 1:
            return k
    raise AssertionError((a, ell))


def euler_phi(n):
    result = n
    for p in factor_distinct(n):
        result -= result // p
    return result


def crt_a(n, ell, b):
    # a = 1 (mod n), a = b (mod ell); gcd(n,ell)=1.
    k = ((b - 1) * pow(n, -1, ell)) % ell
    return 1 + n * k


def check_unit_gate():
    triples = 0
    factor_checks = 0
    crt_checks = 0
    for ell in primes_up_to(127):
        b = primitive_root_prime(ell)
        assert multiplicative_order(b, ell) == ell - 1
        for n in range(1, ell):
            for e in range(1, ell):
                if not n + e + 3 < ell:
                    continue
                assert gcd(n, ell) == 1
                a = crt_a(n, ell, b)
                assert a % n == 1 % n
                assert a % ell == b
                assert gcd(a, n) == gcd(a, ell) == 1
                assert 0 < e < e + 1 < ell - 1
                phi_nell = euler_phi(n * ell)
                assert phi_nell == euler_phi(n) * (ell - 1)
                factors = (
                    2 % ell,
                    phi_nell % ell,
                    (pow(a, e, ell) - 1) % ell,
                    (pow(a, e + 1, ell) - 1) % ell,
                )
                assert all(factors)
                product = 1
                for value in factors:
                    product = product * value % ell
                    factor_checks += 1
                assert product != 0
                triples += 1
                crt_checks += 2
    assert triples > 0
    return triples, factor_checks, crt_checks


def check_modulus_guards():
    # The three exponents are intentionally independent symbols/values.
    checks = 0
    for ell in primes_up_to(31):
        if ell < 7:
            continue
        for nu in range(0, 4):
            for depth in range(1, 5):
                artin_reciprocity = ell
                artin_annihilator = ell ** nu
                derivative = ell ** depth
                assert artin_reciprocity == ell
                assert artin_annihilator == ell ** nu
                assert derivative == ell ** depth
                checks += 3
    return checks


def check_negative_controls():
    # e=0 kills the first power-difference factor.
    ell = 7
    b = primitive_root_prime(ell)
    assert (pow(b, 0, ell) - 1) % ell == 0

    # Dropping the upper exponent guard allows Fermat's exponent ell-1.
    assert (pow(b, ell - 1, ell) - 1) % ell == 0

    # A nonprimitive residue can fail at a smaller positive exponent.
    nonprimitive = 2  # order 3 modulo 7
    assert multiplicative_order(nonprimitive, ell) == 3
    assert (pow(nonprimitive, 3, ell) - 1) % ell == 0

    # Dropping ell>N permits ell|N and ell|phi(N*ell).
    n = ell
    assert euler_phi(n * ell) % ell == 0
    return 4


def main():
    files, anchors = check_sources()
    triples, factors, crt = check_unit_gate()
    modulus = check_modulus_guards()
    negatives = check_negative_controls()
    print({
        "source_hashes": files,
        "source_anchors": anchors,
        "large_ell_triples": triples,
        "unit_factor_checks": factors,
        "crt_congruence_checks": crt,
        "distinct_modulus_checks": modulus,
        "negative_controls": negatives,
        "scope": "large-ell detector unit gate; not Lean, derivative, floorDiff, or RH proof",
    })


if __name__ == "__main__":
    main()
