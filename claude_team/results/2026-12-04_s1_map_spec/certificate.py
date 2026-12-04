#!/usr/bin/env python3
"""Certificate for s1.map_spec (P1.1). Exits non-zero on failure and prints what it proved.

MAP_SPEC.md states the RESEARCH_STATE §5 charged map as a finite graded constraint system. This certificate rebuilds,
with exact rational arithmetic and only cathedral_engine operators (no stand-ins), every finite object the linear
part of that system depends on, and classifies the linear solution spaces of the source factor.

Part A — the hidden carrier H8, rebuilt from the engine (geometry.icosahedron, ih_symmetries, histories.M_matrix):
  A1  P3, P5 are symmetric idempotents of rank 4 with P3 P5 = 0 and P3 + P5 = Ph (rank 8).
  A2  all 120 face permutations of I_h commute with P3 and with P5.
  A3  on im P3 and on im P5 the A5 character, class by class, is the engine's derived chi_4 = (4, 0, 1, -1, -1).
  A4  central inversion C acts on H8 as -P3 + P5; hence hidden parity R = P3 - P5 = -C on H8.
  A5  Ph M^T M Ph = 2 Ph, so U_h = M Ph / sqrt2 is an isometry of H8 onto im P8 (64-history side; H3, H5 have rank 4).
Part B — graded invariant theory of the source factor (the linear constraints C1 + C3 of MAP_SPEC.md):
  B1  for every bidegree (p, q), p + q <= 4, and every A5 irrep W, the multiplicity m_W(p, q) of W in the polynomial
      functions of bidegree (p, q) in (y, ybar), y in H8, split by inversion parity; exact character formula with
      power sums tr(g^k | H8) from the engine's face permutations and Newton's identities; every multiplicity is
      asserted to be a non-negative integer.
  B2  independent method: exact rational nullspaces (python-flint fmpq_mat) of the stacked equations
      rho(a) - 1, rho(b) - 1 (a, b generate A5) and rho(C) -+ 1 on Sym^p H8 (x) Sym^q H8, for all (p, q) with
      p + q <= 3 and for (2, 2). The invariant dimensions and their inversion splits equal B1's.
  B3  regressions against the archive: m_1(1,0) = 0 (Q53 certificate B1: no A5-invariant vector in H8);
      m_1(1,1) = 4 split 2 even + 2 odd (Q53 Theorem B: span{P3, P5} and span{K0, K0^T}); m_4(1,0) = 2 (two
      intertwiners H8 -> 4, RESEARCH_STATE §5 'symmetry alone leaves at least two intertwiners').
Part C — charge-matched classification (the lemma of RESULT.md):
  C1  v61 route (A5 acts trivially on v61 matter, Q53 Theorem A): the source factor of a join term whose matter
      operator has U(1) charge -2(p - q) must be A5-invariant. Minimal bidegree and dimension for each source charge:
      charge 0 -> (1,1), 4; charge +-2 -> (1,0) EMPTY, first nonempty (2,1)/(1,2), dimension 6;
      charge +-4 -> (2,0)/(0,2), dimension 3; charge +-6 -> (3,0)/(0,3), dimension 4; charge +-8 -> (4,0)/(0,4),
      dimension 11.
  C2  Hopf route (A5 acts on the target): Hom_A5(bidegree (p,q), 4) for the Q60 charge typing
      (+2 <- b, -2 <- bbar, +4 <- b b, -4 <- bbar bbar): dimensions 2, 2, 3, 3. CONDITIONAL on the eigenvalue-15
      target of each Q55 sheet being the A5 irrep 4, which this certificate does not rebuild.
"""
from __future__ import annotations

import itertools
import sys
import time
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO))

from cathedral_engine import geometry, histories  # noqa: E402
from cathedral_engine.fields import Q5  # noqa: E402

try:
    import flint  # exact rational linear algebra for Part B2
except Exception:  # pragma: no cover
    flint = None

F0, F1 = Fraction(0), Fraction(1)
FAILED: list[str] = []


def check(cond: bool, label: str) -> None:
    print(("  ok   " if cond else "  FAIL ") + label)
    if not cond:
        FAILED.append(label)


