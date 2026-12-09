#!/usr/bin/env python3
"""Virtual native contact excursions: conditional orientation Hamiltonian.
Run OPENBLAS_NUM_THREADS=1 python certificate.py ROOT (Q101/Q124 archive root).
"""
import sys,hashlib,pathlib,numpy as np
from scipy.linalg import eigh
from scipy.sparse.csgraph import connected_components
root=pathlib.Path(sys.argv[1]); ar=root/'research_archive'
p=ar/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py'; q=ar/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py'
def prefix(p,mark):
 s=p.read_text();assert mark in s; ns={'__file__':str(p),'__name__':'__main__'};exec(compile(s.split(mark)[0],str(p),'exec'),ns);return ns
s=prefix(p,'# Original eight-dimensional source'); b=prefix(q,'I2=np.eye(2,dtype=complex)')
print('source SHA256',*[hashlib.sha256(x.read_bytes()).hexdigest() for x in (p,q)])
C,Pl,W,P3,P5=map(lambda k:np.array(s[k],float),('C','Pl','W','P3','P5'))
P=np.array(s['P3v'],float);Pp=(np.eye(12)-np.array(s['Kv'],float))/2-P;L=eigh(P)[1][:,-3:];R=eigh(Pp)[1][:,-3:]
ids=b['allowed'];at=b['at'];f=(b['words'][ids]@Pl.T@C.T)**2; h3=f@P3;h5=f@P5;Y=np.einsum('vi,xv,vj->xij',L,f@C,R);E=b['H'][ids];E-=E.min();g=np.flatnonzero(E<1e-10);a=np.flatnonzero(E>1e-10);assert len(g)==60
sig=b['S'];axis=b['axis'][ids];frames=eigh(sig[0])[1] if False else np.linalg.eigh(sig)[1]
J=f@W@f.T/2; T=np.zeros((444,444),complex);Hplus=T.copy(); Hminus=T.copy(); Adj=T.copy()
for x,y,k in b['links']:
 i,j=at[x],at[y];z=1j*J[i,j]; U=(np.eye(2)+sig[i]@sig[j])/np.sqrt(2*(1+axis[i]@axis[j]));
 T[i,j]=z;T[j,i]=z.conjugate();Adj[i,j]=Adj[j,i]=1
 for arr,ix in [(Hplus,1),(Hminus,0)]:
  val=z*np.vdot(frames[i,:,ix],U@frames[j,:,ix]);arr[i,j]=val;arr[j,i]=val.conjugate()
assert np.count_nonzero(abs(T)>1e-8)==1440
print('ground size',len(g),'excited gap',E[a].min(),'wedge max',abs(T).max())
# Q101 source line rank-one residues and physical orientation diagnostics.
G=Y[g]@Y[g].transpose(0,2,1);lam,vec=np.linalg.eigh(G);assert (lam[:,0]>0).all();pr=np.einsum('gik,gjk->gkij',vec,vec)
# Local spectral frame phase-invariant; compare coherent ground degeneracy
# average versus a selected contact component.
def diagobs(p):
 p=p/p.sum();res=np.einsum('g,gkij->kij',p,pr);return np.linalg.eigvalsh(res).round(10).tolist()
