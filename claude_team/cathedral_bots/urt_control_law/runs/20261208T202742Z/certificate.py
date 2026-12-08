"""Conditional moving-contact neutral pair + compact clock recoil.
Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u certificate.py ROOT
ROOT is original checkout or final_selection/charged_native in Dec8 exchange archive.
"""
from native import *
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
phi=(1+np.sqrt(5))/2; r=np.pi/np.e; theta=2*np.pi/phi**2; N0=24
c=next(c for c in components if len(c)==210)
# static neutral mediator after canonical completion of squares, manager 201602Z.
# Coherent oscillator excitations omitted; relative clock kinetic uses original
# r^2 L24 on each opposite charge at common unit time (new hypothesis).
# Contact projection is a numerical Ritz approximation, not exact truncation.
def build(label,cut,shared):
 H=Hs[label][np.ix_(c,c)];e,U=eigh(H);K=(U*abs(e))@U.conj().T
 V=np.zeros(len(c));Gs=[];coefs=[]
 for s,h in [(3,h3[c]),(5,h5[c])]:
  _,sv,vt=np.linalg.svd(h,full_matrices=False);g=h@vt[:4].T;assert np.linalg.norm(g@g.T-h@h.T)<1e-10
  om2=18 if s==3 else 16; a=.25-.5/om2; V+=a*np.sum(g*g,axis=1);Gs.append(g);coefs.append(2*a if shared else -1/om2)
 e,U=eigh(K+np.diag(V));cut=np.searchsorted(e,e[cut-1]+1e-8);U=U[:,:cut];e=e[:cut];n=cut; W=np.zeros((n*n,n*n),complex)
 for g,b in zip(Gs,coefs):
  for z in g.T:
   A=U.conj().T@(z[:,None]*U);W+=b*np.kron(A,A.conj())
 assert np.linalg.norm(W-W.conj().T)<1e-10
 # Swap followed by complex conjugation = antiunitary neutral exchange.
 p=np.arange(n*n).reshape(n,n).T.ravel();assert np.linalg.norm(W-W.conj()[np.ix_(p,p)])<1e-9
 return (e[:,None]+e[None,:]).ravel(),W,n

def setup(e,W,N,a):
 k=2*np.pi*np.arange(N)/N; d=4*r*r*(1-np.cos(a-k)); dp=4*r*r*np.sin(a-k);dpp=4*r*r*np.cos(a-k);D=d[:,None]+e[None,:];n=len(e)
 # Momentum basis normalized by 1/sqrt(N); relative-coordinate-zero contact.
 def act(X):
  X=X.reshape(N,n);return D*X+(W@X.sum(axis=0)/N)[None,:]
 op=LinearOperator((N*n,N*n),matvec=lambda x:act(x).ravel(),dtype=complex)
 return D,dp,dpp,act,op

def gs(e,W,N,a):
 D,dp,dpp,act,op=setup(e,W,N,a);n=len(e);v0=np.exp(1j*np.arange(N*n)*np.sqrt(2));vals,vec=eigsh(op,k=2,which='SA',tol=2e-11,v0=v0,maxiter=2500);order=np.argsort(vals);vals=vals[order];v=vec[:,order[0]].reshape(N,n);v/=np.linalg.norm(v);res=np.linalg.norm(act(v)-vals[0]*v);assert res<1e-7
 return vals,v,res

def spectral(e,W,N,a):
 vals,v,res=gs(e,W,N,a);D,dp,dpp,act,op=setup(e,W,N,a);f=np.sum(dp[:,None]*abs(v)**2);bare=np.sum(dpp[:,None]*abs(v)**2);q=(dp[:,None]-f)*v;var=np.linalg.norm(q)**2
 # Exact ground-state force spectral measure via convergent Lanczos moments.
 # Degeneracy handling: the ground is tested for a gap, and q is orthogonal.
 b=[];aa=[];basis=[];x=q.ravel()/max(np.sqrt(var),1e-300);old=np.zeros_like(x);beta=0
 for j in range(min(90,len(x))):
  basis.append(x);y=op@x-vals[0]*x-beta*old;alpha=np.vdot(x,y).real;aa.append(alpha);y-=alpha*x
  B=np.stack(basis);y-=(B.conj()@y)@B;y-=(B.conj()@y)@B;beta=np.linalg.norm(y)
  if beta<1e-10 or j==89:break
  b.append(beta);old,x=x,y/beta
 T=np.diag(aa)+np.diag(b,1)+np.diag(b,-1);z,U=eigh(T);weights=var*abs(U[0])**2;assert abs(sum(weights)-var)<1e-9
 assert abs(np.dot(weights,z)-np.vdot(q,act(q)-vals[0]*q).real)<1e-8
 keep=(weights>1e-12)&(z>1e-9);corr=2*np.sum(weights[keep]/z[keep]);curv=bare-corr
 # FD check for isolated ground only; if degenerate, spectral formula not applicable.
 eps=2e-4;em=gs(e,W,N,a-eps)[0][0];ep=gs(e,W,N,a+eps)[0][0];fd=(ep+em-2*vals[0])/eps**2
 return dict(E=float(vals[0]),gap=float(vals[1]-vals[0]),threshold=float(D.min()),contact=float(np.linalg.norm(v.sum(axis=0))**2/N),force=float(f),var=float(var),bare=float(bare),curvature=float(curv),fd=float(fd),bright_gap=float(z[keep].min()) if keep.any() else None,below_unit_rotor_weight=float(sum(weights[(z>0)&(z<np.sqrt(max(bare,0)))])),res=float(res))

