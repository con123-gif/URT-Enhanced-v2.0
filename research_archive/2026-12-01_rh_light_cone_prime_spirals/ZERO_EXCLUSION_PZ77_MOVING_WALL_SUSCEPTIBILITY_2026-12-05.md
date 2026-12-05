# P-Z77 — native turning-point susceptibility separates logarithmic modulation from arithmetic sidebands
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the infinitesimal response only; P1/G1 OPEN. Manager: please audit distorted-wave variation, Mellin normalization and the additive-frequency mismatch. No notification: no fundamental physical discovery or broad falsification.

Preflight: root AGENTS (full); state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (first 70 lines each); BOARD latest M79/M78, ZERO_EXCLUSION 9dcabf1b Z1/Z2 (initial portion), P-Z76 exact commit da6b0b8ee79e6b0876c9cd132aba8d955050807e (full patch). Prior P-Z76 proved compact reciprocal polarization perturbations disappear at high frequency, explicitly leaving the extended moving-wall case open. P-Z75 scalar wall phase and P-Z76 arithmetic Fourier witness are source anchors, not new results here. M79 requests symmetry-protected degeneracy with exchange; we continue the extended reciprocal wall calculation from the preceding checkpoint, with a matrix linear-response generalization, not a new autonomous exchange dynamics. Earlier conversation history and full auxiliary records not independently recovered in this run. No modifications to board, gates, old work, schedules or workflows.

## Native physical model and exact susceptibility
Consider two equal-speed real wave polarizations in a reciprocal graded elastic medium, u_tt=c²(u_xx - V u), with V=a²[exp(2X) I + b exp(q X) F(X)], X=ax, a inverse length, q dimensionless in (0,2), b>=0 dimensionless, F bounded smooth positive semidefinite real symmetric matrix. k=omega/(ac) dimensionless. The same model works for a scalar F. All parameters independently chosen; no zeta, prime or golden input. With static V, energy density (|u_t|²/c²+|u_x|²+u^T V u)/2 and flux -u_t^T u_x conserve locally. Time convention exp(-i omega t); unit incoming amplitude in X, decaying right solution; R unitary and reciprocal by Wronskians. At b=0 the reflection is exactly degenerate. Since q<2 the right exponential wall dominates the perturbation, whereas the left potential is integrable. This is a physical model of an engineered graded medium, not a derivation of a fundamental constitutive law.

Set y=exp X. Unperturbed decaying solution is K_(ik)(y). Its incoming amplitude is A=2^(-ik)Gamma(-ik)/2, hence |psi_0|²=4 K_(ik)(y)^2/|Gamma(ik)|². The first-order normalized scattering generator M=-i R_0* partial_b R at b=0 is real symmetric. For scalar input it equals phase derivative. For two polarizations the same derivation applies entrywise: differentiate the ODE and integrate W=(psi_0^* delta psi' - psi_0'^* delta psi) from left to right. W'=psi_0^* delta V psi_0 (primes in X and dimensionless V). Right endpoint vanishes by decay; left endpoint is -2ik R_0*delta R with fixed incoming amplitude. Hence
M(k)=-2/[k |Gamma(ik)|²] int_0^infty y^(q-1) K_(ik)(y)^2 F(log y) dy.
This is the ordinary distorted-wave first variation. For bounded F and q in (0,2), the integrand decays exponentially at infinity and is integrable at zero; right solution differentiation is justified by decaying-mode variation of constants (or taking a finite right endpoint then using exponential decay). Only the derivative at b=0 is used, not a bound uniform in finite b. Positive b gives positive material energy. Matrix exchange in the sense of off-diagonal reciprocal mixing is allowed in F, but dynamic material exchange is not modeled.

For a spatial Fourier component exp(i beta X), define s=q+i beta. The Mellin identity (Gradshteyn–Ryzhik 6.576.4, independently cross-checked against numerical quadrature) is
int_0^infty y^(s-1) K_(ik)(y)^2 dy = 2^(s-3) Gamma(s/2)^2 Gamma(s/2+ik) Gamma(s/2-ik)/Gamma(s), Re s>0.
Thus exact complex susceptibility
chi_q(k,beta)=-2^(s-2) Gamma(s/2)^2 Gamma(s/2+ik) Gamma(s/2-ik)/(k Gamma(s)|Gamma(ik)|²).
At fixed s, Stirling in the two opposite imaginary directions gives
chi_q(k,beta) = C(s) k^(q-1+i beta) [1+O_s(k^-1)],
C(s)=-sqrt(pi)/2 Gamma(s/2)/Gamma((s+1)/2).
References for standard identities: https://dlmf.nist.gov/5.11 and https://mathoverflow.net/questions/513401/mellin-transform-of-product-of-two-whittaker-functions (quotes GR 6.576.4). Can derive the latter identity by inserting two Schwinger integrals K_nu(y)=1/2(y/2)^nu int_0^infty t^(-nu-1)exp(-t-y²/(4t))dt, doing the y Gamma integral then transforming (t,u) to their sum and ratio (Beta integral); use nu=ik,-ik and K_(-ik)=K_(ik). Absolute convergence follows for Re s>0. No RH input.

