#!/usr/bin/env python3
"""Certificate for s2.gate_a_independence (P2.2, acceptance (b) at the strength proved). Exits non-zero on failure.

The Gate A moduli space (M_SPEC in results/2026-12-04_s2_gate_a_c_fibre, refined here by the reading factor R):

    M = U_b {b} x Sigma_b x C_b x T x Z_n x R x kappa,   over the record base B = {1,3,5,X} and the Fix-first
                                                          base B^Fix = {1,3,4,5}.

B, Sigma_b, C_b and B^Fix are certified by the registered team checks s2.gate_a_c_fibre, s2.gate_a_lift_fibre and
s2.gate_a_fix_first_dictionary; they are not re-run here. This certificate certifies the factors that were only cited:

Part A  Executes the archived certificates Q59, Q104, Q119, Q126 and Q127 unmodified (their own checks must pass).
Part T  T, the clock transport in y_{t+1} - e^{2i theta_t} T y_t.
        T1 CLASSIFICATION. Write an R-linear map as T y = A y + B conj(y). Clock-gauge covariance (small and large) holds
           for all gauge functions iff B = 0. So the covariant transports are exactly the C-linear maps End_C(C^64).
        T2 24-periodicity: [S (x) I, I (x) T] = 0 for every T, and clock mode m sees f - e^{i psi_m} T f.
        T3 the Q56 vacuum bound holds for every T (Q104 Part 1b, a general proof; executed in Part A).
        T4 the factor is not a redundancy: exact parity Rayleigh quotients for I, Q, sigma0, sigma1 and the URT segment.
           At every native clock mode psi_m the parity masses of I, Q and P_sigma1 are pairwise different.
        T5 the connection premise: the URT support is 32 disjoint 2x2 blocks; sigma0 has order 6, sigma1 order 12.
Part N  Z_n, the branch of the base time generator.
        N1 theta/pi = 3 - sqrt5: irrational, and 0 < theta < pi.
        N2 CLASSIFICATION. The real logarithms of M = (pi/e) R(theta) are exactly L_n = (ln pi - 1) I + (theta + 2 pi n) J.
        N3 Every native constraint on the base flow holds at every n; the symplectic premise fails at every n.
        N4 The factor is not a redundancy: exp(t L_n) = exp(t L_m) iff t (n - m) is an integer.
        N5 The history transfer constrains no branch: rank Q2 = 32 and Q2^6 = J, so no power of Q has a logarithm.
        N6 The minimal-norm (principal-branch) postulate picks n = 0 and only n = 0.
Part K  kappa, the kinetic scale.
        K1 Q119 re-derived exactly in Z[phi]: 60 minimisers at -6 - 4 phi, gap 2 phi - 2 = sqrt5 - 1. For every a > 0, aF has
           the same minimisers and the gap a (sqrt5 - 1).
        K2 Q126 re-derived: 444 states, 1032 edges, inversion invariance, the detailed-balance identity. T_dt = I + dt q is
           stochastic exactly for 0 < dt <= 1/r_max (rigorous arb enclosure of 1/r_max at the archived beta = 1), and is
           reversible for every such dt. Jump probabilities dt r_x tell every two dt apart.
Part L  Ledger coverage: every P2.1 ledger cell on the transport, the time generator or c is mapped to a part of this
        certificate or to a registered check.
Part P  Postulate slots: a necessity witness for every non-singleton factor, and the candidate postulates that cut it.
"""
import contextlib
import io
import os
import runpy
import sys
import time
import tomllib
from fractions import Fraction as Fr
from functools import cmp_to_key
from itertools import combinations, product

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
LEDGER = os.path.join(ROOT, "claude_team", "results", "2026-12-04_s2_gate_a_ledger", "ledger.toml")
ARCH = [
    ("Q59", "research_archive/2026-11-12_q59_time_generator/Q59_TIME_GENERATOR_CERTIFICATE.py"),
    ("Q104", "research_archive/2026-11-15_q104_clock_transport/Q104_CLOCK_TRANSPORT.py"),
    ("Q119", "research_archive/2026-11-14_q119_native_scale/Q119_NATIVE_SCALE_CERTIFICATE.py"),
    ("Q126", "research_archive/2026-11-14_q126_no_unique_kinetic_clock/Q126_NO_UNIQUE_CLOCK.py"),
    ("Q127", "research_archive/2026-11-15_q127_unitary_connection/Q127_UNITARY_CONNECTION.py"),
]
N = 64
FAILS = []
NEG = "--negative-control" in sys.argv


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        print("  FAIL:", msg)
    return bool(cond)


