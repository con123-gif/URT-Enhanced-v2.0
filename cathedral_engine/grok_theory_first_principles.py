#!/usr/bin/env python3
"""
First-principles fragment: no free parameters.

Energy contribution of each solid = its own vertex-Laplacian eigenvalues
(from native b1 @ b1.T), placed on the cochain support of that solid.
Temperature = existing Cathedral Δ.
Recursive face count N(d)=2^{d+1}-1 appears only as a documented integer, not a weight.
No coefficients, no integer locks, no ad-hoc bonuses.
"""
import numpy as np
from cathedral_engine.geometry import (
    hodge_dirac_190, boundary_maps, SOLIDS, vertices, edges
)
from cathedral_engine.histories import hbits
from cathedral_engine.clock import native_clock_spectrum

DELTA = 0.002489189840420
BETA = -2.0 * np.log(DELTA)

def main():
    print("=" * 60)
    print("FIRST-PRINCIPLES FRAGMENT (no free parameters)")
    print("=" * 60)

    solid_ev = {}
    for s in SOLIDS:
        b1, _ = boundary_maps(s)
        L = np.asarray(b1, dtype=float) @ np.asarray(b1, dtype=float).T
        solid_ev[s] = np.linalg.eigvalsh(L)

    D = np.asarray(hodge_dirac_190(), dtype=float)
    a = np.linalg.eigvalsh(D @ D)
    h = np.linalg.eigvalsh(np.asarray(hbits(), dtype=float))
    c = np.asarray(native_clock_spectrum(2))

    ranges = {
        "tetrahedron": (0, 14),
        "cube": (14, 40),
        "octahedron": (40, 66),
        "dodecahedron": (66, 128),
        "icosahedron": (128, 190),
    }

    geo = np.zeros_like(a)
    for s, (lo, hi) in ranges.items():
        ev = solid_ev[s]
        gap = np.min(ev[ev > 1e-8])
        geo[lo:hi] = gap

    E = a[:, None, None] + h[None, :, None] + c[None, None, :] + geo[:, None, None]

    eigs = np.sort(E.ravel())
    gap_exc = float(eigs[1] - eigs[0])
    deg = int(np.sum(np.abs(eigs - eigs[0]) < 1e-8))

    z = -BETA * E
    m = float(z.max())
    w = np.exp(z - m)
    p = w / w.sum()
    F = float(-(m + np.log(w.sum())) / BETA)
    U = float(np.sum(p * E))
    S = float(BETA * (U - F))

    print("Laplacian gaps (native):")
    for s in SOLIDS:
        ev = solid_ev[s]
        print(f"  {s:15s} {np.min(ev[ev > 1e-8]):.6f}")

    print(f"\nGround energy:     {eigs[0]:.6f}")
    print(f"Excitation gap:    {gap_exc:.6f}")
    print(f"Ground degeneracy: {deg}")
    print(f"Free energy F:     {F:.6f}")
    print(f"Entropy S:         {S:.6f}")
    print(f"Max occupation:    {p.max():.6f}")
    print(f"β from Δ:          {BETA:.4f}")

    p_geo = p.sum(axis=(1, 2))
    top = int(np.argmax(p_geo))
    for s, (lo, hi) in ranges.items():
        if lo <= top < hi:
            print(f"Dominant solid:    {s}")
            break

    print("\nAll numbers are eigenvalues of native operators or the existing Δ.")
    print("No free parameters were introduced.")
    print("=" * 60)

if __name__ == "__main__":
    main()
