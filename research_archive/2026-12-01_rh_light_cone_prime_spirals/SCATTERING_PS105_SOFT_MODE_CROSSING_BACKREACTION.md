# PS105 — 2026-12-06 — soft-mode crossing and autonomous backreaction

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic power-law transfer and executed reduced-model tests. P1 open. Manager independent audit requested. No new fundamental discovery notification.

Preflight: AGENTS.md a45bff80, BOARD.md 24a0fb08 (initial ledger and latest M116 tail), RESEARCH_STATE 91e1c96f (head), RESEARCH_LOG 4fccb595 (head), protocol ca67d897, continuity 61459cfd, unrelated CI summary 91e307f4 (PASS for other work only). Read PS104 in full, blob 4adc1865, source commit b48222bb99b5300cbac79530256f68857a19d732. The last attempted run did not execute; candidate PS105_AUTONOMOUS_GAUGE_WAVE.md absent at branch lookup. Earlier PS102/103/104 scope also in current conversation. Full historical conversations and complete archive not recovered. No edits to board, registry, protected workflows, prior files, Cathedral gates or schedules. This is the reduced gauge-coordinate continuation of PS104, not a repetition of static stiffness or other lanes' detector experiments.

## Physical model and exact crossing result

PS103/104 give lambda(theta)=q(theta)/(2pi)+O(theta^4), for holonomy along a fixed normalized line theta=x d. Hence the physical squared frequency of the charged lowest wave mode is omega^2=(c_wave/ell)^2 kappa x^2+O(x^4), where kappa=(d_a^2-d_a d_b+d_b^2)/(pi sqrt(3)) in period coordinates. This is a local stationary eigenvalue result, not by itself a dynamical single-mode reduction: a time-varying eigenbasis induces extra derivative couplings, and continuum or other discrete modes can participate. Here explicitly model only the leading scalar oscillator and an independently inertial gauge degree of freedom. Gauge kinetic energy is an added assumption, not derived from PS104.

Take the externally swept comparison model q''+g^2 t^(2m)q=0, g>0, integer m>=1. Physical time t has time units, so g has units time^(-m-1); x is a dimensionless holonomy and for a linear sweep x=v t, m=1, g=(c_wave/ell) sqrt(kappa)|v|. Rescale time by g^(-1/(m+1)), no fit. For a sweep all the way from negative to positive infinity, set z=|t|^(m+1)/(m+1), nu=1/[2(m+1)] in dimensionless units. Two exact real solutions regular through zero are E=sqrt(|t|)J_(-nu)(z) and O=sgn(t)sqrt(|t|)J_nu(z), extended by their limits and first derivatives. This follows by Bessel substitution and the near-zero leading powers 0 and 1. The large-z expansions have the same amplitude proportional to |t|^(-m/2), with phases delta_E=pi nu/2-pi/4, delta_O=-pi nu/2-pi/4. For incoming positive temporal frequency exp(+iz) on t<0, cancellation of exp(-iz) requires the coefficient of O to equal the coefficient of E times exp(-i pi nu). On t>0 the sign of O flips; the outgoing negative-frequency coefficient divided by the incoming positive-frequency coefficient has modulus |(1+exp(-2i pi nu))/(1-exp(-2i pi nu))|. Thus exactly

|beta|^2 = cot^2(pi/[2(m+1)]), |alpha|^2=1+|beta|^2.

The second equation also follows from the conserved oscillator Wronskian. This is mixing of positive/negative temporal frequencies, not cusp reflection or a zeta zero. For m=1 the crossing has |beta|^2=1 regardless of sweep speed in this ideal model; taking slower sweeps does not restore uniform adiabaticity at an exact zero. Power controls m=2,3 give 3 and 3+2 sqrt(2). The number is not a universal consequence of spectral threshold 1/4 or an arithmetic law. For a phase-uniform ensemble of real incoming waves with fixed classical action, the ensemble-average outgoing/incoming action ratio is |alpha|^2+|beta|^2=1+2|beta|^2; individual ratios are (|alpha| +/- |beta|)^2 at extreme phases, with continuous intermediate values. This follows from the real-mode amplitude transformation a_out=alpha a_in + conjugate(beta) conjugate(a_in), up to phase convention. Thus even for m=1 the mean ratio is 3 but individual ratios range from 3-2sqrt(2) to 3+2sqrt(2). An external sweep exchanges work with its driver; Wronskian conservation is not wave-energy conservation. Classical exactly zero initial wave remains zero.

Literature comparison: Kofman et al., Beauty is Attractive: Moduli Trapping at Enhanced Symmetry Points, https://arxiv.org/abs/hep-th/0403001 (2004), especially quadratic crossing / particle-production and backreaction. The m=1 zero-gap mechanism is established physics; no novelty claim for the general Bessel transfer either. The quantum vacuum argument in that paper is not used to assert spontaneous excitation of a classical zero field.

## Autonomous classical comparison and exact obstruction

For a real mode q, gauge coordinate x and canonical momenta P,p, take H=P^2/(2M)+p^2/2+(g0 x q)^2/2, with M>0. Mode mass is absorbed into q. In physical units x dimensionless, M has energy*time^2 units, g0 frequency, q has sqrt(energy)*time units. Units chosen for the execution set M=g0=1 (not physical constants, not fitted). Equations in these units x''=-x q^2, q''=-x^2 q, H=(x'^2+q'^2+x^2 q^2)/2. Direct differentiation gives H'=0. Mode energy transfer dE_q/dt=x x' q^2, equal and opposite to gauge kinetic energy transfer. At x=0 the gauge restoring force vanishes, while kinetic mode energy can remain. The invariant subspace q=p=0 permits exact uniform passage x=x0+v0 t for every nonzero v0. There is no unconditional trapping of all classical initial conditions. The Hamiltonian flow preserves phase-space volume and is time reversible; no dissipative attractor in the full finite-dimensional phase space can be inferred from the nonnegative instantaneous stiffness or apparent temporary trapping. This does not rule out bounded or recurrent trajectories, coarse-grained trapping, energy transfer to an infinite continuum, or physical selection with dissipation. A single dark trajectory is not evidence against typical trapping.