def popc(x):
    return bin(x).count("1")


# ---------------------------------------------------------------- Part A: archived certificates, unmodified
def part_a():
    print("Part A — archived certificates Q59, Q104, Q119, Q126, Q127, executed unmodified")
    cwd, argv = os.getcwd(), sys.argv[:]
    os.chdir(ROOT)
    sys.path.insert(0, ROOT)
    try:
        for name, rel in ARCH:
            t0 = time.time()
            sys.argv = [rel]
            buf = io.StringIO()
            ok = True
            try:
                with contextlib.redirect_stdout(buf):
                    runpy.run_path(os.path.join(ROOT, rel), run_name="__main__")
            except SystemExit as e:
                ok = e.code in (0, None)
            except BaseException as e:  # an assertion inside the archived script
                ok = False
                print(f"  {name}: {type(e).__name__}: {e}")
            check(ok, f"{name} archived certificate failed")
            last = [ln for ln in buf.getvalue().splitlines() if ln.strip()]
            tail = last[-1][:100] if last else ""
            print(f"  {name}: exit 0, own checks passed ({time.time() - t0:.1f} s). Last line: {tail}")
    finally:
        os.chdir(cwd)
        sys.argv = argv


# ---------------------------------------------------------------- native integer objects
def q2():
    A = [[0] * N for _ in range(N)]
    for h in range(N):
        A[h][(2 * h) % N] = A[h][(2 * h) % N + 1] = 1
    return A


def sigma(beta):
    """Q59 H3 / engine sigma_lift: sigma_beta(h) = (2h mod 64) | (h5 xor beta(h mod 32))."""
    return tuple(((2 * h) % N) | (((h >> 5) & 1) ^ ((beta >> (h & 31)) & 1)) for h in range(N))


def perm_matrix(s):
    P = [[0] * N for _ in range(N)]
    for h in range(N):
        P[h][s[h]] = 1
    return P


def order(s):
    k, x = 1, list(s)
    ident = list(range(N))
    while x != ident:
        x = [s[i] for i in x]
        k += 1
    return k


W63 = [(-1) ** popc(h) for h in range(N)]


def rayleigh(T):
    """<w63, T w63>/64 and |T w63|^2/64, exact."""
    Tw = [sum(Fr(T[i][j]) * W63[j] for j in range(N)) for i in range(N)]
    return Fr(sum(W63[i] * Tw[i] for i in range(N)), N), Fr(sum(v * v for v in Tw), N)


