#!/usr/bin/env python3
r"""Q172 [derive] (Gate E), declared P/8 level-resolved hidden readout on orbit-invariant starts:
a box test that bounds H = Dt(Tw) - Dt(w) from above by an explicit quadratic form. It brings the
global KL second law at beta = 0 into the gating budget and proves it on whole beta-slabs.

Notation (Q167/Q168): z = L w, z' = L T w, q = L pi_beta, t_i = z_i/q_i - 1, t'_i = z'_i/q_i - 1,
Dt(w) = KL(z || q) = sum_i q_i h(t_i), h(t) = (1+t) ln(1+t) - t  (sum_i q_i t_i = 0, L stochastic).

Key identity:  h(t) = t^2 phi(t),  phi(t) = int_0^1 (1-s)/(1+st) ds,
so phi is positive and strictly decreasing on [-1, oo), phi(-1) = 1, phi(0) = 1/2.
Chart, centred at pi_beta: w = pi_beta + B eta (B = [-1;I4], eta in R^4), s_i = (L B eta)_i,
s'_i = (L T B eta)_i (T pi = pi), so q_i h(t_i) = phi(t_i) s_i^2 / q_i.  On a box in eta with
t'_i >= a'_i and t_i <= b_i at every simplex point (and t, t' >= -1 there, since z, z' >= 0):

    H(eta) <= F_box(eta) = sum_i phi(a'_i) s'_i^2/q_i - sum_i phi(b_i) s_i^2/q_i,      (*)

a quadratic form in eta. No logarithm is evaluated per box and nothing is singular at the faces.
A box is certified if one of the following holds:
  (neg)  sup_box F_box < 0, by an exact-quadratic centred bound (box excludes eta = 0);
  (def)  F_box is negative definite (exact Fraction LDL^T): H < 0 on the box off eta = 0;
  (chi2) slabs only: max_i phi(a'_i) * 19/20 < min_i phi(b_i). Then
         H <= max phi(a') chi2(z') - min phi(b) chi2(z) <= (19/20 max phi(a') - min phi(b)) chi2(z) < 0
         off pi_beta, by the Q169 A theorem chi2(z') <= (19/20) chi2(z) for every beta in [0, 8];
  (out)  the box misses the simplex.
For a beta-slab [b1, b2] all of T, pi, q, L T B are interval enclosures valid for every real beta in
the slab (x = e^{-beta (sqrt5 - 1)} as an interval), so every bound holds for all beta in the slab.

What the certificate proves (see Q172_P8_KL_LAW_SLABS.md):
  [1] phi table: rigorous enclosures of phi on a grid (series for |t| <= 1/16, Q168 table logs
      otherwise), checked consistent with monotone decrease.
  [2] THEOREM beta = 0 (reproduces Q170 C, which needed 2.74M boxes / 1002 s on CI): Dt(Tw) <= Dt(w)
      for every invariant start, equality only at pi_0.
  [3] THEOREM for every real beta in [1, 33/32] and in [3, 97/32]: Dt(Tw) <= Dt(w), equality only at
      pi_beta (slabs are certified as wholes, not sampled).
  [4] (--cover A B, compute job) adaptive slab cover of [A, B] by bisection; exit 0 iff covered.
Floats are outward rounded after every operation (Q168 helpers); logs come from the Q168
Fraction-atanh table. The Q168 certificate (which runs Q167, Q166, Q165) and the Q169 certificate
are executed unmodified first. Exit non-zero on any failure.
"""
import bisect
import contextlib
import io
import runpy
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q168 = HERE.parent / "2026-12-02_q168_p8_second_law_beta3" / "Q168_P8_SECOND_LAW.py"
Q169 = HERE.parent / "2026-12-02_q169_p8_second_law_uniform_beta" / "Q169_P8_SECOND_LAW_UNIFORM.py"
T_START = time.time()
_argv = sys.argv
sys.argv = [_argv[0]]                       # the imported certificates see no flags
with contextlib.redirect_stdout(io.StringIO()):
    h8 = runpy.run_path(str(Q168), run_name="q168_import")      # raises on any Q168..Q165 failure
    h9 = runpy.run_path(str(Q169), run_name="q169_import")      # raises unless Q169 A is certified
