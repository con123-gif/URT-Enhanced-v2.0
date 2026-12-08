"""Exact first and second angular response for a scatterer on a centred shell.

Run from the checked-out archive with Python and SymPy. No fitted gains
or angular targets enter the transition construction. The readout at the
centre and the local Gibbs scattering rule are physical model premises.
"""

from collections import Counter
from itertools import product

import sympy as sp

from shell_geometry import FACES


def shell():
    edges = sorted(
        {tuple(sorted((face[i], face[(i + 1) % 3]))) for i in range(3) for face in FACES}
    )
    adjacency = sp.zeros(12)
    for i, j in edges:
        adjacency[i, j] = 1
        adjacency[j, i] = 1
    grounded = 6 * sp.eye(12) - adjacency
    # At a shell vertex the next unit-rate jump is to any of five shell
    # neighbours or to the centre. First-step conditioning gives 6K = I+AK.
    kernel = grounded.inv()
    assert all(x > 0 for x in kernel)
    assert kernel * sp.ones(12, 1) == sp.ones(12, 1)
    assert kernel == kernel.T
    return edges, grounded, kernel


def conditional_moments(profile, field, kernel):
    # A departure conditional on its sign is uniform among matching vertices.
    # Given the departing vertex, K supplies the distribution of the actual
    # returning spoke.
    def means(readings):
        expected = kernel * readings
        return tuple(
            sum(expected[i] for i, sign in enumerate(profile) if sign == x) / profile.count(x)
            for x in (1, -1)
        )

    return means(field), means(field.applyfunc(lambda a: a * a))


def stationary_response(mean, moments):
    """Differentiate an actual two-sign transition law and its stationary law.

    For previous departure sign x, the next sign mean is an average of
    tanh(atanh(mean) + u f(return)). Its Taylor coefficients through order 2
    follow from the two conditional moments below. Epsilon handling and an
    eigenvalue tolerance are unnecessary.
    """
    u = sp.Symbol('u')
    first, second = moments
    variance = 1 - mean**2
    plus = [
        (1 + mean + variance * x * u - mean * variance * y * u**2) / 2
        for x, y in zip(first, second)
    ]
    plus_after_plus, plus_after_minus = plus
    p = plus_after_minus / (1 - plus_after_plus + plus_after_minus)
    spoke_mean = 2 * p - 1
    pair_mean = p * (2 * plus_after_plus - 1) - (1 - p) * (2 * plus_after_minus - 1)
    # In a stationary two-state chain marginal factors cancel in the cross-odds.
    h = (sp.log(plus_after_plus) + sp.log(1 - plus_after_minus)
         - sp.log(1 - plus_after_plus) - sp.log(plus_after_minus)) / 4

    def derivs(expr):
        return tuple(sp.factor(sp.diff(expr, u, n).subs(u, 0)) for n in (1, 2))

    dh, ddh = derivs(h)

    def calibrated(expr):
        d, dd = derivs(expr)
        return sp.factor(d / dh), sp.factor((dd * dh - d * ddh) / dh**3)

    return (dh, ddh), calibrated(spoke_mean), calibrated(pair_mean)


def main():
    edges, grounded, kernel = shell()
    layouts = []
    phi = (1 + sp.sqrt(5)) / 2
    energy_counts = Counter()
    for layout in product((-1, 1), repeat=12):
        energy = sum(layout[i] * layout[j] for i, j in edges)
        energy_counts[energy, sum(layout)] += 1
        if (energy, sum(layout)) == (-6, 4):
            layouts.append(layout)
    # Work in relative spin coordinates, so the global centre sign is fixed.
    for energy, total in energy_counts:
        if (energy, total) != (-6, 4):
            assert (energy - phi * total + 6 + 4 * phi).is_positive
    assert len(layouts) == 30
    raw = set()
    compensated = set()
    current_histograms = set()
    for layout in layouts:
        s = sp.Matrix(layout)
        raw.add(conditional_moments(layout, s, kernel))
        field = grounded * s
        assert kernel * field == s
        compensated.add(conditional_moments(layout, field, kernel))
        current_histograms.add(tuple(sorted(Counter(field).items())))
    assert len(raw) == len(compensated) == 1
    assert current_histograms == {((-11, 2), (-9, 2), (5, 6), (7, 2))}
    (raw_moments,) = raw
    (current_moments,) = compensated
    Q = sp.Rational
    mean = Q(1, 3)
    rho = (raw_moments[0][0] - raw_moments[0][1]) / 2
    assert rho == Q(115, 868)
    assert current_moments == ((1, -1), (Q(359, 7), Q(423, 7)))

    raw_result = stationary_response(mean, raw_moments)
    current = stationary_response(mean, current_moments)
    stored = stationary_response(mean, ((1, -1), (1, 1)))
    assert (raw_result[0][0], raw_result[1][0], raw_result[2][0]) == (
        rho, Q(6944, 3105), Q(21248, 9315)
    )
    assert stored == ((1, 0), (Q(8, 27), -Q(16, 243)), (Q(80, 81), -Q(160, 729)))
    assert current == (
        (1, Q(64, 21)),
        (Q(8, 27), -Q(55408, 1701)),
        (Q(80, 81), -Q(111712, 5103)),
    )
    print("30 relative ground layouts. The return kernel is (6I-A)^(-1).")
    print("Uncompensated return sign correlation:", rho)
    print("Restoring current counts:", sorted(current_histograms)[0])
    print("Conditional second current moments:", current_moments[1])
    for label, response in (("incoming sign", raw_result), ("grounded current", current),
                            ("stored departure", stored)):
        print(f"{label}: dh/du = {response[0][0]}, dm/dh = {response[1][0]}, "
              f"db/dh = {response[2][0]}, d2b/dh2 = {response[2][1]}")
    print("The centre has probability 1/13 since scatterer normalization preserves "
          "total centre exit rate 12 and all shell-to-centre rates are 1.")


if __name__ == "__main__":
    main()
