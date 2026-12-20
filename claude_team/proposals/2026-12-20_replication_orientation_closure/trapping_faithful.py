"""Does a kick stay local on the faithful-rule medium too? Infinite-time share of a kick's energy within one relation
of the kicked site (mean over the 20 most central sites), against the restricted medium and the 2D control."""
import numpy as np, scipy.sparse as sp, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from copy_rules_cluster import cluster
def retention(P, E, nsites=20):
    N = len(P); A = sp.coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(N, N)); A = (A + A.T).tocsr()
    w, U = np.linalg.eigh((sp.diags(np.asarray(A.sum(1)).ravel()) - A).toarray())
    r = np.linalg.norm(P - P.mean(0), axis=1); order = np.argsort(r)[:nsites]
    kept = np.mean([np.sum(U[c] ** 2 * np.sum(U[[c] + list(A[c].indices)] ** 2, axis=0)) for c in order])
    return kept, float(np.median(1 / (N * np.sum(U ** 4, axis=0))))
for N in (2000, 4000, 8000):
    z = np.load(os.path.join(HERE, f'faithful_D3_N{N}.npz')); k, pr = retention(z['P'], z['E'])
    print(f"faithful   N={N}: kept within one relation = {k:.4f}; median mode participation {pr:.4f}", flush=True)
for name, (P, E) in (('restricted', cluster(3, 4000)), ('2D control', cluster(2, 4000))):
    k, pr = retention(P, E); print(f"{name:10s} N=4000: kept within one relation = {k:.4f}; median mode participation {pr:.4f}", flush=True)
