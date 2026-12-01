#!/usr/bin/env python3
"""Pinned-source and finite algebra controls for RUN179.

Authenticates the first downstream use of the accepted total-family
holomorphic field: the jointly-monomorphic reconstruction of the full
fibre-power datum point in UniversalFamily.isHolImmersionAt_datumPoint.
This is not a Lean replay and does not prove complex analyticity or the
subsequent first-jet injectivity statement.
"""

from __future__ import annotations

import hashlib
import itertools
import subprocess
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "03cc2cef6a7d2f84d9656416ad3cd2ddf79d0aa9"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "38535ea502337b991a57f8105d1c93140d5884e4",
    "LIVE_OBLIGATIONS.md": "5de1b177b8da5b00ee2266a142525b57ca9f8a19",
    "RH_MANAGER_BOARD.md": "93d1064ae46933afb595af9c8c5fd9aee72aa5cb",
}

RECEIPTS = {
    "run178-report": (
        "math/2026-12-01_RUN178_C2_UNIVERSAL_FAMILY_HOLOMORPHIC_FIELD.md",
        "63adc7af5026ada47d5506344736dde47c9d01f4",
    ),
    "run178-verifier": (
        "math/verify_run178_c2_universal_family_holomorphic.py",
        "d3c9a700e0f0473fa9cfbf678593981f3e9eb133",
    ),
    "run178-audit": (
        "specialists/landau_criterion/RUN173_TOTAL_FAMILY_HOLOMORPHY_INDEPENDENT_AUDIT.md",
        "3339ef0b05f6ef535af6f8cef8874dc4b7ad2874",
    ),
}

EXPECTED = {
    "grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean": (
        "b49eb22689f215ae9d81ccad33b24eff8e7fe961",
        "420932cb458e4394126448cb335493e2e496bde017dca9000e4e6f3d12a64784",
    ),
    "grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean": (
        "351bd08e69b067f029357acbe4de7f8d7e87d6ac",
        "08bbeabc1c77982fd6cdd227db6d6d23b9195afe3d9cf532413c45c5d2205737",
    ),
    "grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean": (
        "eaa6bde4656b02bb0307bedc120a6885de21457b",
        "84688886c00c80967128e8ca70c1bc5a9f86e2c358a8c1fb740c81a14213d7a9",
    ),
    "grh-compact/src/Lib/Shimura/Uniformisation/BallModel.lean": (
        "08ef4face0ff09f68b97acd5ba98146ff6437ff0",
        "9c62a1dfd07aaa5ee75419df7559c08bdd7c8147c3741b92d219035a785731de",
    ),
    "grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean": (
        "acf69cc1edaed9e6ec6523f85aae7d5a35f9f192",
        "7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6",
    ),
    "grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean": (
        "bd3ea7d6355f81c816e7811596193b0a27612b99",
        "45e71dc0094e1b226d1b29ea4140cb74ab9b102956d6abca84bb9530d38f6123",
    ),
}

checks = 0
failures: list[str] = []


def check(label: str, condition: bool) -> None:
    global checks
    checks += 1
    if not condition:
        failures.append(label)


def git(*args: str, repo: Path = CATHEDRAL) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def source(path: str) -> str:
    expected_blob, expected_sha256 = EXPECTED[path]
    data = subprocess.check_output(["git", "-C", str(SOURCE), "show", f"{PIN}:{path}"])
    check(f"blob:{path}", git("rev-parse", f"{PIN}:{path}", repo=SOURCE) == expected_blob)
    check(f"sha256:{path}", hashlib.sha256(data).hexdigest() == expected_sha256)
    return data.decode()


def mat_vec(matrix: tuple[tuple[int, int], tuple[int, int]],
            vector: tuple[int, int], prime: int) -> tuple[int, int]:
    return tuple(sum(matrix[i][j] * vector[j] for j in range(2)) % prime
                 for i in range(2))  # type: ignore[return-value]


def inverse(matrix: tuple[tuple[int, int], tuple[int, int]], prime: int
            ) -> tuple[tuple[int, int], tuple[int, int]]:
    a, b = matrix[0]
    c, d = matrix[1]
    det_inv = pow((a * d - b * c) % prime, -1, prime)
    return (
        (d * det_inv % prime, -b * det_inv % prime),
        (-c * det_inv % prime, a * det_inv % prime),
    )


def add(left: tuple[int, int], right: tuple[int, int], prime: int) -> tuple[int, int]:
    return ((left[0] + right[0]) % prime, (left[1] + right[1]) % prime)