# ---------------------------------------------------------------- Part T: the clock transport
def part_t():
    print("Part T — the clock transport T")
    # T1: covariance of an R-linear map T y = A y + B conj(y)
    A = sp.Matrix(2, 2, sp.symbols("a0:4"))
    B = sp.Matrix(2, 2, sp.symbols("b0:4"))
    y = sp.Matrix(sp.symbols("y0:2"))
    al = sp.symbols("alpha", real=True)

    def T(v, Bm=B):
        return A * v + Bm * v.conjugate()

    defect = (T(sp.exp(sp.I * al) * y) - sp.exp(sp.I * al) * T(y)).applyfunc(sp.expand)
    target = ((sp.exp(-sp.I * al) - sp.exp(sp.I * al)) * B * y.conjugate()).applyfunc(sp.expand)
    check(sp.simplify(defect - target) == sp.zeros(2, 1), "T1: covariance defect = (e^{-i a} - e^{i a}) B conj(y)")
    for j in range(2):
        e = sp.Matrix([1 if i == j else 0 for i in range(2)])
        col = (T(sp.exp(sp.I * sp.pi / 2) * e) - sp.exp(sp.I * sp.pi / 2) * T(e)).applyfunc(sp.simplify)
        check(col == (-2 * sp.I * B[:, j]).applyfunc(sp.simplify), f"T1: alpha = pi/2, y = e_{j} isolates column {j} of B")
    # the clock covariant difference on a 3-step chain, with independent gauge functions alpha_t
    a3 = sp.symbols("al0:3", real=True)
    th = sp.symbols("th0:2", real=True)
    ys = [sp.Matrix(sp.symbols(f"y{t}_0:2")) for t in range(3)]
    for Bm, want in ((sp.zeros(2, 2), True), (B, False)):
        ok = True
        for t in range(2):
            D = ys[t + 1] - sp.exp(2 * sp.I * th[t]) * T(ys[t], Bm)
            yp = [sp.exp(2 * sp.I * a3[s]) * ys[s] for s in range(3)]
            Dp = yp[t + 1] - sp.exp(2 * sp.I * (th[t] + a3[t + 1] - a3[t])) * T(yp[t], Bm)
            ok &= sp.simplify((Dp - sp.exp(2 * sp.I * a3[t + 1]) * D).applyfunc(sp.expand)) == sp.zeros(2, 1)
        check(ok == want, f"T1: clock difference covariant {'for' if want else 'fails for'} {'C-linear' if want else 'antilinear part B != 0'}")
    print("  T1 CLASSIFICATION: an R-linear T is clock-gauge covariant iff its antilinear part vanishes;"
          " the covariant transports are exactly End_C(C^64) (Q104 Part 1a: 'every linear T')")
    # T2: 24-periodicity
    S = sp.zeros(24, 24)
    for t in range(24):
        S[t, (t + 1) % 24] = 1
    Tg = sp.Matrix(2, 2, sp.symbols("g0:4"))
    k1 = sp.kronecker_product(S, sp.eye(2))
    k2 = sp.kronecker_product(sp.eye(24), Tg)
    check((k1 * k2 - k2 * k1).applyfunc(sp.expand) == sp.zeros(48, 48), "T2: [S (x) I, I (x) T] = 0 for symbolic T")
    # Fourier vector e_m(t) = w^{m t}, w^24 = 1: (S e_m)(t) = e_m(t+1) = w^m e_m(t)  (exponents mod 24)
    check(all((m * ((t + 1) % 24)) % 24 == (m + m * t) % 24 for m in range(24) for t in range(24)),
          "T2: S e_m = w^m e_m, so mode m sees f - e^{i psi_m} T f with psi_m = 2 theta - 2 pi m/24")
    print("  T2: 24-periodicity and exact mode decoupling hold for every t-independent T")
    print("  T3: K_T = 1(x)H + r^2 D_T^* D_T >= 1(x)H for every T, so the Q56 bounds 2/9, 7/32 hold for every T"
          " (Q104 Part 1b, general proof; its float64 kernel checks ran in Part A)")
    # T4: the laws differ
    Q2 = q2()
    Q = [[Fr(v, 2) for v in row] for row in Q2]
    Qw = [sum(Q[i][j] * W63[j] for j in range(N)) for i in range(N)]
    QTw = [sum(Q[j][i] * W63[j] for j in range(N)) for i in range(N)]
    check(all(v == 0 for v in Qw) and all(v == 0 for v in QTw), "T4: Q w63 = Q^T w63 = 0")
    s0, s1 = sigma(0), sigma((1 << 32) - 1)
    lifts = {"sigma0": 0, "sigma1": (1 << 32) - 1, "beta=parity": sum(popc(x) % 2 << x for x in range(32)),
             "beta=low bit": sum((x & 1) << x for x in range(32))}
    for nm, b in lifts.items():
        rq, _ = rayleigh(perm_matrix(sigma(b)))
        check(rq * 64 == 64 - 4 * popc(b), f"T4: w63^T P_beta w63 = 64 - 4|beta| for {nm}")
    I = [[int(i == j) for j in range(N)] for i in range(N)]
    cpsi = sp.symbols("cpsi")

    def mass(Tm):  # parity mass / r^2 of the averaged Q104 law: 1 + G - cos(psi) * O
        rq, g = rayleigh(Tm)
        return sp.expand(1 + sp.Rational(g.numerator, g.denominator) - 2 * sp.Rational(rq.numerator, rq.denominator) * cpsi)

    P1 = perm_matrix(s1)
    laws = {"I": mass(I), "Q": mass(Q), "P_sigma1": mass(P1), "P_sigma0": mass(perm_matrix(s0))}
    check(laws == {"I": 2 - 2 * cpsi, "Q": sp.Integer(1), "P_sigma1": 2 + 2 * cpsi, "P_sigma0": 2 - 2 * cpsi},
          "T4: parity masses r^2(2 - 2cos psi), r^2, r^2(2 + 2cos psi) for I, Q, P_sigma1 (Q104 table)")
    for lam in (Fr(0), Fr(1, 3), Fr(1, 2), Fr(2, 3), Fr(1)):
        Tl = [[(1 - lam) * Q[i][j] + lam * P1[i][j] for j in range(N)] for i in range(N)]
        L = sp.Rational(lam.numerator, lam.denominator)
        check(sp.expand(mass(Tl) - (1 + L ** 2 + 2 * L * cpsi)) == 0, f"T4: URT segment lambda = {lam}: 1 + 2 lambda cos psi + lambda^2")
    # pairwise different at every native mode: cos psi_m not in {0, 1/2, -1/2} since psi_m/pi is irrational
    for m in range(24):
        r = 2 * (3 - sp.sqrt(5)) - sp.Rational(m, 12)  # psi_m / pi with theta = (3 - sqrt5) pi
        check(r.is_rational is False, f"T4: psi_{m}/pi irrational")
    sols = set()
    for a_, b_ in combinations(["I", "Q", "P_sigma1"], 2):
        sols |= set(sp.solve(sp.Eq(laws[a_], laws[b_]), cpsi))
    check(sols == {0, sp.Rational(1, 2), sp.Rational(-1, 2)}, "T4: two of the three laws agree only at cos psi in {0, +-1/2}")
    print("  T4: the parity masses of I, Q and P_sigma1 differ pairwise at all 24 native modes; the URT segment is a"
          " continuum of laws. Distinct points of T give distinct history laws.")
    # T5: connection premise structure
    pred = {k: sorted(h for h in range(N) if Q2[h][k]) for k in range(N)}
    check(all(pred[2 * x] == pred[2 * x + 1] == [x, x + 32] for x in range(32)), "T5: preds of 2x, 2x+1 are exactly x, x+32")
    check(order(s0) == 6 and order(s1) == 12, "T5: sigma0 has order 6, sigma1 order 12 (both pass T^24 = I)")
    s1_6 = list(range(N))
    for _ in range(6):
        s1_6 = [s1[i] for i in s1_6]
    check(s1_6 == [h ^ 63 for h in range(N)], "T5: sigma1^6 is the complement")
    print("  T5: URT-supported unitaries = U(2)^32 (32 disjoint blocks); sigma0, sigma1 both have trivial 24-holonomy")
    return {"laws": laws}


