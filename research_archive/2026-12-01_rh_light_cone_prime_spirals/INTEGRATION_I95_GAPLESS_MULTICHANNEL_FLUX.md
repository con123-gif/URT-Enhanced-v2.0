# P-I95 — gapless multichannel acoustic release: impedance and signed contact determine outgoing flux
2026-12-05. WORK IN PROGRESS / NOT independently audited. Exact effective-model candidate; physical identification pending. P1/G1 OPEN.

Preflight: root AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d; state 91e1c96fdf5cc470174397d83fde377bc05685fd; log 4fccb5959a7b8a8a482b6f90877883780556aa2b; protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461; continuity 61459cfddab270c187cf628ed60b84749d290a0c; board e38a22a8060c3759a411c57680936269db817cd2 (M95 I94 audit and handoff); I94 blob 547f24e7b212244dac196e15aba73ba0b78af024; manuscript 2ba6b108f98dc357b2718b618b388db7bcf453a1; obligations f1b44be5ee2c7b0fa229a4c16d5741637a84dc4b. Root/project-specific AGENTS fetched, latter absent. Prior I92 positive-gap outgoing theorem, I94 single gapless source, M95 reciprocal geometry-work distinction. This is a new multichannel gapless outgoing-energy calculation, not another detuning sweep. Full historical and auxiliary record retrieval and current CI replay incomplete. No literature novelty claim. Scope is separate RH physical-discovery project, no old gates, workflows, queues, registry or schedules changed.

## Physical model and exact candidate
One free source velocity v0, J independent ungrounded acoustic rails with mass-normalized velocities v_j and stiffness-normalized extensions r_j in l2(Z). Let c_j>0 be independently set dimensionless sqrt(k_j/m_j) relative to a common reference angular rate; physical wave speed is lattice spacing times the physical rate. Bq_n=q_(n+1)-q_n. Fixed real finite-support contact a_j, common dimensionless g, no arithmetic frequencies, gap matching or phase pumping. Dynamics:
 v0'=-g sum_j a_j^T v_j,
 v_j'=g a_j v0-c_j B^T r_j,
 r_j'=c_j B v_j.
H=(v0²+sum_j(||v_j||²+||r_j||²))/2 exactly conserved by bounded real skew generator M; initial (1,0,...). Ordinary momentum not guaranteed by ideal gyro bias. Geometry enters through independently selected c_j and contact; not dynamically generated geometry. Source and all rail thresholds are zero by displacement symmetry.

Write L=B^T B, Q_j(z)=a_j^T(z-c_j²L)^(-1)a_j. A_j=sum_n a_(j,n). Elimination gives source resolvent of iM:
 m(w)=1/[w(1-g² sum_j Q_j(w²))].
Off-band free Green function Q_j uses z=w²/c_j², S=sqrt(z)sqrt(z-4), R=(2-z+S)/2; Q_j=a_j^T[R^|n-m|]a_j/(c_j² S), S~z and |R|<1. In upper w half-plane Q_j(w²)=-i A_j²/(2 c_j w)+O(1) near 0 nontangentially. At least one A_j nonzero, define Gamma_j=g² A_j²/(2 c_j), Gamma=sum Gamma_j. Then Gamma m(Gamma u)->1/(u+i) for Im u>0. I94's weak-limit probability and compact scaled-time source amplitude convergence extend unchanged.

Actual exterior energy (not just source spectral weights): take free self-adjoint generator A0=iM0 with g=0, A=iM. A-A0 finite rank; complete wave operators on ac subspaces by Kato–Rosenblum. Scalar source m is algebraic (finite support, finite number of channels, uniform bulk), hence boundary analytic on open real intervals away from finitely many branch endpoints/poles; algebraic nonzero denominator has only finitely many additional exceptional points. Source measure has only ac and atoms, no singular continuous component. For each rail projection P_j, Abel average of exp(i A0 t)P_j exp(-i A t)e0 converges strongly to outgoing free channel vector: ac by wave operator completeness; pp by free rail having no eigenvectors, spectral theorem for each interacting atom and norm approximation by finite sums. Duhamel plus Fubini for eta>0 gives the Abel vector in free spectral representation as i g m(w+i eta) times the contact vector (unitary convention A=iM). Its norm limit, together with boundary convergence a.e., gives exact outgoing normalized energy
 P_j = integral_R g² |m(w+i0)|² [-Im(w Q_j(w²+i0 sign(w)))]/pi dw,
where w Q denotes boundary of analytic w Q_j(w²) and w²+i0 sign(w) means approach from Im w>0. The free velocity contact resolvent is wQ_j(w²). Equivalently fold to w>0:
 P_j = integral_0^(2 c_j) 2 g²[-Im Q_j(w²+i0)]/[pi w |1-g² sum Q_k(w²+i0)|²] dw.
