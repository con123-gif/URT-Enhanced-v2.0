#!/usr/bin/env python3
"""Pinned-source and finite projective controls for RUN177.

This authenticates the first downstream call to the accepted RUN176 receiver
and checks exact algebraic scaling identities.  It is not a Lean replay or a
proof of analytic convergence/projective algebraic geometry.
"""

from __future__ import annotations

import hashlib
import itertools
import subprocess
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "9902d21b918cc5b93adeb32c636fe8bd41db1ce4"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "fde2f4bbce5329014b5f52d376492f6da5fffafa",
    "LIVE_OBLIGATIONS.md": "d2496c70afee545c59361fd82e6323a8b39214b2",
    "RH_MANAGER_BOARD.md": "4fa3d63996292eb20243e28d92151590367b597d",
}

RECEIPTS = {
    "run176-report": (
        "math/2026-12-01_RUN176_C2_MODEL_ALONG_ARC_COMBINED_RECEIVER.md",
        "1cceff1ec0ffb5dcce3c3d7e23459f2a020a0d01",
    ),
    "run176-verifier": (
        "math/verify_run176_c2_model_along_arc_combined.py",
        "f6b7dbd65615a01eaaaa438bd4fe64d6e23bc2d1",
    ),
    "run176-audit": (
        "specialists/landau_criterion/RUN171_MODEL_ALONG_ARC_COMBINED_INDEPENDENT_AUDIT.md",
        "bbff1082350c9cad2dd70e2c1e47e33748d42b34",
    ),
}