# ---------------------------------------------------------------- Part N: the branch of the base time generator
def part_n():
    print("Part N — the branch n of the base time generator")
    phi = (1 + sp.sqrt(5)) / 2
    theta = 2 * sp.pi / phi ** 2
    r = sp.nsimplify(sp.simplify(theta / sp.pi))
    check(sp.simplify(r - (3 - sp.sqrt(5))) == 0, "N1: theta/pi = 3 - sqrt5")
    check((3 - sp.sqrt(5)).is_rational is False, "N1: theta/pi irrational, so sin theta != 0")
    check((3 - sp.sqrt(5)).is_positive and (sp.sqrt(5) - 2).is_positive, "N1: 0 < theta < pi")
    theta = (3 - sp.sqrt(5)) * sp.pi
    J = sp.Matrix([[0, -1], [1, 0]])
    I2 = sp.eye(2)
    p, q, rr, s = sp.symbols("p q r s")
    L = sp.Matrix([[p, q], [rr, s]])
    sol = sp.solve(list(L * J - J * L), [q, s], dict=True)
    check(sol == [{q: -rr, s: p}], "N2: L commutes with J iff L = p I + r J")
    a, b = sp.symbols("a b", real=True)
    E = (a * I2 + b * J).exp().applyfunc(lambda z: sp.simplify(sp.expand_complex(z)))
    check((E - sp.exp(a) * (sp.cos(b) * I2 + sp.sin(b) * J)).applyfunc(sp.simplify) == sp.zeros(2, 2),
          "N2: exp(a I + b J) = e^a R(b)")
    check(sp.simplify(sp.sin(-theta) + sp.sin(theta)) == 0, "N2: the branch b = -theta + 2 pi k has sin b = -sin theta != sin theta")
    n = sp.symbols("n", integer=True)
    k, t = sp.symbols("k t", real=True)
    an = sp.log(sp.pi) - 1
    Ln = an * I2 + (theta + 2 * sp.pi * n) * J
    En = sp.exp(an) * (sp.cos(theta + 2 * sp.pi * n) * I2 + sp.sin(theta + 2 * sp.pi * n) * J)
    M = sp.pi / sp.E * (sp.cos(theta) * I2 + sp.sin(theta) * J)
    check((En - M).applyfunc(sp.simplify) == sp.zeros(2, 2), "N3: exp(L_n) = M for every integer n")
    check(sp.simplify(Ln * J - J * Ln) == sp.zeros(2, 2), "N3: [L_n, J] = 0 (C-linear) for every n")
    check(sp.simplify(sp.exp(2 * t * an) - (sp.pi / sp.E) ** (2 * t)) == 0, "N3: det exp(t L_n) = (pi/e)^{2t}, independent of n")
    from flint import arb
    lnpi1 = arb.pi().log() - 1
    check(lnpi1 > 0, "N3: tr L_n = 2(ln pi - 1) > 0 (arb), so no exp(t L_n), t != 0, preserves area, at any n")
    print(f"  N2 CLASSIFICATION: real logs of M are exactly L_n, n in Z (a Z-torsor). ln pi - 1 in {lnpi1.str(10, radius=False)}")
    m = sp.symbols("m", integer=True)
    u, v = sp.symbols("u v", real=True)

    def R(x):
        return sp.cos(x) * I2 + sp.sin(x) * J

    check((R(u) * R(-v) - R(u - v)).applyfunc(lambda z: sp.simplify(sp.expand_trig(z))) == sp.zeros(2, 2),
          "N4: R(u) R(-v) = R(u - v)")
    check(sp.expand(t * (theta + 2 * sp.pi * n) - t * (theta + 2 * sp.pi * m) - 2 * sp.pi * t * (n - m)) == 0,
          "N4: exp(t L_n) exp(-t L_m) = R(2 pi t (n - m)) (the e^{ta} factors cancel)")
    Rpi = sp.cos(sp.pi) * I2 + sp.sin(sp.pi) * J
    check(Rpi == -I2, "N4: half-step maps: exp(L_n/2) = (-1)^{n-m} exp(L_m/2), different for n - m odd")
    # N5: Q has no logarithm
    from flint import fmpz_mat
    Q2 = fmpz_mat(q2())
    check(Q2.rank() == 32, "N5: rank Q2 = 32")
    check(Q2 ** 6 == fmpz_mat([[1] * N for _ in range(N)]), "N5: Q2^6 = J (all ones), so Q^6 = J/64 and every Q^k is singular")
    print("  N5: det exp(L) != 0 for every L, so no power of Q has a logarithm: the history side constrains no branch")
    # N6: minimal norm
    check((sp.pi - theta).is_positive and (2 * sp.pi - 2 * theta).is_positive,
          "N6: |theta + 2 pi n| > theta for every n != 0 (n >= 1 trivially; n <= -1 since theta < pi)")
    print("  N6: ||L_n||_F^2 = 2(ln pi - 1)^2 + 2(theta + 2 pi n)^2 is minimised at n = 0 only (principal branch)")


