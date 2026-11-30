#!/usr/bin/env python3
"""Reproducible source and finite-algebra checks for RUN160.

This script does not invoke Lean and does not prove Hermite--Minkowski.  It authenticates the pinned
caller text and exhaustively checks the finite semidirect-product identities, degree bound, inertia
logic, and the distinction between actual cocycles and H^1 classes.
"""

from __future__ import annotations

import hashlib
import itertools
import math
import subprocess
from pathlib import Path


CAT = Path(__file__).resolve().parents[3]
WORKSPACE = CAT.parent
SRC = WORKSPACE / "grh_compact_src" / "grh-compact"
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
REMOTE = "origin/newtons-cathedral"

COMPONENT_BOUND = SRC / "src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean"
COMPONENTS = SRC / "src/Lib/Cyclotomic/Kolyvagin/Components.lean"
PEER = (
    "research_archive/2026-11-24_lean_rh_translation_swarm/specialists/"
    "finite_prime_selection/2026-11-30_C1_HERMITE_MINKOWSKI_FINITE_RESERVOIR_CITATION.md"
)

EXPECTED_SHA256 = {
    COMPONENT_BOUND: "34e7baeb36d9b9cf13884a571a313a34186be2f95a4bc3bad22a926e185d7f5d",
    COMPONENTS: "fbe12b320b76c60a109be22f05ca164385c4f495150e56b12b11865815bf19b4",
}
EXPECTED_BLOB = {
    COMPONENT_BOUND: "61d0f229eda03e81c8d89372f05f7444ca45b09b",
    COMPONENTS: "fbd540929083786c70247cfeace76a5ae9454547",
}
EXPECTED_PEER_SHA256 = "e421bfcf17e32a22c978653d505a050bbd055bab05e5f140ecdf68831a4b9d70"
EXPECTED_PEER_BLOB = "5aefc5911880f801bcf0f411e4cf04a9f159bdf7"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(*args: str, cwd: Path) -> bytes:
    return subprocess.check_output(["git", *args], cwd=cwd)


def authenticate() -> tuple[str, str, str]:
    assert git("rev-parse", "HEAD", cwd=SRC).decode().strip() == PIN
    texts = []
    for path in (COMPONENT_BOUND, COMPONENTS):
        data = path.read_bytes()
        assert sha256(data) == EXPECTED_SHA256[path]
        assert git("hash-object", str(path), cwd=SRC).decode().strip() == EXPECTED_BLOB[path]
        texts.append(data.decode())

    peer = git("show", f"{REMOTE}:{PEER}", cwd=CAT)
    assert sha256(peer) == EXPECTED_PEER_SHA256
    assert git("rev-parse", f"{REMOTE}:{PEER}", cwd=CAT).decode().strip() == EXPECTED_PEER_BLOB
    return texts[0], texts[1], peer.decode()


def anchor_checks(cb: str, components: str, peer: str) -> int:
    anchors = [
        "lemma cycPowDirichlet_smul_eq_self",
        "g ∈ cycloGalGroup (N * m)",
        "(cycPowDirichlet l e ψ g).1 • y = y",
        "(cycPowDirichlet l e ψ g)⁻¹.1 • y",
        "lemma finite_vanishingCocycles [Finite M]",
        "cycloGalGroup (N * l ^ n)",
        "↑(cycloGalGroup N) ∩ inertiaAbove (placesDividing ℚ l)ᶜ ⊆ s",
        "selmerZ1.finite_unramified_cocycles",
        "continuousSMul_iff_stabilizer_isOpen",
        "set m := _ + 1",
        "let Z := {x ∈ component l e ψ ν | x ≠ 0 ∧ l • x = 0}",
        "let Y (T := ∅) :=",
        "vanishingCocycles (cycPowDirichlet l e.succ ψ)",
        "QuotSpan (l ^ m : O)",
        "Set.Finite.sep (finite_vanishingCocycles",
        "|>.2) (by grind)",
        "|>.1)",
        "[placesDividing, IsPlaceOver.valuation_natCast_eq_one_iff]",
    ]
    for anchor in anchors:
        assert anchor in cb, anchor

    component_anchors = [
        "def inertiaOff (N l : ℕ)",
        "i ∈ cycloGalGroup N",
        "A.valuation l = 1",
        "∀ r ∈ T, ¬A.valuation (r : Ω) < 1",
        "noncomputable abbrev component ν := vanishingCocycles",
        "(cycPowDirichlet l e ψ)⁻¹",
        "insert cmConj (cycloGalGroup N ∩",
    ]
    for anchor in component_anchors:
        assert anchor in components, anchor

    peer_anchors = [
        "F_c(g)=(c(g),rho(g)) in M ⋊ A",
        "actual cocycles, not just cohomology classes",
        "[L_c:Q] <= |R_j| |A_j| <= |R_j| phi(N*l^j)",
        "j=nu, inverse character",
        "j=m=v_l(X)+1, direct character",
    ]
    for anchor in peer_anchors:
        assert anchor in peer, anchor
    return len(anchors) + len(component_anchors) + len(peer_anchors)


