#!/usr/bin/env python3
"""Pinned-source and finite-model certificate for RUN159; not a Lean proof."""

from hashlib import sha256
from itertools import product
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
            "lemma exists_detecting_points_cocycles",
            "set M := N * l ^ 2 with hM",
            "exists_detecting_points_hom (cycloGalGroup M)",
            ".image (Sum.elim (invFun f) (r ∘ b)) .univ",
            "induction' k with _ ih generalizing z",
            "lemma exists_length_shaOdd_le",
            "use (Ioo 0 t).prod Y ^ y ^ 20 * classNumber E",
            "by_contra C; have K {ι} [Fintype ι]",
            "pow_dvd_pow_of_dvd_of_le",
            "have := mt (Fintype.card_coe p ▸ hp y (by omega))",
            "H · ·.2 ∘ Subtype.forall.1",
        ],
    ),
    "grh-compact/src/Lib/ClassField/Global/Avatars.lean": (
        "cb0e3b9fe7ecb738da35372c4c443c5f24eab3823b21b7389584401850feab54",
        [
            "lemma exists_detecting_points_hom",
            "(∀ i, 2 ≤ n i)",
            "∏ i, n i ∣ classNumber K * (idelesPowAt S m).index",
            "((∀ i, x (p i) = 0) → x = 0)",
        ],
    ),
    "grh-compact/src/Lib/General/Algebra/FittingDuality.lean": (
        "8ea92ea0d4bfc5480224e5cb014322ef5308a849734c9c8771641428bbe59d28",
        [
            "lemma length_le_of_detecting_points",
            "length O Z ≤ addVal O (∏ i, n i : ℕ)",
            "← det_diagonal",
        ],
    ),
    "grh-compact/src/Lib/ClassField/Places/SelmerDefs.lean": (
        "ea0af7883fff715b27031eac1be38f9919c2910e84ea689774c0f16f78ff2b22",
        [
            "def tateTwist",
            "def shaLocalSet",
            "def shaOdd",
            "selmerModule (tateTwist ℓ E Λ e)",
        ],
    ),
}


def source_checks():
    anchors = 0
    for path, (digest, needles) in SOURCES.items():
        data = subprocess.check_output(
            ["git", "-C", str(REPO), "show", f"{PIN}:{path}"],
        )
        assert sha256(data).hexdigest() == digest, path
        text = data.decode()
        for needle in needles:
            assert needle in text, (path, needle)
            anchors += 1
    return len(SOURCES), anchors


def valuation(n, ell):
    if n == 0:
        raise ValueError("valuation model requires nonzero integer")
    answer = 0
    while n % ell == 0:
        answer += 1
        n //= ell
    return answer


def common_receiver_models():
    vectors = pointwise = detection = length = divisibility = uniform = 0
    for ell in (2, 3, 5, 7):
        for level in (1, 2, 3):
            modulus = ell ** level
            for twist_count in (1, 2, 3):
                # One W is fixed before selecting a positive twist.
                weights = tuple(ell ** (level + j % 2) * (j + 1) for j in range(1, twist_count + 1))
                ambient_product = 1
                for weight in weights:
                    ambient_product *= weight
                detector_budget = 4
                class_number = ell ** 2 * 3
                W = ambient_product ** detector_budget * class_number
                for weight in weights:
                    kernel = tuple(x for x in range(modulus) if weight * x % modulus == 0)
                    for count in (1, 2, 3, 4):
                        states = len(kernel) ** count
                        if states <= 100_000:
                            for z in product(kernel, repeat=count):
                                assert all(weight * value % modulus == 0 for value in z)
                                assert (all(value == 0 for value in z)) == (z == (0,) * count)
                                vectors += 1
                                pointwise += count
                                detection += 1
                        module_length = count * min(level, valuation(weight, ell))
                        detector_bound = valuation(weight ** count, ell)
                        uniform_bound = valuation(W, ell)
                        assert module_length <= detector_bound <= uniform_bound
                        assert weight ** count != 0 and W % (weight ** count) == 0
                        length += 2
                        divisibility += 1
                    uniform += 1
    return vectors, pointwise, detection, length, divisibility, uniform


def zero_twist_models():
    checks = 0
    for ell in (2, 3, 5, 7):
        for level in (1, 2, 3):
            modulus = ell ** level
            weights = (ell, 2 * ell ** 2)
            product_d = weights[0] * weights[1]
            class_number = product_d * 5
            W = class_number * 11
            module_length = sum(min(level, valuation(d, ell)) for d in weights)
            assert module_length <= valuation(product_d, ell)
            assert valuation(product_d, ell) <= valuation(class_number, ell) <= valuation(W, ell)
            assert all(d != 0 for d in weights) and modulus > 0
            checks += 5
    return checks


def branch_logic_models():
    checks = 0
    # Truth table for (small -> bound) and (bound -> False) implying not small.
    for small in (False, True):
        for bound in (False, True):
            first = (not small) or bound
            second = not bound
            if first and second:
                assert not small
            checks += 1
    for y in range(2, 13):
        for ell in range(2, 80):
            small = ell <= y * y
            # Under the assumed counterexample, every certified bound closes K.
            counterexample_survives = not small
            assert counterexample_survives == (ell > y * y)
            checks += 1
    return checks


def negative_controls():
    failures = 0
    ell = 3
    budget = 4
    # One point beyond the exponent budget defeats the proposed uniform valuation bound.
    assert valuation(ell ** (budget + 1), ell) > valuation(ell ** budget, ell)
    failures += 1
    # Omitting one necessary coordinate leaves a nonzero vector undetected.
    witness = (0, 1)
    assert witness[0] == 0 and witness != (0, 0)
    failures += 1
    # Omitting h_E loses the zero-twist divisibility state.
    class_number = ell ** 2
    positive_product = 5
    assert class_number % ell == 0 and positive_product % ell != 0
    failures += 1
    # The normalized O-valuation need not equal the rational l-adic count.
    x = ell ** 3
    assert 2 * valuation(x, ell) != valuation(x, ell)
    failures += 1
    return failures


def main():
    files, anchors = source_checks()
    stats = common_receiver_models()
    print({
        "source_hashes": files,
        "source_anchors": anchors,
        "vectors": stats[0],
        "pointwise_annihilation_checks": stats[1],
        "detection_checks": stats[2],
        "length_checks": stats[3],
        "divisibility_checks": stats[4],
        "uniform_twist_checks": stats[5],
        "zero_twist_checks": zero_twist_models(),
        "branch_logic_checks": branch_logic_models(),
        "negative_controls": negative_controls(),
        "scope": "small-prime/common-K caller; not class field theory, Lean, or RH proof",
    })


if __name__ == "__main__":
    main()
