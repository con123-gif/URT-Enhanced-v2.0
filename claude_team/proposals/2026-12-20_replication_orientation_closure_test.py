#!/usr/bin/env python3
"""Fail-on-error test for proposals/2026-12-20_replication_orientation_closure.md (first version + correction).

First version (T1-T6):
  T1  copy rules on perfect lattices: which gap, where (exact values at named points)
  T2  isotropic speed laws  c_T^2/c0^2 = D/(D+2),  c_L^2/c0^2 = (D-4)/(D+2)  (mirror; screw: signs swapped)
  T3  RESTRICTED rule (e1: placements only over already-related points): E = 3N - 6; 2D closes
  T4  restricted rule on 3-spheres: complete closure only at sqrt(2/5), 1/sqrt(2), phi
  T5  restricted rule: spectral dimension far below the 2D control
  T6  exact first moments on the restricted 3D cluster reproduce T2
Correction (T7-T12):
  T7  R3 AS STATED (placements over ANY D points): E = 3N - 6 still, but a 3D medium (packing ~0.64, ds ~ 3)
  T8  trapping survives on that medium
  T9  general copy-rule no-go with an external clock (all relation-only vector and spinor rules)
  T10 Euclidean reading: mirror copy = pure spin-1 Proca only in D = 4 (stars), global minimum at rest (D4 lattice)
  T11 on the 4D medium built by R3 as stated, the mirror copy has Maxwell's kinetic term (longitudinal ~ 0)
  T12 R3 as stated on 3-spheres: the 600-cell still closes at phi; none at radius 2
Executed in the sandbox only; not registered with team CI (a proposal is not a result). Exit code 1 on any failure.
"""
import itertools, math, os, sys, time
import numpy as np
import scipy.sparse as sp

HERE = os.path.dirname(os.path.abspath(__file__))
SUB = os.path.join(HERE, "2026-12-20_replication_orientation_closure")
sys.path.insert(0, SUB)
import e1_replication_growth as growth            # noqa: E402  restricted rule R1-R3 (simplex completion)
import sphere_closure as sphere                   # noqa: E402
import sphere_closure_faithful as sphere_f        # noqa: E402
import faithful_growth as fgrowth                 # noqa: E402  R3 as stated, D = 2, 3
import faithful_growth_nd as fgrowth_nd           # noqa: E402  R3 as stated, any D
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
    check(f"T1 tri {rule}: gap {val:g} at reduced k {tuple(round(x, 4) for x in fn)}",
          abs(v - val) < 1e-12 and val - 1e-9 < g < val + 1e-9, f"value {v:.12f}, grid min {g:.12f}")
g, v = lattice_case("fcc", "mirror", (0.0, 0.0, 0.5))
check("T1 fcc mirror: gap 4 at L, not at k=0 (k=0 value 8)", abs(v - 4) < 1e-12 and abs(g - 4) < 1e-9,
      f"L {v:.12f}, grid min {g:.12f}")
g, v = lattice_case("fcc", "screw", (2 / 3, 1 / 3, 2 / 3))
check("T1 fcc screw: gap 7", abs(v - 7) < 1e-12 and abs(g - 7) < 1e-9, f"value {v:.12f}, grid min {g:.12f}")
g, _ = lattice_case("fcc", "-I")
check("T1 fcc point-reflect: gap 8 (line-degenerate minimum)", abs(g - 8) < 1e-3, f"grid min {g:.6f}")
g0, _ = lattice_case("fcc", "I")
check("T1 fcc copy (I): gapless", abs(g0) < 1e-12)

