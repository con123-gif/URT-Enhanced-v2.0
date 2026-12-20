"""Orientation inheritance on perfect lattices: exact Bloch spectra.

A copy carries an orientation vector. The only maps that take a point to its copy at unit
distance using nothing but the relation itself (invariant under every rotation and
reflection that fixes the relation's axis n) have linear parts
    I (translate), -I (point-reflect), R = I - 2nn^T (mirror), -R = 2nn^T - I (screw).
Each is an involution with U(n) = U(-n), so U_ba = U_ab^-1 automatically.
Dynamics: psi'' = -L psi,  (L psi)_a = sum_b (psi_a - U_ab psi_b),  omega^2 = eig L.
On a Bravais lattice  L(k) = z I - sum_delta U(delta) cos(k.delta).
No parameters: unit relation length, unit coupling.
"""
import numpy as np, itertools, math, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
s2, s3 = math.sqrt(2), math.sqrt(3)

def lattice(name):
    if name == 'tri': A, D = np.array([[1, 0], [0.5, s3 / 2]]), 2
    elif name == 'sq': A, D = np.eye(2), 2
    elif name == 'sc': A, D = np.eye(3), 3
    elif name == 'bcc': A, D = np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) / s3, 3
    elif name == 'fcc': A, D = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) / s2, 3
    nb = [np.array(c) @ A for c in itertools.product(range(-2, 3), repeat=D)]
    nb = np.array([v for v in nb if abs(np.linalg.norm(v) - 1) < 1e-9])
    return A, nb, D

RULES = {
    'translate I': lambda n: np.eye(len(n)),
    'point-reflect -I': lambda n: -np.eye(len(n)),
    'mirror I-2nn': lambda n: np.eye(len(n)) - 2 * np.outer(n, n),
    'screw 2nn-I': lambda n: 2 * np.outer(n, n) - np.eye(len(n)),
}

def Lk(K, nb, U):
    z, d = len(nb), U.shape[1]
    C = np.cos(K @ nb[:, :K.shape[1]].T)               # (nk, z)
    return z * np.eye(d)[None] - np.einsum('kz,zij->kij', C, U)

def analyse(name, rule, dorient=None):
    A, nb, D = lattice(name)
    d = dorient or D
    nbe = np.zeros((len(nb), d)); nbe[:, :D] = nb       # embed planar bonds if d > D
    U = np.array([RULES[rule](n) for n in nbe])
    B = 2 * np.pi * np.linalg.inv(A).T
    m = 240 if D == 2 else 56
    f = np.stack(np.meshgrid(*[np.arange(m) / m] * D, indexing='ij'), -1).reshape(-1, D)
    K = f @ B
    ev = np.linalg.eigvalsh(Lk(K, nb, U))
    lo = ev[:, 0]
    lam_min = lo.min(); bw = ev.max() - lam_min
    # refine from distinct low grid points
    from scipy.optimize import minimize
    order = np.argsort(lo)[:40]
    fun = lambda k: np.linalg.eigvalsh(Lk(k[None], nb, U))[0][0]
    best = None
    for i in order:
        r = minimize(fun, K[i], method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-14, maxiter=4000))
        if best is None or r.fun < best.fun - 1e-12: best = r
    k0, lam0 = best.x, float(best.fun)
    # near-degenerate minimum set on the grid: fraction of BZ within 1e-3*bandwidth
    frac_near = float(np.mean(lo < lam0 + 1e-3 * bw))
    # branch curvatures a(qhat): lambda_n(k0 + t qhat) = lam0 + a t^2, over many directions
    rng = np.random.default_rng(0)
    dirs = rng.normal(size=(400, D)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    h = 1e-3
    ep = np.linalg.eigvalsh(Lk(k0 + h * dirs, nb, U)); em = np.linalg.eigvalsh(Lk(k0 - h * dirs, nb, U))
    e0 = np.linalg.eigvalsh(Lk(k0[None], nb, U))[0]
    deg = int(np.sum(np.abs(e0 - e0[0]) < 1e-7))
    a = ((ep + em) / 2 - e0[None]) / h ** 2               # (ndir, d) per sorted band
    lin = (ep - em) / (2 * h)
    alow = a[:, :deg]                                      # branches meeting at the minimum
    # value and branch curvatures at k=0 (Gamma)
    g0 = np.linalg.eigvalsh(Lk(np.zeros((1, D)), nb, U))[0]
    epg = np.linalg.eigvalsh(Lk(h * dirs, nb, U))
    ag = (epg - g0[None]) / h ** 2
    z = len(nb)
    return dict(lattice=name, D=D, d_orient=d, rule=rule, z=z,
                gap=lam0, k_min_reduced=[float(x) for x in np.linalg.solve(B.T, k0)],
                degeneracy_at_min=deg, BZ_frac_near_min=frac_near,
                curv_min=float(alow.min()), curv_max=float(alow.max()),
                max_linear_slope=float(np.abs(lin[:, :deg]).max()),
                gamma_values=[float(x) for x in g0],
                gamma_curv_min=float(ag.min()), gamma_curv_max=float(ag.max()),
                c0sq=z / (2 * D))

if __name__ == '__main__':
    rows = []
    cases = [('tri', None), ('tri', 3), ('sq', None), ('sc', None), ('bcc', None), ('fcc', None)]
    for name, dor in cases:
        for rule in RULES:
            r = analyse(name, rule, dor); rows.append(r)
            print(f"{name:3s} d={r['d_orient']} {rule:17s} z={r['z']:2d} gap={r['gap']:8.5f} "
                  f"k*={np.round(r['k_min_reduced'],4)} deg={r['degeneracy_at_min']} "
                  f"nearBZ={r["BZ_frac_near_min"]:.4f} c2@min=[{r['curv_min']:.4f},{r['curv_max']:.4f}] "
                  f"slope={r['max_linear_slope']:.2e} | Gamma={np.round(r['gamma_values'],4)} "
                  f"c2@Gamma=[{r['gamma_curv_min']:.4f},{r['gamma_curv_max']:.4f}] c0^2={r['c0sq']:.3f}", flush=True)
    json.dump(rows, open(os.path.join(HERE, 'lattice_results.json'), 'w'), indent=1)
