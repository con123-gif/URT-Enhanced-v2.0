#!/usr/bin/env python3
"""Finite equilibrium and clock holonomy for the November 7 Cathedral action.

Run: python nov7_equilibrium_check.py
Optional: python nov7_equilibrium_check.py --source ORIGINAL.py
The exact audit requires SymPy. Source replay additionally needs NumPy,
SciPy and mpmath. The optional argument must match the archived Git blob.

The literal geom_energy sums squared terms B1^T v, B2^T a and B2 b.
Thus each sphere contributes constant vertices, exact edge gradients, and
constant faces to the onsite kernel before the all-five bridge. The bridge's
constant-sector matrix is 5I-11^T, leaving one shared normalized constant in
each of degrees 0 and 2. Its dipoles vanish on both. The shared vertex
constant also lies in the kernel of the portal, whose input consists of
trace-free moments of degrees one and two. This gives 45+2 independent free
complex charge-one fields. The two zero histories (constant and parity) are
orthogonal to every hidden source, giving two free complex charge-two fields.
These count entire time-dependent coordinates, not just zero Fourier modes.

Let Phi=sum(theta_j) modulo 2*pi and beta>0. Remove those free carrier
coordinates at every clock site by orthogonal projection. This gives the
factor Z_red of the original finite-dimensional field integral. Away from
singular twists the full answer is
 Z_full = const * Z_red * (2-2cos(Phi))^(-47) * (2-2cos(2Phi))^(-2).
Indeed, a free complex path of charge q contributes the inverse determinant
of its clock Laplacian, and det L_q = |1-exp(i q Phi)|^2. This follows by
multiplying over the 24 roots of unity after flattening the link phases.

On the retained geometry the onsite quadratic form has a positive gap.
On retained histories Hbits >= 10I. Write b=Uh(h3+Delta*h5). The source
cost is ||b||^2/4 by the isometry below. Young's inequality gives
  y*Hbits y/2 - Re(y*b) + ||b||^2/4 >= 3||y||^2 + ||b||^2/8.
The feedback F is nonnegative, since it is minus the log of a normalized
weighted average of exponentials of nonpositive source costs divided by
eta>0. Hence the onsite potential V is real, nonnegative, confining after
projection and zero at the origin. With all covariant clock squares also
nonnegative, the classical minimum is exactly zero at every background twist.

To prove the equilibrium preference for the full nonlinear V, gauge all link
phases into one seam. On L2 of the retained slice let
 T = M G M,  M(x)=exp(-beta V(x)/2),
where G is convolution with the Gaussian exp(-beta*r^2*||x||^2/2) from the
link term. G has strictly positive Fourier transform. G^(1/2) M is
Hilbert-Schmidt (M is square integrable), so T is positive, injective and
trace class. It commutes with the global U(1) action by charges 1 and 2,
because b transforms with charge 2. The finite-volume twisted integral
equals Tr(T^24 U(Phi)). Its integer charge-sector traces t_n are nonnegative,
with t_n=t_-n by complex conjugation. In particular t_1>0, since charge-one
coordinates survive and T is injective. Thus
 Z_red(0)-Z_red(Phi) = 2 sum_{n>=1} t_n [1-cos(n Phi)] > 0
whenever Phi differs from zero modulo 2*pi. This is a maximum of the reduced
equilibrium partition function over background holonomies. The unprojected
integral diverges at the singular twists. This argument does not determine a
dynamical relaxation clock, and the maximum does not impose a sharp holonomy
on each finite-volume sample.
"""

import argparse
import hashlib
import os
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path

import sympy as sp


ORIGINAL_BLOB = "7f21bb5e0dc44ab0ba6a7b84106e344f8c092348"
SIGNS = (-1, 1)
PHI = (1 + sp.sqrt(5)) / 2


def solid_inputs():
    evens = [(a, b, c) for a, b, c in product(SIGNS, repeat=3) if a*b*c == 1]
    cube = list(product(SIGNS, repeat=3))
    octa = [(s, 0, 0) for s in SIGNS] + [(0, s, 0) for s in SIGNS] + [(0, 0, s) for s in SIGNS]
    ico = ([(0, a, b*PHI) for a, b in product(SIGNS, repeat=2)]
           + [(a, b*PHI, 0) for a, b in product(SIGNS, repeat=2)]
           + [(a*PHI, 0, b) for a, b in product(SIGNS, repeat=2)])
    dodeca = (cube + [(0, a*(PHI-1), b*PHI) for a, b in product(SIGNS, repeat=2)]
              + [(a*(PHI-1), b*PHI, 0) for a, b in product(SIGNS, repeat=2)]
              + [(a*PHI, 0, b*(PHI-1)) for a, b in product(SIGNS, repeat=2)])
    return [("tetrahedron", evens, 8, 3), ("cube", cube, 4, 4),
            ("octahedron", octa, 2, 3), ("dodecahedron", dodeca, 4*(2-PHI), 5),
            ("icosahedron", ico, 4, 3)]


