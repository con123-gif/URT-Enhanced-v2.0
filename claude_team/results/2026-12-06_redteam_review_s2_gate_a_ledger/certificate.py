#!/usr/bin/env python3
"""Red-team review certificate for s2.gate_a_ledger (P2.1): part (v), its orbit identifications, and a recount of (iv).

Independent of the s2 certificate: nothing here runs the archived Q64/Q65/Q73/Q82 certificates.
Operators come from cathedral_engine (regression-tested native builds): the 768 proper-A5 classes and Q24 orbits,
the twirled chronology S_D (history coordinates), the dictionary index, the code-frame A5 action, Q2, H_bits and
U_h P_s U_h^T = M P_s M^T / 2 (exact rationals).

The method differs from the author's (who read Q82's Walsh-block traces a2, a4, s, q, t):
  A. each conditionally selected orbit is re-identified by its defining maximisation, recomputed from scratch with
     exact integers: n-step admissibility conditioning L_n (n = 1, 2, 3, 11, 12), and P(one step admissible);
  B. the four quartet branches are read from the minimal polynomial of K = H + c*Abar on the chi_4-isotypic
     16-space, factored over Q with python-flint, with CRT spectral idempotents (no Walsh-block shortcut), at three
     values of c; the irrational pair is handled exactly in Q(sqrt(Delta));
  C. the eigenvalue collisions of K for c > 0 are solved exactly (sympy);
  D. the ledger's part (iv) counts are recounted from ledger.toml with an independent parser.
Exits non-zero on any failed assertion.
"""
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'cathedral_engine').is_dir())
sys.path.insert(0, str(ROOT))
from cathedral_engine import histories as hs  # noqa: E402

import flint  # noqa: E402
import sympy as sp  # noqa: E402

t0 = time.time()
FAILS, NOK = [], [0]


def check(cond, msg):
    if cond:
        NOK[0] += 1
        print('  ok  ', msg)
    else:
        FAILS.append(msg)
        print('  FAIL', msg)


N = 64
classes = hs.a5_classes()
S = hs.twirled_chronologies()
orbit = hs.q24_orbit_classes
D0 = (0, 2, 4, 6, 10, 9)
check(len(classes) == 768 and all(np.all(S[D].sum(axis=1) == 120) for D in classes), '768 classes; S_D rows sum to 120')

# ------------------------------------------------------------------------------------------- A. orbit identification
print('A. conditionally selected orbits, re-identified from their defining maximisations (exact integers)')


def urt_blocks(D):
    """M_D = S_D on the URT graph h -> 2h, 2h+1 (mod 64): per h the two successor weights (python ints)."""
    s = S[D]
    return [(int(s[h, (2 * h) % N]), int(s[h, (2 * h + 1) % N])) for h in range(N)]


def rawmax(w):
    """max over lifts sigma_beta of prod_h M[h, sigma h] = prod_x max(a d, b c) (rows x, x+32 share successors)."""
    r = 1
    for x in range(32):
        (a, b), (c, d) = w[x], w[x + 32]
        r *= max(a * d, b * c)
    return r


def L_n(w, n):
    """n-step admissibility-conditioned likelihood at the best lift: rawmax * prod u_{n-1} / prod u_n."""
    u_prev = [1] * N
    for _ in range(n - 1):
        u_prev = [w[h][0] * u_prev[(2 * h) % N] + w[h][1] * u_prev[(2 * h + 1) % N] for h in range(N)]
    u_n = [w[h][0] * u_prev[(2 * h) % N] + w[h][1] * u_prev[(2 * h + 1) % N] for h in range(N)]
    num, den = rawmax(w), 1
    for v in u_prev:
        num *= v
    for v in u_n:
        den *= v
    return Fr(num, den)


W = {D: urt_blocks(D) for D in classes}
winners = {}
for n in (1, 2, 3, 11, 12):
    vals = {D: L_n(W[D], n) for D in classes}
    best = max(vals.values())
    win = frozenset(D for D in classes if vals[D] == best)
    winners[n] = win
    second = max(v for v in vals.values() if v != best)
    check(len(win) == 8 and orbit(min(win)) == win, f'n = {n}: the maximiser is exactly one Q24 orbit (8 classes)')
    if n == 1:
        runner_up = frozenset(D for D in classes if vals[D] == second)
