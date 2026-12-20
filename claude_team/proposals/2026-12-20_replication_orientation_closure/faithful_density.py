"""Density profile and contacts of the faithful-rule cluster (N = 8000): packing fraction inside radius r of the
centre, relations per core copy, and near-contacts (separations just above the unit)."""
import numpy as np, os
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__))
z = np.load(os.path.join(HERE, 'faithful_D3_N8000.npz')); P = z['P']
c = P.mean(0); r = np.linalg.norm(P - c, axis=1); R = r.max()
print(f"faithful N=8000: R_max = {R:.2f}")
for r1 in (3, 4, 5, 6, 7):
    n = int((r < r1).sum()); print(f"  inside r < {r1}: {n} copies, packing fraction {n * (np.pi / 6) / ((4 / 3) * np.pi * r1 ** 3):.4f}")
T = cKDTree(P); core = np.where(r < 0.5 * R)[0]
d = np.array([np.linalg.norm(P[i] - P[j]) for i in core for j in T.query_ball_point(P[i], 1.2) if j != i])
print(f"  relations (separation exactly 1) per core copy: {(np.abs(d - 1) < 1e-7).sum() / len(core):.3f}")
print(f"  near-contacts in (1, 1.05] per core copy: {((d > 1 + 1e-7) & (d <= 1.05)).sum() / len(core):.3f}")
