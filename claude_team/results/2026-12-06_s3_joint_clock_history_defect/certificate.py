#!/usr/bin/env python3
"""s3.joint_clock_history_defect -- exact certificate (runs from its own folder, exits non-zero on failure).

P3.2c: does a JOINT clock-history recurrence defect D = S_f (x) I_64 - a I_24 (x) T, T = Q2/2 the window-shift transfer
(code coordinates through the Q64-selected dictionary D0, Gram averaged over the 60 code rotations, as the archive's
Abar), tie kappa = (clock weight)/s_H to the pair-flip generator H on the native hidden 8?

  Part A  structure (reading-free, D0): 120 Tbar = histories.twirled_chronology_code(D0) (cross-checked against an
          independent twirl through hidden8.code_kernel); Pbar := Reynolds[T^T T] = (6-k)/6 on Walsh weight k; Tbar
          preserves every Walsh weight, commutes with H and with all 60 code rotations; and
          Abar = I + Pbar - Tbar - Tbar^T, i.e. the archived chronology is the joint Gram at a = 1 on the static clock mode.
  Part B  the joint Gram, exactly: D^H D = I + |a|^2 I(x)T^T T - a S_b(x)T - conj(a) S_f(x)T^T (Kronecker identity,
          symbolic a, conj(a)), and plane waves block-diagonalise it: mode m gives
          Gbar(z) = I + |z|^2 Pbar - z Tbar - conj(z) Tbar^T,  z = a omega^-m.
  Part C  hidden 4_5 (Walsh 2): Tbar = Tbar^T = 1/6, Pbar = 2/3 on im S5, so im S5 is Gbar(z)-invariant and
          E5(z) = 1 + 2|z|^2/3 - Re(z)/3.
  Part D  hidden 4_3 (Walsh 3): span{S3, Tbar S3} is an 8-dim invariant block (two copies of the A5 quartet); in the
          orthonormal frame (u1 in im S3, u2 = 5 Tbar u1) Tbar = [[0,-1/20],[1/5,0]], Pbar = 1/2, and the static Schur
          elimination onto im S3 is E3(z) = (100|z|^4 + 391 x^2 + 375 y^2 + 400)/(200(|z|^2 + 2)), z = x + iy.
          Cross-checks: E3(1) = 297/200 = 1/(10/27 + 10/33) and E3(1)/E5(1) = 891/800 = lim_{c->oo} rho(c)
          (s3.channel_resolved_susceptibility); at |z| = 1 the block eigenvalues are 3/2 -+ sqrt(9 + 16 sin^2 psi)/20 and
          E5 = (5 - cos psi)/3, Q92's poles; and an independent exact 128x128 real solve of the full 64x64 Gbar(z) at
          three Gaussian-rational z (python-flint fmpq_mat) reproduces E3 and E5 and a real response.
  Part E  the obstruction: E3(-z) = E3(z) (the hidden 4_3 sees only the second clock harmonic) while
          E5(z) - E5(-z) = -2 Re(z)/3; hence (E3 - E5)(m) - (E3 - E5)(m + 12) = (2/3) Re(a omega^-m), so no constant sigma
          gives E_s(m) = f(m) + sigma h_s (h3 = 18, h5 = 16): the joint defect carries no H term with a fixed
          coefficient.  With the history energy s_H H added, the hidden values are homogeneous of degree 1 in (s_H, w),
          so every hidden ratio depends only on kappa_J = w/s_H, and the recurrence fixes the joint defect only up to a
          scalar (one-step defects alpha S_f(x)I + I(x)B killing all solutions (aT)^t y0 are alpha D).
  Part F  backward transfer T' = Q2^T/2: 120 Tbar' = (120 Tbar)^T and Pbar' = Pbar, so Gbar'(z) = Gbar(z)^T and the
          hidden responses are identical.
Exact integers, Fractions, sympy and python-flint throughout.  No float decides any check.  No measured input.
"""
from __future__ import annotations

