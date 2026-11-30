#!/usr/bin/env python3
"""Executable source and exact finite-linear-algebra checks for RUN163.

No Lean invocation and no proof of the theta/automorphic suppliers or RH is claimed.
"""

from __future__ import annotations

import hashlib
import itertools
import subprocess
from fractions import Fraction
from pathlib import Path


CAT = Path(__file__).resolve().parents[3]
WORKSPACE = CAT.parent
SRC_ROOT = WORKSPACE / "grh_compact_src"
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
REMOTE = "origin/newtons-cathedral"

SOURCE_FILES = {
    "grh-compact/src/New/Rows/ComparisonForms.lean": (
        "9eaff7d9d71c050a20509b2d4b2ea811e12020f153e6f5371a819b6c8aef7b02",
        "14ef893c54f5db837ea7e4f143b2b1a444b89b5a",
    ),
    "grh-compact/src/New/Rows/LiftVolumeHeight.lean": (
        "650f05b34e098963f507f91ccb034bc0ed513e563695216d8c1f15bd35061a17",
        "87938141d4103b485fd5a7125721798f65f973f1",
    ),
    "grh-compact/src/New/Rows/HeckeValueHeight.lean": (
        "9ea7d2391dd74c93eecacbc9919eda761117504604238be09bb3f0125bc83f4b",
        "f61d2e3c521863d4f814e3338e37c4e2c2fd1f84",
    ),
    "grh-compact/src/New/Selmer/FitTwists.lean": (
        "2bc85633c57272bf895de64abfb67495e05119d4e3d29a4e5388605307a42b89",
        "c62935a73ccbef6c7fc42f45c83f111e811a5825",
    ),
}
PEER = (
    "research_archive/2026-11-24_lean_rh_translation_swarm/structure/"
    "2026-11-29_RUN140_SPRINT_COMPARISON_PAIRING_CALLER.md"
)
PEER_SHA256 = "5d38ed861612f72805ffe01fec345fc6fc9d5537b605fcc8f0ba2addb9e2e3a8"
PEER_BLOB = "d7f5fe95b7189ce1ffd48725405053cd14e6dcf9"


def git_source(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=SRC_ROOT)


def git_cathedral(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=CAT)


def authenticate() -> tuple[dict[str, str], str]:
    assert git_source("rev-parse", "HEAD").decode().strip() == PIN
    texts: dict[str, str] = {}
    for path, (sha256, blob) in SOURCE_FILES.items():
        data = git_source("show", f"HEAD:{path}")
        assert hashlib.sha256(data).hexdigest() == sha256
        assert git_source("rev-parse", f"HEAD:{path}").decode().strip() == blob
        texts[path] = data.decode()
    peer = git_cathedral("show", f"{REMOTE}:{PEER}")
    assert hashlib.sha256(peer).hexdigest() == PEER_SHA256
    assert git_cathedral("rev-parse", f"{REMOTE}:{PEER}").decode().strip() == PEER_BLOB
    return texts, peer.decode()


def check_anchors(texts: dict[str, str], peer: str) -> int:
    required = {
        "grh-compact/src/New/Rows/ComparisonForms.lean": [
            "lemma inner_adjoint_comparisonForm",
            "lemma comparisonForm_mem_integralForms",
            "lemma normSqAt_comparisonForm_le",
            "lemma tableTheta_adjoint_eq_zero",
            "lemma exists_comparison_forms",
            "γ ϑ ≠ 0 ∧ ‖γ ϑ / γ 1‖ ^ 2",
            "Function.Surjective A",
            "AuxPair.IsTested",
            "gl ϑ ζ ∈ LevelForm.integralForms φ",
            "smallHookNumber j * (gl 1 ζ).normSqAt σ",
            "have hκ ϑ : κ ϑ ≠ 0",
            "range_eq_top.1 (orthogonal_eq_bot_iff.1",
            "tableTheta_adjoint_eq_zero _ _ m",
        ],
        "grh-compact/src/New/Rows/LiftVolumeHeight.lean": [
            "lemma adjoint_comp_eq_conj_smul",
            "lemma det_compressedGramOp",
            "lemma norm_det_compressedGramOp_padic_le",
            "lemma norm_det_compressedGramOp_arch_le",
            "lemma heightLe_liftVolume_ratio",
            "obtain ⟨γ, A, gl, H, ad, sur, tst, int, S⟩ := exists_comparison_forms j",
            "replace tst ϑ y :=",
            "have V ϑ : _ * u ϑ = _ :=",
            "have T ϑ := right_ne_zero_of_mul",
            "have sep ϑ z",
            "heightLe_inv_heckeValueProd_div O j",
            "norm_det_compressedGramOp_arch_le (sep 1)",
            "norm_det_compressedGramOp_padic_le (sep _)",
        ],
        "grh-compact/src/New/Rows/HeckeValueHeight.lean": [
            "lemma heightLe_inv_heckeValueProd_div",
            "Each ratio of Hecke values repays one direction.",
        ],
        "grh-compact/src/New/Selmer/FitTwists.lean": [
            "def AuxPair.IsTested y",
            "def DenominatorLe β",
        ],
    }
    count = 0
    for path, anchors in required.items():
        for anchor in anchors:
            assert anchor in texts[path], (path, anchor)
            count += 1
    for anchor in (
        "RUN140 — common comparison pairing",
        "The same A and original gl_t thus serve all six clauses.",
        "No positive reviewed in-place patch",
        "The deep detection and pointwise vanishing results are explicit open human suppliers",
    ):
        assert anchor in peer, anchor
        count += 1

    all_source = "\n".join(texts.values())
    assert all_source.count("exists_comparison_forms j") == 1
    return count


