#!/usr/bin/env python3
"""P1.3 consolidated: the v61 route's branch table (P1.2a-P1.3f), keyed to its open premises, plus the cross-route C12 row.

Run from this folder:  python certificate.py [--full]
Exit 0 iff every check passes.  Prints the branch table.

Part A  provenance.  Each cited result folder exists; its check.toml names the expected id, lane s1, problem, gating = true.
Part B  re-execution.  The three review-pending branch-deciding certificates (P1.3d, P1.3e, P1.3f) run as subprocesses from
        their own folders: exit 0, no FAIL line, the pinned check count in their summary line.  With --full, also P1.1,
        P1.2a, P1.2b, P1.3a, P1.3b, P1.3c (established; each is a gating team-CI check of its own on every push) and the Hopf
        consolidation (cross-route row), about 2 more minutes in the sandbox.
Part C  independent exact re-derivations (sympy / Fraction / engine), not by running the cited code:
        C1  the untied p = 0 ring: hop block B = (r_t - kappa_t g0)/2 on v61's g0 = sigma1 (x) 1_2, eigenvalues, det B = N(B)^2,
            the per-sector quadratic and its root count (single pole iff N(B) = 0), the radicand factorisation (P1.3d ii)
            and the single branch point E* = ln(r_t/a) on S;
        C2  O meets S at r_t = 1 only at c_t = 1 for every 0 < M < 1; the common cone then gives a = d = 1/2; the inherited
            metric c_t = 2/sqrt5 has N(B) = 1/20 != 0;
        C3  the v61 half of the C11 dichotomy: H8 = im Ph has no A5-invariant vector (character sum over the 60 rotations on
            the 20 faces, engine), so every A5-invariant source-function join has zero linear part and C11-Q60 reads 0 = P8
            with rank P8 = 8 (engine carrier projector, exact);
        C4  the last step of the T-tie RP verdict: alpha = a + i e0, beta = r_t - i w (real a, e0, w; r_t > 0):
            alpha/beta real and beta real  <=>  w = 0 and e0 = 0; alpha/beta alone is real on e0 = -a w / r_t.
Part D  the branch table: every tie has a C13 row and an RP row; each C11 reading has exactly one row; every decided row
        cites registered checks; every closed non-empty row keeps C12 free; no row is UNIQUE; every OPEN row carries a next
        step; the cross-route row's cited text is present in the Hopf consolidation.

No measured or fitted value enters.  delta_star and delta_cl do not enter.  v61's R_EXACT and M_EXACT enter only inside the
re-executed cited certificates (unmodified, imported there).  No random matrices.
"""
import argparse
import re
import subprocess
import sys
import time
import tomllib
from fractions import Fraction
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from cathedral_engine.geometry import icosahedron, a5_rotations   # noqa: E402
from cathedral_engine.histories import carrier_projectors          # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--full", action="store_true",
                help="also re-execute the established P1.1-P1.3c certificates and the Hopf consolidation")
ARGS = ap.parse_args()

T0 = time.time()
NCHK = 0
FAILS = []


def check(cond, msg):
    global NCHK
    NCHK += 1
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        FAILS.append(msg)