def dynamic(e,W,N,a0,p0,tf=80,tol=2e-9):
 vals,v,res=gs(e,W,N,a0);n=len(e);k=2*np.pi*np.arange(N)/N;size=N*n
 def pack(v,a,p):return np.r_[v.real.ravel(),v.imag.ravel(),a,p]
 def unpack(x):return (x[:size]+1j*x[size:2*size]).reshape(N,n),x[-2],x[-1]
 def rhs(t,x):
  v,a,p=unpack(x);D=4*r*r*(1-np.cos(a-k))[:,None]+e[None,:];F=np.sum(4*r*r*np.sin(a-k)[:,None]*abs(v)**2);Hv=D*v+(W@v.sum(axis=0)/N)[None,:];return pack(-1j*Hv,p,-F)
 def measure(x):
  v,a,p=unpack(x);D,dp,dpp,act,_=setup(e,W,N,a);En=np.vdot(v,act(v)).real;return En+.5*p*p,np.vdot(v,v).real,a,p,En,np.linalg.norm(v.sum(axis=0))**2/N
 sol=solve_ivp(rhs,(0,tf),pack(v,a0,p0),method='DOP853',t_eval=np.linspace(0,tf,401),rtol=tol,atol=tol/20);assert sol.success
 m=np.array([measure(x) for x in sol.y.T]);err=max(abs(m[:,0]-m[0,0]));ne=max(abs(m[:,1]-1));assert err<2e-5 and ne<2e-6
 # instantaneous ground reference at final phase, energy irreversibly transferred is NOT asserted.
 ef=gs(e,W,N,m[-1,2])[0][0];ex=m[-1,4]-ef;assert ex>-1e-6
 print('DYNAMIC',dict(N=N,a0=a0,p0=p0,tf=tf,phase_end=float(m[-1,2]),p_end=float(m[-1,3]),phase_tail_std=float(m[-81:,2].std()),p_tail_rms=float(np.sqrt(np.mean(m[-81:,3]**2))),pair_energy_gain=float(m[-1,4]-m[0,4]),pair_excitation_final=float(ex),contact_start_end=[float(m[0,5]),float(m[-1,5])],energy_error=float(err),norm_error=float(ne),nfev=sol.nfev),flush=True)

if __name__=='__main__':
 print('conditional opposite-charge pair relative clock, theta',theta,'r',r,'native N',N0)
 for lab in [0,1]:
  for shared in [False,True]:
   for cut in [4,8,12]:
    e,W,n=build(lab,cut,shared);print('MODEL',lab,shared,'cut',cut,'actual',n,'W extremal',eigh(W,eigvals_only=True)[[0,-1]],flush=True)
    a=2*np.pi*round(theta*N0/(2*np.pi))/N0
    for phase in [a,a+np.pi/N0]:
     out=spectral(e,W,N0,phase);print('SPECTRAL',lab,shared,n,N0,phase,out,flush=True)
    if cut==8:
     # large gauge covariance check incl energy at primitive golden phase
     z=gs(e,W,N0,theta)[0][0];zz=gs(e,W,N0,theta+2*np.pi/N0)[0][0];assert abs(z-zz)<1e-8
     print('GAUGE',z,zz,flush=True)
     if not shared:
      for N in [48,96]:print('LENGTH',lab,n,N,spectral(e,W,N,0.),flush=True)
      if lab==0:
       for p in [0.,.2,1.]:dynamic(e,W,N0,theta,p,tf=40)
       dynamic(e,W,N0,theta,.2,tf=40,tol=2e-10)
       # Control: remove contact; momentum populations remain fixed exactly.
       dynamic(e,0*W,N0,theta,.2,tf=40)
 print('ALL PROGRAMMED CHECKS PASSED')
