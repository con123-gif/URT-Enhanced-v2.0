#!/usr/bin/env python3
"""Source and finite controls for RUN170.

This authenticates the proportional-orbit proof chain.  It is not a Lean
replay and does not prove the complex theta dimension theorem.
"""

from __future__ import annotations

import hashlib
import math
import subprocess
from fractions import Fraction
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "e77d2e8c66207dfa5defc8e3fedbe88ca413238e"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "3c7d4943ea8614adcd36c7556e0f62849a40f6a3",
    "LIVE_OBLIGATIONS.md": "088123d8ceeca34a84310291cad6de2abee8c73d",
    "RH_MANAGER_BOARD.md": "3937ae291b2d588e830b08cd376777b26ff089f5",
}

EXPECTED = {
    "grh-compact/src/Lib/Shimura/GoodReduction/ThetaOrthogonality.lean":
        "7274234164f763d7e90a374f8fc3fb03386789a771e2aa25cb6e39b851bc4acf",
    "grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean":
        "7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0",
    "grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean":
        "ff9069d68b5db748943d106e463e4bcddccf8677baf63b6aee0e653ccc2f5549",
    "grh-compact/src/Lib/Shimura/ThetaGroup/ComplexComparison.lean":
        "79d34e6199ab5d15b94149731f6f8f2651de5279a4ab762404c2b4c9bb73b0a2",
    "grh-compact/src/Lib/Shimura/ThetaGroup/RigidFibres.lean":
        "fef6b0319c6521343d21faa443402a889badfa957259ffd136b134c5f7c4a2c2",
}

checks = 0
failures: list[str] = []


def check(label: str, condition: bool) -> None:
    global checks
    checks += 1
    if not condition:
        failures.append(label)