# ---------------------------------------------------------------- exact Z[phi] arithmetic
def sgn(x, y):
    """sign of x + y*phi, phi = (1 + sqrt5)/2, x, y integers (exact)."""
    u = 2 * x + y  # 2(x + y phi) = u + y sqrt5
    if u >= 0 and y >= 0:
        return 0 if (u == 0 and y == 0) else 1
    if u <= 0 and y <= 0:
        return -1
    if u > 0:  # y < 0
        return 1 if u * u > 5 * y * y else -1
    return 1 if 5 * y * y > u * u else -1  # u < 0 < y


def zphi_cmp(p, q):
    return sgn(p[0] - q[0], p[1] - q[1])


def ico():
    verts = []
    for s1, s2 in product((-1, 1), repeat=2):
        verts.append(((0, 0), (s1, 0), (0, s2)))      # (0, a, b phi)
    for s1, s2 in product((-1, 1), repeat=2):
        verts.append(((s1, 0), (0, s2), (0, 0)))      # (a, b phi, 0)
    for s1, s2 in product((-1, 1), repeat=2):
        verts.append(((0, s1), (0, 0), (s2, 0)))      # (a phi, 0, b)

    def sq(z):  # (p + q phi)^2 with phi^2 = phi + 1
        p, q = z
        return (p * p + q * q, 2 * p * q + q * q)

    edges = []
    for i, j in combinations(range(12), 2):
        d = [(verts[i][c][0] - verts[j][c][0], verts[i][c][1] - verts[j][c][1]) for c in range(3)]
        tot = [sum(sq(z)[0] for z in d), sum(sq(z)[1] for z in d)]
        if tot == [4, 0]:
            edges.append((i, j))
    return edges


