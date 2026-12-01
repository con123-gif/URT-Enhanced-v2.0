#!/usr/bin/env python3
"""Pinned-source and finite controls for RUN172.

This authenticates the native analytic route and checks finite algebraic
normalizations. It is not a Lean replay or a proof of compactness.
"""

from __future__ import annotations

import hashlib
import subprocess
from fractions import Fraction
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "da7192089b3cf673f3633b4dccadc0fe0a9d8d1f"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "b3d21acb331b95b8055fcc6a8531d4654271f5c0",
    "LIVE_OBLIGATIONS.md": "f64aee28bf06ae49d690a0f3a086e93e11af0737",
    "RH_MANAGER_BOARD.md": "5cf4496f18d454d15f8227a0d6b381f5ec8aeb88",
}

EXPECTED = {
    "grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean":
        "7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0",
    "grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean":
        "ff9069d68b5db748943d106e463e4bcddccf8677baf63b6aee0e653ccc2f5549",
    "grh-compact/src/Lib/General/Analysis/HolomorphicIntegral.lean":
        "993f648fa6d0db7f6a3f987f033cb131a4cdc89045a3c7e6d03073c5e9bd80cd",
    "grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean":
        "7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6",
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
        f"{BASE}:{ROOT}/math/2026-12-01_RUN171_C2_THETA_MULTIPLICITY_ONE.md",
    ], text=True).strip()
    check("predecessor:run171", predecessor == "6be462b31876dbcf0d2acde326d3380e6b87f485")

    dim = source("grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean")
    shifts = source("grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean")
    holo = source("grh-compact/src/Lib/General/Analysis/HolomorphicIntegral.lean")
    model = source("grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean")

    anchors = [
        ("exact-theorem", "lemma IsAppellHumbert.summable_and_analyticAt_tsum" in dim),
        ("analytic-family-h", "∀ᶠ b in nhds b, ∀ x, AnalyticAt ℂ (T · x) b" in dim),
        ("positive-centre-k", "∀ x ≠ 0, 0 < (B x (T b x)).re" in dim),
        ("exact-X", "ξ (u + T c l) - B l z - B l (T c l) / 2" in dim),
        ("exact-t", "(X q l).exp / χ l" in dim),
        ("exact-output", "Summable (t (b, p)) ∧ AnalyticAt ℂ (tsum <| t ·) (b, p)" in dim),
        ("compact-sphere", "isCompact_sphere (0 : ℝ × _) 1" in dim),
        ("uniform-eventually", "eventually_forall_of_forall_eventually" in dim),
        ("strict-local-bound", "+ s * c * ‖l‖ < s ^ 2" in dim),
        ("positive-delta", ".curry_nhds.exists_gt" in dim),
        ("normalize-pair", "NormedSpace.normalize (c⁻¹, l)" in dim),
        ("norm-pair", "-Prod.norm_mk" in dim),
        ("multiplier-unit-norm", "hB.2" in dim),
        ("lattice-p-series", "ZLattice.summable_norm_rpow" in dim),
        ("exp-little-o", "isLittleO_exp_neg_mul_rpow_atTop one_pos" in dim),
        ("lattice-norm-tends", "tendsto_norm_cocompact_atTop" in dim),
        ("counting-integral", "integral_count_eq_tsum" in dim),
        ("dominated-differentiation", "eventually_differentiableAt_integral" in dim),
        ("analytic-from-diff", "analyticAt_of_eventually_differentiable" in dim),
        ("shift-add", "lemma IsAppellHumbert.thetaShift_add_mem" in shifts),
        ("shift-phase-sign", "exp (-(π * I * B.riemannForm u l)) * χ l" in shifts),
        ("multiplier-nonzero", "lemma IsAppellHumbert.ne_zero" in shifts),
        ("integral-lemma", "lemma eventually_differentiableAt_integral" in holo),
        ("integrable-majorant", "Integrable g μ" in holo),
        ("uniform-bound-hypothesis", "‖f w x‖ ≤ g x" in holo),
        ("schwarz-bound", "norm_sub_le_of_holomorphic_bdd" in holo),
        ("dominated-derivative", "hasFDerivAt_integral_of_dominated_loc_of_lip'" in holo),
        ("independent-caller", ".summable_and_analyticAt_tsum" in model),
        ("caller-family", "(T := (Q ·))" in model),
        ("caller-joint-analytic", "exists_analytic_thetaCoord" in model),
    ]
    for label, condition in anchors:
        check(label, condition)

    # Exact rational checks of the normalization R^-1(delta^-1,l).
    # From (ReX + |l|)/R^2 < delta^-2/R^2 recover ReX+|l|<delta^-2.
    for delta_inv in [1, 2, 3, 5]:
        for ell in range(0, 9):
            r2 = Fraction(delta_inv * delta_inv + ell * ell)
            # Pick a strict-bound witness with rational slack.
            real_x = Fraction(delta_inv * delta_inv - ell) - Fraction(1, ell + 2)
            lhs_normalized = (real_x + ell) / r2
            rhs_normalized = Fraction(delta_inv * delta_inv) / r2
            check(f"normalize-{delta_inv}-{ell}",
                  lhs_normalized < rhs_normalized and real_x + ell < delta_inv * delta_inv)

    # A nonzero change-of-representative scalar preserves vanishing, not value.
    for p in [5, 7, 11, 13]:
        for alpha in range(1, p):
            for value in range(p):
                check(f"zero-invariant-{p}-{alpha}-{value}",
                      ((alpha * value) % p == 0) == (value == 0))
        check(f"value-not-invariant-{p}", any((a * 1) % p != 1 for a in range(1, p)))

    if failures:
        print("RUN172 C2 UNIFORM GAUSSIAN: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("RUN172 C2 UNIFORM GAUSSIAN: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
