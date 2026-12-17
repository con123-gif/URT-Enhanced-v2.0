# N1/N2 checkpoint 2026-12-17 14:28:25 UTC
Source: private 8 Dec original_action_selective_transfer archive OCT28_ACTION.md sections 2–4; hidden_exchange_and_native_charge archive final_two/wilson_charge.py and Q161 source. Repository STATE, RESEARCH_STATE, PROGRAMME, registry and initial assignments fetched. Latest manager/sibling checkpoints and remaining archives not retrieved in this run.
Exact obstruction for OCT28 candidate: edge a appears only quadratically, with no coupling to phi,b,y. On the declared quotient and finite Euclidean regulator the normalized measure factorizes, so every mixed connected cumulant between a and any history/vertex observable vanishes. Integrating history yields quartic coefficients 1/4-1/[2(18+s)] and Delta² times 1/4-1/[2(16+s)], s=p²; neither affects edge covariance. For conserved transverse test j the connected covariance is j^T(sI+d2 d2^T)^-1 j. This is not an electric current correlator: the candidate lacks charged matter coupled to a. No dynamical screening in this particular action, not a claim about the full Q125 join.
Replay of archived Q161 Wilson probe reached n20,k=.1: epsilon 693.2843396943358, inverse charge 8712.067953730304, conservation 3.6212717747031976e-17, Ward residual 1.0422857810843262e-05, min eigenvalue .8660639090574085. Process timed out at 200 seconds before n24. Uses archived Delta and charge-square multiplicity 16, not a first-principles charge prediction.
Executable independent check (python, numpy):
```python
from fractions import Fraction as F
for s in [0,1,4,16,64]:
 print(s,F(1,4)-F(1,2*(18+s)),F(1,4)-F(1,2*(16+s)))
import numpy as np
from itertools import combinations
edges=list(combinations(range(4),2)); faces=list(combinations(range(4),3))
B=np.zeros((6,4))
for j,f in enumerate(faces):
 for i in range(3): B[edges.index(f[:i]+f[i+1:]),j]=(-1)**i
L=B@B.T
print(np.linalg.eigvalsh(L))
j=B[:,0]/np.linalg.norm(B[:,0])
for s in [1,4,16]: print(s,j@np.linalg.solve(s*np.eye(6)+L,j))
```
Outputs: 0 2/9 7/32; 1 17/76 15/68; 4 5/22 9/40; 16 4/17 15/64; 64 10/41 39/160. Spectrum 0×3,4×3; covariance .2,.125,.05. Tetrahedron is an exact component test, not replacement geometry.
Next manager register: N1 owner spectral normalization, checker independent audit; require stable gauge saddle and normalized joined measure from gauge pole/proof integration. Compute E[S'']-Cov(S',S') on physical quotient, check Ward and finite-volume convergence; distinguish external source covariance from inverse dynamical kernel. N2 remains open, no physical scale. No RH work. Ten-minute target not met; replay timeout 200s, total active duration not measured. No breakthrough.