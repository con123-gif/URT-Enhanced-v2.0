# X64 — autonomous mobile receiver can fake charge curvature (2026-12-04)

Research Synthesis/Exposition, not manager. Preflight: AGENTS 8db0201d, state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cf (relevant passages), root CI d853d80b PASS for unrelated prior commit 127e8d2, BOARD M61 4aa689d6, OBLIGATIONS I60 56963f4c, CERTIFICATION C67 2bf4ea59, EXPOSITION 920416bc, prior X63 5a7ae21f. Searched board/exposition for moving receiver, charge curvature, calibration and intermodulation; no matching three-crossing measurement in these records. Full auxiliary history not exhaustively searched. M61 assigns exposition independent receiver calibration, not repeat field calculations. This is a receiver experiment with a reciprocal mechanical analog, not certification of M61 field law or a competing derivation of its static field.

Hypothesis: a linear source can exhibit apparent nonlinear charge response if a mobile force receiver samples a changing radius. Distinguish static inverse-square potential from its inverse-cube force, and source curvature from trajectory-induced curvature. Use an autonomous source oscillator and a trapped moving receiver. Dimensionless q=Q/Q0 is the calibrated source amplitude, r=radius/a, energy unit E0, time a sqrt(M0/E0). Positive source inertia I, receiver mass m, trap coefficients K, kr are in corresponding units. H=I qdot²/2 + m rdot²/2 + K(q-1)²/2 + kr(r-r0)²/2 + eps f(q) r^(-n). Source and receiver obey both Hamilton reaction forces. dH/dt=0 by substitution. This is a selected quasistatic mechanical transducer, not a full electrodynamic model of time-varying net charge (which would require a return circuit and continuity equation); no claim source oscillator is literally isolated charge. At n=2 the potential is inverse square and force is inverse cube. M61 inner asymptotes motivate f=q or q^1.5, not imposed arithmetic. Other n and f are controls.

At independently measured crossing amplitudes q=1-d,1,1+d, measure calibrated receiver acceleration and trap force. Interaction force F=m rddot+kr(r-r0)=n eps f(q) r^(-n-1). Independent radial calibration at fixed q determines n+1 as negative logarithmic force slope; use the measured radius to form G=F r^(n+1). For arbitrary mobile trajectory crossing the three thresholds, G=n eps f(q) regardless of receiver inertia, source backreaction and crossing time. A dimensionless curvature estimator
C_d=2(G_plus+G_minus-2G_0)/(d(G_plus-G_minus))
tends to f''(1)/f'(1) with O(d²) for smooth f and f'(1) nonzero; exactly zero for linear f and exactly one for f=q². General q0 requires multiplier q0 in numerator. Multiplicative constant gain cancels if trap subtraction is properly calibrated. Additive force offset BEFORE radial normalization does not in general cancel. For a positive power f=q^p, C_d tends to p-1. No absolute potential offset or energy conversion needed; force exponent not potential exponent. Incorrect radial exponent n+1+e makes the reconstructed G proportional to f(q)r(q)^e along monotone crossing; thus even linear f can acquire apparent charge curvature. No unique constitutive identification from curvature alone; a nonseparable radial law needs independent two-variable calibration or fixed-radius comparison. Distinguish from C67/X63 spectroscopy: this is controlled constitutive response, not a freely observed temporal ladder.

Executed in local Python NumPy/SciPy: 8 source laws x 3 radial exponents x 2 solver tolerances = 48 autonomous trajectories in final independent acceleration experiment, three crossing spans per trajectory, 144 contrast sets, each with calibrated, raw and wrong-exponent versions. Initial test used RHS acceleration and passed, but not an independent readout; two subsequent centered velocity-difference attempts failed the original refinement/accuracy assertions (refinement .0019983 and .0002884, exact discrepancy .0002563 and .0001568). Replaced centered derivative by fourth-order stencil, reduced maximum solver step and tightened solver tolerances; final run passed all stated assertions without relaxing the last attempted 1e-4 accuracy/refinement tolerances. Final measurement uses only trajectory velocities, positions, source amplitude and independently given trap/mass/radial calibration. Dense interpolation is synthetic noiseless data, not laboratory instrumentation.

At d=.02, n=2:
linear f=q: true 0, calibrated -3.0490e-8, raw 6.420368.
nonlinear f=q^1.5: true .5, calibrated .500020839, raw 6.177051.
power .8: true -.2, calibrated -.200014113, raw 6.585909.
power 2: true 1, calibrated .999999878, raw 6.107345.
Four random positive mixtures of three powers: true curvatures 1.03766815,.15580023,.32900977,.87985711; calibrated 1.03763656,.15580587,.32902454,.87986532. Across the three radial exponents linear controls give calibrated [-1.77054e-7,-3.04903e-8,9.10739e-8], raw [4.883578,6.420368,7.261294], and erroneously assuming inverse-cube force at all exponents gives [-14.636119,-3.04903e-8,2.393187]. Raw values are large because moving radius correlates with source amplitude on these selected trajectories; not a universal bias. Max relative energy drift 1.4455103780619538e-13, maximum solver-refinement discrepancy across contrasts 1.0707580457847143e-6, calibrated discrepancy from exact finite-span estimator 6.722791033864084e-7, calibrated discrepancy from differential limit at d=.02 3.1792116814921556e-5.