O1 = winners[1]
check(D0 in O1 and winners[2] == O1, 'n = 1, 2 select the orbit of D0 = (0,2,4,6,10,9) (Q64 orbit 1)')
check(O1 == frozenset(hs.selected_orbit()['classes']), 'agrees with the engine Q64 maximiser')
O3 = winners[3]
check(O3 != O1 and winners[11] == O3, 'n = 3 and n = 11 select one further orbit (orbit 3)')
check(orbit(min(runner_up)) == O3, 'orbit 3 is the Q64 (n = 1) runner-up orbit, as Q65 states')
X_listed = {(0, 2, 4, 7, 9, 10), (0, 2, 7, 4, 10, 9), (0, 2, 9, 11, 7, 5), (0, 2, 10, 8, 4, 6),
            (0, 3, 4, 6, 9, 11), (0, 3, 7, 5, 10, 8), (0, 3, 9, 10, 7, 4), (0, 3, 10, 9, 4, 7)}
OX = winners[12]
check(OX == frozenset(hs.class_of(D) for D in X_listed) and not (OX & (O1 | O3)),
      'n = 12 selects orbit X, equal to the 8 classes listed in Q65.md')
adm = {}
for D in classes:
    p = 1
    for a, b in W[D]:
        p *= a + b
    adm[D] = p
best = max(adm.values())
O5 = frozenset(D for D in classes if adm[D] == best)
check(len(O5) == 8 and orbit(min(O5)) == O5 and not (O5 & (O1 | O3 | OX)),
      'P(one step admissible | D) is maximal on exactly one further Q24 orbit (orbit 5)')

# ------------------------------------------------------------------------------------------- B. quartet branches
print('B. quartet branches of K = H + c Abar from its minimal polynomial on the chi_4-isotypic 16-space')
perms = [np.array(p) for p in hs.a5_on_codes()]
check(len(perms) == 60 and len({tuple(p) for p in perms}) == 60, '60 distinct code rotations')


def order(p):
    q, k = p.copy(), 1
    while not np.array_equal(q, np.arange(N)):
        q, k = p[q], k + 1
    return k


chi4 = {1: 4, 2: 0, 3: 1, 5: -1}
Rm = []
for p in perms:
    R = np.zeros((N, N), dtype=np.int64)
    R[np.arange(N), p] = 1
    Rm.append(R)
P4x15 = sum(chi4[order(p)] * R for p, R in zip(perms, Rm))
check(np.array_equal(P4x15 @ P4x15, 15 * P4x15) and np.trace(P4x15) == 15 * 16, '15 P_4: chi_4 isotypic idempotent, rank 16')
H = hs.hbits()
check(all(np.array_equal(R @ H, H @ R) for R in Rm), 'H_bits commutes with all 60 rotations')


def fm(A, den=1):
    A = np.asarray(A)
    return flint.fmpq_mat(A.shape[0], A.shape[1], [flint.fmpq(int(v), den) for v in A.ravel()])


def fm_frac(A):
    return flint.fmpq_mat(len(A), len(A[0]), [flint.fmpq(v.numerator, v.denominator) for r in A for v in r])


Mq = fm(P4x15)
Rr, rk = Mq.rref()
piv = []
for i in range(rk):
    for j in range(N):
        if Rr[i, j] != 0:
            piv.append(j)
            break
check(rk == 16 and len(piv) == 16, 'basis of im P_4: 16 pivot columns')
B = fm(P4x15[:, piv])
Bt = B.transpose()
Bp = (Bt * B).inv() * Bt                      # left inverse; annihilates the orthogonal complement of im P_4
cp = hs.carrier_projectors()
G3, G5 = fm_frac(cp['H3']), fm_frac(cp['H5'])
P4 = fm(P4x15, 15)
check(P4 * G3 == G3 and P4 * G5 == G5, 'U_h P3 U_h^T and U_h P5 U_h^T lie in the chi_4-isotypic space')
g3, g5 = Bp * G3 * B, Bp * G5 * B
HV = Bp * fm(H) * B
check(fm(H) * B == B * HV, 'im P_4 is H-invariant')


def abar240(D):
    idx = np.array(hs.dictionary_index(D))
    inv = np.empty(N, dtype=np.int64)
    inv[idx] = np.arange(N)
    X2 = hs.Q2()[np.ix_(inv, inv)]                   # 2Q in code coordinates
    Y2 = 2 * np.eye(N, dtype=np.int64) - X2          # 2(I - Q)
    Y = Y2.T @ Y2                                    # 4A
    return sum(Y[np.ix_(p, p)] for p in perms)       # 240 Abar