print('single orientation eigenvalues',lam[0].tolist(),'residues',diagobs(np.eye(60)[0]))
print('uniform residues',diagobs(np.ones(60)))
# Two-sector source exchange after eliminating the mediator, isolated pair
# control: physical coefficient is conditional native quadratic 18/16.
# Favoring common orientation minimizes -h3 dot h3/18-h5 dot h5/16
# when bare self-source quartic is additive (not shared).
M=h3[g]@h3[g].T/18+h5[g]@h5[g].T/16
selfs=np.diag(M);assert np.ptp(selfs)<1e-12
mx=np.max(M);eq=np.isclose(M,mx,atol=1e-10,rtol=0);vals=np.unique(np.round(mx-M,12));gap=vals[vals>1e-10].min();print('mediator bond equal-max counts',np.unique(eq.sum(axis=1),return_counts=True),'defect gap',gap,'max',mx)
for label,H in [('R',T),('L+',Hplus),('L-',Hminus),('unweighted-null',Adj)]:
 assert np.max(abs(H[np.ix_(g,g)]))<1e-10
 B=H[np.ix_(g,a)];F=-(B/E[a])@B.conj().T
 assert np.linalg.eigvalsh(F)[-1]<1e-10
 v,U=eigh(F);ground=np.flatnonzero(v-v[0]<1e-8);P0=U[:,ground]@U[:,ground].conj().T;weights=P0.diagonal().real
 nc,labels=connected_components(abs(F)>1e-9,directed=False);print(label,'effective components',nc,np.bincount(labels).tolist(),'ground E2',v[0],'deg',len(ground),'next gap',v[len(ground)]-v[0] if len(ground)<60 else None,'residues',diagobs(weights))
 # Pinning via self-consistent native mediator, not external chosen contact:
 # two-site product variational functional p (ground basis) and partner p.
 # Minimize 2<t²F>-p^T M p in symmetric product manifold. This is a
 # conditional mean-field variational state, not exact two-body ground.
 # Start all 60 orientations plus uniform controls at unit t and small t.
 for t in [.001, .01, .1, 1.]:
  exact=eigh(np.diag(E)+t*H,subset_by_index=[0,59],eigvals_only=True)
  err=np.max(abs(exact/t**2-v));print(label,'t',t,'Schur eigenvalue max error',err,'Eground',exact[0]);
  if t==.001: assert err<.01
  # Exact two-site effective model in one native connected component.
  if t<=.1:
   ii=np.flatnonzero(labels==labels[0]); N=len(ii); ff=F[np.ix_(ii,ii)]; mm=M[np.ix_(ii,ii)]; ee=np.eye(N)
   pair=t*t*(np.kron(ff,ee)+np.kron(ee,ff))-np.diag(mm.ravel()); ep,up=eigh(pair); mult=np.count_nonzero(ep-ep[0]<1e-10); prob=np.sum(abs(up[:,:mult])**2,axis=1).reshape(N,N)/mult
   same=np.sum(prob*np.isclose(mm,mx,atol=1e-10,rtol=0)); pfull=np.zeros(60);pfull[ii]=prob.sum(axis=1); j=int(np.argmax(prob.sum(axis=1))); cond=np.zeros(60);cond[ii]=prob[j]/prob[j].sum()
   print(label,'t',t,'exact pair E',ep[0],'multiplicity',mult,'gap',ep[mult]-ep[0],'same-source probability',same,'marginal residues',diagobs(pfull),'conditional residues',diagobs(cond))
  # SCF energy minimization via alternating exact single-site minimizers.
  # Use independent p,q (not constrained symmetric). At each step each
  # update decreases Rayleigh quotient; a minimum is only conditional.
  candidates=[]
  for seed in [0,1,2,3,4,5,10,15,20,30,40,50,-1]:
   p0=np.eye(60)[seed] if seed>=0 else np.ones(60)/60; p=p0.copy();q=p0.copy();last=np.inf
   for k in range(100):
    ev,uv=eigh(t*t*F-np.diag(M@q),subset_by_index=[0,0]);x=uv[:,0];p=abs(x)**2
    ev,uv=eigh(t*t*F-np.diag(M@p),subset_by_index=[0,0]);y=uv[:,0];q=abs(y)**2
    en=t*t*(np.vdot(x,F@x).real+np.vdot(y,F@y).real)-p@M@q
    assert en<=last+1e-9
    if abs(en-last)<1e-12:break
    last=en
   candidates.append((en,p,q,k))
  en,p,q,k=min(candidates,key=lambda x:x[0]);print(label,'t',t,'pair product E',en,'IPR',float(p@p),float(q@q),'source residues',diagobs(p),'sweeps',k,'energy spread',max(c[0] for c in candidates)-en)
print('PASS')
