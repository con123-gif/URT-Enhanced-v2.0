#!/usr/bin/env python3
"""Farm job s1-pc4-groebner-dim (P1.4e follow-up): the global dimension of PC_4 on the general Hopf lifts.

Question.  The certificate (same folder) proves that PC_4 (product compatibility on the channels k = +-4 only: 6 quadrics
in the 8 lift coordinates (lambda_n, mu_n) over Q(zeta_10)) has Jacobian rank 6 at the 20 pullbacks R_gF'P_h, so smooth
2-dimensional families pass through them; by Krull every component has dimension >= 2.  What is the global picture?

Method.  A reduced Groebner basis of PC_4 over K = Q(zeta_10) (sympy algebraic field, zeta = e^{i pi/5}), grevlex.  The
Krull dimension of K[l, m]/I is the largest set S of variables such that no leading monomial is supported inside S.
    dim = 2  =>  PC_4's zero set is purely 2-dimensional or has lower-dimensional pieces; the 20 pullbacks lie on 2-dim
                 components (with part F).  Records the leading monomials for the next step (parametrisation, C, C11-Q60).
    dim > 2  =>  PC_4 has a component of dimension > 2 (away from the 20 pullbacks, by part F).
Writes the verdict to out/groebner_pc4.txt; exits 0 on dim = 2, 3 otherwise (the outcome is the result).
"""
import itertools
import runpy
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)
t0 = time.time()
g = runpy.run_path(str(HERE / "certificate.py"), run_name="pc_data")
if g["FAILS"]:
    sys.exit("certificate checks failed: " + "; ".join(g["FAILS"]))
sp, UNK, FK, KF = g["sp"], g["UNK"], g["FK"], g["KF"]
t1 = time.time()
GB = sp.groebner(FK[:6], *UNK, order="grevlex", domain=KF)
t2 = time.time()
LM = [sp.Poly(p, *UNK, domain=KF).monoms(order="grevlex")[0] for p in GB.exprs]
best, witness = -1, None
for r in range(9):
    for S in itertools.combinations(range(8), r):
        if not any(all(lm[j] == 0 for j in range(8) if j not in S) for lm in LM):
            if r > best:
                best, witness = r, S
lines = ["P1.4e follow-up: PC_4 Groebner basis over Q(zeta_10), grevlex",
         f"basis size {len(GB.exprs)}; certificate {t1 - t0:.1f} s; Groebner {t2 - t1:.1f} s",
         f"leading monomials (variables {[str(u) for u in UNK]}): {LM}",
         f"Krull dimension {best}; a maximal independent set: {[str(UNK[j]) for j in (witness or ())]}"]
lines.append("VERDICT: " + ("dim PC_4 = 2 (the families of part F are top-dimensional)." if best == 2 else
                            f"dim PC_4 = {best} (not 2): read the leading monomials."))
txt = "\n".join(lines)
print(txt)
(OUT / "groebner_pc4.txt").write_text(txt + "\n")
sys.exit(0 if best == 2 else 3)