Matrix = tuple[tuple[Fraction, ...], ...]


def mat(rows: tuple[tuple[int, ...], ...]) -> Matrix:
    return tuple(tuple(Fraction(x) for x in row) for row in rows)


def transpose(a: Matrix) -> Matrix:
    return tuple(tuple(a[i][j] for i in range(len(a))) for j in range(len(a[0])))


def mul(a: Matrix, b: Matrix) -> Matrix:
    bt = transpose(b)
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) for col in bt) for row in a)


def scale(a: Matrix, c: Fraction) -> Matrix:
    return tuple(tuple(c * x for x in row) for row in a)


def det(a: Matrix) -> Fraction:
    n = len(a)
    if n == 1:
        return a[0][0]
    if n == 2:
        return a[0][0] * a[1][1] - a[0][1] * a[1][0]
    raise AssertionError("only dimensions one and two are used")


def determinant_identity_checks() -> tuple[int, int]:
    identity = dual = 0
    candidates = []
    for entries in itertools.product(range(-2, 3), repeat=4):
        a = mat((entries[:2], entries[2:]))
        if det(a):
            candidates.append(a)
    for u, g, k in itertools.product(candidates[:24], candidates[24:48], (1, 2, 3)):
        lhs = det(mul(transpose(u), u)) * det(scale(mul(g, transpose(g)), Fraction(k)))
        rhs = Fraction(k) ** 2 * det(mul(transpose(g), u)) ** 2
        assert lhs == rhs
        assert det(transpose(u)) == det(u)
        assert det(u) != 0
        identity += 1
        dual += 1

    # Necessity controls: a zero scalar or nonsurjective A can kill the common determinant.
    a_bad = mat(((1, 0), (0, 0)))
    a_good = mat(((1, 1), (0, 1)))
    assert det(a_bad) == 0
    assert det(scale(a_good, Fraction(0))) == 0
    assert det(a_good) != 0
    return identity, dual


def ratio_checks() -> int:
    checks = 0
    # Model equation: lambda_t*q_t = h^d*gamma_t^(2d)*a_det.
    for h, d, a_det, gamma_1, gamma_t, q_1, q_t in itertools.product(
        (1, 2, 3), (1, 2, 3), (1, 2), (1, 2), (1, 2, 3), (1, 2), (1, 2, 3)
    ):
        lam_1 = Fraction(h**d * gamma_1 ** (2 * d) * a_det, q_1)
        lam_t = Fraction(h**d * gamma_t ** (2 * d) * a_det, q_t)
        gamma_ratio_sq = Fraction(gamma_t**2, gamma_1**2)
        assert lam_1 / lam_t == Fraction(q_t, q_1) * gamma_ratio_sq ** (-d)
        checks += 1
    return checks


def testedness_negative_control() -> int:
    # u=(1,0)^T, gl=(1,1)^T gives u*gl=1 and the common map is onto,
    # but gl(1) is not orthogonal to Xi=(0,1).  Testedness is extra data.
    u = (Fraction(1), Fraction(0))
    gl = (Fraction(1), Fraction(1))
    xi = (Fraction(0), Fraction(1))
    assert sum(x * y for x, y in zip(u, gl)) == 1
    assert sum(x * y for x, y in zip(gl, xi)) == 1
    return 1


def main() -> None:
    texts, peer = authenticate()
    anchors = check_anchors(texts, peer)
    identities, dual = determinant_identity_checks()
    ratios = ratio_checks()
    tested = testedness_negative_control()
    print("RUN163 PASS")
    print(f"authenticated_files={len(texts) + 1} anchors={anchors} unique_callers=1")
    print(f"determinant_identity_checks={identities}")
    print(f"surjective_dual_checks={dual}")
    print(f"exact_ratio_checks={ratios}")
    print(f"testedness_negative_controls={tested}")
    print("negative_controls=zero gamma and nonsurjective A kill determinant")
    print("scope=source/exact finite linear algebra only; no Lean/automorphic/RH proof")


if __name__ == "__main__":
    main()
