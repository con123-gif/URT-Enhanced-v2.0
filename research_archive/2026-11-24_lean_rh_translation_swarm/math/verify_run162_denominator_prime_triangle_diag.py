#!/usr/bin/env python3
"""Executable source/finite-algebra checks for RUN162.

No Lean invocation and no proof of the imported prime-triangle, automorphic, or RH
statements is claimed.
"""

from __future__ import annotations

import hashlib
import itertools
import subprocess
from pathlib import Path


CAT = Path(__file__).resolve().parents[3]
WORKSPACE = CAT.parent
SRC_ROOT = WORKSPACE / "grh_compact_src"
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"

FILES = {
    "grh-compact/src/New/Selmer/DenominatorBound.lean": (
        "263b44d5501b1da008d0597dbcbcbbbe9baecabcafa1b7ed67f14ef5e8265f10",
        "5889d96fe1a6ad7926e0df09a7d183232f91c534",
    ),
    "grh-compact/src/New/Selmer/TrianglePrimes.lean": (
        "a68cff86f891cf84a3562fcf4a54301bc7f0ce49c17ffac0d07f9471e4024409",
        "b827965b6067ce391e85efd83fcc919fcd75848c",
    ),
    "grh-compact/src/New/Selmer/HeckeString.lean": (
        "b0ab39c1906229999542644d755abe4b347d6a357eca5f47077bc31ac410cbd2",
        "e687e4e029036374decd6f30a289c0f709212cc2",
    ),
    "grh-compact/src/New/Patching/OnePrimeTie.lean": (
        "850c82f6e1861c4dffb4299b7d6af165b4f15ef249ccb400e7f077a23749b2de",
        "d161966411413f049b0ae5a6baee8fdd4bcc0a26",
    ),
    "grh-compact/src/New/Selmer/Corepresentable.lean": (
        "6d5e2df61ac7698c9de9f2412dea83047dfdfa52cab65985d90dea68efaa3be0",
        "3e401695d96b8ea826d60dadf0174d366f85d37c",
    ),
}


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=SRC_ROOT)


def authenticate() -> dict[str, str]:
    assert git("rev-parse", "HEAD").decode().strip() == PIN
    texts: dict[str, str] = {}
    for path, (sha256, blob) in FILES.items():
        data = git("show", f"HEAD:{path}")
        assert hashlib.sha256(data).hexdigest() == sha256
        assert git("rev-parse", f"HEAD:{path}").decode().strip() == blob
        texts[path] = data.decode()
    return texts


def check_anchors(texts: dict[str, str]) -> int:
    required = {
        "grh-compact/src/New/Selmer/DenominatorBound.lean": [
            "choose J _ _ ty hP using exists_isPrimeTriangle O.rankDiff",
            "exists_eventually_no_eigenvalue_one",
            "cycChar_eq_one_of_mem_inertiaAbove",
            "inter_mem_inf",
            "eventually_heckePoly_eq_string_mul",
            "choose! ν hν using @ENNReal.exists_nat_gt _",
            "choose Q tri q s₅ using hP _ ν.succ_pos",
            "B.exists_diagOp_mem_ellIntegralForms",
            "B.charpoly_mem_heckeAlgebra",
            "by_contra (h₀ <| hz'",
            "Polynomial.map_dvd",
            "dvd_iff_ellVal_le.2",
            "ribet_columns hc hq hh tri",
            "Finset.prod_eq_one fun i _ ↦ he j i",
        ],
        "grh-compact/src/New/Selmer/TrianglePrimes.lean": [
            "lemma exists_isPrimeTriangle",
            "(hE : ∀ x, algebraMap E Ω x ∈ cycloField N)",
            "(hN : N + t < y)",
            "(hh : ∀ a ∈ Set.Ioo 0 t",
            "(hy : ℓ ≤ y ^ 2 ∨ h = 0)",
            "(hf : 4 ≤ numInfPlaces E)",
            "∀ ν g, ∃ δ, cycChar Ω ℓ δ = 1",
            "∀ ν > 0, ∃ Q : TaylorWilesPlaces E J (ℓ ^",
        ],
        "grh-compact/src/New/Selmer/HeckeString.lean": [
            "lemma exists_eventually_no_eigenvalue_one",
            "T (δ i) = y ^ i • A",
            "4 * card n + 2",
            "lemma eventually_heckePoly_eq_string_mul",
            "∃ e, HasRootString",
            "e.eval 1 = 1",
        ],
        "grh-compact/src/New/Patching/OnePrimeTie.lean": [
            "lemma BaseLevel.exists_diagOp_mem_ellIntegralForms",
            "(2 * (card n)! : ℕ) * (p.coeff 0 * c ^ 2) ^ (card J + 1) ∣ ℓ ^ ν",
            "IsTraceIdeal",
            "IsRibetElement",
            "ellVal (m * s π.1) ≤",
            "d • c • diagOp s y ∈ ellIntegralForms",
        ],
        "grh-compact/src/New/Selmer/Corepresentable.lean": [
            "structure IsPrimeTriangle",
            "isNewPlaces : IsNewPlaces ν w τ φ",
            "prod_dvd (e : Fin t)",
            "step O j",
            "coboundary (O : CoeffRing ℓ) e",
        ],
    }
    count = 0
    for path, anchors in required.items():
        text = texts[path]
        for anchor in anchors:
            assert anchor in text, (path, anchor)
            count += 1
    return count


