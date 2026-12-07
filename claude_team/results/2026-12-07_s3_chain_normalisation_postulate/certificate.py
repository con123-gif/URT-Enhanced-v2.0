#!/usr/bin/env python3
"""s3.chain_normalisation_postulate -- exact certificate (runs from its own folder, exits non-zero on failure).

P3.2d: is the chain-normalisation postulate (CN) single-valued for kappa_J = w/s_H?

(CN): every quadratic form built from the URT chain enters the action as the Reynolds-averaged Gram R[D^T D] of a
defect D with unit coefficient.  The H term is the chain form of Q86; the kinetic term is the joint clock-history
defect D_a = S_f (x) I - a I (x) T of P3.2c.

  Part A  Q86 re-derived (independent code; all 768 proper-A5 classes, hence all 46,080 signed dictionaries):
          R[(Pi0- Q)^T (Pi0- Q)] = R[Q^T (I - Q^T Q) Q] = H/60, Q = Q2/2, Pi0- = I - Q^T Q a projector; the backward
          chain Q^T gives H/60 too.  Scaling lemma: for Q_s = s Q2 (s > 0),
          R[Q_s^T (I - Q_s^T Q_s) Q_s] = s^2 (1 - 4 s^2)(2I + N/3) + (4 s^4/15) H, so it is proportional to H iff
          s = 1/2 and a Gram (PSD) iff s <= 1/2: the Markov normalisation is the only one under which H is a chain form.
  Part B  the readings of "unit coefficient" for the joint defect: the recurrence fixes D_a only up to a scalar
          alpha (re-checked); forward (alpha = 1), time-symmetric (|alpha|^2 = 1/|a|), backward (alpha = 1/a) give
          kappa_J = 60, 60/|a|, 60/|a|^2 in H's integer unit; average vs sum twirl drops out.  Pairwise distinct iff
          |a| != 1.  Under the URT step (R1 a = q^c, R2 a = lam e^{ic theta}, lam = pi/e) |a| = lam^c or lam > 1.
  Part C  the hidden profile R_m = E3^K/E5^K (Schur elimination of 18 s_H + w G3(z), 16 s_H + w E5(z); z = a omega^-m),
          closed form in (kappa, x, y) re-derived from the operator facts of P3.2c (re-checked on D0); at every one of
          the 24 clock modes, for charge 1 and 2 under R1 and R2, the three (CN) readings give pairwise disjoint
          interval enclosures of R_m (mpmath.iv, 40 digits): the multi-valuedness is observable, not a relabelling.
          Under R3 (|a| = 1, archive transport) the three coincide: kappa_J = 60, and at clock mode 0, a = 1, the
          action is proportional to H + 60 Abar (so the same postulate would put c = 60).
  Part D  consolidation: the three earlier P3.2 certificates (no_native_scale_label, urt_step_clock_kinetic,
          joint_clock_history_defect) are re-executed and must exit 0.
Exact integers, Fractions and sympy decide every structural check; mpmath.iv intervals decide the transcendental ones.
No float decides any check.  No measured input.  delta_star and delta_cl are not used.
"""
from __future__ import annotations

import itertools
import pathlib
import subprocess
import sys
import time

import numpy as np
import sympy as sp
from mpmath import iv

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE.parent
ROOT = RESULTS.parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(RESULTS / "2026-12-04_s3_channel_resolved_susceptibility"))

from cathedral_engine import histories  # noqa: E402
from hidden8 import D0, build  # noqa: E402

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


# ------------------------------------------------------------------------------------------------------------ Part A
print("Part A  Q86 re-derived: H/60 is the Reynolds Gram of the second-step loss defect, on every dictionary class")
Q2h = np.array(histories.Q2(), dtype=np.int64)                      # 2Q in history coordinates
I64 = np.eye(N, dtype=np.int64)
X = [np.array([[1 if j == (i ^ (1 << b)) else 0 for j in range(N)] for i in range(N)], dtype=np.int64) for b in range(6)]
Nop = sum(X)                                                         # N = sum_i X_i (bit flips): dictionary-free
Hh = np.array(histories.hbits(), dtype=np.int64)
check(np.array_equal(Hh, 15 * I64 - sum(X[i].dot(X[j]) for i, j in itertools.combinations(range(6), 2))),
      "H = sum_{i<j} (I - X_i X_j) = 15 I - sum_{i<j} X_i X_j (engine hbits)")
