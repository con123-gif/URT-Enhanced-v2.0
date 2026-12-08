"""Exact five-roll probabilities for a regular tetrahedron on an icosahedron.

Run with Python 3.8+; uses only the standard library. A roll crosses one
edge between adjacent faces. Each allowed outgoing edge is equally likely.
The first experiment permits immediate reversal; the second excludes it.
Both begin without an incoming edge. No URT constant enters the counts.
"""

from collections import Counter, defaultdict
from fractions import Fraction


def oriented_faces():
    """North and south poles, with two staggered five-vertex rings."""
    faces = []
    for i in range(5):
        j = (i + 1) % 5
        upper, upper_next = 1 + i, 1 + j
        lower, lower_next = 6 + i, 6 + j
        faces.extend([
            (0, upper, upper_next),
            (upper_next, upper, lower),
            (lower, lower_next, upper_next),
            (11, lower_next, lower),
        ])
    return faces


FACES = oriented_faces()
ACROSS = {}
NEIGHBORS = defaultdict(list)
for face in FACES:
    for i, a in enumerate(face):
        b = face[(i + 1) % 3]
        assert (a, b) not in ACROSS
        ACROSS[a, b] = face
for (a, b), face in ACROSS.items():
    NEIGHBORS[face].append(ACROSS[b, a])
assert len(ACROSS) == 60 and len(NEIGHBORS) == 20


def vertex_loops(start):
    """Map the three pentagonal circuits in each direction to their sign."""
    loops = {}
    for pivot in start:
        route = [start]
        for _ in range(5):
            face = route[-1]
            neighbor = face[(face.index(pivot) + 1) % 3]
            route.append(ACROSS[neighbor, pivot])
        assert route[-1] == start and len(set(route[:-1])) == 5
        loops[tuple(route)] = '+'
        loops[tuple(reversed(route))] = '-'
    assert len(loops) == 6
    return loops


def five_roll_histories(route, allow_reversal):
    if len(route) == 6:
        yield route
        return
    for face in NEIGHBORS[route[-1]]:
        if allow_reversal or len(route) == 1 or face != route[-2]:
            yield from five_roll_histories(route + (face,), allow_reversal)


def count_fixed_corner_labels(route):
    """At each roll the old apex lands and the unshared old corner rises."""
    initial = {v: label for label, v in enumerate(route[0])}
    labels = initial.copy()
    apex = 3
    for old, new in zip(route, route[1:]):
        lifted, = set(old).difference(new)
        landed, = set(new).difference(old)
        labels[landed], apex = apex, labels.pop(lifted)
    return sum(labels[v] == initial[v] for v in initial) + (apex == 3)


def counts(start, allow_reversal):
    loops = vertex_loops(start)
    totals = Counter()
    for route in five_roll_histories((start,), allow_reversal):
        totals['all'] += 1
        if route[-1] == start:
            totals[loops[route]] += 1
            # Exactly one fixed label in a four-label permutation is a 3-cycle.
            assert count_fixed_corner_labels(route) == 1
    return totals


if __name__ == '__main__':
    for allow_reversal in (True, False):
        totals = [counts(start, allow_reversal) for start in FACES]
        assert all(c == totals[0] for c in totals)
        c = totals[0]
        print('Immediate reversal permitted:', allow_reversal)
        print('Histories per starting face:', c['all'])
        print('Positive and negative circuits:', c['+'], c['-'])
        print('Probability in one direction:', Fraction(c['+'], c['all']))
        print('Total face-return probability:', Fraction(c['+'] + c['-'], c['all']))
        print('Every five-roll return cycles three corner labels.\n')
