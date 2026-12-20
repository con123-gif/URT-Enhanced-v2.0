#!/usr/bin/env python3
"""Fail-on-error test for proposals/2026-12-20_replication_orientation_closure.md.

Re-runs the load-bearing statements of the proposal in about a minute:
  T1  copy rules on perfect lattices: which gap, where (exact values at named points)
  T2  the isotropic speed laws  c_T^2/c0^2 = D/(D+2),  c_L^2/c0^2 = (D-4)/(D+2)  (mirror; screw: signs swapped),
      checked exactly on stars whose rank-4 moments are isotropic (icosahedron in 3D, hexagon in 2D)
  T3  in flat 3D the replication rule never closes a relation: E = 3N - 6; in 2D it does
  T4  the same rule on a 3-sphere of radius rho closes only at sqrt(2/5), 1/sqrt(2), phi (5, 8, 120 copies)
  T5  spectral dimension of the relation graph (heat-kernel trace): 3D far below 2D
  T6  exact first moments on the 3D replication cluster reproduce the speed laws of T2
Executed in the sandbox only; not registered with team CI (a proposal is not a result). Exit code 1 on any failure.
"""
import math, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SUB = os.path.join(HERE, "2026-12-20_replication_orientation_closure")
sys.path.insert(0, SUB)
import e1_replication_growth as growth          # noqa: E402  (unchanged rule R1-R3)
import sphere_closure as sphere                 # noqa: E402
from copy_rules_cluster import cluster, conn_lap  # noqa: E402

FAILS, COUNT = [], 0
def check(name, ok, detail=""):
    global COUNT
    COUNT += 1
    if not ok:
        FAILS.append(name)
    print(f"[{'ok' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""), flush=True)

PHI = (1 + 5 ** 0.5) / 2
S2, S3 = math.sqrt(2), math.sqrt(3)

def U_rule(rule, n):
    I = np.eye(len(n)); nn = np.outer(n, n)
    return {"I": I, "-I": -I, "mirror": I - 2 * nn, "screw": 2 * nn - I}[rule]

# ------------------------------------------------------------------ T1 lattices
def lattice(name):
    A = {"tri": np.array([[1, 0], [0.5, S3 / 2]]), "sq": np.eye(2), "sc": np.eye(3),
         "fcc": np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) / S2}[name]
    D = A.shape[0]
    import itertools
    nb = [np.array(c) @ A for c in itertools.product(range(-2, 3), repeat=D)]
    nb = np.array([v for v in nb if abs(np.linalg.norm(v) - 1) < 1e-9])
    return A, nb, D

def bands(K, nb, U):
    C = np.cos(K @ nb.T)
    L = len(nb) * np.eye(U.shape[1])[None] - np.einsum("kz,zij->kij", C, U)
    return np.linalg.eigvalsh(L)[:, 0]

def lattice_case(name, rule, f_named=None, m=None):
    A, nb, D = lattice(name)
    U = np.array([U_rule(rule, n) for n in nb])
    B = 2 * np.pi * np.linalg.inv(A).T
    m = m or (96 if D == 2 else 48)
    f = np.stack(np.meshgrid(*[np.arange(m) / m] * D, indexing="ij"), -1).reshape(-1, D)
    gmin = float(bands(f @ B, nb, U).min())
    named = None if f_named is None else float(bands(np.array([f_named]) @ B, nb, U)[0])
    return gmin, named

t0 = time.time()
for name in ("sq", "sc"):
    for rule in ("I", "-I", "mirror", "screw"):
        g, _ = lattice_case(name, rule)
        check(f"T1 {name} {rule}: gapless (unfrustrated: right-angled even loops)", abs(g) < 1e-12, f"min {g:.2e}")