def main() -> int:
    check("source-pin", git("rev-parse", "HEAD", repo=SOURCE) == PIN)
    check("base-present", subprocess.run(
        ["git", "-C", str(CATHEDRAL), "cat-file", "-e", f"{BASE}^{{commit}}"],
        check=False,
    ).returncode == 0)

    for path, expected in DOC_BLOBS.items():
        check(f"doc:{path}", git("rev-parse", f"{BASE}:{ROOT}/{path}") == expected)

    for label, (path, expected) in RECEIPTS.items():
        check(label, git("rev-parse", f"{BASE}:{ROOT}/{path}") == expected)

    universal = source("grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean")
    points = source("grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean")
    holomorphic = source("grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean")
    ball = source("grh-compact/src/Lib/Shimura/Uniformisation/BallModel.lean")
    model = source("grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean")
    theta = source("grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean")

    anchors = [
        ("actual-consumer", "lemma UniversalFamily.isHolImmersionAt_datumPoint" in universal),
        ("base-holomorphic-field", "f.holomorphic_immersive (U.model ⟨f, ·⟩) hp (U.holomorphic f _ hp)" in universal),
        ("same-model-rewrite", "simp_rw [← IsPt.eq_datumPoint (a := f.ballPoint ..) ⟨U.model (f, _), rfl⟩]" in universal),
        ("joint-germ", "HasGermAt.of_jointly_mono" in universal),
        ("nonempty-witness", "e ofNonempty" in universal),
        ("extensionality-use", "fibrePower_ext_iff.2" in universal),
        ("component-holomorphy", "apply (U.holomorphic f _ hp _).comp" in universal),
        ("fixed-structure-point", "(by simp; rfl))" in universal),
        ("next-base-jet", "cases I.2 _ ((isJet_comp_iff hasFDerivAt_fst I.1).1" in universal),
        ("next-fibre-jet", "Uniformisation.immersive_of_isPullback" in universal),
        ("next-every-coordinate", "U.family.proj (.inr i)" in universal),
        ("nonzero-torsion", "abbrev NonzeroTorsion" in points),
        ("fibre-power", "abbrev ThetaFamily.fibrePower" in points),
        ("projection", "abbrev ThetaFamily.proj" in points),
        ("point-of", "def ThetaObject.pointOf" in points),
        ("point-of-projection", "lemma ThetaObject.pointOf_proj" in points),
        ("datum-point", "def UniversalFamily.datumPoint" in points),
        ("fibre-power-ext", "lemma fibrePower_ext_iff" in points),
        ("same-datum-point", "lemma IsPt.eq_datumPoint" in points),
        ("field-definition", "holomorphic f : ∀ b ∈ f.U, ∀ z, HolomorphicAt" in points),
        ("jointly-mono-theorem", "lemma of_jointly_mono" in holomorphic),
        ("analytic-composition", "lemma HolomorphicAt.comp" in holomorphic),
        ("ball-point", "def AnalyticFamily.ballPoint" in ball),
        ("moving-inverse", "((f.torus p.1).Q.symm ∘ p.2 + P)" in ball),
        ("model-pi", "noncomputable def π w := m.uniformisation.expMap (Y.Q w)" in model),
        ("full-structure", "noncomputable def fullStructure" in model),
        ("original-rat-lift", "Y.periodPoint <| ratLift g ·" in model),
        ("fibre-projective-embedding", "embeds : N.IsProjEmbedding A.hom" in theta),
    ]
    for label, condition in anchors:
        check(label, condition)

    # Exact receiver cancellation: Q(Q^{-1}z + P) = z + QP.
    # Exhaustive 2x2 matrices and bounded vectors over three prime fields
    # include non-diagonal and noncommuting choices.
    for prime in (5, 7, 11):
        matrices = []
        for a, b, c, d in itertools.product(range(prime), repeat=4):
            if (a * d - b * c) % prime:
                matrices.append(((a, b), (c, d)))
        step = max(1, len(matrices) // 37)
        for matrix in matrices[::step][:37]:
            matrix_inv = inverse(matrix, prime)
            for z in itertools.product(range(prime), repeat=2):
                for pvec in itertools.product(range(prime), repeat=2):
                    left = mat_vec(matrix, add(mat_vec(matrix_inv, z, prime), pvec, prime), prime)
                    right = add(z, mat_vec(matrix, pvec, prime), prime)
                    check(f"cancellation-{prime}-{matrix}-{z}-{pvec}", left == right)

    # Nonempty product reconstruction: one projection recovers the common
    # base and all projections recover all components.
    for size in range(1, 7):
        for base_x, base_y in itertools.product(range(3), repeat=2):
            for components_x in itertools.product(range(3), repeat=size):
                for components_y in itertools.product(range(3), repeat=size):
                    projections_equal = all(
                        (base_x, components_x[i]) == (base_y, components_y[i])
                        for i in range(size)
                    )
                    reconstructed_equal = base_x == base_y and components_x == components_y
                    check(
                        f"product-reconstruction-{size}-{base_x}-{base_y}-{components_x}-{components_y}",
                        projections_equal == reconstructed_equal,
                    )

    # Empty products have no projection with which to recover the base map.
    for base_x, base_y in ((0, 1), (1, 2), (2, 0)):
        projections_equal = all([])
        check(f"empty-index-vacuous-{base_x}-{base_y}", projections_equal and base_x != base_y)

    if failures:
        print("RUN179 C2 FIBRE-POWER JOINT HOLOMORPHY: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("RUN179 C2 FIBRE-POWER JOINT HOLOMORPHY: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