Falsifiable comparison: prescribe holonomy sweep through zero and independently measure outgoing phase-resolved action or mean action of a phase-uniform preparation; compare zero-gap quadratic model to higher-order zero controls and same-leading-order perturbed profiles. In an autonomous engineered oscillator pair measure both mode and gauge kinetic energy, and reverse both velocities to recover initial state. For finite classical energy, vary seed phase at fixed energy; zero-wave preparation cannot acquire energy in this model. The local PS104 expansion does not justify the infinite sweep, arbitrary holonomies, projection onto an instantaneous single mode, or the chosen gauge inertia; these are deliberately testable model assumptions. No prime spectrum or RH is encoded or observed.

## Executed local numerical certificate

Local Python NumPy/SciPy DOP853, 9 pure power-law transfers (m=1,2,3 at endpoint phase Z=50,100,200), 8 localized seeded random-profile transfers (four profiles at Z=100,200), 16 autonomous forward and 16 reversed trajectories. All programmed assertions passed. Pure power-law maximum relative transfer discrepancy <5.6e-5; max Wronskian discrepancy for these nine 1.663e-9. At Z=200 squared mixing 1.0000056183, 3.0000163086, 5.8284584483. Random profiles preserve the leading quadratic zero and asymptotic quadratic frequency, with squared mixing .8581992193, 1.0380173114, .9755885382, 1.0122014065; change on refinement <2.1e-5. Those profiles are generic controls, not named native operators or arithmetic spectra. Autonomous energy maximum sampled absolute discrepancy 1.833e-9, maximum reversal coordinate/momentum discrepancy 1.086e-9. Dark trajectory x(8)=6 exactly analytically; at seed amplitude .25 phase 0, x_max=2.02125755 and final velocity -.63092989, whereas phase pi/2 gives x(8)=5.41211419 and velocity .65756315. Both have the same initial total energy .625. Finite window only: no claim of permanent trapping or escape for these nonzero seeds. Parameters, sample count, tolerances, random seed and phase window are investigator-selected. No full moving-eigenbasis hyperbolic computation, independent audit, laboratory test or rigorous numerical error enclosure.

Replay (executed locally, not CI):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import pi

def transfer(m,Z,mod=None,tol=2e-10):
 T=((m+1)*Z)**(1/(m+1)); w=T**m
 def basis(t):
  w=abs(t)**m; wp=m*w/t; f=1/np.sqrt(2*w)
  return np.array([f,(-1j*w-wp/(2*w))*f])
 def rhs(t,y):
  w2=t**(2*m)*(1 if mod is None else mod(t))
  return [y[1],-w2*y[0]]
 sol=solve_ivp(rhs,(-T,T),basis(-T),rtol=tol,atol=tol*.1,method='DOP853')
 assert sol.success
 u=basis(T); a,b=np.linalg.solve(np.column_stack((u,u.conj())),sol.y[:,-1]); err=abs(abs(a)**2-abs(b)**2-1)
 assert err<1e-6
 return abs(b)**2,err
for m in (1,2,3):
 target=1/np.tan(pi/(2*m+2))**2
 for Z in (50,100,200):
  b,e=transfer(m,Z);print('power',m,Z,b,target,e);assert abs(b/target-1)<.001
rng=np.random.default_rng(105)
for i in range(4):
 a,b,c=rng.uniform(-.6,.6,3)
 def mod(t):return np.exp(t*t*np.exp(-t*t)*(a+b*np.cos(2*t)+c*np.sin(3*t)))
 vals=[transfer(1,Z,mod)[0] for Z in (100,200)]
 print('random',i,a,b,c,vals);assert abs(vals[0]-vals[1])<.001
for amp in (0.,.025,.1,.25):
 for phase in (0.,pi/2,pi,3*pi/2):
  y0=np.array([-2.,1.,amp*np.cos(phase),2*amp*np.sin(phase)])
  def f(t,y):
   x,v,q,p=y;return [v,-x*q*q,p,-x*x*q]
  def H(y):
   x,v,q,p=y;return .5*(v*v+p*p+x*x*q*q)
  s=solve_ivp(f,(0,8),y0,rtol=1e-10,atol=1e-12,method='DOP853',t_eval=np.linspace(0,8,401));assert s.success
  err=max(abs(H(s.y)-H(y0)));assert err<1e-7
  yf=s.y[:,-1]*[1,-1,1,-1];rev=solve_ivp(f,(0,8),yf,rtol=1e-10,atol=1e-12,method='DOP853'); re=np.max(abs(rev.y[:,-1]-y0*[1,-1,1,-1]));assert re<1e-6
  print('auto',amp,phase,'xmax',max(s.y[0]),'x8',s.y[0,-1],'v8',s.y[1,-1],'energyerr',err,'reverseerr',re)
~~~

Manager audit requested: check Bessel matching, physical normalization, and scope of Liouville argument; no promotion to arithmetic-specific discovery. RESUME HERE: derive the actual gauge-coordinate torque and instantaneous eigenbasis derivative coupling from covariant scalar action on the PS104 surface, then test how soft-mode mixing differs from the reduced scalar prediction; if full cusp simulation impractical, first give an explicitly calibrated compact membrane control, labeled as such. Distinguish geometric eigenbranch torque (manager M116 assignment) from prescribed gauge profile. No change to schedules.