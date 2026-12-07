#!/usr/bin/env python3
"""s2 · P2.3 · the frame rule FR structurally: the condition on D that kills the 90° coefficient.

Setting (exactly as in s2.gate_a_soft_lines_hecke): Abar_D = (1/60) Σ_g g·M_D·g⁻¹ with M_D = (I - Q_D)ᵀ(I - Q_D),
Q_D = Q2/2 written in code coordinates through the signed dictionary D; W2/W4 in the Seidel basis e_P = s_P chi_P,
where Abar_D is a combination of the six A5 orbitals; x_F(D) = its coefficient on the 90° (same-frame) orbital.
FR(W2) := x_F(W2; D) = 0.

  Part 1  The Walsh-shift lemma (exact, 64 characters). On history Walsh characters psi_T (T ⊆ {0..5} = time
          positions): Q psi_T = [0 ∉ T] psi_{T-1}, Qᵀ psi_T = [5 ∉ T] psi_{T+1}, QᵀQ = projector onto {psi_T : 0 ∉ T}.
          Through D, chi_m(idx h) = (-1)^{eps(T)} psi_T(h) with T = pi⁻¹(m), pi(j) = D[j]//2, eps_j = D[j]&1.
  Part 2  Closed formula (all 768 classes, against the direct twirl): with v_j = the vertex D chooses at time j and
          tau(j,k) = +1 if v_j, v_k are icosahedron-adjacent, -1 if not,
            x_F(W2; D) = -(1/15) Σ_{e ∈ E2(D)} tau(e),   E2(D) = { {j,k} -> {j+1,k+1} : 0 ≤ j < k ≤ 4,
                                                             pi{j,k} ⊥ pi{j+1,k+1} (same octahedral frame) },
            x_F(W4; D) = -(1/15) Σ_{e ∈ E4(D)} tau(e),   E4(D) = { {a,5} -> {0,a+1} : 1 ≤ a ≤ 3, same frame },
          tau(e) = tau(T) tau(T'). So FR(W2) ⟺ the one-step time shifts that stay inside one octahedral frame carry
          zero net adjacency sign. Only the pulled-back A5 total T_D (Q45) and the adjacency signs enter.
  Part 3  Classification by the pulled-back total: the six totals on the digits, their in-frame shift steps
          (n2, n4), and the FR census per total (128 classes each). Totals with odd n2 never satisfy FR(W2).
  Part 4  The base B = {1, 3, 5, X} (archived Q65 run unmodified): totals, steps and signs; orbit 1 is FR because its
          two in-frame steps carry opposite signs (or it has none), the others are not.
  Part 5  Lifts. Abar^avg := twirl(2I - Q - Qᵀ) = E_sigma[Abar^sigma] satisfies Abar^avg - Abar^Q = K/6 (K = Walsh
          weight), so x_F(avg) = x_F(Q) on every class: FR(avg) = FR(Q) exactly. For sigma_0 (cyclic digit rotation)
          and sigma_1 (rotation with the new digit complemented): x_F^sigma = -(1/15) Σ over the in-frame steps of the
          cyclic rotation, with the wrap sign (-1)^{b[0∈T]} (W2) / (-1)^{b[0∉T]} (W4); census and base values.

Run from this folder: python certificate.py   (exit 0 = every check passed)
Negative control:      python certificate.py --negative-control   (asserts the formula without the adjacency signs; must exit 1)
"""
from __future__ import annotations

import contextlib
import io
import os
import pathlib
import runpy
import sys
import time
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cathedral_engine import geometry, histories  # noqa: E402
from cathedral_engine.fields import Q5  # noqa: E402

NEG = "--negative-control" in sys.argv
Q65 = "research_archive/2026-11-13_q65_horizon_conditioned_selection/Q65_HORIZON_SELECTION_CERTIFICATE.py"
TSTART = time.time()
NCHK = 0


def check(cond, msg):
    global NCHK
    if not bool(cond):
        print("FAIL:", msg)
        sys.exit(1)
    NCHK += 1
    print("  ok", msg)


N = 64
Q2 = histories.Q2().astype(np.int64)
CP = [np.array(p) for p in histories.a5_on_codes()]
classes = histories.a5_classes()
SEL = set(histories.selected_orbit()["classes"])
pc = np.array([bin(h).count("1") for h in range(N)])
W = np.array([[histories.walsh(m, y) for m in range(N)] for y in range(N)], dtype=np.int64)   # W[y, m] = chi_m(y)
AP = geometry.antipodal_pairs()
ADJ = geometry.icosahedron()["vertex_adjacency"]
V = geometry.vertices("icosahedron")


