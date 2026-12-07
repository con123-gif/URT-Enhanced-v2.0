#!/usr/bin/env python3
"""s2 · P2.3 · the c-slot, soft walls: the A5 orbital (Hecke) algebra on Walsh 2 and Walsh 4 names the soft 5-lines.

K_c = H + c·Abar_D (the Q chronology; Q = Q2/2 pulled through the dictionary D and A5-twirled), exactly as in
s2.gate_a_c_structure / s2.gate_a_dark_line_types. Everything is exact: int64 with an overflow guard, fractions,
the engine's Q(sqrt5).

  Part 1  Seidel conjugation. With s_P the icosahedron edge sign of the axis pair P = {i, j} (+1 iff the two "first"
          vertices of axes i and j are adjacent; exactly one of the two vertex pairings is an edge), the signed code
          action of A5 on Walsh 2 becomes, after S = diag(s_P), the plain permutation action on the 15 axis pairs.
          Walsh 4 (column 63^m paired with m) carries the identical 60 matrices (w63 is A5-invariant). The Walsh-2 part
          of every one of the 30 edge indicators is s_P chi_P / 4: the edge incidence factors through the 15 pairs.
  Part 2  The orbitals of A5 on the 15 pairs (= the 15 two-fold axes): exactly 6, valencies 1, 1, 1, 4, 4, 4, labelled
          exactly by the angle between the two-fold axes: I (0°), F+ and F- = F+ᵀ (90°, the same octahedral frame),
          A60, A36, A72. A36 + A72 = "share exactly one axis" (the triangular graph T(6)); A60 + F+ + F- = "disjoint".
          (1/60) Σ tr(π_g)² = 6, so the 6 orbital matrices are a basis of the commutant End_A5(W2) = End_A5(W4).
  Part 3  The axis-stabiliser frame. K = Stab(axis 0) (order 10) has 3 orbits of 5 on the pairs; on the 3-dim K-fixed
          space the orbitals act as the permutation representation of S3: F± = the two 3-cycles, A36, A72, A60 = twice
          the sums of two transpositions. On the 5-isotypic part (the standard representation of S3, the multiplicity
          space of 5) A36 = -2τ02, A72 = -2τ01, A60 = -2τ12 (three reflections, eigenvalues ±2), F+ + F- = -1 and
          F± have no real eigenline. Checked basis-free with the rational 5-isotypic projector e5 on W2.
          Lemma: a symmetric commutant element x0 I + x36 A36 + x72 A72 + x60 A60 + xF (F+ + F-) has the eigenlines of
          A60 on its 5-part iff x36 = x72 (A36 iff x72 = x60, A72 iff x36 = x60); all three equal = scalar on the 5-part.
  Part 4  Bridge orbit (D0): Abar_D0|W2 = (5/3)I + (1/15)(A36 + A72) + (1/5)A60 and
          Abar_D0|W4 = (4/3)I - (1/30)(A36 + A72) - (1/10)A60 (Seidel basis), with no 90° component. So Abar_D0
          commutes with the native orbital A60 on all of W2 and W4 and with none of A36, A72, F±: the soft lines are
          (16, 7/5) = W2·5 ∩ ker(A60 + 2), (16, 29/15) = W2·5 ∩ ker(A60 - 2), (16, 22/15) = W4·5 ∩ ker(A60 + 2),
          (16, 6/5) = W4·5 ∩ ker(A60 - 2).
  Part 5  A native source spans the 7/5 line: the vertex quadrupole (even vertex functions with zero sum, i.e. the
          axis functions f, Σ f = 0) carried to the codes through the edge incidence. Its Walsh-2 part
          v_f = Σ_P (f(i) + f(j)) s_P chi_P satisfies Abar_D0 v_f = (7/5) v_f, and the parity twist w63·v_f spans
          (16, 22/15). Checked for the 5 basis functions and for the two quadrupoles x² - y² and xy (Q(sqrt5)).
  Part 6  Class-wide (768 classes): every Abar_D|W2, |W4 lies in the commutant with equal F+ and F- coefficients; the
          single orbital that names the soft lines, by direct commutators (= the Lemma's criterion), has census
          W2: A60 264, A36 120, A72 120, none 240, scalar 24;  W4: A60 272, A36 96, A72 96, none 192, scalar 112.
          The bridge orbit is A60 on both blocks.
  Part 7  The four soft walls recomputed from the slopes: 40 (P3- meets 7/5), 24/7 and 120/17 (P3-/P3+ meet 29/15),
          120/7 (P3- meets 22/15); (16, 6/5) has no wall at c > 0. Each soft partner is now an A60 eigenline.

Run from this folder: python certificate.py   (exit 0 = every check passed)
Negative control:      python certificate.py --negative-control   (asserts that A36 names the soft lines; must exit 1)
"""
from __future__ import annotations

