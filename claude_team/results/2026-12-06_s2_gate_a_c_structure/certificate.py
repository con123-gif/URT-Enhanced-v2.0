#!/usr/bin/env python3
"""s2 · P2.3 · the c structural lemma (LEAD DIRECTIVE 2026-12-06 08:20, item 2).

K_c = H + c·Abar_D (the Q chronology: Q = Q2/2 pulled through the dictionary D and A5-twirled; Q82/Q85, s2 c-fibre,
s3 census). This certificate proves, exactly, on all 768 proper-A5 dictionary classes:

  Lemma 1 (factorisation). [H, Abar_D] = 0, so f(K_c) has c-independent joint projectors. On the native observed
           data (parity vector w63, hidden-8 sources S5, S3) and for EVERY function f:
             w63ᵀ f(K_c) w63 = 64·f(c);  S5ᵀ f(K_c) S5 = f(16 + a c)·G5;
             S3ᵀ f(K_c) S3 = [w+ f(18 + mu+ c) + w- f(18 + mu- c)]·G3;  all cross terms vanish.
           So every native c-functional of K_c on these data sees c only through four affine "observed lines"
           c, 16 + a c, 18 + mu+- c with c-blind weights 1, 1, w+-, i.e. through the class tuple (a, p, q, m1).
  Lemma 2 (signs). a > 0, mu+ > mu- > 0, 0 < w+- < 1 on every class.
  Theorem 3 (one lemma decides four principle types on the observed pencil), every class, c in (0, oo):
    (a) every observed pole is strictly increasing and every observed response (any strictly monotone f) strictly
        monotone: extremal principles monotone in the observed data select no interior c;
    (b) no two observed lines are proportional, so each single pole ratio (the kappa-invariant data) is a strictly
        monotone Moebius function: extremal/stationary single-ratio principles select nothing;
    (c) observed-line collisions: exact census; on the bridge orbit (Q64 orbit = s3's stationary set) there are none;
    (d) rho = y5/y3: interior critical points counted exactly; none on the bridge orbit; rho = 1 has no solution there.
  Part E (s3's criterion against the Q24 part of S). I and R fix (a, p, q, m1) on every class; S fixes a on every
    class, fixes the P3 lines on exactly 54 of the 96 Q24 orbits (where it swaps the P3 weights, m1 -> p - m1) and
    moves them on the other 42. The Q24-orbit average of rho'_D(0) vanishes on exactly the bridge orbit, as does
    the unweighted form 4p = 9a: s3's criterion survives Q24-symmetrisation unchanged.

Run from this folder: python certificate.py   (exit 0 = every check passed)
Negative control:      python certificate.py --negative-control   (must exit 1)
"""
from __future__ import annotations

import pathlib
import sys
import time
from collections import Counter
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-04_s3_channel_resolved_susceptibility"))
import hidden8 as h8  # noqa: E402  (s3's exact hidden-8 source construction, reused unmodified)
from cathedral_engine import histories  # noqa: E402

NEG = "--negative-control" in sys.argv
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
B = h8.build()
d = B["d"]
S3 = np.array(B["S3"], dtype=np.int64)
S5 = np.array(B["S5"], dtype=np.int64)
W = np.array(B["W"], dtype=np.int64)
H = np.array(B["H"], dtype=np.int64)
Q2 = histories.Q2().astype(np.int64)
CP = [np.array(p) for p in histories.a5_on_codes()]
classes = histories.a5_classes()
sel = histories.selected_orbit()
SEL = set(sel["classes"])
D0 = h8.D0
BIG = 1 << 62


def A240(D):
    """240·Abar_D exactly (int64; entries are bounded far below 2^62)."""
    idx = np.array(histories.dictionary_index(D))
    X = np.zeros((N, N), dtype=np.int64)
    X[np.ix_(idx, idx)] = Q2
    Y2 = 2 * np.eye(N, dtype=np.int64) - X          # 2(I - Q)
    Y = Y2.T @ Y2                                    # 4 (I-Q)ᵀ(I-Q)
    out = np.zeros((N, N), dtype=np.int64)
    for p in CP:
        out += Y[np.ix_(p, p)]
    return out                                       # 60 rotations x 4 = 240


