# E1/E2 finite-reservoir control (unreviewed)
Source context: branch newtons-cathedral, docs/RESEARCH_STATE.md Q164–170, STATE.md blob 186b6f25aaa2dd7d52825ae9d4241f89e100fdab, PROGRAMME.md and 9 Dec OPEN_PROBLEMS. Native complex clock is not a probability generator. This control is explicitly NOT the NOV7 vertex. No target inserted.
Assume equal quartet multiplicities and 24 binary reservoir modes of unit energy, one hidden binary excitation of same energy, symmetric unit swap rates (time convention). On fixed total excitation E, reservoir count is E-h. Forward hazard E, inverse 25-E. dp/dt=E-25p, reservoir mean E-p, exact energy conserved. Microcanonical multiplicities C(24,E), C(24,E-1) give p=E/25 independently. Stationary directional event fractions both 1/2, residence times 1/E and 1/(25-E). Thus attraction within shells does not select a universal shell. Correlation Cov(h,R)=-p(1-p). E2 independent thermodynamic control: fixed carrier count and energy per carrier proportional to a^-s gives rho proportional to a^(-3-s), pressure/rho=s/3 from dU=-P dV. Constant density requires s=-3 or creation with energy budget; neither is selected by this control.
Executed scipy expm at t=2 for p0=0,0.5,1 and E=1,12,24: all final p respectively 0.04,0.48,0.96 within 4e-16. Reservoir means 0.96,11.52,23.04. E2 s=0,1,-3 gives w=0,1/3,-1.
Reproduce with Python:
```python
import numpy as np
from scipy.linalg import expm
from math import comb
for E in (1,12,24):
 Q=np.array([[-E,25-E],[E,E-25]],float)
 for p in (0,.5,1):
  y=expm(2*Q)@np.array([1-p,p])
  print(E,p,y[1],E-y[1])
 print(comb(24,E-1)/(comb(24,E)+comb(24,E-1)),1/E,1/(25-E))
for s in (0,1,-3): print(s,s/3)
```
Manager register candidate: E1 energy-shell selection; owner energy_exchange, checker Independent Audit; inputs NOV7 vertex, dispersion and reservoir Hamiltonian, clock measure; next test enumerate resonant transitions and connected energy shells, compare microcanonical occupation across shells; closure native energy budget selects shell or proves occupation independent of shell. E2 next derive volume derivative of native Hamiltonian. Private packages and latest sibling checkpoint not yet retrieved; no native rate claimed. Ten-minute active duration not established. RH untouched.