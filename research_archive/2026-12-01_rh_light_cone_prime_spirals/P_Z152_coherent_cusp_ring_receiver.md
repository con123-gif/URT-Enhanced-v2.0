# P-Z152 — 2026-12-08 — coherent cusp receiver with independently generated ring weights

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped ideal-wave identities and local numerical checks; P1/G1 OPEN. Manager audit requested. No routine notification. No claim of literature priority.

Preflight: root AGENTS, continuity protocol, research protocol, openings of Cathedral research state and log, BOARD through M160, ZERO_EXCLUSION Z1/Z2, SCATTERING PS2/PS3, LOG_TIME relevant headings, exact prior P-Z151 commit e8e775f800487a042e71856c0de4d228b5ef8bd8 checked. Prior P-Z151 derives open ray arrival flux; PS2 already derives single-mode gamma reflection and log delay. The new observable below is a coherent multi-angular-mode matched receiver with independently generated source weights and a finite-energy obstruction at critical weighting, not another single-mode delay calculation. Full earlier conversation and all auxiliary notes not recovered; no independent CI or lab check. User's separate lane supersedes old Cathedral queue, which is untouched.

## Physical model and prediction

Consider the full exponential horn, dimensionless metric dx²+exp(-2x)dtheta², x on R, theta modulo 2pi. Length unit ell, time ell/c. Ideal scalar wave equation, conjugate physical displacement u=exp(x/2)f, angular Fourier sector m≠0. The positive separated operator is -d_x²+1/4+m² exp(2x), as in PS2. At dimensionless frequency Omega=sqrt(k²+1/4), k>0, all angular sectors of any fixed finite set are asymptotically propagating at x→-infinity and evanescent at +infinity. They decouple. The asymptotic reflection coefficient from the decaying modified Bessel K_(ik)(|m|exp x) is
r_m(k)=Gamma(ik)/Gamma(-ik) (|m|/2)^(-2ik).
This is PS2's established formula, not a new claim. Its modulus is one, by complex conjugation. Each flux-normalized angular channel carries unit incident/reflected norm. No m=0 excitation in this experiment; it is a separate transmitting channel. For an infinite angular superposition, the diagonal unitary reflection is defined by the strong limit of finite-mode scattering on l², not by claiming that every mode is open at a finite aperture.

Take a calibrated input angular pattern a and a matched receiver projecting onto a, with sum |a_m|²=1, and a separate coherent reference in m=1. Interferometric ratio of the overlap reflection to r_1 is exactly
A(k)=sum_(m>=1) w_m exp(-2ik log m), w_m=|a_m|²+|a_-m|² >=0, sum w=1.
The total returned modal flux is 1; the matched-port power is |A|², and orthogonal receiver ports carry 1-|A|². No absorption, no prime weights. Phase calibration is essential: division by r_1 removes a common dispersive reference, not a causal time filter. Relative physical group advance of mode m compared with m=1 is 2(ell/c)(Omega/k)log m; this is not an actual positive return time. Fourier inversion in k is a spatial spectral coordinate, not the physical time Fourier transform in Omega.

Generate the pattern from a separate ordinary static ring of tension S, radius R, loaded by a point force and its uniform balancing reaction (zero mean). In angular coordinate, -S/R² times the second angular derivative of displacement equals F(delta_periodic(theta)-1/(2pi)) under a specified angular force-density convention; a global dimensional factor cancels after normalization. The unique zero-mean equilibrium has Fourier amplitudes proportional to 1/m² for m≠0. Independently assume a calibrated linear transducer mapping this displacement profile, not its derivative or elastic energy, to incident flux amplitude. Then w_m=m^-4/zeta(4), and
A(k)=zeta(4+2ik)/zeta(4).
Thus a zeta value genuinely occurs in this elementary coherent receiver, because independent angular Laplacian inversion and logarithmic turning phases jointly generate the convergent all-integer Dirichlet series. Neither primes nor zeta were inputs to the mechanical profile. This does NOT establish an arithmetic spectrum of physical eigenmodes or the critical line. A separate reference and independently specified transducer are material modeling choices. The zero-free convergent half-plane and first-mode dominance give |A(k)| >= 2/zeta(4)-1 ≈ .8478768058 for all real k. Measurable matched port never dark; this is a strong physical discriminator.

