# PSI60 — 2026-12-04 — phase-sensitive acoustic conversion and independently moving recoil resonances

Preflight: AGENTS.md, RESEARCH_STATE 91e1c96f, research log 4fccb595, protocol ca67d897 (openings), continuity protocol, manager BOARD latest M69 tail, SPIRAL_INTERACTIONS main anchor tail, and full PSI59 commit f1660524bb584d3ad0daf67e8549504c1748f366 retrieved. Manager's lane assignment remains calibrated many-channel escape joint distribution. PSI59 established the matched-dispersion bright-mode null and conditional binomial counts; this run measures actual coherence and changes the resonance kinematics rather than repeating coincidence measurements. Earlier full transcripts not retrieved beyond supplied history and repository. Dedicated project only; old queues, workflows, gates and schedules unchanged.

## Physical model and exact predictions

Use PSI59's two independent acoustic branches with a mobile tight-binding impurity. In units hbar=1, lattice spacing=1, hopping J=1/2 (sets energy), H= -cos(P-Q)+sum_(b,q) omega_b(q) n_bq+sum_(b,q) g_bq(a_bq+a_bq^dagger), Q=sum q n_bq, omega_b=2 c_b |sin(q/2)|, g_bq=D_b sqrt(2|sin(q/2)|/(2 N c_b)), q=2pi j/N excluding zero. This is a Hermitian fixed-crystal-momentum fiber with phase-rotated real strain couplings. For arbitrary P not on the ring mesh (P=1.1,.9 below), interpret it as the zero-canonical-momentum fiber with a static Peierls phase P in the impurity hopping, equivalently a boundary twist; NOT a nonallowed momentum of an untwisted ring. No time-dependent drive. P, sound speeds and D are independent controls. Project onto total occupation <= L. This truncation commutes with branch rotations and conserves energy and crystal momentum (modulo 2pi). Initial state bare vacuum. No prime or zeta coefficients are present.

For each q write G=sqrt(g1²+g2²), u=g1/G, v=g2/G, B=u a1+v a2, A=-v a1+u a2, and kappa=u v (omega2-omega1). (Inputs positive here.) Source couples only to B. The recoil depends only on total mode occupation per q. Free energy has cross term kappa (B^dagger A+A^dagger B). Thus the exact observable
n_D=sum_q <A^dagger A>=sum_q[v²<n1>+u²<n2>-2uv Re<a1^dagger a2>].
Dropping the last signed term gives the dephased-readout reference (an instantaneous measurement comparison, NOT a dynamically dephased evolution). A beam-splitter rotation with calibrated u,v and phase-sensitive mode populations measures this quantity.

At t=0 the vacuum has no dark component. H|0> produces only bright one-phonon states besides vacuum; the sole dark component of H²|0> is sum_q kappa_q G_q A_q^dagger|0>. Hence
n_D(t)=t^4 sum_q (kappa_q G_q)^2/4+O(t^6).
Real H, real number observable and real initial state make expectation even in t; for finite L,N the expansion is analytic. This includes recoil and both one- and two-phonon cutoffs. The exact equal-speed null persists to all orders. The fourth-order coefficient is independently calibrated; no fit.

For any finite projected evolution, only the mixing term contributes to the dark-number commutator. By Cauchy-Schwarz,
|d n_D/dt| <= 2 sqrt(n_D) sqrt(sum_q kappa_q² <B_q^dagger B_q>).
Integration (regularize sqrt(n_D+epsilon) first) yields sqrt(n_D(t)) <= integral_0^t sqrt(sum kappa² n_Bq(s)) ds <= t max|kappa| sqrt(L). The first inequality requires no occupation closure; second uses total-count cutoff. It is not a laboratory bound at arbitrary energy or cutoff-free infinite time.

An independent frequency discriminator follows in the Born limit D->0 at fixed t. Energy in one branch at q to order D² is omega(q) |g(q) t sinc(t delta(q)/2)|², sinc x=sin(x)/x, delta= -cos(P-q)+cos P+omega(q). For 0<q<pi, 0<P<=pi/2,
delta=2 sin(q/2)[c+sin(q/2-P)].
For 0<c<sin P the unique nonzero positive root is q*=2(P-arcsin c), with physical emitted angular frequency omega*=2c sin(P-arcsin c) in these units. No nonzero root for negative q in this range (impurity energy increment nonnegative). This resonant momentum and frequency move continuously with independently calibrated recoil and acoustic velocity; no integer lattice of physical frequencies is forced. At fixed such c,P, the scaled Born energy weight is proportional to sin²(q/2) t² sinc²(t delta/2). Away from any neighborhood of q*, its supremum is bounded uniformly in t, including near zero because delta has a nonzero linear slope there and the sin² numerator cancels it. At q* the weight grows as t². Thus its continuum maximizer tends to q*; on meshes of spacing o(1/t), the nearest mesh point realizes comparable t² growth and the same localization argument applies. This is a statement about the leading perturbative spectrum with ordered weak-coupling/long-time limits, not indefinite finite-D energy radiation. Near c=sin P convergence is slow because q* approaches zero, the coefficient shrinks and the gap slope becomes small. No fixed frequency universality.

