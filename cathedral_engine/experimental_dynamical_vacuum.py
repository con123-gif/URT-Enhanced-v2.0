"""Experimental: dynamical vacuum selection via free-energy feedback.

Intuition-driven next step after the static bias.
A soft selection coordinate s is varied; the free energy F[s] is minimized.
Preferred mode receives energy -s, all others receive +s * cost, so the system
can spontaneously concentrate on one configuration if it is thermodynamically favored.
Native spectra only. Provisional.
"""
import numpy as np
from cathedral_engine.geometry import hodge_dirac_190
from cathedral_engine.histories import hbits
from cathedral_engine.clock import native_clock_spectrum

DELTA = 0.002489189840420
BETA = -2 * np.log(DELTA)

def native_spectra():
    D = np.asarray(hodge_dirac_190(), dtype=float)
    A = D @ D
    a = np.linalg.eigvalsh(A)
    h = np.linalg.eigvalsh(np.asarray(hbits(), dtype=float))
    c = np.asarray(native_clock_spectrum(2))
    return a, h, c

def free_energy(a, h, c, s, beta=BETA, cost=1.0):
    base = a[:, None, None] + h[None, :, None] + c[None, None, :]
    geo_ker = np.where(np.abs(a) < 1e-8)[0]
    hist_ker = np.where(np.abs(h) < 1e-8)[0]
    clock_min = np.argmin(c)
    extra = np.ones_like(base) * (s * cost)
    if len(geo_ker) and len(hist_ker):
        extra[geo_ker[0], hist_ker[0], clock_min] = -s
    E = base + extra
    z = -beta * E
    m = z.max()
    w = np.exp(z - m)
    p = w / w.sum()
    F = -(m + np.log(w.sum())) / beta
    U = np.sum(p * E)
    S = beta * (U - F)
    eigs = np.sort(E.ravel())
    gap = eigs[1] - eigs[0]
    deg = np.sum(np.abs(eigs - eigs[0]) < 1e-10)
    pmax = p.max()
    return F, U, S, gap, deg, pmax, E.min()

def main():
    print("=== Dynamical vacuum selection ===")
    a, h, c = native_spectra()
    print(f"Total states: {len(a)*len(h)*len(c)}")

    ss = np.linspace(0, 2.0, 41)
    results = []
    for s in ss:
        F, U, S, gap, deg, pmax, Emin = free_energy(a, h, c, s)
        results.append((s, F, gap, deg, pmax, U, S))

    best = min(results, key=lambda r: r[1])
    print(f"\nMinimum free energy at s={best[0]:.3f}")
    print(f"  F={best[1]:.6f}, gap={best[2]:.6e}, deg={best[3]}, pmax={best[4]:.4f}")
    print(f"  U={best[5]:.6f}, S={best[6]:.6f}")

    print("\nSample scan:")
    for r in results[::10]:
        print(f"  s={r[0]:.2f}: F={r[1]:.4f}, gap={r[2]:.4e}, deg={r[3]}, pmax={r[4]:.3f}")

    print("\n=== Interpretation ===")
    if best[0] > 0.05 and best[2] > 1e-4 and best[3] == 1:
        print("SUCCESS: free-energy minimization spontaneously selects s > 0,")
        print("producing a unique ground state with positive spectral gap.")
        print("The system thermodynamically prefers to concentrate on the preferred dimensional mode.")
    else:
        print("Free-energy minimum remains near s=0 or gap fails to open cleanly.")
        print("Stronger cost asymmetry or additional feedback may be needed.")

if __name__ == "__main__":
    main()