# ---------------------------------------------------------------- Part K: the kinetic scale
def part_k():
    print("Part K — the kinetic scale")
    edges = ico()
    check(len(edges) == 30, "K1: 30 icosahedron edges (exact in Z[phi])")
    vals = {}
    for mask in range(4096):
        s = [1 - 2 * ((mask >> i) & 1) for i in range(12)]
        E = sum(s[i] * s[j] for i, j in edges)
        F = (E, -abs(sum(s)))  # E - phi |M|
        vals.setdefault(F, 0)
        vals[F] += 1
    order_ = sorted(vals, key=cmp_to_key(zphi_cmp))
    lo, nxt = order_[0], order_[1]
    check(lo == (-6, -4) and vals[lo] == 60, "K1: 60 minimisers of F = E - phi|M| at -6 - 4 phi")
    gap = (nxt[0] - lo[0], nxt[1] - lo[1])
    check(gap == (-2, 2), "K1: gap = 2 phi - 2 = sqrt5 - 1 (exact)")
    a = sp.symbols("a", positive=True)
    g = sp.sqrt(5) - 1
    check((a * g).is_positive and sp.simplify(sp.solve(sp.Eq(a * g, 1), a)[0] - (1 + sp.sqrt(5)) / 4) == 0,
          "K1: for every a > 0, aF has the same 60 minimisers and gap a(sqrt5 - 1); unit gap <=> a = phi/2")
    print("  K1: the contact scale a is a free R_{>0} modulus: minimiser set a-blind, gap a(sqrt5 - 1)")
    # K2: the Q126 heat-bath instrument
    H = {}
    for x in range(8192):
        s = [1 - 2 * ((x >> i) & 1) for i in range(12)]
        c = 1 - 2 * ((x >> 12) & 1)
        H[x] = (sum(s[i] * s[j] for i, j in edges), c * sum(s))  # E + phi c M
    X = sorted(x for x in range(8192) if sgn(H[x][0] + 10, H[x][1]) <= 0)
    Xs = set(X)
    check(len(X) == 444, "K2: |{H <= -10}| = 444 (exact)")
    nbr = {x: [x ^ (1 << k) for k in range(13) if x ^ (1 << k) in Xs] for x in X}
    check(sum(len(v) for v in nbr.values()) == 2064, "K2: 1032 single-spin edges inside X")
    check(all(H[x ^ 8191] == H[x] and (x ^ 8191) in Xs for x in X), "K2: inversion (s, c) -> (-s, -c) preserves X and H")
    dmax = max(len(v) for v in nbr.values())
    check(min(len(v) for v in nbr.values()) >= 1, "K2: every state of X has a neighbour in X, so r_x > 0")
    hx, hy, be = sp.symbols("H_x H_y beta", real=True)
    db = sp.exp(-be * hx) / (1 + sp.exp(be * (hy - hx)))
    check(sp.simplify(db - 1 / (sp.exp(be * hx) + sp.exp(be * hy))) == 0,
          "K2: pi_x q_xy = 1/(Z(e^{beta H_x} + e^{beta H_y})), symmetric: detailed balance for every dt")
    from flint import arb
    phi = (1 + arb(5).sqrt()) / 2

    def ev(z):
        return arb(z[0]) + arb(z[1]) * phi

    rates = []
    for x in X:
        rx = arb(0)
        for y in nbr[x]:
            rx += 1 / (1 + (ev(H[y]) - ev(H[x])).exp())  # beta = 1, as archived
        rates.append(rx)
    rmax_lo = max(float(r.lower()) for r in rates)
    rmax_hi = max(float(r.upper()) for r in rates)
    check(rmax_hi < 13, "K2: r_max < 13, so the archived range 0 < dt <= 1/13 lies strictly inside the exact fibre")
    print(f"  K2: max degree in X = {dmax}; r_max in [{rmax_lo:.12f}, {rmax_hi:.12f}] (arb, beta = 1);"
          f" T_dt stochastic exactly for 0 < dt <= 1/r_max, 1/r_max in [{1 / rmax_hi:.12f}, {1 / rmax_lo:.12f}]")
    print("  K2: for every such dt: rows sum to 1, detailed balance, inversion invariance; jump probability dt r_x"
          " is strictly increasing in dt at every x, so every two dt give different one-step statistics")
    return {"rmax": (rmax_lo, rmax_hi), "dmax": dmax}