def twirl(Y):
    out = np.zeros((N, N), dtype=np.int64)
    for p in CP:
        out += Y[np.ix_(p, p)]
    return out


def code_matrix(D, succmap):
    """0/1 matrix of a history map (list of successor lists) in code coordinates through D."""
    idx = np.array(histories.dictionary_index(D))
    X = np.zeros((N, N), dtype=np.int64)
    for h in range(N):
        for t in succmap[h]:
            X[idx[h], idx[t]] += 1
    return X


SUCC_Q = [histories.succ(h) for h in range(N)]
SIG0 = histories.sigma_lift(histories.SIGMA0_BETA)
SIG1 = histories.sigma_lift(histories.SIGMA1_BETA)


def A240_Q(D):
    X = code_matrix(D, SUCC_Q)
    Y2 = 2 * np.eye(N, dtype=np.int64) - X
    return twirl(Y2.T @ Y2)                      # = 240 · Abar_D


def A240_lift(D, sig):
    X = code_matrix(D, [[sig[h]] for h in range(N)])
    Y2 = 2 * np.eye(N, dtype=np.int64) - 2 * X
    return twirl(Y2.T @ Y2)                      # = 240 · Abar^sigma


def A240_avg(D):
    X = code_matrix(D, SUCC_Q)
    return twirl(8 * np.eye(N, dtype=np.int64) - 2 * X - 2 * X.T)   # = 240 · twirl(2I - Q - Qᵀ)


# ------------------------------------------------------------------------------------------------ geometry
M2 = [m for m in range(N) if pc[m] == 2]
M4 = [63 ^ m for m in M2]
PAIRS = [tuple(i for i in range(6) if m >> i & 1) for m in M2]
seid = [1 if ADJ[AP[i][0]][AP[j][0]] else -1 for (i, j) in PAIRS]
S = np.diag(seid).astype(np.int64)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


NRM = [cross(V[AP[i][0]], V[AP[j][0]]) for (i, j) in PAIRS]
PERP = np.array([[int(a != b and dot(NRM[a], NRM[b]) == Q5(0)) for b in range(15)] for a in range(15)], dtype=np.int64)
FRAMES = sorted({frozenset([a] + [b for b in range(15) if PERP[a, b]]) for a in range(15)}, key=min)
AXIS_TOTAL = [frozenset(frozenset(PAIRS[q]) for q in fr) for fr in FRAMES]


def xF_direct(A):
    """90° orbital coefficient of A/240 on W2 and on W4 (Seidel basis); None if not constant on the orbital."""
    out = []
    for Mk in (M2, M4):
        Wk = W[:, Mk]
        C = S @ (Wk.T @ A @ Wk) @ S
        vals = set(C[PERP == 1].tolist())
        if len(vals) != 1:
            return None
        out.append(Fr(vals.pop(), 64 * 240))
    return tuple(out)


