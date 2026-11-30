#!/usr/bin/env python3
"""Reproducible source and algebra controls for RUN167.

This does not replay Lean.  It authenticates the exact source seams and tests
finite instances of the two algebraic implications used in the human proof.
"""

from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "9fb04f5a1c165d1cfa288a93a9155d041bb453ff"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

EXPECTED = {
    "grh-compact/src/Lib/Shimura/CongruenceRelation/CongruenceStep.lean":
        "49ad1495ab8ab55f728356b9ebdad2d27663688839dbd554043079ab61254f60",
    "grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean":
        "45e71dc0094e1b226d1b29ea4140cb74ab9b102956d6abca84bb9530d38f6123",
    "grh-compact/src/Lib/Shimura/Uniformisation/LiftedIsogenies.lean":
        "3d9b62da17d8b113947b7cdf00ca52d905c5cdf16e2f9aecb3113ecf224f6737",
    "grh-compact/src/Lib/Shimura/Uniformisation/UniformisationExists.lean":
        "12561bb15debc5b65e861b0ba1c95fc7ca73829e093595ffec969051ddb6d439",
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


def additive_mod(fn, domain: int, codomain: int) -> bool:
    return all(
        fn((x + y) % domain) == (fn(x) + fn(y)) % codomain
        for x in range(domain) for y in range(domain)
    )


def main() -> int:
    check("source-pin", subprocess.check_output(
        ["git", "-C", str(SOURCE), "rev-parse", "HEAD"], text=True
    ).strip() == PIN)
    check("base-present", subprocess.run(
        ["git", "-C", str(CATHEDRAL), "cat-file", "-e", f"{BASE}^{{commit}}"],
        check=False,
    ).returncode == 0)
    check("run166-predecessor", subprocess.check_output([
        "git", "-C", str(CATHEDRAL), "rev-parse",
        f"{BASE}:{ROOT}/math/2026-11-30_RUN166_C2_SAME_J_FIBRE_TRANSPORT_AUDIT.md",
    ], text=True).strip() == "8ce7ed5549866ab18f46d2f53206e114452d6420")
    check("independent-character-box-peer", subprocess.check_output([
        "git", "-C", str(CATHEDRAL), "rev-parse",
        f"{BASE}:{ROOT}/specialists/character_boxes/2026-11-30_C2_COMMON_KERNEL_FIBRE_AND_UNSCALED_DESCENT.md",
    ], text=True).strip() == "9d1f3a5ed04512b473a9839038795ac2f8ecbb02")

    congruence = source(
        "grh-compact/src/Lib/Shimura/CongruenceRelation/CongruenceStep.lean"
    )
    theta = source("grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean")
    rigid = source("grh-compact/src/Lib/Shimura/Uniformisation/LiftedIsogenies.lean")
    fpqc = source("grh-compact/src/Lib/Shimura/Uniformisation/UniformisationExists.lean")

    anchors = [
        ("bezout-source", "co.pow (n := m ⊥)" in congruence and "⟨_, c, h2⟩" in congruence),
        ("u-definition", "set υ' := (D.β - b) ^ m ⊥" in congruence),
        ("scaled-factor", "choose ν _ W using" in congruence),
        ("range-equality", "have hN : (Φ A').range = (Φ A).range" in congruence),
        ("unscaled-factor-call", "exists_factor_through_isogeny (g A')" in congruence),
        ("reverse-orientation", "← W hN.symm" in congruence),
        ("forward-orientation", "using (P _ (W hN)" in congruence),
        ("torsion-input", "K hy" in congruence),
        ("adjoint-input", "pairing_pow_smul_adjoint" in congruence),
        ("bezout-finish", "congr(y ≫ ($h2 • g A)).symm" in congruence),
        ("factor-quantifiers", all(s in theta for s in [
            "[CommRing S]", "[IsLocalRing S]", "[Algebra k S]",
            "[Module.Finite k S]", "[IsNoetherianRing S]",
        ])),
        ("factor-exact-output", "f ≫ j = g" in theta),
        ("rigidity-torsion", "l ^ m •" in rigid),
        ("rigidity-all-pairings", "∀ ⦃T⦄ a z" in rigid),
        ("fpqc-all-points", "∀ ⦃T⦄ (x : T ⟶ A) y" in fpqc),
    ]
    for label, condition in anchors:
        check(label, condition)

    # Exact Bezout annihilation in Z/35: 3*5 + (-2)*7 = 1.
    n, u, ubar, a, c = 35, 5, 7, 3, -2
    check("bezout-identity", (a * u + c * ubar) % n == 1)
    jointly_killed = [z for z in range(n) if (u * z) % n == 0 and (ubar * z) % n == 0]
    check("two-term-annihilation", jointly_killed == [0])
    only_u = [z for z in range(n) if (u * z) % n == 0]
    only_ubar = [z for z in range(n) if (ubar * z) % n == 0]
    check("u-alone-insufficient", len(only_u) > 1)
    check("ubar-alone-insufficient", len(only_ubar) > 1)

    # Finite instance of kernel factorization: Z/12 -> Z/4 -> Z/2.
    f = lambda x: x % 4
    g = lambda x: x % 2
    j = lambda y: y % 2
    kernel_f = [x for x in range(12) if f(x) == 0]
    check("kernel-inclusion", all(g(x) == 0 for x in kernel_f))
    check("j-additive", additive_mod(j, 4, 2))
    check("unscaled-output", all(j(f(x)) == g(x) for x in range(12)))

    # A scaled identity is genuinely weaker than the exact output.
    mod = 5
    identity = lambda x: x % mod
    twice = lambda x: (2 * x) % mod
    check("scaled-equality-control", all(twice(identity(x)) == (2 * identity(x)) % mod
                                         for x in range(mod)))
    check("scaled-not-unscaled", any(twice(identity(x)) != identity(x) for x in range(mod)))

    # Finite star-pairing control: R=F5xF5, star swaps components.
    def smul(r, x):
        return ((r[0] * x[0]) % 5, (r[1] * x[1]) % 5)

    def star(r):
        return (r[1], r[0])

    def pairing(x, y):
        return (x[0] * y[1] + x[1] * y[0]) % 5

    r, x, y = (2, 3), (1, 4), (2, 1)
    check("star-adjoint-control", pairing(smul(r, x), y) == pairing(x, smul(star(r), y)))

    if failures:
        print("RUN167 C2 UNSCALED ISOGENY: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("RUN167 C2 UNSCALED ISOGENY: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
