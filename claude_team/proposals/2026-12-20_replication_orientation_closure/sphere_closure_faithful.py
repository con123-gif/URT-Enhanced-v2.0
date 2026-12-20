"""The 3-sphere test again, with R3 as stated: candidates at unit chord distance from ANY 3 existing points
(sphere_closure.py only used triples that were already mutually related)."""
import numpy as np, itertools, math, sys, json, os, heapq
HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 1e-7

def apexes_many(p, Q, R, rho):
    """positions x on S^3(rho) with |x-p| = |x-q| = |x-r| = 1 for rows q of Q, r of R"""
    F = np.stack([np.repeat(p[None], len(Q), 0), Q, R], 1)            # (m,3,4)
    b = np.full(3, rho ** 2 - 0.5)
    G = np.einsum('mid,mjd->mij', F, F); det = np.linalg.det(G); ok = np.abs(det) > 1e-12
    lam = np.zeros((len(F), 3)); lam[ok] = np.linalg.solve(G[ok], np.repeat(b[None], ok.sum(), 0)[..., None])[..., 0]
    x0 = np.einsum('mi,mid->md', lam, F)
    s = rho ** 2 - (x0 ** 2).sum(1); ok &= s > -1e-12
    n = np.zeros_like(x0)
    if ok.any():
        _, _, vt = np.linalg.svd(F[ok]); n[ok] = vt[:, -1, :]
    t = np.sqrt(np.clip(s, 0, None))
    X = np.vstack([x0 + t[:, None] * n, x0 - t[:, None] * n]); M = np.concatenate([ok, ok])
    return X[M]

def grow(rho, Nmax=1500):
    rt = math.sqrt(3 / 8); h = math.sqrt(rho ** 2 - rt ** 2)
    tet = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(8)
    pts = [np.append(v, h) for v in tet]; seed = pts[0]
    cand = []; cnt = []; valid = []; heap = []
    def add(X):
        if len(X) == 0: return
        P = np.array(pts); d = np.linalg.norm(X[:, None] - P[None], axis=2)
        keep = d.min(1) > 1 - TOL; X = X[keep]; d = d[keep]
        for x, row in zip(X, d):
            if any(np.abs(c - x).max() < 1e-7 for c in cand[-2000:]):
                continue
            k = int(np.sum(np.abs(row - 1) < TOL)); idx = len(cand)
            cand.append(x); cnt.append(k); valid.append(True)
            heapq.heappush(heap, (-k, round(float(np.linalg.norm(x - seed)), 9), idx, k))
    for comb in itertools.combinations(range(4), 3):
        add(apexes_many(pts[comb[0]], np.array([pts[comb[1]]]), np.array([pts[comb[2]]]), rho))
    while len(pts) < Nmax:
        while heap:
            nk, dd, idx, k = heapq.heappop(heap)
            if valid[idx] and cnt[idx] == k: break
        else: break
        p = cand[idx].copy(); valid[idx] = False
        P = np.array(pts)
        if np.linalg.norm(P - p, axis=1).min() < 1 - TOL: continue
        pts.append(p)
        C = np.array(cand); dc = np.linalg.norm(C - p, axis=1)
        for j in np.where((dc < 1 - TOL) & np.array(valid))[0]: valid[j] = False
        for j in np.where((np.abs(dc - 1) < TOL) & np.array(valid))[0]:
            cnt[j] += 1; heapq.heappush(heap, (-cnt[j], round(float(np.linalg.norm(cand[j] - seed)), 9), int(j), cnt[j]))
        P = np.array(pts); nb = np.where((np.linalg.norm(P - p, axis=1) <= 2 + 1e-9) & (np.arange(len(P)) != len(P) - 1))[0]
        if len(nb) >= 2:
            ii, jj = np.triu_indices(len(nb), 1); qa, qb = P[nb[ii]], P[nb[jj]]
            close = np.linalg.norm(qa - qb, axis=1) <= 2 + 1e-9
            add(apexes_many(p, qa[close], qb[close], rho))
    P = np.array(pts); N = len(P)
    d = np.linalg.norm(P[:, None] - P[None], axis=2); A = (np.abs(d - 1) < TOL) & ~np.eye(N, dtype=bool)
    E = int(A.sum() // 2); deg = A.sum(1)
    return dict(rho=rho, N=N, E=E, extra_relations=E - (3 * N - 6), min_degree=int(deg.min()), max_degree=int(deg.max()),
                stopped=N < Nmax)

if __name__ == '__main__':
    phi = (1 + 5 ** 0.5) / 2
    out = []
    for rho in (math.sqrt(2 / 5), 1 / math.sqrt(2), 1.0, 1.4, 1.60, phi, 1.62, 1.65, 2.0):
        r = grow(rho); out.append(r)
        print(f"rho={rho:.6f}: N={r['N']:4d} E={r['E']:5d} extra relations={r['extra_relations']:4d} degree {r['min_degree']}..{r['max_degree']} "
              f"{'closed (no room left)' if r['stopped'] else 'cap'}", flush=True)
    json.dump(out, open(os.path.join(HERE, 'sphere_closure_faithful.json'), 'w'), indent=1)
