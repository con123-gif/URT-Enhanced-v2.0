#!/usr/bin/env python3
"""s1 · P1.4f(i) farm job: do C + C11-Q60 cut the 2-dim PC_4 families to finitely many points, and which c do they allow?

System over K = Q(zeta_10), complexified charge conjugation (conj lambda_n -> lambda_{-n}, conj mu_n -> mu_{-n}):
    PC_4 (6 quadrics, P1.4e) + {a - b, s} (C11-Q60 shape, this result's Part J) + t a - 1 (a != 0; then t = c/d).
Every real solution of PC_4 & C & C11-Q60 is a point of this variety with lambda_{-n} = conj lambda_n.
Output: Groebner basis (grevlex) size, Krull dimension; if 0-dim, the number of solutions with multiplicity and the
characteristic polynomial of multiplication by t (its roots are the possible c/d).
Exit 0 = zero-dimensional (finitely many points; c/d among the roots printed); exit 3 = positive-dimensional.
"""
import contextlib
import io
import itertools
import runpy
import sys
import time
from pathlib import Path

import sympy as sp

T0 = time.time()
HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
LOG = []


def say(s):
    print(s, flush=True)
    LOG.append(s)


buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    C = runpy.run_path(str(HERE / "certificate.py"), run_name="s1_p14f_import")
assert not C["FAILS"], C["FAILS"]
E = C["E"]
zs, LAM, MU, PC4, SH = E["zs"], E["LAM"], E["MU"], E["PC4"], E["SH"]
COEF = {str(k): v for k, v in C["COEF"].items()}
a, b, s = COEF["ca"], COEF["cb"], COEF["cs"]
UNK = [LAM[2], MU[2], LAM[8], MU[8], LAM[4], MU[4], LAM[6], MU[6]]
t = sp.Symbol("t")
GENS = UNK + [t]
ZETA = sp.exp(sp.I * sp.pi / 5)
KF = sp.QQ.algebraic_field(ZETA)
F = [sp.expand(p.subs(zs, ZETA)) for p in PC4 + [a - b, s, t * a - 1]]
say(f"certificate re-executed ({C['NCHK']} checks, 0 failures) in {time.time() - T0:.1f} s; Groebner on {len(F)} polys")
tg = time.time()
GB = sp.groebner(F, *GENS, order="grevlex", domain=KF)
LMS = [sp.Poly(p, *GENS, domain=KF).monoms(order="grevlex")[0] for p in GB.exprs]
NV = len(GENS)
KD = max(r for r in range(NV + 1) for S in itertools.combinations(range(NV), r)
         if not any(all(lm[j] == 0 for j in range(NV) if j not in S) for lm in LMS))
say(f"Groebner basis {len(GB.exprs)} elements ({time.time() - tg:.1f} s); Krull dimension {KD}")
if KD != 0:
    say("VERDICT: positive-dimensional: C + C11-Q60 do NOT cut the PC_4 families to finitely many points (complexified)")
    (OUT / "groebner_pc4_c11.txt").write_text("\n".join(LOG) + "\n")
    sys.exit(3)
PURE = [min(m[i] for m in LMS if all(m[j] == 0 for j in range(NV) if j != i)) for i in range(NV)]
STD = [mono for mono in itertools.product(*[range(p) for p in PURE])
       if not any(all(mono[j] >= lm[j] for j in range(NV)) for lm in LMS)]
say(f"zero-dimensional: {len(STD)} solutions with multiplicity (a != 0)")
import flint


def charpoly_norm(gb, gens, std, var):
    """Norm to Q of the characteristic polynomial of multiplication by var on K[gens]/I (exact, flint)."""
    idx = {mono: i for i, mono in enumerate(std)}
    m = len(std)
    mod = [flint.fmpq(int(c.numerator), int(c.denominator)) for c in KF.mod.to_list()]   # monic, highest first
    deg = len(mod) - 1
    comp = flint.fmpq_mat(deg, deg)                    # multiplication by the generator on (1, g, ..., g^{deg-1})
    for i in range(1, deg):
        comp[i, i - 1] = 1
    for i in range(deg):
        comp[i, deg - 1] = -mod[deg - i]
    pw = [flint.fmpq_mat(deg, deg, [1 if i == j else 0 for i in range(deg) for j in range(deg)])]
    for _ in range(deg - 1):
        pw.append(pw[-1] * comp)
    big = flint.fmpq_mat(deg * m, deg * m)
    for j, mono in enumerate(std):
        r = gb.reduce(sp.expand(var * sp.Mul(*[g**e for g, e in zip(gens, mono)])))[1]
        for term, cf in sp.Poly(r, *gens, domain=KF).as_dict(native=True).items():
            cl = cf.to_list()[::-1]                     # lowest degree first
            blk = flint.fmpq_mat(deg, deg)
            for e, c in enumerate(cl):
                blk += flint.fmpq(int(c.numerator), int(c.denominator)) * pw[e]
            i = idx[term]
            for r1 in range(deg):
                for c1 in range(deg):
                    big[deg * i + r1, deg * j + c1] = blk[r1, c1]
    return big.charpoly()


CPN = charpoly_norm(GB, GENS, STD, t)
FAC = CPN.factor()
say(f"norm to Q of the characteristic polynomial of t = c/d (degree {CPN.degree()} = 4 x {len(STD)}): factors")
for fct, e in FAC[1]:
    rts = [complex(r) for r, _ in fct.complex_roots()] if fct.degree() <= 12 else []
    say(f"    ({fct})^{e}" + (f"   roots ~ {[round(r.real, 9) if abs(r.imag) < 1e-12 else r for r in rts]}" if rts else ""))
say("VERDICT: zero-dimensional; c/d is a root of the polynomial above (c = d/6 <=> t = 1/6 at the 20 pullbacks)")
(OUT / "groebner_pc4_c11.txt").write_text("\n".join(LOG) + "\n")
sys.exit(0)
