#!/usr/bin/env python3
"""Certificate for s2.gate_a_c_fibre (P2.2). Exits non-zero on failure and prints what it proved.

P2.2 asks for the moduli space M of Gate A choices. M fibres over the dictionary: the recorded native premises
select four Q24 orbits of A5 dictionary classes (not three, as the P2.1 ledger said). Over each orbit this
certificate computes the coefficient fibre of K_c = H + c*Abar_Q(D) exactly.

Part A  Base. Executes the archived Q65 certificate unmodified. It re-executes Q64, whose own checks include
        the two orbit-5 statements. Also executes the archived Q82 certificate unmodified. Result: four disjoint
        orbits O1, O3, O5, X of 8 classes, each selected by a recorded premise.
Part B  Re-derivation of Q86 Part 3 (n = 1), prior work, not new (all 768 classes). K_c w63 = c w63 for every class
        and every c. The two URT successors 2h, 2h+1 of every history have opposite parity, and so do the two URT
        predecessors h, h+32. So Q w63 = Q^T w63 = 0, hence A_Q w63 = w63. Every dictionary class and every A5
        code permutation maps the parity character to +-itself, so Abar w63 = w63, and H w63 = 0. Each step is
        checked exactly, and the conclusion is also checked directly on all 768 classes.
Part C  CLASSIFICATION (the 32 classes of the four orbits). The exact characteristic polynomial of Abar on each
        Walsh block, factored over Q. Every factor has degree <= 2. The factorisation is constant on each orbit.
Part D  The coefficient fibre over each orbit, in exact Q(sqrt d) arithmetic:
        - the gap of K_c as a function of c > 0, and the wall where the parity history stops being the lightest mode;
        - the four source-visible quartet poles (P5, P3+, P3-, dark), cross-checked against Part C, and every
          positive-c collision between them;
        - the source weights (c-blind), and how the sign of the P3 split moves under the <I,R,S> operations.
"""
import contextlib
import io
import os
import runpy
import sys
import time
from fractions import Fraction as Fr
from math import lcm

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
Q65 = "research_archive/2026-11-13_q65_horizon_conditioned_selection/Q65_HORIZON_SELECTION_CERTIFICATE.py"
Q82 = "research_archive/2026-11-13_q82_oriented_source_weights/Q82_ORIENTED_SOURCE_WEIGHTS_CERTIFICATE.py"
N = 64
FAILS = []


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        print("  FAIL:", msg)
    return cond


def popc(x):
    return bin(x).count("1")


# ---------------------------------------------------------------- exact arithmetic in Q(sqrt d)
def squarefree(n):
    """(f, r) with n = f^2 r, r squarefree (n >= 0)."""
    if n == 0:
        return 0, 0
    f, r, p = 1, n, 2
    while p * p <= r:
        while r % (p * p) == 0:
            r //= p * p
            f *= p
        p += 1
    return f, r


