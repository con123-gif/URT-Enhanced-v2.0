#!/usr/bin/env python3
"""Pinned-source and finite product controls for RUN178.

Authenticates the second literal theta consumer that fills the native
UniversalFamily.holomorphic field.  This is not a Lean replay or a proof of
complex analyticity/projective algebraic geometry.
"""

from __future__ import annotations

import hashlib
import itertools
import subprocess
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "647b220580f13ae0fc645bc1457db65957fa9955"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "4fa82ef615bfd42793719b54b4f68c21cc723a96",
    "LIVE_OBLIGATIONS.md": "fdc9cdf394df93ed64cb9d6d20c7bafa07a29073",
    "RH_MANAGER_BOARD.md": "5271e39418ba88e058cea942ba7ead42fd2afbe7",
}

RECEIPTS = {
    "run177-report": (
        "math/2026-12-01_RUN177_C2_PROJECTIVE_HOLOMORPHY_RECEIVER.md",
        "6aec72cde81c66b179e57e3b09183ab6b7783966",
    ),
    "run177-verifier": (
        "math/verify_run177_c2_projective_holomorphy.py",
        "fc108c366e1d258bcb563453315b640da7935032",
    ),
    "run177-audit": (
        "specialists/landau_criterion/RUN172_PROJECTIVE_HOLOMORPHY_INDEPENDENT_AUDIT.md",
        "da6b2217adfdbd8e9fec34770f120fc64a661468",
    ),
}

