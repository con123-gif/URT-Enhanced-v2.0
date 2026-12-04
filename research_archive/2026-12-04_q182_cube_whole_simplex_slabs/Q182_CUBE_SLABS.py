#!/usr/bin/env python3
r"""Q182 [derive] (Gate E), declared P/8 level-resolved hidden readout on orbit-invariant starts,
beta in [-1, -1/4]: the whole-simplex beta-slab test of Q172/Q173 [6] with the Q181 radius-1/2 cube.

Objects (all original, nothing new declared): the exact 5-orbit lumped Q124a heat bath (dt = 1/13),
x = e^{-beta g1}, g1 = sqrt5 - 1, the Q167 readout L at the declared p0 = 1/2; Dt(w) = KL(Lw || L pi_beta).

Chart (Q172): w = pi_beta + B eta, B = [-1; I4], eta in R^4, so eta_k = w_{k+1} - pi_{beta,k+1} and
eta_0 := w_0 - pi_{beta,0} = -sum_k eta_k.  On a beta-slab every matrix is an interval valid for every
real beta in the slab (Q173 objects_neg), so every certified box holds for every beta in the slab.

A box is certified by one of the Q172/Q173 tests (out / chi2 at the Q173 [2] rate 39/40 / def / neg),
or by the NEW test
  (cube) |eta_c| <= (1/2) lo(pi_c) for c = 0..4, lo(pi_c) the lower end of the slab enclosure of
         pi_{beta,c}.  Then max_c |w_c/pi_{beta,c} - 1| <= 1/2 for every beta in the slab, and Q181 [3]
         (KL law on 0 < max|w/pi_beta - 1| <= 1/2 for every real beta in [-1, 0]) gives
         Dt(Tw) < Dt(w) on the box off w = pi_beta.  Checked in exact Fractions of the float ends.

What the certificate proves (see Q182_CUBE_SLABS.md):
  [0] Q173 (its [2]: chi2(LTw||q) <= (39/40) chi2(Lw||q) for every beta in [-1, 0]), Q172 (box
      machinery; runs Q168..Q165, Q169) and Q181 (radius-1/2 cube on [-1, 0]) executed unmodified.
  [1] THEOREM (default run): for every real beta in [-1/2, -1/2 + 1/256] and every orbit-invariant
      start, Dt(Tw) <= Dt(w), equality only at pi_beta.  The same slab without the cube test is also
      run, and the box counts are printed (comparison, not a proof step).
  [2] NEGATIVE CONTROL: the slab [-2271/2500, -2269/2500] contains beta = -227/250, where the law is
      false (Q168 D, rigorous rise).  The same test must NOT certify it.
  [3] (--kl A B W0, compute job; -1 <= A < B <= 0): adaptive slab cover of [A, B] (start width W0,
      halving on failure down to 1/8192).  Exit 0 iff every slab is certified: then the law holds for
      every real beta in [A, B] on every invariant start.  Printed certified slabs stand on a timeout.
Exit non-zero on any failure.
"""
import contextlib
import io
import runpy
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARC = HERE.parent
Q173 = ARC / "2026-12-02_q173_p8_negative_beta_chi2" / "Q173_P8_NEG_BETA.py"
Q172 = ARC / "2026-12-02_q172_p8_kl_law_phi_quadratic" / "Q172_P8_KL_LAW_SLABS.py"
Q181 = ARC / "2026-12-04_q181_second_order_cube" / "Q181_SECOND_ORDER_CUBE.py"
T_START = time.time()
_argv = sys.argv
sys.argv = [_argv[0]]                       # the imported certificates see no flags
with contextlib.redirect_stdout(io.StringIO()):
    h73 = runpy.run_path(str(Q173), run_name="q173_import")    # raises unless Q173 [1]-[5] pass
    g = runpy.run_path(str(Q172), run_name="q172_import")      # raises on any Q172, Q169, Q168..Q165 failure
    h81 = runpy.run_path(str(Q181), run_name="q181_import")    # raises unless Q181 [3] on [-1, 0] passes
sys.argv = _argv
LAM_NEG = h73["LAM_NEG"]
RHO = h81["RHO"]
assert LAM_NEG == Fr(39, 40) and RHO == Fr(1, 2)
print(f"[0] Q173 (chi2 rate {LAM_NEG} on [-1, 0]), Q172 (runs Q168..Q165, Q169) and Q181 (KL law on "
      f"0 < max|w/pi_beta - 1| <= {RHO}, every beta in [-1, 0]) executed unmodified; all assertions passed "
      f"({time.time() - T_START:.0f} s)", flush=True)