sys.argv = _argv
assert h9["LAM"] == Fr(19, 20) and h9["BETA_MAX"] == 8
print(f"[0] Q168 (runs Q167, Q166, Q165) and Q169 certificates executed unmodified; all assertions passed "
      f"({time.time() - T_START:.0f} s). Q169 A: chi2(LTw||q) <= (19/20) chi2(Lw||q) for all beta in [0, 8]")

Iv, I0, I1, objects, L_IV = h8["Iv"], h8["I0"], h8["I1"], h8["objects"], h8["L_IV"]
log_pt, ilog, f2iv = h8["log_pt"], h8["ilog"], h8["f2iv"]
iadd, isub, imul, idiv, dnf, upf = h8["iadd"], h8["isub"], h8["imul"], h8["idiv"], h8["dnf"], h8["upf"]
S5, exp_iv, N, LEV, size, DT = h8["S5"], h8["exp_iv"], h8["N"], h8["LEV"], h8["size"], h8["DT"]
assert DT == Fr(1, 13)


# ---------------------------------------------------------------------------------------------
# phi(t) = h(t)/t^2, h(t) = (1+t)ln(1+t) - t, phi(t) = int_0^1 (1-s)/(1+st) ds: decreasing on
# (-1, oo), phi(-1) = 1, phi(0) = 1/2, phi > 0.  Rigorous float enclosures on a grid.
# ---------------------------------------------------------------------------------------------
def phi_enc(t):
    if t == -1.0:
        return (1.0, 1.0)
    if abs(t) <= 1 / 16:
        tf, N = Fr(t), 24
        s = sum(((-tf) ** n / ((n + 1) * (n + 2)) for n in range(N)), Fr(0))
        tail = abs(tf) ** N / ((N + 1) * (N + 2) * (1 - abs(tf)))
        return f2iv(s - tail, s + tail)
    opt = (dnf(1.0 + t), upf(1.0 + t))
    lg = ilog(opt)
    hh = isub(imul(opt, lg), (t, t))
    t2 = imul((t, t), (t, t))
    r = idiv(hh, t2)
    return (max(r[0], 0.0), r[1])


def make_grid(tmax):
    g = [-1.0 + j / 1024 for j in range(3 * 1024 + 1)]          # exact floats on [-1, 2]
    while g[-1] < tmax:
        g.append(g[-1] * (1 + 1 / 256))
    enc = [phi_enc(t) for t in g]
    for j in range(len(g) - 1):                                 # sanity: enclosures consistent with decrease
        assert enc[j + 1][0] <= enc[j][1]
    return g, enc


def phi_up(a, G):           # upper bound of phi on [a, oo)
    g, enc = G
    if a <= -1.0:
        return 1.0
    j = bisect.bisect_right(g, a) - 1                           # g[j] <= a
    return enc[j][1]


def phi_lo(b, G):           # lower bound of phi on (-1, b]
    g, enc = G
    if b > g[-1]:
        return 0.0
    j = bisect.bisect_left(g, b)                                # g[j] >= b
    return enc[j][0]


def tup(v):
    return f2iv(v.lo, v.hi)


def setup(beta):
    T, PI, LT, q = objects(Fr(beta))
    R = [[tup(L_IV[i][k + 1] - L_IV[i][0]) for k in range(4)] for i in range(5)]
    RP = [[tup(LT[i][k + 1] - LT[i][0]) for k in range(4)] for i in range(5)]
    QF = [tup(v) for v in q]
    PIF = [tup(v) for v in PI]
    tmax = max(upf(1 / QF[i][0]) for i in range(5))
    G = make_grid(tmax)
    return dict(R=R, RP=RP, QF=QF, PIF=PIF, G=G, chi2=False)