def mul(Am, Bm):
    assert int(np.abs(Am).max()) * int(np.abs(Bm).max()) * Am.shape[1] < BIG, "int64 overflow guard"
    return Am @ Bm


def prop(X, Y, r):
    Xo, Yo = X.astype(object), Y.astype(object)
    return bool(np.all(Xo * r.denominator == Yo * r.numerator))


# ------------------------------------------------------------------------------------------------ Part 0
print("Part 0: provenance and the observed data")
check(len(classes) == 768 and D0 in SEL and len(SEL) == 8 and sel["is_one_q24_orbit"],
      "768 proper-A5 classes; the Q64 selection (bridge orbit, orbit 1) is 8 classes, one Q24 orbit, containing D0")
check(np.array_equal(A240(D0), np.array(h8.abar240(D0), dtype=np.int64)),
      "this certificate's twirl equals s3's hidden8.abar240 on D0 (object-exact)")
pc = np.array([bin(h).count("1") for h in range(N)])
w63 = W[:, 63]
check(np.array_equal(w63, (-1) ** pc), "w63 = W[:, 63] is the parity character (-1)^|h|")
check(not (H @ w63).any(), "H w63 = 0 (the parity line has intercept 0)")
Pi = {k: sum(np.outer(W[:, m], W[:, m]) for m in range(N) if pc[m] == k) for k in range(7)}
check(np.array_equal(Pi[2] @ S5, 64 * S5) and np.array_equal(Pi[3] @ S3, 64 * S3),
      "the native sources are D-independent: S5 lies in Walsh 2, S3 in Walsh 3")
check(all(np.array_equal(H @ Pi[k], 2 * k * (6 - k) * Pi[k]) for k in range(7)),
      "H = 2k(6-k) on Walsh block k: 16 on Walsh 2, 18 on Walsh 3, 0 on Walsh 6")
G3, G5 = S3.T @ S3, S5.T @ S5
check(not (S5.T @ S3).any() and not (w63 @ S3).any() and not (w63 @ S5).any(),
      "the three observed carriers (w63, S5, S3) lie in three different Walsh blocks (pairwise orthogonal)")

# ------------------------------------------------------------------------------------------------ Part 1
print("Part 1: Lemma 1 ingredients, exact, on all 768 classes")
data = {}
ok_sym = ok_comm = ok_walsh = ok_par = ok5 = ok3 = okm = True
for D in classes:
    A = A240(D)
    ok_sym &= np.array_equal(A, A.T)
    ok_comm &= np.array_equal(mul(A, H), mul(H, A))
    ok_walsh &= all(np.array_equal(A @ Pi[k], Pi[k] @ A) for k in range(7))
    ok_par &= np.array_equal(A @ w63, 240 * w63)
    AS5 = mul(A, S5)
    r, j = np.argwhere(S5 != 0)[0]
    a = Fr(int(AS5[r, j]), int(S5[r, j]))
    ok5 &= prop(AS5, S5, a)
    AS3 = mul(A, S3)
    A2S3 = mul(A, AS3)
    col = np.argwhere(S3.any(axis=0))[0][0]
    u, Au, A2u = (v[:, col].astype(object) for v in (S3, AS3, A2S3))
    gg = lambda x, y: Fr(int(np.dot(x, y)))  # noqa: E731
    m11, m12, m22 = gg(Au, Au), gg(Au, u), gg(u, u)
    b1, b2 = gg(Au, A2u), gg(u, A2u)
    det = -m11 * m22 + m12 * m12
    p = (-b1 * m22 + m12 * b2) / det
    q = (m11 * b2 - b1 * m12) / det
    L = p.denominator * q.denominator
    ok3 &= bool(np.all(A2S3.astype(object) * L == AS3.astype(object) * int(p * L) - S3.astype(object) * int(q * L)))
    m1 = gg(u, Au) / gg(u, u)
    okm &= prop(mul(S3.T, AS3), G3, m1)
    data[D] = (a / 240, p / 240, q / 57600, m1 / 240)             # Abar units
