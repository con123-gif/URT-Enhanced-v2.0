#!/usr/bin/env python3
r"""Q176 [derive] (Gate E; feeds Q171 and the beta-slab programme on [-9/10, -1/4]), declared P/8
level-resolved hidden readout, orbit-invariant starts.  Notation of Q167/Q168: z = L w, z' = L T w,
q = L pi_beta, Dt(w) = KL(z || q), H(w, beta) = Dt(Tw) - Dt(w).

What this certificate proves (see Q176_BETA_SHAPE.md):
  [1] LEMMA (exact rationals): the lumped dt = 1/13 bath is affine in u = x/(1+x) = 1/(1 + e^{beta g1}),
      T(beta) = T0 + u(beta) T1, with T0 column-stochastic, T1 column sums 0, both rational and
      beta-free.  So for a fixed start z' = L T0 w + u L T1 w is affine in u and all beta-dependence of
      H beyond u sits in q = L pi_beta.  (Consistency with the Q168 interval T at four beta is asserted.)
  [2] OBSTRUCTION (rigorous intervals): at the Q168 D start w* = (2856, 23631, 8491, 65022, 0)/10^5,
          H(w*, -1) < 0,  H(w*, -19/20) < 0,  H(w*, -23/25) > 0,  H(w*, -227/250) > 0 (Q168 [5]),
          H(w*, -9/10) < 0.
      So the per-start rise set {beta : H(w*, beta) > 0} contains -23/25 and -227/250 but not -1, -19/20
      or -9/10: it is not downward closed, and beta -> H(w*, beta) is not quasiconvex on [-19/20, -9/10].
      (Float only, not asserted: the rise set of w* on [-3, -0.85] is the single window (-0.93169, -0.90700).)
  [3] OBSTRUCTION (rigorous intervals): at v = (10, 0, 3, 27, 0)/40,
          H(v, -23/40) > max(H(v, -9/10), H(v, -1/4)),  all three negative.
      So even inside [-9/10, -1/4], where the law is expected, the endpoint values of a beta-slab do not
      bound its interior for a fixed start: per-start endpoint (convexity / quasiconvexity) reduction
      of the beta-slab cover is impossible; a slab needs a genuine mean-value or interval-in-beta bound.
Objects: all original (Q168 executed unmodified first; it executes Q167, Q166, Q165).  Nothing new
declared, nothing fitted.  Exit non-zero on any failure.
"""
import contextlib
import io
import runpy
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q168 = HERE.parent / "2026-12-02_q168_p8_second_law_beta3" / "Q168_P8_SECOND_LAW.py"
T_START = time.time()
_argv = sys.argv
sys.argv = [_argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    h8 = runpy.run_path(str(Q168), run_name="q168_import")      # raises on any Q168..Q165 failure
sys.argv = _argv
print(f"[0] Q168 (runs Q167, Q166, Q165) executed unmodified; all assertions passed "
      f"({time.time() - T_START:.0f} s)")

objects, L_IV, kl_iv, iv_matvec, Iv = h8["objects"], h8["L_IV"], h8["kl_iv"], h8["iv_matvec"], h8["Iv"]
N, LEV, size, DT = h8["N"], h8["LEV"], h8["size"], h8["DT"]
exp_iv, S5 = h8["exp_iv"], h8["S5"]
assert DT == Fr(1, 13) and LEV == [0, 1, 1, 2, 2] and list(size) == [60, 120, 120, 24, 120]


def overlaps(a, b):
    return a.lo <= b.hi and b.lo <= a.hi


# ----------------------------------------------------------------------------------------------
# [1] T(beta) = T0 + u T1 (exact rationals)
# ----------------------------------------------------------------------------------------------
T0 = [[Fr(0)] * 5 for _ in range(5)]
T1 = [[Fr(0)] * 5 for _ in range(5)]
for c in range(5):
    for c2 in range(5):
        if c2 != c and N[c][c2] and LEV[c2] != LEV[c]:
            r = DT * N[c][c2]
            if LEV[c2] < LEV[c]:            # down move, rate r (1 - u)
                T0[c2][c] += r; T1[c2][c] -= r
            else:                           # up move, rate r u
                T1[c2][c] += r
    T0[c][c] = 1 - sum(T0[k][c] for k in range(5) if k != c)
    T1[c][c] = -sum(T1[k][c] for k in range(5) if k != c)
for c in range(5):
    assert sum(T0[k][c] for k in range(5)) == 1 and sum(T1[k][c] for k in range(5)) == 0
    assert all(T0[k][c] >= 0 for k in range(5))
    # T(u) has nonnegative entries for every u in [0, 1] (affine in u: check both ends)
    assert all(T0[k][c] + T1[k][c] >= 0 for k in range(5))
for beta in (Fr(-1), Fr(-9, 10), Fr(-1, 4), Fr(3)):
    T, PI, LT, q = objects(beta)
    Y = exp_iv(Iv(abs(beta)) * (S5 - 1))
    x = Y.inv() if beta > 0 else Y
    u = x / (x + 1)
    for i in range(5):
        for j in range(5):
            assert overlaps(T[i][j], Iv(T0[i][j]) + u * Iv(T1[i][j])), (beta, i, j)
print("[1] LEMMA (exact): T(beta) = T0 + u T1, u = 1/(1 + e^{beta g1}); T0 stochastic, T1 column sums 0, "
      "T(u) >= 0 on [0, 1]; agrees with the Q168 interval T at beta = -1, -9/10, -1/4, 3")


# [1b] Boltzmann tilt chart: tilt_y(s)_c = s_c y^{l_c} / sum_k s_k y^{l_k}, y = e^{-(beta - beta0) g1},
# fixes every face of the simplex and maps pi_beta0 to pi_beta (pi is the exponential family in l).
def xval(beta):
    Y = exp_iv(Iv(abs(beta)) * (S5 - 1))
    return Y.inv() if beta > 0 else Y


for b0, b in ((Fr(-9, 10), Fr(-1, 4)), (Fr(-9, 10), Fr(-227, 250)), (Fr(-1, 4), Fr(3))):
    PI0, PI1 = objects(b0)[1], objects(b)[1]
    y = xval(b) / xval(b0)
    tw = [PI0[c] * (y * y if LEV[c] == 2 else (y if LEV[c] == 1 else Iv(1))) for c in range(5)]
    tot = sum(tw, Iv(0))
    for c in range(5):
        assert overlaps(tw[c] / tot, PI1[c]), (b0, b, c)
print("[1b] tilt chart: s -> s y^l / <s, y^l>, y = e^{-(beta - beta0) g1}, fixes every face and maps "
      "pi_beta0 to pi_beta (checked on three (beta0, beta) pairs)")


# ----------------------------------------------------------------------------------------------
# rigorous H(w, beta) from the Q168/Q167 interval routines
# ----------------------------------------------------------------------------------------------
def H_iv(w, beta):
    T, PI, LT, q = objects(Fr(beta))
    D0 = kl_iv(iv_matvec(L_IV, w), q)
    D1 = kl_iv(iv_matvec(LT, w), q)
    return D1 - D0


def fmt(v):
    return f"[{float(v.lo):+.6e}, {float(v.hi):+.6e}]"


# [2] the Q168 D start
w_star = [Iv(Fr(k, 10 ** 5)) for k in (2856, 23631, 8491, 65022, 0)]
signs = [(Fr(-1), -1), (Fr(-19, 20), -1), (Fr(-23, 25), +1), (Fr(-227, 250), +1), (Fr(-9, 10), -1)]
out = []
for beta, sg in signs:
    h = H_iv(w_star, beta)
    if sg < 0:
        assert h.hi < 0, (beta, fmt(h))
    else:
        assert h.lo > 0, (beta, fmt(h))
    out.append(f"H(w*, {beta}) in {fmt(h)}")
print("[2] OBSTRUCTION (rigorous): w* = (2856, 23631, 8491, 65022, 0)/10^5 (Q168 D start):\n      "
      + "\n      ".join(out)
      + "\n    so the rise set of w* contains -23/25 and -227/250 but not -1, -19/20, -9/10: it is not "
        "downward closed, and beta -> H(w*, beta) is not quasiconvex on [-19/20, -9/10]")

# [3] endpoint control fails inside [-9/10, -1/4]
v = [Iv(Fr(k, 40)) for k in (10, 0, 3, 27, 0)]
ha, hm, hb = H_iv(v, Fr(-9, 10)), H_iv(v, Fr(-23, 40)), H_iv(v, Fr(-1, 4))
assert ha.hi < 0 and hm.hi < 0 and hb.hi < 0
assert hm.lo > ha.hi and hm.lo > hb.hi
print(f"[3] OBSTRUCTION (rigorous): v = (10, 0, 3, 27, 0)/40: H(v, -9/10) in {fmt(ha)}, "
      f"H(v, -23/40) in {fmt(hm)}, H(v, -1/4) in {fmt(hb)}:\n    H(v, -23/40) > max of the endpoint "
      "values, so no per-start endpoint (quasiconvex) reduction of a beta-slab exists on [-9/10, -1/4]")
print(f"ALL CHECKS PASSED: Q176 beta shape ({time.time() - T_START:.0f} s)")
