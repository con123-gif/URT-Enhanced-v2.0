"""Native NOV7 parent-pump instability and depletion, conditional Lorentzian extension.
Usage: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/nov7.py
"""
import sys, pathlib, subprocess, numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eig, eigh, svdvals
src=pathlib.Path(sys.argv[1]); blob=subprocess.check_output(['git','hash-object',str(src)],text=True).strip(); assert blob=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'; print('NOV7 blob',blob)
s=src.read_text().split('def hidden_source')[0]; s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta='))); d={};exec(s,d)
N=d['N'];r=d['r'];theta=d['theta']; P=[d['P3'],d['P5']];Q=np.column_stack([eigh(x)[1][:,-4:] for x in P]); R=d['C']@d['Plinear']; idx=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in d['geom'].values()]); L=(d['D']@d['D']+d['Cbridge'])[np.ix_(idx,idx)]; l,U=eigh(L); groups=[]
for i in range(len(l)):
 if not groups or abs(l[i]-l[groups[-1][0]])>1e-8:groups.append([i])
 else:groups[-1].append(i)
# Keep entire nonzero portal eigenspaces, including zero individual columns.
groups=[g for g in groups if np.linalg.norm(R@U[:,g])>1e-9]; ls=np.array([l[g[0]] for g in groups]); B=np.column_stack([R@U[:,g] for g in groups]); sizes=[len(g) for g in groups]; cuts=np.r_[0,np.cumsum(sizes)]; dim=B.shape[1]; lam=np.repeat(ls,sizes); print('active branch stiffnesses',ls,'dimensions',sizes,'total',dim)
assert np.linalg.norm(R@R.T-B@B.T)<1e-10
fac=1/np.sqrt(N); m=np.arange(N); mass=lambda a,charge,th: np.sqrt(a+2*r*r*(1-np.cos(charge*th-2*np.pi*m/N)))
def candidates(sector,orientation,th):
 v=P[sector]@orientation;v/=np.linalg.norm(v);T=fac*B.T@(v[:,None]*B); k=int(np.argmin(mass([18,16][sector],2,th))); M=mass([18,16][sector],2,th)[k]; x=np.array([mass(a,1,th) for a in ls]); out=[]
 for i in range(len(ls)):
  for j in range(len(ls)):
   t=T[cuts[i]:cuts[i+1],cuts[j]:cuts[j+1]];sig=svdvals(t)[0]
   if sig<1e-12:continue
   for a in range(N):
    b=(k-a)%N
    if (i,a)>(j,b):continue
    u,w=x[i,a],x[j,b]
    if u+w>=M:continue
    e1=(M*M+u*u-w*w)/(2*M);e2=M-e1;p=np.sqrt(max(0,e1*e1-u*u));out.append((sig/np.sqrt(e1*e2),i,j,a,b,p))
 return sorted(out,reverse=True),T,k,M,v
# exact rotating-frame linearization on all active polarizations for a fixed pair of ring indices
I=np.eye(dim); O=np.zeros_like(I)
def linear(T,M,a,b,p,A,th):
 e1=np.hypot(np.sqrt(lam+2*r*r*(1-np.cos(th-2*np.pi*a/N))),p); e2=np.hypot(np.sqrt(lam+2*r*r*(1-np.cos(th-2*np.pi*b/N))),p)
 K=np.block([[np.diag(M*M/4-e1*e1),2*A*T],[2*A*T.T,np.diag(M*M/4-e2*e2)]]); G=np.diag(np.r_[np.full(dim,1j*M),np.full(dim,-1j*M)])
 Z=np.zeros((2*dim,2*dim)); F=np.block([[Z,np.eye(2*dim)],[K,G]]); vals,vecs=eig(F); i=vals.real.argmax();return vals[i],vecs[:,i],e1,e2
rng=np.random.default_rng(20261208); orientations=[np.eye(20)[0],np.eye(20)[1],rng.normal(size=20)]
for sector in (0,1):
 for j,ori in enumerate(orientations):
  cand,T,k,M,v=candidates(sector,ori,theta); assert cand; best=cand[0]; score,i,l,a,b,p=best; print('candidate sector orientation k M count score i j m n p',sector,j,k,M,len(cand),*best)
  for A in (.02,.01):
   val,*_=linear(T,M,a,b,p,A,theta);print('linear amp growth ratio',A,val.real,val.real/(A*score));assert abs(val.real/(A*score)-1)<.05