Consequences: the marginal perturbation grows as the square root of baseline wall (q=1), giving persistent order-one phase susceptibility. q<1 gives vanishing susceptibility, q>1 gives growth (not a finite-strength conclusion). For any fixed finite trigonometric F, at q=1 the full matrix susceptibility is a finite Fourier sum in log k plus O(1/k), rather than in k. For each fixed h, M(k+h)-M(k)=O_h(1/k). Noncommuting coefficient matrices are permitted: linearity is at b=0, not a finite-coupling commutation assumption. Eigenvalue response splittings obey the same additive-scale bound by Hermitian spectral stability. The scalar/matrix static medium therefore generates a marginal half-power of spatial restoring coefficient through wave mechanics, with a different frequency signature from prime interference. This is not a universal critical exponent in the zeta half-plane. q is a tunable geometric exponent.

Independent exact constant control: F=I,q=1 gives chi=-pi/2 tanh(pi k). The scalar full-strength wall is Morse: decaying solution y^(-1/2) W_{-b/2,ik}(2y), from the Whittaker ODE. Expansion near zero gives
R_b/R_0 = [Gamma(1/2+b/2-ik)/Gamma(1/2+b/2+ik)] / [Gamma(1/2-ik)/Gamma(1/2+ik)].
This exact ratio has unit modulus; differentiating its unwrapped phase reproduces chi at zero via digamma reflection. For fixed finite b the ratio tends exp(-i pi b/2). Constant control is exact, not a finite-b theorem for nonconstant profiles.

## Arithmetic discrimination without RH
Use P-Z76 B(-it)=G(t)Q(t), Q=zeta(1+it)/conj zeta(1+it). Following the physical construction, calibrate the leading Gamma phase independently. Any comparison phase C(t) of unit modulus, continuously differentiable with |C'|=O(1/t), also fails the P-Z76 Fourier witness: with Z=zeta(1+it), approximate Z by sum_{n<=ceil(T²)} n^(-1-it)+O(T^-1) uniformly on [T,2T]. Integration by parts bounds <C(t) conj Z(t) exp(it log 2)> by O(log T/T), since every frequency log(2n)>=log 2, derivative integral O(1), endpoints bounded. In contrast <Z exp(it log 2)> -> 1/2 and <|Z|²> -> zeta(2) (P-Z76 proof). Cauchy-Schwarz gives liminf <|Q-C|²> >= 1/(4 zeta(2)). This extends that earlier constant-phase witness to all such slowly varying comparison phases. In particular exponentiating any fixed linear-response log-Fourier phase gives such a comparator, with its O(1/t) approximation error harmless in mean square. It does NOT show that the exact finite-b nonconstant wall has this asymptotic; exchanging limits b->0 and k->infinity would require an additional uniform scattering theorem. No conclusion about shifted zero locations or outstanding tail estimate.

## Executed experiment and physical prediction
Local NumPy/SciPy/mpmath. Independent quadrature of nine complex Mellin susceptibilities (k=.7,2,5 and beta=0,.8,2.3; two real integrals per pair) gave maximum absolute error 1.553547635e-7 versus Gamma expression. Finite lower cutoff 1e-8, upper 35; not interval-certified; quadrature error not independently refined. Constant Morse finite-difference checks at five k values, epsilon=1e-5, all derivative errors <1e-5. Three profile controls: constant, positive periodic and positive randomized finite Fourier profile, no arithmetic frequencies, 3 doubling bands each with 257 samples. At k=32,128,512, RMS additive unit-step response difference periodic .00976750,.00240213,.00112405 and random .00451729,.00266638,.000512462; constant below 7.1e-13. Band standard deviations remain nonzero for the periodic/random profiles at the sampled bands. Largest asymptotic approximation error at k=512 among these controls 1.12435e-6. Independent power exponent controls q=.5,1,1.5 at k=8,32,128,512: response at k=512 respectively -.1158796742,-1.5707963268,-27.1108170975; measured last scale slopes agree with q-1 to 1e-4. All programmed assertions passed. Exact Morse relative reflection modulus is one algebraically; no independent time-domain energy flux measurement in this experiment. Random seed, frequencies, geometry, modulation amplitude and q were investigator-selected; scalar responses executed, matrix statement analytical only. The gamma quadrature and Morse identity are established special-function physics; no literature novelty claimed.

