"""Is the relation graph of the 3D replication cluster three-dimensional?
Measures, on the graph alone: chemical (relation-count) distance vs Euclidean distance,
sites within chemical distance l, spectral dimension from the Laplacian, and how many
geometric near-neighbours are NOT related (relation requires exact unit separation)."""
import numpy as np, scipy.sparse as sp, scipy.sparse.csgraph as cg, scipy.sparse.linalg as sla, sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from copy_rules_cluster import cluster, conn_lap, kpm_moments, kpm_density
from scipy.spatial import cKDTree

def measure(D, N):
    P, E = cluster(D, N)
    c = P.mean(0); X = P - c; r = np.linalg.norm(X, axis=1); R = r.max()
    G = np.linalg.eigvalsh(np.cov(X.T)) ** 0.5
    A = sp.coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(N, N)); A = (A + A.T).tocsr()
    deg = np.asarray(A.sum(1)).ravel()
    i0 = int(np.argmin(r))
    ell = cg.shortest_path(A, unweighted=True, indices=i0)
    # chemical distance vs Euclidean distance from the central site
    Xi = np.linalg.norm(P - P[i0], axis=1)
    bins = np.arange(1, int(0.8 * R) + 1)
    lr = [(int(b), float(np.mean(ell[(Xi >= b - 0.5) & (Xi < b + 0.5)]))) for b in bins if np.any((Xi >= b - 0.5) & (Xi < b + 0.5))]
    # sites within chemical distance l (only l whose ball stays inside 0.7R)
    Nl = [(int(l), int(np.sum(ell <= l))) for l in range(1, int(np.nanmax(ell[np.isfinite(ell)])) + 1)
          if np.all(Xi[ell <= l] < 0.7 * R)]
    # unrelated near neighbours
    T = cKDTree(P); pairs = T.query_pairs(1.10, output_type='ndarray')
    dist = np.linalg.norm(P[pairs[:, 0]] - P[pairs[:, 1]], axis=1)
    related = np.abs(dist - 1) < 1e-9
    near_unrel = (dist > 1 + 1e-9) & (dist < 1.10)
    # spectral dimension: low-lambda counting function of the scalar Laplacian (full cluster)
    L, _ = conn_lap(P, E, 'translate I', 1)
    if N <= 4000:
        w = np.linalg.eigvalsh(L.toarray())
    else:
        w = None
    out = dict(D=D, N=N, R=float(R), gyration_radii=[float(x) for x in G], mean_degree=float(deg.mean()),
               core_mean_degree=float(deg[r < 0.5 * R].mean()),
               chem_vs_euclid=lr, N_within_l=Nl,
               related_pairs=int(related.sum()), unrelated_pairs_1_to_1p10=int(near_unrel.sum()),
               unrelated_pairs_1_to_1p02=int(((dist > 1 + 1e-9) & (dist < 1.02)).sum()))
    if w is not None:
        w = np.sort(w)[1:]
        out['lambda1'] = float(w[0])
        # counting function n(lam) = fraction of modes below lam; fit slope on 0.002..0.2 of the modes
        n = np.arange(1, len(w) + 1) / N
        sel = (n > 0.002) & (n < 0.05)
        sl = np.polyfit(np.log(w[sel]), np.log(n[sel]), 1)[0]
        out['ds_from_counting_0.2-5pct'] = float(2 * sl)
        out['lambda_at_1pct'] = float(w[int(0.01 * N)])
    return out

if __name__ == '__main__':
    res = []
    for D, N in [(2, 4000), (3, 1000), (3, 2000), (3, 4000)]:
        o = measure(D, N); res.append(o)
        print(f"D={D} N={N} R={o['R']:.2f} gyr={np.round(o['gyration_radii'],2)} <z>={o['mean_degree']:.3f} core<z>={o['core_mean_degree']:.3f} "
              f"lambda1={o.get('lambda1',float('nan')):.5f} ds(count)={o.get('ds_from_counting_0.2-5pct',float('nan')):.3f} "
              f"| related={o['related_pairs']} unrelated(1,1.02)={o['unrelated_pairs_1_to_1p02']} unrelated(1,1.10)={o['unrelated_pairs_1_to_1p10']}")
        print("   chem dist l(r):", [(b, round(l, 2)) for b, l in o['chem_vs_euclid']][:12])
        print("   N(l):", o['N_within_l'][:14])
    json.dump(res, open(os.path.join(HERE, 'relation_geometry.json'), 'w'), indent=1)