General obstruction: for different finite-energy profiles a,b the grouped coefficients c_m=conj(b_m)a_m+conj(b_-m)a_-m obey sum |c_m| <= ||a|| ||b|| by Cauchy-Schwarz. Hence the relative response sum c_m exp(-2ik log m) is absolutely uniformly convergent on real k and its extension sum c_m m^-z is bounded for Re z>=0. Each coefficient is unique by averaging against exp(2ik log n) on [-L,L] and dominated convergence, as distinct log m frequencies have vanishing mean cross terms. The unnormalized critical coefficients m^-1/2 are not summable, so cannot be those of a finite-energy overlap. This is a restriction of this direct Dirichlet coefficient construction; it does not assert no other physical mechanism could yield analytically continued zeta or an arithmetic scattering determinant.

Even the natural finite-cutoff repair fails to retain critical-line zeros. Normalize the imposed target weights m^-1/2 on 1<=m<=N. With k fixed, define the phase-referenced overlap B_N(k)=N^(2ik) sum_(m<=N) m^(-1/2-2ik)/sum_(m<=N)m^-1/2. Integral comparison for the differentiable complex power (sum-integral error bounded by endpoint and integral of derivative, finite on [1,infinity) at fixed k) gives numerator N^(1/2-2ik)/(1/2-2ik)+O_k(1); denominator 2sqrt N+O(1). Therefore B_N(k)→1/(1-4ik) with O_k(N^-1/2) error. This is nonzero even at half the ordinate of a critical-line zeta zero, because the direct passive normalization loses the analytic-continuation cancellation. The same argument for weights m^-alpha, 0<=alpha<1, gives (1-alpha)/(1-alpha-2ik). This is a generic power-law aperture effect; the .5 control is imposed deliberately and is not an independent physical generator. No subtraction or unbounded amplification masquerading as a normalized receiver.

## Local executed numerical checks

Python NumPy/SciPy/mpmath /tmp/pz152.py exit 0. 24 independent modified-Bessel left-wave extractions at x=-16, 50 decimal digits; max complex reflection discrepancy 4.178041530611759e-12, max | |r|-1 | 1.3363823550460978e-51 (finite-location asymptotic comparison, not a certified rounding bound). Four input profiles, 4096 modes, 401 frequencies each (1604 overlap evaluations); 21 ring comparisons to mpmath zeta, max discrepancy 6.771252314203917e-12 within 8.963382210365091e-12 rigorous absolute truncation bound (2 times omitted mass, bounded by integral of x^-4). First weights, min sampled overlap magnitude, mean sampled overlap power respectively:
ring: .9239384029257293, .8595172838986923, .8583432741028894;
power m^-2: .6080173325907635, .4194111474404171, .40177056831166774;
uniform: .000244140625, .006706844616689467, .01259265042007039;
seeded random positive weights: .00012016214095336964, .001002510242469838, .01271777600552753.
All total modal flux sums unity within 4.7e-15; no time-evolution claim. Independent Gaussian k-coordinate inverse FFT vs direct shifted Gaussian sum, 8192 points per profile, max absolute discrepancy 1.993504488017482e-15. This is a mathematical baseband extension (includes negative physical k) not measured time response. Finally 18 critical-cutoff comparisons at N=4096,65536,1048576 and six fixed k; max complex limit errors respectively .017720624714848632,.0031949285001418946,.0006454551258239933. At k=7.067362570867 (half first zero ordinate, comparison only), errors .00041256236194595557,.00010119238835741533,.00002522716850651475. All assertions passed. No fitted values, no empirical observations.

Executed reproduction:
~~~python
import numpy as np
import mpmath as mp
from scipy.special import zeta
from scipy.fft import fftfreq,fftshift,ifft
mp.mp.dps=50
mx=mf=0.
for k0 in [.7,2.,7.,20.]:
 k=mp.mpf(k0)
 for m in [1,2,4,8,16,32]:
  x=mp.mpf(-16);z=m*mp.exp(x)
  F=mp.besselk(1j*k,z);D=-z*(mp.besselk(1j*k-1,z)+mp.besselk(1j*k+1,z))/2
  inc=(F+D/(1j*k))*mp.exp(-1j*k*x)/2
  out=(F-D/(1j*k))*mp.exp(1j*k*x)/2
  r=out/inc;ref=mp.gamma(1j*k)/mp.gamma(-1j*k)*(mp.mpf(m)/2)**(-2j*k)
  mx=max(mx,float(abs(r-ref)));mf=max(mf,float(abs(abs(r)-1)))
