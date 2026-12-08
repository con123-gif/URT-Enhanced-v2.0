"""Run: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/original_NOV7.py"""
import hashlib,sys
from pathlib import Path
import numpy as np
import sympy as sp
from scipy.linalg import eigh
from scipy.optimize import minimize
raw=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
assert sha=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s=raw.decode().split('# For any 50-component')[0]
s='\n'.join(x for x in s.splitlines() if not x.startswith(('Delta=','eta=')))
d={};exec(compile(s,'native_nov7.py','exec'),d)
N,r,theta=d['N'],d['r'],d['theta'];C=d['C']; B=C@d['Plinear']; Ps=[d['P3'],d['P5']]
ids=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in d['geom'].values()]);A=(d['D']@d['D']+d['Cbridge'])[np.ix_(ids,ids)]
w,U=eigh(A); assert abs(w[0])<1e-12 and abs(w[1]-2)<1e-12
V=U[:,1:]; A=V.T@A@V;B=B@V
k=2*np.pi*np.arange(N)/N;gap=2-2*np.cos(theta-k); gap2=2-2*np.cos(2*theta-k)
assert gap.argmin()==9 and gap2.argmin()==18
m2=2+r*r*gap[9];D=np.array([18,16])+r*r*gap2[18]; assert min(D-4*m2)>2
print('native blob',sha,'clock modes',gap.argmin(),gap2.argmin(),'lowest vertex squared frequency',m2,'history shifted stiffness',D-4*m2)
for g in d['geom'].values():
 print('local vertex charpoly',g['V'],sp.factor(sp.Matrix((g['b1']@g['b1'].T).astype(int)).charpoly().as_expr()))
sumrec=sum(1/(a+3) for a in [4,2,4,3-sp.sqrt(5),5-sp.sqrt(5)]);assert float(sumrec)<1
print('dipole bound sum',float(sumrec))
omega=np.exp(2j*np.pi/3);g=d['geom']['dodecahedron'];points=g['points'];v=np.zeros(50,complex);v[g['v_offset']:g['v_offset']+g['V']]=points[:,0]**2+omega*points[:,1]**2+omega**2*points[:,2]**2;v/=np.linalg.norm(v);v=V.T@v
L=np.diag(d['Aico'].sum(1))-d['Aico']; _,T=eigh(L);lo=T[:,1:4];hi=T[:,-3:]
def source(z):
 f=(B@z)**2;return lo.T@np.diag(C.T@f)@hi
def hidden(z):return np.array([P@(B@z)**2 for P in Ps])
for z in [v,v.conj()]:
 Y=source(z); f=(B@z)**2; t=(B@z).conj();face=np.linalg.norm(f-t*np.vdot(t,f)/np.vdot(t,t)); sv=np.linalg.svd(Y,compute_uv=False)
 assert np.linalg.norm(A@z-2*z)<1e-12 and np.linalg.norm(hidden(z))<1e-12 and face<1e-12 and np.ptp(sv)<1e-12 and sv.min()>0
 print('dark eigen residual',np.linalg.norm(A@z-2*z),'hidden',np.linalg.norm(hidden(z)),'face incidence residual',face,'source singulars',sv)
# Fixed-Q energy test on all 24 sites, arbitrary vertex/hidden configurations in invariant quotient.
# Gains are controls only. Proof works for any real gains. Q uses mean per clock site.
rng=np.random.default_rng(20261208);minexcess=np.inf
for gains in ([1.,0.],[1.,1.],[1.,2.]):
 for _ in range(64):
  z=(rng.normal(size=(N,49))+1j*rng.normal(size=(N,49)))*.1
  y=np.array([((rng.normal(size=(N,20))+1j*rng.normal(size=(N,20)))@P)*.1 for P in Ps]); h=np.array([(B@z.T).T**2@P for P in Ps])*np.array(gains)[:,None,None]
  vz=(rng.normal(size=z.shape)+1j*rng.normal(size=z.shape))*.1; vy=np.array([((rng.normal(size=(N,20))+1j*rng.normal(size=(N,20)))@P)*.1 for P in Ps])
  Q=(np.vdot(z,vz)+2*np.vdot(y,vy)).imag/N
  E=(np.vdot(vz,vz).real+np.vdot(vy,vy).real+np.vdot(z,z@A).real+sum(e*np.vdot(yy,yy).real for e,yy in zip([18,16],y))+r*r*np.linalg.norm(np.roll(z,-1,axis=0)-np.exp(1j*theta)*z)**2+r*r*np.linalg.norm(np.roll(y,-1,axis=1)-np.exp(2j*theta)*y)**2)/2-np.vdot(y,h).real+np.vdot(h,h).real/4
  excess=E/N-np.sqrt(m2)*abs(Q);minexcess=min(minexcess,excess);assert excess>=-1e-10