G1h = Q2h.T.dot(Q2h)                                                 # 4 Q^T Q
G2h = Q2h.dot(Q2h).T.dot(Q2h.dot(Q2h))                               # 16 (Q^2)^T Q^2
check(np.array_equal(G1h, 2 * (I64 + X[0])), "Q2^T Q2 = 2(I + X_0): Q^T Q = (I + X_0)/2 =: Pi0+ (a projector)")
check(np.array_equal(G2h, 4 * (I64 + X[0]).dot(I64 + X[1])), "(Q2^2)^T Q2^2 = 4(I + X_0)(I + X_1)")
P0m2 = I64 - X[0]                                                    # 2 Pi0- = 2(I - Q^T Q)
check(np.array_equal(P0m2.dot(P0m2), 2 * P0m2) and np.array_equal(P0m2, P0m2.T),
      "Pi0- = I - Q^T Q = (I - X_0)/2 is a symmetric projector, so Q^T (I - Q^T Q) Q = (Pi0- Q)^T (Pi0- Q) is a Gram")
L16h = 4 * G1h - G2h                                                 # 16 Q^T (I - Q^T Q) Q
check(np.array_equal(L16h, (P0m2.dot(Q2h)).T.dot(P0m2.dot(Q2h))),
      "integer form: 4 Q2^T Q2 - (Q2^2)^T Q2^2 = (P Q2)^T (P Q2), P = I - X_0, i.e. Q^T(I - Q^T Q)Q = (Pi0- Q)^T(Pi0- Q)")
check(np.array_equal(L16h, 4 * (I64 + X[0]).dot(I64 - X[1])), "16 Q^T(I - Q^T Q)Q = 4(I + X_0)(I - X_1) = 16 Pi0+ Pi1-")
# backward chain Q^T: Q Q^T = (I + X_5)/2
G1b = Q2h.dot(Q2h.T)
G2b = Q2h.dot(Q2h).dot(Q2h.dot(Q2h).T)
check(np.array_equal(G1b, 2 * (I64 + X[5])) and np.array_equal(G2b, 4 * (I64 + X[5]).dot(I64 + X[4])),
      "backward chain: Q2 Q2^T = 2(I + X_5), Q2^2 (Q2^2)^T = 4(I + X_5)(I + X_4)")
L16b = 4 * G1b - G2b
PERMS = [np.array(p) for p in histories.a5_on_codes()]
check(len(PERMS) == 60, "60 code rotations")


def twirl_sum(Kh, D):
    idx = np.array(histories.dictionary_index(D))
    Y = np.zeros((N, N), dtype=np.int64)
    Y[np.ix_(idx, idx)] = Kh
    return sum((Y[np.ix_(p, p)] for p in PERMS), np.zeros((N, N), dtype=np.int64))


classes = histories.a5_classes()
check(len(classes) == 768 and D0 in classes, "768 proper-A5 dictionary classes, D0 = (0,2,4,6,10,9) among them")
okF = okB = okG = True
for D in classes:
    okF &= np.array_equal(twirl_sum(L16h, D), 16 * Hh)
    okB &= np.array_equal(twirl_sum(L16b, D), 16 * Hh)
    okG &= (np.array_equal(twirl_sum(G1h, D), 120 * I64 + 20 * Nop)
            and np.array_equal(15 * twirl_sum(G2h, D), 60 * (120 * I64 + 20 * Nop - 4 * Hh)))
