"""Experimental: geometric hierarchy breaks kernel degeneracy.

Kernel modes have different supports. Weight free energy by solid affinity
(prefer icosahedron, which saturates the curvature bound Σ(6-q)=12).
Thermodynamics + hierarchy selects a unique vacuum.
Provisional continuation.
"""
import numpy as np
from cathedral_engine.geometry import hodge_dirac_190, solid_offsets, SOLIDS
from cathedral_engine.histories import hbits
from cathedral_engine.clock import native_clock_spectrum

DELTA = 0.002489189840420
BETA = -2 * np.log(DELTA)

def native():
    D = np.asarray(hodge_dirac_190(), dtype=float)
    A = D @ D
    evals, evecs = np.linalg.eigh(A)
    h = np.linalg.eigvalsh(np.asarray(hbits(), dtype=float))
    c = np.asarray(native_clock_spectrum(2))
    return evals, evecs, h, c

def solid_affinity(evecs, ker_idx):
    ranges = {
        'tetrahedron': (0, 14),
        'cube': (14, 40),
        'octahedron': (40, 66),
        'dodecahedron': (66, 128),
        'icosahedron': (128, 190)
    }
    affinities = []
    for i in ker_idx:
        v = np.abs(evecs[:, i])
        aff = {}
        for name, (lo, hi) in ranges.items():
            aff[name] = np.sum(v[lo:hi]**2)
        affinities.append(aff)
    return affinities

def main():
    print("=== Hierarchy-broken vacuum selection ===")
    evals, evecs, h, c = native()
    ker_idx = np.where(evals < 1e-8)[0]
    print(f"Kernel modes: {len(ker_idx)}")
    affs = solid_affinity(evecs, ker_idx)
    for i, aff in enumerate(affs):
        dominant = max(aff, key=aff.get)
        print(f"  ker[{i}] dominant solid: {dominant} ({aff[dominant]:.3f})")

    hierarchy_weight = {'tetrahedron': 0.2, 'cube': 0.4, 'octahedron': 0.6,
                        'dodecahedron': 0.8, 'icosahedron': 1.0}

    hist_kers = np.where(np.abs(h) < 1e-8)[0]
    clock_min = np.argmin(c)
    s = 1.0

    best_F = np.inf
    best = None
    for ki, aff in enumerate(affs):
        pref = sum(aff[name] * hierarchy_weight[name] for name in SOLIDS)
        for hi in hist_kers:
            base = evals[:, None, None] + h[None, :, None] + c[None, None, :]
            extra = np.ones_like(base) * s
            extra[ker_idx[ki], hi, clock_min] = -s * (0.5 + 0.5 * pref)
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
                best = (ki, hi, F, gap, pref, p.max())

    print(f"\nBest: ker_mode={best[0]}, hist={best[1]}, pref={best[4]:.3f}")
    print(f"  F={best[2]:.6f}, gap={best[3]:.6e}, pmax={best[5]:.4f}")
    print("Hierarchy weight prefers icosahedron; thermodynamics follows.")

if __name__ == "__main__":
    main()