check(ok_sym and ok_comm, "every Abar_D is symmetric and commutes with H: K_c = H + c Abar_D is a commuting pencil, "
      "so f(K_c) = sum_j f(h_j + c lambda_j) E_j with joint projectors E_j independent of c")
check(ok_walsh, "every Abar_D commutes with all seven Walsh projectors (f(K_c) preserves every Walsh block: no cross terms)")
check(ok_par, "every class: Abar_D w63 = w63, so K_c w63 = c w63 (parity line: intercept 0, slope 1)")
check(ok5, "every class: Abar_D S5 = a S5 (P5 line 16 + a c)")
check(ok3, "every class: Abar_D^2 S3 = p Abar_D S3 - q S3 on all 20 columns (P3 lines 18 + mu+- c, mu^2 - p mu + q = 0)")
check(okm, "every class: S3ᵀ Abar_D S3 = m1 S3ᵀ S3 as 20x20 matrices")
check(data[D0] == (Fr(4, 3), Fr(3), Fr(891, 400), Fr(3, 2)), "D0: (a, p, q, m1) = (4/3, 3, 891/400, 3/2) (= s3 census)")

# ------------------------------------------------------------------------------------------------ Part 2
print("Part 2: Lemma 1, the factorisation, symbolic (any function f)")
c, h_, mp, mm, m_, fp, fm = sp.symbols("c h mu_p mu_m m f_p f_m")
al, be = sp.symbols("alpha beta")
# f(h + cA) on the Krylov space of one S3 column equals alpha + beta·A, with alpha + beta mu = f(h + c mu) at mu = mu+-
sol = sp.solve([al + be * mp - fp, al + be * mm - fm], [al, be], dict=True)[0]
wp, wm = (m_ - mm) / (mp - mm), (mp - m_) / (mp - mm)
check(sp.simplify(sol[al] + sol[be] * m_ - (wp * fp + wm * fm)) == 0 and sp.simplify(wp + wm - 1) == 0,
      "S3ᵀ f(K_c) S3 = (alpha_f + beta_f m1) G3 = [w+ f(18 + mu+ c) + w- f(18 + mu- c)] G3, w+- = +-(m1 - mu-+)/(mu+ - mu-), "
      "for every function f (Lagrange interpolation at the two P3 nodes)")
# consistency with s3's closed resolvent form (f = 1/x)
pp, qq = mp + mm, mp * mm
y3_lines = wp / (18 + c * mp) + wm / (18 + c * mm)
y3_s3 = (18 + (pp - m_) * c) / (324 + 18 * pp * c + qq * c ** 2)
check(sp.simplify(y3_lines - y3_s3) == 0,
      "with f = 1/x this is s3's closed form y3 = (18 + (p - m1)c)/(324 + 18pc + qc^2) (p = mu+ + mu-, q = mu+ mu-)")

# ------------------------------------------------------------------------------------------------ Part 3
print("Part 3: Lemma 2, slopes and weights, exact on all 768 classes")
tuples = Counter(data.values())
check(all(a > 0 and p > 0 and q > 0 and p * p - 4 * q > 0 for (a, p, q, m1) in tuples),
      "every class: a > 0 and mu+ > mu- > 0 (p > 0, q > 0, p^2 > 4q): every observed slope is positive")
check(all(m1 * m1 - p * m1 + q < 0 for (a, p, q, m1) in tuples),
      "every class: m1^2 - p m1 + q < 0, i.e. mu- < m1 < mu+, i.e. 0 < w+- < 1 (both P3 lines carry weight)")
check(len(tuples) == 74, "the tuples (a, p, q, m1) take exactly 74 values (= s3's 74 functions rho_D)")

# ------------------------------------------------------------------------------------------------ Part 4
print("Part 4: Theorem 3, the decision on the observed pencil")
# (a) monotonicity
a_, p_, q_ = sp.symbols("a p q", positive=True)
y5 = 1 / (16 + a_ * c)
y3 = (18 + (p_ - m_) * c) / (324 + 18 * p_ * c + q_ * c ** 2)
num3 = sp.expand(sp.numer(sp.together(sp.diff(y3, c))))
check(sp.expand(num3 - (-324 * m_ - 36 * q_ * c - q_ * (p_ - m_) * c ** 2)) == 0,
      "y3'(c) has numerator -324 m1 - 36 q c - q (p - m1) c^2 (denominator a square)")
