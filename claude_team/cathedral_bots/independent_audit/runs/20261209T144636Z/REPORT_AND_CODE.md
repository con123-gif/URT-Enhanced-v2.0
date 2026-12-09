# D2 / D1: independent local canonical Hamiltonian and drift-resistant phase readout
Run 20261209T144636Z. Conditional finite-model replay, not a physical gate closure. Manager independent assessment requested. No RH work.

## Provenance and continuity
Follow manager handoff `claude_team/cathedral_bots/research_manager/runs/20261209T141134Z/REPORT.md` (R1-QO and R1-PR; Fock factors and phase cycle). Allocation `research_manager/runs/20261209T133500Z/OPEN_PROBLEMS.md`; previous audit `independent_audit/runs/20261209T134410Z/REPORT_AND_CODE.md` (N1 ladder; not repeated). Sibling `physical_observables/runs/20261209T135254Z/CHECKPOINT.txt`, `continuum_metric/runs/20261209T142616Z/CHECKPOINT.txt`, `entropy_dynamics/runs/20261209T133319Z/REPORT.md`, `source_interactions/runs/20261209T141904Z/CHECKPOINT.txt` inspected in relevant sections. AGENTS, PROGRAMME, STATE, RESEARCH_STATE, registry and continuity/protocol/log openings reviewed; latest prior CI summary run 48306942943, 16cbf75, PASS with all A-F gates open; not CI of this calculation. Private title search found an older audit, latest checkpoint recovered from repository instead. All seven Dec8 archives materialized, principal reports inspected; Dec9 excitation replay README and PDF text inspected. Original NOV7 geometry source from Dec9 replay `native/nov7.py` matches git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 (repo `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py`). Historical reconstruction incomplete; no external CI or laboratory record for this run. No personal/private unrelated data published.

## Independent quantization replay (D2)
Use the entire native five-dimensional vertex band of stiffness 2, both hidden quartets of stiffness 18,16. Independently choose whitened dodecahedral harmonic coordinates, confirm orthonormality and exact-band membership numerically. Portal T_a = sum_f hidden_fa (C Plinear W)_fi (C Plinear W)_fj. No Delta or eta evaluated. The canonical time, unit masses/hbar and equal stripped portal gains are assumed, not derived. No experimental values inserted; manager's energies appear only in post-solve assertions. Use literal coordinate polynomial |h|^2/4-Re(y* h), h_a=z^T T_a z, z=X/sqrt(omega), y_a=Y_a/sqrt(Omega_a), X_i=a_i+b_i^dagger, Y_a=h_a+k_a^dagger. Signed charge conserved, vertex charge ±1, hidden ±2. The normal-ordered version is a different action. Explicitly commute each bosonic monomial into creation-before-annihilation order with the canonical commutator. Independent coefficient-by-coefficient calculation verifies literal-minus-normal = (X† M X - Tr(M)/2)/omega^2, M=sum T_a^2; max discrepancy 5.56e-17. Trace bound Tr(M)<omega suffices numerically for positive shifted stiffness; not interval-certified. Direct normal-ordered monomial matrix elements via factorial products on occupation vectors, not the manager's rectangular intermediate maps. Final projection only, no intermediate cutoff. 18 eigenpairs across N=0,1,2 and negative charge cutoffs m=0,1,2; largest dim 5596; all assertions passed. Largest residual 1.10e-13. Curvature values at m=1 literal/normal -0.000505224639776064/-0.0006853513482463214, m=2 -0.0004718383112955471/-0.0006093323786384424; independent agreement to <6e-15 on finite curvatures. Local repulsive leading contact and finite connected energy are distinct. Finite-cutoff signs do not bound the infinite-cutoff difference; individually variational upper bounds cannot simply be differenced. No physical bulk compressibility, time/charge calibration or gate closure. Accept manager's finite projection result within stated assumptions.