Iv, S5, exp_iv, I0, I1, L_IV = g["Iv"], g["S5"], g["exp_iv"], g["I0"], g["I1"], g["L_IV"]
tup, make_grid, weights, neg_def, centred = g["tup"], g["make_grid"], g["weights"], g["neg_def"], g["centred"]
upf, dnf = g["upf"], g["dnf"]
N, LEV, size, DT = g["N"], g["LEV"], g["size"], g["DT"]
assert DT == Fr(1, 13) and LEV == [0, 1, 1, 2, 2] and list(size) == [60, 120, 120, 24, 120]


def objects_neg(b1, b2):
    """Interval T, pi, LT, q valid for every real beta in [b1, b2], -1 <= b1 < b2 <= 0 (Q173 [6] verbatim)."""
    b1, b2 = Fr(b1), Fr(b2)
    assert -1 <= b1 < b2 <= 0
    Ylo = exp_iv(Iv(-b2) * (S5 - 1))
    Yhi = exp_iv(Iv(-b1) * (S5 - 1))
    x = Iv(Ylo.lo, Yhi.hi)
    dn = (x + 1).inv()
    upr = 1 - dn
    T = [[I0] * 5 for _ in range(5)]
    for c in range(5):
        for c2 in range(5):
            if c2 != c and N[c][c2] and LEV[c2] != LEV[c]:
                T[c2][c] = Iv(DT * N[c][c2]) * (dn if LEV[c2] < LEV[c] else upr)
        T[c][c] = 1 - sum((T[c2][c] for c2 in range(5) if c2 != c), I0)
        assert T[c][c].lo > 0
    pi = []
    for c in range(5):
        s = I0
        for k in range(5):
            d = LEV[k] - LEV[c]
            xp = I1 if d == 0 else (x if d == 1 else (x * x if d == 2 else (x.inv() if d == -1 else (x * x).inv())))
            s = s + Iv(Fr(size[k], size[c])) * xp
        pi.append(s.inv())
    LT = [[sum((L_IV[i][k] * T[k][j] for k in range(5)), I0) for j in range(5)] for i in range(5)]
    q = [sum((L_IV[i][k] * pi[k] for k in range(5)), I0) for i in range(5)]
    return T, pi, LT, q


def setup_neg(b1, b2):
    T, PI, LT, q = objects_neg(b1, b2)
    R = [[tup(L_IV[i][k + 1] - L_IV[i][0]) for k in range(4)] for i in range(5)]
    RP = [[tup(LT[i][k + 1] - LT[i][0]) for k in range(4)] for i in range(5)]
    QF = [tup(v) for v in q]
    PIF = [tup(v) for v in PI]
    tmax = max(upf(1 / QF[i][0]) for i in range(5))
    # cube half-widths: rho * lower end of pi_c, exact Fractions of the outward float ends
    CW = [RHO * Fr(PIF[c][0]) for c in range(5)]
    assert all(cw > 0 for cw in CW)
    return dict(R=R, RP=RP, QF=QF, PIF=PIF, G=make_grid(tmax), CW=CW)


def in_cube(S, box):
    """Exact: every eta in the box has |eta_c| <= rho lo(pi_c) for c = 0..4 (eta_0 = -sum eta_k)."""
    CW = S["CW"]
    lo = [Fr(b[0]) for b in box]
    hi = [Fr(b[1]) for b in box]
    for k in range(4):
        if lo[k] < -CW[k + 1] or hi[k] > CW[k + 1]:
            return False
    return sum(hi) <= CW[0] and -sum(lo) <= CW[0]