check(all(m1 > 0 and q > 0 and p - m1 > 0 for (a, p, q, m1) in tuples),
      "(a) every class: m1 > 0, q > 0, p - m1 > 0, so y3' < 0 and y5' = -a/(16 + a c)^2 < 0 on [0, oo): every observed "
      "response is strictly decreasing and every observed pole strictly increasing in c")
# (b) proportionality of observed lines: (h_i, l_i) ~ (h_j, l_j) iff l_i h_j = l_j h_i
prop_cnt = sum(n for (a, p, q, m1), n in tuples.items() if (9 * a / 8) ** 2 - p * (9 * a / 8) + q == 0)
check(prop_cnt == 0, "(b) every class: no P5 line is proportional to a P3 line ((9a/8)^2 - p(9a/8) + q != 0); "
      "parity (0, 1) is proportional to no line with h > 0; mu+ != mu-: no two observed lines are proportional")
sgn = Counter()
for (a, p, q, m1), n in tuples.items():
    s = a * a - p * a + q                       # (a - mu+)(a - mu-)
    t = (9 * a / 8) ** 2 - p * (9 * a / 8) + q  # (9a/8 - mu+)(9a/8 - mu-)
    sgn[("a vs mu", "between" if s < 0 else ("above" if a > p / 2 else "below"))] += n
    sgn[("9a/8 vs mu", "between" if t < 0 else ("above" if 9 * a / 8 > p / 2 else "below"))] += n
print("     census of slope orderings (classes):", dict(sgn))
# (c) collisions of observed lines at c > 0
coll = {}
for D in classes:
    a, p, q, m1 = data[D]
    s = a * a - p * a + q
    one = 1 - p + q                              # (1 - mu+)(1 - mu-)
    ev = []
    if s < 0 or (s > 0 and a > p / 2):
        ev.append("P5=P3-")                     # a > mu-: 16 + a c = 18 + mu- c at c = 2/(a - mu-)
    if s > 0 and a > p / 2:
        ev.append("P5=P3+")
    if a < 1:
        ev.append("par=P5")                     # c = 16/(1 - a)
    if one < 0 or (one > 0 and p / 2 < 1):
        ev.append("par=P3-")                    # mu- < 1
    if one > 0 and p / 2 < 1:
        ev.append("par=P3+")
    coll[D] = tuple(ev)
ncoll = Counter(coll.values())
print("     observed-line collision patterns (classes):", dict(ncoll))
check(all(a > 1 and 1 - p + q > 0 and p / 2 > 1 for (a, p, q, m1) in tuples),
      "(c) every class: a > 1 and mu- > 1, so the parity line c meets no observed line at any c > 0, on any class")
check(ncoll == Counter({("P5=P3-", "P5=P3+"): 408, ("P5=P3-",): 280, (): 80}),
      "(c) census: P5 meets both P3 lines on 408 classes (a > mu+), only P3- on 280 (mu- < a < mu+), none on 80 (a < mu-)")
check(sgn == Counter({("a vs mu", "above"): 408, ("a vs mu", "between"): 280, ("a vs mu", "below"): 80,
                      ("9a/8 vs mu", "above"): 632, ("9a/8 vs mu", "between"): 120, ("9a/8 vs mu", "below"): 16}),
      "(b) census of the P5/P3 ratio monotonicity signs sign(18a - 16 mu+-): 9a/8 above both mu on 632 classes, "
      "between on 120, below both on 16")
check(all(coll[D] == () for D in SEL) and data[D0][0] < data[D0][1] / 2 and data[D0][0] > 1,
      "(c) bridge orbit: no collision of observed lines at any c > 0 (a = 4/3 < mu- = 27/20, and a, mu+- > 1)")