## D1: phase-cycle independent replay and constructive instrument extension
Recompute null coefficients directly from projected 2-column mixed source by least squares (zero residual tested); no measured outcomes and no fit to target. Direct Fourier propagation (not linear solve) on 24-clock gives two-channel norms agreeing with manager. This is an ideal driven model, not spontaneous preparation or real measurement. No physical map of P3/P5 yet. New measurement-protocol issue: phase-cycle/homodyne readout is biased by changes of A,B,C during sequence. Let Y_p(t)=A(t)+i^p B(t)+(-1)^p C(t), with affine complex A,B,C and fixed reference R; each intensity I_pk(t)=|Y_p(t)+i^k R|^2 is quadratic in t. Symmetrically paired exposures alone remove odd terms, not t^2 |Y'_p|^2, and unequal offsets across quadratures can bias the mixed-term extraction. Exact repair: take symmetric pairs at distinct positive offsets a,b per phase/reference cell; J(a)=[I(a)+I(-a)]/2. Midpoint intensity I(0)=[b^2 J(a)-a^2 J(b)]/(b^2-a^2). Then standard four-quadrature readout and Fourier projection recover B(0). Tested 4096 random complex affine preparations, 16 phase/reference cells with disjoint exposure times a=1..16,b=17..32, no target fitting. Naive rms error .1917819418; symmetric-only .04217493625; repaired 5.86e-16, max 3.55e-15. Ideal no-drift control 5.23e-16. Controls are synthetic instrument tests only. Independent equal variance sigma^2 per exposure gives repaired intensity variance sigma^2*(a^4+b^4)/(2(b^2-a^2)^2), here gain .50348.. .94444 vs one exposure (mean .68080). Requires 64 vs 16 exposures; not an equal-total-dose comparison. Time units arbitrary; schedule is a design choice, not a native coefficient. No claim robust to nonlinear drift, stochastic phase slips, nonconstant reference, phase-switch-induced dynamics or pump depletion. Phase labels and instrument calibration must be set independently before real data comparison.

## Manager register handoff
D2/R1-QO: manager finite Fock replay independently accepted (conditional). J1 owner, V1 checker: get certified two-sided E_N bounds at common cutoff/matched action; closure for negative connected local energy only if U_2-2 L_1+U_0<0, otherwise no sign claim. Then common Gauss measure and kinetic identification. D1/R1-PR: M2 owner, D1 checker, manager review; independent angular launch/readout map, phase-locked reference, dwell and noise calibration; freeze two nulls, midpoint and dose, test affine drift repair with both nulls, dipole-off/quadrupole-off and non-null controls. Use repeated midpoint schedule to bound residual nonlinear drift with separate held-out controls; closure requires real raw phase-resolved output and uncertainty on each predicted channel ratio, not synthetic agreement. Existing six-belt exits / CASPEr / Casimir tasks remain open; no eligible real measurement acquired this run. No original research, RH archives, workflows, gates or schedule modified.

## Reproduction
Extract audit.py and output.txt. `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py`; `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u audit.py nov7.py`. Python NumPy/SciPy/mpmath; exact local stdout included, roundoff platform dependent. The original source is not republished. No user notification under strict gate.

## audit.py (executed)

