#!/usr/bin/env python3
"""Pinned-source and finite controls for RUN175.

Authenticates the one-dimensional theta-line expansion used by ModelAlongArc.
This is not a Lean replay or an independent proof of the dimension theorem.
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
BASE = "d638e6b5b35126183c3038c1fb541b39df1d2527"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "87466d79b66f011e5efcb756f1f8aa4b2aaf1125",
    "LIVE_OBLIGATIONS.md": "ec4931ca7fc959731744de055464c01733136b3c",
    "RH_MANAGER_BOARD.md": "be762e5c8e6ae0e8b0dc125d8e3f719997f1c344",
}

EXPECTED = {
    "grh-compact/src/Lib/Shimura/ThetaModuli/ThetaTorus.lean":
        "06d91a58a22c28f7bf62ab43d6894ea262e74498a7d1d4a51622464edcf4e9bf",
    "grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean":
        "7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0",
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


def mm(a: tuple[tuple[Fraction, ...], ...], b: tuple[tuple[Fraction, ...], ...]):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def mv(a: tuple[tuple[Fraction, ...], ...], v: tuple[Fraction, ...]):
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

    receipts = {
        "run174-report": (
            "math/2026-12-01_RUN174_C2_POINCARE_DIAGONAL_SEED.md",
            "8cd4ffb9f4fefa4c326bd500e30d9cac0f8e5041",
        ),
        "run174-verifier": (
            "math/verify_run174_c2_poincare_seed.py",
            "84af9ca8a9bd9f332851f63e40278bbc38bf1dd2",
        ),
        "corrected-transport-audit": (
            "specialists/landau_criterion/RUN168_C2_MODEL_ALONG_ARC_INDEPENDENT_AUDIT.md",
            "866bd1116ae578ae1ae2e9f00fca24586cdab105",
        ),
    }
    for label, (path, expected) in receipts.items():
        actual = subprocess.check_output([
            "git", "-C", str(CATHEDRAL), "rev-parse", f"{BASE}:{ROOT}/{path}",
        ], text=True).strip()
        check(label, actual == expected)

    torus = source("grh-compact/src/Lib/Shimura/ThetaModuli/ThetaTorus.lean")
    dim = source("grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean")
    model = source("grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean")

    anchors = [
        ("lattice-over", "abbrev latticeOver S := classLattice" in torus),
        ("multiplier", "abbrev multiplier := canonicalMultiplier" in torus),
        ("lagrangian-appell-humbert", "instance isAppellHumbert_latticeOver_lagrangian" in torus),
        ("dual-inf", "lemma dualLattice_inf_latticeOver_top" in torus),
        ("dual-le-top", "lemma dualLattice_le_latticeOver_top" in torus),
        ("generator-definition", "def exists_thetaSpace_lagrangian_le_span" in torus),
        ("classical-choice", "Classical.indefiniteDescription" in torus),
        ("finrank-one-interface", "finrank_eq_one_iff'.1" in torus),
        ("self-dual-simplification", "inf_of_le_left x.dualLattice_le_latticeOver_top" in torus),
        ("lagrangian-self-annihilating", "x.dualLattice_inf_latticeOver_top D.mem_lagrangian" in torus),
        ("dimension-call", "finrank_sq_eq_relIndex.2.1" in torus),
        ("theta-coordinate-definition", "def thetaCoord := normalizedShift" in torus),
        ("generator-membership-use", "x.exists_thetaSpace_lagrangian_le_span.1.2" in torus),
        ("generator-nonzero-use", "x.exists_thetaSpace_lagrangian_le_span.2" in torus),
        ("theta-coordinate-nonzero", "lemma thetaCoord_ne_zero" in torus),
        ("dimension-theorem", "lemma IsAppellHumbert.finrank_sq_eq_relIndex" in dim),
        ("dimension-exact-square", "finrank ℂ (B.thetaSpace χ) ^ 2 =" in dim),
        ("dimension-positive", "0 <\n  finrank ℂ (B.thetaSpace χ)" in dim),
        ("receiver-theorem", "lemma AnalyticFamily.exists_analytic_thetaCoord" in model),
        ("correct-transport-source", "let Q b := (f.torus b₀).Q.symm.trans (f.torus b).Q" in model),
        ("poincare-membership", "choose _ _ S _ w hz using" in model),
        ("generator-call", "PeriodMap.exists_thetaSpace_lagrangian_le_span" in model),
        ("span-projection", ").2.2 ⟨_,\n    S b (Q b (w b₀))⟩" in model),
        ("underlying-function-equality", ").imp fun _ ↦ congrArg (·.1)" in model),
        ("scalar-choice", "choose c hc using fun b" in model),
        ("hc-pointwise-use", "congr($(hc p.1)\n    p.2).symm" in model),
        ("single-point-seed", "by simpa [hc, Q] using hz _" in model),
        ("eventual-unit", ".curry_left.continuousAt.eventually_ne" in model),
    ]
    for label, condition in anchors:
        check(label, condition)

    # Exhaustive one-dimensional scalar expansion over small finite fields.
    # A nonzero generator g spans every vector v with c=v/g.
    for prime in (2, 3, 5, 7, 11, 13, 17, 19):
        for generator in range(1, prime):
            inv = pow(generator, -1, prime)
            for vector in range(prime):
                scalar = (vector * inv) % prime
                check(f"span-{prime}-{generator}-{vector}",
                      (scalar * generator) % prime == vector)

    # Rescaling a generator by a unit and inversely rescaling the coefficient
    # leaves the represented vector unchanged.
    for prime in (3, 5, 7, 11, 13):
        for generator, unit, scalar in itertools.product(
                range(1, prime), range(1, prime), range(prime)):
            new_generator = (unit * generator) % prime
            new_scalar = (scalar * pow(unit, -1, prime)) % prime
            check(f"rescale-{prime}-{generator}-{unit}-{scalar}",
                  (new_scalar * new_generator) % prime == (scalar * generator) % prime)

    # Exact matrix control for trans orientation: e.trans f = f after e.
    a0 = ((Fraction(2), Fraction(0)), (Fraction(0), Fraction(1)))
    a0_inv = ((Fraction(1, 2), Fraction(0)), (Fraction(0), Fraction(1)))
    for t in range(-8, 9):
        ab = ((Fraction(2), Fraction(t)), (Fraction(0), Fraction(1)))
        transport = mm(ab, a0_inv)
        reversed_order = mm(a0_inv, ab)
        for v0, v1 in itertools.product(range(-3, 4), repeat=2):
            v = (Fraction(v0), Fraction(v1))
            check(f"transport-{t}-{v0}-{v1}", mv(transport, mv(a0, v)) == mv(ab, v))
        if t != 0:
            witness = (Fraction(0), Fraction(1))
            check(f"reverse-detected-{t}",
                  mv(reversed_order, mv(a0, witness)) != mv(ab, witness))

    if failures:
        print("RUN175 C2 THETA LINE GENERATOR: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("RUN175 C2 THETA LINE GENERATOR: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