EXPECTED = {
    "grh-compact/src/Lib/Shimura/Uniformisation/ModelAlongArc.lean":
        "7b0102a0852234e1fc6db4fccda3ae7dadbf227117adbfed7752ad74ddecd6f6",
    "grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean":
        "420932cb458e4394126448cb335493e2e496bde017dca9000e4e6f3d12a64784",
    "grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean":
        "84688886c00c80967128e8ca70c1bc5a9f86e2c358a8c1fb740c81a14213d7a9",
    "grh-compact/src/Lib/General/Geometry/TensorPowers.lean":
        "4326891b06b0d98c4fc6e515a657735600d7a3cd52b8ee422a530adecdd66a74",
    "grh-compact/src/Lib/Shimura/ThetaModuli/FamilyFromPoints.lean":
        "e2c6e4d54f857a41d2d3faad10b1e715189825f0c66293177e2be8cc249ea008",
    "grh-compact/src/Lib/Shimura/ThetaModuli/ThetaTorus.lean":
        "06d91a58a22c28f7bf62ab43d6894ea262e74498a7d1d4a51622464edcf4e9bf",
    "grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean":
        "08bbeabc1c77982fd6cdd227db6d6d23b9195afe3d9cf532413c45c5d2205737",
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


def prod(values, modulus: int) -> int:
    out = 1
    for value in values:
        out = out * value % modulus
    return out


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
    universal = source("grh-compact/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean")
    holomorphic = source("grh-compact/src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean")
    tensor = source("grh-compact/src/Lib/General/Geometry/TensorPowers.lean")
    family = source("grh-compact/src/Lib/Shimura/ThetaModuli/FamilyFromPoints.lean")
    torus = source("grh-compact/src/Lib/Shimura/ThetaModuli/ThetaTorus.lean")
    points = source("grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean")

    anchors = [
        ("supplier", "lemma AnalyticFamily.exists_analytic_thetaCoord" in model),
        ("supplier-joint", "∀ z t, AnalyticAt ℂ" in model),
        ("supplier-unit", "IsUnit (c b)" in model),
        ("two-direct-references", universal.count("exists_analytic_thetaCoord") == 2),
        ("first-consumer-statement", "have hs {f} ⦃b⦄ n :\n    HolomorphicAt (C.point ⟨f, ·⟩ |>.1) b" in universal),
        ("first-consumer-call", "have ⟨_, h, k⟩ := f.exists_analytic_thetaCoord n" in universal),
        ("projective-receiver", ".of_isHomogCoords emb" in universal),
        ("finite-product-analytic", "Finset.analyticAt_fun_prod" in universal),
        ("moving-evaluation", "(h ..).comp₂ analyticAt_id" in universal),
        ("same-frame-period", "f.analyticAt _ n (toRealVectors (ratLift f.frame _))" in universal),
        ("eventual-unit-mono", "k.mono fun _ h" in universal),
        ("factorwise-smul", "(hx _ · |>.smul h)" in universal),
        ("segre-homogeneous", ".pi (w :=\n      (·))" in universal),
        ("immediate-downstream", "exists_generic_member C.W.hom (f i).U.2 (f i).2 hs" in universal),
        ("later-reference", "exact fun f b h z ↦ match f.exists_analytic_thetaCoord h" in universal),
        ("later-holomorphic-field", "-- the uniformisations are holomorphic in families" in universal),
        ("holomorphic-definition", "abbrev HolomorphicAt := HasGermAt (AnalyticAt ℂ · w₀) φ w₀" in holomorphic),
        ("chart-theorem", "lemma of_isHomogCoords" in holomorphic),
        ("nonzero-coordinate", "h.self_of_nhds.ne_zero.elim" in holomorphic),
        ("affine-chart", "hN.exists_affine_chart i" in holomorphic),
        ("coordinate-continuity", "eventually_ne a" in holomorphic),
        ("chart-ratios", ".div ((proj i).analyticAt _) a" in holomorphic),
        ("segre-definition", "noncomputable def LineBundle.pi" in tensor),
        ("segre-product", "∏ a ∈ s, (N a).transition" in tensor),
        ("segre-linear-system", "lemma LineBundle.IsLinearSystem.pi" in tensor),
        ("homogeneous-pi", "lemma LineBundle.IsHomogCoords.pi" in family),
        ("homogeneous-product", "fun μ ↦ ∏ l, θ (μ l) (w l)" in family),
        ("torsion-lift", "def torsionLift s := x.periodPoint (ratLift g s)" in torus),
        ("period-point", "abbrev periodPoint y := x.Q (toRealVectors y)" in torus),
        ("theta-coordinate", "def thetaCoord := normalizedShift" in torus),
        ("structure-holomorphic", "holomorphic f : ∀ b ∈ f.U, ∀ z, HolomorphicAt" in points),
    ]
    for label, condition in anchors:
        check(label, condition)

    # Equation (8): applying one unit sigma to every factor coordinate makes
    # every Segre coordinate sigma^m times its unscaled counterpart.
    for prime in (5, 7, 11, 13):
        for factors in range(1, 5):
            vectors = [
                tuple((1 + (omega + 1) * (label + 2)) % prime for label in range(3))
                for omega in range(factors)
            ]
            for sigma in range(1, prime):
                raw_coords: dict[tuple[int, ...], int] = {}
                scaled_coords: dict[tuple[int, ...], int] = {}
                for multi in itertools.product(range(3), repeat=factors):
                    raw = prod((vectors[o][multi[o]] for o in range(factors)), prime)
                    scaled = prod((sigma * vectors[o][multi[o]] % prime
                                   for o in range(factors)), prime)
                    raw_coords[multi] = raw
                    scaled_coords[multi] = scaled
                    check(f"common-scale-{prime}-{factors}-{sigma}-{multi}",
                          scaled == pow(sigma, factors, prime) * raw % prime)

                # Choose a genuine affine chart and check every defined ratio
                # by cross multiplication; no analytic inverse of sigma occurs.
                pivots = [multi for multi, value in raw_coords.items() if value]
                check(f"pivot-exists-{prime}-{factors}-{sigma}", bool(pivots))
                pivot = pivots[0]
                check(f"scaled-pivot-{prime}-{factors}-{sigma}", scaled_coords[pivot] != 0)
                for multi in raw_coords:
                    check(f"ratio-{prime}-{factors}-{sigma}-{multi}",
                          scaled_coords[multi] * raw_coords[pivot] % prime ==
                          raw_coords[multi] * scaled_coords[pivot] % prime)

            # sigma=0 collapses the entire Segre vector and cannot be a
            # homogeneous-coordinate vector.  This is why eventual IsUnit is
            # used rather than mere existence of the scalar.
            zero_scaled = [
                prod((0 * vectors[o][multi[o]] for o in range(factors)), prime)
                for multi in itertools.product(range(3), repeat=factors)
            ]
            check(f"zero-collapses-{prime}-{factors}", all(value == 0 for value in zero_scaled))

    # Label-dependent rescaling generally changes the projective point.
    # [1:1] and [1:2] are not projectively equal over any of these fields.
    for prime in (5, 7, 11, 13, 17):
        raw = (1, 1)
        label_scaled = (1, 2)
        check(f"label-dependent-fails-{prime}",
              raw[0] * label_scaled[1] % prime != raw[1] * label_scaled[0] % prime)

    if failures:
        print("RUN177 C2 PROJECTIVE HOLOMORPHY: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("RUN177 C2 PROJECTIVE HOLOMORPHY: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
