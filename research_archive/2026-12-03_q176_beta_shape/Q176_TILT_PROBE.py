#!/usr/bin/env python3
"""Q176 float probe (EXPLORATORY, not a proof; planning numbers for the mean-value beta-slab test).
Declared P/8 readout L (p0 = 1/2), exact 5-orbit lumped Q124a bath (dt = 1/13), in float64 from the same
link counts N, levels and orbit sizes that Q168 asserts.  For beta0 in {-0.9, -0.6, -0.3} it minimises the
pointwise first-order slab half-width |H(w, beta0)| / |d/dbeta H(w(s, beta), beta)| outside the Q173 local
cube, in the fixed chart (w = s) and in the Boltzmann tilt chart (w = s y^l / <s, y^l>, y = e^{-(beta-beta0) g1}),
over the barrier face and the full simplex (Nelder-Mead, fixed seeds).  It also locates the float rise
window of the Q168 D start w*.  Exit 0 unless the expected qualitative picture (tilt >> fixed) fails."""
import numpy as np
from scipy.optimize import brentq, minimize

N = [[0, 4, 2, 0, 0], [2, 0, 0, 1, 2], [1, 0, 0, 0, 2], [0, 5, 0, 1, 0], [0, 2, 2, 0, 1]]
LEV = [0, 1, 1, 2, 2]; SIZE = [60, 120, 120, 24, 120]; DT = 1 / 13; G1 = 5 ** .5 - 1
p = 490 / 739 + 105 * 5 ** .5 / 1478
L = np.array([[1, 0, 0, 0, 0], [0, 1, 1 - p, 0, 0], [0, 0, p, 0, 0], [0, 0, 0, .5, .75], [0, 0, 0, .5, .25]])


def T_pi(beta):
    x = np.exp(-beta * G1); dn, up = 1 / (1 + x), x / (1 + x)
    T = np.zeros((5, 5))
    for c in range(5):
        for c2 in range(5):
            if c2 != c and N[c][c2] and LEV[c2] != LEV[c]:
                T[c2, c] = DT * N[c][c2] * (dn if LEV[c2] < LEV[c] else up)
        T[c, c] = 1 - T[:, c].sum()
    num = np.array([SIZE[c] * x ** LEV[c] for c in range(5)])
    return T, num / num.sum()


def H(w, beta):
    T, pi = T_pi(beta); q = L @ pi
    def kl(a):
        m = a > 0
        return float(np.sum(a[m] * np.log(a[m] / q[m])))
    return kl(L @ (T @ w)) - kl(L @ w)


def chart(s, beta, beta0, tilt):
    if not tilt:
        return s
    w = s * np.exp(-(beta - beta0) * G1 * np.array(LEV)); return w / w.sum()


def ratio(s, beta0, tilt, e=1e-6):
    pi = T_pi(beta0)[1]
    if np.max(np.abs(s / pi - 1)) <= 0.03:
        return np.inf
    d = (H(chart(s, beta0 + e, beta0, tilt), beta0 + e) - H(chart(s, beta0 - e, beta0, tilt), beta0 - e)) / (2 * e)
    return -H(s, beta0) / abs(d) if d else np.inf


ws = np.array([2856, 23631, 8491, 65022, 0]) / 1e5
rng = np.random.default_rng(10)
res = {}
for b0 in (-0.9, -0.6, -0.3):
    for tilt in (False, True):
        best = ratio(ws, b0, tilt)
        for t in range(40):
            face = t % 2 == 0
            def f(y):
                v = np.exp(np.clip(y, -30, 30)); v = np.r_[v, 0] if face else v
                return ratio(v / v.sum(), b0, tilt)
            best = min(best, minimize(f, rng.normal(0, 2, 4 if face else 5), method="Nelder-Mead",
                                      options=dict(maxiter=3000)).fun)
        res[b0, tilt] = best
        print(f"beta0 = {b0:+.2f}  {'tilt ' if tilt else 'fixed'} chart: min first-order half-width ~ {best:.5f}")
bs = np.linspace(-1.0, -0.85, 151); h = [H(ws, b) for b in bs]
roots = [brentq(lambda b: H(ws, b), bs[i], bs[i + 1]) for i in range(150) if h[i] * h[i + 1] < 0]
print("float rise window of w* on [-1, -0.85]:", [round(r, 5) for r in roots])
assert len(roots) == 2 and all(res[b, True] > 3 * res[b, False] for b in (-0.9, -0.6, -0.3))
print("PROBE DONE (float, exploratory): the tilt chart widens the pointwise slab bound; not a theorem")
