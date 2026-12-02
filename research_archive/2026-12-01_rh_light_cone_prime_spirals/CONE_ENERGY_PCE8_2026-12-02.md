# PCE8 — autonomous conservative phonon conversion, signed overlap and symmetry selection
2026-12-02 UTC. For RH Light Cone Manager audit. AGENTS.md and continuity protocol read; BOARD.md blob 9b179049b18b19544a0de88bc3c0f664dc9ff40b through P-M8 still lists PCE4 outstanding, but PCE4 already exists (blob 0307cc4ae6070b789f3b6a2e1b38c7dd7ca1a8bb, with 30 executed eigensystems and exact mixed Hessian, chord Schur cancellation and determinant test). PCE5, PCE6, PCE7 also present separately; PCE7 blob a5693cd2f67c92417f6b436819099159a50c5a66. Manager should reconcile these before assigning PCE4 again. PCE7 next question was autonomous local conversion rather than imposed cluster cardinality. Read AS12/13 latest arithmetic-spectrum multiport result; this experiment is distinct from serial junction composition, manager soliton collisions, and strain/probe geometry. Full older transcripts not retrieved; no claims imported from them. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite model equations; P1 physical-arithmetic link OPEN. No prior file or board edited. No literature novelty claim; related established multi-branch resonance literature includes Pezzi et al., https://arxiv.org/abs/2310.02287 (different Kelvin lattice).

## Model and selection law
Periodic diatomic chain with even number n of unit cells, masses M and 1 in units m0. Physical displacements in units a, time in sqrt(m0/K), energy in K a²; K positive spring constant. Dimensionless bond strain r_i=x_(i+1)-x_i. H=sum_i [m_i v_i²/2+U_i(r_i)], U_i(r)=r²/2+alpha_i r³/3+beta r⁴/4. alpha_i dimensionless, beta=1; alpha_i=±0.5 or 0. U''=1+2 alpha_i r+3 beta r²>=1-alpha_i²/(3 beta)>0, so stable positive potential and unique minimum at zero strain. Equations m_i x_i''=U_i'(r_i)-U_(i-1)'(r_(i-1)). Exact conserved energy and total momentum; local equal/opposite bond forces. No drive, damping, or prescribed frequencies beyond spring law and mass pattern. Not a relativistic field or an electromagnetic gauge system.

Linear Bloch stiffness for cell wavenumber k has diagonal 2, off-diagonal -(1+exp(±ik)); determinant after subtracting omega² diag(M,1) is M omega^4-2(M+1)omega²+4 sin²(k/2). Acoustic frequency at k=pi for M>1 is sqrt(2/M) (only heavy sites move); optical at k=0 is sqrt(2(1+1/M)). Two acoustic zone-edge waves can sum to optical zone-center frequency iff M=3, with crystal momentum satisfied modulo 2pi. This is an ordinary second-harmonic frequency condition, not an arithmetic input or prime selection. M=3 selected from resonance equation, not fitted. If alpha is uniform, initializing x_H,j=A(-1)^j, x_L,j=0 and zero velocities gives an exact nonlinear invariant single-mode orbit x_H,j=Q(t)(-1)^j, x_L,j=0, Q''=-2(Q+beta Q³)/M. Cubic force contributions cancel because each heavy sees opposite strains and the two strains adjacent to each light are equal. Thus even exact matching of frequencies and momenta is insufficient: optical readout is identically zero at all times.

