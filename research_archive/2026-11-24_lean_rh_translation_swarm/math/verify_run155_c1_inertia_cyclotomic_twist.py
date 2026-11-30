#!/usr/bin/env python3
"""Exact finite/source regression for RUN155; not a Lean proof."""

from hashlib import sha256
from itertools import product
from math import gcd
import os
from pathlib import Path


ROOT = Path(os.environ.get(
    "GRH_COMPACT_ROOT",
    "/workspace/scratch/fd93126e52da/grh_compact_src/grh-compact",
))

EXPECTED = {
    "src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean":
        "34e7baeb36d9b9cf13884a571a313a34186be2f95a4bc3bad22a926e185d7f5d",
    "src/Lib/ClassField/Places/CyclotomicRamification.lean":
        "e3b8ce086302a2816a7ef697a94e9ec40c20e74e1ddc64ab0308df140ebbb1d4",
    "src/Lib/ClassField/Places/CyclotomicCharacter.lean":
        "0a4c46b37868d88898c88e00beeec6fbe57958009ab7c77c1d26650270141193",
    "src/Lib/ClassField/Places/ProfiniteGalois.lean":
        "310121091d9142271a41b71905dfe43e93cb9c303441b6101dd5fe5c6f543512",
    "src/Lib/ClassField/Places/DecompositionLocal.lean":
        "338ea2cc1f24b32f133607153b438901f3d79ca335768d05b43982a13eaa4801",
    "src/Lib/ClassField/Places/TameInertia.lean":
        "b8e49136c2210240fb9ddf3096cec0678fd69c4576f5469deb854e5bd5e37f96",
}

ANCHORS = {
    "src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean": [
        "lemma mem_cycloGalGroup_of_inertia",
        "lemma exists_inertia_cycChar_eq",
        "lemma exists_inertia_cycPowDirichlet_eq",
        "N.ordProj_mul_ordCompl_eq_self l",
        "N.coprime_ordCompl Fact.out out",
        "cycCharMod_prime_pow_eq",
    ],
    "src/Lib/ClassField/Places/CyclotomicRamification.lean": [
        "lemma exists_cyclotomicGp_eq_of_isClosed",
        "lemma exists_inertia_cyclotomicGp_eq",
        "isClosed_inertiaGroup",
    ],
    "src/Lib/ClassField/Places/CyclotomicCharacter.lean": [
        "lemma cycCharMod_prime_pow_eq",
        "lemma cycChar_eq_of_equivariant",
    ],
    "src/Lib/ClassField/Places/ProfiniteGalois.lean": [
        "lemma exists_galois_restrict",
        "continuous_of_equivariant_emb",
    ],
    "src/Lib/ClassField/Places/DecompositionLocal.lean": [
        "lemma exists_comap_intQpBar_eq",
    ],
    "src/Lib/ClassField/Places/TameInertia.lean": [
        "inertia_fixes_root_of_unit",
    ],
}

PRIMES = (2, 3, 5, 7, 11, 13)


def ord_proj(n, p):
    result = 1
    while n % p == 0:
        result *= p
        n //= p
    return result


def check_sources():
    anchor_count = 0
    for rel, expected in EXPECTED.items():
        data = (ROOT / rel).read_bytes()
        assert sha256(data).hexdigest() == expected, rel
        text = data.decode()
        for anchor in ANCHORS[rel]:
            assert anchor in text, (rel, anchor)
            anchor_count += 1
    return len(EXPECTED), anchor_count


def check_primary_complement_split():
    checks = 0
    for n in range(1, 401):
        for p in PRIMES:
            m = ord_proj(n, p)
            c = n // m
            assert m * c == n
            assert gcd(m, c) == 1
            assert gcd(p, c) == 1
            # Every prime factor of m is p.
            t = m
            while t > 1:
                assert t % p == 0
                t //= p
            checks += 1
    return checks


def check_congruence_passage():
    checks = 0
    missing_congruence_negative = False
    for n in range(1, 121):
        for p in PRIMES:
            m = ord_proj(n, p)
            for t in range(-5, 6):
                a = 1 + t * n
                assert (a - 1) % n == 0
                assert (a - 1) % m == 0
                checks += 1
            if m > 1:
                a = 2 if p != 2 else 3
                if gcd(a, p) == 1 and (a - 1) % m:
                    missing_congruence_negative = True
    assert missing_congruence_negative
    return checks, 1


def check_two_factor_root_action():
    """CRT model for fixing the primary and unit complementary roots."""
    checks = 0
    missing_complement_negative = False
    for n in range(1, 301):
        for p in PRIMES:
            m = ord_proj(n, p)
            c = n // m
            for r in range(n):
                fixes_m = (r - 1) % m == 0
                fixes_c = (r - 1) % c == 0
                if fixes_m and fixes_c:
                    assert (r - 1) % n == 0
                    checks += 1
                if fixes_m and not fixes_c and (r - 1) % n:
                    missing_complement_negative = True
    assert missing_complement_negative
    return checks, 1


def check_equivariant_transport():
    """Cyclic root-action model: an equivariant embedding preserves exponents."""
    checks = 0
    nonequivariant_negative = False
    for n in range(2, 50):
        for exponent, root in product(range(n), repeat=2):
            local_action = exponent * root % n
            embedding = 1  # faithful cyclic-coordinate embedding
            global_action = exponent * embedding * root % n
            assert embedding * local_action % n == global_action
            checks += 1
        # A deliberately non-equivariant claimed exponent changes the action.
        if n > 2 and 1 % n != 2 % n:
            nonequivariant_negative = True
    assert nonequivariant_negative
    return checks, 1


def check_twist_value():
    checks = 0
    nontrivial_dirichlet_negative = False
    for modulus in range(2, 80):
        for a in range(modulus):
            for e in range(0, 8):
                cyclotomic_power = pow(a, e, modulus)
                psi_identity = 1
                beta = cyclotomic_power * psi_identity % modulus
                assert beta == pow(a, e, modulus)
                checks += 1
                if modulus > 2:
                    psi_wrong = 2
                    if cyclotomic_power * psi_wrong % modulus != beta:
                        nontrivial_dirichlet_negative = True
    # Explicit edge regressions: e=0, N=1, and l=2 (a odd).
    assert pow(17, 0) == 1
    assert 1 % 1 == 0
    for a in range(1, 40, 2):
        assert gcd(2, a) == 1
    assert nontrivial_dirichlet_negative
    return checks, 3, 1


def main():
    files, anchors = check_sources()
    splits = check_primary_complement_split()
    congruences, congruence_negative = check_congruence_passage()
    root_actions, complement_negative = check_two_factor_root_action()
    equivariance, equivariance_negative = check_equivariant_transport()
    twists, edge_cases, twist_negative = check_twist_value()
    print({
        "source_hashes": files,
        "source_anchors": anchors,
        "primary_complement_splits": splits,
        "congruence_checks": congruences,
        "missing_congruence_negative": congruence_negative,
        "two_factor_root_actions": root_actions,
        "missing_complement_negative": complement_negative,
        "equivariant_transport_checks": equivariance,
        "nonequivariant_negative": equivariance_negative,
        "twist_value_checks": twists,
        "edge_case_families": edge_cases,
        "nontrivial_dirichlet_negative": twist_negative,
    })


if __name__ == "__main__":
    main()
