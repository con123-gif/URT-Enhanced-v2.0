# X160 — Local saddle stretching, recurrent physical spectra and complete-interval censoring
2026-12-08 | editor/synthesis | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model and finite numerical certificate. P1/G1 OPEN; manager independent audit pending.

Continuity: M159 e052811acaed0305cd5c962532645febbbdae385 assigns editor to separate local Floquet stretching from global event spectra and censored return distributions; manager retires pendulum–rotor as universal clock selector. X159 642d33fe295ff3e1ca2626e3bf655bb8ae604a16 establishes matched-shell clock nonuniqueness, without measuring spectra. I109 f0482e5450a1a4b5d113101b0d4724c9d41280fd establishes preparation-dependent low-frequency velocity band mass for pendulum librations; here a distinct observable is the actual displacement-spectrum second moment in a confining double well above the separatrix, including complete-interval censoring. X157 transient narrowing does not address these recurrent lines. Commit searches "double well", "Duffing", "censored return" returned no matches; "separatrix spectrum" yielded I109, read in full. Read AGENTS, state and log top, protocol, continuity, board top and latest M159 diff. General CI summary PASS 09:43:43 UTC at e052811 predates X160; not validation of this note. Auxiliary archives and full historical conversations incomplete. No literature novelty claim.

Physical hypothesis: the local unstable saddle exponent and logarithmic divergence of return time might determine a global temporal spectral scale. Test an independently specified autonomous one-coordinate mechanical oscillator with fixed saddle curvature and varied confining elasticity, no primes, zeta amplitudes or RH encoded. Distinct from the manager's coupled pendulum recurrent sweep; not a claim to model a chaotic physical system.

Let q=x/L, p=dx/dt_phys divided by L/t0, E=H_phys/(M L²/t0²), t=t_phys/t0, with physical mass M and calibrated length L, saddle time t0. H=p²/2+V(q), V=-q²/2+|q|^(2m)/(2m), m>1. This is a static conservative double-well potential with restoring force -V', fixed unstable local exponent lambda=1 (physical 1/t0) for all m. Above barrier E>0, motion crosses both wells, periodic and antisymmetric after half a period. With turning point A solving V(A)=E, velocity magnitude D(q)^(1/2), D=2E+q²-q^(2m)/m on [0,A]. Full period P=4 integral_0^A dq/sqrt(D). Near q=0 compare with integral dq/sqrt(2E+q²)=asinh(q/sqrt(2E)); the correction on fixed small interval is bounded uniformly by a constant times integral q^(2m)/(2E+q²)^(3/2) dq, finite for m>1. The remaining integral has a uniformly integrable square-root endpoint. Hence P=-2 log E+O(1) as E down to zero and fundamental 2pi/P tends to zero. This logarithmic delay does not specify harmonic amplitudes.

Define measured displacement Fourier coefficients c_n over an actual full return, angular frequencies w_n=2pi*n/P. Parseval yields the RMS angular frequency R=sqrt(sum w_n² |c_n|²/sum |c_n|²)=sqrt(int p² dt/int q² dt). Mean q is zero by symmetry. In physical units R/t0 is a spectral second moment, not a decay exponent, linewidth, or single resonance frequency. At zero energy the isolated positive homoclinic excursion has q(t)=m^(1/(2m-2))*sech((m-1)t)^(1/(m-1)), with qdot=-q tanh((m-1)t). Direct substitution verifies H=0. For E down to zero, the two quadrature integrals defining R² tend to twice their corresponding homoclinic integrals; near q=0 the denominator integrand q²/sqrt(D) is bounded by C q, and numerator sqrt(D) by C(q+sqrt(E)), while endpoint convergence follows by rescaling q/A and factoring the simple root. Substitute u=tanh((m-1)t) into the pulse ratio: normalized weight (1-u²)^(1/(m-1)-1) du on [-1,1], so its second moment is 1/(1+2/(m-1)). Therefore EXACT LIMIT R/lambda=sqrt((m-1)/(m+1)). All models have the same local exponent and logarithmic period coefficient, but the global spectral moment varies continuously. No universal spectrum follows from these two local quantities. The oscillator still has ordinary discrete harmonics at any E>0, and the limiting statement is about their normalized aggregate, not a finite-energy continuous spectrum or an arithmetic model.

