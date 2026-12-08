"""NOV7 conditional rotating-frame small oscillations, no frozen rail inputs.
OPENBLAS_NUM_THREADS=1 python manager_certificate.py PATH_TO_NOV7
"""
import numpy as np, scipy.linalg as la, sys, subprocess
from scipy.integrate import solve_ivp
from pathlib import Path
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s=p.read_text().split('# For any 50-component')[0];d={};exec('\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta='))),d)
K=d['D']@d['D']+d['Cbridge']; ids=[i for g in d['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=K[np.ix_(ids,ids)]; U=la.null_space(np.ones((1,50)));K=U.T@K@U;R=d['C']@d['Plinear']@U
P3,P5=d['P3'],d['P5'];B=np.column_stack([la.eigh(P)[1][:,-4:] for P in (P3,P5)]); assert np.linalg.norm(B.T@B-np.eye(8))<1e-12
# Construct diagonal chiral ray directly on the dodecahedron, independently of Groebner implementation.
g=d['geom']['dodecahedron']; pts=g['points'];w=np.exp(2j*np.pi/3); a=np.zeros(50,complex);a[g['v_offset']:g['v_offset']+g['V']]=pts[:,0]**2+w*pts[:,1]**2+w**2*pts[:,2]**2;a/=la.norm(a);v=U.T@a
assert la.norm(K@v-2*v)<1e-10 and la.norm(B.T@(R@v)**2)<1e-10
N,r,theta=d['N'],d['r'],d['theta']; c=lambda q,k:2*r*r*(1-np.cos(q*theta-2*np.pi*k/N)); k0=int(np.argmin([c(1,k) for k in range(N)]));m=np.sqrt(2+c(1,k0));print('native m,k,ray portal residual',m,k0,la.norm(B.T@(R@v)**2)); print('K minimum',la.eigvalsh(K)[:6]);
# Independently compute actual source singulars using icosahedron vertex adjacency.
L=d['ico']['b1']@d['ico']['b1'].T; l,F=la.eigh(L); lo=F[:,1:4];hi=F[:,-3:];x=d['Plinear']@a;Y=lo.T@np.diag(d['C'].T@(d['C']@x)**2)@hi;sv=la.svdvals(Y);print('native source singulars',sv);assert np.max(abs(sv-3*np.sqrt(5)/47))<1e-12
Dq=np.diag([1.]*49+[2.]*8); eye=np.eye(49); masses=np.array([18.]*4+[16.]*4); n=57

def block(Q,k,vv=v,gains=(1.,1.)):
 z=np.sqrt(Q/m)*vv; J=2*np.repeat(gains,4)[:,None]*(B.T*(R@z)[None,:])@R
 Lz=K+(c(1,(k+k0)%N)-m*m)*eye
 A=np.diag(masses+c(2,(k+2*k0)%N)-4*m*m)
 H=np.block([[Lz+J.conj().T@J/2,-J.conj().T],[-J,A]])
 assert la.norm(H-H.conj().T)<1e-11
 return H,J,A

def spectrum(H):
 ev,V=la.eigh(H);assert ev.min()>-1e-10
 S=(V*np.sqrt(np.maximum(ev,0)))@V.conj().T
 M=np.block([[-2*m*Dq,S],[S,np.zeros_like(S)]])
 t,W=la.eigh(M); res=0.; out=[]
 for j,nu in enumerate(t):
  # zero auxiliary modes at singular H not necessarily physical; only nonzero modes here
  if abs(nu)<1e-7:continue
  u=W[:n,j]; u=u/la.norm(u);res=max(res,la.norm((H-nu**2*np.eye(n)-2*m*nu*Dq)@u));out.append((nu,u))
 assert res<1e-9
 return ev,out,res
# Static isotropic vertex-force response, exact Schur complement, with gauge ray removed at k=0.
# Norm-squared output of each hidden quartet per unit isotropic force; not occupation.
for Q in [.01,.1,1.,10.]:
 mins=[]; sums=np.zeros(2); rs=[]; conjdiff=0.; soft=[]
 for k in range(N):
  H,J,A=block(Q,k);ev,sp,res=spectrum(H);rs.append(res)
  mins.append(min(abs(t) for t,u in sp))
  H2,_,_=block(Q,k,v.conj());conjdiff=max(conjdiff,np.max(abs(la.eigvalsh(H)-la.eigvalsh(H2))))
  Z=H[:49,:49]-J.conj().T@la.solve(A,J); inv=la.pinvh(Z,rtol=1e-10); T=la.solve(A,J@inv)
  sums+=np.array([la.norm(T[:4])**2,la.norm(T[4:])**2]);
  if k==0:
   assert sum(ev<1e-9)==1;soft=[float(t) for t,u in sp if 1e-7<t<.1]
  else:assert ev.min()>0
 print('Q',Q,'min nonzero frequency',min(mins),'k',np.argmin(mins),'k0 soft',soft,'static sums',sums,'P5 static fraction',sums[1]/sum(sums),'conjugate stiffness diff',conjdiff,'max eigen residual',max(rs))
# Cross-check rotating equation with direct time integration for a nonzero eigenmode and Schur complement identity.
H,J,A=block(1.,1); ev,sp,_=spectrum(H);nu,u=min(sp,key=lambda t:abs(t[0]));
q0=np.r_[u,1j*nu*u]; f=lambda t,y:np.r_[y[n:],-H@y[:n]-2j*m*Dq@y[n:]]
t=2*np.pi/abs(nu);sol=solve_ivp(f,[0,t],q0,rtol=2e-10,atol=2e-12,method='DOP853');err=la.norm(sol.y[:,-1]-q0);print('direct mode propagation',nu,'error',err);assert err<1e-6
rng=np.random.default_rng(611);errs=[]
for k in [1,4,9,12,23]:
 H,J,A=block(1.,k);f=rng.normal(size=49)+1j*rng.normal(size=49);direct=la.solve(H,np.r_[f,np.zeros(8)]);Z=H[:49,:49]-J.conj().T@la.solve(A,J); z=la.solve(Z,f);y=la.solve(A,J@z);errs.append(la.norm(direct-np.r_[z,y])/la.norm(direct))
print('direct static inverse comparison max',max(errs));assert max(errs)<1e-9
# Gain variation is a control, not fit. Compute static response at k=0 and 1 across arbitrary declared gains.
for g in [(1,1),(1,2),(2,1)]:
 vals=[]
 for k in [0,1]:
  H,J,A=block(1,k,gains=g);Z=H[:49,:49]-J.conj().T@la.solve(A,J);T=la.solve(A,J@la.pinvh(Z,rtol=1e-10));vals.append((la.norm(T[:4])**2,la.norm(T[4:])**2))
 print('gain control',g,vals)
print('PASS')
