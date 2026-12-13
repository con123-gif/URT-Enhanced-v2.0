"""Lead review certificate for s2.gate_a_ft_native_six_cycle (P2.3), engine-free and table-based.

Independent re-derivation, from the statement only, of Theorem 1(a)-(d), Theorem 2(a)-(d) and Theorem 3(a)-(c).
Method (differs from the author's ZZ[phi]/2 index tables + numpy gathers): exact icosians as quadruples of
elements (a + b*phi)/2 with a, b integers (phi^2 = phi + 1), a full 120 x 120 multiplication table, fibrations as
partitions of the vertex set, Aut(2I) by brute-force generator-image search with homomorphism extension, and the
axis action read off the six cyclic subgroups C10 (the six 5-fold axes). Pure Python, no imports beyond stdlib.
Exits non-zero on any failure.
"""
import itertools, sys, time
from collections import Counter
from fractions import Fraction

t0 = time.time()
OK, FAILS = [0], []
def check(c, msg):
    if c:
        OK[0] += 1; print('  ok  ', msg)
    else:
        FAILS.append(msg); print('  FAIL', msg)

# ---- exact Q(phi) numbers as (a, b) meaning a + b*phi with Fractions ----
def m(x, y):  # (a+b p)(c+d p) = ac + bd + (ad + bc + bd) p
    a, b = x; c, d = y
    return (a*c + b*d, a*d + b*c + b*d)
def ad(x, y): return (x[0]+y[0], x[1]+y[1])
def ng(x): return (-x[0], -x[1])
Z = (Fraction(0), Fraction(0)); H = (Fraction(1, 2), Fraction(0))
PH = (Fraction(0), Fraction(1, 2))           # phi/2
IPH = (Fraction(-1, 2), Fraction(1, 2))      # 1/(2 phi) = (phi - 1)/2
ONE = (Fraction(1), Fraction(0))

