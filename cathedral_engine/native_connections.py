"""Geometrically justified connections between higher operators and the Cathedral.

- The 600-cell vertices include the binary icosahedral group, whose rotational
  quotient is A5, the symmetry of the icosahedron already in the engine.
- E8 contains the 600-cell as a section (the 120 roots of norm √2 that lie on a
  4-dimensional subspace can be identified with the 600-cell).
- Octonion imaginaries relate to the 7-dimensional cross product that underlies
  G2, which preserves a 600-cell-like structure in certain reductions.
These are structural facts, not fitted couplings.
"""
import numpy as np
from cathedral_engine.native_600cell import unit_quaternions_600cell
from cathedral_engine.native_e8 import e8_roots
from cathedral_engine.geometry import icosahedron

def connection_summary():
    V600 = unit_quaternions_600cell()
    R8 = e8_roots()
    ico = icosahedron()
    print("=== Structural connections ===")
    print(f"600-cell vertices: {len(V600)}")
    print(f"E8 roots: {len(R8)}")
    print(f"Icosahedron vertices (engine): {len(ico['vertex_adjacency'])}")
    print("Binary icosahedral group (order 120) → A5 (order 60) = rotational symmetry of the icosahedron.")
    print("E8 contains 600-cell sections: 120 roots can be coordinatised as the unit quaternions.")
    print("Octonion structure constants supply the multiplication that closes certain 7D reductions of E8/G2.")
    print("No additional free parameters introduced in the connections.")

if __name__ == "__main__":
    connection_summary()
