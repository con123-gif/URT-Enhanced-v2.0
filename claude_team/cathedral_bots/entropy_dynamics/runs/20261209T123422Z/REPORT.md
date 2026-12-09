# Entropy dynamics 20261209T123422Z — compact Gauss ring, density response and electric-center entropy
CONDITIONAL finite canonical construction; executed local certificate, no physical gate closure. Manager replay requested. No RH work.

## Provenance and continuity
Read AGENTS.md blob a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and relevant RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd; the established H64 reversible parity law and covariant amplitude-not-probability distinction remain constraints. All seven specified Dec8 archives were read in earlier runs and remain unchanged in scratch. Private title search recovered latest own 053434Z checkpoint (also public commit 17616930b896cdf038b52cb505a755ec6b47dfdd), 033203Z and early checkpoints. No newer entropy worker checkpoint recovered. Manager 120921Z private REPORT explicitly assigns spatial flux-resolved entanglement and fixed-total-charge compressibility in the earlier quantum Gauss model; read the assignment and exact two-ray/depletion result. Read latest sibling control_law 122050Z (cyclic contact and coherent recoil), energy_exchange 114841Z (parent–antiatom exchange), source_interactions 121431Z (spectator screening and transfer), hidden_selector 114335Z (non-RWA neutral pair). No duplication of their Markov or scattering studies; no complete historical/CI reconciliation. Original NOV7 source exact Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py; execute pinned geometry prefix with frozen Delta and eta omitted. No measured or target inputs. Latest run resumes prior two-site OPEN gauge quantum model, now adds genuine cycle flux and spatial response. No schedule or original source edits.

## 1. Constructive compact-cycle Hamiltonian
Retain full dimension-five native vertex band at stiffness 2 and both native hidden quartets (mu=18,16). T_aij=sum_f P_fa (C Plinear U)_fi (C Plinear U)_fj with actual NOV7 K eigenspace U and hidden eigenframes P. Retain opposite species with charge +N and -N, N=1 or 2, over L sites in a periodic ring; L=2 has two distinct parallel oriented links (not an open edge), L=3 is triangular ring; actual N_clock=24 not yet computed. As in 053434Z: conditional canonical time, particle-only RWA, declared unit electric inertia, equal stripped gains and complex oscillator normalizations, local omega=sqrt(2+2r²), Omega_a=sqrt(mu_a+2r²), r=pi/e. Each species basis for N=1 is L*5 particle modes; N=2 is C(5L+1,2) normalized pair modes plus 8L single hidden modes. One-body bosonic lift uses exact Fock square roots. Pair portal B from same-site T/omega, factors sqrt2 or 2 for same or different polarizations. Cubic -B/(2sqrt(Omega)) plus adjoint; contact B†B/4. Shared neutral statically eliminated oscillator gives sum_{site,a}(1/4-1/(2mu_a)) W_a², W_a=sum_species a†T_a a/omega. This literal operator square is a conditional ordering; no neutral mediator dynamics retained. Same expression and vacuum convention across N=1 and 2; E0=0 with empty matter and all e=0. The signed local charge is q_j=Q_j+−Q_j−, sum=0; total occupation proxy n_j=Q_j++Q_j−, sum=2N, conserved only in this particle RWA. Hopping along each edge forward is -r²/(2omega) and -r²/(2Omega_a) for each retained vertex/hidden mode respectively, dressed by an integer rotor shift of charge ±1 or ±2.

Exact Gauss quantization: choose ell=e_{L-1} in Z, e_j=ell+sum_{a<=j}q_a. Each state is matter times its electric edge label. Forward hop of signed charge c along j->j+1 changes e_j by -c (only j=L-1 changes ell by -c). All onsite terms preserve local q. E_e=(1/2)sum_j e_j², using declared unit inertia. Truncate |e_j|<=F on EVERY link, a translation-preserving Galerkin projection, not flux resetting. Verify each nonzero elementary hop shifts exactly its associated edge and no other, all Gauss equations, Hermiticity, onsite charge, fixed N. The boundary cutoff controls F=2,3; no continuum extrapolation or physical stiffness identification.

A constant phase inserted on the closing link is conjugate to the zero phase Hamiltonian by U_phi=diag(exp(i phi e_{L-1})); every matrix element carries exp(i phi delta e_{L-1}). This exact equivalence survives the electric cutoff, verified on complex probe in each model at native declared theta. It is an operator equivalence on a DYNAMICAL rotor, not a statement that fixed classical holonomy is gauge trivial: states/observables must transform together. A selected holonomy requires a physical rotor potential or preparation; a static golden twist cannot independently select occupation in this model. The ring makes the actual electric center nontrivial even without imposed twist.