class QS:
    """a + b*sqrt(d), a, b rational, d a squarefree integer >= 1 (d = 1 means rational, b folded into a)."""

    def __init__(self, a, b=0, d=1):
        a, b = Fr(a), Fr(b)
        if d == 1:
            a, b = a + b, Fr(0)
        if b == 0:
            d = 1
        self.a, self.b, self.d = a, b, d

    def _co(self, o):
        if not isinstance(o, QS):
            o = QS(o)
        d = self.d if self.d != 1 else o.d
        check(o.d in (1, d) and self.d in (1, d), "Q(sqrt d) arithmetic within one field")
        return o, d

    def __add__(self, o):
        o, d = self._co(o)
        return QS(self.a + o.a, self.b + o.b, d)

    def __sub__(self, o):
        o, d = self._co(o)
        return QS(self.a - o.a, self.b - o.b, d)

    def __mul__(self, o):
        o, d = self._co(o)
        return QS(self.a * o.a + self.b * o.b * d, self.a * o.b + self.b * o.a, d)

    def inv(self):
        n = self.a * self.a - self.b * self.b * self.d
        check(n != 0, "invertible in Q(sqrt d)")
        return QS(self.a / n, -self.b / n, self.d)

    def __truediv__(self, o):
        o, _ = self._co(o)
        return self * o.inv()

    def sign(self):
        """exact sign of a + b sqrt(d)"""
        sa = (self.a > 0) - (self.a < 0)
        sb = (self.b > 0) - (self.b < 0)
        if sb == 0 or sa == sb:
            return sa if sa != 0 else sb
        if sa == 0:
            return sb
        lhs, rhs = self.a * self.a, self.b * self.b * self.d   # |a| vs |b| sqrt d
        return sa if lhs > rhs else (sb if lhs < rhs else 0)

    def cmp(self, o):
        """exact sign of self - o, also across two different quadratic fields"""
        if not isinstance(o, QS):
            o = QS(o)
        if self.d == o.d or self.d == 1 or o.d == 1:
            return (self - o).sign()
        u = QS(self.a - o.a, self.b, self.d)        # self - o = u - o.b sqrt(o.d), u in Q(sqrt self.d)
        su, sv = u.sign(), (o.b < 0) - (o.b > 0)    # sign of -o.b sqrt(o.d)
        if su == 0 or su == sv:
            return sv if su == 0 else su
        s2 = (u * u - QS(o.b * o.b * o.d)).sign()  # |u| vs |o.b| sqrt(o.d)
        return su if s2 > 0 else (sv if s2 < 0 else 0)

    def __eq__(self, o):
        return self.cmp(o) == 0

    def __lt__(self, o):
        return self.cmp(o) < 0

    def __hash__(self):
        return hash((self.a, self.b, self.d))

    def f(self):
        return float(self.a) + float(self.b) * self.d ** 0.5

    def __repr__(self):
        if self.b == 0:
            return str(self.a)
        return f"{self.a} {'+' if self.b > 0 else '-'} {abs(self.b)}*sqrt({self.d})"


def qs_sqrt(x):
    """sqrt of a non-negative rational as an element of Q(sqrt d)."""
    x = Fr(x)
    check(x >= 0, "sqrt of a non-negative rational")
    n, m = x.numerator * x.denominator, x.denominator          # sqrt(p/q) = sqrt(p q)/q
    f, r = squarefree(n)
    return QS(0, Fr(f, m), r) if r != 1 else QS(Fr(f, m))


def real_roots(coeffs):
    """Exact roots of an integer polynomial of degree <= 2 with real roots; coeffs high -> low."""
    while coeffs and coeffs[0] == 0:
        coeffs = coeffs[1:]
    if len(coeffs) == 2:
        a, b = coeffs
        return [QS(Fr(-b, a))]
    a, b, c = coeffs
    disc = b * b - 4 * a * c
    check(disc >= 0, "quadratic factor has real roots")
    s = qs_sqrt(Fr(disc))
    return sorted([(QS(-b) - s) / QS(2 * a), (QS(-b) + s) / QS(2 * a)], key=lambda z: z.f())


