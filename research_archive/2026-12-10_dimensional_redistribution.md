# Dimensional redistribution — Cornelius Lytollis, 2026-12-10

For real amplitudes u in R^d, E=sum u_i²>0 and M=sum u_i⁴, Cauchy–Schwarz gives M>=E²/d, equality iff all squared amplitudes equal. Participation dimension E²/M. The projected negative gradient of M on the norm sphere is du_i/dt=-4(u_i³-u_i M/E). Exactly dE/dt=0 and dM/dt=-16(sum u_i⁶-M²/E)<=0. With all coordinates initially nonzero, squared amplitudes obey dx_i/dt=8x_i(M/E-x_i); log(x_i/x_j)'=-8(x_i-x_j). Signs and support are invariant. The minimum positive x_i is nondecreasing since M/E>=min x_i. Hence limit points are interior on the initial support and stationarity forces equal magnitudes. For support size k the limit is E/k per active coordinate, not necessarily d. Exact zero coordinates cannot activate. Thus this is a redistribution law, not spontaneous creation of dimensions. The choice of fourth moment, basis, and dissipative gradient dynamics is an assumption, not a consequence of unitary quantum mechanics.

Hadamard R4=1/2 [[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]] sends (2,0,0,0) to (1,1,1,1). R4 tensor I2 sends (2,2,0,0,0,0,0,0) to eight ones. These are exact orthogonal maps, not unique dynamical selections. Clifford generators satisfy D(u)^2=E I; therefore 2D1 and D4 have identical squared spectra, as do 2D2 and D8, after embedding. This does not imply spatial dimensional change. Resonances sqrt(a)+sqrt(b)=sqrt(c) with 1<=a<=b<=c<=8 are (1,1,4),(2,2,8). No physical coupling or mass threshold follows. Larger d reduces the minimum M, so the proposed action does not select an eight-dimensional endpoint.

## Executed numerical test
Python 3, NumPy/SciPy:
```python
import numpy as np
from scipy.integrate import solve_ivp
for d in (4,8,16):
    u=np.arange(1,d+1,dtype=float)
    u*=np.sqrt(d)/np.linalg.norm(u)
    def f(t,x):
        return -4*(x**3-x*np.sum(x**4)/np.sum(x*x))
    r=solve_ivp(f,(0,20),u,rtol=1e-10,atol=1e-12)
    x=r.y[:,-1]
    print(d,np.sum(x*x),np.sum(x**4),np.sum(x*x)**2/np.sum(x**4),np.max(abs(x-1)))
```
Results: d=4,8,16 participation 3.9999999999999996,8,16. Maximum deviation from uniform unit amplitudes 1.212e-10,3.108e-11,7.854e-11 respectively. Numerical tolerances and initial states are test choices, not fitted physics. No RH work undertaken. Existing archives preserved.
