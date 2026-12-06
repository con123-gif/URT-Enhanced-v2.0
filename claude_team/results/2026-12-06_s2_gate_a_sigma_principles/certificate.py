#!/usr/bin/env python3
"""s2 · P2.3 · the c-slot: postulate (Sigma) against the no-crossing rule and KMS/Gibbs on the A5-invariant sector.

(Sigma) (s2.gate_a_dark_line_types, Theorem 6): "c is a level crossing inside the A5-invariant sector of
K_c = H + c·Abar_D" (the Q chronology). On the bridge orbit it gives c = 48. This certificate decides the two standard
principles named for deriving it, on all 768 dictionary classes, exactly (int64 with an overflow guard, fractions,
python-flint fmpz_mat charpolys, sympy over Q).

  Part 0  structure, all 768 classes: Abar_D is symmetric, PSD by construction (a sum of Gram matrices), kills the
          constant, fixes w63, and commutes with every Walsh projector (the Walsh weight K is conserved by every K_c).
          So K_c >= 0 with the unique ground state 1 for every c > 0.
  Part 1  the A5-invariant sector, all 768 classes: F = span{1, w63, v2 = 2n_F - 5, v4 = 8·1_supp - 5} (orthogonal,
          one vector per Walsh weight 0, 6, 2, 4); K_c|F = diag(0, c, 16 + l2·c, 16 + l4·c) exactly. Census of
          (l2, l4) and of the (Sigma) crossings c = 16/(1 - l) (reproduces the 48 / 120 / none census).
  Part 2  the no-crossing rule: every crossing of K_c at c > 0, on every class, is between different Walsh weights
          (inside one Walsh block all lines share h). With K counted as a symmetry the rule allows every crossing
          and imposes nothing; with A5 alone the sector is four copies of the trivial type, and the native A5-invariant
          face-count operator N_F = diag(n_F) (which does not conserve K) turns the c = 48 crossing into an avoided
          one: for eps in {1/100, 1/10, 1} the sector of K_c + eps·N_F has no degenerate level at any real c.
  Part 3  KMS/Gibbs: (a) the commuting pencil makes every finite-beta Gibbs expectation an exponential polynomial in
          c (entire): no finite-temperature singularity anywhere; (b) the beta -> infinity KMS state is the constant
          mode for every c > 0 (no zero-temperature transition); (c) functions of n_F are not carried into themselves
          by the K_c dynamics at any c >= 0, so KMS on that commutative algebra is vacuous; (d) a sector population
          ratio is beta-independent iff the two levels cross, so (Sigma) = "beta-uniform equipartition of two
          A5-invariant modes" (a restatement); (e) the beta -> infinity decay rate of the KMS state is the gap, and
          the class-wide census of its first kink against the (Sigma) point, with Q65's orbit labels.

Run from this folder: python certificate.py   (exit 0 = every check passed)
Negative control:      python certificate.py --negative-control   (must exit 1)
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
import sympy as sp
import flint

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE.parent / "2026-12-04_s3_channel_resolved_susceptibility"))
import hidden8 as h8  # noqa: E402  (s3's exact hidden-8 construction, reused unmodified)
from cathedral_engine import histories  # noqa: E402

NEG = "--negative-control" in sys.argv
T0 = time.time()
NCHK = 0
Q65 = "research_archive/2026-11-13_q65_horizon_conditioned_selection/Q65_HORIZON_SELECTION_CERTIFICATE.py"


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
H = np.array(B["H"], dtype=np.int64)
Mm = np.array(histories.M_matrix(), dtype=np.int64)
Q2 = histories.Q2().astype(np.int64)
CP = [np.array(p) for p in histories.a5_on_codes()]
classes = histories.a5_classes()
sel = histories.selected_orbit()
SEL = set(sel["classes"])
D0 = h8.D0
pc = np.array([bin(h).count("1") for h in range(N)])
HK = {k: 2 * k * (6 - k) for k in range(7)}


def mul(Am, Bm):
    assert int(np.abs(Am).max()) * int(np.abs(Bm).max()) * Am.shape[1] < BIG, "int64 overflow guard"
    return Am @ Bm


def A240(D):
    """240·Abar_D exactly (int64), as in s2.gate_a_c_structure / s2.gate_a_dark_line_types."""
    idx = np.array(histories.dictionary_index(D))
    X = np.zeros((N, N), dtype=np.int64)
    X[np.ix_(idx, idx)] = Q2
    Y2 = 2 * np.eye(N, dtype=np.int64) - X
    Y = Y2.T @ Y2
    out = np.zeros((N, N), dtype=np.int64)
    for p in CP:
        out += Y[np.ix_(p, p)]
    return out


def perm_mat(p):
    P = np.zeros((N, N), dtype=np.int64)
    P[np.arange(N), p] = 1
    return P


def charpoly_int(M):
    """Exact characteristic polynomial det(xI - M) of an integer matrix; coefficients low -> high (ints)."""
    n = M.shape[0]
    fm = flint.fmpz_mat(n, n, [int(v) for v in M.flatten()])
    return [int(c) for c in fm.charpoly().coeffs()]


def psd_and_nullity(M):
    """For a real symmetric integer matrix: (all eigenvalues >= 0, multiplicity of the eigenvalue 0).
    Exact: the eigenvalues are real, so all are >= 0 iff the coefficients of det(xI - M) alternate in sign weakly."""
    co = charpoly_int(M)
    n = len(co) - 1
    psd = all((-1) ** (n - j) * co[j] >= 0 for j in range(n + 1))
    null = next(j for j in range(n + 1) if co[j] != 0)
    return psd, null


PM = [perm_mat(p) for p in CP]
WB = {k: W[:, [m for m in range(N) if pc[m] == k]] for k in range(7)}        # Walsh block k, W_kᵀ W_k = 64 I
Pi = {k: WB[k] @ WB[k].T for k in range(7)}                                  # 64 · Walsh projector

# ------------------------------------------------------------------------------------------------ Part 0
print("Part 0: structure of every K_c (all 768 classes)")
check(len(classes) == 768 and D0 in SEL and len(SEL) == 8, "768 dictionary classes; D0 = (0,2,4,6,10,9) is in the Q64 "
      "selection (the bridge orbit, 8 classes)")
check(np.array_equal(64 * H, sum(HK[k] * Pi[k] for k in range(7))) and min(HK.values()) == 0,
      "H = sum_k 2k(6-k)·P_k (Walsh projectors): H >= 0, H = 0 exactly on Walsh 0 + Walsh 6 = span{1, w63}")
one = np.ones(N, dtype=np.int64)
w63 = W[:, 63]
check(np.array_equal(Pi[0] @ one, 64 * one) and np.array_equal(Pi[6] @ w63, 64 * w63), "1 spans Walsh 0, w63 spans Walsh 6")
ok_sym = ok_one = ok_w63 = ok_K = True
A = {}
for D in classes:
    Ad = A240(D)
    A[D] = Ad
    ok_sym &= bool(np.array_equal(Ad, Ad.T))
    ok_one &= bool(not (Ad @ one).any())
    ok_w63 &= bool(np.array_equal(Ad @ w63, 240 * w63))
    ok_K &= all(np.array_equal(mul(Ad, Pi[k]), mul(Pi[k], Ad)) for k in range(7))
check(ok_sym, "every class: 240·Abar_D is symmetric (integer)")
idx0 = np.array(histories.dictionary_index(D0))
X0 = np.zeros((N, N), dtype=np.int64)
X0[np.ix_(idx0, idx0)] = Q2
Y20 = 2 * np.eye(N, dtype=np.int64) - X0
check(np.array_equal(A240(D0), sum((Y20[:, p]).T @ Y20[:, p] for p in CP)),
      "240·Abar_D = sum_g (Y2 P_g)ᵀ(Y2 P_g) with Y2 = 2I - X_D (the construction, checked on D0): a sum of Gram "
      "matrices, so Abar_D >= 0 on every class")
check(ok_one, "every class: Abar_D · 1 = 0 (the constant history is in the kernel)")
check(ok_w63, "every class: Abar_D · w63 = w63 (Q86 Part 3: the parity line has slope 1)")
check(ok_K, "every class: Abar_D commutes with all seven Walsh projectors, so the Walsh weight K is conserved by K_c "
      "for every c, and [H, Abar_D] = 0 (H is a function of K)")
print("     => K_c = H + c·Abar_D >= 0 for c >= 0, and ker K_c = ker H ∩ ker Abar_D = span{1} for every c > 0:")
print("        on ker H = span{1, w63}, Abar_D = diag(0, 1). The ground state is the constant history, for every c > 0.")

# ------------------------------------------------------------------------------------------------ Part 1
print("Part 1: the A5-invariant sector F (all 768 classes)")
nF = Mm.sum(axis=1)
u40 = np.array([int(s in histories.uh_support()) for s in range(N)], dtype=np.int64)
v2 = 2 * nF - 5
v4 = 8 * u40 - 5
check(np.array_equal(v4, w63 * v2), "8·1_supp - 5 = w63 ∘ (2 n_F - 5) (the parity twist), as in s2.gate_a_dark_line_types")
seen, orbs = set(), []
for s in range(N):
    if s not in seen:
        o = sorted({int(p[s]) for p in CP})
        seen |= set(o)
        orbs.append(o)
BAS = {"W0": one, "W6": w63, "W2": v2, "W4": v4}
check(len(orbs) == 4 and all(all(np.array_equal(v[p], v) for p in CP) for v in BAS.values()),
      "A5 has 4 orbits on the codes (dim F = 4); 1, w63, v2, v4 are A5-invariant (functions of n_F)")
check(all(int(BAS[a] @ BAS[b]) == 0 for a in BAS for b in BAS if a < b) and
      [int(v @ v) for v in BAS.values()] == [64, 64, 960, 960],
      "1, w63, v2, v4 are pairwise orthogonal (norms² 64, 64, 960, 960): an orthogonal basis of F")
check(np.array_equal(Pi[2] @ v2, 64 * v2) and np.array_equal(Pi[4] @ v4, 64 * v4),
      "v2 lies in Walsh 2 and v4 in Walsh 4: the four basis vectors carry the four distinct Walsh weights 0, 6, 2, 4")
lam2, lam4 = {}, {}
ok_e = True
for D in classes:
    for v, store in ((v2, lam2), (v4, lam4)):
        Av = A[D] @ v
        num, den = int(v @ Av), 240 * int(v @ v)
        ok_e &= bool(np.array_equal(Av.astype(object) * int(v @ v), v.astype(object) * num))
        store[D] = Fr(num, den)
check(ok_e, "every class: v2 and v4 are exact eigenvectors of Abar_D (rigidity), so K_c|F = diag(0, c, 16 + l2(D)·c, "
      "16 + l4(D)·c) in the basis (1, w63, v2, v4)")
check(all(l >= 0 for l in list(lam2.values()) + list(lam4.values())), "every class: l2, l4 >= 0 (Abar_D >= 0)")
pairs = Counter((lam2[D], lam4[D]) for D in classes)
print("     census of (l2, l4) over the 768 classes:")
for (a, b), n in sorted(pairs.items()):
    print(f"       l2 = {a}, l4 = {b}: {n} classes")
check(all(lam2[D] != lam4[D] for D in classes), "every class: l2 != l4, so the sector has no permanent degeneracy")
check(lam2[D0] == 3 and lam4[D0] == Fr(2, 3), "bridge orbit: l2 = 3, l4 = 2/3 (s2.gate_a_dark_line_types)")
check({D for D in classes if (lam2[D], lam4[D]) == (3, Fr(2, 3))} == SEL and
      pairs == Counter({(Fr(13, 15), Fr(6, 5)): 80, (Fr(7, 5), Fr(2, 3)): 40, (Fr(7, 5), Fr(6, 5)): 80,
                        (Fr(7, 5), Fr(26, 15)): 160, (Fr(29, 15), Fr(6, 5)): 320, (Fr(29, 15), Fr(26, 15)): 40,
                        (Fr(37, 15), Fr(26, 15)): 40, (Fr(3), Fr(2, 3)): 8}),
      "the eight sector-slope pairs (l2, l4) and their class counts; (3, 2/3) occurs on exactly the 8 bridge-orbit "
      "classes, so the A5-invariant sector alone identifies the bridge orbit")


def sigma_points(D):
    """All crossings of the four sector lines at c > 0: (0, c, 16 + l2 c, 16 + l4 c)."""
    pts = set()
    for l in (lam2[D], lam4[D]):
        if l < 1:
            pts.add(Fr(16) / (1 - l))       # parity line c meets 16 + l c
    # 0 never meets a positive line at c > 0; 16 + l2 c = 16 + l4 c only at c = 0 (l2 != l4)
    return pts


SIG = {D: sigma_points(D) for D in classes}
sig_census = Counter(tuple(sorted(v)) for v in SIG.values())
check(sig_census == Counter({(): 640, (Fr(48),): 48, (Fr(120),): 80}),
      "(Sigma) census: c = 48 on 48 classes, c = 120 on 80 classes, no crossing at c > 0 on 640 classes "
      "(s2.gate_a_dark_line_types Theorem 6, re-derived)")
check(all(SIG[D] == {Fr(48)} for D in SEL), "(Sigma) gives c = 48 on all 8 classes of the bridge orbit")

# ------------------------------------------------------------------------------------------------ Part 2
print("Part 2: the no-crossing rule")
# every crossing at c > 0 is between distinct Walsh weights: inside block k all lines are h_k + c·l, distinct l never meet at c > 0
print("     inside one Walsh block every line is h_k + c·l with the same h_k, so two distinct lines of one block meet only")
print("     at c = 0: every crossing of K_c at c > 0 (any class) is between different eigenvalues of the conserved K")
triv_dim = {}
for k in range(7):
    t = sum(int(np.trace(WB[k].T @ P @ WB[k])) for P in PM)
    assert t % (64 * 60) == 0
    triv_dim[k] = t // (64 * 60)
check(triv_dim == {0: 1, 1: 0, 2: 1, 3: 0, 4: 1, 5: 0, 6: 1},
      "the A5-trivial type occurs once in Walsh 0, 2, 4, 6 and nowhere else: each sector level is alone in its "
      "(A5 type, Walsh weight) symmetry class, so under A5 x U(1)_K the rule forbids no sector crossing and "
      "imposes no condition on c")
NF = np.diag(nF).astype(np.int64)
check(all(np.array_equal(P @ NF, NF @ P) for P in PM), "the face-count operator N_F = diag(n_F) commutes with A5 (native, A5-invariant)")
check(not np.array_equal(NF @ Pi[4], Pi[4] @ NF) and not np.array_equal(NF @ H, H @ NF),
      "N_F does not commute with the Walsh projectors or with H: it breaks K-conservation")
check(int(w63 @ NF @ v4) == 480, "N_F couples the two levels that cross at c = 48: w63ᵀ N_F v4 = 480 != 0")
# sector matrix of K_c + eps N_F on D0 in the orthogonal basis (1, w63, v2, v4): eigenvalues of G^{-1}B
cs, es, xs = sp.symbols("c e x")
basis = [one, w63, v2, v4]
G = sp.diag(*[int(v @ v) for v in basis])
Hb = sp.Matrix(4, 4, lambda i, j: int(basis[i] @ H @ basis[j]))
Ab = sp.Matrix(4, 4, lambda i, j: sp.Rational(int(basis[i] @ A[D0] @ basis[j]), 240))
Nb = sp.Matrix(4, 4, lambda i, j: int(basis[i] @ NF @ basis[j]))
check(Hb.is_diagonal() and Ab.is_diagonal() and not Nb.is_diagonal(),
      "in the basis (1, w63, v2, v4) H and Abar_D0 are diagonal and N_F is not")
charF = sp.Poly(sp.expand((xs * G - Hb - cs * Ab - es * Nb).det()), xs)
disc = sp.Poly(sp.discriminant(charF.as_expr(), xs), cs, es)
d0 = sp.Poly(disc.as_expr().subs(es, 0), cs)
r0 = [r for r in sp.real_roots(d0) if r > 0]
check(sorted(set(r0)) == [48], "eps = 0: the only degeneracy of the sector at c > 0 is c = 48 (parity meets 16 + 2c/3)")
for eps in (sp.Rational(1, 100), sp.Rational(1, 10), sp.Integer(1)):
    de = sp.Poly(disc.as_expr().subs(es, eps), cs)
    check(de.degree() > 0 and len(sp.real_roots(de)) == 0,
          f"eps = {eps}: the sector of K_c + eps·N_F on D0 has no degenerate level at any real c "
          f"(discriminant, degree {de.degree()} in c, has no real root: Sturm count)")
print("     => the c = 48 crossing is protected only by K-conservation; with A5 alone the rule makes it non-generic.")

# ------------------------------------------------------------------------------------------------ Part 3
print("Part 3: KMS / Gibbs on the A5-invariant sector")
print("     (a) [H, Abar_D] = 0 (Part 0), so the spectral projectors of K_c are c-independent and every finite-beta Gibbs")
print("         expectation Tr(e^{-beta K_c} X)/Tr(e^{-beta K_c}) is a ratio of exponential polynomials in c with a")
print("         positive denominator: real-analytic for all real c. No finite-temperature quantity is singular at c = 48.")
print("     (b) by Part 0 the beta -> infinity KMS state is the projector on 1 for every c > 0: no zero-temperature")
print("         transition at any c > 0 on any class.")
# (c) the commutative algebra of functions of n_F is not invariant under the K_c dynamics for any c >= 0
CH = NF @ H - H @ NF
CA = NF @ A[D0] - A[D0] @ NF
i0 = np.argwhere(CA != 0)
check(CH.any() and CA.any(), "[N_F, H] != 0 and [N_F, Abar_D0] != 0")
proportional = False
if len(i0):
    r, cc = i0[0]
    t = Fr(-int(CH[r, cc]) * 240, int(CA[r, cc]))      # candidate c with CH + (c/240)·CA = 0
    proportional = bool(np.array_equal(CH.astype(object) * 240 + CA.astype(object) * t, np.zeros((N, N), dtype=object)))
check(not proportional, "bridge orbit: [K_c, N_F] != 0 for every c, so the functions of n_F are not carried into "
      "themselves by the K_c dynamics: KMS on that commutative algebra only makes sense for the trivial dynamics, "
      "for which every state is KMS (vacuous)")
ok_all = True
for D in classes:
    CAd = NF @ A[D] - A[D] @ NF
    nz = np.argwhere(CAd != 0)
    if len(nz) == 0:
        continue                                        # [N_F, Abar_D] = 0: then [K_c, N_F] = [N_F, H]-part != 0 for all c
    r, cc_ = nz[0]
    t = Fr(-int(CH[r, cc_]) * 240, int(CAd[r, cc_]))
    ok_all &= not bool(np.array_equal(CH.astype(object) * 240 + CAd.astype(object) * t, np.zeros((N, N), dtype=object)))
check(ok_all, "every class (768): [K_c, N_F] != 0 for every real c (the same vacuity holds class-wide)")
# (d) beta-uniform equipartition: p_i/p_j = exp(-beta (e_i - e_j)) is beta-independent iff e_i = e_j
eD0 = lambda c: [Fr(0), Fr(c), 16 + lam2[D0] * c, 16 + lam4[D0] * c]
e48 = eD0(48)
check(e48 == [0, 48, 160, 48] and sum(e48[i] == e48[j] for i in range(4) for j in range(i + 1, 4)) == 1,
      "bridge orbit at c = 48: sector levels (0, 48, 160, 48); exactly one pair (parity, U_h-support singlet) is "
      "degenerate, so exactly one sector population ratio is beta-independent (= 1)")
print("     (d) for two sector levels, p_i/p_j = exp(-beta(e_i(c) - e_j(c))) is beta-independent iff e_i(c) = e_j(c):")
print("         (Sigma) is equivalent to 'two A5-invariant modes are in beta-uniform equipartition' (a restatement).")
# (e) the zero-temperature decay rate of the KMS state is the gap; census of its first kink against (Sigma)
print("     (e) the gap census (exact charpoly sign tests on every Walsh block of every class)")
cat = {}
for D in classes:
    Ad = A[D]
    below = [k for k in range(1, 6) if not psd_and_nullity(mul(mul(WB[k].T, Ad), WB[k]) - 64 * 240 * np.eye(len(WB[k].T), dtype=np.int64))[0]]
    sig = sorted(SIG[D])
    if sig:
        c_ = sig[0]
        assert c_.denominator == 1
        c_ = int(c_)
        tot_null, ok_psd = 0, True
        for k in range(1, 7):
            Ck = mul(mul(WB[k].T, Ad), WB[k])                          # 64·240·compression
            Mk = (HK[k] - c_) * 64 * 240 * np.eye(Ck.shape[0], dtype=np.int64) + c_ * Ck
            ps, nl = psd_and_nullity(Mk)
            ok_psd &= ps
            tot_null += nl
        cat[D] = ("Sigma = first gap kink" if (ok_psd and tot_null == 2) else "Sigma above the gap", c_, tuple(below))
    else:
        cat[D] = ("no Sigma, gap = c for all c" if not below else "no Sigma, gap kink from a non-sector line", None, tuple(below))
cc = Counter((v[0], v[1]) for v in cat.values())
print("     census over the 768 classes:")
for key, n in sorted(cc.items(), key=lambda z: str(z)):
    print(f"       {key[0]} (c = {key[1]}): {n} classes")
check(all(cat[D][0] == "Sigma = first gap kink" for D in SEL),
      "bridge orbit: at c = 48 every Walsh block of K_48 - 48 is PSD on 1-perp and the eigenvalue 48 has multiplicity "
      "exactly 2 (parity and the U_h-support singlet): gap(c) = c up to 48 and the first kink of the gap is c = 48")
# orbit labels from the archived Q65 run (executed unmodified)
cwd = os.getcwd()
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))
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
check(O["1"] == SEL and all(len(v) == 8 for v in O.values()), "Q65's orbit 1 is the bridge orbit; four orbits of 8 classes")
lab = {}
for b, S in O.items():
    kinds = Counter((cat[D][0], cat[D][1]) for D in S)
    check(len(kinds) == 1, f"orbit {b}: one category on all 8 classes")
    lab[b] = next(iter(kinds))
    print(f"       orbit {b}: {lab[b][0]} (c = {lab[b][1]}); l2, l4 = {sorted({(str(lam2[D]), str(lam4[D])) for D in S})}")
check(cc == Counter({("Sigma = first gap kink", 48): 48, ("Sigma = first gap kink", 120): 80,
                     ("no Sigma, gap = c for all c", None): 632, ("no Sigma, gap kink from a non-sector line", None): 8}),
      "class-wide: wherever (Sigma) has a solution it is the first kink of the gap (48 classes at 48, 80 at 120); "
      "632 classes have neither; on exactly 8 classes the gap has a kink but (Sigma) has no solution")
EXPECT_LAB = {"1": ("Sigma = first gap kink", 48), "X": ("Sigma = first gap kink", 48),
              "3": ("no Sigma, gap kink from a non-sector line", None), "5": ("no Sigma, gap = c for all c", None)}
if NEG:
    EXPECT_LAB["3"] = ("Sigma = first gap kink", 120)          # false: orbit 3 has no sector crossing
check(lab == EXPECT_LAB, "orbit labels: (Sigma) = the first gap kink at c = 48 on orbits 1 and X; orbit 5 has "
      "neither (gap = c for all c); orbit 3 has a gap kink but no (Sigma) solution")
off = {D for D, v in cat.items() if v[0] == "no Sigma, gap kink from a non-sector line"}
check(off == O["3"], "the 8 classes where (Sigma) and the gap kink disagree are exactly Q65's orbit 3")
S120 = {D for D in classes if SIG[D] == {Fr(120)}}
check(not (S120 & (O["1"] | O["3"] | O["5"] | O["X"])),
      "the 80 classes where (Sigma) gives c = 120 meet none of the four base orbits 1, 3, 5, X")
# orbit 3: certify its first gap kink at c = 120 and type its partner
nul3 = {}
for D in O["3"]:
    Ad = A[D]
    row = {}
    okp = True
    for k in range(1, 7):
        Ck = mul(mul(WB[k].T, Ad), WB[k])
        ps, nl = psd_and_nullity((HK[k] - 120) * 64 * 240 * np.eye(Ck.shape[0], dtype=np.int64) + 120 * Ck)
        okp &= ps
        row[k] = nl
    nul3[D] = (okp, tuple(sorted((k, n) for k, n in row.items() if n)))
check(len(set(nul3.values())) == 1, "orbit 3: the same kink data on all 8 classes")
okp3, row3 = next(iter(nul3.values()))
print(f"     orbit 3 at c = 120: K_120 - 120 PSD on 1-perp: {okp3}; zero modes by Walsh block: {row3}")
check(okp3 and row3 == ((4, 4), (6, 1)),
      "orbit 3: at c = 120 K_c - c is PSD on 1-perp with zero modes = parity (Walsh 6, 1) + a 4-dim Walsh-4 line; the "
      "sector levels there are 16 + (29/15)c = 248 and 16 + (6/5)c = 160, so the partner is not A5-invariant: "
      "gap(c) = c up to 120 and the kink is a non-sector (quartet) crossing")
n_off = len(off)
print(f"     classes where (Sigma) and the first gap kink disagree: {n_off} of 768 (orbit 3)")
print(f"\nALL {NCHK} CHECKS PASSED ({time.time() - T0:.1f} s)")
