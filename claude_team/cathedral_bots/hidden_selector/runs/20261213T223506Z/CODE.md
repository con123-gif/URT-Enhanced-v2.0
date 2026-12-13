# CODE — executable research replay

## allwinding.py

```python
"""All-winding crossed spectator to pair-decay/creation star model.
Native geometry, diagnostic unit-g canonical RWA, no measured inputs or rail.
Python3 NumPy SciPy. Pass pinned public nov7.py as argv[1].
"""
import sys,hashlib,itertools
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.sparse.linalg import expm_multiply
from scipy.sparse import csr_matrix
np.set_printoptions(precision=10,linewidth=160)
p=Path(sys.argv[1]); raw=p.read_bytes(); assert hashlib.sha256(raw).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
s=raw.decode().split('# For any 50-component')[0];s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta=')));z={};exec(s,z)
ix=np.concatenate([np.arange(z['geom'][n]['offset'],z['geom'][n]['offset']+z['geom'][n]['V']) for n in z['names']]);K=(z['D']@z['D']+z['Cbridge'])[np.ix_(ix,ix)];R=z['C']@z['Plinear']
w,U=eigh(K); B=[]; lam=[]; bands=[]; i=0
while i<len(w):
 j=i+1
 while j<len(w) and abs(w[j]-w[i])<1e-8:j+=1
 u=U[:,i:j]; _,sv,vh=np.linalg.svd(R@u,full_matrices=False); rank=sum(sv>1e-9)
 if rank:
  bands.append((w[i:j].mean(),rank)); B.append(u@vh[:rank].T);lam.extend([w[i:j].mean()]*rank)
 i=j
B=np.column_stack(B);lam=np.array(lam); n=len(lam);assert n==28; assert np.linalg.norm(R-R@B@B.T)<1e-10
F=R@B; print('bright bands',bands); print('E low eigenvalue face Gram',np.diag(F[:,:2].T@F[:,:2])); assert np.allclose(F[:,:2].T@F[:,:2],120/94*np.eye(2));
# Actual A4 rotations of common tetrahedron: cyclic coordinate permutations and sign flips of product +1.
pts=z['points'];faces=z['faces']; ctr=np.array([pts[f].mean(0) for f in faces]); Pavg=np.zeros((20,20));
for perm in [(0,1,2),(1,2,0),(2,0,1)]:
 for signs in itertools.product([-1,1],repeat=3):
  if np.prod(signs)!=1:continue
  rotated=ctr[:,perm]*np.array(signs); ids=np.argmin(np.linalg.norm(rotated[:,None,:]-ctr[None,:,:],axis=2),axis=1)
  assert np.max(np.linalg.norm(rotated-ctr[ids],axis=1))<1e-10; Pavg[ids,np.arange(20)]+=1/12
Ps=[]; dims=[]; Uhs=[]; mus=[]
for s,mu in [(3,18),(5,16)]:
 P=z['P'+str(s)]
 for Q in [P@Pavg,P@(np.eye(20)-Pavg)]:
  ev,vec=eigh((Q+Q.T)/2); uh=vec[:,ev>.5];Ps.append(Q);dims.append(uh.shape[1]);Uhs.append(uh);mus.extend([mu]*uh.shape[1])
assert dims==[1,3,1,3]; H=np.column_stack(Uhs); assert np.linalg.norm(H.T@H-np.eye(8))<1e-10
T=np.einsum('fu,fa,fb->uab',H,F,F); T[np.abs(T)<2e-13]=0  # rounding only, not exact certified support; threshold sensitivity tested below
r,theta,N=z['r'],z['theta'],24
om=np.sqrt(lam[None,:]+2*r*r*(1-np.cos(theta-2*np.pi*np.arange(N)[:,None]/N))); mu=np.array(mus)
Om=np.sqrt(mu[None,:]+2*r*r*(1-np.cos(2*theta-2*np.pi*np.arange(N)[:,None]/N)))
# Exact k-label rule h=k+l mod N. Unordered identical Bose pairs each counted once.
print('all-mode clock frequency ranges',om.min(),om.max(),Om.min(),Om.max())
print('all results below use only stripped unit canonical vertex; literal archived weighted action differs.')
# Weighted overlap with initial E1 wedge E2 across pair12 and arbitrary spectator3.
# Charges +,-,+. Minus spectator unaffected by pair13 annihilation/creation.
# Trace minus labels, preserve correct Bose norm of plus pair. Initial mixture uniformly averages
# k1 and all 28 spectator labels at k3=h-k1; no physical preparation claimed.
raw_overlap=[]; star_rows=[]; gaprows=[]; dark_total=0; detunings=[]; time_occup=[]; count_occup=[]; ce_occup=[]; curve=[]; coherent_curve=[]; total_group_error=0.; max_bose_error=0.; min_positive_gram=1.; micro=[]; maxmix=0.; minv2=1.; minrankrat=1.; num_ranks=[]; mix_examples=[]; rank_uncertain=0; O=None
lo,hi=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,N)
for h in range(lo,hi):
 a=[];b=[]
 for k in range(N):
  l=(h-k)%N
  for i in range(n):
   for j in range(n):
    x=k*n+i;y=l*n+j
    if x<=y:a.append(x);b.append(y)
 a=np.array(a);b=np.array(b);ka,ia=np.divmod(a,n);kb,ib=np.divmod(b,n);npa=len(a)
 ea=om[ka,ia];eb=om[kb,ib];E=ea+eb
 # Ordered vertex -T/(2 sqrt(N omega_a omega_b Omega)). Distinct unordered has factor2;
 # identical unordered has factor sqrt2 from normalized Fock state. Opposite sign irrelevant here.
 V=-T[:,ia,ib]/np.sqrt(N*Om[h,:,None]*ea*eb*(1+(a==b)))
 idx={(x,y):i for i,(x,y) in enumerate(zip(a,b))}
 p=np.zeros(npa); sector_input=np.zeros((4,npa)); e_in=np.zeros((N,n));
 for k in range(N):
  l=(h-k)%N
  for j in range(n):
   ids=[];weights=[]
   for i in [0,1]:
    x=k*n+i;y=l*n+j;ids.append(idx[min(x,y),max(x,y)]);weights.append(1+(x==y))
   weights=np.array(weights,float);weights/=weights.sum(); p[ids]+=weights/(N*n)
   G=(V[:,ids]*weights[None,:])@V[:,ids].T
   e_in[k,j]=np.trace(G); max_bose_error=max(max_bose_error,abs(sum(weights)-1))
 assert abs(p.sum()-1)<1e-12
 # Same A4 irreps occur in both sectors. Native tetrahedron spoils the assumption that
 # P3/P5 Gram is parity diagonal after free energy projection. Retain multiplicity mixing.
 order=np.argsort(E);groups=np.split(order,np.flatnonzero(np.diff(E[order])>1e-9)+1)
 if O is None:
  Cmix=max([(V[1:4,g]@V[5:8,g].T) for g in groups],key=lambda x:np.linalg.norm(x))
  u,sv,vh=np.linalg.svd(Cmix);O=vh.T@u.T;print('A4 triplet intertwiner singulars',sv);assert sv.min()>1e-8
 V[5:8]=O.T@V[5:8]
 # Treat two equivalent singlets and two equivalent triplets as multiplicity-two carriers.
 # Per energy shell a 2x2 Gram, tensor I_d, preserves d individual polarizations.
 stat=np.zeros(2); flux=np.zeros(2); ces=np.zeros(2); dyn=np.zeros((2,7)); coh=np.zeros((2,6)); bright=0.; raw_s=np.sum(V**2*p[None,:],axis=1); raw_overlap.append([raw_s[:4].sum(),raw_s[4:].sum()]); counts=[]; gaps=[]
 Glist=[V[:,ids]@V[:,ids].T for ids in groups]
 for d,inds in [(1,[0,4]),(3,[1,2,3,5,6,7])]:
  es=[]; vs=[]; rho=[]; ranks=[]; dmass=0.
  for ids,G in zip(groups,Glist):
   X=V[inds][:,ids].reshape(2,d,-1);Gsub=G[np.ix_(inds,inds)].reshape(2,d,2,d);M=np.einsum('apbp->ab',Gsub)/d
   pred=np.einsum('ab,pq->apbq',M,np.eye(d));total_group_error=max(total_group_error,np.max(np.abs(Gsub-pred)))
   other=list(set(range(8))-set(inds));total_group_error=max(total_group_error,np.max(np.abs(G[np.ix_(inds,other)])))
   maxmix=max(maxmix,abs(M[0,1]));w,Q=eigh(M); keep=w>1e-20
   if w[-1]>1e-18:
    # tolerance sensitivity: rank at 1e-20 and 1e-16 (absolute). Retain small-value warning.
    rank_uncertain+=int(sum(keep)!=sum(w>1e-16))
   if not np.any(keep):continue
   w=w[keep];Q=Q[:,keep];rnk=len(w);ranks.append(rnk);min_positive_gram=min(min_positive_gram,w.min())
   if rnk==2:minrankrat=min(minrankrat,w[0]/w[1])
   W=np.einsum('al,apj->lpj',Q,X)/np.sqrt(w)[:,None,None]
   assert np.max(np.abs(np.einsum('lpj,mqj->lpmq',W,W)-np.eye(rnk*d).reshape(rnk,d,rnk,d)))<1e-6
   rr=np.einsum('lpj,mpj,j->lm',W,W,p[ids]);dmass+=np.trace(rr);rho.append(rr)
   A=Q*np.sqrt(w);vs.append(A);es.extend([E[ids].mean()]*rnk)
   for c in range(2):
    if M[c,c]>1e-20:detunings.append((abs(E[ids].mean()-Om[h,inds[c*d]]),h,d,c))
   if h==0 and abs(M[0,1])>1e-7:mix_examples.append((d,E[ids].mean(),M.tolist()))
  bright+=dmass;es=np.array(es);A=np.column_stack(vs);nn=len(es);counts.append(nn);num_ranks.append((h,d,ranks.count(1),ranks.count(2)))
  Hs=np.diag(np.r_[Om[h,inds[0]],Om[h,inds[d]],es]); Hs[:2,2:]=A;Hs[2:,:2]=A.T
  # RWA closed unitary; sum d polarization copies by taking the polarization trace of initial density.
  ev,U=eigh(Hs);sq=U**2
  # Diagonal of U^T rho U, including coherences within exactly degenerate energy shells.
  eigmass=np.zeros(len(ev));offset=2;p0=np.zeros(len(ev))
  for rr in rho:
   l=len(rr);u=U[offset:offset+l];eigmass+=np.einsum('ij,il,lj->j',u,rr,u);p0[offset:offset+l]=np.diag(rr);offset+=l
  # Degenerate full Hamiltonian eigenvalues require coherent within-block time average.
  fullgroups=np.split(np.arange(len(ev)),np.flatnonzero(np.diff(ev)>1e-10)+1)
  # for nondegenerate terms, fast spectral formula; correct every degenerate cluster.
  cavg=sq[:2]@eigmass
  for jj in fullgroups:
   if len(jj)==1:continue
   rho_e=np.zeros((len(jj),len(jj)));off=2
   for rr in rho:
    l=len(rr);u=U[off:off+l,jj];rho_e+=u.T@rr@u;off+=l
   cavg+=np.einsum('ci,ij,cj->c',U[:2,jj],rho_e-np.diag(np.diag(rho_e)),U[:2,jj])
  ces+=cavg
  ts=np.array([0.,.01,.1,1.,10.,100.]);coh_d=np.zeros((2,len(ts)))
  for j,t in enumerate(ts):
   amp=(U[:2]*np.exp(-1j*ev*t))@U.T;off=2
   for rr in rho:
    l=len(rr);u=amp[:,off:off+l];coh_d[:,j]+=np.einsum('ci,ij,cj->c',u,rr,u.conj()).real;off+=l
  coh+=coh_d
  # Alternative conditional measurement process: dephase in hidden energies and singular
  # leaf basis in each free-energy shell; rates in rescaled encounter time are |A|².
  # This is a constructed reset protocol, not an intrinsic clock or energy conservation law.
  A2=A*A; A2[A2<1e-22]=0
  L=np.diag(-np.r_[A2.sum(axis=1),A2.sum(axis=0)]);L[:2,2:]=A2;L[2:,:2]=A2.T
  from scipy.sparse.csgraph import connected_components
  nc,labels=connected_components(csr_matrix(np.abs(L-np.diag(np.diag(L)))),directed=False)
  assert nc>=1;stp=np.zeros(len(p0));localg=[]
  for lab in range(nc):
   ii=np.flatnonzero(labels==lab);stp[ii]=p0[ii].sum()/len(ii)
   if len(ii)>1:
    ll=eigh(L[np.ix_(ii,ii)],eigvals_only=True);localg.append(-ll[-2]);assert ll[-2]<0
  stat+=stp[:2];flux+=stp[:2]*A2.sum(axis=1);gaps.append(min(localg));lw,lu=eigh(L);times=np.array([0.,1.,10.,100.,1000.,10000.,100000.]);dyn+=lu[:2]@(np.exp(lw[:,None]*times)*(lu.T@p0)[:,None]);
  minv2=min(minv2,A2[A2>0].min())
  if h==0 and '--size' in sys.argv:
   # Coherent common hidden copy vs individually monitored copies, same initial pair bright mass.
   # Conditional shared pair reservoir; unscaled equal local vertex on each copy.
   dd=A2.sum(axis=1);cc=A2.sum(axis=0)
   for copies in [1,2,5,24,120,600]:
    sym=np.diag(-np.r_[dd,copies*cc]);sym[:2,2:]=np.sqrt(copies)*A2;sym[2:,:2]=sym[:2,2:].T
    top=eigh(sym,eigvals_only=True,subset_by_index=[len(sym)-2,len(sym)-1]);sitegap=min(-top[0],dd.min()) if copies>1 else -top[0]
    print('SIZE',d,copies,'pair-mass',dmass,'site hidden time mass',2*copies*dmass/(nn+2*copies),'common hidden time mass',2*dmass/(nn+2),'site gap',sitegap,'common gap',copies*min(localg),'site BKM-HS',d*(nn+2*copies)/dmass,'common support BKM-HS',d*(nn+2)/dmass,flush=True)
  if h==0:
   alt=[]
   for j in [0,1,2+int(np.argmin(A2.sum(0)))]:alt.append((lu[:2]@(np.exp(lw[:,None]*times)*lu[j,:,None])).tolist())
   micro.append((d,nn,dmass,nc,min(localg),stp[:2].tolist(),alt))
 assert total_group_error<1e-10,total_group_error
 assert -1e-9<=bright<=1+1e-9
 assert np.max(abs(coh[:,1]/.01**2-raw_overlap[-1]))<1e-5
 dark_total+=1-bright;star_rows.append(counts);gaprows.append(gaps);time_occup.append(stat);count_occup.append(flux);ce_occup.append(ces);curve.append(dyn);coherent_curve.append(coh)
 if h==lo or h==hi-1:print('h',h,'pairs',npa,'energy_groups',len(groups),'leaves singlet/triplet',counts,'bright',bright,'station',stat,'coherent',ces,flush=True)
print('max A4 scalar-multiplicity block error',total_group_error,'max offdiagonal sector Gram',maxmix,'max Bose norm error',max_bose_error,'min kept Gram eig',min_positive_gram,'min rank2 eig ratio',minrankrat,'rank threshold disagreements',rank_uncertain,'min kept kinetic edge',minv2)
print('h0 largest cross Gram examples',sorted(mix_examples,key=lambda x:abs(x[2][0][1]),reverse=True)[:4]);print('batch h leaf counts',np.array(star_rows));print('batch h rank counts',num_ranks);print('batch h spectral gaps',np.array(gaprows));print('nearest nonzero active free detuning',min(detunings),'(floating, not interval certificate)')
print('mean dark fraction',dark_total/(hi-lo))
for title,table in [('cross amplitude power',raw_overlap),('coherent Cesaro hidden occupancy',ce_occup),('Zeno elapsed count-time occupancy',time_occup),('Zeno stationary hidden-exit flux',count_occup)]:
 x=np.mean(table,axis=0);print(title,x,'total',x.sum(),'P5 share',x[1]/x.sum())
print('mean Zeno trajectory [P3,P5; times 0,1,10,...1e5]',np.mean(curve,axis=0))
print('mean coherent trajectory [P3,P5; times 0,.01,.1,1,10,100]',np.mean(coherent_curve,axis=0))
print('h0 alternate starts: A4 d,nleaves,m,ncomponents,Zeno gap,stationary occupation E-prep, alt trajectories',micro)
```

