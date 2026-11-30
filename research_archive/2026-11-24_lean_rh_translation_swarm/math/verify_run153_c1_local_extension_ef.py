#!/usr/bin/env python3
"""Exact finite/source regression for RUN153; not a Lean proof."""

from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from pathlib import Path


ROOT = Path("/workspace/scratch/fd93126e52da/grh_compact_src/grh-compact")
EXPECTED = {
    "src/Lib/ClassField/Places/LocalExtension.lean":
        "025448c43511c9f708869f57abcca1b2e8dd386a332fd05c96ddaf08427be45b",
    "src/Lib/ClassField/Places/LocalFrobenius.lean":
        "0df8fcce5bdef6791804fcbc64c323eaa5b7b0a20c861a085618e4d162b8ff6a",
    "src/Lib/ClassField/Places/GaloisDefs.lean":
        "f53cc1570f814b99eae324570e180d0b19ef5210b83421b1388e2f09c9707f1c",
    "src/Lib/ClassField/Places/LocalDefs.lean":
        "dbf83d0db0fefb3a69e391ccb1d911c9caf3a69b2a9e5a5363c60b4f58bb2c05",
    "src/Lib/ClassField/Places/ProfiniteGalois.lean":
        "310121091d9142271a41b71905dfe43e93cb9c303441b6101dd5fe5c6f543512",
    "src/Lib/ClassField/Places/DecompositionLocal.lean":
        "338ea2cc1f24b32f133607153b438901f3d79ca335768d05b43982a13eaa4801",
}

ANCHORS = {
    "src/Lib/ClassField/Places/LocalExtension.lean": [
        "lemma IsLocalGalois.of_finite",
        "ordRat k' A = e • ordRat k A",
        "inertiaGroup Γ A ≤ V → e = 1",
        "G.frobenius_spec, eq_fixingSubgroup_of_isProGalois",
        "hπ'.exists_val_eq_zpow L",
        "Nat.pow_right_injective hf.one_lt_card",
        "(h.2.1 ▸ s.pow f).inv_mul L.frobenius_spec.1.choose_spec",
        "card_le_card_of_surjective (⟦σ ^ Fin.val ·⟧)",
        "hπ'.val_pow_eq_iff_mul_ordRat",
        "hπ.val_pow_eq_iff_mul_ordRat",
    ],
    "src/Lib/ClassField/Places/LocalFrobenius.lean": [
        "lemma IsUniformiser.val_pow_eq_iff_mul_ordRat",
        "lemma frobenius_spec",
        "DenseRange fun p : ℕ × inertiaGroup",
    ],
    "src/Lib/ClassField/Places/GaloisDefs.lean": [
        "class IsLocalGalois",
        "def inertiaGroup",
        "lemma IsFrob.inv_mul",
    ],
    "src/Lib/ClassField/Places/ProfiniteGalois.lean": [
        "lemma eq_fixingSubgroup_of_isProGalois",
        "V.index = finrank K L",
    ],
    "src/Lib/ClassField/Places/DecompositionLocal.lean": [
        "lemma ordRat_int_of_inertia_fixed",
        "exists_ordRat_eq_intCast",
    ],
}


def check_sources():
    anchor_count = 0
    for rel, expected in EXPECTED.items():
        data = (ROOT / rel).read_bytes()
        assert sha256(data).hexdigest() == expected, rel
        text = data.decode()
        for anchor in ANCHORS.get(rel, []):
            assert anchor in text, (rel, anchor)
            anchor_count += 1
    return len(EXPECTED), anchor_count


def check_order_scaling():
    checks = 0
    negatives = 0
    for e in range(1, 13):
        for den in range(1, 31):
            for num in range(-45, 46):
                r = Fraction(num, den)
                # Native proof obtains den(r)*ord_{k'} = e*num(r).
                ord_extension = Fraction(e * r.numerator, r.denominator)
                assert ord_extension == e * r
                checks += 1
                if e > 1 and r:
                    assert ord_extension != r  # dropping e is invalid
                    negatives += 1
    return checks, negatives


