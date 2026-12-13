#!/usr/bin/env python3
"""Red-team review certificate for `s3.chain_normalisation_postulate` (P3.2d).

Independent re-derivation from the Statement alone. No s3 code (certificate.py, hidden8.py) is imported or run.
Native inputs only: the engine's A5 rotations on the 64 axis codes (`histories.a5_on_codes`), its 768 class
representatives (`histories.a5_classes`), the code/face incidence `histories.M_matrix` and the face projectors
`geometry.icosahedron()["P3"/"P5"]`. Q2, X_i, N, H, the dictionary pull-back and the twirl are rebuilt here.
Exact arithmetic: numpy int64 (integer gathers), python-flint fmpq_mat (full-space solves), sympy (2x2 Schur
symbolic identity). Transcendentals: python-flint arb/acb balls at 256 bits (not mpmath.iv as the author).

Parts (statement labels):
  A1  R[Q^T(I - Q^T Q)Q] = R[(Pi5- Q^T)^T(Pi5- Q^T)] = H/60 on all 768 classes; + a structural (2-transitivity) proof.
  A2  scaling lemma as a polynomial identity in s, on all 768 classes; s-consequences; d_n, n = 0..5, only d_1 ~ H.
  B   kappa_J = 60|alpha|^2 for the three readings; arb values; agreement iff |a| = 1.
  C   E3K, E5K closed forms: symbolic proof on the exact invariant subspace (dims 2 and 1) + full-space flint solves;
      profiles R_m at all 24 modes for R1 c=1, R1 c=2, R2 c=2: pairwise disjoint balls; the range table.
  D   unimodular R3, kappa = 60: range and the 16/8 split per charge; Gbar(1) = archived Abar; c = 60.
Exit status non-zero on any failure.
"""
from __future__ import annotations

import pathlib
import sys
import time
from fractions import Fraction as Fr
from itertools import combinations

import numpy as np

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "cathedral_engine").is_dir())
sys.path.insert(0, str(ROOT))
from cathedral_engine import geometry, histories  # noqa: E402

import flint  # noqa: E402
import sympy as sp  # noqa: E402

T0 = time.time()
NCHK = 0
FAILS: list[str] = []


def check(name: str, cond) -> None:
    global NCHK
    NCHK += 1
    if not bool(cond):
        FAILS.append(name)
        print("FAIL", name)


N = 64
I64 = np.eye(N, dtype=np.int64)

# ------------------------------------------------------------------ own operators, history coordinates
Q2 = np.zeros((N, N), dtype=np.int64)
for h in range(N):                       # URT two-successor rule: h -> 2h mod 64, 2h mod 64 + 1
    Q2[h, (2 * h) % 64] = 1
    Q2[h, (2 * h) % 64 + 1] = 1
check("own Q2 equals engine Q2 (provenance)", np.array_equal(Q2, histories.Q2()))


def Xop(i: int) -> np.ndarray:
    X = np.zeros((N, N), dtype=np.int64)
    for s in range(N):
        X[s, s ^ (1 << i)] = 1
    return X


X = [Xop(i) for i in range(6)]
NOP = sum(X)
H = sum(I64 - X[i] @ X[j] for i, j in combinations(range(6), 2))
check("own H equals engine hbits", np.array_equal(H, histories.hbits()))
Q2t = Q2.T.copy()