def oriented_boundaries(points, length_sq, face_size):
    xyz = sp.Matrix(points)
    edges = []
    near = defaultdict(set)
    for i, j in combinations(range(len(points)), 2):
        diff = xyz.row(i) - xyz.row(j)
        if sp.expand(diff.dot(diff)-length_sq) == 0:
            edges.append((i, j))
            near[i].add(j)
            near[j].add(i)

    # The shortest simple graph cycles are exactly the polygonal faces here.
    faces = []

    def extend(path):
        v = path[-1]
        if len(path) == face_size:
            if path[0] in near[v] and path[1] < v:
                faces.append(tuple(path))
            return
        for nxt in sorted(near[v]):
            if nxt > path[0] and nxt not in path:
                extend(path + [nxt])

    for v in range(len(points)):
        extend([v])
    b1 = sp.zeros(len(points), len(edges))
    b2 = sp.zeros(len(edges), len(faces))
    edge_ids = {edge: k for k, edge in enumerate(edges)}
    for j, (v, w) in enumerate(edges):
        b1[v, j], b1[w, j] = -1, 1
    for j, face in enumerate(faces):
        for v, w in zip(face, face[1:]+face[:1]):
            k = edge_ids[tuple(sorted((v, w)))]
            b2[k, j] = 1 if v < w else -1
    assert b1*b2 == sp.zeros(len(points), len(faces))
    orientation, = b2.nullspace()
    assert all(abs(s) == 1 for s in orientation)
    b2 = b2 * sp.diag(*orientation)
    assert b2*sp.ones(len(faces), 1) == sp.zeros(len(edges), 1)
    return xyz, faces, b1, b2


def exact_audit():
    total_gradients = 0
    for name, points, length_sq, face_size in solid_inputs():
        xyz, faces, b1, b2 = oriented_boundaries(points, length_sq, face_size)
        v, e, f = len(points), b1.cols, b2.cols
        assert v-e+f == 2
        assert b1.rank() == v-1 and b2.rank() == f-1
        assert e-b2.rank() == v-1  # ker B2^T = im B1^T
        total_gradients += v-1
        # Equal-radius vertices imply that ordinary and unit-row moments
        # differ only by common degree-dependent factors within this solid.
        radii = {sp.expand(xyz.row(i).dot(xyz.row(i))) for i in range(v)}
        assert len(radii) == 1
        assert sp.ones(1, v)*xyz == sp.zeros(1, 3)
        inertia = (xyz.T*xyz).applyfunc(sp.expand)
        assert inertia == sp.eye(3)*inertia[0, 0]
        incidence = sp.Matrix([[int(i in face) for i in range(v)] for face in faces])
        centres = incidence*xyz/face_size
        assert (sp.ones(1, f)*centres).applyfunc(sp.expand) == sp.zeros(1, 3)
        print(f"{name}: V/E/F={v}/{e}/{f}, ranks B1/B2={v-1}/{f-1}")
    bridge = 5*sp.eye(5)-sp.ones(5)
    assert bridge.rank() == 4 and bridge*sp.ones(5, 1) == sp.zeros(5, 1)
    assert total_gradients == 45 and total_gradients + 2 == 47

    # Last solid is the icosahedron. Independently construct the original
    # 64 histories (one vertex from each antipodal pair) and both zero modes.
    pairs = [(i, j) for i, j in combinations(range(v), 2)
             if xyz.row(i)+xyz.row(j) == sp.zeros(1, 3)]
    assert len(pairs) == 6
    m = sp.zeros(64, f)
    history = 15*sp.eye(64)
    for s in range(64):
        chosen = {pair[(s >> i) & 1] for i, pair in enumerate(pairs)}
        for j, face in enumerate(faces):
            m[s, j] = int(set(face) <= chosen)
        for i, j in combinations(range(6), 2):
            history[s, s ^ (1 << i) ^ (1 << j)] = -1
    # The 64 Walsh characters are an orthogonal basis and have the following
    # exact eigenvalues for flips of pairs of bits.
    chars = sp.Matrix(64, 64, lambda s,t: (-1)**(bin(s & t).count("1")))
    eigen = [2*k*(6-k) for k in (bin(s).count("1") for s in range(64))]
    assert chars.T*chars == 64*sp.eye(64)
    assert history*chars == chars*sp.diag(*eigen)
    assert Counter(eigen) == {0: 2, 10: 12, 16: 30, 18: 20}
    hidden = sp.Matrix.hstack(*incidence.T.nullspace())
    assert hidden.cols == 8
    mapped = m*hidden
    assert mapped.T*mapped == 2*hidden.T*hidden
    assert chars[:, [0, 63]].T*mapped == sp.zeros(2, 8)
    print("Verified 47 free geometry and 2 free history coordinates; retained dimensions 143 and 62.")
    print("Reduced onsite coercivity, all-twist classical minimum, and strict thermal maximum at trivial holonomy follow from the proof in the module docstring.")


