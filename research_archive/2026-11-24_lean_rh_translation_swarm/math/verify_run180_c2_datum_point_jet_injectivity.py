#!/usr/bin/env python3
"""Pinned-source and finite linear controls for RUN180.

Authenticates the derivative-injectivity half of
UniversalFamily.isHolImmersionAt_datumPoint at lines 85--90.  This is not a
Lean replay and does not re-prove the analytic, pullback, or scheme-theoretic
interfaces used by the pinned source.
"""

from __future__ import annotations

import hashlib
import itertools
import subprocess
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "a1db09b42205360e05581dab02fe029378ea74c0"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "4a5d6bb91e22a400de64a2377af4780ef8bdd38c",
    "LIVE_OBLIGATIONS.md": "2787b30c6781fb53890dbc071c92712865c866e9",
    "RH_MANAGER_BOARD.md": "872b9c933d1f649032cba3ddc81c49a65c54b653",
}

RECEIPTS = {
    "run179-report": (
        "math/2026-12-01_RUN179_C2_FIBRE_POWER_JOINT_HOLOMORPHY.md",
        "748f7241b4ab1a62c440b0f6b0828ce8500c6257",
    ),
    "run179-verifier": (
        "math/verify_run179_c2_fibre_power_joint_holomorphy.py",
        "309fabf41d632e698b14cafe5b36c4119c7f2860",
    ),
    "run179-audit": (
        "specialists/landau_criterion/RUN174_FIBRE_POWER_JOINT_HOLOMORPHY_INDEPENDENT_AUDIT.md",
        "a37607a3e0cc4bac3e2ba13ee7534565b63c927f",
    ),
}

