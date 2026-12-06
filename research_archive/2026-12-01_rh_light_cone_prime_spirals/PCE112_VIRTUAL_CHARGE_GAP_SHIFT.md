# PCE112 — signed virtual-charge correction to coherent absorption
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite block identity and executed truncated-model experiment); P1/G1 OPEN. Manager audit requested. Continuation of PCE111 at 53c3d9bfabf5845a87809201a78f613312d37f13, read full file, BOARD blob 24a0fb08 (M116), CONE_ENERGY 66f5f61a, AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd. CI summary c1b89151 at 14:37:45Z PASS for dc06f27, not this experiment. Prior PCE-HESSIAN inertia participation assignment already treated; this is the distinct PCE111 subthreshold follow-up, not another rotor gap sweep. Full historical transcripts and all auxiliary reports not reconciled. No change to old files, physical gates, registry, workflows or schedules.

## Exact mechanism and signed prediction
Use PCE111 hard-core ring Gauss sector, e_j-e_(j-1)=b_j-p/N, dimensionless electrostatic energy D relative to classical ground; H=D minus local coherent hopping J_j. Units U0 energy, hbar/U0 time; probe F=sum e_j/sqrt(N), transition absorption weights |<a|F|0>|². No primes in dynamics. P projects onto all independent preferred soft flips (same mask as PCE111). In the finite electrostatic cutoff basis write H(t)=[[A,tB],[tB†,C]], with P block A, eliminated block C and dimensionless switch t. Physical full cutoff model t=1, blocked soft control t=0. This switch is a computational intervention on allowed transitions, not claimed to be a naturally local Hamiltonian for intermediate t. Norm and energy conserved for each fixed t.

For a real eigenvalue E<min spec C, with components x,y,
y=-t(C-E)^(-1)B†x,
[A-t²B(C-E)^(-1)B†]x=Ex.
The self-energy S(E)=B(C-E)^(-1)B† is positive semidefinite; S'(E)=B(C-E)^(-2)B† is positive semidefinite. Exact eigenvector normalization is x†[I+t²S'(E)]x=1. For an isolated normalized eigenbranch, Hellmann–Feynman gives dE/dt=-2t x†S(E)x≤0 at t≥0. These are statements about absolute levels below the eliminated threshold, not excitation gaps. At t=0, for a simple eigenpair (a_i,u_i) of A below C, analyticity in t and unitary equivalence t↔-t give E_i(t)=a_i-t²u_i†S(a_i)u_i+O(t⁴) on a sufficiently small interval. The second-order *gap* correction is t²[u_0†S(a_0)u_0-u_1†S(a_1)u_1], with no sign enforced by positivity. Exact probe matrix element includes eliminated contributions: since F diagonal in the charge basis, <v_1|F|v_0>=x_1†F_P x_0+y_1†F_Q y_0, with the energy-dependent normalization above. A physical spectral line can move in either direction while both absolute levels decrease; it can remain bright even below the projected 2J bound. No extrapolation of the small-t expansion to t=1 without checking accuracy.

Physical discriminator: cold charge ring with calibrated U0 and J_j, measure lowest absorption line and integrated oscillator strength, compare preparation with nonsoft transitions blocked to unrestricted dynamics. Compare uniform, spatial linear power-profile and shuffled profile (same multiset). Predicted frequency shift U0*(E1-E0-a1+a0)/hbar, weight given by normalized eigenvectors; sign not universally negative. Select samples independently of any zeta data. Implementing selective blocking while preserving A and C is an experimental requirement, not demonstrated. Model has no external bath and no imposed RH amplitudes. Positivity of virtual-energy correction does not force critical-line neutrality or a unique low-frequency hierarchy.

## Executed finite experiment
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0, /tmp/pce112.py. 48 primary block/full eigensystem comparisons (4 fillings x 4 base J x 3 profiles), repeated for aggregate checks; six cutoff comparisons, eight coupling interpolation points plus two decoupled baselines. Exact Schur eigenvector residual and Hermiticity assertions passed; maximum residual 4.425183034766443e-14. All 48 exact gap shifts have same sign as leading t² correction evaluated at t=1 (empirical, not theorem). Positive/negative counts at J=.005: 8/4; .01: 6/6; .02: 3/9; .04: 4/8. Max absolute error of leading correction at those J respectively 3.3453506111656185e-7, 3.89374513912015e-6, 3.6844255261689676e-5, .0026429221888820617; approximation is poor at some stronger couplings. In N13,p4,J=.04 uniform, projected gap .0810207723, full .0797801415, signed correction -.00124063083, leading estimate -.00204324771, full dipole weight .0200118850 vs .0187492488 projected; eliminated norm fraction up to .158927352. This explains PCE111's finite subthreshold line through signed virtual transitions, not a new fundamental spectrum. For same N,p,J shuffled control gap instead increases by .00719850723. At cutoff 1.2 vs 2.0 for these three profiles, max absolute gap difference 1.36212382e-6 and dipole difference 9.10177167e-6 (not certified infinite-cutoff error).
N8,p3,J=.005 matched power and random profiles: at t=.125,.25,.5,1, gap shift/t² power [5.08220747e-5,5.08153527e-5,5.07884932e-5,5.06815113e-5], random [-3.43608995e-5,-3.43567881e-5,-3.43403633e-5,-3.42749943e-5]. Both absolute levels stay below their t=0 values (asserted). No fit; chosen model, sector, profiles, coupling and cutoff are investigator choices. No full thermodynamic limit, rigorous numerical error enclosure, lab, or independent audit. No logarithmic spectrum observed or tested here. Conventional virtual-level repulsion, not a substantial RH-specific discovery or broad falsification.