# ---------------------------------------------------------------- Part A: the base
def part_a():
    print("Part A — the dictionary base: archived Q65 (re-executes Q64) and Q82, unmodified")
    cwd = os.getcwd()
    os.chdir(ROOT)
    sys.path.insert(0, ROOT)
    g = {}
    try:
        for name, rel in (("Q65", Q65), ("Q82", Q82)):
            t0 = time.time()
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    g[name] = runpy.run_path(os.path.join(ROOT, rel))
            except SystemExit as e:
                check(e.code in (0, None), f"{name} archived certificate exited {e.code}")
                return None
            print(f"  {name} archived certificate executed unmodified, its own checks passed ({time.time() - t0:.1f} s)")
    finally:
        os.chdir(cwd)
    g65, g82 = g["Q65"], g["Q82"]
    g64 = g65["G"]
    orbit_of = g64["orbit_of"]
    O = {"1": frozenset(g65["O1"]), "3": frozenset(g65["O3"]), "5": frozenset(g65["O5"]), "X": frozenset(g65["X"])}
    check(all(len(v) == 8 for v in O.values()), "four orbits of 8 classes")
    labs = list(O)
    check(all(not (O[a] & O[b]) for i, a in enumerate(labs) for b in labs[i + 1:]), "the four orbits are disjoint")
    check(set(g65["classes"]) == set(g82["classes"]) and len(g82["classes"]) == 768, "Q65 and Q82 index the same 768 classes")
    check(O["1"] == frozenset(g82["W64"]), "orbit 1 is Q82's selected orbit")
    q24 = g65["q24"]
    check(all(q24(min(v)) == v for v in O.values()), "each is one Q24 <I,R,S> orbit")
    # the recorded selections, re-read from the executed certificates' own objects
    top = g65["top"]
    sel = {
        "orbit 1": ["Q64 conditioned likelihood", "Q65 n = 1, 2", "Q65 one-step Bayes marginal and mode", "Q65 uniform-marginal bridge"],
        "orbit 3": ["Q65 n-step admissibility conditioning, n = 3..11"],
        "orbit 5": ["Q65 admissibility as data, P(one step admissible)", "Q64 unconditioned linear Q3 overlap (non-C3 lifts)"],
        "orbit X": ["Q65 n = 12..30 and the Doob limit (16 tied lifts)"],
    }
    check(set(top(g65["adm"])[0]) == O["5"] and set(top(g65["ev"])[0]) == O["5"], "Q65: admissibility as data selects orbit 5")
    check({orbit_of.get(D) for D in g64["Wl"]} == {5} and set(g64["Wl"]) == O["5"], "Q64: linear Q3 overlap maximal on orbit 5")
    check({orbit_of.get(D) for D in g64["Wr"]} == {3, 5} and set(g64["Wr"]) == O["3"] | O["5"],
          "Q64: unconditioned (raw) likelihood ties orbits 3 and 5")
    check(set(top(g65["Z"])[0]) == O["1"] and set(top(g65["P"])[0]) == O["1"], "Q65: one-step Bayes marginal and mode select orbit 1")
    W = g65["winners"]
    check(all(W[n][0] == O["1"] for n in (1, 2)) and all(W[n][0] == O["3"] for n in range(3, 12))
          and all(W[n][0] == O["X"] for n in range(12, 31)), "Q65 horizon winners: 1 (n = 1, 2), 3 (n = 3..11), X (n = 12..30)")
    for b, srcs in sel.items():
        print(f"  {b}: selected by " + "; ".join(srcs))
    print("  orbits 3 and 5 also tie under the unconditioned raw likelihood (Q64, sigma_1); recorded there as a non-selection")
    return g65, g82, O


# ---------------------------------------------------------------- Part B: the parity mass, all 768 classes
def part_b(g82):
    print("Part B — K_c w63 = c w63 on every one of the 768 dictionary classes (re-derives Q86 Part 3, n = 1)")
    Q2i, A240, code, index = g82["Q2i"], g82["A240"], g82["code"], g82["index"]
    perms, Hm, wal, classes = g82["perms"], g82["Hm"], g82["wal"], g82["classes"]
    p = wal[:, 63].astype(np.int64)                     # (-1)^popcount: history parity and code parity alike
    check(all(popc((2 * h) % N) % 2 != popc((2 * h + 1) % N) % 2 for h in range(N)), "successors 2h, 2h+1 have opposite parity")
    check(all(popc(h) % 2 != popc(h + 32) % 2 for h in range(32)), "predecessors h, h+32 have opposite parity")
    check(not (Q2i @ p).any() and not (Q2i.T @ p).any(), "Q w63 = 0 and Q^T w63 = 0 (history coordinates)")
    eps = {}
    for D in classes:
        s = {(popc(index(h, D)) + popc(h)) % 2 for h in range(N)}
        eps[D] = s
    check(all(len(s) == 1 for s in eps.values()), "every dictionary class maps the parity character to +-itself")
    check(all(abs(int(p[np.asarray(q)] @ p)) == N for q in perms), "every A5 code permutation maps w63 to +-w63")
    check(not (Hm @ p).any(), "H w63 = 0")
    t0 = time.time()
    bad = [D for D in classes if not (A240(code(Q2i, D)) @ p == 240 * p).all()]
    check(not bad, f"direct check: Abar_Q(D) w63 = w63 fails on {len(bad)} classes")
    one = np.ones(N, dtype=np.int64)
    check(not (A240(code(Q2i, min(classes))) @ one).any() and not (Hm @ one).any(), "the constant is a zero mode of H and Abar")
    print(f"  Q and Q^T annihilate w63; parity is +-preserved by all 768 classes and all 60 A5 permutations; H w63 = 0")
    print(f"  direct: 240 Abar_Q(D) w63 = 240 w63 on all 768 classes ({time.time() - t0:.1f} s). Hence K_c w63 = c w63:")
    print(f"  in every dictionary, c is exactly the energy of the six-bit parity history (H gives it 0)")