## Executed certificate and receipts

Local Python/NumPy/SciPy with OPENBLAS_NUM_THREADS=1. 22 projected autonomous propagation cases (each 129 samples through t=32, plus each separate short-time t=.001 calculation); 24 Born-spectrum calculations at N=262144. Four coupling ratios 1, phi^-1, 2^-0.7 and seeded random 1.0575528252216115. Equal/unequal acoustic controls, L=1,2, N=16,32, independent c,P controls. Largest Hilbert dimension 2016. Max norm drift 2.6996183066785306e-12, energy drift 9.765521724602877e-13, direct annihilation-vector versus signed cross-term tomography discrepancy 1.1145598333150986e-16. Short-time ratios observed/predicted within 4.32e-7 of unity for nonzero kappa; equal-speed n_D < 1e-20 throughout. All final assertions passed. Initial Born localization assertion abs(qpeak-q*)<.02 at t=512 failed for P=.9,c=.75: peak .165286 vs root .103876 (N=32768). Retained this failure as slow near-threshold resolution, increased observation to 4096 and mesh N=262144, reran full certificate; not a tolerance change, no extrapolation to finite-D long-time. At t=512 finer mesh peak .165191; at t=4096 peak .108697. No claim of CI or lab execution.

At N=16,L=2,D=.08,r=1,P=pi/2, equal c=.6: final direct n_D=7.65e-27 while the incoherent reference=.308486; at unequal (.6,1.1), n_D=.190885 vs reference=.167861. Signed term can subtract OR add to the incoherent reference. Golden-ratio unequal n_D=.095658, generic power-law=.095040, random=.203941; no unique golden protection, and ratios differ in total coupling as well (not matched total strength). Max L=2 cutoff population .03879 among N=16 equal-speed controls, not a rigorous truncation error bound; N=32 weak cases <=.001344.

For N=32,L=2,D=.035,r=1, at t=32, pairs (P,c1), predicted q*, actual branch-1 maximum energy mode q:
(pi/2,.6) 1.854590,1.767146
(pi/2,.75) 1.445468,1.374447
(1.1,.6) .912998,.981748
(1.1,.75) .503876,.785398
(.9,.6) .512998,.589049
(.9,.75) .103876,.392699
The finite observation window and discrete mesh are substantial limitations. The Born maxima at t=4096, N=262144 in the same order are 1.854583,1.445465,.913006,.503937,.513021,.108697. This is ordinary recoil phase matching, not a detected arithmetic hierarchy. At finite D late dynamics might shift resonances further and recurrences occur. No controlled thermodynamic+Fock-cutoff limit. No independent laboratory or manager audit.

Reproduction (same executed script):

~~~python
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from itertools import combinations_with_replacement

