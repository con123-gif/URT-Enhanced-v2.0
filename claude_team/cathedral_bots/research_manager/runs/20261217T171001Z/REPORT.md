# Independent baseline, 17 December 2026 17:10 UTC
Reconstructed five regular-solid vertex graphs from standard coordinates, nearest-neighbour adjacency. Counts 4,8,6,20,12. Spectra: tetra 0,4(3); cube 0,2(3),4(3),6; octa 0,4(3),6(2); dodeca 0,3-sqrt(5)(3),2(5),3(4),5(4),3+sqrt(5)(3); ico 0,5-sqrt(5)(3),6(5),5+sqrt(5)(3).
Alternative explicit extension: complete bipartite links between each pair of solid vertex sets. For each zero-sum internal mode eigenvalue shifts by 50-n_i; block constants have eigenvalues 0 and 50 (multiplicity 4). Minimum positive eigenvalue 33-sqrt(5)=30.76393202, trace 2020. Proof follows by applying cross-block all-ones matrices to zero-sum vectors. This is not native coupling, not ten-vibration/hidden-sector test, and not mass. It demonstrates why a positive gap alone cannot identify physical mass.
Replay Python:
```python
import numpy as np
from itertools import product
from scipy.spatial.distance import cdist
from scipy.linalg import block_diag
p=(1+np.sqrt(5))/2
cube=list(product([-1,1],repeat=3)); ico=[]; dod=cube.copy()
for a,b in product([-1,1],repeat=2):
 for k in range(3):
  ico.append(np.roll([0,a,b*p],k)); dod.append(np.roll([0,a/p,b*p],k))
solids=[np.array([v for v in cube if np.prod(v)==1]),np.array(cube),np.vstack([np.eye(3),-np.eye(3)]),np.array(dod),np.array(ico)]
Ls=[]
for v in solids:
 d=cdist(v,v); A=np.isclose(d,np.min(d[d>0])); L=np.diag(A.sum(1))-A; Ls.append(L); print(len(v),np.round(np.linalg.eigvalsh(L),8))
L=block_diag(*Ls); B=np.zeros_like(L); i=0
for v in solids:
 j=i+len(v); B[i:j,:i]=1; B[i:j,j:]=1; i=j
K=L+np.diag(B.sum(1))-B
print(np.linalg.eigvalsh(K)[:10],np.trace(K))
```
Source scope: Claude STATE.md blob 186b6f25aaa2dd7d52825ae9d4241f89e100fdab; programme board and December 9 manager report read. P1/P2 premise-blocked; P4 selection and P3 ordering remain open. Next proposed assignment: geometric transfer supply native intersolid incidence; proof integration supply kinetic metric and full hidden bridge; native computation diagonalize joined Hessian and test nonlinear energy retention; exact certification independently check nullspace and stability. Entropy worker absent from enabled roster of 14, all per-worker durations and commits unverified. Private packages and latest sibling reports not yet reconciled; ten-minute target not achieved, actual duration unavailable. No breakthrough. RH untouched.