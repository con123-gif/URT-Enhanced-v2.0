# X65 — causal front, phase and energy transport are independent clocks (2026-12-04)

Research Synthesis/Exposition, not manager. Preflight: root AGENTS, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY, CI summary (2026-12-04 08:53 UTC PASS f005173, unrelated to X65); latest BOARD M62 and M61, OBLIGATIONS I61, CERTIFICATION C68 tail, EXPOSITION and LOG_TIME searched for front speed, internal resonator, group delay, centroid and travel-time coordinate. Prior X64 at 98e39a0f146eec7422e9a95f69df199c4883c630 read. M43 already considered constant impedance logarithmic travel coordinate and equally spaced frequencies; earlier X ring phase-delay work already treated coherent receiver delay. This note does not rediscover these or compete with M62 nonlinear constitutive calculations. M62 assigns exposition independent pulse vs phase measurement; here the distinct mechanism is reciprocal *local internal inertia with finite resonance*, not another nondispersive stiffness calculation. Auxiliary archives and original conversation transcripts not exhaustively retrieved. Conventional locally resonant elasticity, no literature novelty claim.

Hypothesis: if a radial/logarithmic travel coordinate genuinely occurs, a spectroscopic phase clock may nevertheless give a misleading causal propagation or energy time. Test a conservative continuum with internal oscillators, no primes, zeta amplitudes, external forcing or RH encoded. Coordinates s and t in units ell and ell/c0, displacement u,v in common amplitude unit. Base inertia density normalized 1; internal inertia mu>=0, coupling spring mu O², K=1+mu. For mu>0 the Lagrangian density is (u_t²+mu v_t²-K u_s²-mu O²(v-u)²)/2. In physical units O has units c0/ell and K is multiplied by base density c0²; restoring terms have consistent energy density units. Equations u_tt=K u_ss+mu O²(v-u), v_tt=O²(u-v); for mu=0 remove v. Exact local energy density e=(u_t²+mu v_t²+K u_s²+mu O²(v-u)²)/2 and flux J=-K u_t u_s satisfy e_t+J_s=0. Both energy contributions and coupling are positive. On line, domain of dependence is bounded by speed sqrt(K) in s, from hyperbolic wave principal part plus local oscillator ODE (or Duhamel domain-of-dependence iteration). No support front is inferred from a band-limited packet. Static stiffness per total low-frequency mass K/(1+mu)=1; long-wavelength acoustic speed 1 for every model. Front speed sqrt(1+mu) is independent of resonance O.

For a traveling eigenmode exp(i k s-i w t), acoustic branch has w² the smaller root of (K k²+mu O²-w²)(O²-w²)-mu O^4=0, and v/u=R=O²/(O²-w²). Equivalently K k²=w²(1+mu O²/(O²-w²)). For positive k, derivative gives d w/d k=K k/[w(1+mu R²)], exactly the ratio of cycle-averaged total energy flux to total energy density. Phase speed w/k does not equal that velocity. For fixed mu>0 and k->infinity, w tends to O, phase speed tends to O/k, and group/energy speed is asymptotic to mu O³/(K k³), whereas the causal front remains sqrt(K). No dissipation required; energy is stored in local internal oscillator motion. This is a branch-specific result, not a claim of arbitrarily slow transmission for a sharp broadband front, which can excite the fast branch.

For a localized positive-frequency acoustic packet, Parseval and diagonal modal evolution give total energy weights proportional to w²(1+mu R²)|A_k|². Energy-weighted group speed is exactly integral J / integral e; on the infinite line the spatial energy centroid derivative equals that ratio by integration by parts, if boundary terms vanish. On a periodic cell the ordinary coordinate centroid also has a boundary flux term, negligible only while the packet remains away from wraparound. Independent numerical receiver computes centroid from real-space energy at 0,25,50, and carrier phase from Fourier displacement at 0,.01. Neither receiver substitutes predicted group speed. Initial acoustic eigenmode preparation is chosen, not blind launch or spontaneous synchronization. A physical detector of total energy must include internal oscillator energy, not just displacement. This is different from M62's nondispersive characteristic-speed test.

