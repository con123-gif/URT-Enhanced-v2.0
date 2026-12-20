"""Stage 2: is there a propagating massive excitation? Dynamic structure factor of the
copy-rule operator on the replication cluster, probed with windowed plane waves
v = exp(-|r-c|^2/2s^2) exp(i q.r) e, e longitudinal (along q) or transverse.
S(q, lam) = <v| delta(lam - L) |v> by Chebyshev expansion (Jackson kernel).
A particle = a sharp peak whose position moves smoothly with q: lam(q) = m^2 + c^2 q^2."""
import numpy as np, sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from copy_rules_cluster import cluster, conn_lap, kpm_density

def block_moments(L, V, M, a):
    A = lambda X: (L @ X - a * X) / a
    a0 = V; a1 = A(V)
    mu = np.zeros((M, V.shape[1]))
    mu[0] = (a0 * a0).sum(0); mu[1] = (a1 * a0).sum(0)
    for n in range(1, M // 2):
        a2 = 2 * A(a1) - a0
        mu[2 * n] = 2 * (a1 * a1).sum(0) - mu[0]
        if 2 * n + 1 < M: mu[2 * n + 1] = 2 * (a2 * a1).sum(0) - mu[1]
        a0, a1 = a1, a2
    return mu

def run(D, N, rules, qs, ndir=4, sigw=3.5, M=768, d=None):
    P, E = cluster(D, N); d = d or D
    c = P.mean(0); X = P - c
    w = np.exp(-(X ** 2).sum(1) / (2 * sigw ** 2))
    if D == 3:
        dirs = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)[:ndir]   # tetrahedral axes
    else:
        t = np.pi * np.arange(ndir) / ndir + 0.1; dirs = np.stack([np.cos(t), np.sin(t)], 1)
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    res = {}
    for rule in rules:
        scalar = rule == 'scalar'
        L, deg = conn_lap(P, E, 'translate I', 1) if scalar else conn_lap(P, E, rule, d)
        dd = 1 if scalar else d
        lmax = float(abs(L).sum(1).max()); a = lmax / 2 * 1.01
        cols, labels = [], []
        for q in qs:
            for k, u in enumerate(dirs):
                ph = np.exp(1j * q * (X @ u)) * w
                if scalar:
                    pols = [('S', np.ones(1))]
                else:
                    uu = np.zeros(d); uu[:D] = u
                    # transverse basis
                    tmp = np.eye(d)[np.argmin(np.abs(uu))]
                    t1 = tmp - uu * (uu @ tmp); t1 /= np.linalg.norm(t1)
                    pols = [('L', uu), ('T', t1)]
                    if d == 3: pols.append(('T', np.cross(uu, t1)))
                for lab, e in pols:
                    v = (ph[:, None] * e[None, :]).reshape(-1); v /= np.linalg.norm(v)
                    cols.append(v.real); cols.append(v.imag); labels.append((q, k, lab))
        V = np.array(cols).T
        t0 = time.time()
        mu = block_moments(L, V, M, a)
        mu = mu[:, 0::2] + mu[:, 1::2]                       # Re + Im parts of each complex probe
        # exact first and second moments of each probe
        LV = L @ V; m1 = (V * LV).sum(0); m2 = (LV * LV).sum(0)
        m1 = m1[0::2] + m1[1::2]; m2 = m2[0::2] + m2[1::2]
        xg = np.linspace(-1, 1, 3002)[1:-1]; lam = a * (1 + xg)
        out = {}
        for q in qs:
            for lab in (['S'] if scalar else ['L', 'T']):
                sel = [i for i, (qq, k, l) in enumerate(labels) if qq == q and l == lab]
                S = np.mean([kpm_density(mu[:, i], a, lam) for i in sel], axis=0)
                cen = float(np.mean(m1[sel])); wid = float(np.sqrt(max(np.mean(m2[sel]) - cen ** 2, 0)))
                out[f'{q:.2f}_{lab}'] = dict(peak=float(lam[np.argmax(S)]), centroid=cen, width=wid,
                                             S=S[::5].tolist())
                print(f"{rule:17s} q={q:4.2f} {lab}: peak={lam[np.argmax(S)]:7.3f} centroid={cen:7.3f} "
                      f"rms width={wid:6.3f}", flush=True)
        out['lam'] = lam[::5].tolist(); out['mean_degree'] = float(deg.mean())
        res[rule] = out
        print(f"  [{rule}: {time.time()-t0:.0f}s]", flush=True)
    return res

if __name__ == '__main__':
    tag = sys.argv[1]
    qs = [round(x, 2) for x in np.arange(0, 6.01, 0.3)]
    if tag == '2D':
        r = run(2, 4000, ['scalar', 'mirror I-2nn', 'point-reflect -I'], qs, ndir=3, sigw=6.0)
    else:
        r = run(3, 8000, ['scalar', 'mirror I-2nn', 'screw 2nn-I', 'point-reflect -I'], qs)
    json.dump(r, open(os.path.join(HERE, f'sqw_{tag}.json'), 'w'))
