#!/usr/bin/env python3
"""Scout sandbox check for literature/wilson_rp_transfer_matrix.md.

A literature sanity check, NOT a registered team certificate. Exact (sympy), generic Wilson-time-difference model,
not the archived v61 operator. It checks the Dirac-algebra facts the note relies on:

 1. (r*1 - g0) has eigenvalues r-1, r+1 (each twice); it is rank-deficient (a multiple of a projector P-/+)
    iff r^2 = 1. This is the algebraic core of "the factors 1 +- g0 provide the unique choice" (EKM 1997).
 2. p = 0 Wilson time difference with a time-local insertion X that anticommutes with g0, X^2 = s e^2:
        D(z) = a*1 + X - r_t (z P- + z^-1 P+),
        det D(z) = ((a - r_t/z)(a - r_t z) - s e^2)^2,
    so the pole pair obeys z + 1/z = (a^2 + r_t^2 - s e^2)/(a r_t). With a = 1+M, r_t = 1 this is
    cosh E = 1 + (M^2 - s e^2)/(2(1+M)) (EKM eq. 4.4 structure; e = 0 gives e^E = 1+M, EKM eq. 4.8).
    X = e g5g0 (s = -1) and X = i mu g5 (twisted mass, s = -1) give the same p = 0 relation; X = e g5 (s = +1)
    gives the minus sign. These reproduce the forms of s1's P1.3c P-tie and eps-tie relations.
 3. Hamiltonian reading (term psibar X psi -> psi^dag g0 X psi): g0(e g5g0) = -e g5 (axial charge density, mu5-type),
    g0(i mu g5) = i mu g0g5 (pseudoscalar density, twisted mass). Both Hermitian; g0(e g5) is anti-Hermitian.
 4. Continuum one-particle spectra along p = p e_z: alpha_z p + beta m + i mu beta g5 -> +-sqrt(p^2+m^2+mu^2);
    alpha_z p + beta m - e g5 -> +-sqrt((p+e)^2+m^2), +-sqrt((p-e)^2+m^2). Equal at p = 0 only.
 5. g5-hermiticity: g5 X g5 = X^dag for X = e g5g0 and X = e g5 (e real); fails for X = i mu g5 (one flavour).
 2b. r_t -> -r_t sends the p = 0 pole pair z to -z (the (-1)^t states).
 6. psi -> g5 psi, psibar -> -psibar g5 maps (r - g_mu) to (-r - g_mu) and the scalar m to -m, and it is
    compatible with Theta psi = psibar g0 (matrix identity g0 g5 = -g5 g0, g5 Hermitian).
Runs every check and exits non-zero if any fails.
"""
import sys

import sympy as sp

FAILS = []
N = 0


def check(name, cond):
    global N
    N += 1
    ok = bool(cond)
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        FAILS.append(name)


I2, Z2 = sp.eye(2), sp.zeros(2)
sx = sp.Matrix([[0, 1], [1, 0]])
sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
sz = sp.Matrix([[1, 0], [0, -1]])


def blk(a, b, c, d):
    return sp.Matrix(sp.BlockMatrix([[a, b], [c, d]]))


# Euclidean Hermitian gammas, Dirac basis: g0 = beta, g_k = [[0, -i s_k], [i s_k, 0]], g5 = [[0, 1], [1, 0]]
g0 = blk(I2, Z2, Z2, -I2)
gk = [blk(Z2, -sp.I * s, sp.I * s, Z2) for s in (sx, sy, sz)]
g5 = blk(Z2, I2, I2, Z2)
one = sp.eye(4)
gam = [g0] + gk
for i, A in enumerate(gam + [g5]):
    check(f"gamma {i} Hermitian, squares to 1", A.H == A and A * A == one)
for i in range(4):
    for j in range(i + 1, 4):
        check(f"{{g{i}, g{j}}} = 0", gam[i] * gam[j] + gam[j] * gam[i] == sp.zeros(4))
    check(f"{{g5, g{i}}} = 0", g5 * gam[i] + gam[i] * g5 == sp.zeros(4))

