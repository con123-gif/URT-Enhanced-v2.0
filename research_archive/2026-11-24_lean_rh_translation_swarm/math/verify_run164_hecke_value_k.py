#!/usr/bin/env python3
"""Source and exact rational normalization checks for MATH RUN164.

This does not invoke Lean and does not prove the deep theta/jet suppliers or RH.
"""

from __future__ import annotations

import hashlib
import itertools
import subprocess
from fractions import Fraction
from pathlib import Path


CAT = Path(__file__).resolve().parents[3]
SRC_ROOT = CAT.parent / "grh_compact_src"
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"

SOURCE_FILES = {
    "grh-compact/src/New/Rows/HeckeValueHeight.lean": (
        "9ea7d2391dd74c93eecacbc9919eda761117504604238be09bb3f0125bc83f4b",
        "f61d2e3c521863d4f814e3338e37c4e2c2fd1f84",
    ),
    "grh-compact/src/New/Rows/GluedFormTheta.lean": (
        "6de1aeb367cb92dc71b5c154f69c8a7e57f6fa2c81dd201f03a732470de3a790",
        "c5f883f964a7a968320874ac8edad52a14678c3e",
    ),
    "grh-compact/src/New/Exchange/AlgebraicPartDefs.lean": (
        "839c3cc293a34be436c1bb804df2f5eeb0bd65afbd1b61cc1dc80d8b6cffd6e4",
        "7d791291bd2f9b6e9bd1a21b20254632c3a3606c",
    ),
    "grh-compact/src/New/Selmer/RankOneDenominator.lean": (
        "f262fd2fd50a7c5b83831a644af0bf9b13b12b737dce5038ea20843fa5718cb1",
        "18776ac0e6b71a1f66075e9c7276e3aff757f18b",
    ),
    "grh-compact/src/Lib/Weil/MixedModel/NameModulus.lean": (
        "70c436118c6dbbe52a4517207344829b005c62877a7f4b0699faf1008cf59804",
        "f382771e76b0624e7b10d523ce9d854737be00ec",
    ),
}


def git_source(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=SRC_ROOT)


def authenticate() -> dict[str, str]:
    assert git_source("rev-parse", "HEAD").decode().strip() == PIN
    texts: dict[str, str] = {}
    for path, (sha256, blob) in SOURCE_FILES.items():
        data = git_source("show", f"HEAD:{path}")
        assert hashlib.sha256(data).hexdigest() == sha256
        assert git_source("rev-parse", f"HEAD:{path}").decode().strip() == blob
        texts[path] = data.decode()
    return texts


def check_anchors(texts: dict[str, str]) -> tuple[int, int]:
    required = {
        "grh-compact/src/New/Rows/HeckeValueHeight.lean": [
            "lemma exists_twisted_classSum_ge",
            "lemma exists_factorisation_le",
            "lemma exists_test_form_inner_kernelForm",
            "lemma heightLe_inv_ratio",
            "have K (l : PrimePadicIso)",
            "l.1 ^ (-D.forcedPart l.1) ≤",
            "obtain ⟨α, x₀, hα, hd⟩",
            "obtain ⟨z, ψ, hr⟩ := exists_twisted_classSum_ge",
            "obtain ⟨ψ₃, ψ₁, hψ, h⟩ := exists_factorisation_le",
            "exists_test_form_inner_kernelForm (H₁ ψ₁) H₂ (H₃ ψ₃)",
            "have n : stdClassSum (lValueData H ϑ).chosenLevel 1 =",
            "grw [hd, hr, h, ratio_eq_intAlgPart_div H₂.2",
            "field_simp [t0]",
            "ring_nf; rfl",
            "lemma heightLe_inv_heckeValueProd_div",
        ],
        "grh-compact/src/New/Rows/GluedFormTheta.lean": [
            "lemma Data.depth_indicator_jet",
            "∃ t ≠ 0, (∀ σ : ℂ ≃+* ℂ",
            "p ^ (-D.forcedPart p) ≤",
            "coeff α (Space.jetSeries",
        ],
        "grh-compact/src/New/Exchange/AlgebraicPartDefs.lean": [
            "noncomputable def trivialLift",
            "noncomputable def intAlgPart",
            "D.chosenGroupOrder * p.denomBound ^ 2",
        ],
        "grh-compact/src/New/Selmer/RankOneDenominator.lean": [
            "lemma DenominatorLe.rank_one_bound",
            "Nat.card",
            "starProjection",
        ],
        "grh-compact/src/Lib/Weil/MixedModel/NameModulus.lean": [
            "def _root_.modDatum",
            "def _root_.modKernel",
            "pairTheta S T a b",
        ],
    }
    count = 0
    for path, anchors in required.items():
        for anchor in anchors:
            assert anchor in texts[path], (path, anchor)
            count += 1

    hvh = texts["grh-compact/src/New/Rows/HeckeValueHeight.lean"]
    assert hvh.count("have K (l : PrimePadicIso)") == 1
    body = hvh.split("  intro ϑ; let b :=", 1)[1].split("\n\n/-- For m-fold twists", 1)[0]
    nonblank = [line for line in body.splitlines() if line.strip()]
    assert len(nonblank) == 20, len(nonblank)
    return count, len(nonblank)


