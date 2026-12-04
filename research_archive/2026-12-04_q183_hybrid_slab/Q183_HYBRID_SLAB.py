#!/usr/bin/env python3
r"""Q183 [derive] (Gate E), declared P/8 level-resolved hidden readout on orbit-invariant starts,
beta in [-9/10, -1/2]: the HYBRID beta-slab test.

Objects (all original, nothing new declared): the exact 5-orbit lumped Q124a heat bath (dt = 1/13),
x = e^{-beta g1}, g1 = sqrt5 - 1, the Q167 readout L at the declared p0 = 1/2; Dt(w) = KL(Lw || L pi_beta).

The simplex of invariant starts is split at w_barrier = w_4 = delta (delta = 1/8 for the -3/4 slab):
  (strip)  {0 <= w_4 <= delta}: the Q179 4-D tilt-chart strip test (Q179 strip_bb verbatim, its pt_ival,
           pt_taylor, dG_naive, dG_centred and split rule imported from the Q179 module, which runs Q178, Q177,
           Q168..Q165 unmodified), with ONE change: the s4 range is [0, s4max_d(h, delta)], the Q178 [1b] strip
           covering lemma at a general delta (its proof does not use delta = 1/256; restated in s4max_d).
           It proves Dt(Tw) < Dt(w) on the strip for every real beta in the slab.
  (rest)   {w_4 >= delta}: the Q182 cube-augmented whole-simplex test (Q172/Q173 [6] tests + the Q181
           radius-1/2 cube), with ONE change, the root box: in the Q172 chart eta_k = w_{k+1} - pi_{beta,k+1}
           the coordinate eta_3 = w_4 - pi_{beta,4} is started at lo3 <= delta - hi(pi_4), hi(pi_4) the upper
           end of the slab enclosure of pi_{beta,4}.  Every start with w_4 >= delta has, for every beta in the
           slab, eta_3 >= delta - pi_{beta,4} >= delta - hi(pi_4) >= lo3, so the cut root still covers it.
           (lo3 is checked in exact Fractions.  The Q182 Next wrote "delta - lo(pi_4)"; that cut would miss
           starts with w_4 slightly above delta wherever pi_{beta,4} > lo(pi_4), so it is not used.)
           Every test applied to a box is Q182's own (out / cube / chi2 39/40 / def / neg), so a box is
           certified only when the law holds on it for every beta in the slab, equality only at pi_beta.
The Q182 functions (objects_neg, setup_neg, in_cube) are executed verbatim from Q182_CUBE_SLABS.py (its
source up to its command-line section), after Q173, Q172 and Q181 have run unmodified.

What the certificate proves (see Q183_HYBRID_SLAB.md):
  [0] Q179 (-> Q178, Q177, Q168..Q165), Q173, Q172 (-> Q169) and Q181 executed unmodified.
  default (check research.q183_hybrid_control):
    [1b] s4max_d checks in exact Fractions (and s4max_d(1/256, 1/256) equals Q178's s4max);
    [1c] the root cut at [-3/4, -3/4 + 1/256], delta = 1/8, checked exactly;
    [2]  NEGATIVE CONTROL: the strip part 0 <= w_4 <= 1/8 of the slab [-2271/2500, -2269/2500], which contains
         the Q168 D rise start (beta = -227/250, w_4 = 0), does NOT certify.
  --rest  B0 H DELTA: THEOREM on {w_4 >= DELTA} for every real beta in [B0, B0 + H] (rest part).
  --strip B0 H DELTA: THEOREM on {w_4 <= DELTA} for every real beta in [B0, B0 + H] (strip part).
     Both parts for [-3/4, -3/4 + 1/256], DELTA = 1/8 (checks research.q183_rest_m3_4, research.q183_strip_m3_4)
     give the P/8 KL law on every invariant start for every real beta in that slab.
  --cover A B W0 DELTA (compute jobs q183-hybrid-*): adaptive hybrid cover of [A, B] (both parts per slab;
     a slab is halved if either part fails, down to 1/8192).  Exit 0 iff all slabs certified.
  --part rest|strip B0 H delta...: sandbox timing probes only.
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
Q179 = ARC / "2026-12-03_q179_strip_split" / "Q179_STRIP_SPLIT.py"
Q182 = ARC / "2026-12-04_q182_cube_whole_simplex_slabs" / "Q182_CUBE_SLABS.py"
T_START = time.time()
_argv = sys.argv
sys.argv = [_argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    m79 = runpy.run_path(str(Q179), run_name="q183_import")      # runs Q178 -> Q177 -> Q168..Q165 asserts
    src = Q182.read_text()
    cut = src.index('if "--kl" in sys.argv:')
    g82 = {"__file__": str(Q182), "__name__": "q183_q182_defs"}
    exec(compile(src[:cut], str(Q182), "exec"), g82)              # runs Q173, Q172, Q181 unmodified
sys.argv = _argv
strip_bb, DELTA = m79["strip_bb"], m79["DELTA"]
setup_neg, in_cube = g82["setup_neg"], g82["in_cube"]
weights, neg_def, centred, dnf = g82["weights"], g82["neg_def"], g82["centred"], g82["dnf"]
LAM_NEG, RHO = g82["LAM_NEG"], g82["RHO"]
assert DELTA == Fr(1, 256) and LAM_NEG == Fr(39, 40) and RHO == Fr(1, 2)
print(f"[0] Q179 (runs Q178, Q177, Q168..Q165), Q173, Q172 (runs Q169) and Q181 executed unmodified; "
      f"all assertions passed ({time.time() - T_START:.0f} s)", flush=True)


def rest_bb(S, maxboxes, delta=DELTA):
    """Q182 run_bb verbatim except the root box: eta_3 starts at lo3 <= delta - hi(pi_4) (exact check)."""
    PIF = S["PIF"]
    upf = g82["upf"]
    root = [(dnf(-PIF[k + 1][1]), upf(1 - PIF[k + 1][0])) for k in range(4)]   # Q182 root, verbatim
    lo3 = dnf(float(delta) - PIF[4][1])
    assert Fr(lo3) <= Fr(delta) - Fr(PIF[4][1]), "root cut not sound"
    assert lo3 > root[3][0]
    root[3] = (lo3, root[3][1])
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
        if in_cube(S, box):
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


Iv, exp_iv, S5 = g82["Iv"], g82["exp_iv"], g82["S5"]
pt_setup, slab_setup, pt_ival, pt_taylor = (m79[k] for k in ("pt_setup", "slab_setup", "pt_ival", "pt_taylor"))
dG_naive, dG_centred, taylor_terms, slab_terms = (m79[k] for k in ("dG_naive", "dG_centred", "taylor_terms", "slab_terms"))
s_upf, s_dnf, NS = m79["upf"], m79["dnf"], m79["NS"]


def s4max_d(h, delta):
    """Exact dyadic float >= delta e^{2 h g1}: the Q178 [1b] strip covering lemma at a general delta.
    Proof (Q178 [1b], delta-free): for beta in [beta0, beta0 + h], y = e^{-(beta - beta0) g1} in [e^{-h g1}, 1] and
    s_4 = w_4 y^{-2} / (w_0 + (w_1 + w_2) y^{-1} + (w_3 + w_4) y^{-2}) <= w_4 y^{-2} <= delta e^{2 h g1}."""
    Ymin = exp_iv(Iv(Fr(h)) * (S5 - 1)).inv()          # encloses e^{-h g1}
    assert Ymin.lo > 0
    need = Fr(delta) / (Fr(Ymin.lo) ** 2)
    step = Fr(delta) / 64
    cand = Fr(delta) + step
    while cand < need:
        cand += step
    assert Fr(float(cand)) == cand and cand >= need and cand < 1
    return float(cand)


def strip_bb_d(b0, h, maxboxes, delta=DELTA):
    """Q179 strip_bb verbatim except the s4 range [0, s4max_d(h, delta)] (strip 0 <= w_barrier <= delta)."""
    P = slab_setup(b0, h)
    S0 = pt_setup(Fr(b0))
    hF = s_upf(float(Fr(h)))
    S4 = s4max_d(h, delta)
    st = {"boxes": 0, "ival": 0, "taylor": 0, "outside": 0, "dneg": 0, "centred": 0, "fallback": 0}
    stack = [[(0.0, 1.0)] * 3 + [(0.0, S4)]]
    while stack:
        box = stack.pop()
        st["boxes"] += 1
        assert st["boxes"] < maxboxes, "strip slab branch-and-bound did not finish"
        lo_sum = 0.0
        for b in box: lo_sum = s_dnf(lo_sum + b[0])
        if lo_sum > 1.0:
            st["outside"] += 1; continue
        a = pt_ival(S0, box); kind = "ival"
        if a >= 0:
            r = pt_taylor(S0, box)
            if r is not None and r < 0:
                a, kind = r, "taylor"
        point_ok = a < 0
        if point_ok:
            d = dG_naive(P, box)
            if d > 0 and s_upf(a + s_upf(hF * d)) >= 0:
                dc = dG_centred(P, box)
                if dc < d: d = dc; st["centred"] += 1
            if d <= 0 or s_upf(a + s_upf(hF * d)) < 0:
                st[kind] += 1
                if d <= 0: st["dneg"] += 1
                continue
        tt = taylor_terms(S0, box)
        sl = slab_terms(P, box) if point_ok else None
        if tt is None:
            st["fallback"] += 1
            k = max(range(NS), key=lambda j: (box[j][1] - box[j][0]) * (1.0 if j < 3 else 64.0))
        else:
            sc = [tt[j] + (hF * sl[j] if sl is not None else 0.0) for j in range(NS)]
            k = max(range(NS), key=lambda j: sc[j] + 1e-3 * (box[j][1] - box[j][0]))
        assert box[k][1] - box[k][0] > 1e-10, f"stalled at {box}"
        mid = (box[k][0] + box[k][1]) / 2
        b1, b2 = list(box), list(box)
        b1[k], b2[k] = (box[k][0], mid), (mid, box[k][1])
        stack.append(b1); stack.append(b2)
    return st, S4


# consistency: at delta = 1/256 the general lemma gives Q178's own s4max
assert s4max_d(Fr(1, 256), DELTA) == m79["s4max"](Fr(1, 256))[0]


def hybrid(b1, b2, delta=DELTA, rest_cap=4_000_000, strip_cap=5_000_000):
    t0 = time.time()
    st_r = rest_bb(setup_neg(b1, b2), rest_cap, delta)
    t1 = time.time()
    st_s, S4 = strip_bb_d(Fr(b1), Fr(b2) - Fr(b1), strip_cap, delta)
    t2 = time.time()
    return st_r, t1 - t0, st_s, t2 - t1


if __name__ == "__main__":
    def arg(flag, n):
        i = sys.argv.index(flag)
        return [Fr(v) for v in sys.argv[i + 1:i + 1 + n]]

    if "--rest" in sys.argv:                      # check research.q183_rest_m3_4 runs --rest -3/4 1/256 1/8
        B0, H, DL = arg("--rest", 3)
        assert Fr(-1) <= B0 < B0 + H <= 0 and 0 < DL < 1
        t0 = time.time()
        st = rest_bb(setup_neg(B0, B0 + H), 4_000_000, DL)
        print(f"[1r] THEOREM (rest part): for every real beta in [{B0}, {B0 + H}] and every orbit-invariant start with "
              f"w_barrier >= {DL}, Dt(Tw) <= Dt(w), equality only at pi_beta. Boxes {st}, {time.time() - t0:.0f} s",
              flush=True)
        print(f"ALL CHECKS PASSED: Q183 rest ({time.time() - T_START:.0f} s)")
        sys.exit(0)

    if "--strip" in sys.argv:                     # check research.q183_strip_m3_4 runs --strip -3/4 1/256 1/8
        B0, H, DL = arg("--strip", 3)
        assert Fr(-1) <= B0 < B0 + H <= Fr(-1, 4) and 0 < DL < 1
        t0 = time.time()
        st, S4 = strip_bb_d(B0, H, 5_000_000, DL)
        print(f"[1s] THEOREM (strip part): for every real beta in [{B0}, {B0 + H}] and every orbit-invariant start with "
              f"0 <= w_barrier <= {DL}, Dt(Tw) < Dt(w) (tilt chart, s4 <= {S4}). Boxes {st}, {time.time() - t0:.0f} s",
              flush=True)
        print(f"ALL CHECKS PASSED: Q183 strip ({time.time() - T_START:.0f} s)")
        sys.exit(0)

    if "--part" in sys.argv:                      # sandbox timing probes (not proof steps)
        i = sys.argv.index("--part")
        which, b1, w = sys.argv[i + 1], Fr(sys.argv[i + 2]), Fr(sys.argv[i + 3])
        for dl in (sys.argv[i + 4:] or ["1/256"]):
            t0 = time.time()
            try:
                res = (rest_bb(setup_neg(b1, b1 + w), 3_000_000, Fr(dl)) if which == "rest"
                       else strip_bb_d(b1, w, 3_000_000, Fr(dl)))
                print(which, w, dl, res, f"{time.time() - t0:.0f} s", flush=True)
            except AssertionError as e:
                print(which, w, dl, "FAIL", str(e)[:90], f"{time.time() - t0:.0f} s", flush=True)
        sys.exit(0)

    if "--cover" in sys.argv:                     # compute jobs q183-hybrid-*
        A, B, W0, DL = arg("--cover", 4)
        assert Fr(-1) <= A < B <= Fr(-1, 4) and 0 < DL < 1
        todo, done, missed = [], [], []
        a = A
        while a < B:
            todo.append((a, min(a + W0, B)))
            a = min(a + W0, B)
        todo.reverse()
        while todo:
            b1, b2 = todo.pop()
            try:
                st_r, tr, st_s, ts = hybrid(b1, b2, DL)
                done.append((b1, b2))
                print(f"    slab [{b1}, {b2}] CERTIFIED (delta {DL}): rest {st_r['boxes']} boxes {tr:.0f} s "
                      f"(cube {st_r['cube']}); strip {st_s['boxes']} boxes {ts:.0f} s", flush=True)
            except AssertionError as e:
                print(f"    slab [{b1}, {b2}] not certified ({str(e)[:90]})", flush=True)
                if b2 - b1 > Fr(1, 8192):
                    m = (b1 + b2) / 2
                    todo.append((m, b2))
                    todo.append((b1, m))
                else:
                    missed.append((b1, b2))
        print(f"[3] HYBRID COVER of [{A}, {B}] (delta {DL}): {len(done)} slabs certified, {len(missed)} uncovered: "
              + ", ".join(f"[{a}, {b}]" for a, b in missed), flush=True)
        assert not missed, "cover incomplete"
        print(f"[3] THEOREM: for every real beta in [{A}, {B}] and every orbit-invariant start, Dt(Tw) <= Dt(w), "
              "equality only at pi_beta")
        print(f"ALL CHECKS PASSED: Q183 cover ({time.time() - T_START:.0f} s)")
        sys.exit(0)

    # default (check research.q183_hybrid_control): exact lemma checks + negative control
    DL = Fr(1, 8)
    for h in (Fr(1, 256), Fr(1, 1024)):
        for dl in (Fr(1, 256), Fr(1, 64), DL):
            v = Fr(s4max_d(h, dl))
            assert v >= dl and v <= dl * (1 + Fr(1, 32)), (h, dl, v)
    print(f"[1b] STRIP COVERING at general delta (exact): delta <= s4max_d(h, delta) <= (33/32) delta, and "
          f"s4max_d(1/256, 1/256) equals Q178's s4max", flush=True)
    S = setup_neg(Fr(-3, 4), Fr(-3, 4) + Fr(1, 256))
    lo3 = dnf(float(DL) - S["PIF"][4][1])
    assert Fr(lo3) <= DL - Fr(S["PIF"][4][1])
    print(f"[1c] ROOT CUT (exact): at [-3/4, -3/4 + 1/256], eta_3 >= {lo3:.9f} <= 1/8 - hi(pi_4) "
          f"(hi(pi_4) = {S['PIF'][4][1]:.9f}) covers every start with w_barrier >= 1/8", flush=True)
    NB1, NB2 = Fr(-2271, 2500), Fr(-2269, 2500)
    assert NB1 < Fr(-227, 250) < NB2
    t0 = time.time()
    try:
        strip_bb_d(NB1, NB2 - NB1, 100_000, DL)
        raise SystemExit("NEGATIVE CONTROL FAILED: the strip part certified a slab containing the Q168 D rise start")
    except AssertionError as e:
        print(f"[2] NEGATIVE CONTROL: the strip part 0 <= w_barrier <= 1/8 of the slab [{NB1}, {NB2}] (it contains "
              f"the Q168 D rise start, beta = -227/250, w_barrier = 0) does not certify ({str(e)[:40]}...), as it "
              f"must ({time.time() - t0:.0f} s)", flush=True)
    print(f"ALL CHECKS PASSED: Q183 ({time.time() - T_START:.0f} s)")
