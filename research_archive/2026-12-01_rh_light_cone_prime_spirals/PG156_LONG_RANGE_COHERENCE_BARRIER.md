# P-G156 — Long-range collective coherence: all-time energy barrier
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped Hamiltonian bounds; P1/G1 OPEN. Manager handoff: no fundamental discovery; no notification.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, registry 6b2eba5c, current CI summary a9fdc369 (prior 18abe80, not this test); full PG155 at 9083b37b0f0a37d19b83b9cb1f2f19c865188447; geometry c633efb8 and board M156 a9683225 (relevant keyword scans and latest excerpts). PG154/155 exclude sparse spatial concentration and bounded-time finite-range ensemble coherence, not genuinely nonlocal coupling. Continue PG155's explicit next step with nonlocal normalized interactions. Board retains open traction as separate assignment; manager can redirect this lane back there after this bounded test. Older conversations, auxiliary peer records and literature not exhaustively retrieved; no literature novelty claim.

## Exact model and all-time obstruction
Use the same Hamiltonian as PG155 but replace K by I-W, where W is real symmetric positive semidefinite, nonnegative entrywise, and row-stochastic. Thus 0<=W<=I in operator order. Independently specified all-to-all or power-law normalized coupling, not an arithmetic operator. For instance W=B² for any symmetric stochastic nonnegative B. This represents an effective two-hop reciprocal coupling, not a claim about a particular material. Each site has one complex oscillator. In reference action and inverse angular-frequency units:
i zdot=(I-W)z-g (|z|²-1)z.
S=sum |z|² and H=z*(I-W)z-(g/2)sum (|z_j|²-1)² are conserved (real Hamiltonian and U(1) symmetry). Finite N global flow follows from S conservation. Initial |z_j|=1 and independent uniform phases. Set q=z*Wz, V=sum (|z_j|²-1)². Exactly, for every realization and time,
q(t)+(g/2)V(t)=q(0).
For focusing g>=0, positivity gives q(t)<=q(0). Let P_a be spectral projection of W onto eigenvalues >=a>0. Then a ||P_a z(t)||² <= q(t)<=q(0), since W is PSD. Since initial covariance is I, E q(0)=tr W. Thus, even at time sequences growing arbitrarily with N,
E[||P_a z(t)||²/N] <= tr(W)/(a N).
Stronger: E[sup_t ||P_a z(t)||²/N] <= tr(W)/(a N); the corresponding probability of ever exceeding fraction epsilon is <=tr(W)/(a N epsilon), by Markov. No ergodicity or time averaging assumptions. This extends PG155 beyond finite range and fixed times for the high-W-eigenvalue population, not all possible covariance modes. The uniform coherence fraction |mean z|² obeys the sharper bound tr(W)/N because the uniform vector has eigenvalue 1.

For ring power law B_ij proportional to cyclic distance^-alpha (off-diagonal, diagonal zero), symmetry gives tr(W)/N=sum b_d²= [sum d^-2alpha]/[sum d^-alpha]² with each cyclic distance counted at its multiplicity. Integral comparison yields Theta(N^-1) for 0<=alpha<1/2; Theta(log N/N) at alpha=1/2; Theta(N^(2alpha-2)) for 1/2<alpha<1; Theta(1/log²N) at alpha=1. All vanish; alpha=1/2 here is a conventional squared-coupling summability boundary, not a zeta-zero phenomenon. Thus focusing cannot populate a macroscopic fraction of wave action in strongly coupled collective modes even if long-range interactions and arbitrarily long evolution are permitted. The scale exponent and normalization come from the independently chosen interaction, not primes. For alpha>1 the bound need not vanish.

Complete coupling W=11*/N: q=N|mean z|², exact |mean z(t)|²+(g/2N)V(t)=|mean z(0)|². Therefore E|mean z(t)|²<=1/N. Additionally permutation symmetry of dynamics and initial law gives C=E[zz*] with identical diagonal 1 and identical real off-diagonal c. Its collective eigenvalue lambda=N E|mean z|² lies in [0,1]; all other eigenvalues (N-lambda)/(N-1). Thus tr C²=lambda²+(N-lambda)²/(N-1)<=N²/(N-1); effective ensemble rank N²/tr C² >=N-1 at ALL times, not just fixed times. For g=0 rank exactly N. This closes the loophole of arbitrarily long waiting in this particular normalized complete focusing network. For g<0 energy instead reads q=q0+|g|V/2 and no analogous barrier holds; this is a material-sign discriminator, not a universal statement. Neither low-W-eigenvalue selection nor alternative Hamiltonians excluded. No arithmetic input, no predicted prime/log spectrum.

## Physical test
In a reciprocal coupled guide/oscillator system, independently calibrate reference intensity I0, hopping angular frequency omega0 and the nonlinear shift coefficient g in omega0 units. Prepare equal intensities with independent randomized phases; measure the complex channel fields, project onto the independently measured W eigenvectors, and compare maximal collective intensity to initial q. Test complete coupling and normalized power-law couplings, then reverse the material nonlinearity or use linear control. In physical action units q and S multiply I0; H multiplies I0*omega0 (or the equivalent energy scale), time in 1/omega0. Prediction is all-time for ideal lossless autonomous Hamiltonian, not for externally driven, dissipative or noisy systems. No measured material coefficient or fitting used; selected models are hypotheses, not the Cathedral native operators.

