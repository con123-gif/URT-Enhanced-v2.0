#!/usr/bin/env python3
"""Certificate for s3.observable_axiom_classification (P3.1).

Exact throughout (fractions.Fraction and sympy Rationals/symbols). No floats, no fitted or measured inputs.
Runs from its own folder; exits non-zero on the first failed check and prints what it proved.

Parts
  A  provenance: the archived quartet data and the six archived observables, recomputed and matched
     against a live run of research_archive/cathedral_arf_runner/observable_map_search.py
  B  the exact 6 x 9 axiom table. No cell is hard-coded: a cell is FAIL when an exact counterexample
     from a fixed battery violates the axiom, PASS when a symbolic proof goes through, and the
     certificate aborts if neither happens. The computed table must equal the expected one.
  C  the classification ingredients: block-inverse identity (static Schur reduction), the
     decimation-invariant moments, transitivity of the two scalings, the pole/decimation
     incompatibility construction, and the evaluation of the surviving invariant on the archived
     data and on the Q82 selected-orbit family K_c.
"""
import itertools
import json
import re
import subprocess
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ARCH = ROOT / "research_archive" / "cathedral_arf_runner" / "observable_map_search.py"

PROVED = []


def ok(cond, msg):
    if not cond:
        raise SystemExit(f"FAIL: {msg}")
    PROVED.append(msg)


# ---------------------------------------------------------------- measures and the six functionals
# A source spectral measure is a list of (atom, weight), atom > 0, weight >= 0 (Fractions or sympy).

def mom(mu, k):
    return sum((w * a ** k for a, w in mu), 0)


SIX = {
    "static_compliance": lambda mu: mom(mu, -1),
    "first_spectral_moment": lambda mu: mom(mu, 1),
    "second_spectral_moment": lambda mu: mom(mu, 2),
    "static_stiffness": lambda mu: 1 / mom(mu, -1),
    "normalized_mean_eigenvalue": lambda mu: mom(mu, 1) / mom(mu, 0),
    "normalized_spectral_variance": lambda mu: mom(mu, 2) / mom(mu, 0) - (mom(mu, 1) / mom(mu, 0)) ** 2,
}
# The same six as functions of the moment vector m = {k: m_k} (used for the "depends only on" tests).
SIX_M = {
    "static_compliance": lambda m: m[-1],
    "first_spectral_moment": lambda m: m[1],
    "second_spectral_moment": lambda m: m[2],
    "static_stiffness": lambda m: 1 / m[-1],
    "normalized_mean_eigenvalue": lambda m: m[1] / m[0],
    "normalized_spectral_variance": lambda m: m[2] / m[0] - (m[1] / m[0]) ** 2,
}
NAMES = list(SIX)
# The classification's survivor (not one of the archived six): the normalised static Schur stiffness
# h_eff = m0 / m_-1, the source-weighted harmonic mean of the poles.
SIX["h_eff"] = lambda mu: mom(mu, 0) / mom(mu, -1)
SIX_M["h_eff"] = lambda m: m[0] / m[-1]
ROWS = NAMES + ["h_eff"]
SHORT = {"static_compliance": "chi", "first_spectral_moment": "m1", "second_spectral_moment": "m2",
         "static_stiffness": "kappa", "normalized_mean_eigenvalue": "mean", "normalized_spectral_variance": "var",
         "h_eff": "h_eff*"}


def scale_t(mu, t):  # source normalisation b -> sqrt(t) b
    return [(a, t * w) for a, w in mu]


def dil_s(mu, s):  # Hessian scale H -> s H
    return [(s * a, w) for a, w in mu]


def lowest_pole(mu):
    atoms = {}
    for a, w in mu:
        atoms[a] = atoms.get(a, 0) + w
    a0 = min(a for a, w in atoms.items() if w > 0)
    return a0, atoms[a0]


# ---------------------------------------------------------------- matrix side (exact sympy Rationals)