def dot(row, box):
    v = (0.0, 0.0)
    for k in range(4):
        v = iadd(v, imul(row[k], box[k]))
    return v


def absrad(row, rad):
    s = 0.0
    for k in range(4):
        s = upf(s + upf(max(abs(row[k][0]), abs(row[k][1])) * rad[k]))
    return s


def weights(S, box):
    """On this box: u_i >= phi(t'_i), l_i <= phi(t_i) at every simplex point; alpha'_i = u_i/q_i
    rounded up, alpha_i = l_i/q_i rounded down. Valid because phi is decreasing and t, t' >= -1."""
    R, RP, QF, G = S["R"], S["RP"], S["QF"], S["G"]
    ap, am, us, ls = [], [], [], []
    for i in range(5):
        tlo = idiv(dot(RP[i], box), QF[i])[0]
        u = phi_up(tlo, G)
        thi = idiv(dot(R[i], box), QF[i])[1]
        l_ = phi_lo(thi, G)
        us.append(u)
        ls.append(l_)
        ap.append(upf(u / QF[i][0]))
        am.append(dnf(l_ / QF[i][1]))
    return ap, am, max(us), min(ls)


def neg_def(S, ap, am):
    """Rigorous: Q = sum ap_i r'_i r'_i^T - sum am_i r_i r_i^T negative definite (exact Fraction LDL^T)."""
    R, RP = S["R"], S["RP"]
    Q = [[(0.0, 0.0)] * 4 for _ in range(4)]
    for a in range(4):
        for b in range(4):
            v = (0.0, 0.0)
            for i in range(5):
                v = iadd(v, imul((ap[i], ap[i]), imul(RP[i][a], RP[i][b])))
                v = isub(v, imul((am[i], am[i]), imul(R[i][a], R[i][b])))
            Q[a][b] = v
    Mc = [[-(Fr(Q[a][b][0]) + Fr(Q[a][b][1]) + Fr(Q[b][a][0]) + Fr(Q[b][a][1])) / 4 for b in range(4)]
          for a in range(4)]
    rho = max(max(Fr(Q[a][b][1]) + Mc[a][b], -Mc[a][b] - Fr(Q[a][b][0])) for a in range(4) for b in range(4))
    A = [[Mc[a][b] - (4 * rho if a == b else 0) for b in range(4)] for a in range(4)]
    for c in range(4):
        piv = A[c][c]
        if piv <= 0:
            return False
        for r_ in range(c + 1, 4):
            f = A[r_][c] / piv
            for s_ in range(c, 4):
                A[r_][s_] -= f * A[c][s_]
    return True


def centred(S, ap, am, box):
    """Upper bound of F(eta) = sum ap_i (r'_i.eta)^2 - sum am_i (r_i.eta)^2 on the box, and split scores."""
    R, RP = S["R"], S["RP"]
    c = [((b[0] + b[1]) / 2, (b[0] + b[1]) / 2) for b in box]
    rad = [upf(max(b[1] - c[k][0], c[k][0] - b[0])) for k, b in enumerate(box)]
    tot = (0.0, 0.0)
    g = [(0.0, 0.0)] * 4
    quad = 0.0
    sc = [0.0] * 4
    for rows, al, sg in ((RP, ap, 1), (R, am, -1)):
        for i in range(5):
            s = dot(rows[i], c)
            A_ = (al[i], al[i])
            v = imul(A_, imul(s, s))
            tot = iadd(tot, v) if sg > 0 else isub(tot, v)
            As = imul(A_, s)
            ar = absrad(rows[i], rad)
            for k in range(4):
                u = imul(As, rows[i][k])
                g[k] = iadd(g[k], u) if sg > 0 else isub(g[k], u)
                sc[k] += al[i] * max(abs(rows[i][k][0]), abs(rows[i][k][1])) * ar
            if sg > 0:
                quad = upf(quad + upf(al[i] * upf(ar * ar)))
    ub = tot[1]
    for k in range(4):
        gk = upf(max(abs(g[k][0]), abs(g[k][1])))
        ub = upf(ub + upf(2 * upf(gk * rad[k])))
        sc[k] = (sc[k] + gk) * rad[k]
    ub = upf(ub + quad)
    return ub, sc


