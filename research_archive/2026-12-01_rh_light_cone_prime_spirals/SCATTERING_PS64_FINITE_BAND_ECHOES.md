# PS64 — finite-band hyperbolic returns versus ordinary cavity echoes
2026-12-04. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this scoped frequency-domain calculation; P1 OPEN. Manager audit requested.

Preflight: read root AGENTS.md, docs/CONTINUITY_PROTOCOL.md (blob 61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md, SCATTERING.md (9a87e9996518b22effdd7c7beec0081ad5611d57), and PS63 SCATTERING_PS63_FINITE_APERTURE_JUNCTION.md (prior commit eccd37a66b97e3b5d56716333e36048f6332c3b7). Nested AGENTS returned 404. Earlier full conversation history and unrelated Cathedral queue and CI not exhaustively retrieved. Separate user-directed physical lane. No changes to prior files, workflows, gates, board, or schedules. PS63 gave angular harmonics, not independently resolved temporal echoes. S1 modular surface already distinguishes eigenvalue threshold 1/4 from continued scattering poles; no inference about RH from the following.

## Derivation
Use PS63 exact native cylindrical lead/hyperbolic horn reflection with q=m/a0, W=omega_phys ell/c, k=sqrt(W²-1/4), p=sqrt(W²-q²), U=K_(ik)(q), V=q K'_(ik)(q).
R=(ipU-V-U/2)/(ipU+V+U/2).
For L=log(2/q) large and W in a fixed compact interval above 1/2, the Bessel series gives R=(a+b r)/(c+e r)+O(q²), uniformly on the band, with r=exp(2i[arg Gamma(ik)+k L]), a=i(W-k)-1/2, b=i(W+k)-1/2, c=i(W+k)+1/2, e=i(W-k)+1/2. PS63 proves the uniform bound. Here c in coefficients is unrelated to physical wave speed. Write R0=c0+sum_(n>=1)c1 d^(n-1)r^n with c0=a/c, c1=(bc-ae)/c², d=-e/c. The Möbius map is all-pass, |c0|=|d|=r0=1/(2W+2k) and |c1|=1-r0² (the latter follows from numerator/denominator coefficient identities, or the unit disk automorphism). Spectral amplitudes carry flux normalization as in PS63; Fourier synthesize a positive-frequency, finite-energy pulse with band envelope G(W) at the junction, convention exp(-iWt). A physical real pulse includes conjugate negative frequencies; computed envelope energy is flux-normalized, not local field energy.

For the nth term the phase derivative contributed by r^n is n D, where
D(W,L)=2 W/k [L+Re digamma(ik)].
This follows by differentiating log Gamma and k'(W)=W/k. The coefficient phase contributes an additional smooth order-one delay on compact bands away from threshold, and spectral bandwidth causes dispersion. In physical units multiply D by ell/c_wave. At fixed W, doubling a0 with fixed m increases D by 2 W log 2/k. This is a concrete discriminating scale prediction versus an ordinary straight cavity whose length is proportional to a0. It is not an arithmetic logarithmic hierarchy.

There is also an exact limiting energy partition for separated echoes. At a fixed band, each component has total integrated flux fraction P0=integral |G|² r0² and Pn=integral |G|² (1-r0²)² r0^(2n-2) for n>=1 (normalized integral |G|²=1). The sum is 1 by geometric series. For actual temporal isolation in a narrowband family, take bandwidth sigma=L^(-alpha), 0<alpha<1, so relative temporal width of each fixed n scales as O(1/(sigma L)+sigma) by Plancherel applied to the derivative of its Fourier amplitude after subtracting nD(W0,L). More explicitly choose smooth compact scaled G centered W0, normalized, then the squared time spread about nD is bounded by O_n(sigma^(-2)+1+L² sigma²). Divide by L² and use Chebyshev: leakage outside a window of fixed fraction of D vanishes as L→infinity, and component energy converges to the corresponding monochromatic coefficient magnitude squared. For full R0, tails of the series are uniformly geometrically bounded in L² norm on the band; truncate first, then pass to limit. Exact R differs uniformly O(q²) and thus in pulse L² by O(q²). This proves a separated-echo limit, not merely angular harmonics. At fixed nonvanishing sigma, fractional dispersion need not vanish, so the asymptotic statement is restricted to the stated narrowing family. For fixed finite q a pulse band must stay above the horn threshold and lead cutoff. No strict causality test from a band-limited pulse, which has temporal tails.

## Executed finite-band experiment
Local container: OPENBLAS_NUM_THREADS=1 python /tmp/ps64.py, exit 0. W0=sqrt(1.25), sigma=.035, Gaussian spectral amplitude truncated at six sigma, dw=.0002, N=32768, time grid spacing .95874, periodic numerical window ~31416. Exact Bessel series with 12 terms; synthesized inverse-frequency sign using forward FFT. Unit normalized energy (Parseval). L=20,80,160; no primes, zeta, or fitted parameters. Control 1: matched horn asymptotic reflection r (single echo). Control 2: exact lossless constant-junction flat-cavity transfer with same central delay and coefficients, a deliberately matched comparator not an independent fit or native horn. Control 3: seeded random phase scrambling at each frequency bin, diagnostic only (not necessarily causal or local). Power-law geometric control: straight cavity with length proportional to aperture, normalized once to equal delay at base aperture; analytic comparison, not an independently simulated Euclidean disk. Energy windows centered at nD, halfwidth D/2.

L=20: D=44.933004; sampled peak times in windows n=0,1,2: 22.050974,46.019424,68.070397. Window energies .0489658583,.7934065827,.1458535827; components overlap strongly, so these are not three independently resolved echoes.
L=80: D=179.097083; peaks 0,178.325267,357.609271. Window energies .0559425416,.8912600520,.0498299805. Individually synthesized component energies .0559425403,.8912600538,.0498299804. Matched horn first-return energy .9999999986, prompt <6e-10. Flat cavity energies .0557280902,.8916494389,.0496899206. Random-phase windows .00627150,.00699640,.00569720.
L=160: D=357.982521; peaks 0,357.609271,716.177280. Window energies .0559425403,.8912600534,.0498299806; tail beyond 2.5D .00296742555 (flat .00293254984). Maximum absolute difference between exact total flux and 1 across all three cases 6.7e-16, maximum reflection-modulus error 4.45e-16, maximum absolute spectral discrepancy between exact reflection and n<=8 expansion 8.33e-5. Assertions passed. Exact phase slope at L=20,20+log2,20+log4: 44.9330041022,46.4829283160,48.0328525303; all within 1e-6 of analytic formula. Straight cavity radius-proportional control delays 44.9330041010,89.8660082020,179.7320164040.

Interpretation: the angular harmonics of PS63 can correspond to temporal returns, but ordinary flat multiple reflection reproduces their relative powers when delay is matched. Hyperbolic geometry is discriminated by delay versus aperture, not by echo count or power ratio alone. No prime-specific selection or evidence of RH as physical law. This is exact frequency-domain wave matching plus finite-band synthesis, not independently solved time-domain PDE or experiment. Important feasibility limit: a0=m exp(L)/2, hence even L=20 implies enormous aperture-to-curvature ratio for m>=1, and resolved L=80 is not a realistic laboratory proposal. Grid convergence beyond reported assertions and repeated random ensembles not executed. No CI replay or independent audit yet.

## Reproduction (executed)
```python
import numpy as np
from scipy.special import loggamma,digamma
W0=np.sqrt(1.25); sig=.035; N=32768; dw=.0002
v=(np.arange(N)-N//2)*dw; t=np.fft.fftshift(np.fft.fftfreq(N,dw/(2*np.pi)))
mask=abs(v)<=6*sig; W=W0+v[mask]; k=np.sqrt(W*W-.25)
g=np.exp(-v[mask]**2/(4*sig**2)); g/=np.linalg.norm(g)
def pulse(z):
 a=np.zeros(N,complex); a[mask]=g*z
 return np.fft.fftshift(np.fft.fft(np.fft.ifftshift(a),norm='ortho'))
def model(W,L):
 k=np.sqrt(W*W-.25); q=2*np.exp(-L); p=np.sqrt(W*W-q*q)
 z=np.exp(1j*(loggamma(1j*k).imag+k*L)); F=np.ones_like(z); D=0*F; term=F.copy()
 for j in range(1,13):
  term*=q*q/(4*j*(j-1j*k)); F+=term; D+=2*j*term
 u=(z*F).real; V=(z*(D-1j*k*F)).real
 R=(1j*p*u-V-.5*u)/(1j*p*u+V+.5*u)
 a=1j*(W-k)-.5; b=1j*(W+k)-.5; c=1j*(W+k)+.5; e=1j*(W-k)+.5
 return R,z*z,a/c,(b*c-a*e)/c**2,-e/c
for L in [20.,80.,160.]:
 R,r,c0,c1,d=model(W,L); delay=2*W0*(L+digamma(1j).real)
 components=[c0]+[c1*d**(n-1)*r**n for n in range(1,9)]
 err=np.max(abs(R-sum(components))); unit=np.max(abs(abs(R)-1)); assert unit<1e-12 and err<.0003
 y=pulse(R); E=abs(y)**2; assert abs(E.sum()-1)<1e-12
 match=abs(pulse(r))**2
 _,r0,a0,b0,d0=model(np.array([W0]),L); s=r0[0]*np.exp(1j*v[mask]*delay)
 flat=abs(pulse(a0[0]+b0[0]*s/(1-d0[0]*s)))**2
 random=abs(pulse(R*np.exp(1j*np.random.default_rng(6401).uniform(-np.pi,np.pi,len(W)))))**2
 print('L, delay, unit, series',L,delay,unit,err)
 for n in range(3):
  win=abs(t-n*delay)<delay/2
  p=abs(pulse(components[n]))**2; peak=t[win][np.argmax(E[win])]; cent=np.sum(t*p)/p.sum()
  print(n,'peak',peak,'cent',cent,'window',E[win].sum(),'component',p.sum(),'flat',flat[win].sum(),'matched',match[win].sum(),'random',random[win].sum())
 print('tail beyond 2.5D',E[t>2.5*delay].sum(),'flat',flat[t>2.5*delay].sum(),'energy',E.sum())
 if L>=80:
  assert abs(E[abs(t-delay)<delay/2].sum()-np.sum(abs(g*components[1])**2))<.002
  assert E[abs(t)<delay/2].sum()>.04 and match[abs(t)<delay/2].sum()<.002
for L in [20,20+np.log(2),20+np.log(4)]:
 Wt=np.array([W0-1e-5,W0+1e-5]); _,r,*_=model(Wt,L); D=np.angle(r[1]/r[0])/2e-5
 analytic=2*W0*(L+digamma(1j).real); assert abs(D-analytic)<1e-6
 print('aperture ratio',np.exp(L-20),'horn delay',D,'flat radius-proportional delay',2*W0*(20+digamma(1j).real)*np.exp(L-20))
```

RESUME HERE: ordinary cavity echoes are not evidence for arithmetic physics; no user notification. Next concrete step: test realizability of logarithmic delay in compact, finite-length graded waveguide, including truncation, propagation and loss; compare with a delay-matched flat cavity and generic power-law profiles, and only then consider interacting geometry. Manager audit requested on phase sign, flux interpretation, separated-echo proof, and aperture feasibility. No changes to old gates or schedules.