## 2. Density response and positive local constrained stiffness (constructive)
For fixed N let D=n_0−2N/L. H(h)=H+hD. The variational lowest energy E(h) is concave since it is an infimum of affine functions of h. For a simple isolated ground |g>, v=(D-<D>)g and A=H−E on its orthogonal complement give exact chi=−E''(0)=2<v,A^{-1}v>. If variance <v,v>>0 then chi>0. Cauchy-Schwarz implies chi >= 2 Var(D)^2/<v,A v>. For a smooth nondegenerate branch this yields locally positive constrained density cost: Legendre convex F(d)=sup_h[E(h)−hd] with F''(d0)=1/chi, where d=<D>. It is the convexified ensemble constrained energy; no arbitrary new density coefficient is inserted. This only describes transfer of density between sites at FIXED total N, not a thermodynamic bulk compressibility or spontaneous local density stabilization. Numerically eigsh residual <1e−6 (not certified isolation or exact eigenvalue enclosures); N=1 first roots degenerate, so simple-root theorem not applied there. N=2 diagnostic roots isolated numerically.

L=2,F=2,N=2 Hilbert dimension 20789: ground energy 6.94189856417, numerical gap .00187223, variance 1.09152453. Centered differences h=.02,.01 give local chi 2.24325935,2.24341093. F=3 dimension 30871, chi 2.24075716,2.24090785. L=3,F=2 dimension 79782, chi 3.22867971,3.22898036; site-density means equal 2N/L. Thus reciprocal local inverse response ~.4458 (L2) or .3097 (L3) in declared dimensionless units; no temperature. Positive finite inhomogeneity stiffness and nonzero spatial density variance coexist, rather than requiring a stipulated incompressible unit-density chain.

Distinct repair/control: signed charge density q0 vs total density n0. Exact electrostatic inequality sum_j q_j²=sum_j(e_j−e_{j−1})²<=4sum_j e_j², so E_e>=sum q_j²/8 in unit inertia. For L=2,N=2,F=2, compute f-sum denominators and chi lower bound (exact formula, numerical inputs). Total variance 1.09152453, f-sum 1.07784294, bound 2.21075958; signed variance .73445805, f-sum 1.07784294, bound 1.00094105. Signed chi 1.00887412, smaller than total chi. The electric term therefore supplies a real signed-charge stiffness direction, but neutral amplitude density has no direct electrostatic bound. Compare varying paired charge across identical operators (N=0,1,2) instead of fixed-N susceptibility: E2−2E1+E0 is −.21607847 (L2,F2), −.21677037 (L2,F3), −.15600039 (L3,F2). At this dilute count, additional neutral pair lowers incremental energy, not a positive bulk particle-number curvature. This finite binding result does not determine a thermodynamic compressibility or a wall tension. It separates the constructive local response from the unproved global stabilization.

## 3. Actual electric-center entanglement and hidden production
In the site-0 bipartition copy the adjacent boundary electric labels c=(e_{L-1},e0) to both sides of an isometric embedding. Left carries c plus both local matter Fock occupations; right carries complete electric e and both remaining occupations (redundant copies fix center). Each Gauss basis state maps injectively to a distinct left-right pair. For pure global psi, rho_left is block diagonal by c; its von Neumann entropy splits exactly S_left=H(p_c)+sum_c p_c S(rho_left|c). Calculate probability distribution and block eigenvalues, verify total trace and nonnegative within-center entropy up to numerical precision. This is a specified electric-center extended-algebra entropy, not a unique physical coarse graining or global entropy production. Entire system stays pure under H. At the L=2,F=2 ground, center entropy 1.99644323, total 4.39679555, within-center 2.40035232 nats; for F3 2.00025409,4.40057258,2.40031849. L3 F2 gives 1.73352341,3.84871737,2.11519396. The matter-only trace would be different.

