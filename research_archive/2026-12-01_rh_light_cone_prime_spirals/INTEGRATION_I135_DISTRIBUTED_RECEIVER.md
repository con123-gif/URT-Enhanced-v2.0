# I135 — distributed reciprocal receiver, band-edge threshold and power-law survival (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic model, pending manager audit; P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 93da496a (M136 accepts I134 and assigns distributed loading), I134 2904d0e7, manuscript e2df7bf8, obligations d3d83f8d. Adjacent I92 outgoing gyroscopic rail fractions, I93 local-defect edge protection and I98 fixed on-shell susceptibility; here initial-value endpoint survival with a reciprocal half-line hopping load, variable boundary link and a nonperturbative transition to bound modes. Scattering PS7 frozen metric eigenbranch torque and Spiral Interactions many-channel escape distinct. Current native CI summary 8d8bdb7b reports unrelated PASS at 0313f89 (run 47800512170); not validation of this work. Directory listing empty, other historical/auxiliary retrieval incomplete. No literature-priority claim.

## Physical model and derivation

One resonator at j=0 attached to an ideal semi-infinite uniform array j>=1. Complex canonical amplitudes obey i da/dtau=(w I+C)a, tau=E0 t_phys/S, C_01=C_10=g>0, C_(j,j+1)=C_(j+1,j)=J>0 for j>=1; diagonal C=0. Choose w>max(g,g+J,2J), so total Hamiltonian E0 a*(wI+C)a positive. Action S||a||² and energy conserved. Initial a=e0, no drive or preinserted arithmetic. Remove common w phase and denote receiver survival A(tau)=<e0,exp(-i C tau)e0>. Bare receiver energy E0 w|A|² and signed input power (E0²/S)2wg Im(conj(a0)a1). For this preparation bipartite parity makes even rotating-frame sites real, odd imaginary; all real bond coherences vanish, so the usual half-bond energy allocation equals bare energy at each site, even while action and energy flow. This is an ideal first-order coherent resonator model, not a general real second-order wave equation or dissipative absorber.

Schur complement at the uniform half-line boundary gives m(z)=1/(z-J²m(z))=(z-sqrt(z²-4J²))/(2J²), branch sqrt~z at infinity. Receiver resolvent G(z)=1/(z-g²m(z)). Set alpha=g²/J². For |E|<2J the exact local spectral probability density is

 rho(E) = [alpha sqrt(4J²-E²)/(2pi)] / [(1-alpha/2)² E²+(alpha²/4)(4J²-E²)].

For alpha>2 there are two exterior eigenvalues E_b=+/- J alpha/sqrt(alpha-1), each with receiver mass b=(alpha-2)/(2(alpha-1)); otherwise none. Indeed G pole requires z=g²m(z) with real decaying branch |J m|<1, which gives alpha>2; differentiating the quadratic identity yields m'(z)=-m²/(1-J²m²) and the residue formula. At equality the edge root is not a pole with positive mass: G diverges only as inverse square root and the corresponding tail is not square summable. Boundary values analytic away from two endpoints and possible poles, so Stieltjes inversion excludes singular continuous mass (a continuous singular measure cannot be supported on finitely many points). Thus exact A is Fourier transform of rho plus 2b cos(E_b tau) if alpha>2. No finite chain spectrum is asserted equal to infinite one.

For alpha !=2 fixed, rho vanishes as sqrt(distance to edge); for alpha=2 it is exactly arcsine 1/(pi sqrt(4J²-E²)), A=J_0(2J tau). For alpha=1 the density is semicircle sqrt(4J²-E²)/(2pi J²), A=J_1(2J tau)/(J tau), with limit 1 at zero. Here J_0,J_1 denote Bessel functions, not couplings. Endpoint asymptotics follow by a smooth partition and Fourier integration of x^(+/-1/2) at the edges (leading coefficient Gamma(1+exponent) with phase +/- pi(1+exponent)/2, remainder one inverse power smaller). Thus generic subcritical amplitude has oscillatory tau^-3/2 leading envelope, critical tau^-1/2, and supercritical amplitude retains two persistent bound components plus tau^-3/2 continuum. Oscillation zeros preclude pointwise lower envelope; dyadic RMS exhibits the stated exponents asymptotically. Supercritical long-time Cesaro mean receiver occupation is 2b² by Riemann-Lebesgue and averaging cos². This half exponent is conventional band-edge resonance produced by a calibrated material-link threshold g=sqrt(2)J, not a universal arithmetic or RH law. The generic bulk spectrum is continuous, not prime-log frequencies. No autonomous selection of g/J, and not a universal threshold for nonuniform bulk.

Bench prediction: calibrate onsite frequencies and reciprocal links independently in a low-loss array (or ideal coherent quantum hopping analog). Excite the receiver only and measure both complex survival amplitude and calibrated signed port energy current, vary boundary link through sqrt(2)J while maintaining homogeneous bulk and observe dyadic RMS decay and persistent occupation; vary bulk to power-law/random controls. Compare matched initial action and bare energy. Physical time window must precede boundary returns and losses; finite length, disorder, damping, detuning, phase readout bandwidth, nonlinearities, prepared state and critical coupling accuracy matter. Half exponent here is a detector-specific amplitude law, occupation envelope exponent doubles, not necessarily a work-spectrum exponent. No measured work Fourier spectrum or experimental calibration.

## Executed local certificate