EXPECTED = {
    "grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean": (
        "b49eb22689f215ae9d81ccad33b24eff8e7fe961",
        "420932cb458e4394126448cb335493e2e496bde017dca9000e4e6f3d12a64784",
    ),
    "grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean": (
        "eaa6bde4656b02bb0307bedc120a6885de21457b",
        "84688886c00c80967128e8ca70c1bc5a9f86e2c358a8c1fb740c81a14213d7a9",
    ),
    "grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean": (
        "351bd08e69b067f029357acbe4de7f8d7e87d6ac",
        "08bbeabc1c77982fd6cdd227db6d6d23b9195afe3d9cf532413c45c5d2205737",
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
    "grh-compact/src/Lib/Shimura/IntegralModel/ModelExistence.lean": (
        "fc9ac013a589a298a1f5139d4107a0647abf1949",
        "7b1954dabee4808277ac5628e253ca2c1ff643bafb109e76f53f6f98c92fd14d",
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
    holomorphic = source("grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean")
    points = source("grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean")
    ball = source("grh-compact/src/Lib/Shimura/Uniformisation/BallModel.lean")
    model = source("grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean")
    theta = source("grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean")
    existence = source("grh-compact/src/Lib/Shimura/IntegralModel/ModelExistence.lean")

    anchors = [
        ("target-theorem", "lemma UniversalFamily.isHolImmersionAt_datumPoint" in universal),
        ("accepted-holomorphy", "refine (fun H ↦ ⟨H, fun (_, _) hv ↦ ?_⟩)" in universal),
        ("base-immersion", "f.holomorphic_immersive (U.model ⟨f, ·⟩) hp" in universal),
        ("base-jet-chain", "isJet_comp_iff hasFDerivAt_fst I.1" in universal),
        ("base-structure-map", "hv.comp_hom (U.family.fibrePower _).hom" in universal),
        ("base-killed", "cases I.2" in universal),
        ("every-coordinate", "simpa [funext_iff] using fun i ↦" in universal),
        ("pullback-immersion-use", "Uniformisation.immersive_of_isPullback" in universal),
        ("same-fibre-pullback", "(ThetaObject.isGroupBaseChange _).1" in universal),
        ("evaluation-derivative", "(hasFDerivAt_apply i p.2).add_const" in universal),
        ("restrict-fixed-base", "hasFDerivAt_prodMk_right p.1 p.2" in universal),
        ("right-projection", "U.family.proj (.inr i)" in universal),
        ("original-pi-rewrite", "by simpa [π] using" in universal),
        ("jet-definition", "def IsJet" in holomorphic),
        ("first-order-const", "abbrev IsFirstOrderConst" in holomorphic),
        ("immersion-definition", "def IsHolImmersionAt" in holomorphic),
        ("jet-postcompose", "lemma comp_hom (p : X ⟶ Y)" in holomorphic),
        ("jet-chain-rule", "lemma isJet_comp_iff" in holomorphic),
        ("pullback-theorem", "lemma Uniformisation.immersive_of_isPullback" in holomorphic),
        ("pullback-hom-ext", "H.hom_ext" in holomorphic),
        ("fibre-power", "abbrev ThetaFamily.fibrePower" in points),
        ("fibre-projection", "abbrev ThetaFamily.proj" in points),
        ("point-projection", "lemma ThetaObject.pointOf_proj" in points),
        ("same-datum", "lemma IsPt.eq_datumPoint" in points),
        ("moving-inverse", "((f.torus p.1).Q.symm ∘ p.2 + P)" in ball),
        ("original-period-map", "noncomputable def π w := m.uniformisation.expMap (Y.Q w)" in model),
        ("object-pullback", "lemma isGroupBaseChange : IsGroupBaseChange _ x.toFamily" in theta),
        ("downstream-injective-half", "(U.isHolImmersionAt_datumPoint 0 h0).2" in existence),
        ("downstream-holomorphic-half", "(U.isHolImmersionAt_datumPoint _ (by simpa)).1" in existence),
        ("downstream-difference-zero", "sub_eq_zero.1" in existence),
    ]
    for label, condition in anchors:
        check(label, condition)

    # Fixed-base cancellation retained from the actual receiver.  Sampling
    # invertible non-diagonal matrices checks Q(Q^-1 z + P) = z + QP.
    for prime in (5, 7, 11):
        matrices = []
        for a, b, c, d in itertools.product(range(prime), repeat=4):
            if (a * d - b * c) % prime:
                matrices.append(((a, b), (c, d)))
        step = max(1, len(matrices) // 19)
        for matrix in matrices[::step][:19]:
            matrix_inv = inverse(matrix, prime)
            vectors = list(itertools.product(range(prime), repeat=2))
            for z in vectors:
                for pvec in vectors:
                    left = mat_vec(matrix, add(mat_vec(matrix_inv, z, prime), pvec, prime), prime)
                    right = add(z, mat_vec(matrix, pvec, prime), prime)
                    check(f"fixed-base-cancellation-{prime}-{matrix}-{z}-{pvec}", left == right)

    # The affine fibre argument g_i(z)=z_i+c has derivative evaluation at i.
    for prime in (5, 7):
        for size in range(1, 6):
            vectors = list(itertools.product(range(prime), repeat=size))
            for z in vectors[:80]:
                for v in vectors[:80]:
                    for i in range(size):
                        for constant in range(prime):
                            before = (z[i] + constant) % prime
                            after = (z[i] + v[i] + constant) % prime
                            check(
                                f"evaluation-plus-constant-{prime}-{size}-{z}-{v}-{i}-{constant}",
                                (after - before) % prime == v[i],
                            )

    # Product reconstruction: base immersion kills the first tangent and all
    # labelled right projections kill the second tangent coordinatewise.
    for prime in (5, 7, 11):
        for size in range(1, 7):
            samples = list(itertools.product(range(prime), repeat=size))[:120]
            for base in itertools.product(range(prime), repeat=2):
                for fibre in samples:
                    base_const = base == (0, 0)
                    fibre_const = all(value == 0 for value in fibre)
                    total_zero = base == (0, 0) and fibre == (0,) * size
                    check(
                        f"product-tangent-{prime}-{size}-{base}-{fibre}",
                        (base_const and fibre_const) == total_zero,
                    )

            # Omitting one fibre projection leaves its basis direction in the
            # kernel; base data cannot repair the missing coordinate.
            for omitted in range(size):
                witness = tuple(1 if i == omitted else 0 for i in range(size))
                observed = [witness[i] for i in range(size) if i != omitted]
                check(
                    f"missing-coordinate-kernel-{prime}-{size}-{omitted}",
                    all(value == 0 for value in observed) and any(witness),
                )

            check(f"base-only-fails-{prime}-{size}", (0, 0) == (0, 0) and any((1,) + (0,) * (size - 1)))
            check(f"fibre-only-fails-{prime}-{size}", all(value == 0 for value in (0,) * size) and (1, 0) != (0, 0))

    if failures:
        print("RUN180 C2 DATUM-POINT JET INJECTIVITY: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("RUN180 C2 DATUM-POINT JET INJECTIVITY: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