def mat_poly(poly, A):
    co = [poly[i] for i in range(poly.degree() + 1)]
    n = A.nrows()
    out = flint.fmpq_mat(n, n)
    for cf in reversed(co):
        out = out * A + flint.fmpq_mat(n, n, [cf if i == j else 0 for i in range(n) for j in range(n)])
    return out


def trace(A):
    return sum((A[i, i] for i in range(A.nrows())), flint.fmpq(0))


def branches(D, c):
    """Distinct-eigenvalue branches of K on im P_4: list of (factor, rank, P3 data, P5 data)."""
    A = abar240(D)
    AV = Bp * fm(A, 240) * B
    KV = HV + AV * flint.fmpq(c.numerator, c.denominator)
    assert fm(A, 240) * B == B * AV, 'im P_4 is Abar-invariant'
    _, fac = KV.charpoly().factor()
    fs = [f for f, _ in fac]
    prod = mat_poly(fs[0], KV)
    for f in fs[1:]:
        prod = prod * mat_poly(f, KV)
    assert prod == flint.fmpq_mat(16, 16), 'minimal polynomial squarefree (K diagonalisable on im P_4)'
    out, Esum = [], flint.fmpq_mat(16, 16)
    for i, f in enumerate(fs):
        F = flint.fmpq_poly([1])
        for j, g in enumerate(fs):
            if j != i:
                F = F * g
        g_, s_, _ = F.xgcd(f)
        E = mat_poly(s_ * F / g_, KV)                 # CRT idempotent onto ker f(K)
        assert E * E == E
        Esum = Esum + E
        rank = int(trace(E))
        data = []
        for g in (g3, g5):
            T0, T1 = trace(E * g), trace(KV * E * g)
            if f.degree() == 1:
                data.append((Fr(int(T0.p), int(T0.q)),))
            else:
                b1, c0 = f[1] / f[2], f[0] / f[2]
                Ssum, Delta = -b1, b1 * b1 - 4 * c0
                r = T1 - Ssum * T0 / 2              # weights T0/2 +- r/sqrt(Delta) on the larger/smaller root
                data.append((Fr(int(T0.p), int(T0.q)), Fr(int(r.p), int(r.q)), Fr(int(Delta.p), int(Delta.q)),
                             Fr(int(Ssum.p), int(Ssum.q))))
        root = None if f.degree() != 1 else Fr(int((-f[0] / f[1]).p), int((-f[0] / f[1]).q))
        out.append((f.degree(), rank, root, data))
    assert Esum == flint.fmpq_mat(16, 16, [1 if i == j else 0 for i in range(16) for j in range(16)])
    return out


def summarise(D, c):
    """(P5 pole, dark pole, P3-pair: S, Delta, P3 weight centre, r^2/Delta signed) or None if not 4 branches."""
    br = branches(D, c)
    if sum(b[0] for b in br) < 4:
        return ('merged', br)                      # fewer than four distinct K-eigenvalues on im P_4
    if sum(b[0] for b in br) > 4:
        return ('other', br)
    lin = [b for b in br if b[0] == 1]
    quad = [b for b in br if b[0] == 2]
    p5 = [b for b in lin if b[3][1][0] == 4 and b[3][0][0] == 0]
    dark = [b for b in lin if b[3][1][0] == 0 and b[3][0][0] == 0]
    if len(p5) != 1 or len(dark) != 1 or any(b[1] != 4 for b in lin):
        return ('other', br)
    if quad:                                       # irrational P3 pair: weights T0/2 +- r/sqrt(Delta), exact
        q = quad[0]
        (T0, r, Delta, Ssum), (T05, r5, _, _) = q[3]
        if (T05, r5) != (0, 0) or q[1] != 8:
            return ('other', br)
        sgn = (r > 0) - (r < 0)
        return (p5[0][2], dark[0][2], Ssum, Delta, T0, sgn * r * r / Delta)
    pair = sorted((b for b in lin if b not in p5 and b not in dark), key=lambda b: b[2])
    if len(pair) != 2 or any(b[3][1][0] != 0 for b in pair):
        return ('other', br)
    lo, hi = pair                                  # rational P3 pair (orbit 1): the same data, read off directly
    T0 = lo[3][0][0] + hi[3][0][0]
    off = hi[3][0][0] - T0 / 2
    sgn = (off > 0) - (off < 0)
    return (p5[0][2], dark[0][2], lo[2] + hi[2], (hi[2] - lo[2]) ** 2, T0, sgn * off * off)


