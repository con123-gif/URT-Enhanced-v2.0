#!/usr/bin/env python3
"""Pinned-source and finite dual-number controls for RUN181.

Authenticates the first literal consumer of RUN180: the Injective conjunct of
IsTangentPoly at ModelExistence.lean:80--83.  This is not a Lean replay and
does not independently prove the scheme/analytic interfaces in the source.
"""

from __future__ import annotations

import hashlib
import itertools
import subprocess
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "3b2458e413242a385d13432456c93103258e7d3e"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "4a5d6bb91e22a400de64a2377af4780ef8bdd38c",
    "LIVE_OBLIGATIONS.md": "e6a27dbf6f3e9af8cda2b970c19ca5b3f39ba075",
    "RH_MANAGER_BOARD.md": "bed7e6e995f3f33fee0ef8d0d533cd385487a9ea",
}

RECEIPTS = {
    "run180-report": (
        "math/2026-12-01_RUN180_C2_DATUM_POINT_JET_INJECTIVITY.md",
        "078db579f7499df197e11002f6bb381756d965b4",
    ),
    "run180-verifier": (
        "math/verify_run180_c2_datum_point_jet_injectivity.py",
        "0cbe216adda47d2576f5a83652c25960bdd1c16d",
    ),
    "run180-audit": (
        "specialists/landau_criterion/RUN175_LIU_V1_SIGNED_MELLIN_AND_DATUM_JET_AUDIT.md",
        "e872e82f46418704cbcd1da6484c85e4aeac14ad",
    ),
    "liu-crosswalk": (
        "integration/RUN177_LIU_V1_COMMON_INDEX_COVOLUME_CROSSWALK.md",
        "43ff4c30f4b3c939bcee0838c6c3cda3b82bd08f",
    ),
}