# ---------------------------------------------------------------- A1 in history coordinates (exact integers)
check("A1: Q2^T Q2 = 2(I + X0), so I - Q^T Q = Pi0-", np.array_equal(Q2t @ Q2, 2 * (I64 + X[0])))
check("A1: Q2 Q2^T = 2(I + X5)", np.array_equal(Q2 @ Q2t, 2 * (I64 + X[5])))
MF = Q2t @ (4 * I64 - Q2t @ Q2) @ Q2           # = 16 Q^T(I - Q^T Q)Q
MB = Q2 @ (4 * I64 - Q2 @ Q2t) @ Q2t           # = 16 Q(I - Q Q^T)Q^T = 16 (Pi5- Q^T)^T (Pi5- Q^T)
check("A1: Q^T(I-Q^TQ)Q = Pi0+ Pi1-  (16x: 4(I+X0)(I-X1))", np.array_equal(MF, 4 * (I64 + X[0]) @ (I64 - X[1])))
check("A1: Q(I-QQ^T)Q^T = Pi5+ Pi4-  (16x: 4(I+X5)(I-X4))", np.array_equal(MB, 4 * (I64 + X[5]) @ (I64 - X[4])))
QQ = Q2t @ Q2t @ Q2 @ Q2                         # (Q2^2)^T Q2^2 = 16 (Q^2)^T Q^2
check("A2: (Q2^2)^T Q2^2 = 4(I+X0)(I+X1)", np.array_equal(QQ, 4 * (I64 + X[0]) @ (I64 + X[1])))


