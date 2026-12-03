# PSI27 — 2026-12-03 — spatially local collective saddle escape: preparation clock and sign-domain density

Preflight: read root AGENTS, continuity, BOARD through P-M32 (many-channel escape assignment), SPIRAL_INTERACTIONS.md tail, PSI23_MULTICHANNEL_ESCAPE.md (90cfb42d522f706d2748b7e90908e84ee053e1a1), PSI24_MANY_CHANNEL_LIMIT.md (c3d5d3037a4f2d7dbf98c67cd08e28e27d5d1c97), PSI26_RECIPROCAL_RECOIL_CAVITY.md (6c68535e99bfd1b2f95ebd2c7b0625bbcd39f82e), supplied conversation, directory listing. PSI23 finite independent unstable rates and PSI24 growing number of mean-field channels did not cover a spatially local *collective* continuum band of unstable modes. Do not duplicate manager's accelerated clock or massive cavity. Full historical transcripts, other specialist auxiliary notes and unrelated Cathedral ledgers not exhaustively recovered. No changes to prior records, gates, schedules or protected workflows. Literature check: Boyanovsky, Quantum Spinodal Decomposition, https://arxiv.org/abs/hep-th/9301095 reports square-root domain growth in weakly coupled scalar quantum field theory; Kim and Lee https://arxiv.org/abs/hep-ph/0005224 reports quench-dependent correlation scaling. Abstracts only checked. This is not a claim of novelty for spinodal growth. Here the specific test concerns calibrated preparation-dependent detection and a sign-domain observable with two different local elasticity orders.

## Model, dimensions and conservation

Periodic chain of N unit masses with dimensionless displacement x_j, velocity v_j. Set units from independently calibrated negative onsite curvature, quartic onsite stiffness and mass so that linear growth rate at uniform mode is 1. Spatial lattice spacing is the length unit for distances along chain (not necessarily the same as the transverse displacement unit). Let L be the positive discrete Laplacian 2x_j-x_(j-1)-x_(j+1). For m=1 (tension) or m=2 (bending), k>=0 independently calibrated coupling, use
H=1/2 sum_j (v_j^2-x_j^2)+1/4 sum_j x_j^4 + k/2 <x,L^m x>.
Equations x'=v, v'=x-k L^m x-x^3. All forces local (range one or two), autonomous after initial preparation; H is conserved and bounded below by -N/4. The linearization alone is unbounded below; it describes the pre-saturation regime, not a globally stable vacuum. In m=1 local energy e_j=v_j^2/2-x_j^2/2+x_j^4/4+k[(x_j-x_(j-1))^2+(x_(j+1)-x_j)^2]/4 obeys e'_j=J_(j-1)-J_j with J_j=-k(v_j+v_(j+1))(x_(j+1)-x_j)/2. m=2 energy is also local since <x,L²x>=sum(Lx)^2. Finite range does not mean strict relativistic light cone for continuous-time lattice. No external drive, prime labels, zeta modes, golden ratio, or fit.