def run_bb(S, maxboxes):
    PIF = S["PIF"]
    root = [(dnf(-PIF[k + 1][1]), upf(1 - PIF[k + 1][0])) for k in range(4)]
    st = {"boxes": 0, "neg": 0, "def": 0, "chi2": 0, "outside": 0, "maxdepth": 0}
    stack = [(root, 0)]
    while stack:
        box, dep = stack.pop()
        st["boxes"] += 1
        st["maxdepth"] = max(st["maxdepth"], dep)
        assert st["boxes"] < maxboxes, "branch-and-bound did not finish"
        lo_sum = 0.0
        for b in box:
            lo_sum = dnf(lo_sum + b[0])
        if lo_sum > PIF[0][1]:                  # w_0 = pi_0 - sum eta < 0 on the whole box
            st["outside"] += 1
            continue
        ap, am, umax, lmin = weights(S, box)
        if S["chi2"] and Fr(umax) * Fr(19, 20) < Fr(lmin):     # (Q169 A) chi2(z') <= (19/20) chi2(z)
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
        assert box[k][1] - box[k][0] > 1e-12, f"stalled at {box}"
        mid = (box[k][0] + box[k][1]) / 2
        b1, b2 = list(box), list(box)
        b1[k], b2[k] = (box[k][0], mid), (mid, box[k][1])
        stack.append((b1, dep + 1))
        stack.append((b2, dep + 1))
    return st



def objects_slab(b1, b2):
    """Interval T, pi, LT, q valid for every real beta in [b1, b2], 0 <= b1 < b2 (rational)."""
    b1, b2 = Fr(b1), Fr(b2)
    assert 0 <= b1 < b2
    Y1 = exp_iv(Iv(b1) * (S5 - 1))
    Y2 = exp_iv(Iv(b2) * (S5 - 1))
    x = Iv(Y2.inv().lo, Y1.inv().hi)                    # x = e^{-beta g1} in this interval
    dn = (x + 1).inv()
    upr = 1 - dn                                        # x/(x+1) = 1 - 1/(x+1)
    T = [[I0] * 5 for _ in range(5)]
    for c in range(5):
        for c2 in range(5):
            if c2 != c and N[c][c2] and LEV[c2] != LEV[c]:
                T[c2][c] = Iv(DT * N[c][c2]) * (dn if LEV[c2] < LEV[c] else upr)
        T[c][c] = 1 - sum((T[c2][c] for c2 in range(5) if c2 != c), I0)
        assert T[c][c].lo > 0
    # pi_c = size_c x^{lev_c} / Z: write each as 1/(sum_k size_k/size_c x^{lev_k - lev_c})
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


def setup_slab(b1, b2):
    T, PI, LT, q = objects_slab(b1, b2)
    R = [[tup(L_IV[i][k + 1] - L_IV[i][0]) for k in range(4)] for i in range(5)]
    RP = [[tup(LT[i][k + 1] - LT[i][0]) for k in range(4)] for i in range(5)]
    QF = [tup(v) for v in q]
    PIF = [tup(v) for v in PI]
    tmax = max(upf(1 / QF[i][0]) for i in range(5))
    assert Fr(b2) <= 8                                  # Q169 A holds for every beta in [0, 8]
    return dict(R=R, RP=RP, QF=QF, PIF=PIF, G=make_grid(tmax), chi2=True)


def overlap(a, b):
    return a.lo <= b.hi and b.lo <= a.hi