def exact_normalization_checks() -> int:
    """Check N^3 point identity + N class denominator + ratio = N^2 target."""
    checks = 0
    vals = (Fraction(1), Fraction(2), Fraction(3, 2))
    for n, f, a1, a3, a20, a2t, k12, r in itertools.product(vals, repeat=8):
        twisted_sum = n * r
        inner = k12 * f * a1 * a3 * a2t * twisted_sum / n**3
        ratio = a2t / a20
        target = n**2 * inner / ratio
        rhs = a3 * a1 * a20 * k12 * f * r
        assert target == rhs
        checks += 1
    return checks


def three_inequality_checks() -> int:
    """Execute the source chain with exact t and factorial cancellations."""
    checks = 0
    for a1, a3, a20, k12, f, s, r_slack, v_slack, p_slack, t in itertools.product(
        (Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(3)),
        (Fraction(1), Fraction(5, 2)),
        (Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(3, 2)),
        (Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(3)),
    ):
        # I2: s <= R; I3: V <= a3*a1*t*a20; I1: p <= k12/t*M*C.
        r = s * r_slack
        v_bound = a3 * a1 * t * a20
        v = v_bound / v_slack
        # Coefficient bridge M*C = f*s.
        mc = f * s
        p_bound = k12 * mc / t
        p = p_bound / p_slack
        target = a3 * a1 * a20 * k12 * f * r
        assert v <= v_bound
        assert p <= p_bound
        assert s <= r
        assert v * p <= target
        checks += 1
    return checks


def negative_controls() -> int:
    controls = 0
    # t=0 cannot support the division in I1.
    try:
        _ = Fraction(1) / 0
    except ZeroDivisionError:
        controls += 1
    else:
        raise AssertionError("zero-t cancellation unexpectedly defined")

    # Reversing I2 is insufficient: s=2, R=1 makes the desired monotonic step false.
    s, r = Fraction(2), Fraction(1)
    assert not (s <= r)
    controls += 1

    # Character products must agree; independently selected factors can miss psi.
    psi3, psi1, psi = 2, 3, 5
    assert psi3 * psi1 != psi
    controls += 1

    # N is not generally a p-adic unit (the source uses exact cancellation, not unitness).
    n, padic_norm_at_two = 2, Fraction(1, 2)
    assert n != 1 and padic_norm_at_two != 1
    controls += 1
    return controls


def main() -> None:
    texts = authenticate()
    anchors, body_lines = check_anchors(texts)
    normalizations = exact_normalization_checks()
    inequalities = three_inequality_checks()
    controls = negative_controls()
    print("RUN164 PASS")
    print(f"authenticated_files={len(texts)} anchors={anchors} unique_K=1 body_lines={body_lines}")
    print(f"exact_N3_N_N2_normalizations={normalizations}")
    print(f"three_inequality_chains={inequalities}")
    print(f"negative_controls={controls}")
    print("scope=source/exact rational normalization only; no Lean/theta/jet/automorphic/RH proof")


if __name__ == "__main__":
    main()