# ---------------------------------------------------------------- Part C: Walsh-block spectra on the four orbits
EXPECT = {   # orbit -> Walsh block k -> sorted factorisation {primitive integer factor (high -> low): multiplicity}
    "1": {0: {(1, 0): 1}, 1: {(180, -660, 601): 3}, 2: {(1, -3): 1, (3, -4): 4, (15, -29): 5, (5, -7): 5},
          3: {(20, -33): 4, (20, -27): 4, (30, -47): 6, (30, -43): 6}, 4: {(3, -2): 1, (2, -3): 4, (15, -22): 5, (5, -6): 5},
          5: {(180, -420, 241): 3}, 6: {(1, -1): 1}},
    "3": {0: {(1, 0): 1}, 1: {(36, -132, 101): 3}, 2: {(15, -29): 1, (10, -21): 4, (5, -9): 5, (15, -17): 5},
          3: {(400, -1200, 863): 4, (900, -2700, 1973): 6}, 4: {(5, -6): 1, (15, -13): 4, (5, -8): 5, (15, -22): 5},
          5: {(180, -420, 241): 3}, 6: {(1, -1): 1}},
    "5": {0: {(1, 0): 1}, 1: {(36, -132, 101): 3}, 2: {(15, -29): 1, (30, -73): 4, (15, -23): 5, (15, -17): 5},
          3: {(400, -1200, 863): 4, (900, -2700, 1973): 6}, 4: {(5, -8): 5, (5, -6): 10},
          5: {(180, -420, 241): 3}, 6: {(1, -1): 1}},
    "X": {0: {(1, 0): 1}, 1: {(180, -660, 601): 3}, 2: {(5, -7): 1, (30, -47): 4, (5, -9): 5, (3, -5): 5},
          3: {(400, -1200, 871): 4, (30, -47): 6, (30, -43): 6}, 4: {(3, -2): 1, (1, -1): 4, (5, -8): 5, (15, -22): 5},
          5: {(180, -420, 241): 3}, 6: {(1, -1): 1}},
}
HK = {k: 2 * k * (6 - k) for k in range(7)}


def factorise(M):
    import flint
    cp = flint.fmpq_mat([[flint.fmpq(x.numerator, x.denominator) for x in r] for r in M]).charpoly()
    co = [Fr(int(c.p), int(c.q)) for c in cp.coeffs()]          # low -> high
    den = 1
    for c in co:
        den = lcm(den, c.denominator)
    zp = flint.fmpz_poly([int(c * den) for c in co])
    content, facs = zp.factor()
    out = {}
    for f, e in facs:
        cs = [int(c) for c in f.coeffs()][::-1]                   # high -> low
        if cs[0] < 0:
            cs = [-c for c in cs]
        out[tuple(cs)] = out.get(tuple(cs), 0) + int(e)
    return out