# key -> (folder, check id, problem in check.toml, summary regex, pinned count (None: line only), re-run by default)
CITED = {
    "P1.1": ("2026-12-04_s1_map_spec", "s1.map_spec", "P1.1",
             r"^PASS \(executed\): Parts A, B1, B2, B3, C1 exact", None, False),
    "P1.2a": ("2026-12-04_s1_v61_site_matter_factor", "s1.v61_site_matter_factor", "P1.2",
              r"ALL CHECKS PASSED \((\d+) checks\)", 106, False),
    "P1.2b": ("2026-12-04_s1_v61_link_dressed_deformations", "s1.v61_link_dressed_deformations", "P1.2b",
              r"ALL CHECKS PASSED \((\d+) reported checks", 100, False),
    "P1.3a": ("2026-12-04_s1_v61_wilson_family_pole", "s1.v61_wilson_family_pole", "P1.3",
              r"P1\.3a certificate: (\d+) checks passed", 109, False),
    "P1.3b": ("2026-12-04_s1_v61_t_tie_holonomy_pole", "s1.v61_t_tie_holonomy_pole", "P1.3",
              r"P1\.3b certificate: (\d+) checks passed", 109, False),
    "P1.3c": ("2026-12-04_s1_v61_all_ties_reduced_norm", "s1.v61_all_ties_reduced_norm", "P1.3",
              r"P1\.3c certificate: (\d+) checks passed", 74, False),
    "P1.3d": ("2026-12-06_s1_v61_os_single_pole_clock", "s1.v61_os_single_pole_clock", "P1.3",
              r"P1\.3d certificate: (\d+) checks passed", 80, True),
    "P1.3e": ("2026-12-06_s1_v61_tied_link_rp", "s1.v61_tied_link_rp", "P1.3",
              r"ALL (\d+) CHECKS PASSED", 20, True),
    "P1.3f": ("2026-12-06_s1_v61_c11_source_scale", "s1.v61_c11_source_scale", "P1.3",
              r"P1\.3f certificate: (\d+) checks passed", 42, True),
    "P1.4 (Hopf, consolidated)": ("2026-12-13_s1_hopf_route_consolidated_obstruction",
                                  "s1.hopf_route_consolidated_obstruction", "P1.4",
                                  r"OBSTRUCTION CERTIFIED \((\d+) checks", 45, False),
}

# ----------------------------------------------------------------------------------------------------------------------
print("Part A: provenance of the cited checks")
for key, (folder, cid, prob, rx, n, fast) in CITED.items():
    d = RESULTS / folder
    ok = (d / "certificate.py").is_file() and (d / "RESULT.md").is_file() and (d / "check.toml").is_file()
    meta = tomllib.loads((d / "check.toml").read_text()) if ok else {}
    check(ok and meta.get("id") == cid and meta.get("problem") == prob and meta.get("gating") is True
          and meta.get("lane") == "s1",
          f"A {key}: {folder} holds certificate.py, RESULT.md, check.toml (id {cid}, problem {prob}, lane s1, gating)")

# ----------------------------------------------------------------------------------------------------------------------
print("Part B: re-execution of the cited certificates" + (" (--full)" if ARGS.full else " (review-pending set)"))
BAD_RE = re.compile(r"^\s*FAIL\b|CERTIFICATE FAILED|Traceback", re.M)
for key, (folder, cid, prob, rx, n, fast) in CITED.items():
    if not (fast or ARGS.full):
        print(f"  --   B {key} ({cid}) not re-run here; it is a gating team-CI check of its own; use --full")
        continue
    t = time.time()
    try:
        p = subprocess.run([sys.executable, "certificate.py"], cwd=RESULTS / folder, capture_output=True, text=True,
                           timeout=900)
        rc, out = p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired:
        rc, out = None, ""
    m = re.search(rx, out, re.M)
    got = (int(m.group(1)) if (m and m.groups()) else ("line" if m else None))
    want = n if n is not None else "line"
    bad = BAD_RE.findall(out)
    check(rc == 0 and got == want and not bad,
          f"B {key} ({cid}) re-executed: exit {rc}, summary {got} (pinned {want}), {len(bad)} FAIL/Traceback lines, "
          f"{time.time() - t:.1f} s")

# ----------------------------------------------------------------------------------------------------------------------
print("Part C1: the untied p = 0 ring (P1.3a/c criterion, P1.3d (ii)) re-derived symbolically")
a, rt, kt, ct, M, z = sp.symbols("a r_t kappa_t c_t M z")
s1x = sp.Matrix([[0, 1], [1, 0]])
g0 = sp.kronecker_product(s1x, sp.eye(2))                 # v61's gamma_0 = sigma1 (x) 1_2 (checked exactly in P1.3e)
B = (rt * sp.eye(4) - kt * g0) / 2
NB = (rt**2 - kt**2) / 4
ev = B.eigenvals()
check(ev == {(rt - kt) / 2: 2, (rt + kt) / 2: 2} and sp.expand(B.det() - NB**2) == 0,
      "C1 hop block (r_t - kappa_t g0)/2 has eigenvalues (r_t -+ kappa_t)/2, each twice, and det = N(B)^2, "
      "N(B) = (r_t^2 - kappa_t^2)/4")