No assumption of absence of remote bound states at finite g. Finite coordinate local energy of free ac state tends to zero (Fourier transform of L1 spectral density); interacting pp orbit precompact, hence spatial tails uniformly small. Thus P_j is ordered exterior limit, first t->infty (limsup/liminf if needed), then cut radius->infty. Not arbitrary simultaneous limits. In scaled positive frequency x=w/Gamma>0 the folded j density tends pointwise to (Gamma_j/Gamma) 2/[pi(1+x²)] from the edge expansion (A_j=0 yields zero). Fatou gives lower bounds Gamma_j/Gamma; their sum is 1, and total outgoing energy <=1 by conservation, hence all limits exist and equal
  lim_(g->0) P_j = (A_j²/c_j)/(sum_k A_k²/c_k).
The weak-coupling limit saturates total energy even if remote atoms occur at finite g. It is a generic radiation admittance law in mass-normalized variables, not a universal arithmetic fraction. A balanced receiver has vanishing weak-limit share despite nonzero coupling norm. If ALL A_j=0, cumsum b_j of a_j compactly supported, B^T b_j=-a_j; stationary vector (1,0,-g b_j/c_j)_j has source spectral weight [1+g² sum ||b_j||²/c_j²]^-1, unique stationary eigendirection in energy space. This is trapping, not zero-frequency radiation. No rate of vanishing for balanced channel claimed from two g values.

Finite cut energy flux: normalized energy is squared norm, not half. For interior rail sites lo..hi and bonds lo..hi-1, exterior includes cut bonds. With contact strictly inside, E_out' = 2 c_j (v_lo r_(lo-1)-v_hi r_hi) exactly by telescoping equations. Integrate signed flux, not absolute flux, compare independently to exterior norm. No physical exterior force measured in lab.

## Executed numerical certificate
Local Python NumPy/SciPy sparse expm_multiply, seed 951206. Four contact profiles uniform/inverse power/golden/seeded random with normalized sums; 128 complex resolvent evaluations across four g and two speed pairs, finest g=.05 max discrepancy .00132338325977581. Twelve primary finite-time trajectories (eight unbalanced, four balanced) N=1801 per rail, 161 samples, scaled endpoint Gamma t=8. Max total energy ledger 2.44249065e-15, terminal total rail fraction discrepancy .0188772858, exterior fraction discrepancy .0189357990, source amplitude discrepancy .0613126558. Coarse Simpson cut flux discrepancy up to .0046377725. Refined six runs: two same dynamics 641 samples, two independently changed speed pairs 641 samples, two weaker balanced controls N=2401, 1601 samples. Initial refinement aborted at first balanced case with 641 samples: cut-flux error 6.68288648e-5 exceeded 1e-6 assertion; increased temporal sampling (not relaxed tolerance), reran all six successfully. Refined max flux discrepancy 5.24726387e-8 and max energy ledger 2.88657986e-15. No claim of chain-length convergence (weaker balanced runs also changed g). Finite speed-times-distance guard is heuristic for discrete tails, not exact support. Terminal exterior fractions for uniform/random controls:
 speed 1,1.4 and A1=1,A2=.8 predicts .68627451,.31372549; at g=.2 observed .68340320,.31659105 (uniform first), .68433974,.31565415 (random first).
 speed .7,1.3 predicts .74370709,.25629291; observed .73681726,.26317091 and .73811765,.26185839.
 balanced second channel, g=.3 exterior fraction .00775624 (uniform first) and .01506967 (random first); at g=.2 .00344939 and .00670752. Balanced contact norm held nonzero. No special golden response. First refinement failure preserved above; no laboratory or independent CI replay. These are terminal finite radius/time measurements, not numerical proof of asymptotic theorem.

Exact replay (primary and corrected refinement in one script; the failed refinement can be reproduced by changing samples=1601 to 641 in the last loop):
~~~python
import numpy as np
from scipy.sparse import diags,bmat,csr_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import simpson
rng=np.random.default_rng(951206)
phi=(1+np.sqrt(5))/2
profiles=[np.ones(4),1/np.arange(1,5),phi**-np.arange(4),rng.uniform(.2,2,4)]
profiles=[a/a.sum() for a in profiles]
def q(w,a,c):
 z=w*w/c**2;S=np.sqrt(z)*np.sqrt(z-4);R=(2-z+S)/2
 return a@(R**abs(np.arange(len(a))[:,None]-np.arange(len(a))[None,:]))@a/(c*c*S)
