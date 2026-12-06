#!/usr/bin/env python3
"""s3.urt_step_clock_kinetic -- exact certificate (runs from its own folder, exits non-zero on failure).

P3.2b: is kappa = r^2/s_H (the clock stiffness in units of the pair-flip generator H) fixed by the URT recurrence
z -> q z, q = lam e^{i theta}, lam = pi/e, theta = 2 pi/phi^2, written as a Gaussian clock kinetic term on Z_24?

  Part A  exact identity (sympy; symbolic mu > 0 and unit phase u, conj(u) = 1/u): for every transport a = mu u on Z_24
          the recurrence defect D_a = S_f - a I, (S_f y)_t = y_{t+1}, satisfies
              D_a^H D_a = mu L(u) + (1 - mu)^2 I,   L(u) = 2I - u S_b - u^-1 S_f   (S_b = S_f^T),
          L(u) being the archived charge-q Wilson clock Laplacian (u = e^{i q theta}).  Plane waves are eigenvectors with
          eigenvalue |omega^m - a|^2 = (1 - mu)^2 + mu l_m.  Cross-check (float, labelled): the archived clock_laplacian of
          the 2026-11-07 original, extracted by ast and run without importing its module, equals D_u^H D_u (q = 1, 2).
  Part B  classification of the one-step class {w D_a^H D_a : w > 0, a != 0}: it is exactly the cone
          {alpha L(u) + beta I : alpha > 0, beta >= 0, |u| = 1}; (alpha, beta, u) is read off two entries (injective, N = 24);
          fibres: beta = 0 <=> |a| = 1 (one preimage); beta > 0 <=> two preimages a, 1/conj(a) with weights w, w|a|^2,
          because D_{1/conj a}^H D_{1/conj a} = D_a^H D_a / |a|^2.  The form sees the transport only through u and
          nu = beta/alpha = mu + 1/mu - 2 (symmetric under mu <-> 1/mu).
  Part C  the archived clock (beta = 0, alpha = (pi/e)^2 on charges 1 and 2) is the |a| = 1 point: the kinetic term of the
          URT *phase* with the modulus re-entered as the weight; the 2026-11-07 file lists that weight as a new modelling
          choice (string check).  pi > e (interval), so |q^c| = lam^c != 1 and the URT-step kinetic term w D_{q^c}^H D_{q^c}
          has mass w (1 - lam^c)^2 > 0 for every w > 0: it is never r^2 L(c theta) for any r.  Unit-weight readings:
          a = q^c gives stiffness lam^c (charge 1: lam, not the archived lam^2); a = lam e^{i c theta} gives lam on both.
  Part D  what stays free: with the transport fixed, R_m = (18 s_H + w k_m)/(16 s_H + w k_m), k_m = |omega^m - a|^2, depends on
          (s_H, w) only through omega = w/s_H and is strictly decreasing in omega; D_a has no nonzero solution on Z_24 in
          any reading (a^24 != 1) and is fixed by the recurrence only up to a scalar, so w is not fixed by it.  Interval
          profile of the unit-weight full-step reading (a = q^2, w = s_H = 1): R'_m < R_m(archive) < 9/8 at all 24 modes.
          Unit-weight kappa values under the three H units: pairwise distinct.
  Part E  k-step defects S_f^k - a^k I (k = 2, 3) are again polynomials in the shift with plane-wave eigenvalue
          |omega^{mk} - a^k|^2: any weighted sum of recurrence defects is a cone in its weights.
  Part F  (for the next attempt, a joint clock-history defect) Q2^T Q2 = 2(I + X_0), Q2 Q2^T = 2(I + X_5), and X_0 is not a
          function of H (two Walsh characters with the same H-eigenvalue 10 and opposite X_0-eigenvalues).
Exact sympy identities throughout; transcendental values only through mpmath.iv; one float cross-check of archived code.
"""
from __future__ import annotations

import ast
import pathlib
import sys
import time

import numpy as np
import sympy as sp
from mpmath import iv

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
ARCH = ROOT / "research_archive" / "2026-11-07_joint_interacting_native" / "cathedral_constructed_joint_dynamics_2026_11_07.py"

T0 = time.time()
NCHK = 0


