# X157 — Physical-time spectral line of a transient orbit, not a relaxation eigenmode
2026-12-08 | synthesis/editor | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped result; P1/G1 OPEN; manager audit pending.

Manager assignment: M156 (1f47cc1b78cc09a51cf20d0dfea701dd960e3438), distinguish logarithmic detuning, physical time and survival exponent. M156 already proved dwell/winding/tail law and executed quadrature/Cartesian checks; X156 (b8b41eb2) already distinguishes autonomous return from reset Markov correlation in a different model. Neither is repeated as the primary experiment. Preflight AGENTS a45bff80, state 91e1c96f, log top, protocol ca67d897, continuity 61459cfd, latest general CI a87a58e9 PASS at 06:48 UTC unrelated to new result. Searches orbiting Fourier, separatrix sinc, barrier spectral pulse returned no directly related prior result (orbit collision/Bessel RUN113 is different by title, not fully read). Historical and auxiliary coverage incomplete; no literature novelty claim. Do not modify manager board, other lanes, gates, registry or protected files.

Hypothesis: a near-critical autonomous scattering trajectory can generate a narrow physical-frequency line through increasing dwell time without a stable oscillator, arithmetic modes, or an intrinsic exponential relaxation rate. Test actual physical-time angular observable, not Fourier transform of launch detuning or histogram. Same central force family as M156, fixed nonzero L>0; detector radius R>r_c; E=E_c-d; duration D=2T. Use closest approach as t=0 and theta(0)=0 (a coherent phase convention; no time-dependent forcing). On -T<=t<=T observe complex unit directional signal z(t)=exp(i theta(t)), e.g. two orthogonal calibrated position-direction channels; outside window signal is set to zero by detector, not by mechanics. theta is odd by radial time symmetry. This is an externally gated observable of an autonomous trajectory, not emitted electromagnetic power or a displacement eigenmode. Calibrate Omega_c=L/(mu r_c^2) independently.

Let A_d(u)=D^(-1) int_{-D/2}^{D/2} exp(i[theta(t)-(Omega_c+u/D)t]) dt. Here u dimensionless, omega physical rad/s; actual angular line shape has a natural width ~1/D. Claim A_d(u)=sinc(u/2)+O(1/D), uniformly for real u as d->0 at fixed calibrated parameters. Proof: write phi(t)=theta(t)-Omega_c t, odd. The absolute difference from the centered constant-frequency rectangular pulse is at most 2/D times int_0^T |phi(t)|dt = 2/D times int_0^T (T-s)(Omega_c-Omega(r(s))) ds. Use M156 outer variable y=sqrt(2(E_c-U)/(mu lambda^2)), y_t=sqrt(2d/(mu lambda^2)). On the fixed outer interval dr/dy is bounded and positive (nondegenerate maximum, no further extremum), ds=(dr/dy)dy/[lambda sqrt(y^2-y_t^2)]. Omega_c-Omega(r)<=C y, with constant depending on detector and calibrated force. Remaining time T-s <= C' [arcosh(y_R/y_t)-arcosh(y/y_t)] <= C' log(2y_R/y). Therefore integral is bounded by constant times int_{y_t}^{y_R} y log(2y_R/y)/sqrt(y^2-y_t^2)dy <= int_0^{y_R} log(2y_R/q)dq, finite, via q=sqrt(y^2-y_t^2). All constants independent of d near zero. No dependence on u in this error bound. M156 D~lambda^-1 log(E_c/d), so convergence is only inverse logarithmic in detuning. At finite detuning the nominal sinc null need not vanish. The limiting intensity profile is sinc^2, not Lorentzian; asymptotic first zeros in scaled frequency u=+-2pi (profile convergence, not assertion of exact finite-d zeros). Signal normalization and time gating explicitly matter. Physical frequency Omega_c changes with L, mu and r_c; survival slope a lambda depends on incident preparation per M156, not on a single-trajectory coherent spectrum. In particular a line can sharpen indefinitely as the launch detuning shrinks without a stable recurring mode. This is a general transient spectroscopy discriminator, not arithmetic generation or RH proof.