n_free = sum(1 for D in classes if coll[D] == ())
print(f"     classes with no observed collision at any c > 0: {n_free} of 768")
check(n_free >= 8 and SEL <= {D for D in classes if coll[D] == ()},
      "(c) the collision-free classes contain the bridge orbit")
# (d) rho = y5/y3: interior critical points
cv = sp.symbols("cv")
crit = {}
maxdeg = 0
for k in tuples:
    a, p, q, m1 = (sp.Rational(x.numerator, x.denominator) for x in k)
    Nn = 324 + 18 * p * cv + q * cv ** 2
    Dd = (16 + a * cv) * (18 + (p - m1) * cv)
    num = sp.Poly(sp.expand(sp.diff(Nn, cv) * Dd - Nn * sp.diff(Dd, cv)), cv)
    maxdeg = max(maxdeg, num.degree())
    crit[k] = sum(1 for rt in sp.real_roots(num) if rt > 0) if not num.is_zero else -1
check(maxdeg <= 2, "(d) for all 74 functions the numerator of rho' has degree <= 2 (the c^3 terms cancel)")
n_crit_f = sum(1 for k in tuples if crit[k] > 0)
n_crit_c = sum(tuples[k] for k in tuples if crit[k] > 0)
check(n_crit_f == 2 and all(crit[k] in (0, 1) for k in tuples),
      f"(d) rho has an interior critical point on c > 0 for exactly {n_crit_f} of the 74 functions (one each) = s3 B7")
crit_classes = sorted(D for D in classes if crit[data[D]] > 0)
print(f"     classes carrying them ({n_crit_c}):", crit_classes)
check(not (set(crit_classes) & SEL), "(d) none of them is on the bridge orbit")
a, p, q, m1 = (sp.Rational(x.numerator, x.denominator) for x in data[D0])
rho0 = (324 + 18 * p * cv + q * cv ** 2) / ((16 + a * cv) * (18 + (p - m1) * cv))
check(sp.simplify(rho0 - (sp.Rational(9, 8) - sp.Rational(9, 800) * cv ** 2 / (cv + 12) ** 2)) == 0,
      "bridge orbit: rho(c) = 9/8 - 9c^2/(800 (c + 12)^2)")
check(sp.simplify(sp.diff(rho0, cv) + sp.Rational(27, 100) * cv / (cv + 12) ** 3) == 0,
      "bridge orbit: rho'(c) = -27c/(100 (c + 12)^3) < 0 on (0, oo): no interior extremum, no stationary c > 0")
check(sp.Rational(891, 800) > 1, "bridge orbit: rho > 891/800 > 1 for every c >= 0, so channel balance rho = 1 has no solution")

# ------------------------------------------------------------------------------------------------ Part 5
print("Part 5 (E): s3's criterion rho'_D(0) = 0 against the Q24 part of S")
I_, R_, S_ = histories._Id, histories._Rd, histories._Sd
cls = histories.class_of
orbs = histories.q24_orbits()
check(all(data[cls(I_(D))] == data[D] and data[cls(R_(D))] == data[D] for D in classes),
      "I and R fix the whole observed tuple (a, p, q, m1) on every class")
check(all(data[cls(S_(D))][0] == data[D][0] for D in classes), "S fixes a (the P5 line) on every class")
Sfix = {D for D in classes if data[cls(S_(D))][1:3] == data[D][1:3]}
orbs_fix = [o for o in orbs if set(o) <= Sfix]
check(len(Sfix) == 432 and len(orbs_fix) == 54 and all(set(o) <= Sfix or not (set(o) & Sfix) for o in orbs),
      "S fixes the P3 lines (p, q) on exactly 432 classes = 54 whole Q24 orbits, and moves them on the other 336 "
      "(42 orbits): the observed pencil is not Q24-invariant in general")
check(all(data[cls(S_(D))][3] == data[D][1] - data[D][3] for D in Sfix),
      "where S fixes the P3 lines it maps m1 to p - m1, i.e. swaps the two P3 weights w+ <-> w-")
