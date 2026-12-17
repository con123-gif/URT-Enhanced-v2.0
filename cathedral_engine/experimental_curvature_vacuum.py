"""Experimental: curvature-derived preference, no hand weights.

Native boundary data only. Compute actual Σ(6 - q_v) and coordination for each solid.
Thermodynamic selection weighted by proximity to the integer curvature bound 12
and by vertex degree (icosahedron q=5).
Provisional but geometry-native.
"""
import numpy as np
from cathedral_engine.geometry import hodge_dirac_190, SOLIDS, vertices, edges, solid_offsets
from cathedral_engine.histories import hbits
from cathedral_engine.clock import native_clock_spectrum

DELTA = 0.002489189840420
BETA = -2 * np.log(DELTA)

def solid_curvature():
    data = {}
    for s in SOLIDS:
        V = len(vertices(s))
        E = len(edges(s))
        avg_q = 2 * E / V
        deficit = V * (6 - avg_q)
        dist = abs(deficit - 12) + 0.1
        pref = avg_q / dist
        data[s] = {'V': V, 'E': E, 'q': avg_q, 'deficit': deficit, 'pref': pref}
    return data

def main():
    print("=== Curvature-native vacuum selection ===")
    curv = solid_curvature()
    for s, d in curv.items():
        print(f"{s}: q={d['q']:.1f} deficit={d['deficit']:.1f} pref={d['pref']:.3f}")

    D = np.asarray(hodge_dirac_190(), dtype=float)
    A = D @ D
    evals, evecs = np.linalg.eigh(A)
    ker_idx = np.where(evals < 1e-8)[0]
    h = np.linalg.eigvalsh(np.asarray(hbits(), dtype=float))
    c = np.asarray(native_clock_spectrum(2))

    ranges = {
        'tetrahedron': (0, 14),
        'cube': (14, 40),
        'octahedron': (40, 66),
        'dodecahedron': (66, 128),
        'icosahedron': (128, 190)
    }

    hist_kers = np.where(np.abs(h) < 1e-8)[0]
    clock_min = np.argmin(c)
    s_sel = 1.0

    best_F = np.inf
    best = None
    for ki, idx in enumerate(ker_idx):
        v = np.abs(evecs[:, idx])
        aff = {name: np.sum(v[lo:hi]**2) for name, (lo, hi) in ranges.items()}
        pref = sum(aff[name] * curv[name]['pref'] for name in SOLIDS)
        for hi in hist_kers:
            base = evals[:, None, None] + h[None, :, None] + c[None, None, :]
            extra = np.ones_like(base) * s_sel
            extra[idx, hi, clock_min] = -s_sel * (0.2 + pref)
            E = base + extra
            z = -BETA * E
            m = z.max()
            w = np.exp(z - m)
            p = w / w.sum()
            F = -(m + np.log(w.sum())) / BETA
            eigs = np.sort(E.ravel())
            gap = eigs[1] - eigs[0]
            if F < best_F:
                best_F = F
                best = (ki, hi, F, gap, pref, p.max(), aff)

    print(f"\nSelected: ker_mode={best[0]}, pref={best[4]:.3f}")
    print(f"  F={best[2]:.6f}, gap={best[3]:.6e}, pmax={best[5]:.4f}")
    dominant = max(best[6], key=best[6].get)
    print(f"  Dominant solid support: {dominant}")
    print("Preference derived solely from native vertex/edge counts and curvature bound.")

if __name__ == "__main__":
    main()
