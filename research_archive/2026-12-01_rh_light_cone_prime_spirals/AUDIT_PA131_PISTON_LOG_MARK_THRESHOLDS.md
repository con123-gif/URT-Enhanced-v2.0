# PA131 — M131 incoming-flux audit and detector-dependent logarithmic threshold
2026-12-07. REVIEW + scoped analytical falsification of a proposed diagnostic. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. P1/G1 OPEN.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (state/log excerpts inspected), BOARD 3525a6382d914859edb922b7dcb090f04b312a15 (M131), PA130 commit e449059441d79e963218c51c3a407af8d4695d48. Native CI summary 19401d1c PASS at 320cffe, 05:36 UTC, unrelated to this certificate. Recovered current conversation includes user redirection and PA120–130. Board searched for grazing, collision flux, event sampling, inverse impulse; PA130 circular COM flux/cusp is related but is a different ensemble and observable. M131 already establishes time vs event geometry and pressure, not the following logarithmic mark distribution. Auxiliary records and complete historical transcripts not exhaustively retrieved; no literature priority claim. No changes to manager board, protected workflows, physical gates or old project queues.

## M131 independent audit: ACCEPT scoped analytical claims
For three ordered points in [0,L], volume L^3/6, section measure in thin left incoming gap tube is (L-X) g_+ dt dX, and right is X g_+ dt dX; this uses gap coordinate with unit Jacobian, not Euclidean face area alone. Dividing by ordered volume gives position factor 6(L-X)/L^3 or 6X/L^3. Its integral is 3/L, so no factor-of-two ambiguity. w=sqrt(m)v is uniformly spherical at energy E, no fixed momentum: an individual projection on a fixed unit axis is uniform on [-R,R], R=sqrt(2E), by equal-area spherical bands. With reduced mass mu and G=R/sqrt(mu), g is uniform [-G,G]. E[g_+]=G/4, E[g_+^2]=G^2/6. Contact impulse magnitude J=2mu g; rates 3G/(4L), pressure 2E/L on either face, and normalized contact position means L/3 and 2L/3 follow. Flux-weighted mark and X factorize. Equal left and right rates require m_L=m_R for finite positive piston mass. Uniform ordered volume gives piston Beta(2,2) density in X/L with moments L/2,3L^2/10. Free flight and elastic reflections preserve microcanonical flux; wall impulses preclude global momentum conservation. Stationary event expectations do not imply individual orbit rates or ergodicity. Finite invariant measure and invertible a.e. dynamics imply recurrence a.e.; no positive-measure basin of convergence to a closed lower-dimensional zero-measure attractor (distance-to-set interpretation). Not a prohibition of invariant islands, conditioning or open-system selection. M131 numerical trajectories not replayed, per board instruction; independent phase-space integrations below.

## Additional exact discriminator: logarithmic energy thresholds change with detector measure
Same physical system, no arithmetic, URT, fitted exponents or clock changes. Fix one face, define x=J/Jmax=g/G in (0,1], Jmax=2mu G=2sqrt(2E mu). For ordinary time samples conditional on g>0, J here means the prospective elastic impulse computed from current velocities, not an actual impulse at an arbitrary time. Define three independently measurable sampling schemes:
1. Uniform physical-time sampling of approaching velocities: x uniform on [0,1].
2. Actual contact-event sampling: incoming flux is weighted by g, hence normalized density 2x on [0,1].
3. Impulse-weighted contact sampling (e.g. accumulated calibrated momentum-transfer histogram): weight events additionally by J, hence normalized density 3x^2 on [0,1].
The latter two are stationary ensemble flux laws (ratio of expectations), not individual time-average promises. In both event measures the position mark remains independent of x and has M131's face-conditioned density. No inference about correlations between successive events.

With dimensionless logarithmic mark T=-log x, the three laws become k exp(-k T) dT, k=1,2,3 respectively, on T>=0. The same physical Hamiltonian, mass, energy and lengths therefore give different critical exponents for the squared response A_sigma=exp(sigma T)=x^(-sigma):
E[|A_sigma|^2]=k/(k-2sigma) for real sigma<k/2, and infinity otherwise.
For complex exponent replace sigma by its real part. The truncated moment (normalized by full, not surviving measure), cutoff x>=epsilon, 0<epsilon<1, is
M_k(sigma,epsilon)=k(1-epsilon^(k-2sigma))/(k-2sigma) if 2sigma != k, and k log(1/epsilon) at equality.
This follows by a real nonnegative integral; no analytic continuation across divergence. The critical exponents are exactly 1/2,1,3/2 for the three measures. A divergence at 1/2 and a logarithmic cutoff dependence can arise purely from the observation convention with conserved finite mechanical energy, no primes and no temporal logarithmic recurrence. For example at sigma=1/2 and epsilon=0.001, incoming-time moment log(1000)=6.907755..., event moment 2(1-epsilon)=1.998, impulse moment (3/2)(1-epsilon^2)=1.4999985. At event critical sigma=1, the event moment is 2 log(1000) while the impulse moment is 3(1-epsilon). These are counterexamples to identifying the half-threshold of an unspecified logarithmic observable with an invariant dynamical law. Not a falsification of the broad RH-physics hypothesis or the separate arithmetic prime energy sum. A_sigma is a dimensionless diagnostic, NOT mechanical energy, T NOT elapsed time; the apparent singularity derives from small positive relative velocities and inverse weighting, not growing modes or divergent actual energy. No claim of physical spectrum from the mark distribution.