cs = (Fr(1), Fr(2), Fr(1, 3))
claims = {   # orbit: (a2, a4, (mu+ - mu-)^2, P3 weight offset squared)  -- the ledger's part (v) table
    '1': (Fr(4, 3), Fr(3, 2), Fr(9, 100), Fr(0)),
    '3': (Fr(21, 10), Fr(13, 15), Fr(37, 100), Fr(144, 37)),
    'X': (Fr(47, 30), Fr(1), Fr(29, 100), Fr(16, 29)),
    '5': (Fr(73, 30), Fr(6, 5), Fr(37, 100), Fr(144, 37)),     # erratum (weights); poles as in s2.gate_a_c_fibre
}
orbits = {'1': O1, '3': O3, 'X': OX, '5': O5}
results, sign_of = {}, {}
for name, O in orbits.items():
    a2, a4, d2, off2 = claims[name]
    signs = []
    for D in sorted(O):
        rows = [summarise(D, c) for c in cs]
        ok = True
        for c, rr in zip(cs, rows):
            if rr[0] in ('merged', 'other'):
                ok = False
                break
            p5, dk, Ssum, Delta, T0, so2 = rr
            ok &= p5 == 16 + c * a2 and dk == 16 + c * a4 and Ssum == 36 + 3 * c and Delta == c * c * d2
            ok &= T0 == 4 and abs(so2) == off2
        ok &= len({rr[-1] for rr in rows}) == 1          # weights identical at c = 1, 2, 1/3
        signs.append(rows[0][-1])
        sign_of[D] = rows[0][-1]
        check(ok, f'orbit {name} class {D}: poles 16+{a2}c | 18+(3/2 +- sqrt({d2}))c | 16+{a4}c; '
                  f'P5 = 4 on the first, 0 elsewhere; P3 = 2 +- sqrt({off2}) on the pair, same at c = 1, 2, 1/3')
    results[name] = signs
check(all(s == 0 for s in results['1']), 'orbit 1: P3 splits exactly 2 + 2 on all 8 classes -> (4,2,2,0)')
for name in ('3', 'X', '5'):
    pos = sum(1 for s in results[name] if s > 0)
    check(pos == 4 and len(results[name]) == 8 and all(s != 0 for s in results[name]),
          f'orbit {name}: unequal split on all 8 classes, larger P3 weight on the upper pole for exactly 4')

t1 = time.time()
census, polesets, degenerate = [], set(), []
for D in classes:                                   # Q82 2c census, quoted by the ledger's (iv)4
    rr = summarise(D, Fr(1))
    if rr[0] in ('merged', 'other'):
        rr = summarise(D, Fr(1, 7))
        cc = Fr(1, 7)
    else:
        cc = Fr(1)
    if rr[0] in ('merged', 'other'):
        degenerate.append(D)
        continue
    if rr[4] == 4 and rr[5] == 0:
        census.append(D)
        polesets.add(((rr[0] - 16) / cc, (rr[1] - 16) / cc, (rr[2] - 36) / cc, rr[3] / cc ** 2))   # a2, a4, s, Delta/c^2
check(not degenerate and len(census) == 272 and len({orbit(D) for D in census}) == 34 and len(polesets) == 14,
      f'Q82 census re-derived: (4,2,2,0) on {len(census)}/768 classes, {len({orbit(D) for D in census})} Q24 orbits, '
      f'{len(polesets)} pole sets; no degenerate class ({time.time() - t1:.1f} s)')
check(O1 <= set(census) and not ((O3 | OX | O5) & set(census)), 'orbit 1 inside the census; orbits 3, X, 5 outside it')

names8 = ('e', 'I', 'R', 'S', 'RS', 'SR', 'IR', 'IS')     # order of cathedral_engine.histories.q24_ops()
for name in ('3', 'X', '5'):
    swap = set()
    for D in sorted(orbits[name]):
        for nm, op in zip(names8, hs.q24_ops()):
            E = hs.class_of(op(D))
            if sign_of[E] == -sign_of[D]:
                swap.add(nm)
            elif sign_of[E] != sign_of[D]:
                swap.add('?' + nm)
    check(swap == {'S', 'RS', 'SR', 'IS'}, f'orbit {name}: the P3-split sign is swapped exactly by S, RS, SR, IS '
                                            f'(kept by e, I, R, IR: the 4+4 split is not the forward/reverse R split); found {sorted(swap)}')