print('192 random energy-charge controls min excess',minexcess)
for Q in [.1,1.,10.]:
 z=v*np.sqrt(Q/np.sqrt(m2)); E=(m2*np.vdot(z,z).real+np.vdot(z,(A+r*r*gap[9]*np.eye(49))@z).real)/2
 assert abs(E-np.sqrt(m2)*Q)<1e-11
 print('exact branch Q',Q,'energy residual',E-np.sqrt(m2)*Q,'source singulars',np.linalg.svd(source(z),compute_uv=False))
# Alternative: minimize the fixed-Q energy on the real rotating-frame subspace.
# Q values are preparation controls, not predicted or fitted constants.
F=[eigh(P)[1][:,-4:] for P in Ps]; R=[f.T for f in F]; A0=A+r*r*gap[9]*np.eye(49)
for Q in [.01,.1,1.]:
 def fun(a):
  z=a[:49];y=a[49:].reshape(2,4); t=B@z;hs=np.array([M@(t*t) for M in R]); I=z@z+4*np.sum(y*y); mu=(Q/I)**2
  value=.5*z@A0@z+.5*np.sum(D[:,None]*y*y)-np.sum(y*hs)+.25*np.sum(hs*hs)+Q*Q/(2*I)
  dz=A0@z-mu*z+2*B.T@(t*sum(M.T@(h/2-b) for M,h,b in zip(R,hs,y)))
  dy=(D[:,None]-4*mu)*y-hs
  return value,np.r_[dz,dy.ravel()]
 best=None
 for _ in range(16):
  q=rng.normal(size=5);q/=np.linalg.norm(q);q=np.r_[q,np.zeros(52)]*np.sqrt(Q/np.sqrt(m2))
  opt=minimize(fun,q,jac=True,method='BFGS',options={'gtol':1e-10,'maxiter':1000});
  if best is None or opt.fun<best.fun:best=opt
 z=best.x[:49];y=best.x[49:].reshape(2,4);mu=(Q/(z@z+4*np.sum(y*y)))**2;t=B@z;hs=[P@(t*t) for P in Ps];cs=.25-.5/(D-4*mu);Him=A0-mu*np.eye(49)
 for c,P,h in zip(cs,Ps,hs):
  Him+=8*c*(B.T@(t[:,None]*P*t[None,:])@B)-4*c*(B.T@(h[:,None]*B))
 ev=np.linalg.eigvalsh(Him);Y=source(z);sv=np.linalg.svd(Y,compute_uv=False);lam,vec=np.linalg.eigh(Y@Y.T);proj=np.einsum('ij,kj->jik',vec,vec);pres=np.max(abs(proj.sum(0)-np.eye(3)))
 step=1e-5; Z=np.eye(57)*step; Hr=np.column_stack([(fun(best.x+u)[1]-fun(best.x-u)[1])/(2*step) for u in Z]); er=np.linalg.eigvalsh((Hr+Hr.T)/2); assert np.linalg.norm(best.jac)<1e-7 and min(np.diff(lam))>0 and best.fun>=np.sqrt(m2)*Q-1e-10
 print('real Hess min',er[:3],'imag Schur first three',ev[:3],'omega squared',mu)
 # Nonuniform Fourier sectors: fixed-Q rank-one correction is only in k=0.
 I=z@z+4*np.sum(y*y); a=np.r_[z,4*y.ravel()]; Hr0=(Hr+Hr.T)/2-4*mu/I*np.outer(a,a)
 Hii=A0-mu*np.eye(49); X=[]
 for M,P,h,b in zip(R,Ps,hs,y):
  Hii+=2*(B.T@(t[:,None]*P*t[None,:])@B)-B.T@((h-2*M.T@b)[:,None]*B)
  X.append(-2*B.T@(t[:,None]*M.T))
 X=np.concatenate(X,axis=1); Dy=np.diag(np.repeat(D-4*mu,4)); Hi=np.block([[Hii,X],[X.T,Dy]])
 assert np.max(abs(Hii-X@np.linalg.solve(Dy,X.T)-Him))<1e-7
 modes=[]
 for j in range(1,N):
  kp=np.array([gap[(9+j)%N],gap2[(18+j)%N]]);km=np.array([gap[(9-j)%N],gap2[(18-j)%N]]);base=np.array([gap[9],gap2[18]])
  av=r*r*np.repeat((kp+km)/2-base,[49,8]); dif=r*r*np.repeat((kp-km)/2,[49,8]); G=np.diag(av);J=1j*np.diag(dif)
  Hk=np.block([[Hr0+G,J],[-J,Hi+G]]);modes.append(np.linalg.eigvalsh(Hk)[0])
 print('nonuniform min',min(modes),'sector',np.argmin(modes)+1,'imag full min',np.linalg.eigvalsh(Hi)[:2])
 print('real branch Q',Q,'excess',best.fun-np.sqrt(m2)*Q,'gradient',np.linalg.norm(best.jac),'imag Schur min',ev[0],'source singulars',sv,'residue completeness',pres)
print('PASS')