```python
import sys, hashlib, ast, itertools as it
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
tree=ast.parse(raw.decode().split('# For any 50-component complex vertex scalar')[0]);tree.body=[n for n in tree.body if not (isinstance(n,ast.Assign) and any(isinstance(a,ast.Name) and a.id in ('Delta','eta') for a in n.targets))];s={};exec(compile(tree,'native','exec'),s)
# independent spectral projector and face basis; original harmonic vertex modes
ix=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in s['geom'].values()]);L=(s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)];d,U=eigh(L);U=U[:,abs(d-2)<1e-10];assert U.shape==(50,5)
# choose sparse harmonic basis instead of arbitrary eigensolver basis
G=s['geom']['dodecahedron'];W=np.zeros((50,5));W[G['v_offset']:G['v_offset']+G['V']]=s['whiten'](s['harmonic_moments'](G['points'])[:,3:]);assert np.max(abs(L@W-2*W))<1e-10;assert np.max(abs(W.T@W-np.eye(5)))<1e-10
F=s['C']@s['Plinear'];R=F@W;P=[s['P3'],s['P5']];hidden=np.concatenate([eigh(p)[1][:,-4:] for p in P],axis=1);T=np.einsum('fa,fi,fj->aij',hidden,R,R);M=np.einsum('aij,ajk->ik',T,T);w=np.sqrt(2);Om=np.sqrt(np.repeat([18.,16.],4));print('M spectrum',np.linalg.eigvalsh(M).tolist());print('stiffness min',2-2*np.linalg.eigvalsh(M)[-1]/w);assert np.trace(M)<w # sufficient positivity bound, not interval certificate
# direct bosonic normal ordering by adjacent a a† commutator; mode labels 0..12 positive,13..25 negative.
# operator tuple (mode,create), in product order. Canonical same-type order irrelevant.
@lru_cache(None)
def normal(word):
 for k in range(len(word)-1):
  i,c=word[k];j,d=word[k+1]
  if not c and d:
   a=defaultdict(int,normal(word[:k]+(word[k+1],word[k])+word[k+2:]))
   if i==j:
    for x,v in normal(word[:k]+word[k+2:]).items():a[x]+=v
   return dict(a)
 return {tuple(sorted(word,key=lambda x:(-x[1],x[0]))):1}
def coords(i,dag):return ((i,int(dag)),(13+i,int(not dag)))
literal=defaultdict(float);wick=defaultdict(float)
def add(c,seq):
 for word in it.product(*(coords(i,d) for i,d in seq)):
  # colon means normal reorder without commutators
  wick[tuple(sorted(word,key=lambda x:(-x[1],x[0])))]+=c
  for a,k in normal(word).items():literal[a]+=c*k
# sum_a B_a†B_a/4; contract hidden index before enumerating words.
Q=np.einsum('aij,akl->ijkl',T,T)/(4*w*w)
for i,j,k,l in it.product(range(5),repeat=4):
 c=Q[i,j,k,l]
 if abs(c)>1e-15:add(c,((i,True),(j,True),(k,False),(l,False)))
for a,i,j in it.product(range(8),range(5),range(5)):
 c=-T[a,i,j]/(2*w*np.sqrt(Om[a]))
 if abs(c)>1e-15:
  add(c,((5+a,True),(i,False),(j,False)));add(c,((i,True),(j,True),(5+a,False)))
# Verify each coefficient of the independent contraction polynomial (including constant).
D=defaultdict(float)
for k in set(literal)|set(wick):D[k]=literal[k]-wick[k]
expected=defaultdict(float);expected[()]=-np.trace(M)/(2*w*w)
for i,j in it.product(range(5),repeat=2):
 for word in it.product(coords(i,True),coords(j,False)):
  for a,k in normal(word).items():expected[a]+=k*M[i,j]/(w*w)
err=max(abs(D[k]-expected[k]) for k in set(D)|set(expected));print('Wick coefficient error',err);assert err<1e-13
weights=np.array([1]*5+[2]*8);freq=np.r_[np.repeat(w,5),Om];freq=np.tile(freq,2)
@lru_cache(None)
def conf(n,j=0):
 if j==13:return [()] if n==0 else []
 return [(k,)+x for k in range(n//weights[j]+1) for x in conf(n-k*weights[j],j+1)]
# pack two independent occupation words, no hash collisions (3 bits per occupation); only final projection
powers=8**np.arange(13,dtype=np.int64)
def build(poly,states):
 st=np.array(states,dtype=np.int64);codes=np.column_stack([st[:,:13]@powers,st[:,13:]@powers]);index={tuple(c):i for i,c in enumerate(codes)};assert len(index)==len(st)
 rr=[];cc=[];vv=[]
 for word,c in poly.items():
  if abs(c)<1e-14:continue
  ann=np.bincount([i for i,d in word if not d],minlength=26);cre=np.bincount([i for i,d in word if d],minlength=26);delta=cre-ann
  ix=np.arange(len(st));amp=np.ones(len(st))
  for i in np.flatnonzero(ann):
   ix0=st[ix,i]>=ann[i];ix=ix[ix0];amp=amp[ix0]
   for k in range(ann[i]):amp*=np.sqrt(st[ix,i]-k)
  if not len(ix):continue
  for i in np.flatnonzero(cre):
   for k in range(cre[i]):amp*=np.sqrt(st[ix,i]-ann[i]+k+1)
  # only valid final states, no intermediate cutoff; range must be checked before packing
  end=st[ix]+delta;ok=(end.max(axis=1)<8);ix=ix[ok];amp=amp[ok];end=end[ok]
  dest=codes[ix]+np.array([delta[:13]@powers,delta[13:]@powers]);rows=np.fromiter((index.get(tuple(x),-1) for x in dest),dtype=int,count=len(dest));ok=rows>=0
  rr.extend(rows[ok]);cc.extend(ix[ok]);vv.extend(c*amp[ok])
 return coo_matrix((vv,(rr,cc)),shape=(len(st),len(st))).tocsr()+diags(st@freq)
ref=[(0.,0.),(-.000505224639776175,-.000685351348251146),(-.0004718383113012925,-.0006093323786416447)]
for m in range(3):
 E=[[],[]]
 for N in range(3):
  states=[a+b for k in range(m+1) for a in conf(N+k) for b in conf(k)]
  for tag,poly in enumerate([literal,wick]):
   H=build(poly,states);assert np.max(abs((H-H.T).data),initial=0)<1e-11
   if len(states)<30:ev,v=eigh(H.toarray(),subset_by_index=(0,0));ev=ev[0];v=v[:,0]
   else:
    ev,v=eigsh(H,k=1,which='SA',tol=1e-12,v0=np.cos(np.arange(len(states))+.123));ev=ev[0];v=v[:,0]
   residual=np.linalg.norm(H@v-ev*v);assert residual<1e-8;E[tag].append(ev);print('Fock',N,m,len(states),tag,float(ev),float(residual),flush=True)
 curv=[a[2]-2*a[1]+a[0] for a in E];print('curvature',m,curv);assert np.max(abs(np.array(curv)-ref[m]))<1e-9
# phase response by direct Fourier diagonalization, not matrix inverse; null derived from linear mixed source norm.
D=np.zeros(50);Q=np.zeros((50,2))
for name,sgn in [('tetrahedron',1),('octahedron',-1)]:
 g=s['geom'][name];D[g['v_offset']:g['v_offset']+g['V']]=sgn*g['Pdip'][:,0]
D/=np.linalg.norm(D);g=s['geom']['dodecahedron'];x,y,z=s['unitrows'](g['points']).T;Q[g['v_offset']:g['v_offset']+g['V']]=np.c_[x*x-y*y,x*x+y*y-2*z*z]
N=24;t=np.arange(N);f=2*np.pi*t/N
# for L_{j+1,j}=-exp(2i theta), eigenvalue 2-2 cos(2theta-f)
def response(h,theta):
 return np.array([np.fft.ifft(np.fft.fft(h@p,axis=0)/(mu+2*s['r']**2*(1-np.cos(2*theta-f)))[:,None],axis=0) for p,mu in zip(P,[18,16])])
# derive nulls without using proposed c, solve 2-vector least squares rank 1
MIX=2*(F@D)[:,None]*(F@Q);refs=[.08586366707487103,.18749275085449987]
for killed in [1,0]:
 A=P[killed]@MIX;c=-np.dot(A[:,0],A[:,1])/np.dot(A[:,1],A[:,1]);assert np.linalg.norm(A@np.array([1,c]))<1e-12
 q=Q@np.array([1,c]);q/=np.linalg.norm(q);d=np.exp(2j*f)[:,None]*(F@D);v=np.exp(3j*f)[:,None]*(F@q);bare=np.array([np.linalg.norm(p@(2*(F@D)*(F@q))) for p in P]);assert abs(bare[1-killed]-refs[1-killed])<1e-12
 for theta in (0.,s['theta']):
  A,B,C=[response(h,theta) for h in (d*d,2*d*v,v*v)];phase=np.array([1,1j,-1,-1j]);Y=A+phase[:,None,None,None]*B+phase[:,None,None,None]**2*C
  assert np.linalg.norm(np.mean(Y*np.conj(phase)[:,None,None,None],axis=0)-B)<1e-12
  print('phase',killed,c,theta,np.linalg.norm(B,axis=(1,2)).tolist())
# New drift-controlled phase cycle: independent arbitrary complex A,B,C, affine drift in all components, fixed reference.
# A paired schedule for p and local oscillator k, each readout reconstructed at its own midpoint.
rng=np.random.default_rng(1446);n=4096;coef=rng.normal(size=(3,n))+1j*rng.normal(size=(3,n));slope=.03*(rng.normal(size=(3,n))+1j*rng.normal(size=(3,n)));ref=(1+1j)/np.sqrt(2)
# First synthesize full intensity schedule. A globally palindromic schedule is insufficient for affine amplitude drift:
# averaging intensities gives |Y_mid+R|^2 + t^2 |Y'|^2, different for each quadrature.
# Repair: use four phase/reference cells, at times +/-a,+/-b per cell, interpolate averaged intensity linearly in t^2.
# This exactly reconstructs midpoint intensity for affine complex amplitude and constant reference.
def intensity(p,k,t):
 phase=1j**p;Y=(coef+t*slope)[0]+phase*(coef+t*slope)[1]+phase**2*(coef+t*slope)[2];return abs(Y+ref*1j**k)**2
naive=np.empty((4,4,n));paired=np.empty_like(naive);repair=np.empty_like(naive);ideal=np.empty_like(naive)
for p,k in it.product(range(4),repeat=2):
 j=4*p+k;a=j+1;b=j+17
 naive[p,k]=intensity(p,k,j-7.5)
 ia=(intensity(p,k,a)+intensity(p,k,-a))/2;ib=(intensity(p,k,b)+intensity(p,k,-b))/2
 paired[p,k]=ia;repair[p,k]=(b*b*ia-a*a*ib)/(b*b-a*a);ideal[p,k]=intensity(p,k,0)
def demod(I):
 Y=(I[:,0]-I[:,2]+1j*(I[:,1]-I[:,3]))/(4*np.conj(ref));return np.mean(Y*np.array([1,-1j,-1,1j])[:,None],axis=0)
for name,I in [('naive',naive),('paired',paired),('repaired',repair),('ideal',ideal)]:
 error=demod(I)-coef[1];print('drift',name,'rms',np.sqrt(np.mean(abs(error)**2)),'max',np.max(abs(error))); 
 if name in ('repaired','ideal'):assert np.max(abs(error))<1e-12
# noise cost: each intensity noise independent sigma^2; variance gain vs single exposure per cell = (a^4+b^4)/(2*(b^2-a^2)^2).
A=np.arange(1,17);B=A+16;gain=(A**4+B**4)/(2*(B**2-A**2)**2);print('drift noise variance gain mean/min/max',gain.mean(),gain.min(),gain.max());assert np.all(gain>=.5)
print('PASS')

```