# ------------------------------------------------------------------------------------------- C. collisions
print('C. eigenvalue collisions of K for c > 0 (where the four branches are not four K-eigenvalues)')
c_ = sp.symbols('c', positive=True)
coll = {}
for name in ('1', '3', 'X', '5'):
    a2, a4, d2, _ = claims[name]
    mu = [sp.Rational(3, 2) + sgn * sp.sqrt(sp.Rational(d2.numerator, d2.denominator)) / 2 for sgn in (1, -1)]
    poles = {'P5': 16 + sp.Rational(a2.numerator, a2.denominator) * c_,
             'dark': 16 + sp.Rational(a4.numerator, a4.denominator) * c_,
             'P3+': 18 + mu[0] * c_, 'P3-': 18 + mu[1] * c_}
    keys = list(poles)
    found = []
    for i in range(4):
        for j in range(i + 1, 4):
            for sol in sp.solve(sp.Eq(poles[keys[i]], poles[keys[j]]), c_):
                found.append((keys[i], keys[j], sp.nsimplify(sp.radsimp(sol))))
    coll[name] = found
    print('     orbit', name, [(a, b, str(s), float(s)) for a, b, s in found])
check([(a, b) for a, b, _ in coll['1']] == [('dark', 'P3-')] and coll['1'][0][2] == sp.Rational(40, 3),
      'orbit 1: exactly one positive collision, c = 40/3 (dark pole = lower P3 pole = 36)')
check(sorted((a, b) for a, b, _ in coll['3']) == [('P5', 'P3+'), ('P5', 'P3-')],
      'orbit 3: two positive collisions, P5 with each P3 pole, c = 40/(12 -+ sqrt 37)')
check([(a, b) for a, b, _ in coll['X']] == [('P5', 'P3-')], 'orbit X: one positive collision, P5 with the lower P3 pole')
check(sorted((a, b) for a, b, _ in coll['5']) == [('P5', 'P3+'), ('P5', 'P3-'), ('dark', 'P3-')]
      and sp.simplify([s_ for a, b, s_ in coll['5'] if a == 'dark'][0] - (240 + 40 * sp.sqrt(37))) == 0,
      'orbit 5: P5 with each P3 pole, and dark = lower P3 pole at c = 240 + 40 sqrt 37 (as s2.gate_a_c_fibre states)')
check(sp.simplify(coll['3'][0][2] * coll['3'][1][2] - sp.Rational(1600, 107)) == 0
      and sp.simplify([s_ for a, b, s_ in coll['X']][0] - 120 / (4 + 3 * sp.sqrt(29))) == 0,
      'orbit 3 collisions are the roots 40/(12 -+ sqrt 37) (product 1600/107); orbit X at c = 120/(4 + 3 sqrt 29)')
rr = summarise(min(O1), Fr(40, 3))
check(rr[0] == 'merged' and len(rr[1]) == 3,
      'executed at c = 40/3 on orbit 1: K has 3 distinct eigenvalues on im P_4 (branches merge)')
merged = [b for b in rr[1] if b[2] == 36][0]
check(merged[1] == 8 and merged[3][0][0] == 2 and merged[3][1][0] == 0,
      'the merged 36-branch (rank 8) carries P3 weight 2 + 0 and P5 weight 0')

# ------------------------------------------------------------------------------------------- D. ledger recount
print('D. part (iv): recount from ledger.toml with an independent parser')
try:
    import tomllib
except ImportError:  # pragma: no cover
    tomllib = None
led_path = ROOT / 'claude_team' / 'results' / '2026-12-04_s2_gate_a_ledger' / 'ledger.toml'
if tomllib is None:
    check(False, 'tomllib available (python >= 3.11)')