## Executed certificate
Local container NumPy, OPENBLAS_NUM_THREADS=1 python /tmp/pg156.py, exit 0. Four sizes 32,64,128,256; five geometries complete, ring alpha .25,.5,1, symmetric random normalized control; g=+1,0,-1; 192 independent phase preparations per size, shared across geometry/sign, t=2, split-step .025 and 8 matched preparations replayed at .0125. 12,000 propagated trajectories (11,520 main, 480 refinement). Max normalized conserved quantity drift 5.02578873968762e-5, positive-sign inequality excess 1.0907941216942163e-14, max refined normalized state difference 5.3289691580391984e-5. All programmed assertions passed, with numerical tolerances disclosed in code. At N=256 complete: measured initial mean collective fraction .00342454957734, positive g .00170927020150, linear .00342454957734, negative g .0346832438700. N=32/64/128 positive-g complete fractions .0123806901/.00831685967/.00392466620; negative .188838173/.140504893/.0748080327. At N=256, tr(W)/N=.00424593543,.00605883476,.02776979655,.00469013066 for alpha .25,.5,1,random; g=+1 observed mean P_.25 population fractions: for alpha .25 uniform and high identical; alpha .5 high .00169372215; alpha 1 high .00490722789; random high .00170612335. The .25 alpha numerical high fraction is not quoted separately here; replay prints it. No inference of an asymptotic exponent from four sizes. Random control has no asserted asymptotic scaling. No independent integrator (same scheme with refinement), interval arithmetic, physical device, or CI replay; 192 preparations not sufficient to directly estimate full covariance rank at N=256, rank result is analytical. Negative sign collective increase at finite t is not evidence of macroscopic asymptotic selection. No spontaneous prime spectrum established.

Replay:
~~~python
import numpy as np
rng=np.random.default_rng(156)

def make(n,kind):
 d=np.arange(n);d=np.minimum(d,n-d)
 if kind=='complete': B=np.ones((n,n))/n
 elif kind=='random':
  A=rng.uniform(.5,1.5,(n,n));A=(A+A.T)/2;np.fill_diagonal(A,0)
  B=A/max(A.sum(1));B+=np.diag(1-B.sum(1))
 else:
  b=np.zeros(n);b[1:]=d[1:]**(-float(kind));b/=b.sum();B=b[(np.arange(n)[:,None]-np.arange(n))%n]
 W=B@B
 assert np.max(abs(W.sum(1)-1))<1e-12
 return W

def inv(z,W,g):
 q=np.sum((z.conj()*(W@z)).real,axis=0)
 v=np.sum((abs(z)**2-1)**2,axis=0)
 return np.sum(abs(z)**2,axis=0),q+g*v/2,q,v

def run(W,z,g,h,steps):
 e,U=np.linalg.eigh(W);assert min(e)>-1e-12
 L=(U*np.exp(-1j*h*(1-e)))@U.T
 x=z.copy()
 for _ in range(steps):
  x*=np.exp(1j*g*h/2*(abs(x)**2-1));x=L@x;x*=np.exp(1j*g*h/2*(abs(x)**2-1))
 return x

maxcons=0.;maxbound=0.;maxreplay=0.;count=0
for n in (32,64,128,256):
 z=np.exp(2j*np.pi*rng.random((n,192)))
 for kind in ('complete','0.25','0.5','1.0','random'):
  W=make(n,kind); e,U=np.linalg.eigh(W);assert e[0]>-1e-12
  a=e>=.25-1e-12;P=U[:,a];q0=inv(z,W,1)[2]
  for g in (1.,0.,-1.):
   x=run(W,z,g,.025,80);count+=z.shape[1]
   s,h,q,v=inv(x,W,g);s0,h0,_,_=inv(z,W,g)
   err=max(np.max(abs(s-s0)),np.max(abs(h-h0)))/n;maxcons=max(maxcons,err)
   y=run(W,z[:,:8],g,.0125,160);count+=8
   replay=np.max(np.linalg.norm(x[:,:8]-y,axis=0))/np.sqrt(n);maxreplay=max(maxreplay,replay)
   high=np.sum(abs(P.T@x)**2,axis=0);m2=abs(x.mean(0))**2
   if g>=0:
    excess=max(np.max(q-q0),np.max(.25*high-q0),np.max(n*m2-q0))/n
    maxbound=max(maxbound,excess);assert excess<.001
    if kind=='complete':
     assert np.max(m2-abs(z.mean(0))**2)<.001
   print(n,kind,g,'trace/N',np.trace(W)/n,'initial_q/N',q0.mean()/n,'high/N',high.mean()/n,'uniform',m2.mean(),'err',err,'replay',replay)
   assert err<.001 and replay<.003
print('TOTAL',count,'max normalized invariant drift',maxcons,'max bound excess',maxbound,'max refined trajectory diff',maxreplay)
~~~

RESUME HERE: complete normalized focusing coherence is obstructed at every physical time; low eigenvalue modes and defocusing not excluded. Do not interpret the power-law summability exponent as RH. Recommend ending focusing-lattice refinements and honoring board's homogeneous mixed-mode open traction lane, or (if manager prefers this mechanism) derive a defocusing instability time scale from incoherent initial phase data rather than scanning arbitrary times. No old gates, files, workflows or schedules changed.
