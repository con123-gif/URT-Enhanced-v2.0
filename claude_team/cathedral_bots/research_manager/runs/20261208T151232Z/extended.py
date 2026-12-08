"""Expanded all-portal-active branch control; python extended.py nov7.py.
Imports independently reconstructed native matrices from certificate.py.
Same clock mode, two spatial momenta for vertices and three for histories;
all portal-active vertex branches at both signs of p; no additional fitting.
"""
import certificate as c
import numpy as np
from scipy.integrate import solve_ivp
A=np.column_stack(c.B); dim=A.shape[1]; Q=np.column_stack(c.Q); k=c.k
assert c.m==c.h
# P3,P5 basis combined, three parent spatial modes in order +2p,0,-2p
w=np.repeat(c.x[:,c.m], [b.shape[1] for b in c.B]); E=np.hypot(w,c.p); W=np.r_[E,E,*[np.hypot(np.repeat(c.ys[:,k],4),u*c.p) for u in (2,0,-2)]]; nv=2*dim; size=len(W); q=np.r_[np.ones(nv),2*np.ones(24)]; mom=np.r_[np.full(dim,c.p),np.full(dim,-c.p),np.repeat([2*c.p,0,-2*c.p],8)]; fac=1/np.sqrt(c.N)

def src(z):
 x=A@z[:dim]; y=A@z[dim:]; return (fac*np.array([Q.T@(x*x),2*Q.T@(x*y),Q.T@(y*y)])).ravel()
def rhs(t,v):
 u,vel=v[:size],v[size:]; z=u[:nv]; h=src(z); Y=(u[nv:]-h/2).reshape(3,8); x=A@z[:dim]; y=A@z[dim:]; V=Y@Q.T
 f=2*fac*np.r_[A.T@(x.conj()*V[0]+y.conj()*V[1]), A.T@(x.conj()*V[1]+y.conj()*V[2])];return np.r_[vel,-W*W*u+np.r_[f,h]]
def inv(v):
 u,vel=v[:size],v[size:];h=src(u[:nv]);return np.array([.5*(np.vdot(vel,vel).real+np.vdot(W*u,W*u).real)-np.vdot(u[nv:],h).real+.25*np.vdot(h,h).real,np.vdot(q*u,vel).imag,np.vdot(mom*u,vel).imag])
idx=np.r_[sum(b.shape[1] for b in c.B[:c.i])+c.ii,dim+sum(b.shape[1] for b in c.B[:c.j])+c.jj]; omitted=np.ones(nv,bool);omitted[np.r_[np.arange(sum(b.shape[1] for b in c.B[:c.i]),sum(b.shape[1] for b in c.B[:c.i+1])),dim+np.arange(sum(b.shape[1] for b in c.B[:c.j]),sum(b.shape[1] for b in c.B[:c.j+1]))]]=False
for amp in [.2,.1]:
 u=np.zeros(size,complex);u[idx]=amp/np.sqrt(W[idx]); v=np.r_[u,-1j*W*u]; start=inv(v);g=np.linalg.norm(c.C[4:8,c.ii,c.da+c.jj])*2/np.sqrt(W[idx[0]]*W[idx[1]]*c.M); end=8/(amp*g);ts=np.linspace(0,end,1501);sol=solve_ivp(rhs,(0,end),v,t_eval=ts,method='DOP853',rtol=2e-9,atol=amp*4e-11);assert sol.success
 err=np.max(abs(np.array([inv(t) for t in sol.y.T])-start),axis=0)/start[0];assert max(err)<2e-5
 ee=.5*(abs(sol.y[size:])**2+W[:,None]**2*abs(sol.y[:size])**2)/start[0];hh=ee[nv:].reshape(3,8,-1);p3=hh[:,:4].sum(axis=(0,1));p5=hh[:,4:].sum(axis=(0,1));j=np.argmax(p3);print('expanded amp',amp,'vertex dims',nv,'P3max',p3[j],'P5max',max(p5),'P5atP3max',p5[j],'omitted-branch max energy',max(ee[:nv][omitted].sum(axis=0)),'err',err,flush=True)
print('ALL EXPANDED ASSERTIONS PASSED')
# Enumerate all same/opposite-beam pair sum/difference detunings, including unused branches.
E0=np.hypot(c.x[:,c.m],c.p)
for ss in range(2):
 for pm in [0,2]:
  om=np.hypot(c.ys[ss,k],pm*c.p);gap=E0[:,None]+E0[None,:]-om;ij=np.unravel_index(abs(gap).argmin(),gap.shape);print('detuning sector pm',ss,pm,'closest pair',tuple(map(int,ij)),float(gap[ij]),'near zero pairs',np.argwhere(abs(gap)<1e-9).tolist(),'difference minimum',float(np.min(abs(E0[:,None]-E0[None,:]-om))))