# ------------------------------------------------------------------ stars with isotropic rank-4 moments
def star(D):
    if D == 2:
        t = np.arange(6) * np.pi / 3; v = np.stack([np.cos(t), np.sin(t)], 1)
    elif D == 3:
        v = []
        for s1 in (1, -1):
            for s2 in (1, -1):
                v += [(0, s1, s2 * PHI), (s1, s2 * PHI, 0), (s2 * PHI, 0, s1)]
        v = np.array(v, float)
    elif D == 4:
        v = np.array([p for p in itertools.product((-1, 0, 1), repeat=4) if sum(abs(x) for x in p) == 2], float)
    else:
        v = [p for p in itertools.product((-1, 0, 1), repeat=8) if sum(abs(x) for x in p) == 2]
        v += [p for p in itertools.product((-0.5, 0.5), repeat=8) if sum(1 for x in p if x < 0) % 2 == 0]
        v = np.array(v, float)
    return v / np.linalg.norm(v, axis=1, keepdims=True)

def coeffs(nb, Us, k):
    D = len(k); Pt = np.eye(D) - np.outer(k, k)
    m2 = np.trace(sum(np.eye(D) - u for u in Us)) / D
    M = sum(0.5 * (k @ n) ** 2 * u for n, u in zip(nb, Us))
    c0 = 0.5 * sum((k @ n) ** 2 for n in nb)
    return m2, np.trace(Pt @ M @ Pt) / (D - 1), k @ M @ k, c0, np.abs(Pt @ M @ k).max()

# ------------------------------------------------------------------ T2 isotropic speed laws
rng = np.random.default_rng(0)
for D in (3, 2):
    nb = star(D); z = len(nb)
    for rule, sign in (("mirror", 1), ("screw", -1)):
        Us = [U_rule(rule, n) for n in nb]
        m0 = 2 * z / D if rule == "mirror" else 2 * z * (D - 1) / D
        worst = 0.0
        for _ in range(20):
            k = rng.normal(size=D); k /= np.linalg.norm(k)
            m2, aT, aL, c0, off = coeffs(nb, Us, k)
            worst = max(worst, abs(m2 - m0), abs(aT / c0 - sign * D / (D + 2)), abs(aL / c0 - sign * (D - 4) / (D + 2)), off)
        check(f"T2 {'ico' if D == 3 else 'hex'} star (D={D}, z={z}) {rule}: k=0 value {m0:g}, "
              f"c_T^2/c0^2 = {sign * D / (D + 2):+.4f}, c_L^2/c0^2 = {sign * (D - 4) / (D + 2):+.4f}", worst < 1e-12,
              f"max deviation {worst:.1e}")

# ------------------------------------------------------------------ T3 restricted rule in flat space
r3 = growth.grow(3, 1500)
E3 = sum(len(v) for v in r3["adj"].values()) // 2
check("T3 restricted rule, 3D, N=1500: every copy brings exactly 3 relations (E = 3N - 6)", E3 == 3 * 1500 - 6,
      f"E={E3}, near misses {r3['near_misses']}")
check("T3 restricted rule, 3D: near misses exist (frustration)", r3["near_misses"] > 0)
r2 = growth.grow(2, 800)
E2 = sum(len(v) for v in r2["adj"].values()) // 2
check("T3 restricted rule, 2D, N=800: relations close (E well above 2N - 3), no near misses",
      E2 > 2 * 800 - 3 + 400 and r2["near_misses"] == 0, f"E={E2}, 2N-3={2 * 800 - 3}")

# ------------------------------------------------------------------ T4 restricted rule on 3-spheres
for rho, N, E, label in ((math.sqrt(2 / 5), 5, 10, "5-cell"), (1 / S2, 8, 24, "16-cell"), (PHI, 120, 720, "600-cell")):
    r = sphere.grow(rho, Nmax=1500)
    ok = r["N"] == N and r["E"] == E and r["stopped"] and r["min_degree"] == r["max_degree"] == 2 * E // N
    check(f"T4 restricted, rho={rho:.6f}: closes into the {label} ({N} copies, {E} relations)", ok,
          f"N={r['N']} E={r['E']} degree {r['min_degree']}..{r['max_degree']}")
for rho in (1.0, 1.62, 2.0):
    r = sphere.grow(rho, Nmax=1500)
    check(f"T4 restricted, rho={rho}: no extra relation (E = 3N - 6), growth jams", r["extra_relations"] == 0 and r["stopped"],
          f"N={r['N']} E={r['E']}")

