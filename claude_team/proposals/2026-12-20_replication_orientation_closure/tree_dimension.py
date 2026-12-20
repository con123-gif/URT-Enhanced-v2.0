"""Spectral dimension of the relation graph (heat-kernel trace Z(t) ~ t^(-ds/2)) and what
happens if near-unit separations were also counted as relations (a tolerance tau, which
would be an inserted parameter: used here only as a diagnostic)."""
import numpy as np, scipy.sparse as sp, sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from copy_rules_cluster import cluster
from scipy.spatial import cKDTree

def graph(P, tau):
    T = cKDTree(P); pr = T.query_pairs(1 + tau + 1e-9, output_type='ndarray')
    d = np.linalg.norm(P[pr[:, 0]] - P[pr[:, 1]], axis=1)
    pr = pr[d > 1 - 1e-9]
    N = len(P); A = sp.coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(N, N)); A = A + A.T
    return A.tocsr(), len(pr)

def ds_heat(w, N, t1, t2):
    t = np.geomspace(t1, t2, 30)
    Z = np.array([np.exp(-w * tt).sum() / N for tt in t]) - 1.0 / N
    sl = np.polyfit(np.log(t), np.log(Z), 1)[0]
    return -2 * sl

def local_retention(A, P, w, U):
    """this morning's quantity: infinite-time share of a kick's energy within one relation of the kicked site"""
    c = int(np.argmin(np.linalg.norm(P - P.mean(0), axis=1)))
    nb = [c] + list(A[c].indices)
    b = U[c, :]
    return float(np.sum(b ** 2 * np.sum(U[nb, :] ** 2, axis=0)))

if __name__ == '__main__':
    res = []
    for D, N in [(2, 4000), (3, 4000)]:
        P, E = cluster(D, N)
        for tau in ([0.0] if D == 2 else [0.0, 0.02, 0.05, 0.10, 0.20]):
            A, m = graph(P, tau)
            deg = np.asarray(A.sum(1)).ravel()
            L = (sp.diags(deg) - A).toarray()
            w, U = np.linalg.eigh(L)
            ncomp = int(np.sum(w < 1e-9))
            o = dict(D=D, N=N, tau=tau, edges=m, extra_over_3N_6=int(m - (3 * N - 6)), mean_degree=float(deg.mean()),
                     components=ncomp, ds_t_2_to_20=ds_heat(w, N, 2, 20), ds_t_5_to_50=ds_heat(w, N, 5, 50),
                     lambda1=float(w[ncomp]), retention=local_retention(A, P, w, U))
            res.append(o)
            print(f"D={D} N={N} tau={tau:.2f}: edges={m} (E-(3N-6)={o['extra_over_3N_6']}) <z>={o['mean_degree']:.3f} comps={ncomp} "
                  f"ds(t2-20)={o['ds_t_2_to_20']:.3f} ds(t5-50)={o['ds_t_5_to_50']:.3f} lambda1={o['lambda1']:.5f} "
                  f"energy kept within 1 relation={o['retention']:.4f}", flush=True)
    json.dump(res, open(os.path.join(HERE, 'tree_dimension.json'), 'w'), indent=1)