else:
    led = tomllib.loads(led_path.read_text())
    rows = led['row']
    cells = [c for r in rows for c in r['cells']]
    check(len(rows) == 39 and len(cells) == 80, f'ledger: 39 rows (35 + 4 adjacent), 80 cells (erratum 1); found {len(rows)}, {len(cells)}')
    check(sum(1 for r in rows if r.get('range') == 'adjacent') == 4, '4 adjacent rows outside Q58-Q127')
    check(len({ch for r in rows for ch in r['checks']}) == 66, '66 distinct cited checks')
    verdicts = {}
    for c in cells:
        verdicts.setdefault(c['datum'], []).append(c['verdict'])
    check(sum(1 for c in cells if c['verdict'] == 'selects') == 0, '(iv)1: 0 unconditional "selects" cells')
    never = sorted(d for d, v in verdicts.items() if not any(x in ('selects', 'selects_conditional') for x in v))
    print('     data never selected:', never)
    check(never == ['coefficient_c', 'time_generator', 'transport'], '(iv)2: exactly c, T and the time generator are never selected')
    fe = {d: sum(1 for x in verdicts[d] if x in ('free', 'excluded')) for d in never}
    check(fe == {'coefficient_c': 9, 'transport': 4, 'time_generator': 7}, f'(iv)2: free-or-excluded cells c 9, T 4, time 7; found {fe}')
    dict_vals = ' | '.join(c.get('value', '') for c in cells if c['datum'] == 'dictionary' and c['verdict'] == 'selects_conditional')
    print('     dictionary conditional values:', dict_vals)
    lift_vals = {c.get('value', '') for c in cells if c['datum'] == 'lift' and c['verdict'] == 'selects_conditional'}
    check(all('sigma' in v.lower() or 'σ' in v for v in lift_vals) and lift_vals, f'(iv)3: every conditional lift selection names sigma_1: {sorted(lift_vals)}')
    tested, decisive = set(), set()
    for c in cells:
        for p in c['premises']:
            tested.add((c['datum'], p))
            if c['verdict'] != 'support':
                decisive.add((c['datum'], p))
    npairs = len(led['meta']['data']) * len(led['meta']['premises'])
    check((npairs, len(tested), len(decisive), npairs - len(tested)) == (144, 52, 46, 92),
          f'(iv)5 coverage: 144 pairs, 52 tested, 46 decisive, 92 never; found {npairs}, {len(tested)}, {len(decisive)}, {npairs - len(tested)}')

    from collections import deque
    import re as _re
    children = {}
    for r in rows:
        for x in r['conditional_on']:
            if _re.fullmatch(r'Q\d+[a-z]?', x):
                children.setdefault(x, []).append(r['id'])
    seen, dq = set(), deque(['Q64', 'Q72'])
    while dq:
        for ch in children.get(dq.popleft(), []):
            if ch not in seen:
                seen.add(ch)
                dq.append(ch)
    selrows = sorted(r['id'] for r in rows if r['id'] in seen and any(c['verdict'] == 'selects_conditional' for c in r['cells']))
    print('     rows downstream of Q64/Q72:', len(seen), sorted(seen), '; with a conditional selection:', selrows)
    check(len(seen) == 17, f'(iv)4: 17 rows conditional (transitively) on the Q64/Q72 selection; found {len(seen)}')
    # (ii) completeness, recounted with this script's own heading scan
    import re
    heads = [ln for ln in (ROOT / led['meta']['log']).read_text(encoding='utf-8').splitlines() if ln.startswith('#')]
    qre = re.compile(r'\bQ(\d+)[A-Za-z]{0,2}\b')
    tagged_q = set()
    for h in heads:
        if 'Gate A' in h or '(A)' in h:
            tagged_q |= {int(m) for m in qre.findall(h) if 58 <= int(m) <= 127}
    rowq = {q for r in rows for q in r['qnums']}
    excl = {e['qnum'] for e in led['excluded']}
    # Lead repair 2026-12-13: the shared log is append-only and grows (366 headings at review time, 370 on
    # 2026-12-13), so the heading total is a lower bound; the claim (ii) itself, exactly 47 Gate-A-tagged
    # Q-numbers in [58,127], each a row or a recorded exclusion, is kept exact and still fails on any new one.
    check(len(heads) >= 366 and len(tagged_q) == 47 and not (tagged_q - rowq - excl),
          f'(ii): {len(heads)} log headings (>= 366 at review); {len(tagged_q)} Gate-A-tagged Q-numbers in [58,127]; every one is a row or a recorded exclusion')

print(f'review certificate: {NOK[0]} checks passed, {len(FAILS)} failed, {time.time() - t0:.1f} s')
if FAILS:
    for f in FAILS:
        print('FAILED:', f)
    sys.exit(1)