import pathlib
import sys
import time
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE.parent / "2026-12-04_s3_channel_resolved_susceptibility"))

from cathedral_engine import histories  # noqa: E402
from hidden8 import D0, build, code_kernel, obj  # noqa: E402

T0 = time.time()
NCHK = 0
N = 64


def check(cond, msg):
    global NCHK
    if not bool(cond):
        print("FAIL:", msg)
        sys.exit(1)
    NCHK += 1
    print("  ok", msg)


def eq(A, B):
    return np.array_equal(np.asarray(A, dtype=object), np.asarray(B, dtype=object))


d = build(D0)
H, S3, S5, W, A240 = d["H"], d["S3"], d["S5"], d["W"], d["A240"]
I64 = obj(np.eye(N, dtype=np.int64))
PERMS = [np.array(p) for p in histories.a5_on_codes()]
WT = [bin(m).count("1") for m in range(N)]

# ------------------------------------------------------------------------------------------------------------ Part A
print("Part A  structure of the averaged window-shift transfer (D0)")
S = obj(histories.twirled_chronology_code(D0))                     # 120 * Tbar
X = obj(code_kernel(histories.Q2(), D0))                            # 2T (= Q2) in code coordinates
S_ind = sum((X[np.ix_(p, p)] for p in PERMS), np.zeros((N, N), dtype=object))
check(eq(S, S_ind), "120 Tbar: engine twirl == independent twirl of Q2 through hidden8.code_kernel (60 rotations)")
idx = np.array(histories.dictionary_index(D0))
Qh = obj(histories.Q2())
X0h = obj([[1 if j == (i ^ 1) else 0 for j in range(N)] for i in range(N)])
check(eq(Qh.T.dot(Qh), 2 * (I64 + X0h)), "history coordinates: Q2^T Q2 = 2(I + X_0) (so T^T T is the X_0-even projector)")
XtX = X.T.dot(X)
P240 = sum((XtX[np.ix_(p, p)] for p in PERMS), np.zeros((N, N), dtype=object))   # 240 * Pbar
PW = W.dot(P240).dot(W)                                                            # 64 * 240 * W Pbar W
check(all(PW[i, j] == 0 for i in range(N) for j in range(N) if i != j), "Pbar is diagonal in the Walsh basis")
check(all(Fr(int(PW[i, i]), 64 * 240) == Fr(6 - WT[i], 6) for i in range(N)), "Pbar = (6 - k)/6 on Walsh weight k")
check(eq(A240, 240 * I64 + P240 - 2 * S - 2 * S.T),
      "Abar = I + Pbar - Tbar - Tbar^T: the archived chronology is the joint Gram at a = 1, clock mode 0")
SW = W.dot(S).dot(W)
check(all(SW[i, j] == 0 for i in range(N) for j in range(N) if WT[i] != WT[j]), "Tbar preserves every Walsh weight")
check(eq(H.dot(S), S.dot(H)), "[H, Tbar] = 0")
check(all(eq(S[np.ix_(p, p)], S) and eq(P240[np.ix_(p, p)], P240) for p in PERMS),
      "Tbar and Pbar commute with all 60 code rotations")
check(not eq(S, S.T), "Tbar is not symmetric (the chronology current Tbar - Tbar^T is nonzero)")

# ------------------------------------------------------------------------------------------------------------ Part B
print("Part B  the joint Gram and its clock Fourier blocks")
a, ab = sp.symbols("a abar")
n_clk = 24
Sf = sp.zeros(n_clk, n_clk)
for t in range(n_clk):
    Sf[t, (t + 1) % n_clk] = 1                                       # (S_f y)_t = y_{t+1}