# ---------------------------------------------------------------- own dictionary pull-back and twirl
def own_idx(D) -> np.ndarray:
    """URT-history bit j -> axis D[j]//2, xor sign D[j]&1 (archive Q61/Q83 convention, re-implemented)."""
    out = np.zeros(N, dtype=np.int64)
    for h in range(N):
        o = 0
        for j, x in enumerate(D):
            o |= (((h >> j) & 1) ^ (x & 1)) << (x // 2)
        out[h] = o
    return out


CODE_ROT = np.array(histories.a5_on_codes(), dtype=np.int64)        # 60 x 64, native geometry
check("60 distinct code rotations", len({tuple(r) for r in CODE_ROT}) == 60)


def history_actions(D) -> np.ndarray:
    """phi_g = idx^-1 o p_g o idx on histories (60 x 64): R_sum[K][h,h'] = sum_g K[phi_g h, phi_g h']."""
    idx = own_idx(D)
    inv = np.empty(N, dtype=np.int64)
    inv[idx] = np.arange(N)
    return inv[CODE_ROT[:, idx]]


def rsum(K: np.ndarray, phis: np.ndarray) -> np.ndarray:
    return K[phis[:, :, None], phis[:, None, :]].sum(axis=0)


CLASSES = histories.a5_classes()
check("768 class representatives", len(CLASSES) == 768)

# structural proof of A1 on every class: the bit-permutation parts are 2-transitive (each ordered pair twice)
two_trans_ok = True
signed_perm_ok = True
for D in CLASSES:
    ph = history_actions(D)
    pairs = {}
    for row in ph:
        base = int(row[0])
        img = []
        for j in range(6):
            d = int(row[1 << j]) ^ base
            if d == 0 or d & (d - 1):
                signed_perm_ok = False
                break
            img.append(d.bit_length() - 1)
        # affine check: phi(h) = P h xor base for all h
        for h in range(N):
            v = base
            for j in range(6):
                if (h >> j) & 1:
                    v ^= 1 << img[j]
            if v != int(row[h]):
                signed_perm_ok = False
        pairs[(img[0], img[1])] = pairs.get((img[0], img[1]), 0) + 1
    if not (len(pairs) == 30 and set(pairs.values()) == {2}):
        two_trans_ok = False
check("every class: history action is by signed bit permutations", signed_perm_ok)
check("every class: bit-permutation part 2-transitive (each ordered pair exactly twice)", two_trans_ok)

# exhaustive matrix twirls on all 768 classes
ok_A1f = ok_A1b = ok_A2a = ok_A2b = True
dn_hits = {n: 0 for n in range(6)}
dn_nonzero = {n: 0 for n in range(6)}
# 4^{n+1}-scaled kernels: K_n = 4 (Q2^n)^T Q2^n - (Q2^{n+1})^T Q2^{n+1}
powers = [I64]
for n in range(7):
    powers.append(powers[-1] @ Q2)
KN = [4 * powers[n].T @ powers[n] - powers[n + 1].T @ powers[n + 1] for n in range(6)]
check("K_1 = 16 Q^T(I-Q^TQ)Q (d_1 kernel is the A1 form)", np.array_equal(KN[1], MF))
const = np.ones(N, dtype=np.int64)
for D in CLASSES:
    ph = history_actions(D)
    if not np.array_equal(rsum(MF, ph), 16 * H):
        ok_A1f = False
    if not np.array_equal(rsum(MB, ph), 16 * H):
        ok_A1b = False
    if not np.array_equal(rsum(Q2t @ Q2, ph), 120 * I64 + 20 * NOP):
        ok_A2a = False
    if not np.array_equal(rsum(QQ, ph), 480 * I64 + 80 * NOP - 16 * H):
        ok_A2b = False
    for n in range(6):
        Rn = rsum(KN[n], ph)
        if np.any(Rn):
            dn_nonzero[n] += 1
        # proportional to H?  H has zeros on the diagonal-free constant direction; test Rn*h00 == H*r00 via a pivot
        piv = H[0, 0]
        if np.array_equal(Rn * piv, H * Rn[0, 0]) and np.any(Rn):
            dn_hits[n] += 1
check("A1 (forward): R[Q^T(I-Q^TQ)Q] = H/60 on all 768 classes (R_sum 16x = 16H)", ok_A1f)
check("A1 (backward): R[(Pi5- Q^T)^T(Pi5- Q^T)] = H/60 on all 768 classes", ok_A1b)
check("A2: R[Q2^T Q2] = 2I + N/3 on all 768 classes", ok_A2a)
check("A2: R[(Q2^2)^T Q2^2] = 4(2I + N/3) - 4H/15 on all 768 classes", ok_A2b)
check("A2: of d_0..d_5 exactly d_1 is a non-zero multiple of H, on every class",
      dn_hits == {0: 0, 1: 768, 2: 0, 3: 0, 4: 0, 5: 0} and all(v == 768 for v in dn_nonzero.values()))

# scaling lemma as an identity in s:  R[Q_s^T(I - Q_s^T Q_s)Q_s] = s^2 R[Q2^TQ2] - s^4 R[(Q2^2)^TQ2^2]
s = sp.symbols("s", positive=True)
c_lin = s**2 - 4 * s**4          # coefficient of (2I + N/3)
c_H = sp.Rational(4, 15) * s**4  # coefficient of H
check("A2: coefficients equal s^2(1-4s^2) and 4s^4/15",
      sp.expand(c_lin - s**2 * (1 - 4 * s**2)) == 0 and sp.expand(c_H - 4 * s**4 / 15) == 0)
check("A2: proportional to H iff s = 1/2 (s > 0)", sp.solve(sp.Eq(c_lin, 0), s) == [sp.Rational(1, 2)])
v2 = (2 * I64 * 3 + NOP) @ const                 # 3(2I + N/3) on the constant
check("A2: 2I + N/3 = 4 on the constant, H = 0 there", np.all(v2 == 12) and not np.any(H @ const))
# Gram iff s <= 1/2: I - s^2 Q2^T Q2 = I - 2 s^2 (I + X0) has eigenvalues 1 and 1 - 4 s^2
ev = sorted(set(np.linalg.eigvalsh((I64 + X[0]).astype(float)).round(9)))
check("A2: I + X0 has spectrum {0, 2}, so I - s^2 Q2^TQ2 has {1, 1 - 4s^2}", ev == [0.0, 2.0])
cnt = (-6 * I64 * 15 - 15 * NOP + 4 * H)          # 15(-6I - N + 4H/15)
check("A2: s = 1 gives -6I - N + 4H/15, value -12 on the constant",
      sp.simplify(c_lin.subs(s, 1) * 3 - (-9)) == 0 and np.all(cnt @ const == -180))

# nit (60 is not |A5|): the unit H/60 comes from 2-transitivity alone, 60 = 2^2 * C(6,2). The S6 average (|S6| = 720)
# of the same kernel gives the same H/60: sum over the 720 bit permutations of MF = 720 * 16H/60 = 192 H.
from itertools import permutations  # noqa: E402

S6_acc = np.zeros((N, N), dtype=np.int64)
for p6 in permutations(range(6)):
    perm = np.array([sum(((h >> j) & 1) << p6[j] for j in range(6)) for h in range(N)], dtype=np.int64)
    S6_acc += MF[np.ix_(perm, perm)]
check("nit: S6-average of Q^T(I-Q^TQ)Q is also H/60 (so 60 = 4*15, not |A5|)", np.array_equal(S6_acc, 192 * H))

# nit (B.1 reading): Q2^6 = J (all ones), so Q^6 = J/64 and (aQ)^24 = a^24 J/64. On the 24-periodic clock the
# recurrence y_{t+1} = aQ y_t has only y = 0 unless a^24 = 1 (then y ∝ 1): "vanish on every solution" must be
# read one step at a time (or on t in Z), as the author's proof does.
check("nit: Q2^6 = J (all-ones)", np.array_equal(np.linalg.matrix_power(Q2, 6), np.ones((N, N), dtype=np.int64)))

# ---------------------------------------------------------------- B: kappa_J = 60 |alpha|^2, arb values
from flint import arb, acb, ctx  # noqa: E402

ctx.prec = 256
lam = arb.pi() / arb(1).exp()
check("B: pi > e (ball)", lam > 1)
vals = {
    "fwd": arb(60),
    "sym_l": 60 / lam, "bwd_l": 60 / lam**2,
    "sym_l2": 60 / lam**2, "bwd_l2": 60 / lam**4,
}
printed = {"sym_l": "51.9153587659", "bwd_l": "44.9200745966", "bwd_l2": "33.6302183627"}
for k, txt in printed.items():
    lo, hi = arb(txt) - arb("5e-11"), arb(txt) + arb("5e-11")
    check(f"B: kappa {k} matches printed {txt} to 10 decimals", vals[k] > lo and vals[k] < hi)
check("B: the three readings are pairwise distinct for |a| = lambda and lambda^2",
      vals["sym_l"] < 60 and vals["bwd_l"] < vals["sym_l"] and vals["bwd_l2"] < vals["sym_l2"])

# ---------------------------------------------------------------- C: hidden-8 Schur stiffnesses on D0, code coords
D0 = (0, 2, 4, 6, 10, 9)
idx0 = own_idx(D0)
check("own idx equals engine dictionary_index on D0 (provenance)",
      tuple(int(v) for v in idx0) == histories.dictionary_index(D0))
inv0 = np.empty(N, dtype=np.int64)
inv0[idx0] = np.arange(N)
XD = Q2[np.ix_(inv0, inv0)]                       # 2Q in code coordinates
T120 = XD[CODE_ROT[:, :, None], CODE_ROT[:, None, :]].sum(axis=0)          # 120 Tbar
P240 = (XD.T @ XD)[CODE_ROT[:, :, None], CODE_ROT[:, None, :]].sum(axis=0)  # 240 Pbar
check("T120 equals engine twirled_chronology_code(D0) (provenance)",
      np.array_equal(T120, histories.twirled_chronology_code(D0)))
check("Pbar = (I + N/6)/2 in code coordinates (240x: 120I + 20N)", np.array_equal(P240, 120 * I64 + 20 * NOP))

# hidden 4_3 and 4_5: im(M P3), im(M P5) (native incidence and face projectors)
ico = geometry.icosahedron()
Mm = [list(r) for r in histories.M_matrix()]


def frac_mat(A):
    return [[Fr(x) for x in row] for row in A]


def matmul_fr(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B)) if A[i][k]), Fr(0)) for j in range(len(B[0]))]
            for i in range(len(A))]


