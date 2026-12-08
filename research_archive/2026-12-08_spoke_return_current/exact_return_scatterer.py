"""Solve the local return-scattering problem on the centred icosahedron.

The sole design requirement is to reproduce the row-normalized two-sign
transition at every departing vertex using only the actual returning vertex.
The allowed dimensionless field range is an output. Run from the checked-out archive with SymPy.
"""
from itertools import product
import sympy as sp

from microscopic_return_current_check import shell


def verify():
    edges, grounded, kernel = shell()
    ones = sp.ones(12, 1)
    t = sp.Symbol("t", real=True)  # t = tanh(h)
    profiles = [sp.Matrix(values) for values in product((-1, 1), repeat=12)
                if sum(values) == 4 and sum(values[i]*values[j] for i, j in edges) == -6]
    assert len(profiles) == 30
    p = sp.Rational(8, 12)
    # Uniform zero-field weighting of the eight positive and four negative exits.
    def desired_plus(sign):
        return sp.factor(p * (1 + t*sign) / (1 + (2*p-1)*t*sign))

    a = sp.factor((desired_plus(1) + desired_plus(-1))/2)
    b = sp.factor((desired_plus(1) - desired_plus(-1))/2)
    assert grounded * ones == ones
    all_extrema = set()
    for signs in profiles:
        current = grounded * signs
        all_extrema.add((min(current), max(current)))
        # Multiplication by K is the exact average over the return port.
        assert kernel * current == signs
        assert kernel * ones == ones
    assert len(all_extrema) == 1
    low, high = all_extrema.pop()
    # K(a*1+b*L*s)=a*1+b*s fixes a unique vector of local probabilities.
    # It suffices to test the two extreme currents because the rule is affine.
    def prob(f):
        return sp.factor(a + b*f)

    bounds = []
    for f in (low, high):
        numerator, denominator = sp.fraction(prob(f))
        if denominator.subs(t, 0) < 0:
            numerator, denominator = -numerator, -denominator
        assert sp.expand(denominator) == 9-t**2
        bounds.extend([numerator >= 0, denominator-numerator >= 0])
    interval = sp.reduce_inequalities([*bounds, t > -1, t < 1], t).as_set()
    lower, upper = -22+sp.sqrt(481), 14-sp.sqrt(193)
    assert interval == sp.Interval(lower, upper)
    assert sp.simplify(prob(low).subs(t, lower)-1) == 0
    assert sp.simplify(prob(high).subs(t, upper)-1) == 0
    # An independent full 12x12 transition check at two interior fields.
    for value in (sp.Rational(-1,20), sp.Rational(1,10)):
        target_values = {x: desired_plus(x).subs(t, value) for x in (1, -1)}
        for signs in profiles:
            plus = prob(0).subs(t, value)*ones + b.subs(t, value)*grounded*signs
            returning = sp.Matrix(12, 12, lambda i,j:
                                  plus[i]/8 if signs[j] == 1 else (1-plus[i])/4)
            desired = sp.Matrix(12, 12, lambda i,j:
                                target_values[signs[i]]/8 if signs[j] == 1
                                else (1-target_values[signs[i]])/4)
            assert min(returning) >= 0 and returning * ones == ones
            assert kernel * returning == desired
    print("30 ground layouts; K=(6I-A)^(-1), unique return-only solution.")
    print("Next-exit plus probability at incoming port v: (6-2t^2+4t f_v)/(9-t^2).")
    print("Current extrema:", low, high)
    print("Sharp range for t=tanh(h):", interval)
    print("Sharp calibrated h bounds:", *[sp.N(sp.atanh(x), 12) for x in (lower, upper)])
    print("All 12x12 transitions replayed exactly at t=-1/20 and t=1/10 for all layouts.")


if __name__ == "__main__":
    verify()
