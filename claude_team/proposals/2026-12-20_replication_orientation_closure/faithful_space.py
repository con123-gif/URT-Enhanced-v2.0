"""Is the faithful-rule relation graph a 3D space? Same measures as for the restricted (e1) clusters:
heat-kernel spectral dimension, lowest Laplacian eigenvalue vs N, chemical vs Euclidean distance, and the
exact first and second moments of windowed plane waves (sharp wave = small width)."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, scipy.sparse.csgraph as cg, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from copy_rules_cluster import cluster as restricted_cluster

def load(kind, N):
    if kind == 'faithful':
        z = np.load(os.path.join(HERE, f'faithful_D3_N{N}.npz')); return z['P'], z['E']
    return restricted_cluster(3, N)

def lap(P, E):
    N = len(P); A = sp.coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(N, N)); A = (A + A.T).tocsr()
    return (sp.diags(np.asarray(A.sum(1)).ravel()) - A).tocsr(), A

def ds_heat(w, N, t1, t2):
    t = np.geomspace(t1, t2, 25); Z = np.array([np.exp(-w * s).sum() / N for s in t]) - 1.0 / N
    return -2 * np.polyfit(np.log(t), np.log(Z), 1)[0]

for kind in ('restricted', 'faithful'):
    for N in (2000, 4000):
        P, E = load(kind, N); L, A = lap(P, E)
        w = np.linalg.eigvalsh(L.toarray())
        c = P.mean(0); r = np.linalg.norm(P - c, axis=1); R = r.max()
        i0 = int(np.argmin(r)); ell = cg.shortest_path(A, unweighted=True, indices=i0)
        Xi = np.linalg.norm(P - P[i0], axis=1)
        lr = [float(np.mean(ell[(Xi >= b - 0.5) & (Xi < b + 0.5)])) for b in range(2, int(0.7 * R))]
        # windowed plane waves, exact moments
        X = P - c; sig = 0.3 * R; win = np.exp(-(X ** 2).sum(1) / (2 * sig ** 2))
        dirs = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float) / np.sqrt(3)
        mom = []
        for q in (0.0, 0.6, 1.2):
            m1 = m2 = 0
            for u in dirs:
                v = win * np.exp(1j * q * (X @ u)); v /= np.linalg.norm(v)
                Lv = L @ v; m1 += np.real(np.vdot(v, Lv)) / 4; m2 += np.real(np.vdot(Lv, Lv)) / 4
            mom.append((q, m1, np.sqrt(max(m2 - m1 ** 2, 0))))
        print(f"{kind:10s} N={N}: lambda1={w[1]:.5f}  ds(t2-20)={ds_heat(w, N, 2, 20):.3f}  ds(t5-50)={ds_heat(w, N, 5, 50):.3f}  "
              f"chem/euclid at r=2..: {np.round(np.array(lr)/np.arange(2, 2+len(lr)), 2)[:6]}", flush=True)
        print("            plane waves (q, centroid, rms width): " + ", ".join(f"({q:.1f}, {m:.3f}, {s:.3f})" for q, m, s in mom), flush=True)