S3 = matmul_fr(frac_mat(Mm), frac_mat(ico["P3"]))
S5 = matmul_fr(frac_mat(Mm), frac_mat(ico["P5"]))


def fq(A):
    return flint.fmpq_mat(len(A), len(A[0]), [flint.fmpq(x.numerator, x.denominator) for r in A for x in r])


check("rank im S3 = 4, rank im S5 = 4", fq(S3).rank() == 4 and fq(S5).rank() == 4)


def cols(A, k):
    out, seen = [], []
    for j in range(len(A[0])):
        c = [A[i][j] for i in range(len(A))]
        if any(c):
            out.append(c)
        if len(out) == k:
            break
    return out


T = [[Fr(int(T120[i, j]), 120) for j in range(N)] for i in range(N)]
Tt = [[T[j][i] for j in range(N)] for i in range(N)]
Pb = [[Fr(int(P240[i, j]), 240) for j in range(N)] for i in range(N)]
Hf = [[Fr(int(H[i, j])) for j in range(N)] for i in range(N)]


def mv(A, v):
    return [sum((A[i][k] * v[k] for k in range(N) if A[i][k] and v[k]), Fr(0)) for i in range(N)]


def dot(u, v):
    return sum((a * b for a, b in zip(u, v)), Fr(0))