import contextlib
import io
import os
import pathlib
import runpy
import sys
import time
from collections import Counter
from fractions import Fraction as Fr

import numpy as np
import flint

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE.parent / "2026-12-04_s3_channel_resolved_susceptibility"))
import hidden8 as h8  # noqa: E402  (s3's exact hidden-8 construction, reused unmodified)
from cathedral_engine import geometry, histories  # noqa: E402
from cathedral_engine.fields import Q5  # noqa: E402

NEG = "--negative-control" in sys.argv
Q65 = "research_archive/2026-11-13_q65_horizon_conditioned_selection/Q65_HORIZON_SELECTION_CERTIFICATE.py"
T0 = time.time()
NCHK = 0


def check(cond, msg):
    global NCHK
    if not bool(cond):
        print("FAIL:", msg)
        sys.exit(1)
    NCHK += 1
    print("  ok", msg)


N = 64
BIG = 1 << 62
B = h8.build()
W = np.array(B["W"], dtype=np.int64)
Q2 = histories.Q2().astype(np.int64)
CP = [np.array(p) for p in histories.a5_on_codes()]
ACTS = histories.a5_axis_actions()
ROT = geometry.a5_rotations()
CLS = [geometry.a5_class_of(R) for g, R in ROT]
CT = geometry.a5_character_table()
classes = histories.a5_classes()
sel = histories.selected_orbit()
SEL = set(sel["classes"])
D0 = h8.D0
pc = np.array([bin(h).count("1") for h in range(N)])


def mul(Am, Bm):
    assert int(np.abs(Am).max()) * int(np.abs(Bm).max()) * Am.shape[1] < BIG, "int64 overflow guard"
    return Am @ Bm


def A240(D):
    """240·Abar_D exactly (int64), as in s2.gate_a_c_structure and s2.gate_a_dark_line_types."""
    idx = np.array(histories.dictionary_index(D))
    X = np.zeros((N, N), dtype=np.int64)
    X[np.ix_(idx, idx)] = Q2
    Y2 = 2 * np.eye(N, dtype=np.int64) - X
    Y = Y2.T @ Y2
    out = np.zeros((N, N), dtype=np.int64)
    for p in CP:
        out += Y[np.ix_(p, p)]
    return out


def rank(M):
    M = np.asarray(M, dtype=np.int64)
    return flint.fmpz_mat(M.shape[0], M.shape[1], [int(x) for x in M.flatten()]).rank()


def perm_mat(p):
    P = np.zeros((N, N), dtype=np.int64)
    P[np.arange(N), p] = 1
    return P


# ------------------------------------------------------------------------------------------------ Part 0
print("Part 0: provenance")
A0 = A240(D0)
check(D0 in SEL and len(SEL) == 8 and sel["is_one_q24_orbit"] and np.array_equal(A0, np.array(h8.abar240(D0), dtype=np.int64)),
      "D0 = (0,2,4,6,10,9) is in the Q64 selection (the bridge orbit, 8 classes); this twirl equals s3's hidden8.abar240")
check(len(CP) == 60 and len(ACTS) == 60, "60 code rotations (histories.a5_on_codes) and 60 signed axis actions")

# ------------------------------------------------------------------------------------------------ Part 1
print("Part 1: Seidel conjugation; Walsh 2 and Walsh 4 as the permutation module on the 15 axis pairs")
M2 = [m for m in range(N) if pc[m] == 2]
M4 = [63 ^ m for m in M2]                  # the Walsh-4 column paired with the complementary axis pair
W2, W4 = W[:, M2], W[:, M4]
PAIRS = [tuple(i for i in range(6) if m >> i & 1) for m in M2]
AP = geometry.antipodal_pairs()
ICO = geometry.icosahedron()
ADJ = ICO["vertex_adjacency"]
seid, ok_eq = [], True
for (i, j) in PAIRS:
    a, b = ADJ[AP[i][0]][AP[j][0]], ADJ[AP[i][0]][AP[j][1]]
    ok_eq &= (a + b == 1) and ADJ[AP[i][1]][AP[j][1]] == a and ADJ[AP[i][1]][AP[j][0]] == b
    seid.append(1 if a else -1)
