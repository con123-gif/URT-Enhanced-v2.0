#!/usr/bin/env python3
"""Farm smoke test: recompute the archived identity 15·Tr L⁺ = 137 on the dodecahedron (the icosahedron's dual)
in exact rational arithmetic and write it as JSON. It checks the farm pipeline only; it adds no research claim."""
import argparse
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

PHI = (1 + 5 ** 0.5) / 2


def icosahedron_faces():
    v = []
    for a, b in itertools.product((1, -1), repeat=2):
        v += [(0, a, b * PHI), (a, b * PHI, 0), (b * PHI, 0, a)]
    adj = {(i, j) for i in range(12) for j in range(12) if i < j and abs(math.dist(v[i], v[j]) - 2) < 1e-9}
    return [t for t in itertools.combinations(range(12), 3)
            if all((min(p), max(p)) in adj for p in itertools.combinations(t, 2))]


def trace_pinv_laplacian(n, edges):
    lap = [[Fraction(0)] * n for _ in range(n)]
    for i, j in edges:
        lap[i][j] -= 1; lap[j][i] -= 1; lap[i][i] += 1; lap[j][j] += 1
    m = [[lap[i][j] + Fraction(1, n) for j in range(n)] + [Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):  # Gauss-Jordan over Q: (L + J/n)^-1 = L+ + J/n for a connected graph
        piv = next(r for r in range(c, n) if m[r][c] != 0)
        m[c], m[piv] = m[piv], m[c]
        inv = 1 / m[c][c]
        m[c] = [x * inv for x in m[c]]
        for r in range(n):
            if r != c and m[r][c] != 0:
                f = m[r][c]
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return sum(m[i][n + i] for i in range(n)) - 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    faces = icosahedron_faces()
    edges = [(i, j) for i, j in itertools.combinations(range(len(faces)), 2) if len(set(faces[i]) & set(faces[j])) == 2]
    assert (len(faces), len(edges)) == (20, 30), (len(faces), len(edges))
    tr = trace_pinv_laplacian(20, edges)
    assert 15 * tr == 137, tr
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps({"graph": "dodecahedron", "V": 20, "E": 30, "trace_L_pinv": str(tr),
                                       "15_trace": str(15 * tr)}) + "\n")
    print(f"dodecahedron: Tr L+ = {tr}, 15 Tr L+ = {15 * tr}")


if __name__ == "__main__":
    main()
