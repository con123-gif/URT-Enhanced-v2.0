"""No-go: can ANY local copy rule give a massive mode with the massless mode's limiting speed?
Most general rule that uses only the relation (commutes with all rotations/reflections about n):
  vectors:  U = a nn^T + b (I - nn^T),  a, b real (isometric copies: a, b = +-1)
  spinors:  U = cos(t/2) + i sin(t/2) sigma.n   (rotation by t about the relation; t = pi is the screw lift)
Checked exactly on the icosahedral star (z = 12, rank-4 moments isotropic) and the hexagonal star (z = 6, D = 2)."""
import numpy as np, sys
PHI = (1 + 5 ** 0.5) / 2
def star(kind):
    if kind == 'ico':
        v = []
        for s1 in (1, -1):
            for s2 in (1, -1):
                v += [(0, s1, s2 * PHI), (s1, s2 * PHI, 0), (s2 * PHI, 0, s1)]
        v = np.array(v, float)
    else:
        t = np.arange(6) * np.pi / 3; v = np.stack([np.cos(t), np.sin(t)], 1)
    return v / np.linalg.norm(v, axis=1, keepdims=True)

rng = np.random.default_rng(1)
worst = 0.0
for kind in ('ico', 'hex'):
    nb = star(kind); z, D = len(nb), nb.shape[1]
    for _ in range(200):
        a, b = rng.uniform(-2, 2, 2)
        U = np.array([a * np.outer(n, n) + b * (np.eye(D) - np.outer(n, n)) for n in nb])
        L0 = sum(np.eye(D) - u for u in U)
        m2 = z * ((1 - a) + (D - 1) * (1 - b)) / D
        k = rng.normal(size=D); k /= np.linalg.norm(k)
        M = sum(0.5 * (k @ n) ** 2 * u for n, u in zip(nb, U))
        c0 = 0.5 * sum((k @ n) ** 2 for n in nb)
        Pt = np.eye(D) - np.outer(k, k)
        cT = np.trace(Pt @ M @ Pt) / (D - 1) / c0; cL = (k @ M @ k) / c0
        worst = max(worst, np.abs(L0 - m2 * np.eye(D)).max(), abs(cT - (b * (D + 1) + a) / (D + 2)),
                    abs(cL - (b * (D - 1) + 3 * a) / (D + 2)))
print(f"vector family: m^2 = z[(1-a)+(D-1)(1-b)]/D, c_T^2/c0^2 = (b(D+1)+a)/(D+2), c_L^2/c0^2 = (b(D-1)+3a)/(D+2); "
      f"max deviation over 400 random (a,b) = {worst:.1e}")
print("  c_T = c_L = c0  <=>  b(D+1)+a = D+2 and b(D-1)+3a = D+2  <=>  a = b = 1  =>  U = I, m^2 = 0")
print("  c_T = c_L only  <=>  a = b (U = aI): c^2 = a c0^2, m^2 = z(1-a): mass forces c < c0 (and a non-isometric copy)")
ok_vec = worst < 1e-12

# spinors
sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.array([[1, 0], [0, -1]], complex)
nb = star('ico'); z, D = 12, 3
worst = 0.0
for t in rng.uniform(0.05, 2 * np.pi - 0.05, 60):
    U = [np.cos(t / 2) * np.eye(2) + 1j * np.sin(t / 2) * (n[0] * sx + n[1] * sy + n[2] * sz) for n in nb]
    for _ in range(3):
        kh = rng.normal(size=3); kh /= np.linalg.norm(kh)
        for kk in (1e-3, 2e-3):
            Lk = sum(np.eye(2) - u * np.exp(1j * kk * (kh @ n)) for n, u in zip(nb, U))
            ev = np.sort(np.linalg.eigvalsh((Lk + Lk.conj().T) / 2))
            pred = z * (1 - np.cos(t / 2)) + np.cos(t / 2) * z / (2 * D) * kk ** 2 + np.array([-1, 1]) * np.sin(t / 2) * z / D * kk
            worst = max(worst, np.abs(ev - pred).max())
print(f"spinor family: lambda(k) = z(1-cos t/2) + cos(t/2) (z/2D) k^2 +- sin(t/2) (z/D) |k| + O(k^3); "
      f"max deviation (60 angles, k = 1e-3, 2e-3) = {worst:.1e}")
print("  a gap needs cos(t/2) < 1, i.e. sin(t/2) != 0, which adds a term linear in |k|: never omega^2 = m^2 + c^2 k^2")
ok_sp = worst < 1e-6   # the formula is exact to O(k^2); the residual is the O(k^3) remainder
sys.exit(0 if ok_vec and ok_sp else 1)
