"""R1-R3 implemented without the extra restriction used in e1_replication_growth.py.
R1: a copy sits at the unit separation from what it copies.  R2: nothing closer than the unit.
R3: placed where it keeps the most relations (points at exactly the unit); ties nearest the seed, then lowest index.
e1 only considered apexes over D points that were ALREADY mutually related (simplex completion). R3 itself does not
ask for that: a position at unit distance from any D points keeps D relations. Here every such position is a
candidate. Same seed simplex, same tolerances, same tie-breaks."""
import numpy as np, heapq, math, sys, time, json, os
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

def positions_3d(a, B, C):
    """unit-distance positions from a (3,), B (m,3), C (m,3): returns (2m,3) and mask"""
    u = B - a; v = C - a; w = np.cross(u, v); w2 = (w * w).sum(1)
    ok = w2 > 1e-12
    uu = (u * u).sum(1); vv = (v * v).sum(1)
    c0 = a + (uu[:, None] * np.cross(v, w) + vv[:, None] * np.cross(w, u)) / (2 * np.where(ok, w2, 1)[:, None])
    R2 = ((c0 - a) ** 2).sum(1)
    ok &= R2 < 1 - 1e-12
    h = np.sqrt(np.clip(1 - R2, 0, None)); n = w / np.sqrt(np.where(ok, w2, 1))[:, None]
    X = np.vstack([c0 + h[:, None] * n, c0 - h[:, None] * n]); M = np.concatenate([ok, ok])
    return X, M

def positions_2d(a, B):
    d = B - a; L2 = (d * d).sum(1); ok = (L2 < 4 - 1e-12) & (L2 > 1e-12)
    mid = a + d / 2; h = np.sqrt(np.clip(1 - L2 / 4, 0, None)); perp = np.stack([-d[:, 1], d[:, 0]], 1) / np.sqrt(np.where(ok, L2, 1))[:, None]
    X = np.vstack([mid + h[:, None] * perp, mid - h[:, None] * perp]); M = np.concatenate([ok, ok])
    return X, M

def grow(D, N, verbose=False):
    pts = [p for p in seed_simplex(D)]
    seed = pts[0].copy()
    cpos = np.zeros((0, D)); cnrel = np.zeros(0, int); cvalid = np.zeros(0, bool)
    grid = defaultdict(list); heap = []
    def cell(x): return tuple(np.floor(x).astype(int))
    def add_candidates(X):
        nonlocal cpos, cnrel, cvalid
        if len(X) == 0: return
        T = cKDTree(np.array(pts))
        dmin, _ = T.query(X, k=1)
        keep = dmin > 1 - TOL
        X = X[keep]
        if len(X) == 0: return
        # dedupe against each other (same position from different tuples)
        key = np.round(X, 7)
        _, first = np.unique(key, axis=0, return_index=True)
        X = X[np.sort(first)]
        cnt = np.array([sum(1 for j in T.query_ball_point(x, 1 + RTOL) if abs(np.linalg.norm(pts[j] - x) - 1) < RTOL) for x in X])
        base = len(cpos)
        cpos = np.vstack([cpos, X]); cnrel = np.concatenate([cnrel, cnt]); cvalid = np.concatenate([cvalid, np.ones(len(X), bool)])
        for i, x in enumerate(X):
            idx = base + i; grid[cell(x)].append(idx)
            heapq.heappush(heap, (-int(cnt[i]), round(float(np.linalg.norm(x - seed)), 9), idx, int(cnt[i])))
    # initial candidates from every D-subset of the seed simplex (all within reach)
    P0 = np.array(pts)
    import itertools
    X0 = []
    for comb in itertools.combinations(range(D + 1), D):
        if D == 3:
            X, M = positions_3d(P0[comb[0]], P0[[comb[1]]], P0[[comb[2]]]); X0.append(X[M])
        else:
            X, M = positions_2d(P0[comb[0]], P0[[comb[1]]]); X0.append(X[M])
    add_candidates(np.vstack(X0))
    rel = {i: set(j for j in range(D + 1) if j != i) for i in range(D + 1)}
    t0 = time.time()
    while len(pts) < N:
        while heap:
            negc, dsd, idx, c = heapq.heappop(heap)
            if cvalid[idx] and cnrel[idx] == c: break
        else:
            break
        p = cpos[idx].copy(); cvalid[idx] = False
        P = np.array(pts)
        d = np.linalg.norm(P - p, axis=1)
        if d.min() < 1 - TOL:            # stale (should not happen)
            continue
        contacts = np.where(np.abs(d - 1) < RTOL)[0]
        new = len(pts); pts.append(p); rel[new] = set(contacts.tolist())
        for j in contacts: rel[j].add(new)
        # update candidates near p
        ci = cell(p); near = []
        for off in itertools.product((-1, 0, 1), repeat=D):
            near += grid.get(tuple(np.array(ci) + off), [])
        if near:
            near = np.array(near); near = near[cvalid[near]]
            if len(near):
                dd = np.linalg.norm(cpos[near] - p, axis=1)
                cvalid[near[dd < 1 - TOL]] = False
                inc = near[np.abs(dd - 1) < RTOL]
                for j in inc:
                    cnrel[j] += 1
                    heapq.heappush(heap, (-int(cnrel[j]), round(float(np.linalg.norm(cpos[j] - seed)), 9), int(j), int(cnrel[j])))
        # new candidates: p with any D-1 other points (not necessarily related)
        P = np.array(pts)
        nb = np.where((np.linalg.norm(P - p, axis=1) <= 2 + 1e-9) & (np.arange(len(P)) != new))[0]
        if D == 3 and len(nb) >= 2:
            ii, jj = np.triu_indices(len(nb), 1)
            qa, qb = P[nb[ii]], P[nb[jj]]
            close = np.linalg.norm(qa - qb, axis=1) <= 2 + 1e-9
            X, M = positions_3d(p, qa[close], qb[close]); add_candidates(X[M])
        elif D == 2 and len(nb) >= 1:
            X, M = positions_2d(p, P[nb]); add_candidates(X[M])
        if verbose and len(pts) % 500 == 0:
            print(f"  N={len(pts)}  candidates stored={len(cpos)}  {time.time()-t0:.0f}s", flush=True)
    P = np.array(pts)
    E = np.array(sorted((i, j) for i in rel for j in rel[i] if i < j))
    return P, E

if __name__ == '__main__':
    D, N = int(sys.argv[1]), int(sys.argv[2])
    t = time.time()
    P, E = grow(D, N, verbose=True)
    np.savez(os.path.join(HERE, f'faithful_D{D}_N{N}.npz'), P=P, E=E)
    deg = np.bincount(E.ravel(), minlength=len(P))
    c = P.mean(0); r = np.linalg.norm(P - c, axis=1); R = r.max(); core = r < 0.5 * R
    vol = (4 / 3) * np.pi * (0.5 * R) ** 3 if D == 3 else np.pi * (0.5 * R) ** 2
    dens = core.sum() / vol
    pf = dens * (np.pi / 6 if D == 3 else np.pi / 4)
    print(f"D={D} N={len(P)}: E={len(E)}  (tree count D*N - D(D+1)/2 = {D*len(P) - D*(D+1)//2})  mean degree {deg.mean():.4f}, "
          f"core mean degree {deg[core].mean():.4f}, core packing fraction {pf:.4f}  [{time.time()-t:.0f}s]")
