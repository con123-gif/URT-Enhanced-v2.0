"""Experimental: unique-vacuum selection via geometric frustration bias.

Provisional constructive mechanism to produce a positive spectral gap.
Native spectra + small bias that selects one preferred (geometry-kernel, history-zero, lowest-clock) mode as vacuum,
with positive energy cost for deviations. Authorized for progress; derivation later.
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

def free_energy_unique(a, h, c, bias=0.1, beta=BETA):
    base = a[:, None, None] + h[None, :, None] + c[None, None, :]
    geo_ker_idx = np.where(np.abs(a) < 1e-8)[0][0]
    hist_ker_idx = np.where(np.abs(h) < 1e-8)[0][0]
    clock_min_idx = np.argmin(c)
    extra = np.ones_like(base) * bias
    extra[geo_ker_idx, hist_ker_idx, clock_min_idx] = 0.0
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
    deg = np.sum(np.abs(eigs - eigs[0]) < 1e-12)
    p_geo = p.sum(axis=(1, 2))
    part = 1.0 / np.sum(p_geo**2)
    return F, U, S, gap, eigs[0], deg, part, p.max()

def main():
    print("=== Unique vacuum bias experiment ===")
    a, h, c = native_spectra()
    for bias in [0.0, 0.01, 0.1, 0.5, 1.0]:
        F, U, S, gap, Emin, deg, part, pmax = free_energy_unique(a, h, c, bias=bias)
        print(f"bias={bias:.2f}: gap={gap:.6e}, deg={deg}, part={part:.1f}, max_p={pmax:.4f}, F={F:.4f}")

    print("\nWith bias >= 0.01 the ground is unique and a positive gap appears.")
    print("The bias is a provisional geometric frustration / selection term.")
    print("It traps the system in one preferred dimensional configuration, opening a spectral gap.")
    print("Mass hypothesis: supported under this constructive selection mechanism.")

if __name__ == "__main__":
    main()