def check(cond, msg):
    global NCHK
    if not bool(cond):
        print("FAIL:", msg)
        sys.exit(1)
    NCHK += 1
    print("  ok", msg)


def mzero(M):
    return all(sp.expand(x) == 0 for x in M)


N = 24
I = sp.eye(N)
Sf = sp.zeros(N, N)                       # (Sf y)_t = y_{t+1}
for t in range(N):
    Sf[t, (t + 1) % N] = 1
Sb = Sf.T                                 # (Sb y)_t = y_{t-1};  Sb[t+1, t] = 1
mu, alpha, beta, w, sH, om, k = sp.symbols("mu alpha beta w s_H omega k", positive=True)
u, z = sp.symbols("u z", nonzero=True)    # unit-modulus phases: conj(u) = 1/u, conj(z) = 1/z


def Lap(uu):
    """Archived rule (clock_laplacian): L = 2I, L[t+1, t] -= u, L[t, t+1] -= conj(u)."""
    return 2 * I - uu * Sb - (1 / uu) * Sf


def DHD(mu_, uu):
    """D_a^H D_a for a = mu u, conj(a) = mu/u: (Sf^T - conj(a) I)(Sf - a I)."""
    a, abar = mu_ * uu, mu_ / uu
    return (Sf.T - abar * I) * (Sf - a * I)


# ---------------------------------------------------------------------------------------------------------- Part A
print("Part A: the URT-step clock kinetic term is exactly a uniform stiffness plus a uniform mass")
check(Sf.T * Sf == I and Sf ** N == I, "S_f is the cyclic shift of Z_24 (orthogonal, S_f^24 = I)")
M = DHD(mu, u)
check(mzero(M - (mu * Lap(u) + (1 - mu) ** 2 * I)),
      "D_a^H D_a = mu L(u) + (1 - mu)^2 I for a = mu u (symbolic mu, u; all 576 entries)")
check(mzero(DHD(1, u) - Lap(u)), "|a| = 1: D_u^H D_u = L(u), the archived charge-q Wilson clock Laplacian (u = e^{iq theta})")
check(all(Lap(u)[(t + 1) % N, t] == -u and Lap(u)[t, (t + 1) % N] == -1 / u and Lap(u)[t, t] == 2 for t in range(N)),
      "L(u) has the archived entries: L[t+1,t] = -u, L[t,t+1] = -conj(u), L[t,t] = 2 (clock_laplacian rule)")
v = sp.Matrix([z ** t for t in range(N)])
res_f, res_b = Sf * v - z * v, Sb * v - v / z
check(all(sp.expand(x) == 0 for x in res_f[:N - 1]) and sp.expand(res_f[N - 1] - (1 - z ** N)) == 0
      and all(sp.expand(x) == 0 for x in res_b[1:]) and sp.expand(res_b[0] - (z ** (N - 1) - 1 / z)) == 0,
      "plane waves v_t = z^t: S_f v = z v and S_b v = v/z up to the wrap entry, which vanishes iff z^24 = 1")
eig = 1 + mu ** 2 - mu * u / z - (mu / u) * z                 # D_a^H D_a on the plane wave z = omega^m
check(sp.expand(eig - (z - mu * u) * (1 / z - mu / u)) == 0
      and sp.expand(eig - ((1 - mu) ** 2 + mu * (2 - u / z - z / u))) == 0,
      "plane-wave eigenvalue = |omega^m - a|^2 = (1 - mu)^2 + mu l_m, l_m = 2 - 2cos(psi - 2 pi m/24)")
check(mzero(M * Sf - Sf * M), "D_a^H D_a commutes with the clock shift (uniform on the 24-cycle)")

# float cross-check against the archived original, extracted by ast (the module itself is not imported or run)
src = ARCH.read_text()
fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "clock_laplacian")
ns = {"np": np, "N": N}
exec(compile(ast.Module(body=[fn], type_ignores=[]), str(ARCH), "exec"), ns)
phi_f = (1 + 5 ** 0.5) / 2
th_f = 2 * np.pi / phi_f ** 2
for q in (1, 2):
    Larch = ns["clock_laplacian"](np.full(N, th_f), q)
    uq = np.exp(1j * q * th_f)
    D = np.roll(np.eye(N), 1, axis=1) - uq * np.eye(N)          # (D y)_t = y_{t+1} - u y_t
    check(np.abs(D.conj().T @ D - Larch).max() < 1e-12,
          f"[float cross-check] archived clock_laplacian(theta, {q}) = D_u^H D_u, u = e^(i{q}theta) (|diff| < 1e-12)")

