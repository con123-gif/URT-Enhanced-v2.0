"""Exact geometric coefficients and inequalities for field-uniform port-repeat bounds."""
from fractions import Fraction
from itertools import product

import sympy as sp


def shell():
    adjacency = sp.zeros(12)
    for k in range(5):
        nxt = (k + 1) % 5
        for i, j in ((0, 1+k), (1+k, 1+nxt), (1+k, 6+k),
                     (1+nxt, 6+k), (6+k, 6+nxt), (11, 6+k)):
            adjacency[i, j] = adjacency[j, i] = 1
    laplacian = 6 * sp.eye(12) - adjacency
    kernel = laplacian.inv()
    assert min(kernel) > 0 and kernel * sp.ones(12, 1) == sp.ones(12, 1)
    return laplacian, kernel, [(i, j) for i in range(12) for j in range(i) if adjacency[i, j]]


def main():
    laplacian, kernel, edges = shell()
    classes = (-11, -9, 5, 7)
    class_numerators = {-11: (64, 24, 100, 29), -9: (24, 71, 84, 38)}
    distinct = set()
    layouts = 0
    for signs in product((-1, 1), repeat=12):
        if sum(signs) != 4 or sum(signs[i]*signs[j] for i, j in edges) != -6:
            continue
        layouts += 1
        current = list(laplacian * sp.Matrix(signs))
        assert set(current) == set(classes)
        alphas = []
        for i in range(12):
            if signs[i] > 0:
                continue
            weights = tuple(sum(kernel[i, j] for j in range(12) if current[j] == level)
                            for level in classes)
            assert tuple(217 * w for w in weights) == class_numerators[current[i]]
            alpha = Fraction(sum(weights[2:]))
            assert alpha > Fraction(1, 2)
            assert Fraction(4, 5) * alpha >= 1 - alpha
            assert Fraction(2, 3) * alpha + Fraction(1, 4) * (1 - alpha) > 1 - alpha
            alphas.append(alpha)
            distinct.add((current[i], alpha))
        assert sorted(alphas) == [Fraction(122, 217)]*2 + [Fraction(129, 217)]*2
    assert layouts == 30
    positive_bound = Fraction(1, 8)
    supremum = max(positive_bound, max(alpha for _, alpha in distinct)/4)
    assert supremum == Fraction(129, 868)
    print(f"{layouts} relative ground-state layouts.")
    for level, alpha in sorted(distinct):
        print(f"Negative origin f={level}: alpha={alpha}, repeat supremum={alpha/4}.")
    print(f"All origins, all histories, all finite fields: repeat <= {supremum} ({float(supremum):.9f}).")


if __name__ == "__main__":
    main()
