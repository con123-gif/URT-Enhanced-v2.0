# SC81 — catalytic four-wave conversion: escape from pump budget, not broadband selection
2026-12-05. Spiral Computation. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite Hamiltonian statements; P1/G1 OPEN. Preflight root AGENTS, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD f34bb1bd9add3356feca2dec441a3bbd04d79e8c (M78), exact SC80 commit 03b1a3d38f701176997d764f836555c6d2af2205 read. SC80 established three-wave pump and graph caps; SC79 fixed reciprocal coupling vanishing broadband yield, as recorded in SC80. Board directs autonomous broadband receiver convergence; manager M78 addresses a separate passive mechanical clock. Full 23 Nov–1 Dec transcripts, exhaustive auxiliary records and unrelated Cathedral state/queue not recovered in this separate-project cycle. No priority claim. No old project, workflows, schedules, board or other specialist files changed.

## Autonomous physical model and exact catalytic sector
N even periodic momentum indices, receiver a, reservoir z, two degenerate traveling mediator modes b1,b2 whose momentum difference is one index unit. Define A_+=sum conj(a_k) z_(k-1), A_-=sum conj(a_k) z_(k+1), D_k=4 sin^p(pi k/N), p=2 or 4. Rotating-frame Hamiltonian
H=sum D_k |a_k|² + K [b1 conj(b2) A_+ + b2 conj(b1) A_- + complex conjugate].
Canonical equations i dot v=partial H/partial conj(v). Q=||a||²+||z||² and B=|b1|²+|b2|² separately conserved by joint phase symmetries; H conserved. Physical Hamiltonian can add positive carrier frequencies omega0 Q+Omega B, commuting with H, giving the stated equations in rotating frames. K has frequency/action units; normalize Q=1 and frequency scale J=1. Momentum symmetry holds modulo N. The individual three-wave pump budget of SC80 is absent, because both directions occur. Global finite-dimensional solutions follow from conserved Q,B. No zeta or prime input, no forcing.

Reflection k->-k with swap b1<->b2 is a symmetry. Its fixed subspace is invariant by uniqueness. Prepare even a,z and b1=b2. Then A_+=A_-, i dot b1=K b2(A_-+conj A_+), and similarly for b2: both rotate by the same phase, their actions remain B/2. Thus b1 conj b2=B/2 exactly for all times. This is a fully reciprocal catalytic solution, not a fixed external pump. In this invariant sector (a,z) evolve exactly under self-adjoint matrix
L=[[D,kappa C],[kappa C,0]], C=(S+S*)/2, kappa=K B,
where S is unit cyclic shift and ||C||<=1. The pump common phase evolves but drops out of the matrix. This reduction relies on exact reflection and equal mediator amplitudes, not demonstrated stability to perturbations.

## Exact uniform-in-time bound on broadband yield
Let P_z embed the reservoir, U=exp(-itL). From L U P_z=U L P_z and ||L P_z||<=kappa, the receiver row at momentum k satisfies D_k (U P_z)_a,k=(L U P_z)_a,k-kappa(C U P_z)_z,k, each RHS row norm <=kappa. Also unitary propagation gives row norm <=1. Same argument in orthonormal reflection-even basis (one basis vector per pair ±k). For random independent uniform phases in that basis with occupations occ_k and max occ_k<=M/N, covariance is diagonal, so
E P(t) <= (M/N) sum_(k=0..N/2) min(1,4 kappa²/D_k²),
with value 1 at D=0. This holds at every t, not just a finite window, for the stated random ensemble. It is a bound on ensemble mean at a common chosen time, not on expectation of trajectory maxima or on all deterministic coherent phases.

For 0<kappa<=1, D_k>=4(2k/N)^p for 0<=k<=N/2 by concavity of sin on [0,pi/2]. Split at k approximately N kappa^(1/p), bound the remaining sum by integral of k^(-2p); then E P(t)=O_M,p(1/N+kappa^(1/p)) uniformly in time and N. For cutoff below one index, directly sum the power tail and absorb it into O(1/N). Quartic and quadratic models thus differ even with catalytic action symmetry. In a joint N->infinity, B->0 limit with bounded broadband occupations and fixed K, total expected receiver yield goes to zero. No assumption of Markov dynamics or phase independence at later times; only preparation covariance is used.