Four preparations at each ring/cutoff: dark-dark at same site (native circular pair annihilation T(d,d)=0), separated dark, two hidden P3, two hidden P5. Exact sparse expm_multiply over t=0..12 in unit sampling; check norms within 1e−8 and energies within 1e−7 for every state and sample. L2 F2 dark-dark time-end mean P3/P5 3.92349e−7,.000132602; final center entropy 1.98277, within .871206. L2 F3 dark-dark max P3/P5 3.99474e−7,.000135705; L3 F2 dark-dark max 1.44094e−7,.0000228222. Static neutral contact enables genuine hidden conversion and entanglement within this autonomous model; small transient hidden populations are not stationary odds. Initial hidden preparations remain distinct, e.g. L3 P3 initial P3 one then .998444; P5 initial P5 one then .925474. Ground at both L2 cutoffs favors P3; L3 ground 2.05715e−6 P3 and 2.21002e−7 P5. No state-selection theorem: pure unitary has no entropy-producing unique attractor. Entropy and populations are descriptive finite-time observables, not target comparison.

## 4. Next repair and manager handoff
Replay code and check charge-density response distinction; locally positive constrained stiffness is a useful mechanism but is neither asymptotic bulk repulsion nor selected hidden bias. Need genuinely derived electric inertia and physical local charge; lift truncation from L=2,3 toward actual 24 clock, add full non-RWA neutral annihilation/recoil and all interacting bands, compute many-density convex energy at fixed physical conserved charge. A scalable repair is symmetry-adapted total momentum plus relative coordinates and electric strings, adding virtual neutral source self-energy with explicit projection and controlled residual; compare charge-changing neutral pair channels with hidden_selector and actual Gauss representation rather than treating RWA neutral particle number as physical conservation. Compute density derivative in the SAME microscopic ensemble/transfer without grafting a fitted quartic or resetting environment. Independently justify thermodynamic preparation and entropy observable. No absolute electromagnetic normalization, actual native stationary bias, wall tension, or physical gate closure. Manager independent audit not performed. No user notification candidate.

## Reproduction and exact outputs
From repo checkout, git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py in scratch. Save the following code as entropy_ring_response.py. Python numpy 2.3.5 scipy 1.17.0; run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u entropy_ring_response.py nov7.py and same with final argument response. Both local executions exited zero, all reached assertions passed. Main run began before adding the response-only branch (default code path unchanged). Eigenspace orientation and final digits can differ between libraries; no interval certification. Source hash in script. Code SHA256 0cd9561e99c8d8080dd13b12c835ed6d2ebae73c92001d7248bc3672dc47cc11.