check(SEL <= Sfix, "the bridge orbit lies in the S-fixed part (its observed pencil is Q24-invariant)")
Z = {D for D in classes if data[D][3] / 18 == data[D][0] / 16}
Zeq = {D for D in classes if data[D][3] == data[D][1] / 2}
Zsym = {D for D in classes if 4 * data[D][1] == 9 * data[D][0]}
check(Z == SEL, "Z = {rho'_D(0) = 0} = {m1/18 = a/16} is exactly the bridge orbit (= s3 B4)")
check(len(Zeq) == 272, "the equal-weight set {m1 = p/2} has 272 classes (= Q82's (4,2,2,0) count)")
check(Z <= Zeq, "Z lies in the equal-weight set (S fixes m1 on Z)")
Zorb = set()
for o in orbs:
    if sum(data[D][3] / 18 - data[D][0] / 16 for D in o) == 0:
        Zorb |= set(o)
check(Zorb == SEL, "the Q24-orbit average of rho'_D(0) = (9/8)(m1/18 - a/16) vanishes on exactly one orbit, the bridge "
      "orbit: s3's criterion and its Q24-symmetrisation select the same 8 classes")
check(Zsym == SEL, "the unweighted P3 form 4p = 9a (a/16 = (mu+ + mu-)/36) also holds on exactly the bridge orbit")
# first-moment reading on Z: Sᵀ Abar S = (1/12) Sᵀ H S on both channels
check(all(data[D][0] == Fr(16, 12) and data[D][3] == Fr(18, 12) for D in Z),
      "on Z: a = 16/12, m1 = 18/12, so U_hᵀ K_c U_h = (1 + c/12) U_hᵀ H U_h exactly for every c: on the first moment of "
      "the hidden source, switching on c is a kinetic rescaling kappa = 1 + c/12")

# ------------------------------------------------------------------------------------------------ Part 6
print("Part 6: every level crossing of K_c on the bridge orbit (all 64 modes, observed or not), exact")
import flint  # noqa: E402

xs = sp.symbols("x")
A0 = A240(D0)
lines = {}                                           # (h, lambda) -> multiplicity
for k in range(7):
    cols = [m for m in range(N) if pc[m] == k]
    Ck = W[:, cols].T @ A0 @ W[:, cols]              # = 64·240 · (compression of Abar to Walsh k, orthonormal basis)
    M = flint.fmpq_mat(len(cols), len(cols), [flint.fmpq(int(v), 64 * 240) for v in Ck.flatten()])
    cpoly = M.charpoly()
    coeffs = [sp.Rational(int(cf.p), int(cf.q)) for cf in cpoly.coeffs()]
    P = sp.Poly(list(reversed(coeffs)), xs)
    rts = sp.roots(P)
    check(sum(rts.values()) == len(cols), f"Walsh {k}: Abar spectrum found exactly ({len(cols)} roots, all in Q or Q(sqrt5))")
    for lam, mlt in rts.items():
        key = (2 * k * (6 - k), sp.nsimplify(lam))
        lines[key] = lines.get(key, 0) + mlt
obs = {(0, sp.Integer(1)): "parity", (16, sp.Rational(4, 3)): "P5", (18, sp.Rational(27, 20)): "P3-",
       (18, sp.Rational(33, 20)): "P3+"}
check(all(o in lines for o in obs) and lines[(16, sp.Rational(4, 3))] == 4 and lines[(18, sp.Rational(27, 20))] == 4
      and lines[(18, sp.Rational(33, 20))] == 4 and lines[(0, sp.Integer(1))] == 1,
      f"bridge orbit: {len(lines)} distinct lines h + c lambda; the observed ones are parity (0,1), P5 (16,4/3)^4, "
      "P3- (18,27/20)^4, P3+ (18,33/20)^4 (= s2 c-fibre table, orbit 1)")
cross = []
keys = sorted(lines, key=lambda t: (t[0], float(t[1])))
for i, (h1, l1) in enumerate(keys):
    for (h2, l2) in keys[i + 1:]:
        if l1 == l2:
            continue
        cstar = sp.nsimplify(sp.Rational(h2 - h1) / (l1 - l2))
        if sp.simplify(cstar) > 0:
            kind = sum(1 for t in ((h1, l1), (h2, l2)) if t in obs)
            cross.append((cstar, (h1, l1), (h2, l2), kind))