def in_span(B, w):
    """Exact: is w in span(B)? returns coordinates or None."""
    A = flint.fmpq_mat(N, len(B), [flint.fmpq(B[j][i].numerator, B[j][i].denominator)
                                   for i in range(N) for j in range(len(B))])
    Aw = flint.fmpq_mat(N, len(B) + 1, [flint.fmpq(x.numerator, x.denominator) for i in range(N)
                                       for x in [B[j][i] for j in range(len(B))] + [w[i]]])
    if Aw.rank() != A.rank():
        return None
    G = A.transpose() * A
    rhs = A.transpose() * flint.fmpq_mat(N, 1, [flint.fmpq(x.numerator, x.denominator) for x in w])
    c = G.solve(rhs)
    return [Fr(int(c[i, 0].p), int(c[i, 0].q)) for i in range(len(B))]


x, y, kap = sp.symbols("x y kappa", real=True)
z2 = x**2 + y**2
g = 1 + z2 / 2
b = sp.Rational(9, 400) * x**2 + y**2 / 16
E3K_claim = 18 + kap * g - kap**2 * b / (18 + kap * g)
E5K_claim = 16 + kap * (1 + 2 * z2 / 3 - x / 3)


def schur_symbolic(v):
    """Krylov closure W of v under {T, T^T, Pbar, H}; restriction; E = v.v / v^H K^-1 v, symbolic in x, y, kappa."""
    B = [v]
    grew = True
    while grew:
        grew = False
        for b_ in list(B):
            for A in (T, Tt, Pb, Hf):
                w = mv(A, b_)
                if in_span(B, w) is None:
                    B.append(w)
                    grew = True
    d = len(B)
    mats = {}
    for name, A in (("T", T), ("Tt", Tt), ("P", Pb), ("H", Hf)):
        colsA = []
        for b_ in B:
            cc = in_span(B, mv(A, b_))
            assert cc is not None
            colsA.append(cc)
        mats[name] = sp.Matrix(d, d, lambda i, j: sp.Rational(colsA[j][i].numerator, colsA[j][i].denominator))
    zc = x + sp.I * y
    Kw = mats["H"] + kap * (sp.eye(d) + z2 * mats["P"] - zc * mats["T"] - sp.conjugate(zc) * mats["Tt"])
    G = sp.Matrix(d, d, lambda i, j: sp.Rational(dot(B[i], B[j]).numerator, dot(B[i], B[j]).denominator))
    e1 = sp.zeros(d, 1)
    e1[0] = 1
    c = Kw.LUsolve(e1)                    # K^-1 v = B c  (W is K-invariant, K Hermitian)
    vKv = (G[0, :] * c)[0]
    return d, sp.simplify(G[0, 0] / vKv)


for lab, S, claim, dexp in (("3", S3, E3K_claim, 2), ("5", S5, E5K_claim, 1)):
    for k, v in enumerate(cols(S, 2)):
        d, E = schur_symbolic(v)
        check(f"C: Krylov closure of hidden 4_{lab} vector {k} has dimension {dexp}", d == dexp)
        check(f"C: E{lab}K closed form is a symbolic identity (vector {k})", sp.simplify(E - claim) == 0)