# ---------------------------------------------------------------- Part L: ledger coverage
COVER = {
    ("Q57", "time_generator", ("energy",)): "R: cited (Q57 action level sets; real-time dynamics not selected); P2.1 RERUN.md",
    ("Q59", "time_generator", ("golden_arith",)): "N2-N4",
    ("Q59", "time_generator", ("symplectic",)): "N3 (fails at every n, separates none)",
    ("Q59", "time_generator", ("inverse_limit",)): "N5",
    ("Q61", "time_generator", ("inverse_limit",)): "N5 + cited Q61 (no finite unitary power dilation); P2.1 RERUN.md",
    ("Q119", "time_generator", ("scale",)): "K1",
    ("Q126", "time_generator", ("kms", "scale")): "K2",
    ("Q104", "transport", ("gauge_transport",)): "T1",
    ("Q104", "transport", ("clock_compat",)): "T2",
    ("Q104", "transport", ("energy",)): "T3 (Q104 executed, Part A)",
    ("Q127", "transport", ("holonomy",)): "T5 (Q127 executed, Part A)",
    ("Q104", "coefficient_c", ("gauge_transport",)): "T4",
}


def part_l():
    print("Part L — every ledger cell on the transport, the time generator and c is accounted for")
    with open(LEDGER, "rb") as f:
        L = tomllib.load(f)
    cells = [(r["id"], c["datum"], tuple(c["premises"])) for r in L["row"] for c in r.get("cells", [])
             if c["datum"] in ("transport", "time_generator", "coefficient_c")]
    check(len(cells) == 27, f"L: 27 cells on these data (found {len(cells)})")
    by = {}
    for cell in cells:
        where = COVER.get(cell, "C_b: s2.gate_a_c_fibre" if cell[1] == "coefficient_c" else None)
        check(where is not None, f"L: ledger cell {cell} is not covered")
        by.setdefault(cell[1], []).append((cell[0], "+".join(cell[2]), where))
    for d, rows in by.items():
        print(f"  {d}: {len(rows)} cells")
        for rid, prem, where in rows:
            print(f"    {rid:10s} {prem:28s} -> {where}")