def part_c(g82, O):
    print("Part C — CLASSIFICATION: exact spectrum of Abar_Q(D) on every Walsh block, four orbits (32 classes)")
    A240, code, Q2i, wal, Pi = g82["A240"], g82["code"], g82["Q2i"], g82["wal"], g82["Pi"]
    cols = {k: [m for m in range(N) if popc(m) == k] for k in range(7)}
    spec = {}
    for b, Os in O.items():
        seen = set()
        for D in sorted(Os):
            A = A240(code(Q2i, D))
            check(all((Pi[k] @ A == A @ Pi[k]).all() for k in range(7)), f"orbit {b}: Abar preserves every Walsh block")
            fac = {}
            for k in range(7):
                Wk = wal[:, cols[k]]
                Mk = Wk.T @ A @ Wk                                  # = 64 * 240 * Abar on block k
                fac[k] = factorise([[Fr(int(v), 64 * 240) for v in r] for r in Mk])
                check(all(len(f) <= 3 for f in fac[k]), f"orbit {b}, block {k}: every factor has degree <= 2")
                check(sum((len(f) - 1) * e for f, e in fac[k].items()) == len(cols[k]), f"orbit {b}, block {k}: degree")
            seen.add(tuple(tuple(sorted(fac[k].items())) for k in range(7)))
            spec[b] = fac
        check(len(seen) == 1, f"orbit {b}: the block spectra are constant on the orbit")
        for k in range(7):
            check(spec[b][k] == EXPECT[b][k], f"orbit {b}, Walsh {k}: factorisation {spec[b][k]} != expected")
    for b in O:
        print(f"  orbit {b}:")
        for k in range(7):
            fs = ", ".join(f"({' '.join(str(c) for c in f)})^{e}" for f, e in sorted(spec[b][k].items()))
            print(f"    Walsh {k} (dim {len(cols[k])}, H = {HK[k]}): charpoly factors (coefficients high -> low): {fs}")
    return spec


# ---------------------------------------------------------------- Part D: the coefficient fibre
def all_roots(fac):
    rs = []
    for f, e in fac.items():
        for r in real_roots(list(f)):
            rs += [r] * e
    return sorted(rs, key=lambda z: z.f())


