# PS12 — 2026-12-02: two-tone boundary detector and the obstruction to a causal prime-only filter

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated detector identities and model-specific linear-filter obstruction. P1 remains OPEN. Executed local numerical model of the exact modular channel; independent manager audit requested. No laboratory or CI execution; no novelty claim for Wigner delay or the zeta explicit formula. Read AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD.md (8d91a45ee059771b97ceab1ae0c8c9796df54a91), SCATTERING.md (9a87e9996518b22effdd7c7beec0081ad5611d57), PS9 and PS11 (commit eeb4f8b30144ee574bbb1601d275355f88e95441). PS9 derived all-integer geometric returns and their arithmetic logarithm; PS11 retired universal massive scalar vacuum selection and proposed an independent detector. S1–S4 already establish abstract all-pass and advanced kernels for a different normalized echo; the present increment is the detector for the stable, unshifted physical wave channel, plus a specific observable and actual numerical receiver. Full historical discussions and unrelated Cathedral logs not reread; user superseded old queue for this lane. No changes to prior work or schedules.

## Derivation from wave dynamics

Use PS9's complete modular hyperbolic quotient, curvature -1/ell^2, scalar wave u_tt=Delta_g u with dimensionless t=c_wave t_phys/ell. Positive field energy is conserved; an incoming and outgoing constant cusp channel have equal radial flux. The radial equation after the y^(1/2) conjugation has dispersion omega^2=k^2+1/4. Choose reference horocycle Y=4 (dimensionless control, not fitted) and time convention exp(+i omega t); the incoming radial wave is exp(+ikr). At z=ik the scattering amplitude is
R(ik)=Y^(-2ik) Phi(1/2+ik)=Y^(-2ik) L(1-2ik)/L(1+2ik),
L(s)=pi^(-s/2) Gamma(s/2) zeta(s).
This follows from the geometric double-coset calculation in PS9 and L(s)=L(1-s). In particular the dynamics and geometric boundary conditions do not prescribe zeta frequencies as oscillators, but the modular arithmetic gluing IS prescribed. Write R(ik)=G(k) conj(zeta(1+2ik))/zeta(1+2ik), where
G(k)=exp[-2i(k log(Y/pi)+Im log Gamma(1/2+ik))].
The single channel is unit modulus at k>0, not absorption. The exact special-function evaluation used below is NOT an independent PDE computation of the scattering coefficient.

Send two equal-flux tones with k_±=k±d/2, omega_±=sqrt(k_±^2+1/4); physical drive frequencies are c_wave omega_±/ell. A square-law coherent receiver (or a phase-stepped mixer after demodulating) has normalized beat intensity I_theta=|R(ik_-)+exp(i theta) R(ik_+)|^2/2. Then Q=(I_0-I_pi)/2+i(I_(3pi/2)-I_(pi/2))/2=conj(R(ik_-))*R(ik_+). This follows by expansion; it is a physical cross correlation, not a complex logarithm or arithmetic-weight filter applied to a single impulse. Flux normalization of the two source amplitudes is required (raw scalar u intensity is not automatically equal energy flux). The beat phase yields a group-delay measurement, a standard scattering observable; example of experimental wave time-delay measurement: https://arxiv.org/abs/1210.0389. Standard two-tone mixing requires stable phase reference; no gain in the wave system is assumed.