kinds = Counter(cr[3] for cr in cross)
print(f"     {len(cross)} crossings at c > 0: observed-observed {kinds[2]}, observed-dark {kinds[1]}, dark-dark {kinds[0]}")
for cstar, t1, t2, kind in sorted(cross, key=lambda z: float(z[0])):
    if kind == 1:
        print(f"       observed-dark wall c = {cstar} (~{float(cstar):.4f}): {obs.get(t1, t1)} meets {obs.get(t2, t2)}")
check(kinds[2] == 0, "bridge orbit: no two observed lines cross at any c > 0 (= Part 4 (c), now inside the full spectrum)")
od = sorted({cr[0] for cr in cross if cr[3] == 1}, key=float)
r5 = sp.sqrt(5)
od_expected = sorted([sp.Rational(40, 33), sp.Rational(40, 27), sp.Rational(24, 7), sp.Rational(120, 17),
                      sp.Rational(40, 3), sp.Rational(120, 7), sp.Integer(40), sp.Integer(48),
                      6 / (sp.Rational(1, 2) + r5 / 15), 6 / (sp.Rational(1, 2) - r5 / 15),
                      8 / (sp.Rational(29, 60) + r5 / 15), 8 / (sp.Rational(29, 60) - r5 / 15),
                      8 / (sp.Rational(11, 60) + r5 / 15), 8 / (sp.Rational(11, 60) - r5 / 15)], key=float)
check(len(lines) == 18 and len(cross) == 38 and kinds[1] == 14 and kinds[0] == 24,
      "bridge orbit: 18 distinct lines, 38 crossings at c > 0 (0 observed-observed, 14 observed-dark, 24 dark-dark)")
dark_mult = {(16, sp.Integer(3)): 1, (16, sp.Rational(29, 15)): 5, (16, sp.Rational(7, 5)): 5,
             (16, sp.Rational(3, 2)): 4, (16, sp.Rational(22, 15)): 5, (16, sp.Rational(2, 3)): 1}
check(all(lines.get(kk) == v for kk, v in dark_mult.items())
      and all(lines.get((10, sp.nsimplify(sp.Rational(11, 6) + s * r5 / 15))) == 3 for s in (1, -1)),
      "bridge orbit: the dark lines met by observed lines have multiplicities (16,3)x1, (16,29/15)x5, (16,7/5)x5, "
      "(16,3/2)x4, (16,22/15)x5, (16,2/3)x1, (10, 11/6 +- sqrt5/15)x3 each")
check(len(od) == 14 and all(sp.simplify(u - v) == 0 for u, v in zip(od, od_expected)),
      "bridge orbit: the observed-dark walls are exactly 14 distinct values (8 rational, 6 in Q(sqrt5)), listed in RESULT.md; "
      "Q85's 40/3 and 48 are two of them")
check(lines.get((0, sp.Integer(0))) == 1 and all(sp.simplify(l) > 0 for (h, l) in lines if (h, l) != (0, sp.Integer(0))),
      "bridge orbit: every one of the 64 modes except the constant history (line (0, 0), multiplicity 1) has slope > 0, "
      "so every eigenvalue of K_c except 0 is strictly increasing in c (Theorem 3(a) extends to the full spectrum)")
par_walls = [cr for cr in cross if (0, sp.Integer(1)) in (cr[1], cr[2])]
check(len(par_walls) == 1 and par_walls[0][0] == 48,
      "bridge orbit: the parity line meets exactly one line at c > 0, the Walsh-4 bottom (16, 2/3), at c = 48 (the gap wall)")
NCROSS = len(cross)

if NEG:
    check(coll[D0] != (), "NEGATIVE CONTROL: asserts an observed-line collision on the bridge orbit (false; must exit 1)")
print(f"\nALL {NCHK} CHECKS PASSED in {time.time() - T0:.1f} s (sandbox or CI; exact integer/rational/symbolic arithmetic)")
