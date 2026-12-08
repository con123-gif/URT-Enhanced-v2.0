"""Compare jump counting and time sampling on the marked centred icosahedron.

Run with Python 3 and SymPy from the checked-out archive. The centre has
12 unit channels at zero field. Each outer site's return rate is 1. The mark
stores the last two outward signs. No numerical angle enters the generator.
"""

from itertools import combinations, product

import sympy as sp

from shell_geometry import FACES


def generator_pair(fixed_clock):
    edges = sorted({tuple(sorted(edge)) for f in FACES for edge in combinations(f, 2)})
    signs = next(s for s in product((-1, 1), repeat=12)
                 if sum(s) == 4 and sum(s[i] * s[j] for i, j in edges) == -6)
    mean = sp.Rational(sum(signs), len(signs))
    states = list(product(range(13), (-1, 1), (-1, 1)))
    index = {state: row for row, state in enumerate(states)}
    q, dq = (sp.zeros(len(states)) for _ in range(2))

    for row, (position, prev, last) in enumerate(states):
        if position == 12:
            for dest, new in enumerate(signs):
                col = index[dest, last, new]
                q[row, col] = 1
                # d/dh of exp(h*last*new), or of this rate divided by
                # the arithmetic mean of the 12 outgoing rates in its row.
                dq[row, col] = last * (new - mean if fixed_clock else new)
        else:
            q[row, index[12, prev, last]] = 1
            for i, j in edges:
                if i == position or j == position:
                    q[row, index[i + j - position, prev, last]] = 1
        q[row, row] = -sum(q.row(row))
        dq[row, row] = -sum(dq.row(row))
    return states, q, dq


def observables(fixed_clock):
    states, q, dq = generator_pair(fixed_clock)
    n = len(states)
    solve = q.T.copy()
    solve[n - 1, :] = sp.ones(1, n)
    inverse = solve.inv(method='DM')
    stat = inverse[:, -1]
    rhs = -dq.T * stat
    rhs[-1] = 0
    dstat = inverse * rhs
    assert q.T * stat == sp.zeros(n, 1)
    assert q.T * dstat + dq.T * stat == sp.zeros(n, 1)
    assert sum(stat) == 1 and sum(dstat) == 0

    centre = sp.Matrix([int(pos == 12) for pos, _, _ in states])
    sign = sp.Matrix([j for _, _, j in states])
    bond = sp.Matrix([i * j for _, i, j in states])
    r = sp.Matrix([-q[k, k] if pos == 12 else 0 for k, (pos, _, _) in enumerate(states)])
    dr = sp.Matrix([-dq[k, k] if pos == 12 else 0 for k, (pos, _, _) in enumerate(states)])

    def event_slope(obs):
        weight = stat.multiply_elementwise(r)
        dweight = dstat.multiply_elementwise(r) + stat.multiply_elementwise(dr)
        return (obs.dot(dweight) - obs.dot(weight) * sum(dweight) / sum(weight)) / sum(weight)

    # Departures sample the preceding completed pair with intensity r_j.
    # Stationarity makes that pair law the law of two consecutive departures.
    centre_bond = centre.multiply_elementwise(bond)
    occupancy = centre.dot(stat)
    d_occupancy = centre.dot(dstat)
    time_slope = centre_bond.dot(dstat)
    conditional_slope = (time_slope - centre_bond.dot(stat) * d_occupancy / occupancy) / occupancy
    return occupancy, event_slope(sign), event_slope(bond), d_occupancy, conditional_slope, time_slope / occupancy


if __name__ == '__main__':
    R = sp.Rational
    fixed = observables(True)
    raw = observables(False)
    assert fixed == (R(1, 13), R(8, 27), R(80, 81), 0, R(80, 81), R(80, 81))
    assert raw == (R(1, 13), R(8, 27), R(80, 81), -R(4, 507), R(8, 9), R(308, 351))
    print('clock     baseline centre | event mean slope | event pair slope | centre slope | conditional pair slope | angular coefficient')
    print('fixed    ', *fixed)
    print('raw      ', *raw)
    print('angular susceptibility = final coefficient times pi/(13*phi)')
