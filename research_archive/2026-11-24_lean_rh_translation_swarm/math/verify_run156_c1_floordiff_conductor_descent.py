#!/usr/bin/env python3
"""Exact source/finite regression for RUN156; not a Lean proof."""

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
    "grh-compact/src/Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean":
        "e1413c22afaa68717a901a61d5e42045d2b149c75d97a61c904038b27a3cb3a4",
    "grh-compact/src/Lib/Cyclotomic/Stickelberger/GaussSums.lean":
        "f321b895e1f5191734ce154f2bd19c288f6be2590520a462f4f2723a02935270",
    "grh-compact/src/Lib/Cyclotomic/Kolyvagin/Components.lean":
        "fbe12b320b76c60a109be22f05ca164385c4f495150e56b12b11865815bf19b4",
}

ANCHORS = {
    "grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean": [
        "lemma sum_floorDiff_dvd",
        "h.2 a t O ψ",
        "one_sub_dvd_one_sub_pow",
        "W _ (r.pow_left n.succ)",
        "W _ (r.pow_left n)",
        "sum_of_injOn",
        "neg_bijective.sum_comp",
        "sum_floorDiff_dvd h hc he ν t r",
        "sum_floorDiff_dvd (X.ordProj_mul_ordCompl_eq_self l ▸ h)",
    ],
    "grh-compact/src/Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean": [
        "def IsStickelbergerBound",
        "∃ w, ∀ m [NeZero m]",
        "lemma exists_isStickelbergerBound",
    ],
    "grh-compact/src/Lib/Cyclotomic/Stickelberger/GaussSums.lean": [
        "noncomputable def floorDiff",
        "lemma sum_floorDiff",
    ],
    "grh-compact/src/Lib/Cyclotomic/Kolyvagin/Components.lean": [
        "noncomputable def cycPowDirichlet",
        "ψ.toUnitHom.comp (cycCharMod Ω N)",
        "cycCharIn (Γ := Gal(Ω/ℚ)) O Ω l ^ e",
    ],
}

PRIMES = (2, 3, 5)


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


def principal_character(n, x):
    return int(gcd(n, x) == 1)


def odd_character_mod3(_, x):
    return (0, 1, -1)[x % 3]


def odd_character_mod4(_, x):
    return (0, 1, 0, -1)[x % 4]


def full_sum(n, ell, k, a, e, character):
    modulus = n * ell ** k
    return sum(
        (a * t // modulus) * t ** e * character(n, t)
        for t in range(modulus)
    )


def unit_sum(n, ell, k, a, e, character):
    modulus = n * ell ** k
    return sum(
        (a * u // modulus) * u ** e * character(n, u)
        for u in range(modulus) if gcd(u, modulus) == 1
    )


def floor_diff_sum(n, ell, k, a, e, character):
    modulus = n * ell ** k
    return sum(
        ((a * u // modulus) - (a * ((-u) % modulus) // modulus))
        * u ** e * character(n, u)
        for u in range(modulus) if gcd(u, modulus) == 1
    )


def check_conductor_and_parity():
    conductor_checks = 0
    parity_checks = 0
    edge_l_divides_n = 0
    cases = []
    for n in range(1, 9):
        for e in (1, 3):
            cases.append((n, e, principal_character))
    cases.extend([
        (3, 2, odd_character_mod3),
        (3, 4, odd_character_mod3),
        (4, 2, odd_character_mod4),
        (4, 4, odd_character_mod4),
    ])
    for n, e, character in cases:
        for ell in PRIMES:
            for k in range(1, 4):
                modulus = ell ** k
                for s in range(1, 5):
                    a = 1 + s * n
                    if gcd(a, ell) != 1:
                        continue
                    top = full_sum(n, ell, k, a, e, character)
                    lower = full_sum(n, ell, k - 1, a, e, character)
                    q = ell ** e * character(n, ell)
                    units = unit_sum(n, ell, k, a, e, character)
                    assert top - q * lower == units
                    conductor_checks += 1
                    if n % ell == 0:
                        assert character(n, ell) == 0
                        edge_l_divides_n += 1
                    fd = floor_diff_sum(n, ell, k, a, e, character)
                    assert (fd - 2 * units) % modulus == 0
                    parity_checks += 1
    assert edge_l_divides_n > 0
    return conductor_checks, parity_checks, edge_l_divides_n


def divides_mod(s, b, modulus):
    return b % gcd(s, modulus) == 0


def check_nilpotent_witness():
    checks = 0
    for ell in PRIMES:
        for k in range(1, 5):
            modulus = ell ** k
            for e in range(1, 4):
                for psi_ell in (-1, 0, 1):
                    q = ell ** e * psi_ell % modulus
                    assert pow(q, k, modulus) == 0
                    inverse = sum(q ** j for j in range(k)) % modulus
                    assert (inverse * (1 - q) - 1) % modulus == 0
                    for w in range(modulus):
                        for s in range(modulus):
                            b = inverse * w * s % modulus
                            assert ((1 - q) * b - w * s) % modulus == 0
                            assert divides_mod(s, b, modulus)
                            checks += 1
    return checks


def check_negative_controls():
    # Without oddness, floorDiff need not be twice the positive-floor unit sum.
    n, ell, k, a, e = 1, 3, 1, 2, 2
    fd = floor_diff_sum(n, ell, k, a, e, principal_character)
    units = unit_sum(n, ell, k, a, e, principal_character)
    assert (fd - 2 * units) % ell ** k != 0

    # At e=0 and psi(ell)=1, q=1: (1-q)B=wS can hold with S=0, B nonzero.
    modulus, q, b, w, s = 3, 1, 2, 1, 0
    assert ((1 - q) * b - w * s) % modulus == 0
    assert not divides_mod(s, b, modulus)

    # Distinct adjacent-conductor witnesses do not imply a common-w identity.
    lost_shared_witness = None
    for ell in PRIMES:
        for k in range(2, 4):
            modulus = ell ** k
            lower_modulus = ell ** (k - 1)
            q = ell
            for b in range(modulus):
                for top_t in range(modulus):
                    for low_t in range(modulus):
                        for w_top in range(modulus):
                            if (b - 2 * w_top * top_t) % modulus:
                                continue
                            for w_low in range(modulus):
                                if (b - 2 * w_low * low_t) % lower_modulus:
                                    continue
                                s_value = 2 * (top_t - q * low_t) % modulus
                                if not divides_mod(s_value, b, modulus):
                                    lost_shared_witness = (
                                        ell, k, b, top_t, low_t, w_top, w_low,
                                    )
                                    break
                            if lost_shared_witness:
                                break
                        if lost_shared_witness:
                            break
                    if lost_shared_witness:
                        break
                if lost_shared_witness:
                    break
            if lost_shared_witness:
                break
        if lost_shared_witness:
            break
    assert lost_shared_witness is not None

    # If ell divides a, the lower-conductor Stickelberger premise is unavailable.
    assert gcd(2, 2) != 1
    return 4, lost_shared_witness


def main():
    files, anchors = check_sources()
    conductor, parity, ell_divides_n = check_conductor_and_parity()
    witness_checks = check_nilpotent_witness()
    negatives, shared_counterexample = check_negative_controls()
    print({
        "source_hashes": files,
        "source_anchors": anchors,
        "conductor_descent_checks": conductor,
        "odd_floorDiff_checks": parity,
        "ell_divides_N_edges": ell_divides_n,
        "nilpotent_witness_checks": witness_checks,
        "negative_controls": negatives,
        "different_w_counterexample": shared_counterexample,
    })


if __name__ == "__main__":
    main()
