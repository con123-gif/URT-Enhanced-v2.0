"""Exact octonion multiplication structure constants.

The octonions have a standard basis e0=1, e1..e7 with multiplication rules
given by the Fano plane. Structure constants c_{ijk} such that
e_i * e_j = sum_k c_{ijk} e_k.
Provided as a 8x8x8 tensor (real).
No free parameters.
"""
import numpy as np

def octonion_structure_constants():
    """Return the 8×8×8 structure-constant tensor for octonion multiplication.
    Index 0 is the real unit.
    """
    C = np.zeros((8, 8, 8))
    # e0 * anything = anything
    for i in range(8):
        C[0, i, i] = 1.0
        C[i, 0, i] = 1.0
    # Imaginary units: standard Fano plane cycles
    # (1,2,3), (1,4,5), (1,7,6), (2,4,6), (2,5,7), (3,4,7), (3,6,5)
    cycles = [
        (1, 2, 3),
        (1, 4, 5),
        (1, 7, 6),
        (2, 4, 6),
        (2, 5, 7),
        (3, 4, 7),
        (3, 6, 5),
    ]
    for a, b, c in cycles:
        C[a, b, c] = 1.0
        C[b, c, a] = 1.0
        C[c, a, b] = 1.0
        C[b, a, c] = -1.0
        C[c, b, a] = -1.0
        C[a, c, b] = -1.0
    for i in range(1, 8):
        C[i, i, 0] = -1.0
    return C

def multiply(x, y, C):
    """Multiply two octonions given as 8-vectors."""
    return np.einsum("ijk,i,j->k", C, x, y)

if __name__ == "__main__":
    C = octonion_structure_constants()
    e1 = np.zeros(8); e1[1] = 1
    e2 = np.zeros(8); e2[2] = 1
    e3 = multiply(e1, e2, C)
    print("e1 * e2 =", np.round(e3, 5))
    print("||e1*e2|| =", np.linalg.norm(e3))
    print("Structure constants constructed. Non-associative algebra ready.")