check(okF, "all 768 classes: sum_g [16 Q^T(I - Q^T Q)Q]^g = 16 H, i.e. R_avg[(Pi0- Q)^T(Pi0- Q)] = H/60 (Q86 Part 1)")
check(okB, "all 768 classes: the backward chain Q^T gives the same, R_avg[(Pi5- Q^T)^T(Pi5- Q^T)] = H/60")
check(okG, "all 768 classes: R[Q2^T Q2] = 2I + N/3 and R[(Q2^2)^T Q2^2] = 8I + 4N/3 - 4H/15")
# scaling lemma, exact in s
s = sp.symbols("s", positive=True)
Ns, Hs, Is = sp.symbols("N H I")
form_s = sp.expand(s ** 2 * (2 * Is + Ns / 3) - s ** 4 * (8 * Is + 4 * Ns / 3 - 4 * Hs / 15))
check(sp.simplify(form_s - (s ** 2 * (1 - 4 * s ** 2) * (2 * Is + Ns / 3) + 4 * s ** 4 * Hs / 15)) == 0,
      "Q_s = s Q2: R[Q_s^T(I - Q_s^T Q_s)Q_s] = s^2(1 - 4s^2)(2I + N/3) + (4 s^4/15) H")
check(sp.solve(sp.Eq(s ** 2 * (1 - 4 * s ** 2), 0), s) == [sp.Rational(1, 2)],
      "proportional to H iff s = 1/2 (2I + N/3 is not a multiple of H: it is 4 on the constant, where H = 0)")
check(form_s.subs(s, sp.Rational(1, 2)) == Hs / 60, "at s = 1/2 (Markov Q = Q2/2) the form is exactly H/60")
check(all(1 - 4 * sv ** 2 >= 0 for sv in (sp.Rational(1, 4), sp.Rational(1, 2)))
      and 1 - 4 * sp.Rational(3, 5) ** 2 < 0,
      "I - s^2 Q2^T Q2 has eigenvalues 1, 1 - 4s^2: a Gram (loss) iff s <= 1/2; counting Q2 (s = 1) gives an indefinite form")
# uniqueness of the H defect among the chain losses d_n = G_n - G_{n+1}, G_n = R[(Q^n)^T Q^n], n = 0..5 (D0)
TSn = []
Qp = I64.copy()
for n in range(7):
    TSn.append(twirl_sum(Qp.T.dot(Qp), D0))                          # 60 * 4^n * G_n  (Q2^n = 2^n Q^n)
    Qp = Q2h.dot(Qp)
prop = []
for n in range(6):
    Mn = 4 * TSn[n] - TSn[n + 1]                                     # 60 * 4^(n+1) * d_n  (exact integers)
    p = np.argwhere(Hh != 0)[0]
    t_num, t_den = int(Mn[p[0], p[1]]), int(Hh[p[0], p[1]])
    prop.append(np.array_equal(Mn * t_den, Hh * t_num) and t_num != 0)
check(prop == [False, True, False, False, False, False],
      "D0: among the chain losses d_0..d_5, exactly d_1 (the second-step loss) is a non-zero multiple of H")
c_s1 = form_s.subs(s, 1)
check(sp.expand(c_s1 - (-6 * Is - Ns + sp.Rational(4, 15) * Hs)) == 0,
      "counting transfer s = 1: R[Q2^T(I - Q2^T Q2)Q2] = -6I - N + 4H/15 (negative on the constant: -12)")

# ------------------------------------------------------------------------------------------------------------ Part B
print("Part B  the readings of 'unit coefficient' for the joint defect, and kappa_J")
a, ab, al = sp.symbols("a abar alpha")
Tg = sp.Matrix([[2, -1], [3, 5]])                                    # generic non-normal integer test block
Bm = sp.Matrix(2, 2, sp.symbols("b0:4"))
sol = sp.solve(list(al * a * Tg + Bm), list(Bm), dict=True)
check(len(sol) == 1 and all(sp.simplify(sol[0][Bm[i]] + al * a * Tg[i]) == 0 for i in range(4)),
      "one-step defects alpha S_f(x)I + I(x)B vanishing on all y_t = (aT)^t y0 are exactly alpha D_a (B = -alpha a T)")
mu = sp.symbols("mu", positive=True)                                 # mu = |a|
u = {"F": sp.Integer(1), "S": 1 / mu, "B": 1 / mu ** 2}              # |alpha|^2 for forward, time-symmetric, backward
check(u["S"] * mu == 1 and u["B"] * mu ** 2 == 1,
      "normalisations: forward alpha = 1 (y_{t+1} has coefficient 1); backward alpha = 1/a (T y_t has coefficient 1); "
      "time-symmetric |alpha|^2 = 1/|a| (geometric mean)")
