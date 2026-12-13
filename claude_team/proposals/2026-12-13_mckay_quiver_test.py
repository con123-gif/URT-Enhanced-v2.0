#!/usr/bin/env python3
"""Explorer feasibility test, 2026-12-13 (lane explorer, P1 Hopf route): the McKay-quiver Hom test.

LEAD DIRECTIVE (explorer notebook, 2026-12-07 04:30): compute Hom_2I(2 (x) V_n, V_{n+-1}) for n = 1..4, i.e. ask whether
the four even Q55 sheets sit on the affine-E8 McKay graph through the odd sheets, and whether the charged map could be a
quiver representation with the odd sheets as intermediaries.

EXACT arithmetic only: integers, Z[sqrt5]/4 for the icosians, Z[zeta] (zeta = exp(i pi/5), Phi_10) for characters and
functions on 2I.  Ranks: lower bounds by reduction modulo a prime of Z[zeta] over 11 (zeta -> 2, a ring map, so a non-zero
minor mod 11 is a non-zero minor over Z[zeta]); upper bounds by exact containment in an isotypic part whose dimension is an
exact character count.  No floating point in any assertion.  No fitted or measured input.  No random or synthetic
operator: every object is built from the 120 icosians.  delta* and delta_cl do not enter.

Native objects (as in 2026-12-06_hopf_section_product_test.py, Q55, hopf_charged_carrier):
  2I      the 120 icosians; left multiplication = A5 rotation of the Hopf base (centre -1 acts by (-1)^n on V_n).
  z       Hopf fibre generator, Re z = phi/2, order 10.  V_n = {f : f(q z^k) = zeta^(-n k) f(q)} = Ind_<z>^2I (12-dim).
  A       600-cell adjacency (right multiplication by the 12 icosians with Re = +phi/2); L_600 = 12 - A.
  chi_2   chi_2(q) = 2 Re q: the character of the icosians' own SU(2) embedding (the spin-1/2 rep "2").
  S_+-    the 2-isotypic part of V_{+-1}: the icosians' own spinor coordinates (the tautological sections).

Tests
  T1  Character table of 2I built natively: Sym^k 2 (k = 0..5) by Clebsch-Gordan from chi_2, Galois conjugates 2', 3'
      (zeta -> zeta^3), 4 = 2 (x) 2'.  9 x 9 Gram matrix = identity exactly, sum dim^2 = 120.
  T2  2 (x) rho for every irrep: the McKay graph is the affine E8 diagram (1-2-3-4s-5-6-4-2', 3' on 6).
  T3  Sheet characters by Frobenius (exact): V_0 = 1+3+3'+5, V_+-1 = 2+4s+6, V_+-2 = 3+4+5, V_+-3 = 2'+4s+6,
      V_+-4 = 3'+4+5, V_5 = 2*6.  Odd sheets are spinorial: an A5-type source (H8 = 4+4) has Hom = 0 into every odd sheet.
  T4  McKay ladder identity chi_2 * chi_{V_n} = chi_{V_{n+1}} + chi_{V_{n-1}} on all 120 elements, every n mod 10.
  T5  THE DIRECTIVE NUMBERS: dim Hom_2I(2 (x) V_n, V_{n+1}), dim Hom_2I(2 (x) V_n, V_{n-1}) for n = 1..4:
      (5, 6), (5, 5), (5, 5), (6, 5).  Symmetry alone leaves 5-6 dimensions per arrow: it does not fix the quiver.
  T6  Native arrows: m_+-(s (x) f) = s f with s in S_+-.  Each arrow S_+- (x) V_n -> V_{n+-1} is onto (rank 12), and
      Phi_n = (m_+, m_- o R_u) : S_+ (x) V_n -> V_{n+1} + V_{n-1} (u in 2I inverting z) is a 2I-isomorphism (rank 24).
  T7  The eigenvalue-15 targets.  V_n^15 = 4-isotypic part of V_n (A = -3 there).  One native step from V_2^15 (= 4):
      into V_3 it is injective onto 6 + 2' (L = 14 and L = 6 + 6 phi); into V_1 it has rank 6 (the 2' part dies: V_1 has
      no 2').  Two native steps: the products S_+ S_+ span exactly the 3-isotypic part of V_2 (the tautological charge-2
      triplet, L = 12 - 4 phi), and S_+^2 . V_2^15 projected to V_4^15 is onto (rank 4): the unique line of
      Hom_2I(3 (x) 4, 4) (dim 1).  The singlet channel vanishes: Hom_2I(Sym^2 2, 1) = 0 and Lambda^2 acts as zero.
  T8  Structural obstruction (executed finite check of its one input): a pointwise-multiplication path of any length
      is multiplication by a polynomial p in the icosian coordinates; it commutes with the left 2I action iff p is
      left-invariant, i.e. constant on 2I (checked: the left-invariant functions on 2I are the constants), and a non-zero
      constant has charge 0.  So no native McKay path gives a non-zero 2I-equivariant linear map V_m -> V_n with m != n,
      although Hom_2I(V_2^15, V_4^15) = 1.  A charge-changing equivariant map needs an uncontracted 2 or 3 index, or a
      right-acting operator.
  T9  The right-acting route, executed: conjugation by z splits the 12 600-cell edges at 1 into the 2 fibre edges
      {z, z^-1} and two 5-orbits.  The fibre-Fourier modes Y_m(O) = sum_j omega^(m j) R_{z^j s z^-j} (omega = zeta^2)
      map V_n -> V_{n+2m}, commute with the left 2I action and with A.  Y_1 : V_2^15 -> V_4^15 is an isomorphism for
      both orbits; the two agree up to a 5th root of unity; Y_1^dag Y_1 = 10 - 5 phi = 5/phi^2 on V_2^15 (exact, l2 on
      2I).  Y_-1 kills V_2^15; Y_1 : V_4^15 -> V_-4^15 (umklapp) is an isomorphism.
Executed in the sandbox only (not registered with team CI: a proposal is not a result).
Prints what it established; exits non-zero on any failure.  Run: python 2026-12-13_mckay_quiver_test.py
"""
import itertools
import sys

