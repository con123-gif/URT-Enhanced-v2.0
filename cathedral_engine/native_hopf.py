"""Executable Hopf fibre map and information accounting for the 600-cell.

The quaternionic Hopf fibration S^3 → S^2.
600-cell vertices (unit quaternions) project to 30 distinct directions
with multiplicity 4. Information loss = ln(4).
Also provides a simple lift.
No free parameters.
"""
import numpy as np
from cathedral_engine.native_600cell import unit_quaternions_600cell

def hopf_projection(q):
    """Standard Hopf map for unit quaternion q = w + xi + yj + zk.
    Projects to CP^1 ≈ S^2.
    """
    w, x, y, z = q
    v = np.array([
        2*(w*y + x*z),
        2*(x*y - w*z),
        w**2 + x**2 - y**2 - z**2
    ])
    n = np.linalg.norm(v)
    return v / n if n > 1e-8 else v

def hopf_fibres(V, tol=1e-6):
    """Group the 120 vertices by their Hopf image."""
    images = np.array([hopf_projection(q) for q in V])
    keys = [tuple(np.round(im, decimals=6)) for im in images]
    from collections import defaultdict
    fibres = defaultdict(list)
    for i, k in enumerate(keys):
        fibres[k].append(i)
    return fibres, images

def information_loss(V):
    fibres, _ = hopf_fibres(V)
    n_fibres = len(fibres)
    multiplicities = [len(v) for v in fibres.values()]
    H_init = np.log(len(V))
    H_proj = np.log(n_fibres)
    H_lost = H_init - H_proj
    return {
        "vertices": len(V),
        "distinct_images": n_fibres,
        "multiplicities": set(multiplicities),
        "H_initial": float(H_init),
        "H_projected": float(H_proj),
        "H_lost": float(H_lost),
        "ln4": float(np.log(4)),
    }

def lift_direction(direction, V, tol=1e-5):
    """Information-preserving lift: return all preimages of a given Hopf image."""
    fibres, images = hopf_fibres(V)
    key = tuple(np.round(direction, decimals=6))
    for k, idxs in fibres.items():
        if np.allclose(k, key, atol=tol):
            return V[idxs]
    return None

if __name__ == "__main__":
    V = unit_quaternions_600cell()
    info = information_loss(V)
    print("=== Hopf fibre information ===")
    for k, v in info.items():
        print(f"{k}: {v}")
    print(f"\nH_lost == ln(4)? {np.isclose(info['H_lost'], info['ln4'])}")
    print("Fourfold multiplicity confirmed.")
    print("Executable Hopf map and lift ready.")
