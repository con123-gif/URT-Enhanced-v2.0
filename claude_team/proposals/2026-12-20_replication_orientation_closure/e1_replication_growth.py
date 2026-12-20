"""E1 / Test A: does replication under a dimensional constraint force frustration?

Rule (the only premises, stated so they can be attacked):
  R1  A copy keeps its origin's relation: it sits at the unit separation from the
      point it replicates from. The first copy fixes the unit; nothing else is a scale.
  R2  Existing relations constrain new ones: no copy may sit closer than the unit to
      any existing point (a closer copy would carry a stronger relation than the one
      replicated).
  R3  A copy is placed where it preserves the most relations at once (most points at
      exactly the unit). Ties: nearest the seed, then lowest candidate index.

Candidate placements are the apexes completing D mutually related points into a
simplex (the placements that keep D relations simultaneously). Nothing imposes equal
separation globally: it is only asked whether the relational cycles close.

A blocked completion is either a CLOSURE (the apex lands exactly on an existing point:
the relational cycle closes) or a NEAR MISS (an existing point sits strictly between
0 and the unit: the cycle cannot close in D dimensions). Frustration = near misses.
Same rule, same code, every D. No parameters besides D and the number of copies.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import itertools, math, sys, json
import numpy as np

TOL = 1e-9

def apexes(face):
    """Both points at unit distance from all D points of a unit (D-1)-simplex in R^D."""
    D = face.shape[1]
    c = face.mean(axis=0)
    A = face[1:] - face[0]                     # (D-1, D)
    # normal = null space of A
    u, s, vt = np.linalg.svd(A)
    n = vt[-1]
    R2 = np.sum((face[0] - c) ** 2)
    h = math.sqrt(max(0.0, 1.0 - R2))
    return c + h * n, c - h * n

def sphere_samples(dim, n):
    """Deterministic near-uniform points on S^dim (dim>=1) embedded in R^(dim+1)."""
    if dim == 1:
        t = 2 * np.pi * np.arange(n) / n
        return np.stack([np.cos(t), np.sin(t)], 1)
    # golden-ratio (Kronecker) lattice mapped through Gaussian-free normalisation
    m = dim + 1
    alphas = np.array([math.sqrt(p) % 1 for p in [2, 3, 5, 7, 11, 13, 17][:m]])
    u = (np.arange(1, n + 1)[:, None] * alphas[None, :]) % 1.0
    from scipy.special import ndtri
    g = ndtri(np.clip(u, 1e-12, 1 - 1e-12))
    return g / np.linalg.norm(g, axis=1, keepdims=True)

def fallback(pts, adj, D, nsamp=4000):
    """Positions keeping k<D relations: locus is a (D-k)-sphere; sample it, keep the best."""
    P = np.array(pts)
    for k in range(D - 1, 0, -1):
        best = None
        for i in range(len(pts)):
            nbrs = sorted(adj[i])
            for combo in itertools.combinations(nbrs, k - 1):
                cl = (i,) + combo
                if not all(b in adj[a] for a, b in itertools.combinations(cl, 2)):
                    continue
                face = P[list(cl)]
                c = face.mean(0)
                R2 = np.sum((face[0] - c) ** 2)
                h = math.sqrt(max(0, 1 - R2))
                if k > 1:
                    A = face[1:] - face[0]
                    _, _, vt = np.linalg.svd(A)
                    basis = vt[k - 1:]                    # orthogonal complement, D-k+1 dims
                else:
                    basis = np.eye(D)
                S = sphere_samples(basis.shape[0] - 1, nsamp if basis.shape[0] > 2 else 720)
                cand = c + h * S @ basis
                d = np.linalg.norm(cand[:, None, :] - P[None], axis=2)
                ok = d.min(1) > 1 - TOL
                if not ok.any():
                    continue
                cnt = np.sum(np.abs(d - 1) < 1e-6, 1)
                cnt = np.where(ok, cnt, -1)
                j = int(np.argmax(cnt - 1e-6 * np.linalg.norm(cand, axis=1)))
                key = (cnt[j], -np.linalg.norm(cand[j]))
                if best is None or key > best[0]:
                    best = (key, cand[j])
        if best is not None:
            return best[1]
    return None

def grow(D, Ncopies):
    pts = [np.zeros(D)]
    # build the first simplex by R1-R3 from the seed deterministically
    adj = {0: set()}
    cliques = []                                # tuples of D mutually-related point ids
    # seed simplex: points 0..D with unit edges (forced by R3 with no prior choice)
    simplex = np.zeros((D + 1, D))
    for k in range(1, D + 1):
        # place point k at unit distance from 0..k-1, in the k-th axis direction
        prev = simplex[:k]
        c = prev.mean(axis=0)
        R2 = np.sum((prev[0] - c) ** 2)
        simplex[k] = c
        simplex[k, k - 1] = math.sqrt(1 - R2)
    pts = [simplex[i] for i in range(D + 1)]
    adj = {i: set(j for j in range(D + 1) if j != i) for i in range(D + 1)}
    cliques = list(itertools.combinations(range(D + 1), D))

    cand_pos, cand_min, cand_cnt = [], [], []
    def add_candidates(cl):
        face = np.array([pts[i] for i in cl])
        for a in apexes(face):
            P = np.array(pts)
            d = np.linalg.norm(P - a, axis=1)
            cand_pos.append(a)
            cand_min.append(d.min())
            cand_cnt.append(int(np.sum(np.abs(d - 1) < TOL)))
    for cl in cliques:
        add_candidates(cl)

    closures = near_misses = 0
    stalls = []
    fb_idx = []
    placed = D + 1
    while placed < Ncopies:
        cm = np.array(cand_min); cc = np.array(cand_cnt); cp = np.array(cand_pos)
        valid = cm > 1 - TOL
        if not valid.any():
            # R3 fallback: no placement keeps D relations; keep as many as geometry allows.
            p = fallback(pts, adj, D)
            if p is None:
                break
            stalls.append(len(pts))
            dd = np.linalg.norm(np.array(pts) - p, axis=1)
            fb_idx.append(len(cand_pos))
            cand_pos.append(p); cand_min.append(dd.min())
            cand_cnt.append(int(np.sum(np.abs(dd - 1) < 1e-6)))
            continue
        score = np.where(valid, cc, -1)
        best = score.max()
        idx = np.where(score == best)[0]
        r = np.linalg.norm(cp[idx], axis=1)
        k = idx[np.lexsort((idx, np.round(r, 9)))[0]]
        p = cp[k].copy()
        P = np.array(pts)
        d = np.linalg.norm(P - p, axis=1)
        contacts = set(np.where(np.abs(d - 1) < TOL)[0].tolist())
        new = len(pts)
        pts.append(p)
        adj[new] = set(contacts)
        for j in contacts:
            adj[j].add(new)
        # update candidate distance info against the new point
        if cand_pos:
            dn = np.linalg.norm(np.array(cand_pos) - p, axis=1)
            cand_min = list(np.minimum(np.array(cand_min), dn))
            cand_cnt = list(np.array(cand_cnt) + (np.abs(dn - 1) < TOL))
        # new cliques: new point + (D-1) mutually adjacent contacts
        for combo in itertools.combinations(sorted(contacts), D - 1):
            if all(b in adj[a] for a, b in itertools.combinations(combo, 2)):
                add_candidates(tuple(combo) + (new,))
        placed += 1

    # final census of all blocked completions
    cm = np.array(cand_min)
    keep = np.ones(len(cm), bool); keep[fb_idx] = False
    cm = cm[keep]
    closures = int(np.sum(cm < TOL))
    near = (cm > TOL) & (cm < 1 - TOL)
    near_misses = int(np.sum(near))
    P = np.array(pts)
    deg = np.array([len(adj[i]) for i in range(len(pts))])
    return dict(D=D, N=len(pts), closures=closures, stalls=len(stalls), near_misses=near_misses,
                near_miss_min=float(cm[near].min()) if near_misses else None,
                near_miss_max=float(cm[near].max()) if near_misses else None,
                frustration_fraction=near_misses / max(1, closures + near_misses),
                mean_degree=float(deg.mean()), max_degree=int(deg.max()),
                points=P, adj=adj)

def deficit_table(Dmax=8):
    rows = []
    for D in range(2, Dmax + 1):
        theta = math.acos(1.0 / D)          # dihedral angle of the regular D-simplex
        n = 2 * math.pi / theta
        lo, hi = math.floor(n), math.ceil(n)
        rows.append(dict(D=D, dihedral_deg=math.degrees(theta), fit=n,
                         gap_deg=360 - lo * math.degrees(theta),
                         overshoot_deg=hi * math.degrees(theta) - 360))
    return rows

if __name__ == "__main__":
    out = {}
    print("DERIVED: dihedral closure around a (D-2)-face, regular unit simplices")
    for r in deficit_table():
        print(f"  D={r['D']}: dihedral={r['dihedral_deg']:.4f} deg, 360/dihedral={r['fit']:.6f}, "
              f"gap with floor={r['gap_deg']:.4f} deg, overshoot with ceil={r['overshoot_deg']:.4f} deg")
    print("EXECUTED: replication growth, same rule in every D")
    sizes = {2: 400, 3: 400, 4: 200, 5: 120}
    for D, N in sizes.items():
        g = grow(D, N)
        np.save(os.path.join(HERE, f"cluster_D{D}.npy"), g["points"])
        with open(os.path.join(HERE, f"cluster_D{D}_adj.json"), "w") as f:
            json.dump({str(k): sorted(int(x) for x in v) for k, v in g["adj"].items()}, f)
        print(f"  D={D} N={g['N']}: closures={g['closures']} near-misses={g['near_misses']} "
              f"frustration={g['frustration_fraction']:.4f} near-miss dist range="
              f"[{g['near_miss_min']}, {g['near_miss_max']}] mean degree={g['mean_degree']:.3f} "
              f"max degree={g['max_degree']} fallback placements={g['stalls']}")
