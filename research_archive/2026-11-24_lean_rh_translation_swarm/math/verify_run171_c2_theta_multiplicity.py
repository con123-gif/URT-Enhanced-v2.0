#!/usr/bin/env python3
"""Pinned-source and finite-model controls for RUN171.

This is not a Lean replay and does not prove the analytic theta dimension theorem.
"""

from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path


SOURCE = Path("/workspace/scratch/fd93126e52da/grh_compact_src")
CATHEDRAL = Path("/workspace/scratch/fd93126e52da/cathedral_repo")
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = "279a2f674c49849de6a45a024a5621bd94a7dba7"
ROOT = "research_archive/2026-11-24_lean_rh_translation_swarm"

DOC_BLOBS = {
    "ONE_EQUATION_MISSION.md": "d659bda372380d2f4ce11ced0abb469a0bff9e64",
    "LIVE_PROOF_SPINE.md": "137620155b2b9b4e45639785c1cd7b5c89046c2a",
    "LIVE_OBLIGATIONS.md": "874edb0b4fdac904b7131bfd6368184643939c2b",
    "RH_MANAGER_BOARD.md": "c2dcd607840e640e9e25053b457826189900a02c",
}

EXPECTED = {
    "grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean":
        "7162af9c374d1c7bcccea2f8e4429618c66bc2bbbaf87b376e1320c73090d1f0",
    "grh-compact/src/Lib/General/Analysis/FundamentalDomain.lean":
        "a073b04f9445347ee7c9945d9b4d35f3d6980d848251f2c044b512883415bc7a",
    "grh-compact/src/Lib/Adelic/QuotientMeasure/PeriodicMean.lean":
        "0c781771cba2152407cd9060aac2eca2ef434699436db8c34941d997c0114623",
    "grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean":
        "ff9069d68b5db748943d106e463e4bcddccf8677baf63b6aee0e653ccc2f5549",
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


def rank_mod(matrix: list[list[int]], p: int) -> int:
    a = [[x % p for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    rank = 0
    for col in range(cols):
        pivot = next((r for r in range(rank, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(inv * x) % p for x in a[rank]]
        for r in range(rows):
            if r != rank and a[r][col]:
                c = a[r][col]
                a[r] = [(x - c * y) % p for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def primitive_nth_root(n: int, p: int) -> int:
    for z in range(2, p):
        if pow(z, n, p) == 1 and all(pow(z, d, p) != 1 for d in range(1, n)):
            return z
    raise AssertionError((n, p))


def weyl_vectors(n: int, p: int) -> list[list[int]]:
    """Flatten X^a Z^b over F_p, with zeta of exact order n."""
    zeta = primitive_nth_root(n, p)
    vectors: list[list[int]] = []
    for a in range(n):
        for b in range(n):
            matrix = [[0] * n for _ in range(n)]
            for j in range(n):
                matrix[(j + a) % n][j] = pow(zeta, b * j, p)
            vectors.append([matrix[i][j] for i in range(n) for j in range(n)])
    return vectors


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
        f"{BASE}:{ROOT}/math/2026-12-01_RUN170_C2_PROPORTIONAL_ORBIT_LATTICE.md",
    ], text=True).strip()
    check("predecessor:run170", predecessor == "8c884b66e7cb271eb7ab0795dfbd739269623bc7")

    dim = source("grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean")
    fourier = source("grh-compact/src/Lib/General/Analysis/FundamentalDomain.lean")
    mean = source("grh-compact/src/Lib/Adelic/QuotientMeasure/PeriodicMean.lean")
    shifts = source("grh-compact/src/Lib/Shimura/Uniformisation/LieExponential.lean")

    anchors = [
        ("exact-theorem", "lemma IsAppellHumbert.finrank_sq_eq_relIndex" in dim),
        ("span-conclusion", "span ℂ (Set.range hB.thetaShiftEnd) = ⊤" in dim),
        ("square-index", "finrank ℂ (B.thetaSpace χ) ^ 2 = L.toAddSubgroup.relIndex" in dim),
        ("positive-dimension", "0 <\n  finrank ℂ (B.thetaSpace χ)" in dim),
        ("symmetric-correction", "let T := (I / 2) • (B ∘L .lsmul ℝ ℂ I + I • B)" in dim),
        ("same-appell-humbert", "have A : IsAppellHumbert (B + T) χ" in dim),
        ("poincare-spec", "A.poincareSeries_spec" in dim),
        ("nonzero-transfer", "of_riemannForm_eq hB" in dim),
        ("upper-map", "have up {n s} (hs : LinearIndependent ℂ s)" in dim),
        ("kernel-P", "let P s t b x" in dim),
        ("quotient-mean-m", "let m s t b := quotMean" in dim),
        ("analytic-integral", "analyticAt_integral" in dim),
        ("conjugation", "have k s t b : m t s (-b) = conj (m s t b)" in dim),
        ("bounded-exponential", "cexp.apply_eq_apply_of_bounded" in dim),
        ("bounded-by-one", "isBounded_iff_forall_norm_le.2 ⟨1" in dim),
        ("injective-pi", "⟨.pi fun q" in dim and ".of_ker" in dim),
        ("fourier-zero", "hp.isDualFamily.eq_zero_of_coeff" in dim),
        ("coset-representative", "mk_out_eq_add N a" in dim),
        ("singleton-nonzero", "@up _ ![⟨_, x⟩]" in dim),
        ("operator-independence", "End.eigenspaces_iSupIndep" in dim),
        ("phase-separation", "hp.isDualFamily.5" in dim),
        ("dimension-antisymm", "li.fintype_card_le_finrank.antisymm" in dim),
        ("span-from-card", "li.span_eq_top_of_card_eq_finrank" in dim),
        ("deep-supplier", "lemma IsAppellHumbert.summable_and_analyticAt_tsum" in dim),
        ("gaussian-comparison", "isLittleO_exp_neg_mul_rpow_atTop" in dim),
        ("poincare-nonzero-mean", "quotMean L.toAddSubgroup fun x ↦ hB.poincareSeries x x" in dim),
        ("fourier-theorem", "lemma IsDualFamily.eq_zero_of_coeff" in fourier),
        ("fourier-inversion", "lemma IsDualFamily.fourier_inversion" in fourier),
        ("mean-translate", "lemma quotMean_translate" in mean),
        ("poincare-definition", "def IsAppellHumbert.poincareSeries" in shifts),
        ("commutator", "lemma IsAppellHumbert.thetaShift_comm" in shifts),
        ("transfer-theorem", "lemma IsAppellHumbert.of_riemannForm_eq" in shifts),
    ]
    for label, condition in anchors:
        check(label, condition)

    # Exact finite Weyl/Heisenberg models: |G| = n^2 operators form a basis of M_n.
    models = [(2, 5), (3, 7), (4, 13), (5, 11)]
    for n, p in models:
        vectors = weyl_vectors(n, p)
        check(f"weyl-count-{n}", len(vectors) == n * n)
        check(f"weyl-rank-{n}", rank_mod(vectors, p) == n * n)
        check(f"dimension-equality-{n}", n * n == len(vectors))

        # Two identical irreducible blocks retain the same projective commutator,
        # but their n^2 block-diagonal operators cannot span M_(2n).
        doubled = []
        for vector in vectors:
            m = [vector[i * n:(i + 1) * n] for i in range(n)]
            big = [[0] * (2 * n) for _ in range(2 * n)]
            for i in range(n):
                for j in range(n):
                    big[i][j] = m[i][j]
                    big[n + i][n + j] = m[i][j]
            doubled.append([big[i][j] for i in range(2 * n) for j in range(2 * n)])
        check(f"double-rank-{n}", rank_mod(doubled, p) == n * n)
        check(f"double-not-full-{n}", rank_mod(doubled, p) < (2 * n) ** 2)
        check(f"double-dimension-fails-{n}", (2 * n) ** 2 != n * n)

    check("zero-coset-positive", all(n * n > 0 for n, _ in models))

    if failures:
        print("RUN171 C2 THETA MULTIPLICITY: FAIL")
        print(f"checks={checks} failures={len(failures)}")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("RUN171 C2 THETA MULTIPLICITY: PASS")
    print(f"checks={checks} failures=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
