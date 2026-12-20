"""Copy rules read as EUCLIDEAN actions S = 1/2 sum_rel |psi_a - U_ab psi_b|^2 on an isotropic D-dimensional medium
(the replication space taken as Euclidean spacetime; Lorentzian physics by Wick rotation). Long-wavelength operator
for the mirror rule: L = m^2 + alpha k^2 P_T + alpha_L k^2 P_L. Particles = poles: spin-1 at k^2 = -m^2/alpha,
spin-0 at k^2 = -m^2/alpha_L (healthy only if alpha_L > 0). alpha_L = 0 means the kinetic term is Maxwell's (delta d).
Checked exactly on stars with isotropic rank-4 moments, and the global band minimum on the D4 and E8 lattices."""
import numpy as np, itertools, math, sys
from scipy.optimize import minimize
PHI = (1 + 5 ** 0.5) / 2

def star(D):
    if D == 2:
        t = np.arange(6) * np.pi / 3; v = np.stack([np.cos(t), np.sin(t)], 1)
    elif D == 3:
        v = []
        for s1 in (1, -1):
            for s2 in (1, -1):
                v += [(0, s1, s2 * PHI), (s1, s2 * PHI, 0), (s2 * PHI, 0, s1)]
        v = np.array(v, float)
    elif D == 4:      # D4 roots = 24-cell vertices (5-design)
        v = [p for p in itertools.product((-1, 0, 1), repeat=4) if sum(abs(x) for x in p) == 2]
        v = np.array(v, float)
    elif D == 8:      # E8 roots (7-design)
        v = [p for p in itertools.product((-1, 0, 1), repeat=8) if sum(abs(x) for x in p) == 2]
        v += [p for p in itertools.product((-0.5, 0.5), repeat=8) if sum(1 for x in p if x < 0) % 2 == 0]
        v = np.array(v, float)
    return v / np.linalg.norm(v, axis=1, keepdims=True)

def U(rule, n):
    I = np.eye(len(n)); nn = np.outer(n, n)
    return {'mirror': I - 2 * nn, 'screw': 2 * nn - I, 'copy': I, 'point-reflect': -I}[rule]

print("== long-wavelength coefficients on isotropic stars (exact) ==")
for D in (2, 3, 4, 8):
    nb = star(D); z = len(nb)
    m4 = np.einsum('ni,nj,nk,nl->ijkl', nb, nb, nb, nb)
    iso = abs(m4[0, 0, 0, 0] - 3 * m4[0, 0, 1, 1]) < 1e-9
    k = np.ones(D) / np.sqrt(D); Pt = np.eye(D) - np.outer(k, k)
    c0 = 0.5 * sum((k @ n) ** 2 for n in nb)
    for rule in ('mirror', 'screw'):
        Us = [U(rule, n) for n in nb]
        m2 = np.trace(sum(np.eye(D) - u for u in Us)) / D
        M = sum(0.5 * (k @ n) ** 2 * u for n, u in zip(nb, Us))
        aT = np.trace(Pt @ M @ Pt) / (D - 1); aL = k @ M @ k
        if aT > 0 and aL > 1e-12:
            verdict = f"spin-1 m^2={m2/aT:.4f} (formula 4(D+2)/D={4*(D+2)/D:.4f}) + spin-0 m^2={m2/aL:.4f} (4(D+2)/(D-4)={4*(D+2)/(D-4) if D!=4 else float('inf'):.4f})"
        elif aT > 0 and abs(aL) < 1e-12:
            verdict = f"PURE SPIN-1 (Proca): kinetic term is Maxwell's, m^2 = {m2/aT:.6f} in units of alpha"
        elif aT > 0:
            verdict = "longitudinal branch curves DOWN: minimum away from k=0 (no rest frame, modulated)"
        else:
            verdict = "transverse branch curves DOWN: unhealthy"
        print(f"D={D} z={z:3d} iso4={iso}  {rule:6s}: m^2={m2:.4f} alpha_T/c0^2={aT/c0:+.4f} alpha_L/c0^2={aL/c0:+.4f}  -> {verdict}")