For alternating alpha_(2j)=a0=0.5, alpha_(2j+1)=-a0, with the SAME linear dispersion, there is an exact invariant two-coordinate sector x_H,j=H+Q(-1)^j, x_L,j=L, center fixed, d=H-L, mu=M/(M+1). The light force is independent of j; heavy force has just the mean and staggered term. The exact reduced energy per cell is
E=mu d_dot²/2+M Q_dot²/2+d²+Q²-(2 a0/3)(d³+3d Q²)+beta/2(d⁴+6d²Q²+Q⁴).
The signed conversion term is -2 a0 d Q²; energy is nevertheless positive by the original bond convexity. The equations are
mu d''=-2d+2a0(d²+Q²)-2beta(d³+3d Q²)
M Q''=-2Q+4a0 dQ-2beta(3d²Q+Q³).
So coupling is genuinely reciprocal, not an externally prescribed oscillator drive. Initially Q=A cos(omega_a t)+O(A²) at fixed time, d=O(A²). At quadratic order d''+omega_o² d=(2a0/mu)A² cos²(omega_a t). At M=3 the resonant part of the zero-initial-data solution is a0 A² t sin(omega_o t)/(2mu omega_o); bounded static and transient terms also present. This perturbative term is not a uniform-in-time approximation through depletion. Off resonance the same quadratic-order response is bounded by a constant proportional to A²/|omega_o²-4omega_a²| at fixed nonzero detuning; no nonlinear all-time smallness claim. For general alpha_i, projection onto uniform sublattice difference at quadratic order has source (mean_even alpha-mean_odd alpha) A² cos²(omega_a t)/mu. For a uniformly permuted balanced sequence with N=2n total bonds, this coefficient contrast has mean zero and variance 4 a0²/(N-1) by sampling without replacement (distinct signs covariance -a0²/(N-1)). This is an exact leading coherent signed-overlap discriminator, not a random-phase closure or an infinite-time bound. Random patterns can activate other modes; higher-order optical transfer need not vanish even when contrast=0.

## Executed local numerical certificate
OPENBLAS_NUM_THREADS=1 python /tmp/pce8.py and /tmp/pce8_reduce.py, both exit 0, local Python NumPy SciPy. Full lattice velocity Verlet, N=32, dt<=.04, fixed initial heavy stagger mode, T=18/A, sample approximately .2. 27 cases M=2,3,4; A=.03,.06,.12; alternating, uniform and pure quartic; 8 balanced randomly shuffled controls at M=3,A=.06; 3 dt=.02 refinement and one N=64 repeat, 39 full lattice trajectories. Independent DOP853 exact two-coordinate ODE for all nine alternating cases. Measured peak optical quadratic energy readout divided by initial full energy, NOT a bounded energy fraction (nonlinear signed energy can make it exceed one). Uniform and quartic readings exactly zero numerically, consistent with invariant orbit. Alternating full lattice peaks (A=.03,.06,.12):
M=2: .0020228855,.0079915576,.0304441269
M=3: .9991106977,1.0137531446,1.0127817676
M=4: .0079275325,.0301314656,.1002172646.
Independent reduced ODE peaks:
M=2: .0020166005,.0079649079,.0303394136
M=3: 1.0026819088,1.0050545042,1.0085991874
M=4: .0079525875,.0301792174,.1002769116.
Refinement dt=.02 gives M3 A=.03 1.0063406468, M3 A=.06 1.0071148083, M2 A=.06 .0079708698. N=64 repeat exactly reproduces N=32 within displayed precision because periodic initial orbit and alternating coefficients. Not a thermodynamic convergence test for random initial conditions. Full sampled relative energy drift <8e-4, momentum drift <3.4e-14 dimensionless. Refined energy drift <2e-4; reduced ODE drift <3.3e-9. Numerical peak sampling differences not interval bounds.
Random seed 0..7 contrast respectively -.25,-.125,-.125,0,0,0,.125,-.125, peak .3865594,.1845344,.1599495,.0065761,.0255057,.0004720,.1164899,.1719173. These are eight finite controls, not a significance test. For nonzero contrasts the early optical quadrature amplitude divided by perturbative secular amplitude (median over .4<A t<1) is .9891..1.0251. Alternating resonant medians .9945,1.0080,1.0353 across amplitudes. This is a local consistency check, not a rigorous uniform weak-amplitude expansion. No CI or laboratory validation.

