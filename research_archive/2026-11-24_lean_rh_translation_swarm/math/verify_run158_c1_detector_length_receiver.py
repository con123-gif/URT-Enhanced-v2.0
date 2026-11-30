#!/usr/bin/env python3
"""Pinned source and exact finite receiver regression for RUN158; not Lean."""

from hashlib import sha256
from itertools import product
from math import prod
import os
from pathlib import Path
import subprocess


PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
REPO = Path(os.environ.get(
    "GRH_COMPACT_GIT",
    "/workspace/scratch/fd93126e52da/grh_compact_src/grh-compact",
))

SOURCES = {
    "grh-compact/src/Lib/Cyclotomic/OddSha/OddShaBound.lean": (
        "ae4040bbc1a816ccf4834bf4d27392fc930673bf139ecab748f6ec81dd2fdbf5",
        [
            "by_contra C; have K {ι} [Fintype ι]",
            "length_le_of_detecting_points (.funUnique ..)",
            "nsmul_component_eq_zero hS k he",
            "choose! γ hγ using (exists_detecting_points_component",
            "fun (t, ψ, i) ↦ b (s t) (γ ψ i)",
            "factorization_le_of_le_pow",
            "add_one_le_of_lt (?_ : y ^ 6 < y ^ 18)",
        ],
    ),
    "grh-compact/src/Lib/General/Algebra/FittingDuality.lean": (
        "8ea92ea0d4bfc5480224e5cb014322ef5308a849734c9c8771641428bbe59d28",
        [
            "lemma length_ker_le_addVal_det",
            "lemma length_le_of_detecting_points",
            "length O Z ≤ addVal O (∏ i, n i : ℕ)",
            "Nat.cast_prod, ← det_diagonal",
            "length_le_of_injective",
            ".restrict (pi ((e.1 ∘ₗ proj ·) ∘ q))",
        ],
    ),
    "grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean": (
        "34e7baeb36d9b9cf13884a571a313a34186be2f95a4bc3bad22a926e185d7f5d",
        [
            "lemma exists_detecting_points_component",
            "Fin (X.factorization l + 1)",
            "∀ x ∈ component l e ψ ν",
            "(∀ i, x (γ i) = 0) → x = 0",
        ],
    ),
}


def source_checks():
    anchors = 0
    for path, (expected, needles) in SOURCES.items():
        data = subprocess.check_output(
            ["git", "-C", str(REPO), "show", f"{PIN}:{path}"],
        )
        assert sha256(data).hexdigest() == expected, path
        text = data.decode()
        for needle in needles:
            assert needle in text, (path, needle)
            anchors += 1
    return len(SOURCES), anchors


def ell_val(x, ell):
    answer = 0
    while x % ell == 0:
        answer += 1
        x //= ell
    return answer


def receiver_regression():
    vectors = injections = kernel_checks = length_checks = transports = 0
    negatives = 0
    for ell in (2, 3, 5, 7):
        for exponent in (1, 2, 3):
            modulus = ell ** exponent
            for rank in (1, 2, 3):
                # Keep enumeration genuinely exhaustive without making the
                # certificate depend on an enormous 7^9 state space.
                if modulus ** rank > 200_000:
                    continue
                # A transported detector family is just a permutation of all coordinates.
                for shift in range(rank):
                    order = tuple((i + shift) % rank for i in range(rank))
                    seen = set()
                    weight = modulus * (ell + 1)  # v_l(weight) = exponent.
                    for z in product(range(modulus), repeat=rank):
                        ev = tuple(z[i] for i in order)
                        seen.add(ev)
                        assert all((weight * value) % modulus == 0 for value in ev)
                        assert (all(value == 0 for value in ev)) == all(value == 0 for value in z)
                        vectors += 1
                        kernel_checks += rank
                    assert len(seen) == modulus ** rank
                    injections += 1
                    transports += rank
                    module_length = exponent * rank
                    diagonal_bound = ell_val(weight ** rank, ell)
                    assert module_length <= diagonal_bound
                    assert diagonal_bound == sum(ell_val(weight, ell) for _ in order)
                    length_checks += 2

                # Omitting a coordinate leaves a visible nonzero common kernel and
                # gives the false shortened bound (r-1)n < rn.
                if rank > 1:
                    omitted = tuple(range(rank - 1))
                    witness = tuple([0] * (rank - 1) + [1])
                    assert all(witness[i] == 0 for i in omitted) and any(witness)
                    assert exponent * (rank - 1) < exponent * rank
                    negatives += 2
    return vectors, injections, kernel_checks, length_checks, transports, negatives


def finite_index_regression():
    checks = 0
    # The native full index U x Psi x Fin(d) is finite and has product cardinality.
    for phi_n in range(1, 13):
        for detector_depth in range(1, 9):
            index = tuple(product(range(phi_n), range(phi_n), range(detector_depth)))
            assert len(index) == phi_n * phi_n * detector_depth
            assert len(set(index)) == len(index)
            checks += 2
    return checks


def main():
    files, anchors = source_checks()
    stats = receiver_regression()
    finite = finite_index_regression()
    print({
        "source_hashes": files,
        "source_anchors": anchors,
        "vectors": stats[0],
        "injective_families": stats[1],
        "diagonal_kernel_checks": stats[2],
        "length_checks": stats[3],
        "transported_coordinates": stats[4],
        "negative_controls": stats[5],
        "finite_index_checks": finite,
        "scope": "finite detector-to-length receiver; not Lean, ComponentBound, or RH proof",
    })


if __name__ == "__main__":
    main()
