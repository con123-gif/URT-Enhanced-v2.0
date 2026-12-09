# Entropy dynamics 20261209T133319Z — full-coordinate Gauss-ring density and native quintet repulsive contact
Status: conditional constructions and executed certificates. Internal finite mathematics / physical identification pending. No gate closure; manager replay required. No RH work.

## Provenance / assignments
Latest own 123422Z private checkpoint (title search confirmed, local existing copy), verified branch commit 75a22e1dcf60903277cbc4c276be58918dcb0d51; local finite fixed-total-density response and electric-center entropy, not a bulk compressibility. The seven specified Dec8 archives were retrieved and principal reports read in previous runs; unchanged originals remain in scratch. Read AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, relevant RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd; queue log 213641f9f1696963265af95e63392cfd4b68a155 head, protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461, CONTINUITY 61459cfddab270c187cf628ed60b84749d290a0c, team README 6e7412c64cf6ae63948670a62810ca9e09bfda86 relevant excerpts. Latest pre-publication orchestrator summary a1cf6d9ccf86e1ac7c8cefa3bb8cb389e0611756 run 48306942943 PASS on 16cbf75, but all physical gates open; this run not covered by that verdict. Recovered manager 131559Z private REPORT, which explicitly assigns symmetry-adapted many-density Gauss ring with virtual neutral annihilation, bulk convexity independent of finite fixed-total density response, and electric-center entropy. Read sibling energy_exchange 125053Z (reciprocal scattering/return), control_law 132214Z (radiative coherent recoil), physical_observables 125133Z (discrete nondepleting contact wall), source_interactions 131637Z (positive compact transfer sectors). Manager's 131559Z polarization-resolved return is complementary, not duplicated. Full historical ledger/CI reconciliation incomplete. Original geometry source pinned Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py; execute hash-checked prefix with Delta and eta excluded. No measured inputs or target values. User directs all work to dedicated bot directory, no edits to shared registry/log, source, archives or schedules.

## 1. Constructive non-RWA canonical charge sectors
Previous RWA calculation conserved both particle-sign counts separately, and varying equal particle/antiparticle counts did not vary a physically conserved signed charge. Here implement a genuinely different full-coordinate projected oscillator model: vertex one real ray u of the native five-dimensional band stiffness 2, history quartets stiffness 18,16 projected to the two bright directions proportional to T_s(u,u), T_aij=sum_f P_fa (C Plinear U)_fi (C Plinear U)_fj. Primary u is third canonical whitened dodecahedral quadrupole V[:,2], alternate first V[:,0]. The first is chosen as a coordinate, not optimized toward a target. Actual norms for primary g3=.030049057535543395, g5=.14167274753112513; alternate g3~2.26e-15, g5=.2330734287256034, with a source-dark P3 mode retained as an arbitrary spectator. This ray Galerkin projection is not an invariant all-polarization theory; section 3 restores the full quintet for the local weak-contact calculation. Use declared canonical dimensionless time, unit electric inertia, equal stripped portal gains, no entropy feedback, no thermal reset. All are hypotheses, not the existing frozen complete action. The original polynomial without imposed relative gain and thermal term is used.

On each site, X=a_+ + a_-†, Y_s=h_{s+}+h_{s-}†, coordinates z=X/sqrt(omega), y_s=Y_s/sqrt(Omega_s), omega=sqrt(2+2r²), Omega_s=sqrt(mu_s+2r²), r=pi/e. H0 is sum oscillator frequencies times occupation, omitting common free zero-point constants. Include full coordinate hopping -r²/(2omega)(X_k† X_j+c.c.) with charge-one electric link shifts and analogous hidden charge-two hopping, including counterrotating pair creation. Onsite portal
V= -sum_s g_s/(2 omega sqrt(Omega_s)) (Y_s† X²+X†² Y_s) + sum_s g_s²/(4 omega²) X†² X².
This literal polynomial is the canonical quantization in the declared truncated carrier. Also test normal-ordered onsite alternative, which is not selected by the source. No new neutral contact from previous RWA model inserted. Expand all ordered monomials, exact square-root Fock coefficients, project only final states (no intermediate cutoff artifact); each monomial's net signed charge is zero, local terms preserve every site charge.

To vary genuinely conserved mobile charge on a compact ring, add a **hypothetical external compensating static background** -b at every site, b=0,1,2. Mobile positive weighted charge Q_+=Lb+m, negative magnitude Q_-=m, so Q=Q_+-Q_-=Lb is fixed though m changes. Hidden excitations have weight 2, vertices 1. Unlike previous RWA, the full H mixes m sectors, including neutral production and annihilation. This is a charged-background probe, not a derived autonomous background or an equation of state of original neutral vacuum. Use ring L=2,3, e_j=e_{L-1}+sum_{a<=j}(q_mobile,a-b); include all link fluxes |e_j|<=F, not a reset or open edge. E_el=sum e_j²/2. Each hopping monomial has delta e_j=delta q_j only on its own oriented edge; direct verification of Gauss and Hermiticity. Translation-preserving Fock cutoff m<=M and full-link bound. L2 two parallel directed edges, L3 actual triangular subring; not full 24. Max final ring dimension 34203. No absolute electric inertia/physical charge derived. m=0 ("no-pair") retains hidden positive charges of weight2, not only vertex particles.

## 2. Finite density increments, virtual corrections, and actual entropy
Use exact finite projected H for ground energies E_b; evaluate (E_2−2E_1+E_0)/L as curvature of neutralized mobile charge density b (same lattice, sectors and background prescription). E0 includes interacting vacuum, unlike previous count curvature. Numerical eigsh residual <2e-7, not interval eigenvalue enclosure. Literal L2 M2 F2 primary: full curvature −.1001808748742, no-pair projected −.1061853003705; M3 F2 −.1012674838081; L3 M2 F2 −.0925987423707. Normal-order control −.1001331791673. Alternate ray −.0952950401837. These are finite density nonconvexities, NOT general thermodynamic instability or exact-gauge vacuum statement. At M3 edge highest m probability ~.000815 for b2, a diagnostic not rigorous convergence bound.

Construct virtual-pair correction without imposing annihilation rates: D=block diagonal in m of full H, reference lowest state g of m=0, A=Q H g (Q projector m>0). If D_Q−E_ref positive (numerically isolated positive denominator), the exact second-order coefficient for interpolation D+epsilon(H-D) is -<A,(D_Q−E_ref)^−1 A>; norm of first virtual component is ||(D_Q−E_ref)^−1 A||². Computed by CG with independent residual <1e-8. L2 M3 F2 primary denominator gaps 3.58322,3.37384,3.32938 for b0,1,2; corrections -.1000403,-.2998737,-.4964377; full energy shifts -.1059739,-.3154441,-.5150787. Positive denominators and corrections demonstrate actual autonomous dressing; not forced stationary production. At b2 M3 mean virtual m .1505694. Ground H3/H5 .00160303/.00458991, counts of retained modes not rates. Last run's neutral equal-pair curvature and this conserved-charge probe must not be conflated.

Distinct controls: both portal off at identical L2 M2 F2 gives curvature −.1034363569743, so portal adds positive curvature ~.00325548 relative to that control. Removing electric penalty while retaining Gauss and F3 yields +.0112986009793 (no-pair +.0054492063293); F differs and the electric-free rotor is not the physical model. Thus native local portal repulsion may be masked by charged-background electric dressing; no fitted compensating term. The full ring curvature does not demonstrate stabilization.

Electric-center entropy: split site0 local occupation with copy of adjacent boundary electric labels (e_L-1,e_0); complement stores remaining matter and all electric labels. Isometry maps each physical Gauss state to a distinct left-right pair, rho_L block diagonal in copied center, S_L=H(p_center)+sum p_center S(rho_L|center). Verify trace normalization and inequality at every measured state. L2 M3 F2 b2 ground center entropy 2.1738057260, within-center .0194310460; virtual matter charge sectors explicitly included. At b0 initial bare reference, neutral hidden3 pair, neutral hidden5 pair evolved t0..12, check total norm and energy conservation (<1e-8 and 2e-7). Hidden pair annihilation into no-hidden vertex particle/antiparticle sector m1 genuinely accessible: max P3 prepared 1.1829735811e-5, P5 prepared 9.2721716230e-5, not a decay rate or stationary probability. Different initial populations persist. Vacuum prep produces vertex neutral pairs max .0609389695, final center entropy .2837570, within .0168533. Hidden5 prep final within-center entropy .5760255. Global pure-state entropy remains zero; no adopted physical coarse-graining or temperature, no irreversible entropy production inferred.