# ---------------------------------------------------------------------------------------------------------- Part B
print("Part B: classification of one-step Gaussian clock kinetic terms")
Op = alpha * Lap(u) + beta * I
check(sp.simplify(-Op[1, 0] / u - alpha) == 0 and sp.simplify(Op[0, 0] - 2 * alpha - beta) == 0
      and all(sp.simplify(Op[i, j]) == 0 for i in range(N) for j in range(N) if (i - j) % N not in (0, 1, N - 1)),
      "alpha L(u) + beta I: entries [t+1,t] = -alpha u, [t,t] = 2alpha + beta, zero off the 3 bands: (alpha, beta, u) "
      "is read off the operator (injective for N = 24)")
check(mzero(w * M - (w * mu * Lap(u) + w * (1 - mu) ** 2 * I)),
      "w D_a^H D_a = alpha L(u) + beta I with alpha = w|a| > 0, beta = w(1 - |a|)^2 >= 0: the class lies in the cone")
tq = sp.symbols("t", nonnegative=True)                         # t = beta/alpha
x = sp.symbols("x", positive=True)
quad = x ** 2 - (2 + tq) * x + 1
roots = sp.solve(quad, x)
check(sp.expand((2 + tq) ** 2 - 4 - tq * (tq + 4)) == 0 and len(roots) == 2
      and sp.simplify(roots[0] * roots[1] - 1) == 0,
      "preimages: |a| + 1/|a| - 2 = beta/alpha, i.e. |a|^2 - (2 + t)|a| + 1 = 0, disc t(t+4) >= 0, roots mu, 1/mu: "
      "every alpha > 0, beta >= 0 is attained; beta = 0 <=> |a| = 1 (double root)")
check(mzero(DHD(1 / mu, u) - M / mu ** 2),
      "reciprocal fibre: D_{1/conj a}^H D_{1/conj a} = D_a^H D_a / |a|^2 (1/conj(a) = u/mu; weights w and w|a|^2)")
nu = sp.simplify(((1 - mu) ** 2) / mu)
check(sp.simplify(nu - (mu + 1 / mu - 2)) == 0 and sp.simplify(nu.subs(mu, 1 / mu) - nu) == 0,
      "the form sees |a| only through nu = beta/alpha = |a| + 1/|a| - 2, invariant under |a| <-> 1/|a|")

# ---------------------------------------------------------------------------------------------------------- Part C
print("Part C: the archived clock is the |a| = 1 point; the URT step itself forces a mass")
for needle in ("r=pi/e",
               "'Gaussian norm-squared clock transport is assigned weight (pi/e)^2'",
               "'new_modeling_choices'",
               "cov=y[[(j+1)%24 for j in range(24)]]-np.exp(2j*thetas)[:,None]*y",
               "+.5*r*r*np.vdot(cov,cov).real",
               "cov=z[[(j+1)%24 for j in range(24)]]-np.exp(1j*thetas)[:,None]*z",
               "'these dynamical choices are uniquely selected by original URT'"):
    check(needle in src, f"archived Nov 7 source contains: {needle}")
print("  (read: the archived transports are the unit phases e^{i theta}, e^{2i theta}; the modulus enters only as the "
      "declared weight r^2 = (pi/e)^2, listed under new_modeling_choices; 'uniquely selected by original URT' is under 'unproved')")
iv.dps = 40
lam = iv.pi / iv.e
check(iv.pi.a > iv.e.b and lam.a > 1, f"pi > e (intervals), so lam = pi/e > 1: lam in {iv.nstr(lam, 16)}")
mass = {c: (1 - lam ** c) ** 2 for c in (1, 2)}
check(all(mass[c].a > 0 for c in (1, 2)),
      f"mass of the URT-step term at unit weight: (1 - lam)^2 in {iv.nstr(mass[1], 10)}, (1 - lam^2)^2 in {iv.nstr(mass[2], 10)}, both > 0")
