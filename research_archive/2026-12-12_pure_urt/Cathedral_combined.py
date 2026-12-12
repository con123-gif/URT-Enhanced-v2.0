# ==========================================================
# NEWTON'S CATHEDRAL — PURE URT
# One Mark | Local Comparison | Memory | Repetition
# No fitted numerical parameters
# ==========================================================

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import sqrt


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def echo(S, x):
    return tuple(dot(row, x) for row in S)


def less(a, n, b):
    # Exact comparison of a*sqrt(n) < b
    return n*a*abs(a) < b*abs(b)


# ==========================================================
# THE GROWTH RULE
# ==========================================================

def grow(keep, S=((0,),), x=(1,), history=()):

    state = (S, x)

    # Detect repetition without imposing a time limit
    if state in history:
        yield history[history.index(state):]
        return

    history += (state,)
    n = len(x)
    trials = {}

    # Generate every possible new signed connection
    for v in product((-1, 1), repeat=n):

        z = echo(S, v)

        trials[v] = dot(z, z), 2*dot(x, z)

    # Mismatch:
    # D = || Sv - x/sqrt(n) ||^2

    for v, (q, c) in trials.items():

        # Reject if changing one or two signs improves D
        if any(
            dot(v, w) >= n-4
            and less(r-q, n, d-c)
            for w, (r, d) in trials.items()
        ):
            continue

        # If mismatch exceeds the available input,
        # return the signal into memory
        if less(n-q-1, n, -c):

            yield from grow(keep, S, v, history)

        else:

            # Otherwise grow by one mark
            rows = tuple(
                row+(a,) for row, a in zip(S, v)
            )

            new_S = rows + (v+(0,),)

            # Preserve or overwrite memory
            # Also permit a tuple of decisions for the optional timing test.
            keep_here = keep if isinstance(keep, bool) else keep[n-1]
            new_x = (x if keep_here else v) + (1,)

            yield from grow(
                keep, new_S, new_x, history
            )


# ==========================================================
# EXACT MATRIX RANK
# ==========================================================

def rank(rows):

    basis = {}

    for row in rows:

        v = list(map(Fraction, row))

        for i, a in enumerate(v):

            if not a:
                continue

            if i not in basis:

                basis[i] = [b/a for b in v]
                break

            v[:] = [
                b-a*c for b, c in zip(v, basis[i])
            ]

    return len(basis)


# ==========================================================
# RUN ALL POSSIBLE GROWTH HISTORIES
# ==========================================================

cycles = list(grow(True))

for label, runs in [
    ('Keep', cycles),
    ('Overwrite', list(grow(False)))
]:

    counts = Counter(
        (len(c[0][0]), len(c)) for c in runs
    )

    print(
        label,
        '(marks, period) -> paths',
        dict(counts)
    )


S, x = cycles[0][0]
n = len(S)

print('Example cycle', [v for _, v in cycles[0]])


# ==========================================================
# VERIFY EXACT CANCELLATION
# ==========================================================

for cycle in cycles:

    M = cycle[0][0]

    assert all(
        dot(a, b) == (len(M)-1)*(i == j)
        for i, a in enumerate(M)
        for j, b in enumerate(M)
    )


# ==========================================================
# EMERGENT MEMORY DYNAMICS
# ==========================================================

words = list(product((-1, 1), repeat=n))


def step(v):

    return tuple(
        1 if a > 0 else -1
        for a in echo(S, v)
    )


assert all(
    step(step(v)) == v
    for v in words
)


changes = Counter(
    (n-dot(v, step(v)))//2
    for v in words
)

print('Memories', len(words))
print('Sign changes -> count', dict(changes))


# ==========================================================
# EMERGENT GEOMETRY
# ==========================================================

V = [
    v for v in words
    if step(v) == v
]

E = [
    (a, b)
    for a, b in combinations(V, 2)
    if dot(a, b) == n-4
]

F = [
    f for f in combinations(V, 3)
    if all(
        edge in E
        for edge in combinations(f, 2)
    )
]

print('Vertices', len(V))
print('Edges', len(E))
print('Faces', len(F))


# ==========================================================
# EMERGENT GOLDEN RATIO
# ==========================================================

s = sqrt(n-1)

phi = sqrt((s+1)/(s-1))

print('Chord ratio', phi)


# ==========================================================
# HIDDEN SECTOR
# Additional face-to-vertex cancellation comparison
# ==========================================================

C = [
    [int(v in f) for f in F]
    for v in V
]

K = [
    [
        int(
            f == g
            or len(set(f) & set(g)) == 2
        )
        for g in F
    ]
    for f in F
]

hidden = len(F)-rank(C)

print('Hidden modes', hidden)


# ==========================================================
# HIDDEN SECTOR GRADING
# ==========================================================