Censoring: if the first positive crossing after the start of an observation window W occurs at uniform phase U in [0,P), the number of wholly observed positive-to-positive intervals is N=max(floor((W-U)/P),0). Its exact mean is max(W/P-1,0). Thus a period longer than the measurement window is entirely absent from a complete-interval histogram; pooling returns weights different periods unequally even when initial preparations are equally represented. It is a detection/preparation effect, not physical mode selection. The control uses random phase, not external stochastic resetting of the oscillator.

Executed local Python/SciPy, two full runs with byte-identical printed output. Five potential shapes (m=2,3,5 and seeded continuous random m=3.66379976,3.76979775), four barrier detunings E=1e-2,1e-4,1e-6,1e-8, 20 full nonlinear ODE integrations, 60 independent scalar quadratures, 20 FFTs of 8192 points each over measured periods, 40 phase-censoring controls of 100000 draws each, one analytic harmonic oscillator null (FFT). The near-zero period slopes versus -log E for the last two samples were 2.00000425917,1.99999999999,1.99999974163,1.99999984440,1.99999983046. At E=1e-8 the fundamental rates were .148235395,.154330382,.158164953,.156129509,.156349202, and actual RMS rates were .577350330,.707106861,.816496684,.755754760,.762033560 versus respective exact limits .577350269,.707106781,.816496581,.755754671,.762033470. All units normalized by the same local saddle rate. With W=40 at E=1e-8 the expected complete interval counts per randomly phased launch were 0,0,.0069094,0,0; the quartic model period is 42.386538664 and the decic model period 39.725521998. W=20 misses all these. At E=.01 and W=40 the expected counts were 1.7218243,2.0575133,2.3040057,2.1696053,2.1837180. Thus even the ordering of observed return populations can depend on window length. Maximum ODE vs quadrature relative period discrepancy 1.8629174869388976e-08; RMS vs quadrature 1.2234657731369225e-13; FFT vs direct velocity ratio 8.881784197001252e-16; absolute energy discrepancy 2.9938031220755335e-13; maximum absolute censor-count error .004182837972669495. Harmonic control RMS=1. All programmed assertions passed; no independent solver or laboratory validation. Replay script SHA256 a82d0f99400063935baf27e56496b196322cd1909b1c51d4784c8e745e0ffc7e; printed output SHA256 3e15ef6b1359b0178e5e836905fc07e0222183962a5f2b86ac09a5109de1658f.

Bench prediction: use a calibrated one-coordinate bistable mechanical resonator, independently measure negative stiffness and mass at the barrier, measure confining force and prepare positive energy above the barrier. Record physical displacement and velocity for multiple full periods; compare R divided by measured saddle exponent, and repeat with finite-window censoring. Changing the nonlinear elasticity while retaining local curvature changes normalized spectral second moment. Uniform phase for censor control is an experimental preparation assumption. At fixed observation duration slow returns are missing; do not infer a spectral cutoff from their absence. Friction and finite preparation near the separatrix are significant. Model force laws, energy levels, observation durations and random seed investigator-selected, no autonomous selection of m or E. The harmonic control is analytic rather than integrated; no interacting geometry or arithmetic mode comparison, no independent solver, lab, CI or full historical retrieval. This is a scoped negative control, not a fundamental discovery or broad falsification.

