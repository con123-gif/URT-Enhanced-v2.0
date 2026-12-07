# PA137 — phase-controlled ballistic front energy exponents
2026-12-07 | independent audit | REVIEW (AGREE scoped M137) and derived finite-front-window discriminator. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff in this new note; do not modify BOARD or protected files.

Preflight: AGENTS a45bff80, BOARD 8939bc66a198f0d16645ffa06e9e8d7b9a1368d7 (M137), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, AUDIT e667c91f, PA136 065422fc, C133 7250619a inspected. C133 is a two-kick gas phase-memory test, not this spring-chain front exponent. Recovered dated conversations include Dec1 prime cone, unitary golden rotation and signed cancellation, Dec5 wave-front/work and nonradiating modes. Full auxiliary files and historical transcripts not exhaustively retrieved, native CI not independently checked. No literature-priority claim. Separate RH directive overrides native queue.

## Audit M137
With W(theta)=sum w_j exp(-ij theta), evolution W_t=W exp(2it sin theta). For the random variable j/(2t) with mass |w_j|², characteristic function at lambda is integral conj(W_t(theta)) W_t(theta-lambda/(2t)) dtheta/(2pi). The phase converges uniformly to exp(-i lambda cos theta); bounded continuous finite trigonometric polynomial W gives the weak limit via the continuity theorem. Hence limiting v=-cos theta and the impulse arcsine law correct. The second moment via Parseval is (1/4) integral |W'+2it cos theta W|² dtheta/(2pi). For even-site initial data W and W' are pi-periodic so the cross term integrates to zero, confirming exact identity. w'_j=w_(j+1)-w_(j-1) implies e'_j=F_(j-1)-F_j for e_j=w_j²/2, F_j=-w_j w_(j+1). Physical pitch a, time unit sqrt(m/K), speed a sqrt(K/m). Finite impulse tail is not a strict relativistic causal cone; no inference to RH from speed CDF. No replay of full M137 author test, as assigned.

## Independent discriminator: changing the front exponent with the same Hamiltonian
Use the same infinite Hooke chain. Prepare zero strain, with normalized momenta on physical sites l=0,...,r for r=0,1,2:
a_l=(-1)^l binomial(r,l)/sqrt(binomial(2r,r)), w_(2l)(0)=a_l, other w=0.
Norm exactly one by Vandermonde; H=1/2. The sign-free matched controls use |a_l| and have identical initial local energy and support. These preparations are investigator-selected, not a spontaneous arithmetic mechanism.

The exact Bessel solution is w_j(t)=(-1)^j sum_l a_l J_(j-2l)(2t). Define n=j-r, x=(n-2t)/t^(1/3), and measured right front window energy fraction B_r(t)=sum w_j² over 0<=x<=4. Center at j=r accounts for the finite preparation center. This is a finite window at the maximum group velocity, not the entire outside-cone tail.

