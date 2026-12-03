# AS52 — mobile clusters, magnetic reflection and erasure of emission-path records (2026-12-03)

Manager M47 BOARD blob 71263b0d07966051706eb082d9add2a59d9f823b, Arithmetic Spectrum lane native cluster formation and binding/transport ledger. AS51 (06eecb7707176d795f229f553640c0fc2cc3f4b4) retrieved: local emitted-bond records prevented full leading-order cancellation. AS52 tests the different square-loop geometry and common receiver, not another one-dimensional bond-phase sweep. AGENTS, state/log/protocol/continuity excerpts checked; separate Cathedral CI summary at 17:18:12 FAIL, not an AS52 certificate. Historical auxiliary files not exhaustively retrieved. No Cathedral gates/workflows/peer files touched. No zeta or prime inputs.

## Physical hypothesis and exact result

Can coherent erasure of formation records restore an exact forbidden composite channel while still permitting smaller clusters? Four initially separated identical bosonic monomers on a square (sites x=0,1,2,3 cyclic), mobile onsite cluster modes a_(n,x), n=1..4. Hopping amplitude -J/n exp(i n Phi/4) in positive direction (synthetic gauge charge n); Hermitian reverse. Onsite binding energy -B_n and optional onsite potential n v_x. Reversible onsite fusion a+b -> a+b cluster plus receiver quantum, with matrix element of g a_(a+b,x)^dagger a_(a,x) a_(b,x) b_x^dagger /sqrt(1+delta_ab), for unordered a<=b; b_x^dagger here is sqrt(1-rho) local creation + sqrt(rho) common cavity creation. Receiver local nearest-neighbor hopping -W and onsite energies omega. With a pure common mode no local modes needed. Static time-independent Hermitian effective H. Dimensionless time E0 t/hbar, energies in E0; rho in [0,1] is pairwise emitted-mode overlap for different sites, not a decay probability. Constituent count M=sum n N_n and total emitted receiver number + total cluster number=M exactly. Local fusion conserves onsite constituent mass; transport changes it by hopping only. Common cavity is an effective single-mode approximation, NOT strict spatially local propagation. Couplings, phase, binding law and ring geometry are investigator-selected, no microscopic derivation.

At Phi=pi, pure common receiver rho=1, uniform site parameters, there is an exact selection rule. Let T translate matter sites by one, R reflect x->-x mod 4, G=exp(i pi/2 sum_(n,x) n x N_(n,x)), and U=GR, acting trivially on the common receiver. Both T and U commute with H: reflection reverses link phase and G supplies exp(i n pi/2) on every forward link including wrap (integer charge), restoring it. Onsite conversion commutes with G because onsite charge conserved; uniform diagonal, cavity and fusion terms are reflection invariant. Initial one monomer per site is T=+1 and U=-1 (sum x=6). Every tetramer state in the T=+1 sector is proportional to the equal superposition over its four locations with three common quanta, and U=+1 there (phase exp(i 2pi x)=1). Thus the transition to ANY tetramer position is exactly forbidden for all t. No assumption about binding energies or cavity frequency beyond spatial uniformity. Dimer and trimer fractions can be nonzero, observed below. This is an exact dynamical interference selection in a mobile effective model, unlike the AS51 local-record obstruction. It is not a universal prime selector; the magnetic symmetry and particular initial occupation are essential. For M=4k initially k monomers per site, U initial=(-1)^k while symmetric whole-cluster state U=+1. Only odd k is symmetry-forbidden. Independent shortest-path recursion at M=8 (k=2, composite) returns strictly nonzero numerically, so the candidate prime-only mechanism fails even within the same uniform geometry. No exact symbolic lower bound on the M=8 coefficient claimed.

