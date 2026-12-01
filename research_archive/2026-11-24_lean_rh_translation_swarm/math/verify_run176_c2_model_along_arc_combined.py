#!/usr/bin/env python3
"""Pinned-source and exact finite controls for RUN176.

Authenticates the four accepted human inputs at the actual ModelAlongArc
receiver. This is not a Lean replay or a proof of infinite-series analyticity.
"""

from __future__ import annotations

import hashlib
import itertools
import subprocess
from fractions import Fraction
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "9c90a459643bb6ba217dc981ff652e238ed5c17a"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "f7049f7375e836fc9ba11bb0aac959174fa33338",
    "LIVE_OBLIGATIONS.md": "e62829224ddec516fe7c27c54e5d9b878ddce422",
    "RH_MANAGER_BOARD.md": "1f04329041521cf99e919039b0447bbca12e812d",
}

RECEIPTS = {
    "run172-report": ("math/2026-12-01_RUN172_C2_UNIFORM_GAUSSIAN_ANALYTIC_SUM.md",
                      "dd6d354db20fab254fa2ca9b4b191e0bccf224ec"),
    "run172-verifier": ("math/verify_run172_c2_uniform_gaussian.py",
                        "99f2ca61e813f76a8c2bb8606ab538e532250910"),
    "run172-audit": ("specialists/landau_criterion/RUN167_C2_UNIFORM_GAUSSIAN_INDEPENDENT_AUDIT.md",
                     "2c0d314794c414aba00147eb2c8cb78a7cee2167"),
    "run173-report": ("math/2026-12-01_RUN173_C2_MODEL_ALONG_ARC_ANALYTIC_RECEIVER.md",
                      "def9deff27406541b399d3be2ea8bd7cc11922c8"),
    "run174-report": ("math/2026-12-01_RUN174_C2_POINCARE_DIAGONAL_SEED.md",
                      "8cd4ffb9f4fefa4c326bd500e30d9cac0f8e5041"),
    "run174-audit": ("specialists/landau_criterion/RUN169_C2_POINCARE_DIAGONAL_INDEPENDENT_AUDIT.md",
                     "0d7def6907daf9cf9f5257166cbec863c1957cd5"),
    "run175-report": ("math/2026-12-01_RUN175_C2_THETA_LINE_GENERATOR.md",
                      "7cee88afa2cc228620f863e75c3feb3d907d3417"),
    "run175-audit": ("specialists/landau_criterion/RUN170_THETA_LINE_GENERATOR_INDEPENDENT_AUDIT.md",
                     "f2def0bf512965c324454aaff07ef7a68e9ec6de"),
}