for sign in (1, -1):

    rows = [
        [
            a-sign*(i == j)
            for j, a in enumerate(row)
        ]
        for i, row in enumerate(K)
    ]

    modes = len(F)-rank(C+rows)

    print('Return sign', sign, 'Modes', modes)


# ==========================================================
# ADDED TESTS. Standard Python 3.9+, run with assertions enabled.
# The original boolean keep and overwrite paths are unchanged.
# ==========================================================

from math import lcm
from functools import lru_cache


def transpose(A):
    return list(zip(*A))


def multiply(A, B):
    BT = transpose(B)
    return [[dot(r,c) for c in BT] for r in A]


def eye(m):
    return [[int(i == j) for j in range(m)] for i in range(m)]


def solve(A, B):
    """Exact elimination returning inverse(A) B."""
    m = len(A)
    rows = [list(map(Fraction, list(r)+list(s))) for r,s in zip(A,B)]
    for j in range(m):
        h = next(k for k in range(j,m) if rows[k][j])
        rows[j], rows[h] = rows[h], rows[j]
        pivot = rows[j][j]
        rows[j] = [v/pivot for v in rows[j]]
        for k in range(m):
            if k != j and rows[k][j]:
                f = rows[k][j]
                rows[k] = [x-f*y for x,y in zip(rows[k],rows[j])]
    return [r[m:] for r in rows]


def describe(weights):
    if not sum(weights):
        return 'undefined (zero projected power)'
    return ', '.join(str(v/sum(weights)) for v in weights)


def graph(M):
    n = len(M)
    assert multiply(M,transpose(M)) == [[(n-1)*j for j in r] for r in eye(n)]
    X = list(product((-1,1), repeat=n))
    U = {}
    for u in X:
        z = echo(M,u)
        assert all(z)
        U[u] = tuple(1 if a>0 else -1 for a in z)
    assert all(U[U[u]] == u for u in X)
    V = [u for u in X if U[u] == u]
    E = {p for p in combinations(V,2) if dot(*p)==n-4}
    F = [f for f in combinations(V,3) if all(e in E for e in combinations(f,2))]
    C = [[int(v in f) for f in F] for v in V]
    K = [[int(f==g or len(set(f)&set(g))==2) for g in F] for f in F]
    return X,U,V,E,F,C,K


@lru_cache(None)
def audit(M):
    """Independent projector calculation using only the generated faces."""
    X,U,V,E,F,C,K = graph(M)
    # Orthogonal projector P = I - C^t (C C^t)^(-1) C.
    # Keep a common denominator D so the other operations are integral.
    ct = transpose(C)
    correction = multiply(ct, solve(multiply(C,ct),C))
    D = lcm(*(z.denominator for r in correction for z in r))
    Q = [[int(D*(int(i==j)-z)) for j,z in enumerate(r)]
         for i,r in enumerate(correction)]
    KQ = multiply(K,Q)
    assert multiply(K,KQ)==Q
    assert multiply(Q,Q)==[[D*z for z in r] for r in Q]
    assert not any(any(r) for r in multiply(C,Q))
    assert sum(Q[i][i] for i in range(len(F)))==D*(len(F)-rank(C))
    # Previous word-to-face observable. The two signed ends of axis i
    # are the fixed words +/- (M+I)e_i. A word chooses one end per axis.
    # A face contributes if all its three ends are selected.
    ends = {}
    for i in range(len(M)):
        for sign in (-1,1):
            v = tuple(sign*(r[i]+int(i==j)) for j,r in enumerate(M))
            ends[v] = (i,sign)
    assert set(ends)==set(V)
    # Check that edges connect like-signed ends in the induced metric.
    # Orthogonal projection onto the +sqrt(n-1) eigenspace and rescaling
    # gives inner products +/-1/sqrt(n-1) for non-antipodal endpoints.
    # The ratio of the two corresponding chords is sqrt((s+1)/(s-1)).
    for a,b in combinations(V,2):
        i,c = ends[a]
        j,d = ends[b]
        assert ((a,b) in E) == (i!=j and c*d*M[i][j]==1)
    assert all(sum(v in e for e in E)==5 for v in V)
    assert all(sum(set(e)<=set(f) for f in F)==2 for e in E)
    B = [[int(all(u[ends[v][0]]==ends[v][1] for v in f)) for f in F] for u in X]
    pos = {u:i for i,u in enumerate(X)}
    moves = [[j for j,v in enumerate(X) if len(u)-dot(u,v) in (2,4)] for u in X]
    dims, gains, powers = [], [], []
    for sign in (+1,-1):
        # R/(2D) is the projector onto one hidden quartet.
        R = [[a+sign*b for a,b in zip(r,s)] for r,s in zip(Q,KQ)]
        assert multiply(R,R)==[[2*D*z for z in r] for r in R]
        dim = sum(R[i][i] for i in range(len(F)))//(2*D)
        assert dim == len(F)-rank(C+[
            [v-sign*int(i==j) for j,v in enumerate(row)] for i,row in enumerate(K)])
        dims.append(dim)
        H = multiply(B,R)
        # B/sqrt(2) is isometric on the hidden space, checked exactly.
        assert multiply(transpose(H),H)==[[4*D*z for z in r] for r in R]
        assert all(H[pos[U[u]]]==[sign*z for z in H[i]] for i,u in enumerate(X))
        powers.append([Fraction(dot(r,r),2*(2*D)**2) for r in H])
        # Derive the optional 21-move transport gain without preselecting it.
        i,k = next((i,j) for i,row in enumerate(H) for j,v in enumerate(row) if v)
        raw = Fraction(sum(H[j][k] for j in moves[i]),H[i][k])
        assert all(len(nb)==len(moves[0]) and
                   [sum(H[j][k] for j in nb) for k in range(len(F))]==
                   [raw*v for v in H[r]] for r,nb in enumerate(moves))
        gains.append(raw/len(moves[0]))
    src = dict(zip(X,zip(*powers)))
    return (len(V),len(E),len(F)),tuple(dims),src,tuple(gains)