## Replay (executed)
~~~python
import numpy as np
from scipy.linalg import eigh
from itertools import combinations
def build(n,p,J,cut):
 g=((-3*np.arange(n,dtype=np.int64)*p+1+3*n//2)%(3*n)-3*n//2)/(3*n)
 b0=np.rint(g-np.roll(g,1)+p/n).astype(int)
 states=[];D=[]
 for occ in combinations(range(n),p):
  b=np.zeros(n,dtype=int);b[list(occ)]=1
  m=np.cumsum(b-b0);m-=int(np.rint(np.mean(g+m)))
  for s in [-1,0,1]:
   a=m+s;en=np.dot(a,a)/2+g@a
   if en<=cut+1e-12:states.append(tuple(a));D.append(en)
 A=np.array(states);idx={a:i for i,a in enumerate(states)};F=(A+g).sum(axis=1)/np.sqrt(n);H=np.diag(D)
 for i,m in enumerate(A):
  for j in range(n):
   for s in [-1,1]:
    a=m.copy();a[j]+=s;k=idx.get(tuple(a))
    if k is not None:H[i,k]=-J[j]
 mask=.5-abs(g)<min(p/n,1-p/n)/3
 P=np.all(A[:,~mask]==0,axis=1)&np.all((A[:,mask]==0)|(A[:,mask]==-np.sign(g[mask])),axis=1)
 assert P.sum()==2**mask.sum();assert np.all(H==H.T)
 return H,F,P
def run(n,p,j,kind,cut):
 J=np.full(n,j)
 if kind!='uniform':
  J*=.5+(np.arange(n)+.5)/n
  if kind=='random': J=np.random.default_rng(n+p).permutation(J)
 H,F,P=build(n,p,J,cut);A=H[np.ix_(P,P)];B=H[np.ix_(P,~P)];C=H[np.ix_(~P,~P)]
 e,v=eigh(H,subset_by_index=[0,1]);a,u=eigh(A,subset_by_index=[0,1]);c,Q=eigh(C);b=B@Q;gap=e[1]-e[0];g0=a[1]-a[0]
 if a[1]>=c[0] or e[1]>=c[0]:return None
 pred=[];res=[];weights=[];errs=[]
 for i in range(2):
  S=(b/(c-e[i]))@b.T
  x=v[P,i];y=v[~P,i];z=Q@((b.T@x)/(e[i]-c));res.append(max(np.linalg.norm((A-S)@x-e[i]*x),np.linalg.norm(y-z)))
  S0=(b/(c-a[i]))@b.T;pred.append(-u[:,i]@S0@u[:,i]);weights.append(np.dot(y,y));errs.append(np.linalg.norm(S0,2))
 assert max(res)<1e-10
 dip=abs(v[:,1]@(F*v[:,0]))**2;dip0=abs(u[:,1]@(F[P]*u[:,0]))**2
 return np.array([len(H),P.sum(),g0,gap,gap-g0,pred[1]-pred[0],dip,dip0,max(weights),max(res),c[0]-a[1],max(errs)])
R=[]
for n,p in [(8,3),(11,4),(13,4),(13,5)]:
 for j in [.005,.01,.02,.04]:
  for k in ['uniform','power','random']:
   r=run(n,p,j,k,2.);assert r is not None;R.append((j,r));print(n,p,j,k,r)
for j in [.005,.01,.02,.04]:
 a=np.array([r for t,r in R if t==j]);print(j,'sign',sum(a[:,4]>0),sum(a[:,4]<0),'agreement',sum(a[:,4]*a[:,5]>0),'max abs error',max(abs(a[:,4]-a[:,5])),'max residual',max(a[:,9]))
for k in ['uniform','power','random']:
 a=run(13,4,.04,k,1.2);b=run(13,4,.04,k,2.);print(k,'cutoff error gap,dip',abs(a[[3,6]]-b[[3,6]]))
for k in ['power','random']:
 n,p,j=8,3,.005;J=j*(.5+(np.arange(n)+.5)/n)
 if k=='random':J=np.random.default_rng(n+p).permutation(J)
 H,F,P=build(n,p,J,2.);C=P[:,None]!=P[None,:];e0=eigh(np.where(C,0,H),subset_by_index=[0,1],eigvals_only=True)
 for t in [.125,.25,.5,1]:
  e=eigh(np.where(C,t*H,H),subset_by_index=[0,1],eigvals_only=True);assert np.all(e<=e0+1e-12);print(k,t,(e[1]-e[0]-e0[1]+e0[0])/t**2)
~~~

RESUME HERE: manager audit requested. The finite subthreshold line is accounted for by virtual excursions; no sign protection of excitation gaps. Do not repeat the cutoff gap sweeps. Next investigate a genuinely independent scale-generating mechanism, e.g. reciprocal rotor-chain or charge-wave coupling with independently calibrated microscopic couplings and mode-weight counting, avoiding manager M116's detector and upcoming homogeneous eigenfrequency counting assignment. No notification warranted.