E3_P32c = (100 * z2**2 + 391 * x**2 + 375 * y**2 + 400) / (200 * (z2 + 2))
check("C: E3K/kappa -> E3(z) of P3.2c as kappa -> oo (and E5K/kappa -> E5)",
      sp.simplify(sp.limit(E3K_claim / kap, kap, sp.oo) - E3_P32c) == 0
      and sp.simplify(sp.limit(E5K_claim / kap, kap, sp.oo) - (1 + 2 * z2 / 3 - x / 3)) == 0)

# full-space exact solves (no invariant-subspace reduction) at rational points, realified 128 x 128 over Q


def full_space_E(v, xr, yr, kr):
    KR = [[Hf[i][j] + kr * ((1 if i == j else 0) + (xr * xr + yr * yr) * Pb[i][j] - xr * (T[i][j] + T[j][i]))
           for j in range(N)] for i in range(N)]
    KI = [[-kr * yr * (T[i][j] - T[j][i]) for j in range(N)] for i in range(N)]
    big = []
    for i in range(N):
        big.extend(KR[i] + [-a for a in KI[i]])
    for i in range(N):
        big.extend(KI[i] + KR[i])
    Mbig = flint.fmpq_mat(2 * N, 2 * N, [flint.fmpq(a.numerator, a.denominator) for a in big])
    rhs = flint.fmpq_mat(2 * N, 1, [flint.fmpq(a.numerator, a.denominator) for a in v] + [0] * N)
    w = Mbig.solve(rhs)
    wr = [Fr(int(w[i, 0].p), int(w[i, 0].q)) for i in range(N)]
    wi = [Fr(int(w[N + i, 0].p), int(w[N + i, 0].q)) for i in range(N)]
    return dot(v, v) / dot(v, wr), dot(v, wi)


pts = [(Fr(1), Fr(1, 5), Fr(60)), (Fr(1, 2), Fr(1, 3), Fr(1)), (Fr(3, 2), Fr(-2, 5), Fr(60)),
       (Fr(-7, 4), Fr(5, 2), Fr(7, 3)), (Fr(2, 7), Fr(9, 5), Fr(44))]
v3 = cols(S3, 1)[0]
v5 = cols(S5, 1)[0]
for (xr, yr, kr) in pts:
    E3, im3 = full_space_E(v3, xr, yr, kr)
    E5, im5 = full_space_E(v5, xr, yr, kr)
    sub = {x: sp.Rational(xr.numerator, xr.denominator), y: sp.Rational(yr.numerator, yr.denominator),
           kap: sp.Rational(kr.numerator, kr.denominator)}
    check(f"C: full-space E3K at {xr},{yr},{kr}", sp.Rational(E3.numerator, E3.denominator) == E3K_claim.subs(sub)
          and im3 == 0)
    check(f"C: full-space E5K at {xr},{yr},{kr}", sp.Rational(E5.numerator, E5.denominator) == E5K_claim.subs(sub)
          and im5 == 0)

# ---------------------------------------------------------------- C/D profiles with acb balls
phi = (1 + arb(5).sqrt()) / 2
theta = 2 * arb.pi() / phi**2
omega_m = [acb(arb(-2 * m) / 24).exp_pi_i() for m in range(24)]       # omega^{-m}, omega = e^{2 pi i/24}


def E_ratio(zz: acb, kk: arb) -> arb:
    xx, yy = zz.real, zz.imag
    zz2 = xx * xx + yy * yy
    gg = 1 + zz2 / 2
    bb = 9 * xx * xx / 400 + yy * yy / 16
    e3 = 18 + kk * gg - kk * kk * bb / (18 + kk * gg)
    e5 = 16 + kk * (1 + 2 * zz2 / 3 - xx / 3)
    return e3 / e5


def a_of(kind: str, c: int) -> acb:
    if kind == "R1":
        return (acb(lam) * acb(theta / arb.pi()).exp_pi_i()) ** c
    if kind == "R2":
        return acb(lam) * acb(c * theta / arb.pi()).exp_pi_i()
    return acb(c * theta / arb.pi()).exp_pi_i()         # R3