EXPECTED = {
    "grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean":
        "420932cb458e4394126448cb335493e2e496bde017dca9000e4e6f3d12a64784",
    "grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean":
        "08bbeabc1c77982fd6cdd227db6d6d23b9195afe3d9cf532413c45c5d2205737",
    "grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean":
        "7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6",
    "grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean":
        "84688886c00c80967128e8ca70c1bc5a9f86e2c358a8c1fb740c81a14213d7a9",
    "grh-compact/src/Lib/General/Geometry/TensorPowers.lean":
        "4326891b06b0d98c4fc6e515a657735600d7a3cd52b8ee422a530adecdd66a74",
    "grh-compact/src/Lib/General/Geometry/ProjectiveSpace.lean":
        "588b6b7785bb9a4f19ce9b10ed1b2940cd39ca2d6b605e0f7a028b1f39bd1495",
    "grh-compact/src/Lib/Shimura/ThetaModuli/FamilyFromPoints.lean":
        "e2c6e4d54f857a41d2d3faad10b1e715189825f0c66293177e2be8cc249ea008",
    "grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean":
        "45e71dc0094e1b226d1b29ea4140cb74ab9b102956d6abca84bb9530d38f6123",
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

    for label, (path, expected) in RECEIPTS.items():
        actual = subprocess.check_output(
            ["git", "-C", str(CATHEDRAL), "rev-parse", f"{BASE}:{ROOT}/{path}"],
            text=True,
        ).strip()
        check(label, actual == expected)

    universal = source("grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean")
    points = source("grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean")
    model = source("grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean")
    holomorphic = source("grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean")
    tensor = source("grh-compact/src/Lib/General/Geometry/TensorPowers.lean")
    projective = source("grh-compact/src/Lib/General/Geometry/ProjectiveSpace.lean")
    family = source("grh-compact/src/Lib/Shimura/ThetaModuli/FamilyFromPoints.lean")
    theta_family = source("grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean")

    anchors = [
        ("full-parent-theorem", "lemma nonempty_universalFamily" in universal),
        ("second-reference", "match f.exists_analytic_thetaCoord h, (hs h).exists_isHomogCoords emb.1" in universal),
        ("second-reference-only", universal.count("exists_analytic_thetaCoord") == 2),
        ("total-embedding", ".of_isHomogCoords (X.embeds.mul emb)" in universal),
        ("fixed-structure-point", "(hb := by simp; rfl)" in universal),
        ("analytic-product", "(u ..).mul ((k _).comp analyticAt_fst)" in universal),
        ("neighbourhood-intersection", "((r.and v).prod_inl_nhds _)" in universal),
        ("model-theta-coordinates", "((m _).hasThetaCoords.4 _).smul h.2" in universal),
        ("model-rewrite", "by simpa [hm] using!" in universal),
        ("base-homogeneous", "by simpa [IsHomogCoords] using h.1" in universal),
        ("uniformisation-comment", "-- the uniformisations are holomorphic in families" in universal),
        ("next-consumer-one", "f.holomorphic_immersive (U.model ⟨f, ·⟩) hp (U.holomorphic f _ hp)" in universal),
        ("next-consumer-two", "apply (U.holomorphic f _ hp _).comp" in universal),
        ("field-definition", "holomorphic f : ∀ b ∈ f.U, ∀ z, HolomorphicAt" in points),
        ("field-map-exp", "atGeneric (model (f, q.1)).uniformisation.expMap q.2" in points),
        ("field-map-family", "(toFamily (obj _).left).left" in points),
        ("joint-supplier", "lemma AnalyticFamily.exists_analytic_thetaCoord" in model),
        ("joint-supplier-analytic", "∀ z t, AnalyticAt ℂ" in model),
        ("joint-supplier-unit", "IsUnit (c b)" in model),
        ("local-coordinates", "lemma exists_isHomogCoords" in holomorphic),
        ("local-coordinate-analytic", "(∀ i, Q (p · i))" in holomorphic),
        ("local-coordinate-eventual", "∀ᶠ w in 𝓝 w₀, N.IsHomogCoords" in holomorphic),
        ("germ-receiver", "lemma of_isHomogCoords" in holomorphic),
        ("localized-germ", "exists_eq_pow_mul_of_isAffineOpen" in holomorphic),
        ("germ-denominator", ".div (((proj 1).analyticAt _).pow n)" in holomorphic),
        ("embedding-mul", "lemma LineBundle.IsProjEmbedding.mul" in tensor),
        ("embedding-tower", "L.mul (N.pull s)" in tensor),
        ("homogeneous-smul", "lemma LineBundle.IsHomogCoords.smul" in projective),
        ("homogeneous-mul", "lemma LineBundle.IsHomogCoords.mul" in projective),
        ("coordinate-product", "fun i ↦ v i.1 * w i.2" in projective),
        ("model-existence", "theorem exists_thetaFamily_of_points" in family),
        ("model-coordinate-equality", "m.θ = fun μ v ↦ (x i).thetaCoord v μ" in family),
        ("fibre-embedding", "embeds : N.IsProjEmbedding A.hom" in theta_family),
    ]
    for label, condition in anchors:
        check(label, condition)

    # Equation (8): total Segre coordinates are sigma*theta_i*p_j.  One
    # nonzero theta coordinate and one nonzero base coordinate give a nonzero
    # total vector; common scalar rescaling preserves every projective ratio.
    for prime in (5, 7, 11, 13):
        vectors = [v for v in itertools.product(range(prime), repeat=3) if any(v)]
        bases = [p for p in itertools.product(range(prime), repeat=2) if any(p)]
        # Deterministic bounded subset keeps the certificate quick while
        # covering zeros in every coordinate position.
        for theta in vectors[:40]:
            for base in bases[:24]:
                raw = tuple(theta[i] * base[j] % prime for i in range(3) for j in range(2))
                check(f"raw-nonzero-{prime}-{theta}-{base}", any(raw))
                for sigma in range(1, prime):
                    total = tuple(sigma * theta[i] * base[j] % prime
                                  for i in range(3) for j in range(2))
                    check(f"total-nonzero-{prime}-{theta}-{base}-{sigma}", any(total))
                    for index in range(6):
                        check(f"coordinate-{prime}-{theta}-{base}-{sigma}-{index}",
                              total[index] == sigma * raw[index] % prime)
                    pivot = next(index for index, value in enumerate(raw) if value)
                    for index in range(6):
                        check(f"ratio-{prime}-{theta}-{base}-{sigma}-{index}",
                              total[index] * raw[pivot] % prime ==
                              raw[index] * total[pivot] % prime)

                    # An independent unit rescaling of the local base
                    # homogeneous vector also induces one common total scale.
                    for tau in range(1, prime):
                        changed = tuple(sigma * theta[i] * (tau * base[j]) % prime
                                        for i in range(3) for j in range(2))
                        for index in range(6):
                            check(f"base-gauge-{prime}-{theta}-{base}-{sigma}-{tau}-{index}",
                                  changed[index] == tau * total[index] % prime)

                zero_total = tuple(0 * theta[i] * base[j] % prime
                                   for i in range(3) for j in range(2))
                check(f"zero-collapses-{prime}-{theta}-{base}", not any(zero_total))

    # Label-dependent scaling generally changes the projective total point.
    # With base coordinate 1, theta [1:1] becomes [1:2].
    for prime in (5, 7, 11, 13, 17):
        raw = (1, 1)
        changed = (1, 2)
        check(f"label-dependent-fails-{prime}",
              raw[0] * changed[1] % prime != raw[1] * changed[0] % prime)

    if failures:
        print("RUN178 C2 UNIVERSAL FAMILY HOLOMORPHIC: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("RUN178 C2 UNIVERSAL FAMILY HOLOMORPHIC: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
