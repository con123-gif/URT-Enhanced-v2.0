"""Lead review certificate for s1.v61_ptie_transfer_matrix (W18 item 4).

Independent of the author's code (no s1 module imported or run). Route:
  R1 anchor: project the archived v61 Wilson operator at flat links onto spatially constant fields by an explicit
     averaging isometry (not the author's slicing), and read off a0 - P- T - P+ T^-1 and gamma5 gamma0.
  R2 ring identities: symbolic sympy determinants (berkowitz) of one 2N x 2N copy for N = 1..7, both wraps,
     compared with Tr T^N and Tr (-1)^F T^N as polynomials (author: integer grid + flint).
  R3 Fock: own Jordan-Wigner build of c_u, c_chi; B^T D B against the stated matrix.
  R4 spectrum / positivity / H by algebra (even-block det and trace; Newton sums), not by Descartes inertia.
  R5 twisted mass: U^-1 X U on the 2x2 copy and on the full 24-dim sector at N = 6, symbolically.
Exits non-zero on failure.
"""
import importlib.util, sys, time
from fractions import Fraction as Fr
from pathlib import Path
import numpy as np
import sympy as sp

t0 = time.time()
N_OK = 0
def ok(c, m):
    global N_OK
    if not c:
        print("FAIL:", m); sys.exit(1)
    N_OK += 1; print("ok  :", m)

REPO = Path(__file__).resolve().parents[3]
SRC = REPO / "research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py"
spec = importlib.util.spec_from_file_location("v61_lead_review", SRC)
v61 = importlib.util.module_from_spec(spec); sys.modules[spec.name] = v61; spec.loader.exec_module(v61)

# ---------------- R1 anchor
print("== R1: native anchor by averaging isometry ==")
gam, g5 = v61.gamma_matrices()
g0 = np.array(gam[0]); g5 = np.array(g5)
ok(np.allclose(g0 @ g0, np.eye(4)) and np.allclose(g5 @ g5, np.eye(4)) and np.allclose(g0 @ g5, -g5 @ g0),
   "v61 gamma0, gamma5: involutions, anticommuting")
s1 = np.array([[0, 1], [1, 0]]); s3 = np.diag([1, -1])
ok(np.array_equal(g0, np.kron(s1, np.eye(2))) and np.array_equal(g5 @ g0, np.kron(s3 @ s1, np.eye(2))),
   "gamma0 = s1 (x) 1_2 and gamma5 gamma0 = (s3 s1) (x) 1_2: two identical 2x2 copies")