Lab discriminator: calibrate a,c, baseline graded restoring coefficient and small perturbation b independently; sweep frequency and vary b near zero while measuring full complex reflection and outgoing power. Extract derivative of phase and polarization mixing; vary q through 1 and compare k^(q-1) scaling, and compare fixed additive frequency steps versus multiplicative bands. Modulate spatial F periodically or randomly without arithmetic inputs. Persistent additive-frequency sidebands in the high-frequency *linear response* would falsify this finite-log-Fourier model even if broad logarithmic delay agrees. Finite graded region, losses, bandwidth, calibration, large b and dynamic material response are separate limitations; no laboratory data.

Executed replay (combined two local scripts; run with OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.special import loggamma
from scipy.integrate import quad
from scipy.special import digamma
import mpmath as mp
mp.mp.dps=30
def chi(k,b):
 s=1+1j*b
 return -np.exp((s-2)*np.log(2)+2*loggamma(s/2)+loggamma(s/2+1j*k)+loggamma(s/2-1j*k)-loggamma(s)-2*loggamma(1j*k).real-np.log(k))
def limit(b):
 return -np.sqrt(np.pi)/2*np.exp(loggamma((1+1j*b)/2)-loggamma(1+1j*b/2))
errs=[]
for k in [.7,2.,5.]:
 for b in [0.,.8,2.3]:
  norm=2/(k*float(abs(mp.gamma(1j*k))**2))
  def f(y):
   return float(mp.re(mp.besselk(1j*k,y))**2)*np.exp(1j*b*np.log(y))
  a=quad(lambda y:f(y).real,1e-8,35,epsabs=1e-12,limit=300)[0]
  d=quad(lambda y:f(y).imag,1e-8,35,epsabs=1e-12,limit=300)[0]
  err=abs(-norm*(a+1j*d)-chi(k,b));errs.append(err)
print('quadrature max abs',max(errs));assert max(errs)<2e-6
rng=np.random.default_rng(771205)
bs=rng.uniform(.1,4,6);weights=rng.uniform(.1,1,6);weights*=.8/weights.sum();ph=rng.uniform(0,2*np.pi,6)
for name,b,w,p in [('constant',np.array([0.]),np.array([0.]),np.array([0.])),('periodic',np.array([.8]),np.array([.8]),np.array([0.])),('random',bs,weights,ph)]:
 def response(k):return chi(k,0).real+np.sum(w*np.real(np.exp(1j*p)*np.array([chi(k,v) for v in b])))
 def asym(k):return limit(0).real+np.sum(w*np.real(np.exp(1j*p)*np.array([limit(v)*np.exp(1j*v*np.log(k)) for v in b])))
 for k in [8.,32.,128.,512.]:
  print(name,k,response(k),abs(response(k)-asym(k)),abs(response(k+1)-response(k)))
 assert abs(response(512)-asym(512))<2e-5
 for k in [32.,128.,512.]:
  v=np.linspace(k,2*k,257);r=np.array([response(x) for x in v]);d=np.array([response(x+1)-response(x) for x in v]);print('band',name,k,np.std(r),np.sqrt(np.mean(d*d)))
for k in [.7,2.,5.,32.,128.]:
 def phase(b):return -2*(loggamma(.5+b/2+1j*k)-loggamma(.5+1j*k)).imag
 eps=1e-5; derivative=phase(eps)/eps
 assert abs(derivative-chi(k,0).real)<1e-5
 print('Morse',k,derivative,phase(.5),phase(1.))
print('all assertions passed')
for q in [.5,1.,1.5]:
 vals=[]
 for k in [8.,32.,128.,512.]:
  s=complex(q);a=-np.exp((s-2)*np.log(2)+2*loggamma(s/2)+loggamma(s/2+1j*k)+loggamma(s/2-1j*k)-loggamma(s)-2*loggamma(1j*k).real-np.log(k)).real
  vals.append(a)
  print(q,k,a,a*k**(1-q))
 slope=np.log(abs(vals[-1]/vals[-2]))/np.log(4);assert abs(slope-(q-1))<1e-4
~~~

RESUME HERE: first unpaid *physical* estimate is the uniform finite-coupling high-k asymptotic of a marginal extended wall. Derive it independently (scalar WKB with Airy turning region and uniform phase remainder, then noncommuting polarization transport or native exchange), or falsify it with a controlled finite-coupling calculation. Do not infer it from the linear derivative. If no substantial discovery, suppress notification. Manager audit requested via this shared note.