EXPECTED = {
    "grh-compact/src/Lib/General/Geometry/LocalTerms.lean": (
        "e924464dc0410fb445bc48e63ba53458755d47e1",
        "6914f768cf32673071a6af0d116086cf7797590ffece73ef5ba4ab5d2877084e",
    ),
    "grh-compact/src/Lib/Shimura/IntegralModel/ModelExistence.lean": (
        "fc9ac013a589a298a1f5139d4107a0647abf1949",
        "7b1954dabee4808277ac5628e253ca2c1ff643bafb109e76f53f6f98c92fd14d",
    ),
    "grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean": (
        "eaa6bde4656b02bb0307bedc120a6885de21457b",
        "84688886c00c80967128e8ca70c1bc5a9f86e2c358a8c1fb740c81a14213d7a9",
    ),
    "grh-compact/src/Lib/Shimura/Uniformisation/RiemannFormAdelic.lean": (
        "0eff57ba126347876b3697fffaa11308ad6de073",
        "90b09b195b7a871ad845d7911b13e9c12aa1c6087a5c0a3b575069a5f2989039",
    ),
    "grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean": (
        "b49eb22689f215ae9d81ccad33b24eff8e7fe961",
        "420932cb458e4394126448cb335493e2e496bde017dca9000e4e6f3d12a64784",
    ),
    "grh-compact/src/Lib/Shimura/Uniformisation/BallModel.lean": (
        "08ef4face0ff09f68b97acd5ba98146ff6437ff0",
        "9c62a1dfd07aaa5ee75419df7559c08bdd7c8147c3741b92d219035a785731de",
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


def mat_vec(matrix: tuple[tuple[int, ...], ...], vector: tuple[int, ...], prime: int
            ) -> tuple[int, ...]:
    return tuple(sum(row[j] * vector[j] for j in range(len(vector))) % prime for row in matrix)


def sub(left: tuple[int, ...], right: tuple[int, ...], prime: int) -> tuple[int, ...]:
    return tuple((a - b) % prime for a, b in zip(left, right))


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

    local_terms = source("grh-compact/src/Lib/General/Geometry/LocalTerms.lean")
    existence = source("grh-compact/src/Lib/Shimura/IntegralModel/ModelExistence.lean")
    holomorphic = source("grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean")
    model = source("grh-compact/src/Lib/Shimura/Uniformisation/RiemannFormAdelic.lean")
    universal = source("grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean")
    ball = source("grh-compact/src/Lib/Shimura/Uniformisation/BallModel.lean")

    anchors = [
        ("tangent-poly-definition", "def IsTangentPoly" in local_terms),
        ("square-zero-specialization", "TrivSqZeroExt.map (Dual.eval k T x)" in local_terms),
        ("injective-conjunct", "(c _ ∘ f).Injective" in local_terms),
        ("next-conjugacy-conjunct", "∀ φ, u _ (f φ) = c _ (f (A φ))" in local_terms),
        ("model-tangent-field", "tangent i g α a z μ" in model),
        ("model-tangent-target", "IsTangentPoly d" in model),
        ("chart-at-original-point", "f.ballPoint o.P 0 = o" in ball),
        ("universal-jet", "exists_isJet .id" in existence),
        ("specialized-jet", "TrivSqZeroExt.map" in existence and ".applyₗ x" in existence),
        ("postcompose-jet", "have S x := ((T x).comp_hom _)" in existence),
        ("eventual-point-identification", ".congr (.of_forall" in existence),
        ("literal-injective-lambda", "fun x y e ↦" in existence),
        ("difference-zero", "sub_eq_zero.1" in existence),
        ("accepted-immersion-use", "(U.isHolImmersionAt_datumPoint 0 h0).2" in existence),
        ("all-local-observables", "isFirstOrderConst_iff.2 fun U f i ↦" in existence),
        ("apply-equality-to-section", "congr(PointFn.ofSection f _ $e.1.1)" in existence),
        ("nilpotent-coordinate", ").snd" in existence),
        ("later-field-not-consumed", "fun x ↦ ULift.up_inj.2" in existence),
        ("jet-definition", "def IsJet" in holomorphic),
        ("jet-postcompose", "lemma comp_hom (p : X ⟶ Y)" in holomorphic),
        ("jet-congruence", "lemma congr (e : φ =ᶠ[𝓝 w₀] ψ)" in holomorphic),
        ("derivative-criterion", "lemma isFirstOrderConst_iff" in holomorphic),
        ("accepted-producer", "lemma UniversalFamily.isHolImmersionAt_datumPoint" in universal),
    ]
    for label, condition in anchors:
        check(label, condition)

    # A dual-number observable is a pair (ordinary value, derivative). Equality
    # of the full pair gives derivative equality; equality of reductions alone
    # does not. Check this over several finite fields.
    for prime in (3, 5, 7, 11):
        for value, dx, dy in itertools.product(range(prime), repeat=3):
            tx = (value, dx)
            ty = (value, dy)
            check(f"full-pair-{prime}-{value}-{dx}-{dy}", (tx == ty) == (dx == dy))
            check(f"reduction-forgets-{prime}-{value}-{dx}-{dy}", tx[0] == ty[0])
            if dx != dy:
                check(f"reduction-not-enough-{prime}-{value}-{dx}-{dy}", tx != ty)

    # Linearity gives D(x-y)=D(x)-D(y). Use rectangular derivative matrices,
    # including more local observables than tangent coordinates.
    for prime in (3, 5, 7):
        for dim in (1, 2, 3):
            vectors = list(itertools.product(range(prime), repeat=dim))
            rows = tuple(tuple((i + 1) * (j + 2) % prime for j in range(dim))
                         for i in range(dim + 1))
            for x in vectors:
                for y in vectors:
                    lhs = mat_vec(rows, sub(x, y, prime), prime)
                    rhs = sub(mat_vec(rows, x, prime), mat_vec(rows, y, prime), prime)
                    check(f"derivative-sub-{prime}-{dim}-{x}-{y}", lhs == rhs)

    # Injective immersion controls: an identity block (possibly with extra rows)
    # kills x-y. The singular control records the exact obstruction when the
    # injective half of immersion is absent.
    for prime in (3, 5, 7):
        for dim in (1, 2, 3, 4):
            matrix = tuple(
                tuple((1 if i == j else 0) if i < dim else (j + 1) % prime
                      for j in range(dim))
                for i in range(dim + 1)
            )
            vectors = list(itertools.product(range(prime), repeat=dim))
            for x in vectors:
                for y in vectors:
                    same_jet = mat_vec(matrix, x, prime) == mat_vec(matrix, y, prime)
                    check(f"immersion-injective-{prime}-{dim}-{x}-{y}", same_jet == (x == y))

            singular = tuple(
                tuple(1 if i == j and j < dim - 1 else 0 for j in range(dim))
                for i in range(dim)
            )
            witness = (0,) * (dim - 1) + (1,)
            check(
                f"singular-immersion-obstruction-{prime}-{dim}",
                mat_vec(singular, witness, prime) == (0,) * dim and any(witness),
            )

    if failures:
        print("RUN181 C2 TANGENT-POLY INJECTIVE CALLER: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("RUN181 C2 TANGENT-POLY INJECTIVE CALLER: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