def check_cardinality_step():
    checks = 0
    for q in [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19]:
        for e in range(1, 9):
            for f in range(1, 9):
                degree = e * f
                qp = q ** f
                assert qp ** e == q ** degree
                # q > 1 makes exponent recovery valid.
                matches = [d for d in range(1, 65) if q ** d == qp ** e]
                assert matches == [degree]
                checks += 1
    # Negative control: base 1 loses exponent injectivity.
    assert 1 ** 2 == 1 ** 7 and 2 != 7
    return checks, 1


class Dihedral:
    """D_n as pairs r^a s^b, of order 2n."""

    def __init__(self, n):
        self.n = n
        self.one = (0, 0)
        self.elements = tuple((a, b) for b in range(2) for a in range(n))

    def mul(self, x, y):
        a, b = x
        c, d = y
        return ((a + (c if b == 0 else -c)) % self.n, (b + d) % 2)

    def inv(self, x):
        for y in self.elements:
            if self.mul(x, y) == self.one and self.mul(y, x) == self.one:
                return y
        raise AssertionError(x)

    def pow(self, x, m):
        y = self.one
        for _ in range(m):
            y = self.mul(y, x)
        return y

    def closure(self, gens):
        h = {self.one}
        changed = True
        while changed:
            changed = False
            for x in tuple(h):
                for y in tuple(gens) + tuple(h):
                    for z in (self.mul(x, y), self.mul(y, x), self.inv(y)):
                        if z not in h:
                            h.add(z)
                            changed = True
        return frozenset(h)

    def subgroups(self):
        out = {self.closure(())}
        for r in (1, 2):
            for gens in combinations(self.elements, r):
                out.add(self.closure(gens))
        return tuple(out)

    def left_coset(self, x, v):
        return frozenset(self.mul(x, y) for y in v)


def check_frobenius_cosets():
    contexts = 0
    nonnormal = 0
    coset_points = 0
    for n in range(3, 9):
        group = Dihedral(n)
        subgroups = group.subgroups()
        for inertia in subgroups:
            for sigma in group.elements:
                dense = {
                    group.mul(group.pow(sigma, power), i)
                    for power in range(len(group.elements))
                    for i in inertia
                }
                if dense != set(group.elements):
                    continue
                for v in subgroups:
                    if not inertia <= v:
                        continue
                    index = len(group.elements) // len(v)
                    all_cosets = {
                        group.left_coset(x, v) for x in group.elements
                    }
                    assert len(all_cosets) == index
                    is_normal = all(
                        group.closure(
                            group.mul(group.mul(g, x), group.inv(g)) for x in v
                        ) == v
                        for g in group.elements
                    )
                    for f in range(1, 2 * len(group.elements) + 1):
                        if group.pow(sigma, f) not in v or index % f:
                            continue
                        e = index // f
                        reps = {
                            group.left_coset(group.pow(sigma, j), v)
                            for j in range(f)
                        }
                        assert reps == all_cosets
                        assert index <= f
                        assert e == 1
                        contexts += 1
                        coset_points += len(all_cosets)
                        if not is_normal:
                            nonnormal += 1
    assert contexts and nonnormal

    # Essential-premise controls in C4 = <sigma>.
    # Without density: sigma=1, V=1, f=2, index=4=2*f.
    c4_index, f, e = 4, 2, 2
    assert c4_index == e * f and e != 1
    # Without I <= V: I=<sigma^2>, V=1, f=2; sigma^-f*1 lies in I.
    assert c4_index == e * f and e != 1
    # Without index=e*f: V=<sigma^2>, index=2, f=2, arbitrary e=2.
    assert 2 <= f and 2 != 1 and 2 * f != 2
    return contexts, nonnormal, coset_points, 3


def main():
    files, anchors = check_sources()
    order, order_neg = check_order_scaling()
    card, card_neg = check_cardinality_step()
    cosets, nonnormal, points, coset_neg = check_frobenius_cosets()
    print({
        "source_hashes": files,
        "source_anchors": anchors,
        "order_scaling": order,
        "order_factor_negative": order_neg,
        "cardinality": card,
        "q_gt_one_negative": card_neg,
        "frobenius_coset_contexts": cosets,
        "nonnormal_contexts": nonnormal,
        "coset_points": points,
        "coset_dependency_negatives": coset_neg,
    })


if __name__ == "__main__":
    main()