Pp, Pm = (one + g0) / 2, (one - g0) / 2
check("P+ and P- are complementary orthogonal projectors", Pp * Pp == Pp and Pm * Pm == Pm and Pp * Pm == sp.zeros(4))

# 1. rank of the temporal hop
r = sp.symbols("r", real=True)
ev = (r * one - g0).eigenvals()
check("eig(r - g0) = {r-1: 2, r+1: 2}", ev == {r - 1: 2, r + 1: 2})
check("det(r - g0) = (r^2 - 1)^2, rank-deficient iff r^2 = 1", sp.expand((r * one - g0).det() - (r**2 - 1) ** 2) == 0)
check("r = 1: 1 - g0 = 2 P-; r = -1: -1 - g0 = -2 P+", one - g0 == 2 * Pm and -one - g0 == -2 * Pp)

# 2. p = 0 pole relation for each insertion
a, rt, e, mu, z, M = sp.symbols("a r_t e mu z M", nonzero=True)
inserts = {
    "P-tie  X = e g5g0": (e * g5 * g0, e, -1),
    "eps    X = e g5": (e * g5, e, +1),
    "twist  X = i mu g5": (sp.I * mu * g5, mu, -1),
}
for name, (X, c, s) in inserts.items():
    check(f"{name}: {{X, g0}} = 0 and X^2 = {s:+d} c^2", X * g0 + g0 * X == sp.zeros(4) and sp.expand(X * X - s * c**2 * one) == sp.zeros(4))
    D = a * one + X - rt * (z * Pm + Pp / z)
    target = ((a - rt / z) * (a - rt * z) - s * c**2) ** 2
    check(f"{name}: det D(z) = ((a - r_t/z)(a - r_t z) - s c^2)^2", sp.simplify(sp.expand(D.det() - target)) == 0)
    lin = sp.expand(z * ((a - rt / z) * (a - rt * z) - s * c**2))
    pair = sp.expand(-a * rt * (z**2 - (a**2 + rt**2 - s * c**2) / (a * rt) * z + 1))
    check(f"{name}: z + 1/z = (a^2 + r_t^2 {'-' if s > 0 else '+'} c^2)/(a r_t)", sp.simplify(lin - pair) == 0)
# r_t -> -r_t maps the pole polynomial P(z) to P(-z): the pole pair z0^(+-1) becomes -z0^(+-1), i.e. (-1)^t states
for name, (X, c, s) in inserts.items():
    Pz = sp.expand(z * ((a - rt / z) * (a - rt * z) - s * c**2))
    Pflip = sp.expand(Pz.subs(rt, -rt))
    check(f"{name}: P_(-r_t)(z) = -P_(r_t)(-z) (pole pair z -> -z)", sp.expand(Pflip + Pz.subs(z, -z)) == 0)
# e = 0, a = 1+M, r_t = 1: roots z = (1+M)^(+-1), i.e. E = log(1+M) (EKM eq. 4.8)
D0 = (1 + M) * one - (z * Pm + Pp / z)
roots = sp.solve(sp.factor(D0.det()), z)
check("e = 0, a = 1+M, r_t = 1: pole pair z = (1+M)^(+-1)", set(sp.simplify(x) for x in roots) == {1 + M, 1 / (1 + M)})
Ehat2 = sp.symbols("E", positive=True)
lhs_E = (4 * (1 + M) * sp.sinh(Ehat2 / 2) ** 2).rewrite(sp.exp)
rhs_E = (2 * (1 + M) * (sp.cosh(Ehat2) - 1)).rewrite(sp.exp)
check("cosh E = 1 + (M^2 + e^2)/(2(1+M))  <=>  [2 sqrt(1+M) sinh(E/2)]^2 = M^2 + e^2",
      sp.simplify(sp.expand(lhs_E - rhs_E)) == 0)

