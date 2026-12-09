"""Deterministic upper on the bright Gaussian compression using 1D Fourier/Hölder.
Run python holder.py nov7.py. Floating quadrature, conservative upper via monotone Riemann sums.
"""
import sys
from pathlib import Path
# Reuse only native setup, not random experiment.
exec(Path(__file__).with_name('charge1_bound.py').read_text().split('N=2**20')[0])
from scipy.integrate import quad
# For q_i = z^T A_i z, with proper complex Gaussian z and any unit vector v,
# E[|v*z|² exp(-k |q_i|²)] <= E exp(-k |q_i|²) = int_0^inf exp(-s) prod(1+4ks sigma_j²)^(-1/2) ds.
# Holder with weights 1/8 under either Gaussian probability or |v*z|²-weighted probability.
# For arbitrary joint collection the same Fourier argument yields E[zz* w] <= E[w] I.
def calc(singular,k):
 f=lambda x:np.prod((1+4*k*x*singular**2)**(-.5))
 val=quad(lambda x:np.exp(-x)*f(x),0,np.inf,epsabs=1e-12)[0]
 # conservative upper via exact exponential measure of bins times left endpoint of decreasing f.
 edges=np.arange(0,40.0001,.002);fu=np.prod((1+4*k*edges[:-1,None]*singular[None,:]**2)**(-.5),axis=1)
 ub=np.dot(np.exp(-edges[:-1])-np.exp(-edges[1:]),fu)+np.exp(-edges[-1]);assert ub>=val-1e-13
 return val,ub
frames=[eigh(p)[1][:,-4:] for p in P]; rng=np.random.default_rng(811);best=(1,None)
for trial in range(33):
 vals=[];ubs=[]
 for j,(E,ds) in enumerate(zip(frames,d)):
  if trial: E=E@np.linalg.qr(rng.normal(size=(4,4)))[0]
  for vec in E.T:
   A=B.T@np.diag(vec)@B;singular=abs(eigh(A,eigvals_only=True));v,ub=calc(singular,8/(4*(1+ds)));vals.append(v);ubs.append(ub)
 product=np.prod(ubs)**(1/8)
 if product<best[0]:best=(product,(trial,vals,ubs))
print('best Holder upper',best,'charge1 upper',F*(k+(a-k)*eta*best[0]))
# Direct Fourier covariance identity tested on complex linear combination via explicit Takagi-free real block integration.
for _ in range(64):
 mats=[B.T@np.diag(vec)@B/np.sqrt(4*(1+ds)) for E,ds in zip(frames,d) for vec in E.T];z=rng.normal(size=8)+1j*rng.normal(size=8);D=sum(w*A for w,A in zip(z,mats));X=D.real;Y=D.imag;H=np.block([[X,-Y],[-Y,-X]]);cov=np.linalg.inv(np.eye(16)-1j*H);Q=cov[:8,:8]+cov[8:,8:]+1j*(cov[8:,:8]-cov[:8,8:]);Q/=2
 expected=np.linalg.inv(np.eye(8)+D.conj().T@D); assert np.max(abs(Q-expected))<1e-10
print('64 joint Fourier covariance identities verified')