```python
"""Conditional NOV7 low-band Gauss ring response. See report for hypotheses.
OPENBLAS_NUM_THREADS=1 python -u entropy_ring_response.py nov7.py
"""
import hashlib,sys
from pathlib import Path
from itertools import combinations_with_replacement
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix,diags,eye,kron,coo_matrix
from scipy.sparse.linalg import eigsh,expm_multiply
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
assert 'Delta' not in s and 'eta' not in s
ix=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)]
w,U=eigh(K);U=U[:,abs(w-2)<1e-9];assert U.shape[1]==5
P=np.column_stack([eigh(s['P'+str(k)])[1][:,-4:] for k in (3,5)])
R=s['C']@s['Plinear']@U;T=np.einsum('fa,fi,fj->aij',P,R,R)
r=s['r'];d=5;mu=np.repeat([18.,16.],4)
omega=np.sqrt(2+2*r*r);Om=np.sqrt(mu+2*r*r)
g=s['geom']['dodecahedron'];V=np.zeros((50,5));V[g['v_offset']:g['v_offset']+g['V']]=s['whiten'](s['harmonic_moments'](g['points'])[:,3:])
dark=U.T@(V[:,0]+1j*V[:,1])/np.sqrt(2)
assert abs(np.linalg.norm(dark)-1)<1e-10 and np.linalg.norm(np.einsum('aij,i,j->a',T,dark,dark))<1e-12
def ent(p):
 p=np.asarray(p);p=p[p>1e-15];return -p@np.log(p)

def build(L,N,F,response_only=False):
 n=L*d;pair=list(combinations_with_replacement(range(n),N));npair=len(pair)
 nb=npair+(8*L if N==2 else 0)
 lookup={ij:i for i,ij in enumerate(pair)}
 occ=np.array([np.bincount(ij,minlength=n) for ij in pair])
 Q=occ.reshape(npair,L,d).sum(2)
 if N==2:Q=np.vstack([Q,np.repeat(2*np.eye(L,dtype=int),8,axis=0)])
 read=np.r_[np.zeros(npair,int),np.tile(np.repeat([1,2],4),L) if N==2 else []]
 def lift(A):
  H=np.zeros((nb,nb))
  for j,num in enumerate(occ):
   for u,v in zip(*np.where(abs(A)>1e-14)):
    if not num[v]:continue
    a=num.copy();a[v]-=1;coef=np.sqrt(num[v]*(a[u]+1));a[u]+=1
    H[lookup[tuple(np.repeat(np.arange(n),a))],j]+=coef*A[u,v]
  return H
 B=np.zeros((L*8,nb));onsite=np.diag(np.r_[np.full(npair,N*omega),np.tile(Om,L) if N==2 else []])
 if N==2:
  for j,(i,k) in enumerate(pair):
   if i//d==k//d:B[8*(i//d):8*(i//d+1),j]=T[:,i%d,k%d]/omega*(np.sqrt(2) if i==k else 2)
  C=np.zeros_like(onsite);C[npair:,:]=-B/(2*np.sqrt(np.tile(Om,L))[:,None])
  onsite+=B.T@B/4+C+C.T
 I=eye(nb,format='csr')
 base=kron(csr_matrix(onsite),I)+kron(I,csr_matrix(onsite))
 for j in range(L):
  for a in range(8):
   A=np.zeros((n,n));A[j*d:(j+1)*d,j*d:(j+1)*d]=T[a]/omega
   D=csr_matrix(lift(A));W=kron(D,I)+kron(I,D)
   base+=(.25-1/(2*mu[a]))*(W@W)
 q=(Q[:,None,:]-Q[None,:,:]).reshape(-1,L)
 den=(Q[:,None,:]+Q[None,:,:]).reshape(-1,L)
 assert np.all(q.sum(1)==0) and np.all(den.sum(1)==2*N)
 c=base.tocoo();assert np.max(abs((q[c.row]-q[c.col])*c.data[:,None]),initial=0)<1e-11
 # Full electric cut |e_j|<=F on EVERY link, preserving translations.
 E=np.arange(-F,F+1)[:,None,None]+np.cumsum(q,axis=1)[None,:,:]
 allowed=np.max(abs(E),axis=2)<=F
 index=np.full(allowed.shape,-1,int);index[allowed]=np.arange(allowed.sum())
 es=E[allowed];ell,mat=np.where(allowed);Nmat=nb**2
 assert np.all(es-np.roll(es,1,axis=1)==q[mat])
 electric=np.sum(es**2,axis=1)/2;dim=len(mat)
 row=[];col=[];data=[]
 def add(M,shift,edge=None,charge=None):
  M=M.tocoo()
  for i in range(2*F+1):
   j=i+shift
   if j<0 or j>2*F:continue
   rr=index[j,M.row];cc=index[i,M.col];ok=(rr>=0)&(cc>=0)
   rr=rr[ok];cc=cc[ok];row.extend(rr);col.extend(cc);data.extend(M.data[ok])
   if edge is not None:
    de=es[rr]-es[cc];assert np.all(de[:,edge]==-charge)
    assert np.all(np.delete(de,edge,axis=1)==0)
 add(base,0)
 for j in range(L):
  k=(j+1)%L
  for pcharge in (1,2) if N==2 else (1,):
   A=np.zeros((n,n));A[k*d:(k+1)*d,j*d:(j+1)*d]=-r*r/(2*omega)*np.eye(d)
   hop=lift(A) if pcharge==1 else np.zeros((nb,nb))
   if pcharge==2:
    for a in range(8):hop[npair+8*k+a,npair+8*j+a]=-r*r/(2*Om[a])
   for sign,M in [(1,kron(csr_matrix(hop),I)),(-1,kron(I,csr_matrix(hop)))]:
    charge=sign*pcharge;shift=-charge if j==L-1 else 0
    add(M,shift,j,charge);add(M.T,-shift,j,-charge)
 H=coo_matrix((data,(row,col)),shape=(dim,dim)).tocsr()+diags(electric)
 assert np.max(abs((H-H.T).data),initial=0)<1e-11
 # Twist in a single link is a diagonal unitary conjugation in rotor basis.
 phase=np.exp(1j*s['theta']*es[:,-1]);co=H.tocoo()
 twisted=coo_matrix((co.data*phase[co.row]*phase[co.col].conj(),(co.row,co.col)),shape=H.shape).tocsr()
 x=np.sin(np.arange(dim)*.37)+1j*np.cos(np.arange(dim)*.29)
 assert np.linalg.norm(twisted@(phase*x)-phase*(H@x))/np.linalg.norm(x)<1e-10
 f3=((read[:,None]==1).astype(float)+(read[None,:]==1).astype(float)).ravel()[mat]/2
 f5=((read[:,None]==2).astype(float)+(read[None,:]==2).astype(float)).ravel()[mat]/2
 # Site 0 matter plus copied adjacent electric center labels.
 def split(i):
  if i<npair:
   v=pair[i];return tuple(k for k in v if k//d==0),tuple(k for k in v if k//d!=0)
  h=i-npair;return ((n+h,) if h//8==0 else ()),((n+h,) if h//8!=0 else ())
 spl=[split(i) for i in range(nb)]
 left={};right={};aa=[];bb=[]
 for (i,j),e in zip(zip(mat//nb,mat%nb),es):
  center=(int(e[-1]),int(e[0]))
  a=(center,spl[i][0],spl[j][0]);b=(tuple(e),spl[i][1],spl[j][1])
  aa.append(left.setdefault(a,len(left)));bb.append(right.setdefault(b,len(right)))
 aa=np.array(aa);bb=np.array(bb)
 assert len(set(zip(aa,bb)))==dim
 center,ci=np.unique(es[:,[-1,0]],axis=0,return_inverse=True)
 blocks=[np.array([i for a,i in left.items() if a[0]==tuple(c)]) for c in center]
 def measure(x):
  p=abs(x)**2;pc=np.bincount(ci,weights=p,minlength=len(center))
  A=coo_matrix((x,(aa,bb)),shape=(len(left),len(right))).tocsr()
  ev=[]
  for idx in blocks:
   M=A[idx,:];v=np.linalg.eigvalsh((M@M.conj().T).toarray());ev.extend(v)
  assert abs(sum(ev)-1)<1e-8
  S=ent(ev);Sc=ent(pc);assert S+1e-8>=Sc
  return np.array([f3@p,f5@p,electric@p,Sc,S,S-Sc,den[mat,0]@p])
 print('MODEL L,N,F,dim,nnz',L,N,F,dim,H.nnz,flush=True)
 def ground(H,v0=None,k=1):
  if v0 is None:v0=np.cos(np.arange(dim)*.127)+np.sin(np.arange(dim)*.043)
  v,u=eigsh(H,k=k,which='SA',v0=v0,tol=2e-9,ncv=max(30,2*k+1))
  i=np.argsort(v);v=v[i];u=u[:,i]
  assert np.max(np.linalg.norm(H@u-u*v,axis=0))<1e-6
  return v,u
 vals,vec=ground(H,k=3);z=vec[:,0]
 # Translation-symmetric density in nondegenerate ground and fixed N.
 print('GROUND first roots',vals.tolist(),'observables P3 P5 electric centerS totalS withinS site-density',measure(z).tolist(),flush=True)
 D=den[mat,0]-2*N/L
 mean=np.dot(z*z,D);variance=np.dot(z*z,D*D)-mean**2
 print('density mean-centered variance',mean,variance,flush=True)
 # Positive susceptibility = -E''(0); finite differences via variational ground.
 for h in (.02,.01):
  ep=ground(H+diags(h*D),z)[0][0];em=ground(H-diags(h*D),z)[0][0]
  print('site-field',h,'E(+),E(-),chi',(ep,em,-(ep+em-2*vals[0])/h**2),flush=True)
  assert ep+em<=2*vals[0]+1e-7
 if response_only:
  # Independent exact electrostatic lower bound on signed charge density:
  # q_j=e_j-e_{j-1}; sum q_j^2 <= 4 sum e_j^2.
  assert np.min(electric-np.sum(q[mat]**2,axis=1)/8)>=-1e-12
  for name,density in [('total',D),('signed',q[mat,0].astype(float))]:
   m=(z*z)@density;v=(density-m)*z
   var=v@v;fs=v@(H@v-vals[0]*v)
   assert var>0 and fs>0
   print('response',name,'mean variance fsum rigorous-form lower bound for isolated root',m,var,fs,2*var**2/fs,flush=True)
   for h in (.02,.01):
    ep=ground(H+diags(h*density),z)[0][0];em=ground(H-diags(h*density),z)[0][0]
    print('response',name,'h chi',h,-(ep+em-2*vals[0])/h**2,flush=True)
  return vals[0]
 if N==2:
  def pv(u,j):
   v=np.zeros(nb,complex)
   for k,(i0,i1) in enumerate(pair):
    if i0//d==i1//d==j:v[k]=u[i0%d]*u[i1%d]*(1 if i0==i1 else np.sqrt(2))
   return v
  v=pv(dark,0);v1=pv(dark,1);h3=np.eye(nb)[npair];h5=np.eye(nb)[npair+4]
  states=[]
  for a,b in [(v,v),(v,v1),(h3,h3),(h5,h5)]:
   x=np.zeros(dim,complex);p=np.kron(a,b);idx=index[F];ok=idx>=0
   x[idx[ok]]=p[ok]
   if abs(np.linalg.norm(x)-1)<1e-10:states.append(x)
  Z=np.column_stack(states)
  steps=expm_multiply(-1j*H,Z,start=0,stop=12,num=13,endpoint=True)
  en=np.real(np.sum(Z.conj()*(H@Z),axis=0))
  assert np.max(abs(np.sum(abs(steps)**2,axis=1)-1))<1e-8
  assert np.max(abs(np.array([np.real(np.sum(x.conj()*(H@x),axis=0)) for x in steps])-en))<1e-7
  for k in range(Z.shape[1]):
   out=np.array([measure(x[:,k]) for x in steps])
   print('trajectory',k,'start',out[0].tolist(),'finish',out[-1].tolist(),'max P3/P5',out[:,:2].max(0).tolist(),'max within-center S',out[:,5].max(),flush=True)
 return vals[0]

print('geometry',omega,Om.tolist(),'r',r,'dark norm',np.linalg.norm(dark),flush=True)
if len(sys.argv)>2 and sys.argv[2]=='response':
 build(2,2,2,True)
else:
 for L,F in [(2,2),(2,3),(3,2)]:
  a=build(L,1,F);b=build(L,2,F)
  # Vacuum normally ordered E0=0 (zero electric sector); paired charge varying.
  print('neutral paired-charge second difference L,F,E1,E2,E2-2E1',L,F,a,b,b-2*a,flush=True)
print('ALL REACHED ASSERTIONS PASSED; conditional low-band ring model')
```