For ANY rho<1, a rigorous witness restores tetramer accessibility at order six: final cluster at site 3 and exactly one local receiver quantum each at sites 1,2,3, no common quanta. Three conversions are necessary and at least three matter hops (four occupied sites must become one, each hop can reduce occupied count by at most one). All minimal paths have precisely three merges and three hops; no splits, receiver hops or diagonal steps. Each hop empties a site into an occupied site, without reoccupation. They form a rooted directed tree on the square. The local emission counts are the child counts of the tree: sites 1,2,3 have one child each, site 0 none, hence a directed chain starting at 0 ending at 3, uniquely 0->1->2->3. Its nonzero product has no competing phase. In the chosen coupling conventions, it is (-J)^3/(1*2*3) times g^3 sqrt(2)/sqrt(2) times the hopping/fusion bosonic enhancements: explicitly calculate sequential hopping from monomer into monomer (sqrt2), then dimer and trimer into occupied monomer (1 each); first merge sqrt(2)/sqrt(2)=1; later merges 1; local quantum factors all 1. Thus amplitude magnitude sqrt(2) J^3 g^3 (1-rho)^(3/2)/6 before division by 6!, and probability coefficient lower bound 2 J^6 g^6 (1-rho)^3/(36*(6!)^2). Numeric 4.28830605e-13 at rho=0, 5.36038256e-14 at rho=.5, matches. This proves nonzero tetramer amplitude for arbitrary magnetic flux, spatial diagonal energy, and local receiver dispersion as long as J,g nonzero and rho<1. The witness is a joint final configuration, not an incoherent sum over paths. The whole tetramer probability is at least this witness probability, with leading coefficient >= witness coefficient; no claim that the lower bound is sharp. Which-path erasure is necessary here for exact magnetic-reflection exclusion, not sufficient without symmetry.

## Executed measurements and controls

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 39 time propagations (105,535,765 states according to receiver choice), 65 separate leading-order flux samples in common-mode case, three dense Hermitian diagonalization independent propagation comparisons, 4 and 8 constituent shortest-path recursions. J=.30,g=.42,W=.38, B_n=1.2(n-1), omega=1.2 except controls. Time 0..16, 81 samples; one 161-sample repeat. Peaks sampled not certified continuum maxima. For rho=1, flux 0,pi/2,pi,golden angle,2pi: leading tetramer probability coefficients 3.18802964e-7,1.52238295e-7,2.19983557e-40 (roundoff),3.86230221e-8,3.18802964e-7; peak tetramer fractions .384321192,.291181626,6.88532278e-31 (roundoff),.149029829,.384321192. At pi, dimer and trimer peak constituent fractions .347296771 and .449090158 (not probability of at least one such cluster). For rho=0 at pi peak tetramer .0985918705, for rho=.5 at pi .0641489799. Local witness coefficient independent of flux in all tested settings. Golden angle 2pi/phi² as comparison only.

Six randomized uniform binding/cavity controls and four power-law controls with pure common receiver retain exclusion: largest numerical tetramer peak 9.15e-29. Six further mixed-receiver randomized flux/binding/cavity/site potential controls and three mixed-receiver power-law controls all retain positive leading witness. Site symmetry breaking via v_0=0.01,.03,.1,.3 at rho=1,pi restores peak tetramer .0003279173,.0028246427,.0243926046,.0328690076 respectively (leading order-six coefficient still vanishes since diagonal disorder cannot contribute at minimum order). M=8 common receiver, two monomers initially at each site: independent merge-only-plus-hopping shortest-path recursion gives leading order-ten probability coefficient 9.15511571498e-12 at pi, versus order-six 2.39996757e-40 for M=4. Minimum order is M+2 by occupied-site and cluster count arguments, so reverse fusion omitted in that recursion legitimately. This latter coefficient is numerical only.

Max probability norm error 1.60e-14, absolute total energy drift 2.92e-14, count ledger error 6.40e-14. Direct symmetry commutator errors T 0, U 1.26e-15; initial symmetry errors T 0, U 3.67e-16. Three independently computed dense-eigenbasis propagations at five times agree in state norm with sparse expm_multiply to max 7.11e-14. Refinement endpoint difference <1e-9. No independent CI receipt. No local total energy current asserted: the common cavity is nonlocal in the effective model, and global energy is conserved by time independence. For a lab discriminator, calibrate synthetic phase by one-charge loop, separately measure cavity versus local emission overlap, prepare four separated particles and measure size-resolved cluster formation and emitted mode records. Perturb one site energy independently. Common-mode idealization, external flux, fixed charge-additive hopping, bosonic species ansatz, small geometry, finite mode receiver and no lab or microscopic binding law are major limitations. Higher-dimensional exchange statistics not independently varied; this is a square-loop test, not a fermionic exchange theorem. No independent logarithmic or zeta spectrum emerged.