## 3. Distinct constructive local repulsion mechanism: full native quintet, no fitted quartic
Take isolated site (no spatial hopping), omega=sqrt(2), Omega_s=sqrt(mu_s). Exact single-real-ray finite charge energies at M4 and M8 (no electric excitation F=0): curvature +.00381258347564 and +.00381258268839 respectively; no-pair +.00411105922507. Normal-order variant M8 +.00388685386349. This is actual positive local charge-contact response even with non-RWA virtual annihilation, not a put-in repulsion. Local curvature cannot be transplanted to the ring or a continuum without deriving spatial screening.

Restore all five native vertex polarizations and all eight hidden components in isolated-site analytic second order. Let a_i,b_i be particle/antiparticle oscillators, h_a,k_a hidden particle/antiparticle, B_a=sum_ij T_aij a_i a_j. Interpolate cubic by epsilon and quartic by epsilon² solely as perturbation parameter, actual declared strength 1. For each fixed signed charge N>=0, the free lowest subspace consists of N positive vertex bosons and no others, since Omega_a>2omega. Its free energy N omega. The exact degenerate perturbation coefficient is F_N=P V4 P−P V3 (H0−N omega)^−1 V3 P (inverse on direct virtual complement). No retained hidden quanta in P; the inverse includes all directly reached virtual states. Direct expansion yields, after subtracting vacuum and one-body self-energies,
K_N = F_N − dGamma(F_1−F_0 I) − F_0 I
    = sum_a [1−2/(Omega_a²−4omega²)]/(4omega²) B_a† B_a.
PROOF: X_i=a_i+b_i†, H_a†=h_a†+k_a. Acting on P, cubic H_a† X_i X_j creates h_a† with either two annihilated positive atoms (gap Omega_a−2omega), one annihilated atom and a created antiparticle (gap Omega_a, contraction leaves one-body), or two created antiparticles (gap Omega_a+2omega, contraction leaves scalar). The adjoint cubic creates k_a† with two created positive atoms (gap Omega_a+2omega). Orthogonal intermediate charge/oscillator sectors give separate squares; the last term is B_a B_a† which differs from B_a†B_a only by affine terms in positive occupation operators. Thus quartic part of second-order cubic correction is −B_a†B_a/[4omega² Omega_a] times [1/(Omega_a−2omega)+1/(Omega_a+2omega)]. Projected original +X†²X² contact supplies +B_a†B_a/(4omega²), plus only constant and one-body contractions. Combining yields formula. Normal ordering changes only those affine terms at this order. Positivity follows since mu_a−4lambda is 10 or 8, both >2. This is an exact leading-order operator theorem on each finite projected N subspace, NOT nonperturbative physical positivity. For a normalized real ray u, second finite difference at this order is sum g_a²/(2omega²)[1−2/(mu_a−8)] = .0039439330579457395, agreeing with full Fock expansion; not fitted to finite-strength value.

Independent full Fock check enumerates every directly reachable intermediate state: Q=0,1,2,3 ground dimensions 1,5,15,35 with 240,920,2568,5848 direct virtual states and gaps >=1.17157. Both literal and normal orderings; reconstruct F_N using explicit monomial action and perturbative denominator, compare Gram formula separately. Max differences in literal Q2/Q3 3.12e-16 and 6.28e-16; normal Q2/Q3 3.64e-17 and 2.78e-17. Numerical contact rank at Q2 is 8 (7 nulls, positive eigenvalues .00030029173535 thrice, .0003464422134, .03006664556734 thrice, .03185656565215); Q3 rank32 (3 nulls). Exact formula guarantees PSD; exact rank not interval/radical certified. A4 multiplicities consistent with source but no claimed exact group decomposition. For literal full F_N ground minima the Q2 discrete curvature is numerical zero and Q3 curvature +.00192188882245, because one-body selection and pair kernel may be incompatible at N3. Normal-order minima both curvatures numerical zero; do not treat ordering-dependent effect as native theorem. The positive Gram has exact dark coherent directions when all T_a(u,u)=0, so no strict universal density stiffness. This yields a reusable derived repulsive interaction tensor, rather than an artificial scalar density quartic. Next integrate the full operator and actual virtual recoil into many-density spatial sectors; compare bright/dark and lower-energy mixed configurations. A1/A4 finite group projector and translation block reduction to full clock are needed for tractability.

## 4. Limits and next executable tasks
Do not promote any transient hidden population, local energy derivative, or electric-center entropy to physical stationary return bias. Actual primitive URT clock/electric inertia, signed charge and background normalization, symmetry-selected ordering, full 24-clock and all active bands (and its actual chiral carriers), neutral many-particle continuum and physical preparation remain open. The derived local positive pair Gram is the constructive advance; exact coefficient uses native geometry but canonical external time, equal stripped gains and oscillator projection remain hypotheses. Spatial test currently gives negative conserved-charge curvature at small volume (with compensating background only); do not infer that all mechanisms fail. NEXT implement full quintet contact B†W B in symmetry-adapted low-density lattice Hamiltonian, including exact free-mode dispersion and dynamical Gauss flux, derive independent nonperturbative bound on bright finite-density cost or show dark two-particle kernel survives; then add non-RWA recoil by energy-shell Schur in that SAME Hilbert space. Manager replay Gram proof and code before any use. No independent manager validation yet, no physical gate closure, no user notification.

## Reproduction
Use unchanged repository source: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py in new scratch. Place two scripts below in same directory. Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u entropy_nonrwa_density.py nov7.py and OPENBLAS_NUM_THREADS=1 python -u entropy_full_quintet_contact.py nov7.py. Both final complete runs exited zero with all reached assertions passed locally. Early run stopped on assertion requiring both projected couplings nonzero for axis0 (actually P3 source-dark), so use axis2 primary and axis0 explicit control; second run completed first four scans then hit empty-index dtype on zero-amplitude monomials; fixed dtype and retained exact successful final outputs. Initial full-quintet run passed Q2 comparison, extended to Q3 and independent Gram formula and reran. No external CI on these scripts. Numerical final digits may vary. Code SHA256 cb3f10d8f29905c7cac05a0db2eea9b4bf46564538bc795965102cd32bb077e1 and 9704debe1bd147553a27dea6ab7e7706fbaf0bb0cd1f67604b5148ec9d07ffa9 respectively.