def combined_run(keep):
    results = Counter()
    for cycle in grow(keep):
        M,u = cycle[0]
        geo,dims,src,gains = audit(M)
        if not keep:
            assert u == M[-1][:-1]+(1,)
            assert echo(M,u)==u[:-1]+(len(M)-1,)
        for j,(N,v) in enumerate(cycle):
            assert N==M and src[v]==src[u]
            assert tuple(1 if t>0 else -1 for t in echo(M,v))==cycle[(j+1)%len(cycle)][1]
        # Add one count at the occupied word per tick, average over all
        # changed one- or two-sign neighbours and measure after sharing.
        # Identity sum_{k>=1}(sign*gain)^k. Zero projection stays zero.
        coefficients = [g/(sign-g) for sign,g in zip((1,-1),gains)]
        assert all(abs(g)<1 for g in gains)
        past = tuple(w*c*c for w,c in zip(src[u],coefficients))
        results[(len(cycle),geo,dims,src[u],gains,past)] += 1
    print('\n' + ('Keep' if keep else 'Overwrite') + ' / all terminal histories')
    for (period,geo,dims,w,gains,past),count in results.items():
        print('Paths:', count, ' Period:', period, ' (V,E,F):', geo, ' Hidden dimensions:', dims)
        print('Unit event, projected powers (+,-):', ', '.join(map(str,w)), ' Total:',sum(w))
        print('Unit event, conditional shares (+,-):', describe(w))
        print('Extra sharing rule, gains (+,-):', ', '.join(map(str,gains)))
        print('Extra sharing rule, strictly past shares (+,-):', describe(past))
    return results


combined_run(True)
combined_run(False)


# ==========================================================
# EXTRA CONTROL. Change which attachments keep the old memory.
# Each schedule is a comparison, not a selected or fitted rule.
# ==========================================================

print('\nAll schedules, from the first attachment to the last')
print('K keeps old signs, O overwrites. Counts are branches, not probabilities.')
print('Schedule   Fixed   Period-two')
timing = {}
for schedule in product((False, True),repeat=n-1):
    label = ''.join('K' if choice else 'O' for choice in schedule)
    stats = Counter()
    for cycle in grow(schedule):
        M,u = cycle[0]
        assert len(M)==n
        v = tuple(1 if a>0 else -1 for a in echo(M,u))
        assert (len(cycle),(n-dot(u,v))//2) in ((1,0),(2,3))
        # Verify the same signed geometry and the event projection in the
        # mixed choices too. Each distinct terminal matrix is checked once.
        geo,dims,src,_ = audit(M)
        assert (geo,dims)==((12,30,20),(4,4))
        assert src[u]==((0,0) if u==v else (Fraction(1,10),)*2)
        if not schedule[-1]:
            assert u == M[-1][:-1]+(1,) and u==v
        stats[len(cycle)] += 1
    timing[label]=(stats[1],stats[2])
    print(f'{label:8}   {stats[1]:5}   {stats[2]:10}')
print('Every path alternates:', ', '.join(k for k,(a,b) in timing.items() if not a))
print('Every path fixed:',sum(1 for a,b in timing.values() if not b),'schedules')
print('Mixed:',sum(1 for a,b in timing.values() if a and b),'schedules')
print('Distinct terminal matrices tested across all schedules:',audit.cache_info().currsize)
print('All exact checks passed. The chord ratio is displayed as a float.')