Sb = Sf.T
Tg = sp.Matrix([[2, -1], [3, 5]])                                    # generic non-normal integer test block
I2, I24 = sp.eye(2), sp.eye(n_clk)
Dm = sp.kronecker_product(Sf, I2) - a * sp.kronecker_product(I24, Tg)
DmH = sp.kronecker_product(Sb, I2) - ab * sp.kronecker_product(I24, Tg.T)
lhs = (DmH * Dm).applyfunc(sp.expand)
rhs = (sp.eye(2 * n_clk) + a * ab * sp.kronecker_product(I24, Tg.T * Tg) - a * sp.kronecker_product(Sb, Tg)
       - ab * sp.kronecker_product(Sf, Tg.T)).applyfunc(sp.expand)
check(lhs == rhs, "D^H D = I + |a|^2 I(x)T^T T - a S_b(x)T - conj(a) S_f(x)T^T (symbolic a, conj a; Z_24 (x) C^2)")
# plane wave v_t = omega^{mt}, omega = e^{2 pi i/24}: (S_f v)_t = omega^{m ((t+1) mod 24)}; equal to omega^m v_t
# iff m((t+1) mod 24) = m + m t (mod 24): exact integer check of the exponents, all m and t
check(all(Sf[t, (t + 1) % n_clk] == 1 and (m * ((t + 1) % n_clk) - (m + m * t)) % n_clk == 0
          for m in range(n_clk) for t in range(n_clk)),
      "plane waves: S_f (omega^{mt})_t = omega^m (omega^{mt})_t for all 24 modes, so mode m of D is omega^m - aT")
z, zb = sp.symbols("z zb")
x, y = sp.symbols("x y", real=True)
zeta = z * zb
# (omega^m - aT)^H (omega^m - aT) with |omega^m| = 1: = I + |a|^2 T^T T - z T - conj(z) T^T, z = a omega^-m
w_m = sp.symbols("w_m")                                              # stands for omega^m, with conj = 1/w_m
blockL = ((1 / w_m) * I2 - ab * Tg.T) * (w_m * I2 - a * Tg)
blockR = I2 + a * ab * Tg.T * Tg - (a / w_m) * Tg - (ab * w_m) * Tg.T
check((blockL - blockR).applyfunc(sp.simplify) == sp.zeros(2, 2),
      "mode block: (omega^m - aT)^H (omega^m - aT) = I + |z|^2 T^T T - z T - conj(z) T^T, z = a omega^-m")

# ------------------------------------------------------------------------------------------------------------ Part C
print("Part C  the hidden 4_5 channel")
check(eq(S.dot(S5), 20 * S5) and eq(S.T.dot(S5), 20 * S5), "Tbar S5 = Tbar^T S5 = S5/6")
check(eq(P240.dot(S5), 160 * S5), "Pbar S5 = (2/3) S5")
check(eq(H.dot(S5), 16 * S5) and eq(H.dot(S3), 18 * S3), "H = 16 on im S5, 18 on im S3")
E5 = 1 + sp.Rational(2, 3) * zeta - (z + zb) / 6
print("    E5(z) =", E5)

# ------------------------------------------------------------------------------------------------------------ Part D
print("Part D  the hidden 4_3 channel: the 2-copy block and its Schur elimination")
SS3 = S.dot(S3)
check(sp.Matrix(S3.tolist()).rank() == 4 and sp.Matrix(np.hstack([S3, SS3]).tolist()).rank() == 8,
      "rank S3 = 4, rank [S3, Tbar S3] = 8")