ok_sectors = True
for s in (1, -1):
    al, be = (rt - s * kt) / 2, (rt + s * kt) / 2
    ok_sectors &= sp.expand(al * be - NB) == 0
    quad = sp.Poly(sp.expand(-al * z**2 + a * z - be), z)  # z * (a - alpha z - beta / z)
    ok_sectors &= quad.degree() == 2 and sp.expand(quad.LC() * quad.TC() - NB) == 0
    # on N(B) = 0 (here kappa_t = s r_t, so alpha_s = 0) the sector quadratic drops to degree 1: one exponential
    q0 = sp.Poly(sp.expand((-al * z**2 + a * z - be).subs(kt, s * rt)), z)
    ok_sectors &= q0.degree() == 1 and sp.simplify(q0.TC() + rt) == 0
check(ok_sectors,
      "C1 per gamma0 = s sector: z(a - alpha_s z - beta_s/z) is a quadratic with LC*TC = alpha_s beta_s = N(B) in both "
      "sectors; at kappa_t = s r_t it drops to degree 1 (one exponential, residue set by beta_s = r_t != 0)")
Q0 = (a - rt * ((z + 1 / z) / 2))**2 + ct**2 * (1 - ((z + 1 / z) / 2)**2)
al, be = (rt - ct) / 2, (rt + ct) / 2
check(sp.expand(sp.simplify(z**2 * Q0) - (a * z - al * z**2 - be) * (a * z - al - be * z**2)) == 0,
      "C1 radicand = product of the two Wilson symbols: z^2 Q0((z + 1/z)/2) = (az - alpha z^2 - beta)(az - alpha - beta z^2)")
x = sp.symbols("x")
Q0x = sp.expand((a - rt * x)**2 + ct**2 * (1 - x**2))
check(sp.expand(Q0x.coeff(x, 2) - 4 * NB.subs(kt, ct)) == 0
      and sp.expand(sp.discriminant(Q0x, x) - 4 * ct**2 * (a**2 + ct**2 - rt**2)) == 0,
      "C1 x^2 coefficient of Q0 is r_t^2 - c_t^2 = 4 N(B); discriminant = 4 c_t^2 (a^2 + c_t^2 - r_t^2)")
ap_, rp_ = sp.symbols("a_p r_p", positive=True)
lin = sp.expand(Q0x.subs({ct: rt}))
xstar = sp.solve(lin.subs({a: ap_, rt: rp_}), x)
check(sp.Poly(lin, x).degree() == 1 and len(xstar) == 1
      and sp.simplify(xstar[0] - (ap_**2 + rp_**2) / (2 * ap_ * rp_)) == 0
      and sp.simplify(sp.cosh(sp.log(rp_ / ap_)) - (ap_**2 + rp_**2) / (2 * ap_ * rp_)) == 0,
      "C1 on S (c_t = r_t) the radicand is linear with one branch point cosh E* = (a^2 + r_t^2)/(2 a r_t), E* = ln(r_t/a)")

# ----------------------------------------------------------------------------------------------------------------------
print("Part C2: O meets S at r_t = 1 only at the clock c_t = 1 (P1.3d (iii)-(iv))")
Mp = sp.symbols("M_p", positive=True)
# on 0 < c <= 1 the OS height bound M <= 1 - sqrt(1 - c^2) is  c^2 >= 2M - M^2  (P1.3d (iv)); S at r_t = 1, c > 0 is c = 1
check(sp.expand(1 - (2 * Mp - Mp**2) - (1 - Mp)**2) == 0,
      "C2 c_t = 1 lies in the c_t-section [sqrt(2M - M^2), 1] for every 0 < M < 1, since 1 - (2M - M^2) = (1 - M)^2 >= 0")
cS = sp.solve(sp.Eq(NB.subs({rt: 1, kt: ct}), 0), ct)
check(sorted(cS) == [-1, 1], "C2 S at r_t = 1 is c_t = +-1; O needs c_t > 0, so O meets S only at c_t = 1")
c1 = Fraction(1)
check((c1**2 / 2, 1 - c1**2 / 2) == (Fraction(1, 2), Fraction(1, 2)),
      "C2 the archived common cone d = c_t^2/2, a = 1 - c_t^2/2 gives a = d = 1/2 at c_t = 1 (v61's declared face weights)")
check(sp.nsimplify(NB.subs({rt: 1, kt: 2 / sp.sqrt(5)})) == sp.Rational(1, 20),
      "C2 the archived inherited metric c_t = 2/sqrt5 has N(B) = 1/20 != 0, so it is off S and fails C13")

