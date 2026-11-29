#!/usr/bin/env python3
"""Exact finite-model and source-anchor checks for RUN138.

This is not a Lean proof.  It checks the two finite-module identities used by
the proposed direct Fitting-duality proof and verifies that the pinned compact
source has the exact existing Lean interfaces cited by the checkpoint.
"""

from __future__ import annotations

from hashlib import sha1
from itertools import product
from pathlib import Path
import random


ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "grh_compact_src" / "grh-compact" / "src"
FITTING = SRC / "Lib/General/Algebra/FittingDuality.lean"
RIBET = SRC / "New/Selmer/RibetFirstOrder.lean"


def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    return sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def source_checks() -> None:
    assert git_blob_sha(FITTING) == "50c522f409cc0214163df1d26b77aede4aa8100a"
    assert git_blob_sha(RIBET) == "a05cb18d1ee62520f104d41361099db4b23cbe1f"
    f = FITTING.read_text()
    r = RIBET.read_text()
    for anchor in (
        "lemma relLength_comap",
        "lemma relLength_mono",
        "lemma length_quot_span_eq_addVal",
        "lemma addVal_prod",
        "lemma fittingIdeal.triangle",
        "def formsMod",
        "lemma fittingIdeal.exists_cost_le_relLength [IsNoetherianRing R]",
    ):
        assert anchor in f, anchor
    # The exact downstream block has two, and only two, invocations.
    assert r.count("exists_cost_le_relLength z hp") == 2
    assert "have ⟨e, K, l, v₁, hL, D₁⟩ := exists_cost_le_relLength z hp hN (.pi L ⊥)" in r
    assert "have ⟨f, M, k, v₄, hC, D⟩ := exists_cost_le_relLength z hp (l' <| l <| hN ·)" in r
    # The already-proved determinant transport is independent of Noetherianity.
    triangle = f[f.index("lemma fittingIdeal.triangle") : f.index("variable {O R G n ι")]
    assert "IsNoetherian" not in triangle


def add(x: tuple[int, ...], y: tuple[int, ...], q: int) -> tuple[int, ...]:
    return tuple((a + b) % q for a, b in zip(x, y))


def smul(k: int, x: tuple[int, ...], q: int) -> tuple[int, ...]:
    return tuple((k * a) % q for a in x)


def all_submodules(q: int, n: int):
    ambient = tuple(product(range(q), repeat=n))
    zero = (0,) * n
    seen = {frozenset((zero,))}
    todo = list(seen)
    while todo:
        h = todo.pop()
        for g in ambient:
            if g in h:
                continue
            k = frozenset(add(x, smul(a, g, q), q) for x in h for a in range(q))
            if k not in seen:
                seen.add(k)
                todo.append(k)
    return ambient, tuple(seen)


def ann(ambient, h, q: int):
    return frozenset(
        x for x in ambient if all(sum(a * b for a, b in zip(x, y)) % q == 0 for y in h)
    )


def mat_apply(mat, x, q: int):
    return tuple(sum(a * b for a, b in zip(row, x)) % q for row in mat)


def check_case(q, ambient, submodules, l, v, mat) -> None:
    # D is the module of forms killing L.  T is evaluation on the selected z-family.
    d = ann(ambient, l, q)
    z = frozenset(mat_apply(mat, x, q) for x in d)
    h = frozenset(x for x in d if mat_apply(mat, x, q) in v)
    m = ann(ambient, h, q)
    zcapv = z & v
    assert l <= m
    assert h <= ann(ambient, m, q)
    # First-isomorphism/image-intersection bridge.
    assert len(d) // len(h) == len(z) // len(zcapv)
    # Perfect finite pairing.  Equality is stronger than the inequality needed in Lean.
    assert len(m) // len(l) == len(d) // len(h)
    assert ann(ambient, m, q) == h


def finite_duality_regression() -> tuple[int, int]:
    cases = 0
    maps = 0
    for q in (2, 3, 4):
        ambient, subs = all_submodules(q, 2)
        matrices = tuple(product(tuple(product(range(q), repeat=2)), repeat=2))
        for mat in matrices:
            maps += 1
            for l in subs:
                for v in subs:
                    check_case(q, ambient, subs, l, v, mat)
                    cases += 1

    # q=8 has 37 submodules and 4096 matrices; use a fixed, reproducible sample.
    q = 8
    ambient, subs = all_submodules(q, 2)
    rng = random.Random(20261129)
    matrices = [tuple(tuple(rng.randrange(q) for _ in range(2)) for _ in range(2)) for _ in range(128)]
    for mat in matrices:
        maps += 1
        for l in subs:
            for v in subs:
                check_case(q, ambient, subs, l, v, mat)
                cases += 1
    return maps, cases


def main() -> None:
    source_checks()
    maps, cases = finite_duality_regression()
    print("RUN138_SOURCE_ANCHORS_OK")
    print(f"RUN138_DUALITY_OK maps={maps} cases={cases}")
    print("RUN138_STATUS=finite-model-pass; lean-not-run")


if __name__ == "__main__":
    main()