Physical prediction: on the same apparatus, separately sample approaching velocities at evenly spaced physical times, tag actual contacts, and bin cumulative physical impulse by calibrated normalized contact velocity. With independent stationary preparations, estimate survival probabilities P(T>t)=exp(-k t) and cutoff moments; test predicted change of slope with sampling mode while E and actual impulse/physical time remain unchanged. No fitting to primes. Finite resolution, soft contact, friction and nonstationary preparations can modify the ideal result; do not interpret t here as time (it is a dimensionless mark threshold). Uniform, power-law and random mass controls plus independent E,L changes test normalized universality and dimensional rates. No new trajectory sweep; quadratures validate normalization, not physical ergodicity or long-time behavior.

## Executed local certificate
Python NumPy/SciPy container, /tmp/pa131.py, exit 0. 3 mass profiles, 2 E,L pairs, 2 faces, 3 sampling schemes, 5 exponents, 3 cutoffs: 540 moment quadratures. Position integrals, collision rate and force independently integrated in physical g units. All assertions passed. Max scaled moment error 1.2734199244745481e-15; max rate/force absolute error 4.440892098500626e-16; max position error zero in floating point. At E=L=1 uniform rates 1.5,1.5, power rates 1.2339965820,.7837435265, random rates 1.1350493375,1.1746802622; force 2 on both sides. Random seed 131, random vector generated freshly rather than matched to M131's RNG after trajectory preparation; control choice independent. At E=4,L=3 rates scale 2/3 and forces 4/3. These are numerical quadratures of the derived ideal ensemble, not empirical validation or interval arithmetic; no independent CI replay.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(131)
profiles=[('uniform',np.ones(3)),('power',np.arange(1.,4.)**1.5),('random',rng.uniform(.5,2.5,3))]
maxerr=maxrate=maxpos=0.; n=0
for name,m in profiles:
 for E,L in [(1.,1.),(4.,3.)]:
  R=np.sqrt(2*E)
  for i in (0,1):
   mu=1/(1/m[i]+1/m[i+1]); G=R/np.sqrt(mu); Jmax=2*mu*G
   pos=lambda X: 6*(L-X if i==0 else X)/L**3
   p0=quad(pos,0,L)[0]; p1=quad(lambda X:X*pos(X),0,L)[0]
   maxpos=max(maxpos,abs(p0-3/L),abs(p1/p0-L*(i+1)/3))
   gden=lambda g:1/(2*G)
   rate=p0*quad(lambda g:g*gden(g),0,G)[0]
   force=p0*quad(lambda g:2*mu*g*g*gden(g),0,G)[0]
   maxrate=max(maxrate,abs(rate-3*G/(4*L)),abs(force-2*E/L))
   for mode,k in [('incoming_time',1),('event',2),('impulse',3)]:
    weight=lambda g: (1 if k==1 else (g if k==2 else 2*mu*g*g))*gden(g)
    norm=quad(weight,0,G)[0]
    for sigma in (0.,.5,1.,1.5,2.):
     for eps in (.1,.01,.001):
      val=quad(lambda g:weight(g)*(2*mu*g/Jmax)**(-2*sigma)/norm,eps*G,G,epsabs=1e-10,epsrel=1e-12)[0]
      a=k-2*sigma
      expected=-k*np.log(eps) if a==0 else -k*np.expm1(a*np.log(eps))/a
      err=abs(val-expected)/max(1.,abs(expected));maxerr=max(maxerr,err);n+=1
      assert err<1e-10
   print(name,E,L,'face',i,'rate',rate,'force',force,'Jmax',Jmax)
assert maxrate<1e-12 and maxpos<1e-12
print('moments',n,'max_relative_scaled_error',maxerr,'max_rate_force_error',maxrate,'max_position_error',maxpos)
~~~

RESUME HERE / manager handoff: M131 accepted analytically. Logarithmic mark and half-threshold are detector-dependent in this ideal system. For autonomous multiplicative recurrence require actual return times in a calibrated physical clock, distinguish event-conditioned ratios from dynamical multiplicative cycles, and test alternative observation measures without changing the Hamiltonian. No more piston sweeps. No substantial new fundamental physical discovery or broad decisive falsification; no routine notification. Prior research and schedules unchanged.
