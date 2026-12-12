"""Conditional full temporal geometry+history action: holonomy selection tests."""
import replay as r
import numpy as np
from scipy.optimize import minimize_scalar
N=r.N;R=r.R;t=np.arange(N);k=np.arange(N)
u=np.cos(np.arange(190)*np.sqrt(2))+1j*np.sin(np.arange(190)*np.sqrt(3));u/=np.linalg.norm(u)
v=np.sin(np.arange(190)*np.sqrt(5))+1j*np.cos(np.arange(190)*np.sqrt(7));v-=u*np.vdot(u,v);v/=np.linalg.norm(v)
for frac in [0.,.25,.5,.75,1.]:
 z=np.sqrt(1-frac)*u[None,:]+np.sqrt(frac)*np.exp(2j*np.pi*t/N)[:,None]*v[None,:]
 f=(z[:,r.verts]@r.X.T)**2;h=[f@P.T for P in r.P];power=[np.sum(abs(np.fft.fft(a,axis=0,norm='ortho'))**2,axis=1) for a in h];zp=np.sum(abs(np.fft.fft(z,axis=0,norm='ortho'))**2,axis=1)
 def calc(psi):
  a=(psi-2*np.pi*k)/N;E=R*np.dot(zp,1-np.cos(a));J=R/N*np.dot(zp,np.sin(a));H=R/N**2*np.dot(zp,np.cos(a));b=(2*psi-2*np.pi*k)/N
  for d,p in zip([18,16],power):
   den=d+R*(2-2*np.cos(b));dp=4*R*np.sin(b)/N;dd=8*R*np.cos(b)/N**2
   E+=np.dot(p,.25-.5/den);J+=.5*np.dot(p,dp/den**2);H+=.5*np.dot(p,dd/den**2-2*dp**2/den**3)
  for d,mul in [(10,12),(16,30),(18,20)]:
   q=np.exp(-N*np.arccosh(1+d/(2*R)));den=1+q*q-2*q*np.cos(2*psi);dp=4*q*np.sin(2*psi);dd=8*q*np.cos(2*psi);E+=mul*np.log1p(q*q-2*q*np.cos(2*psi));J+=mul*dp/den;H+=mul*(dd/den-(dp/den)**2)
  return E,J,H
 grid=np.linspace(-N*np.pi,N*np.pi,4801);e=np.array([calc(x)[0] for x in grid]);i=e.argmin();m=minimize_scalar(lambda x:calc(x)[0],bounds=(grid[i]-.05,grid[i]+.05),method='bounded',options={'xatol':1e-13});psi=m.x
 print('fraction winding1',frac,'psi',psi,'mod 2pi',psi%(2*np.pi),'E J H',calc(psi),'source powers',[p.sum() for p in power]);assert abs(calc(psi)[1])<2e-8
 if frac in [0.,1.]:assert abs(np.exp(1j*psi)-1)<1e-6
 else:assert abs(np.exp(1j*psi)-1)>.5