### entropy_nonrwa_density.py
```python
"""Conditional NOV7 charge-background Galerkin calculation, full coordinate
pair creation retained. No experimental input or frozen rails.
OPENBLAS_NUM_THREADS=1 python -u entropy_nonrwa_density.py nov7.py
"""
import sys,hashlib,itertools,math
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,expm_multiply
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
assert 'Delta' not in s and 'eta' not in s
ix=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
w,U=eigh((s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)])
U=U[:,abs(w-2)<1e-9];assert U.shape[1]==5
R=s['C']@s['Plinear']@U
P=np.column_stack([eigh(s['P'+str(k)])[1][:,-4:] for k in (3,5)])
T=np.einsum('fa,fi,fj->aij',P,R,R);r=s['r'];r2=r*r
g=s['geom']['dodecahedron'];V=np.zeros((50,5));V[g['v_offset']:g['v_offset']+g['V']]=s['whiten'](s['harmonic_moments'](g['points'])[:,3:])
assert np.linalg.norm(U@U.T@V-V)<1e-10
omega=np.sqrt(np.array([2.,18.,16.])+2*r2)
@lru_cache(None)
def configs(L,Q):
 out=[]
 def rec(j,q,x):
  if j==3*L:
   if q==0:out.append(tuple(x))
   return
  a=(1,2,2)[j%3]
  for k in range(q//a+1):rec(j+1,q-k*a,x+[k])
 rec(0,Q,[]);return out
def S(p):
 p=np.asarray(p);p=p[p>1e-15];return -(p*np.log(p)).sum()

def build(L,bg,M,F,axis,normal=False,dynamics=False,portal=True,electric_on=True):
 # Uniform fixed negative background -bg at each site, mobile Q=L*bg.
 Q=L*bg;u=U.T@V[:,axis];assert abs(np.linalg.norm(u)-1)<1e-10
 t=np.einsum('aij,i,j->a',T,u,u);g=np.array([np.linalg.norm(t[:4]),np.linalg.norm(t[4:])])
 assert max(g)>1e-12 # a source-dark projected history mode is retained as spectator
 if not portal:g=np.zeros_like(g)
 omega=np.sqrt(np.array([2.,18.,16.])+(2*r2 if L>1 else 0.))
 if bg==0:print('axis, native bright couplings',axis,g.tolist(),flush=True)
 n=6*L;charge=np.tile([1,2,2],L);signed=np.r_[charge,-charge];site=np.tile(np.repeat(np.arange(L),3),2)
 matter=[];mcount=[]
 for m in range(M+1):
  for a in configs(L,Q+m):
   for b in configs(L,m):matter.append(a+b);mcount.append(m)
 A=np.asarray(matter,dtype=np.int16);mcount=np.array(mcount);lookup={a:i for i,a in enumerate(matter)}
 q=(A[:,:3*L].reshape(-1,L,3)-A[:,3*L:].reshape(-1,L,3))@np.array([1,2,2])-bg
 assert np.all(q.sum(1)==0)
 es0=np.cumsum(q,axis=1)
 E=np.arange(-F,F+1)[:,None,None]+es0[None,:,:]
 ok=np.max(abs(E),axis=2)<=F;ind=np.full(ok.shape,-1,int);ind[ok]=np.arange(ok.sum())
 ell,im=np.where(ok);es=E[ok];dim=len(im)
 assert np.all(es-np.roll(es,1,axis=1)==q[im])
 bare=A@np.tile(omega,2*L);electric=np.sum(es**2,axis=1)/2
 H0=diags(bare[im]+electric*electric_on)
 # X_j=a_j+b_j^dagger; charge-lowering on positive signed matter.
 def X(j,k,dag=False):
  a=3*j+k;c=3*L+a
  return [(a,1 if dag else -1),(c,-1 if dag else 1)]
 terms={}
 def add(coef,factors,edge=None,islocal=True):
  for ops in itertools.product(*factors):
   # ops in operator left-to-right order. Optional declared normal order.
   if normal and islocal:ops=tuple(sorted(ops,key=lambda x:-x[1]))
   dQ=np.zeros(L,dtype=int)
   for i,sgn in ops:dQ[site[i]]+=signed[i]*sgn
   assert dQ.sum()==0
   if edge is None:assert np.all(dQ==0);de=0
   else:
    de=int(dQ[edge]);assert dQ[(edge+1)%L]==-de and np.count_nonzero(dQ)<=2
   key=(tuple(ops),edge,de);terms[key]=terms.get(key,0)+coef
 for j in range(L):
  k=(j+1)%L
  for h in range(3) if L>1 else ():
   # full coordinate covariant hopping, including neutral creation.
   fac=-r2/(2*omega[h])
   add(fac,[X(k,h,True),X(j,h)],j,False)
   add(fac,[X(j,h,True),X(k,h)],j,False)
  for h in (1,2):
   fac=-g[h-1]/(2*omega[0]*np.sqrt(omega[h]))
   add(fac,[X(j,h,True),X(j,0),X(j,0)])
   add(fac,[X(j,0,True),X(j,0,True),X(j,h)])
  add(np.dot(g,g)/(4*omega[0]**2),[X(j,0,True),X(j,0,True),X(j,0),X(j,0)])
 # Vectorized action on all matter configurations. Intermediate oscillator
 # occupations untruncated; project only final states (literal ordering).
 row=[];col=[];dat=[]
 for (ops,edge,de),coef in terms.items():
  dest=A.copy();amp=np.ones(len(A))*coef
  for i,z in ops[::-1]:
   x=dest[:,i];amp*=np.sqrt(np.maximum(x+(z==1),0));dest[:,i]+=z
  nz=np.flatnonzero(abs(amp)>1e-15)
  jd=np.array([lookup.get(tuple(dest[i]),-1) for i in nz],dtype=int);keep=jd>=0;nz=nz[keep];jd=jd[keep]
  shift=de if edge==L-1 else 0
  for l in range(2*F+1):
   l2=l+shift
   if l2<0 or l2>2*F:continue
   rr=ind[l2,jd];cc=ind[l,nz];keep=(rr>=0)&(cc>=0);rr=rr[keep];cc=cc[keep]
   if edge is not None:
    dd=es[rr]-es[cc];assert np.all(dd[:,edge]==de) and np.all(np.delete(dd,edge,axis=1)==0)
   else:assert np.all(es[rr]==es[cc])
   row.extend(rr);col.extend(cc);dat.extend(amp[nz[keep]])
 H=(H0+coo_matrix((dat,(row,col)),shape=(dim,dim)).tocsr()).tocsr()
 assert np.max(abs((H-H.T).data),initial=0)<1e-10
 # Nminus blocks: compare exact number-changing coordinate theory with RWA
 # obtained by dropping all cross blocks, not by modifying individual terms.
 mc=mcount[im];c=H.tocoo();D=coo_matrix((c.data*(mc[c.row]==mc[c.col]),(c.row,c.col)),shape=H.shape).tocsr();D.eliminate_zeros()
 def ground(H,idx=None):
  if idx is not None:H=H[idx,:][:,idx]
  if H.shape[0]==1:return np.array([H[0,0]]),np.ones((1,1))
  if H.shape[0]<=3:return eigh(H.toarray())
  v,z=eigsh(H,k=2,which='SA',tol=1e-10,v0=np.cos(np.arange(H.shape[0])*.273)+.7,ncv=min(40,H.shape[0]))
  i=np.argsort(v);v=v[i];z=z[:,i];assert np.max(np.linalg.norm(H@z-z*v,axis=0))<2e-7
  return v,z
 idx=np.flatnonzero(mc==0);vr,zr=ground(D,idx);v,z=ground(H);x=z[:,0]
 pr=abs(x)**2;pm=np.bincount(mc,weights=pr,minlength=M+1)
 occ=A[im];h3=(occ[:,1::3].sum(1));h5=(occ[:,2::3].sum(1))
 # Electric-center entropy at site0, all charge sectors retained.
 center,ci=np.unique(es[:,[-1,0]],axis=0,return_inverse=True)
 local=site==0;left={};right={};ia=[];ib=[]
 for i,(a,e) in enumerate(zip(occ,es)):
  k=((int(e[-1]),int(e[0])),tuple(a[local]))
  j=(tuple(e),tuple(a[~local]))
  ia.append(left.setdefault(k,len(left)));ib.append(right.setdefault(j,len(right)))
 ia=np.array(ia);ib=np.array(ib);assert len(set(zip(ia,ib)))==dim
 blocks=[np.array([i for a,i in left.items() if a[0]==tuple(c)]) for c in center]
 def read(x):
  p=abs(x)**2;pc=np.bincount(ci,weights=p,minlength=len(center))
  C=coo_matrix((x,(ia,ib)),shape=(len(left),len(right))).tocsr();ev=[]
  for block in blocks:
   Z=C[block,:];ev.extend(np.linalg.eigvalsh((Z@Z.conj().T).toarray()))
  assert abs(sum(ev)-1)<1e-7 and S(ev)+1e-8>=S(pc)
  return [float(h3@p),float(h5@p),float(electric@p),float(mc@p),S(pc),S(ev),S(ev)-S(pc)]
 print('model L/bg/M/F/axis/normal/portal/electric/dim/nnz',L,bg,M,F,axis,normal,portal,electric_on,dim,H.nnz,flush=True)
 print('ground energy, gap, no-pair E, dressing shift',v[0],v[1]-v[0] if len(v)>1 else None,vr[0],v[0]-vr[0],'pair number probs',pm.tolist(),'H3,H5,Eel,m,Scenter,Sleft,Sin',read(x),flush=True)
 # Exact second order virtual pair correction from the m=0 branch:
 # invert (D_Q - E_R) on Q complement (block diagonal but interacting).
 # positive gap -> positive denominator; use sparse CG for a tested inverse.
 from scipy.sparse.linalg import cg
 rem=np.flatnonzero(mc>0);ref=np.zeros(dim);ref[idx]=zr[:,0];a=(H@ref)[rem]
 if len(rem):
  B=D[rem,:][:,rem]-diags(np.full(len(rem),vr[0]));bv,_=ground(D,rem)
  gap=bv[0]-vr[0]
  if gap>1e-7:
   y,info=cg(B,a,rtol=1e-10,atol=1e-13,maxiter=2000);assert info==0 and np.linalg.norm(B@y-a)<1e-8
   print('virtual denominator gap, second order shift, virtual norm',gap,-a@y,np.dot(y,y),flush=True)
  else:print('virtual block not above branch',gap,flush=True)
 if dynamics:
  # Several preparations, including a neutral hidden pair that can decay
  # to actual vertex particle-antiparticle via the number-changing portal.
  states=[ref.astype(complex)]
  for h in (1,2):
   a=np.zeros(n,dtype=int);a[h]=a[3*L+h]=1
   j=lookup.get(tuple(a),-1)
   if j>=0 and ind[F,j]>=0:
    y=np.zeros(dim,complex);y[ind[F,j]]=1;states.append(y)
  Z=np.column_stack(states);energy=np.real(np.sum(Z.conj()*(H@Z),axis=0))
  Y=expm_multiply(-1j*H,Z,start=0,stop=12,num=13)
  assert np.max(abs(np.sum(abs(Y)**2,axis=1)-1))<1e-8
  assert np.max(abs(np.array([np.real(np.sum(v.conj()*(H@v),axis=0)) for v in Y])-energy))<2e-7
  for j in range(Z.shape[1]):
   out=np.array([read(v[:,j]) for v in Y])
   # Vertex pair channel exact probability, no hidden quanta, m=1.
   mask=(h3+h5==0)&(mc==1)
   p=np.sum(abs(Y[:,mask,j])**2,axis=1)
   print('trajectory',j,'initial/final',out[0].tolist(),out[-1].tolist(),'min/max vertex neutral pair',p.min(),p.max(),'max within entropy',out[:,-1].max(),flush=True)
 return v[0],vr[0]

def scan(L,M,F,axis,normal=False,dynamics=False,portal=True,electric_on=True):
 e=np.array([build(L,b,M,F,axis,normal,dynamics and b==0,portal,electric_on) for b in range(3)])
 print('SCAN L/M/F/axis/normal/portal/electric energies full and m0; finite conserved charge curvature per site',L,M,F,axis,normal,portal,electric_on,e.tolist(),((e[2]-2*e[1]+e[0])/L).tolist(),flush=True)
scan(2,2,2,2,False,True)
scan(2,3,2,2,False,False)
scan(3,2,2,2,False,False)
scan(2,2,2,2,True,False)
scan(2,2,2,0,False,False)
# Separate switch-off controls, and isolated-node limit with no spatial hops.
scan(2,2,2,2,False,False,False,True)
scan(2,2,3,2,False,False,True,False)
scan(1,4,0,2,False,False)
scan(1,8,0,2,False,False)
scan(1,8,0,2,True,False)
print('ALL REACHED ASSERTIONS PASSED. Conditional fixed-background charge model.',flush=True)
```

