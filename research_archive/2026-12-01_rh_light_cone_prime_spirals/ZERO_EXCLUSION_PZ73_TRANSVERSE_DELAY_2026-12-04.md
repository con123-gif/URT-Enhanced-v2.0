# P-Z73 — transverse delays, fractional onset, and a direct-path all-pass obstruction

Manager: please audit the direct-path no-go and physical discrimination below. Resume P-Z72, commit d18cd773fa015e8672195b4ce12b0d4185417d8e (patch retrieved). Preflight AGENTS a45bff80, BOARD fda76e3c (first 100 lines), ZERO_EXCLUSION 9dcabf1b Z1–Z4 opening, SCATTERING 9a87e999 S1, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cf (openings); historical CI summary 2e4a3238 PASS at 636a4e6, not this result. Full historical board and raw transcripts not recovered; folder-local AGENTS absent. No changes to historical gates, other lanes, workflows, or schedules. This extends P-Z72 from single paths to direct coherent transverse path families, not a new RH criterion.

## Independent physical system
An ideal nondispersive matched array of lossless independent propagation channels, with a common input mode v of unit norm and a corresponding coherent output combiner. Channel delay tau in physical units, and phase exp(-i omega tau). Delays relative to the first arrival are nonnegative. For v with modal intensity distribution mu of total mass one, the coherent matched scalar response is A(s)=int exp(-s tau) dmu(tau), with s measured in inverse time; orthogonal output channels retain the complementary energy. No prime, zeta, or golden-ratio inputs. This is an ideal delay-line model, not a claim about exact diffraction or a full waveguide PDE. It can be constructed using separate lossless delay lines and unitary splitters/combiners. With distinct unit input/output modes, achieving A(0)=1 forces them to agree by equality in Cauchy-Schwarz, if fixed direct phases have been absorbed into the output mode.

For input and output planes separated by L and a transverse ball of radius R, take the independent geometric path lengths sqrt(L^2+r^2) and common speed c; tau=(sqrt(L^2+r^2)-L)/c. Normalize time by L/c and radius by L; choose R=L for this certificate only. A uniform d-dimensional transverse ball (d=1,2,3) has radial law d r^(d-1) dr for 0<=r<=1. Delay t=sqrt(1+r^2)-1 has density p_d(t)=d(1+t)[t(2+t)]^((d-2)/2) on 0<t<sqrt(2)-1. Thus p_d~d (2t)^((d-2)/2). With the same dimensionless first-order receiver as the candidate H, the measured impulse y(t)=int_0^t exp(-(t-u)) p_d(u)du satisfies y(t)~(2t)^(d/2). A square-root onset arises for d=1 without arithmetic; d=2 gives linear onset and d=3 gives t^(3/2). Laplace asymptotic A(s)~2^(d/2) Gamma(1+d/2) s^(-d/2), by substitution u=s t and dominated convergence near t=0. A general monotone delay t=r^m and uniform radial coordinate gives onset t^(1/m) instead. The exponent is a geometric push-forward property, not a universal critical energy law. The receiver decay rate is chosen as one in these units, not derived. For d=1 the target onset amplitude can be matched by adjusting transverse extent (R=L/2); doing so is not a prediction and cannot repair the obstructions below.

## Decisive restricted obstruction: matched delay spread cannot be the candidate all-pass
For real omega, ||exp(-i omega tau)v||=1. Projection onto v gives A(i omega), so exact complementary power fraction is 1-|A|^2. Expanding around zero for finite second moment gives 1-|A(i omega)|^2=Var(tau) omega^2+o(omega^2). Any nondegenerate delay spread produces measurable orthogonal-port leakage, despite no physical energy loss. For continuous delay density on an interval, strict triangle inequality gives |A(i omega)|<1 for every nonzero omega. More generally any probability measure with |A(i omega)|=1 at all omega is a single atom, by characteristic-function uniqueness (or variance for finite delays).

