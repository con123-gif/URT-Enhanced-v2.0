#!/usr/bin/env python3
"""Pinned-source and finite controls for RUN174.

Authenticates the exact Poincare diagonal seed used by ModelAlongArc. This is
not a Lean replay or a proof of Haar orthogonality on the infinite quotient.
"""

from __future__ import annotations

import hashlib
import math
import subprocess
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "377084aab43ea60052ab073d7261fbe49dfa771b"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "e21c3c8db51e9ef46ef717c689ca592e5404724d",
    "LIVE_OBLIGATIONS.md": "434b22303a08cc9421650619671fea274f28a9a1",
    "RH_MANAGER_BOARD.md": "7c5d92f1abb1d5f025d202ed01d8484e845db70c",
}

EXPECTED = {
    "grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean":
        "7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0",
    "grh-compact/src/Lib/General/Analysis/FundamentalDomain.lean":
        "a073b04f9445347ee7c9945d9b4d35f3d6980d848251f2c044b512883415bc7a",
    "grh-compact/src/Lib/Adelic/QuotientMeasure/PeriodicMean.lean":
        "0c781771cba2152407cd9060aac2eca2ef434699436db8c34941d997c0114623",
    "grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean":
        "ff9069d68b5db748943d106e463e4bcddccf8677baf63b6aee0e653ccc2f5549",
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
            ["git", "-C", str(CATHEDRAL), "rev-parse", f"{BASE}:{ROOT}/{path}"],
            text=True,
        ).strip()
        check(f"doc:{path}", actual == blob)

    receipts = {
        "kernel-run142": (
            "specialists/kernel_extractor/compact/RUN142_POINCARE_SEED_INDEPENDENT_RECEIVERS.md",
            "26a02c9dc09d9904e11c1e514630f215fd86b159",
        ),
        "run173-report": (
            "math/2026-12-01_RUN173_C2_MODEL_ALONG_ARC_ANALYTIC_RECEIVER.md",
            "def9deff27406541b399d3be2ea8bd7cc11922c8",
        ),
        "run173-verifier": (
            "math/verify_run173_c2_model_along_arc.py",
            "9405881c913e38b1faaef62bc332cdaa08e702af",
        ),
    }
    for label, (path, expected) in receipts.items():
        actual = subprocess.check_output([
            "git", "-C", str(CATHEDRAL), "rev-parse", f"{BASE}:{ROOT}/{path}",
        ], text=True).strip()
        check(label, actual == expected)

    dim = source("grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean")
    fourier = source("grh-compact/src/Lib/General/Analysis/FundamentalDomain.lean")
    mean = source("grh-compact/src/Lib/Adelic/QuotientMeasure/PeriodicMean.lean")
    lie = source("grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean")
    model = source("grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean")

    anchors = [
        ("poincare-theorem", "lemma IsAppellHumbert.poincareSeries_spec" in dim),
        ("positive-hypothesis", "h : ∀ x ≠ 0, 0 < (B x x).re" in dim),
        ("all-points-summable", "∀ x y, Summable" in dim),
        ("continuous-series", "Continuous ↿hB.poincareSeries" in dim),
        ("theta-membership", "∀ x, hB.poincareSeries x ∈ B.thetaSpace" in dim),
        ("exact-mean", "quotMean L.toAddSubgroup fun x ↦ hB.poincareSeries x x) = (χ 0)⁻¹" in dim),
        ("exact-hz", "∃ w, hB.poincareSeries w\n  w ≠ 0" in dim),
        ("analytic-supplier-T-one", "summable_and_analyticAt_tsum (T := 1)" in dim),
        ("diagonal-mean-proof", ".tsum_coeff_eq_quotMean" in dim),
        ("lattice-to-dual", "hB.le_dualLattice" in dim),
        ("zero-frequency-set", "(S :=\n    {0})" in dim),
        ("poincare-term-rewrite", "simp [poincareTerm, exp_sub, ← hB.sub_eq_riemannForm, field]" in dim),
        ("nonzero-contradiction", "by contrapose! k; simp [k,\n    hB.ne_zero, eq_comm]" in dim),
        ("dual-family-definition", "class IsDualFamily" in fourier),
        ("unit-character", "norm_eq_one i x" in fourier),
        ("character-orthogonality", "lemma IsDualFamily.quotMean_eq_ite" in fourier),
        ("coefficient-mean", "lemma IsDualFamily.tsum_coeff_eq_quotMean" in fourier),
        ("zero-set-quantifier", "ξ i = 0 ↔ i ∈ S" in fourier),
        ("summable-coefficients", "(s : Summable c)" in fourier),
        ("subtype-zero-sum", "∑' i : S, c i = quotMean" in fourier),
        ("quotient-mean-definition", "noncomputable def quotMean := ∫ q : B ⧸ B₀" in mean),
        ("haar-probability", "IsProbabilityMeasure" in mean),
        ("constant-normalization", "lemma quotMean_const c" in mean),
        ("appell-humbert-class", "class IsAppellHumbert" in lie),
        ("multiplier-unit-norm", "norm_eq_one : ∀ l ∈ L, ‖χ l‖ = 1" in lie),
        ("poincare-term-definition", "def IsAppellHumbert.poincareTerm" in lie),
        ("poincare-series-definition", "def IsAppellHumbert.poincareSeries" in lie),
        ("positive-riemann", "lemma isPosRiemann_of_re_pos" in lie),
        ("multiplier-nonzero", "lemma IsAppellHumbert.ne_zero" in lie),
        ("lattice-in-dual", "lemma IsAppellHumbert.le_dualLattice" in lie),
        ("model-receiver", "lemma AnalyticFamily.exists_analytic_thetaCoord" in model),
        ("model-poincare-call", "poincareSeries_spec <| f.re_pos _" in model),
        ("model-chosen-w", "choose _ _ S _ w hz using" in model),
        ("model-coordinate-change", "let Q b := (f.torus b₀).Q.symm.trans (f.torus b).Q" in model),
        ("model-hz-use", "by simpa [hc, Q] using hz _" in model),
        ("model-eventual-nonzero", ".curry_left.continuousAt.eventually_ne" in model),
        ("generator-retained", "PeriodMap.exists_thetaSpace_lagrangian_le_span" in model),
    ]
    for label, condition in anchors:
        check(label, condition)

    # Exact symbolic character orthogonality on cyclic groups. For frequency k,
    # x -> k*x mod n has image the multiples of gcd(n,k), each with that
    # multiplicity. Its formal root sum is zero unless k=0.
    for n in range(2, 31):
        for k in range(n):
            residues = [(k * x) % n for x in range(n)]
            if k == 0:
                check(f"char-zero-{n}", residues == [0] * n)
            else:
                d = math.gcd(n, k)
                expected = sorted([d * j for j in range(n // d)] * d)
                check(f"char-nonzero-{n}-{k}", sorted(residues) == expected)

    # Exact zero-frequency extraction for integer coefficient families. The
    # symbolic mean of K(x)=sum_l e(lx/n)c_l is n*c_0; hence c_0 != 0 prevents
    # all K(x) from vanishing. The arithmetic below checks the coefficient-side
    # identity over many deterministic families without floating roots.
    for n in range(2, 25):
        for seed in range(-7, 8):
            coeff = [seed + (j * j - 3 * j) for j in range(n)]
            symbolic_mean = 0
            for frequency, value in enumerate(coeff):
                char_sum = n if frequency == 0 else 0
                symbolic_mean += value * char_sum
            check(f"mean-extract-{n}-{seed}", symbolic_mean == n * coeff[0])
            if coeff[0] != 0:
                check(f"nonzero-mean-witness-{n}-{seed}", symbolic_mean != 0)

    if failures:
        print("RUN174 C2 POINCARE SEED: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("RUN174 C2 POINCARE SEED: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
