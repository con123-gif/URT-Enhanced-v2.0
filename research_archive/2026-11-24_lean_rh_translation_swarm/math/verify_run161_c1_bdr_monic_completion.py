#!/usr/bin/env python3
"""Executable source/algebra checks for RUN161.

No Lean invocation and no proof of Fontaine period-ring premises or RH is claimed.
"""

from __future__ import annotations

import hashlib
import itertools
import subprocess
from pathlib import Path


CAT = Path(__file__).resolve().parents[3]
WORKSPACE = CAT.parent
SRC_ROOT = WORKSPACE / "grh_compact_src"
SRC = SRC_ROOT / "grh-compact"
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
REMOTE = "origin/newtons-cathedral"

AMAX = SRC / "src/Lib/PadicHodge/PeriodRings/AmaxStructure.lean"
BDRPLUS = SRC / "src/Lib/PadicHodge/PeriodRings/BdRPlus.lean"
BDR = SRC / "src/Lib/PadicHodge/PeriodRings/BdR.lean"
PEER = (
    "research_archive/2026-11-24_lean_rh_translation_swarm/specialists/"
    "galois_representations/RUN153_C1_BDR_MONIC_SEPARATION_REGULARITY.md"
)

EXPECTED = {
    AMAX: (
        "c00ffe73f254eecccf8414c4ff56a2aa7334d6669eec8a234c07f7c5c3a0e855",
        "1be9736d2c48bece6dd038c72d14b6f807cff9df",
    ),
    BDRPLUS: (
        "edf85c9b43a2fd45542b6ea32f9630414eb453899122bbcfcb8a55d8290151fd",
        "f828ee87f4914572d457b364b38c6c6b0fbc8372",
    ),
    BDR: (
        "123685b6fe4abd81560b30149063f03101f605c8a924fe96e8fcdc92d3799c83",
        "326d41233ac7638a50194f3ade22350c9b038ad5",
    ),
}
PEER_SHA256 = "663424eb440d7e82e666abd4af51b7d0657a475f7924a125a028ed7818493563"
PEER_BLOB = "83aac5832449879133ebb96e5f7a5b7c0925265b"


def git(*args: str, cwd: Path) -> bytes:
    return subprocess.check_output(["git", *args], cwd=cwd)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def authenticate() -> tuple[str, str, str, str]:
    assert git("rev-parse", "HEAD", cwd=SRC_ROOT).decode().strip() == PIN
    texts = []
    for path in (AMAX, BDRPLUS, BDR):
        data = path.read_bytes()
        sha, blob = EXPECTED[path]
        assert digest(data) == sha
        assert git("hash-object", str(path), cwd=SRC_ROOT).decode().strip() == blob
        texts.append(data.decode())
    peer = git("show", f"{REMOTE}:{PEER}", cwd=CAT)
    assert digest(peer) == PEER_SHA256
    assert git("rev-parse", f"{REMOTE}:{PEER}", cwd=CAT).decode().strip() == PEER_BLOB
    return texts[0], texts[1], texts[2], peer.decode()


def anchors(amax: str, bdrplus: str, bdr: str, peer: str) -> int:
    expected = {
        amax: [
            "def Amax :=",
            "def BPlus := Away (p : Amax)",
            "def BdRPlus := AdicCompletion",
            "lemma p_mul_X : p * X = xi",
            "lemma Amax.p_mem_nonZeroDivisors",
            "lemma exists_reduction_mod_p",
            "P.map (Ideal.Quotient.mk (span {↑p, xi}))",
            "F y = 0 :=",
            "lemma p_pow_dvd_of_monic_mul",
            "p_mem_nonZeroDivisors",
        ],
        bdrplus: [
            "lemma injective_Amax_BPlus",
            "lemma BPlus.eq_zero_of_forall_pow_dvd",
            "p_pow_dvd_of_monic_mul ((monic_X_sub_C a).pow",
            "lemma BdRPlus.xi_pow_dvd_iff",
            "pow_dvd_iff (y := y)",
            "instance [FaithfulSMul R BPlus] : FaithfulSMul R BdRPlus",
            "lemma BdRPlus.prime_xi",
            "instance : IsDomain BdRPlus",
            "instance : IsDiscreteValuationRing BdRPlus",
            "instance : IsDomain BPlus",
        ],
        bdr: [
            "lemma exists_Ainf_eq_of_contraction",
            "pow_dvd_of_map (x := u * frobEnd c)",
            "thetaBPlus_eq_zero_iff",
            "injective_Amax_BPlus",
            "mem_span_pow_of_p_pow_dvd",
        ],
        peer: [
            "The monic multiplication lemma Amax.p_pow_dvd_of_monic_mul",
            "do NOT assume S/I is a field or domain",
            "intersection_{n>=0} (xi-pa)^n B = {0}",
            "coordinate kernels are exactly its power ideals",
            "No native replacement or proof retirement",
        ],
    }
    count = 0
    for text, items in expected.items():
        for item in items:
            assert item in text, item
            count += 1
    return count


