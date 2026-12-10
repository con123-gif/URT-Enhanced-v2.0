# Upward quantum Cathedral — 2026-12-10
Research direction: Cornelius Lytollis.

## Hypothesis
Begin with unorganized energy (information describes its configurations), not a pre-existing spatial lattice. URT is hypothesized to organize coherent one-dimensional quantum relationships into closed two-dimensional circuits, then three-dimensional Platonic structures. Each successive dimension through eight is hypothesized to have its own vibrational lattice. A hidden sector mediates transitions. Matter is hypothesized to be energy confined in higher-dimensional crystalline vibrational states, with rest energy appearing above three spatial dimensions. Energy and information are not physically identical quantities; the proposed identification is interpretive. No claim of established physical theory.

## Exact regular closure
For regular p-gons with q faces per vertex, convexity requires 1/p+1/q>1/2, p,q integers >=3. For p>=6 the inequality is impossible; for p=3, q=3,4,5; p=4, q=3; p=5, q=3. These are precisely the five convex regular polyhedra. From pF=2E, qV=2E and Euler V-E+F=2, E=2/(2/p+2/q-1). The (V,E,F) triples are (4,6,4), (6,12,8), (12,30,20), (8,12,6), (20,30,12). Totals 50,90,50. Equality gives the three Euclidean regular tilings (3,6),(4,4),(6,3). The closure rule is conditional on regularity, convexity and spherical topology; it does not derive those assumptions from quantum dynamics.

## Quantum candidate and exact confinement
Fibonacci fusion tau*tau=1+tau implies positive quantum dimension phi=(1+sqrt(5))/2. Adjacent vacuum projectors satisfy P_i P_(i+1) P_i=phi^(-2) P_i, so simultaneous perfect satisfaction is impossible. Fusion rule is an assumption, not yet derived from chaos.
For unsigned incidence B, alternating amplitudes on an even cycle obey B psi=0. The line graph adjacency B^T B-2I has eigenvalue -2 on these states. This establishes interference localization, not relativistic mass. Separate Platonic graph kernel dimensions are 2,5,6,10,18 (tetrahedron,cube,octahedron,dodecahedron,icosahedron); total 41, not the original eight-dimensional hidden sector. Do not identify them without a derivation.
For a higher-dimensional massless relativistic dispersion, projection onto three spatial momenta yields m_eff^2 c^2=sum_{j>3} p_j^2. This is conditional on the assumed dispersion and does not prove that all matter arises above 3D.

## Reproducible closure test (Python 3)
```python
from fractions import Fraction as Q
pairs=[]
for p in range(3,7):
    for q in range(3,7):
        k=Q(1,p)+Q(1,q)-Q(1,2)
        if k>0:
            E=1/k
            pairs.append((p,q,2*E/q,E,2*E/p))
assert len(pairs)==5
assert tuple(sum(row[i] for row in pairs) for i in (2,3,4))==(50,90,50)
print(pairs)
```
The finite search is exhaustive because either integer >=6 makes strict inequality impossible.

## Next research gates
Derive the organizing law from unstructured quantum energy, derive regular closure rather than assume it, construct interlevel operators and prove confinement onset above 3D, then derive dispersion and observable ratios without measured inputs. Test competing geometries and lower-dimensional localization as counterexamples to the proposed threshold. Constructive QFT methods are a research lead, not a transferred proof. Preserve earlier Cathedral and RH archives. No fitted coefficients in the closure calculation; physical uniqueness, energy scale, and dynamics remain open.