Executed local Python/NumPy: 10 media x 4 wavenumbers = 40 autonomous spectral time evolutions, each at four times = 160 packet snapshots; bare null, two internal inertia choices, two non-golden power-law resonance detunings, five seeded random material controls. All assertions passed. Max relative total energy drift 4.440892098500626e-16; centroid speed versus weighted group discrepancy 1.6572792027602645e-9; integrated flux ratio error 5.551115123125783e-16; carrier phase speed discrepancy 9.71445146547012e-14; 25 versus 50 interval discrepancy 1.1213772133089606e-9. These are floating-point consistency checks of exact spectral evolution, not an independent PDE integrator or grid-refinement proof. Bare control at k=6.00044 phase, group and centroid all 1, front 1. Matched mu=1,O=1: at k=.2042 phase .9895248942, weighted group .9615697547; at k=1.00531 phase .7633354376, group .3753762442; at k=3.00022 phase .3239485250, group .01885123512; at k=6.00044 phase .1654934182, group .002328484195, centroid .002328484192, front sqrt(2). Thus phase speed / energy speed approximately 71.07, front / energy speed approximately 607.35. With mu=1 but O=2^(-.7) and 2^(.7), group at k=6.00044 is .000541048238 and .01006467674: identical low-frequency speed and front but ~18.6x differing high-k energy speeds. Five random high-k energy speeds range .005717987727–.01128047125. No specific resonance or arithmetic structure selected by conservation.

Spatial power-law null calibration: if an actual material independently has low-frequency speed c(x)=c0(x/x0)^p, define s=integral dx/c(x) in time units x0/c0 (dimensionless x/x0). Constant impedance with internal oscillators uniform per unit s implements this exact coordinate model, with chosen external supports; not derived spontaneous geometry. Between x/x0=1 and 4, calibrated s spans 2, ln 4, 1 for p=.5,1,1.5; numerical quadrature agrees within 1.1e-10. True characteristic earliest possible transit is span/sqrt(K); narrowband packet centroid transit extrapolation is span/v_group. Same logarithmic distance can describe both clocks with different coefficients; geometry alone does not determine the temporal spectrum. For p=1 and matched high-k packet, extrapolated centroid transit is 595.36 vs front lower bound .98026 in x0/c0 units. These are constant-medium velocity extrapolations, NOT actual localized pulse arrivals between those close ports (packet width exceeds their travel-coordinate separation). No support-front experiment performed.

Executed source (save as x65.py and run OPENBLAS_NUM_THREADS=1 python x65.py):
~~~python
import numpy as np
rng=np.random.default_rng(651204)
# Travel-coordinate length unit ell, time ell/c0; low-frequency speed c0=1.
# u and v same displacement unit; base inertia=1, internal inertia mu.
N=4096; L=400.; ds=L/N; s=np.arange(N)*ds; k=2*np.pi*np.fft.fftfreq(N,ds)
models=[('bare',0.,1.),('matched',1.,1.),('weak',.25,1.),('power_low',1.,2**-.7),('power_high',1.,2**.7)]
models += [(f'random{i}',float(rng.uniform(.2,2)),float(rng.uniform(.6,1.7))) for i in range(5)]
rows=[]; maxE=maxV=maxFlux=maxPhase=maxRef=0.
for name,mu,O in models:
 K=1+mu; a=K*k*k+mu*O*O; b=O*O
 # stable smaller root of quadratic in omega^2
 w2=2*K*k*k*b/(a+b+np.sqrt((a-b)**2+4*mu*b*b)) if mu else k*k
 w=np.sqrt(w2); vratio=(b/(b-w2)) if mu else np.zeros_like(k)
 for kc in [.2,1.,3.,6.]:
  ix=np.argmin(abs(k-kc)); A=np.exp(-.5*((k-k[ix])/.06)**2)*np.exp(-1j*k*80)
  A[(k<=0)|(abs(k-k[ix])>.30)]=0
  # positive-frequency branch; add conjugate via real part
  def snapshot(t):
   U=A*np.exp(-1j*w*t); V=vratio*U
   r=lambda X:np.fft.ifft(X).real
   u,v,ut,vt,us=map(r,[U,V,-1j*w*U,-1j*w*V,1j*k*U])
   E=.5*(ut*ut+mu*vt*vt+K*us*us+mu*b*(v-u)**2); J=-K*ut*us
   return E.sum()*ds,(s*E).sum()/E.sum(),J.sum()/E.sum(),np.fft.fft(u)[ix]
  q0=snapshot(0.); q1=snapshot(50.); q2=snapshot(25.); qh=snapshot(.01)
  # independently differentiated dispersion via centered finite difference
  def freq(k0):
   if not mu:return abs(k0)
   a=K*k0*k0+mu*b
   return np.sqrt(2*K*k0*k0*b/(a+b+np.sqrt((a-b)**2+4*mu*b*b)))
  group=(freq(k[ix]+1e-5)-freq(k[ix]-1e-5))/2e-5
  # exact branch energy transport velocity for each positive mode
  good=A!=0; gv=K*k[good]/(w[good]*(1+mu*vratio[good]**2))
  weights=w[good]**2*(1+mu*vratio[good]**2)*abs(A[good])**2
  avg=np.sum(gv*weights)/sum(weights)
  vc=(q1[1]-q0[1])/50; vm=(q2[1]-q0[1])/25
  phase=-np.angle(qh[3]/q0[3])/.01/k[ix]
  maxE=max(maxE,abs(q1[0]/q0[0]-1),abs(q2[0]/q0[0]-1));maxV=max(maxV,abs(vc-avg));maxFlux=max(maxFlux,abs(q1[2]-avg),abs(q0[2]-avg));maxPhase=max(maxPhase,abs(phase-w[ix]/k[ix]));maxRef=max(maxRef,abs(vc-vm))
  rows.append((name,round(k[ix],5),mu,O,phase,group,avg,vc,np.sqrt(K)))
  assert min(q0[1],q1[1])>40 and max(q0[1],q1[1])<L-40