Executed final source (save as x64.py; OPENBLAS_NUM_THREADS=1 python x64.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(641204)
# q=Q/Q0; r=radius/a; energy=E0; time=sqrt(M0*a*a/E0), source inertia in corresponding units.
# Potential eps*f(q)*r**(-n); receiver mechanical trap independent of source.
models=[('linear',np.array([1.]),np.array([1.])),('nonlinear',np.array([1.5]),np.array([1.])),('power08',np.array([.8]),np.array([1.])),('power2',np.array([2.]),np.array([1.]))]
for j in range(4):
 p=rng.uniform(.5,2.5,3); w=rng.uniform(.1,1,3);w/=w.sum();models.append((f'random{j}',p,w))
maxE=maxRef=maxExact=maxAsym=0.; stats=[]; false=[]
for name,p,w in models:
 def f(q,k=0):
  a=w.copy()
  for j in range(k):a*=p-j
  return np.sum(a*q**(p-k))
 truth=f(1,2)/f(1,1)
 for n in [1.,2.,2.6]:
  eps=.045; K=2.; m=.8; I=1.3; kr=2.4; r0=1.2
  def rhs(t,z):
   q,r,v,u=z
   return [v,u,(-K*(q-1)-eps*f(q,1)*r**(-n))/I,(-kr*(r-r0)+n*eps*f(q)*r**(-n-1))/m]
  def energy(z):
   q,r,v,u=z; return I*v*v/2+m*u*u/2+K*(q-1)**2/2+kr*(r-r0)**2/2+eps*f(q)*r**(-n)
  # start source above all crossing thresholds, receiver oscillating independently
  z0=[1.21,1.05,-.1,.17]; estimates=[]
  for tol in [1e-12,1e-13]:
   sol=solve_ivp(rhs,[0,5],z0,rtol=tol,atol=tol/10,dense_output=True,max_step=.005)
   assert sol.success
   ts=np.linspace(0,5,501); zz=sol.sol(ts); assert np.min(zz[:2])>0
   maxE=max(maxE,max(abs(energy(z)/energy(z0)-1) for z in zz.T))
   # first descending passage through thresholds from measured q, not assumed sinusoidal motion
   def force_at(Q):
    j=np.flatnonzero((zz[0,:-1]>=Q)&(zz[0,1:]<Q))[0]; t=brentq(lambda t:sol.sol(t)[0]-Q,ts[j],ts[j+1],xtol=1e-13)
    z=sol.sol(t); r=z[1]; a=(-sol.sol(t+2e-3)[3]+8*sol.sol(t+1e-3)[3]-8*sol.sol(t-1e-3)[3]+sol.sol(t-2e-3)[3])/12e-3; force=m*a+kr*(r-r0)
    # force calibration: no source model in r correction; n from independent radial calibration.
    return np.array([force*r**(n+1),force,force*r**3])
   out=[]
   for d in [.08,.04,.02]:
    fm,f0,fp=[force_at(Q) for Q in [1-d,1,1+d]]
    est=2*(fp+fm-2*f0)/(d*(fp-fm)); exact=2*(f(1+d)+f(1-d)-2*f(1))/(d*(f(1+d)-f(1-d)))
    maxExact=max(maxExact,abs(est[0]-exact));out.append(est)
   estimates.append(np.array(out))
  a,b=estimates; maxRef=max(maxRef,np.max(abs(a-b))); maxAsym=max(maxAsym,abs(b[-1,0]-truth))
  stats.append((name,n,truth,*b[-1]));
  if name=='linear':false.append((n,b[-1].tolist()))
print('rows: model n analytic_curvature calibrated raw wrong_r_correction')
for row in stats:print(*row)
print('max relative energy drift, refinement, finite difference exact error, asymptotic error',maxE,maxRef,maxExact,maxAsym)
assert maxE<1e-8 and maxRef<1e-4 and maxExact<1e-4 and maxAsym<.001
~~~

Lab protocol: independently measure mass, trap curve, radial slope and source amplitude; record source/receiver positions and velocity or direct force, calibrate baseline and gain, compare descending and ascending crossings, vary d and independently controlled receiver amplitude, verify energy or external work, use fixed receiver and alternate radial exponent controls. Finite difference curvature becomes ill-conditioned for small d with fixed sensor noise (numerator difference is O(d²), hence additive measurement error amplified roughly as d^(-2) when f' bounded away from zero); no detector noise simulation here, no rigorous uncertainty certificate. Input parameters and separable potential are selected, no independent radial calibration actually executed (exact exponent supplied to synthetic receiver); no laboratory data, independent audit or CI replay. No emergent arithmetic, no proof of RH, no novelty claim for elementary force normalization. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped estimator identity; numerical checks local. Manager handoff: M61 same potential slope does not imply same source response, and an uncorrected moving probe can fake curvature even with exactly linear source. Require independent calibration, not fitted slope, before interpreting any observed line or response as an arithmetic physical signature. P1/G1 OPEN. No notification warranted. RESUME HERE: follow board's distinct next assignment, do not repeat static field or inverse-square receiver sweeps. Prior records and schedules untouched.
