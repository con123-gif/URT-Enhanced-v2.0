"""Faithful R1-R3 in any dimension D (here D = 4): candidates at unit distance from ANY D existing points."""
import numpy as np, heapq, math, sys, time, os, itertools
from collections import defaultdict
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 1e-9; RTOL = 1e-7

def seed_simplex(D):
    S = np.zeros((D + 1, D))
    for k in range(1, D + 1):
        prev = S[:k]; c = prev.mean(0); R2 = np.sum((prev[0] - c) ** 2)
        S[k] = c; S[k, k - 1] = math.sqrt(1 - R2)
    return S

def unit_positions(a, Q):
    """a: (D,), Q: (m, D-1, D) other points. Returns positions at unit distance from a and all rows of Q."""
    m, k, D = Q.shape
    V = Q - a                                   # (m, D-1, D)
    G = np.einsum('mid,mjd->mij', V, V)          # Gram (m, D-1, D-1)
    rhs = 0.5 * np.einsum('mid,mid->mi', V, V)
    det = np.linalg.det(G); ok = np.abs(det) > 1e-10
    lam = np.zeros((m, k)); lam[ok] = np.linalg.solve(G[ok], rhs[ok][..., None])[..., 0]
    c0 = a + np.einsum('mi,mid->md', lam, V)
    R2 = ((c0 - a) ** 2).sum(1); ok &= R2 < 1 - 1e-12
    # normal: null vector of V (D-1 rows in D dims) via SVD
    n = np.zeros((m, D))
    if ok.any():
        _, _, vt = np.linalg.svd(V[ok]); n[ok] = vt[:, -1, :]
    h = np.sqrt(np.clip(1 - R2, 0, None))
    X = np.vstack([c0 + h[:, None] * n, c0 - h[:, None] * n]); M = np.concatenate([ok, ok])
    return X[M]

def grow(D, N, verbose=True):
    pts = [p for p in seed_simplex(D)]; seed = pts[0].copy()
    cpos = np.zeros((0, D)); cnrel = np.zeros(0, int); cvalid = np.zeros(0, bool)
    grid = defaultdict(list); heap = []
    def cell(x): return tuple(np.floor(x).astype(int))
    def add(X):
        nonlocal cpos, cnrel, cvalid
        if len(X) == 0: return
        T = cKDTree(np.array(pts)); dmin, _ = T.query(X, k=1); X = X[dmin > 1 - TOL]
        if len(X) == 0: return
        _, first = np.unique(np.round(X, 7), axis=0, return_index=True); X = X[np.sort(first)]
        cnt = np.array([sum(1 for j in T.query_ball_point(x, 1 + RTOL) if abs(np.linalg.norm(pts[j] - x) - 1) < RTOL) for x in X])
        base = len(cpos)
        cpos = np.vstack([cpos, X]); cnrel = np.concatenate([cnrel, cnt]); cvalid = np.concatenate([cvalid, np.ones(len(X), bool)])
        for i, x in enumerate(X):
            grid[cell(x)].append(base + i)
            heapq.heappush(heap, (-int(cnt[i]), round(float(np.linalg.norm(x - seed)), 9), base + i, int(cnt[i])))
    P0 = np.array(pts)
    for comb in itertools.combinations(range(D + 1), D):
        add(unit_positions(P0[comb[0]], P0[list(comb[1:])][None]))
    t0 = time.time()
    offs = list(itertools.product((-1, 0, 1), repeat=D))
    while len(pts) < N:
        while heap:
            negc, dsd, idx, c = heapq.heappop(heap)
            if cvalid[idx] and cnrel[idx] == c: break
        else: break
        p = cpos[idx].copy(); cvalid[idx] = False
        P = np.array(pts); d = np.linalg.norm(P - p, axis=1)
        if d.min() < 1 - TOL: continue
        pts.append(p)
        ci = np.array(cell(p)); near = []
        for off in offs: near += grid.get(tuple(ci + off), [])
        if near:
            near = np.array(near); near = near[cvalid[near]]
            if len(near):
                dd = np.linalg.norm(cpos[near] - p, axis=1); cvalid[near[dd < 1 - TOL]] = False
                for j in near[np.abs(dd - 1) < RTOL]:
                    cnrel[j] += 1; heapq.heappush(heap, (-int(cnrel[j]), round(float(np.linalg.norm(cpos[j] - seed)), 9), int(j), int(cnrel[j])))
        P = np.array(pts); new = len(P) - 1
        nb = np.where((np.linalg.norm(P - p, axis=1) <= 2 + 1e-9) & (np.arange(len(P)) != new))[0]
        if len(nb) >= D - 1:
            Qn = P[nb]; Dm = np.linalg.norm(Qn[:, None] - Qn[None], axis=2) <= 2 + 1e-9
            combos = [c for c in itertools.combinations(range(len(nb)), D - 1) if all(Dm[i, j] for i, j in itertools.combinations(c, 2))]
            if combos:
                C = np.array(combos)
                for s in range(0, len(C), 20000):
                    add(unit_positions(p, Qn[C[s:s + 20000]]))
        if verbose and len(pts) % 250 == 0:
            print(f"  N={len(pts)} candidates={len(cpos)} {time.time()-t0:.0f}s", flush=True)
    P = np.array(pts)
    T = cKDTree(P); pr = T.query_pairs(1 + RTOL, output_type='ndarray')
    dd = np.linalg.norm(P[pr[:, 0]] - P[pr[:, 1]], axis=1); E = pr[np.abs(dd - 1) < RTOL]
    return P, E

if __name__ == '__main__':
    D, N = int(sys.argv[1]), int(sys.argv[2]); t = time.time()
    P, E = grow(D, N)
    np.savez(os.path.join(HERE, f'faithful_D{D}_N{N}.npz'), P=P, E=E)
    print(f"D={D} N={len(P)} E={len(E)} (tree count {D*len(P) - D*(D+1)//2}) mean degree {2*len(E)/len(P):.4f} [{time.time()-t:.0f}s]")
