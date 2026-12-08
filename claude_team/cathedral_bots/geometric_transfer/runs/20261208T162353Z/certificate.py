import numpy as np
import hashlib
from pathlib import Path
import sys
from scipy.linalg import null_space,eigh
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()=="7f21bb5e0dc44ab0ba6a7b84106e344f8c092348"
src=Path(sys.argv[1]).read_text(); ns={};exec('\n'.join(l for l in src.split('# All 4096 codewords')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
P3,P5,U,H=map(ns.get,['P3','P5','Uh','Hbits']); P=ns['Plinear']; R=ns['C']@P; pts=ns['points']; faces=ns['faces']; r=ns['r'];th=ns['theta']; N=ns['N'];
W=np.zeros((20,20));cen=np.array([pts[f].sum(axis=0) for f in faces])
for i in range(20):
 for j in range(i+1,20):
  common=set(faces[i])&set(faces[j])
  if len(common)==1: W[i,j]=np.sign(pts[next(iter(common))]@np.cross(cen[i],cen[j]));W[j,i]=-W[i,j]
J=W/np.sqrt(15); C2=(15*np.eye(64)-H)*(U@J@U.T); assert np.linalg.norm(C2@U-U@J/2)<1e-12
F3=eigh(P3)[1][:,-4:];F5=eigh(P5)[1][:,-4:]; F=np.column_stack([F3,F5]); O=F.T@(1j*J/2)@F
D=ns['D']; idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(D@D+ns['Cbridge'])[np.ix_(idx,idx)];
# remove common constant
k,V=eigh(K); V=V[:,1:]; K=np.diag(k[1:]); R=R@V
v=np.zeros(50,complex);g=ns['geom']['dodecahedron']; d=ns['unitrows'](g['points']); om=np.exp(2j*np.pi/3);v[g['v_offset']:g['v_offset']+g['V']]=d[:,0]**2+om*d[:,1]**2+om**2*d[:,2]**2; v=V.T@v;v/=np.linalg.norm(v)
print('ground',np.linalg.norm(K@v-2*v),np.linalg.norm(F.T@(R@v)**2))
c=lambda m,q:2*r*r*(1-np.cos(2*np.pi*m/N-q*th)); m=9;mu2=2+c(m,1)
for sign in [1,-1]:
 for a in [0.1,1,3]:
  z=a*(v if sign==1 else v.conj()); B=2*F.T@((R@z)[:,None]*R); print('B',sign,a,np.linalg.norm(B[:4]),np.linalg.norm(B[4:]))
  cov=np.zeros((8,8),complex); js=[]; p5=[]; gaps=[]
  for l in range(N):
   X=K+(c(m+l,1)-mu2)*np.eye(49); A=np.diag([18]*4+[16]*4)+(c(2*m+l,2)-4*mu2)*np.eye(8)
   M=np.block([[X+B.conj().T@B/2,-B.conj().T],[-B,A]])
   w,VV=eigh(M); keep=w>1e-8; assert w.min()>-1e-8
   vv=VV[-8:,keep]; Z=(vv/w[keep])@vv.conj().T; cov+=Z
   js.append(np.trace(O@Z).real/np.trace(Z).real);p5.append(np.trace(Z[4:,4:]).real/np.trace(Z).real);gaps.append(w[keep].min())
  print('cov',np.trace(O@cov).real/np.trace(cov).real,np.trace(cov[4:,4:]).real/np.trace(cov).real,'jrange',min(js),max(js),'gap',min(gaps))
from scipy.integrate import solve_ivp
mu=np.sqrt(mu2); Kc=K+c(m,1)*np.eye(49); Dc=np.diag([18]*4+[16]*4)+c(2*m,2)*np.eye(8); Q=mu

def valgrad(x):
 u=x[:57]+1j*x[57:]; z=u[:49]; y=u[49:]; t=R@z; h=F.T@(t*t); B=2*F.T@(t[:,None]*R); I=np.vdot(z,z).real+4*np.vdot(y,y).real; om=Q/I
 E=.5*np.vdot(z,Kc@z).real+.5*np.vdot(y,Dc@y).real-np.vdot(y,h).real+.25*np.vdot(h,h).real+Q*Q/(2*I)
 G=np.r_[Kc@z+B.conj().T@(.5*h-y)-om**2*z,Dc@y-h-4*om**2*y];return E,np.r_[G.real,G.imag]
rng=np.random.default_rng(19); G0=np.flatnonzero(abs(np.diag(K)-2)<1e-8)
for it in range(8):
 if it<4: z=(v if it%2==0 else v.conj())+.15*(rng.normal(size=49)+1j*rng.normal(size=49))/np.sqrt(49)
 else:
  z=np.zeros(49,complex);z[G0]=rng.normal(size=5)+1j*rng.normal(size=5);z/=np.linalg.norm(z)
 y=.02*(rng.normal(size=8)+1j*rng.normal(size=8)); u=np.r_[z,y]; x=np.r_[u.real,u.imag]
 E,G=valgrad(x); e=rng.normal(size=len(x));e/=np.linalg.norm(e); step=1e-5; assert abs((valgrad(x+step*e)[0]-valgrad(x-step*e)[0])/(2*step)-G@e)<1e-8
 sol=solve_ivp(lambda t,x:-valgrad(x)[1],(0,1000),x,rtol=1e-7,atol=1e-9,t_eval=np.linspace(0,1000,101)); energies=np.array([valgrad(s)[0] for s in sol.y.T]); uf=sol.y[:57,-1]+1j*sol.y[57:,-1];zz=uf[:49];yy=uf[49:]; overlaps=[abs(np.vdot(vv,zz))/np.linalg.norm(zz) for vv in (v,v.conj())]
 print('flow',it,sol.success,'excess',energies[-1]-mu*Q,'max increase',np.max(np.diff(energies)),'overlap',overlaps,'hidden',np.linalg.norm(yy),'grad',np.linalg.norm(valgrad(sol.y[:,-1])[1]),flush=True)
 # candidate full-ring constrained-energy Hessian: Fourier conjugate pairs
 hh=F.T@(R@zz)**2; BB=2*F.T@((R@zz)[:,None]*R); I=np.vdot(zz,zz).real+4*np.vdot(yy,yy).real; Omg=Q/I
 Cx=np.zeros((57,57),complex); Cx[:49,:49]=2*R.T@((F@(.5*hh-yy))[:,None]*R)
 def block(l):
  X=K+(c(m+l,1)-Omg**2)*np.eye(49); A=np.diag([18]*4+[16]*4)+(c(2*m+l,2)-4*Omg**2)*np.eye(8)
  return np.block([[X+BB.conj().T@BB/2,-BB.conj().T],[-BB,A]])
 def realform(A,C):return np.block([[(A+C).real, -(A-C).imag],[(A+C).imag,(A-C).real]])
 a0=np.r_[zz,4*yy]; w0=np.r_[a0.real,a0.imag]; L0=realform(block(0),Cx)+4*Omg**2/I*np.outer(w0,w0)
 step=1e-5; V0=np.eye(114); fd=np.column_stack([(valgrad(sol.y[:,-1]+step*d)[1]-valgrad(sol.y[:,-1]-step*d)[1])/(2*step) for d in V0]); assert np.linalg.norm(L0-fd)<1e-7
 e0=np.linalg.eigvalsh(L0); ep=[np.linalg.eigvalsh(np.block([[block(l),Cx],[Cx.conj(),block(-l).conj()]]))[0] for l in range(1,13)]
 n=np.vdot(yy,yy).real; j=np.vdot(yy,O@yy).real/n; p=np.vdot(yy[4:],yy[4:]).real/n
 print('candidate',it,'j',j,'p5',p,'H0 min3',e0[:3],'sideband min',min(ep),'fd',np.linalg.norm(L0-fd),flush=True)
 if it>=4:
  from scipy.optimize import root
  base=sol.y[:,-1]; tang=np.r_[-base[57:],base[:57]]; tang/=np.linalg.norm(tang)
  rt=root(lambda x:valgrad(x)[1]+tang*(tang@(x-base)),base,tol=1e-11); residual=np.linalg.norm(valgrad(rt.x)[1]); assert residual<1e-10
  u=rt.x[:57]+1j*rt.x[57:]; zf,yf=u[:49],u[49:]; norm=np.vdot(yf,yf).real; p=np.vdot(yf[4:],yf[4:]).real/norm; j=np.vdot(yf,O@yf).real/norm
  Y=U@F@yf; leak=np.linalg.norm(Y-U@U.T@Y); assert leak<1e-12
  print('refined',it,'residual',residual,'hidden',np.sqrt(norm),'p5',p,'j',j,'leakage',leak,'conditional collision reverse/forward',p/(1-p),flush=True)
  if it==5:
   # Local basin control from independent perturbations around refined candidate.
   for trial in range(3):
    x0=rt.x+.01*rng.normal(size=114)/np.sqrt(114)
    s=solve_ivp(lambda t,x:-valgrad(x)[1],(0,500),x0,rtol=2e-8,atol=1e-10)
    uf=s.y[:57,-1]+1j*s.y[57:,-1]; ov=abs(np.vdot(u,uf))/np.linalg.norm(u)/np.linalg.norm(uf); assert ov>1-1e-8
    print('bright basin replay',trial,'overlap',ov,'energy error',valgrad(s.y[:,-1])[0]-valgrad(rt.x)[0],flush=True)
print('ALL ASSERTIONS PASSED')