Main exact local stdout:
```text
geometry 2.1613448161062814 [4.54658238835606, 4.54658238835606, 4.54658238835606, 4.54658238835606, 4.321042861869053, 4.321042861869053, 4.321042861869053, 4.321042861869053] r 1.1557273497909217 dark norm 1.0
MODEL L,N,F,dim,nnz 2 1 2 450 9650
GROUND first roots [3.578988518777222, 3.578988518777229, 3.5790468140408653] observables P3 P5 electric centerS totalS withinS site-density [0.0, 0.0, 0.26166545275716735, 1.4697743675056771, 2.356630498857653, 0.8868561313519758, 1.0000000000026303]
density mean-centered variance 2.629681082020082e-12 0.6002764173651134
site-field 0.02 E(+),E(-),chi (np.float64(3.5786850977929547), np.float64(3.5786850977929547), np.float64(1.5171049213358323))
site-field 0.01 E(+),E(-),chi (np.float64(3.578912648373387), np.float64(3.578912648373387), np.float64(1.5174080767010878))
MODEL L,N,F,dim,nnz 2 2 2 20789 1133621
GROUND first roots [6.941898564166247, 6.943770794131191, 6.944144988266607] observables P3 P5 electric centerS totalS withinS site-density [3.4288632290905332e-06, 2.3544642075482218e-07, 0.4378072016416797, 1.996443233088716, 4.396795554426457, 2.4003523213377407, 2.000000000000014]
density mean-centered variance -5.8303266275656305e-16 1.091524529803832
site-field 0.02 E(+),E(-),chi (np.float64(6.941449912295894), np.float64(6.941449912295888), np.float64(2.2432593517818233))
site-field 0.01 E(+),E(-),chi (np.float64(6.941786393619727), np.float64(6.941786393619727), np.float64(2.2434109304114713))
trajectory 0 start [0.0, 0.0, 0.0, -6.661338147750941e-16, -2.220446049250313e-16, 4.440892098500628e-16, 4.000000000000002] finish [3.923488219541117e-07, 0.00013260183186516336, 0.5292488393775417, 1.9827702528521873, 2.853975854313245, 0.8712056014610579, 1.947313726759902] max P3/P5 [3.923488219541117e-07, 0.00013260183186516336] max within-center S 0.9808523952421044
trajectory 1 start [0.0, 0.0, 2.000000000000001, -6.661338147750941e-16, 1.1102230246251564e-16, 7.771561172376098e-16, 2.000000000000001] finish [1.4500403079367167e-07, 1.945636831092694e-05, 1.9457003140176714, 2.2415825246323644, 2.619424262087124, 0.3778417374547596, 2.0] max P3/P5 [1.4500403079367167e-07, 1.945636831092694e-05] max within-center S 0.5584693128187483
trajectory 2 start [1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 4.0] finish [0.9983521949312127, 4.944427860613473e-06, 0.0071976284470771845, 0.042276247662415646, 0.5772467581239513, 0.5349705104615357, 3.0907133842087204] max P3/P5 [1.0, 4.944427860613473e-06] max within-center S 0.5349705104615357
trajectory 3 start [0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 4.0] finish [5.067132567629816e-06, 0.9673355926900364, 0.051255468733558227, 0.2922250728425188, 0.9678892739215392, 0.6756642010790204, 2.6710211176892886] max P3/P5 [5.067132567629816e-06, 1.0] max within-center S 0.6756642010790204
neutral paired-charge second difference L,F,E1,E2,E2-2E1 2 2 3.578988518777222 6.941898564166247 -0.21607847338819663
MODEL L,N,F,dim,nnz 2 1 3 650 13850
GROUND first roots [3.5789865499662485, 3.578986549966263, 3.5790448451654204] observables P3 P5 electric centerS totalS withinS site-density [0.0, 0.0, 0.2616757772160624, 1.4698020839517185, 2.3600883405928363, 0.8902862566411178, 0.999999999959695]
density mean-centered variance -4.030578519292541e-11 0.6002755667258869
site-field 0.02 E(+),E(-),chi (np.float64(3.5786831312637886), np.float64(3.578683131263794), np.float64(1.5170935122865714))
site-field 0.01 E(+),E(-),chi (np.float64(3.5789106801333164), np.float64(3.5789106801333164), np.float64(1.5173966586434773))
MODEL L,N,F,dim,nnz 2 2 3 30871 1681991
GROUND first roots [6.941202732929298, 6.9430746342955105, 6.94344894416519] observables P3 P5 electric centerS totalS withinS site-density [3.4315279178482942e-06, 2.3577045501812628e-07, 0.43973602896613445, 2.0002540881934943, 4.400572579727171, 2.4003184915336764, 2.0000000000000173]
density mean-centered variance -1.7241181058184196e-16 1.091362278939047
site-field 0.02 E(+),E(-),chi (np.float64(6.940754581497022), np.float64(6.940754581497027), np.float64(2.2407571613669575))
site-field 0.01 E(+),E(-),chi (np.float64(6.941090687536793), np.float64(6.941090687536796), np.float64(2.240907850072915))
trajectory 0 start [0.0, 0.0, 0.0, -6.661338147750941e-16, -2.220446049250313e-16, 4.440892098500628e-16, 4.000000000000002] finish [3.9947433904682084e-07, 0.00013570460334080207, 0.5428458230076608, 1.9426439098274126, 2.8410693650722676, 0.898425455244855, 2.008421058410071] max P3/P5 [3.9947433904682084e-07, 0.00013570460334080207] max within-center S 0.953671463096031
trajectory 1 start [0.0, 0.0, 2.000000000000001, -6.661338147750941e-16, 1.1102230246251564e-16, 7.771561172376098e-16, 2.000000000000001] finish [1.396497715024151e-07, 2.1472086428576888e-05, 2.1612075597204945, 2.0335668443493153, 2.306428768060411, 0.27286192371109586, 2.000000000000003] max P3/P5 [1.396497715024151e-07, 2.1472086428576888e-05] max within-center S 0.579520126685777
trajectory 2 start [1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 4.0] finish [0.99834415768899, 5.058774836548482e-06, 0.007216695217700652, 0.04232716550483572, 0.577302970831983, 0.5349758053271473, 3.090645688656554] max P3/P5 [1.0, 5.058774836548482e-06] max within-center S 0.5349758053271473
trajectory 3 start [0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 4.0] finish [5.04938792643638e-06, 0.9672359265424584, 0.05083582968195285, 0.2924800831000705, 0.9653118773836207, 0.6728317942835502, 2.6695659134773893] max P3/P5 [5.04938792643638e-06, 1.0] max within-center S 0.6728317942835502
neutral paired-charge second difference L,F,E1,E2,E2-2E1 2 3 3.5789865499662485 6.941202732929298 -0.21677036700319885
MODEL L,N,F,dim,nnz 3 1 2 975 18375
GROUND first roots [3.5760597922687043, 3.576059792268709, 3.5761170009741443] observables P3 P5 electric centerS totalS withinS site-density [0.0, 0.0, 0.26693091627550986, 1.1647674246782773, 1.9124344081012, 0.7476669834229226, 0.6666666674278399]
density mean-centered variance 7.611736699298865e-10 0.5839131089259407
site-field 0.02 E(+),E(-),chi (np.float64(3.5756160995726782), np.float64(3.5755998260260458), np.float64(2.25914734671262))
site-field 0.01 E(+),E(-),chi (np.float64(3.5759478191842327), np.float64(3.5759457820114253), np.float64(2.2598334175061296))
MODEL L,N,F,dim,nnz 3 2 2 79782 3872454
GROUND first roots [6.996119190426437, 6.997454637399508, 6.9976440307861765] observables P3 P5 electric centerS totalS withinS site-density [2.0571459934221706e-06, 2.2100152816999289e-07, 0.49813357150632454, 1.7335234056756175, 3.848717366374002, 2.1151939606983845, 1.3333333333333366]
density mean-centered variance 6.77933761003884e-16 1.0471774645933856
site-field 0.02 E(+),E(-),chi (np.float64(6.995480455471119), np.float64(6.995466453497817), np.float64(3.228679709841309))
site-field 0.01 E(+),E(-),chi (np.float64(6.995958616690722), np.float64(6.995956866126449), np.float64(3.228980357015132))
trajectory 0 start [0.0, 0.0, 0.0, -6.661338147750941e-16, -2.220446049250313e-16, 4.440892098500628e-16, 4.000000000000001] finish [1.4409372023146005e-07, 2.2822228249480957e-05, 0.8521764797754467, 2.171622634880216, 2.8789199012304976, 0.7072972663502815, 1.461816393739622] max P3/P5 [1.4409372023146005e-07, 2.2822228249480957e-05] max within-center S 0.8426122803970586
trajectory 1 start [0.0, 0.0, 2.000000000000001, -6.661338147750941e-16, 1.1102230246251564e-16, 7.771561172376098e-16, 2.000000000000001] finish [5.257786427289922e-08, 8.949567694495354e-06, 2.258875782425454, 2.1828507505884214, 2.462018767181535, 0.2791680165931134, 1.299868360309623] max P3/P5 [5.257786427289922e-08, 8.949567694495354e-06] max within-center S 0.4637235061379674
trajectory 2 start [1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 4.0] finish [0.9984440961102562, 2.414459033626658e-06, 0.013484202247248918, 0.023869881032814545, 0.3861387165799568, 0.36226883554714223, 3.527206010003518] max P3/P5 [1.0, 2.414459033626658e-06] max within-center S 0.36226883554714223
trajectory 3 start [0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 4.0] finish [4.3041813855451935e-06, 0.9254736928362767, 0.1213067031134271, 0.5346475513372613, 1.0802395602170527, 0.5455920088797914, 3.063848326510385] max P3/P5 [4.3041813855451935e-06, 1.0] max within-center S 0.5455920088797914
neutral paired-charge second difference L,F,E1,E2,E2-2E1 3 2 3.5760597922687043 6.996119190426437 -0.156000394110972
ALL REACHED ASSERTIONS PASSED; conditional low-band ring model
```