# ------------------------------------------------------------------ spectral dimension helper
def lap(P, E):
    N = len(P); A = sp.coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(N, N)); A = (A + A.T).tocsr()
    return (sp.diags(np.asarray(A.sum(1)).ravel()) - A).toarray(), A

def ds_heat(P, E, t1=2, t2=20):
    L, _ = lap(P, E); w = np.linalg.eigvalsh(L); N = len(P)
    t = np.geomspace(t1, t2, 25); Z = np.array([np.exp(-w * s).sum() / N for s in t]) - 1.0 / N
    return -2 * np.polyfit(np.log(t), np.log(Z), 1)[0]

# ------------------------------------------------------------------ T5 restricted spectral dimension
Pr, Er = cluster(3, 1500); P2c, E2c = cluster(2, 1500)
d3, d2 = ds_heat(Pr, Er), ds_heat(P2c, E2c)
check("T5 restricted rule: spectral dimension (heat kernel, t 2-20) far below the 2D control", d3 < 1.6 and d2 > 1.75,
      f"3D restricted {d3:.3f}, 2D {d2:.3f}")

# ------------------------------------------------------------------ first moments helper
def first_moment_ratios(P, E, D, q, sig_frac, ndir=12, seed=0):
    X = P - P.mean(0); R = np.linalg.norm(X, axis=1).max(); w = np.exp(-(X ** 2).sum(1) / (2 * (sig_frac * R) ** 2))
    g = np.random.default_rng(seed); dirs = g.normal(size=(ndir, D)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    Ls, _ = conn_lap(P, E, "translate I", 1); Lm, _ = conn_lap(P, E, "mirror I-2nn", D)
    def cen(L, qq, pol):
        out = []
        for u in dirs:
            ph = w * np.exp(1j * qq * (X @ u))
            if pol == "S":
                v = ph
            else:
                if pol == "L":
                    e = u
                else:
                    e = g.normal(size=D); e -= u * (u @ e); e /= np.linalg.norm(e)
                v = (ph[:, None] * e[None, :]).reshape(-1)
            v = v / np.linalg.norm(v); out.append(np.real(np.vdot(v, L @ v)))
        return np.mean(out)
    c0 = (cen(Ls, q, "S") - cen(Ls, 0, "S")) / q ** 2
    return c0, (cen(Lm, q, "T") - cen(Lm, 0, "T")) / q ** 2 / c0, (cen(Lm, q, "L") - cen(Lm, 0, "L")) / q ** 2 / c0

# ------------------------------------------------------------------ T6 restricted first moments
P4r, E4r = cluster(3, 4000)
c0, aT, aL = first_moment_ratios(P4r, E4r, 3, 0.9, 0.29, ndir=4)
check("T6 restricted 3D cluster N=4000, exact first moments at q=0.9: mirror c_T^2/c0^2 near 3/5, c_L^2/c0^2 near -1/5",
      0.50 < aT < 0.70 and -0.28 < aL < -0.12, f"c0^2={c0:.4f}, c_T^2/c0^2={aT:.4f}, c_L^2/c0^2={aL:.4f}")

# ------------------------------------------------------------------ T7 R3 as stated builds a 3D medium
Pf, Ef = fgrowth.grow(3, 2000)
r = np.linalg.norm(Pf - Pf.mean(0), axis=1); inner = r < 4.0
pf = inner.sum() * (np.pi / 6) / ((4 / 3) * np.pi * 4.0 ** 3)
check("T7 R3 as stated, 3D, N=2000: every copy still brings exactly 3 relations (E = 3N - 6)", len(Ef) == 3 * 2000 - 6,
      f"E={len(Ef)}")
check("T7 R3 as stated: dense packing (packing fraction inside radius 4 above 0.6; restricted rule ~0.46)", pf > 0.60,
      f"packing fraction {pf:.4f}")
dsf = ds_heat(Pf, Ef); Pr2, Er2 = cluster(3, 2000); dsr = ds_heat(Pr2, Er2)
check("T7 R3 as stated: spectral dimension ~3 (heat kernel, t 2-20), restricted rule ~1.2", dsf > 2.6 and dsr < 1.6,
      f"faithful {dsf:.3f}, restricted {dsr:.3f}")
Pf2, Ef2 = fgrowth.grow(2, 600)
deg2 = np.bincount(Ef2.ravel(), minlength=len(Pf2)); r2d = np.linalg.norm(Pf2 - Pf2.mean(0), axis=1)
check("T7 R3 as stated, 2D: the triangular lattice (core relation count 6)", abs(deg2[r2d < 0.5 * r2d.max()].mean() - 6) < 1e-12)

# ------------------------------------------------------------------ T8 trapping on the faithful medium
def kept(P, E, nsites=20):
    L, A = lap(P, E); w, U = np.linalg.eigh(L)
    rr = np.linalg.norm(P - P.mean(0), axis=1); order = np.argsort(rr)[:nsites]
    return np.mean([np.sum(U[c] ** 2 * np.sum(U[[c] + list(A[c].indices)] ** 2, axis=0)) for c in order])
kf, k2d = kept(Pf, Ef), kept(*cluster(2, 2000))
check("T8 trapping survives on the faithful medium: a kick keeps over 10x the 2D share within one relation",
      kf > 0.1 and kf > 10 * k2d, f"faithful {kf:.4f}, 2D {k2d:.4f}")

# ------------------------------------------------------------------ T9 general copy-rule no-go (external clock)
nb = star(3); z, D = 12, 3; worst = 0.0
for _ in range(200):
    a, b = rng.uniform(-2, 2, 2)
    Us = [a * np.outer(n, n) + b * (np.eye(3) - np.outer(n, n)) for n in nb]
    k = rng.normal(size=3); k /= np.linalg.norm(k)
    m2, aT, aL, c0, off = coeffs(nb, Us, k)
    worst = max(worst, abs(m2 - z * ((1 - a) + (D - 1) * (1 - b)) / D), abs(aT / c0 - (b * (D + 1) + a) / (D + 2)),
                abs(aL / c0 - (b * (D - 1) + 3 * a) / (D + 2)), off)
check("T9 vector family U = a nn + b (I - nn): m^2, c_T^2/c0^2, c_L^2/c0^2 follow the closed forms "
      "(so c_T = c_L = c0 forces a = b = 1, massless)", worst < 1e-12, f"max deviation {worst:.1e}")
sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.array([[1, 0], [0, -1]], complex)
lin = []
for th in (0.7, np.pi, 4.0):
    Us = [np.cos(th / 2) * np.eye(2) + 1j * np.sin(th / 2) * (n[0] * sx + n[1] * sy + n[2] * sz) for n in nb]
    kh = np.array([0.3, -0.5, 0.81]); kh /= np.linalg.norm(kh); kk = 1e-4
    Lk = sum(np.eye(2) - u * np.exp(1j * kk * (kh @ n)) for n, u in zip(nb, Us))
    ev = np.sort(np.linalg.eigvalsh((Lk + Lk.conj().T) / 2))
    lin.append(abs((ev[1] - ev[0]) / (2 * kk) - np.sin(th / 2) * z / D))
check("T9 spinor family exp(i t sigma.n/2): any gap comes with a term linear in |k| (slope sin(t/2) z/D)", max(lin) < 1e-6,
      f"max slope deviation {max(lin):.1e}")

# ------------------------------------------------------------------ T10 Euclidean reading: Proca only in D = 4
k8 = None
for D, expect in ((2, "down"), (3, "down"), (4, "proca"), (8, "two")):
    nb = star(D); Us = [U_rule("mirror", n) for n in nb]
    k = np.ones(D) / np.sqrt(D)
    m2, aT, aL, c0, off = coeffs(nb, Us, k)
    if expect == "down":
        ok = aT > 0 and aL < -1e-9; det = f"alpha_L/c0^2 = {aL / c0:+.4f}: longitudinal curves down, no rest frame"
    elif expect == "proca":
        ok = aT > 0 and abs(aL) < 1e-12 and abs(m2 / aT - 6) < 1e-12; det = f"alpha_L = {aL:.1e}, m^2/alpha = {m2 / aT:.12f}"
    else:
        ok = aL > 0 and abs(m2 / aT - 5) < 1e-12 and abs(m2 / aL - 10) < 1e-12; det = f"spin-1 m^2 {m2 / aT:.6f}, spin-0 m^2 {m2 / aL:.6f}"
    check(f"T10 D={D} mirror copy as a Euclidean action: {'pure spin-1 (Maxwell kinetic term + mass)' if expect == 'proca' else 'not pure spin-1'}",
          ok, det)
v4 = star(4); Us4 = np.array([U_rule("mirror", n) for n in v4])
D4b = np.array([[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1], [0, 0, 1, 1]], float) / S2
B4 = 2 * np.pi * np.linalg.inv(D4b).T
f = np.stack(np.meshgrid(*[np.arange(12) / 12] * 4, indexing="ij"), -1).reshape(-1, 4)
low = np.concatenate([np.linalg.eigvalsh(24 * np.eye(4)[None] - np.einsum("kz,zij->kij", np.cos((f[i:i + 5000] @ B4) @ v4.T), Us4))[:, 0]
                      for i in range(0, len(f), 5000)])
kt = np.array([0.03, -0.02, 0.01, 0.04]); w4 = np.linalg.eigvalsh(24 * np.eye(4) - np.einsum("z,zij->ij", np.cos(v4 @ kt), Us4))
check("T10 D4 lattice: the k=0 value 12 is the global band minimum; transverse branch 12 + 2k^2 at small k",
      low.min() > 12 - 1e-9 and abs(w4[-1] - (12 + 2 * kt @ kt)) < 1e-4, f"grid min {low.min():.9f}, transverse {w4[-1]:.8f} vs {12 + 2 * kt @ kt:.8f}")

# ------------------------------------------------------------------ T11 the 4D medium built by R3 as stated
cache = os.path.join(SUB, "faithful_D4_N3000.npz")
if os.path.exists(cache):
    zc = np.load(cache); P4, E4 = zc["P"], zc["E"]
else:
    P4, E4 = fgrowth_nd.grow(4, 3000, verbose=False)
check("T11 R3 as stated, 4D, N=3000: mean relation count 8 (isostatic, 2D)", abs(2 * len(E4) / len(P4) - 8) < 0.01,
      f"mean {2 * len(E4) / len(P4):.4f}, E={len(E4)}")
c0, aT, aL = first_moment_ratios(P4, E4, 4, 0.4, 0.3)
check("T11 on that 4D medium the mirror copy has Maxwell's kinetic term: longitudinal ~ 0, transverse ~ 2/3",
      abs(aL) < 0.05 and 0.55 < aT < 0.80, f"c0^2={c0:.3f}, alpha_T/c0^2={aT:.3f}, alpha_L/c0^2={aL:+.3f}")

# ------------------------------------------------------------------ T12 R3 as stated on 3-spheres
r = sphere_f.grow(PHI)
check("T12 R3 as stated, rho=phi: the 600-cell still forms and closes (120 copies, 720 relations, degree 12)",
      r["N"] == 120 and r["E"] == 720 and r["min_degree"] == r["max_degree"] == 12 and r["stopped"],
      f"N={r['N']} E={r['E']} degree {r['min_degree']}..{r['max_degree']}")
r = sphere_f.grow(2.0)
check("T12 R3 as stated, rho=2: no extra relation (E = 3N - 6)", r["extra_relations"] == 0 and r["stopped"], f"N={r['N']} E={r['E']}")

print(f"\n{COUNT} checks, {len(FAILS)} failed, {time.time() - t0:.1f} s")
if FAILS:
    print("FAILED: " + "; ".join(FAILS))
    sys.exit(1)
