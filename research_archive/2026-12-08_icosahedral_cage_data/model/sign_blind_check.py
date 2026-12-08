"""Verify two exit statistics on all 30 centred icosahedral ground layouts.

Dependency: SymPy. The spherical graph is specified by its triangulation.
Outputs are theory predictions, not measured event frequencies.
"""
from collections import Counter
from itertools import product

import sympy as sp


def icosahedral_adjacency():
    adjacency = sp.zeros(12)
    for i in range(5):
        j = (i + 1) % 5
        for triangle in ((0, 1+i, 1+j), (1+j, 1+i, 6+i),
                         (6+i, 6+j, 1+j), (11, 6+j, 6+i)):
            for p, v in enumerate(triangle):
                w = triangle[(p+1) % 3]
                adjacency[v, w] = adjacency[w, v] = 1
    return adjacency


def mean(numbers):
    return sum(numbers) / len(numbers)


def check():
    adjacency = icosahedral_adjacency()
    grounded = 6*sp.eye(12) - adjacency
    kernel = grounded.inv()
    edges = [(i, j) for i in range(12) for j in range(i) if adjacency[i, j]]
    assert len(edges) == 30
    one = sp.ones(12, 1)
    assert kernel == kernel.T and kernel*one == one
    within_two = sp.eye(12) + adjacency + adjacency**2
    opposite = {i: next(j for j in range(12) if within_two[i, j] == 0)
                for i in range(12)}
    assert len(set(opposite.values())) == 12
    q = sp.Rational
    results = Counter()
    for signs in product((-1, 1), repeat=12):
        if sum(signs) != 4 or sum(signs[i]*signs[j] for i, j in edges) != -6:
            continue
        s = sp.Matrix(signs)
        f = grounded*s
        assert kernel*f == s
        plus = [i for i in range(12) if s[i] == 1]
        minus = [i for i in range(12) if s[i] == -1]
        plus_paired = [i for i in plus if s[opposite[i]] == 1]
        plus_unpaired = [i for i in plus if s[opposite[i]] == -1]
        assert len(plus_paired) == len(plus_unpaired) == len(minus) == 4
        assert all(s[opposite[i]] == 1 for i in minus)

        # At zero field every departure site is uniform. Given an outgoing i,
        # dP(next sign +)/du = (4/9) s_i under both laws.
        count = {1: len(plus), -1: len(minus)}
        x_prime = sum(q(1, 12)*q(4, 9)/count[s[i]] for i in range(12))
        slopes = []
        for signal in (kernel*s, f):
            # For a random incoming port v, the old-sign rule averages the old
            # outgoing sign to (K s)_v. The alternative reads f_v directly.
            y_prime = q(1,12)*q(4,9)*(mean([signal[i] for i in plus])
                                        - mean([signal[i] for i in minus]))
            slopes.append(y_prime/x_prime)

        # C = 8 P(antipodal) + 4 P(repeat) - 1 is identically zero for stored
        # signs. At zero field q'_i is equal for all eight positive ports.
        # In the alternative C'' depends only on the difference of K f^2.
        square = kernel*f.applyfunc(lambda value: value**2)
        grouped = [mean([square[i] for i in group])
                   for group in (plus_paired, plus_unpaired)]
        c_second = q(3,4)*q(2,3)*-q(8,27)*(grouped[0] - grouped[1])
        curvature = c_second/(8*x_prime**2)
        results[(x_prime, *slopes, *grouped, c_second, curvature)] += 1
    expected = (q(2,27), q(115,868), q(31,4), q(351,7), q(367,7),
                q(64,189), q(54,7))
    assert results == {expected: 30}
    print("30 ground layouts, with X = P(successive departures repeat).")
    print("dP(incoming = next outgoing)/dX: stored = 115/868, current = 31/4.")
    print("d²P(successive departures antipodal)/dX²: stored = 0, current = 54/7.")


if __name__ == '__main__':
    check()
