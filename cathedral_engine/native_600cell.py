"""Native 600-cell from the 120 unit quaternions of the binary icosahedral group.

Standard construction:
- 16 points: (±1,±1,±1,±1)/2
- 8 points: (±1,0,0,0) and permutations
- 96 points: even permutations of (0, ±1/φ, ±1, ±φ)/2
Total 120. Each has 12 neighbours.
"""
import numpy as np
from itertools import permutations

PHI = (1 + np.sqrt(5)) / 2

def unit_quaternions_600cell():
    points = []
    # Type 1: (±1,±1,±1,±1)/2   (16)
    for s in np.ndindex(2, 2, 2, 2):
        signs = np.array([1 if x == 0 else -1 for x in s])
        points.append(signs / 2.0)
    # Type 2: permutations of (±1, 0, 0, 0)   (8)
    for i in range(4):
        for sgn in [1, -1]:
            p = np.zeros(4)
            p[i] = sgn
            points.append(p)
    # Type 3: even permutations of (0, ±1/φ, ±1, ±φ)/2   (96)
    base_vals = [0.0, 1/PHI, 1.0, PHI]
    even_perms = []
    for perm in permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i+1, 4) if perm[i] > perm[j])
        if inv % 2 == 0:
            even_perms.append(perm)
    for perm in even_perms:
        ordered = [base_vals[i] for i in perm]
        for signs in np.ndindex(2, 2, 2, 2):
            sgn = np.array([1 if x == 0 else -1 for x in signs])
            q = sgn * np.array(ordered) / 2.0
            points.append(q)
    V = np.array(points)
    V = np.unique(np.round(V, decimals=10), axis=0)
    V /= np.linalg.norm(V, axis=1, keepdims=True)
    return V

def adjacency_600cell(V, tol=1e-5):
    dist = np.linalg.norm(V[:, None] - V[None, :], axis=2)
    pos_dist = dist[dist > tol]
    d_nn = pos_dist.min()
    A = (np.abs(dist - d_nn) < tol).astype(float)
    np.fill_diagonal(A, 0.0)
    return A, float(d_nn)

if __name__ == "__main__":
    V = unit_quaternions_600cell()
    print(f"Vertices obtained: {len(V)}")
    A, dmin = adjacency_600cell(V)
    degrees = A.sum(axis=1)
    print(f"Minimal distance: {dmin:.6f}")
    print(f"Degrees: min={degrees.min():.0f}, max={degrees.max():.0f}")
    print(f"Edges: {int(A.sum()//2)}")
    print("600-cell native operator ready.")