Response exact local stdout:
```text
geometry 2.1613448161062814 [4.54658238835606, 4.54658238835606, 4.54658238835606, 4.54658238835606, 4.321042861869053, 4.321042861869053, 4.321042861869053, 4.321042861869053] r 1.1557273497909217 dark norm 1.0
MODEL L,N,F,dim,nnz 2 2 2 20789 1133621
GROUND first roots [6.941898564166247, 6.943770794131191, 6.944144988266607] observables P3 P5 electric centerS totalS withinS site-density [3.4288632290905332e-06, 2.3544642075482218e-07, 0.4378072016416797, 1.996443233088716, 4.396795554426457, 2.4003523213377407, 2.000000000000014]
density mean-centered variance -5.8303266275656305e-16 1.091524529803832
site-field 0.02 E(+),E(-),chi (np.float64(6.941449912295894), np.float64(6.941449912295888), np.float64(2.2432593517818233))
site-field 0.01 E(+),E(-),chi (np.float64(6.941786393619727), np.float64(6.941786393619727), np.float64(2.2434109304114713))
response total mean variance fsum rigorous-form lower bound for isolated root -5.8303266275656305e-16 1.091524529803832 1.0778429365504565 2.2107595805684497
response total h chi 0.02 2.2432593517818233
response total h chi 0.01 2.2434109304114713
response signed mean variance fsum rigorous-form lower bound for isolated root -2.168404344971009e-17 0.7344580465518683 1.0778429365504705 1.0009410533805125
response signed h chi 0.02 1.0088741527525258
response signed h chi 0.01 1.0088741232294751
ALL REACHED ASSERTIONS PASSED; conditional low-band ring model
```
