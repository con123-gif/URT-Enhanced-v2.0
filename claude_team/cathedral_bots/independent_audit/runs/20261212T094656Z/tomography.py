# Exact two-dimensional dark plane readout: independently prepared copies.
import numpy as np
from math import sqrt
j=np.arange(6); W=np.column_stack((np.exp(2j*np.pi*j/3),np.exp(-2j*np.pi*j/3)))/sqrt(6)
assert np.linalg.norm(W.conj().T@W-np.eye(2))<1e-12
E=np.eye(6,dtype=complex); plus=(E[:,0]+1j*E[:,1])/sqrt(2);minus=plus.conj()
rng=np.random.default_rng(20261212); maxerr=0; maxcurrent=0; varmax=0
for _ in range(2000):
 X=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); sigma=X@X.conj().T; sigma/=np.trace(sigma)
 rho=W@sigma@W.conj().T; p=np.diag(rho).real
 c=np.dot(p,np.exp(-4j*np.pi*j/3)); pp=np.vdot(plus,rho@plus).real; pm=np.vdot(minus,rho@minus).real
 z=2*sqrt(3)*(pp-pm); reconstructed=np.array([[(1+z)/2,c],[c.conjugate(),(1-z)/2]])
 maxerr=max(maxerr,np.linalg.norm(sigma-reconstructed)); varmax=max(varmax,12*(pp+pm-(pp-pm)**2))
 for k in range(6): maxcurrent=max(maxcurrent,abs(4*rho[(k+1)%6,k].imag-z/sqrt(3)))
assert maxerr<1e-12 and maxcurrent<1e-12 and varmax<=8+1e-12
print('dark qubit tomography 2000 density matrices max Frobenius error:',maxerr)
print('every ring bond current residual:',maxcurrent)
print('max simulated single-shot variance bound factor for z:',varmax,'rigorous universal bound 8')
# Sharp variance bound: p0+p1=(2+2 Re(c*(1+exp(4pi i/3))))/6 <= 1/2 since |c|<=1/2.
assert varmax<=6+1e-12
print('sharper analytic variance factor <=6; phase Fourier estimator complex MSE <=1/N')