# ----------------------------------------------------------------------------------------------------------------------
print("Part C3: the v61 half of the C11 dichotomy (P1.3f Corollary), from the engine")
ico = icosahedron()
Ph = sp.Matrix(ico["Ph"])
FACES = [frozenset(f) for f in ico["faces"]]
FIDX = {f: i for i, f in enumerate(FACES)}
ROT = [tuple(FIDX[frozenset(g[v] for v in f)] for f in FACES) for g, _ in a5_rotations()]
check(len(set(ROT)) == 60 and Ph * Ph == Ph and Ph.trace() == 8,
      "C3 A5 (60 rotations) acts faithfully on the 20 faces; Ph is a rank-8 projector (H8 = im Ph)")
commute = all(all(Ph[r[i], r[j]] == Ph[i, j] for i in range(20) for j in range(20)) for r in ROT)
csum = sum(sum(Ph[r[i], i] for i in range(20)) for r in ROT)   # sum_g tr(Ph Pi_g)
check(commute and csum == 0,
      "C3 Ph commutes with all 60 face permutations and sum_g tr(Ph Pi_g) = 0: H8 has no A5-invariant vector, so the "
      "(1,0) and (0,1) A5-invariant source spaces vanish and every A5-invariant source-function join has degree >= 2")
P8 = sp.Matrix(carrier_projectors()["P8"])
check(P8 * P8 == P8 and P8.T == P8 and P8.rank() == 8,
      "C3 the carrier projector P8 (64 histories) is a symmetric rank-8 projector, so C11-Q60 (sum M_n^dag M_n = P8) "
      "cannot hold with M = 0: it is unsatisfiable by every source-function join (zero linear part)")
ty, y1, y2 = sp.symbols("t y1 y2")
sfun = y1**2 + 3 * y1 * y2                                       # any homogeneous degree-2 coefficient function
lin_part = [sp.diff(sfun, v).subs({y1: 0, y2: 0}) for v in (y1, y2)]
check(lin_part == [0, 0] and sp.expand(sfun.subs({y1: ty * y1, y2: ty * y2}) - ty**2 * sfun) == 0,
      "C3 dilation: a degree-2 coefficient function has zero differential at y = 0 and s(t y) = t^2 s(y), so "
      "J_d(t y) = J_{t^2 d}(y) (P1.3f (1); the general statement is P1.3f's text lemma)")

# ----------------------------------------------------------------------------------------------------------------------
print("Part C4: the last step of the T-tie link-RP verdict (P1.3e (iii))")
ar, e0, w = sp.symbols("a e_0 w", real=True)
rpos = sp.symbols("r", positive=True)
alpha, beta = ar + sp.I * e0, rpos - sp.I * w
im_ratio = sp.simplify(sp.im(sp.expand_complex(alpha / beta)))
num = sp.factor(sp.numer(sp.together(im_ratio)))
check(sp.expand(num - (e0 * rpos + ar * w)) == 0 or sp.expand(num + (e0 * rpos + ar * w)) == 0,
      "C4 Im(alpha/beta) = (e0 r_t + a w)/|beta|^2: alpha/beta alone is real exactly on e0 = -a w / r_t")
sol = sp.solve([e0 * rpos + ar * w, sp.im(beta)], [e0, w], dict=True)
check(sol == [{e0: 0, w: 0}],
      "C4 alpha/beta real and beta real  <=>  w = 0 and e0 = 0 (for every real a, every r_t > 0)")