for rule, fn, val in (("-I", (1 / 3, 2 / 3), 3.0), ("mirror", (0.5, 0.5), 2.0), ("screw", (0.0, 0.5), 2.0)):
    g, v = lattice_case("tri", rule, fn)
    check(f"T1 tri {rule}: gap {val:g} at reduced k {fn}", abs(v - val) < 1e-12 and g > val - 1e-9 and g < val + 1e-9,
          f"value {v:.12f}, grid min {g:.12f}")
g, v = lattice_case("fcc", "mirror", (0.0, 0.0, 0.5))
check("T1 fcc mirror: gap 4 at L, not at k=0 (k=0 value 8)", abs(v - 4) < 1e-12 and abs(g - 4) < 1e-9,
      f"L {v:.12f}, grid min {g:.12f}")
g, v = lattice_case("fcc", "screw", (2 / 3, 1 / 3, 2 / 3))
check("T1 fcc screw: gap 7", abs(v - 7) < 1e-12 and abs(g - 7) < 1e-9, f"value {v:.12f}, grid min {g:.12f}")
g, _ = lattice_case("fcc", "-I")
check("T1 fcc point-reflect: gap 8 (line-degenerate minimum)", abs(g - 8) < 1e-3, f"grid min {g:.6f}")
g0, _ = lattice_case("fcc", "I")
check("T1 fcc copy (I): gapless", abs(g0) < 1e-12)

# ------------------------------------------------------------------ T2 isotropic speed laws
def star(kind):
    if kind == "ico":
        v = []
        for s1 in (1, -1):
            for s2 in (1, -1):
                v += [(0, s1, s2 * PHI), (s1, s2 * PHI, 0), (s2 * PHI, 0, s1)]
        v = np.array(v, float)
    else:
        t = np.arange(6) * np.pi / 3; v = np.stack([np.cos(t), np.sin(t)], 1)
    return v / np.linalg.norm(v, axis=1, keepdims=True)

rng = np.random.default_rng(0)
for kind in ("ico", "hex"):
    nb = star(kind); z, D = len(nb), nb.shape[1]
    for rule, sign in (("mirror", 1), ("screw", -1)):
        U = np.array([U_rule(rule, n) for n in nb])
        L0 = sum(np.eye(D) - u for u in U)
        m0 = 2 * z / D if rule == "mirror" else 2 * z * (D - 1) / D
        ok0 = np.allclose(L0, m0 * np.eye(D), atol=1e-12)
        worst = 0.0
        for _ in range(20):
            k = rng.normal(size=D); k /= np.linalg.norm(k)
            M = sum(0.5 * (k @ n) ** 2 * u for n, u in zip(nb, U))   # L(t k) = L0 + t^2 M + O(t^4)
            c0 = 0.5 * sum((k @ n) ** 2 for n in nb)                   # massless copy rule (I)
            Pk = np.outer(k, k); Pt = np.eye(D) - Pk
            cl = (k @ M @ k) / c0
            ct = np.trace(Pt @ M @ Pt) / (D - 1) / c0
            off = np.abs(Pt @ M @ k).max()
            worst = max(worst, abs(ct - sign * D / (D + 2)), abs(cl - sign * (D - 4) / (D + 2)), off)
        check(f"T2 {kind} star (D={D}, z={z}) {rule}: k=0 gap {m0:g}, c_T^2/c0^2 = {sign * D / (D + 2):+.4f}, "
              f"c_L^2/c0^2 = {sign * (D - 4) / (D + 2):+.4f}", ok0 and worst < 1e-12, f"max deviation {worst:.1e}")

# ------------------------------------------------------------------ T3 flat space: tree vs closures
r3 = growth.grow(3, 1500)
E3 = sum(len(v) for v in r3["adj"].values()) // 2
check("T3 3D, N=1500: every copy brings exactly 3 relations, none ever closes (E = 3N - 6)", E3 == 3 * 1500 - 6,
      f"E={E3}, 3N-6={3 * 1500 - 6}, near misses {r3['near_misses']}")