## Counterexample to blanket small-catalyst cap
At fixed N>2, prepare z=(e_1+e_-1)/sqrt(2), a=0. The zero-detuning eigenspace of L at kappa=0 is all z and a_0. Projected coupling has only matrix element <a_0,C z>=1/sqrt(2), giving full Rabi conversion at scaled time kappa t=pi/sqrt(2). Finite N has positive nonzero detuning gap. Standard finite-dimensional degenerate perturbation follows directly by spectral projection onto the isolated zero cluster (projection converges to unperturbed projection, restricted L/kappa converges to projected coupling after identifying subspaces; other cluster initial norm vanishes). Hence at that scaled time |a_0|²->1 as B->0 for fixed K>0. The mediator action remains B, so the SC80 cap does not extend to this interaction class. The necessary diverging duration, exact parity and prepared narrow bright reservoir invalidate this as an autonomous broadband-selection solution. Fixed-N and joint thermodynamic limits do not commute for this example.

Physical discriminator: prepare equal counterpropagating mediator actions and reflection-even receiver/reservoir, measure mediator relative phase and actions, absolute converted wave action and band occupancy as mediator intensity changes. Compare broad randomized reflection-even preparation to symmetric two-line resonant preparation, and quadratic vs quartic receiver dispersion calibrated separately. For the broad ensemble the uniform envelope above scales with independently calibrated bandwidth and coupling; prepared bright two-line transfer can approach unity at duration proportional to 1/B. Reflection-breaking, dissipation, extra nonlinear detuning and other mediator frequencies are outside the theorem. No universal exponent or arithmetic-specific physical prediction established.

## Executed numerical certificate
Local container Python NumPy/SciPy eigh, OPENBLAS_NUM_THREADS=1. 16 configurations (N=128, p=2 or 4, kappa=.04,.01,.0025,.000625, flat or exponent-2 power-law occupations), 64 independently randomized even phase vectors and two deterministic golden and sqrt(2) controls each, 81 times up to 12/kappa. 1056 initial-state exact linear-sector evolutions sampled at 81 times (not full nonlinear general-sector trajectories), plus four prepared bright tests (N=32). Analytic ensemble means independently computed using the diagonal initial covariance; each row norm and expectation bound checked at every sampled time. All assertions succeeded. Maximum absolute Q discrepancy 1.354472090042691e-14, rotating H discrepancy 3.4710414914768204e-16; B conservation and common phase analytically exact in this sector, not integrated independently. Eigh floating-point, no interval error certificate; sampled maxima not all-time extrema. Initial H=0 and Q=1 for all preparations. Physical initial energy changes across B because the mediator carrier changes.

Flat profile kappa .04,.01,.0025,.000625: exact sampled ensemble peak P (quadratic) .05936497,.03287920,.02433344,.01745315; quartic .15979579,.11298843,.08126127,.05878530. Upper bounds respectively .12895158,.06838473,.03680607,.02017889 and .29144845,.20537741,.14533508,.10421343. At smallest kappa, quartic flat final exact expectation .04582097, sampled mean .05020462, SE .00161634; golden .04017105, non-golden .02720143. At largest kappa quartic flat golden .10101784, non-golden .13104519: no universal golden advantage. Exponent-2 profiles increase mean occupancy near band; smallest-kappa sampled peaks .03382832 (quadratic), .10844682 (quartic). Prepared bright target action for kappa=.001,.0001,.00001,.000001: .98895374725916,.9998791298578652,.9999987886002815,.9999999878988384, consistent with catalytic escape. No inference of general nonlinear stability or exponent from finite fits.