def part_d(g65, g82, O, spec):
    print("Part D — the coefficient fibre over each orbit (exact)")
    data, eq = g82["data"], set(g82["eq"])
    clsof, ops8 = g65["G"]["clsof"], g65["G"]["ops8"]
    opname = ["e", "I", "R", "S", "RS", "SR", "IR", "IS"]
    out = {}
    for b, Os in O.items():
        lam = {k: all_roots(spec[b][k]) for k in range(7)}
        check(lam[0] == [QS(0)] and lam[6] == [QS(1)], f"orbit {b}: constant 0, parity 1")
        lmin = {k: lam[k][0] for k in range(1, 6)}
        for k in range(1, 6):   # the float ordering is only a guess: confirm the minimum exactly
            check(all(not (z < lmin[k]) for z in lam[k]), f"orbit {b}: exact minimum of Walsh {k}")
        # every block other than Walsh 4 lies strictly above 1: its line H_k + c*lambda never meets the parity line c
        for k in (1, 2, 3, 5):
            check(QS(1) < lmin[k], f"orbit {b}: Abar > 1 on Walsh {k}")
        l4 = lmin[4]
        if l4 < QS(1):
            cgap = QS(HK[4]) / (QS(1) - l4)
            gap = f"gap(K_c) = c for 0 < c <= {cgap}, = 16 + ({l4})c for c >= {cgap}"
        else:
            cgap = None
            gap = "gap(K_c) = c for every c > 0 (the parity history is the lightest mode for all c)"
        # quartet poles, from Q82's data, cross-checked against the block spectra
        base = {data[D][:4] for D in Os}
        check(len(base) == 1, f"orbit {b}: pole data constant on the orbit")
        a2, a4, s, q = next(iter(base))
        disc = 2 * q - s * s
        check(disc > 0, f"orbit {b}: non-degenerate P3 pair")
        rt = qs_sqrt(disc)
        mu_m, mu_p = QS(s / 2) - rt * QS(Fr(1, 2)), QS(s / 2) + rt * QS(Fr(1, 2))
        check(spec[b][2].get(tuple(_lin(a2)), 0) >= 4, f"orbit {b}: P5 slope {a2} is a 4-fold Walsh-2 eigenvalue")
        check(spec[b][4].get(tuple(_lin(a4)), 0) >= 4, f"orbit {b}: dark slope {a4} is a 4-fold Walsh-4 eigenvalue")
        w3 = all_roots(spec[b][3])
        check(sum(1 for z in w3 if z == mu_m) >= 4 and sum(1 for z in w3 if z == mu_p) >= 4,
              f"orbit {b}: P3 slopes mu+- are 4-fold Walsh-3 eigenvalues")
        lines = {"P5": (16, QS(a2)), "P3+": (18, mu_p), "P3-": (18, mu_m), "dark": (16, QS(a4))}
        walls = []
        names = list(lines)
        for i, u in enumerate(names):
            for v in names[i + 1:]:
                (h1, s1), (h2, s2) = lines[u], lines[v]
                ds = s1 - s2
                if ds.sign() == 0:
                    check(h1 != h2, f"orbit {b}: {u}, {v} are not identical lines")
                    continue
                cc = QS(h2 - h1) / ds
                if cc.sign() > 0:
                    walls.append((cc, u, v))
        walls.sort(key=lambda t: t[0].f())
        devs = {}
        for D in Os:
            devs.setdefault(data[D][4] - 2 * s, []).append(D)
        hit = len(Os & eq)
        # the sign of the P3 split under the eight <I,R,S> operations
        sgn = {D: (data[D][4] - 2 * s > 0) - (data[D][4] - 2 * s < 0) for D in Os}
        moves = {}
        for name, op in zip(opname, ops8):
            img = {D: clsof(op(D)) for D in Os}
            check(all(E in Os for E in img.values()), f"orbit {b}: operation {name} preserves the orbit")
            rel = {sgn[D] * sgn[img[D]] for D in Os}
            moves[name] = "keeps" if rel == {1} else "flips" if rel == {-1} else "fixes (no split)" if rel == {0} else "mixed"
        out[b] = dict(l4=l4, cgap=cgap, walls=walls, devs=sorted(devs), hit=hit, disc=disc, moves=moves,
                      lines=lines, counts={dv: len(v) for dv, v in devs.items()})
        print(f"  orbit {b}:")
        print(f"    parity line c; Walsh-block minima: " + ", ".join(f"W{k} {lmin[k]} (~{lmin[k].f():.6f})" for k in range(1, 6)))
        print(f"    {gap}")
        print(f"    quartet poles: P5 16 + ({a2})c; P3+- 18 + ({mu_p})c, 18 + ({mu_m})c; dark 16 + ({a4})c")
        for cc, u, v in walls:
            kind = "dark branch: no source weight, invisible to G3 and G5" if "dark" in (u, v) else \
                "both branches carry source weight: a double pole of the joint source G3 + G5"
            print(f"    wall: {u} = {v} at c = {cc} ~ {cc.f():.6f}  ({kind})")
        if not walls:
            print("    no positive-c pole collision")
        for dv in sorted(devs):
            w = QS(2) + QS(dv) / rt
            print(f"    {len(devs[dv])} classes: t - 2s = {dv}; weights P5 4, P3 ({w}, {QS(4) - w}) ~ ({w.f():.6f}, {4 - w.f():.6f}), dark 0")
        print(f"    (4,2,2,0) on {hit}/8 classes; sign of the P3 split under <I,R,S>: "
              + ", ".join(f"{k} {v}" for k, v in moves.items()))
    return out


def _lin(r):
    """primitive integer linear factor (a, -b) with root r = b/a"""
    r = Fr(r)
    return (r.denominator, -r.numerator)