check(eq(P240.dot(S3), 120 * S3) and eq(P240.dot(SS3), 120 * SS3), "Pbar = 1/2 on span{S3, Tbar S3} (Walsh 3)")
check(eq(H.dot(SS3), 18 * SS3), "H = 18 on Tbar S3")
check(eq(S3.T.dot(SS3), np.zeros((20, 20), dtype=object)), "S3^T Tbar S3 = 0 (Tbar has zero compression on im S3)")
check(eq(S.dot(SS3), -144 * S3), "Tbar^2 S3 = -(1/100) S3")
check(eq(4 * S.T.dot(S3), -SS3), "Tbar^T S3 = -(1/4) Tbar S3")
check(eq(S.T.dot(SS3), 576 * S3), "Tbar^T Tbar S3 = (1/25) S3")
check(eq(SS3.T.dot(SS3), 576 * S3.T.dot(S3)), "|Tbar v|^2 = |v|^2/25 for v in im S3")
# orthonormal frame u1 = v/|v|, u2 = 5 Tbar v/|v| (orthogonal by the zero compression): derive the 2x2 matrices
r5, r20 = sp.Rational(1, 5), sp.Rational(1, 20)
tau = sp.Matrix([[0, -r20], [r5, 0]])     # Tbar u1 = u2/5, Tbar u2 = 5 Tbar^2 v/|v| = -u1/20
taut = sp.Matrix([[0, r5], [-r20, 0]])    # Tbar^T u1 = -(1/4)(1/5) u2, Tbar^T u2 = 5 Tbar^T Tbar v/|v| = u1/5
check(taut == tau.T, "frame matrices consistent: (Tbar^T)|block = (Tbar|block)^T")
check(tau * tau == -sp.Rational(1, 100) * sp.eye(2) and tau.trace() == 0, "block: Tbar^2 = -1/100, tr = 0, zero diagonal")
G3 = (1 + zeta / 2) * sp.eye(2) - z * tau - zb * taut
E3 = sp.factor(sp.simplify(G3.det() / G3[1, 1]))                     # 1/(u1^* G3^-1 u1) = det/g22
E3_claim = (100 * zeta ** 2 + 4 * z ** 2 + 383 * zeta + 4 * zb ** 2 + 400) / (200 * (zeta + 2))
check(sp.simplify(E3 - E3_claim) == 0, "E3(z) = (100|z|^4 + 4z^2 + 383|z|^2 + 4 conj(z)^2 + 400)/(200(|z|^2 + 2))")
E3xy = sp.simplify(E3.subs({z: x + sp.I * y, zb: x - sp.I * y}))
check(sp.simplify(E3xy - (100 * (x ** 2 + y ** 2) ** 2 + 391 * x ** 2 + 375 * y ** 2 + 400) / (200 * (x ** 2 + y ** 2 + 2))) == 0,
      "E3(x + iy) = (100|z|^4 + 391 x^2 + 375 y^2 + 400)/(200(|z|^2 + 2))")
check(E3.subs({z: 1, zb: 1}) == sp.Rational(297, 200) == 1 / (sp.Rational(10, 27) + sp.Rational(10, 33)),
      "E3(1) = 297/200 = 1/(10/27 + 10/33): the archived Abar 2+2 split 27/20, 33/20")
check(E5.subs({z: 1, zb: 1}) == sp.Rational(4, 3), "E5(1) = 4/3 = Abar on S5")
c_ = sp.symbols("c", positive=True)
rho = 27 * (3 * c_ + 40) * (11 * c_ + 120) / (800 * (c_ + 12) ** 2)
check(sp.limit(rho, c_, sp.oo) == sp.Rational(891, 800) == E3.subs({z: 1, zb: 1}) / E5.subs({z: 1, zb: 1}),
      "E3(1)/E5(1) = 891/800 = lim rho(c), c -> oo (s3.channel_resolved_susceptibility)")
psi = sp.symbols("psi", real=True)
G3u = G3.subs({z: sp.exp(sp.I * psi), zb: sp.exp(-sp.I * psi)})
lam = sp.symbols("lam")
cp = sp.expand(sp.simplify((G3u - lam * sp.eye(2)).det().rewrite(sp.cos)))
target = sp.expand((lam - sp.Rational(3, 2)) ** 2 - (9 + 16 * sp.sin(psi) ** 2) / 400)
check(sp.simplify(sp.expand_trig(cp - target)) == 0,
      "|z| = 1: block eigenvalues 3/2 -+ sqrt(9 + 16 sin^2 psi)/20 (Q92 P3 pair, independently re-derived)")