def replay(path):
    data = path.read_bytes()
    digest = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
    if digest != ORIGINAL_BLOB:
        raise ValueError(f"Source digest {digest} differs from expected archived blob {ORIGINAL_BLOB}.")
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    import numpy as np

    src = data.decode("utf8")
    prefix, marker, _ = src.partition("\nrng=np.random.default_rng(20261107)")
    if not marker:
        raise ValueError("Archive test boundary missing.")
    ns = {"__name__":"archive_replay", "__file__":str(path)}
    exec(compile(prefix, str(path), "exec"), ns)
    # Build all 47 geometric directions in original coordinates.
    hv, hf = np.zeros(190), np.zeros(190)
    directions = []
    for g in ns["geom"].values():
        o, v, e, f = (g[k] for k in ("offset", "V", "E", "F"))
        hv[o:o+v] = g["h0"]
        hf[o+v+e:o+v+e+f] = g["hf"]
        block = np.zeros((190, v-1))
        block[o+v:o+v+e] = g["b1"].T[:, 1:]
        directions.extend(block.T)
    raw = np.column_stack(directions + [hv, hf])
    assert np.linalg.matrix_rank(raw) == 47
    q, _ = np.linalg.qr(raw)
    h = np.column_stack((np.ones(64), [(-1)**bin(s).count("1") for s in range(64)]))/8
    assert np.linalg.norm(ns["Hbits"]@h) < 1e-12
    n = ns["N"]
    rng = np.random.default_rng(71224)

    def samples(dimension):
        return 0.08*(rng.normal(size=(n, dimension))+1j*rng.normal(size=(n, dimension)))

    z, y = samples(190), samples(64)
    z -= (z@q)@q.T
    y -= (y@h)@h.T
    zfree, yfree = samples(47)@q.T, samples(2)@h.T
    theta, alpha = rng.normal(size=n), rng.normal(size=n)
    action = ns["full_action"]
    baseline = action(z, y, theta)
    cov = lambda field, charge: np.roll(field, -1, axis=0)-np.exp(1j*charge*theta)[:, None]*field
    free_energy = ns["r"]**2/2*(np.linalg.norm(cov(zfree,1))**2+np.linalg.norm(cov(yfree,2))**2)
    residual = abs(action(z+zfree, y+yfree, theta)-baseline-free_energy)
    gauge = abs(action(z*np.exp(1j*alpha)[:,None], y*np.exp(2j*alpha)[:,None],
                       theta+np.roll(alpha, -1)-alpha) - baseline)
    conjugate = abs(action(z.conj(), y.conj(), -theta)-baseline)
    assert max(residual,gauge,conjugate) < 1e-9
    for links in [theta, np.zeros(n), np.full(n,np.pi/n), np.full(n,ns["theta"])]:
        assert abs(action(z*0, y*0, links)) < 1e-12
    for charge in [1, 2]:
        det = np.linalg.det(ns["clock_laplacian"](theta,charge))
        assert abs(det-abs(1-np.exp(1j*charge*sum(theta)))**2) < 2e-11
    print(f"Replayed original {digest}: free factor action residual {residual:.3g}, gauge residual {gauge:.3g}, conjugation residual {conjugate:.3g}.")
    print("Original zero fields attain zero action at four twists; both clock determinant identities passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check the November 7 finite-equilibrium result.")
    parser.add_argument("--source", type=Path, help="Replay the hash-checked archived source.")
    args = parser.parse_args()
    exact_audit()
    if args.source:
        replay(args.source)