def trim(poly: list[int]) -> list[int]:
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def mul(f: list[int], g: list[int], modulus: int) -> list[int]:
    if not f or not g:
        return []
    h = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            h[i + j] = (h[i + j] + x * y) % modulus
    return trim(h)


def monic_linear_power(a: int, degree: int, modulus: int) -> list[int]:
    f = [1]
    for _ in range(degree):
        f = mul(f, [(-a) % modulus, 1], modulus)
    return f


def divisible_coeffwise(f: list[int], d: int) -> bool:
    return all(x % d == 0 for x in f)


def monic_reflection_checks() -> tuple[int, int]:
    reflection = 0
    regularity = 0
    for p, exponent in ((2, 3), (2, 4), (3, 2), (3, 3)):
        modulus = p**exponent
        for a in range(modulus):
            for degree in range(1, 4):
                f = monic_linear_power(a, degree, modulus)
                for coeffs in itertools.product(range(modulus), repeat=3):
                    g = trim(list(coeffs))
                    product = mul(f, g, modulus)
                    for k in range(1, exponent + 1):
                        if divisible_coeffwise(product, p**k):
                            assert divisible_coeffwise(g, p**k)
                        reflection += 1
                    if not product:
                        assert not g
                    regularity += 1

    # A nonmonic factor over a non-domain does not reflect divisibility or regularity.
    assert mul([2], [2], 4) == []
    assert not divisible_coeffwise([2], 4)
    return reflection, regularity


def series_mul(a: tuple[int, ...], b: tuple[int, ...], p: int) -> tuple[int, ...]:
    n = len(a)
    out = [0] * n
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j < n:
                out[i + j] = (out[i + j] + x * y) % p
    return tuple(out)


def inverse_series(a: tuple[int, ...], p: int) -> tuple[int, ...]:
    assert a[0] % p
    n = len(a)
    b = [0] * n
    b[0] = pow(a[0], -1, p)
    for k in range(1, n):
        b[k] = (-b[0] * sum(a[i] * b[k - i] for i in range(1, k + 1))) % p
    return tuple(b)


def completion_checks() -> tuple[int, int, int]:
    filtration = factorization = inverses = 0
    for p, n in ((2, 7), (3, 5), (5, 4)):
        one = (1,) + (0,) * (n - 1)
        for x in itertools.product(range(p), repeat=n):
            if x == (0,) * n:
                continue
            order = next(i for i, value in enumerate(x) if value)
            unit = x[order:] + (0,) * order
            assert unit[0] != 0
            rebuilt = (0,) * order + unit[: n - order]
            assert rebuilt == x
            factorization += 1
            inv = inverse_series(unit, p)
            assert series_mul(unit, inv, p) == one
            inverses += 1
            for power in range(n + 1):
                in_power = all(value == 0 for value in x[:power])
                if in_power:
                    quotient = x[power:] + (0,) * power
                    assert (0,) * power + quotient[: n - power] == x
                filtration += 1

    # Regularity really is necessary: 2 is nonzero but killed by t=2 in Z/4Z.
    assert 2 != 0 and (2 * 2) % 4 == 0
    return filtration, factorization, inverses


def main() -> None:
    amax, bdrplus, bdr, peer = authenticate()
    anchor_count = anchors(amax, bdrplus, bdr, peer)
    reflection, regularity = monic_reflection_checks()
    filtration, factors, inverses = completion_checks()
    print("RUN161 PASS")
    print(f"authenticated_files=4 anchors={anchor_count}")
    print(f"monic_p_power_reflection_checks={reflection}")
    print(f"monic_regularity_checks={regularity}")
    print(f"completion_filtration_checks={filtration}")
    print(f"series_factorizations={factors} geometric_inverses={inverses}")
    print("negative_control=Z/4Z,t=2 nonregular obstruction")
    print("scope=source/finite algebra only; no Lean/period-ring/RH proof")


if __name__ == "__main__":
    main()