check(ok_eq, "the six axes are equiangular: for every axis pair exactly two of the four vertex pairings are edges "
      "(30 = 15·2), and they carry the same sign s_P (the Seidel sign)")
S = np.diag(seid).astype(np.int64)
R2 = [W2.T @ perm_mat(p) @ W2 for p in CP]
R4 = [W4.T @ perm_mat(p) @ W4 for p in CP]
check(all(np.all(R % 64 == 0) for R in R2 + R4), "the compressed code rotations are integral (Walsh columns have norm² 64)")
R2 = [R // 64 for R in R2]
R4 = [R // 64 for R in R4]
U = [S @ R @ S for R in R2]
check(all(np.all(Uq >= 0) and np.all(Uq.sum(axis=0) == 1) and np.all(Uq.sum(axis=1) == 1) for Uq in U),
      "after S = diag(s_P) every signed Walsh-2 rotation is a 0/1 permutation matrix: Walsh 2 ≅ R[15 axis pairs]")
PERM = [np.argmax(Uq, axis=0) for Uq in U]          # PERM[g][P] = image of pair P
check(all(PERM[g][PAIRS.index(tuple(sorted((ACTS[g][0][PAIRS[q][0]], ACTS[g][0][PAIRS[q][1]]))))] == q
          for g in range(60) for q in range(15)),
      "that permutation is the inverse of the rotation's action on unordered axis pairs (histories.a5_axis_actions; "
      "the code matrices act on functions by pull-back), so the 60 matrices are the permutation group of A5 on pairs")
check(all(np.array_equal(a, b) for a, b in zip(R2, R4)),
      "Walsh 4 carries the identical 60 signed matrices (chi_{63^m} = w63·chi_m, and w63 is A5-invariant)")
# edge incidence: Walsh-2 part of each edge indicator
EDGES = [(u, v) for u in range(12) for v in range(u + 1, 12) if ADJ[u][v]]
ax_of = {v: (i, k) for i, pr in enumerate(AP) for k, v in enumerate(pr)}
ok_edge = len(EDGES) == 30
for (u, v) in EDGES:
    ind = np.array([int(u in histories.chosen(s) and v in histories.chosen(s)) for s in range(N)], dtype=np.int64)
    w2 = W2.T @ ind                          # = 64 · (Walsh-2 coefficients) ; expect 64·s_P/4 on its pair
    (i, _), (j, _) = ax_of[u], ax_of[v]
    q = PAIRS.index(tuple(sorted((i, j))))
    expect = np.zeros(15, dtype=np.int64)
    expect[q] = 16 * seid[q]
    ok_edge &= bool(np.array_equal(w2, expect))
check(ok_edge, "the Walsh-2 part of each of the 30 edge indicators is s_P chi_P / 4 on its own axis pair: the edge "
      "incidence factors through the 15 pairs, and in the basis e_P = s_P chi_P the code action is the plain one")

# ------------------------------------------------------------------------------------------------ Part 2
print("Part 2: the orbital (Hecke) algebra of A5 on the 15 axis pairs")
lab = -np.ones((15, 15), dtype=np.int64)
k = 0
for a in range(15):
    for b in range(15):
        if lab[a, b] < 0:
            for g in range(60):
                lab[PERM[g][a], PERM[g][b]] = k
            k += 1
ORB = [(lab == t).astype(np.int64) for t in range(k)]
check(k == 6, "A5 has exactly 6 orbitals on the 15 axis pairs (rank 6)")
V = geometry.vertices("icosahedron")


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


NRM = [cross(V[AP[i][0]], V[AP[j][0]]) for (i, j) in PAIRS]       # the two-fold axis normal to the plane of P
cos2 = []
for t in range(6):
    vals = {dot(NRM[a], NRM[b]) ** 2 / (dot(NRM[a], NRM[a]) * dot(NRM[b], NRM[b])) for a, b in np.argwhere(ORB[t])}
    assert len(vals) == 1
    cos2.append(vals.pop())
name = {}
for t in range(6):
    c = cos2[t]
    if c == Q5(1):
        name["I"] = t
    elif c == Q5(Fr(1, 4)):
        name["A60"] = t
    elif c == Q5(Fr(3, 8), Fr(1, 8)):
        name["A36"] = t
    elif c == Q5(Fr(3, 8), Fr(-1, 8)):
        name["A72"] = t
    elif c == Q5(0):
        name.setdefault("F", []).append(t)
check(set(name) == {"I", "A60", "A36", "A72", "F"} and len(name["F"]) == 2,
      "each orbital has one angle between its two-fold axes: cos² = 1 (I), 0 (two orbitals, 90°), 1/4 (60°), "
      "(3+√5)/8 (36°), (3-√5)/8 (72°) — exact in Q(√5)")
Fp, Fm = ORB[name["F"][0]], ORB[name["F"][1]]
I15, A60, A36, A72 = ORB[name["I"]], ORB[name["A60"]], ORB[name["A36"]], ORB[name["A72"]]
check(np.array_equal(I15, np.eye(15, dtype=np.int64)) and [int(X.sum(axis=1)[0]) for X in (Fp, Fm, A60, A36, A72)] == [1, 1, 4, 4, 4]
      and all(np.all(X.sum(axis=1) == X.sum(axis=1)[0]) for X in (Fp, Fm, A60, A36, A72)),
      "valencies: I 1, F+ 1, F- 1, A60 4, A36 4, A72 4")
check(np.array_equal(Fp.T, Fm) and not np.array_equal(Fp, Fm) and all(np.array_equal(X, X.T) for X in (A60, A36, A72)),
      "F- = F+ᵀ ≠ F+ (the two 90° orbitals are paired: the cyclic order of the three pairs in a frame); A60, A36, A72 "
      "are symmetric")
share = np.array([[int(len(set(PAIRS[a]) & set(PAIRS[b])) == 1) for b in range(15)] for a in range(15)])
disj = np.array([[int(len(set(PAIRS[a]) & set(PAIRS[b])) == 0) for b in range(15)] for a in range(15)])
check(np.array_equal(A36 + A72, share) and np.array_equal(A60 + Fp + Fm, disj),
      "A36 + A72 = 'share exactly one axis' (the triangular graph T(6), S6-invariant); A60 + F+ + F- = 'disjoint'")
Ug = [np.eye(15, dtype=np.int64)[:, PERM[g]] for g in range(60)]   # column P -> e_{g P}
check(all(np.array_equal(Ug[g] @ X, X @ Ug[g]) for g in range(60) for X in ORB),
      "every orbital matrix commutes with the 60 permutation matrices")
check(sum(int(np.trace(Ug[g])) ** 2 for g in range(60)) == 6 * 60,
      "(1/60) Σ_g tr(π_g)² = 6 = dim End_A5(R^15): the six orbital matrices (disjoint supports) are a basis of the "
      "commutant of A5 on Walsh 2 and on Walsh 4")
chi = {r: {c: CT["table"][c][r] for c in CT["classes"]} for r in ("1", "4", "5")}
check(all(chi[r][c].b == 0 for r in chi for c in chi[r]), "the characters of 1, 4, 5 are rational")
E = {r: sum(int(chi[r][CLS[g]].a) * Ug[g] for g in range(60)) for r in ("1", "4", "5")}   # (60/dim)·e_r
check(all(np.array_equal(E[r] @ E[r], (60 // int(r)) * E[r]) for r in E)
      and [int(np.trace(E[r])) * int(r) // 60 for r in ("1", "4", "5")] == [1, 4, 10]
      and np.array_equal(E["1"] + 4 * E["4"] + 5 * E["5"], 60 * np.eye(15, dtype=np.int64)),
      "rational isotypic idempotents e1, e4, e5 on R^15, of ranks 1, 4, 10: R^15 = 1 + 4 + 2·5")
E5 = E["5"]                                  # = 12 · e5

# ------------------------------------------------------------------------------------------------ Part 3
print("Part 3: the axis-stabiliser frame: the orbital algebra acts on the multiplicity space of 5 as S3")
Kg = [g for g in range(60) if ACTS[g][0][0] == 0]
check(len(Kg) == 10, "K = Stab(axis 0) has order 10 (D5)")
korb, seen = [], set()
for a in range(15):
    if a not in seen:
        o = sorted({int(PERM[g][a]) for g in Kg})
        seen |= set(o)
        korb.append(o)
check(sorted(len(o) for o in korb) == [5, 5, 5] and korb[0] == [q for q in range(15) if 0 in PAIRS[q]],
      "K has 3 orbits of 5 on the pairs: O0 = pairs through axis 0, and two 5-cycles O1, O2 on the other 5 axes")
uK = [np.isin(np.arange(15), o).astype(np.int64) for o in korb]


def kmat(X):
    M = np.zeros((3, 3), dtype=np.int64)
    for r in range(3):
        v = X @ uK[r]
        for s in range(3):
            vals = set(v[korb[s]].tolist())
            assert len(vals) == 1
            M[s, r] = vals.pop()
    return M


P3c = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
tau = {(0, 1): np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]]), (0, 2): np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]]),
       (1, 2): np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]])}