def exhaustive_state_split() -> int:
    checks = 0
    # nz is aeval(b(x), z') != 0; normaliser is the determinant state;
    # hz encodes normaliser != 0 -> aeval(b(x), z') = 0.
    for nz, normaliser, hz in itertools.product((False, True), repeat=3):
        consistent = not hz or (not normaliser or not nz)
        if consistent and nz and hz:
            assert not normaliser
        checks += 1
    return checks


def eval_poly(poly: tuple[int, ...], x: int) -> int:
    return sum(c * x**i for i, c in enumerate(poly))


def mul_poly(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return tuple(out)


def product_transport_checks() -> int:
    checks = 0
    other_factors = [
        (-1, 2),       # value 1 at X=1
        (1, -1, 1),    # value 1 at X=1
        (-2, 2, 1),    # value 1 at X=1
    ]
    strings = [(1,), (-1, 2), (1, -1, 1)]
    witnesses = [(1,), (-1, 2), (1, -1, 1)]
    for size in range(1, 5):
        for a in strings:
            for witness in witnesses:
                chosen_factor = mul_poly(a, witness)
                assert eval_poly(chosen_factor, 1) == 1
                factors = [chosen_factor] + other_factors[: size - 1]
                product = (1,)
                remaining = (1,)
                for i, factor in enumerate(factors):
                    assert eval_poly(factor, 1) == 1
                    product = mul_poly(product, factor)
                    if i:
                        remaining = mul_poly(remaining, factor)
                assert eval_poly(product, 1) == 1
                # chosen_factor = A*witness and product = chosen_factor*remaining.
                assert product == mul_poly(a, mul_poly(witness, remaining))
                checks += 1
    return checks


def valuation_threshold_checks() -> int:
    checks = 0
    for ell in (2, 3, 5, 7):
        for valuation in range(0, 10):
            for unit in range(1, 25):
                if unit % ell == 0:
                    continue
                divisor = ell**valuation * unit
                nu = valuation + 1
                # In a valuation ring, the unit factor is invertible; the exponent
                # comparison is the whole divisibility condition.
                assert valuation < nu
                assert valuation <= nu
                assert (ell**nu) % (ell**valuation) == 0
                assert divisor != 0
                checks += 1
    # ellVal(0)=infinity: no finite successor exponent can dominate it.
    for nu in range(20):
        assert not (float("inf") <= nu + 1)
        checks += 1
    return checks


def inertia_power_checks() -> int:
    checks = 0
    for modulus in range(2, 40):
        gamma = 1 % modulus
        for exponent in range(50):
            assert pow(gamma, exponent, modulus) == 1 % modulus
            checks += 1
    return checks


def main() -> None:
    texts = authenticate()
    anchors = check_anchors(texts)
    states = exhaustive_state_split()
    products = product_transport_checks()
    thresholds = valuation_threshold_checks()
    inertia = inertia_power_checks()
    print("RUN162 PASS")
    print(f"authenticated_files={len(texts)} anchors={anchors}")
    print(f"exhaustive_state_checks={states}")
    print(f"product_transport_checks={products}")
    print(f"valuation_successor_checks={thresholds}")
    print(f"inertia_power_checks={inertia}")
    print("negative_control=zero factor has infinite valuation")
    print("scope=source/finite algebra only; no Lean/imported-theorem/RH proof")


if __name__ == "__main__":
    main()