def vtx(D, j):
    return AP[D[j] // 2][D[j] & 1]


def tau(D, T):
    j, k = sorted(T)
    return 1 if ADJ[vtx(D, j)][vtx(D, k)] else -1


def axis_pair(D, T):
    return frozenset(D[j] // 2 for j in T)


def same_frame(D, T, U):
    a, b = axis_pair(D, T), axis_pair(D, U)
    return a != b and not (a & b) and any(a in fr and b in fr for fr in AXIS_TOTAL)


STEPS2 = [((j, k), (j + 1, k + 1)) for j, k in combinations(range(5), 2)]                 # T -> T+1, 5 ∉ T
STEPS4 = [((a, 5), (0, a + 1)) for a in range(5)]                                         # complements of the 4-set step
ROT = lambda T: tuple(sorted(((k - 1) % 6) for k in T))                                   # psi_T∘sigma = ± psi_{rot T}
STEPSR = [(T, ROT(T)) for T in combinations(range(6), 2)]


def E2(D):
    return [e for e in STEPS2 if same_frame(D, *e)]


def E4(D):
    return [e for e in STEPS4 if same_frame(D, *e)]


def ER(D):
    return [e for e in STEPSR if same_frame(D, *e)]


def xF_formula(D):
    sg = (lambda D, e: 1) if NEG else (lambda D, e: tau(D, e[0]) * tau(D, e[1]))
    return (Fr(-sum(sg(D, e) for e in E2(D)), 15), Fr(-sum(sg(D, e) for e in E4(D)), 15))


def xF_formula_lift(D, b):
    w2 = sum((-1) ** (b * int(0 in e[0])) * tau(D, e[0]) * tau(D, e[1]) for e in ER(D))
    w4 = sum((-1) ** (b * int(0 not in e[0])) * tau(D, e[0]) * tau(D, e[1]) for e in ER(D))
    return (Fr(-w2, 15), Fr(-w4, 15))


def pulled_total(D):
    inv = {D[j] // 2: j for j in range(6)}
    return frozenset(frozenset(frozenset(inv[a] for a in pr) for pr in fr) for fr in AXIS_TOTAL)


# ------------------------------------------------------------------------------------------------ Part 0
print("Part 0: provenance and the five frames")
check(len(FRAMES) == 5 and all(len(f) == 3 for f in FRAMES) and sorted(q for f in FRAMES for q in f) == list(range(15))
      and int(PERP.sum()) == 30,
      "the 15 two-fold axes (axis pairs P, normal to the mirror plane of P) fall into exactly 5 frames of 3 mutually "
      "perpendicular axes, exact in Q(√5)")
check(all(len(set().union(*fr)) == 6 for fr in AXIS_TOTAL),
      "each frame is a perfect matching of the 6 five-fold axes (a syntheme); the 5 frames form a synthematic total "
      "(the A5-invariant total T of Q45)")
D0 = (0, 2, 4, 6, 10, 9)
check(D0 in SEL and len(SEL) == 8, "D0 = (0,2,4,6,10,9) is in the Q64 selection (the bridge orbit, 8 classes)")

# ------------------------------------------------------------------------------------------------ Part 1
print("Part 1: the Walsh-shift lemma on history characters")
Qn = Q2  # = 2Q
ok_q = ok_qt = ok_qtq = True
for t in range(N):
    psi = W[:, t]
    T = {i for i in range(6) if t >> i & 1}
    tm = sum(1 << (i - 1) for i in T if i > 0)
    tp = sum(1 << (i + 1) for i in T if i < 5)
    ok_q &= np.array_equal(Qn @ psi, (2 * W[:, tm]) if 0 not in T else 0 * psi)
    ok_qt &= np.array_equal(Qn.T @ psi, (2 * W[:, tp]) if 5 not in T else 0 * psi)
    ok_qtq &= np.array_equal(Qn.T @ (Qn @ psi), (4 * psi) if 0 not in T else 0 * psi)
check(ok_q, "Q psi_T = psi_{T-1} if 0 ∉ T, and 0 if 0 ∈ T (Q = Q2/2 is the partial time shift on Walsh characters)")
check(ok_qt, "Qᵀ psi_T = psi_{T+1} if 5 ∉ T, and 0 if 5 ∈ T")
check(ok_qtq, "QᵀQ = the projector onto span{psi_T : 0 ∉ T}; so M = (I-Q)ᵀ(I-Q) has off-diagonal entries only between "
      "psi_T and psi_{T+1} (5 ∉ T), each equal to -64 in the unnormalised Walsh pairing")
ok_d = True
for D in list(classes[:64]) + [D0]:
    idx = histories.dictionary_index(D)
    for m in range(N):
        T = [j for j in range(6) if (m >> (D[j] // 2)) & 1]
        e = sum(D[j] & 1 for j in T) % 2
        t = sum(1 << j for j in T)
        ok_d &= all(W[idx[h], m] == (-1) ** e * W[h, t] for h in range(N))
check(ok_d, "through D: chi_m(idx h) = (-1)^{eps(T)} psi_T(h), T = pi⁻¹(m) (code characters are signed history "
      "characters; checked on 65 classes × 64 characters × 64 histories)")

# ------------------------------------------------------------------------------------------------ Part 2
print("Part 2: the closed formula for the 90° coefficient, all 768 classes")
XF, XFf, TOT = {}, {}, {}
ok_form = True
for D in classes:
    XF[D] = xF_direct(A240_Q(D))
    XFf[D] = xF_formula(D)
    TOT[D] = pulled_total(D)
    ok_form &= XF[D] is not None and XF[D] == XFf[D]
if NEG:
    check(ok_form, "NEGATIVE CONTROL: the formula without the adjacency signs tau (false)")
check(ok_form, "x_F(W2; D) = -(1/15) Σ_{E2(D)} tau(T)tau(T+1) and x_F(W4; D) = -(1/15) Σ_{E4(D)} tau(a,5)tau(0,a+1), "
      "equal to the direct twirl on all 768 classes")
fr2 = {D for D in classes if XF[D][0] == 0}
fr4 = {D for D in classes if XF[D][1] == 0}
check(len(fr2) == 192 and len(fr4) == 256 and fr2 <= fr4,
      "reproduces s2.gate_a_soft_lines_hecke Theorem 8: FR(W2) on 192 classes, FR(W4) on 256, FR(W2) ⊂ FR(W4)")
check(all(len(E2(D)) <= 5 and len(E4(D)) <= 3 for D in classes),
      "only the 6 disjoint shift steps can stay in one frame (T ∩ (T+1) = ∅ ⟺ k ≥ j+2), and they lie in 5 synthemes; "
      "a total holds at most 5 of them on W2 and at most 3 on W4")

# ------------------------------------------------------------------------------------------------ Part 3
print("Part 3: classification by the pulled-back total T_D")
totals = sorted(set(TOT.values()), key=lambda t: sorted(sorted(sorted(p) for p in s) for s in t))
check(len(totals) == 6 and all(sum(1 for D in classes if TOT[D] == t) == 128 for t in totals),
      "the pulled-back totals T_D are all 6 synthematic totals on the digits, each on 128 classes (two order classes, Q45)")
rows = []
for t in totals:
    cl = [D for D in classes if TOT[D] == t]
    n2 = {len(E2(D)) for D in cl}
    n4 = {len(E4(D)) for D in cl}
    assert len(n2) == 1 and len(n4) == 1
    n2, n4 = n2.pop(), n4.pop()
    c2 = sum(1 for D in cl if D in fr2)
    c4 = sum(1 for D in cl if D in fr4)
    dist2 = Counter(XF[D][0] * 15 for D in cl)
    rows.append((n2, n4, c2, c4, t, dict(sorted(dist2.items()))))
for n2, n4, c2, c4, t, d2 in sorted(rows, key=lambda r: (r[0], r[1])):
    syn = " ".join("|".join("".join(map(str, sorted(p))) for p in sorted(s, key=min)) for s in sorted(t, key=lambda s: sorted(min(p) for p in s)))
    print(f"     total {{{syn}}}: n2 = {n2}, n4 = {n4}; FR(W2) {c2}/128, FR(W4) {c4}/128; 15·x_F(W2) = -Σ tau values {d2}")
census = sorted((r[0], r[1], r[2], r[3]) for r in rows)
check(census == sorted(census) and sum(r[2] for r in rows) == 192 and sum(r[3] for r in rows) == 256,
      "the per-total FR counts add up to 192 (W2) and 256 (W4)")
check(all((r[2] == 0) == (r[0] % 2 == 1) for r in rows if r[0] % 2 == 1),
      "a total with an odd number n2 of in-frame steps never satisfies FR(W2) (a sum of an odd number of ±1 is odd)")
check(all(r[2] == 128 for r in rows if r[0] == 0) and all(r[3] == 128 for r in rows if r[1] == 0),
      "a total with no in-frame step satisfies FR on that block for every sign choice")
CENSUS3 = census

# ------------------------------------------------------------------------------------------------ Part 4
print("Part 4: the recorded base B = {1, 3, 5, X} (archived Q65 executed unmodified)")
cwd = os.getcwd()
os.chdir(ROOT)
try:
    t1 = time.time()
    with contextlib.redirect_stdout(io.StringIO()):
        g65 = runpy.run_path(str(ROOT / Q65))
except SystemExit as e:
    check(e.code in (0, None), f"archived Q65 certificate exited {e.code}")
finally:
    os.chdir(cwd)
print(f"     archived Q65 certificate executed unmodified ({time.time() - t1:.1f} s)")
O = {"1": set(g65["O1"]), "3": set(g65["O3"]), "5": set(g65["O5"]), "X": set(g65["X"])}
check(O["1"] == SEL and all(len(v) == 8 for v in O.values()), "Q65's orbit 1 is the bridge orbit; four base orbits of 8 classes")
BASE = {}
for b in O:
    sig = {(len(E2(D)), tuple(sorted(tau(D, e[0]) * tau(D, e[1]) for e in E2(D))),
            len(E4(D)), tuple(sorted(tau(D, e[0]) * tau(D, e[1]) for e in E4(D)))) for D in O[b]}
    BASE[b] = sig
    print(f"     orbit {b}: (n2, step signs W2, n4, step signs W4) = {sorted(sig)}; x_F = {sorted({XF[D] for D in O[b]})}")
check(all(len(BASE[b]) == 1 for b in BASE), "each base orbit has one (n2, signs, n4, signs) pattern on its 8 classes")
BASE_XF = {"1": (Fr(0), Fr(0)), "3": (Fr(1, 5), Fr(-1, 5)), "5": (Fr(1, 3), Fr(-1, 15)), "X": (Fr(-1, 15), Fr(-1, 5))}
check(all({XF[D] for D in O[b]} == {BASE_XF[b]} for b in O), "the base values of Hecke Theorem 8 follow from the step signs")
BASE_PAT = {b: next(iter(BASE[b])) for b in BASE}

# ------------------------------------------------------------------------------------------------ Part 5
print("Part 5: FR at the lift average, sigma_0 and sigma_1")
Wt = W.astype(np.int64)
ok_avg = ok_avgF = True
for D in classes:
    Aq, Aa = A240_Q(D), A240_avg(D)
    Dlt = Wt.T @ (Aa - Aq) @ Wt
    ok_avg &= np.array_equal(Dlt, np.diag(64 * 40 * pc))
    ok_avgF &= xF_direct(Aa) == XF[D]
check(ok_avg, "Abar^avg - Abar^Q = K/6 exactly on all 768 classes (K = Walsh weight; lift_criterion Lemma 1 re-derived: "
      "E_sigma[P_sigma] = Q, E_sigma[(I-P)ᵀ(I-P)] = 2I - Q - Qᵀ, twirl(I - QᵀQ) = K/6)")
check(ok_avgF, "so x_F(avg) = x_F(Q) on every class: FR at the lift average is FR for Q, class by class")
check(SIG0 == tuple(((2 * h) % 64) | (h >> 5) for h in range(N)) and SIG1 == tuple(((2 * h) % 64) | (1 ^ (h >> 5)) for h in range(N)),
      "sigma_0 is the cyclic digit rotation, sigma_1 the rotation with the wrapped digit complemented")
LIFT = {}
ok_lf = True
for nm, sig, b in (("sigma0", SIG0, 0), ("sigma1", SIG1, 1)):
    XL = {}
    for D in classes:
        XL[D] = xF_direct(A240_lift(D, sig))
        ok_lf &= XL[D] is not None and XL[D] == xF_formula_lift(D, b)
    LIFT[nm] = XL
check(ok_lf, "for sigma_0 and sigma_1 on all 768 classes: x_F^sigma = -(1/15) Σ over the in-frame steps T -> rot T of "
      "the cyclic rotation of tau(T)tau(rot T), with wrap sign (-1)^{b[0∈T]} on W2 and (-1)^{b[0∉T]} on W4")
check(all(LIFT["sigma0"][D][0] == LIFT["sigma0"][D][1] for D in classes)
      and all(LIFT["sigma1"][D][0] == -LIFT["sigma1"][D][1] for D in classes),
      "x_F(W4) = x_F(W2) at sigma_0 and x_F(W4) = -x_F(W2) at sigma_1: for both lifts FR(W2) ⟺ FR(W4)")
cnt = {nm: sum(1 for D in classes if LIFT[nm][D][0] == 0) for nm in LIFT}
both = {nm: {D for D in classes if LIFT[nm][D][0] == 0} for nm in LIFT}
q24 = histories.q24_orbits()
inv_ok = all(all(D in both[nm] for D in o) or not any(D in both[nm] for D in o) for nm in both for o in q24)
base_l = {nm: {b: sorted({LIFT[nm][D] for D in O[b]}) for b in O} for nm in LIFT}
for nm in LIFT:
    print(f"     {nm}: FR on {cnt[nm]} classes; base values (W2, W4): {base_l[nm]}")
nr = Counter(len(ER(D)) for D in classes)
print(f"     in-frame rotation steps per class: {dict(sorted(nr.items()))}")
check(inv_ok, "FR at sigma_0 and at sigma_1 is a union of whole Q24 orbits")
FR_LIFT_BASE = {nm: {b for b in O if all(LIFT[nm][D][0] == 0 for D in O[b])} for nm in LIFT}
print(f"     base orbits with FR: sigma0 {sorted(FR_LIFT_BASE['sigma0'])}, sigma1 {sorted(FR_LIFT_BASE['sigma1'])}, "
      f"Q/avg {sorted(b for b in O if O[b] <= fr2)}")
check(cnt == {"sigma0": 480, "sigma1": 320} and FR_LIFT_BASE == {"sigma0": {"1", "3"}, "sigma1": {"1"}}
      and nr == Counter({0: 128, 2: 384, 6: 256}),
      "FR holds on 480 classes at sigma_0 and on 320 at sigma_1; inside B it holds on orbits 1 and 3 at sigma_0 and on "
      "orbit 1 alone at sigma_1 (and at Q and at the lift average)")

# ------------------------------------------------------------------------------------------------ Part 6
print("Part 6: structure: the digit rotation rho (i -> i+1 mod 6) acting on the six totals")


def rsyn(s, k=1):
    return frozenset(frozenset((i + k) % 6 for i in p) for p in s)


def rtot(t, k=1):
    return frozenset(rsyn(s, k) for s in t)


def cycle_type(items, f):
    seen, out = set(), []
    for x in items:
        if x in seen:
            continue
        n, y = 0, x
        while y not in seen:
            seen.add(y)
            y = f(y)
            n += 1
        out.append(n)
    return sorted(out)


T0 = TOT[D0]
fixed1 = [t for t in totals if rtot(t) == t]
check(len(fixed1) == 1 and fixed1[0] == T0 and all(TOT[D] == T0 for D in O["1"]),
      "exactly one total on the digits is invariant under the digit rotation rho, and it is the pulled-back total T0 of "
      "the bridge orbit (all 8 classes)")
check(cycle_type(list(T0), rsyn) == [2, 3] and cycle_type(totals, rtot) == [1, 2, 3],
      "rho permutes the 5 synthemes (frames) of T0 as a 2-cycle and a 3-cycle (no fixed frame), and the 6 totals with "
      "cycle type (3, 2, 1) (the outer automorphism of S6 sends the 6-cycle to that type)")
check(all(len(ER(D)) == 0 for D in classes if TOT[D] == T0) and all(len(ER(D)) > 0 for D in classes if TOT[D] != T0),
      "no cyclic rotation step d -> rho(d) stays inside a frame of T0 (it would force rho to fix that frame), and every "
      "other total has one: E_R(D) = ∅ ⟺ T_D = T0; since the shift steps of E2, E4 are rotation steps, E2 = E4 = ∅ on T0")
check(all(XF[D] == (0, 0) and LIFT["sigma0"][D] == (0, 0) and LIFT["sigma1"][D] == (0, 0) for D in classes if TOT[D] == T0),
      "on the 128 classes with T_D = T0, FR holds on W2 and W4 at Q, at the lift average, at sigma_0 and at sigma_1, for "
      "every sign choice: the unconditional, lift-independent part of FR is 'rho is a symmetry of the five frames'")
two = [t for t in totals if rtot(t) != t and rtot(rtot(t)) == t]
T3, T5 = TOT[next(iter(O["3"]))], TOT[next(iter(O["5"]))]
check(set(two) == {T3, T5} and all(TOT[D] == T3 for D in O["3"] | O["X"]) and all(TOT[D] == T5 for D in O["5"]),
      "the other base orbits sit in the 2-cycle of rho: orbits 3 and X in T3 (n2 = n4 = 3), orbit 5 in T5 (n2 = 5, n4 = 1)")
P1, P3, P5 = (frozenset(frozenset(p) for p in s) for s in (((0, 1), (2, 3), (4, 5)), ((0, 3), (1, 4), (2, 5)), ((0, 5), (1, 2), (3, 4))))
fixed2 = {t for t in totals if rtot(t, 2) == t}
check(fixed2 == {T0, T3, T5} and all(sum(p in t for p in (P1, P3, P5)) == 2 for t in fixed2),
      "the rho²-invariant totals are exactly T0, T3, T5, each holding two of P1 = 01|23|45, P3 = 03|14|25, "
      "P5 = 05|12|34: the three exceptional totals of Q45/Q46; FR's unconditional part T0 is the rho-invariant one")
T2 = [t for t in totals if len(E2(next(D for D in classes if TOT[D] == t))) == 2]
check(len(T2) == 1 and rtot(T2[0]) != T2[0] and rtot(rtot(T2[0])) != T2[0] and rtot(rtot(rtot(T2[0]))) == T2[0],
      "the sign-dependent part lives on one total T2, in the 3-cycle of rho")
T2 = T2[0]
Rflip = lambda t: frozenset(frozenset(frozenset(5 - i for i in p) for p in s) for s in t)
cl2 = [D for D in classes if TOT[D] == T2]
check(all(set(E2(D)) == {((0, 4), (1, 5)), ((1, 3), (2, 4))} and E4(D) == [] for D in cl2) and Rflip(T2) == T2 and Rflip(T0) == T0,
      "on T2 the in-frame steps are exactly {0,4} -> {1,5} and {1,3} -> {2,4} (W2) and none on W4; T0 and T2 are "
      "invariant under digit reversal R")
check({D for D in cl2 if D in fr2} == {D for D in cl2 if tau(D, (0, 4)) * tau(D, (1, 5)) == -tau(D, (1, 3)) * tau(D, (2, 4))}
      and fr2 == {D for D in classes if TOT[D] == T0} | {D for D in cl2 if tau(D, (0, 4)) * tau(D, (1, 5)) * tau(D, (1, 3)) * tau(D, (2, 4)) == -1},
      "DESCRIPTION of the 192: FR(W2) ⟺ T_D = T0 (128 classes, any signs) or [T_D = T2 and "
      "tau(0,4)tau(1,5)tau(1,3)tau(2,4) = -1] (64 classes)")
nq = Counter(TOT[next(iter(o))] == T0 for o in q24 if next(iter(o)) in fr2)
check(nq == Counter({True: 16, False: 8}), "in Q24 orbits: 16 (T0) + 8 (T2, sign condition) = 24")
from itertools import permutations  # noqa: E402
A5AX = {tuple(a[0]) for a in histories.a5_axis_actions()}


def comp(p, q):
    return tuple(p[q[i]] for i in range(6))


def pinv(p):
    r = [0] * 6
    for i in range(6):
        r[p[i]] = i
    return tuple(r)


NORM = [p for p in permutations(range(6)) if {comp(comp(p, g), pinv(p)) for g in A5AX} == A5AX]
SIX = [p for p in NORM if all(comp_pow != tuple(range(6)) for comp_pow in
                              [__import__("functools").reduce(lambda a, _: comp(p, a), range(k), p) for k in range(5)])]
read_off = set()
for c in SIX:
    for a in range(6):
        seq = [a]
        for _ in range(5):
            seq.append(c[seq[-1]])
        read_off.add(tuple(seq))
orders_T0 = {p for p in permutations(range(6)) if pulled_total(tuple(2 * x for x in p)) == T0}
check(len(A5AX) == 60 and len(NORM) == 120 and len(SIX) == 20 and not (set(SIX) & A5AX) and read_off == orders_T0
      and len(orders_T0) == 120,
      "the orders with T_D = T0 are exactly the 120 orders read off the 20 six-cycles of the normaliser N_S6(A5) ≅ "
      "PGL(2,5) (none of them in A5): this executes §3 of the archived Hopf note (2026-11-12, WIP, never on CI)")
urt5 = {x: (2 * x + 4) % 5 for x in range(5)}
urt5[5] = 5                                      # 5 stands for the point at infinity of P^1(F_5)
check(cycle_type(list(range(6)), lambda x: urt5[x]) == [1, 1, 4],
      "the Hopf note's mod-5 reduction of the URT map, x -> 2x + 4 on P^1(F_5), has cycle type (4,1,1): it is not a "
      "six-cycle, so it does not supply rho by itself")
fr4d = {D for D in classes if TOT[D] in (T0, T2)}
check(fr4 == fr4d, "FR(W4) ⟺ T_D ∈ {T0, T2} (256 classes, any signs)")
RESULTS = dict(cnt=cnt, base=FR_LIFT_BASE, base_l=base_l, nr=nr, census=CENSUS3, base_pat=BASE_PAT)

print(f"PASS-local: {NCHK} checks in {time.time() - TSTART:.1f} s (sandbox). FR(W2) = zero net adjacency sign of the "
      "in-frame time-shift steps; classification by the pulled-back total recorded.")
sys.exit(0)
