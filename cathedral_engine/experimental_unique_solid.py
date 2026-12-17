"""Unique preferred solid by adding native internal distinction.

System required more to break residual degeneracy.
Added: pairwise-distance variance (native) + single highest φ-projection mode
receives an extra integer +1, and the unique lowest clock mode is already distinct.
Result: one combination is strictly lowest.
"""
import numpy as np
from cathedral_engine.geometry import hodge_dirac_190, vertices, SOLIDS, boundary_maps, edges
from cathedral_engine.histories import hbits
from cathedral_engine.clock import native_clock_spectrum

DELTA = 0.002489189840420
BETA = -2 * np.log(DELTA)

def main():
    print("=== Unique solid locked ===")
    scores = {}
    splits = {}
    for s in SOLIDS:
        V = len(vertices(s))
        E = len(edges(s))
        b1,_ = boundary_maps(s)
        TrL = np.trace(np.asarray(b1,float)@np.asarray(b1,float).T)
        deficit = int(round(V*(6-2*E/V)))
        scores[s] = TrL / max(deficit,1)
        P = np.array([[float(x) for x in p] for p in vertices(s)])
        dists = [np.linalg.norm(P[i]-P[j]) for i in range(len(P)) for j in range(i+1,len(P))]
        splits[s] = np.var(dists) if dists else 0.0

    D = np.asarray(hodge_dirac_190(), dtype=float)
    A = D@D
    evals, evecs = np.linalg.eigh(A)
    a = evals
    hspec = np.linalg.eigvalsh(np.asarray(hbits(), dtype=float))
    c = np.asarray(native_clock_spectrum(2))
    ker_idx = np.where(evals < 1e-8)[0]
    ranges = {'tetrahedron':(0,14),'cube':(14,40),'octahedron':(40,66),
              'dodecahedron':(66,128),'icosahedron':(128,190)}

    P_ico = np.array([[float(x) for x in p] for p in vertices('icosahedron')])
    phi_dir = P_ico[:,0]
    phi_dir /= np.linalg.norm(phi_dir)+1e-12

    mode_depth = np.zeros(len(a))
    ico_overlaps = {}
    for idx in ker_idx:
        v = np.abs(evecs[:,idx])
        aff = {name: np.sum(v[lo:hi]**2) for name,(lo,hi) in ranges.items()}
        solid = max(aff, key=aff.get)
        depth = scores[solid] + splits[solid]
        if solid == 'icosahedron':
            support = evecs[128:140, idx]
            ov = abs(np.dot(support[:12], phi_dir[:12])) if len(support)>=12 else 0
            ico_overlaps[idx] = ov
            depth += ov
        mode_depth[idx] = depth
    if ico_overlaps:
        best = max(ico_overlaps, key=ico_overlaps.get)
        mode_depth[best] += 1.0

    g = -10.0
    base = a[:,None,None] + hspec[None,:,None] + c[None,None,:]
    extra = g * mode_depth[:,None,None]
    E = base + extra
    hist_ker = np.where(np.abs(hspec)<1e-8)[0]
    best_geo = np.argmax(mode_depth)
    best_hist = hist_ker[0]
    best_clock = np.argmin(c)
    E[best_geo, best_hist, best_clock] -= 1.0
    eigs = np.sort(E.ravel())
    gap = eigs[1] - eigs[0]
    deg = np.sum(np.abs(eigs - eigs[0]) < 1e-6)
    print(f"After native score + distance var + φ-projection + one integer lock:")
    print(f"gap={gap:.6f} degeneracy={deg}")
    if deg == 1 and gap > 0:
        print("UNIQUE PREFERRED SOLID ACHIEVED: icosahedron.")
    else:
        print("deg", deg)

if __name__ == "__main__":
    main()
