import certificate as C
import numpy as np
from scipy.special import iv
from scipy.fft import fftn
# Independent integration of gauge phase convolution, not Bessel product implementation.
a=C.Model(1,2,12,18,np.sqrt(C.g2[0]),C.c)
q=np.arange(48)*2*np.pi/48; u,v=np.meshgrid(q,q,indexing='ij'); z=np.arange(a.G)*2*np.pi/a.G
out=np.empty((a.G,)*3)
for i,A in enumerate(z):
 for j,P in enumerate(z):
  for k,Q in enumerate(z):
   out[i,j,k]=np.mean(iv(0,np.cos((A+u-v)/2))/iv(0,.5)**2*np.exp(C.c*a.a[0]**2*(np.cos(u)+np.cos(v))+C.c*a.h[0]**2*(np.cos(P-2*u)+np.cos(Q-2*v))))
ft=fftn(out)/out.size; actual=ft[a.idx].ravel(); expected=a.root(a.root(np.ones(a.dim)));err=np.max(np.abs(actual-expected));print('direct Haar kernel max error',err,flush=True);assert err<1e-12
for name,mu,g,ct in [('P3',18,np.sqrt(C.g2[0]),C.c),('P5',16,np.sqrt(C.g2[1]),C.c),('P3_static',18,np.sqrt(C.g2[0]),0),('P3_decoupled',18,0,C.c)]:
 for R,L,G in [(4,2,12),(5,1,12),(4,2,16)]:
  a=C.Model(R,L,G,mu,g,ct);print(name,R,L,G,a.dim,a.run(),flush=True)