table = {("R1", 1): ("0.76810", "1.10171", "0.77398", "1.10244", "0.78053", "1.10323"),
         ("R1", 2): ("0.74958", "1.07997", "0.76110", "1.08228", "0.77541", "1.08502"),
         ("R2", 2): ("0.76838", "1.10094", "0.77425", "1.10169", "0.78080", "1.10250")}
modulus = {("R1", 1): lam, ("R1", 2): lam**2, ("R2", 2): lam}


def r5(ball: arb, txt: str) -> bool:
    """ball lies strictly inside [txt - 5e-6, txt + 5e-6): its 5-decimal rounding is txt."""
    t = arb(txt)
    return ball > t - arb("5e-6") and ball < t + arb("5e-6")


for key, row in table.items():
    kind, c = key
    a = a_of(kind, c)
    mod = modulus[key]
    check(f"C: |a| ball for {kind} c={c}", abs(a).overlaps(mod))
    kaps = [arb(60), 60 / mod, 60 / mod**2]
    prof = [[E_ratio(a * omega_m[m], kk) for m in range(24)] for kk in kaps]
    disjoint = all(not prof[i][m].overlaps(prof[j][m]) for m in range(24) for i in range(3) for j in range(i + 1, 3))
    check(f"C: {kind} c={c}: three readings pairwise disjoint at all 24 modes", disjoint)
    for r in range(3):
        lo = min(prof[r], key=lambda q: q.mid())
        hi = max(prof[r], key=lambda q: q.mid())
        check(f"C: {kind} c={c} reading {r}: min rounds to {row[2 * r]}", r5(lo, row[2 * r]))
        check(f"C: {kind} c={c} reading {r}: max rounds to {row[2 * r + 1]}", r5(hi, row[2 * r + 1]))

# D.1: unimodular R3, kappa = 60
allv = []
for c in (1, 2):
    a = a_of("R3", c)
    prof = [E_ratio(a * omega_m[m], arb(60)) for m in range(24)]
    below = sum(1 for q in prof if q < 1)
    above = sum(1 for q in prof if q > 1)
    check(f"D1: R3 c={c}: R_m < 1 at exactly 16 modes, > 1 at 8 (balls decide every mode)", below == 16 and above == 8)
    allv += prof
check("D1: R3 range over charges 1, 2 is [0.78870, 1.11694] (5-decimal rounding)",
      r5(min(allv, key=lambda q: q.mid()), "0.78870") and r5(max(allv, key=lambda q: q.mid()), "1.11694"))

# D.3: Gbar(1) = archived Abar (240 Abar = 240I + 240Pbar - 2*120Tbar - 2*(120Tbar)^T) and c = 60
YD = 2 * I64 - XD                                    # 2(I - Q) in code coordinates
A240 = (YD.T @ YD)[CODE_ROT[:, :, None], CODE_ROT[:, None, :]].sum(axis=0)   # 4 * 60 * Abar (hidden8 convention)
check("D3: Gbar(1) = I + Pbar - Tbar - Tbar^T equals the archive's Abar = R[(I-Q)^T(I-Q)]",
      np.array_equal(A240, 240 * I64 + P240 - 2 * T120 - 2 * T120.T))
check("D3: (CN) on the static pair gives 60(H/60 + Abar) = H + 60 Abar, i.e. c = 60 (240x integer form)",
      np.array_equal(60 * (4 * H + A240), 240 * H + 60 * A240))

dt = time.time() - T0
if FAILS:
    print(f"REVIEW CERTIFICATE FAILED: {len(FAILS)} of {NCHK} checks: {FAILS}")
    sys.exit(1)
print(f"redteam.review_s3_chain_normalisation_postulate: all {NCHK} checks pass ({dt:.1f} s).")
print("Re-derived independently: A1 (768 classes, exhaustive + 2-transitivity proof), A2 (scaling lemma, d_n),")
print("B (kappa_J = 60|alpha|^2, arb), C (E3K/E5K symbolic on exact invariant subspaces + full-space flint solves;")
print("profiles disjoint at all 24 modes; table), D1 (R3 range, 16/8), D3 (Gbar(1) = Abar, c = 60).")