### entropy_full_quintet_contact.py
```python
"""Weak-portal isolated-site non-RWA effective two-body operator.
Uses all five native lambda=2 vertex modes and both hidden quartets.
Run OPENBLAS_NUM_THREADS=1 python -u entropy_full_quintet_contact.py nov7.py.
"""
import sys,itertools
from pathlib import Path
from collections import defaultdict
import numpy as np
from scipy.linalg import eigh
# Replay only verified geometry definitions of companion script.
exec(Path(__file__).with_name('entropy_nonrwa_density.py').read_text().split('@lru_cache(None)')[0])
d=5;nh=8;omega0=np.sqrt(2.);Om=np.sqrt(np.repeat([18.,16.],4))
# Positive and negative charge modes, vertices then history in each.
n=d+nh;freq=np.tile(np.r_[np.full(d,omega0),Om],2)
charge=np.r_[np.ones(d,int),np.full(nh,2,int),-np.ones(d,int),-np.full(nh,2,int)]
def X(i,dag=False):return [(i,1 if dag else -1),(i+n,-1 if dag else 1)]
def terms(normal):
 c=defaultdict(float);v=defaultdict(float)
 def add(out,coef,facs):
  for op in itertools.product(*facs):
   if normal:op=tuple(sorted(op,key=lambda z:-z[1]))
   assert sum(charge[i]*s for i,s in op)==0
   out[op]+=coef
 for a in range(nh):
  for i,j in itertools.product(range(d),repeat=2):
   z=-T[a,i,j]/(2*omega0*np.sqrt(Om[a]))
   add(c,z,[X(d+a,True),X(i),X(j)])
   add(c,z,[X(i,True),X(j,True),X(d+a)])
 G=np.einsum('aij,akl->ijkl',T,T)/(4*omega0**2)
 for i,j,k,l in itertools.product(range(d),repeat=4):
  add(v,G[i,j,k,l],[X(i,True),X(j,True),X(k),X(l)])
 return c,v
def act(terms,state):
 out=defaultdict(float)
 for ops,c in terms.items():
  if abs(c)<1e-15:continue
  z=list(state);a=c
  for i,s in ops[::-1]:
   q=z[i]+(s==1)
   if q<=0:a=0.;break
   a*=np.sqrt(q);z[i]+=s
  if a:out[tuple(z)]+=a
 return {k:v for k,v in out.items() if abs(v)>1e-13}
def basis(Q):
 out=[]
 for p in itertools.combinations_with_replacement(range(d),Q):
  a=[0]*(2*n)
  for i in p:a[i]+=1
  out.append(tuple(a))
 return out
def effective(Q,C,V):
 B=basis(Q);c=[act(C,b) for b in B];v=[act(V,b) for b in B]
 mid=sorted(set().union(*[set(x) for x in c]))
 delta=np.array([np.dot(z,freq)-Q*omega0 for z in mid])
 assert min(delta)>0
 A=np.array([[x.get(z,0.) for x in c] for z in mid])
 W=np.array([[x.get(b,0.) for x in v] for b in B])
 F=W-A.T@(A/delta[:,None]);assert np.max(abs(F-F.T))<1e-11
 print('charge',Q,'ground dimension',len(B),'virtual count/gap',len(mid),min(delta),'second-order eigenvalues',np.linalg.eigvalsh(F).tolist(),flush=True)
 return F
def lift(M,Q=2):
 B=basis(Q);A=np.zeros((len(B),len(B)));lookup={b:i for i,b in enumerate(B)}
 for j,b in enumerate(B):
  for u,v in itertools.product(range(d),repeat=2):
   if not b[v]:continue
   a=list(b);a[v]-=1;coef=np.sqrt(b[v]*(a[u]+1));a[u]+=1
   A[lookup[tuple(a)],j]+=coef*M[u,v]
 return A
def gram(Q):
 B=basis(Q);lo=basis(Q-2);lookup={b:i for i,b in enumerate(lo)}
 F=np.zeros((nh,len(lo),len(B)))
 for j,b in enumerate(B):
  for u,v in itertools.product(range(d),repeat=2):
   if not b[v]:continue
   a=list(b);a[v]-=1
   if not a[u]:continue
   c=np.sqrt(b[v]*a[u]);a[u]-=1
   F[:,lookup[tuple(a)],j]+=c*T[:,u,v]
 weights=(1-2/(Om**2-4*omega0**2))/(4*omega0**2)
 assert min(weights)>0
 return np.einsum('a,aij,aik->jk',weights,F,F)
def pairvec(u):
 return np.array([np.prod([u[i]**b[i]/np.sqrt(__import__('math').factorial(b[i])) for i in range(d)])*np.sqrt(2) for b in basis(2)])
for normal in (False,True):
 C,V4=terms(normal);F0,F1,F2,F3=[effective(Q,C,V4) for Q in range(4)]
 # Interaction stripped of constant and one-body self energy:
 # F2 - lift(F1-F0 I) - F0 I = F2 - lift(F1) + F0 I.
 K=F2-lift(F1)+F0[0,0]*np.eye(len(F2))
 ev=eigh(K)[0];print('normal',normal,'full native quintet two-body contact spectrum',ev.tolist(),'min/max/trace',ev[0],ev[-1],np.trace(K),flush=True)
 err=np.max(abs(K-gram(2)));assert err<1e-10
 K3=F3-lift(F1,3)+2*F0[0,0]*np.eye(len(F3));err3=np.max(abs(K3-gram(3)));assert err3<1e-10
 print('positive pair Gram residual Q2 Q3',err,err3,'Q3 spectrum',eigh(K3)[0].tolist(),flush=True)
 u=U.T@V[:,2];x=pairvec(u);assert abs(x@x-1)<1e-10
 g=np.einsum('aij,i,j->a',T,u,u);theory=np.sum(g*g/(2*omega0**2)*(1-2/(Om**2-4*omega0**2)))
 # Full polarization virtual channels may shift relative to single-ray
 # projection. Crossed channels are tested, not assumed absent.
 print('real-ray full Fock contact',x@K@x,'single-ray formula',theory,'difference',x@K@x-theory,flush=True)
 if not normal:k0=K
 else:
  err=np.max(abs(k0-K));print('normal versus literal two-body contact max diff',err,flush=True);assert err<1e-10
print('ALL REACHED ASSERTIONS PASSED. Second-order coefficient, not a finite-coupling theorem.',flush=True)
```

