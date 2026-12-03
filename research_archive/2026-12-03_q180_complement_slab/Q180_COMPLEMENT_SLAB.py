#!/usr/bin/env python3
r"""Q180 [derive] (Gate E; the beta-slab programme on [-9/10, -1/4]), declared P/8 level-resolved hidden
readout, orbit-invariant starts, the COMPLEMENT of the strip: w_barrier >= 1/256.  Notation of
Q167/Q168/Q177/Q178/Q179: z = L w, z' = L T w, q = L pi_beta, Dt(w) = KL(z || q), H(w, beta) = Dt(Tw) - Dt(w),
orbit order (ground, E1b, E1a, h0, barrier), levels l = (0, 1, 1, 2, 2), g1 = sqrt5 - 1.  Tilt chart:
w(s, beta)_c = s_c y^{l_c} / <s, y^l>, y = e^{-(beta - beta0) g1}, G(s, beta) = H(w(s, beta), beta).

Two exact lemmas (proofs in Q180_COMPLEMENT_SLAB.md; [1a], [1b] check the algebra exactly in Fractions):
  INVERSE STRIP LEMMA.  For beta >= beta0 (y in (0, 1]) and w = tilt(s, beta):
      s_4 = w_4 y^{-2} / (w_0 + (w_1 + w_2) y^{-1} + (w_3 + w_4) y^{-2}) >= w_4,
  because the denominator is <= (sum w) y^{-2} = y^{-2}.  So {w_4 >= delta} x slab is covered by
  {s_4 >= delta} x slab (sharper than the s_4 >= delta e^{-2hg1} of the Q179 Next).
  TILTED CUBE LEMMA.  Write r_c = s_c / pi_{beta0,c}.  Then for EVERY beta,
      w_c / pi_{beta,c} = r_c / rbar,   rbar = sum_k pi_{beta,k} r_k,
  because pi_beta = tilt(pi_{beta0}, beta).  rbar is a convex combination of the r_k, so
  min r <= rbar <= max r.  Hence if  max_c r_c <= (103/100) min_c r_c,  then
  w_c / pi_{beta,c} lies in [100/103, 103/100], inside [97/100, 103/100], i.e. max_c |w_c/pi_{beta,c} - 1| <= 3/100,
  the Q173 [3] neighbourhood, where Dt(Tw) - Dt(w) <= (-6/2425) chi2(Lw || L pi_beta) < 0 off pi_beta for
  every beta in [-1, 0].  The s-region is beta-free, so it closes the neighbourhood of s = pi_{beta0} for
  every slab width at once.

Box tests (Q178 bounds imported UNCHANGED from the Q179 module, which runs Q178, Q177, Q168..Q165):
  (out)   s_0 = 1 - sum s < 0 on the whole box;
  (cube)  the box lies in {max r <= (103/100) min r}, with outward-rounded r and the pi_{beta0} enclosure;
  (slab)  a + h d < 0 with a = sup H(., beta0) (Q174 ival / taylor) and d = sup dG/dbeta over box x slab
          (Q177 naive interval form or Q177/Q178 centred form).  Split: the Q179 gradient-guided rule.

What the certificate proves (default run = gating check research.q180_complement_lemmas: [1a], [1b], [3]):
  [1a] exact (Fractions): the tilt identity w_c/pi_{beta,c} = r_c / rbar at rational tilt factors y and
       rational starts (algebra check of the tilted cube lemma), and 100/103 >= 97/100.
  [1b] exact (Fractions): the inverse strip inequality s_4 >= w_4 at rational y in (0, 1] and starts.
  [2]  (--block A B; sandbox benchmark only) the [4] test on [-9/10, -9/10 + 1/256] x {A <= s_4 <= B}.
  [3]  NEGATIVE CONTROL: with the cube test switched off, a small box around s = pi_{beta0} cannot certify
       (G(pi_{beta0}, beta) = 0 for every beta), as it must.
  [4]  (--rest B0 H A B; jobs q180-rest-*) THEOREM if exit 0: for every real beta in [B0, B0 + H] and every
       orbit-invariant start w != pi_beta whose tilt preimage has A <= s_4 <= B, Dt(Tw) < Dt(w).  Covering
       [1/256, 1] in s_4 gives, with Q179 [2], the P/8 KL law on the whole simplex for every beta in the slab.
Objects: all original; nothing new declared, nothing fitted.  Exit non-zero on any failure.
"""
import contextlib
import io
import runpy
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q179 = HERE.parent / "2026-12-03_q179_strip_split" / "Q179_STRIP_SPLIT.py"
T_START = time.time()
_argv = sys.argv
sys.argv = [_argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    m9 = runpy.run_path(str(Q179), run_name="q180_import")   # runs Q178 -> Q177 -> Q168..Q165 module asserts
sys.argv = _argv
print(f"[0] Q179 module (runs Q178, Q177, Q168, Q167, Q166, Q165 unmodified) loaded; all assertions passed "
      f"({time.time() - T_START:.0f} s)", flush=True)

m8, h8 = m9["m8"], m9["h8"]
dnf, upf = h8["dnf"], h8["upf"]
objects, LEV, size = h8["objects"], h8["LEV"], h8["size"]
pt_setup, pt_ival, pt_taylor = m9["pt_setup"], m9["pt_ival"], m9["pt_taylor"]
dG_naive, dG_centred, slab_setup = m9["dG_naive"], m9["dG_centred"], m9["slab_setup"]
taylor_terms, slab_terms, NS = m9["taylor_terms"], m9["slab_terms"], m9["NS"]
tup = m8["tup"]
assert NS == 4 and LEV == [0, 1, 1, 2, 2] and list(size) == [60, 120, 120, 24, 120]
DELTA = Fr(1, 256)
CUBE = Fr(103, 100)                 # max r <= CUBE * min r
R_LOC = Fr(3, 100)                  # Q173 [3] radius
assert 1 / CUBE >= 1 - R_LOC and CUBE <= 1 + R_LOC


# ----------------------------------------------------------------------------------------------
# [1a], [1b] exact algebra checks of the two lemmas
# ----------------------------------------------------------------------------------------------
def tilt(s, y):
    n = [s[c] * y ** LEV[c] for c in range(5)]
    t = sum(n)
    return [v / t for v in n]


def lemma_checks():
    x0s = [Fr(3), Fr(7, 5), Fr(1, 2)]                      # rational stand-ins for e^{-beta0 g1}: algebra only
    starts = [[Fr(1, 5)] * 5, [Fr(1, 10), Fr(3, 10), Fr(1, 5), Fr(1, 4), Fr(3, 20)],
              [Fr(1, 2), Fr(0), Fr(1, 4), Fr(1, 8), Fr(1, 8)], [Fr(0), Fr(0), Fr(0), Fr(0), Fr(1)]]
    ys = [Fr(1), Fr(9, 10), Fr(1, 3), Fr(5, 4)]
    n = 0
    for x0 in x0s:
        p0 = tilt([Fr(size[c]) for c in range(5)], x0)          # pi_{beta0} propto size x0^l
        for y in ys:
            pb = tilt(p0, y)
            assert pb == tilt([Fr(size[c]) for c in range(5)], x0 * y)   # pi_beta = tilt(pi_beta0)
            for s in starts:
                w = tilt(s, y)
                r = [s[c] / p0[c] for c in range(5)]
                rbar = sum(pb[k] * r[k] for k in range(5))
                assert all(w[c] / pb[c] == r[c] / rbar for c in range(5))
                assert min(r) <= rbar <= max(r)
                if y <= 1:                                        # inverse strip: s_4 >= w_4 (tilt^{-1} = tilt by 1/y)
                    assert tilt(w, 1 / y) == s
                    assert s[4] >= w[4]
                n += 1
    return n


# ----------------------------------------------------------------------------------------------
# cube test and the complement branch-and-bound
# ----------------------------------------------------------------------------------------------
def cube_setup(b0):
    _, PI, _, _ = objects(Fr(b0))
    return [tup(v) for v in PI]                             # outward float enclosures of pi_{beta0}


def in_cube(PIF, box):
    """True only if every s in the box has max_c r_c <= (103/100) min_c r_c (outward rounding)."""
    lo_sum = 0.0; hi_sum = 0.0
    for b in box:
        lo_sum = dnf(lo_sum + b[0]); hi_sum = upf(hi_sum + b[1])
    s0lo, s0hi = dnf(1.0 - hi_sum), upf(1.0 - lo_sum)      # s_0 = 1 - sum s over the box
    if s0lo <= 0: return False
    los = [s0lo] + [b[0] for b in box]
    his = [s0hi] + [b[1] for b in box]
    rmin = min(dnf(los[c] / PIF[c][1]) for c in range(5))
    rmax = max(upf(his[c] / PIF[c][0]) for c in range(5))
    if rmin <= 0: return False
    return Fr(rmax) <= CUBE * Fr(rmin)


def rest_bb(b0, h, s4lo, s4hi, maxboxes, use_cube=True, root=None, report=0):
    P = slab_setup(Fr(b0), Fr(h))                       # Q177: T, u, u(1-u), q, ln q, y-range, a priori asserts
    S0 = pt_setup(Fr(b0))
    PIF = cube_setup(b0)
    hF = upf(float(Fr(h)))
    if root is None:
        a_, b_ = float(s4lo), float(s4hi)
        assert Fr(a_) == Fr(s4lo) and Fr(b_) == Fr(s4hi) and DELTA <= Fr(s4lo) < Fr(s4hi) <= 1
        root = [(0.0, 1.0)] * 3 + [(a_, b_)]
    st = {"boxes": 0, "ival": 0, "taylor": 0, "outside": 0, "cube": 0, "dneg": 0, "centred": 0, "fallback": 0}
    stack = [root]
    t0 = time.time()
    while stack:
        box = stack.pop()
        st["boxes"] += 1
        assert st["boxes"] < maxboxes, "complement slab branch-and-bound did not finish"
        if report and st["boxes"] % report == 0:
            print(f"    ... {st} {time.time() - t0:.0f} s, stack {len(stack)}", flush=True)
        lo_sum = 0.0
        for b in box: lo_sum = dnf(lo_sum + b[0])
        if lo_sum > 1.0:
            st["outside"] += 1; continue
        if use_cube and in_cube(PIF, box):
            st["cube"] += 1; continue
        a = pt_ival(S0, box); kind = "ival"
        if a >= 0:
            r = pt_taylor(S0, box)
            if r is not None and r < 0:
                a, kind = r, "taylor"
        point_ok = a < 0
        if point_ok:
            d = dG_naive(P, box)
            if d > 0 and upf(a + upf(hF * d)) >= 0:
                dc = dG_centred(P, box)
                if dc < d: d = dc; st["centred"] += 1
            if d <= 0 or upf(a + upf(hF * d)) < 0:
                st[kind] += 1
                if d <= 0: st["dneg"] += 1
                continue
        tt = taylor_terms(S0, box)                     # Q179 gradient-guided split (soundness-neutral)
        sl = slab_terms(P, box) if point_ok else None
        if tt is None:
            st["fallback"] += 1
            k = max(range(NS), key=lambda j: box[j][1] - box[j][0])
        else:
            sc = [tt[j] + (hF * sl[j] if sl is not None else 0.0) for j in range(NS)]
            k = max(range(NS), key=lambda j: sc[j] + 1e-3 * (box[j][1] - box[j][0]))
        assert box[k][1] - box[k][0] > 1e-10, f"stalled at {box}"
        mid = (box[k][0] + box[k][1]) / 2
        b1, b2 = list(box), list(box)
        b1[k], b2[k] = (box[k][0], mid), (mid, box[k][1])
        stack.append(b1); stack.append(b2)
    return st


if __name__ == "__main__":
    n = lemma_checks()
    print(f"[1a] TILTED CUBE LEMMA (exact algebra, {n} cases): w_c/pi_beta,c = r_c / sum_k pi_beta,k r_k, "
          f"min r <= rbar <= max r; 100/103 >= 97/100", flush=True)
    print("[1b] INVERSE STRIP LEMMA (exact algebra): tilt^{-1}(w) has s_4 >= w_4 for y in (0, 1]", flush=True)

    if "--rest" in sys.argv:
        i_ = sys.argv.index("--rest")
        B0, HW, A_, B_ = (Fr(v) for v in sys.argv[i_ + 1:i_ + 5])
        assert Fr(-1) <= B0 and B0 + HW <= 0                # Q173 [3] is valid on [-1, 0]
        t0 = time.time()
        st = rest_bb(B0, HW, A_, B_, 400_000_000, report=1_000_000)
        print(f"[4] THEOREM (complement slab): for every real beta in [{B0}, {B0 + HW}] and every orbit-invariant "
              f"start w != pi_beta with tilt preimage {A_} <= s_4 <= {B_}, Dt(Tw) < Dt(w). "
              f"Boxes {st} in {time.time() - t0:.0f} s", flush=True)
        print(f"ALL CHECKS PASSED: Q180 rest ({time.time() - T_START:.0f} s)")
        sys.exit(0)

    B0, HW = Fr(-9, 10), Fr(1, 256)
    if "--block" in sys.argv:                           # optional sandbox benchmark, not part of the gating run
        i_ = sys.argv.index("--block")
        A_, B_ = Fr(sys.argv[i_ + 1]), Fr(sys.argv[i_ + 2])
        t0 = time.time()
        st = rest_bb(B0, HW, A_, B_, 20_000_000, report=100_000)
        print(f"[2] THEOREM (block): for every real beta in [{B0}, {B0 + HW}] and every orbit-invariant start "
              f"w != pi_beta with tilt preimage {A_} <= s_4 <= {B_}, Dt(Tw) < Dt(w). Boxes {st} in "
              f"{time.time() - t0:.0f} s", flush=True)
        sys.exit(0)

    PIF = cube_setup(B0)
    c = [(PIF[k][0] + PIF[k][1]) / 2 for k in range(1, 5)]
    root = [(c[k] - 1e-3, c[k] + 1e-3) for k in range(4)]
    t0 = time.time()
    try:
        rest_bb(B0, HW, None, None, 5_000, use_cube=False, root=root)
        raise SystemExit("NEGATIVE CONTROL FAILED: certified a box containing s = pi_beta0 without the cube")
    except AssertionError as e:
        print(f"[3] NEGATIVE CONTROL: without the cube test a 2e-3 box around s = pi_beta0 does not certify "
              f"({str(e)[:40]}...), as it must ({time.time() - t0:.0f} s)", flush=True)
    print(f"ALL CHECKS PASSED: Q180 ({time.time() - T_START:.0f} s)")
