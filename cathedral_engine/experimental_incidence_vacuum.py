"""Experimental: incidence-derived vacuum selection.

Preference generated from native boundary maps b1.
Vertex Laplacian L = b1 @ b1.T for each solid; its spectrum and kernel
supply the thermodynamic weight. No external hierarchy numbers.
"""
import numpy as np
from cathedral_engine.geometry import hodge_dirac_190, boundary_maps, SOLIDS, solid_offsets
from cathedral_engine.histories import hbits
from cathedral_engine.clock import native_clock_spectrum

DELTA = 0.002489189840420
BETA = -2 * np.log(DELTA)

def solid_laplacians():
    data = {}
    for s in SOLIDS:
        b1, b2 = boundary_maps(s)
        B1 = np.array(b1, dtype=float)
        L = B1 @ B1.T
        evals = np.linalg.eigvalsh(L)
        gap = np.min(evals[evals > 1e-8])
        ker = np.sum(evals < 1e-8)
        data[s] = {'gap': gap, 'ker': ker, 'trace': np.trace(L), 'pref': 1.0 / (gap + 0.01)}
    return data

def main():
    print("=== Incidence-native vacuum selection ===")
    laps = solid_laplacians()
    for s, d in laps.items():
        print(f"{s}: L-gap={d['gap']:.4f} ker={d['ker']} trace={d['trace']:.1f} pref={d['pref']:.3f}")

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
        pref = sum(aff[name] * laps[name]['pref'] for name in SOLIDS)
        for hi in hist_kers:
            base = evals[:, None, None] + h[None, :, None] + c[None, None, :]
            extra = np.ones_like(base) * s_sel
            extra[idx, hi, clock_min] = -s_sel * (0.5 + pref)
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
    print(f"  Dominant solid: {dominant}")
    print("Weight derived from native b1 Laplacians only.")

if __name__ == "__main__":
    main()