r2s = sp.symbols("r2", positive=True)
Dif = w * M - r2s * Lap(u)                                     # w D_a^H D_a - r^2 L(u), a = mu u
sol = sp.solve([sp.expand(-Dif[1, 0] / u), sp.expand(Dif[0, 0])], [r2s, mu], dict=True)
check(mzero(Dif - (-(w * mu - r2s) * (u * Sb + Sf / u) + (w * (1 + mu ** 2) - 2 * r2s) * I))
      and sol == [{r2s: w, mu: 1}],
      "w D_a^H D_a = r^2 L(u) (w, r > 0) has the unique solution |a| = 1, r^2 = w; since lam^c > 1 (c = 1, 2), the "
      "URT-step term w D_{q^c}^H D_{q^c} equals r^2 L(c theta) for no w > 0 and no r > 0")
# unit-weight readings: (alpha, beta) per charge
lam2 = lam ** 2
readings = {
    "R1: a = q^c (c-th power of the URT step)": {1: (lam, (1 - lam) ** 2), 2: (lam2, (1 - lam2) ** 2)},
    "R2: a = lam e^{ic theta} (modulus once)": {1: (lam, (1 - lam) ** 2), 2: (lam, (1 - lam) ** 2)},
    "R3: a = e^{ic theta} (archive transport)": {1: (iv.mpf(1), iv.mpf(0)), 2: (iv.mpf(1), iv.mpf(0))},
}
arch = {1: (lam2, iv.mpf(0)), 2: (lam2, iv.mpf(0))}
for name, rd in readings.items():
    print(f"  {name}: charge 1 (alpha, beta) = ({iv.nstr(rd[1][0], 10)}, {iv.nstr(rd[1][1], 10)}); "
          f"charge 2 = ({iv.nstr(rd[2][0], 10)}, {iv.nstr(rd[2][1], 10)})")


def differs(p, q_):
    return any((p[i] - q_[i]).a > 0 or (p[i] - q_[i]).b < 0 for i in (0, 1))


check(all(differs(rd[c], arch[c]) for rd in readings.values() for c in (1, 2)),
      "no unit-weight reading reproduces the archived (alpha, beta) = ((pi/e)^2, 0) on either charge")
check((lam2 - lam).a > 0, "R1 charge 1 stiffness lam != archived lam^2 (lam^2 - lam > 0); R1 charge 2 stiffness = lam^2 exactly "
                          "but with beta = (1 - lam^2)^2 > 0")

# ---------------------------------------------------------------------------------------------------------- Part D
print("Part D: the weight is what stays free")
kk = sp.symbols("k", positive=True)
R = (18 * sH + w * kk) / (16 * sH + w * kk)
tt = sp.symbols("tt", positive=True)
check(sp.simplify(R.subs({sH: tt * sH, w: tt * w}, simultaneous=True) - R) == 0,
      "R_m(s_H, w) = R_m(t s_H, t w): depends only on omega = w/s_H")
Rom = (18 + om * kk) / (16 + om * kk)
check(sp.simplify(sp.diff(Rom, om) + 2 * kk / (16 + om * kk) ** 2) == 0,
      "dR/d omega = -2k/(16 + omega k)^2 < 0 for k > 0: distinct omega give distinct values at every mode")
phi = (1 + sp.sqrt(5)) / 2
check(sp.simplify(1 / phi ** 2 - (3 - sp.sqrt(5)) / 2) == 0 and ((3 - sp.sqrt(5)) / 2).is_rational is False,
      "1/phi^2 = (3 - sqrt5)/2 is irrational: (e^{ic theta})^24 = 1 would need 24c/phi^2 in Z, impossible")
check((lam ** 24).a > 1 and (lam ** 48).a > 1,
      "|q^c|^24 = lam^(24c) > 1 and |lam e^{ic theta}|^24 = lam^24 > 1: in every reading a^24 != 1, so D_a y = 0 has no "
      "nonzero solution on Z_24; on Z its solutions y_t = a^t y_0 are those of any c D_a (c != 0): the recurrence fixes "
      "D_a only up to a scalar, hence not the weight w = |c|^2")