Manager handoff: AS51's which-path obstruction is NOT generic once local emission records are erased: mobile tetramer is exactly dark in the symmetric pure-cavity pi-flux setting; both local receiver leakage and site detuning restore it. M=8 counterexample isolates symmetry rather than prime arithmetic. Next test if a local microscopic propagating receiver can realize an approximate common mode without imposing it, and derive its finite travel-time/bandwidth leakage. Do not extrapolate to universal arithmetic. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for analytic M=4 result and local execution; M=8 evidence numerical. No new fundamental law or decisive broader RH-as-physics falsification, no notification, schedules unchanged.

## Reproduction (compact transcription of executed as52.py and as52extra.py, as52n8.py)

Run with OPENBLAS_NUM_THREADS=1 python as52.py. Columns: state count, coefficient, witness, four peak constituent fractions, four final fractions, norm/energy/count errors.

~~~python
import numpy as np
from itertools import product
from functools import lru_cache
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh
from math import sqrt,pi
from cmath import exp
from collections import defaultdict
@lru_cache(None)
def comp(k,n):
 if k==1:return ((n,),)
 return tuple((a,)+b for a in range(n+1) for b in comp(k-1,n-a))
@lru_cache(None)
def states(m):
 S=[]
 for n4 in range(2):
  for n3 in range(2):
   for n2 in range(3):
    n1=4-4*n4-3*n3-2*n2
    if n1<0:continue
    k=n1+n2+n3+n4
    for cs in product(*(comp(4,n) for n in (n1,n2,n3,n4))):
     c=tuple(v for z in cs for v in z)
     S.extend((c,b) for b in comp(m,4-k))
 return tuple(S)
def build(flux,rho,B,omega,J=.30,g=.42,W=.38,dis=None):
 m=4 if rho==0 else 1 if rho==1 else 5
 S=states(m);ix={s:i for i,s in enumerate(S)};N=len(S);r=[];col=[];v=[]
 F=np.zeros((N,4));Q=np.zeros(N);C=np.zeros(N)
 def add(i,j,w):r.append(i);col.append(j);v.append(w)
 for i,(c,b) in enumerate(S):
  cs=np.array(c).reshape(4,4);F[i]=cs.sum(1)*np.arange(1,5)/4;Q[i]=sum(b);C[i]=sum(c)
  add(i,i,-np.dot(B,cs.sum(1))+np.dot(omega,b)+(np.sum(cs*np.arange(1,5)[:,None]*dis) if dis is not None else 0))
  for n in range(1,5):
   for x in range(4):
    a=(n-1)*4+x
    if not c[a]:continue
    y=(x+1)%4;d=(n-1)*4+y;cc=list(c);cc[a]-=1;cc[d]+=1
    j=ix[tuple(cc),b];w=-J/n*sqrt(c[a]*(c[d]+1))*np.exp(1j*n*flux/4)
    add(j,i,w);add(i,j,w.conjugate())
  for x in range(4):
   for a in range(1,4):
    for z in range(a,5-a):
     if a+z>4:continue
     aa=(a-1)*4+x;zz=(z-1)*4+x;d=(a+z-1)*4+x
     if c[aa]<(2 if aa==zz else 1) or not c[zz]:continue
     cc=list(c);fac=sqrt(cc[aa]);cc[aa]-=1;fac*=sqrt(cc[zz]);cc[zz]-=1;fac*=sqrt(cc[d]+1);cc[d]+=1
     if aa==zz:fac/=sqrt(2)
     modes=[(x,1.)] if rho==0 else [(0,1.)] if rho==1 else [(x,sqrt(1-rho)),(4,sqrt(rho))]
     for k,f in modes:
      bb=list(b);bb[k]+=1;j=ix[tuple(cc),tuple(bb)];w=g*fac*f*sqrt(bb[k]);add(j,i,w);add(i,j,w)
  if rho<1:
   for x in range(4):
    y=(x+1)%4
    if b[x]:
     bb=list(b);bb[x]-=1;bb[y]+=1;j=ix[c,tuple(bb)];w=-W*sqrt(b[x]*(b[y]+1));add(j,i,w);add(i,j,w)
 H=coo_matrix((v,(r,col)),shape=(N,N)).tocsr();D=H-H.getH();assert not D.nnz or max(abs(D.data))<1e-13
 assert np.max(abs(F.sum(1)-1))==0 and np.max(abs(Q+C-4))==0
 x=np.zeros(N,complex);x[ix[(1,)*4+(0,)*12,(0,)*m]]=1
 return H,x,F,Q,C,S
