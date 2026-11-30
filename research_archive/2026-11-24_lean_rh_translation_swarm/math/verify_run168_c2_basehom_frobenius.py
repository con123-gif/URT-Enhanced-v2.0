#!/usr/bin/env python3
"""Source and finite-algebra controls for RUN168.

This authenticates the exact caller and checks finite-field/epi controls.  It is
not a Lean replay and does not test the deep rigidity supplier.
"""

from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "ad9d44de3ee3438ce2b11224b3136c54ed6e8ed9"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

EXPECTED = {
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
    "grh-compact/src/Lib/Shimura/ThetaGroup/RigidFibres.lean":
        "fef6b0319c6521343d21faa443402a889badfa957259ffd136b134c5f7c4a2c2",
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


def gf4_mul(a: int, b: int) -> int:
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 4:
            a ^= 7  # x^2 + x + 1
    return result


def gf4_pow(a: int, n: int) -> int:
    result = 1
    while n:
        if n & 1:
            result = gf4_mul(result, a)
        a = gf4_mul(a, a)
        n >>= 1
    return result


def main() -> int:
    check("source-pin", subprocess.check_output(
        ["git", "-C", str(SOURCE), "rev-parse", "HEAD"], text=True
    ).strip() == PIN)
    check("base-present", subprocess.run(
        ["git", "-C", str(CATHEDRAL), "cat-file", "-e", f"{BASE}^{{commit}}"],
        check=False,
    ).returncode == 0)
    for label, path, blob in [
        ("run166", f"{ROOT}/math/2026-11-30_RUN166_C2_SAME_J_FIBRE_TRANSPORT_AUDIT.md",
         "8ce7ed5549866ab18f46d2f53206e114452d6420"),
        ("run167", f"{ROOT}/math/2026-11-30_RUN167_C2_UNSCALED_ISOGENY_KERNEL_DESCENT.md",
         "d10830615f03378bbd6bcf1487c410d6be976021"),
    ]:
        actual = subprocess.check_output(
            ["git", "-C", str(CATHEDRAL), "rev-parse", f"{BASE}:{path}"], text=True
        ).strip()
        check(f"predecessor:{label}", actual == blob)

    congruence = source(
        "grh-compact/src/Lib/Shimura/CongruenceRelation/CongruenceStep.lean"
    )
    theta = source("grh-compact/src/Lib/Shimura/AbelianScheme/ThetaFamily.lean")
    group = source("grh-compact/src/Lib/Shimura/IntegralModel/GroupBaseChange.lean")
    points = source("grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean")
    lifted = source("grh-compact/src/Lib/Shimura/Uniformisation/LiftedIsogenies.lean")
    rigid = source("grh-compact/src/Lib/Shimura/ThetaGroup/RigidFibres.lean")

    anchors = [
        ("hq", "(hq : ∀ A, l ^ m A = w.1.q ^" in congruence),
        ("basehom-call", "(hp _).baseHom_eq_comp" in congruence),
        ("finite-cardinality", "← card_ResField" in congruence),
        ("central-model", "b₀.baseHom_eq_comp" in congruence and "r," in congruence),
        ("residue-kernel", "← algebraMap_ResField_eq_zero" in congruence),
        ("finite-field-fixed", "pow_card_pow" in congruence),
        ("kernel-identification", "∈ $hk" in congruence),
        ("linearity-epi", "epi_of_epi_left" in congruence and "(lg A).2" in congruence),
        ("pairing-fpqc", "pairing_eq_of_fpqc_cover" in congruence),
        ("selected-j", "P 1 (by simpa)" in congruence and "hj" in congruence),
        ("level-all", "Subtype.forall.2" in congruence),
        ("final-fibre", "fibrePower_ext_iff" in congruence),
        ("basehom-definition", "y.baseHom = φ.comp x.baseHom" in theta),
        ("all-section-G", "∀ z," in group and "pullSection z ≫ ψ" in group),
        ("external-index", "NonzeroTorsion 𝔪 D.Index ⊕ Fin ν" in points),
        ("eq-of-hom-signature", all(s in lifted for s in [
            "hρ : x₁.baseHom = x₂.baseHom", "[hl : IsLinear j]",
            "hN : ∀ ⦃T⦄ y z", "hη : ∀ l",
        ])),
        ("rigidity-input", "lemma ThetaObject.TorusModel.isRigid_pullback" in rigid),
        ("rigidity-arbitrary-local", "every pull-back" in rigid and "[IsAlgClosed k]" in rigid),
        ("exact-bundle-supplier", "pull_eq_of_picClass_eq" in lifted),
        ("odd-theta", "D.odd_card" in lifted),
    ]
    for label, condition in anchors:
        check(label, condition)

    # Prime fields: x^(q^r)=x for all r, including r=0.
    for q in [2, 3, 5, 7]:
        check(f"prime-field-{q}", all(
            pow(x, q ** r, q) == x for x in range(q) for r in range(5)
        ))

    # Non-prime residue field GF(4), cardinality q=4.
    check("gf4-cardinal-frobenius", all(
        gf4_pow(x, 4 ** r) == x for x in range(4) for r in range(5)
    ))
    check("two-arbitrary-q-powers", all(
        gf4_pow(x, 4 ** r) == gf4_pow(x, 4 ** s)
        for x in range(4) for r in range(4) for s in range(4)
    ))
    check("wrong-exponent-negative", pow(2, 1, 5) != pow(2, 2, 5))

    # Epi cancellation and selected linear map in finite additive groups.
    g_ap = lambda x: x % 3          # Z/6 -> Z/3, surjective
    j = lambda x: (2 * x) % 3       # selected Z/3-linear map
    g_a = lambda x: (2 * x) % 3
    check("selected-factor", all(j(g_ap(x)) == g_a(x) for x in range(6)))
    check("selected-j-additive", all(
        j((x + y) % 3) == (j(x) + j(y)) % 3 for x in range(3) for y in range(3)
    ))
    cancellation_ok = True
    for a in range(3):
        for b in range(3):
            pre_equal = all((a * g_ap(x)) % 3 == (b * g_ap(x)) % 3 for x in range(6))
            if pre_equal and any((a * y) % 3 != (b * y) % 3 for y in range(3)):
                cancellation_ok = False
    check("epi-cancellation", cancellation_ok)

    if failures:
        print("RUN168 C2 BASEHOM/FROBENIUS: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("RUN168 C2 BASEHOM/FROBENIUS: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
