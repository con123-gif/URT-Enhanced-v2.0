# AS51 — gauge-frustrated mobile cluster assembly (2026-12-03)

Manager handoff M46 BOARD blob 658432106d71ba5f5d25c678ebd32267133d892e: native cluster population formation, binding/transport ledger, no static preparations. AS50 commit 7a46c695e7238afff4acc3ca83e355181403346e retrieved in full; same-sign shortest-path theorem and local receiver current retained. AS43 was static caging, distinct from the present mobile model. Root AGENTS and Cathedral state/log/protocol/continuity excerpts checked, latest separate Cathedral summary at 16:25:13 UTC FAIL (not an AS51 certificate). Historical auxiliary records not exhaustively recovered. User's physics-first objective takes precedence; no Cathedral gates or workflows touched.

## Physical hypothesis and exact scoped falsification
Could gauge-invariant flux in reversible mobile cluster assembly exclude a composite while allowing prime-size clusters? Start with AS50's four constituents in an open chain, one emitted boson per merge, reversible conversion. Use complex merge amplitude g sqrt(p_b+1) exp(i theta_b) on bond b, conjugate for split; real matter translation -J/n and receiver hopping -W. Hermitian time-independent effective Hamiltonian, energy unit E0, time unit hbar/E0; constituent count and N_receiver+#clusters=4 exact. Binding law and conversion/receiver phases are investigator-selected; a static synthetic phase could be engineered but is not derived microscopically. No primes or zeta in the dynamics; golden angle is only a comparison flux.

A physical gauge-invariant six-step loop: two adjacent monomers at 0,1, spectators at 4,6; merge on bond 0; translate dimer right; move receiver quantum from bond 0 to 1; split; translate left monomer then right monomer back. Product of normalized directed matrix elements equals exp(i(theta_0-theta_1)); four negative real hops, two conjugate conversion factors. At pi gradient this is -1, so AS50's all-same-sign argument no longer applies globally. If W=0, U=exp(i sum_b theta_b N_b) conjugates the zero-phase H to H_phase, and initial vacuum and cluster populations are invariant. A uniform shift of all theta_b is similarly gauge even for W>0.

Nevertheless no choice of these bond phases (or arbitrary diagonal detuning or receiver hopping) can forbid the tetramer from the separated monomer initial state 0,2,4,6 at all times, for J,g>0. At least three merges and three translations required (cluster number and span), and explicit six-step path from AS50 saturates. Thus every shortest path has precisely three merges and three translations, with no receiver hops or splits. For any fixed final matter/receiver basis state, every such path has the same phase exp(i sum_b theta_b p_b) since each boson records its emission bond and none has moved. The three negative real hops contribute common sign; bosonic enhancement factors are positive. Consequently the norm-squared leading coefficient C=||P4 H^6 psi0/6!||^2 is strictly positive and identical to zero flux. P4(t)=C (E0 t/hbar)^12+O((E0 t/hbar)^13); do not assume even probability for complex H. This is exact for all bond conversion phases in this model, including random phases and pi flux, not just tested values. It does not rule out state-dependent phases, matter exchange in higher dimensions, different conversion mechanisms, interference at later times, or broader RH-as-physics. Distinguishable receiver records explain why paths with different emission locations cannot destructively interfere at the earliest order; receiver mobility makes flux observable only at later order. This is a model-specific falsification of the proposed exact prime-only accessibility mechanism, not a new fundamental law. No logarithmic or zeta spectrum computed.

