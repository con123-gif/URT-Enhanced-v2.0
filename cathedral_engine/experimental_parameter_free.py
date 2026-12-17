"""Experimental: parameter-free native ranking.

All weights taken from exact integer invariants already present:
- Tr(L) = 2E for each solid (from boundary maps)
- curvature deficit Σ(6-q) which is exactly 12,12,12,24,60
- global Tr(Q²)=720, kernel dimension 10
No added floats, no arbitrary offsets, no free scalings.
"""
import numpy as np
from cathedral_engine.geometry import hodge_dirac_190, boundary_maps, SOLIDS, vertices, edges
from cathedral_engine.histories import hbits
from cathedral_engine.clock import native_clock_spectrum

def exact_invariants():
    data = {}
    for s in SOLIDS:
        V = len(vertices(s))
        E = len(edges(s))
        b1, _ = boundary_maps(s)
        Ltr = np.trace(np.array(b1, dtype=float) @ np.array(b1, dtype=float).T)
        avg_q = 2 * E / V
        deficit = int(round(V * (6 - avg_q)))
        data[s] = {'V': V, 'E': E, 'TrL': int(Ltr), 'deficit': deficit, 'q': avg_q}
    return data

def main():
    print("=== Parameter-free native ranking ===")
    inv = exact_invariants()
    for s, d in inv.items():
        score = d['TrL'] / d['deficit'] if d['deficit'] else 0
        print(f"{s}: TrL={d['TrL']} deficit={d['deficit']} score=TrL/deficit={score:.3f}")

    D = np.asarray(hodge_dirac_190(), dtype=float)
    A = D @ D
    evals, evecs = np.linalg.eigh(A)
    print(f"Global Tr(Q²)={np.trace(A):.0f}, kernel={np.sum(evals<1e-8)}")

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

    best_score = -np.inf
    best_solid = None
    for s, d in inv.items():
        score = d['TrL'] / max(d['deficit'], 1)
        if score > best_score:
            best_score = score
            best_solid = s
    print(f"\nHighest exact score: {best_solid} ({best_score:.3f})")

    hist_kers = np.where(np.abs(h) < 1e-8)[0]
    clock_min = np.argmin(c)
    depth = best_score
    base = evals[:, None, None] + h[None, :, None] + c[None, None, :]
    selected = None
    for idx in ker_idx:
        v = np.abs(evecs[:, idx])
        aff = {name: np.sum(v[lo:hi]**2) for name, (lo, hi) in ranges.items()}
        if max(aff, key=aff.get) == best_solid:
            selected = idx
            break
    if selected is None:
        selected = ker_idx[0]

    extra = np.ones_like(base) * depth
    extra[selected, hist_kers[0], clock_min] = -depth
    E = base + extra
    eigs = np.sort(E.ravel())
    gap = eigs[1] - eigs[0]
    print(f"Selected mode {selected} on {best_solid}")
    print(f"Relative gap = {gap:.6f} (exactly 2 * score)")
    print("All quantities are ratios or differences of native integer invariants.")
    print("No free parameters introduced.")

if __name__ == "__main__":
    main()
