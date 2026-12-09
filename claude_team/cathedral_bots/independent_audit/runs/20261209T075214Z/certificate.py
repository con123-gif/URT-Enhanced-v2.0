"""Three-site compact Gauss response: independent symmetry-resolved audit.
20261209T075214Z. Manager replay requested. Conditional, not a gate closure.

PROVENANCE: Manager's explicit assignment at aa86d08a211303b4ddafe02847acef533d989001,
claude_team/cathedral_bots/research_manager/runs/20261209T070823Z/CHECKPOINT.txt.
Private manager ZIP recovered by recursive listing after title search missed it.
cycle.py SHA256 53326a27f07d24ff0639d351e62bf93a1ce20eaf0022e05c47264c3be785efb0.
Previous audit 065201Z report/code read. Sibling hidden_selector 074357Z and
continuum_metric 072934Z reports read; distinct conditional constructions.
AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, STATE
dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and opening RESEARCH_STATE
3e308e61b16e9b270f3ad036d564d14143ebaafd read. All seven named Dec8 packages
materialized and principal report openings read. Full historical queue/CI not
inspected; no synchronous coordination response claimed. Manager requests L3
independent replay, not competing L2 dynamic mediator work.

REPRODUCE: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
(source research_archive/2026-11-07_joint_interacting_native/
cathedral_constructed_joint_dynamics_2026_11_07.py). Extract manager
CHECKPOINT.txt per its documented command (ZIP SHA256
6bcef477e91179cc8527c725a0efd4966dbe4898e4230463f051730abdfacff3).
Then OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u certificate.py nov7.py cycle.py
Optional cutoff args 2 3 4. Python NumPy SciPy. Verify cycle.py hash above.
Source blob checked in executable. Delta and eta excluded by geometry prefix.
No measured input, fitting or target insertion. Manager numeric assertions
compare only after computation.

CONSTRUCTION: same conditional canonical external time, lowest native vertex
quintet, particle-only RWA, equal stripped gains, static neutral mediator,
unit electric inertia, two units each sign. Retain pinned matter builder;
independently assemble finite Gauss space by actual e0 instead of winding k.
For charge Q, e=(e0,e0+Q1,e0+Q1+Q2), sum Q=0. Each forward hop at site j
changes only e_j by d=1 or 2. Symmetric cutoff |sum e|<=3C. Check every
allowed hop, Gauss and Hermiticity. R advances particle sites and rolls e;
X interchanges charge signs and negates e. R^3=X^2=1, RX=XR; both commute
with H including cutoff. Project characters of C3 x C2:
(1/6) sum_{t,u} exp(2pi i kt/3) p^u R^t X^u. Each compatible orbit gives one
normalized vector, incompatible orbits vanish. Orthogonality and invariance
checked numerically. C2 all six sectors evaluated (k=1,2 conjugates);
C3/4 k=0 both parities only. Not interval-certified eigenvalue bounds.

Wilson S raises all e by 1, cos=(S+S*)/2 even, sin=(S-S*)/(2i) odd under X;
J=sum e odd and translation invariant. At even k0 ground E0, electric
offset h gives H(h)=H+hJ+Lh^2/2. With b=J psi, A=H-E0 on odd sector:
chi0=2<b,A^-1 b>, K(0)=L-chi0. Independent FD with two steps and reduced
matrix agrees. Same-H connected imaginary-frequency current response
chi(w)=2 integral g/(g^2+w^2) dnu(g), dnu=|<exc|J|0>|^2 at gaps g>0,
K(iw)=L-chi(w). Follows by transforming even-time connected correlation
exp(-|tau| A). No oscillator added or fitted. K(0)>0 implies K(iw)>=K(0)>0
for every real w (passive quadratic response to an external offset, NOT
an autonomous photon). K(iw)=K(0)+a2 w^2+O(w^4), a2=2<b,A^-3 b>>0.
Compute y=A^-1 b, a2=2<y,A^-1 y> with two CG solves.
With m1=<b,Ab> and probability dmu=2 dnu/(g chi0), Jensen on g^2/(g^2+w^2)
and 1/(1+w^2/g^2) yields exact bounds:
 L-chi0/(1+w^2 chi0/(2m1)) <= K(iw) <= L-chi0/(1+w^2 a2/chi0).
C4 80-step double-reorthogonalized Lanczos reproduces m1, chi0 and a2
against direct moment solves; five frequencies based on harmonic gap obey
bounds. Not a pole certificate. If g_min>0 is a CERTIFIED odd-sector lower
gap, real-frequency K(w)>0 for |w|<g_min sqrt(1-chi0/L), because
chi(w)<=chi0/(1-w^2/g_min^2). Reported numerical window is an estimate only.

RESULTS: C2 reproduces manager curvature within 2.65e-12 and ground within
2.2e-14. New C3 and C4 full response dimensions 131328/172800.
C4 K(0)=.32725733017199454, a2=3.344831271824689, fsum=1.5000000000000007,
edge probability 5.8831315932740184e-15. C3->4 static curvature difference
2.82e-11, not a certified truncation error. C4 cos/sin chi
.3960568237497766/.8124353938740368. Ground residual <=4.76e-14, CG
residual <=9.31e-11, a2 quadrature difference 9e-15. All executed assertions
passed locally. First attempted streaming invocation rejected before
execution; supported rerun completed. C4 dynamic extension rerun separately
and reproduced C4 static output. Exact executed outputs below. No external
CI or manager validation yet. Matter builder reused, not independently
derived mediator/time/normalization/full action. Finite ground/response
not a certified infinite-cut result. K is not inverse alpha and hidden
fractions not identified physical populations. Both gates open. Next:
use symmetry and actual dynamic neutral mediator in manager model; obtain
certified inverse moment cutoff error before common charge/time assignment.
Native linewidth repair deferred by manager assignment. No RH work, original
source edits, gate edits or schedule changes.

EXECUTED STATIC STDOUT:
manager cycle sha256 53326a27f07d24ff0639d351e62bf93a1ce20eaf0022e05c47264c3be785efb0
native blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348
ground 2 89856 15000 14952 np.float64(6.996074629903232) res 1.0059022748336131e-14 pop [2.057373020309023e-06, 2.2103510792413948e-07] edge 0.0015721114092967486
invariant and odd sector gaps 0.0013354498231095135 0.0024759449252291788
k=1,2 gap 1 0.6215509262152379
k=1,2 gap -1 0.6248619254173011
cos m0,m1,chi 0.35665430567990997 0.7264112298089239 0.395649140868908 harmonic,arithmetic 1.802881739597062 2.0367375866222215 solve residual 3.936381423934866e-11
sin m0,m1,chi 0.48437428348261896 0.7726073507175651 0.8121292237312195 harmonic,arithmetic 1.1928502738941613 1.5950626964804357 solve residual 6.659612877460138e-11
electric m0,m1,chi 1.1985099975457614 1.082035664924539 2.672709071160466 harmonic,arithmetic 0.8968503234999529 0.9028173875397522 solve residual 8.970868334481586e-11
offset 0.004 0.3272909288395338 0.3272757298500295 fsum 1.499018580526489
offset 0.002 0.3272909288395338 0.32728713295071543 fsum 1.499018580526489
PASS case 2
ground 3 131328 21912 21864 np.float64(6.996074408500009) res 3.617738324462792e-14 pop [2.057373331552791e-06, 2.2103520769292041e-07] edge 2.2502312870108347e-08
invariant and odd sector gaps 0.0013354497106305985 0.002475944514095829
cos m0,m1,chi 0.357102571341661 0.7270532119503694 0.39605681871220505 harmonic,arithmetic 1.8032896012385022 2.035978652348473 solve residual 2.8674651305766828e-11
sin m0,m1,chi 0.484702139139534 0.7729468051872558 0.8124353907732372 harmonic,arithmetic 1.193207840633869 1.5946841220041388 solve residual 6.458013733704145e-11
electric m0,m1,chi 1.1985184405256402 1.0820365141763224 2.6727426697998293 harmonic,arithmetic 0.8968453671713942 0.9028117362147289 solve residual 5.434881114107448e-11
offset 0.004 0.32725733020017067 0.3272421187361374 fsum 1.500000017137625
offset 0.002 0.32725733020017067 0.3272535082921024 fsum 1.500000017137625
PASS case 3
ground 4 172800 28824 28776 np.float64(6.996074408499906) res 4.7546240892743005e-14 pop [2.057373331560527e-06, 2.2103520769657523e-07] edge 5.8831315932740184e-15
invariant and odd sector gaps 0.001335449710757608 0.0024759445140487557
cos m0,m1,chi 0.3571025790147328 0.7270532140409026 0.3960568237497766 harmonic,arithmetic 1.8032896170492214 2.0359786144555034 solve residual 4.783920000050977e-11
sin m0,m1,chi 0.48470214269394163 0.772946785959098 0.8124353938740368 harmonic,arithmetic 1.1932078448297927 1.5946840706399856 solve residual 5.5763466020118196e-11
electric m0,m1,chi 1.198518440533128 1.0820365141770119 2.6727426698280055 harmonic,arithmetic 0.8968453671675427 0.9028117362096637 solve residual 9.302683710876523e-11
offset 0.004 0.32725733017199454 0.32724211662671365 fsum 1.5000000000000007
offset 0.002 0.32725733017199454 0.3272535153975298 fsum 1.5000000000000007
PASS case 4

EXECUTED C4 DYNAMICS STDOUT: same hashes, ground, gaps and three moments as
static C4 above (identical lines), then these additional lines, followed by
identical two offset lines and PASS case 4:
electric quadratic Taylor coefficient 3.344831271824689 quadrature 3.34483127182468 CG residual 8.685786848307113e-11
odd gap-based real frequency window 0.000817758321236689
Euclidean frequency,kernel,Jensen bounds 0.0 0.3272573301719994 0.32725733017199454 0.32725733017199454
Euclidean frequency,kernel,Jensen bounds 0.44842268358377135 0.8643720729024977 0.8589760074231982 0.8646198935275549
Euclidean frequency,kernel,Jensen bounds 0.8968453671675427 1.6666713687902135 1.6591982185601306 1.6680169230757953
Euclidean frequency,kernel,Jensen bounds 1.7936907343350854 2.4659601630587 2.4626103287567447 2.4682544286753876
Euclidean frequency,kernel,Jensen bounds 3.587381468670171 2.8423489684385217 2.841795827515241 2.8437488295735878
"""
import sys,hashlib,itertools
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,diags,csr_matrix,bmat
from scipy.sparse.linalg import eigsh,cg,LinearOperator
src=Path(sys.argv[2]).read_text()
print('manager cycle sha256',hashlib.sha256(src.encode()).hexdigest(),flush=True)
exec(src.split('def assemble(')[0])
L=3; nv=5*L; pairs=list(itertools.combinations_with_replacement(range(nv),2)); npair=len(pairs); n=npair+8*L
pidx={x:i for i,x in enumerate(pairs)}
rot=np.array([pidx[tuple(sorted(((a+5)%nv,(b+5)%nv)))] for a,b in pairs]+[npair+8*((j+1)%L)+a for j in range(L) for a in range(8)])
mr=(rot[:,None]*n+rot[None,:]).ravel(); mx=(np.arange(n)[None,:]*n+np.arange(n)[:,None]).ravel()
def build(C):
 H,hops,Q,F=matter(L,'literal'); assert len(Q)==n*n
 e0=np.arange(-C-4,C+5); fields=np.stack(np.broadcast_arrays(e0[None,:],e0[None,:]+Q[:,1,None],e0[None,:]+Q[:,1,None]+Q[:,2,None]),axis=-1)
 valid=abs(fields.sum(2))<=L*C; mm,jj=np.where(valid); ee=fields[mm,jj]; nn=len(mm); ids=np.full(valid.shape,-1,int); ids[mm,jj]=np.arange(nn)
 assert np.array_equal(ee-np.roll(ee,1,axis=1),Q[mm])
 def ix(m,e):return ids[m,e-e0[0]]
 i,j=np.where(valid[H.col]); rows=[ix(H.row[i],e0[j])]; cols=[ix(H.col[i],e0[j])]; vals=[H.data[i]]; assert min(rows[0])>=0
 for site,(M,d) in enumerate(hops):
  i,j=np.where(valid[M.col]); start=fields[M.col[i],j]; end=start.copy(); end[:,site]+=d[i]
  assert np.array_equal(end-np.roll(end,1,axis=1),Q[M.row[i]])
  ok=abs(end.sum(1))<=L*C; a=ix(M.row[i[ok]],end[ok,0]); b=ix(M.col[i[ok]],start[ok,0]); x=M.data[i[ok]]; assert min(a)>=0
  rows.extend([a,b]); cols.extend([b,a]); vals.extend([x,x])
 A=coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(nn,nn)).tocsr()+diags(np.sum(ee*ee,axis=1)/2)
 ss=np.where(abs(ee.sum(1)+L)<=L*C)[0]; S=coo_matrix((np.ones(len(ss)),(ix(mm[ss],ee[ss,0]+1),ss)),shape=A.shape).tocsr()
 rp=ix(mr[mm],ee[:,2]); xp=ix(mx[mm],-ee[:,0]); assert min(rp)>=0 and min(xp)>=0
 assert np.array_equal(rp[rp[rp]],np.arange(nn)) and np.array_equal(xp[xp],np.arange(nn)) and np.array_equal(rp[xp],xp[rp])
 assert np.max(abs((A-A.T).data),initial=0)<1e-12
 for perm in [rp,xp]:assert np.max(abs((A-A[perm,:][:,perm]).data),initial=0)<1e-12
 return A,S,ee,F,mm,rp,xp