EXPECTED = {
    "grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean":
        "7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6",
    "grh-compact/src/Lib/Shimura/ThetaModuli/ThetaTorus.lean":
        "06d91a58a22c28f7bf62ab43d6894ea262e74498a7d1d4a51622464edcf4e9bf",
    "grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean":
        "7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0",
    "grh-compact/src/Lib/Shimura/ComplexTheta/CanonicalMultiplier.lean":
        "7e821103085e1c051428a07399fa37cf2e73768468cb983f2463f051a866ef00",
    "grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean":
        "ff9069d68b5db748943d106e463e4bcddccf8677baf63b6aee0e653ccc2f5549",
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


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def mv(a, v):
    return tuple(sum(x * y for x, y in zip(row, v)) for row in a)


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

    for label, (path, expected) in RECEIPTS.items():
        actual = subprocess.check_output(
            ["git", "-C", str(CATHEDRAL), "rev-parse", f"{BASE}:{ROOT}/{path}"],
            text=True,
        ).strip()
        check(label, actual == expected)

    model = source("grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean")
    torus = source("grh-compact/src/Lib/Shimura/ThetaModuli/ThetaTorus.lean")
    dimension = source("grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean")
    canonical = source("grh-compact/src/Lib/Shimura/ComplexTheta/CanonicalMultiplier.lean")
    lie = source("grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean")

    anchors = [
        ("receiver", "lemma AnalyticFamily.exists_analytic_thetaCoord" in model),
        ("exact-conclusion", "∀ z t, AnalyticAt ℂ" in model and "IsUnit (c b)" in model),
        ("correct-transport", "let Q b := (f.torus b₀).Q.symm.trans (f.torus b).Q" in model),
        ("poincare-choice", "poincareSeries_spec <| f.re_pos _" in model),
        ("scalar-choice", "choose c hc using fun b" in model),
        ("scalar-projection", "PeriodMap.exists_thetaSpace_lagrangian_le_span _).2.2" in model),
        ("forget-subtype", "congrArg (·.1)" in model),
        ("fixed-vector-analytic", "have a w (z : BallFibre E D.Index)" in model),
        ("gaussian-call", "summable_and_analyticAt_tsum" in model),
        ("eventual-domain", "f.U.2.eventually_mem h₀" in model),
        ("parameter-substitution", "p.2\n    - Q _ (w b₀), p.2" in model),
        ("form-constancy", "f.form_const b₀" in model),
        ("lattice-equivalence", "(Q p.1).subtypeEquiv" in model),
        ("lattice-reindex", ")).tsum_eq _" in model),
        ("reverse-hc", "congr($(hc p.1)\n    p.2).symm" in model),
        ("selected-seed", "by simpa [hc, Q] using hz _" in model),
        ("local-unit", ".curry_left.continuousAt.eventually_ne" in model),
        ("normalized-shift-expand", "simp [PeriodMap.thetaCoord, normalizedShift" in model),
        ("torsion-lift", "PeriodMap.torsionLift" in model),
        ("final-product", "refine .mul ?_ (.mul ?_ ((hφ _).comp₂" in model),
        ("generator", "def exists_thetaSpace_lagrangian_le_span" in torus),
        ("theta-coordinate", "def thetaCoord := normalizedShift" in torus),
        ("same-generator", "x.exists_thetaSpace_lagrangian_le_span" in torus),
        ("gaussian-theorem", "lemma IsAppellHumbert.summable_and_analyticAt_tsum" in dimension),
        ("poincare-spec", "lemma IsAppellHumbert.poincareSeries_spec" in dimension),
        ("theta-membership", "∀ x, hB.poincareSeries x ∈ B.thetaSpace" in dimension),
        ("diagonal-seed", "∃ w, hB.poincareSeries w\n  w ≠ 0" in dimension),
        ("canonical-multiplier", "def canonicalMultiplier x :=" in canonical),
        ("normalized-inverse", "def normalizedShift x := (canonicalMultiplier B b x)⁻¹ • B.thetaShift x" in canonical),
        ("theta-shift-definition", "def RealComplexForm.thetaShift a :=" in lie),
        ("theta-shift-sign-half", "(-(B a z + B a a / 2)).exp" in lie),
    ]
    for label, condition in anchors:
        check(label, condition)

    # Correct transport orientation: T_b = A_b A_0^{-1}.  Noncommuting
    # shears make the reversed order observably fail.
    a0 = ((Fraction(2), Fraction(0)), (Fraction(0), Fraction(1)))
    a0_inv = ((Fraction(1, 2), Fraction(0)), (Fraction(0), Fraction(1)))
    for t in range(-10, 11):
        ab = ((Fraction(2), Fraction(t)), (Fraction(0), Fraction(1)))
        transport = mm(ab, a0_inv)
        reversed_order = mm(a0_inv, ab)
        for x, y in itertools.product(range(-4, 5), repeat=2):
            v = (Fraction(x), Fraction(y))
            check(f"transport-{t}-{x}-{y}", mv(transport, mv(a0, v)) == mv(ab, v))
        if t:
            witness = (Fraction(0), Fraction(1))
            check(f"reverse-fails-{t}",
                  mv(reversed_order, mv(a0, witness)) != mv(ab, witness))

    # Equation (16) over finite fields.  The phase represents the product of
    # canonical-multiplier inverse and theta-shift exponential.  One c works
    # simultaneously for every phase/torsion label and shifted evaluation.
    for prime in (3, 5, 7, 11, 13, 17):
        for generator in range(1, prime):
            for scalar, phase in itertools.product(range(prime), range(1, prime)):
                h = scalar * generator % prime
                lhs = scalar * (phase * generator % prime) % prime
                rhs = phase * h % prime
                check(f"shift-product-{prime}-{generator}-{scalar}-{phase}", lhs == rhs)

                # Replacing g by u*g and c by c/u leaves both H and every
                # normalized-shifted product unchanged.
                for unit in range(1, prime):
                    new_generator = unit * generator % prime
                    new_scalar = scalar * pow(unit, -1, prime) % prime
                    check(f"generator-gauge-{prime}-{generator}-{scalar}-{phase}-{unit}",
                          new_scalar * new_generator % prime == h and
                          new_scalar * phase * new_generator % prime == rhs)

            # At the selected point, H != 0 forces c != 0; this is exactly the
            # local unit inference and does not assert global nonvanishing.
            for scalar in range(prime):
                h = scalar * generator % prime
                check(f"selected-unit-{prime}-{generator}-{scalar}", not h or scalar != 0)

    if failures:
        print("RUN176 C2 MODEL-ALONG-ARC COMBINED: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("RUN176 C2 MODEL-ALONG-ARC COMBINED: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