Executed local container Python/SciPy, 20 Cartesian outward half-orbit solves with reflected time symmetry, six Fourier offsets each, 4097 vs 8193 samples. Dimensionless mu=L=r_c=1 (time unit mu*r_c^2/L), detector radius 3. Power controls p=3,4,6 and random positive mixture p=(3,7) seeded 157; free centrifugal control at p4 limiting energy. No primes, zeta values or fitted frequency. Each full execution printed byte-identical output on replay, all assertions passed. At d/E_c=1e-2 to 1e-10, maximum six-offset sinc error fell p3 .83150242->.37782818; p4 .72040002->.34293175; p6 .62939445->.32065571; mix .65404174->.33645880. Convergence slow, NOT quantitatively close to asymptotic profile yet. Final carrier amplitudes .66516914,.73515094,.79107482,.77065550. Final durations 32.66098845,23.89910687,17.90938032,18.60905370. First nominal null remains .19382498,.13381489,.08377110,.09626984 respectively. Free control D=7.48331477, carrier .28106719, max error .87986092; not a free near-separatrix limit. Random phase control uses 65536 synthetic independent phases multiplying the same normalized signal: mean complex phasor magnitude .00202339444, mean unit phasor power 1, demonstrates ensemble phase averaging vs power, not separate mechanical runs. Max absolute dimensionless energy discrepancy 2.33146835e-15, L discrepancy 2.44249065e-15, sampling discrepancy 1.17725274e-13. No independent ODE solver, physical-unit replay, lab or CI validation; a single seed, chosen force laws/detector/offsets; near-critical turning initial condition prepared, not selected. No actual spectrum peak optimization or linewidth fit. Replay below.

~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.optimize import brentq
rng=np.random.default_rng(157)
models=[('p3',[3],[1]),('p4',[4],[1]),('p6',[6],[1]),('mix',[3,7],rng.dirichlet([1,1]))]
u=np.array([0.,1.,2.,np.pi,2*np.pi,3*np.pi]); target=np.sinc(u/(2*np.pi))
maxH=maxL=maxgrid=0.; rows=[]
for name,ps,ws in models:
 p=np.array(ps); w=np.array(ws); ec=.5-sum(w/p)
 def U(r):return .5/r**2-np.sum(w/p*r**(-p))
 errors=[]
 for d in ec*10.**(-np.array([2,4,6,8,10])):
  E=ec-d; rt=brentq(lambda r:U(r)-E,1,3,xtol=1e-14)
  def f(t,z):
   x=z[:2]; v=z[2:4]; r=np.linalg.norm(x); return [*v,*(-x*np.sum(w*r**(-p-2))),1/r**2]
  def out(t,z):return np.linalg.norm(z[:2])-3
  out.terminal=True;out.direction=1
  sol=solve_ivp(f,(0,100),[rt,0,0,1/rt,0],events=out,dense_output=True,rtol=2e-12,atol=2e-14,max_step=.04,method='DOP853')
  assert sol.success and len(sol.t_events[0])==1
  T=sol.t[-1]; D=2*T
  def measure(n):
   t=np.linspace(0,T,n); z=sol.sol(t); x=z[:2];v=z[2:4];r=np.linalg.norm(x,axis=0)
   H=np.sum(v*v,axis=0)/2-np.sum((w/p)[:,None]*r[None,:]**(-p[:,None]),axis=0); L=x[0]*v[1]-x[1]*v[0]
   a=simpson(np.cos(z[4][None,:]-(1+u[:,None]/D)*t[None,:]),x=t,axis=1)/T
   return a,max(abs(H-E)),max(abs(L-1))
  a,h,l=measure(4097);b,_,_=measure(8193);maxgrid=max(maxgrid,max(abs(a-b)));maxH=max(maxH,h);maxL=max(maxL,l)
  errors.append(max(abs(b-target))); rows.append((name,d/ec,D,b[0],b[4],errors[-1]))
 assert errors[-1]<errors[0],(name,errors)
R=3; E=.25; v=np.sqrt(2*E);rt=1/v;T=np.sqrt(R**2-rt**2)/v;t=np.linspace(0,T,8193);theta=np.arctan(v*t/rt);D=2*T
free=simpson(np.cos(theta[None,:]-(1+u[:,None]/D)*t[None,:]),x=t,axis=1)/T
q=rng.uniform(0,2*np.pi,65536); randomized=abs(np.mean(np.exp(1j*q))); power=np.mean(abs(np.exp(1j*q))**2)
for row in rows: print('%s d/Ec %.0e D %.8f carrier %.8f first-null %.8f max-sinc-error %.8f'%row)
print('free D, carrier, first-null, max-sinc-error',D,free[0],free[4],max(abs(free-target)))
print('random phase coherent amplitude, mean power',randomized,power)
print('max H L sampling errors',maxH,maxL,maxgrid)
assert maxH<1e-10 and maxL<1e-10 and maxgrid<1e-8 and randomized<.02
~~~

RESUME HERE: manager independently audit uniform spectral error bound and finite-window limitations; compare with future genuine stationary native oscillator spectra, not another sweep of central-force exponents. A detector window or arbitrarily long unstable dwell is not a stationary mode or intrinsic decay rate. No autonomous prime or zeta spectrum, no substantial fundamental discovery or decisive broad falsification. Existing lanes/schedules unchanged.