## Exact local stdout

```text
M spectrum [0.12739440061214757, 0.12739440061214757, 0.12739440061214785, 0.13746779958527916, 0.1374677995852796]
stiffness min 1.805591173436911
Wick coefficient error 5.551115123125783e-17
Fock 0 0 1 0 0.16427970025175037 0.0
Fock 0 0 1 1 0.0 0.0
Fock 1 0 5 0 1.6421904629309192 0.0
Fock 1 0 5 1 1.4142135623730951 0.0
Fock 2 0 23 0 3.1201012256100875 2.441865429267807e-15
Fock 2 0 23 1 2.828427124746186 4.628105253066216e-15
curvature 0 [np.float64(-4.996003610813204e-16), np.float64(-4.440892098500626e-15)]
Fock 0 1 26 0 0.15715155426296737 1.6852845633819853e-16
Fock 0 1 26 1 0.0 0.0
Fock 1 1 120 0 1.626657181429713 3.883639104307642e-15
Fock 1 1 120 1 1.409089846078033 2.916182692527993e-15
Fock 2 1 398 0 3.0956575839566827 4.177332690466165e-15
Fock 2 1 398 1 2.8174943408078197 8.242737523004439e-15
curvature 1 [np.float64(-0.000505224639776064), np.float64(-0.0006853513482463214)]
Fock 0 2 555 0 0.14575914579923938 3.005725491235039e-15
Fock 0 2 555 1 -0.012948509428315462 3.2232175521470297e-15
Fock 1 2 1845 0 1.6134629979056583 1.099536124302688e-13
Fock 1 2 1845 1 1.3936839660188036 2.7888723749699163e-14
Fock 2 2 5596 0 3.0806950117007816 7.031523652096051e-14
Fock 2 2 5596 1 2.7997071090872843 7.639735366299605e-15
curvature 2 [np.float64(-0.0004718383112955471), np.float64(-0.0006093323786384424)]
phase 1 1.412022659166598 0.0 [0.021053271224977705, 2.0708676795441245e-17]
phase 1 1.412022659166598 2.399963229728653 [0.018145715365592313, 1.758483761491468e-17]
phase 0 -0.4305986891668775 0.0 [2.565638656914699e-17, 0.051085827463145106]
phase 0 -0.4305986891668775 2.399963229728653 [2.2135293345758802e-17, 0.043364467658167795]
drift naive rms 0.19178194179949043 max 0.6168677132543428
drift paired rms 0.04217493624952545 max 0.23145217597089485
drift repaired rms 5.859043606473854e-16 max 3.5427249768480108e-15
drift ideal rms 5.225309152686464e-16 max 3.0303191209571215e-15
drift noise variance gain mean/min/max 0.6807964316092014 0.5034842785493827 0.9444444444444444
PASS

```