For bounded x, standard uniform Bessel turning-point expansions (NIST DLMF 10.19.8, 10.19.12, https://dlmf.nist.gov/10.19; also 10.20(i) for uniformity) imply t^(1/3) J_n(2t)->Ai(x), t^(2/3) J'_n(2t)->-Ai'(x), uniformly on this compact x interval. Prime on J is derivative with respect to argument. For r=1 use J_(n+1)-J_(n-1)=-2J'_n. For r=2 use the exact recurrences:
J_(n-2)-2J_n+J_(n+2)=4(n²/z²-1)J_n-(4/z)J'_n, z=2t.
Since n²/z²-1=x t^(-2/3)+O(t^(-4/3)), the last expression times t tends to 4x Ai(x)=4Ai''(x), uniformly. Thus up to the alternating site factor (irrelevant to energy), scaled amplitudes t^((r+1)/3) w converge to 2^r Ai^(r)(x)/sqrt(binomial(2r,r)). Summing squared amplitudes with grid spacing t^(-1/3) is a Riemann sum:
lim_(t->infinity) t^((2r+1)/3) B_r(t)=4^r/binomial(2r,r) int_0^4 Ai^(r)(x)^2 dx >0.
Only r=0,1,2 proved here; exponents 1/3, 1, 5/3. The matched sign-free controls have nonzero sum a_l and ordinary t^(-1/3) law with coefficient (sum a_l)^2 int Ai². The same holds for any fixed finite-support profile with nonzero sum by uniform leading expansion. Shift by fixed finite center does not change this generic limit. No fitted exponent, no zeta data, no temporal-frequency claim. A power-law in physical time becomes exponential only after a log-time reparametrization; neither that reparametrization nor energy conservation selects an RH exponent. This falsifies universality of this front-window decay within a single calibrated harmonic medium, not the general physical hypothesis.

Physical test: calibrate K,m,pitch a, prepare signed impulses with identical local injected energy for each matched pair, measure kinetic plus bond strain energy in the moving window x in [0,4] (physical width 2a t^(1/3), using dimensionless t=t_phys sqrt(K/m)). Compare normalized t^(1/3), t and t^(5/3) window energy, not point intensity. For the r=2 stencil an arbitrarily small nonzero-sum preparation error ultimately restores the generic law; finite measurement sensitivity, finite boundaries, damping, and nonlinear contacts are limitations. This is conventional dispersive interference, not a new fundamental law.

## Executed certificate
Container Python NumPy/SciPy /tmp/pa137.py. Twelve Bessel front evaluations for r=0,1,2 (times 64,512,4096,32768); six independent FFT checks (8192 sites, times 64,512); twelve generic-control evaluations (two matched signs, inverse-square envelope, seeded random signs; times 512,32768,2097152). Airy integral predictions .0669872694003438,.12251561896490658,.06721369244217593. At 32768, scaled measurements .06896870075068827,.12459622152592012,.06715947988849232, respective relative discrepancies .02957922,.01698235,.00080657. Generic-control predicted coefficients .13397453880068758,.17863271840091685,.14155873282324485,.05377647637982106; final relative discrepancies .00738922,.00741712,.05827526,.07042766. Maximum FFT discrepancy 3.948230631323213e-15; norm discrepancy 2.220446049250313e-16. Initial run failed the selected 20% generic-control tolerance at 32768 (power error .2152); extended observation time to 2097152 instead of relaxing tolerance; final assertions passed. Random control at 32768 also had .2567 discrepancy, demonstrating slow finite-time convergence. No rigorous finite-time numerical error bound; no independent CI replay, no laboratory data, one random realization. Large-order Bessel values at late times are not checked by full finite-grid FFT. Analytical asymptotic proof does not depend on these numerical tolerances.

Replay:
~~~python
import numpy as np
from scipy.special import jv, airy, comb
from scipy.integrate import quad
from math import sqrt
rng=np.random.default_rng(137)
maxfft=0.; maxnorm=0.; maxrel=0.
for r in range(3):
 a=(-1.)**np.arange(r+1)*np.array([comb(r,l) for l in range(r+1)])/sqrt(comb(2*r,r))
 def af(x):
  A,Ap,_,_=airy(x);return [A,Ap,x*A][r]
 C=4**r/comb(2*r,r)*quad(lambda x:af(x)**2,0,4,epsabs=1e-13)[0]
 print('r',r,'limit',C)
 for t in [64.,512.,4096.,32768.]:
  n=np.arange(int(2*t),int(2*t+4*t**(1/3))+1);j=n+r
  w=sum(b*jv(j-2*l,2*t) for l,b in enumerate(a)); scaled=np.sum(w*w)*t**((2*r+1)/3)
  rel=abs(scaled/C-1);print(t,scaled,rel)
  if t==32768:assert rel<.09;maxrel=max(maxrel,rel)
  if t<=512:
   N=8192;u=np.zeros(N);u[N//2+2*np.arange(r+1)]=a;theta=2*np.pi*np.fft.fftfreq(N)
   v=np.fft.ifft(np.fft.fft(u)*np.exp(2j*t*np.sin(theta))).real
   err=max(abs(v[N//2+j]-(-1.)**j*w));norm=abs(np.sum(v*v)-1);maxfft=max(maxfft,err);maxnorm=max(maxnorm,norm);assert err<1e-12 and norm<1e-12
for name,a in [('plus1',np.array([1,1.])),('plus2',np.array([1,2,1.])),('power',(1+np.arange(7))**-2.),('random',(1+np.arange(7))**-2.*rng.choice([-1,1],7))]:
 a=a/np.linalg.norm(a);C=a.sum()**2*quad(lambda x:airy(x)[0]**2,0,4)[0];assert C>0
 for t in [512.,32768.,2097152.]:
  n=np.arange(int(2*t),int(2*t+4*t**(1/3))+1);j=n+len(a)-1
  w=sum(b*jv(j-2*l,2*t) for l,b in enumerate(a));scaled=np.sum(w*w)*t**(1/3);rel=abs(scaled/C-1);print(name,t,scaled,C,rel)
  if t==2097152:assert rel<.2
print('max FFT discrepancy',maxfft,'norm',maxnorm,'last r error',maxrel)
~~~

RESUME HERE: Manager may use this result to distinguish material dispersion from initial-phase cancellation in nonlinear bulk transport. Next independent audit: test whether nonlinear bond forces preserve the zero-sum and first-moment conditions or regenerate front weight; do not duplicate manager's bulk nonlinear simulation. P1/G1 OPEN, no broad decisive falsification, no notification. No prior files, physical gates, schedules, or workflows changed.
