"""Minimal reciprocal eight-state test inspired by the closed Clifford algebra.

Four generators + six bivectors → 10 real expectation values.
Evolves a simple coupled visible/hidden system on a small lattice
and reports energy transfer. Exploratory; unit coupling assumed.
"""
import numpy as np

def clifford_expectations(n_sites=12, steps=200, dt=0.01, coupling=1.0):
    # 10 real channels per site: 4 vector + 6 bivector
    # visible energy proxy on first 4, hidden on last 6
    state = np.zeros((n_sites, 10))
    # initial: energy in visible
    state[:, 0] = 1.0
    energies = []
    for _ in range(steps):
        # simple reciprocal: hidden driven by visible gradient, visible by hidden
        vis = state[:, :4]
        hid = state[:, 4:]
        # Laplacian-like on a ring
        lap_vis = np.roll(vis, 1, axis=0) + np.roll(vis, -1, axis=0) - 2 * vis
        lap_hid = np.roll(hid, 1, axis=0) + np.roll(hid, -1, axis=0) - 2 * hid
        dvis = coupling * np.mean(hid, axis=1, keepdims=True) + 0.1 * lap_vis
        dhid = -coupling * np.mean(vis, axis=1, keepdims=True) + 0.1 * lap_hid
        state[:, :4] += dt * dvis
        state[:, 4:] += dt * dhid
        e_vis = np.sum(state[:, :4]**2)
        e_hid = np.sum(state[:, 4:]**2)
        energies.append((e_vis, e_hid))
    energies = np.array(energies)
    transfer = energies[-1, 1] / (energies[0, 0] + 1e-12)
    return {
        "sites": n_sites,
        "initial_visible": float(energies[0, 0]),
        "final_hidden": float(energies[-1, 1]),
        "transfer_fraction": float(transfer),
        "max_hidden": float(energies[:, 1].max()),
    }

if __name__ == "__main__":
    res = clifford_expectations()
    print(res)
    print("Exploratory reciprocal evolution on 10-channel closed algebra.")
    print("Unit coupling assumed. Compare transfer to full density-matrix runs.")