### Full final ring/local stdout
```text
axis, native bright couplings 2 [0.030049057535543395, 0.14167274753112513]
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 0 2 2 2 False True True 220 2004
ground energy, gap, no-pair E, dressing shift -0.10090111295405485 0.9981870648354945 0.00448988767517422 -0.10539100062922907 pair number probs [0.9767887062481428, 0.021175562308789628, 0.002035731443067905] H3,H5,Eel,m,Scenter,Sleft,Sin [0.001363129068319784, 0.0016696083331884958, 0.017487061561834084, 0.025247025194925436, np.float64(0.17110528350982848), np.float64(0.17375852340406264), np.float64(0.0026532398942341606)]
virtual denominator gap, second order shift, virtual norm 3.5832219036267654 -0.10004026532181523 0.020601135888601435
trajectory 0 initial/final [0.0, 0.0, 7.631462028318638e-32, 0.0, -4.440892098500627e-16, -4.440892098500627e-16, 0.0] [0.005453458103587157, 0.005406585553066218, 0.03907274738452215, 0.06558955277764598, 0.28375703377570355, 0.3006103015127261, 0.01685326773702256] min/max vertex neutral pair 0.0 0.06093896945870137 max within entropy 0.01685326773702256
trajectory 1 initial/final [2.0, 0.0, 0.0, 2.0, -0.0, -0.0, 0.0] [1.9980616988177244, 7.904294789587096e-05, 0.011349116234242129, 1.999956676516359, 0.05059379492208051, 0.5759440792932561, 0.5253502843711756] min/max vertex neutral pair 0.0 1.1829735810608188e-05 max within entropy 0.5253502843711756
trajectory 2 initial/final [0.0, 2.0, 0.0, 2.0, -0.0, -0.0, 0.0] [4.082689592284903e-05, 1.9933335483587657, 0.024138455145504882, 1.999832867448785, 0.10738907160534883, 0.6834145902318474, 0.5760255186264985] min/max vertex neutral pair 0.0 9.272171622950673e-05 max within entropy 0.5760255186264985
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 1 2 2 2 False True True 806 10190
ground energy, gap, no-pair E, dressing shift 3.2739437401261093 0.9368129429081571 3.585736905795013 -0.3117931656689037 pair number probs [0.9193534306962665, 0.07540777840534005, 0.0052387908983956245] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0012961648199707133, 0.002061406200203598, 0.3378823993497115, 0.0858853602021313, np.float64(1.718640897068753), np.float64(1.7305320327026483), np.float64(0.011891135633895322)]
virtual denominator gap, second order shift, virtual norm 3.37384257412518 -0.2998737051958818 0.07723032055272547
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 2 2 2 2 False True True 2212 33684
ground energy, gap, no-pair E, dressing shift 6.448426843457874 1.1412561674126014 6.954613323173918 -0.5061864797160442 pair number probs [0.8693191855415282, 0.12064875014869787, 0.010032064309774004] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0013123616284246885, 0.004071177943655106, 0.5200527812235767, 0.1407128787682459, np.float64(2.1677650792113012), np.float64(2.182529336313296), np.float64(0.014764257101994804)]
virtual denominator gap, second order shift, virtual norm 3.3293825539903175 -0.49643774514277517 0.13503331454088363
SCAN L/M/F/axis/normal/portal/electric energies full and m0; finite conserved charge curvature per site 2 2 2 2 False True True [[-0.10090111295405485, 0.00448988767517422], [3.2739437401261093, 3.585736905795013], [6.448426843457874, 6.954613323173918]] [-0.10018087487419988, -0.10618530037046692]
axis, native bright couplings 2 [0.030049057535543395, 0.14167274753112513]
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 0 3 2 2 False True True 760 10788
ground energy, gap, no-pair E, dressing shift -0.10148402202457117 0.9978576407413792 0.00448988767517422 -0.10597390969974539 pair number probs [0.9764385182220133, 0.02141384028470101, 0.0021040159254710946, 4.362556781440049e-05] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0014078455463081693, 0.0017276440011189875, 0.017814650977496703, 0.025752748839086397, np.float64(0.17347336910922384), np.float64(0.1764795299874888), np.float64(0.0030061608782649685)]
virtual denominator gap, second order shift, virtual norm 3.583221903626758 -0.10004026532181523 0.020601135888601428
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 1 3 2 2 False True True 2534 44474
ground energy, gap, no-pair E, dressing shift 3.270292772821713 0.9400603000319272 3.585736905795013 -0.3154441329733002 pair number probs [0.9168303224682213, 0.07692295747237984, 0.005933078350274248, 0.00031364170912612346] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0014762618904645103, 0.0023246273852937623, 0.3397808729911322, 0.08973003930030671, np.float64(1.7240874410396008), np.float64(1.7385726999501308), np.float64(0.014485258910529986)]
virtual denominator gap, second order shift, virtual norm 3.3738425741252076 -0.29987370519588186 0.0772303205527255
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 2 3 2 2 False True True 6412 128216
ground energy, gap, no-pair E, dressing shift 6.439534600051801 1.1457690076251374 6.954613323173918 -0.5150787231221168 pair number probs [0.8631420778802069, 0.12396120754938318, 0.01208191403068041, 0.0008148005397293426] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0016030299927193845, 0.004589910668176602, 0.5231787367036229, 0.15056943722993196, np.float64(2.173805726023038), np.float64(2.1932367720500707), np.float64(0.019431046027032828)]
virtual denominator gap, second order shift, virtual norm 3.32938255399033 -0.49643774514277517 0.13503331454088358
SCAN L/M/F/axis/normal/portal/electric energies full and m0; finite conserved charge curvature per site 2 3 2 2 False True True [[-0.10148402202457117, 0.00448988767517422], [3.270292772821713, 3.585736905795013], [6.439534600051801, 6.954613323173918]] [-0.1012674838080978, -0.10618530037046692]
axis, native bright couplings 2 [0.030049057535543395, 0.14167274753112513]
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 3 0 2 2 2 False True True 578 5372
ground energy, gap, no-pair E, dressing shift -0.14426304321097175 1.5020445554343893 0.006734831512761552 -0.1509978747237333 pair number probs [0.9687894917232562, 0.028323279209252514, 0.00288722906749076] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0019996856943886323, 0.002447840778008316, 0.018981003833701167, 0.03409773734423403, np.float64(0.1347995572472877), np.float64(0.1366776172511269), np.float64(0.0018780600038391937)]
virtual denominator gap, second order shift, virtual norm 3.5795605543154148 -0.15006571284699177 0.030907357913302378
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 3 1 2 2 2 False True True 5972 89252
ground energy, gap, no-pair E, dressing shift 4.903663685257796 0.9014300929576242 5.319063498198915 -0.4153998129411187 pair number probs [0.8939673945428606, 0.09826222218311208, 0.007770383274025881] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0016092684168961782, 0.002717351323332842, 0.49410619302980185, 0.113802988731164, np.float64(1.7154266708887733), np.float64(1.7242085269175074), np.float64(0.008781856028734047)]
virtual denominator gap, second order shift, virtual norm 3.3796535347835697 -0.4081451173136435 0.10732906999314863
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 3 2 2 2 2 False True True 34203 638211
ground energy, gap, no-pair E, dressing shift 9.673794186614376 1.1872750988486036 10.36974083984368 -0.6959466532293028 pair number probs [0.8250145485579573, 0.15898096407059564, 0.01600448737144638] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0014326627271839664, 0.00533920330755621, 0.7731250860045129, 0.19098993881348944, np.float64(2.169483012219061), np.float64(2.1808848200925945), np.float64(0.01140180787353362)]
virtual denominator gap, second order shift, virtual norm 3.3344681713425164 -0.6932328318218074 0.19252405477821455
SCAN L/M/F/axis/normal/portal/electric energies full and m0; finite conserved charge curvature per site 3 2 2 2 False True True [[-0.14426304321097175, 0.006734831512761552], [4.903663685257796, 5.319063498198915], [9.673794186614376, 10.36974083984368]] [-0.09259874237072922, -0.08721710834712966]
axis, native bright couplings 2 [0.030049057535543395, 0.14167274753112513]
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 0 2 2 2 True True True 220 1963
ground energy, gap, no-pair E, dressing shift -0.10599382139946732 0.9982147686919616 0.0 -0.10599382139946732 pair number probs [0.9764827487891663, 0.021466494905434643, 0.002050756305399081] H3,H5,Eel,m,Scenter,Sleft,Sin [0.001362590262723473, 0.0016691449366262364, 0.01764309046157639, 0.02556800751623281, np.float64(0.17248440919796043), np.float64(0.17516166974374678), np.float64(0.0026772605457863474)]
virtual denominator gap, second order shift, virtual norm 3.5742421285480552 -0.10054853893768696 0.020841231194774094
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 1 2 2 2 True True True 806 10030
ground energy, gap, no-pair E, dressing shift 3.25621841994285 0.9385355050174091 3.572268826350977 -0.3160504064081273 pair number probs [0.9178222057771674, 0.07680201935450563, 0.005375774868328596] H3,H5,Eel,m,Scenter,Sleft,Sin [0.001293390121092997, 0.0020555218238547442, 0.3386954072586844, 0.08755356909116284, np.float64(1.7209200287463562), np.float64(1.7328560700617488), np.float64(0.01193604131539261)]
virtual denominator gap, second order shift, virtual norm 3.3648678625052524 -0.30380123829739963 0.07867668480587442
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 2 2 2 2 True True True 2212 33228
ground energy, gap, no-pair E, dressing shift 6.418164302950598 1.1537276471856153 6.932177084536376 -0.5140127815857785 pair number probs [0.8668549212469578, 0.12280746886917328, 0.010337609883868054] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0013068200184330268, 0.004035202279216155, 0.5209142971393332, 0.14348268863690936, np.float64(2.1693957316188133), np.float64(2.1841695520385853), np.float64(0.014773820419772044)]
virtual denominator gap, second order shift, virtual norm 3.3204127339570926 -0.5040196805098478 0.13775710595317478
SCAN L/M/F/axis/normal/portal/electric energies full and m0; finite conserved charge curvature per site 2 2 2 2 True True True [[-0.10599382139946732, 0.0], [3.25621841994285, 3.572268826350977], [6.418164302950598, 6.932177084536376]] [-0.10013317916728459, -0.10618028408278901]
axis, native bright couplings 0 [2.25670461320783e-15, 0.2330734287256034]
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 0 2 2 0 False True True 220 1668
ground energy, gap, no-pair E, dressing shift -0.09324631997773168 0.9981634463897272 0.011628866846201014 -0.1048751868239327 pair number probs [0.9772168651295016, 0.020726237565605692, 0.0020568973048927046] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0013625905298633618, 0.001720796424042436, 0.017237162128318984, 0.0248400321753911, np.float64(0.16889473057246104), np.float64(0.17149996159843894), np.float64(0.0026052310259779)]
virtual denominator gap, second order shift, virtual norm 3.601757147210494 -0.09966456728690598 0.020274968768416626
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 1 2 2 0 False True True 806 8326
ground energy, gap, no-pair E, dressing shift 3.3040916202180473 0.9329384958566589 3.6082675064084673 -0.30417588619042 pair number probs [0.9226887252351655, 0.07228584395560342, 0.005025430809231245] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0012841973914820741, 0.002959474767036676, 0.3357572923601007, 0.08233670557406589, np.float64(1.7126111755417999), np.float64(1.7244218211868767), np.float64(0.011810645645076834)]
virtual denominator gap, second order shift, virtual norm 3.4022720659242167 -0.2929664552002518 0.07419147371769752
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 2 2 2 0 False True True 2212 27368
ground energy, gap, no-pair E, dressing shift 6.510839480046516 1.111808725359805 6.997652448785364 -0.48681296873884783 pair number probs [0.8766121619010844, 0.11411362839893852, 0.009274209699976546] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0012463779279617295, 0.008684249435691908, 0.5169218672016441, 0.13266204779889165, np.float64(2.1617332654476176), np.float64(2.1766885048356728), np.float64(0.014955239388055208)]
virtual denominator gap, second order shift, virtual norm 3.3676843143097424 -0.4780553278833004 0.12739665633699931
SCAN L/M/F/axis/normal/portal/electric energies full and m0; finite conserved charge curvature per site 2 2 2 0 False True True [[-0.09324631997773168, 0.011628866846201014], [3.3040916202180473, 3.6082675064084673], [6.510839480046516, 6.997652448785364]] [-0.09529504018365503, -0.10362684859268478]
axis, native bright couplings 2 [0.0, 0.0]
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 0 2 2 2 False False True 220 1219
ground energy, gap, no-pair E, dressing shift -0.10575326266419419 0.9982020732108914 4.794036587204811e-94 -0.10575326266419419 pair number probs [0.9765049498743562, 0.021471214838008887, 0.002023835287634602] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0013614563435782928, 0.001638964016534991, 0.01764879519899043, 0.025518885413278097, np.float64(0.1725314212687232), np.float64(0.17521580884350751), np.float64(0.0026843875747843138)]
virtual denominator gap, second order shift, virtual norm 3.57155825995294 -0.1003101968802551 0.020816751533665478
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 1 2 2 2 False False True 806 5846
ground energy, gap, no-pair E, dressing shift 3.2546746922108754 0.9393058713513054 3.571558277304542 -0.31688358509366665 pair number probs [0.9171313968984625, 0.07747254518932896, 0.0053960579122100455] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0012749993550781324, 0.001538933078250262, 0.3392625945661039, 0.08826466101374907, np.float64(1.7225438825482158), np.float64(1.7344877810872394), np.float64(0.011943898539023667)]
virtual denominator gap, second order shift, virtual norm 3.3559084101673755 -0.30445556809004026 0.07923771641121352
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 2 2 2 2 False False True 2212 18500
ground energy, gap, no-pair E, dressing shift 6.408229933137323 1.1605448582310602 6.927466706037368 -0.5192367729000447 pair number probs [0.8644197035396036, 0.12499177388035371, 0.010588522580041438] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0012235762061402838, 0.0014775579183849059, 0.5220965670831412, 0.1461688190404366, np.float64(2.171691145424563), np.float64(2.186337793595564), np.float64(0.014646648171000809)]
virtual denominator gap, second order shift, virtual norm 3.305165388286431 -0.5087115663504869 0.14014428363428102
SCAN L/M/F/axis/normal/portal/electric energies full and m0; finite conserved charge curvature per site 2 2 2 2 False False True [[-0.10575326266419419, 4.794036587204811e-94], [3.2546746922108754, 3.571558277304542], [6.408229933137323, 6.927466706037368]] [-0.10343635697431076, -0.10782492428585799]
axis, native bright couplings 2 [0.030049057535543395, 0.14167274753112513]
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 0 2 3 2 False True False 328 3072
ground energy, gap, no-pair E, dressing shift -0.2112198804282174 0.04667480740160321 0.00448988767517435 -0.21570976810339176 pair number probs [0.9472866808704465, 0.04758496224762638, 0.005128356881927104] H3,H5,Eel,m,Scenter,Sleft,Sin [0.003023605659238356, 0.003737866685533912, 1.6016991585411235, 0.0578416760114806, np.float64(1.8843570563509597), np.float64(1.892857408746303), np.float64(0.008500352395343302)]
virtual denominator gap, second order shift, virtual norm 3.128906222551776 -0.07406577119593133 0.016377081476780745
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 1 2 3 2 False True False 1246 16246
ground energy, gap, no-pair E, dressing shift 2.6939662308582584 0.18800575554074284 3.131994581382147 -0.43802835052388867 pair number probs [0.8826236023580953, 0.10736209918827942, 0.01001429845362549] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0026392335864207387, 0.003873175885762824, 1.6483975475169694, 0.12739069609553036, np.float64(2.7987795349268083), np.float64(2.82041260461811), np.float64(0.021633069691301632)]
virtual denominator gap, second order shift, virtual norm 3.142632368139544 -0.4352715823963992 0.12266123784550906
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 2 2 2 3 2 False True False 3512 55272
ground energy, gap, no-pair E, dressing shift 5.621749544103295 0.35034056698992266 6.270397687747659 -0.6486481436443636 pair number probs [0.8286849434465249, 0.15484775317887908, 0.016467303374596585] H3,H5,Eel,m,Scenter,Sleft,Sin [0.0023968295595817794, 0.005845083335179873, 1.669147975750297, 0.18778235992807235, np.float64(3.069340390339704), np.float64(3.0928300951991923), np.float64(0.023489704859488203)]
virtual denominator gap, second order shift, virtual norm 3.1549828701460942 -0.6505081258098678 0.19026891206468138
SCAN L/M/F/axis/normal/portal/electric energies full and m0; finite conserved charge curvature per site 2 2 3 2 False True False [[-0.2112198804282174, 0.00448988767517435], [2.6939662308582584, 3.131994581382147], [5.621749544103295, 6.270397687747659]] [0.011298600979280524, 0.00544920632926955]
axis, native bright couplings 2 [0.030049057535543395, 0.14167274753112513]
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 1 0 4 0 2 False True True 56 502
ground energy, gap, no-pair E, dressing shift 0.004825385904689279 2.856064579024345 0.005243528133469751 -0.0004181422287804718 pair number probs [0.9999330935479621, 1.1505707483821192e-05, 5.53854459076924e-05, 9.96675032675832e-09, 5.3318958885679074e-09] H3,H5,Eel,m,Scenter,Sleft,Sin [2.0830035000143693e-06, 5.265087561935895e-05, 0.0, 0.00012232782713374052, np.float64(-0.0), np.float64(1.1102230246251564e-16), np.float64(1.1102230246251564e-16)]
virtual denominator gap, second order shift, virtual norm 2.859888292982333 -0.000423592439778783 6.958416225852654e-05
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 1 1 4 0 2 False True True 67 667
ground energy, gap, no-pair E, dressing shift 1.428376875538166 2.8687251946072547 1.429944147132461 -0.0015672715942949278 pair number probs [0.9996800180149614, 0.00021063040439841103, 0.00010925472194826949, 8.140916787976457e-08, 1.544952403062253e-08] H3,H5,Eel,m,Scenter,Sleft,Sin [9.920953182305883e-06, 0.0002579872409180405, 0.0, 0.0004294458738947118, np.float64(-4.440892098500627e-16), np.float64(-0.0), np.float64(4.440892098500627e-16)]
virtual denominator gap, second order shift, virtual norm 2.8744654516190753 -0.0015902718564131326 0.0003308541516707409
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 1 2 4 0 2 False True True 102 1050
ground energy, gap, no-pair E, dressing shift 2.8557409486472847 1.1499794914682853 2.858755825356524 -0.003014876709239278 pair number probs [0.9993664735870794, 0.00044447577808780095, 0.00018879345263891342, 2.1849123627889277e-07, 3.8690958007516966e-08] H3,H5,Eel,m,Scenter,Sleft,Sin [4.5648726826798204e-05, 0.0014197845831298475, 0.0, 0.0008228729209064944, np.float64(2.2204460492503126e-16), np.float64(-4.440892098500627e-16), np.float64(-6.661338147750939e-16)]
virtual denominator gap, second order shift, virtual norm 2.8889965527630936 -0.0030689277391356 0.0006588370887194319
SCAN L/M/F/axis/normal/portal/electric energies full and m0; finite conserved charge curvature per site 1 4 0 2 False True True [[0.004825385904689279, 0.005243528133469751], [1.428376875538166, 1.429944147132461], [2.8557409486472847, 2.858755825356524]] [0.0038125834756418354, 0.00411105922507173]
axis, native bright couplings 2 [0.030049057535543395, 0.14167274753112513]
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 1 0 8 0 2 False True True 517 7333
ground energy, gap, no-pair E, dressing shift 0.004825385826051409 2.856064217702644 0.005243528133469751 -0.00041814230741834147 pair number probs [0.9999330935049817, 1.1505712674291154e-05, 5.538546658053657e-05, 9.972646808716655e-09, 5.338759067135242e-09, 3.6124639289054803e-12, 7.45192593489194e-13, 1.2529812675628277e-15, 1.3636439158313178e-16] H3,H5,Eel,m,Scenter,Sleft,Sin [2.083005281451839e-06, 5.26509220487289e-05, 0.0, 0.00012232794135539596, np.float64(2.2204460492503126e-16), np.float64(-1.5543122344752203e-15), np.float64(-1.7763568394002516e-15)]
virtual denominator gap, second order shift, virtual norm 2.859888292982348 -0.000423592439778783 6.958416225852654e-05
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 1 1 8 0 2 False True True 602 8978
ground energy, gap, no-pair E, dressing shift 1.4283768749827022 2.8687245247394912 1.429944147132461 -0.001567272149758825 pair number probs [0.9996800176949067, 0.00021063048026101212, 0.00010925484243734437, 8.146643348752608e-08, 1.548484210104088e-08, 2.8301101280658483e-11, 2.8084275382899136e-12, 1.0312572376233647e-14, 6.238520213467217e-16] H3,H5,Eel,m,Scenter,Sleft,Sin [9.920966657260602e-06, 0.0002579875957570303, 0.0, 0.00042944666223781807, np.float64(-4.440892098500627e-16), np.float64(-1.1102230246251571e-15), np.float64(-6.661338147750944e-16)]
virtual denominator gap, second order shift, virtual norm 2.8744654516190824 -0.0015902718564131326 0.0003308541516707409
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 1 2 8 0 2 False True True 777 11673
ground energy, gap, no-pair E, dressing shift 2.8557409468277446 1.1499794930984168 2.858755825356524 -0.0030148785287793523 pair number probs [0.9993664725328645, 0.0004444760486850269, 0.00018879383090173214, 2.186861371616484e-07, 3.8799394309056225e-08, 9.260988729443655e-11, 9.365647182868568e-12, 3.9810223865524945e-14, 2.638494479490365e-15] H3,H5,Eel,m,Scenter,Sleft,Sin [4.564876850016837e-05, 0.0014197856748260405, 0.0, 0.0008228754860203114, np.float64(-4.440892098500627e-16), np.float64(-6.661338147750941e-16), np.float64(-2.220446049250314e-16)]
virtual denominator gap, second order shift, virtual norm 2.8889965527630945 -0.0030689277391356 0.0006588370887194319
SCAN L/M/F/axis/normal/portal/electric energies full and m0; finite conserved charge curvature per site 1 8 0 2 False True True [[0.004825385826051409, 0.005243528133469751], [1.4283768749827022, 1.429944147132461], [2.8557409468277446, 2.858755825356524]] [0.003812582688391686, 0.00411105922507173]
axis, native bright couplings 2 [0.030049057535543395, 0.14167274753112513]
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 1 0 8 0 2 True True True 517 7272
ground energy, gap, no-pair E, dressing shift -0.0003866641460810208 2.835415491833209 0.0 -0.0003866641460810208 pair number probs [0.9999433319898833, 7.546585921422203e-08, 5.658136574300092e-05, 5.563175863618132e-09, 5.612218708791111e-09, 2.3077975393422263e-12, 8.102472234576211e-13, 8.737379101319749e-16, 1.5384375836934694e-16] H3,H5,Eel,m,Scenter,Sleft,Sin [2.1260636733881818e-06, 5.375043239221108e-05, 0.0, 0.00011327735215546006, np.float64(1.4432899320127023e-15), np.float64(8.881784197001248e-16), np.float64(-5.551115123125775e-16)]
virtual denominator gap, second order shift, virtual norm 2.8389141813720924 -0.00038633312401271523 5.648749788667547e-05
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 1 1 8 0 2 True True True 602 8978
ground energy, gap, no-pair E, dressing shift 1.412775435185343 2.8482765643196064 1.4142135623730951 -0.0014381271877521584 pair number probs [0.99972169377948, 0.00016585277362702304, 0.00011237446814602118, 6.246934170913792e-08, 1.6484361925917043e-08, 2.1925892542417408e-11, 3.1063761865422878e-12, 8.281523474361303e-15, 7.174021634698424e-16] H3,H5,Eel,m,Scenter,Sleft,Sin [1.0090069454077203e-05, 0.0002623892129341161, 0.0, 0.0003908551837233261, np.float64(3.219646771412949e-15), np.float64(2.1094237467877955e-15), np.float64(-1.1102230246251534e-15)]
virtual denominator gap, second order shift, virtual norm 2.853512297223051 -0.0014445669447558907 0.0002812672255799532
model L/bg/M/F/axis/normal/portal/electric/dim/nnz 1 2 8 0 2 True True True 777 11593
ground energy, gap, no-pair E, dressing shift 2.829824388380255 1.1706773053196877 2.8325583925745494 -0.0027340041942944815 pair number probs [0.9994574773073983, 0.00034788377395311704, 0.00019442951716601065, 1.6803056693427778e-07, 4.128830442983764e-08, 7.226820337226192e-11, 1.030740374688409e-11, 3.229593960723361e-14, 2.995364186892676e-15] H3,H5,Eel,m,Scenter,Sleft,Sin [4.555878258374651e-05, 0.0014083506215251034, 0.0, 0.0007374124766391343, np.float64(2.2204460492503126e-16), np.float64(-0.0), np.float64(-2.2204460492503126e-16)]
virtual denominator gap, second order shift, virtual norm 2.868065882849546 -0.0027578399509459264 0.0005535669320105986
SCAN L/M/F/axis/normal/portal/electric energies full and m0; finite conserved charge curvature per site 1 8 0 2 True True True [[-0.0003866641460810208, 0.0], [1.412775435185343, 1.4142135623730951], [2.829824388380255, 2.8325583925745494]] [0.0038868538634879678, 0.004131267828359153]
ALL REACHED ASSERTIONS PASSED. Conditional fixed-background charge model.
```