SITES = v61.SITES; ns = len(SITES); nd = len(v61.DIRECTIONS); NT = v61.NT
Dw = np.array(v61.wilson_operator_from_links(np.ones((ns, nd), complex)))
M = Fr(v61.M_EXACT); a0 = 1 - M
best = None
for layout in ("site_major", "spin_major"):
    V = np.zeros((4 * ns, 4 * NT))
    for i, s in enumerate(SITES):
        t = s[0]
        for al in range(4):
            row = 4 * i + al if layout == "site_major" else al * ns + i
            V[row, al * NT + t] = 1 / np.sqrt(ns // NT)
    if not np.allclose(V.T @ V, np.eye(4 * NT)):
        continue
    Y = V.T @ (Dw - float(M) * np.eye(4 * ns)) @ V
    inv = np.allclose((np.eye(4 * ns) - V @ V.T) @ Dw @ V, 0, atol=1e-12)
    T = np.zeros((NT, NT)); 
    for t in range(NT - 1): T[t, t + 1] = 1
    T[NT - 1, 0] = -1
    Pm = (np.eye(4) - g0) / 2; Pp = (np.eye(4) + g0) / 2
    for TT in (T, T.T):
        cand = float(a0) * np.eye(4 * NT) - np.kron(Pm, TT) - np.kron(Pp, TT.T)
        if inv and np.allclose(Y, cand, atol=1e-12):
            best = (layout, TT is T)
ok(best is not None, f"p = 0 is D_W-invariant and D_W - M = a0 - P- T - P+ T^-1 there (layout {best}, a0 = 1 - M_EXACT)")
ok(0 < a0 < 1, "0 < a0 < 1 at the archived M")

# ---------------- R2 ring identities
print("== R2: ring identities, symbolic ==")
a, e, r, z = sp.symbols("a e0 r_t z")
S1 = sp.Matrix([[0, 1], [1, 0]]); S3 = sp.Matrix([[1, 0], [0, -1]]); I2 = sp.eye(2)
A = a * I2 + e * S3 * S1
Pp = (I2 + S1) / 2; Pm = (I2 - S1) / 2
def ring(N, wrap):
    T = sp.zeros(N, N)
    for t in range(N - 1): T[t, t + 1] = 1
    T[N - 1, 0] += wrap
    return sp.kronecker_product(A, sp.eye(N)) - r * sp.kronecker_product(Pm, T) - r * sp.kronecker_product(Pp, T.T)
from sympy.polys.matrices import DomainMatrix
def pdet(Mx):
    dm = DomainMatrix.from_Matrix(Mx).convert_to(sp.QQ[a, e, r])
    return sp.expand(dm.det().as_expr() if hasattr(dm.det(), "as_expr") else dm.domain.to_sympy(dm.det()))
TM = sp.Matrix([[a**2, 0, 0, -a*e], [0, a*r, 0, 0], [0, 0, a*r, 0], [-a*e, 0, 0, r**2 + e**2]])  # |00>,|01>,|10>,|11>
F = sp.diag(1, -1, -1, 1)
P = sp.eye(4)
for N in range(1, 9):
    P = (P * TM).expand()
    dAP = pdet(ring(N, -1))
    dP = pdet(ring(N, +1))
    ok(sp.expand(dAP - P.trace()) == 0, f"N={N}: det X_N(AP) = Tr T^N (polynomial identity)")
    ok(sp.expand(dP - (F * P).trace()) == 0, f"N={N}: det X_N(P) = Tr (-1)^F T^N (polynomial identity)")

# ---------------- R3 Fock
print("== R3: own Jordan-Wigner Fock build ==")
sm = sp.Matrix([[0, 1], [0, 0]])  # annihilator on |0>,|1> ordered (0,1): sm|1> = |0>
cu = sp.kronecker_product(sm, I2); cx = sp.kronecker_product(S3, sm)
for X_, Y_, nm in ((cu, cu, "cu cu"), (cx, cx, "cx cx")):
    ok(X_ * Y_ == sp.zeros(4), f"CAR {nm} = 0")
ok(cu * cx.T + cx.T * cu == sp.zeros(4) and cu * cu.T + cu.T * cu == sp.eye(4) and cx * cx.T + cx.T * cx == sp.eye(4),
   "CAR anticommutators")
Nop = cu.T * cu + cx.T * cx
D = sp.diag(*[a**2 * (r / a)**int(Nop[i, i]) for i in range(4)])
B = sp.eye(4) - (e / a) * cx * cu
ok((B - (sp.eye(4) - (e / a) * cx * cu)).is_zero_matrix and (cx * cu) ** 2 == sp.zeros(4), "B = exp(-(e0/a) c_chi c_u) (nilpotent pair)")
TT = sp.simplify(B.T * D * B)
ok(sp.simplify(TT - TM) == sp.zeros(4), "B^T D B equals the stated T (|n_u n_chi> order, this JW convention)")
Q = cu.T * cu - cx.T * cx
ok(TM * F == F * TM and TM * Q == Q * TM and TM == TM.T, "T symmetric, conserves (-1)^F and n_u - n_chi")

# ---------------- R4 spectrum, positivity, H
print("== R4: spectrum = pole; positivity; H ==")
Ev = sp.Matrix([[a**2, -a*e], [-a*e, r**2 + e**2]])
ok(sp.expand(Ev.det() - (a*r)**2) == 0 and sp.expand(Ev.trace() - (a**2 + r**2 + e**2)) == 0, "even block: det (a r)^2, trace a^2 + r^2 + e0^2")
detXz = sp.expand(sp.Matrix(A - r*Pm*z - r*Pp/z).det() * z) / z
ok(sp.simplify(detXz - (a**2 + r**2 + e**2 - a*r*(z + 1/z))) == 0, "det X(z) = a^2 + r^2 + e0^2 - a r (z + 1/z)")
lam = sp.symbols("lam")
chi_even = (lam * sp.eye(2) - Ev).det()
ok(sp.simplify(chi_even.subs(lam, a*r*z) + a*r*z*detXz) == 0, "chi_even(a r z) = -a r z det X(z): tau+- = a r z0^{+-1}")
p = sp.symbols("p", real=True)
ok(sp.simplify(sp.expand(detXz.subs(z, sp.exp(sp.I*p)).rewrite(sp.cos)) - (a**2 + r**2 - 2*a*r*sp.cos(p) + e**2)) == 0,
   "det X(e^{ip}) = E(p)^2 + e0^2")
# positivity: even block PD iff a r != 0 (det > 0, trace > 0); odd block a r 1_2; hence T > 0 iff a r > 0
for (av, ev, rv, want) in ((Fr(1, 2), Fr(1, 3), 1, True), (Fr(-1, 2), 2, 1, False), (-2, Fr(1, 7), Fr(-3, 2), True), (0, 1, 1, False), (3, 0, Fr(-1, 5), False)):
    Mv = TM.subs({a: av, e: ev, r: rv})
    pd = all(Mv[:k, :k].det() > 0 for k in range(1, 5)) if Mv[0, 0] != 0 else False
    # Sylvester in the permuted basis (even block first) to avoid ordering artefacts
    perm = Mv.extract([0, 3, 1, 2], [0, 3, 1, 2])
    pd2 = all(perm[:k, :k].det() > 0 for k in range(1, 5))
    ok(pd2 == want == (av * rv > 0), f"T > 0 iff a r > 0 at (a, e0, r_t) = ({av}, {ev}, {rv}): {pd2}")
ok(TM.subs({a: -a, e: -e, r: -r}) == TM, "T invariant under (a, e0, r_t) -> -(a, e0, r_t)")
Ech = sp.symbols("E1")
# with z0 = e^{E1}: z0 + 1/z0 = (a^2+r^2+e^2)/(a r)  <=>  2 a r (cosh E1 - 1) = (a - r)^2 + e0^2
ok(sp.expand(2*a*r*((a**2 + r**2 + e**2)/(2*a*r) - 1) - ((a - r)**2 + e**2)) == 0, "2 a r (cosh E1 - 1) = (a - r)^2 + e0^2")
ok(sp.expand(Ev.det() - (a*r)**2) == 0, "H = -ln(T/tau+) spectrum {0, E1, E1, 2E1} follows: tau+ tau- = (a r)^2, so tau-/tau+ = (a r/tau+)^2")
import mpmath as mp
mp.mp.dps = 50
a0m = mp.mpf(a0.numerator) / a0.denominator
want = ["1.5651368191", "1.6745663271", "2.2692692723", "4.8248484965"]
for ev, w in zip((0, mp.mpf(1)/3, 1, 5), want):
    E1 = mp.acosh((a0m**2 + 1 + ev**2) / (2*a0m))
    ok(mp.nstr(E1, 11, strip_zeros=False).startswith(w), f"archived point r_t = 1, e0 = {mp.nstr(ev,5)}: E1 = {mp.nstr(E1, 12)} (RESULT {w}...)")
ok(abs(mp.acosh((a0m**2 + 1) / (2*a0m)) - mp.log(1/a0m)) < mp.mpf(10)**-45, "e0 = 0: E1 = ln(r_t/a0)")
# eps-tie teeth: A_eps = a + e0 g5 on-site
Aeps = a * I2 + e * S3
TE = sp.Matrix([[a**2, 0, 0, -a*e], [0, a*r, 0, 0], [0, 0, a*r, 0], [a*e, 0, 0, r**2 - e**2]])
def ringE(N, wrap):
    T = sp.zeros(N, N)
    for t in range(N - 1): T[t, t + 1] = 1
    T[N - 1, 0] += wrap
    return sp.kronecker_product(Aeps, sp.eye(N)) - r * sp.kronecker_product(Pm, T) - r * sp.kronecker_product(Pp, T.T)
PE = sp.eye(4)
for N in range(1, 7):
    PE = (PE * TE).expand()
    ok(sp.expand(pdet(ringE(N, -1)) - PE.trace()) == 0 and sp.expand(pdet(ringE(N, 1)) - (F * PE).trace()) == 0,
       f"eps-tie N={N}: both ring identities with the stated non-symmetric T_eps")
ok(TE != TE.T and sp.expand(TE[2:4, 2:4].trace() if False else TE[0, 0] + TE[3, 3] - (a**2 + r**2 - e**2)) == 0,
   "T_eps not symmetric for a e0 != 0; even trace a^2 + r^2 - e0^2")
detE1 = sp.expand(sp.Matrix(Aeps - r*Pm - r*Pp).det())
ok(sp.factor(detE1) == sp.factor((a - r)**2 - e**2) or sp.expand(detE1 - ((a - r)**2 - e**2)) == 0,
   "eps-tie det X(1) = (a - r_t)^2 - e0^2: gap closes at |e0| = |a - r_t|")

# ---------------- R5 twisted mass
print("== R5: twisted mass ==")
U = (I2 + sp.I * S1) / sp.sqrt(2)
Ui = U.inv()
ok(sp.simplify(U * U.H) == I2 and sp.simplify(U * Pp - Pp * U) == sp.zeros(2) and sp.simplify(Ui * S3 * S1 * U - sp.I * S3) == sp.zeros(2),
   "U unitary, [U, P+-] = 0, U^-1 g5 g0 U = i g5 (g5 = s3 per copy)")
Xc = ring(6, -1)
Uf = sp.kronecker_product(sp.kronecker_product(U, sp.eye(6)), I2)  # copy (x) site, then (x) 1_2 for the second copy
X24 = sp.kronecker_product(Xc, I2)
T6 = sp.zeros(6, 6)
for t in range(5): T6[t, t + 1] = 1
T6[5, 0] = -1
Xtm = sp.kronecker_product(sp.kronecker_product(a * I2 + sp.I * e * S3, sp.eye(6)) - r * sp.kronecker_product(Pm, T6) - r * sp.kronecker_product(Pp, T6.T), I2)
ok((Uf.H * X24 * Uf - Xtm).applyfunc(sp.nsimplify).applyfunc(sp.expand) == sp.zeros(24), "U^-1 X U = (a + i e0 g5) - r P- T - r P+ T^-1 on the 24-dim sector")
d6 = pdet(Xc)
ok(sp.expand(d6**2 - ((TM**6).trace())**2) == 0, "(vi) det X_sector = (det one copy)^2 = (Tr T^6)^2 identically")
print(f"OK: all {N_OK} checks passed, {time.time() - t0:.1f} s (sandbox)")