Initial x=0, v=e a_j, where e>0 is preparation amplitude (not Euler's number), a_j independent N(0,1), or explicitly stated controls. Initial energy e² sum a²/2 is positive and conserved. Observable is a local detection at a specified physical time, not first escape across all sites; latter would require spatial extremes and temporal correlations. Neighbor signs count incipient domain walls (not topological defects protected at late times).

## Analytic predictions for linearized dynamics

Let q in [-pi,pi], w(q)=4 sin²(q/2), lambda(q)^2=1-k w(q)^m. Velocity-to-displacement gain G_t(q)=sinh(t lambda)/lambda, with sin(t sqrt(-lambda²))/sqrt(-lambda²) on stable band, and t at lambda²=0. Gaussian preparation remains Gaussian exactly. On infinite lattice normalized covariance C_t(r)=E[x_j x_(j+r)]/e² = integral G_t(q)^2 cos(qr)dq/(2pi). On finite periodic chain replace integral by discrete Fourier sum. For fixed k>0, t large, q near 0 dominates, lambda=1-k q^(2m)/2+o(q^(2m)). Rescale q=(kt)^(-1/(2m))u. Laplace asymptotics (uniform local bound lambda<=1-c q^(2m) for sufficiently small q, exponentially smaller contribution outside; threshold gain bounded by t exp(t max(Re lambda,0))) give
C_t(0) ~ A_m exp(2t)(kt)^(-1/(2m)), A_m=Gamma(1/(2m))/(8 pi m).
With r/(kt)^(1/(2m))->z, C_t(r)/C_t(0)-> [integral_R e^(-u^(2m)) cos(zu)du]/[integral_R e^(-u^(2m))du]. Finite-chain approximation in the joint limit N/(kt)^(1/(2m))->infty follows by rescaled Riemann sums with the same integrable tail bound. At fixed N the isolated uniform mode ultimately dominates instead; do not exchange limits. For m=1 the profile is exp(-z²/4); for m=2 it is not Gaussian spatially. In particular the RMS has an exponential multiplied by a power t^(-1/(4m)), not a universal half-envelope.

Exact sign-wall probability d(t)=P(x_j x_(j+1)<0)=arccos(C_t(1)/C_t(0))/pi for centered nondegenerate Gaussian pair: rotate two independent normal coordinates; the angle of the opposite-sign wedges is 2 arccos rho out of 2pi. For fixed unit separation, use 1-cos q~q²/2 and dominated convergence in the same scaling to obtain
d(t) ~ [Gamma(3/(2m))/Gamma(1/(2m))]^(1/2) (kt)^(-1/(2m))/pi.
Thus the ordinary tension and bending controls give domain-wall exponents 1/2 and 1/4 respectively, set by the order of local elasticity. Disconnected k=0 gives d=1/2 for independent centered Gaussian seeds and no coarsening. For colored Gaussian a=(b_j+b_(j-1))/sqrt(2), covariance integral instead has weight 1+cos q; same leading ratio and double variance coefficient, not prime selection. Rademacher seeds have the same covariance, but the finite Gaussian sign identity is not exact for them; compare empirically only.

Let t_e be the large positive solution of the RMS asymptotic equation e sqrt(A_m) exp(t_e)(k t_e)^(-1/(4m))=b, where b>0 is a fixed detector amplitude in the linear model. Then with ell=log(1/e),
t_e=ell + (1/(4m)) log ell + log(b/sqrt(A_m))+(1/(4m)) log k+o(1).
At physical time t_e+u for fixed u the single-site linear Gaussian detection probability tends to 2[1-Phi(exp(-u))], with Phi the standard normal CDF, since RMS tends to b exp(u). This is a continuous, measurable preparation law with a log-log correction and an elasticity-dependent coefficient, not a prime frequency ladder. For the nonlinear chain this is a weak-amplitude linear-response prediction only; no theorem at fixed b after nonlinear saturation. The prepared energy scale e²/2 converts ell to half log inverse energy by definition, not RH. The coupling order changes log-log coefficient, so local conservative collective escape does not force a universal critical exponent.

## Executed local certificate

Python NumPy/SciPy, /tmp/psi27.py, exit 0, OPENBLAS_NUM_THREADS=1. N=4096: 18 exact linear Fourier covariance evaluations (m=1,2; k=.4,1,2; t=20,80,320), nine 64-realization seed-control ensembles (576 preparations), k=0 tension, k=1 tension/bending, Gaussian/Rademacher/colored Gaussian. At t=320 maximum relative deviations of variance and sign-wall density from respective asymptotic formulas were .004324245 and .003906422 across six nonzero-coupling cases. At k=1,t=80 analytic sign densities .02523087449 (tension), .06225137837 (bending); Gaussian measurements .02526092529 and .06221771240; Rademacher .02516937256 and .06169891357. At k=0 white Gaussian .49845123291, Rademacher .50069427490; colored Gaussian .33324432373, exact .33333333333. Max relative seed-ensemble variance discrepancy <.012; max adjacent covariance ratio absolute discrepancy <.00139. No random phases assumed in arithmetic; randomness is actual specified mechanical preparation.

Nonlinear bounded Hamiltonian: N=512, 24 shared Gaussian seeds; m=1,2, t=20,40, target LINEAR RMS .03,.12, two Verlet steps .04,.02, 16 ensembles or 384 trajectory integrations (refinements counted). Preparation amplitude computed from independent linear variance, not fitted to nonlinear outputs. At fine step max relative displacement L2 deviation from exact same-seed linear field .007056546; max coarse/fine discrepancy .002124844. Every ensemble had identical aggregate final sign-wall counts to its corresponding linear control; not a claim of every sign or exact nonlinear law. Observed fractions at t=20,40: tension .04947916667,.03287760417, bending .08772786458,.07552083333. Max normalized sampled energy residual at fine step .00037899965, coarse .00046751137. Normalization is positive kinetic+absolute negative onsite+quartic+elastic energy, NOT the tiny conserved net initial energy; this is necessary because large opposite contributions cancel. No claim of relative conservation to net H0, rigorous numerical error enclosure, late saturation, physical measurement or CI. Fine step reduces displacement error; energy residual includes short-time stable-mode numerical error, not uniformly quadratic convergence over all samples. All scripted assertions passed. Choices of N, thresholds, coupling values, seed distributions and time windows are investigator-selected controls, not fitted constants.

Reproduction (same executed code; unused imports removed):
~~~python
import numpy as np
from scipy.special import gamma
rng=np.random.default_rng(20261203)
N=4096; q=2*np.pi*np.fft.rfftfreq(N); w=4*np.sin(q/2)**2
def gain(t,k,m):
 z=1-k*w**m; lam=np.sqrt(abs(z)); out=np.full_like(lam,t); p=z>1e-14; n=z< -1e-14
 out[p]=np.sinh(t*lam[p])/lam[p];out[n]=np.sin(t*lam[n])/lam[n];return out
def cov(t,k,m):
 g=gain(t,k,m)*np.exp(-t);return np.fft.irfft(g*g,n=N)
for m in (1,2):
 for k in (.4,1.,2.):
  for t in (20,80,320):
   C=cov(t,k,m); asym=gamma(1/(2*m))/(8*np.pi*m)*(k*t)**(-1/(2*m))
   pred=np.sqrt(gamma(3/(2*m))/gamma(1/(2*m)))*(k*t)**(-1/(2*m))/np.pi
   d=np.arccos(np.clip(C[1]/C[0],-1,1))/np.pi
   print('linear',m,k,t,C[0]/asym,d/pred,d)
   if t==320: assert abs(C[0]/asym-1)<.03 and abs(d/pred-1)<.03
for m,k in [(1,0),(1,1),(2,1)]:
 for typ in ['Gaussian','Rademacher','colored']:
  x=rng.normal(size=(64,N)) if typ!='Rademacher' else rng.choice([-1.,1.],size=(64,N))
  if typ=='colored':x=(x+np.roll(x,1,axis=1))/np.sqrt(2)
  t=80;g=gain(t,k,m)*np.exp(-t);y=np.fft.irfft(np.fft.rfft(x,axis=1)*g,axis=1,n=N)
  C=np.fft.irfft(g*g*((1+np.cos(q)) if typ=='colored' else 1),n=N);rho=C[1]/C[0];d=np.arccos(np.clip(rho,-1,1))/np.pi
  obs=np.mean(y*np.roll(y,1,axis=1))/np.mean(y*y); defects=np.mean(np.signbit(y)!=np.signbit(np.roll(y,1,axis=1)))
  print('seeds',m,k,typ,np.mean(y*y)/C[0],obs,rho,defects,d)
  assert abs(obs-rho)<.025 and abs(np.mean(y*y)/C[0]-1)<.08
N2=512; q2=2*np.pi*np.fft.rfftfreq(N2);w2=4*np.sin(q2/2)**2
seeds=rng.normal(size=(24,N2))
def lap(x):return 2*x-np.roll(x,1,axis=1)-np.roll(x,-1,axis=1)
def run(m,t,amp,dt):
 k=1.; z=1-k*w2**m; l=np.sqrt(abs(z));g=np.full_like(l,t);p=z>1e-14;n=z< -1e-14;g[p]=np.sinh(t*l[p])/l[p];g[n]=np.sin(t*l[n])/l[n]
 rms=np.sqrt(np.fft.irfft(g*g,n=N2)[0]);e=amp/rms
 x=np.zeros_like(seeds);v=e*seeds; H0=np.sum(v*v,axis=1)/2
 def f(x):return x-(lap(x) if m==1 else lap(lap(x)))-x**3
 def energy(x,v):
  a=np.roll(x,1,axis=1)-x if m==1 else lap(x);pos=np.sum(v*v+a*a+x**4/2,axis=1)/2;neg=np.sum(x*x,axis=1)/2;return pos-neg,pos+neg
 a=f(x);err=0.;steps=round(t/dt);dt=t/steps
 for j in range(steps):
  x=x+dt*v+dt*dt*a/2;an=f(x);v=v+dt*(a+an)/2;a=an
  if j%25==0 or j==steps-1:
   E,scale=energy(x,v);err=max(err,np.max(abs(E-H0)/np.maximum(scale,H0)))
 y=np.fft.irfft(np.fft.rfft(seeds,axis=1)*g*e,n=N2)
 rel=np.linalg.norm(x-y)/np.linalg.norm(y);d=lambda a:np.mean(np.signbit(a)!=np.signbit(np.roll(a,1,axis=1)))
 return x,rel,err,d(x),d(y),e
for m in (1,2):
 for t in (20,40):
  for amp in (.03,.12):
   a=run(m,t,amp,.04);b=run(m,t,amp,.02);ref=np.linalg.norm(a[0]-b[0])/np.linalg.norm(b[0]);print('nonlinear',m,t,amp,'coarse',a[1:],'fine',b[1:],'ref',ref)
   assert b[2]<.002 and ref<.008 and b[1]<.04
~~~

## Manager handoff / resume

Physical prediction: prepare a chain close to an unstable equilibrium with measured initial momentum covariance; independently measure dispersion curvature and local elastic order, record sign-wall density and amplitude-detection probability at successive physical times before nonlinear saturation. Compare disconnected, ordinary tension, bending, and random seed controls. Finite N and nonlinear saturation break the infinite-linear-time scaling. Distinguish local detection from global first passage. If robust exponent independence from measured elastic order were observed, this model would be falsified; it would not itself establish arithmetic. No logarithmic stationary spectrum, universal half exponent, golden scale or prime-specific signature has emerged. Scoped linear analytic derivation and finite nonlinear certificate CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1 OPEN. No user notification warranted: closely related correlation scaling is known and no decisive broad falsification or substantial new fundamental discovery is asserted. This completes the manager's requested spatially local extension of the multichannel escape family; retire further parameter sweeps unless a distinct physical prediction is identified. Next subject to fresh board: seek independent nonlinear selection after domain saturation with a genuinely discriminating observable (not an arbitrary identification of domain sizes with integers); if no mechanism, switch family rather than run another generic instability sweep. Shared note is the manager handoff; no independent audit, no CI or old workflow edits.