## exact_gram.py

```python
"""Exact A4 angular Gram for cross-annihilation of the previous E singlet.
No target or thermal population enters. Python 3 + SymPy."""
from itertools import combinations,product
import sympy as s
q=s.sqrt(5);phi=(1+q)/2
v=[s.Matrix(p) for a,b in product((-1,1),repeat=2) for p in [(0,a,b*phi),(a,b*phi,0),(a*phi,0,b)]]
A=s.Matrix(12,12,lambda i,j:int(s.expand((v[i]-v[j]).dot(v[i]-v[j]))==4))
faces=[f for f in combinations(range(12),3) if all(A[i,j] for i,j in combinations(f,2))]
C=s.Matrix(20,12,lambda f,i:int(i in faces[f])); assert len(faces)==20
L=3*s.eye(20)-(C*C.T).applyfunc(lambda x:int(x==2))
Ph=s.eye(20)-C*(C.T*C).inv()*C.T;P3=Ph*(5*s.eye(20)-L)/2;P5=Ph*(L-3*s.eye(20))/2
simp=lambda m:m.applyfunc(s.simplify)
proj=lambda U:simp(U*(simp(U.T*U)).inv()*U.T)
D=proj(s.Matrix.vstack(*[x.T for x in v])); E=proj(s.Matrix([[x[0]**2-x[1]**2,x[0]**2+x[1]**2-2*x[2]**2] for x in v]));T=proj(s.Matrix([[x[0]*x[1],x[0]*x[2],x[1]*x[2]] for x in v]));Q=D+E+T
assert simp(Q*Q-Q)==s.zeros(12)
F=simp(C*E*C.T)
for P,label in [(P3,3),(P5,5)]:
    # sum of squared contraction amplitudes over an orthonormal E input;
    # factor 1/2 from normalized antisymmetric E pair is applied separately.
    G=simp(Q*C.T*F.multiply_elementwise(P)*C*Q)
    values=[s.simplify(s.trace(W*G)/s.trace(W)) for W in (D,E,T)]
    assert simp(G-sum((a*W for a,W in zip(values,(D,E,T))),s.zeros(12)))==s.zeros(12)
    print('P',label,'angular Gram eigenvalues D,E,T =',values,flush=True)
print('rank of stacked map on angular 3+2+3 = 8',flush=True)
# Common tetrahedron is not inversion symmetric. In its normalized harmonic rows
# z and sqrt(2)xy have exact nonzero inner product; all four other antipodal solids
# cancel this odd third moment. Therefore global whitening cannot be assumed to
# preserve D/T parity in spectral bands.
tet=[s.Matrix(x)/s.sqrt(3) for x in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
cross=s.simplify(sum(x[2]*s.sqrt(2)*x[0]*x[1] for x in tet))
assert cross==4*s.sqrt(6)/9
print('exact tetrahedral D_z,T_xy raw harmonic cross',cross)
```

## aggregate.py

```python
from pathlib import Path
import re,numpy as np
rows=[]
for f in sorted(Path('.').glob('batch*.out')):
 s=f.read_text();x=[]
 for k in ['cross amplitude power','coherent Cesaro hidden occupancy','Zeno elapsed count-time occupancy','Zeno stationary hidden-exit flux']:
  a=re.search(re.escape(k)+r' \[([^\]]+)\]',s).group(1);x.append([float(t) for t in a.split()])
 rows.append(x)
assert len(rows)==4
for k,r in zip(['power','Cesaro','elapsed time','exit flux'],np.mean(rows,axis=0)):
 print(k,r,'total',r.sum(),'P5 share',r[1]/r.sum(),'odds',r[1]/r[0])
```

