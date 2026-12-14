#!/usr/bin/env python3
"""Gauge-dual energy detector; explicit Maxwell and radiation extensions."""
import sys,hashlib,itertools
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag,eigh,null_space
from scipy.integrate import quad
from math import pi,sqrt
p=Path(sys.argv[1]); raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
prefix=raw.decode().split('# For any 50-component complex vertex scalar')[0]
prefix='\n'.join(l for l in prefix.splitlines() if not l.startswith(('Delta=','eta=')))
g={};exec(compile(prefix,str(p),'exec'),g)
geom,names=g['geom'],g['names']; r,theta,N=g['r'],g['theta'],g['N']
B=block_diag(*[geom[n]['b2'] for n in names]); B1=block_diag(*[geom[n]['b1'] for n in names]); Lf=B.T@B
Vidx=np.concatenate([np.arange(geom[n]['offset'],geom[n]['offset']+geom[n]['V']) for n in names])
Fidx=np.concatenate([np.arange(geom[n]['offset']+geom[n]['V']+geom[n]['E'],geom[n]['offset']+geom[n]['V']+geom[n]['E']+geom[n]['F']) for n in names])
Lv=B1@B1.T; Kv=Lv+g['Cbridge'][np.ix_(Vidx,Vidx)]; Kf=Lf+g['Cbridge'][np.ix_(Fidx,Fidx)]
Q=block_diag(*[np.eye(geom[n]['V'])-np.outer(geom[n]['h0'],geom[n]['h0']) for n in names])
Qf=block_diag(*[np.eye(geom[n]['F'])-np.outer(geom[n]['hf'],geom[n]['hf']) for n in names])
assert np.linalg.matrix_rank(B)==45 and np.linalg.matrix_rank(B1)==45
assert np.max(abs(B1@B))==0
unit=lambda x:x/np.linalg.norm(x,axis=1)[:,None]
dual=dict(zip(names,['tetrahedron','octahedron','cube','icosahedron','dodecahedron']))
vo=np.cumsum([0]+[geom[n]['V'] for n in names]); fo=np.cumsum([0]+[geom[n]['F'] for n in names]); frames=[]
for perm in itertools.permutations(range(3)):
 for sg in itertools.product((-1,1),repeat=3):
  R=np.eye(3)[list(perm)]*np.array(sg)[:,None]
  if round(np.linalg.det(R))!=1:continue
  P=np.zeros((50,50));good=True
  for i,n in enumerate(names):
   j=names.index(dual[n]);a=geom[n];b=geom[dual[n]]
   rays=unit(np.array([a['points'][f].mean(0) for f in a['faces']]))@R.T
   dots=rays@unit(b['points']).T; ix=dots.argmax(1)
   if len(set(ix))!=a['F'] or min(dots[np.arange(a['F']),ix])<1-1e-12:good=False;break
   P[vo[j]+ix,fo[i]+np.arange(a['F'])]=1
  if good:frames.append((R,P))
assert len(frames)==12
for R,P in frames:
 assert np.max(abs(P@Lf@P.T-Lv))==0
 assert np.max(abs(P@Kf@P.T-Kv))<1e-13
 assert np.max(abs(P@Qf@P.T-Q))<1e-13