# ---------------------------------------------------------------------------------------------- exact helpers
def matmul(A, B):
    Bt = list(zip(*B))
    return [[sum((a * b for a, b in zip(r, c)), F0) for c in Bt] for r in A]


def rank_fraction(A) -> int:
    M = [list(r) for r in A]
    rk, rows, cols = 0, len(M), len(M[0]) if M else 0
    for c in range(cols):
        piv = next((r for r in range(rk, rows) if M[r][c] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        for r in range(rows):
            if r != rk and M[r][c] != 0:
                f = M[r][c] / pv
                M[r] = [x - f * y for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


def column_basis(P):
    """Indices of a maximal set of linearly independent columns of P (greedy, exact)."""
    cols, chosen = list(zip(*P)), []
    for j, col in enumerate(cols):
        trial = [cols[k] for k in chosen] + [col]
        if rank_fraction(trial) == len(trial):
            chosen.append(j)
    return chosen


# ---------------------------------------------------------------------------------------------- Part A
def part_a():
    print("Part A — hidden carrier H8 rebuilt from cathedral_engine")
    ico = geometry.icosahedron()
    Fs, P3, P5, Ph = ico["faces"], ico["P3"], ico["P5"], ico["Ph"]
    n = len(Fs)
    check(n == 20, "20 icosahedron faces")
    I20 = [[F1 if i == j else F0 for j in range(n)] for i in range(n)]
    for name, P, r in (("P3", P3, 4), ("P5", P5, 4), ("Ph", Ph, 8)):
        check(all(P[i][j] == P[j][i] for i in range(n) for j in range(n)), f"A1 {name} symmetric")
        check(matmul(P, P) == P, f"A1 {name} idempotent")
        check(rank_fraction(P) == r, f"A1 rank {name} = {r}")
    check(all(x == 0 for row in matmul(P3, P5) for x in row), "A1 P3 P5 = 0")
    check(all(P3[i][j] + P5[i][j] == Ph[i][j] for i in range(n) for j in range(n)), "A1 P3 + P5 = Ph")

    fidx = {frozenset(f): i for i, f in enumerate(Fs)}
    syms = geometry.ih_symmetries()
    perms = []  # (face permutation pi with pi[i] = image of face i, matrix R, det sign)
    for g, R, s in syms:
        pi = tuple(fidx[frozenset(g[v] for v in Fs[i])] for i in range(n))
        perms.append((pi, R, s))
    check(len(perms) == 120 and len({p for p, _, _ in perms}) == 120, "A2 120 distinct face permutations of I_h")

    def commutes(pi, P):  # Pi P Pi^T = P  <=>  P[pi i][pi j] = P[i][j]
        return all(P[pi[i]][pi[j]] == P[i][j] for i in range(n) for j in range(n))
    check(all(commutes(pi, P3) and commutes(pi, P5) for pi, _, _ in perms), "A2 every I_h face permutation commutes with P3 and P5")

    ct = geometry.a5_character_table()
    ok3 = ok5 = True
    for pi, R, s in perms:
        if s < 0:
            continue
        c = geometry.a5_class_of(R)
        chi4 = ct["table"][c]["4"]
        t3 = sum((P3[i][pi[i]] for i in range(n)), F0)
        t5 = sum((P5[i][pi[i]] for i in range(n)), F0)
        ok3 &= Q5(t3) == chi4
        ok5 &= Q5(t5) == chi4
    check(ok3 and ok5, "A3 A5 character on im P3 and on im P5 = chi_4 = (4, 0, 1, -1, -1), all 60 rotations")

    minus_id = tuple(tuple(Q5(-1) if r == c else Q5(0) for c in range(3)) for r in range(3))
    inv = [pi for pi, R, s in perms if s < 0 and all(R[r][c] == minus_id[r][c] for r in range(3) for c in range(3))]
    check(len(inv) == 1, "A4 central inversion found (matrix -1)")
    piC = inv[0]
    # (Pi_C P)[pi_C i][j] = P[i][j]; check Pi_C P3 = -P3 and Pi_C P5 = P5
    check(all(P3[i][j] == -P3[piC[i]][j] for i in range(n) for j in range(n)), "A4 C P3 = -P3 (4_3 inversion-odd)")
    check(all(P5[i][j] == P5[piC[i]][j] for i in range(n) for j in range(n)), "A4 C P5 = +P5 (4_5 inversion-even)")

    Mm = histories.M_matrix()
    Mf = [[Fraction(int(x)) for x in row] for row in Mm]
    MtM = matmul([list(r) for r in zip(*Mf)], Mf)
    lhs = matmul(matmul(Ph, MtM), Ph)
    check(all(lhs[i][j] == 2 * Ph[i][j] for i in range(n) for j in range(n)), "A5 Ph M^T M Ph = 2 Ph (U_h isometric on H8)")
    cp = histories.carrier_projectors()
    check(rank_fraction(cp["H3"]) == 4 and rank_fraction(cp["H5"]) == 4 and rank_fraction(cp["P8"]) == 8,
          "A5 64-history carriers H3, H5, P8 have ranks 4, 4, 8")
    return Ph, perms, piC


# ---------------------------------------------------------------------------------------------- Part B1
def compose(p, q):  # (p o q)[i] = p[q[i]]
    return tuple(p[q[i]] for i in range(len(q)))


def power(p, k):
    out = tuple(range(len(p)))
    for _ in range(k):
        out = compose(p, out)
    return out


def part_b1(Ph, perms, piC, D=4):
    print("Part B1 — exact characters of bidegree-(p,q) source functions on H8 (Newton's identities)")
    n = len(Ph)

    def trH8(pi):  # tr(Pi Ph) = sum_i Ph[i][pi i]
        return sum((Ph[i][pi[i]] for i in range(n)), F0)

    def h_list(pi):
        pk = [None] + [trH8(power(pi, k)) for k in range(1, D + 1)]
        h = [F1]
        for m in range(1, D + 1):
            h.append(sum((pk[k] * h[m - k] for k in range(1, m + 1)), F0) / m)
        return h

    ct = geometry.a5_character_table()
    irreps = ct["irreps"]
    proper = [(pi, R) for pi, R, s in perms if s > 0]
    hs = {}
    for pi, R in proper:
        hs[pi] = (geometry.a5_class_of(R), h_list(pi), h_list(compose(pi, piC)))
    check(all(Q5(v[1][1]) == ct["table"][v[0]]["4"] * 2 for v in hs.values()), "B1 tr(g | H8) = 2 chi_4(g) for all 60 rotations")
    mult = {}
    bidegrees = [(p, q) for d in range(0, D + 1) for p in range(d, -1, -1) for q in [d - p]]
    for p, q in bidegrees:
        for W in irreps:
            tot, ev, od = Q5(0), Q5(0), Q5(0)
            for c, h, hC in hs.values():
                chiW = ct["table"][c][W]
                a, b = h[p] * h[q], hC[p] * hC[q]
                tot += chiW * a
                ev += chiW * (a + b)
                od += chiW * (a - b)
            tot, ev, od = tot / 60, ev / 120, od / 120
            ok = all(x.b == 0 and x.a.denominator == 1 and x.a >= 0 for x in (tot, ev, od)) and ev + od == tot
            if not ok:
                check(False, f"B1 multiplicity of {W} in ({p},{q}) is a non-negative integer: {tot}, {ev}, {od}")
            mult[(p, q, W)] = (int(tot.a), int(ev.a), int(od.a))
    check(True, f"B1 {len(mult)} multiplicities m_W(p,q) (p+q <= {D}, W in {irreps}) are non-negative integers, "
                "even + odd = total")
    dims_ok = all(sum(mult[(p, q, W)][0] * {"1": 1, "3": 3, "3'": 3, "4": 4, "5": 5}[W] for W in irreps)
                  == _sym_dim(8, p) * _sym_dim(8, q) for p, q in bidegrees)
    check(dims_ok, "B1 sum_W m_W(p,q) dim W = dim Sym^p(8) dim Sym^q(8) for every bidegree")
    return mult, bidegrees, irreps


def _sym_dim(n, p):
    from math import comb
    return comb(n + p - 1, p)


# ---------------------------------------------------------------------------------------------- Part B2
def rho8(Ph, pi, basis_idx):
    """8x8 rational matrix of the face permutation on H8 = im Ph in the column basis Ph[:, basis_idx]."""
    n = len(Ph)
    B = [[Ph[i][j] for j in basis_idx] for i in range(n)]
    Bt = [list(r) for r in zip(*B)]
    G = matmul(Bt, B)
    Ginv = _inverse(G)
    PiB = [[B[pi.index(i)][k] for k in range(len(basis_idx))] for i in range(n)]  # (Pi B)[pi j] = B[j]
    return matmul(matmul(Ginv, Bt), PiB)


def _inverse(A):
    m = len(A)
    M = [list(r) + [F1 if i == j else F0 for j in range(m)] for i, r in enumerate(A)]
    for c in range(m):
        piv = next(r for r in range(c, m) if M[r][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(m):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [r[m:] for r in M]


def sym_power_matrix(rho, p):
    """Matrix of Sym^p(rho) on monomials e_{i1}...e_{ip} (i1 <= ... <= ip)."""
    m = len(rho)
    mons = list(itertools.combinations_with_replacement(range(m), p))
    pos = {mo: k for k, mo in enumerate(mons)}
    out = [[F0] * len(mons) for _ in mons]
    for col, mo in enumerate(mons):
        poly = {(): F1}
        for i in mo:
            new = {}
            for key, coef in poly.items():
                for k in range(m):
                    a = rho[k][i]
                    if a != 0:
                        nk = tuple(sorted(key + (k,)))
                        new[nk] = new.get(nk, F0) + coef * a
            poly = new
        for key, coef in poly.items():
            if coef != 0:
                out[pos[key]][col] = coef
    return out


def kron(A, B):
    return [[a * b for a in ra for b in rb] for ra in A for rb in B]


def invariant_dim(mats_minus, extra=None):
    """dim of the common kernel of the stacked matrices (exact, python-flint)."""
    rows = [r for M in mats_minus for r in M]
    if extra:
        rows += [r for M in extra for r in M]
    ncols = len(rows[0])
    A = flint.fmpq_mat(len(rows), ncols, [flint.fmpq(x.numerator, x.denominator) for r in rows for x in r])
    return ncols - A.rref()[1]


def part_b2(Ph, perms, piC, mult):
    print("Part B2 — independent exact nullspace computation (python-flint fmpq_mat)")
    if flint is None:
        check(False, "B2 python-flint is required for the independent method")
        return
    basis_idx = column_basis(Ph)
    check(len(basis_idx) == 8, "B2 rational basis of H8 (8 columns of Ph)")
    proper = [pi for pi, R, s in perms if s > 0]
    ident = tuple(range(20))
    # two generators of A5: search the first pair whose closure has 60 elements
    gens = None
    for a, b in itertools.product(proper[1:], proper[1:]):
        grp, frontier = {ident}, [ident]
        while frontier:
            nxt = []
            for x in frontier:
                for g in (a, b):
                    y = compose(g, x)
                    if y not in grp:
                        grp.add(y)
                        nxt.append(y)
            frontier = nxt
        if len(grp) == 60:
            gens = (a, b)
            break
    check(gens is not None, "B2 two generators of the 60 rotations found by closure")
    ra, rb, rc = (rho8(Ph, g, basis_idx) for g in (gens[0], gens[1], piC))
    check(matmul(rc, rc) == [[F1 if i == j else F0 for j in range(8)] for i in range(8)], "B2 rho(C)^2 = 1")
    cases = [(1, 0), (0, 1), (2, 0), (1, 1), (3, 0), (2, 1), (1, 2), (0, 3), (2, 2)]
    for p, q in cases:
        t0 = time.time()
        K = []
        for r in (ra, rb, rc):
            Sp = sym_power_matrix(r, p) if p else [[F1]]
            Sq = sym_power_matrix(r, q) if q else [[F1]]
            K.append(kron(Sp, Sq))
        N = len(K[0])
        I = [[F1 if i == j else F0 for j in range(N)] for i in range(N)]
        sub = lambda A, s: [[A[i][j] - s * I[i][j] for j in range(N)] for i in range(N)]
        base = [sub(K[0], 1), sub(K[1], 1)]
        tot = invariant_dim(base)
        ev = invariant_dim(base, [sub(K[2], 1)])
        od = invariant_dim(base, [sub(K[2], -1)])
        want = mult[(p, q, "1")]
        check((tot, ev, od) == want,
              f"B2 ({p},{q}): A5-invariants {tot} = {ev} inversion-even + {od} inversion-odd; character formula "
              f"{want} ({N}-dim space, {time.time() - t0:.1f} s)")


# ---------------------------------------------------------------------------------------------- Part B3, C
def part_b3_c(mult, bidegrees, irreps):
    print("Part B3 — regressions against the archive")
    check(mult[(1, 0, "1")][0] == 0, "B3 no A5-invariant vector in H8 (Q53 certificate B1)")
    check(mult[(1, 1, "1")] == (4, 2, 2), "B3 neutral quadratic A5-invariant sources: 4 = 2 even (P3, P5) + 2 odd (K0, K0^T) (Q53 Thm B)")
    check(mult[(1, 0, "4")][0] == 2, "B3 Hom_A5(H8, 4) = 2: symmetry alone leaves two intertwiners (RESEARCH_STATE §5)")

    print("Part C1 — v61 route: A5-invariant source factor, by U(1) charge 2(p - q) of the source function")
    table = {}
    for p, q in bidegrees:
        table.setdefault(2 * (p - q), []).append((p + q, p, q, mult[(p, q, "1")]))
    for ch in sorted(table):
        rows = sorted(table[ch])
        txt = "; ".join(f"({p},{q}): {t[0]} [{t[1]} even, {t[2]} odd]" for _, p, q, t in rows)
        print(f"         charge {ch:+d}: {txt}")
    expected_first = {0: ((1, 1), 4), 2: ((2, 1), 6), -2: ((1, 2), 6), 4: ((2, 0), 3), -4: ((0, 2), 3),
                      6: ((3, 0), 4), -6: ((0, 3), 4), 8: ((4, 0), 11), -8: ((0, 4), 11)}
    for ch, ((p, q), d) in expected_first.items():
        nontriv = [(pp + qq, pp, qq) for _, pp, qq, t in sorted(table[ch]) if t[0] > 0 and pp + qq > 0]
        first = min(nontriv)
        check((first[1], first[2]) == (p, q) and mult[(p, q, "1")][0] == d,
              f"C1 charge {ch:+d}: first non-empty non-constant class ({p},{q}), dimension {d}")
    check(mult[(1, 0, "1")][0] == 0 and mult[(0, 1, "1")][0] == 0,
          "C1 charge +-2 at degree 1 is EMPTY: no A5-invariant source linear in y or ybar")
    print("Part C2 — Hopf route (CONDITIONAL on the Q55 eigenvalue-15 targets being the A5 irrep 4; not rebuilt here)")
    for label, (p, q) in (("+2 <- b", (1, 0)), ("-2 <- bbar", (0, 1)), ("+4 <- b b", (2, 0)), ("-4 <- bbar bbar", (0, 2))):
        print(f"         Hom_A5({label} : bidegree ({p},{q}), 4) = {mult[(p, q, '4')][0]} "
              f"[{mult[(p, q, '4')][1]} even, {mult[(p, q, '4')][2]} odd]")
    check([mult[(1, 0, "4")][0], mult[(0, 1, "4")][0], mult[(2, 0, "4")][0], mult[(0, 2, "4")][0]] == [2, 2, 3, 3],
          "C2 Hom_A5(., 4) dimensions for the Q60 charge typing: 2, 2, 3, 3")
    print("Full multiplicity table m_W(p,q) [total (even, odd)]:")
    for p, q in bidegrees:
        print(f"         ({p},{q}): " + "  ".join(f"{W}:{mult[(p, q, W)][0]}({mult[(p, q, W)][1]},{mult[(p, q, W)][2]})" for W in irreps))


def main() -> int:
    t0 = time.time()
    Ph, perms, piC = part_a()
    mult, bidegrees, irreps = part_b1(Ph, perms, piC)
    part_b2(Ph, perms, piC, mult)
    part_b3_c(mult, bidegrees, irreps)
    print(f"elapsed {time.time() - t0:.1f} s")
    if FAILED:
        print(f"FAILED: {len(FAILED)} check(s)")
        for f in FAILED:
            print("  - " + f)
        return 1
    print("PASS (executed): Parts A, B1, B2, B3, C1 exact; C2 printed as a conditional representation count")
    return 0


if __name__ == "__main__":
    sys.exit(main())
