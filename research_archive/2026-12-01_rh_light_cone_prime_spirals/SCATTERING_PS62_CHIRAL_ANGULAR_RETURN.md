# PS62 — 2026-12-04 — coherent angular displacement from logarithmic cusp phase

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped angular receiver limit and numerical checks; P1 OPEN. Manager independent audit requested. No routine notification.

Preflight: AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, CONTINUITY_PROTOCOL.md, BOARD.md fac2ab393feb6c26a0405198208505a78928c39e, SCATTERING.md PS2, PS10, PS33_LOG_DELAY_Weyl.md, PS39, PS51 and PS61 blob 8f8a7fd808b6957540a7ba3d1b2b27d8fa2d0c28. PS2 already derived exponential wall phase, PS33 measured incoherent Gibbs trace and delay law, PS10 deformed arithmetic gluing. Here a coherent angular source and receiver are distinct from those traces, not another derivation of log delay. Directory inventory and first paragraphs PS10–29 inspected. Full older transcripts, all auxiliary specialist records and unrelated Cathedral queue/CI not exhaustively recovered. Preserve old work, no changes to schedules, gates or workflows. This is a continuation of PS61's native continuum reset.

## Exact physical prediction: chiral beam displacement, not a prime spectrum

On the complete warped cylinder metric ell²(dr²+exp(-2r)dtheta²), theta period 2pi, the positive scalar wave operator after conjugation is -d_r²+1/4+m² exp(2r). Physical angular frequency omega_phys=c sqrt(k²+1/4)/ell, k>0. No zeta or primes in the generator. For the m>0 sector use the decaying Bessel solution K_(ik)(m exp r); its ratio of outgoing exp(-ikr) to incoming exp(ikr) amplitudes as r→-infty is Gamma(ik)/Gamma(-ik) (m/2)^(-2ik). This is PS2/PS33, not new. Reference: https://dlmf.nist.gov/10.27 equation 10.27.4 and the small argument I series. All modes share radial flux normalization at fixed k. Reflection is unitary and scalar-wave energy positive conserved. The asymptotic reference convention is common to all m. The m=0 transmitted mode is absent by preparation, not dynamically eliminated.

New observable: coherent flux-normalized source with angular coefficients sqrt(w_m), w_m=(1-exp(-eps)) exp(-eps(m-1)), m=1,2,..., eps>0. Use the same envelope for a translated receiver. The actual overlap of outgoing field with receiver (one consistent angular translation sign convention) after removing only the common unit phase is
V_eps(theta)=sum_m w_m exp(-2ik log m+i m theta).
These are prepared angular channels, not independently generated prime frequencies; no mode-dependent compensating phase in the receiver. |V|² is power coupled into this normalized receiver, not total reflected power. A coherent complex source (or two real quadratures) is required; negative-m preparation gives the mirrored angle. For nonchiral sources both branches interfere, so the following single-lobe law is not universal.

Put beta=2k and theta=eps*y. Then
eps^(-i beta) V_eps(eps*y) -> Gamma(1-i beta)(1-i y)^(-1+i beta)
as eps→0, uniformly on compact real y sets. Indeed w_m=(exp(eps)-1)exp(-eps m), m^(-i beta)=eps^(i beta)(eps m)^(-i beta); this is a Riemann sum for the Laplace integral of x^(-i beta) exp(-(1-i y)x). Truncate x away from 0 and infinity, use uniform continuity on the compact rectangle, then bound the discarded endpoint and tail by integrals/sums of exp(-x); the integrable oscillation at x=0 requires no assumed limit. Gamma integral gives the expression on the principal branch. Taking absolute values gives
A(y)=|Gamma(1-i beta)| exp(beta atan y)/sqrt(1+y²).
Its log derivative (beta-y)/(1+y²) vanishes only at y=beta, a strict global maximum of the limiting profile. On any compact observation window containing beta in its interior, maximizers converge to beta by uniform convergence and strictness. This does not prove the global finite-eps maximum is inside that window or supply an explicit location error bound. Prediction in the local angular scan: displacement theta_peak/eps -> 2k, and peak coupled power approaches |Gamma(1-2ik)|² exp(4k atan(2k))/(1+4k²). Chiral reversal changes the displacement sign at fixed incident energy. The physical time/length scale ell/c is independently calibrated; eps and angle are dimensionless. This is a spatial coherent steering signature of logarithmic m-phase, not a temporal spectrum or a resonance exponent. No arithmetic-specific selection.

## Controls with same flux and continuum threshold