# ----------------------------------------------------------------------------------------------------------------------
print("Part D: the branch table")
# verdicts: CLASSIFIED (linear solution space certified), FAMILY (non-empty, no isolated coupling), EMPTY, NO-EQ (adds no
# equation on d), NOT-NATIVE (needs a declared norm and constant), ROUTED (reduces to the Hopf route), OPEN.
# c12: "free" (no coupling normalisation fixed), "n/a" (empty or linear stage), "open".
ROWS = [
    # id, ties, class / stage, constraint set, verdict, cites, c12, next
    ("W1", ("untied", "P", "eps", "T"), "(1,1) neutral, site-diagonal", "Hyp. L + C1-C10 (linear)", "CLASSIFIED",
     ("s1.v61_site_matter_factor",), "n/a", ""),
    ("W2", ("untied", "P", "eps", "T"), "(1,1) neutral, link-dressed nn", "Hyp. L + C1-C10 (linear)", "CLASSIFIED",
     ("s1.v61_link_dressed_deformations",), "n/a", ""),
    ("W3", ("untied",), "R-even (1,1), range <= 1, flat links", "+ C13", "FAMILY",
     ("s1.v61_wilson_family_pole",), "free", ""),
    ("W4", ("T",), "(1,1), range <= 1, flat links", "+ C13", "FAMILY",
     ("s1.v61_t_tie_holonomy_pole",), "free", ""),
    ("W5", ("untied", "P", "eps", "T"), "(1,1), range <= 1, flat links", "+ C13", "FAMILY",
     ("s1.v61_all_ties_reduced_norm",), "free", ""),
    ("W6", ("untied",), "R-even (1,1), range <= 1, flat links", "+ C13 + free OS region O", "FAMILY",
     ("s1.v61_os_single_pole_clock",), "free", ""),
    ("W7", ("P",), "(1,1), p = 0, flat links", "+ C13 + link RP (1-particle)", "FAMILY",
     ("s1.v61_tied_link_rp",), "free", ""),
    ("W8", ("eps",), "(1,1), p = 0, flat links", "+ C13 + link RP (1-particle)", "EMPTY",
     ("s1.v61_tied_link_rp",), "n/a", ""),
    ("W9", ("T",), "(1,1), p = 0, flat links, as-built gauge", "+ C13 + link RP (1-particle)", "EMPTY",
     ("s1.v61_tied_link_rp",), "n/a", ""),
    ("W10", ("untied", "P", "eps", "T"), "every source-function join, every degree", "C11 read as Q60 frame", "EMPTY",
     ("s1.v61_c11_source_scale", "s1.v61_route_consolidated_obstruction"), "n/a", ""),
    ("W11", ("untied", "P", "eps", "T"), "every source-function join, every degree", "C11 read as Q53 K0/sqrt60",
     "NO-EQ", ("s1.v61_c11_source_scale",), "free", ""),
    ("W12", ("untied",), "R-even (1,1), range <= 1, flat links", "C11 read as native normalised domain (U_h), with C13 + O + chamber",
     "FAMILY", ("s1.v61_c11_source_scale",), "free", ""),
    ("W13", ("untied", "P", "eps", "T"), "every source-function join, every degree",
     "C11 read as scale-naming isometry (graded / moment map)", "NOT-NATIVE", ("s1.v61_c11_source_scale",), "free", ""),
    ("W14", ("untied", "P", "eps", "T"), "every source-function join, every degree",
     "every MAP_SPEC constraint of type E/I (all but C11) [text lemma]", "FAMILY", ("s1.v61_c11_source_scale",), "free", ""),
    ("W15", ("untied", "P", "eps", "T"), "off-diagonal joins (B != 0), linear source map", "C11-Q60 can carry a scale",
     "ROUTED", ("s1.v61_route_consolidated_obstruction", "s1.hopf_route_consolidated_obstruction"), "free", ""),
    ("W16", ("eps", "T"), "(1,1), p = 0", "site reflection; theta-compatible gauge at real holonomy", "OPEN",
     (), "open", "the site-reflection one-particle forms on P1.3e's 2x2 reduction; T-tie at theta in (pi/6)Z"),
    ("W17", ("eps", "T"), "(1,1), static sectors", "residual e_on = -3 e_si; eps_sg", "OPEN",
     (), "open", "RP off p = 0 and off flat links for the residual direction"),
    ("W18", ("P",), "(1,1), p = 0", "full RP (transfer matrix)", "OPEN",
     (), "open", "an executed transfer-matrix positivity proof in place of the cited Osterwalder-Seiler/Luscher lemma"),
    ("W19", ("untied", "P", "eps", "T"), "any class", "off flat links (uncertainty (h)); R_p on larger lattices", "OPEN",
     (), "open", "C13 at a non-flat link background; R_p >= 0 at N_s > 2"),
    ("W20", ("untied", "P", "eps", "T"), "(2,2) neutral (29 inv., 12 parity-odd), charged classes, range > 1",
     "C13, RP", "OPEN", (), "open", "W14 still applies there (no isolated coupling); C13/RP not built"),
]