def run(N,L,c,r,D,P,T=32,nt=129):
 q0=2*np.pi*np.fft.fftfreq(N)[1:]; M=len(q0); q=np.tile(q0,2); a=2*abs(np.sin(q/2)); speed=np.repeat(c,M); om=speed*a
 g=D*np.repeat([1,r],M)*np.sqrt(a/(2*N*speed)); p=g[:M]**2/(g[:M]**2+g[M:]**2); u=np.sqrt(p); v=np.sqrt(1-p); kap=u*v*(om[M:]-om[:M]); gb=np.hypot(g[:M],g[M:])
 S=[()]+[s for l in range(1,L+1) for s in combinations_with_replacement(range(2*M),l)]; idx={s:i for i,s in enumerate(S)}; n=len(S); nlow=sum(len(s)<L for s in S)
 diag=np.array([-np.cos(P-sum(q[i] for i in s))+sum(om[i] for i in s) for s in S]); I=list(range(n)); J=I.copy(); V=list(diag)
 AI=[]; AJ=[]; AV=[]
 for j,s in enumerate(S):
  for k in set(s):
   ss=list(s);ss.remove(k); i=idx[tuple(ss)]; z=np.sqrt(s.count(k));AI.append(k*nlow+i);AJ.append(j);AV.append(z);I.extend([i,j]);J.extend([j,i]);V.extend([g[k]*z,g[k]*z])
 H=coo_matrix((V,(I,J)),shape=(n,n)).tocsr(); A=coo_matrix((AV,(AI,AJ)),shape=(2*M*nlow,n)).tocsr(); z=np.zeros(n,complex);z[0]=1
 ts=np.linspace(0,T,nt); Z=expm_multiply(-1j*H,z,start=0,stop=T,num=nt,traceA=-1j*sum(diag)); norm=max(abs(np.sum(abs(Z)**2,axis=1)-1)); eng=max(abs(np.sum(Z.conj()*(H@Z.T).T,axis=1).real-diag[0])); assert max(norm,eng)<1e-9
 dn=[]; bn=[]; direct=[]; incoh=[]; src=[]; freq=[]
 for zz in Z:
  aa=(A@zz).reshape(2,M,nlow); B=u[:,None]*aa[0]+v[:,None]*aa[1]; dark=-v[:,None]*aa[0]+u[:,None]*aa[1]; b=np.sum(abs(B)**2,axis=1); d=np.sum(abs(dark)**2,axis=1); n1=np.sum(abs(aa[0])**2,axis=1);n2=np.sum(abs(aa[1])**2,axis=1); inco=np.sum(v*v*n1+u*u*n2); cross=np.sum(2*u*v*np.sum(aa[0].conj()*aa[1],axis=1).real); dn.append(sum(d));bn.append(sum(b));incoh.append(inco);direct.append(abs(sum(d)-inco+cross));src.append(np.sqrt(np.sum(kap**2*b)));freq.append(np.stack([n1,n2,d]))
 dn=np.array(dn); bn=np.array(bn); freq=np.array(freq); src=np.array(src); short=1e-3; zs=expm_multiply(-1j*H*short,z); aa=(A@zs).reshape(2,M,nlow); d0=np.sum(abs(-v[:,None]*aa[0]+u[:,None]*aa[1])**2); pred=np.sum((kap*gb)**2)*short**4/4
 assert max(direct)<1e-11
 if pred>0: assert abs(d0/pred-1)<1e-4
 else: assert max(dn)<1e-20
 assert np.max(np.sqrt(dn)-ts*max(abs(kap))*np.sqrt(L))<1e-10
 cut=np.array([len(s)==L for s in S]); maxcut=np.max(np.sum(abs(Z[:,cut])**2,axis=1)); peak=q0[np.argmax(freq[-1,0]*om[:M])]; qstar=2*(P-np.arcsin(c[0])) if c[0]<np.sin(P) and P<=np.pi/2 else np.nan
 return dict(N=N,L=L,c=c,r=r,D=D,P=P,dim=n,norm=float(norm),energy=float(eng),tomography=float(max(direct)),short_ratio=float(d0/pred) if pred else None,dark=float(dn[-1]),incoherent=float(incoh[-1]),bright=float(bn[-1]),cut=float(maxcut),qpeak=float(peak),qstar=float(qstar))

def born(N,c,P,T):
 q=2*np.pi*np.fft.fftfreq(N)[1:]; a=2*abs(np.sin(q/2)); om=c*a; gap=-np.cos(P-q)+np.cos(P)+om
 energy=om*a/(2*N*c)*(T*np.sinc(T*gap/(2*np.pi)))**2
 j=np.argmax(energy); qstar=2*(P-np.arcsin(c)); return q[j],qstar,energy[j]/energy.sum()

if __name__=='__main__':
 phi=(1+np.sqrt(5))/2; rng=np.random.default_rng(601204); ratios=[1,1/phi,2**(-.7),rng.uniform(.3,1.2)]; rows=[]
 for r in ratios:
  for c in [(.6,.6),(.6,1.1)]:
   for L in [1,2]:rows.append(run(16,L,c,r,.08,np.pi/2))
 for P in [np.pi/2,1.1,.9]:
  for c in [(.6,1.1),(.75,1.1)]:rows.append(run(32,2,c,1,.035,P))
 for row in rows: print(row)
 print('max residuals',*[max(x[k] for x in rows) for k in ['norm','energy','tomography']]); print('random ratio',ratios[-1])
 for P in [np.pi/2,1.1,.9]:
  for c in [.6,.75]:
   for T in [32,128,512,4096]:
    b=born(262144,c,P,T);print('born',P,c,T,b); assert abs(b[0]-b[1])<.02 if T==4096 else True
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite model identities and executed tests; P1/G1 OPEN. Physical discriminator: phase-calibrated polarization rotation measures n_D rather than raw anticorrelation; vary acoustic speed and impurity hopping phase separately and use independently calibrated dispersion to predict q*, comparing energy-resolved phonon populations at finite observation times. This is a conventional recoil and interference mechanism, no laboratory discovery, no independently generated primes or RH-specific spectrum. Do not claim a broad falsification. Manager handoff: phase-sensitive cancellation is real in the chosen Hamiltonian, but kinematic resonances are tunable and their apparent shifts can be resolution artifacts. RESUME HERE: avoid more parameter sweeps on the same linear-branch model; test a local anharmonic branch interaction with reciprocal phonon conversion and a calibrated dispersion, looking for a genuinely self-generated hierarchy with controls and a conservation ledger. No routine notification.