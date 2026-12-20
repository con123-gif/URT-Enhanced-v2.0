"""Orientation inheritance on the replication clusters themselves (grown by the unchanged
rule in cathedral_tests/e1_replication_growth.py). Same four canonical copy rules.
Stage 1: lowest modes (where they live), bulk gap from the core local density of states."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, os, json, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
TESTS = os.environ.get('CATHEDRAL_TESTS', HERE if os.path.exists(os.path.join(HERE, 'e1_replication_growth.py')) else os.path.join(HERE, '..', 'cathedral_tests'))
sys.path.insert(0, TESTS)
import e1_replication_growth as g

RULES = ['translate I', 'point-reflect -I', 'mirror I-2nn', 'screw 2nn-I']

def cluster(D, N):
    f = os.path.join(HERE, f'cl_D{D}_N{N}.npz')
    if os.path.exists(f):
        z = np.load(f); return z['P'], z['E']
    res = g.grow(D, N)
    P = res['points']
    E = np.array(sorted((i, j) for i in res['adj'] for j in res['adj'][i] if i < j))
    np.savez(f, P=P, E=E, frustration=res['frustration_fraction'])
    return P, E

def conn_lap(P, E, rule, d=None):
    N, D = P.shape; d = d or D
    n = P[E[:, 1]] - P[E[:, 0]]; n /= np.linalg.norm(n, axis=1, keepdims=True)
    if d > D: n = np.hstack([n, np.zeros((len(n), d - D))])
    I = np.eye(d)[None]
    nn = np.einsum('ei,ej->eij', n, n)
    U = {'translate I': np.repeat(I, len(E), 0), 'point-reflect -I': -np.repeat(I, len(E), 0),
         'mirror I-2nn': I - 2 * nn, 'screw 2nn-I': 2 * nn - I}[rule]
    deg = np.bincount(E.ravel(), minlength=N)
    p, q = np.meshgrid(np.arange(d), np.arange(d), indexing='ij')
    r = (d * E[:, 0, None, None] + p[None]).ravel(); c = (d * E[:, 1, None, None] + q[None]).ravel()
    v = -U.ravel()
    rows = np.concatenate([r, c, np.arange(N * d)]); cols = np.concatenate([c, r, np.arange(N * d)])
    vals = np.concatenate([v, v, np.repeat(deg, d).astype(float)])
    return sp.csr_matrix((vals, (rows, cols)), shape=(N * d, N * d)), deg

def kpm_moments(L, V, M, lmax):
    """Chebyshev moments mu_n = <v|T_n(Lt)|v> (summed over columns), Lt = (L - a)/a, a = lmax/2."""
    a = lmax / 2 * 1.01
    A = lambda X: (L @ X - a * X) / a
    a0 = V; a1 = A(V)
    mu = np.zeros(M)
    mu[0] = np.sum(a0 * a0); mu[1] = np.sum(a1 * a0)
    for n in range(1, M // 2):
        a2 = 2 * A(a1) - a0
        mu[2 * n] = 2 * np.sum(a1 * a1) - mu[0]
        if 2 * n + 1 < M: mu[2 * n + 1] = 2 * np.sum(a2 * a1) - mu[1]
        a0, a1 = a1, a2
    return mu, a

def kpm_density(mu, a, lam):
    M = len(mu); n = np.arange(M)
    gJ = ((M - n + 1) * np.cos(np.pi * n / (M + 1)) + np.sin(np.pi * n / (M + 1)) / np.tan(np.pi / (M + 1))) / (M + 1)
    x = (lam - a) / a
    T = np.cos(np.outer(np.arccos(np.clip(x, -1, 1)), n))
    rho = (gJ[0] * mu[0] + 2 * T[:, 1:] @ (gJ[1:] * mu[1:])) / (np.pi * np.sqrt(1 - x ** 2))
    return rho / a

def stage1(D, N, d=None, M=2048, nrand=12, seed=1):
    P, E = cluster(D, N); d = d or D
    c = P.mean(0); r = np.linalg.norm(P - c, axis=1); R = r.max()
    core = r < 0.5 * R
    out = dict(D=D, N=N, d_orient=d, R=float(R), core_sites=int(core.sum()))
    deg = np.bincount(E.ravel(), minlength=N)
    out['mean_degree_core'] = float(deg[core].mean())
    rng = np.random.default_rng(seed)
    for rule in RULES:
        L, _ = conn_lap(P, E, rule, d)
        lmax = float(abs(L).sum(1).max())
        # lowest modes
        k = 8
        try:
            w, X = sla.eigsh(L, k=k, sigma=-0.05, which='LM', ncv=48, tol=1e-9, maxiter=20000)
        except sla.ArpackNoConvergence as ex:
            w, X = ex.eigenvalues, ex.eigenvectors; k = len(w)
        o = np.argsort(w); w, X = w[o], X[:, o]
        site_w = (X.reshape(N, d, k) ** 2).sum(1)
        pr = 1 / (N * (site_w ** 2).sum(0))
        outer = site_w[r > 0.75 * R].sum(0); corew = site_w[core].sum(0)
        # bulk: core-LDOS by stochastic KPM (random +-1 on core sites, all components)
        V = np.zeros((N * d, nrand)); idx = np.repeat(np.where(core)[0] * d, d) + np.tile(np.arange(d), core.sum())
        V[idx] = rng.choice([-1.0, 1.0], size=(len(idx), nrand))
        V /= np.sqrt((V ** 2).sum())
        mu, a = kpm_moments(L, V, M, lmax)
        xg = np.linspace(-1, 1, 12002)[1:-1]; lam = a * (1 + xg)
        rho = kpm_density(mu, a, lam)
        cum = np.cumsum(rho) * (lam[1] - lam[0])
        e1 = float(lam[np.searchsorted(cum, 1e-3)]); e2 = float(lam[np.searchsorted(cum, 1e-2)])
        out[rule] = dict(lowest=[float(x) for x in w], PR=[float(x) for x in pr],
                         outer_weight=[float(x) for x in outer], core_weight=[float(x) for x in corew],
                         core_ldos_edge_0p1pct=e1, core_ldos_edge_1pct=e2, lmax=lmax)
        print(f"D={D} d={d} N={N} {rule:17s} lowest={np.round(w[:4],4)} PR={np.round(pr[:4],4)} "
              f"outer={np.round(outer[:4],2)} core={np.round(corew[:4],3)} | core-LDOS 0.1%={e1:.3f} 1%={e2:.3f}", flush=True)
    return out

if __name__ == '__main__':
    allres = []
    cases = {'2': [(2, (1000, 4000), None)], '2x3': [(2, (4000,), 3)], '3': [(3, (1000, 2000, 4000, 8000), None)]}
    tag = sys.argv[1] if len(sys.argv) > 1 else '3'
    for D, Ns, d in cases[tag]:
        for N in Ns:
            t = time.time(); allres.append(stage1(D, N, d)); print(f"  [{time.time()-t:.0f}s]", flush=True)
    json.dump(allres, open(os.path.join(HERE, f'cluster_stage1_{tag}.json'), 'w'), indent=1)