### Full-quintet final stdout
```text
charge 0 ground dimension 1 virtual count/gap 240 6.82842712474619 second-order eigenvalues [0.152262930029676]
charge 1 ground dimension 5 virtual count/gap 920 4.0 second-order eigenvalues [0.2096577894027929, 0.209657789402793, 0.20965778940279342, 0.2141875365928677, 0.21418753659286785]
charge 2 ground dimension 15 virtual count/gap 2568 1.1715728752538097 second-order eigenvalues [0.2670526487759103, 0.26705264877591084, 0.2684839972904826, 0.2684839972904827, 0.26848399729048295, 0.27015044770999214, 0.2717381270409813, 0.27173812704098177, 0.2717381270409818, 0.2761121431560598, 0.27611214315606, 0.3003622536791026, 0.30036225367910285, 0.3003622536791031, 0.30521735208753126]
charge 3 ground dimension 35 virtual count/gap 5848 1.1715728752538093 second-order eigenvalues [0.3263693969714738, 0.326369396971474, 0.3263693969714746, 0.32657868855844735, 0.32717444947857477, 0.32717444947857527, 0.32717444947857544, 0.32931866330391146, 0.3304029871465977, 0.33040298714659827, 0.3310624642603159, 0.33106246426031627, 0.3310624642603163, 0.3380367497192516, 0.3380367497192519, 0.349824201252214, 0.34982420125221414, 0.3498242012522143, 0.3520775165514456, 0.3520775165514459, 0.35207751655144637, 0.35541420363570303, 0.3554142036357031, 0.35541420363570375, 0.3632337617682138, 0.36323376176821454, 0.3882497299248116, 0.388249729924812, 0.3882497299248121, 0.3965208227051724, 0.39652082270517286, 0.39680943154030257, 0.403142531103211, 0.4031425311032112, 0.4031425311032116]
normal False full native quintet two-body contact spectrum [6.550701489551426e-17, 8.634940513125409e-17, 1.1531306902621864e-16, 1.3720048576183512e-16, 1.627877873457563e-16, 2.1107920390135407e-16, 2.3473841870676365e-16, 0.00030029173535010926, 0.00030029173535013945, 0.0003002917353502637, 0.0003464422133999119, 0.03006664556733631, 0.030066645567336445, 0.030066645567336524, 0.03185656565215339] min/max/trace 6.550701489551426e-17 0.03185656565215339 0.12330381977361404
positive pair Gram residual Q2 Q3 3.122502256758253e-16 6.279698983036042e-16 Q3 spectrum [1.3622485806456215e-16, 1.96697054703675e-16, 2.882955310111181e-16, 0.00023234573490711993, 0.00023234573490713107, 0.00023234573490718232, 0.00028869079299853774, 0.00028869079299863266, 0.0002886907929987011, 0.0004971213761670038, 0.0004971213761671612, 0.0005631478822667597, 0.0005631478822667798, 0.0005631478822668701, 0.0006901021014636034, 0.020292909215097507, 0.020292909215097528, 0.020292909215097656, 0.02079918334369674, 0.020799183343696803, 0.020799183343696865, 0.02768061564759049, 0.0276806156475906, 0.02768061564759077, 0.03055296566674118, 0.030552965666741313, 0.05980780794083374, 0.05980780794083384, 0.05980780794083391, 0.0631162241796206, 0.06311622417962087, 0.06961466247396596, 0.0718317499075429, 0.07183174990754293, 0.07183174990754317]
real-ray full Fock contact 0.003943933057945874 single-ray formula 0.0039439330579457395 difference 1.3444106938820255e-16
charge 0 ground dimension 1 virtual count/gap 240 6.82842712474619 second-order eigenvalues [-0.012016770222074279]
charge 1 ground dimension 5 virtual count/gap 920 4.0 second-order eigenvalues [-0.01882606345152205, -0.01882606345152202, -0.018319111155030945, -0.01831911115503092, -0.018319111155030904]
charge 2 ground dimension 15 virtual count/gap 2568 1.1715728752538097 second-order eigenvalues [-0.025635356680969817, -0.025635356680969806, -0.025035386940937106, -0.02503538694093709, -0.02503538694093709, -0.024652197157573674, -0.024621452087987623, -0.024621452087987553, -0.02457566730537732, -0.024575667305377285, -0.024575667305377212, 0.005099730692055659, 0.005099730692055728, 0.005099730692055772, 0.006598396254169355]
charge 3 ground dimension 35 virtual count/gap 5848 1.1715728752538093 second-order eigenvalues [-0.03244464991041759, -0.032444649910417574, -0.031330543530493235, -0.03127821835706768, -0.03127821835706762, -0.031278218357067566, -0.031061423007532382, -0.031061423007532268, -0.030875108382207982, -0.030875108382207934, -0.030875108382207857, -0.030836577026143067, -0.03083657702614302, -0.03083657702614301, -0.030542197972462902, -0.01136079243969906, -0.01136079243969902, -0.011360792439698989, -0.010637398593631445, -0.01063739859363139, -0.010637398593631376, -0.0035884805312428793, -0.0035884805312427926, -0.0035884805312426486, -0.0013381599153539027, -0.0013381599153538413, 0.028455543179947185, 0.028455543179947206, 0.028455543179947276, 0.031259753600126214, 0.03125975360012633, 0.03839222242257034, 0.04017152007549419, 0.040171520075494266, 0.04017152007549434]
normal True full native quintet two-body contact spectrum [-4.724420498446218e-18, -2.5044663870443426e-18, 3.499052268814626e-18, 1.4377507251968293e-17, 1.546272108076551e-17, 1.772515554939865e-17, 2.6320078558187438e-17, 0.0003002917353500125, 0.0003002917353500533, 0.00030029173535010633, 0.0003464422133998648, 0.030066645567336167, 0.030066645567336223, 0.03006664556733626, 0.031856565652153127] min/max/trace -4.724420498446218e-18 0.031856565652153127 0.12330381977361218
positive pair Gram residual Q2 Q3 3.642919299551295e-17 2.7755575615628914e-17 Q3 spectrum [-1.1698387386756472e-17, -7.434052292442946e-18, 7.854373209322937e-19, 0.00023234573490684343, 0.0002323457349068725, 0.00023234573490690246, 0.0002886907929983355, 0.00028869079299838823, 0.0002886907929984953, 0.0004971213761668092, 0.0004971213761669449, 0.0005631478822665026, 0.0005631478822665565, 0.0005631478822666365, 0.0006901021014633923, 0.02029290921509727, 0.020292909215097323, 0.020292909215097403, 0.020799183343696504, 0.02079918334369655, 0.020799183343696567, 0.027680615647590286, 0.02768061564759038, 0.027680615647590577, 0.030552965666740994, 0.030552965666741087, 0.05980780794083344, 0.05980780794083352, 0.05980780794083364, 0.06311622417962036, 0.06311622417962058, 0.06961466247396564, 0.07183174990754267, 0.07183174990754278, 0.07183174990754292]
real-ray full Fock contact 0.003943933057945749 single-ray formula 0.0039439330579457395 difference 9.540979117872439e-18
normal versus literal two-body contact max diff 2.983724378680108e-16
ALL REACHED ASSERTIONS PASSED. Second-order coefficient, not a finite-coupling theorem.
```