KM = {n: kmat(X) for n, X in (("F+", Fp), ("F-", Fm), ("A36", A36), ("A72", A72), ("A60", A60))}
check((np.array_equal(KM["F+"], P3c) and np.array_equal(KM["F-"], P3c @ P3c))
      or (np.array_equal(KM["F-"], P3c) and np.array_equal(KM["F+"], P3c @ P3c)),
      "on the K-fixed space (basis: the three K-orbit sums) F+ and F- are the two 3-cycles")
check(np.array_equal(KM["A36"], 2 * (tau[(0, 1)] + tau[(1, 2)])) and np.array_equal(KM["A72"], 2 * (tau[(0, 2)] + tau[(1, 2)]))
      and np.array_equal(KM["A60"], 2 * (tau[(0, 1)] + tau[(0, 2)])),
      "A36 = 2(τ01 + τ12), A72 = 2(τ02 + τ12), A60 = 2(τ01 + τ02): the orbital algebra acts on the K-fixed space as "
      "the permutation representation of S3")
check(np.array_equal(E5 @ (A36 + A72 + A60), 0 * E5) and np.array_equal(E5 @ (Fp + Fm), -E5),
      "on the 5-isotypic part (15×15, basis-free): A36 + A72 + A60 = 0 and F+ + F- = -1; with the S3 picture, "
      "A36 = -2τ02, A72 = -2τ01, A60 = -2τ12 on the multiplicity space")
