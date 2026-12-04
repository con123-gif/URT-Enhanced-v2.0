"""Lead review of redteam.omega_m_look_elsewhere (P5.1): independent re-derivation.

Written from the result's Statement only, with different methods from the reviewed certificate:
  A1  spectrum: python-flint fmpq_mat characteristic polynomial, factored over Q (reviewed: rank-nullity by hand,
      sympy as cross-check);
  A4  |Aut G13|: a structural proof (centre unique, twin relation preserved, quotient C6) giving |Aut| <= 64*12,
      plus an exact check that all 64*12 candidate permutations are automorphisms (reviewed: backtracking, VF2);
  A5  irreducibility of E5: Clifford/Mackey argument (six distinct sign characters of (Z2)^6 permuted transitively),
      plus the character norm over the 768 permutations constructed here;
  C   look-elsewhere: an enumeration and an exact interval-union measure written from scratch with Fractions.
Exits non-zero on any failure. No measured value is an input; the final block only re-does the z-score arithmetic
of the result's comparison section.
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations

FAIL = []


def need(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        FAIL.append(msg)


# ---------- G13 from the Statement: centre 0 joined to ring 1..12; ring = circulant C12(1,5) ----------
N = 13
adj = [[0] * N for _ in range(N)]
for i in range(1, N):
    adj[0][i] = adj[i][0] = 1
for r in range(12):
    for k in (1, 5):
        a, b = 1 + r, 1 + (r + k) % 12
        adj[a][b] = adj[b][a] = 1

# cross-check with the repository's own graph module, if importable
try:
    sys.path.insert(0, "../../..")
    from newtons_cathedral import graph as G

    A = G.adjacency()
    need(all(int(A[i][j]) == adj[i][j] for i in range(N) for j in range(N)),
         "adjacency equals newtons_cathedral.graph.adjacency()")
except Exception as e:  # numpy missing etc.: the Statement's definition stands on its own
    print(f"note: repository graph module not importable here ({e!r}); using the Statement's definition")

deg = [sum(row) for row in adj]
Lap = [[(deg[i] if i == j else 0) - adj[i][j] for j in range(N)] for i in range(N)]

# ---------- A1: spectrum via flint charpoly ----------
try:
    import flint

    M = flint.fmpq_mat(N, N, [Lap[i][j] for i in range(N) for j in range(N)])
    cp = M.charpoly()
    x = flint.fmpq_poly([0, 1])
    target = x * (x - 3) ** 2 * (x - 5) ** 6 * (x - 7) ** 2 * (x - 9) * (x - 13)
    need(cp == target, "A1 charpoly(L) = x (x-3)^2 (x-5)^6 (x-7)^2 (x-9) (x-13)  [python-flint]")
except ImportError:
    import sympy

    X = sympy.Symbol("x")
    cp = sympy.Matrix(Lap).charpoly(X).as_expr()
    need(sympy.expand(cp - X * (X - 3) ** 2 * (X - 5) ** 6 * (X - 7) ** 2 * (X - 9) * (X - 13)) == 0,
         "A1 charpoly(L) (sympy fallback)")
mult = {0: 1, 3: 2, 5: 6, 7: 2, 9: 1, 13: 1}

# A2: dimensions realised by unions of complete eigenspaces; the dim-4 unions
dims = set()
four = []
ev = sorted(mult)
for r in range(1, len(ev) + 1):
    for S in combinations(ev, r):
        d = sum(mult[s] for s in S)
        dims.add(d)
        if d == 4:
            four.append(set(S))
need(dims == set(range(1, 14)), "A2 unions of eigenspaces realise every dimension 1..13 (so every k/13)")
claimed = [{3, 7}, {0, 3, 9}, {0, 3, 13}, {0, 7, 9}, {0, 7, 13}, {3, 9, 13}, {7, 9, 13}]
need(sorted(map(sorted, four)) == sorted(map(sorted, claimed)), f"A2 exactly the seven dim-4 unions {claimed}")
need({0, 3, 5} not in four, "A2 no complete-eigenspace union has spectrum (0,3,3,5) (E5 has dim 6)")

# ---------- A4: automorphism group, structural count ----------
# (i) the centre is the unique vertex of degree 12 -> fixed by every automorphism.
need(deg[0] == 12 and all(deg[i] == 5 for i in range(1, N)), "A4 centre unique of degree 12; ring 4-regular (+centre)")
# (ii) twins = ring vertices with equal open neighbourhoods; automorphisms preserve this relation.
nb = [frozenset(j for j in range(N) if adj[i][j]) for i in range(N)]
twin_classes = {}
for i in range(1, N):
    twin_classes.setdefault(nb[i], []).append(i)
classes = sorted(sorted(c) for c in twin_classes.values())
need(len(classes) == 6 and all(len(c) == 2 and c[1] - c[0] == 6 for c in classes),
     "A4 twin classes are exactly the six pairs {i, i+6}")
# (iii) quotient graph on the six classes is a 6-cycle (each class adjacent to exactly two classes, connected)
cid = {v: k for k, c in enumerate(classes) for v in c}
Q = [[0] * 6 for _ in range(6)]
for a in range(1, N):
    for b in range(1, N):
        if adj[a][b]:
            Q[cid[a]][cid[b]] = 1
complete = all(adj[a][b] == Q[cid[a]][cid[b]] for a in range(1, N) for b in range(1, N) if cid[a] != cid[b])
need(complete and all(sum(r) == 2 for r in Q) and all(Q[k][k] == 0 for k in range(6)),
     "A4 classes joined completely or not at all; quotient 2-regular")
seen, st = {0}, [0]
while st:
    u = st.pop()
    for w in range(6):
        if Q[u][w] and w not in seen:
            seen.add(w)
            st.append(w)
need(len(seen) == 6, "A4 quotient connected, hence C6; so |Aut G13| <= |D6| * 2^6 = 768")
# order the classes around the cycle
cyc = [0]
while len(cyc) < 6:
    nxt = [w for w in range(6) if Q[cyc[-1]][w] and w not in cyc]
    cyc.append(nxt[0])
D6 = []
for s in range(6):
    for refl in (False, True):
        D6.append({cyc[t]: cyc[((-t if refl else t) + s) % 6] for t in range(6)})
autos = []
for g in D6:
    for bits in range(64):
        p = [0] * N
        for k, c in enumerate(classes):
            img = classes[g[k]]
            swap = (bits >> k) & 1
            p[c[0]], p[c[1]] = (img[1], img[0]) if swap else (img[0], img[1])
        autos.append(tuple(p))
need(len(set(autos)) == 768, "A4 768 distinct candidate permutations")
need(all(adj[p[i]][p[j]] == adj[i][j] for p in autos for i in range(N) for j in range(N)),
     "A4 all 768 are automorphisms: |Aut G13| = 768 = 2^8 * 3")
need(768 % 5 != 0, "A4 5 does not divide 768 -> every homomorphism A5 -> Aut G13 is trivial")

# ---------- A5: E5 = span{e_i - e_{i+6}} irreducible ----------
vecs = []
for c in classes:
    v = [0] * N
    v[c[0]], v[c[1]] = 1, -1
    vecs.append(v)
need(all(sum(Lap[i][j] * v[j] for j in range(N)) == 5 * v[i] for v in vecs for i in range(N)),
     "A5 each e_i - e_{i+6} is an L-eigenvector with eigenvalue 5 (6 of them, = mult 5)")
# character on E5 in the basis vecs: monomial matrix; chi(p) = sum over fixed classes of the sign
chi2 = 0
for p in autos:
    ch = 0
    for c in classes:
        if p[c[0]] == c[0]:
            ch += 1
        elif p[c[0]] == c[1]:
            ch -= 1
    chi2 += ch * ch
need(Fr(chi2, 768) == 1, "A5 <chi_E5, chi_E5> = 1 over the 768 automorphisms: E5 absolutely irreducible")
# Mackey view: the 64 twin swaps act on vec_k by the sign character eps_k; the six characters are distinct and the
# quotient D6 permutes them transitively -> irreducible. Fixed space of the whole group on E5 is then 0.
need(Fr(sum(sum(1 if p[c[0]] == c[0] else (-1 if p[c[0]] == c[1] else 0) for c in classes) for p in autos), 768) == 0,
     "A5 Aut-fixed subspace of E5 is 0: no invariant line l, no symmetry selects the K4 block")

# ---------- C: look-elsewhere enumeration from scratch ----------
GAMMA = Fr(1, 81)
S10 = [3, 4, 5, 6, 9, 12, 13, 20, 30, 60]
S7 = [3, 5, 12, 13, 20, 30, 60]
LO, HI = Fr(1, 5), Fr(2, 5)


def bare(S):
    out = set()
    for a in S:
        for b in S:
            if a < b:
                out.add(Fr(a, b))
            out.add(Fr(a, a + b))
    return {v for v in out if 0 < v < 1}


def dressed(S):
    F1 = bare(S)
    out = set(F1)
    for r in F1:
        for k in (-2, -1, 1, 2):
            out.add(r * (1 + k * GAMMA))
    return {v for v in out if 0 < v < 1}


def radius(vals):
    pts = sorted(vals)
    best = Fr(0)
    # endpoints
    for e in (LO, HI):
        best = max(best, min(abs(e - v) for v in pts))
    # gaps intersecting W: the worst point is the midpoint, if inside W
    for u, w in zip(pts, pts[1:]):
        m = (u + w) / 2
        if LO <= m <= HI:
            best = max(best, (w - u) / 2)
    return best


def p_hit(vals, s):
    ivs = sorted((max(LO, v - s), min(HI, v + s)) for v in vals if v + s >= LO and v - s <= HI)
    tot, cur_a, cur_b = Fr(0), None, None
    for a, b in ivs:
        if cur_b is None or a > cur_b:
            if cur_b is not None:
                tot += cur_b - cur_a
            cur_a, cur_b = a, b
        else:
            cur_b = max(cur_b, b)
    if cur_b is not None:
        tot += cur_b - cur_a
    return tot / (HI - LO)


claims = {
    ("S10", "F1"): (77, 19, Fr(1, 72), (0.942, 0.688, 0.345, 0.180)),
    ("S10", "F2"): (384, 91, Fr(43, 5832), (1.0, 0.976, 0.899, 0.629)),
    ("S7", "F1"): (49, 13, Fr(1, 48), (0.798, 0.548, 0.240, 0.120)),
    ("S7", "F2"): (245, 60, Fr(47, 3888), (0.979, 0.879, 0.745, 0.477)),
}
fams = {}
for sname, S in (("S10", S10), ("S7", S7)):
    for fname, f in (("F1", bare), ("F2", dressed)):
        vals = f(S)
        fams[(sname, fname)] = vals
        n_all, n_w, rho_c, ph_c = claims[(sname, fname)]
        inW = sum(1 for v in vals if LO <= v <= HI)
        rho = radius(vals)
        need(len(vals) == n_all and inW == n_w, f"C {sname}/{fname}: {len(vals)} values in (0,1), {inW} in W "
             f"(claimed {n_all}, {n_w})")
        need(rho == rho_c, f"C {sname}/{fname}: covering radius {rho} (claimed {rho_c})")
        need(p_hit(vals, rho) == 1 and p_hit(vals, rho - Fr(1, 10**9)) < 1, f"C {sname}/{fname}: radius sharp")
        got = tuple(p_hit(vals, Fr(s)) for s in ("0.010", "0.005", "0.002", "0.001"))
        need(all(abs(float(g) - c) <= 0.0005 + 1e-12 for g, c in zip(got, ph_c)),
             f"C {sname}/{fname}: P_hit = {[round(float(g), 4) for g in got]} (claimed {list(ph_c)})")
F1 = fams[("S10", "F1")]
need(Fr(4, 13) in F1 and Fr(6, 19) in F1 and Fr(332, 1053) in fams[("S10", "F2")],
     "C the rules reproduce 4/13, 6/19 and 332/1053")
need(Fr(332, 1053) - Fr(4, 13) == Fr(8, 1053) and Fr(6, 19) - Fr(332, 1053) == Fr(10, 20007),
     "B exact differences 8/1053 and 10/20007")
need(Fr(4, 13) * (1 + 2 * GAMMA) == Fr(332, 1053) and Fr(4, 13) * GAMMA == Fr(4, 1053),
     "C ladder (4/13)(1+k/81) has step 4/1053")

# ---------- comparison-section arithmetic only (values quoted by the reviewed result, not inputs upstream) ----------
bands = {"Planck": (0.315, 0.007), "DESI_BAO": (0.2975, 0.0086), "DESI_CMB": (0.3027, 0.0036)}
zc = {"Planck": (-1.044, 0.041, 0.113), "DESI_BAO": (1.185, 2.069, 2.127), "DESI_CMB": (1.387, 3.497, 3.636)}
phit_c = {"Planck": (0.828, 0.996), "DESI_BAO": (0.909, 1.0), "DESI_CMB": (0.557, 0.962)}
n1s_c = {"Planck": (2, 9), "DESI_BAO": (3, 17), "DESI_CMB": (2, 8)}
F2 = fams[("S10", "F2")]
for k, (mu, s) in bands.items():
    z = tuple((float(v) - mu) / s for v in (Fr(4, 13), Fr(332, 1053), Fr(6, 19)))
    need(all(abs(a - c) < 0.0015 for a, c in zip(z, zc[k])), f"D z = (value - mu)/sigma for {k}: {[round(t, 3) for t in z]}")
    S, MU = Fr(str(s)), Fr(str(mu))
    ph = (p_hit(F1, S), p_hit(F2, S))
    need(all(abs(float(a) - c) <= 0.0005 + 1e-12 for a, c in zip(ph, phit_c[k])),
         f"D P_hit(sigma_{k}) F1/F2 = {[round(float(a), 4) for a in ph]} (claimed {list(phit_c[k])})")
    n1 = (sum(1 for v in F1 if abs(v - MU) <= S), sum(1 for v in F2 if abs(v - MU) <= S))
    need(n1 == n1s_c[k], f"D members within 1 sigma of {k}: F1 {n1[0]}, F2 {n1[1]} (claimed {n1s_c[k]})")
print(f"\nwhere: sandbox; checks failed: {len(FAIL)}")
sys.exit(1 if FAIL else 0)