def run_bb(S, maxboxes, cube=True):
    """Q173 [6] run_bb (Q172 tests, chi2 at rate 39/40), plus the (cube) test when cube=True."""
    PIF = S["PIF"]
    root = [(dnf(-PIF[k + 1][1]), upf(1 - PIF[k + 1][0])) for k in range(4)]
    st = {"boxes": 0, "neg": 0, "def": 0, "chi2": 0, "outside": 0, "cube": 0}
    stack = [root]
    while stack:
        box = stack.pop()
        st["boxes"] += 1
        assert st["boxes"] < maxboxes, "branch-and-bound did not finish"
        lo_sum = 0.0
        for b in box:
            lo_sum = dnf(lo_sum + b[0])
        if lo_sum > PIF[0][1]:
            st["outside"] += 1
            continue
        if cube and in_cube(S, box):
            st["cube"] += 1
            continue
        ap, am, umax, lmin = weights(S, box)
        if Fr(umax) * LAM_NEG < Fr(lmin):
            st["chi2"] += 1
            continue
        if all(b[0] <= 0.0 <= b[1] for b in box):
            if neg_def(S, ap, am):
                st["def"] += 1
                continue
            k = max(range(4), key=lambda j: box[j][1] - box[j][0])
        else:
            ub, sc = centred(S, ap, am, box)
            if ub < 0:
                st["neg"] += 1
                continue
            k = max(range(4), key=lambda j: sc[j])
        if not box[k][1] - box[k][0] > 1e-12:
            raise AssertionError("stalled at eta = " + ", ".join(f"{(b[0] + b[1]) / 2:.6g}" for b in box))
        mid = (box[k][0] + box[k][1]) / 2
        b1, b2 = list(box), list(box)
        b1[k], b2[k] = (box[k][0], mid), (mid, box[k][1])
        stack.append(b1)
        stack.append(b2)
    return st


def cover(A, B, W0, maxboxes=2_500_000, wmin=Fr(1, 8192)):
    todo, done, missed = [], [], []
    a = A
    while a < B:
        todo.append((a, min(a + W0, B)))
        a = min(a + W0, B)
    todo.reverse()
    while todo:
        b1, b2 = todo.pop()
        t0 = time.time()
        try:
            st = run_bb(setup_neg(b1, b2), maxboxes)
            done.append((b1, b2))
            print(f"    slab [{b1}, {b2}] CERTIFIED: {st}, {time.time() - t0:.0f} s", flush=True)
        except AssertionError as e:
            print(f"    slab [{b1}, {b2}] not certified ({str(e)[:90]}), {time.time() - t0:.0f} s", flush=True)
            if b2 - b1 > wmin:
                m = (b1 + b2) / 2
                todo.append((m, b2))
                todo.append((b1, m))
            else:
                missed.append((b1, b2))
    return done, missed


if "--kl" in sys.argv:
    i = sys.argv.index("--kl")
    A, B = Fr(sys.argv[i + 1]), Fr(sys.argv[i + 2])
    W0 = Fr(sys.argv[i + 3]) if len(sys.argv) > i + 3 else Fr(1, 256)
    assert -1 <= A < B <= 0
    done, missed = cover(A, B, W0)
    print(f"[3] KL COVER of [{A}, {B}]: {len(done)} slabs certified, {len(missed)} uncovered: "
          + ", ".join(f"[{a}, {b}]" for a, b in missed), flush=True)
    assert not missed, "cover incomplete"
    print(f"[3] THEOREM: for every real beta in [{A}, {B}] and every orbit-invariant start, Dt(Tw) <= Dt(w), "
          "equality only at pi_beta")
    print(f"ALL CHECKS PASSED: Q182 cover ({time.time() - T_START:.0f} s)")
    sys.exit(0)

# [1] one slab, with and without the cube
B1, B2 = Fr(-1, 2), Fr(-1, 2) + Fr(1, 256)
t0 = time.time()
S = setup_neg(B1, B2)
st = run_bb(S, 3_000_000)
t1 = time.time() - t0
print(f"[1] THEOREM: for every real beta in [{B1}, {B2}] and every orbit-invariant start, Dt(Tw) <= Dt(w), "
      f"equality only at pi_beta. Boxes {st}, {t1:.0f} s", flush=True)
if "--compare" in sys.argv:
    t0 = time.time()
    try:
        st0 = run_bb(S, 3_000_000, cube=False)
        print(f"[1] comparison without the cube test: {st0}, {time.time() - t0:.0f} s", flush=True)
    except AssertionError as e:
        print(f"[1] comparison without the cube test: not certified ({str(e)[:90]}), {time.time() - t0:.0f} s",
              flush=True)

# [2] negative control: a slab containing the rigorous rise point beta = -227/250 must not certify
NB1, NB2 = Fr(-2271, 2500), Fr(-2269, 2500)
assert NB1 < Fr(-227, 250) < NB2
t0 = time.time()
try:
    run_bb(setup_neg(NB1, NB2), 3_000_000)
    raise SystemExit("NEGATIVE CONTROL FAILED: a slab containing the Q168 D rise point was certified")
except AssertionError as e:
    print(f"[2] NEGATIVE CONTROL: slab [{NB1}, {NB2}] (contains the rise point -227/250) is not certified "
          f"({str(e)[:90]}), {time.time() - t0:.0f} s, as it must", flush=True)
print(f"ALL CHECKS PASSED: Q182 ({time.time() - T_START:.0f} s)")