## Executed receipt and physical discriminator
Local container Python NumPy/SciPy expm_multiply, OPENBLAS_NUM_THREADS=1. 18 trajectories, L=8, 2485 states each, dimensionless t=0..18, 91 samples (one 181-sample repeat). Five uniform gradients, three power-law binding controls, six jointly random bond-phase/binding/onsite controls, two W=0 gauge controls, pi refinement and global phase shift control. All coefficient checks, Hermiticity and conservation assertions passed. C=1.3575168840e-11; max relative coefficient change 5.5511151231e-16. Peak tetramer probabilities:
zero .062375144614; pi/6 .062221435329; pi/2 .070112947522; pi .095514333844; golden angle .094411731661. Pi increases tetramer peak rather than suppressing it in this preparation. Power exponents .5,1.5,2 at pi: .093098615934,.017792775681,.00023617135338. Random controls .065347208696 to .10203978446. W=0 zero and pi both .036845547293. Global phase shift leaves all peak/end populations invariant within 1e-10; W=0 phase-control curves compared here by peak/end only. Max probability norm error 4.44089210e-15, total energy drift 8.37180260e-16, receiver count balance 1.99840144e-15. Same solver refinement, endpoint difference <1e-10; no independent CI receipt. No spatially resolved total energy-current claim; this extends AS50 local receiver number-current ledger without recomputing it for complex phases. In experiment calibrate J,g,W, bond phases by loop interferometry, and time-resolved four-cluster probability and emitted-bond occupation. Distinguish phase sensitivity at late times from leading short-time insensitivity. Coefficient tiny in chosen units; measurement feasibility not established.

Limitations: four constituents, one-dimensional excluded-volume hard rods, finite closed receiver, one-quantum conversion, imposed bond phases and material energies; no independent microscopic law, thermodynamic limit, laboratory validation or strict relativistic causality. No independently emergent arithmetic spectrum. Next distinct model: test microscopic state-dependent exchange phases or higher-dimensional exchange loops with actual mobile cluster assembly, not another fixed-cage sweep; require distinguishability control and conserved energy. Manager audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped theorem and local execution. No substantial new fundamental discovery or decisive broad falsification, no notification, schedules unchanged.

## Executed reproduction (as51.py)
Run with OPENBLAS_NUM_THREADS=1 python as51.py. Output columns N, C, four peak fractions, four final fractions, loop real/imag, norm/energy/count errors.

~~~python
import numpy as np
from itertools import combinations
from functools import lru_cache
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
from math import sqrt
@lru_cache(None)
def rec(L,n):
 if L==1:return ((n,),)
 return tuple((k,)+p for k in range(n+1) for p in rec(L-1,n-k))
@lru_cache(None)
def states(L):
 S=[]
 for sites in combinations(range(L),4):
  for mask in range(8):
   c=[(sites[0],1)]
   for j in range(1,4):
    if mask>>(j-1)&1:
     if sites[j]!=sites[j-1]+1:break
     a,n=c[-1];c[-1]=(a,n+1)
    else:c.append((sites[j],1))
   else:S.extend((tuple(c),p) for p in rec(L-1,4-len(c)))
 return tuple(S)
def build(L,B,omega,phase,J=.18,g=.35,W=.55):
 S=states(L);ix={s:i for i,s in enumerate(S)};N=len(S);r=[];c=[];v=[];counts=np.zeros((4,N));P=np.array([p for _,p in S])
 def add(i,j,w):r.append(i);c.append(j);v.append(w)
 for i,(cl,p) in enumerate(S):
  add(i,i,-sum(B[n] for a,n in cl)+np.dot(omega,p))
  occupied={x for a,n in cl for x in range(a,a+n)}
  for j,(a,n) in enumerate(cl):
   counts[n-1,i]+=n/4;own=set(range(a,a+n))
   for d in [-1,1]:
    target=set(range(a+d,a+d+n))
    if min(target)<0 or max(target)>=L or (target-own)&occupied:continue
    cc=tuple(sorted(cl[:j]+cl[j+1:]+((a+d,n),)))
    add(ix[cc,p],i,-J/n)
   if j+1<len(cl):
    b,m=cl[j+1]
    if b==a+n:
     pp=list(p);pp[b-1]+=1;cc=cl[:j]+((a,n+m),)+cl[j+2:];k=ix[cc,tuple(pp)];w=g*sqrt(pp[b-1])*np.exp(1j*phase[b-1]);add(k,i,w);add(i,k,w.conjugate())
  for b in range(L-1):
   if not p[b]:continue
   for d in [-1,1]:
    q=b+d
    if not 0<=q<L-1:continue
    pp=list(p);pp[b]-=1;pp[q]+=1;add(ix[cl,tuple(pp)],i,-W*sqrt(p[b]*(p[q]+1)))
 H=coo_matrix((v,(r,c)),shape=(N,N)).tocsr();D=H-H.getH();assert not D.nnz or max(abs(D.data))<1e-13
 assert np.max(abs(counts.sum(0)-1))==0 and all(sum(p)==4-len(cl) for cl,p in S)
 x=np.zeros(N,complex);x[ix[tuple((a,1) for a in [0,2,4,6]),(0,)*(L-1)]]=1
 return H,x,counts,P,ix