# (CN): action = R[(Pi0- Q)^T(Pi0- Q)] + |alpha|^2 R[D_a^H D_a] = (1/60)(H + 60|alpha|^2 Gbar_J): kappa_J = 60 |alpha|^2
sH, w, k60 = sp.symbols("s_H w k60", positive=True)
kap = {r: 60 * u[r] for r in u}
check(kap["F"] == 60 and kap["S"] == 60 / mu and kap["B"] == 60 / mu ** 2,
      "(CN) gives kappa_J = 60, 60/|a|, 60/|a|^2 (forward, time-symmetric, backward) in H's integer unit")
kap_avg = {r: u[r] / sp.Rational(1, 60) for r in u}                 # R_avg: s_H = 1/60 (H/60), w = |alpha|^2
kap_sum = {r: (60 * u[r]) / 1 for r in u}                           # R_sum = 60 R_avg: s_H = 1 (H), w = 60|alpha|^2
check(all(sp.simplify(kap_avg[r] - kap[r]) == 0 and sp.simplify(kap_sum[r] - kap[r]) == 0 for r in u),
      "average vs sum twirl: both terms scale by 60, kappa_J unchanged")
check(all(set(sp.solve(sp.Eq(kap[p], kap[q]), mu)) == {1} for p, q in (("F", "S"), ("F", "B"), ("S", "B"))),
      "the three readings coincide pairwise iff |a| = 1")
iv.dps = 40
lam = iv.pi / iv.e
check(iv.pi.a > iv.e.b and lam.a > 1, f"pi > e, lam = pi/e in {iv.nstr(lam, 18)} > 1")
for tag, m_ in (("|a| = lam (R1 c=1, R2 any c)", lam), ("|a| = lam^2 (R1 c=2)", lam ** 2)):
    vals = [60 * iv.mpf(1), 60 / m_, 60 / m_ ** 2]
    disj = all(vals[i].a > vals[j].b for i, j in ((0, 1), (1, 2)))
    check(disj, f"{tag}: kappa_J in {[iv.nstr(v, 14) for v in vals]}, pairwise disjoint (60 > 60/|a| > 60/|a|^2)")

# ------------------------------------------------------------------------------------------------------------ Part C
print("Part C  the hidden profile R_m under each reading")
d = build(D0)
H, S3, S5 = d["H"], d["S3"], d["S5"]
Sx = np.array(histories.twirled_chronology_code(D0), dtype=object)  # 120 Tbar
Xc = np.zeros((N, N), dtype=object)
idx0 = np.array(histories.dictionary_index(D0))
Xc[np.ix_(idx0, idx0)] = Q2h
XtX = Xc.T.dot(Xc)
P240 = sum((XtX[np.ix_(p, p)] for p in PERMS), np.zeros((N, N), dtype=object))   # 240 Pbar
SS3 = Sx.dot(S3)
check(eq(Sx.dot(S5), 20 * S5) and eq(Sx.T.dot(S5), 20 * S5) and eq(P240.dot(S5), 160 * S5),
      "D0: Tbar S5 = Tbar^T S5 = S5/6, Pbar S5 = (2/3) S5")
check(eq(P240.dot(S3), 120 * S3) and eq(P240.dot(SS3), 120 * SS3) and eq(S3.T.dot(SS3), np.zeros((20, 20), dtype=object)),
      "D0: Pbar = 1/2 on span{S3, Tbar S3}; S3^T Tbar S3 = 0")
check(eq(Sx.dot(SS3), -144 * S3) and eq(4 * Sx.T.dot(S3), -SS3) and eq(Sx.T.dot(SS3), 576 * S3),
      "D0: Tbar^2 S3 = -S3/100, Tbar^T S3 = -(1/4) Tbar S3, Tbar^T Tbar S3 = S3/25")
