# J1 follow-on: exact larger-volume one-slab obstruction
This is the next calculation after the arbitrary-flux reflection theorem, not an obstruction to all larger-volume dynamics.

At L>=2 the native zero-phase temporal adjacency B connects x to x+delta, delta in {0,1}^3. Every row has 8 equal nonzero weights. For L=2 every row support is identical. For L>=3 supports of distinct rows are distinct: in each coordinate the two-element interval {x,x+1} uniquely determines x on the cyclic lattice (for L>=3), and its Cartesian product uniquely determines the triple.

Suppose any site relabeling between slices, including site phase changes, made B Hermitian PSD. Normalize nonzero edge magnitude to 1. Every diagonal entry must be positive (a zero diagonal of PSD forces its whole row zero), hence diagonal entries all 1. A nonzero offdiagonal then has modulus1. Its two Gram vectors of norm1 are proportional by equality in Cauchy-Schwarz, so their row supports must agree. Row supports stay distinct under row/column permutation or site phase changes. Since there are 8 nonzeros per row, contradiction. This holds even for arbitrary compact phase assignments on the original support, and arbitrary slice site permutations, not merely translations. Therefore the one-step cross kernel exp[t Re(X* B Y)] cannot be PSD: a PSD exponential bilinear kernel on full-support coordinate space requires a Hermitian PSD bilinear form (take the linear Gram coefficient by finite differences at zero). Positive onsite weighting does not change the necessity. This explains exactly why the L2 Gram argument does not automatically extend to L>=3.

For odd L the half-translation makes the untwisted adjacency Hermitian, but not PSD; in one dimension eigenvalues 2cos(2pi k m/L) with 2m+1=0 mod L have negative values. Tensor product gives negative values in 3D. Even L>=4 no cyclic shift makes the support Hermitian. The algebraic B*B is PSD, but one must distinguish this matrix from the two-step nonlinear integrated T*T. The latter is a genuine positive operator (earlier J work), requiring the reflected phase pattern; it does not yet furnish arbitrary-flux comparison for native non-reflected transfer. Next test a full screw reflection of both adjacent slices and explicit two-step phase comparison. Keep B1/C1 physical joined gauge/fermion transfer and clock inertia open.

Executable independent support and Fourier check (Python NumPy):
```python
from itertools import product
import numpy as np
for L in (2,3,4,5,6):
    x=list(product(range(L),repeat=3));idx={a:i for i,a in enumerate(x)}
    support=[frozenset(idx[tuple((a+b)%L for a,b in zip(i,d))] for d in product((0,1),repeat=3)) for i in x]
    assert all(len(a)==8 for a in support)
    print('L',L,'sites',len(x),'distinct row supports',len(set(support)),flush=True)
    if L==2: assert len(set(support))==1
    else: assert len(set(support))==len(x)
    for m in range(L):
        lam=np.exp(2j*np.pi*np.arange(L)*m/L)*(1+np.exp(2j*np.pi*np.arange(L)/L))
        if np.max(abs(lam.imag))<1e-10:
            prod3=np.array([a*b*c for a,b,c in product(lam.real,repeat=3)])
            print(' Hermitian shift',m,'min,max',prod3.min(),prod3.max(),'negative count',sum(prod3< -1e-10),flush=True)
            if L>2:assert prod3.min()<0
    lam=np.array([abs((1+np.exp(2j*np.pi*a/L))*(1+np.exp(2j*np.pi*b/L))*(1+np.exp(2j*np.pi*c/L)))**2 for a,b,c in x])
    print(' B*B min,max,zeros',lam.min(),lam.max(),sum(lam<1e-10),flush=True)
```
Captured stdout:
```
L 2 sites 8 distinct row supports 1
 Hermitian shift 0 min,max 0.0 8.0 negative count 0
 Hermitian shift 1 min,max -5.99903913064743e-32 8.0 negative count 0
 B*B min,max,zeros 3.3733787926233403e-96 64.0 7
L 3 sites 27 distinct row supports 27
 Hermitian shift 1 min,max -4.0 8.0 negative count 14
 B*B min,max,zeros 0.9999999999999973 64.0 0
L 4 sites 64 distinct row supports 64
 B*B min,max,zeros 3.3733787926233403e-96 64.0 37
L 5 sites 125 distinct row supports 125
 Hermitian shift 2 min,max -6.47213595499958 8.0 negative count 62
 B*B min,max,zeros 0.055728090000841134 64.0 0
L 6 sites 216 distinct row supports 216
 B*B min,max,zeros 3.3733787926233403e-96 64.0 91
```
Exact support proof independent of floating Fourier diagnostics. Run wall proxy from 01:57:38 to last executable test 02:10:19=761s, including retrieval, proof, publication; active research time and 80% fraction not separately metered, no idle padding. No physical breakthrough or independent manager review.
