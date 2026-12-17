# B1 source audit, 2026-12-17 16:19 UTC
Source: Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py lines 20–106 in the 8 December hidden exchange/native charge package; Q125_NATIVE_WEDGE_CHARGED_COUPLING.py; team STATE.md P1.2 obstruction. Q161 explicitly factorizes 888 mass eigenvalues and charge multiplicities (6,18,18) for absolute charges (1,2/3,1/3). Thus 196 is the mass-axis nullity, not the number of charged tensor entries. Under that declared factorization there are 8232 charged zero-mass entries and squared-charge trace 3136. These are not physical Fock counts. Conditional global neutrality does not remove neutral pairs; with independent conjugate fermionic modes there are 6,569,136 opposite-charge two-particle pairs across the zero-mass axis. Local compact Abelian Gauss law on connected v61 graph permits neutral pairs with tree electric flux: incidence image is the zero-sum integer lattice (in units of minimum charge), proven by subtree sums. Cycle rank 481. This does not establish that the original determinant has this canonical Hilbert realization or that its zero mass parameters are gapless physical excitations (Q161 Wilson E² is strictly positive). No division by 64, no target inputs. 
Reproduce Python 3:
```python
from fractions import Fraction as F
from itertools import product
c={F(1):6,F(2,3):18,F(1,3):18}
print(196*sum(c.values()),196*sum(n*q*q for q,n in c.items()))
print(sum((196*n//2)**2 for n in c.values()))
s=list(product(range(6),range(2),range(2),range(2))); idx={v:i for i,v in enumerate(s)}
p={i:idx[tuple(x-1 if k==next(j for j,y in enumerate(v) if y) else x for k,x in enumerate(v))] for i,v in enumerate(s) if i}
for a in range(48):
 for b in range(48):
  r=[int(i==a)-int(i==b) for i in range(48)]; t=r.copy(); d=[0]*48
  for i in reversed(range(1,48)):
   f=t[i]; t[p[i]]+=f; d[i]+=f; d[p[i]]-=f
  assert d==r and t[0]==0
print(48**2,528-48+1)
```
Executed outputs: 8232, 3136, 6569136, 2304, 481. Tree uses nearest coordinate steps included in v61. Alternative route: global neutral pair counting. Manager gap: B1 owner Source Interactions, checker Exact Certification; require canonical transfer and electric energy from joint action, test dressed pair energies and current matrix elements, closure criterion physical projector and normalized response with no deleted states. B2 remains open. Latest manager handoff and remaining archives not retrieved; no independent certification; run shorter than ten-minute target, exact active duration unavailable. RH untouched.