def run(L,B,omega,phase,W=.55,nt=91):
 H,x,C,P,ix=build(L,B,omega,phase,W=W);target=C[3]>0;off=H-diags(H.diagonal());y=x.copy()
 for d in range(1,7):
  y=off@y/d
  if d<6:assert np.linalg.norm(y[target])<1e-15
 coeff=np.linalg.norm(y[target])**2
 cl=[((0,1),(1,1),(4,1),(6,1)),((0,2),(4,1),(6,1)),((1,2),(4,1),(6,1)),((1,2),(4,1),(6,1)),((1,1),(2,1),(4,1),(6,1)),((0,1),(2,1),(4,1),(6,1))]
 pp=np.zeros((6,L-1),int);pp[1:3,0]=1;pp[3,1]=1
 inds=[ix[a,tuple(p)] for a,p in zip(cl,pp)]
 prod=np.prod([H[b,a] for a,b in zip(inds,inds[1:]+inds[:1])]);loop=prod/abs(prod) if W else 0j
 if W:assert abs(loop-np.exp(1j*(phase[0]-phase[1])))<1e-12
 Z=expm_multiply(-1j*H,x,start=0,stop=18,num=nt);prob=abs(Z)**2;F=prob@C.T;E=np.einsum('ti,ti->t',Z.conj(),(H@Z.T).T).real
 err=[max(abs(prob.sum(1)-1)),max(abs(E-E[0])),max(abs(prob@P.sum(1)-4*(F@np.array([0,.5,2/3,.75]))))];assert max(err)<1e-9
 return np.r_[H.shape[0],coeff,F.max(0),F[-1],loop.real,loop.imag,err]
if __name__=='__main__':
 rng=np.random.default_rng(511203);n=np.arange(5);L=8;B=1.2*np.maximum(n-1,0);omega=np.full(L-1,1.2);b=np.arange(L-1);cases=[]
 for th in [0,np.pi/6,np.pi/2,np.pi,2*np.pi/((1+sqrt(5))/2)**2]:cases.append((f'flux{th:.6f}',B,omega,b*th,.55,91))
 for p in [.5,1.5,2.]:cases.append((f'power{p}',1.2*np.maximum(n-1,0)**p,omega,b*np.pi,.55,91))
 for j in range(6):cases.append((f'random{j}',np.r_[0,0,np.cumsum(rng.uniform(.6,1.8,3))],rng.uniform(.8,1.6,L-1),rng.uniform(-np.pi,np.pi,L-1),.55,91))
 cases.extend([('no_receiver_hop_zero',B,omega,b*0,.0,91),('no_receiver_hop_flux',B,omega,b*np.pi,.0,91),('refined_pi',B,omega,b*np.pi,.55,181),('global_phase',B,omega,b*np.pi+0.713,.55,91)])
 R={}
 for name,*args in cases:
  z=run(L,*args);R[name]=z;print(name,np.array2string(z,precision=10),flush=True)
 ref=R['flux0.000000'][1];assert all(abs(z[1]/ref-1)<1e-12 for z in R.values());assert np.max(abs(R['no_receiver_hop_zero'][2:10]-R['no_receiver_hop_flux'][2:10]))<1e-10;assert np.max(abs(R['flux3.141593'][6:10]-R['refined_pi'][6:10]))<1e-10;assert np.max(abs(R['flux3.141593'][2:10]-R['global_phase'][2:10]))<1e-10
 print('max errors',np.max(np.array(list(R.values()))[:,-3:],axis=0));print('max coefficient relative change',max(abs(z[1]/ref-1) for z in R.values()))
~~~
