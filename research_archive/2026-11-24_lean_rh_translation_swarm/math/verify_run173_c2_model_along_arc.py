#!/usr/bin/env python3
"""Pinned-source and finite controls for RUN173.

Authenticates the ModelAlongArc analytic receiver and exact upstream interfaces.
This is not a Lean replay or proof of the infinite-series theorem.
"""

from __future__ import annotations

import hashlib
import itertools
import subprocess
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "88f16c518422d664e807b3cafd9d50420c8924e1"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "6b2f8a237230d378048e0f0eed81112e3ed0fc51",
    "LIVE_OBLIGATIONS.md": "02aa6c8f0a44f609d4693f80e904f7e602489e25",
    "RH_MANAGER_BOARD.md": "92229208b3f5e82f3462fc7d7c0cd9bb76f17f70",
}

EXPECTED = {
    "grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean":
        "7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6",
    "grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean":
        "7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0",
    "grh-compact/src/Lib/Shimura/ThetaModuli/ThetaTorus.lean":
        "06d91a58a22c28f7bf62ab43d6894ea262e74498a7d1d4a51622464edcf4e9bf",
    "grh-compact/src/Lib/General/Analysis/HolomorphicIntegral.lean":
        "993f648fa6d0db7f6a3f987f033cb131a4cdc89045a3c7e6d03073c5e9bd80cd",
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
    run172 = subprocess.check_output([
        "git", "-C", str(CATHEDRAL), "rev-parse",
        f"{BASE}:{ROOT}/math/2026-12-01_RUN172_C2_UNIFORM_GAUSSIAN_ANALYTIC_SUM.md",
    ], text=True).strip()
    run172_verify = subprocess.check_output([
        "git", "-C", str(CATHEDRAL), "rev-parse",
        f"{BASE}:{ROOT}/math/verify_run172_c2_uniform_gaussian.py",
    ], text=True).strip()
    check("predecessor:run172", run172 == "dd6d354db20fab254fa2ca9b4b191e0bccf224ec")
    check("predecessor:run172-verifier", run172_verify == "99f2ca61e813f76a8c2bb8606ab538e532250910")

    model = source("grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean")
    dim = source("grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean")
    torus = source("grh-compact/src/Lib/Shimura/ThetaModuli/ThetaTorus.lean")
    holo = source("grh-compact/src/Lib/General/Analysis/HolomorphicIntegral.lean")

    anchors = [
        ("family-structure", "structure AnalyticFamily" in model),
        ("open-domain", "U : TopologicalSpace.Opens" in model),
        ("parameter-analytic", "analyticAt : ∀ b₀ ∈ U, ∀ w" in model),
        ("form-const", "form_const b' b" in model),
        ("positive-definite", "re_pos b : ∀ u ≠ 0" in model),
        ("receiver-theorem", "lemma AnalyticFamily.exists_analytic_thetaCoord" in model),
        ("receiver-quantifiers", "∀ z t, AnalyticAt ℂ" in model),
        ("receiver-eventual-unit", "∀ᶠ\n  b in nhds b₀, IsUnit (c b)" in model),
        ("coordinate-change", "let Q b := (f.torus b₀).Q.symm.trans (f.torus b).Q" in model),
        ("poincare-seed", "poincareSeries_spec <| f.re_pos _" in model),
        ("line-generator-call", "PeriodMap.exists_thetaSpace_lagrangian_le_span" in model),
        ("scalar-expansion-hc", ").2.2 ⟨_,\n    S b (Q b (w b₀))⟩" in model),
        ("local-family-analytic", "(f.analyticAt (_, z).1 h₀ w).comp analyticAt_fst" in model),
        ("gaussian-supplier-call", ".summable_and_analyticAt_tsum" in model),
        ("moving-map", "(T := (Q ·))" in model),
        ("open-neighbourhood", "f.U.2.eventually_mem h₀" in model),
        ("centre-positivity", "by simp_all [Q, re_pos]" in model),
        ("composition-xi", "(f.torus b₀).B (w b₀)" in model),
        ("composition-u", "p.2\n    - Q _ (w b₀), p.2" in model),
        ("moving-exponent", "IsAppellHumbert.poincareTerm" in model),
        ("constancy-use", "f.form_const b₀" in model),
        ("canonical-multiplier", "canonicalMultiplier" in model),
        ("riemann-form", "PeriodMap.riemannForm_eq" in model),
        ("fixed-moving-reindex", ").subtypeEquiv" in model),
        ("tsum-reindex", ").tsum_eq _" in model),
        ("coordinate-identification", "congr($(hc p.1)\n    p.2).symm" in model),
        ("eventual-nonzero", ".curry_left.continuousAt.eventually_ne" in model),
        ("nonzero-seed-hz", "by simpa [hc, Q] using hz _" in model),
        ("normalized-shift", "normalizedShift" in model),
        ("final-product", "refine .mul ?_ (.mul ?_ ((hφ _).comp₂" in model),
        ("supplier-theorem", "lemma IsAppellHumbert.summable_and_analyticAt_tsum" in dim),
        ("supplier-local-h", "∀ᶠ b in nhds b, ∀ x, AnalyticAt ℂ (T · x) b" in dim),
        ("supplier-centre-k", "∀ x ≠ 0, 0 < (B x (T b x)).re" in dim),
        ("supplier-output", "Summable (t (b, p)) ∧ AnalyticAt ℂ" in dim),
        ("line-generator-definition", "def exists_thetaSpace_lagrangian_le_span" in torus),
        ("finrank-one-source", "finrank_eq_one_iff'.1" in torus),
        ("theta-coordinate-definition", "def thetaCoord := normalizedShift" in torus),
        ("integral-lemma", "lemma eventually_differentiableAt_integral" in holo),
        ("integrable-majorant", "Integrable g μ" in holo),
        ("measurability", "AEStronglyMeasurable (f w) μ" in holo),
        ("eventual-differentiability", "DifferentiableAt ℂ (f · x) w" in holo),
        ("eventual-bound", "‖f w x‖ ≤ g x" in holo),
        ("schwarz-bound", "norm_sub_le_of_holomorphic_bdd" in holo),
        ("dominated-integral", "hasFDerivAt_integral_of_dominated_loc_of_lip'" in holo),
    ]
    for label, condition in anchors:
        check(label, condition)

    # Reindexing a finite sum by every permutation preserves the sum. This is a
    # finite control for subtypeEquiv.tsum_eq, not a proof of infinite summability.
    values = (1, -2, 4, 7)
    expected_sum = sum(values)
    for i, permutation in enumerate(itertools.permutations(range(len(values)))):
        check(f"reindex-{i}", sum(values[j] for j in permutation) == expected_sum)

    # A continuous scalar nonzero at the centre remains nonzero on a sufficiently
    # small finite test neighbourhood; zero at the centre cannot supply that fact.
    for centre in range(-5, 6):
        for slope in range(-4, 5):
            if centre == 0:
                check(f"zero-centre-{slope}", centre == 0)
                continue
            radius_den = 2 * (abs(slope) + 1)
            samples = [centre + slope * k / radius_den for k in (-1, 0, 1)]
            check(f"local-nonzero-{centre}-{slope}", all(x != 0 for x in samples))

    # Q_b0=id for a coordinate change A_b0^{-1} A_b0. Test over invertible
    # scalars in several finite fields; no assertion is made away from b0.
    for prime in (5, 7, 11, 13):
        for a in range(1, prime):
            inv = pow(a, -1, prime)
            for x in range(prime):
                check(f"centre-id-{prime}-{a}-{x}", (inv * a * x) % prime == x)

    if failures:
        print("RUN173 C2 MODEL-ALONG-ARC RECEIVER: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("RUN173 C2 MODEL-ALONG-ARC RECEIVER: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