def check_slab_objects(b1, b2):
    """Sanity: the slab enclosures intersect the Q168 point enclosures at both ends."""
    Ts, Ps, LTs, qs = objects_slab(b1, b2)
    for bb in (b1, b2):
        Tp, Pp, LTp, qp = objects(Fr(bb))
        assert all(overlap(Ts[i][j], Tp[i][j]) and overlap(LTs[i][j], LTp[i][j]) for i in range(5) for j in range(5))
        assert all(overlap(Ps[i], Pp[i]) and overlap(qs[i], qp[i]) for i in range(5))


# [1] phi table sanity (the table itself is re-checked inside make_grid at every setup)
G0 = make_grid(10.0)
for tv in (-1.0, -0.5, -1 / 32, 0.0, 1 / 32, 0.75, 3.0, 9.5):
    lo, hi = phi_enc(tv)
    assert lo <= hi and hi - lo < 1e-12
    if tv not in (-1.0, 0.0):
        import math
        ref = ((1 + tv) * math.log1p(tv) - tv) / tv ** 2        # float reference (cancellation-prone)
        assert lo - 1e-9 <= ref <= hi + 1e-9
assert phi_enc(0.0)[0] <= 0.5 <= phi_enc(0.0)[1] and phi_enc(-1.0) == (1.0, 1.0)
print(f"[1] phi = h/t^2 table: {len(G0[0])} grid points on [-1, 10], rigorous enclosures, monotone-consistent")

# [2] beta = 0
t0 = time.time()
st = run_bb(setup(0), 20_000_000)
print(f"[2] THEOREM (beta = 0, every orbit-invariant start): Dt(Tw) <= Dt(w), equality only at pi_0. "
      f"Boxes {st} in {time.time() - t0:.0f} s (Q170 C needed 2.74M boxes / 1002 s on CI)")

# [3] two beta-slabs, certified as wholes
for b1, b2 in ((Fr(1), Fr(33, 32)), (Fr(3), Fr(97, 32))):
    t0 = time.time()
    check_slab_objects(b1, b2)
    st = run_bb(setup_slab(b1, b2), 20_000_000)
    print(f"[3] THEOREM (every real beta in [{b1}, {b2}], every orbit-invariant start): Dt(Tw) <= Dt(w), "
          f"equality only at pi_beta. Boxes {st} in {time.time() - t0:.0f} s")


def cover(A, B, w0=Fr(1, 32), wmin=Fr(1, 2048), maxboxes=2_500_000):
    todo, done, missed = [], [], []
    a = A
    while a < B:
        todo.append((a, min(a + w0, B)))
        a = min(a + w0, B)
    todo.reverse()
    while todo:
        b1, b2 = todo.pop()
        t0 = time.time()
        try:
            st = run_bb(setup_slab(b1, b2), maxboxes)
            done.append((b1, b2))
            print(f"    slab [{b1}, {b2}] CERTIFIED: {st['boxes']} boxes, {time.time() - t0:.0f} s", flush=True)
        except AssertionError as e:
            print(f"    slab [{b1}, {b2}] not certified ({str(e)[:40]}), {time.time() - t0:.0f} s", flush=True)
            if b2 - b1 > wmin:
                m = (b1 + b2) / 2
                todo.append((m, b2))
                todo.append((b1, m))
            else:
                missed.append((b1, b2))
    return done, missed


if "--cover" in sys.argv:
    i = sys.argv.index("--cover")
    A, B = Fr(sys.argv[i + 1]), Fr(sys.argv[i + 2])
    assert 0 <= A < B <= 8
    done, missed = cover(A, B)
    print(f"[4] COVER of [{A}, {B}]: {len(done)} slabs certified, {len(missed)} uncovered: "
          + ", ".join(f"[{a}, {b}]" for a, b in missed))
    assert not missed, "cover incomplete"
    print(f"[4] THEOREM: for every real beta in [{A}, {B}] and every orbit-invariant start, Dt(Tw) <= Dt(w), "
          "equality only at pi_beta")
print(f"ALL CHECKS PASSED: Q172 ({time.time() - T_START:.0f} s)")
