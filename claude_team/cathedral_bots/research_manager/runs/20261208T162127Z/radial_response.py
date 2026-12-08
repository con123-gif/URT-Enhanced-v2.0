"""Independent auxiliary-Haar one-mode susceptibility via perturbed transfer.
Run: OPENBLAS_NUM_THREADS=1 python radial_response.py
Dimensionless x=rR, no target constants. Conditional quantization.
"""
import numpy as np
from scipy.special import ive
from scipy.linalg import eigh,solve
from numpy.polynomial.legendre import leggauss
# Midpoint radial Nyström; exact angle expectation through Fourier/Bessel sum.
# Source h couples to cos(m theta) in the *joint* Haar factor.
# Dimensionless gaussian kernel is independent of r.
for n in (200,400,800):
 dx=16/n;x=(np.arange(n)+.5)*dx;v=x*x;I=ive(0,v);z=x[:,None]*x[None,:];C=np.exp(-.5*(x[:,None]-x[None,:])**2)*ive(0,z)*np.sqrt(x[:,None]*x[None,:])*dx
 W=np.sqrt(I);T=W[:,None]*C*W[None,:];l,U=eigh(T,subset_by_index=[n-2,n-1]);lam=l[-1];g=U[:,-1];g*=np.sign(g.sum());gap=-np.log(l[-2]/lam)
 print('n,lambda,gap,dimensionless norm2',n,lam,gap,np.dot(g*g,v))
 for m in (1,24):
  f=ive(m,v)/I;f2=.5*(1+ive(2*m,v)/I);mean=np.dot(g*g,f);b=g*(f-mean);A=np.eye(n)-T/lam+np.outer(g,g);q=solve(A,b,assume_a='pos');chi=np.dot(g*g,f2)-mean**2+2*np.dot(b,q-b);lag=np.dot(b,T@b)/lam
  def loglam(h):
   # e^(h cos mtheta) Fourier expansion, converges rapidly for |h|<=.01.
   Mh=I*ive(0,h)*np.exp(abs(h))
   for j in range(1,9):Mh+=2*ive(j*m,v)*ive(j,h)*np.exp(abs(h))
   w=np.sqrt(Mh);return np.log(eigh(w[:,None]*C*w[None,:],eigvals_only=True,subset_by_index=[n-1,n-1])[0])
  eps=.002;fd=(loglam(eps)-2*np.log(lam)+loglam(-eps))/eps**2
  print('m,mean,lag1,chi,finite-source second derivative',m,mean,lag,chi,fd);assert abs(fd-chi)<2e-6
 assert np.linalg.norm(T@g-lam*g)<1e-12
print('PASS')