al_, be_, a_s, y0 = sp.symbols("alpha_d beta_d a y0", nonzero=True)
cond = sp.expand((al_ * a_s + be_) * a_s ** 3 * y0)            # (al S_f + be I) applied to y_t = a^t y0, at t = 3
check(sp.solve(cond, be_) == [-al_ * a_s],
      "one-step shift-covariant defects al S_f + be I annihilating every y_t = a^t y0 on Z are exactly "
      "al (S_f - a I), al != 0: the recurrence fixes its defect up to the scalar al, and the Gaussian weight is |al|^2")
Mf, Mb, Ms = M, M / mu ** 2, M / mu                             # forward, backward, time-symmetric unit-weight forms
check(mzero(Mb - DHD(1 / mu, u)) and mzero(Mb - (Lap(u) / mu + (1 - 1 / mu) ** 2 * I))
      and mzero(Ms - (Lap(u) + ((1 - mu) ** 2 / mu) * I)),
      "unit weight is not canonical: |y_{t+1} - a y_t|^2 (forward) has stiffness |a|; |y_t - a^-1 y_{t+1}|^2 = (forward)/|a|^2 "
      "(backward) has stiffness 1/|a|; |a|^-1 |y_{t+1} - a y_t|^2 (time-symmetric) has stiffness 1 and mass nu")
th = 2 * iv.pi * (3 - iv.sqrt(5)) / 2                           # theta = 2 pi/phi^2


def ell(psi, m):
    return 2 - 2 * iv.cos(psi - 2 * iv.pi * iv.mpf(m) / 24)


kA = [lam2 * ell(2 * th, m) for m in range(N)]                  # archive: w = lam^2, a = e^{2i theta}
kR1 = [(1 - lam2) ** 2 + lam2 * ell(2 * th, m) for m in range(N)]   # R1, unit weight, a = q^2
for m in (0, 6, 18):                                            # |omega^m - a|^2 two ways (consistency, intervals)
    cm, sm = iv.cos(2 * iv.pi * m / 24), iv.sin(2 * iv.pi * m / 24)
    dist2 = (cm - lam2 * iv.cos(2 * th)) ** 2 + (sm - lam2 * iv.sin(2 * th)) ** 2
    check((dist2 - kR1[m]).a <= 0 <= (dist2 - kR1[m]).b, f"mode {m}: |omega^m - q^2|^2 encloses (1-lam^2)^2 + lam^2 l_m")
RA = [(18 + x_) / (16 + x_) for x_ in kA]
RR1 = [(18 + x_) / (16 + x_) for x_ in kR1]
check(abs(RA[6] - iv.mpf("1.0937532486830157")).b < 1e-15 and abs(RA[18] - iv.mpf("1.124920139139535")).b < 1e-14,
      "archive profile reproduced (R_6, R_18 against the archived decimals)")
check(all(RR1[m].b < RA[m].a for m in range(N)) and all(x_.b < iv.mpf(9) / 8 for x_ in RA),
      "all 24 modes: R'_m (unit-weight URT step q^2) < R_m (archive) < 9/8, disjoint intervals")
lo = min(range(N), key=lambda m: RR1[m].a)
hi = max(range(N), key=lambda m: RR1[m].b)
check(lo == 6 and hi == 18, f"R' range: min at m = 6, {iv.nstr(RR1[6], 16)}; max at m = 18, {iv.nstr(RR1[18], 16)}")
kap = {}
for rname, mu_ in (("R1 c=2 (a = q^2)", lam2), ("R2 (a = lam e^{2i theta})", lam), ("R1 c=1 (a = q)", lam)):
    for hname, sc in (("H", iv.mpf(1)), ("H/2", iv.mpf(1) / 2), ("H/15", iv.mpf(1) / 15)):
        kap[(rname, hname)] = mu_ / sc
uniq = []
for key, val in kap.items():
    if not any(not ((val - o).a > 0 or (val - o).b < 0) for o in uniq):
        uniq.append(val)
check(len(uniq) == 6,
      "unit-weight kappa = |a|/s_H over {R1 c=2, R2 = R1 c=1} x {H, H/2, H/15}: 6 pairwise distinct values "
      "(R2 and R1 at c = 1 share |a| = lam)")
for key, val in kap.items():
    print(f"    kappa[{key[0]}, unit {key[1]}] in {iv.nstr(val, 12)}")