check(all(np.array_equal(E5 @ (X @ X), 4 * E5) for X in (A36, A72, A60)) and np.array_equal(E5 @ (Fp @ Fp + Fp + I15), 0 * E5),
      "on the 5-part A36² = A72² = A60² = 4 (reflections times 2: eigenvalues ±2, each on one copy of 5) and "
      "F+² + F+ + 1 = 0 (a rotation by 120°: no real eigenline)")
comm = {(a, b): np.array_equal(E5 @ (X @ Y - Y @ X), 0 * E5)
        for a, X in (("A36", A36), ("A72", A72), ("A60", A60)) for b, Y in (("A36", A36), ("A72", A72), ("A60", A60))}
check(all(comm[(a, b)] == (a == b) for (a, b) in comm),
      "no two of A36, A72, A60 commute on the 5-part: they have three distinct pairs of eigenlines (the three mirror "
      "pairs of S3); these are the only orbital-named lines in the projective multiplicity line")
print("     Lemma: x36 A36 + x72 A72 + x60 A60 = -2(x36 τ02 + x72 τ01 + x60 τ12) on the 5-part; a sum of reflections "
      "has the mirror pair of τ12 iff x36 = x72 (cyclically), and is scalar iff all three are equal")

# ------------------------------------------------------------------------------------------------ Part 4
print("Part 4: the bridge orbit in the orbital basis")


def block_coeffs(A):
    """Seidel-basis compressions of 240·Abar on W2 and W4 (×64), and their orbital coefficients (Fractions)."""
    out = []
    for Wk in (W2, W4):
        C = S @ (Wk.T @ A @ Wk) @ S
        cf = {}
        for nm, X in (("I", I15), ("F+", Fp), ("F-", Fm), ("A60", A60), ("A36", A36), ("A72", A72)):
            vals = set(C[X == 1].tolist())
            if len(vals) != 1:
                return None
            cf[nm] = Fr(vals.pop(), 64 * 240)
        out.append((C, cf))
    return out


(C2, cf2), (C4, cf4) = block_coeffs(A0)
check(cf2 == {"I": Fr(5, 3), "F+": 0, "F-": 0, "A60": Fr(1, 5), "A36": Fr(1, 15), "A72": Fr(1, 15)},
      "Abar_D0|W2 = (5/3) I + (1/15)(A36 + A72) + (1/5) A60 in the Seidel basis (no 90° component)")
check(cf4 == {"I": Fr(4, 3), "F+": 0, "F-": 0, "A60": Fr(-1, 10), "A36": Fr(-1, 30), "A72": Fr(-1, 30)},
      "Abar_D0|W4 = (4/3) I - (1/30)(A36 + A72) - (1/10) A60 in the Seidel basis (no 90° component)")
names_comm = {}
for blk, C in (("W2", C2), ("W4", C4)):
    names_comm[blk] = {nm for nm, X in (("A36", A36), ("A72", A72), ("A60", A60), ("F+", Fp))
                       if np.array_equal(mul(C, X), mul(X, C))}