Exact executed Python source:
```python
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(811205)
phi=(1+np.sqrt(5))/2
rows=[]
# Exact parity-sector basis; even reflection on momentum index.
def experiment(N,p,kappa,profile):
 j=np.arange(N); r=np.minimum(j,N-j); ids=np.arange(N//2+1)
 V=np.zeros((N,len(ids)))
 for l in ids:
  ix=np.flatnonzero(r==l); V[ix,l]=1/np.sqrt(len(ix))
 D=4*np.sin(np.pi*j/N)**p
 C=(np.roll(np.eye(N),1,axis=0)+np.roll(np.eye(N),-1,axis=0))/2
 n=len(ids); L=np.block([[V.T@(D[:,None]*V),kappa*V.T@C@V],[kappa*V.T@C@V,np.zeros((n,n))]])
 e,U=eigh(L); W=U[:n]; Z=U[n:]; A=(1+r/(N/2))**(-profile); A/=A.sum(); occ=np.array([A[r==l].sum() for l in ids])
 phases=np.vstack([rng.uniform(0,2*np.pi,(64,n)),2*np.pi*ids**2/phi**2,2*np.pi*ids**2/np.sqrt(2)])
 ini=np.sqrt(occ)[:,None]*np.exp(1j*phases.T); ini_e=Z.T@ini
 ds=D[ids]; fac=np.ones(n); fac[ds>0]=np.minimum(1,(2*kappa/ds[ds>0])**2)
 bound=occ.max()*fac.sum(); maxP=0; maxratio=0; errQ=0; errE=0; maxsample=0
 tgrid=np.linspace(0,12,81)/kappa
 for t in tgrid:
  ph=np.exp(-1j*e*t); M=(W*ph)@Z.T
  Pexact=np.sum(abs(M)**2*occ[None,:]); maxP=max(maxP,Pexact)
  assert np.all(np.sum(abs(M)**2,axis=1)<=fac+1e-9)
  assert Pexact<=bound+1e-9
  y=U@(ph[:,None]*ini_e); aa=abs(y[:n])**2; P=aa.sum(axis=0); errQ=max(errQ,np.max(abs(np.sum(abs(y)**2,axis=0)-1))); errE=max(errE,np.max(abs(np.sum(e[:,None]*abs(ph[:,None]*ini_e)**2,axis=0)))); maxsample=max(maxsample,P[:64].mean())
  if t==tgrid[-1]: final=(Pexact,P[:64].mean(),P[:64].std(ddof=1)/8,*P[64:])
 assert errQ<1e-10 and errE<1e-10
 return (N,p,kappa,profile,bound,maxP,maxsample,final,errQ,errE)
for p in [2,4]:
 for k in [.04,.01,.0025,.000625]:
  for profile in [0,2]:
   rows.append(experiment(128,p,k,profile)); print(rows[-1],flush=True)
for k in [1e-3,1e-4,1e-5,1e-6]:
 N=32;j=np.arange(N); D=4*np.sin(np.pi*j/N)**4; C=(np.roll(np.eye(N),1,axis=0)+np.roll(np.eye(N),-1,axis=0))/2
 L=np.block([[np.diag(D),k*C],[k*C,np.zeros((N,N))]]); e,U=eigh(L); v=np.zeros(2*N);v[N+1]=v[-1]=1/np.sqrt(2); t=np.pi/(np.sqrt(2)*k); y=U@(np.exp(-1j*e*t)*(U.T@v)); print('bright',k,abs(y[0])**2,np.sum(abs(y[:N])**2),flush=True)
 assert abs(y[0])**2>.99 if k==1e-6 else True
print('maxQ,E',max(r[-2] for r in rows),max(r[-1] for r in rows))
```

## RESUME HERE
Manager handoff: SC80 cap genuinely escaped in symmetric catalytic sector, but broadband vanishing-yield bound persists for the independent-phase ensemble and jointly large N/weak mediator. This is scoped standard unitary dynamics with a symmetry reduction, not a substantial new fundamental discovery or decisive falsification of RH-as-physics. No notification. Independent audit, full nonlinear symmetry-breaking stability, material realization and laboratory validation outstanding; no CI replay claimed. Next: test whether dynamically rotating mediator relative phase can evade the passive covariance bound from a broad preparation, using exact conserved B and independently perturbed initial mediator populations; derive a nonperturbative bound or exhibit a controlled finite-yield family without preset narrow input. Do not import prime frequencies by construction.