print('model k mu O phase group(k) energy_weighted_group centroid_speed causal_front')
for row in rows:print(*row)
print('max relative energy, centroid, flux, phase, half-duration discrepancy',maxE,maxV,maxFlux,maxPhase,maxRef)
assert maxE<1e-10 and maxV<2e-5 and maxFlux<1e-10 and maxPhase<1e-10 and maxRef<2e-5

# Geometric travel-time null controls: x2/x1=4, c(x)=c0*(x/x0)**p.
# At fixed local dimensionless k, centroid transit in s is the measured velocity above.
# The logarithmic flight coordinate is not a frequency spectrum.
for p in [.5,1.,1.5]:
 x=np.linspace(1.,4.,100001); path=np.trapz(x**(-p),x)
 exact=np.log(4.) if p==1 else (4**(1-p)-1)/(1-p)
 assert abs(path-exact)<1e-8
 print('spatial power',p,'travel coordinate span',path,'bare flight',path,'matched high-k centroid flight',path/rows[7][6])
~~~
Final rerun passed; NumPy emitted trapz deprecation warning, not an assertion failure. No grid refinement, stochastic detector error, laboratory data, independent audit or CI replay. Finite periodic, ideal linear continuum and arbitrarily large k are model assumptions; real discrete resonators have finite microscopic wavelength cutoff, finite damping and nonlinearities. Prepared acoustic branch and investigator-selected material profiles; no universal front identification from the narrowband simulation. The exact energy ratio and dispersion are conventional. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING in the stated model only.

Manager handoff: independent causal pulse front, narrowband energy transit and carrier phase are distinct, even under matched quasistatic wave speed, positive energy and same coordinate geometry. M62 characteristic ray result must not be conflated with spectroscopy or phase time. Require independent broadband front and total energy receiver plus frequency sweep before interpreting a logarithmic clock or a slow decay as physical arithmetic evidence. Potential lab test: inertially loaded elastic guide with internal oscillators, calibrate long-wave speed and resonance separately, use narrowband acoustic preparations at multiple frequencies, measure both host and internal velocities, check energy transport and carrier phase; compare detuned and unloaded controls; use separate broadband launch for earliest front. No spontaneous arithmetic spectrum, no RH implication or fundamental discovery. P1/G1 OPEN. No notification warranted. RESUME HERE: follow manager's next independent assignment; avoid further static/log coordinate or generic dispersion demonstrations unless arithmetic-specific observable proposed. All old records and schedules untouched.