if NEG:
    check("A36" in names_comm["W2"], "NEGATIVE CONTROL: A36 names the soft W2 lines of Abar_D0 (false)")
check(names_comm == {"W2": {"A60"}, "W4": {"A60"}},
      "Abar_D0 commutes on all of W2 and on all of W4 with the native orbital A60, and with none of A36, A72, F+")
# eigenvalues of Abar on the A60 = ∓2 parts of the 5-isotypic subspace (exact, 15×15)
for blk, C, lm, lp in (("W2", C2, Fr(7, 5), Fr(29, 15)), ("W4", C4, Fr(22, 15), Fr(6, 5))):
    Pm = E5 @ (2 * I15 - A60)        # ∝ projector onto ker(A60 + 2) ∩ 5-part  (A60 = -2 there)
    Pp = E5 @ (2 * I15 + A60)        # ∝ projector onto ker(A60 - 2) ∩ 5-part
    check(rank(Pm) == 5 and rank(Pp) == 5
          and np.array_equal(Pm @ Pp, 0 * Pm),
          f"{blk}: the 5-isotypic part splits as ker(A60+2) ⊕ ker(A60-2), 5 + 5 (orthogonal)")
    check(np.array_equal(mul(C, Pm) * lm.denominator, Pm * (64 * 240 * lm.numerator)),
          f"{blk}: Abar_D0 = {lm} on ker(A60 + 2) ∩ 5-part")
    check(np.array_equal(mul(C, Pp) * lp.denominator, Pp * (64 * 240 * lp.numerator)),
          f"{blk}: Abar_D0 = {lp} on ker(A60 - 2) ∩ 5-part")
J1 = A36 + A72
Y = (J1 + 2 * I15) @ (J1 - 8 * I15)          # kills the T(6) eigenvalues -2 and 8: columns span ker(T(6) - 2)
check(rank(Y) == 5 and np.array_equal(mul(C2, Y) * 5, Y * (64 * 240 * 7)) and np.array_equal(E5 @ Y, 12 * Y),
      "on all of W2 (edge basis) the T(6)-eigenvalue-2 eigenspace (share-one-axis adjacency) is 5-dim, inside W2·5, and "
      "Abar_D0 = 7/5 on it: the line (16, 7/5) is exactly ker(T(6) - 2)")
print("     => soft lines on the bridge orbit: (16, 7/5) = W2·5 ∩ ker(A60+2), (16, 29/15) = W2·5 ∩ ker(A60-2), "
      "(16, 22/15) = W4·5 ∩ ker(A60+2), (16, 6/5) = W4·5 ∩ ker(A60-2)")

# ------------------------------------------------------------------------------------------------ Part 5
print("Part 5: a native source on the 7/5 line: the vertex quadrupole carried to the codes through the edges")
w63 = W[:, 63]


def vstar(f):
    """Walsh-2 part of the edge push of the even vertex function f∘axis: Σ_P (f(i)+f(j)) s_P chi_P (entries Q5 or int)."""
    return [sum(((f[i] + f[j]) * seid[q] * int(W[s, M2[q]]) for q, (i, j) in enumerate(PAIRS)), Q5(0)) for s in range(N)]


def edge_push(f):
    out = []
    for s in range(N):
        ch = histories.chosen(s)
        out.append(sum(((f[ax_of[u][0]] + f[ax_of[v][0]]) for (u, v) in EDGES if u in ch and v in ch), Q5(0)))
    return out


def walsh2_part(vec):
    """Exact Walsh-2 part of a code function (Q5 entries): (1/64) Σ_m∈W2 <vec, chi_m> chi_m."""
    co = [sum((vec[s] * int(W[s, m]) for s in range(N)), Q5(0)) / 64 for m in M2]
    return [sum((co[q] * int(W[s, M2[q]]) for q in range(15)), Q5(0)) for s in range(N)]


def apply240(A, vec):
    return [sum((int(A[r, s]) * vec[s] for s in range(N) if A[r, s]), Q5(0)) for r in range(N)]


basis_f = [[Q5(1) if a == 0 else (Q5(-1) if a == b else Q5(0)) for a in range(6)] for b in range(1, 6)]
quads = []
for qf in (lambda p: p[0] * p[0] - p[1] * p[1], lambda p: p[0] * p[1]):
    f = [qf(V[AP[i][0]]) for i in range(6)]
    check(all(qf(V[AP[i][1]]) == f[i] for i in range(6)) and sum(f, Q5(0)) == Q5(0),
          "a vertex quadrupole (x² - y², xy) is even under the antipode and sums to 0 over the axes")
    quads.append(f)