def run(a,b,c,d,g,N=1801,samples=161):
 As=np.array([a.sum(),b.sum()]);cs=np.array([c,d]);gamj=g*g*As**2/(2*cs);gam=gamj.sum();target=gamj/gam
 j=N//2;B=diags([-np.ones(N-1),np.ones(N-1)],[0,1],shape=(N-1,N),format='csr')
 def C(a):
  v=np.zeros(N);v[j:j+len(a)]=g*a;return csr_matrix(v.reshape(1,-1))
 A,D=C(a),C(b);Z=csr_matrix((1,N-1));M=bmat([[csr_matrix((1,1)),-A,Z,-D,Z],[A.T,None,-c*B.T,None,None],[Z.T,c*B,None,None,None],[D.T,None,None,None,-d*B.T],[Z.T,None,None,d*B,None]],format='csr')
 assert (M+M.T).nnz==0
 y=np.zeros(M.shape[0]);y[0]=1
 T=8/gam;assert max(c,d)*T<j-50
 Y=expm_multiply(M,y,start=0,stop=T,num=samples,traceA=0)
 ledger=np.max(abs(np.sum(Y**2,axis=1)-1));assert ledger<1e-10
 er=[];out=[];fluxerr=[]
 for k,cc in enumerate([c,d]):
  start=1+k*(2*N-1);v=Y[:,start:start+N];r=Y[:,start+N:start+2*N-1];R=12;lo=j-R;hi=j+R
  E=np.sum(v*v,axis=1)+np.sum(r*r,axis=1);eout=E-np.sum(v[:,lo:hi+1]**2,axis=1)-np.sum(r[:,lo:hi]**2,axis=1)
  f=2*cc*(v[:,lo]*r[:,lo-1]-v[:,hi]*r[:,hi])
  fluxerr.append(abs(simpson(f,dx=T/(samples-1))-eout[-1]))
  er.append(E[-1]);out.append(eout[-1])
 err=max(abs(np.array(er)-target));exerr=max(abs(np.array(out)-target));amp=max(abs(Y[:,0]-np.exp(-np.linspace(0,8,samples))))
 assert err<.10 and exerr<.12 and amp<.15
 return target,np.array(er),np.array(out),ledger,err,exerr,amp,max(fluxerr),T
rows=[];res=[]
for i,a in enumerate(profiles):
 b=profiles[(i+1)%4]*.8
 for g in [.3,.2,.1,.05]:
  for c,d in [(1.,1.4),(.7,1.3)]:
   G=g*g*(a.sum()**2/c+b.sum()**2/d)/2
   e=max(abs(1/(u*(1-g*g*(q(G*u,a,c)+q(G*u,b,d))))-1/(u+1j)) for u in [1j,.5+.4j,2+.3j,-1+.7j]);res.append((g,e))
   if g==.05:assert e<.01
 for g in [.3,.2]:
  row=run(a,b,1.,1.4,g);rows.append(row);print('unbalanced',i,g,row)
for i,a in enumerate(profiles):
 b=np.diff(np.r_[0,profiles[(i+1)%4],0]);b=b/np.linalg.norm(b)*np.linalg.norm(a)*.8
 row=run(a,b,1.,1.4,.3);rows.append(row);print('balanced',i,row)
print('max errors ledger,total,out,amp,flux',np.max([r[3:8] for r in rows],axis=0))
print('resolvent finest max',max(e for g,e in res if g==.05),'checks',4*4*2*4)
for i in [0,3]:
 a=profiles[i];b=profiles[(i+1)%4]*.8
 row=run(a,b,1.,1.4,.2,samples=641);print('refine',i,row);assert row[7]<1e-6
 row=run(a,b,.7,1.3,.2,samples=641);print('speed',i,row);assert row[7]<1e-6
 b=np.diff(np.r_[0,profiles[(i+1)%4],0]);b=b/np.linalg.norm(b)*np.linalg.norm(a)*.8
 row=run(a,b,1.,1.4,.2,N=2401,samples=1601);print('balanced weaker',i,row);assert row[7]<1e-6
~~~

## Physical discriminator and limitations
Use independent ungrounded rails of calibrated mass/stiffness and a free inertial source with fixed gyroscopic couplers. Measure physical local power across distant cuts by velocity/strain in each rail, plus source velocity. Vary wave speed and signed contact sum independently, calibrate in mass-normalized coordinates before comparing ratios. Opposite signed contacts with equal nonzero norm isolate contact balance from density of modes. Compare uniform, power, golden and random geometries at same summed coupling. Finite travel, parasitic damping/grounding, bias momentum reservoir, finite distance and reflection constrain realization. The model chooses independent homogeneous bulk rates, finite fixed contact geometry, linearity and initial source impulse; it neither derives material geometry dynamically nor generates logarithmic temporal lines or critical zeta behavior. No fitted constants, no assertion of a new law of nature.

RESUME HERE: manager audit requested of multichannel scattering completeness/Abel proof, scaled density and flux ledger. Next obligation: derive a physically autonomous changing contact/impedance (including reciprocal geometry work, cf M95), measure joint exterior flux and frequency redistribution, compare frozen geometry and independently randomized geometry controls; no prescribed switching. Only I94 audited result promoted to canonical manuscript. No substantial fundamental discovery or decisive broader falsification; no user-facing notification.