# 3. Hamiltonian reading
eR, muR = sp.symbols("e_R mu_R", real=True)
HP = g0 * (eR * g5 * g0)
HT = g0 * (sp.I * muR * g5)
HE = g0 * (eR * g5)
check("P-tie: g0 (e g5g0) = -e g5 (Hermitian: axial charge density)", HP == -eR * g5 and HP.H == HP)
check("twist: g0 (i mu g5) = i mu g0g5 (Hermitian: pseudoscalar density)", HT == sp.I * muR * g0 * g5 and HT.H == HT)
check("eps:   g0 (e g5) is anti-Hermitian for real e", HE.H == -HE)
check("the P-tie and twisted-mass Hamiltonian terms are different operators", sp.simplify(HP - HT) != sp.zeros(4))

# 4. continuum one-particle spectra
p, m = sp.symbols("p m", real=True)
lam = sp.symbols("lam")
alpha_z = sp.I * g0 * gk[2]  # Hermitian alpha_z = beta gamma^z (Minkowski), gamma^z = i g_z (Euclidean)
check("alpha_z Hermitian, squares to 1, anticommutes with beta", alpha_z.H == alpha_z and alpha_z * alpha_z == one
      and alpha_z * g0 + g0 * alpha_z == sp.zeros(4))
check("g5 commutes with alpha_z (so the mu5 term splits helicities)", g5 * alpha_z == alpha_z * g5)
h_tm = alpha_z * p + g0 * m + sp.I * muR * g0 * g5
h_m5 = alpha_z * p + g0 * m - eR * g5
cp_tm = sp.expand(h_tm.charpoly(lam).as_expr())
cp_m5 = sp.expand(h_m5.charpoly(lam).as_expr())
check("twisted mass: charpoly = (lam^2 - p^2 - m^2 - mu^2)^2", sp.expand(cp_tm - (lam**2 - p**2 - m**2 - muR**2) ** 2) == 0)
check("mu5-type: charpoly = (lam^2 - (p+e)^2 - m^2)(lam^2 - (p-e)^2 - m^2)",
      sp.expand(cp_m5 - (lam**2 - (p + eR) ** 2 - m**2) * (lam**2 - (p - eR) ** 2 - m**2)) == 0)
check("at p = 0 the two spectra coincide; at p != 0 they differ",
      sp.expand(cp_tm.subs({p: 0, muR: eR}) - cp_m5.subs(p, 0)) == 0 and sp.expand(cp_tm.subs(muR, eR) - cp_m5) != 0)

# 5. g5-hermiticity of the insertions
check("g5 (e g5g0) g5 = (e g5g0)^dag, e real", g5 * (eR * g5 * g0) * g5 == (eR * g5 * g0).H)
check("g5 (e g5) g5 = (e g5)^dag, e real", g5 * (eR * g5) * g5 == (eR * g5).H)
check("g5 (i mu g5) g5 != (i mu g5)^dag for one flavour (mu != 0)", g5 * (sp.I * muR * g5) * g5 != (sp.I * muR * g5).H)

# 6. the g5 change of variables
mm = sp.symbols("mm", real=True)
for i, G in enumerate(gam):
    check(f"-g5 (r - g{i}) g5 = -r - g{i}", -g5 * (r * one - G) * g5 == -r * one - G)
check("-g5 (m 1) g5 = -m 1", -g5 * (mm * one) * g5 == -mm * one)
check("Theta compatibility: g0 g5^dag = -g5 g0", g0 * g5.H == -g5 * g0)

print(f"\n{N - len(FAILS)}/{N} exact checks passed")
if FAILS:
    sys.exit(1)
print("Generic Wilson time difference, p = 0: z + 1/z = (a^2 + r_t^2 - s e^2)/(a r_t) for any g0-anticommuting X with "
      "X^2 = s e^2; e g5g0 (axial charge density) and i mu g5 (twisted mass) are isospectral at p = 0 and differ at p != 0.")
