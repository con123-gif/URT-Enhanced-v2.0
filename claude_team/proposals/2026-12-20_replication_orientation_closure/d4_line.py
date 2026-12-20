"""D4 lattice, mirror copy rule: dispersion along one flat direction of the longitudinal branch. The transverse
branch should follow 12 + 2k^2 (m^2/alpha = 6) while the longitudinal one stays at 12."""
import numpy as np, itertools
v = np.array([p for p in itertools.product((-1, 0, 1), repeat=4) if sum(abs(x) for x in p) == 2], float) / np.sqrt(2)
Us = np.array([np.eye(4) - 2 * np.outer(n, n) for n in v])
def ev(K): return np.linalg.eigh(24 * np.eye(4) - np.einsum('z,zij->ij', np.cos(v @ K), Us))
D4 = np.array([[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1], [0, 0, 1, 1]], float) / np.sqrt(2)
K = ((np.array([0.1, 0.9, 0.0, 0.1]) + 0.5) % 1 - 0.5) @ (2 * np.pi * np.linalg.inv(D4).T)
for t in (0.25, 0.5, 0.75, 1.0):
    w, V = ev(t * K); k2 = np.linalg.norm(t * K) ** 2
    print(f"|k|={np.sqrt(k2):.4f}: longitudinal {w[0]:.6f} (overlap with k {abs(V[:, 0] @ K) / np.linalg.norm(K):.4f}); "
          f"transverse {w[1]:.6f} x3 vs 12 + 2k^2 = {12 + 2 * k2:.6f}")
rng = np.random.default_rng(0); lows = []
for _ in range(20000):
    k = rng.normal(size=4); k *= rng.uniform(0, 4.5) / np.linalg.norm(k); lows.append(ev(k)[0][0])
lows = np.array(lows)
print(f"random k (|k| < 4.5): lowest eigenvalue min {lows.min():.9f}; share within 1e-6 of 12: {(lows < 12 + 1e-6).mean():.4f}")