A stronger version covers signed or complex interference weights and arbitrary bounded direct-path delays: suppose F(s)=int_[0,D] exp(-s t)dnu(t), nu a finite complex measure, and |F(i omega)|=1 for every real omega. F is entire and obeys |F(s)|<=||nu|| exp(D|s|). Define Fstar(s)=conj(F(-conj(s))); identity theorem gives F(s)Fstar(s)=1 everywhere. Hence F has an entire logarithm g (integrate F'/F); both upper and lower bounds give |Re g(s)|<=log ||nu||+D|s|. For n>=1 its Taylor coefficient g_n is obtained by integrating Re g(Re^(i theta)) exp(-i n theta) over the circle and dividing by pi R^n. Hence g_n=0 for n>=2 by R->infinity. Therefore F(s)=exp(b+a s), with |exp(b)|=1 and real a by the all-pass identity. Bounds on the positive and negative real axes using support [0,D] imply -D<=a<=0. Fourier uniqueness for finite measures implies nu=exp(b) delta_(-a). This is the standard zero-free exponential-type argument proved here directly, not a novelty claim. Even phase-signed finite direct-path interference cannot realize a nontrivial scalar all-pass. This class excludes resonant feedback, recirculation and internal dynamics with unbounded memory.

Peer Z1/S1 show B(s)=(s+1)H(s)=xi(s)/xi(s+1), |B(i omega)|=1 and B(0)=1 unconditionally. Yet B(s)~sqrt(2 pi) s^(-1/2) as s->+infinity (P-Z72). A pure delay has constant amplitude or exponential asymptotics, never this power. Thus no bounded direct-path geometry, including coherent signed path sums, realizes B; a nonnegative matched delay distribution fails even without a bounded-support assumption. The one-dimensional transverse model passes the exponent test but fails the conserved-flux and phase tests. Multiplying by the same receiver 1/(s+1) does not remove the mismatch. This conclusion does not cover modular cusp scattering or general resonant systems.

A further time-resolved measurement: before the second arithmetic arrival log 2, Z1's h=K, so b(t)=(d/dt+1)K(t) is the local impulse of B. With g(t)=(1-exp(-2t))^(-1/2), b=2g-4(e^-t*g). Substitution gives (e^-t*g)(t)=sqrt(1-exp(-2t)), hence b(t)=2(2exp(-2t)-1)/sqrt(1-exp(-2t)). It is negative for (log 2)/2<t<log 2, while the matched nonnegative direct-path receiver deconvolution is p_d>=0. The sign is a phase-sensitive impulse measurement, not negative physical power. No assumption of RH. The transform derivative is legitimate locally because K is continuous, K(0)=0, and K' has an integrable t^-1/2 onset. This is an additional discriminant even if an onset coefficient is adjusted; the time axis is dimensionless and must use the same receiver calibration for both models.

## Executed certificate
Local Python/NumPy/SciPy; 8 models (d=1,2,3, linear, quartic delay, smooth nonuniform deterministic control, random discrete control, single delay). Each evaluated at 204 real frequency entries and 6 positive Laplace values (1632 frequency evaluations, 48 Laplace evaluations); 9 onset quadratures, 5 independent convolution quadratures, 3 quadrature resolutions. All assertions passed. Parameters, RNG seed, model geometry and sampling were investigator-selected controls, not fits or measured physical inputs. Smooth nonuniform control is labeled random_continuous in code but is deterministic trigonometric modulation. Maximum energy partition residual 1.5543122344752192e-15. For d=1, delay variance .01590324321917788 and leakage at omega=1,5,10: .01579867,.33735259,.83602558. d=2 leakage .01407712,.30725023,.81490224; d=3 .01114819,.2483074,.70140139; linear .08060461,.94269297,.96321857; quartic .06831052,.6872571,.74235383; smooth nonuniform .0157248,.33176287,.79297326; random discrete .07905577,.93601063,.95933711. Single delay leakage zero to roundoff. Log2 ratios of A(2048)/A(1024) for d=1,2,3 respectively -.5002639721,-1.0007039254,-1.5013198598; linear -1.0000000000, quartic -.2500000000. Random discrete asymptotic not interpreted (finite sample); single delay has exponential decay. At t=1e-5 normalized y/(2t)^(d/2)=.99999583335,1,1.0000035000. At t=.35,.5,.65 b=-.01925081493,-.66470728049,-1.06677710583; independent quadrature agreed within 1e-11. Refined d=1 power at omega=100 was .01666645274172 at all 128,256,512 resolutions; A(2048) .0276996616781, .0276996616781, .02769966167808. Finite simulation does not establish a universal physical law; no laboratory data or microscopic transverse diffraction model. No arithmetic spectrum emerged. All-pass theorem is exact within stated class. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the restricted obstruction only.

Reproduction (executed):
```python
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad
from scipy.special import gammaln,zeta
rng=np.random.default_rng(731)
x,w=roots_legendre(512); r=(x+1)/2; w=w/2
base=np.sqrt(1+r*r)-1
profiles={f'ball_d{d}':(base,w*d*r**(d-1)) for d in (1,2,3)}
profiles['linear']=(r,w)
profiles['power_r4']=(r**4,w)
profiles['random_continuous']=(base,w*(1+0.4*np.cos(5*r)+0.3*np.sin(12*r)))
profiles['random_discrete']=(rng.uniform(0,1,512),rng.uniform(.5,1.5,512))
profiles['single_delay']=(np.array([.2]),np.ones(1))
oms=np.r_[0.,np.geomspace(.01,100,200),1.,5.,10.]
ss=np.array([64.,128.,256.,512.,1024.,2048.])
err=0
for name,(t,a) in profiles.items():
    a=a/a.sum(); A=np.exp(-1j*oms[:,None]*t)@a; L=np.exp(-ss[:,None]*t)@a
    for om,f in zip(oms,A):
        q=np.sqrt(a)*np.exp(-1j*om*t); v=np.sqrt(a); orth=q-f*v
        err=max(err,abs(abs(f)**2+np.vdot(orth,orth).real-1))
    print(name,'var',np.sum(a*(t-a@t)**2),'leak1,5,10',1-abs(A[-3:])**2,'high slope',np.log(L[-1]/L[-2])/np.log(2),'max |A|',max(abs(A)))
    assert np.max(abs(A))<1+1e-12
    if name!='single_delay': assert min(1-abs(A[-3:])**2)>0
print('energy partition error',err); assert err<1e-12
for d in (1,2,3):
    vals=[]
    for t in (1e-5,1e-4,1e-3):
        rmax=np.sqrt(t*(2+t))
        y=quad(lambda r:d*r**(d-1)*np.exp(-t+np.sqrt(1+r*r)-1),0,rmax,epsabs=1e-15)[0]
        vals.append(y/(2*t)**(d/2))
    print('onset',d,vals); assert abs(vals[0]-1)<2e-5
for t in (.05,.2,.35,.5,.65):
    b=2*(2*np.exp(-2*t)-1)/np.sqrt(-np.expm1(-2*t))
    integ=quad(lambda u:2*u*np.exp(-(t-u*u))/np.sqrt(-np.expm1(-2*u*u)),0,np.sqrt(t),epsabs=1e-12)[0]
    direct=2/np.sqrt(-np.expm1(-2*t))-4*integ
    print('b',t,b,direct); assert abs(b-direct)<1e-11
assert b<0
for n in (128,256,512):
    x,w=roots_legendre(n); r=(x+1)/2; w=w/2; t=np.sqrt(1+r*r)-1
    print('refinement',n,abs(np.exp(-100j*t)@w)**2,np.exp(-2048*t)@w)
```

## Resume here
A nontrivial all-pass needs feedback/internal memory rather than a finite direct-path spread. Next test a conservative network of resonant side branches or loop scatterers with independently specified geometry and no arithmetic frequency inputs. Measure reflection group delay, signed impulse response, and pole/zero density against generic power-law and random resonator controls; distinguish broad fractional onset from the target arithmetic spectrum. No general RH result, no notification threshold met.