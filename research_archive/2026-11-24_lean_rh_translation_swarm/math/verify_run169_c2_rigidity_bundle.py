#!/usr/bin/env python3
"""Source and finite controls for RUN169.

This authenticates the exact rigidity/bundle chain.  It is not a Lean replay
and does not prove the complex proportional-orbit theorem.
"""

from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "59d91db026731113ba5719c0b5c648888bace92b"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "1ad4446afc188f979f286faa7d3cd286f097738a",
    "LIVE_OBLIGATIONS.md": "5d73ebf663dc9832cb7831c62645d67bacb0539e",
    "RH_MANAGER_BOARD.md": "a35585bd64584f8f67b204b25a61cd06ace614ca",
}

EXPECTED = {
    "grh-compact/src/Lib/Shimura/ThetaGroup/RigidFibres.lean":
        "fef6b0319c6521343d21faa443402a889badfa957259ffd136b134c5f7c4a2c2",
    "grh-compact/src/Lib/Shimura/Uniformisation/ThetaCoords.lean":
        "5109f7f6e9424fdc3d9cf0e0b8f53e43bda0a336d69ab9f732e1c74365910e4a",
    "grh-compact/src/Lib/General/Geometry/SerreSaturation.lean":
        "33738dd7ff1ac7490398e396a4cc5d356c0ef30a31874e52d256210301b9c38a",
    "grh-compact/src/Lib/General/Geometry/ConstantFunctions.lean":
        "a9a065e48de9a23d35b9905a04f8a8619359b79165ddbb8cb71a1eaef6c0efe0",
    "grh-compact/src/Lib/Shimura/ThetaGroup/ThetaStructure.lean":
        "3a81af83a1a374bb0b4c1b548fede499f0304854706d9c808f9835fa385a4c14",
    "grh-compact/src/Lib/Shimura/ThetaGroup/ComplexComparison.lean":
        "79d34e6199ab5d15b94149731f6f8f2651de5279a4ab762404c2b4c9bb73b0a2",
    "grh-compact/src/Lib/Shimura/GoodReduction/ThetaOrthogonality.lean":
        "7274234164f763d7e90a374f8fc3fb03386789a771e2aa25cb6e39b851bc4acf",
    "grh-compact/src/Lib/Shimura/ThetaGroup/SectionLifts.lean":
        "c5f7aedb2f0ec3567a0a4e1ee73090189a391d28f7ea6590121a2359679c529b",
    "grh-compact/src/Lib/Shimura/Uniformisation/LiftedIsogenies.lean":
        "3d9b62da17d8b113947b7cdf00ca52d905c5cdf16e2f9aecb3113ecf224f6737",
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


def valuation(n: int, p: int) -> int:
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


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
        f"{BASE}:{ROOT}/math/2026-11-30_RUN168_C2_BASEHOM_FROBENIUS_RIGIDITY_INTERFACE.md",
    ], text=True).strip()
    check("predecessor:run168", predecessor == "16ca033d50f0c2865964fb92a422a5b07191170a")

    rigid = source("grh-compact/src/Lib/Shimura/ThetaGroup/RigidFibres.lean")
    coords = source("grh-compact/src/Lib/Shimura/Uniformisation/ThetaCoords.lean")
    serre = source("grh-compact/src/Lib/General/Geometry/SerreSaturation.lean")
    const = source("grh-compact/src/Lib/General/Geometry/ConstantFunctions.lean")
    theta = source("grh-compact/src/Lib/Shimura/ThetaGroup/ThetaStructure.lean")
    comparison = source("grh-compact/src/Lib/Shimura/ThetaGroup/ComplexComparison.lean")
    orth = source("grh-compact/src/Lib/Shimura/GoodReduction/ThetaOrthogonality.lean")
    lifts = source("grh-compact/src/Lib/Shimura/ThetaGroup/SectionLifts.lean")
    consumer = source("grh-compact/src/Lib/Shimura/Uniformisation/LiftedIsogenies.lean")

    anchors = [
        ("rigid-local", "[IsLocalRing B] [IsNoetherianRing B]" in coords),
        ("rigid-pair", "HasConstFunctions y.groupScheme.hom" in coords and
         "Submodule.span B" in coords),
        ("pullback-rigidity", "lemma ThetaObject.TorusModel.isRigid_pullback" in rigid),
        ("algclosed-residue", "[Field k] [IsAlgClosed k]" in rigid),
        ("constant-functions", "hasConstFunctions_of_isPullback" in rigid and
         "lemma hasConstFunctions_of_isPullback" in const),
        ("eventual-span", "eventually_span_coordSection" in rigid and
         "lemma eventually_span_coordSection" in serre),
        ("serre-noetherian", "[IsNoetherianRing k]" in serre),
        ("nonzero-c", "∃ c > m, (c : k) ≠ 0" in rigid),
        ("power-bound", "hN (c ^ 2) (by nlinarith)" in rigid),
        ("translation-sum", "let τ" in rigid and "∑ z, pullSections" in rigid),
        ("complex-rescaling", "let v z := a.uniformisation.expMap ((c : ℂ)⁻¹ • z)" in rigid),
        ("separating-family", "isSeparatingFamily_atGeneric" in rigid),
        ("translation-stable", "exists_sections_of_translation_stable" in rigid and
         "lemma exists_sections_of_translation_stable" in comparison),
        ("valuation-dichotomy", "ValuationRing.isInteger_or_isInteger" in rigid),
        ("orbit-supplier", "exists_proportional_orbit_lattice" in comparison and
         "lemma IsAppellHumbert.exists_proportional_orbit_lattice" in orth),
        ("orbit-units", "IsUnit (N : O)" in orth and "c a * c (-a)" in orth),
        ("section-lifts-scalar", "lemma IsSectionLift.exists_eq_smul" in lifts and
         "HasConstFunctions X'.hom" in lifts),
        ("bundle-lemma", "lemma IsThetaStructure.pull_eq_of_picClass_eq" in theta),
        ("odd-cardinality", "ho.coprime_two_right.nsmul_right_bijective" in theta),
        ("span-extension", "LinearMap.ext_on_range r.2" in theta),
        ("literal-pull", "N'.pull f.left = N" in theta),
        ("consumer-call", "obj_isThetaStructure.pull_eq_of_picClass_eq" in consumer),
        ("consumer-odd", "D.odd_card" in consumer),
        ("object-equality", "X.eq_of_list_eq" in consumer),
        ("family-equality", "X.embeds.ext" in consumer),
    ]
    for label, condition in anchors:
        check(label, condition)

    # In every prime characteristic, an integer c>m avoiding the characteristic
    # appears within the next p+1 integers.
    for p in [2, 3, 5, 7]:
        check(f"nonzero-c-char-{p}", all(
            any(c % p != 0 for c in range(m + 1, m + p + 2)) for m in range(30)
        ))

    # Multiplication by two on Z/n is bijective exactly when n is odd.
    for n in range(1, 9):
        image = {(2 * x) % n for x in range(n)}
        check(f"doubling-{n}", (len(image) == n) == (n % 2 == 1))

    # For the localization Z_(p), every nonzero rational gamma or gamma^-1 is integral.
    dichotomy = True
    for p in [2, 3, 5, 7]:
        for a in range(1, 25):
            for b in range(1, 25):
                v = valuation(a, p) - valuation(b, p)
                dichotomy &= v >= 0 or -v >= 0
    check("valuation-dichotomy-control", dichotomy)

    # Agreement on a spanning set determines a linear map; a nonspanning set does not.
    for p in [2, 3, 5]:
        all_vectors = [(x, y) for x in range(p) for y in range(p)]
        spanning_ok = True
        nonspanning_counterexample = False
        for a in range(p):
            for b in range(p):
                for c in range(p):
                    for d in range(p):
                        values = [((a*x+b*y) % p, (c*x+d*y) % p) for x, y in all_vectors]
                        if values[1] == (0, 0) and values[p] == (0, 0):
                            spanning_ok &= all(v == (0, 0) for v in values)
                        if values[p] == (0, 0) and any(v != (0, 0) for v in values):
                            nonspanning_counterexample = True
        check(f"span-extension-{p}", spanning_ok)
        check(f"nonspan-negative-{p}", nonspanning_counterexample)

    if failures:
        print("RUN169 C2 RIGIDITY/BUNDLE: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("RUN169 C2 RIGIDITY/BUNDLE: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