check(eq(H.dot(S5), 16 * S5) and eq(H.dot(S3), 18 * S3) and eq(H.dot(SS3), 18 * SS3), "H = 16 on im S5, 18 on the S3 block")
x, y = sp.symbols("x y", real=True)
kp = sp.symbols("kappa", positive=True)
z, zb = x + sp.I * y, x - sp.I * y
tau = sp.Matrix([[0, -sp.Rational(1, 20)], [sp.Rational(1, 5), 0]])
G3 = (1 + z * zb / 2) * sp.eye(2) - z * tau - zb * tau.T
E5 = 1 + sp.Rational(2, 3) * z * zb - (z + zb) / 6
g = 18 * sp.eye(2) + kp * G3
E3K = sp.simplify(g[0, 0] - g[0, 1] * g[1, 0] / g[1, 1])
E5K = sp.expand(16 + kp * E5)
gg = 1 + (x ** 2 + y ** 2) / 2
bb = sp.Rational(9, 400) * x ** 2 + y ** 2 / 16
E3K_closed = 18 + kp * gg - kp ** 2 * bb / (18 + kp * gg)
check(sp.simplify(E3K - E3K_closed) == 0 and sp.simplify(sp.im(sp.expand(E3K_closed))) == 0,
      "E3^K = 18 + kappa g - kappa^2 b/(18 + kappa g), g = 1 + |z|^2/2, b = 9x^2/400 + y^2/16 (real)")
check(sp.simplify(E5K - (16 + kp * (1 + sp.Rational(2, 3) * (x ** 2 + y ** 2) - x / 3))) == 0,
      "E5^K = 16 + kappa (1 + 2|z|^2/3 - x/3)")
E3lim = sp.limit(E3K_closed / kp, kp, sp.oo)
check(sp.simplify(E3lim - (100 * (x ** 2 + y ** 2) ** 2 + 391 * x ** 2 + 375 * y ** 2 + 400) / (200 * (x ** 2 + y ** 2 + 2))) == 0,
      "kappa -> oo: E3^K/kappa -> E3(z) of P3.2c (cross-check)")


def R_iv(k, X_, Y_):
    gi = 1 + (X_ ** 2 + Y_ ** 2) / 2
    bi = iv.mpf(9) / 400 * X_ ** 2 + Y_ ** 2 / 16
    e3 = 18 + k * gi - k ** 2 * bi / (18 + k * gi)
    e5 = 16 + k * (1 + iv.mpf(2) / 3 * (X_ ** 2 + Y_ ** 2) - X_ / 3)
    return e3 / e5


r_ex = sp.nsimplify(sp.simplify((E3K_closed / E5K).subs({kp: 7, x: sp.Rational(1, 3), y: sp.Rational(-2, 5)})))
r_iv = R_iv(iv.mpf(7), iv.mpf(1) / 3, iv.mpf(-2) / 5) - iv.mpf(int(r_ex.p)) / iv.mpf(int(r_ex.q))
check(r_ex.is_Rational and r_iv.a <= 0 <= r_iv.b,
      f"interval evaluator encloses the exact closed form at kappa = 7, z = 1/3 - 2i/5 (R = {r_ex})")
th = iv.pi * (3 - iv.sqrt(5))                                        # theta = 2 pi/phi^2
transports = {
    "R1 c=1 (a = q)": (lam, th), "R1 c=2 (a = q^2)": (lam ** 2, 2 * th),
    "R2 c=2 (a = lam e^{2i theta})": (lam, 2 * th),
}
summary = {}
for name, (mod, psi) in transports.items():
    ks = {r: 60 / mod ** e for r, e in (("F", 0), ("S", 1), ("B", 2))}
    ok = True
    lo, hi = {}, {}
    for m in range(24):
        ang = psi - iv.pi * iv.mpf(m) / 12
        X_, Y_ = mod * iv.cos(ang), mod * iv.sin(ang)
        Rv = {r: R_iv(ks[r], X_, Y_) for r in ks}
        ok &= all(Rv[p].b < Rv[q].a or Rv[q].b < Rv[p].a for p, q in (("F", "S"), ("F", "B"), ("S", "B")))
        for r in Rv:
            lo[r] = min(lo.get(r, 9), float(Rv[r].a))
            hi[r] = max(hi.get(r, 0), float(Rv[r].b))
    summary[name] = (lo, hi)
    check(ok, f"{name}: at all 24 modes the forward / time-symmetric / backward profiles R_m are pairwise disjoint")
    print("      ranges over m:", {r: (round(lo[r], 10), round(hi[r], 10)) for r in lo}, "(labelled float print only)")