def main():
    t0 = time.time()
    A = part_a()
    if A is None:
        print(f"\nFAILED: {len(FAILS)} check(s)")
        return 1
    g65, g82, O = A
    part_b(g82)
    spec = part_c(g82, O)
    R = part_d(g65, g82, O, spec)

    # Every number stated in RESULT.md is asserted here.
    s37, s29 = qs_sqrt(37), qs_sqrt(29)
    check(R["1"]["cgap"] == QS(48) and R["X"]["cgap"] == QS(48) and R["3"]["cgap"] == QS(120) and R["5"]["cgap"] is None,
          "gap walls 48 (orbits 1, X), 120 (orbit 3), none (orbit 5)")
    check(R["1"]["l4"] == QS(Fr(2, 3)) and R["X"]["l4"] == QS(Fr(2, 3)) and R["3"]["l4"] == QS(Fr(13, 15)) and R["5"]["l4"] == QS(Fr(6, 5)),
          "Walsh-4 minima 2/3, 2/3, 13/15, 6/5")
    exp_walls = {
        "1": [(QS(Fr(40, 3)), {"P3-", "dark"})],
        "3": [(QS(40) / (QS(12) + s37), {"P5", "P3-"}), (QS(40) / (QS(12) - s37), {"P5", "P3+"})],
        "5": [(QS(120) / (QS(56) + s37 * QS(3)), {"P5", "P3-"}), (QS(120) / (QS(56) - s37 * QS(3)), {"P5", "P3+"}),
              (QS(240) + s37 * QS(40), {"P3-", "dark"})],
        "X": [(QS(120) / (QS(4) + s29 * QS(3)), {"P5", "P3-"})],
    }
    for b, ws in exp_walls.items():
        got = [(c, {u, v}) for c, u, v in R[b]["walls"]]
        check(len(got) == len(ws) and all(g[0] == w[0] and g[1] == w[1] for g, w in zip(got, ws)),
              f"orbit {b}: walls {got} != expected {ws}")
    check(R["1"]["devs"] == [0] and R["1"]["hit"] == 8, "orbit 1: (4,2,2,0) on all 8 classes")
    for b, dv in (("3", Fr(6, 5)), ("5", Fr(6, 5)), ("X", Fr(2, 5))):
        check(R[b]["devs"] == [-dv, dv] and R[b]["counts"] == {-dv: 4, dv: 4} and R[b]["hit"] == 0,
              f"orbit {b}: t - 2s = +-{dv}, 4 + 4 classes, (4,2,2,0) on none")
    check((R["3"]["disc"], R["5"]["disc"], R["X"]["disc"], R["1"]["disc"]) == (Fr(37, 100), Fr(37, 100), Fr(29, 100), Fr(9, 100)),
          "P3 splittings (mu+ - mu-)^2 = 37/100, 37/100, 29/100, 9/100")
    split = {"e": "keeps", "I": "keeps", "R": "keeps", "IR": "keeps", "S": "flips", "RS": "flips", "SR": "flips", "IS": "flips"}
    for b in ("3", "5", "X"):
        check(R[b]["moves"] == split, f"orbit {b}: the P3 split is the S-character (S flips it; I and R keep it): {R[b]['moves']}")
    check(set(R["1"]["moves"].values()) == {"fixes (no split)"}, "orbit 1: no split to move")
    visible = {b: [c for c, u, v in R[b]["walls"] if "dark" not in (u, v)] for b in R}
    check([len(visible[b]) for b in ("1", "3", "5", "X")] == [0, 2, 2, 1],
          "collisions of source-carrying poles: none on orbit 1, two on orbits 3 and 5, one on orbit X")
    allw = [c for b in R for c, _, _ in R[b]["walls"]] + [R[b]["cgap"] for b in R if R[b]["cgap"] is not None]
    check(len({(c.a, c.b, c.d) for c in allw}) == len(allw) - 1, "the only wall value shared between orbits is 48 (orbits 1, X)")

    print()
    print("SUMMARY  base: four recorded dictionary branches, orbits 1, 3, 5, X (8 classes each)")
    print("SUMMARY  every class: K_c w63 = c w63 (Q86 Part 3, re-derived); c is the parity-history mass in every dictionary")
    print("SUMMARY  gap(K_c) = c up to 48 (orbits 1, X), up to 120 (orbit 3), for all c (orbit 5)")
    print("SUMMARY  collisions of source-carrying poles: orbit 1 none; orbit 3 40/(12+-sqrt37); orbit 5 120/(56+-3 sqrt37); "
          "orbit X 120/(4+3 sqrt29). Dark-branch collisions (no source weight): orbit 1 40/3; orbit 5 240+40 sqrt37")
    print("SUMMARY  weights c-blind: (4,2,2,0) on orbit 1 only; on orbits 3, 5, X the 4 + 4 sign split of the P3 weights "
          "is the S-character: S swaps the two P3 weights, I and R (forward/reverse) keep them")
    print(f"total {time.time() - t0:.1f} s")
    if FAILS:
        print(f"\nFAILED: {len(FAILS)} check(s)")
        return 1
    print("\nPASS (base, parity theorem, block spectra and coefficient fibre as stated)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