R,P=sorted(frames,key=lambda t:tuple(t[0].ravel()))[0]
print('frame count, chosen',len(frames),R.astype(int).tolist())
W=null_space(np.eye(50)-Q); assert W.shape==(50,45)
Lplus=np.linalg.pinv(Lf,hermitian=True); T=B@P.T@W; Tplus=W.T@P@Lplus@B.T
assert np.max(abs(Tplus@T-np.eye(45)))<1e-13
Coul=B1.T@np.linalg.pinv(Lv,hermitian=True)
rng=np.random.default_rng(724)
x=rng.normal(size=45);p0=rng.normal(size=45);rho=Q@rng.normal(size=50)
A=-T@np.linalg.solve(T.T@T,p0);E=T@x+Coul@rho
print('rank B,B1; symplectic, Gauss, orthogonality residuals',np.linalg.matrix_rank(B),np.linalg.matrix_rank(B1),np.max(abs(Tplus@T-np.eye(45))),np.max(abs(B1@E-rho)),abs((T@x)@(Coul@rho)))
S=W.T@Q@rng.normal(size=50)
Epr=.5*(E@E+np.linalg.norm(B.T@A+P.T@W@S)**2)
Edu=.5*(x@(T.T@T)@x+np.linalg.norm(p0-S)**2+rho@np.linalg.pinv(Lv,hermitian=True)@rho)
assert abs(Epr-Edu)<1e-11
print('canonical shifted energies',Epr,Edu)
l,U=eigh(W.T@Kv@W); U=W@U
l0=np.linalg.eigvalsh(W.T@Lv@W)
assert l.min()>0 and np.max(abs(U@U.T-Q))<1e-12
print('dual bare and bridged spectral range',l0.min(),l0.max(),l.min(),l.max())
C,Pl,P3,P5=g['C'],g['Plinear'],g['P3'],g['P5']; Eg=g['Eglobal']
zD=Eg[:,0];zQ=Eg[:,3];v=zD+zQ;vneg=-zD+zQ
h=lambda v:(C@Pl@v)**2
h3,h5=P3@h(v),P5@h(v); h3n,h5n=P3@h(vneg),P5@h(vneg)
print('native parity norms, reversal errors',np.linalg.norm(h3),np.linalg.norm(h5),np.linalg.norm(h3+h3n),np.linalg.norm(h5-h5n))
if min(np.linalg.norm(h3),np.linalg.norm(h5))<1e-8:
 zQ=Eg[:,3:8]@np.ones(5)/sqrt(5);v=zD+zQ;vneg=-zD+zQ;h3,h5=P3@h(v),P5@h(v);h3n,h5n=P3@h(vneg),P5@h(vneg)
sface=np.zeros(50); sface[fo[-2]:fo[-1]]=2*np.real(h3*np.conj(h5))
sface2=np.zeros(50);sface2[fo[-2]:fo[-1]]=2*np.real(h3n*np.conj(h5n))
sigma=U.T@P@sface;sigman=U.T@P@sface2
assert np.linalg.norm(sigma)>1e-8 and np.linalg.norm(sigma+sigman)<1e-12
print('native neutral interference norm and sign residual',np.linalg.norm(sigma),np.linalg.norm(sigma+sigman))
def F(x):
 x=np.asarray(x,dtype=float); d=x-2*pi
 return 2*pi*pi*1j*np.exp(1j*d/2)*np.sinc(d/(2*pi))/(x+2*pi)
assert abs(F(2*pi)-1j*pi/2)<1e-12 and abs(F(0))<1e-15
for xx in [0,.01,1,2*pi,20,100]:
 ans=quad(lambda u:pi*np.sin(2*pi*u)*np.cos(xx*u),0,1,epsabs=1e-12)[0]+1j*quad(lambda u:pi*np.sin(2*pi*u)*np.sin(xx*u),0,1,epsabs=1e-12)[0]
 assert abs(F(xx)-ans)<1e-12
for label,sig in [('neutral_interference',sigma),('local_density',U.T@(v*v))]:
 ac=pi*pi/2*np.sum(sig**2/np.sqrt(l)); pin=4*pi**4/np.sqrt(5)*np.sum(sig**2/l**2)
 print(label,'norm2',sig@sig,'asymptotic coefficients',ac,pin)
 for a in [0,1]:
  for tt in [4,16,64,256,1024]:
   M=max(16384,32*tt); k=(np.arange(M)+.5)*pi/M
   w=(1+np.cos(k))/M; om=np.sqrt(l[:,None]*(a+2-2*np.cos(k)))
   En=.5*np.sum(sig**2*np.sum(abs(F(om*tt))**2*w,axis=1))
   print('pulse',label,a,tt,'E',f'{En:.14g}','scaled',f'{En*tt**(1 if a==0 else 4):.14g}')
from scipy.integrate import solve_ivp
M=128;k=np.arange(M)*pi/M; dk=np.sqrt(2/M)*np.cos(k/2);dk[0]=1/sqrt(M)
for a in [0,1]:
 lam=l[0];tt=12.;om2=lam*(a+2-2*np.cos(k));amp=1.
 def rhs(t,Y):
  x,p=Y.reshape(2,M);return np.r_[p-dk*amp*np.sin(pi*t/tt)**2,-om2*x]
 sol=solve_ivp(rhs,(0,tt),np.zeros(2*M),rtol=2e-10,atol=1e-12,method='DOP853');xx,pp=sol.y[:,-1].reshape(2,M)
 measured=.5*np.sum(pp**2+om2*xx**2);expected=.5*np.sum(dk**2*abs(F(np.sqrt(om2)*tt))**2)
 assert abs(measured-expected)<1e-10
 print('finite DCT pulse energy verification',a,measured,expected,measured-expected)