check(sp.simplify(E5.subs({z: sp.exp(sp.I * psi), zb: sp.exp(-sp.I * psi)}).rewrite(sp.cos)
                  - (5 - sp.cos(psi)) / 3) == 0, "|z| = 1: E5 = (5 - cos psi)/3 (Q92 P5 pole)")

# independent cross-check: exact real 128x128 solve of the full 64x64 Hermitian Gbar(z) = A + iB at Gaussian-rational z
import flint  # noqa: E402

TT = np.array([[Fr(int(e), 120) for e in row] for row in S], dtype=object)      # exact Fractions (no float)
PP = np.array([[Fr(int(e), 240) for e in row] for row in P240], dtype=object)
check(all(isinstance(e, Fr) for e in TT.flatten()) and all(isinstance(e, Fr) for e in PP.flatten()),
      "cross-check inputs are exact Fractions")


def full_response(zr, zi, v):
    """u^* Gbar(z)^-1 u for real v, by the real form [[A, -B],[B, A]] [p; q] = [v; 0]; returns (v.p, v.q)."""
    zeta_ = zr * zr + zi * zi
    A = I64 + zeta_ * PP - zr * (TT + TT.T)
    B = -zi * (TT - TT.T)
    big = np.block([[A, -B], [B, A]])
    Mf = flint.fmpq_mat(2 * N, 2 * N, [flint.fmpq(Fr(e).numerator, Fr(e).denominator) for e in big.flatten()])
    rhs = flint.fmpq_mat(2 * N, 1, [flint.fmpq(int(e)) for e in v] + [0] * N)
    sol = Mf.solve(rhs)
    p = [Fr(int(sol[i, 0].p), int(sol[i, 0].q)) for i in range(N)]
    q = [Fr(int(sol[N + i, 0].p), int(sol[N + i, 0].q)) for i in range(N)]
    return sum(int(v[i]) * p[i] for i in range(N)), sum(int(v[i]) * q[i] for i in range(N))


f3 = next(j for j in range(20) if any(S3[:, j]))
f5 = next(j for j in range(20) if any(S5[:, j]))
v3, v5 = S3[:, f3], S5[:, f5]
n3, n5 = sum(int(e) ** 2 for e in v3), sum(int(e) ** 2 for e in v5)
okall = True
for zr, zi in ((Fr(1, 2), Fr(1, 3)), (Fr(3, 2), Fr(-2, 5)), (Fr(-7, 4), Fr(5, 2))):
    s3r, s3i = full_response(zr, zi, v3)
    s5r, s5i = full_response(zr, zi, v5)
    sub = {z: sp.Rational(zr.numerator, zr.denominator) + sp.I * sp.Rational(zi.numerator, zi.denominator),
           zb: sp.Rational(zr.numerator, zr.denominator) - sp.I * sp.Rational(zi.numerator, zi.denominator)}
    e3, e5 = sp.nsimplify(sp.simplify(E3.subs(sub))), sp.nsimplify(sp.simplify(E5.subs(sub)))
    okall &= (s3i == 0 and s5i == 0 and sp.Rational(n3) / sp.Rational(s3r.numerator, s3r.denominator) == e3
              and sp.Rational(n5) / sp.Rational(s5r.numerator, s5r.denominator) == e5)
    print(f"    z = {zr} + {zi} i:  E3 = {e3},  E5 = {e5}  (full 64-dim solve agrees: {okall})")
check(okall, "independent exact solve of the full Gbar(z) (128x128 real form, flint) reproduces E3, E5; response real")

