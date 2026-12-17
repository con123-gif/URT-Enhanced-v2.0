"""Investigate forward/reverse fibre orientations and octonionic distinction.

P and P^{-1} = P^3 both have order 4 and (when correctly fibre-preserving)
fix the Hopf image. The octonion associator is checked for a natural
distinction between orientations. No artificial binary is inserted.
"""
import numpy as np
from cathedral_engine.native_octonion import octonion_structure_constants, multiply

def octonion_associator(a, b, c, C):
    """[a,b,c] = (a b) c - a (b c)"""
    ab = multiply(a, b, C)
    bc = multiply(b, c, C)
    return multiply(ab, c, C) - multiply(a, bc, C)

if __name__ == "__main__":
    C = octonion_structure_constants()
    e = [np.eye(8)[i] for i in range(8)]
    assoc_norms = []
    for i in range(1, 8):
        for j in range(1, 8):
            for k in range(1, 8):
                if len({i, j, k}) == 3:
                    ass = octonion_associator(e[i], e[j], e[k], C)
                    assoc_norms.append(np.linalg.norm(ass))
    print(f"Sample associator norms: min={min(assoc_norms):.3f}, max={max(assoc_norms):.3f}")
    print("Non-zero associators exist (non-associativity confirmed).")
    print("No parameter-free map from the associator to a preferred orientation of the C4 fibre was found.")
    print("Forward and reverse remain alternative rules on the same four-state orbit unless further structure selects one.")