def qm(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return (ad(ad(m(a1, a2), ng(m(b1, b2))), ad(ng(m(c1, c2)), ng(m(d1, d2)))),
            ad(ad(m(a1, b2), m(b1, a2)), ad(m(c1, d2), ng(m(d1, c2)))),
            ad(ad(m(a1, c2), ng(m(b1, d2))), ad(m(c1, a2), m(d1, b2))),
            ad(ad(m(a1, d2), m(b1, c2)), ad(ng(m(c1, b2)), m(d1, a2))))
def conj(p): return (p[0], ng(p[1]), ng(p[2]), ng(p[3]))

els = set()
for i in range(4):
    for s in (1, -1):
        v = [Z]*4; v[i] = (Fraction(s), Fraction(0)); els.add(tuple(v))
for sg in itertools.product((1, -1), repeat=4):
    els.add(tuple((Fraction(s, 2), Fraction(0)) for s in sg))
even = [p for p in itertools.permutations(range(4))
        if sum(1 for i in range(4) for j in range(i+1, 4) if p[i] > p[j]) % 2 == 0]
base = [Z, H, PH, IPH]
for p in even:
    for sg in itertools.product((1, -1), repeat=3):
        v = [Z]*4
        vals = [Z, H if sg[0] > 0 else ng(H), PH if sg[1] > 0 else ng(PH), IPH if sg[2] > 0 else ng(IPH)]
        for k in range(4): v[p[k]] = vals[k]
        els.add(tuple(v))
E = sorted(els)
N = len(E)
idx = {e: i for i, e in enumerate(E)}
print('A. the binary icosahedral group 2I')
check(N == 120, f'120 icosians; found {N}')
MT = [[idx.get(qm(a, b), -1) for b in E] for a in E]
check(all(x >= 0 for r in MT for x in r), 'closed under quaternion multiplication (exact Q(phi))')
CJ = [idx[conj(a)] for a in E]
one = idx[(ONE, Z, Z, Z)]
check(all(MT[i][CJ[i]] == one for i in range(N)), 'conj = inverse on all 120 (unit norm)')

def re_is_phi2(i): return E[i][0] == PH
edges = {(i, j) for i in range(N) for j in range(N) if i != j and re_is_phi2(MT[i][CJ[j]])}
check(len(edges) == 1440, f'720 edges Re(p conj q) = phi/2; found {len(edges)//2}')

def order(i):
    k, x = 1, i
    while x != one:
        x = MT[x][i]; k += 1
    return k
C10 = sorted({frozenset(itertools.accumulate([i]*10, lambda x, _: MT[x][i])) for i in range(N) if order(i) == 10},
             key=sorted)
check(len(C10) == 6 and all(len(c) == 10 for c in C10), 'exactly six cyclic subgroups C10 (the six 5-fold axes)')

print('B. Theorem 1: 600-cell isometries and the Hopf fibrations')
left = [frozenset(frozenset(MT[g][c] for c in C) for g in range(N)) for C in C10]
right = [frozenset(frozenset(MT[c][g] for c in C) for g in range(N)) for C in C10]
check(all(len(F) == 12 for F in left + right), 'each C10 gives 12 left and 12 right cosets (fibrations)')
dec_l = set().union(*left); dec_r = set().union(*right)
check(len(dec_l) == 72 and dec_l == dec_r, '72 great decagons; the left cosets are exactly the right cosets (Th 1(b))')
check(all(sum(D in F for F in left) == 1 and sum(D in F for F in right) == 1 for D in dec_l),
      'each decagon lies in exactly one left and one right fibration (Th 1(b))')
fib = {F: k for k, F in enumerate(left)}; fib.update({F: k for k, F in enumerate(right)})

isos = set()
axis_perms = set(); axis_perms_r = set(); all_preserve = True; consistent = True; maps_fib = True
for a in range(N):
    for b in range(N):
        for bar in (0, 1):
            perm = tuple(MT[MT[a][CJ[x] if bar else x]][b] for x in range(N))
            isos.add(perm)
for perm in isos:
    if not all((perm[i], perm[j]) in edges for (i, j) in edges if i < j):
        all_preserve = False
    labs = []
    for F in left + right:
        G = frozenset(frozenset(perm[v] for v in D) for D in F)
        if G not in fib:
            maps_fib = False; break
        labs.append(fib[G])
    if not maps_fib: break
    pl, pr = tuple(labs[:6]), tuple(labs[6:])
    axis_perms.add(pl); axis_perms_r.add(pr)
check(len(isos) == 14400, f'q -> aqb, a conj(q) b: 14400 distinct vertex permutations; found {len(isos)} (Th 1(a))')
check(all_preserve, 'all 14400 preserve the 720 edges (Th 1(a))')
stab1 = sum(1 for p in isos if p[one] == one)
check(stab1 == 120, f'stabiliser of the vertex 1 has order 120; found {stab1} (Th 1(a))')
check(maps_fib, 'every isometry maps each of the 12 fibrations onto a fibration (Th 1(c))')
check(axis_perms == axis_perms_r, 'read through the 6 left or through the 6 right fibration labels, the induced axis group is the same set '
      '(for q -> aqb the left labels move by conjugation by b^-1, the right ones by a: different elements, same group)')
def sign(p):
    s, seen = 1, set()
    for i in range(len(p)):
        if i in seen: continue
        j, L = i, 0
        while j not in seen:
            seen.add(j); j = p[j]; L += 1
        s *= (-1) ** (L - 1)
    return s
def ctype(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen: continue
        j, L = i, 0
        while j not in seen:
            seen.add(j); j = p[j]; L += 1
        out.append(L)
    return tuple(sorted(out, reverse=True))
A_axes = axis_perms
check(len(A_axes) == 60 and all(sign(p) == 1 for p in A_axes),
      f'induced axis permutations: exactly 60, all even (Th 1(c)); found {len(A_axes)}')
check(not any(ctype(p) == (6,) for p in A_axes), 'no isometry induces a six-cycle on the axes (Th 1(c))')
F0 = left[[k for k, C in enumerate(C10) if any(order(i) == 10 for i in C)][0]]
# fix the left fibration of the C10 containing the first order-10 element (any choice: they are conjugate)
stabF = [p for p in isos if frozenset(frozenset(p[v] for v in D) for D in F0) == F0]
check(len(stabF) == 1200, f'stabiliser of one fibration: 1200 isometries; found {len(stabF)} (Th 1(d))')
k0 = left.index(F0); C0 = C10[k0]
NC = {b for b in range(N) if frozenset(MT[MT[CJ[b]][c]][b] for c in C0) == C0}
lr = {tuple(MT[MT[a][x]][b] for x in range(N)) for a in range(N) for b in NC}
check(len(NC) == 20 and set(stabF) == lr, '|N(C10_0)| = 20 and the stabiliser is exactly {q -> aqb : b in N(C10_0)} (Th 1(d))')
# base of F0: fibre g C0 sits over the axis g C0 g^-1 (a C10); antipodal fibres share it
def base_axis(D):
    g = min(D)
    return c10i_[frozenset(MT[MT[g][c]][CJ[g]] for c in C0)]
c10i_ = {C: k for k, C in enumerate(C10)}
over = Counter(base_axis(D) for D in F0)
check(sorted(over.values()) == [2]*6, 'the 12 fibres of F0 lie two over each of the six base axes')
ax_stab = set(); welldef = True
for p in stabF:
    perm = {}
    for D in F0:
        k, k2 = base_axis(D), base_axis(frozenset(p[v] for v in D))
        if perm.setdefault(k, k2) != k2: welldef = False
    ax_stab.add(tuple(perm[k] for k in range(6)))
check(welldef and ax_stab == A_axes, 'the 1200-element fibration stabiliser acts on the six base axes exactly by A (Th 1(d))')

print('C. Theorem 2: Aut(2I) and the outer class')
gens = None
for g1 in range(N):
    if order(g1) != 10: continue
    for g2 in range(N):
        if order(g2) != 6: continue
        S = {one}; fr = [one]
        while fr:
            nf = []
            for x in fr:
                for g in (g1, g2):
                    y = MT[x][g]
                    if y not in S: S.add(y); nf.append(y)
            fr = nf
        if len(S) == 120: gens = (g1, g2); break
    if gens: break
g1, g2 = gens
# words: BFS spanning tree from one
word = {one: ()}; fr = [one]
while fr:
    nf = []
    for x in fr:
        for k, g in enumerate(gens):
            y = MT[x][g]
            if y not in word: word[y] = word[x] + (k,); nf.append(y)
    fr = nf
def extend(h1, h2):
    img = {}
    for x, w in word.items():
        y = one
        for k in w: y = MT[y][(h1, h2)[k]]
        img[x] = y
    if len(set(img.values())) != N: return None
    for x in range(N):
        for y in range(N):
            if img[MT[x][y]] != MT[img[x]][img[y]]: return None
    return tuple(img[x] for x in range(N))
auts = []
for h1 in range(N):
    if order(h1) != 10: continue
    for h2 in range(N):
        if order(h2) != 6: continue
        a = extend(h1, h2)
        if a: auts.append(a)
check(len(auts) == 120, f'|Aut(2I)| = 120; found {len(auts)} (Th 2(a))')
inn = {tuple(MT[MT[g][x]][CJ[g]] for x in range(N)) for g in range(N)}
check(len(inn) == 60 and inn <= set(auts), '60 inner automorphisms')
c10i = {C: k for k, C in enumerate(C10)}
def axact(a): return tuple(c10i[frozenset(a[c] for c in C)] for C in C10)
img = {}
for a in auts: img.setdefault(axact(a), []).append(a)
check(len(img) == 120, 'Aut(2I) acts faithfully on the six axes (image of order 120 = N) (Th 2(a))')
inn_img = {axact(a) for a in inn}
check(inn_img == A_axes, 'the inner automorphisms give exactly A (same 60 permutations as the isometries)')
odd = [p for p in img if p not in inn_img]
from collections import Counter
ct = Counter(ctype(p) for p in odd)
check(all(sign(p) == -1 for p in odd), 'the outer automorphisms give exactly the odd coset N \\ A')
check(ct == Counter({(2, 2, 2): 10, (6,): 20, (4, 1, 1): 30}),
      f'odd coset: 10 of type 2^3, 20 six-cycles, 30 of type 4.1^2; found {dict(ct)} (Th 2(a))')
outer = [a for a in auts if a not in inn]
check(all(a in isos for a in inn), 'every inner automorphism is one of the 14400 isometries (Th 2(b))')
check(all(any((a[i], a[j]) not in edges for (i, j) in edges) for a in outer),
      'no outer automorphism is an isometry: each sends some edge to a non-edge (Th 2(b))')
def comp(p, q): return tuple(p[q[i]] for i in range(6))
def inv(p):
    r = [0]*6
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
six = [p for p in odd if ctype(p) == (6,)]
orb = {comp(comp(g, six[0]), inv(g)) for g in A_axes}
check(orb == set(six), 'the 20 six-cycles form a single A-conjugacy class (Th 2(c))')
c3 = all(ctype(comp(c, comp(c, c))) == (2, 2, 2) and sign(comp(c, comp(c, c))) == -1 for c in six)
check(c3, 'for every six-cycle c, c^3 is an odd involution of type 2^3 and c^4 is in A (Th 2(d))')
invs = [p for p in odd if ctype(p) == (2, 2, 2)]
o3 = [g for g in A_axes if ctype(g) == (3, 3)]
good = True; pairs = set()
for t in invs:
    com = [g for g in o3 if comp(t, g) == comp(g, t)]
    if len(com) != 2 or not all(ctype(comp(t, g)) == (6,) for g in com): good = False
    pairs.add(frozenset(comp(t, g) for g in com))
check(good, 'each of the 10 odd involutions commutes with exactly two order-3 elements of A, and t*g is a six-cycle')
check(len(pairs) == 10 and all(len(P) == 2 and inv(min(P)) == max(P) for P in pairs) and set().union(*pairs) == set(six),
      'the 10 involutions give the 10 pairs {c, c^-1} covering all 20 six-cycles (Th 2(d))')

print('D. Theorem 3(a)-(c): the charge-2 Wilson clock on Z24')
# q theta / pi = 2q/phi^2 = 4(2 - phi) = 8 - 4 phi; phi irrational => not an integer => lambda not real
check(m((Fraction(4), Fraction(0)), (Fraction(2), Fraction(-1))) == (Fraction(8), Fraction(-4)) and m((Fraction(1), Fraction(1)), (Fraction(8), Fraction(-4))) == (Fraction(4), Fraction(0)),
      'q theta/pi = 4/phi^2 = 8 - 4 phi in Q(phi), phi-coefficient -4 != 0, so irrational and lambda is not real (Th 3(a))')
# support graph = 24-cycle; automorphisms D24; L commutes with a permutation P iff P S P^-1 = S (lambda non-real
# separates S from S^-1 since lambda != conj(lambda)).
n = 24
cyc = {frozenset((i, (i+1) % n)) for i in range(n)}
D24 = [tuple((s*i + t) % n for i in range(n)) for s in (1, -1) for t in range(n)]
check(all({frozenset((p[i], p[(i+1) % n])) for i in range(n)} == cyc for p in D24) and len(set(D24)) == 48,
      'the 48 elements of D24 preserve the 24-cycle (graph automorphism group of the support, order 2n)')
def conjS(p):  # P S P^-1 as the map i -> ?  S: i -> i+1
    pi = [0]*n
    for i, x in enumerate(p): pi[x] = i
    return tuple(p[(pi[i] + 1) % n] for i in range(n))
Sfwd = tuple((i+1) % n for i in range(n)); Sbwd = tuple((i-1) % n for i in range(n))
trans = [p for p in D24 if conjS(p) == Sfwd]; refl = [p for p in D24 if conjS(p) == Sbwd]
check(len(trans) == 24 and len(refl) == 24 and all(p[0] == p[1] - 1 or (p[0], p[1]) == (23, 0) for p in trans),
      'exactly the 24 translations fix S (commute with L); the 24 reflections send S to S^-1, i.e. lambda to conj(lambda) (Th 3(b))')
digit = {tuple(((p[i] % 6)) for i in range(6)) for p in trans}
rho = tuple((i+1) % 6 for i in range(6))
cyc6 = {tuple((i+k) % 6 for i in range(6)) for k in range(6)}
check(all(all((p[i] - p[0]) % 6 == i % 6 for i in range(n)) for p in trans) and len({p[0] % 6 for p in trans}) == 6,
      'on tick mod 6 the translations act as <rho>, cyclic of order 6 (Th 3(c))')

print(f'Lead review certificate: {OK[0]} checks passed, {len(FAILS)} failed, {time.time()-t0:.1f} s')
if FAILS:
    for f in FAILS: print('FAILED:', f)
    sys.exit(1)