Calibrate the known geometric and gamma phase using Q_G=conj(G(k_-))*G(k_+). The measured residual in dimensionless radial-delay units is A_d(k)=-Arg(Q conj(Q_G))/d. For k>0, d->0, this tends to
A(k)=4 Re [zeta'(1+2ik)/zeta(1+2ik)].
The actual group delay before calibration is (ell/c_wave)*(omega/k)*[2 log Y + 2 Re psi(1/2+ik)-2 log pi + A(k)], where psi is the digamma function. The factor omega/k is essential, particularly near the threshold; d is separation in radial wavenumber, not physical angular frequency. A may be signed; it is not a positive density or an energy. The calibrated gamma term is a known analytic phase subtraction in data processing, not a claim that an isolated passive gamma-phase reference can be built exactly.

For sigma>1 the absolutely convergent Euler-product derivative gives 4 Re(zeta'/zeta)(sigma+2ik)=-4 sum_(n>=2) Lambda(n) n^(-sigma) cos(2k log n), where Lambda is the von Mangoldt function. Since zeta has no zeros on Re s=1 and k>0, the limit sigma down to 1 converges locally uniformly on compact positive k intervals; this is an Abel boundary representation, not an assertion that the series at sigma=1 is absolutely or pointwise convergent. Thus the calibrated two-tone observable contains the prime-power length harmonics 2 log n with coefficients -4 Lambda(n)/n in this Abel sense. The receiver has no prime inputs. Extraction of a finite-band Fourier spectrum in k, not in physical omega, requires correcting the dispersion and observing a series of steady states. This is not a train of independent physical prime arrivals, and a windowed numerical coefficient need not equal its formal Abel coefficient exactly.

## Exact physical limitation of a linear real-time replacement

The arithmetic normalization in PS9 is D(z)=zeta(2z)/zeta(2z+1) for Re z>1/2. In the stable physical wave Laplace frequency P, z=sqrt(P^2+1/4) (branch Re z>0 for Re P>0). A detector implementing the logarithmic derivative D'(z(P))/D(z(P)) or d/dP log D(z(P)) as its own linear, time-invariant real-time transfer would necessarily have RHP poles. Indeed at z0=rho/2, any nontrivial zeta zero rho gives a zero of D, since Re(rho+1)>1. The logarithmic derivative has a pole with nonzero residue (multiplicity for d/dz log D). Since Re z0>0 and Im z0!=0, P0=sqrt(z0^2-1/4) has strictly positive real part (choose principal root), and z(P0)=z0, with dz/dP=P0/z0 nonzero. The pole survives either derivative convention. For the full physical scattering transfer the gamma and delay factors are analytic and nonzero there as well. This uses existence of nontrivial zeros, not RH. A BIBO-stable causal LTI filter has a bounded holomorphic Laplace transfer in Re P>0 (an integrable impulse response or finite measure), contradicting this pole. Thus such an exact standalone causal stable linear receiver is impossible, irrespective of RH, even though the underlying full wave scattering conserves energy. A nonlinear steady-state coherent correlation is not subject to this LTI obstruction. No impossibility claim for nonlinear active devices, delayed finite-band approximations or a different physical observable. The physical 1/4 threshold is unchanged and does not bound resonance widths.

## Executed numerical receiver and controls

Local Python NumPy/SciPy/mpmath, OPENBLAS_NUM_THREADS=1, exit 0. Evaluated exact modular channel by Euler-Maclaurin summation at 12,401 points k=8..256, not by building a prime-weighted oscillator system; four intensity quadratures, two tone separations and two independent summation cutoffs. Reference phase derived, not fitted. Prime truth is used ONLY after receiver computation as a test. Max unitary modulus/quadrature error 6.84e-16; residual phase-delay RMS difference between (d,N)=(.005,512) and (.0025,768) is 7.81e-5. Five high-precision zeta comparisons max absolute difference 3.42e-14. This is a numerical evaluation check, not an interval-certified infinite spectrum.

Hann-windowed cosine projections over k=8..K, n=2..30. RMS deviation from -4 Lambda(n)/n on prime powers; RMS spurious signal on other integers:
K=64: .0521476, .3145965
K=128: .00402946, .03116131
K=256: .000441412, .00425838.
Max coefficient change under tone/cutoff refinement 1.68e-5. Examples: n=2 measured -1.38629357 (expected -1.38629436); n=3 -1.46480701 (-1.46481638); n=6 -0.00015872 (zero); n=16 -0.17451532 (-0.17328680); n=30 -0.01344150 (zero). The finite leakage is measured, not dismissed.

Independent blind length scan: zero-padded FFT of measured A_d(k) with the same Hann window; locate ten largest local peaks in L between 1 and 7 without using prime locations. Their exp(L/2) values: 3.0001, 2.0003, 5.0002, 7.0002, 10.9983, 12.9997, 3.9999, 16.9976, 19.0016, 22.9972. Corresponding peak amplitudes: 1.46480,1.38618,1.28751,1.11200,.87193,.78928,.69307,.66699,.61996,.54555. Zero padding only interpolates; it does not improve physical Fourier resolution.

Controls: scalar unit-modulus all-pass factors with paired conjugate resonators, width .75 and 80 positive centers from a quadratic ladder or independent uniform random sample on [8,256]; no arithmetic scales. For radial Laplace variable each factor B(z)=(z-a-ib)/(z+a-ib) has positive-energy realization x'=-(a-ib)x+sqrt(2a)u, v=u-sqrt(2a)x, d|x|^2/dt=|u|^2-|v|^2; paired factors make real response. These are synthetic conservative transfer controls, not independently simulated matched hyperbolic quotient geometries. Their composition with z(P) is bounded analytic in Re P>0, but no explicit local spatial implementation with the hyperbolic dispersion is claimed. Use same phase-quadrature protocol without gamma subtraction (controls have no gamma factor). Quadratic control coefficient RMS on all 29 integer sites .04434, correlation with arithmetic truth -.410. Random control .03081, correlation .241. A second independent random sample used in blind scan yields no comparable prime grid; largest peaks correspond to exp(L/2)=1.9812,1.9152,2.1427,1.7122,2.0427,2.4471,2.2760,1.8682,1.6787,1.7601. Power-law control first 3 peaks 1.9765,3.5695,3.4797. These are two prescribed controls, not statistical exclusion of all random spectra. PS9/10 supply the independent same-curvature/nonarithmetic raw-return control; its full calibrated real-axis response has NOT been simulated here.

Physical experimental discriminator: fabricate/solve a scalar quotient implementing modular identifications and a same-cusp nonarithmetic control; measure the coherent two-tone intensity quadratures vs physical drive frequency, convert to k using independently measured c_wave/ell and threshold, compare blind lengths after known geometric phase calibration. Repeat over increasing bandwidth and decreasing tone separation, monitor equal incident/outgoing flux, independently vary cusp reference Y (its effect cancels in the calibrated signal), measure loss and phase noise. Finite cusp truncation and other ports may spoil single-channel unitarity; distinguish loss from relative phase. Prime harmonics here arise from imposed global gluing; they do not establish spontaneous prime selection, physical zeta-zero modes, or a fundamental physical law. The successful detector is a direct measurable signature of already-known arithmetic scattering, and the linear-filter obstruction narrows implementation, not a proof of RH. No routine user notification requested.

## Reproduction code (executed)
~~~python
import numpy as np
from scipy.special import bernoulli,loggamma
from math import factorial
from math import gcd

def zeta(s,N=512,M=10):
 s=np.asarray(s,complex); out=np.empty(s.shape,complex); l=np.log(np.arange(1,N)); L=np.log(N); B=bernoulli(2*M)
 for i in range(0,len(s),256):
  z=s[i:i+256]; v=np.exp(-z[:,None]*l).sum(axis=1)+np.exp((1-z)*L)/(z-1)+.5*np.exp(-z*L)
  rising=np.ones(len(z),complex)
  for j in range(1,2*M):
   rising*=z+j-1
   if j%2: v+= B[j+1]/factorial(j+1)*rising*np.exp((-z-j)*L)
  out[i:i+256]=v
 return out

def S(k,N=512):
 z=zeta(1+2j*k,N); bg=np.exp(-2j*(k*np.log(4/np.pi)+loggamma(.5+1j*k).imag)); return bg*np.conj(z)/z,bg

def quadrature(a,b):
 vals=[abs(a+np.exp(1j*p)*b)**2/2 for p in [0,np.pi/2,np.pi,3*np.pi/2]]
 return ((vals[0]-vals[2])+1j*(vals[3]-vals[1]))/2

def receiver(k,d,N=512):
 a,g=S(k-d/2,N);b,h=S(k+d/2,N)
 q=quadrature(a,b); ref=np.conj(g)*h
 err=max(np.max(abs(abs(a)-1)),np.max(abs(abs(b)-1)),np.max(abs(q-np.conj(a)*b)))
 return -np.angle(q*np.conj(ref))/d,err

def network(k,b,a=.75):
 r=np.ones(k.shape,complex)
 for f in np.r_[b,-b]:
  r*=(1j*(k-f)-a)/(1j*(k-f)+a)
 return r

def ctr(k,d,b):return -np.angle(quadrature(network(k-d/2,b),network(k+d/2,b)))/d

def mangoldt(n):
 for p in range(2,n+1):
  if any(p%d==0 for d in range(2,int(np.sqrt(p))+1)):continue
  m=p
  while m<n:m*=p
  if m==n:return np.log(p)
 return 0.

def coefs(k,v,ns):
 w=np.sin(np.pi*(k-k[0])/(k[-1]-k[0]))**2
 return 2*(np.cos(2*np.log(ns)[:,None]*k)@(w*v))/w.sum()
ns=np.arange(2,31); truth=-4*np.array([mangoldt(n)/n for n in ns]); mask=truth!=0
k=np.linspace(8,256,12401)
v,e=receiver(k,.005);v2,e2=receiver(k,.0025,768)
assert max(e,e2)<1e-12
print('unitarity/beat max error',max(e,e2),'receiver refine rms',np.sqrt(np.mean((v-v2)**2)))
for K in [64,128,256]:
 m=k<=K; c=coefs(k[m],v2[m],ns)
 print('band',K,'prime RMS',np.sqrt(np.mean((c[mask]-truth[mask])**2)),'nonprime RMS',np.sqrt(np.mean(c[~mask]**2)))
c=coefs(k,v2,ns);print('n, expected, measured');print(np.c_[ns,truth,c])
print('prime refine max',max(abs(c-coefs(k,v,ns))))
rng=np.random.default_rng(20261202)
for label,b in [('power',8+248*(np.arange(1,81)/81)**2),('random',rng.uniform(8,256,80))]:
 u=ctr(k,.0025,b); a=coefs(k,u,ns); print(label,'coeff rms',np.sqrt(np.mean(a*a)),'target corr',np.corrcoef(a,truth)[0,1], 'prime/nonprime',np.sqrt(np.mean(a[mask]**2)),np.sqrt(np.mean(a[~mask]**2)))
import mpmath as mp
mp.mp.dps=35
ks=np.array([8.,12.31,77.1,155.45,255.9]); exact=np.array([complex(mp.zeta(1+2j*x)) for x in ks]); err=np.max(abs(zeta(1+2j*ks)-exact));print('mpmath err',err);assert err<1e-10
assert np.sqrt(np.mean((c[mask]-truth[mask])**2))<.03
from scipy.signal import find_peaks
w=np.sin(np.pi*(k-k[0])/(k[-1]-k[0]))**2
for label,u in [('modular',v2),('power',ctr(k,.0025,8+248*(np.arange(1,81)/81)**2)),('random',ctr(k,.0025,rng.uniform(8,256,80)))]:
 L=2*np.pi*np.fft.rfftfreq(2**19,k[1]-k[0]); A=2*abs(np.fft.rfft(w*u,2**19))/w.sum(); peaks=find_peaks(A)[0];peaks=peaks[(L[peaks]>=1)&(L[peaks]<=7)]; top=peaks[np.argsort(A[peaks])[-10:][::-1]]
 print('blind',label,[(round(L[i],5),round(np.exp(L[i]/2),4),round(A[i],5)) for i in top])
~~~

RESUME HERE: manager audit requested. The arithmetic gluing signature is observable but not spontaneous. Next discriminating task is to calculate an independent low-band scattering phase of a deformed or golden quotient by a genuine boundary value solver (or rigorously bounded geometric transfer) with the same two-tone measurement and identical cusp calibration, without using a prescribed zeta response. If this cannot be done in one run, derive a convergent discretization certificate for the solver first. Do not repeat abstract echo criteria or treat the all-pass filter obstruction as an RH result.