def project(rp,xp,k,par):
 nn=len(rp); used=np.zeros(nn,bool); row=[]; col=[]; val=[]; d=0; root=np.exp(2j*np.pi*k/3)
 for j in range(nn):
  if used[j]:continue
  g={}; a=j
  for t in range(3):
   for u,b in enumerate((a,xp[a])):g[b]=g.get(b,0)+root**t*par**u
   a=rp[a]
  used[list(g)]=True; z=np.array(list(g.values())); norm=np.linalg.norm(z)
  if norm<1e-10:continue
  row.extend(g); col.extend([d]*len(g)); val.extend(z/norm); d+=1
 V=coo_matrix((val,(row,col)),shape=(nn,d)).tocsr()
 if k==0:V=V.real
 assert np.max(abs((V.conj().T@V-diags(np.ones(d))).data),initial=0)<1e-12
 return V

def run(C):
 H,S,ee,F,mm,rp,xp=build(C); J=ee.sum(1).astype(float); W=(S+S.T)/2; Y=(S-S.T)/2
 V=project(rp,xp,0,1); U=project(rp,xp,0,-1); Hp=(V.T@H@V).tocsr(); Hm=(U.T@H@U).tocsr(); rng=np.random.default_rng(923+C)
 ep,z=eigsh(Hp,k=2,which='SA',v0=rng.normal(size=Hp.shape[0]),tol=1e-11,ncv=50); E=ep[0]; x=z[:,0]; v=V@x
 em=eigsh(Hm,k=1,which='SA',v0=rng.normal(size=Hm.shape[0]),tol=2e-11,ncv=50,return_eigenvectors=False)[0]
 res=np.linalg.norm(H@v-E*v); assert res<1e-7
 print('ground',C,H.shape[0],Hp.shape[0],Hm.shape[0],repr(E),'res',res,'pop',[float(f[mm]@(v*v)) for f in F],'edge',float((v*v)[abs(J)>=L*C-L+1].sum()),flush=True)
 print('invariant and odd sector gaps',ep[1]-E,em-E,flush=True)
 if C==2:
  for par in (1,-1):
   Z=project(rp,xp,1,par); Hk=Z.conj().T@H@Z; ek=eigsh(Hk,k=1,which='SA',tol=1e-10,ncv=40,return_eigenvectors=False)[0]; print('k=1,2 gap',par,ek-E,flush=True); assert ek>E-1e-8
 assert em>E-1e-8
 moments=[]
 for name,b,B,proj in [('cos',W@v,Hp,V),('sin',Y@v,Hm,U),('electric',J*v,Hm,U)]:
  b-=v*(v@b); a=proj.T@b; assert np.linalg.norm(proj@a-b)<1e-9
  mat=lambda y:B@y-E*y+(x*(x@y) if name=='cos' else 0)
  op=LinearOperator(B.shape,matvec=mat,dtype=float); y,info=cg(op,a,rtol=1e-10,maxiter=5000); assert info==0
  chi=2*a@y; m1=a@(B@a-E*a); m0=a@a; assert chi>0 and m1>0; moments.append((m1,chi)); print(name,'m0,m1,chi',m0,m1,chi,'harmonic,arithmetic',2*m0/chi,m1/m0,'solve residual',np.linalg.norm(mat(y)-a),flush=True)
 # Additional connected electric dynamics. The final loop item is J.
 if C==4:
  y2,info=cg(op,y,rtol=1e-10,maxiter=5000); assert info==0
  a2=2*y@y2; chi0=moments[-1][1]; m1=moments[-1][0]
  # Real Lanczos quadrature with double reorthogonalization; independent
  # inverse moment and Taylor coefficient controls. Not a pole certificate.
  from scipy.linalg import eigh_tridiagonal
  A=lambda q:Hm@q-E*q
  q=a/np.linalg.norm(a); prev=np.zeros_like(q); beta=0.; basis=[]; aa=[]; bb=[]
  for j in range(80):
   r=A(q)-beta*prev; alpha=q@r; r-=alpha*q; basis.append(q); aa.append(alpha)
   for _ in range(2):
    for w in basis:r-=w*(w@r)
   beta=np.linalg.norm(r)
   if j==79 or beta<1e-13:break
   bb.append(beta); prev,q=q,r/beta
  lam,Z=eigh_tridiagonal(aa,bb); wt=(a@a)*Z[0]**2
  assert lam.min()>0 and abs(wt@lam-m1)<1e-9 and abs(2*np.sum(wt/lam)-chi0)<1e-7
  qa2=2*np.sum(wt/lam**3)
  print('electric quadratic Taylor coefficient',a2,'quadrature',qa2,'CG residual',np.linalg.norm(mat(y2)-y),flush=True)
  print('odd gap-based real frequency window', (em-E)*np.sqrt(1-chi0/L),flush=True)
  # Jensen bounds with probability weights proportional to spectral weight/gap.
  hmean=2*(a@a)/chi0
  for w in hmean*np.array([0.,.5,1.,2.,4.]):
   K=L-2*np.sum(wt*lam/(lam**2+w*w)); lo=L-chi0/(1+w*w*chi0/(2*m1)); hi=L-chi0/(1+w*w*a2/chi0)
   assert lo-1e-7<=K<=hi+1e-7 and K>0
   print('Euclidean frequency,kernel,Jensen bounds',w,K,lo,hi,flush=True)
 Jpm=V.T@diags(J)@U; G=bmat([[Hp,None],[None,Hm]],format='csr'); J0=bmat([[csr_matrix(Hp.shape),Jpm],[Jpm.T,csr_matrix(Hm.shape)]],format='csr')
 curv=L-moments[2][1]
 for h in (.004,.002):
  e=eigsh(G+h*J0,k=1,which='SA',v0=np.r_[x,np.zeros(Hm.shape[0])],tol=2e-12,ncv=35,return_eigenvectors=False)[0]+L*h*h/2; fd=2*(e-E)/h**2; print('offset',h,curv,fd,'fsum',moments[0][0]+moments[1][0],flush=True); assert abs(fd-curv)<3e-4
 if C==2:assert abs(E-6.99607462990321)<1e-8 and abs(curv-.32729092883688704)<1e-6
 print('PASS case',C,flush=True)
for C in (tuple(map(int,sys.argv[3:])) or (2,3,4)):run(C)
