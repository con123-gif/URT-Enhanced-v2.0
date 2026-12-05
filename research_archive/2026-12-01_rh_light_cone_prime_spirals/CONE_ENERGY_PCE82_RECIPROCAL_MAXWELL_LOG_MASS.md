# PCE82 — reciprocal field inertia and radiative work in two spatial dimensions
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (specified linear Maxwell-polarization model); P1/G1 OPEN. Manager audit requested through this owned record only. PCE81 exact commit 2d313b2dabe1df716d2c5b3b01e885401be3bdde recovered; its prescribed log trap is not repeated. AGENTS 8db0201d, BOARD M86 028cba40, CONE_ENERGY 66f5f61a, continuity 61459cfd, state 91e1c96f, protocol ca67d897, log 4fccb595 read (relevant sections). Board records earlier vortex and static Gauss/line-charge studies, M60 inverse-square and M86 geometry-softening; this is an explicitly propagating reciprocal polarization field, not another static trap. Manager's protected-inertia-ratio handoff informs the coefficient ratio below, not a claim of an invariant discrete frequency. Full peer auxiliary and historical conversation reconciliation incomplete. Known electrodynamic phenomena: orientation reference https://www.scielo.br/j/rbef/a/vKdH9NQhBRWV3cwnQF8r9cJ/?lang=en (two-dimensional Maxwell radiation); no novelty claim for Maxwell theory. No old gate, schedule, board or workflow changes; no CI/lab validation asserted.

## Independent static origin and dynamical distinction
In an infinite flat d=2 Maxwell medium of permittivity epsilon and speed c, Gauss law gives the attraction of two opposite charges +/-Q with radial Gaussian charge shapes f_a of coordinate standard deviation a. Fourier convention fhat(k)=int exp(-ikx) f(x) dx=exp(-a²k²/2), inverse measure dk/(2pi)^d. Static longitudinal energy is (1/(2epsilon)) int |rhohat|²/k². Neutrality removes the infrared divergence; the finite charge width removes the ultraviolet divergence. For separation r, differentiation gives U'(r)=Q²/(2pi epsilon) int_0^infty exp(-a² k²) J1(kr) dk = Q²/(2pi epsilon r)(1-exp(-r²/(4a²))). The last equality follows by integration by parts using J1(kr)=-(d/dk)J0(kr)/r and the Gaussian Fourier transform. Thus U(r)=Q²/(2pi epsilon) log(r/a)+constant+o(1) as r/a -> infinity. No logarithmic potential supplied to Gauss law. The force is attractive (minus U'); total field energy remains nonnegative. This static calculation alone is not a relativistic two-body dynamical solution.

To test an independently specified reciprocal propagating system, use a small polarization coordinate q (physical electric dipole moment), P(x,t)=q(t) f(x) e, e a unit vector, f normalized and smooth rapidly decaying; rho=-div P, J=Pdot satisfy continuity identically and total charge is zero. One possible small-displacement realization is a bound pair of opposite Gaussian charges to first order in displacement, q=Q r_linear, mechanical M=m_eff/Q² and K=k_mech/Q². This is NOT the large-separation nonlinear charge dynamics above. M>0,K>0 chosen as independent oscillator material data. Coulomb gauge transverse A with E_T=-Adot, E_L=-P_L/epsilon; eliminating scalar potential gives longitudinal stiffness K_L=epsilon^-1 int |fhat|² |e·khat|² dk/(2pi)^d. For Gaussian K_L=(4pi a²)^(-d/2)/(d epsilon). Exact reduced equations:
 M qddot+(K+K_L)q=-int f e·Adot dx,
 epsilon (Addot-c² Delta A)=qdot (f e)_T.
They follow from L=M qdot²/2-(K+K_L)q²/2+epsilon int(Adot²-c²|curl A|²)/2-q int f e·Adot. Conserved positive energy E=M qdot²/2+(K+K_L)q²/2+epsilon int(Adot²+c²|curl A|²)/2. Signed work from mechanics into field is qdot int f e·Adot, and may change sign instantaneously. Outgoing flux is a separate observable; no irreversibility inferred from positivity. Units: q charge times length, M energy*time²/q², K energy/q², epsilon determined by d-dimensional field energy; c length/time. Numerical reference units set epsilon=c=1 separately in each dimension, not an identification of physical 2D and 3D permittivity.