registered = {}
for f in RESULTS.glob("*/check.toml"):
    try:
        registered[tomllib.loads(f.read_text()).get("id")] = f.parent.name
    except Exception:  # a malformed check.toml elsewhere is not this certificate's concern
        pass
registered.setdefault("s1.v61_route_consolidated_obstruction", HERE.name)
VERDICTS = {"CLASSIFIED", "FAMILY", "EMPTY", "NO-EQ", "NOT-NATIVE", "ROUTED", "OPEN"}
check(all(r[4] in VERDICTS for r in ROWS) and len({r[0] for r in ROWS}) == len(ROWS),
      f"D {len(ROWS)} rows, unique ids, every verdict typed; no row is UNIQUE (no closed branch gives a unique map)")
check(all(all(c in registered for c in r[5]) for r in ROWS if r[4] != "OPEN") and all(r[5] for r in ROWS if r[4] != "OPEN"),
      "D every decided row cites at least one check, and every cited check id is registered under results/")
check(all(r[7] and not r[5] for r in ROWS if r[4] == "OPEN"),
      "D every OPEN row carries a next step and cites no check as proof")
for tie in ("untied", "P", "eps", "T"):
    c13 = [r[0] for r in ROWS if tie in r[1] and "C13" in r[3] and r[4] != "OPEN"]
    rp = [r[0] for r in ROWS if tie in r[1] and ("RP" in r[3] or "OS" in r[3]) and r[4] != "OPEN"]
    check(bool(c13) and bool(rp), f"D tie {tie}: decided C13 rows {c13} and decided OS/RP rows {rp}")
c11 = {k: [r[0] for r in ROWS if r[3].startswith("C11 read as") and k in r[3]]
       for k in ("Q60", "Q53", "native normalised domain", "scale-naming")}
check(all(len(v) == 1 for v in c11.values()) and sum(r[3].startswith("C11 read as") for r in ROWS) == 4,
      f"D each C11 reading (MAP_SPEC R1 readings + the two scale-naming extensions) has exactly one row: {c11}")
closed_nonempty = [r for r in ROWS if r[4] in ("FAMILY", "NO-EQ", "NOT-NATIVE", "ROUTED")]
check(all(r[6] == "free" for r in closed_nonempty),
      "D every closed non-empty row keeps C12 free: " + ", ".join(r[0] for r in closed_nonempty))
hopf_txt = (RESULTS / CITED["P1.4 (Hopf, consolidated)"][0] / "RESULT.md").read_text()
check("No closed branch yields a unique map with fixed normalisation" in hopf_txt
      and "(V3, V4, V6" in hopf_txt and "g (C12) is free" in hopf_txt,
      "D cross-route: the Hopf consolidation states that no closed branch yields a unique map and that its closed "
      "FAMILY rows V3, V4, V6 keep g (C12) free")

print()
print("  Row | ties             | class / stage                                     | constraints                           "
      "                   | verdict    | C12  | proved by")
for r in ROWS:
    print(f"  {r[0]:<3} | {','.join(r[1]):<16} | {r[2][:49]:<49} | {r[3][:56]:<56} | {r[4]:<10} | {r[6]:<4} | "
          f"{', '.join(r[5]) if r[5] else 'NEXT: ' + r[7]}")

dt = time.time() - T0
print()
if FAILS:
    print(f"CERTIFICATE FAILED: {len(FAILS)} of {NCHK} checks failed:")
    for f in FAILS:
        print("  - " + f)
    sys.exit(1)
print(f"OBSTRUCTION CERTIFIED ({NCHK} checks, {dt:.1f} s), executed{' with --full' if ARGS.full else ''}:")
print("  v61 route: C13 + O fix the clock (c_t = r_t; v61's declared c_t = 1 and a = d = 1/2 derived); after C13 and")
print("  one-particle link RP only the P-tie's e0 g5 g0 acts on the p = 0 pole; no closed branch fixes C12: every")
print("  source-function join leaves no isolated coupling, C11-Q60 is unsatisfiable on them, C11-Q53 adds no equation;")
print("  a scale-carrying C11 needs an off-diagonal join through an A5-carrying intermediate, i.e. the Hopf route,")
print("  whose closed branches also keep g free.  So on both routes C12 needs a principle outside MAP_SPEC.")