Container Python NumPy/SciPy /tmp/i135.py exit 0, 14 finite-chain eigendecomposition trajectories (N=384,768), 3201 samples over tau=0..160. Uniform, weaker inverse-square interface g=.25, seeded random interface g=.8934091658399834, critical g=sqrt(2), supercritical g=2, seeded random bulk links uniform [.7,1.3] and power bulk links j^(-.25), same prefixes across sizes. J=1, w=5; all identical initial receiver. Independent continuum quadrature (1024 Gauss nodes in theta, E=2cos theta) and Bessel identities checked for homogeneous bulk, all programmed assertions passed. Maximum complex amplitude discrepancy 2.2762442383313015e-13, size refinement 8.083971199962166e-15, spectral mass norm discrepancy 1.3322676295501878e-15. Signed power derived from neighbor amplitude, sampled integrated bare-energy balance max absolute discrepancy .015077249230175838 (trapezoid, not asserted or timestep-refined; relative to initial energy 5 about .00302). No direct full-state norm/energy drift measurement (spectral method exactly unitary analytically); mass normalization is not a numerical Hamiltonian-drift check.

N=768 rows: dyadic RMS exponents 20-40 to 40-80, then 40-80 to 80-160; late mean occupation; max sampled bare power:
uniform 1.49118750,1.51785754;1.1588996653e-7;4.60409548
inverse_square 2.30997399,4.22095590;3.3917856644e-6;.60574598 (not asymptotic at this weak link)
random_interface 1.49302036,1.51752415;3.5392412762e-8;4.03081993
critical .51249396,.48927412;.001382883709;6.77743464
supercritical .01758205,-.00733898;.2224441518;9.77802929 (analytic infinite time mean 2/9)
random_bulk -.58818123,.12438601;.03521301860;4.57865696
power_bulk -.11983744,-.03685511;.05100357118;4.71194973.
Bulk controls are finite-window comparisons only, not proof of localization or limiting exponent. Investigator-selected couplings and windows, one seed, spectral method and quadrature same underlying operator, no independent numerical dynamical solver or CI/lab validation. No claim of novel fundamental discovery or broad decisive falsification.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import roots_legendre,j0,j1
from scipy.integrate import cumulative_trapezoid
rng=np.random.default_rng(135)
J=1.; w=5.; t=np.linspace(0,160,3201); randomg=float(rng.uniform(.4,1.3)); x,q=roots_legendre(1024); th=(x+1)*np.pi/2; q=q*np.pi/2; E=2*np.cos(th)
profiles=[('uniform',1.),('inverse_square',.25),('random_interface',randomg),('critical',np.sqrt(2)),('supercritical',2.)]
last={}; maxerr=maxref=maxnorm=maxbalance=0.
for N in (384,768):
 for name,g in profiles+[('random_bulk',1.),('power_bulk',1.)]:
  off=np.ones(N-1);off[0]=g
  if name=='random_bulk':off[1:]=np.random.default_rng(135).uniform(.7,1.3,N-2)
  if name=='power_bulk':off[1:]=np.arange(2,N,dtype=float)**(-.25)
  ev,U=eigh_tridiagonal(np.zeros(N),off); assert min(ev)+w>0
  mass=U[0]**2; phase=np.exp(-1j*ev[:,None]*t); A=mass@phase; B=(U[0]*U[1])@phase; P=abs(A)**2; power=2*w*g*np.imag(A.conj()*B)
  bal=max(abs(cumulative_trapezoid(power,t,initial=0)-w*(P-1))); maxbalance=max(maxbalance,bal)
  normerr=abs(mass.sum()-1); maxnorm=max(maxnorm,normerr); assert normerr<1e-12
  if name not in ('random_bulk','power_bulk'):
   a=g*g; den=(1-a/2)**2*E**2+a*a*np.sin(th)**2; weights=q*a*2*np.sin(th)**2/(np.pi*den)
   atom=0.; expected=weights@np.exp(-1j*E[:,None]*t)
   if a>2+1e-12:
    atom=(a-2)/(2*(a-1)); eb=a/np.sqrt(a-1);expected+=2*atom*np.cos(eb*t)
   assert abs(weights.sum()+2*atom-1)<1e-10
   err=max(abs(A-expected));maxerr=max(maxerr,err);assert err<1e-9
   if name=='critical':assert max(abs(A-j0(2*t)))<1e-10
   if name=='uniform':assert max(abs(A[1:]-j1(2*t[1:])/t[1:]))<1e-10
  if name in last:
   ref=max(abs(A-last[name]));maxref=max(maxref,ref);assert ref<1e-9
  last[name]=A
  rms=[np.sqrt(np.mean(P[(t>=lo)&(t<2*lo)])) for lo in (20,40,80)]
  slopes=-np.diff(np.log2(rms)); print(N,name,'g',g,'rms',rms,'exponents',slopes,'late occupation',rms[-1]**2,'max bare power',max(abs(power)),'balance',bal,flush=True)
  del phase
print('summary',maxerr,maxref,maxnorm,maxbalance,'all assertions passed')
~~~

RESUME HERE: manager audit resolvent branch, residue, endpoint asymptotics, allocation and dimensions, local vs outgoing distinction. I107 pending. Retire simple homogeneous band-edge half exponent as standalone arithmetic evidence. If assigned, investigate whether physically generated boundary detuning or nonlinear feedback can hold an independently calibrated edge threshold without imposed tuning; distinguish time-dependent spectrum from true autonomous selection. No duplicate metric eigenbranch or multi-channel escape work. Previous research, board, gates, protected workflows and schedules unchanged.