# ---------------------------------------------------------------------------------------------------------- Part E
print("Part E: multi-step recurrence defects are also uniform; their weights are free")
for kstep in (2, 3):
    a, abar = mu * u, mu / u
    Dk = Sf ** kstep - a ** kstep * I
    Mk = (Sf ** kstep).T * Dk - abar ** kstep * Dk
    check(mzero(Mk - ((1 + mu ** (2 * kstep)) * I - a ** kstep * Sb ** kstep - abar ** kstep * Sf ** kstep))
          and mzero(Mk * Sf - Sf * Mk),
          f"k = {kstep}: (S_f^k - a^k)^H (S_f^k - a^k) = (1 + |a|^2k) I - a^k S_b^k - conj(a)^k S_f^k, commutes with S_f")
    eigk = 1 + mu ** (2 * kstep) - a ** kstep / z ** kstep - abar ** kstep * z ** kstep
    check(sp.expand(eigk - (z ** kstep - a ** kstep) * (1 / z ** kstep - abar ** kstep)) == 0,
          f"k = {kstep}: plane-wave eigenvalue |omega^(mk) - a^k|^2; sum_k w_k (...) scales with t under w_k -> t w_k")

# ---------------------------------------------------------------------------------------------------------- Part F
print("Part F (for the next attempt): the native history transfer Q2 does not square to a function of H")
from itertools import combinations  # noqa: E402

sys.path.insert(0, str(ROOT))
from cathedral_engine import histories  # noqa: E402

NH = 64
Q2 = np.array(histories.Q2(), dtype=np.int64)
I64 = np.eye(NH, dtype=np.int64)


def flip(mask):
    P = np.zeros((NH, NH), dtype=np.int64)
    for x_ in range(NH):
        P[x_, x_ ^ mask] = 1
    return P


Hpf = sum(I64 - flip((1 << i) | (1 << j)) for i, j in combinations(range(6), 2))   # H = sum_{i<j} (I - X_i X_j)
check(all(Q2[h, t_] == (1 if t_ in ((2 * h) % NH, (2 * h + 1) % NH) else 0) for h in range(NH) for t_ in range(NH)),
      "Q2[h, h'] = 1 iff h' = 2h + b mod 64 (b in {0,1}), from cathedral_engine.histories")
check((Q2.T @ Q2 == 2 * (I64 + flip(1))).all() and (Q2 @ Q2.T == 2 * (I64 + flip(32))).all(),
      "Q2^T Q2 = 2(I + X_0) and Q2 Q2^T = 2(I + X_5): single bit flips, no pair flips")
Wh = np.array([[(-1) ** bin(m & x_).count("1") for x_ in range(NH)] for m in range(NH)], dtype=np.int64)
dH, dX0 = np.diag(Wh @ Hpf @ Wh) // NH, np.diag(Wh @ flip(1) @ Wh) // NH
check(np.count_nonzero(Wh @ Hpf @ Wh - np.diag(np.diag(Wh @ Hpf @ Wh))) == 0
      and np.count_nonzero(Wh @ flip(1) @ Wh - np.diag(np.diag(Wh @ flip(1) @ Wh))) == 0
      and dH[1] == dH[2] == 10 and dX0[1] == -1 and dX0[2] == 1,
      "Walsh basis: H and X_0 are diagonal; Walsh characters 1 and 2 share H-eigenvalue 10 but have X_0 = -1, +1: "
      "X_0 (hence Q2^T Q2) is not a function of H")

print(f"PASS s3.urt_step_clock_kinetic: {NCHK} checks, {time.time() - T0:.1f} s")
print("Proved (sandbox): the URT step as a Gaussian clock kinetic term is exactly |a| L(arg a) + (1-|a|)^2 I; the one-step\n"
      "class is the cone {alpha L + beta I}, seeing |a| only through |a| + 1/|a| - 2; the archived (pi/e)^2 L with no mass is\n"
      "the |a| = 1 point (URT phase, modulus re-entered as a declared weight); with the modulus in the transport a mass\n"
      "(1 - (pi/e)^c)^2 > 0 is forced; the weight w, hence kappa = w|a|/s_H, is fixed by neither the recurrence nor H.")