assert mx<1e-10 and mf<1e-45
N=4096;m=np.arange(1,N+1,dtype=float);delay=2*np.log(m)
rng=np.random.default_rng(152)
profiles={'ring':m**-4,'power2':m**-2,'uniform':np.ones(N),'random':rng.exponential(size=N)}
ks=np.linspace(.1,60,401)
for name,w in profiles.items():
 w=w/w.sum(); A=np.exp(-1j*ks[:,None]*delay)@w
 assert max(abs(A))<=1+1e-12 and abs(w.sum()-1)<1e-14
 if name=='ring':
  err=max(abs(A[i]-complex(mp.zeta(4+2j*ks[i])/mp.zeta(4))) for i in range(0,len(ks),20))
  tail=2/(3*N**3*float(zeta(4)))
  assert err<tail+2e-14 and min(abs(A))>=2*w[0]-1-1e-13
  print('ring error',err,'tail bound',tail,'analytic lower',2/float(zeta(4))-1)
 print(name,'first weight',w[0],'min',min(abs(A)),'mean return power',np.mean(abs(A)**2),'sum all modal flux',sum(w))
M=8192;dk=.025;k=(np.arange(M)-M//2)*dk;sig=12.;carrier=30.
T=fftshift(fftfreq(M,dk))*2*np.pi
for name,raw in profiles.items():
 w=raw/raw.sum();a=np.zeros(M,complex)
 for start in range(0,N,128):
  d=delay[start:start+128];a+=np.exp(-1j*(k[:,None]+carrier)*d)@w[start:start+128]
 f=np.exp(-k*k/(2*sig*sig))*a
 g=fftshift(ifft(np.fft.ifftshift(f)))*M*dk/(2*np.pi)
 ref=np.zeros(M,complex)
 for start in range(0,N,128):
  d=delay[start:start+128];ref+=np.exp(-.5*sig*sig*(T[:,None]-d)**2)@(w[start:start+128]*np.exp(-1j*carrier*d))*sig/np.sqrt(2*np.pi)
 e=max(abs(g-ref));assert e<2e-12
 print('gaussian',name,'max error',e,'origin response',abs(g[M//2]),'peak delay',T[np.argmax(abs(g))])
print('Bessel',mx,'modulus',mf,'cases',24)
for N in [2**12,2**16,2**20]:
 m=np.arange(1,N+1,dtype=float);l=np.log(m);w=m**(-.5);w/=sum(w)
 err=[]
 for k in [0.,.2,1.,7.067362570867,12.,20.]:
  A=np.dot(w,np.exp(-2j*k*(l-np.log(N))))
  target=1/(1-4j*k)
  err.append(abs(A-target))
 print('critical cutoff',N,'max err',max(err),'first zero-frequency comparator',err[3]);assert max(err)<5/np.sqrt(N)
~~~

Physical protocol: independently measure taper rate, speed, ring displacement harmonics, source-to-flux transfer, and m=1 phase reference. Sweep frequency and measure both matched and orthogonal output powers, including random/flat angular launches and matched power controls. At a real finite aperture, only finite modes are open, each needs flux normalization and the asymptotic reference may require a long entrance taper; the infinite horn is an idealization. Verify that all tested modes actually reach their turning points, m=0 is suppressed, and the receiver overlap is measured rather than inferred from the model. No physical experiment, independent spatial discretization, lab validation or CI. The chosen geometry and transduction are not derived from fundamental constants. This is a modest reproducible model connection to the convergent zeta function, NOT a substantial fundamental discovery. The finite-energy obstruction is scoped to direct overlap weights. No RH proof, no actual H transfer realization, G1 tail estimate remains unpaid.

RESUME HERE: ordinary angular propagation provides log integer phases and a local ring response provides an independently generated convergent zeta weight, but direct passive normalization fails at the critical line. Next examine whether a genuinely local reciprocal coupled angular receiver can generate an interference observable not reducible to an l¹ overlap, with conserved total energy and independently calibrated detector work; do not merely subtract the divergent continuum or analytically continue by hand. Check SCATTERING lane first to avoid duplication. No prior files, old gates, workflows or schedules changed.