ok_star = ok_push = ok_tw = True
for f in basis_f + quads:
    v = vstar(f)
    ok_push &= walsh2_part(edge_push(f)) == [x / 2 for x in v]
    ok_star &= apply240(A0, v) == [x * 336 for x in v]            # 240 · 7/5 = 336
    tv = [v[s] * int(w63[s]) for s in range(N)]
    ok_tw &= apply240(A0, tv) == [x * 352 for x in tv]            # 240 · 22/15 = 352
check(ok_push, "the Walsh-2 part of the edge push Σ_{edges uv ⊂ word} (f(u) + f(v)) equals v_f / 2, for the 5 basis "
      "axis functions and both quadrupoles")
check(ok_star, "Abar_D0 v_f = (7/5) v_f exactly: the vertex quadrupole through the edge incidence spans the soft line (16, 7/5)")
check(ok_tw, "Abar_D0 (w63·v_f) = (22/15)(w63·v_f): its parity twist spans the soft line (16, 22/15)")
vs = np.array([[int(x.a) for x in vstar(f)] for f in basis_f], dtype=np.int64).T
check(rank(vs) == 5, "the five v_f are independent: they span the whole 5-dim line (16, 7/5)")

# ------------------------------------------------------------------------------------------------ Part 6
print("Part 6: class-wide census (768 classes): which single orbital names the soft lines")
cen = {"W2": Counter(), "W4": Counter()}
bridge = {"W2": Counter(), "W4": Counter()}
bridge_cf = set()
ok_comm = ok_crit = True
for D in classes:
    bc = block_coeffs(A240(D))
    if bc is None:
        ok_comm = False
        break
    for blk, (C, cf) in zip(("W2", "W4"), bc):
        ok_comm &= cf["F+"] == cf["F-"]
        x36, x72, x60 = cf["A36"], cf["A72"], cf["A60"]
        tag = ("scalar" if x36 == x72 == x60 else "A60" if x36 == x72 else "A36" if x72 == x60
               else "A72" if x36 == x60 else "none")
        direct = {nm for nm, X in (("A36", A36), ("A72", A72), ("A60", A60)) if np.array_equal(mul(C, X), mul(X, C))}
        ok_crit &= direct == ({"A36", "A72", "A60"} if tag == "scalar" else set() if tag == "none" else {tag})
        cen[blk][tag] += 1
        if D in SEL:
            bridge[blk][tag] += 1
            bridge_cf.add((blk, tuple(sorted(cf.items()))))
check(ok_comm, "every Abar_D (768 classes) restricted to W2 and to W4 is a combination of the six orbitals with equal "
      "F+ and F- coefficients (it lies in the symmetric part of the commutant)")
check(ok_crit, "the Lemma's criterion agrees with direct 15×15 commutators on all 768 × 2 blocks")
check(cen["W2"] == Counter({"A60": 264, "none": 240, "A36": 120, "A72": 120, "scalar": 24}),
      "W2 census: soft lines named by A60 on 264 classes, by A36 on 120, by A72 on 120, by no single orbital on 240; "
      "5-part scalar (no soft split) on 24")
check(cen["W4"] == Counter({"A60": 272, "none": 192, "scalar": 112, "A36": 96, "A72": 96}),
      "W4 census: A60 272, A36 96, A72 96, none 192, scalar 112")
check(bridge == {"W2": Counter({"A60": 8}), "W4": Counter({"A60": 8})},
      "the bridge orbit (8 classes) is A60-named on both W2 and W4")
check(bridge_cf == {("W2", tuple(sorted(cf2.items()))), ("W4", tuple(sorted(cf4.items())))},
      "all 8 classes of the bridge orbit have exactly D0's orbital coefficients on W2 and on W4 (Parts 4-5 hold on the orbit)")

# ------------------------------------------------------------------------------------------------ Part 7
print("Part 7: the four soft walls, typed")
OBS = {"parity": (0, Fr(1)), "P5": (16, Fr(4, 3)), "P3-": (18, Fr(27, 20)), "P3+": (18, Fr(33, 20))}
SOFT = {"W2·5, A60=-2": (16, Fr(7, 5)), "W2·5, A60=+2": (16, Fr(29, 15)), "W4·5, A60=-2": (16, Fr(22, 15)),
        "W4·5, A60=+2": (16, Fr(6, 5))}
walls = []
for sn, (hs, ls) in SOFT.items():
    for on, (ho, lo) in OBS.items():
        if ls != lo:
            c = Fr(ho - hs) / (ls - lo)
            if c > 0:
                walls.append((c, on, sn))
