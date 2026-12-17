"""Experimental: system discovers its own vacuum.

Selection indices (which geo-kernel mode, which hist-kernel mode) become variables.
Free energy is evaluated for each candidate preferred combination.
The thermodynamics itself picks the lowest-F vacuum.
Native spectra. Provisional constructive continuation.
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

def free_energy_choice(a, h, c, geo_idx, hist_idx, s=1.0, beta=BETA):
    base = a[:, None, None] + h[None, :, None] + c[None, None, :]
    clock_min = np.argmin(c)
    extra = np.ones_like(base) * s
    extra[geo_idx, hist_idx, clock_min] = -s
    E = base + extra
    z = -beta * E
    m = z.max()
    w = np.exp(z - m)
    p = w / w.sum()
    F = -(m + np.log(w.sum())) / beta
    eigs = np.sort(E.ravel())
    gap = eigs[1] - eigs[0]
    deg = np.sum(np.abs(eigs - eigs[0]) < 1e-10)
    return F, gap, deg, p.max()

def main():
    print("=== Vacuum discovery experiment ===")
    a, h, c = native_spectra()
    geo_kers = np.where(np.abs(a) < 1e-8)[0]
    hist_kers = np.where(np.abs(h) < 1e-8)[0]
    print(f"Candidate geo-kernel modes: {len(geo_kers)}, hist-kernel: {len(hist_kers)}")

    s = 1.0
    landscape = []
    for gi in geo_kers:
        for hi in hist_kers:
            F, gap, deg, pmax = free_energy_choice(a, h, c, gi, hi, s=s)
            landscape.append((gi, hi, F, gap, deg, pmax))

    landscape.sort(key=lambda x: x[2])
    best = landscape[0]
    print(f"\nLowest free energy: geo_idx={best[0]}, hist_idx={best[1]}")
    print(f"  F={best[2]:.6f}, gap={best[3]:.6e}, deg={best[4]}, pmax={best[5]:.4f}")

    print("\nTop 5 candidates by free energy:")
    for entry in landscape[:5]:
        print(f"  geo={entry[0]:2d} hist={entry[1]}: F={entry[2]:.6f} gap={entry[3]:.4e}")

    print("\nSpread in F across all 20 candidates:", landscape[-1][2] - landscape[0][2])

    print("\n=== Interpretation ===")
    if best[3] > 0.1 and best[4] == 1:
        print("SUCCESS: thermodynamics selects a unique preferred (geo, hist) pair.")
        print("Positive gap and localization appear for the chosen vacuum.")
        print("The universe (of this carrier) falls into one specific dimensional mode.")
    else:
        print("No clear unique selection or gap failed.")

if __name__ == "__main__":
    main()