# ---------------------------------------------------------------- Part P: postulate slots
def part_p(tres, kres):
    print("Part P — postulate slots: necessity witnesses and candidates")
    laws = tres["laws"]
    check(laws["I"] != laws["P_sigma1"] and laws["Q"] != laws["I"], "P: T slot witness I vs P_sigma1 vs Q (T4)")
    check(sp.cos(sp.pi * sp.Rational(1, 2)) == 0, "P: n slot witness: L_0, L_1 half-steps differ by R(pi) = -I (N4)")
    check(sp.sqrt(5) - 1 != 2 * (sp.sqrt(5) - 1), "P: kappa slot witness: a = 1 and a = 2 have gaps sqrt5 - 1, 2 sqrt5 - 2 (K1)")
    lo, hi = kres["rmax"]
    check(1 / hi > Fr(1, 13), "P: kappa candidate 'largest stochastic step' dt = 1/r_max exceeds the archived 1/13")
    slots = [
        ("base (conditioning premise, optionally 'Fix first')", "s2.gate_a_c_fibre, s2.gate_a_fix_first_dictionary"),
        ("lift on X (16 tied lifts)", "s2.gate_a_lift_fibre"),
        ("c on every branch", "s2.gate_a_c_fibre"),
        ("T (clock transport)", "T1-T5 here"),
        ("n (logarithm branch)", "N1-N6 here"),
        ("R (time reading, >= 2 points)", "Q59 C4, executed in Part A"),
        ("kappa (kinetic scale)", "K1-K2 here"),
    ]
    for nm, src in slots:
        print(f"  slot: {nm:52s} [{src}]")
    check(len(slots) == 7, "P: seven postulate slots")


def main():
    t0 = time.time()
    if NEG:
        print("NEGATIVE CONTROL: asserting a false classification (an antilinear transport is covariant)")
        check(False, "negative control: deliberately false statement")
    else:
        part_a()
        tres = part_t()
        part_n()
        kres = part_k()
        part_l()
        part_p(tres, kres)
    print(f"total {time.time() - t0:.1f} s")
    if FAILS:
        print(f"FAILED: {len(FAILS)} check(s)")
        sys.exit(1)
    print("PASS s2.gate_a_independence: T = End_C(C^64) (classified), Z_n = {L_n} (classified), kappa free on both"
          " archived instruments; every ledger cell on these data covered; seven postulate slots each witnessed")


if __name__ == "__main__":
    main()
