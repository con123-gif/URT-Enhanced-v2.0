"""Run the unchanged replication rule (R1-R3 of e1_replication_growth.py) on a 3-sphere of
radius rho instead of flat space: copies at unit (chord) separation, none closer, place where
the most relations are kept, ties nearest the seed. Question: for which rho do relational
cycles close (extra relations beyond the 3 each copy brings: E > 3N-6)?"""
import numpy as np, itertools, math, sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 1e-7

def apexes(F, rho):
    b = np.full(3, rho ** 2 - 0.5)
    x0 = F.T @ np.linalg.solve(F @ F.T, b)
    _, _, vt = np.linalg.svd(F); u = vt[-1]
    s = rho ** 2 - x0 @ x0
    if s < -1e-12: return []
    t = math.sqrt(max(s, 0.0))
    return [x0 + t * u, x0 - t * u]

def grow(rho, Nmax=3000):
    rt = math.sqrt(3 / 8); h = math.sqrt(rho ** 2 - rt ** 2)
    tet = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(8)   # unit edge
    pts = [np.append(v, h) for v in tet]
    adj = {i: set(range(4)) - {i} for i in range(4)}
    cp, cm, cc = [], [], []
    def add(cl):
        F = np.array([pts[i] for i in cl])
        for a in apexes(F, rho):
            d = np.linalg.norm(np.array(pts) - a, axis=1)
            cp.append(a); cm.append(d.min()); cc.append(int(np.sum(np.abs(d - 1) < TOL)))
    for cl in itertools.combinations(range(4), 3): add(cl)
    seed = pts[0]
    while len(pts) < Nmax:
        m = np.array(cm); c = np.array(cc); P = np.array(cp)
        valid = m > 1 - TOL
        if not valid.any(): break
        score = np.where(valid, c, -1); best = score.max()
        idx = np.where(score == best)[0]
        r = np.linalg.norm(P[idx] - seed, axis=1)
        k = idx[np.lexsort((idx, np.round(r, 9)))[0]]
        p = P[k].copy()
        d = np.linalg.norm(np.array(pts) - p, axis=1)
        contacts = set(np.where(np.abs(d - 1) < TOL)[0].tolist())
        new = len(pts); pts.append(p); adj[new] = set(contacts)
        for j in contacts: adj[j].add(new)
        dn = np.linalg.norm(P - p, axis=1)
        cm = list(np.minimum(m, dn)); cc = list(c + (np.abs(dn - 1) < TOL))
        for combo in itertools.combinations(sorted(contacts), 2):
            if combo[1] in adj[combo[0]]: add(combo + (new,))
    N = len(pts); E = sum(len(v) for v in adj.values()) // 2
    deg = np.array([len(adj[i]) for i in range(N)])
    return dict(rho=rho, N=N, E=E, extra_relations=E - (3 * N - 6), mean_degree=float(deg.mean()),
                min_degree=int(deg.min()), max_degree=int(deg.max()), stopped=N < Nmax)

if __name__ == '__main__':
    phi = (1 + 5 ** 0.5) / 2
    radii = [math.sqrt(2 / 5), 0.65, 1 / math.sqrt(2), 0.75, 0.9, 1.0, 1.2, 1.4, 1.55, 1.60, 1.615, phi, 1.62, 1.65, 1.7, 2.0, 2.5]
    out = []
    for rho in radii:
        r = grow(rho, Nmax=1500); out.append(r)
        print(f"rho={rho:.6f}: N={r['N']:5d} E={r['E']:6d} extra relations (E-(3N-6))={r['extra_relations']:5d} "
              f"<z>={r['mean_degree']:.3f} z in [{r['min_degree']},{r['max_degree']}] {'CLOSED (no room left)' if r['stopped'] else 'still growing at cap'}", flush=True)
    json.dump(out, open(os.path.join(HERE, 'sphere_closure.json'), 'w'), indent=1)