## Exact logarithmic mass and radiative coefficient
For Laplace s>0 with zero initial transverse field, eliminate A. Response denominator D(s)=K+K_L+s²[M+B_d(s)], with B_d(s)=epsilon^-1 int |fhat|²(1-|e·khat|²)/(s²+c²k²) dk/(2pi)^d. D(s) is the zero-initial-state response to external generalized force, not the transform numerator for arbitrary initial q. For radial profiles angular coefficients C_2=1/(4pi), C_3=1/(3pi²); B_d=(C_d/epsilon) int_0^infty k^(d-1)|fhat(k)|²/(s²+c²k²) dk. For Gaussian, z=(as/c)²,
 B_2=e^z E1(z)/(8pi epsilon c²)
 =alpha log(c/(as))+O(1), alpha=1/(4pi epsilon c²).
 B_3=(C_3/(epsilon c²))[sqrt(pi)/(2a)-(pi s/(2c))e^z erfc(as/c)] is finite at s=0.
For any normalized radial smooth rapidly decaying shape f, fhat(0)=1, |fhat|²=1+O(k²); split integral at fixed positive k0, subtract the constant 1 in the lower piece, and apply dominated convergence to both remainder pieces. Thus the same 2D coefficient alpha follows without choosing Gaussian shape or material oscillator parameters. In 3D ordinary finite mass follows by dominated convergence. As s->0, s² B_2->0, so the log inertia does NOT imply a zero-frequency eigenmode or a geometric discrete spectrum; D(0)=K+K_L>0.

For a harmonic force with q(t)=Re(q0 exp(-i omega t)), retarded boundary s=0^+-i omega yields Im D = -pi omega²/epsilon int |fhat|² (1-|e·khat|²) delta(c²k²-omega²) dk/(2pi)^d. This follows from the distribution boundary value of 1/(x-i0); radial integrals continuous at k=omega/c>0. Time-averaged input power = -(omega/2) Im D |q0|², equal to the outgoing field power in the periodic outgoing solution. Hence
 P_d=(pi C_d/(4 epsilon c^d)) |q0|² omega^(d+1)|fhat(omega/c)|².
In d=2, P_2/(|q0|² omega³) -> 1/(16 epsilon c²) = (pi/4) alpha.
In d=3, P_3/(|q0|² omega⁴) -> 1/(12pi epsilon c³).
The ratio pi/4 is fixed by the same continuum spectral density, independent of f, M and K, not selected by resonance. It links the independently observable low-frequency reactive inertia coefficient and dissipative radiation coefficient. No arithmetic encoded and no 1/2 critical-line selection. The log is a two-dimensional phase-space threshold for massless waves, not a discrete prime logarithmic spectrum. This is a scoped prediction of a familiar continuum model, not a new fundamental physical law. A waveguide/finite sample with infrared cutoff or dispersion cannot automatically be identified with infinite flat 2+1 Maxwell theory.

## Executed numerical checks
Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce82.py, final exit 0. 24 continuum quadratures compared to analytic mass formulas, max absolute discrepancy 7.21645e-16. Twelve reciprocal finite radial-field integrations in 2D and 3D, three widths and seeded random M,K each, N=160/320, initial q=1 and zero velocities/field. Max relative conserved-energy drift 7.17116e-12; max q discrepancy across radial discretization 8.88902e-5 on 0<=t<=40. Field-energy fractions at t=40 varied from .3001 to .9166 in 2D and .0281 to .7669 in 3D; not outgoing asymptotic fractions (finite radial discretization can recur). Five static Fourier force checks match analytical law; at r/a=4 and 8 the normalized 2pi r F equals .98168436 and .999999887. Radiation spectral formula evaluated on three small frequencies for each width/d, slopes within .001 of d+1, NOT direct far-field measurements. Three seeded random mixtures of Gaussian source profiles: log slope alpha measured via B(s)-B(2s) over log 2 at s=1e-4 was .07957744554,.07957745667,.07957741771, compared to 1/(4pi)=.07957747155; radiation/log ratios .78539841315,.78539830638,.78539867967 vs pi/4=.78539816340. All assertions passed. Parameters and dimension selected by investigator, not fitted to arithmetic. Discrete finite time is not a continuum long-time convergence proof.

Physical test: independently calibrate charge profile, 2D wave speed and effective permittivity, measure force and dipole displacement in a weak harmonic scan, extract -Im D and reactive B after subtracting static stiffness and bare inertia. Use a frequency range above finite-size cutoff and below c/a, compare the difference slope of Re B against log frequency (negative slope), and simultaneously measure outward Poynting flux per dipole amplitude squared. The real retarded logarithm has the same alpha by the principal value split or the explicit Gaussian E1 boundary. Ratio of low-frequency emission coefficient to reactive log slope magnitude tends pi/4. A 3D bulk control has finite reactive mass and fourth-power radiation instead. Actual finite geometry, material dispersion, losses, nonlinear charge separation, additional longitudinal dynamics, and preparation require independent calibration. No autonomous nonlinear large-separation or periodic return claim.

