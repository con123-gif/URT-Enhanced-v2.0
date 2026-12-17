# G2 conditional kick obstruction, 2026-12-17 13:24 UTC
Source: STATE.md blob 186b6f25aaa2dd7d52825ae9d4241f89e100fdab; docs/RESEARCH_STATE.md H64; Dec 8 curvature-hidden bridge and native exchange reports. Native X=L-4 on hidden space, J=W/sqrt(15), X²=I, J²=-I, XJ=-JX. Conditional unit-duration kicks U_s=exp(sJ)exp(-iX), not derived chronology. Two-dimensional factor determinant 1, trace 2 cos(1)^2, eigenphases ±acos(cos(1)^2), fourfold. No attractive state because unitary. Inverse return amplitude is conjugate, not spatial exit reversal. Equal orientation mixture is unital; common commutant M4 tensor I2 because quotient exp(2J) has distinct eigenvalues and exp(-iX) mixes them. No unique asymmetric attractor. Pair flips are commuting six-bit translations, including scalar signed coefficients, not state-dependent signs. Reference Kribs 2003 doi:10.1017/S0013091501000980. No Delta or measurements. Next: geometric transfer owner, Independent Audit checker, recover actual clock/source action and test nonunital reduced channel with independently specified bath. Clock coupling and spatial routing remain open. Latest manager handoff not recovered. Nine packages materialized, three reports inspected in detail. Below ten-minute target; exact elapsed not measured.
Reproduction (Python numpy scipy):
```python
import numpy as np
from itertools import combinations,product
from scipy.linalg import expm
phi=(1+np.sqrt(5))/2
v=np.array([np.roll([0,a,b*phi],k) for a,b in product([-1,1],repeat=2) for k in range(3)])
F=[f for f in combinations(range(12),3) if all(np.isclose(np.linalg.norm(v[i]-v[j]),2) for i,j in combinations(f,2))]
C=np.array([v[list(f)].sum(0) for f in F]); A=np.array([[len(set(f)&set(g))==2 for g in F] for f in F],int)
W=np.zeros((20,20))
for i,j in combinations(range(20),2):
 if len(set(F[i])&set(F[j]))==1:
  k=next(iter(set(F[i])&set(F[j]))); W[i,j]=np.sign(v[k]@np.cross(C[i],C[j])); W[j,i]=-W[i,j]
P=-W@W/15; J=W/np.sqrt(15); X=(3*np.eye(20)-A-4*np.eye(20))@P
assert np.allclose(P@P,P) and np.allclose(J@J,-P) and np.allclose(X@J+J@X,0)
flips=[np.eye(64)[np.arange(64)^(1<<i)^(1<<j)] for i,j in combinations(range(6),2)]
H=sum(np.eye(64)-f for f in flips)
print(np.unique(np.round(np.linalg.eigvalsh(H),8),return_counts=True))
print(max(np.max(abs(f@g-g@f)) for f in flips for g in flips))
pplus=(P+1j*J)/2
rng=np.random.default_rng(1712); Y=P@rng.normal(size=(20,1024)); Y/=np.linalg.norm(Y,axis=0)
for sign in [-1,1]:
 U=expm(sign*J)@expm(-1j*X)
 print(np.sort(np.angle(np.linalg.eigvals(U))))
 for n in [1,6,12,24]:
  Z=np.linalg.matrix_power(U,n)@Y
  p=np.sum(abs(pplus@Z)**2,axis=0)
  ret=np.sum(Y.conj()*Z,axis=0)
  rev=np.sum(Y.conj()*(np.linalg.matrix_power(U.conj().T,n)@Y),axis=0)
  print(sign,n,p.min(),p.max(),p.mean(),min(abs(ret)**2),max(abs(ret)**2),max(abs(abs(ret)**2-abs(rev)**2)))
U=[expm(s*J)@expm(-1j*X) for s in [-1,1]]
for initial in [Y[:,0],Y[:,1]]:
 rho=np.outer(initial,initial.conj())
 for n in range(100):rho=sum(u@rho@u.conj().T for u in U)/2
 print(np.trace(pplus@rho).real,np.trace(rho@rho).real,np.linalg.norm(rho-P/8))
```
Executed outputs: history 0(2),10(12),16(30),18(20); max commutator 0. Eigenphases ±1.27455578 each fourfold, 12 complement zeros. Random chirality min/max/mean:
-1 1 .06652481156 .93616824436 .50630674081
-1 6 .08616238536 .92234844523 .50472026051
-1 12 .18607178121 .81585139650 .49253152003
-1 24 .03559864122 .98768053507 .49008008505
+1 1 .06652481156 .93616824436 .50630674081
+1 6 .07201238570 .92517243178 .50728035260
+1 12 .17548381052 .82819459599 .50419266812
+1 24 .01223601165 .97662114716 .50863165534
Maximum inverse-return probability difference 1.23e-15. Mixed orientation final chirality .5000000000016817 and .5000000000009568, purity .35364353894027023 and .3070997340582183, distance from uniform .4781668526155618 and .42673145426394454. No physical gate closed; simulation only.