## Reproduction (as executed)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
def run(M,A,kind,seed=0,dt=.04,N=32,Tscaled=18):
 n=N//2; m=np.tile([M,1.],n); beta=1.; rng=np.random.default_rng(seed)
 if kind=='alt': alpha=.5*np.tile([1.,-1.],n)
 elif kind=='uniform': alpha=np.full(N,.5)
 elif kind=='random': alpha=.5*rng.permutation(np.tile([1.,-1.],n))
 else: alpha=np.zeros(N)
 x=np.zeros(N); x[::2]=A*(-1.)**np.arange(n); v=np.zeros(N)
 def calc(x):
  r=np.roll(x,-1)-x; f=r+alpha*r*r+beta*r**3
  return (f-np.roll(f,1))/m, r
 def energy(r,v):return np.sum(.5*m*v*v+.5*r*r+alpha*r**3/3+beta*r**4/4)
 a,r=calc(x); E0=energy(r,v); w=np.sqrt(2*(1+1/M)); mu=M/(M+1); out=[]; maxdr=0; maxmom=0
 T=Tscaled/A; steps=int(np.ceil(T/dt)); dt=T/steps; sample=max(1,round(.2/dt))
 for i in range(steps+1):
  if i%sample==0 or i==steps:
   d=x[::2].mean()-x[1::2].mean(); dp=v[::2].mean()-v[1::2].mean()
   eo=.5*n*mu*(dp*dp+w*w*d*d); maxdr=max(maxdr,abs(energy(r,v)/E0-1));maxmom=max(maxmom,abs(m@v));out.append([i*dt,eo/E0,d,dp])
  if i==steps:break
  v+=dt*a/2; x+=dt*v; a,r=calc(x); v+=dt*a/2
 out=np.array(out); assert maxdr<.003 and maxmom<1e-9,(maxdr,maxmom)
 early=(out[:,0]*A>.4)&(out[:,0]*A<1.)
 pred=(1+1/M)*(alpha[::2].mean()-alpha[1::2].mean())*A*A/(4*w)
 ratio=np.median(np.sqrt(out[early,2]**2+(out[early,3]/w)**2)/(abs(pred)*out[early,0])) if abs(pred)>1e-20 else 0.
 return np.max(out[:,1]),maxdr,maxmom,ratio,alpha[::2].mean()-alpha[1::2].mean()
for M in [2.,3.,4.]:
 for A in [.03,.06,.12]:
  for kind in ['alt','uniform','quartic']:print(M,A,kind,run(M,A,kind))
for seed in range(8):print('random',seed,run(3.,.06,'random',seed))
for M,A in [(3.,.03),(3.,.06),(2.,.06)]:print('refine',M,A,run(M,A,'alt',dt=.02))
print('size',run(3.,.06,'alt',N=64))
def reduced(M,A):
 a=.5; beta=1; mu=M/(M+1); T=18/A
 def f(t,z):
  d,Q,p,v=z
  return [p,v,(-2*d+2*a*(d*d+Q*Q)-2*beta*(d**3+3*d*Q*Q))/mu,(-2*Q+4*a*d*Q-2*beta*(3*d*d*Q+Q**3))/M]
 ts=np.linspace(0,T,int(T/.04)+1)
 sol=solve_ivp(f,(0,T),[0,A,0,0],rtol=1e-10,atol=1e-12,t_eval=ts,method='DOP853');assert sol.success
 d,Q,p,v=sol.y; E=.5*mu*p*p+.5*M*v*v+d*d+Q*Q-2*a/3*(d**3+3*d*Q*Q)+beta/2*(d**4+6*d*d*Q*Q+Q**4)
 drift=np.max(abs(E/E[0]-1));assert drift<1e-7
 print(M,A,'peak',np.max((.5*mu*p*p+d*d)/E[0]),'drift',drift)
for M in [2.,3.,4.]:
 for A in [.03,.06,.12]:reduced(M,A)
~~~

Physical prediction: prepare even periodic mass-spring array, measure independently calibrated linear branches, excite heavy staggered standing wave and measure optical mean relative motion. Holding linear stiffness and mass ratio fixed at 3, reverse nonlinear stiffness asymmetry or restore uniform bonds; sign of early optical response reverses or vanishes, while frequency matching is unchanged. Detune mass ratio and measure suppression; shuffle nonlinear coefficients at fixed sign count. Material realization requires engineered asymmetric springs, finite boundary, losses and higher-mode checks. This is a known-class nonlinear resonance selection mechanism and a concrete control, not an observed arithmetic-specific physical effect. No primes, zeta modes, logarithmic hierarchy, or critical-line neutrality emerged. Generic energy conservation plus resonance matching cannot select prime composition by themselves; selection requires the signed nonlinear overlap. No user-facing discovery notification.

RESUME HERE: manager reconcile PCE4–8. Retire simple two-band frequency matching as a direct log-integer generator. Next distinct test only if coordinated with board: autonomous many-band geometry where local symmetries constrain the *rank of independent frequency generators*, and the nonlinear selection tensor is derived from the same positive action; compare ordinary additive cascade vs symmetry-protected mode exclusion. If no independent multiplicative law, record exact blocker rather than another resonance sweep. Existing schedules unchanged, old archives/gates/workflows untouched.