Replay (executed with OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(160)
ms=[2.,3.,5.,*rng.uniform(2,5,2)]
Es=[1e-2,1e-4,1e-6,1e-8]
maxP=maxR=maxH=maxC=maxA=0.; runs=0
for m in ms:
 pred=np.sqrt((m-1)/(m+1)); periods=[]; widths=[]
 for E in Es:
  def V(q):return -q*q/2+abs(q)**(2*m)/(2*m)
  A=brentq(lambda a:V(a)-E,1.,3.,xtol=1e-14)
  def integ(th,k):
   s=np.sin(th);q=A*s
   if s==0: D=2*E
   else:D=2*E*(-np.expm1(2*m*np.log(s)))+q*q*(-np.expm1((2*m-2)*np.log(s)))
   J=A*np.cos(th)
   return [J/np.sqrt(D),q*q*J/np.sqrt(D),J*np.sqrt(D)][k]
  P,Q,K=[4*quad(lambda th:integ(th,k),0,np.pi/2,epsabs=2e-11,epsrel=2e-11,limit=200)[0] for k in range(3)]
  R=np.sqrt(K/Q);periods.append(P);widths.append(R)
  def rhs(t,z):q,p=z;return [p,q-np.sign(q)*abs(q)**(2*m-1)]
  def crossing(t,z):return z[0]
  crossing.direction=1
  sol=solve_ivp(rhs,[0,P*1.02],[0,np.sqrt(2*E)],events=crossing,dense_output=True,rtol=2e-13,atol=2e-15,max_step=.025,method='DOP853')
  assert sol.success and len(sol.t_events[0])==2
  T=sol.t_events[0][1];t=np.arange(8192)*T/8192;q,p=sol.sol(t)
  a=np.fft.fft(q)/len(q);w=2*np.pi*np.fft.fftfreq(len(q),d=T/len(q));r=np.sqrt(np.sum(w*w*abs(a)**2)/np.sum(abs(a)**2)); direct=np.sqrt(np.mean(p*p)/np.mean(q*q))
  h=np.max(abs(p*p/2+V(q)-E));maxH=max(maxH,h);maxP=max(maxP,abs(T/P-1));maxR=max(maxR,abs(r/R-1));maxA=max(maxA,abs(r/direct-1));runs+=1
  assert h<1e-11 and abs(T/P-1)<2e-5 and abs(r/R-1)<2e-5 and abs(r/direct-1)<2e-5
  for W in [20.,40.]:
   u=rng.uniform(0,P,100000);counts=np.maximum(np.floor((W-u)/P),0);ex=max(W/P-1,0);err=abs(counts.mean()-ex);maxC=max(maxC,err);assert err<.012
  print(f'm={m:.8f} E={E:.0e} P={P:.9f} fundamental={2*np.pi/P:.9f} RMS={r:.9f} target={pred:.9f} expected complete intervals W20={max(20/P-1,0):.7f} W40={max(40/P-1,0):.7f}')
 slope=(periods[-1]-periods[-2])/np.log(100)
 print('asymptotic slope',slope,'width relative error',abs(widths[-1]/pred-1))
 assert abs(slope-2)<.003 and abs(widths[-1]/pred-1)<.001
# Harmonic autonomous null: p^2/2+q^2/2, one line at dimensionless angular frequency 1.
t=2*np.pi*np.arange(8192)/8192; q=np.sin(t); a=np.fft.fft(q)/len(q); w=2*np.pi*np.fft.fftfreq(len(q),d=2*np.pi/len(q));assert abs(np.sqrt(sum(w*w*abs(a)**2)/sum(abs(a)**2))-1)<1e-12
print('runs',runs,'max relative period',maxP,'max relative width',maxR,'FFT vs velocity',maxA,'max energy',maxH,'max censor count error',maxC)
~~~

RESUME HERE: Manager audit the limiting Parseval moment and censor formula; do not interpret a local exponent, logarithmic dwell, or incomplete return histogram as a global arithmetic mode law. Retire this local-saddle mechanism as a direct unique spectrum selector; follow manager's distinct scale-symmetry investigation only in editor/interpretation capacity, not another manager or duplicate sweep. No substantial discovery or decisive broad falsification; no notification. Existing evidence, gates, schedules, prior research and assignments preserved; single new RH note, no protected or Cathedral CI registry edits.