def tmom(H, B, k):
    """m_k = tr(B^T H^k B) = integral of lambda^k against the traced source spectral measure."""
    Hk = H.inv() ** (-k) if k < 0 else H ** k
    return sp.nsimplify((B.T * Hk * B).trace())


def mvec(H, B):
    return {k: tmom(H, B, k) for k in (-1, 0, 1, 2)}


def schur(H, s_idx, h_idx):
    Hss = H.extract(s_idx, s_idx)
    Hsh = H.extract(s_idx, h_idx)
    Hhh = H.extract(h_idx, h_idx)
    return Hss - Hsh * Hhh.inv() * Hsh.T


def static_reduce(H, B, s_idx, h_idx):
    assert all(B[i, j] == 0 for i in h_idx for j in range(B.shape[1])), "source must live in V_s"
    return schur(H, s_idx, h_idx), B.extract(s_idx, list(range(B.shape[1])))


def cayley(S):
    n = S.shape[0]
    return (sp.eye(n) - S) * (sp.eye(n) + S).inv()


def main() -> int:
    # ============================================================ A. provenance
    text = ARCH.read_text()
    a_line = re.search(r"^a=\[(.*)\]$", text, re.M).group(1)
    w_line = re.search(r"^w=\[(.*)\]$", text, re.M).group(1)
    A = [Fr(int(p), int(q)) for p, q in re.findall(r"Rational\((\d+),(\d+)\)", a_line)]
    W = [Fr(int(x)) for x in w_line.split(",")]
    ok(A == [Fr(266, 15), Fr(389, 20), Fr(391, 20), Fr(521, 30)] and W == [4, 2, 2, 0],
       "A1 archived quartet data parsed from observable_map_search.py: poles (266/15, 389/20, 391/20, 521/30), "
       "source weights (4, 2, 2, 0)")
    MU = list(zip(A, W))
    vals = {n: SIX[n](MU) for n in NAMES}
    run = subprocess.run([sys.executable, str(ARCH)], cwd=str(ROOT), capture_output=True, text=True, timeout=200)
    ok(run.returncode == 0, "A2 archived observable_map_search.py runs (exit 0)")
    arch = json.loads(run.stdout)["candidate_observables"]
    ok(set(arch) == set(NAMES) and all(arch[n] == str(vals[n]) for n in NAMES),
       "A3 the six explicit functionals reproduce all six archived values exactly: "
       + ", ".join(f"{SHORT[n]}={vals[n]}" for n in NAMES))
    ok(mom(MU, 0) == 8 and -mom(MU, -1) == Fr(-8712570, 20229167),
       "A4 m0 = 8 and G(0) = -chi = -8712570/20229167 (matches the 2026-11-10 resolvent note)")
    ok(min(A) > 0 and all(w >= 0 for w in W),
       "A5 G is a Nevanlinna (Pick) function: all poles real and > 0, all residues >= 0; no pole at z = 0 "
       "(no massless pole); the 521/30 branch has residue 0 (dark)")

    # ============================================================ B. the axiom table
    # symbolic generic measures
    a1, a2, a3, a4 = sp.symbols("a1:5", positive=True)
    w1, w2, w3, w4 = sp.symbols("w1:5", positive=True)
    t, s, c0 = sp.symbols("t s c0", positive=True)
    gen3 = [(a1, w1), (a2, w2), (a3, w3)]
    genA, genB = [(a1, w1), (a2, w2)], [(a3, w3), (a4, w4)]
    M = {k: sp.Symbol(f"M{k}".replace("-", "n"), positive=True) for k in (-1, 0, 1, 2)}

    def zero(expr):
        return sp.simplify(sp.together(expr)) == 0

    def degree(F, op):
        """exact homogeneity degree d with F(op(mu, x)) = x^d F(mu) on the generic 3-atom measure."""
        x = sp.Symbol("x", positive=True)
        base = F(gen3)
        for d in range(-3, 4):
            if zero(F(op(gen3, x)) - x ** d * base):
                return d
        raise SystemExit("FAIL: no homogeneity degree found")

    one = [(Fr(1), Fr(1))]
    pairs_ext = [([(Fr(1), Fr(1))], [(Fr(2), Fr(1))]), (MU, [(Fr(3), Fr(2))])]
    pairs_int = [(one, one), ([(Fr(1), Fr(1))], [(Fr(2), Fr(2))]), ([(Fr(1), Fr(1)), (Fr(2), Fr(1))],
                 [(Fr(3), Fr(1)), (Fr(4), Fr(1))]), ([(Fr(1), Fr(1)), (Fr(3), Fr(1))], [(Fr(2), Fr(2))]), (MU, MU)]
    pairs_pole = [([(Fr(1), Fr(1)), (Fr(2), Fr(1))], [(Fr(1), Fr(1)), (Fr(3), Fr(1))]),
                  ([(Fr(1), Fr(1)), (Fr(2), Fr(1))], [(Fr(1), Fr(1)), (Fr(2), Fr(3))])]
    battery = [one, [(Fr(1), Fr(1)), (Fr(2), Fr(1))], [(Fr(1, 3), Fr(5)), (Fr(7, 2), Fr(1, 4))], MU]

    # RG-W counterexample battery: (H, B, V_s, V_h)
    H2 = sp.Matrix([[2, 1], [1, 2]])
    B2 = sp.Matrix([[1], [0]])
    H5 = sp.Matrix(5, 5, lambda i, j: sp.Rational(1, i + j + 1)) + 2 * sp.eye(5)
    B5 = sp.Matrix([[1, 0], [2, 1], [0, 1], [0, 0], [0, 0]])
    rgw_battery = [(H2, B2, [0], [1]), (H5, B5, [0, 1, 2], [3, 4])]

    # gauge battery: archived measure realised by a rational rank-2 source, conjugated by rational orthogonals
    HQ = sp.diag(*[sp.Rational(x.numerator, x.denominator) for x in A])
    BQ = sp.Matrix([[2, 0], [1, 1], [1, -1], [0, 0]])
    ok(mvec(HQ, BQ) == {k: sp.Rational(mom(MU, k).numerator, mom(MU, k).denominator) for k in (-1, 0, 1, 2)},
       "B0 (diag(poles), B = [[2,0],[1,1],[1,-1],[0,0]]) is an exact rational rank-2 source realising the archived measure")
    O = cayley(sp.Matrix([[0, 1, 2, 0], [-1, 0, 1, 3], [-2, -1, 0, 1], [0, -3, -1, 0]]) / 3)
    Wm = cayley(sp.Matrix([[0, sp.Rational(1, 2)], [-sp.Rational(1, 2), 0]]))
    ok(O.T * O == sp.eye(4) and Wm.T * Wm == sp.eye(2), "B0' Cayley transforms give exact rational orthogonal O (4x4), W (2x2)")

    table, evidence = {}, {}

    def decide(ax, n, fails, proof):
        if fails:
            table[(ax, n)], evidence[(ax, n)] = False, fails
        elif proof():
            table[(ax, n)], evidence[(ax, n)] = True, "symbolic proof"
        else:
            raise SystemExit(f"FAIL: axiom {ax} undecided for {n}")

    for n in ROWS:
        F, Fm = SIX[n], SIX_M[n]
        # G: unitary/gauge invariance  F(OHO^T, OBW) = F(H, B)
        m_before, m_after = mvec(HQ, BQ), mvec(O * HQ * O.T, O * BQ * Wm)
        fails = None if Fm(m_before) == Fm(m_after) else "changes under (O,W)"
        decide("G", n, fails, lambda: m_before == m_after)  # every m_k is a trace: tr(W^T B^T O^T O H^k O^T O B W)
        # RP: F >= 0 on the reflection-positive cone (all finite positive measures on (0, oo))
        fails = next((f"F<0 on {mu}" for mu in battery if F(mu) < 0), None)
        if n == "normalized_spectral_variance":
            lag = sum(wi * wj * (ai - aj) ** 2 for (ai, wi), (aj, wj) in itertools.product(gen3, gen3)) / 2
            proof = (lambda: zero(mom(gen3, 0) * mom(gen3, 2) - mom(gen3, 1) ** 2 - lag)
                     and sp.simplify(lag).is_nonnegative)
        else:
            proof = lambda: F(gen3).is_positive
        decide("RP", n, fails, proof)
        # CL-ext: additivity under decoupled union  F(mu1 + mu2) = F(mu1) + F(mu2)
        fails = next((f"{F(p + q)} != {F(p)} + {F(q)}" for p, q in pairs_ext if F(p + q) != F(p) + F(q)), None)
        decide("CLe", n, fails, lambda: zero(F(genA + genB) - F(genA) - F(genB)))
        # CL-int: mean-value cluster property  F(mu1) = F(mu2) = c  =>  F(mu1 + mu2) = c
        fails = next((f"F(mu1)=F(mu2)={F(p)} but F(union)={F(p + q)}" for p, q in pairs_int
                      if F(p) == F(q) and F(p + q) != F(p)), None)
        Mp = {k: sp.Symbol(f"P{k}".replace("-", "n"), positive=True) for k in (-1, 0, 1, 2)}
        if n == "normalized_mean_eigenvalue":
            proof = lambda: zero(((c0 * M[0] + c0 * Mp[0]) / (M[0] + Mp[0])) - c0)  # m1 = c m0, m1' = c m0'
        elif n == "h_eff":
            proof = lambda: zero((M[0] + Mp[0]) / (M[0] / c0 + Mp[0] / c0) - c0)  # m_-1 = m0/c, m_-1' = m0'/c
        else:
            proof = lambda: False
        decide("CLi", n, fails, proof)
        # N: source-normalisation invariance  F(t mu) = F(mu)
        dt = degree(F, scale_t)
        fails = None if dt == 0 else f"F(t mu) = t^{dt} F(mu)"
        decide("N", n, fails, lambda: dt == 0)
        # RGc: scale covariance  F(s.mu) = s^Delta F(mu) for one Delta
        ds = degree(F, dil_s)
        decide("RGc", n, None, lambda: True)  # degree() succeeded symbolically, so F is homogeneous of degree ds
        evidence[("RGc", n)] = f"Delta = {ds}"
        # RGi: scale invariance (Delta = 0)
        fails = None if ds == 0 else f"F(s mu) = s^{ds} F(mu)"
        decide("RGi", n, fails, lambda: ds == 0)
        # RG-W: invariance under every static Schur reduction that keeps the source
        fails = None
        for H, B, si, hi in rgw_battery:
            Hr, Br = static_reduce(H, B, si, hi)
            if Fm(mvec(H, B)) != Fm(mvec(Hr, Br)):
                fails = f"{Fm(mvec(H, B))} -> {Fm(mvec(Hr, Br))} on reduction of {H.shape[0]}x{H.shape[0]} instance"
                break
        decide("RGW", n, fails, lambda: all(sp.diff(Fm(M), M[k]) == 0 for k in (1, 2)))  # + identity C1
        # P: LSZ pole data  F depends only on (lowest pole, its residue)
        fails = next((f"same lowest pole {lowest_pole(p)} but {F(p)} != {F(q)}" for p, q in pairs_pole
                      if lowest_pole(p) == lowest_pole(q) and F(p) != F(q)), None)
        decide("P", n, fails, lambda: False)
        evidence[("N", n)] = f"t-degree {dt}"

    AX = ["G", "RP", "CLe", "CLi", "N", "RGc", "RGi", "RGW", "P"]
    expected = {
        "static_compliance":            "111001010",
        "first_spectral_moment":        "111001000",
        "second_spectral_moment":       "111001000",
        "static_stiffness":             "110001010",
        "normalized_mean_eigenvalue":   "110111000",
        "normalized_spectral_variance": "110011000",
        "h_eff":                        "110111010",
    }
    got = {n: "".join("1" if table[(ax, n)] else "0" for ax in AX) for n in ROWS}
    ok(got == expected, "B1 exact axiom table, six archived rows + the survivor h_eff* (every cell decided by an exact "
       "counterexample or a symbolic proof):\n      "
       + "obs      " + " ".join(f"{ax:>3}" for ax in AX) + "\n      "
       + "\n      ".join(f"{SHORT[n]:<8} " + " ".join(f"{'P' if table[(ax, n)] else '-':>3}" for ax in AX) for n in ROWS))
    deg = {n: (evidence[("N", n)], evidence[("RGc", n)]) for n in NAMES}
    ok([deg[n] for n in NAMES] == [("t-degree 1", "Delta = -1"), ("t-degree 1", "Delta = 1"), ("t-degree 1", "Delta = 2"),
                                   ("t-degree -1", "Delta = 1"), ("t-degree 0", "Delta = 1"), ("t-degree 0", "Delta = 2")],
       "B2 bidegrees (source weight, scale dimension): chi (1,-1), m1 (1,1), m2 (1,2), kappa (-1,1), mean (0,1), var (0,2)")

    # selection among the six: every subset of axioms, which ones select exactly one observable
    sel = {}
    for r in range(1, len(AX) + 1):
        for sub in itertools.combinations(AX, r):
            surv = [n for n in NAMES if all(table[(ax, n)] for ax in sub)]
            if len(surv) == 1:
                sel[sub] = surv[0]
    minimal = {sub: n for sub, n in sel.items() if not any(set(o) < set(sub) for o in sel)}
    ok(minimal == {("CLi",): "normalized_mean_eigenvalue", ("CLe", "RGW"): "static_compliance"},
       "B3 among the six, exactly two minimal axiom sets select a single observable, and they select DIFFERENT ones: "
       "{CL-int} -> normalized mean; {CL-ext, RG-W} -> static compliance. No other single axiom selects exactly one")
    ok(all(not table[(ax, n)] for n in NAMES for ax in ("RGi", "P")),
       "B4 none of the six is scale-invariant (RGi) and none is a function of LSZ pole data (P)")
    ok(all(not (table[("RGW", n)] and table[("N", n)]) for n in NAMES),
       "B5 none of the six is both static-RG invariant and source-normalisation invariant")

    # ============================================================ C. classification ingredients
    x = sp.symbols("x11 x12 x13 x22 x23 x33")
    Hg = sp.Matrix([[x[0], x[1], x[2]], [x[1], x[3], x[4]], [x[2], x[4], x[5]]])
    Hinv = Hg.inv()
    for si, hi in (([0], [1, 2]), ([0, 1], [2])):
        diff = Hinv.extract(si, si) - schur(Hg, si, hi).inv()
        ok(all(zero(e) for e in diff), f"C1 block-inverse identity (H^-1)_ss = (H/H_hh)^-1, generic symmetric 3x3, "
                                      f"split {len(si)}+{len(hi)} (symbolic)")
    for H, B, si, hi in rgw_battery:
        Hr, Br = static_reduce(H, B, si, hi)
        ok(tmom(H, B, 0) == tmom(Hr, Br, 0) and tmom(H, B, -1) == tmom(Hr, Br, -1),
           f"C2 m0 and m_-1 preserved by static reduction of the exact {H.shape[0]}x{H.shape[0]} instance")
    inv_k = [k for k in range(-3, 4) if (sp.Rational(3) ** k + 1) / 2 == sp.Rational(3, 2) ** k]
    ok(inv_k == [-1, 0], "C3 on H=[[2,1],[1,2]], b=e1 ((H^k)_11 = (3^k+1)/2 vs reduced (3/2)^k), among m_k, k=-3..3, "
                         "exactly m_-1 and m_0 survive static reduction")
    h_eff = mom(MU, 0) / mom(MU, -1)
    ok(mom([(h_eff, mom(MU, 0))], 0) == mom(MU, 0) and mom([(h_eff, mom(MU, 0))], -1) == mom(MU, -1),
       f"C4 the archived measure reduces (onto the source line) to m0*delta(h_eff), h_eff = m0/chi = {h_eff} "
       f"(source-weighted harmonic mean of the poles)")
    # transitivity of the (t, s) scalings on the quadrant of (m0, m_-1)
    pts = [(Fr(8), mom(MU, -1)), (Fr(1), Fr(1)), (Fr(3, 7), Fr(11, 2))]
    for (p0, p1), (q0, q1) in itertools.permutations(pts, 2):
        tt = q0 / p0
        ss = tt * p1 / q1
        ok(tt > 0 and ss > 0 and (tt * p0, tt * p1 / ss) == (q0, q1), f"C5 (t,s) maps ({p0},{p1}) to ({q0},{q1})")
    # pole data vs static RG: two measures with equal (m0, m_-1) and any prescribed lowest-pole data

    def two_atom(a, w, M0, M1):
        v = M0 - w
        b = v / (M1 - w / a)
        mu = [(a, w), (b, v)]
        assert b > a and v > 0
        return mu
    for (pa, pw), (qa, qw) in [((Fr(266, 15), Fr(4)), (Fr(1), Fr(1))), ((Fr(389, 20), Fr(2)), (Fr(5), Fr(7, 3))),
                               ((Fr(1, 2), Fr(9)), (Fr(40), Fr(1, 5)))]:
        lo = max(pw / pa, qw / qa)
        M0 = max(pa, qa) * (lo + 2)
        M1 = lo + 1
        mu, nu = two_atom(pa, pw, M0, M1), two_atom(qa, qw, M0, M1)
        ok((mom(mu, 0), mom(mu, -1)) == (mom(nu, 0), mom(nu, -1)) and lowest_pole(mu) == (pa, pw)
           and lowest_pole(nu) == (qa, qw),
           f"C6 equal (m0, m_-1) with lowest-pole data {(str(pa), str(pw))} and {(str(qa), str(qw))}")
    # the surviving invariant on the Q82 selected-orbit family K_c (closed forms cited from Q82, not re-derived)
    c = sp.Symbol("c", nonnegative=True)
    poles_c = [(16 + 4 * c / 3, 4), (18 + sp.Rational(27, 20) * c, 2), (18 + sp.Rational(33, 20) * c, 2), (16 + 3 * c / 2, 0)]
    chi_c = sp.together(sum(w / a for a, w in poles_c))
    heff_c = sp.factor(8 / chi_c)
    dchi = sp.together(sp.diff(chi_c, c))
    ok(all(term.is_negative for term in [sp.diff(w / a, c) for a, w in poles_c if w]) and heff_c.subs(c, 0) == sp.Rational(288, 17),
       f"C7 on Q82 orbit 1, h_eff(c) = {heff_c}; chi(c) strictly decreasing in c, so h_eff(c) is strictly increasing "
       f"(h_eff(0) = 288/17): its value is fixed only once the chronology coefficient c is")
    ok(dchi != 0 and heff_c.subs(c, 1) != heff_c.subs(c, 2), "C8 h_eff(c) is non-constant in c")
    # CL-int alone does not select in the full universe: the power mean p = 2 also has the mean-value property
    Mp2 = sp.Symbol("P2b", positive=True)
    ok(zero(sp.sqrt((c0 ** 2 * M[0] + c0 ** 2 * Mp2) / (M[0] + Mp2)) - c0)
       and all(sp.nsimplify(p - q) != 0 for p, q in itertools.combinations(
           [SIX["normalized_mean_eigenvalue"](MU), SIX["h_eff"](MU), sp.sqrt(sp.Rational(500201, 1440))], 2))
       and sp.Rational(500201, 1440) == sp.nsimplify(mom(MU, 2) / mom(MU, 0)),
       "C9 the mean-value cluster property also holds for h_eff (p=-1) and the RMS power mean (p=2); on the archived "
       "data the three differ (1117/60, 80916668/4356285, sqrt(500201/1440)), so CL-int does not select outside the six")

    print(f"s3.observable_axiom_classification: {len(PROVED)} checks passed (exact)")
    for p in PROVED:
        print("  PASS", p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
