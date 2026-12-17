# J1 exchange vacuum threshold — conditional test
Source: Dec 8 hidden exchange package final_two/REPORT.md; repository STATE.md blob 186b6f25aaa2dd7d52825ae9d4241f89e100fdab; docs/RESEARCH_STATE.md, PROGRAMME.md, initial OPEN_PROBLEMS and registry inspected in part.
Native energies 3,5 and history 0,10,16,18. Exchange pair 3+18=5+16=21. Extend the Hamiltonian by -g times the off-diagonal partial isometry and adjoint on this resonant pair only (not the identity outside it). The full 512-dimensional tensor carrier decomposes into 16 identical 2x2 exchange blocks and unaffected states. Ground energy min(3,21-|g|). For |g|<18 the ground subspace is P3 tensor history ground, p5=0. For |g|>18 it is the equal-weight exchange eigenstate subspace, p5=1/2. At equality arbitrary ground mixtures give [0,1/2]. Thus even a coherent energy-conserving exchange vacuum does not select a small nonzero population; thermal alternative has odds exp(-2 beta), beta unselected. Exchange expectation is not gauge response. No clock inertia or gauge identification established. No target inputs.
Reproduce with Python/numpy:
```python
import numpy as np
for g in [0,1,2,3,21,22]:
 H=np.diag([3.,5.,21.,21.]); H[2,3]=H[3,2]=-g
 P=np.diag([0.,1.,0.,1.]); J=np.zeros((4,4)); J[2,3]=J[3,2]=1
 e,u=np.linalg.eigh(H); v=u[:,0]
 print(g,e[0],v@P@v,v@J@v)
for beta in [0,.5,1,2]:
 p=1/(1+np.exp(2*beta)); print(beta,p,p*(1-p))
```
Executed outputs (g,E0,p5,J): (0,3,0,0), (1,3,0,0), (2,3,0,0), (3,3,0,0), (21,0,.5,1), (22,-1,.5,1). Thermal p5: .5,.268941421370,.119202922022,.0179862099621; variances .25,.196611933241,.104993585404,.0176627062133.
Reduced representative spectrum only; omitted degeneracies and spectator gaps, no claim of physical gap. Manager register candidate J1: owner proof integration, checker independent audit; input native nonresonant coupling and kinetic form; next test full joint ground projector with off-resonant blocks, closure independently fixed normalized occupation and response. Latest handoff not recovered; remaining packages not inspected; ten-minute target not met, elapsed not measured. RH untouched.