def units(modulus: int) -> list[int]:
    return [a for a in range(modulus) if math.gcd(a, modulus) == 1]


def action_order_divides(a: int, group_order: int, modulus: int) -> bool:
    return pow(a, group_order, modulus) == 1 % modulus


def cocycles_cyclic(group_order: int, modulus: int, a: int) -> list[tuple[int, ...]]:
    """All maps C_n -> Z/m satisfying c(g+h)=c(g)+a^g c(h)."""
    out = []
    for values in itertools.product(range(modulus), repeat=group_order):
        if values[0] != 0:
            continue
        good = True
        for g in range(group_order):
            for h in range(group_order):
                rhs = (values[g] + pow(a, g, modulus) * values[h]) % modulus
                if values[(g + h) % group_order] != rhs:
                    good = False
                    break
            if not good:
                break
        if good:
            out.append(values)
    return out


def image_action_size(group_order: int, modulus: int, a: int) -> int:
    return len({pow(a, g, modulus) for g in range(group_order)})


def affine_checks() -> tuple[int, int]:
    models = 0
    pairs = 0
    for n in range(1, 9):
        for modulus in range(2, 9):
            for a in units(modulus):
                if not action_order_divides(a, n, modulus):
                    continue
                models += 1
                action_size = image_action_size(n, modulus, a)
                for c in cocycles_cyclic(n, modulus, a):
                    pairs += n * n
                    image = set()
                    for g in range(n):
                        image.add((c[g], pow(a, g, modulus)))
                        for h in range(n):
                            left = (c[(g + h) % n], pow(a, g + h, modulus))
                            right = (
                                (c[g] + pow(a, g, modulus) * c[h]) % modulus,
                                (pow(a, g, modulus) * pow(a, h, modulus)) % modulus,
                            )
                            assert left == right
                    assert len(image) <= modulus * action_size
    return models, pairs


def inertia_checks() -> int:
    checks = 0
    # Positive control: C4, M=Z/5, action g |-> (-1)^g, inertia H={0,2}.
    n, modulus, a = 4, 5, 4
    cocycles = cocycles_cyclic(n, modulus, a)
    assert cocycles
    for c in cocycles:
        for i in (0, 2):
            if c[i] == 0:
                assert (c[i], pow(a, i, modulus)) == (0, 1)
                checks += 1

    # Negative control 1: cocycle does not vanish although action is trivial on inertia.
    c_bad = next(c for c in cocycles_cyclic(4, 4, 1) if c[2] != 0)
    assert pow(1, 2, 4) == 1 and (c_bad[2], 1) != (0, 1)
    checks += 1

    # Negative control 2: cocycle vanishes but action is nontrivial on the chosen element.
    zero = (0, 0, 0, 0)
    assert zero[1] == 0 and pow(a, 1, modulus) != 1
    assert (zero[1], pow(a, 1, modulus)) != (0, 1)
    checks += 1
    return checks


def actual_cocycles_vs_h1() -> tuple[int, int, int]:
    # C2 acts on Z/4 via -1. Every generator value gives a cocycle.
    cocycles = cocycles_cyclic(2, 4, 3)
    coboundary_generators = {((3 - 1) * v) % 4 for v in range(4)}
    assert len(cocycles) == 4
    assert len(coboundary_generators) == 2
    classes = len(cocycles) // len(coboundary_generators)
    assert classes == 2 and len(cocycles) != classes
    return len(cocycles), len(coboundary_generators), classes


def main() -> None:
    cb, components, peer = authenticate()
    anchors = anchor_checks(cb, components, peer)
    models, pairs = affine_checks()
    inertia = inertia_checks()
    cocycles, coboundaries, classes = actual_cocycles_vs_h1()
    print("RUN160 PASS")
    print(f"authenticated_files=3 anchors={anchors}")
    print(f"finite_models={models} affine_pair_checks={pairs}")
    print(f"inertia_controls={inertia}")
    print(
        f"negative_control_actual_cocycles={cocycles} "
        f"coboundaries={coboundaries} h1_classes={classes}"
    )
    print("scope=finite algebra/source anchors only; no Lean/Hermite-Minkowski/RH proof")


if __name__ == "__main__":
    main()
