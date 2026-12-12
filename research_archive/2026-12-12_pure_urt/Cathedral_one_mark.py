from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import sqrt

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def echo(S, x):
    return tuple(dot(row, x) for row in S)

def less(a, n, b):
    # Exact test for a*sqrt(n) < b, even for negative inputs.
    return n*a*abs(a) < b*abs(b)

def grow(keep, S=((0,),), x=(1,), history=()):
    state = (S, x)
    if state in history:
        yield history[history.index(state):]
        return
    history += (state,)
    n = len(x)
    trials = {}
    for v in product((-1, 1), repeat=n):
        z = echo(S, v)
        trials[v] = dot(z, z), 2*dot(x, z)

    # Cost = q + 1 - c/sqrt(n). Keep every local minimum.
    for v, (q, c) in trials.items():
        if any(dot(v, w) >= n-4 and less(r-q, n, d-c)
               for w, (r, d) in trials.items()):
            continue
        if less(n-q-1, n, -c):  # Cost exceeds n
            yield from grow(keep, S, v, history)
        else:
            rows = tuple(row+(a,) for row, a in zip(S, v))
            new_S = rows + (v+(0,),)
            new_x = (x if keep else v) + (1,)
            yield from grow(keep, new_S, new_x, history)

def rank(rows):
    # Exact Gaussian elimination.
    basis = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i, a in enumerate(v):
            if not a:
                continue
            if i not in basis:
                basis[i] = [b/a for b in v]
                break
            v[:] = [b-a*c for b, c in zip(v, basis[i])]
    return len(basis)

cycles = list(grow(True))
for label, runs in [('Keep', cycles), ('Overwrite', list(grow(False)))]:
    counts = Counter((len(c[0][0]), len(c)) for c in runs)
    print(label, '(marks, period) -> paths', dict(counts))

S, x = cycles[0][0]
n = len(S)
print('Example cycle', [v for _, v in cycles[0]])

for cycle in cycles:
    M = cycle[0][0]
    assert all(dot(a, b) == (len(M)-1)*(i == j)
               for i, a in enumerate(M) for j, b in enumerate(M))

words = list(product((-1, 1), repeat=n))
def step(v):
    return tuple(1 if a > 0 else -1 for a in echo(S, v))

assert all(step(step(v)) == v for v in words)
changes = Counter((n-dot(v, step(v)))//2 for v in words)
print('Memories', len(words), 'Sign changes -> count', dict(changes))

V = [v for v in words if step(v) == v]
E = [(a, b) for a, b in combinations(V, 2) if dot(a, b) == n-4]
F = [f for f in combinations(V, 3)
     if all(edge in E for edge in combinations(f, 2))]
print('Vertices, edges, faces', len(V), len(E), len(F))
s = sqrt(n-1)
print('Chord ratio', sqrt((s+1)/(s-1)))

# Extra comparison: face signals that cancel at every vertex.
C = [[int(v in f) for f in F] for v in V]
K = [[int(f == g or len(set(f) & set(g)) == 2) for g in F]
     for f in F]
print('Hidden modes', len(F)-rank(C))
for sign in (1, -1):
    rows = [[a-sign*(i == j) for j, a in enumerate(row)]
            for i, row in enumerate(K)]
    print('Return sign', sign, 'Modes', len(F)-rank(C+rows))