def run(flux,rho,B,omega,dis=None,nt=81,prop=True):
 H,x,F,Q,C,S=build(flux,rho,B,omega,dis=dis);target=F[:,3]>0;off=H-diags(H.diagonal());y=x.copy()
 for d in range(1,7):
  y=off@y/d
  if d<6:assert np.linalg.norm(y[target])<1e-14
 coeff=np.linalg.norm(y[target])**2
 witness=0.
 if rho<1:
  b=(0,1,1,1)+(0,)*(len(S[0][1])-4);c=(0,)*15+(1,);j=S.index((c,b));witness=abs(y[j])**2
 if not prop:return np.array([len(S),coeff,witness])
 Z=expm_multiply(-1j*H,x,start=0,stop=16,num=nt);p=abs(Z)**2;f=p@F;E=np.einsum('ti,ti->t',Z.conj(),(H@Z.T).T).real
 errors=[max(abs(p.sum(1)-1)),max(abs(E-E[0])),max(abs(p@(Q+C)-4))];assert max(errors)<1e-9
 return np.r_[len(S),coeff,witness,f.max(0),f[-1],errors]
rng=np.random.default_rng(521203);B=1.2*np.arange(4);rows={};gold=2*pi/((1+sqrt(5))/2)**2
for rho in [0.,.5,1.]:
 m=4 if rho==0 else 1 if rho==1 else 5
 for flux in [0.,pi/2,pi,gold,2*pi]:
  key=f'rho{rho}_flux{flux:.8f}';rows[key]=run(flux,rho,B,np.full(m,1.2));print(key,rows[key])
for p in [.5,1.5,2.]:
 key=f'power{p}';rows[key]=run(pi,.5,1.2*np.arange(4)**p,np.full(5,1.2));print(key,rows[key])
for j in range(6):
 key=f'rand{j}';rows[key]=run(rng.uniform(0,2*pi),.5,np.r_[0,np.cumsum(rng.uniform(.6,1.8,3))],rng.uniform(.8,1.6,5),rng.uniform(-.3,.3,4));print(key,rows[key])
key='refine';rows[key]=run(pi,.5,B,np.full(5,1.2),nt=161);print(key,rows[key])
a=rows['rho0.5_flux3.14159265'];assert max(abs(rows[key][7:11]-a[7:11]))<1e-9
for rho in [0.,.5]:
 ws=[v[2] for k,v in rows.items() if k.startswith(f'rho{rho}_')];assert min(ws)>0 and max(ws)/min(ws)-1<1e-12
scans=np.array([run(f,1.,B,np.array([1.2]),prop=False) for f in np.linspace(0,2*pi,65)])
print('scan shared min max',scans[:,1].min(),scans[:,1].max(),'flux',np.linspace(0,2*pi,65)[scans[:,1].argmin()]);print('errors',np.max(np.array(list(rows.values()))[:,-3:],axis=0))
rng=np.random.default_rng(521204);rows=[]
for p in [.5,1.,1.5,2.]:
 z=run(pi,1.,1.2*np.arange(4)**p,np.array([1.2]));rows.append(z);print('shared_power',p,z[1],z[4:7])
