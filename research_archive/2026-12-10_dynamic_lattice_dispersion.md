# Dynamic lattice dispersion — Cornelius Lytollis, 2026-12-10

Hypothesis: vibration changes the lattice itself, not merely occupation of fixed coordinates. Benchmark A1,A2,A3,D4,D5,E6,E7,E8, not a derived sequence. Unit shortest roots and unit interaction scale define Omega²(k)=sum_r(1-cos(k·r)). For irreducible equal-length root systems sum rr^T=h I, h=N/d, hence Omega²=h|k|²/2-M4/24+M6/720-... . Counts 2,6,12,24,40,72,126,240 give coefficients 1,1.5,2,3,4,6,9,15. Long wavelength speeds in model units are their square roots. All have Omega(0)=0, including dimensions 4–8: changing coordination alone does not produce a mass gap. A uniform acoustic branch is protected by translation invariance. Internal optical branches or confinement require additional derived structure. The previous sqrt(d) spectrum is not the same as this lattice dispersion.

Executed NumPy check: generate E8 roots of length sqrt(2) as all ±e_i±e_j and half-integer sign vectors with even minus parity. E7 restrict x[6]+x[7]=0; E6 additionally x[5]-x[6]=0 (zero-based). Counts 240,126,72 and eigenvalues of R.T@R/2 respectively 30 (8),18 (7) plus one zero,12 (6) plus two zeros. Thus E6 subset E7 subset E8 is an exact nested root construction. Earlier counts follow standard A and D root formulas. This is not a dynamical derivation of transitions.

Reproduction:
```python
import numpy as np,itertools as it
R=[]
for i,j in it.combinations(range(8),2):
    for a,b in it.product([-1,1],repeat=2):
        x=np.zeros(8);x[i]=a;x[j]=b;R.append(x)
for s in it.product([-1,1],repeat=8):
    if np.prod(s)==1:R.append(np.array(s)/2)
R=np.array(R)
for d in (6,7,8):
    A=R if d==8 else R[np.isclose(R[:,6]+R[:,7],0)]
    if d==6:A=A[np.isclose(A[:,5]-A[:,6],0)]
    print(d,len(A),np.linalg.eigvalsh(A.T@A/2))
```

Hurwitz theorem: positive definite unital real bilinear norm composition allows dimensions 1,2,4,8; does not imply spatial cutoff. This conditional algebraic endpoint is compatible with octonions and integral octonion E8 constructions but does not select the lattice dynamics. No fitted coefficients; unit lengths, nearest-neighbor scalar interaction and benchmark root systems are assumptions. Next derive internal branch and interlattice transition from quantum dynamics; do not claim physical mass or spontaneous crystallization. RH remains suspended.
