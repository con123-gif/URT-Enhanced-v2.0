"""Sharp all-field bounds on 8 P(opposite) + 4 P(repeat).

Uses the icosahedral graph and every admissible ground layout. No experimental
data, face labels, angular target or fitted parameters enter the calculation.
"""
from itertools import combinations

import networkx as nx
import sympy as sp


def return_weights():
    graph = nx.icosahedral_graph()
    vertices = sorted(graph)
    adjacency = sp.Matrix(nx.to_numpy_array(graph, nodelist=vertices, dtype=int))
    laplacian = 6 * sp.eye(12) - adjacency
    kernel = laplacian.inv()
    antipode = {v: next(j for j, dist in nx.single_source_shortest_path_length(graph, v).items() if dist == 3)
                for v in vertices}
    first = None
    n_layouts = 0
    for minus in combinations(vertices, 4):
        if len(graph.subgraph(minus).edges) != 1:
            continue
        signs = sp.Matrix([(-1 if i in minus else 1) for i in vertices])
        field = laplacian * signs
        positives = [v for v in vertices if v not in minus]
        both_positive = [v for v in positives if antipode[v] not in minus]
        mixed_positive = [v for v in positives if antipode[v] in minus]
        classes = [both_positive, mixed_positive, minus]
        assert all(len(group) == 4 for group in classes)
        # Average over departure ports in a class, resolved by the current
        # of the physical returning port. These rational rows multiply the
        # four input routing probabilities to give a class's next-plus chance.
        weights = tuple(tuple(sum(kernel[i, r] for i in group for r in vertices if field[r] == h) / len(group)
                              for h in (-11, -9, 5, 7)) for group in classes)
        if first is None:
            first = weights
        assert weights == first
        n_layouts += 1
    assert n_layouts == 30
    return first


def prove_positive(expr, x):
    # Remove x=0 roots analytically by factoring the lowest power from each
    # polynomial. Root isolation uses exact rational arithmetic.
    for part in sp.fraction(sp.cancel(expr)):
        polynomial = sp.Poly(part, x)
        power = min(i[0] for i, _ in polynomial.terms())
        reduced = sp.Poly(sp.cancel(polynomial.as_expr() / x**power), x)
        assert reduced.eval(1) > 0 and not reduced.intervals(inf=0)


def main():
    weights = return_weights()
    x = sp.Symbol('x', positive=True)  # x=exp(2u), u is the microscopic field.
    steering = sp.Matrix([2*x**h / (1+2*x**h) for h in (-11,-9,5,7)])
    both, mixed, minus = (sp.cancel((sp.Matrix([row])*steering)[0]) for row in weights)
    plus = (both+mixed)/2
    stationary_plus = sp.cancel(minus/(1-plus+minus))
    invariant = sp.cancel(1 + sp.Rational(3,4)*stationary_plus*(both-mixed))
    lower = sp.limit(invariant, x, 0, dir='+')
    upper = sp.limit(invariant, x, sp.oo)
    assert lower == sp.Rational(851597,853244) and upper == sp.Rational(871,868)
    prove_positive(invariant-lower, x)
    prove_positive(upper-invariant, x)
    print('30 ground layouts checked; exact positive-axis polynomial tests passed')
    print('stored invariant = 1')
    print('sharp finite-field lower and upper bounds =', lower, upper)
    print('decimal bounds =', float(lower), float(upper))


if __name__ == '__main__':
    main()
