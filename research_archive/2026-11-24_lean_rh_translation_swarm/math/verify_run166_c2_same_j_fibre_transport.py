#!/usr/bin/env python3
"""Source-anchor and finite-model verifier for RUN166.

This is not a Lean replay.  It authenticates the pinned source/peer text and
checks the finite algebraic controls used in the human audit.
"""

from __future__ import annotations

import hashlib
import subprocess
from collections import defaultdict
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "ea8b7693354a4afa288f77be73ad4dd361ac2aaa"
PEER = (
    "research_archive/2026-11-24_lean_rh_translation_swarm/"
    "specialists/character_boxes/2026-11-30_C2_LEVEL_SECTION_FIBRE_TRANSPORT.md"
)

EXPECTED_SHA256 = {
    "grh-compact/src/Lib/Shimura/CongruenceRelation/CongruenceStep.lean":
        "49ad1495ab8ab55f728356b9ebdad2d27663688839dbd554043079ab61254f60",
    "grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean":
        "45e71dc0094e1b226d1b29ea4140cb74ab9b102956d6abca84bb9530d38f6123",
    "grh-compact/src/Lib/Shimura/IntegralModel/GroupBaseChange.lean":
        "f2ebd3a875139d0439e315ca80792a993e3046a675b1f5b5d8da3b6a62d1f4e2",
    "grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean":
        "08bbeabc1c77982fd6cdd227db6d6d23b9195afe3d9cf532413c45c5d2205737",
    "grh-compact/src/Lib/Shimura/Uniformisation/LiftedIsogenies.lean":
        "3d9b62da17d8b113947b7cdf00ca52d905c5cdf16e2f9aecb3113ecf224f6737",
    "grh-compact/src/Lib/Shimura/IntegralModel/ModelExistence.lean":
        "7b1954dabee4808277ac5628e253ca2c1ff643bafb109e76f53f6f98c92fd14d",
}


checks = 0
failures: list[str] = []


def check(label: str, condition: bool) -> None:
    global checks
    checks += 1
    if not condition:
        failures.append(label)


def git_show(repo: Path, rev: str, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{rev}:{path}"])


def source(path: str) -> str:
    data = git_show(SOURCE, PIN, path)
    check(f"sha256:{path}", hashlib.sha256(data).hexdigest() == EXPECTED_SHA256[path])
    return data.decode()


def main() -> int:
    check("source-pin", subprocess.check_output(
        ["git", "-C", str(SOURCE), "rev-parse", "HEAD"], text=True
    ).strip() == PIN)
    base_exists = subprocess.run(
        ["git", "-C", str(CATHEDRAL), "cat-file", "-e", f"{BASE}^{{commit}}"],
        check=False,
    ).returncode == 0
    check("cathedral-base", base_exists)

    peer = git_show(CATHEDRAL, BASE, PEER)
    check("peer-sha256", hashlib.sha256(peer).hexdigest() ==
          "9511d6ded3989c3259c066c37e68bd6d56612f97a8bcd087ef1f1d4f4bbb90f8")

    congruence = source(
        "grh-compact/src/Lib/Shimura/CongruenceRelation/CongruenceStep.lean"
    )
    theta = source("grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean")
    group = source("grh-compact/src/Lib/Shimura/IntegralModel/GroupBaseChange.lean")
    points = source("grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean")
    lifted = source("grh-compact/src/Lib/Shimura/Uniformisation/LiftedIsogenies.lean")
    caller = source("grh-compact/src/Lib/Shimura/IntegralModel/ModelExistence.lean")

    anchors = [
        ("factor-through-target", ".FactorsThrough (· ⊔ W)" in congruence),
        ("nonzero-output", "use _ ∙ t, T ∘ by simp +contextual" in congruence),
        ("reduced-range", "have hN : (Φ A').range = (Φ A).range" in congruence),
        ("shared-j", "obtain ⟨j, _, hj⟩ := exists_factor_through_isogeny (g A')" in congruence),
        ("internal-level", "Subtype.forall.2" in congruence and "← J.1 h ▸ o _ v" in congruence),
        ("final-extensionality", "simp [fibrePower_ext_iff" in congruence),
        ("factor-lemma", "f ≫ j = g" in theta),
        ("level-torsion", "levelTorsion" in group),
        ("all-section-transport", "∀ z," in group and "pullSection z ≫ ψ" in group),
        ("external-index", "NonzeroTorsion 𝔪 D.Index ⊕ Fin ν" in points),
        ("product-extensionality", "lemma fibrePower_ext_iff" in points),
        ("rigidity-two-outputs", "x₁ = x₂ ∧" in lifted),
        ("caller-nonzero", "ne_bot_of_le_ne_bot G.1" in caller),
        ("caller-fibrewise", "sum_fiberwise_eq_sum_filter" in caller),
    ]
    for label, condition in anchors:
        check(label, condition)

    # External modulus 1 is empty, while an internal level can have nonzero torsion.
    z4 = range(4)
    external_nonzero = [x for x in z4 if (1 * x) % 4 == 0 and x != 0]
    internal_level = [x for x in z4 if (2 * x) % 4 == 0]
    check("external-one-torsion-empty", external_nonzero == [])
    check("internal-level-can-be-nontrivial", internal_level == [0, 2])

    # A concrete common-source same-j square over Z/5.
    mod = 5
    g_ap = lambda x: (2 * x) % mod
    j = lambda x: (3 * x) % mod
    g_a = lambda x: x % mod
    check("shared-j-square", all(j(g_ap(x)) == g_a(x) for x in range(mod)))
    central_level = {0: 1, 2: 4}
    eta_ap = {c: g_ap(v) for c, v in central_level.items()}
    eta_a = {c: g_a(v) for c, v in central_level.items()}
    check("all-internal-level-points", all(j(eta_ap[c]) == eta_a[c] for c in internal_level))
    central_marked = [1, 3, 4]
    check("all-marked-projections", all(j(g_ap(v)) == g_a(v) for v in central_marked))

    # Möbius coefficients in the subspace lattice of F_2^2.
    # Join fibres for W=Lx: {0,Lx} -> Lx and {Ly,Ld,V} -> V.
    mu = {"0": 1, "Lx": -1, "Ly": -1, "Ld": -1, "V": 2}
    join_w = {"0": "Lx", "Lx": "Lx", "Ly": "V", "Ld": "V", "V": "V"}
    grouped: dict[str, int] = defaultdict(int)
    for a, coeff in mu.items():
        grouped[join_w[a]] += coeff
    check("multiplicity-fibre-Lx", grouped["Lx"] == 0)
    check("multiplicity-fibre-V", grouped["V"] == 0)
    values = {"Lx": 7, "V": 11}
    weighted = sum(mu[a] * values[join_w[a]] for a in mu)
    check("factor-through-weighted-cancellation", weighted == 0)

    # Negative control: W=0 makes join the identity and does not cancel fibrewise.
    join_zero = {a: a for a in mu}
    grouped_zero: dict[str, int] = defaultdict(int)
    for a, coeff in mu.items():
        grouped_zero[join_zero[a]] += coeff
    check("nonzero-W-essential", any(value != 0 for value in grouped_zero.values()))

    if failures:
        print("RUN166 C2 SAME-J FIBRE TRANSPORT: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("RUN166 C2 SAME-J FIBRE TRANSPORT: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