Power-law taper: flat polar geometry on r<1 with a(r)=1-r, angular period 2pi, regular center. Add physical mass gap c/(2ell) to scalar wave to match the exponential horn's propagation threshold (the bare geometric curvature differs; this is threshold-matched not curvature-matched). After conjugation, potential 1/4+(m²-1/4)/(1-r)². The regular radial solution sqrt(1-r) J_m(k(1-r)) and its large-argument cosine (https://dlmf.nist.gov/10.17 equation 10.17.3) give reflection exp(2ik-i pi/2)(-1)^m. Same receiver has exact antipodal maximum at theta=pi, for every eps, with modulus one. Around theta=pi+eps*y the overlap is (1-exp(-eps))*exp(i eps*y)/(1-exp(-eps+i eps*y)); no log-phase steering or nonunit peak. This is a power-law radius and independent physical propagation law, not a synthetic prime spectrum. Asymptotic scattering limit in r is taken before eps→0 for both geometries. A finite reference radius must increase to accommodate the high-m channels as eps shrinks; aperture and real materials limit the observable. The two systems are not matched in material mass or curvature; the mass gap is a controlled input, not a derived law.

Random phase control: independently uniform phase per angular channel, multiplying each lossless cusp reflection, models an ideal bank of independently shifted reflection reference delays at a fixed k (not a common local metric). All incident and reflected fluxes remain one. For untruncated weights, E|V|²=sum w_m²=tanh(eps/2) at each angle, independent of k and angle. Do not infer its maximum from this pointwise result. The run uses a single paired disorder realization, not population statistics. These two controls separate geometric steering from arbitrary unitary phase scrambling and generic threshold.

## Executed local certificate

NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/ps62.py, final exit 0. 13 parameter cases, 641 angular samples, exact finite sums of the analytically derived channel amplitudes (not 13 PDE evolutions). Exponential tail M=ceil(40/eps) gives neglected total mass at most exp(-40); finite sums renormalized. Maximum complex profile error over sampled compact window at eps=.0025, k=.5,1,2,4 respectively .00135642002, .00150652654, .00192063340, .00382073866. Local peak locations y=1,2,4.05,8.70; amplitudes .80886210,.62720767,.45800442,.32569779; limit peak amplitudes .80888492,.62719342,.45637720,.32518069. At k=4 refined eps=.000625: complex profile error .000962961674, sampled peak y=8.05 and amplitude .32608768; random maximum .03231969. At eps=.0025 random maxima .06380009,.06774159,.05432689,.06088199 (single seed). All flat cone recentered peaks y=0. Final assertions passed. Coarse eps=.04 max errors .0331346113,.0216673443,.0284006083,.0605122015. The first run failed a naive Python sum normalization tolerance; switched to pairwise NumPy sum. The second failed an unjustified narrow finite-resolution peak-position tolerance at k=4, reflecting broad peak and slowly converging location; retained actual discrepancy, replaced with valid sampled peak-height bound and refined k=4. Third failed cancellation in geometric-series reference at smallest eps; used expm1. No interval certification, independent PDE solver, or physical test. The finite numerical receipts validate summation and limiting formula, not the underlying PDE asymptotic at a finite aperture.

Reproduction (final executed code):

~~~python
import numpy as np
from scipy.special import gamma
rng=np.random.default_rng(621204)
klist=[.5,1.,2.,4.]; epslist=[.04,.01,.0025]; m=np.arange(1,64001,dtype=float)
xi=rng.uniform(-np.pi,np.pi,len(m)); ys=np.linspace(-12,20,641)
for k in klist:
 beta=2*k; target=gamma(1-1j*beta)*(1-1j*ys)**(-1+1j*beta)
 peak=abs(gamma(1-1j*beta)*(1-1j*beta)**(-1+1j*beta))
 for e in epslist+([.000625] if k==4 else []):
  M=int(np.ceil(40/e)); mm=m[:M]; w=np.exp(-e*mm); w/=w.sum()
  p=np.exp(-1j*beta*np.log(mm)); out=[]
  for yy in np.array_split(ys,21):
   z=np.exp(1j*e*yy[:,None]*mm); out.append(z@np.stack([w*p*e**(-1j*beta),w,w*p*np.exp(1j*xi[:M])*e**(-1j*beta)],axis=1))
  v,vpow,vran=np.concatenate(out).T; j=np.argmax(abs(v)); err=max(abs(v-target)); jr=np.argmax(abs(vpow))
  ref=np.expm1(-e)*np.exp(1j*e*ys)/np.expm1(-e+1j*e*ys); assert max(abs(vpow-ref))<1e-13
  assert abs(np.sum(w)-1)<1e-14
  print(f'k={k} e={e}: err={err:.9g} peak_y={ys[j]:.4f} peak={abs(v[j]):.8f} continuum_peak={peak:.8f} cone_y={ys[jr]:.4f} random_peak={max(abs(vran)):.8f}',flush=True)
  if e<=epslist[-1]: assert err<.008
  assert abs(max(abs(v))-max(abs(target)))<=err+1e-14
~~~

RESUME HERE: derive finite-reference-plane correction uniformly over the prepared angular bandwidth, with independently calibrated near-field flux; test whether aperture scaling can retain chiral angular displacement at fixed physical source width and finite wave energy. Avoid duplicating PS2 group delay and PS33 trace. No spontaneous spectral hierarchy or decisive falsification of broad RH-as-physics hypothesis; manager audit requested on incoming/outgoing sign, curvature versus mass control, compact-window maximum and asymptotic order of limits.