# Compare primitive phase to zero and winding-shifted controls before selecting nonlinear mode.
for th in (0.,theta,theta+np.pi/N,theta+2*np.pi/N):
 c,T,k,M,v=candidates(0,orientations[0],th); print('phase control',th,k,M,c[0]);
# Baseline P3 pump, deterministic first face orientation; exact closed Galerkin pair of clock/spatial momenta
c,T,k,M,v=candidates(0,orientations[0],theta); score,i,j,a,b,p=c[0];print('nonlinear branch',i,j,a,b,p)
# parent spatial momenta +2p,0,-2p; ring momenta 2a,a+b,2b
ks=[2*a%N,(a+b)%N,2*b%N]; W=np.r_[np.hypot(np.sqrt(lam+2*r*r*(1-np.cos(theta-2*np.pi*a/N))),p),np.hypot(np.sqrt(lam+2*r*r*(1-np.cos(theta-2*np.pi*b/N))),p),*[np.hypot(np.repeat([mass(mu,2,theta)[kk] for mu in (18,16)],4),pp*p) for kk,pp in zip(ks,(2,0,-2))]]; nv=2*dim; size=len(W); charges=np.r_[np.ones(nv),2*np.ones(24)];mom=np.r_[np.full(dim,p),np.full(dim,-p),np.repeat([2*p,0,-2*p],8)]
def source(z):
 x=B@z[:dim];y=B@z[dim:];return (fac*np.array([Q.T@(x*x),2*Q.T@(x*y),Q.T@(y*y)])).ravel()
def rhs(t,state):
 u,vel=state[:size],state[size:];z=u[:nv];h=source(z); V=(u[nv:]-h/2).reshape(3,8)@Q.T;x=B@z[:dim];y=B@z[dim:];f=2*fac*np.r_[B.T@(x.conj()*V[0]+y.conj()*V[1]),B.T@(x.conj()*V[1]+y.conj()*V[2])];return np.r_[vel,-W*W*u+np.r_[f,h]]
def inv(state):
 u,vel=state[:size],state[size:];h=source(u[:nv]);return np.array([.5*(np.vdot(vel,vel).real+np.vdot(W*u,W*u).real)-np.vdot(u[nv:],h).real+.25*np.vdot(h,h).real,np.vdot(charges*u,vel).imag,np.vdot(mom*u,vel).imag])
for A,seed,typ in [(.2,.001,'eigen'),(.1,.001,'eigen'),(.2,.001,'random'),(.2,.01,'random'),(.2,0,'zero')]:
 val,ev,e1,e2=linear(T,M,a,b,p,A,theta);u=np.zeros(size,complex);vel=np.zeros_like(u);u[nv+8:nv+12]=A*(Q[:,:4].T@v);vel[nv+8:nv+12]=-1j*M*u[nv+8:nv+12]
 if typ=='eigen':
  xx=ev[:2*dim];vv=ev[2*dim:];zz=np.r_[xx[:dim],xx[dim:].conj()];zv=np.r_[vv[:dim]-1j*M/2*xx[:dim],(vv[dim:]+1j*M/2*xx[dim:]).conj()];scale=A*seed/np.linalg.norm(zz);u[:nv]=scale*zz;vel[:nv]=scale*zv
 elif typ=='random':
  zz=rng.normal(size=nv)+1j*rng.normal(size=nv);u[:nv]=A*seed*zz/np.linalg.norm(zz);vel[:nv]=-1j*W[:nv]*u[:nv]
 start=inv(np.r_[u,vel]);end=13/val.real;ts=np.linspace(0,end,1801);sol=solve_ivp(rhs,(0,end),np.r_[u,vel],t_eval=ts,method='DOP853',rtol=2e-9,atol=2e-12);assert sol.success
 err=np.max(abs(np.array([inv(s) for s in sol.y.T])-start),axis=0)/start[0];assert max(err)<2e-5,err
 ee=.5*(abs(sol.y[size:])**2+W[:,None]**2*abs(sol.y[:size])**2)/start[0];vfrac=ee[:nv].sum(axis=0);hh=ee[nv:].reshape(3,8,-1);p5=hh[:,4:].sum(axis=(0,1));j=np.argmax(vfrac); print('nonlinear',A,seed,typ,'lambda',val.real,'peak daughter',vfrac[j],'peak P5',max(p5),'P5atpeak',p5[j],'time peak',ts[j],'invariant err',err,flush=True)
 if seed==0:assert max(vfrac)==0
 else:assert vfrac[j]>.1
print('ALL ASSERTIONS PASSED')