print("\n== global band minimum of the mirror rule on lattices whose shortest vectors are the stars ==")
def lattice_min(D, basis, nb, m, nrand=0, seed=0):
    Us = np.array([U('mirror', n) for n in nb]); z = len(nb)
    B = 2 * np.pi * np.linalg.inv(basis).T
    def low(K):
        C = np.cos(K @ nb.T); L = z * np.eye(D)[None] - np.einsum('kz,zij->kij', C, Us)
        return np.linalg.eigvalsh(L)[:, 0]
    if nrand:
        f = np.random.default_rng(seed).random((nrand, D))
    else:
        f = np.stack(np.meshgrid(*[np.arange(m) / m] * D, indexing='ij'), -1).reshape(-1, D)
    vals = np.concatenate([low(f[i:i + 20000] @ B) for i in range(0, len(f), 20000)])
    order = np.argsort(vals)[:30]
    best = None
    for i in order:
        r = minimize(lambda x: low((x @ B)[None])[0], f[i], method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-12, maxiter=6000))
        if best is None or r.fun < best.fun: best = r
    gamma = low(np.zeros((1, D)))[0]
    return float(vals.min()), float(best.fun), best.x, float(gamma)

# D4 lattice (shortest vectors = 24-cell), basis of simple roots / sqrt2
D4 = np.array([[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1], [0, 0, 1, 1]], float) / np.sqrt(2)
g, b, x, gam = lattice_min(4, D4, star(4), m=20)
print(f"D4 (z=24): value at k=0 = {gam:.6f} (2z/D = 12); grid min {g:.6f}; refined min {b:.6f} at reduced k {np.round(x % 1, 4)}")
# longitudinal flatness and quartic sign along random directions at k -> 0
nb4 = star(4); Us4 = np.array([U('mirror', n) for n in nb4])
def Lk(K): return 24 * np.eye(4) - np.einsum('z,zij->ij', np.cos(nb4 @ K), Us4)
rng = np.random.default_rng(3); worstq2 = 0; q4 = []
for _ in range(20):
    kh = rng.normal(size=4); kh /= np.linalg.norm(kh)
    lam = []
    for t in (1e-2, 2e-2):
        ev, V = np.linalg.eigh(Lk(t * kh)); j = np.argmax(np.abs(V.T @ kh)); lam.append(ev[j])
    a2 = (4 * (lam[0] - 12) - (lam[1] - 12) / 4) / (4 * 1e-4 - 1e-4)     # fit c2 t^2 + c4 t^4 at two points
    c4 = ((lam[1] - 12) - 4 * (lam[0] - 12)) / (16e-8 - 4e-8)
    q4.append(c4); worstq2 = max(worstq2, abs((lam[0] - 12) - c4 * 1e-8) / 1e-4)
print(f"D4 longitudinal branch: k^2 coefficient |.| <= {worstq2:.2e} (Maxwell: 0); k^4 coefficient in [{min(q4):.4f}, {max(q4):.4f}]")
# E8 lattice (shortest vectors = E8 roots), sampled
E8b = np.array([[2, 0, 0, 0, 0, 0, 0, 0], [-1, 1, 0, 0, 0, 0, 0, 0], [0, -1, 1, 0, 0, 0, 0, 0], [0, 0, -1, 1, 0, 0, 0, 0],
                [0, 0, 0, -1, 1, 0, 0, 0], [0, 0, 0, 0, -1, 1, 0, 0], [0, 0, 0, 0, 0, -1, 1, 0], [.5] * 8], float) / np.sqrt(2)
g, b, x, gam = lattice_min(8, E8b, star(8), m=None, nrand=200000)
print(f"E8 (z=240): value at k=0 = {gam:.6f} (2z/D = 60); sampled min {g:.6f}; refined min {b:.6f}")
