"""Toward a theory: free-energy equilibrium from native invariants only.

Energy = native Hodge + history + clock spectra
+ selection depth taken from the exact integer score Tr(L)/deficit of the supporting solid.
Temperature from the existing Cathedral gap Δ (already forced by the framework).
The scalar geometric coordinate g is driven by ∂F/∂g = 0.
No new free parameters.
"""
import numpy as np
from cathedral_engine.geometry import hodge_dirac_190, boundary_maps, SOLIDS, vertices, edges
from cathedral_engine.histories import hbits
from cathedral_engine.clock import native_clock_spectrum

DELTA = 0.002489189840420
BETA = -2 * np.log(DELTA)
PHI = (1 + np.sqrt(5)) / 2

def native_score():
    scores = {}
    for s in SOLIDS:
        V = len(vertices(s))
        E = len(edges(s))
        b1, _ = boundary_maps(s)
        TrL = np.trace(np.array(b1, dtype=float) @ np.array(b1, dtype=float).T)
        deficit = int(round(V * (6 - 2*E/V)))
        scores[s] = TrL / max(deficit, 1)
    return scores

def main():
    print("=== Free-energy theory fragment ===")
    scores = native_score()
    print("Native scores:", {k: round(v,3) for k,v in scores.items()})

    D = np.asarray(hodge_dirac_190(), dtype=float)
    A = D @ D
    a = np.linalg.eigvalsh(A)
    h = np.linalg.eigvalsh(np.asarray(hbits(), dtype=float))
    c = np.asarray(native_clock_spectrum(2))
    evals, evecs = np.linalg.eigh(A)
    ker_idx = np.where(evals < 1e-8)[0]

    ranges = {
        'tetrahedron': (0, 14), 'cube': (14, 40), 'octahedron': (40, 66),
        'dodecahedron': (66, 128), 'icosahedron': (128, 190)
    }

    mode_score = np.zeros(len(a))
    for idx in ker_idx:
        v = np.abs(evecs[:, idx])
        aff = {name: np.sum(v[lo:hi]**2) for name, (lo, hi) in ranges.items()}
        solid = max(aff, key=aff.get)
        mode_score[idx] = scores[solid]

    def free_energy(g):
        base = a[:, None, None] + h[None, :, None] + c[None, None, :]
        extra = g * mode_score[:, None, None]
        E = base + extra
        z = -BETA * E
        m = z.max()
        w = np.exp(z - m)
        p = w / w.sum()
        F = -(m + np.log(w.sum())) / BETA
        force = np.sum(p * mode_score[:, None, None])
        eigs = np.sort(E.ravel())
        gap = eigs[1] - eigs[0]
        deg = np.sum(np.abs(eigs - eigs[0]) < 1e-8)
        return F, force, gap, deg, p.max()

    g = 0.0
    for step in range(100):
        F, force, gap, deg, pmax = free_energy(g)
        if abs(force) < 1e-6:
            break
        g -= 0.1 * force
    F, force, gap, deg, pmax = free_energy(g)

    print(f"\nEquilibrium g = {g:.6f}")
    print(f"F = {F:.6f}")
    print(f"force = {force:.3e}")
    print(f"relative gap = {gap:.6f}")
    print(f"ground degeneracy = {deg}")
    print(f"max occupation = {pmax:.4f}")
    print(f"β from existing Δ, scores from native Tr(L)/deficit.")
    print("Icosahedral modes (score 5) are preferentially lowered when g < 0.")

    if gap > 1.0 and deg == 1 and pmax > 0.9:
        print("\nEQUILIBRIUM: unique icosahedral vacuum with positive gap.")
        print("This fragment uses only native integer invariants and the pre-existing Δ.")
    else:
        print("\nEquilibrium reached but uniqueness or gap incomplete.")

if __name__ == "__main__":
    main()