## Executed reproduction
~~~python
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.special import exp1, gamma
from scipy.optimize import brentq
rng=np.random.default_rng(821205)
C={2:1/(4*np.pi),3:1/(3*np.pi**2)}
maxquad=0.; maxdrift=0.; count=0
for d in [2,3]:
 for a in [.6,1.,1.7]:
  for s in [.001,.01,.1,1.]:
   z=(a*s)**2
   num=C[d]*quad(lambda k:k**(d-1)*np.exp(-(a*k)**2)/(s*s+k*k),0,np.inf,epsabs=1e-11,epsrel=1e-11)[0]
   ana=(np.exp(z)*exp1(z)/(8*np.pi) if d==2 else C[d]*(np.sqrt(np.pi)/(2*a)-np.pi*s*np.exp(z)*__import__('scipy').special.erfc(a*s)/2))
   maxquad=max(maxquad,abs(num-ana));assert abs(num-ana)<1e-10
  ws=np.array([.002,.004,.008]);pw=np.pi*C[d]/4*ws**(d+1)*np.exp(-(a*ws)**2)
  slopes=np.diff(np.log(pw))/np.diff(np.log(ws));assert max(abs(slopes-(d+1)))<.001
  M,K=rng.uniform(.5,2,2);KL=(4*np.pi*a*a)**(-d/2)/d
  for N in [160,320]:
   dk=8/a/N;k=(np.arange(N)+.5)*dk;g=np.sqrt(C[d]*k**(d-1)*np.exp(-(a*k)**2)*dk)
   def rhs(t,y):
    q,v=y[:2];A=y[2:2+N];B=y[2+N:];return np.r_[v,(-(K+KL)*q-g@B)/M,B,-k*k*A+g*v]
   y0=np.zeros(2+2*N);y0[0]=1
   sol=solve_ivp(rhs,(0,40),y0,t_eval=np.linspace(0,40,401),rtol=1e-9,atol=1e-11,method='DOP853',max_step=.15);assert sol.success
   q,v=sol.y[:2];A=sol.y[2:2+N];B=sol.y[2+N:];E=(K+KL)*q*q/2+M*v*v/2+np.sum(B*B+k[:,None]**2*A*A,axis=0)/2
   dr=max(abs(E/E[0]-1));maxdrift=max(maxdrift,dr);assert dr<1e-7;count+=1
   if N==160: coarse=q
   else:
    err=max(abs(q-coarse));assert err<.001
    print('d,a,M,K, q refinement, field energy fraction',d,a,M,K,err,1-((K+KL)*q[-1]**2+M*v[-1]**2)/(2*E[0]))
 if d==2:
  from scipy.special import j1
  for r in [.5,1.,2.,4.,8.]:
   force=quad(lambda k:np.exp(-k*k)*j1(k*r),0,np.inf,epsabs=1e-12)[0]/(2*np.pi)
   exact=-np.expm1(-r*r/4)/(2*np.pi*r);assert abs(force-exact)<1e-11
   print('static force r, 2pi*r*F',r,2*np.pi*r*force)
print('integrations',count,'max quad discrepancy',maxquad,'max relative energy drift',maxdrift)
for j in range(3):
 a=rng.uniform(.4,2,4);w=rng.dirichlet(np.ones(4))
 F=lambda k: w@np.exp(-.5*(a*k)**2)
 def mass(s):return C[2]*quad(lambda k:k*F(k)**2/(s*s+k*k),0,np.inf,epsabs=1e-11)[0]
 s=1e-4;alpha=(mass(s)-mass(2*s))/np.log(2);rad=np.pi*C[2]/4*F(s)**2
 assert abs(alpha*4*np.pi-1)<1e-5 and abs(rad/alpha-np.pi/4)<1e-5
 print('random profile alpha, radiation ratio',alpha,rad/alpha)
~~~

RESUME HERE: exact field-generated logarithms in static energy and dynamical inertia have distinct origins/observables; the propagating coefficient ratio is generic dimension-dependent physics. Next investigate the continuum late-time autonomous response from the same massless branch cut, independently distinguish physical signed transfer from spectral density, and test whether any exponent is genuinely protected beyond dimensional phase space (avoid more finite-box frequency scans). P1/G1 OPEN. No new fundamental discovery or broad decisive falsification; no notification warranted.