for i in range(6):
 b=np.r_[0,np.cumsum(rng.uniform(.6,1.8,3))];w=np.array([rng.uniform(.8,1.6)]);z=run(pi,1.,b,w);rows.append(z);print('shared_random_uniform',i,z[1],z[4:7]);assert z[6]<1e-24
for delta in [.01,.03,.1,.3]:
 z=run(pi,1.,B,np.array([1.2]),np.array([delta,0.,0.,0.]));rows.append(z);print('shared_break',delta,z[1],z[6],z[10]);assert z[6]>1e-8
H,x,F,Q,C,S=build(pi,1.,B,np.array([1.2]));ix={s:i for i,s in enumerate(S)};N=len(S);T=np.zeros((N,N),complex);U=T.copy()
for i,(c,b) in enumerate(S):
 cs=np.array(c).reshape(4,4);t=np.roll(cs,1,axis=1);r=cs[:,[0,3,2,1]];phase=np.exp(1j*pi/2*np.sum(r*np.arange(1,5)[:,None]*np.arange(4)))
 T[ix[tuple(t.flat),b],i]=1;U[ix[tuple(r.flat),b],i]=phase
A=H.toarray();print('symmetry errors',np.max(abs(A@T-T@A)),np.max(abs(A@U-U@A)),np.max(abs(T@x-x)),np.max(abs(U@x+x)))
assert max(np.max(abs(A@T-T@A)),np.max(abs(A@U-U@A)),np.max(abs(T@x-x)),np.max(abs(U@x+x)))<1e-12
v=(F[:,3]>0).astype(float)/2;assert abs(np.linalg.norm(v)-1)<1e-15;assert np.linalg.norm(T@v-v)<1e-13 and np.linalg.norm(U@v-v)<1e-13
for flux,rho in [(pi,1.),(pi,.5),(0.,1.)]:
 m=1 if rho==1 else 5;H,x,F,Q,C,S=build(flux,rho,B,np.full(m,1.2));a,V=eigh(H.toarray());t=np.array([0,1.1,5.,11.,16.]);Y=(V@(np.exp(-1j*a[:,None]*t)*(V.conj().T@x)[:,None])).T
 Z=np.array([expm_multiply(-1j*H*u,x) for u in t]);err=np.max(np.linalg.norm(Y-Z,axis=1));print('independent solver',flux,rho,err);assert err<1e-11
print('extra max errors',np.max(np.array(rows)[:,-3:],axis=0))
for M in (4,8):
 d={(M//4,)*4+(0,)*(4*(M-1)):1.+0j}
 for order in range(1,M+3):
  out=defaultdict(complex)
  for c,amp in d.items():
   b=M-sum(c)
   for n in range(1,M+1):
    for x in range(4):
     a=(n-1)*4+x
     if not c[a]:continue
     for s in (-1,1):
      z=(n-1)*4+(x+s)%4;cc=list(c);cc[a]-=1;cc[z]+=1
      out[tuple(cc)]+=amp*(-.3/n)*sqrt(c[a]*(c[z]+1))*exp(1j*s*n*pi/4)/order
   for x in range(4):
    for n in range(1,M):
     for j in range(n,M-n+1):
      a=(n-1)*4+x;z=(j-1)*4+x;q=(n+j-1)*4+x
      if c[a]<(2 if a==z else 1) or not c[z]:continue
      cc=list(c);fac=sqrt(cc[a]);cc[a]-=1;fac*=sqrt(cc[z]);cc[z]-=1;fac*=sqrt(cc[q]+1);cc[q]+=1
      if a==z:fac/=sqrt(2)
      out[tuple(cc)]+=amp*.42*fac*sqrt(b+1)/order
  d=out
  v=sum(abs(a)**2 for c,a in d.items() if sum(c[-4:]))
  print(M,order,len(d),v)
 if M==8:assert v>1e-30
~~~