def show(repo: Path, rev: str, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{rev}:{path}"])


def source(path: str) -> str:
    data = show(SOURCE, PIN, path)
    check(f"sha256:{path}", hashlib.sha256(data).hexdigest() == EXPECTED[path])
    return data.decode()


def vp(x: Fraction, p: int) -> int:
    if x == 0:
        return 10**9
    a, b = abs(x.numerator), x.denominator
    result = 0
    while a % p == 0:
        a //= p
        result += 1
    while b % p == 0:
        b //= p
        result -= 1
    return result


def main() -> int:
    check("source-pin", subprocess.check_output(
        ["git", "-C", str(SOURCE), "rev-parse", "HEAD"], text=True
    ).strip() == PIN)
    check("base-present", subprocess.run(
        ["git", "-C", str(CATHEDRAL), "cat-file", "-e", f"{BASE}^{{commit}}"],
        check=False,
    ).returncode == 0)
    for path, blob in DOC_BLOBS.items():
        actual = subprocess.check_output(
            ["git", "-C", str(CATHEDRAL), "rev-parse", f"{BASE}:{ROOT}/{path}"], text=True
        ).strip()
        check(f"doc:{path}", actual == blob)
    predecessor = subprocess.check_output([
        "git", "-C", str(CATHEDRAL), "rev-parse",
        f"{BASE}:{ROOT}/math/2026-12-01_RUN169_C2_RIGIDITY_COORDINATE_BUNDLE_RECONSTRUCTION.md",
    ], text=True).strip()
    check("predecessor:run169", predecessor == "17539ea02854d95fba2125cede1a38c887d42099")

    orth = source("grh-compact/src/Lib/Shimura/GoodReduction/ThetaOrthogonality.lean")
    dim = source("grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean")
    shifts = source("grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean")
    comparison = source("grh-compact/src/Lib/Shimura/ThetaGroup/ComplexComparison.lean")
    rigid = source("grh-compact/src/Lib/Shimura/ThetaGroup/RigidFibres.lean")

    anchors = [
        ("positive-form", "[hp : IsPosRiemann B]" in orth),
        ("valuation-domain", "[ValuationRing O]" in orth and "[IsFractionRing O ℂ]" in orth),
        ("finite-families", "[Finite ι] [Finite κ]" in orth),
        ("selected-nonzero", "(f0 : f i ≠ 0) (g0 : g k ≠ 0)" in orth),
        ("unit-N", "(n : IsUnit (N : O))" in orth),
        ("kills-quotient", "N • a ∈ L" in orth),
        ("unit-phase-product", "c a * c (-a)" in orth and "∃ e : Oˣ" in orth),
        ("exact-conclusion", "(∀ k, (g k).1 ∈ M) ↔ ∀ i, γ • (f i).1 ∈ M" in orth),
        ("finite-quotient", "H.fintypeOfIndexNeZero" in orth),
        ("orbit-operator", "let A (s : _ ⧸ H)" in orth),
        ("valuation-maximum", "Finite.exists_max" in orth and "ValuationRing.valuation O ℂ" in orth),
        ("card-unit", "card_dvd_exponent_nsmul_rank'" in orth and "isUnit_of_dvd_unit" in orth),
        ("schur-sum", "lemma IsAppellHumbert.sum_shift_mul_shift" in orth),
        ("sum-shift-signs", "B.thetaShift\n  (-a s) g z * B.thetaShift (a s) f w" in orth),
        ("translation-permutation", "(⟨.addLeft ·, fun _ ↦ eq_iff_sub_mem" in orth),
        ("trace", "LinearMap.trace" in orth),
        ("helper-two-use", "P f0, P g0" in orth),
        ("gamma-ratio", "inv_mul_eq_div" in orth),
        ("two-stability-uses", "s _ r.out.2 _ (s _ (-a.2.out).2" in orth),
        ("dimension-span", "lemma IsAppellHumbert.finrank_sq_eq_relIndex" in dim),
        ("dim-square-index", "finrank ℂ (B.thetaSpace χ) ^ 2" in dim),
        ("dim-positive", "0 <\n  finrank ℂ (B.thetaSpace χ)" in dim),
        ("translation-span", "span ℂ (Set.range hB.thetaShiftEnd) = ⊤" in dim),
        ("schur-from-span", "lemma IsAppellHumbert.schur_lemma" in dim and
         "finrank_sq_eq_relIndex.1" in dim),
        ("translation-composition", "lemma IsAppellHumbert.thetaShift_add_mem" in shifts),
        ("downstream-call", "exists_proportional_orbit_lattice" in comparison),
        ("downstream-valuation", "ValuationRing.isInteger_or_isInteger" in rigid),
    ]
    for label, condition in anchors:
        check(label, condition)

    # A finite set of nonzero rationals has a p-adic valuation minimum; all
    # ratios to a minimizer lie in Z_(p).
    families = [
        [Fraction(1, 1), Fraction(2, 3), Fraction(5, 8)],
        [Fraction(9, 4), Fraction(3, 10), Fraction(0, 1), Fraction(7, 2)],
        [Fraction(25, 6), Fraction(5, 12), Fraction(10, 9)],
    ]
    for p in [2, 3, 5, 7]:
        for idx, family in enumerate(families):
            nonzero = [x for x in family if x]
            q = min(nonzero, key=lambda x: vp(x, p))
            check(f"valuation-max-{p}-{idx}", all(vp(x / q, p) >= 0 for x in nonzero))

    # The ratio of the two selected maxima is one common nonzero scalar, and
    # shifts the principal valuation ideal of one family to the other.
    for p in [2, 3, 5, 7]:
        f = [Fraction(0), Fraction(6, 5), Fraction(9, 10)]
        g = [Fraction(14, 9), Fraction(0), Fraction(7, 6)]
        q = min((x for x in f if x), key=lambda x: vp(x, p))
        r = min((x for x in g if x), key=lambda x: vp(x, p))
        gamma = r / q
        check(f"gamma-nonzero-{p}", gamma != 0 and gamma * q == r)
        check(f"principal-ideal-{p}",
              min(vp(gamma * x, p) for x in f if x) == min(vp(x, p) for x in g if x))

    # If N is a p-adic unit, every positive divisor of N^rank is a unit.
    for p in [2, 3, 5, 7]:
        ok = True
        for n in range(1, 20):
            if n % p == 0:
                continue
            power = n**4
            for d in range(1, power + 1):
                if power % d == 0:
                    ok &= d % p != 0
        check(f"card-unit-{p}", ok)
    check("nonunit-negative", math.gcd(6, 2) != 1 and (2**2) % 2 == 0)

    if failures:
        print("RUN170 C2 PROPORTIONAL ORBIT: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("RUN170 C2 PROPORTIONAL ORBIT: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