check(sorted(walls) == sorted([(Fr(40), "P3-", "W2·5, A60=-2"), (Fr(24, 7), "P3-", "W2·5, A60=+2"),
                               (Fr(120, 17), "P3+", "W2·5, A60=+2"), (Fr(120, 7), "P3-", "W4·5, A60=-2")]),
      "the soft walls are exactly 40 (P3- × 7/5), 24/7 (P3- × 29/15), 120/17 (P3+ × 29/15), 120/7 (P3- × 22/15); "
      "the line (16, 6/5) has no wall at c > 0; every soft partner is an eigenline of the native orbital A60")

# ------------------------------------------------------------------------------------------------ Part 8
print("Part 8: base orbits (Q65 labels, archived certificate executed unmodified) and the frame selection rule")
JT, XF = {}, {}
for D in classes:
    (_, c2), (_, c4) = block_coeffs(A240(D))
    tg = []
    for cf in (c2, c4):
        x36, x72, x60 = cf["A36"], cf["A72"], cf["A60"]
        tg.append("scalar" if x36 == x72 == x60 else "A60" if x36 == x72 else "A36" if x72 == x60
                  else "A72" if x36 == x60 else "none")
    JT[D] = tuple(tg)
    XF[D] = (c2["F+"], c4["F+"])
Q24 = histories.q24_orbits()
check(all(len({JT[D] for D in o}) == 1 for o in Q24) and len(Q24) == 96,
      "the joint (W2, W4) naming tag is constant on each of the 96 A5 x <I,R,S> orbits")
check(Counter(JT.values())[("A60", "A60")] == 200, "the soft lines are A60-named on both blocks on 200 classes (25 Q24 orbits)")
cwd = os.getcwd()
os.chdir(ROOT)
try:
    t1 = time.time()
    with contextlib.redirect_stdout(io.StringIO()):
        g65 = runpy.run_path(str(ROOT / Q65))
except SystemExit as e:
    check(e.code in (0, None), f"archived Q65 certificate exited {e.code}")
finally:
    os.chdir(cwd)
print(f"     archived Q65 certificate executed unmodified ({time.time() - t1:.1f} s)")
O = {"1": set(g65["O1"]), "3": set(g65["O3"]), "5": set(g65["O5"]), "X": set(g65["X"])}
check(O["1"] == SEL and all(len(v) == 8 for v in O.values()), "Q65's orbit 1 is the bridge orbit; four base orbits of 8 classes")
check(all(JT[D] == ("A60", "A60") for b in O for D in O[b]),
      "all four base orbits 1, 3, 5, X are A60-named on both W2 and W4 (the naming does not discriminate the base)")
BASE_XF = {"1": (Fr(0), Fr(0)), "3": (Fr(1, 5), Fr(-1, 5)), "5": (Fr(1, 3), Fr(-1, 15)), "X": (Fr(-1, 15), Fr(-1, 5))}
check(all({XF[D] for D in O[b]} == {BASE_XF[b]} for b in O),
      "same-frame (90°) coefficient (W2, W4) on the base orbits: 1: (0, 0); 3: (1/5, -1/5); 5: (1/3, -1/15); X: (-1/15, -1/5)")
fr2 = {D for D in classes if XF[D][0] == 0}
fr4 = {D for D in classes if XF[D][1] == 0}
check(len(fr2) == 192 and len(fr4) == 256 and fr2 <= fr4 and all(all(D in fr2 for D in o) or not any(D in fr2 for D in o) for o in Q24),
      "frame rule (FR: <chi_P, Abar_D chi_Q> = 0 for the two other pairs Q of P's octahedral frame; sign-independent): "
      "holds on W2 for 192 classes (24 whole Q24 orbits), on W4 for 256, on both for the same 192")
check({b for b in O if O[b] <= fr2} == {"1"} and {b for b in O if O[b] <= fr4} == {"1"},
      "within the recorded base B = {1, 3, 5, X}, FR holds exactly on orbit 1 (the bridge orbit), on W2 alone and on W4 alone")
check(Counter(JT[D] for D in fr2)[("A60", "A60")] == 40,
      "FR and A60-naming on both blocks hold together on 40 classes (5 Q24 orbits), the bridge orbit among them")

print(f"PASS-local: {NCHK} checks in {time.time() - T0:.1f} s (sandbox). The soft 5-lines on the bridge orbit are the "
      "eigenlines of the single native orbital A60; class-wide census recorded.")
sys.exit(0)
