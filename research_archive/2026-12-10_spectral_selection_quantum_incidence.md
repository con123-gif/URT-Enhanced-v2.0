# Spectral selection and quantum incidence — Cornelius Lytollis, 2026-12-10

For a simple closed polyhedral surface with simple dual graph, H=QQ†+Q†Q, Q²=0, gives Tr H=8E and Tr H²=2 sum_v d_v²+2 sum_f p_f²+8E. Thus Tr H²=8E²(1/V+1/F)+8E+2V Var(d)+2F Var(p). At fixed counts regularity saturates the lower bound when feasible. On convex regular spherical polyhedra this yields the five Platonic types; combinatorial regularity alone does not prove geometric regularity or select topology. Duality preserves the action. Exact values Tr H², Tr(H²-H): tetrahedron 192,144; cube and octahedron 432,336; dodecahedron and icosahedron 1200,960; closed seven-node wheel 456,360.

Continuous action S=Tr(H²-H)+||Q²||² with H=(Q+Q†)² has lower bound -dim/4, achieved by direct sums of two-state nilpotent blocks with entry 1/sqrt(2). Thus integer incidence does not follow from unrestricted minimization. Also Tr H=8E applies to unit cellular incidence, not arbitrary Q.

## Quantum incidence construction
Assume n fermionic modes with canonical anticommutation relations. In occupation basis |i1,...,ik>, Q=sum_i a_i acts by deleting each occupied index with alternating sign. On the exterior algebra this is exactly the augmented simplex boundary, with entries 0,+1,-1 and Q²=0. For any downward-closed simplicial family K, restriction to its span preserves Q²=0 and integer incidence. For ordinary unaugmented chains omit the map from singleton to vacuum. On full augmented exterior algebra {Q,Q†}=nI, so the Hodge spectrum is completely flat: no selection of a subcomplex follows. The construction assumes fermionic algebra and a mode basis; it does not derive either from chaos. Polygonal cells require a separate cellular extension or triangulation, which changes the spectral action.

## Topology and scale obstruction
For a closed orientable triangulated torus with uniform degree 6, the variance penalty vanishes, just as for a regular spherical triangulation. The spectral variance term cannot select spherical topology. Across sizes the unnormalized action favors small complexes; for the empty Q it is zero, whereas all listed unit-incidence Platonic actions are positive. A dynamical topology/size selection law is missing. Bott periodicity does not impose a maximum dimension of eight.

## Reproducible checks
Python:
```
from fractions import Fraction
for V,E,F,q,p in [(4,6,4,3,3),(8,12,6,3,4),(6,12,8,4,3),(20,30,12,3,5),(12,30,20,5,3)]:
    t=2*V*q*q+2*F*p*p+8*E
    assert V-E+F==2
    print(V,t,t-8*E)
```
No fitted coefficients in these conditional results. Do not claim complete physical URT or spontaneous crystallization. Preserve earlier archives.
