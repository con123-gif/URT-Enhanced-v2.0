"""On the media actually built by the faithful rule: does mirror copying give the Maxwell kinetic term
(longitudinal coefficient 0) in 4D, and the D/(D+2), (D-4)/(D+2) laws generally? Exact first moments of windowed
plane waves (no fitting), plus the 4D medium's spectral dimension."""
import numpy as np, scipy.sparse as sp, sys, os, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from copy_rules_cluster import conn_lap

def run(D, N, sig_frac=0.3, qs=(0.4, 0.7)):
    z = np.load(os.path.join(HERE, f'faithful_D{D}_N{N}.npz')); P, E = z['P'], z['E']
    X = P - P.mean(0); R = np.linalg.norm(X, axis=1).max(); sig = sig_frac * R
    w = np.exp(-(X ** 2).sum(1) / (2 * sig ** 2))
    rng = np.random.default_rng(0); dirs = rng.normal(size=(12, D)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    Ls, deg = conn_lap(P, E, 'translate I', 1); Lm, _ = conn_lap(P, E, 'mirror I-2nn', D)
    def cen(L, q, pol):
        out = []
        for u in dirs:
            ph = w * np.exp(1j * q * (X @ u))
            if pol == 'S': v = ph
            else:
                if pol == 'L': e = u
                else:
                    e = rng.normal(size=D); e -= u * (u @ e); e /= np.linalg.norm(e)
                v = (ph[:, None] * e[None, :]).reshape(-1)
            v = v / np.linalg.norm(v); out.append(np.real(np.vdot(v, L @ v)))
        return np.mean(out)
    s0, m0T, m0L = cen(Ls, 0, 'S'), cen(Lm, 0, 'T'), cen(Lm, 0, 'L')
    res = []
    for q in qs:
        c0 = (cen(Ls, q, 'S') - s0) / q ** 2
        aT = (cen(Lm, q, 'T') - m0T) / q ** 2 / c0; aL = (cen(Lm, q, 'L') - m0L) / q ** 2 / c0
        res.append((q, c0, aT, aL))
    # spectral dimension of the medium
    Ld = Ls.toarray(); ev = np.linalg.eigvalsh(Ld)
    t = np.geomspace(1, 8, 20); Z = np.array([np.exp(-ev * s).sum() / N for s in t]) - 1 / N
    ds = -2 * np.polyfit(np.log(t), np.log(Z), 1)[0]
    print(f"D={D} N={N} (radius {R:.2f}, mean degree {deg.mean():.3f}, heat-kernel ds(t 1-8) = {ds:.2f}); k=0 mirror value {m0T:.3f}")
    for q, c0, aT, aL in res:
        print(f"   q={q}: c0^2={c0:.3f}  mirror alpha_T/c0^2={aT:+.3f} (law {D/(D+2):+.3f})  alpha_L/c0^2={aL:+.3f} (law {(D-4)/(D+2):+.3f})")
run(3, 8000)
run(4, 3000)
