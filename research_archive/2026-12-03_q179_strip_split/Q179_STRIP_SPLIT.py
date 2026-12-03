#!/usr/bin/env python3
r"""Q179 [derive] (Gate E; the beta-slab programme on [-9/10, -1/4]), declared P/8 level-resolved hidden
readout, orbit-invariant starts, 4-D strip 0 <= w_barrier <= 1/256.  Notation of Q167/Q168/Q177/Q178.

Q178 built the 4-D tilt-chart mean-value beta-slab test but split boxes on the widest coordinate (s4
weighted x64); its strip slab [-9/10, -9/10 + 1/256] had not finished after 1.7M boxes.  Q179 keeps every
Q178 bound UNCHANGED (pt_ival, pt_taylor, dG_naive, dG_centred, the strip covering lemma, s4max are
imported from the Q178 module, which is executed first and runs Q177, Q168, Q167, Q166, Q165 unmodified)
and changes only the choice of split coordinate, which cannot affect soundness: a box is discarded only
when the Q178 certificate  a + h * d < 0  holds on it (a = sup H(., beta0) on the box, d = sup dG/dbeta
over box x slab).

Split rule (gradient guided, the Q175 rule extended by the slab term).  For a box that does not certify,
score_k = |taylor term_k| + h * |d_k D| r_k, where taylor term_k = sup over the box of g_k (s_k - c_k)
(Q174/Q175 taylor test at beta0) and |d_k D| r_k is the s_k contribution to the Q177 centred form of
dG/dbeta; split the k maximising score_k + 1e-3 * width_k (fallback: widest coordinate when a test is
undefined on the box).

What the certificate proves:
  [3] (default; gating check research.q179_strip_split, ~3.5 min) NEGATIVE CONTROL: under the new split the
      strip slab [-227/250, -227/250 + 1/256] (contains the Q168 D rise, w_4 = 0) does not certify.
  [2] (--slab B0 H; check research.q179_strip_slab runs --slab -9/10 1/256, ~6 min) THEOREM: for every real
      beta in [B0, B0 + H] and every orbit-invariant start with 0 <= w_barrier <= 1/256, Dt(Tw) < Dt(w).
  [4] (--strip A B W; job q179-strip-cover) adaptive cover of beta in [A, B] by 4-D strip slabs (Q178
      driver, new split; per-slab box cap 1.5M so a failing wide slab costs at most ~1 h before halving).
Exit non-zero on any failure.
"""
import contextlib
import io
import math
import runpy
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q178 = HERE.parent / "2026-12-03_q178_tilt_slab_4d" / "Q178_TILT_SLAB_4D.py"
T_START = time.time()
_argv = sys.argv
sys.argv = [_argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    m8 = runpy.run_path(str(Q178), run_name="q179_import")   # runs Q177 -> Q168..Q165 module asserts
sys.argv = _argv
print(f"[0] Q178 module (runs Q177, Q168, Q167, Q166, Q165 unmodified) loaded; all assertions passed "
      f"({time.time() - T_START:.0f} s)", flush=True)

h8 = m8["h8"]
iadd, isub, imul, ilog, dnf, upf = h8["iadd"], h8["isub"], h8["imul"], h8["ilog"], h8["dnf"], h8["upf"]
pt_setup, pt_ival, pt_taylor, dotn, absradn = (m8[k] for k in ("pt_setup", "pt_ival", "pt_taylor", "dotn", "absradn"))
dG_naive, dG_centred, D_ad, s4max, slab_setup = (m8[k] for k in ("dG_naive", "dG_centred", "D_ad", "s4max", "slab_setup"))
NS, DELTA = m8["NS"], m8["DELTA"]
assert NS == 4 and DELTA == Fr(1, 256)


def taylor_terms(S, box):
    """Per-coordinate terms of the Q178 pt_taylor bound (same arithmetic; used only to choose a split)."""
    A, R, AP, RP, LQ = S["A"], S["R"], S["AP"], S["RP"], S["LQ"]
    c = [(b[0] + b[1]) / 2 for b in box]
    if sum(c) >= 1.0:
        lo_s = sum(b[0] for b in box)
        if lo_s >= 1.0: return None
        lam = (1.0 - lo_s) / (sum(c) - lo_s) / 2
        c = [b[0] + lam * (c[k] - b[0]) for k, b in enumerate(box)]
    gr = [(0.0, 0.0)] * NS
    for A_, rows, sg in ((AP, RP, 1), (A, R, -1)):
        for i in range(5):
            z = iadd(A_[i], dotn(rows[i], [(v, v) for v in c]))
            if z[0] <= 0: return None
            l1 = iadd(ilog(z), (1.0, 1.0))
            for k in range(NS):
                u = imul(rows[i][k], l1)
                gr[k] = iadd(gr[k], u) if sg > 0 else isub(gr[k], u)
    for i in range(5):
        for k in range(NS):
            gr[k] = isub(gr[k], imul(isub(RP[i][k], R[i][k]), LQ[i]))
    out = []
    for k in range(NS):
        dl, dh = box[k][0] - c[k], box[k][1] - c[k]
        out.append(max(abs(gr[k][0] * dh), abs(gr[k][1] * dh), abs(gr[k][0] * dl), abs(gr[k][1] * dl)))
    return out


def slab_terms(P, box):
    """s_k contributions sup|d_k D| r_k of the Q177/Q178 centred form (used only to choose a split)."""
    if sum(b[0] for b in box) >= 1.0: return None
    full = D_ad(P, box, True)
    if full is None: return None
    out = []
    for k in range(NS):
        r = max(box[k][1] - box[k][0], 0.0) / 2
        out.append(max(abs(full.g[k][0]), abs(full.g[k][1])) * r)
    return out


def strip_bb(b0, h, maxboxes, report=0):
    """Q178 strip_bb verbatim except the split coordinate (see module docstring)."""
    P = slab_setup(b0, h)
    S0 = pt_setup(Fr(b0))
    hF = upf(float(Fr(h)))
    S4, _ = s4max(h)
    st = {"boxes": 0, "ival": 0, "taylor": 0, "outside": 0, "dneg": 0, "centred": 0, "fallback": 0}
    stack = [[(0.0, 1.0)] * 3 + [(0.0, S4)]]
    t0 = time.time()
    while stack:
        box = stack.pop()
        st["boxes"] += 1
        assert st["boxes"] < maxboxes, "strip slab branch-and-bound did not finish"
        if report and st["boxes"] % report == 0:
            print(f"    ... {st} {time.time() - t0:.0f} s, stack {len(stack)}", flush=True)
        lo_sum = 0.0
        for b in box: lo_sum = dnf(lo_sum + b[0])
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
            if d > 0 and upf(a + upf(hF * d)) >= 0:
                dc = dG_centred(P, box)
                if dc < d: d = dc; st["centred"] += 1
            if d <= 0 or upf(a + upf(hF * d)) < 0:
                st[kind] += 1
                if d <= 0: st["dneg"] += 1
                continue
        # ---- split choice (the only change from Q178) ----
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


if __name__ == "__main__":
    if "--slab" in sys.argv:
        i_ = sys.argv.index("--slab")
        B0, HW = Fr(sys.argv[i_ + 1]), Fr(sys.argv[i_ + 2])
        t0 = time.time()
        st, S4 = strip_bb(B0, HW, 60_000_000, report=200_000)
        print(f"[2] THEOREM (4-D strip slab): for every real beta in [{B0}, {B0 + HW}] and every orbit-invariant "
              f"start with 0 <= w_barrier <= {DELTA}, Dt(Tw) < Dt(w) (s-chart covered: s4 <= {S4}). "
              f"Boxes {st} in {time.time() - t0:.0f} s", flush=True)
        print(f"ALL CHECKS PASSED: Q179 slab ({time.time() - T_START:.0f} s)")
        sys.exit(0)

    if "--strip" in sys.argv:
        i_ = sys.argv.index("--strip")
        A_, B_, W_ = (Fr(v) for v in sys.argv[i_ + 1:i_ + 4])
        assert A_ < B_ <= Fr(-1, 4)
        cur, wcur, wmin, done, bad = A_, W_, Fr(1, 2 ** 14), [], []
        while cur < B_:
            b_ = min(cur + wcur, B_)
            t0 = time.time()
            try:
                st, S4 = strip_bb(cur, b_ - cur, 1_500_000)
                done.append((cur, b_))
                print(f"  slab [{cur}, {b_}] certified (s4 <= {S4}): {st} ({time.time() - t0:.0f} s)", flush=True)
                cur, wcur = b_, (min(2 * wcur, Fr(1, 16)) if st["boxes"] < 400_000 else wcur)
            except AssertionError as e:
                print(f"  slab [{cur}, {b_}] not certified ({str(e)[:50]}); halving", flush=True)
                if b_ - cur <= wmin:
                    bad.append((cur, b_)); cur = b_
                else:
                    wcur = (b_ - cur) / 2
        assert not bad, f"uncovered slabs: {bad}"
        print(f"THEOREM (4-D strip cover): for every real beta in [{A_}, {B_}] and every orbit-invariant start "
              f"with 0 <= w_barrier <= {DELTA}, Dt(Tw) < Dt(w) ({len(done)} slabs, {time.time() - T_START:.0f} s)")
        sys.exit(0)

    t0 = time.time()
    try:
        strip_bb(Fr(-227, 250), Fr(1, 256), 100_000)
        raise SystemExit("NEGATIVE CONTROL FAILED: certified a 4-D strip slab containing the Q168 D rise at -227/250")
    except AssertionError as e:
        print(f"[3] NEGATIVE CONTROL: the 4-D strip slab [-227/250, -227/250 + 1/256] does not certify under the "
              f"new split ({str(e)[:40]}...), as it must ({time.time() - t0:.0f} s)", flush=True)
    print(f"ALL CHECKS PASSED: Q179 ({time.time() - T_START:.0f} s)")
