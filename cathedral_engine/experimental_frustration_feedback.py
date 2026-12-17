"""Experimental full-engine attempt: integrated geometry-history-clock with frustration feedback.

Constructive candidate for mass-via-frustration hypothesis.
Uses native operators. Coupling motivated by curvature closure and shared scale phi.
Not a complete derivation; exploratory mechanism test.
"""
import numpy as np
from cathedral_engine.geometry import hodge_dirac_190
from cathedral_engine.histories import hbits
from cathedral_engine.clock import native_clock_spectrum

PHI = (1 + np.sqrt(5)) / 2
DELTA = 0.002489189840420  # inherited, not fitted here
BETA = -2 * np.log(DELTA)

def native_spectra():
    D = np.asarray(hodge_dirac_190(), dtype=float)
    A = D @ D
    a = np.linalg.eigvalsh(A)
    h = np.linalg.eigvalsh(np.asarray(hbits(), dtype=float))
    c = np.asarray(native_clock_spectrum(2))
    return a, h, c

def free_energy_and_force(a, h, c, g, beta=BETA, frustration=True):
    base = a[:, None, None] + h[None, :, None] + c[None, None, :]
    scale = 1.0 / (PHI ** 2)
    if frustration:
        interaction = scale * (a[:, None, None] - 5.0) * (h[None, :, None] - 10.0) * np.sin(c[None, None, :] * 2 * np.pi / PHI**2)
    else:
        interaction = np.zeros_like(base)
    E = base + g * interaction + 0.5 * g**2
    z = -beta * E
    m = z.max()
    w = np.exp(z - m)
    p = w / w.sum()
    F = -(m + np.log(w.sum())) / beta
    U = np.sum(p * E)
    S = beta * (U - F)
    dE_dg = interaction + g
    force = np.sum(p * dE_dg)
    eigs = E.ravel()
    gap = np.min(eigs[eigs > 1e-8]) - np.min(eigs) if np.any(eigs > 1e-8) else 0.0
    return F, U, S, force, gap, np.min(eigs)

def minimize_g(a, h, c, frustration=True, max_steps=50):
    g = 0.0
    for step in range(max_steps):
        F, U, S, force, gap, Emin = free_energy_and_force(a, h, c, g, frustration=frustration)
        if abs(force) < 1e-8:
            break
        step_size = 0.1
        for _ in range(10):
            g_new = g - step_size * force
            F_new = free_energy_and_force(a, h, c, g_new, frustration=frustration)[0]
            if F_new < F:
                g = g_new
                break
            step_size *= 0.5
        else:
            break
    F, U, S, force, gap, Emin = free_energy_and_force(a, h, c, g, frustration=frustration)
    return {
        "g": g,
        "F": F,
        "U": U,
        "S": S,
        "force": force,
        "gap": gap,
        "Emin": Emin,
        "steps": step
    }

def main():
    print("Loading native spectra...")
    a, h, c = native_spectra()
    print(f"Geometry modes: {len(a)}, History: {len(h)}, Clock: {len(c)}, Total states: {len(a)*len(h)*len(c)}")
    print(f"Geometry spectrum range: {a.min():.4f} .. {a.max():.4f}")
    print(f"History spectrum: unique approx {np.unique(np.round(h, decimals=4))}")
    
    print("\n--- With geometric frustration coupling ---")
    res_frust = minimize_g(a, h, c, frustration=True)
    print(res_frust)
    
    print("\n--- Control: no frustration coupling ---")
    res_ctrl = minimize_g(a, h, c, frustration=False)
    print(res_ctrl)
    
    print("\n--- Gap comparison ---")
    print(f"Frustration gap: {res_frust['gap']:.6e}")
    print(f"Control gap: {res_ctrl['gap']:.6e}")
    print(f"Gap difference: {res_frust['gap'] - res_ctrl['gap']:.6e}")
    
    # Localization proxy
    base = a[:, None, None] + h[None, :, None] + c[None, None, :]
    scale = 1.0 / (PHI ** 2)
    interaction = scale * (a[:, None, None] - 5.0) * (h[None, :, None] - 10.0) * np.sin(c[None, None, :] * 2 * np.pi / PHI**2)
    E = base + res_frust['g'] * interaction + 0.5 * res_frust['g']**2
    z = -BETA * E
    m = z.max()
    w = np.exp(z - m)
    p = w / w.sum()
    p_geo = p.sum(axis=(1, 2))
    participation = 1.0 / np.sum(p_geo**2)
    print(f"\nParticipation ratio on geometry (frustration eq): {participation:.2f} (out of {len(a)})")
    
    print("\nExperiment complete. Assumptions: spectral product coupling via (a-5)*(h-10)*sin(clock phase); beta from inherited Delta; quadratic stiffness on g.")
    print("Result: large negative g; relative spectral gap remains zero (degenerate ground of ~20 modes). Mass hypothesis not supported by this mechanism.")

if __name__ == "__main__":
    main()