check("T3 3D: near misses exist (frustration)", r3["near_misses"] > 0)
r2 = growth.grow(2, 800)
E2 = sum(len(v) for v in r2["adj"].values()) // 2
check("T3 2D, N=800: relations close (E well above the tree count 2N - 3), no near misses",
      E2 > 2 * 800 - 3 + 400 and r2["near_misses"] == 0, f"E={E2}, 2N-3={2 * 800 - 3}")

# ------------------------------------------------------------------ T4 closure on 3-spheres
for rho, N, E, label in ((math.sqrt(2 / 5), 5, 10, "5-cell"), (1 / S2, 8, 24, "16-cell"), (PHI, 120, 720, "600-cell")):
    r = sphere.grow(rho, Nmax=1500)
    ok = r["N"] == N and r["E"] == E and r["stopped"] and r["min_degree"] == r["max_degree"] == 2 * E // N
    check(f"T4 rho={rho:.6f}: closes into the {label} ({N} copies, {E} relations, degree {2 * E // N})", ok,
          f"N={r['N']} E={r['E']} degree {r['min_degree']}..{r['max_degree']}")
for rho in (1.0, 1.62, 2.0):
    r = sphere.grow(rho, Nmax=1500)
    check(f"T4 rho={rho}: no relation closes (E = 3N - 6), growth jams", r["extra_relations"] == 0 and r["stopped"],
          f"N={r['N']} E={r['E']}")

# ------------------------------------------------------------------ T5 spectral dimension
def ds_heat(D, N):
    P, E = cluster(D, N)
    L, _ = conn_lap(P, E, "translate I", 1)
    w = np.linalg.eigvalsh(L.toarray())
    t = np.geomspace(2, 20, 25)
    Z = np.array([np.exp(-w * s).sum() / N for s in t]) - 1.0 / N
    return -2 * np.polyfit(np.log(t), np.log(Z), 1)[0]
d3, d2 = ds_heat(3, 1500), ds_heat(2, 1500)
check("T5 spectral dimension (heat kernel, t 2-20): 3D replication graph far below the 2D control", d3 < 1.6 and d2 > 1.75,
      f"3D {d3:.3f}, 2D {d2:.3f}")

# ------------------------------------------------------------------ T6 cluster first moments
P, E = cluster(3, 4000)
X = P - P.mean(0); w = np.exp(-(X ** 2).sum(1) / (2 * 3.0 ** 2))
dirs = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float) / S3
Ls, _ = conn_lap(P, E, "translate I", 1)
Lm, _ = conn_lap(P, E, "mirror I-2nn", 3)
def centroid(L, q, pol):
    out = []
    for u in dirs:
        ph = np.exp(1j * q * (X @ u)) * w
        if pol == "S":
            v = ph
        else:
            e = u if pol == "L" else np.cross(u, [1.0, 0, 0]) / np.linalg.norm(np.cross(u, [1.0, 0, 0]))
            v = (ph[:, None] * e[None, :]).reshape(-1)
        v = v / np.linalg.norm(v)
        out.append(np.real(np.vdot(v, L @ v)))
    return float(np.mean(out))
q = 0.9
c0 = (centroid(Ls, q, "S") - centroid(Ls, 0.0, "S")) / q ** 2
cT = (centroid(Lm, q, "T") - centroid(Lm, 0.0, "T")) / q ** 2 / c0
cL = (centroid(Lm, q, "L") - centroid(Lm, 0.0, "L")) / q ** 2 / c0
check("T6 3D replication cluster N=4000, exact first moments at q=0.9: mirror c_T^2/c0^2 near 3/5, c_L^2/c0^2 near -1/5",
      0.50 < cT < 0.70 and -0.28 < cL < -0.12, f"c0^2={c0:.4f}, c_T^2/c0^2={cT:.4f}, c_L^2/c0^2={cL:.4f}")

print(f"\n{COUNT} checks, {len(FAILS)} failed, {time.time() - t0:.1f} s")
if FAILS:
    print("FAILED: " + "; ".join(FAILS))
    sys.exit(1)
