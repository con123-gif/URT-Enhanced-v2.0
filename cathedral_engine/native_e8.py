"""Native E8 root system: 240 roots.

Standard construction:
- 112 roots: all permutations of (±1, ±1, 0, 0, 0, 0, 0, 0)
- 128 roots: (±1/2, ±1/2, ..., ±1/2) with even number of minus signs
All have norm √2. Adjacency by minimal positive inner product or distance.
No free parameters.
"""
import numpy as np
from itertools import combinations

def e8_roots():
    roots = []
    # Type 1: ±e_i ± e_j  (112)
    for i, j in combinations(range(8), 2):
        for si in [1, -1]:
            for sj in [1, -1]:
                r = np.zeros(8)
                r[i] = si
                r[j] = sj
                roots.append(r)
    # Type 2: half-integers with even minus signs (128)
    for signs in np.ndindex(*([2]*8)):
        s = np.array([1 if x == 0 else -1 for x in signs])
        if np.sum(s < 0) % 2 == 0:
            roots.append(s / 2.0)
    R = np.array(roots)
    R = np.unique(np.round(R, decimals=10), axis=0)
    norms = np.linalg.norm(R, axis=1)
    assert np.allclose(norms, np.sqrt(2)), "Norms not √2"
    assert len(R) == 240, f"Expected 240, got {len(R)}"
    return R

def e8_adjacency(R, tol=1e-6):
    """Neighbours: roots with maximal inner product < √2 (i.e., angle 60°)."""
    ip = R @ R.T
    max_ip = 1.0
    A = (np.abs(ip - max_ip) < tol).astype(float)
    np.fill_diagonal(A, 0)
    return A

if __name__ == "__main__":
    R = e8_roots()
    print(f"E8 roots: {len(R)}")
    print(f"Norm check: {np.allclose(np.linalg.norm(R, axis=1), np.sqrt(2))}")
    A = e8_adjacency(R)
    deg = A.sum(axis=1)
    print(f"Degree: min={deg.min():.0f}, max={deg.max():.0f}")
    print(f"Edges: {int(A.sum()//2)}")
    print("E8 native root system and adjacency ready.")