import numpy as np

try:
    from flint import nmod_mat
except ImportError:          # pragma: no cover
    nmod_mat = None

FAIL = []


def check(cond, msg):
    print(("  ok    " if cond else "  FAIL  ") + msg)
    if not cond:
        FAIL.append(msg)


# ----------------------------------------------------------------------------------------------- icosians, exact
# a coordinate is a pair (a, b) meaning (a + b sqrt5)/4
Z0 = (0, 0)


def m2(x, y):
    return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def add2(*xs):
    return (sum(x[0] for x in xs), sum(x[1] for x in xs))


def neg2(x):
    return (-x[0], -x[1])


def qmul_raw(p, q):
    a, u1, u2, u3 = p
    b, v1, v2, v3 = q
    return (add2(m2(a, b), neg2(m2(u1, v1)), neg2(m2(u2, v2)), neg2(m2(u3, v3))),
            add2(m2(a, v1), m2(b, u1), m2(u2, v3), neg2(m2(u3, v2))),
            add2(m2(a, v2), m2(b, u2), m2(u3, v1), neg2(m2(u1, v3))),
            add2(m2(a, v3), m2(b, u3), m2(u1, v2), neg2(m2(u2, v1))))


def qmul4(p, q):
    r = qmul_raw(p, q)
    assert all(c[0] % 4 == 0 and c[1] % 4 == 0 for c in r)
    return tuple((c[0] // 4, c[1] // 4) for c in r)


def qconj(p):
    return (p[0], neg2(p[1]), neg2(p[2]), neg2(p[3]))


els = []
for i in range(4):
    for s in (1, -1):
        v = [Z0] * 4
        v[i] = (4 * s, 0)
        els.append(tuple(v))
for sg in itertools.product((1, -1), repeat=4):
    els.append(tuple((2 * s, 0) for s in sg))
BASE = [(0, 0), (2, 0), (1, 1), (-1, 1)]          # 0, 1/2, phi/2, 1/(2 phi)   (scale 4)
for p in itertools.permutations(range(4)):
    if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2:
        continue
    for sg in itertools.product((1, -1), repeat=3):
        it = iter(sg)
        v = []
        for pos in range(4):
            val = BASE[p[pos]]
            if val == (0, 0):
                v.append((0, 0))
            else:
                t = next(it)
                v.append((t * val[0], t * val[1]))
        els.append(tuple(v))
N = len(els)
idx = {e: i for i, e in enumerate(els)}
print("T0  the binary icosahedral group 2I, exact")
check(N == 120 and len(idx) == 120, "120 distinct icosians")
check(all(add2(*[m2(c, c) for c in e]) == (16, 0) for e in els), "all unit norm (exact in Z[sqrt5])")
mult = np.array([[idx[qmul4(a, b)] for b in els] for a in els], dtype=np.int64)   # KeyError = not closed
E_ID = idx[((4, 0), Z0, Z0, Z0)]
MINUS1 = idx[((-4, 0), Z0, Z0, Z0)]
inv = np.array([idx[qconj(e)] for e in els])
check(all(mult[i, inv[i]] == E_ID for i in range(N)), "closed under multiplication; conj = inverse")


def power(i, k):
    r = E_ID
    for _ in range(k):
        r = mult[r, i]
    return int(r)


z = next(i for i in range(N) if els[i][0] == (1, 1))       # Re z = phi/2
zi = [power(z, k) for k in range(10)]
check(len(set(zi)) == 10 and power(z, 10) == E_ID and zi[5] == MINUS1, "z has order 10 and z^5 = -1")
ZPOW = {zi[k]: k for k in range(10)}
NBR = [i for i in range(N) if els[i][0] == (1, 1)]          # the 12 600-cell neighbours of 1 (Re = +phi/2)
check(len(NBR) == 12, "12 icosians with Re = phi/2 (600-cell degree 12)")
check(sorted(int(mult[g, mult[s, inv[g]]]) for s in NBR for g in [0]) == sorted(NBR)
      and all(sorted(int(mult[g, mult[s, inv[g]]]) for s in NBR) == sorted(NBR) for g in range(N)),
      "the 12 neighbours form one conjugacy class (so A is central: it commutes with left and right translations)")

# ------------------------------------------------------------------------------------------------- Z[zeta], exact
ZP = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (-1, 1, -1, 1),
      (-1, 0, 0, 0), (0, -1, 0, 0), (0, 0, -1, 0), (0, 0, 0, -1), (1, -1, 1, -1)]   # zeta^m, m = 0..9


def zmul(x, y):
    """Product in Z[zeta] (Phi_10 = x^4 - x^3 + x^2 - x + 1) of arrays (..., 4); broadcasting allowed."""
    c = [0] * 7
    for i in range(4):
        for j in range(4):
            c[i + j] = c[i + j] + x[..., i] * y[..., j]
    return np.stack([c[0] - c[4] - c[5], c[1] + c[4] - c[6], c[2] - c[4], c[3] + c[4]], axis=-1)


def zc(t):
    return np.array(t, dtype=object)


def zint(k):
    return zc((k, 0, 0, 0))


check(all(tuple(zmul(zc(ZP[a]), zc(ZP[b]))) == ZP[(a + b) % 10] for a in range(10) for b in range(10)),
      "Z[zeta] table: zeta^a zeta^b = zeta^(a+b mod 10)")
PHI = zc((1, 0, 1, -1))            # phi = zeta + zeta^-1 = 1 + zeta^2 - zeta^3
check(tuple(zmul(PHI, PHI)) == tuple(PHI + zint(1)), "phi^2 = phi + 1 in Z[zeta]")


def sigma(x):
    """Galois automorphism zeta -> zeta^3 of Q(zeta); it sends phi -> 1 - phi (sqrt5 -> -sqrt5)."""
    out = zint(0)
    for i in range(4):
        out = out + int(x[i]) * zc(ZP[(3 * i) % 10])
    return out


check(tuple(sigma(PHI)) == tuple(zint(1) - PHI), "sigma(phi) = 1 - phi")


def ztuple(x):
    return tuple(int(t) for t in x)


# ============================================================================== T1: the character table of 2I, natively
print("T1  the 9 irreducible characters of 2I, built from chi_2(q) = 2 Re q")


def chi2_of(g):
    a, b = els[g][0]                       # Re q = (a + b sqrt5)/4, so 2 Re q = (a - b)/2 + b phi
    assert (a - b) % 2 == 0
    return zint((a - b) // 2) + b * PHI


CH = {}
c0 = np.array([zint(1) for _ in range(N)])
c1 = np.array([chi2_of(g) for g in range(N)])
syms = [c0, c1]
for k in range(1, 5):
    syms.append(zmul(c1, syms[k]) - syms[k - 1])            # 2 (x) Sym^k = Sym^(k+1) + Sym^(k-1)
CH["1"], CH["2"], CH["3"], CH["4s"], CH["5"], CH["6"] = syms
CH["2'"] = np.array([sigma(CH["2"][g]) for g in range(N)])
CH["3'"] = np.array([sigma(CH["3"][g]) for g in range(N)])
CH["4"] = zmul(CH["2"], CH["2'"])
NAMES = ["1", "2", "3", "4s", "5", "6", "4", "2'", "3'"]
DIM = {"1": 1, "2": 2, "3": 3, "4s": 4, "5": 5, "6": 6, "4": 4, "2'": 2, "3'": 3}


def ip(x, y):
    """<x, y> = (1/120) sum_g x(g) y(g^-1), returned as an int (asserts it is a rational integer)."""
    s = zmul(x, y[inv]).sum(axis=0)
    t = ztuple(s)
    assert t[1:] == (0, 0, 0) and t[0] % 120 == 0, t
    return t[0] // 120


gram_ok = all(ip(CH[a], CH[b]) == (1 if a == b else 0) for a in NAMES for b in NAMES)
check(gram_ok, "Gram matrix of the 9 characters = identity (exact): they are irreducible and distinct")
check(all(ztuple(CH[a][E_ID]) == (DIM[a], 0, 0, 0) for a in NAMES) and sum(d * d for d in DIM.values()) == 120,
      "dimensions 1,2,3,4,5,6,4,2,3; sum of squares = 120, so this is the complete table")
SPIN = {a for a in NAMES if ztuple(CH[a][MINUS1]) == (-DIM[a], 0, 0, 0)}
A5IR = {a for a in NAMES if ztuple(CH[a][MINUS1]) == (DIM[a], 0, 0, 0)}
check(SPIN == {"2", "4s", "6", "2'"} and A5IR == {"1", "3", "4", "5", "3'"},
      "spinorial (centre -1): 2, 4s, 6, 2'; A5 irreps (centre +1): 1, 3, 3', 4, 5")

# ===================================================================================== T2: the McKay graph is affine E8
print("T2  McKay graph of 2I in SU(2) (tensoring with the icosians' own 2)")
ADJ = {a: {b: ip(zmul(CH["2"], CH[a]), CH[b]) for b in NAMES} for a in NAMES}
EDGES = {frozenset(e) for e in [("1", "2"), ("2", "3"), ("3", "4s"), ("4s", "5"), ("5", "6"), ("6", "4"),
                                ("4", "2'"), ("6", "3'")]}
got = {frozenset((a, b)) for a in NAMES for b in NAMES if ADJ[a][b] > 0}
check(got == EDGES and all(ADJ[a][b] in (0, 1) for a in NAMES for b in NAMES),
      "2 (x) rho has the affine E8 edges 1-2-3-4s-5-6-4-2' with 3' on 6, all multiplicities 0/1")
check(all(2 * DIM[a] == sum(ADJ[a][b] * DIM[b] for b in NAMES) for a in NAMES),
      "dimension vector is the null vector of 2 - adjacency (affine E8 marks 1,2,3,4,5,6,4,2,3)")
print("     neighbours of the A5 irrep 4 (the eigenvalue-15 target type):",
      sorted(b for b in NAMES if ADJ["4"][b]))

# ===================================================================================== T3: the sheets V_n by Frobenius
print("T3  Hopf sheets V_n = Ind_<z>^2I chi_n, characters exact")
reps, seen = [], set()
for q in range(N):
    if q in seen:
        continue
    reps.append(q)
    seen.update(int(mult[q, zi[k]]) for k in range(10))
check(len(reps) == 12, "12 cosets q<z> (Hopf base = 12 icosahedron vertices)")


def chiV(n):
    out = np.zeros((N, 4), dtype=object)
    for g in range(N):
        s = zint(0)
        for r in reps:
            h = int(mult[inv[r], mult[g, r]])        # r^-1 g r
            if h in ZPOW:                            # g r = r z^k : diagonal entry zeta^(n k)
                s = s + zc(ZP[(n * ZPOW[h]) % 10])
        out[g] = s
    return out


CV = {n: chiV(n) for n in range(10)}
CONTENT = {n: {a: ip(CV[n], CH[a]) for a in NAMES if ip(CV[n], CH[a])} for n in range(10)}
EXPECT = {0: {"1": 1, "3": 1, "3'": 1, "5": 1}, 1: {"2": 1, "4s": 1, "6": 1}, 2: {"3": 1, "4": 1, "5": 1},
          3: {"2'": 1, "4s": 1, "6": 1}, 4: {"3'": 1, "4": 1, "5": 1}, 5: {"6": 2}}
for n in range(10):
    m = n if n <= 5 else 10 - n
    check(CONTENT[n] == EXPECT[m], "V_%+d = %s" % (n if n <= 5 else n - 10,
                                                   " + ".join(("%d*" % k if k > 1 else "") + a
                                                              for a, k in CONTENT[n].items())))
check(all(ztuple(CV[n][MINUS1]) == ((-1) ** n * 12, 0, 0, 0) for n in range(10)),
      "centre -1 acts by (-1)^n: the odd sheets are purely spinorial")
H8 = 2 * CH["4"]                                   # the hidden source H8 = 4_3 + 4_5 (A5 character 2 chi_4, Q55/T3)
check(all(ip(H8, CV[n]) == 0 for n in (1, 3, 5, 7, 9)),
      "Hom_2I(H8, V_n) = 0 for every odd n: an A5-type source cannot enter an odd sheet linearly")
check([ip(H8, CV[n]) for n in (2, 8, 4, 6)] == [2, 2, 2, 2], "Hom_2I(H8, V_n) = 2 for n = +-2, +-4 (Q55 hidden images)")

# ===================================================================================== T4: the McKay ladder identity
print("T4  ladder: 2 (x) V_n = V_{n+1} + V_{n-1} (tensor identity), on all 120 elements")
check(all(all(ztuple(a) == ztuple(b) for a, b in zip(zmul(CH["2"], CV[n]), CV[(n + 1) % 10] + CV[(n - 1) % 10]))
          for n in range(10)), "chi_2 chi_{V_n} = chi_{V_{n+1}} + chi_{V_{n-1}} for every n mod 10")

# ===================================================================================== T5: the directive's Hom dimensions
print("T5  LEAD DIRECTIVE: dim Hom_2I(2 (x) V_n, V_{n+-1}), n = 1..4")
HOM = {}
for n in range(1, 5):
    up = ip(zmul(CH["2"], CV[n]), CV[(n + 1) % 10])
    dn = ip(zmul(CH["2"], CV[n]), CV[(n - 1) % 10])
    HOM[n] = (up, dn)
    print("     n = %d:  Hom(2 (x) V_%d, V_%d) = %d,  Hom(2 (x) V_%d, V_%d) = %d" % (n, n, n + 1, up, n, n - 1, dn))
check(HOM == {1: (5, 6), 2: (5, 5), 3: (5, 5), 4: (6, 5)},
      "(5,6), (5,5), (5,5), (6,5): every arrow space has dimension >= 5, so 2I-symmetry alone does not fix the quiver")
check(all(HOM[n][0] == ip(CV[(n + 1) % 10], CV[(n + 1) % 10]) + ip(CV[(n - 1) % 10], CV[(n + 1) % 10])
          for n in range(1, 5)),
      "each count = dim End(V_{n+1}) + dim Hom(V_{n-1}, V_{n+1}) (as the ladder identity predicts)")

# ===================================================================================== functions on 2I, projectors, ranks
P11 = 11
ZMOD = [pow(2, m, P11) for m in range(4)]          # zeta -> 2 (order 10 mod 11): a prime of Z[zeta] over 11
check(pow(2, 10, P11) == 1 and pow(2, 5, P11) == P11 - 1 and (16 - 8 + 4 - 2 + 1) % P11 == 0,
      "zeta -> 2 mod 11 respects Phi_10 (ring map Z[zeta] -> F_11)")


def red(v):
    """(120, 4) Z[zeta] vector -> list of 120 residues mod 11"""
    return [sum(int(v[q, i]) * ZMOD[i] for i in range(4)) % P11 for q in range(v.shape[0])]


def rank11(vecs):
    if not vecs:
        return 0
    rows = [red(v) for v in vecs]
    if nmod_mat is not None:
        return nmod_mat(len(rows), len(rows[0]), [x for r in rows for x in r], P11).rank()
    M = [r[:] for r in rows]                         # fallback: Gaussian elimination mod 11
    rk, col = 0, 0
    ncol = len(M[0])
    while rk < len(M) and col < ncol:
        piv = next((i for i in range(rk, len(M)) if M[i][col] % P11), None)
        if piv is None:
            col += 1
            continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = pow(M[rk][col], P11 - 2, P11)
        M[rk] = [(x * iv) % P11 for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col]:
                f = M[i][col]
                M[i] = [(x - f * y) % P11 for x, y in zip(M[i], M[rk])]
        rk += 1
        col += 1
    return rk


def delta(q):
    v = np.zeros((N, 4), dtype=object)
    v[:, :] = 0
    v[q, 0] = 1
    return v


def P10(n, v):
    """10 * (charge-n projector):  sum_k zeta^(n k) v(q z^k)."""
    out = np.zeros_like(v)
    for k in range(10):
        out = out + zmul(zc(ZP[(n * k) % 10]), v[mult[:, zi[k]]])
    return out


def E(name, v):
    """(120/dim) * isotypic projector of the left action:  sum_g chi(g) v(g^-1 q)."""
    out = np.zeros_like(v)
    ch = CH[name]
    for g in range(N):
        out = out + zmul(ch[g], v[mult[inv[g], :]])
    return out


def Aop(v):
    """600-cell adjacency: (A v)(q) = sum over the 12 neighbours s of v(q s)."""
    out = np.zeros_like(v)
    for s in NBR:
        out = out + v[mult[:, s]]
    return out


def Rop(u, v):
    """right translation (R_u v)(q) = v(q u): commutes with the left 2I action."""
    return v[mult[:, u]]


def same(x, y):
    return all(int(a) == int(b) for a, b in zip(np.asarray(x).ravel(), np.asarray(y).ravel()))


def iszero(v):
    return all(int(t) == 0 for t in np.asarray(v).ravel())


def charge_ok(n, v):
    """exact: v(q z) = zeta^(-n) v(q) for all q"""
    return same(v[mult[:, z]], zmul(zc(ZP[(-n) % 10]), v))


def basis_of(gen, want):
    """greedy independent subset (mod-11 rank) of generated vectors"""
    out = []
    for v in gen:
        if rank11(out + [v]) > len(out):
            out.append(v)
        if len(out) == want:
            break
    return out


# ===================================================================================== T6: the native arrows
print("T6  native arrows: multiplication by the icosians' spinor coordinates S_+- (the 2-parts of V_+-1)")
Sp = basis_of((E("2", P10(1, delta(q))) for q in range(N)), 2)
Sm = basis_of((E("2", P10(-1, delta(q))) for q in range(N)), 2)
check(len(Sp) == 2 and len(Sm) == 2 and all(charge_ok(1, s) for s in Sp) and all(charge_ok(-1, s) for s in Sm),
      "S_+ (charge +1) and S_- (charge -1) are 2-dimensional (= mult 1 x dim 2: exact containment, rank 2 mod 11)")
check(all(same(E("2", s), zmul(zint(60), s)) for s in Sp + Sm), "E_2 s = (120/2) s exactly: S_+- lie in the 2-isotypic parts")
VB = {n: [P10(n, delta(r)) for r in reps] for n in range(-5, 6)}          # a basis of V_n (disjoint coset supports)
arrows_onto = True
for n in range(10):
    nn = n if n <= 5 else n - 10
    up = [zmul(s, f) for s in Sp for f in VB[nn]]
    dn = [zmul(s, f) for s in Sm for f in VB[nn]]
    ok_up = rank11(up) == 12 and all(charge_ok(nn + 1, x) for x in up[:3])
    ok_dn = rank11(dn) == 12 and all(charge_ok(nn - 1, x) for x in dn[:3])
    arrows_onto = arrows_onto and ok_up and ok_dn
check(arrows_onto, "for every n mod 10: m_+ : S_+ (x) V_n -> V_{n+1} and m_- : S_- (x) V_n -> V_{n-1} are onto (rank 12)")
u = next(i for i in range(N) if int(mult[mult[i, z], inv[i]]) == zi[9] and els[i][0] == Z0)
check(int(mult[mult[u, z], inv[u]]) == zi[9], "u in 2I (order 4) with u z u^-1 = z^-1, so R_u maps V_n -> V_-n")
J = [Rop(u, s) for s in Sp]
check(all(charge_ok(-1, x) for x in J) and rank11(J) == 2 and all(same(E("2", x), zmul(zint(60), x)) for x in J),
      "R_u S_+ = S_- (a 2I-isomorphism S_+ = S_-, native)")
iso_ok = True
for n in range(10):
    nn = n if n <= 5 else n - 10
    joint = [np.concatenate([zmul(s, f), zmul(Rop(u, s), f)]) for s in Sp for f in VB[nn]]
    iso_ok = iso_ok and rank11(joint) == 24
check(iso_ok, "Phi_n = (m_+, m_- o R_u) : S_+ (x) V_n -> V_{n+1} + V_{n-1} has rank 24 = dim: the McKay ladder is "
              "realised natively, for every n mod 10")

# ===================================================================================== T7: the eigenvalue-15 targets
print("T7  where the native arrows send the eigenvalue-15 targets V_n^15 (A5 irrep 4)")
V15 = {}
for n in (2, 4, -2, -4):
    V15[n] = basis_of((E("4", P10(n, delta(q))) for q in range(N)), 4)
check(all(len(V15[n]) == 4 for n in V15), "dim V_n^15 = 4 for n = +-2, +-4 (= mult 1 x dim 4)")
check(all(same(Aop(v), zmul(zint(-3), v)) for n in V15 for v in V15[n]),
      "A = -3 (L_600 = 15) on every V_n^15 vector: the isotypic 4-part IS the Q55 eigenvalue-15 target")
one_up = [zmul(s, f) for s in Sp for f in V15[2]]        # V_2^15 -> V_3
one_dn = [zmul(s, f) for s in Sm for f in V15[2]]        # V_2^15 -> V_1
check(rank11(one_up) == 8, "S_+ . V_2^15 has rank 8: the native arrow embeds 2 (x) 4 = 6 + 2' into V_3")
check(all(same(zmul(zint(3), E("6", x)) + E("2'", x), zmul(zint(60), x)) for x in one_up),
      "S_+ . V_2^15 lies in the 6 + 2' isotypic part of V_3 (exact: 60 (e_6 + e_2') x = 60 x)")
six = [E("6", x) for x in one_up]
twp = [E("2'", x) for x in one_up]
check(rank11(six) == 6 and rank11(twp) == 2, "both components are hit: rank 6 on 6, rank 2 on 2'")
m6 = zint(-2)
m2p = zint(6) - zmul(zint(6), PHI)
check(all(same(Aop(x), zmul(m6, x)) for x in six) and all(same(Aop(x), zmul(m2p, x)) for x in twp),
      "on V_3: A = -2 on the 6-part (L = 14) and A = 6 - 6 phi on the 2'-part (L = 6 + 6 phi, irrational)")
check(rank11(one_dn) == 6 and all(iszero(E("2'", x)) for x in one_dn),
      "S_- . V_2^15 has rank 6 in V_1 (only the 6 survives; V_1 has no 2')")
S2 = [zmul(a, b) for a in Sp for b in Sp]
check(rank11(S2) == 3 and all(same(E("3", x), zmul(zint(40), x)) for x in S2) and all(charge_ok(2, x) for x in S2),
      "S_+ S_+ spans exactly the 3-isotypic part of V_2 (rank 3, dim 3): the tautological charge-2 triplet")
check(all(same(Aop(x), zmul(zmul(zint(4), PHI), x)) for x in S2),
      "on that triplet A = 4 phi (L = 12 - 4 phi): it is not in the 15 sector")
check(ip(zmul(CH["2"], CH["2"]), CH["1"]) == 1 and ip(CH["3"], CH["1"]) == 0,
      "2 (x) 2 = 1 + 3; the singlet is Lambda^2, which pointwise multiplication kills (commutative), and "
      "Hom_2I(Sym^2 2, 1) = 0")
two = [E("4", zmul(x, f)) for x in S2 for f in V15[2]]
check(all(charge_ok(4, x) for x in two[:4]) and rank11(two) == 4,
      "E_4 (S_+^2 . V_2^15) = V_4^15 (rank 4): the two-step native path is the unique line of Hom_2I(3 (x) 4, 4)")
check(ip(zmul(CH["3"], CH["4"]), CH["4"]) == 1, "dim Hom_2I(3 (x) 4, 4) = 1 (exact)")

# ===================================================================================== T8: the structural obstruction
print("T8  no native multiplication path gives an equivariant charge-changing linear map")
inv_funcs = rank11([sum((delta(int(mult[g, q])) for g in range(N)), np.zeros((N, 4), dtype=object)) for q in [0]])
check(all(len({int(mult[g, q]) for g in range(N)}) == N for q in range(N)) and inv_funcs == 1,
      "left 2I action on 2I is transitive: the left-invariant functions on 2I are exactly the constants (charge 0)")
check(ip(CV[2], CV[4]) == 2 and ip(CH["4"], CH["4"]) == 1,
      "yet Hom_2I(V_2, V_4) = 2 (types 4, 5) and Hom_2I(V_2^15, V_4^15) = 1: such maps exist, "
      "but not as contracted native McKay paths")

# ===================================================================================== T9: right translations
print("T9  the native equivariant charge shifters are right translations: fibre-Fourier modes of the 600-cell edges")


def conj_z(s):
    return int(mult[mult[z, s], inv[z]])


orbits, left = [], set(NBR)
while left:
    s0 = min(left)
    orb = [s0]
    t = conj_z(s0)
    while t != s0:
        orb.append(t)
        t = conj_z(t)
    orbits.append(orb)
    left -= set(orb)
check(sorted(len(o) for o in orbits) == [1, 1, 5, 5] and {o[0] for o in orbits if len(o) == 1} == {zi[1], zi[9]},
      "conjugation by z splits the 12 edges at 1 into the 2 fibre edges {z, z^-1} and two 5-orbits O_a, O_b")
FIVE = [o for o in orbits if len(o) == 5]


def Y(orb, m, v):
    """Y_m(O) = sum_j omega^(m j) R_{s_j}, s_j = z^j s_0 z^-j, omega = zeta^2: maps V_n -> V_{n+2m}, commutes with the
    left 2I action (right translations do) and with A (A is central)."""
    out = np.zeros_like(v)
    for j, s in enumerate(orb):
        out = out + zmul(zc(ZP[(2 * m * j) % 10]), Rop(s, v))
    return out


Ya = [Y(FIVE[0], 1, v) for v in V15[2]]
Yb = [Y(FIVE[1], 1, v) for v in V15[2]]
check(all(charge_ok(4, x) for x in Ya + Yb), "Y_1(O_a), Y_1(O_b) map V_2 into V_4 (exact charge check)")
check(all(same(Aop(x), zmul(zint(-3), x)) for x in Ya + Yb), "and keep L_600 = 15: V_2^15 -> V_4^15")
check(rank11(Ya) == 4 and rank11(Yb) == 4,
      "each is an isomorphism V_2^15 -> V_4^15 (rank 4): a NATIVE, linear, A5-equivariant charge-(+2) map on the "
      "15 sector, the line of Hom_2I(V_2^15, V_4^15) = 1")
ks = [k for k in range(10) if all(same(Yb[i], zmul(zc(ZP[k]), Ya[i])) for i in range(4))]
check(len(ks) == 1 and ks[0] % 2 == 0,
      "Y_1(O_b) = zeta^%s Y_1(O_a) exactly: the two orbits give the same operator up to a 5th root of unity "
      "(a base-point phase)" % ks)


def zconj(x):
    out = zint(0)
    for i in range(4):
        out = out + int(x[i]) * zc(ZP[(-i) % 10])
    return out


def herm(f, g):
    """<f, g> = sum_q conj(f(q)) g(q) in Z[zeta]; returned as (a, b) meaning a + b phi (asserts it is real)"""
    s = zint(0)
    for q in range(N):
        s = s + zmul(np.array([zconj(f[q])]), np.array([g[q]]))[0]
    c0, c1, c2, c3 = (int(t) for t in s)
    assert c1 == 0 and c3 == -c2, (c0, c1, c2, c3)
    return (c0 - c2, c2)


from fractions import Fraction as Fr                                  # noqa: E402


def qdiv(B, A):
    """B / A in Q(phi), both given as (x0, x1) = x0 + x1 phi"""
    a0, a1 = A
    b0, b1 = B
    nrm = a0 * a0 + a0 * a1 - a1 * a1
    return (Fr(b0 * (a0 + a1) - a1 * b1, nrm), Fr(a0 * b1 - a1 * b0, nrm))


lams = {qdiv(herm(Y(o, 1, v), Y(o, 1, v)), herm(v, v)) for o in FIVE for v in V15[2]}
lam = next(iter(lams))
check(len(lams) == 1, "Y_1^dag Y_1 = lambda on V_2^15, the same scalar for every basis vector and both orbits: "
                      "lambda = %s + %s phi (exact, Schur + unitary right translations)" % lam)
print("     (lambda is a native normalisation candidate for C11/C12; float %.6f)"
      % (float(lam[0]) + float(lam[1]) * (1 + 5 ** 0.5) / 2))
Yd = [Y(FIVE[0], -1, v) for v in V15[2]]
check(all(charge_ok(0, x) for x in Yd) and all(iszero(E("4", x)) for x in Yd) and all(iszero(x) for x in Yd),
      "Y_-1 sends V_2^15 to zero: charge 0 has no 4 (the 4 has Hopf weights +-2, +-4 only)")
Yu = [Y(FIVE[0], 1, v) for v in V15[4]]
check(all(charge_ok(-4, x) for x in Yu) and rank11(Yu) == 4,
      "Y_1 : V_4^15 -> V_-4^15 (umklapp 4 + 2 = 6 = -4 mod 10) is also an isomorphism (rank 4)")

print()
if FAIL:
    print("FAILED: %d check(s)" % len(FAIL))
    for f in FAIL:
        print("  - " + f)
    sys.exit(1)
print("McKay-quiver test: all checks passed (sandbox, exact).")