# R3: unimodular archive transport, the readings coincide; record the single profile and the mode-0 corollary
ok3 = True
rng3 = [9, 0]
below1 = {1: 0, 2: 0}
above1 = {1: 0, 2: 0}
for c in (1, 2):
    vals = []
    for m in range(24):
        ang = c * th - iv.pi * iv.mpf(m) / 12
        X_, Y_ = iv.cos(ang), iv.sin(ang)
        piv = 18 + 60 * (1 + (X_ ** 2 + Y_ ** 2) / 2)
        e5k = 16 + 60 * (1 + iv.mpf(2) / 3 * (X_ ** 2 + Y_ ** 2) - X_ / 3)
        ok3 &= piv.a > 0 and e5k.a > 0
        Rv = R_iv(iv.mpf(60), X_, Y_)
        vals.append(Rv)
        below1[c] += int(Rv.b < 1)
        above1[c] += int(Rv.a > 1)
        rng3 = [min(rng3[0], float(Rv.a)), max(rng3[1], float(Rv.b))]
    ok3 &= any(vals[i].b < vals[j].a for i in range(24) for j in range(24))     # mode-dependent (not constant)
check(ok3, "R3 (|a| = 1, archive transport): the readings coincide, kappa_J = 60; Schur pivot and E5^K > 0 at all 24 "
      "modes (charges 1, 2), and R_m is mode-dependent")
check(below1 == {1: 16, 2: 16} and above1 == {1: 8, 2: 8},
      "R3, kappa_J = 60: R_m < 1 at exactly 16 of the 24 modes and R_m > 1 at the other 8, for each charge (intervals "
      "decide every mode)")
print(f"      R3 profile: R_m in [{rng3[0]:.10f}, {rng3[1]:.10f}] over charges 1, 2 (labelled float print of interval ends)")
A240 = d["A240"]                                                     # 240 Abar (archived chronology, D0)
I64o = np.eye(N, dtype=np.int64).astype(object)
check(eq(A240, 240 * I64o + P240 - 2 * Sx - 2 * Sx.T),
      "D0: Abar = I + Pbar - Tbar - Tbar^T, the joint Gram at a = 1 on clock mode 0 (P3.2c Part A, re-checked)")
TS = twirl_sum(L16h, D0).astype(object)                              # 960 R_avg[(Pi0- Q)^T(Pi0- Q)]
check(eq(60 * (TS + 4 * A240), 960 * H + 240 * A240),
      "mode 0, a = 1 under (CN), Markov Q: 60(R[(Pi0- Q)^T(Pi0- Q)] + Abar) = H + 60 Abar, i.e. c = 60 (exact, D0)")

# ------------------------------------------------------------------------------------------------------------ Part D
print("Part D  consolidation: the earlier P3.2 certificates re-executed")
for folder in ("2026-12-06_s3_no_native_scale_label", "2026-12-06_s3_urt_step_clock_kinetic",
               "2026-12-06_s3_joint_clock_history_defect"):
    pr = subprocess.run([sys.executable, "certificate.py"], cwd=RESULTS / folder, capture_output=True, text=True,
                        timeout=200)
    last = [ln for ln in pr.stdout.splitlines() if ln.startswith("ALL ") or ln.startswith("PASS ")]
    check(pr.returncode == 0 and last, f"{folder}: exit 0 ({last[0] if last else 'no summary'})")

print(f"ALL {NCHK} CHECKS PASSED in {time.time() - T0:.1f} s")
print("PROVED (P3.2d, D0 and all 768 classes for Part A): (CN) is not single-valued for kappa_J.")
print("  The Markov normalisation Q = Q2/2 is the only one making H a chain form (H/60 = R[(Pi0- Q)^T(Pi0- Q)]).")
print("  The joint defect's unit coefficient has three readings, kappa_J = 60, 60/|a|, 60/|a|^2: equal iff |a| = 1.")
print("  Under the URT step (|a| = pi/e or (pi/e)^2) they are distinct and give distinct hidden profiles at all 24 modes.")
print("  Only with the unimodular archive transport (R3) is kappa_J single-valued: 60 (and c = 60 at mode 0, a = 1).")