# ------------------------------------------------------------------------------------------------------------ Part E
print("Part E  the obstruction: no H term with a fixed coefficient, and a free weight")
check(sp.simplify(E3.subs({z: -z, zb: -zb}, simultaneous=True) - E3) == 0,
      "E3(-z) = E3(z): the hidden 4_3 sees only the second clock harmonic (modes m and m+12 alias)")
check(sp.simplify(E5 - E5.subs({z: -z, zb: -zb}, simultaneous=True) + (z + zb) / 3) == 0,
      "E5(z) - E5(-z) = -2 Re(z)/3: the hidden 4_5 sees the first harmonic")
diff = (E3 - E5) - (E3 - E5).subs({z: -z, zb: -zb}, simultaneous=True)
check(sp.simplify(diff - (z + zb) / 3) == 0,
      "(E3 - E5)(m) - (E3 - E5)(m+12) = (2/3) Re(a omega^-m): never constant over the 24 modes for a != 0")
sH, w = sp.symbols("s_H w", positive=True)
g11 = 18 * sH + w * G3[0, 0]
g22 = 18 * sH + w * G3[1, 1]
g12 = w * G3[0, 1]
g21 = w * G3[1, 0]
E3K = sp.simplify(g11 - g12 * g21 / g22)
E5K = 16 * sH + w * E5
s_ = sp.symbols("s", positive=True)
check(sp.simplify(E3K.subs({sH: s_ * sH, w: s_ * w}, simultaneous=True) - s_ * E3K) == 0
      and sp.simplify(E5K.subs({sH: s_ * sH, w: s_ * w}, simultaneous=True) - s_ * E5K) == 0,
      "with s_H H added: hidden values homogeneous of degree 1 in (s_H, w), ratios depend only on kappa_J = w/s_H")
diffK = (E3K - E5K) - (E3K - E5K).subs({z: -z, zb: -zb}, simultaneous=True)
check(sp.simplify(diffK - w * (z + zb) / 3) == 0,
      "with s_H H added: (E3 - E5)(m) - (E3 - E5)(m+12) = (2/3) w Re(a omega^-m) (no constant H coefficient either)")
al = sp.symbols("alpha")
Bm = sp.Matrix(2, 2, sp.symbols("b0:4"))
sol = sp.solve(list(al * a * Tg + Bm), list(Bm), dict=True)
check(len(sol) == 1 and all(sp.simplify(sol[0][Bm[i]] + al * a * Tg[i]) == 0 for i in range(4)),
      "one-step defects alpha S_f(x)I + I(x)B vanishing on every solution y_t = (aT)^t y0 are alpha D (B = -alpha a T)")

# ------------------------------------------------------------------------------------------------------------ Part F
print("Part F  the backward transfer Q2^T/2")
Xb = X.T
Sb_ = sum((Xb[np.ix_(p, p)] for p in PERMS), np.zeros((N, N), dtype=object))
XbtXb = Xb.T.dot(Xb)
Pb_ = sum((XbtXb[np.ix_(p, p)] for p in PERMS), np.zeros((N, N), dtype=object))
check(eq(Sb_, S.T) and eq(Pb_, P240), "T' = Q2^T/2: 120 Tbar' = (120 Tbar)^T and Pbar' = Pbar, so Gbar'(z) = Gbar(z)^T")

print(f"ALL {NCHK} CHECKS PASSED in {time.time() - T0:.1f} s")
print("PROVED (P3.2c, T = Q2/2 or Q2^T/2, D0, A5-averaged Gram): on the hidden 8 the joint clock-history defect gives")
print("  E5(z) = 1 + 2|z|^2/3 - Re z/3 and E3(z) = (100|z|^4 + 391x^2 + 375y^2 + 400)/(200(|z|^2 + 2)), z = a omega^-m;")
print("  E3 is even in z, E5 is not, so E3 - E5 is mode-dependent for every a != 0: no H term with a fixed coefficient;")
print("  with s_H H added only kappa_J = w/s_H enters, and the recurrence fixes the defect only up to a scalar.")
