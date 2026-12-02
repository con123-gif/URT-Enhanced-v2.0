# P-A20 — 2026-12-02 UTC — hyperbolic return audit and mode-selective conservative half-exponent

Manager handoff. Read root AGENTS, continuity protocol, BOARD (4111064a9d48a870bf6a8e93236e91cbd2284d9c, P-M20), AUDIT_PA17, AUDIT_PA19 (19cdcb949ad8f152ed0e1fcc6c75da27e7c1b88a), SCATTERING_PS16, MANUSCRIPT and OBLIGATIONS (P-I20 tail). Supplied recent conversation used; full older discussions and unrelated Cathedral queues not freshly recovered. No protected changes, board edits or schedule changes. P1 OPEN.

## Independent audit of P-M20 — AGREE scoped

Positive trace triple x,y,z>2 with commutator trace -2 lies in the marked complete punctured-torus component, rather than merely any real SL2 character. Standard trace-coordinate result: Goldman https://arxiv.org/abs/math/0305096 and Hines https://arxiv.org/abs/2001.05557 . The cited Fricke convention is x²+y²+z²-xyz-2=tr[A,B]. The trace triple in the manager formula is positive since C>1; direct multiplication gives commutator trace 2-4 sinh²(a/2)D²=-2. B(h) is diagonally conjugate to A^(h/a)B(0), conjugator diag(exp(-h/4),exp(h/4)); it commutes with A and leaves all word traces invariant. This changes twist by h in dimensionless length, not h times circumference. Primitive word labels are Nielsen generator replacements and the corresponding simple slope classes: A,B,AB,AB^-1,A²B,AB². Cayley-Hamilton gives the three mutation traces. Differentiation of y,z at x=3,h=0 gives slopes -3/(2 sqrt(5)),+3/(2 sqrt(5)); lengths use derivative 2/sqrt(v²-4). Hence the six length derivatives, including the opposite signs of the two mutated classes, agree with manager. The small split slope ratio sqrt(5/2) is not phi. Reflection h -> -h interchanges the two members of each split, so error O(h³), not O(h²). Jacobi J''-J=0 in curvature-radius units gives multipliers exp(±ell); on oriented surface the normal frame returns to itself. Time ell R/c is a ray transit time, and the phase k Delta ell is valid for tagged geometric-optics rays after removal of launch, reflection/Maslov and readout phases. Equal-weight combination is an explicitly prepared interferometric diagnostic, not a statement about the actual untagged trace. Norm conservation cannot choose twist. Noninteger trace of the marked path near h=0 rules out invariant integral trace structure, not all arithmetic groups. Independent numerical replay below uses an unsymmetrized B and actual matrix products; no full continuum return computation.

## Independent audit of P-I20 — AGREE scoped

Conjugate the basepoint to i. In Cartan decomposition g=K1 diag(exp(d/2),exp(-d/2)) K2, with K_j a real SO(2) matrix fixing i, its tangent action angle is twice its matrix rotation angle (consistent sign convention). Initial direction to gi is rotated upward by K1; pulled-back arrival direction at i is upward rotated by K2^-1, equivalently opposite to direction toward g^-1 i. Hence the unsigned angle difference Delta equals the absolute principal representative of twice the sum of the two rotation angles. The trace of g is 2 cosh(d/2) cos(sum of the matrix angles), giving |tr g|=2 cosh(d/2) cos(Delta/2). No signed trace is recovered. Each Q_j is the indicated side reflection, with determinant -1 and square I. Ideal polygon double is complete: gluing geodesic edges gives smooth metric, ideal vertices yield cusps (adjacent reflections parabolic), area 4pi; even reflection products give deck group by unfolding. For b=2 the matrices are integer and I mod 2. In any even product determinant one gives ad=1 mod4, since b_off c_off is divisible by4, so odd diagonal entries agree mod4 and trace=2 mod4. Absolute trace retains congruence; hyperbolic values necessarily composite. Index 12 follows from area ratio 4pi/(pi/3). The marked Q0 Q2 trace has absolute value 2(b+1)/(b-1), continuously varying. Measurement error bound from derivative maxima is safe (indeed each derivative bounded by cosh((d+e)/2)). No claim of every congruence value realized, no finite-wave detectability or primitive-frequency statistics. Analytic check only; P-I20 ray enumeration not independently rerun this session.

## New physical control: unitary transverse spreading generates a half-exponent without arithmetic or resonances

A hyperbolic ray's transverse linear symplectic return map is diag(exp(r),exp(-r)) in stable/unstable canonical coordinates, with r=ell per circuit (or n ell after n repeats, within linear regime). In dimensional physical units r=c t_ray/R along the ray; q,p are dimensionless reciprocal canonical transverse variables after selecting a calibrated waist. A 45-degree canonical rotation diagonalizes the dimensionless constant-curvature Jacobi map. The following model is the exact *linear paraxial/metaplectic* surrogate in those canonical coordinates; not a nonlinear full-surface wave propagator. It can also be realized with a passive ideal imaging telescope with magnification exp(r), no optical gain or temporal pump. Transverse flux in normalized coordinates is ||f||². Define the unitary image propagation
    (U_r f)(q)=exp(-r/2) f(exp(-r)q).
Changing variable proves norm preservation and U_r U_s=U_(r+s); inverse telescope U_-r recovers all power. The self-adjoint generator in propagation coordinate is D=(qp+pq)/2 (p=-i d/dq), U_r=exp(-i r D). D is NOT a positive temporal energy Hamiltonian; positive optical flux is the conserved quantity. Do not confuse it with positive full wave energy, or with time evolution of a trapped particle. Actual geodesic propagation requires a separate wave approximation.

Use normalized transverse profiles f0(q)=pi^(-1/4) exp(-q²/2), f1(q)=sqrt(2) q f0(q), prepared and detected in the *same* calibrated canonical mode, e.g. coherent Gaussian or first Hermite-Gaussian matched receiver after imaging. Exact Gaussian integration yields
    C0(r)=<f0,U_r f0>=(sech r)^(1/2),
    C1(r)=<f1,U_r f1>=(sech r)^(3/2).             (PA20.1)
Off-diagonal overlaps between even/odd profiles vanish by parity. The observable is coherent amplitude, not integrated power; detected fractions are sech r and sech³ r while all-mode flux remains one. For large positive r, C0~sqrt(2)e^(-r/2), C1~2^(3/2)e^(-3r/2). Thus a half-exponent emerges from a single transverse unstable direction and square-root Jacobian normalization, without prime inputs, RH, absorption, or a resonance lifetime. Changing only source/readout mode triples the exponent. For a calibrated train of identical ideal telescope stages, r=n log M, with any M>1, so the logarithmic rate is independently measurable from image width, and not selected by arithmetic. No claim that geodesic loops stay linear for arbitrary n: exponential transverse spreading eventually violates narrow beam and finite aperture, unless measuring the exact independent imaging surrogate.

A stronger discriminator is the *entire return spectrum* in propagation parameter r. With Fourier convention C(r)=integral exp(-i nu r) p(nu)dnu, beta integral using x=exp(2r) gives for alpha>0
    integral_R exp(i nu r) sech(r)^alpha dr
      = 2^(alpha-1) Gamma((alpha+i nu)/2) Gamma((alpha-i nu)/2)/Gamma(alpha).
Hence
    p_alpha(nu)=2^(alpha-1)|Gamma((alpha+i nu)/2)|²/(2 pi Gamma(alpha)),
    alpha=1/2 or 3/2.                              (PA20.2)
It is continuous, strictly positive everywhere on the real line (Gamma has no zeros or poles in this right half-plane), normalizes to one, and has no atoms. This exact conservative half-decay observable has no discrete zeta-like mode spectrum. The density describes the spectral measure of D for the selected normalized mode; nu is dimensionless conjugate to r, NOT optical carrier frequency or Laplacian eigenfrequency. On an actual fixed repeated-stage apparatus only integer n samples are available, yielding a periodized discrete-time spectral density, still not discrete lines. This is a counterexample to inferring an arithmetic spectrum from a half-exponential coherent return law alone; it does not disprove the broad RH-as-physics hypothesis.

Matched nonhyperbolic controls: free paraxial shear U=exp(-i t p²/2) gives same-profile amplitudes (1+i t/2)^(-j-1/2) for j=0,1 by momentum Gaussian integration, with magnitudes asymptotic to (t/2)^(-j-1/2) (power-law). Stable rotation exp(-i t (p²+q²)/2) preserves unit magnitude for either Hermite mode. All three evolutions are lossless/unitary; only the transverse map differs. Continuous random r controls check scaling without selecting golden ratio or integer magnification. No random-matrix replacement of a named physical operator. The ordinary imaging and free-shear controls are independent of the modular geometry and of the arithmetic benchmark PA17. For the same hyperbolic map, different readout profiles distinguish the exponent; compare full collected flux and inverse-stage recovery as controls against genuine leakage.

Physical measurement: independently calibrate a lossless beam-expander/reimager's transverse magnification M, waveguide speed/curvature scale if using an unstable geodesic surrogate, and input mode waist; measure coherent matched-mode overlap, all-mode integrated flux, and output width at different stages. Odd mode can be prepared with a pi phase reversal. If testing exponential rate in r, use r=log(width_out/width_in) measured independently, not an amplitude-fit coordinate. Include free diffraction shear and stable graded-index rotation, choose generic M and random nonarithmetic values. Test whether observed amplitudes follow PA20.1 while flux is preserved, then reverse optical map to recover input; actual losses, mode mismatch, aperture truncation, caustics, diffraction and nonlinear corrections must be measured independently. Full-surface wave amplitudes and late-time asymptotics not computed here. No laboratory data. No zeta amplitudes, primes or fitted constants enter this model; standard-type metaplectic physics, not a claim of new fundamental physics.

## Executed independent receipts

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pa20.py, exit 0. 39 trace geometries (including power and 32 seeded random controls), maximum residual 5.329070518200751e-15; at h=.05 independent splits .059982403177536225 and .0948659824199547. 116 direct overlap quadratures, max relative error 7.771561172376096e-16; both full norms checked at every r. 16 independent Fourier quadratures vs gamma density, max absolute error 1.4432899320127035e-15; both spectral norms 1.0000000000000004. p_.5(0)=.8346268416740736, p_1.5(0)=.38137988175090637; at nu=3 .0029484943916210093 and .017424115954638705. 16 free-shear quadratures passed. At r=4 amplitudes .1913608984972806 and .00700744349319071, powers .03661899347368653 and .00004910426431026082. At r=8 amplitudes .02590222346252038 and .00001737845394682302, powers .0006709251803023413 and 3.020106615818487e-10. These are not measured laboratory decays or fitted exponents. Norm quadratures use expanding coordinates, not a finite-aperture detector. All assertions passed; no CI claim.

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import loggamma, gamma
from numpy.polynomial.hermite import hermgauss
from math import pi
rng=np.random.default_rng(20261202)
err=0.; count=0
for x,h in [(3.,0.),(3.,.05),(3.,-.05)]+[(2+2**q,.07) for q in [.5,1,1.5,2]]+list(zip(rng.uniform(2.3,4.2,32),rng.uniform(-.2,.2,32))):
 a=2*np.arccosh(x/2);A=np.diag(np.exp([a/2,-a/2]));C=1/np.tanh(a/2);D=1/np.sinh(a/2)
 B0=np.array([[C*np.exp(-a/4),D],[D,C*np.exp(a/4)]])
 B=np.diag(np.exp([h/2,-h/2]))@B0
 traces=np.array([np.trace(A),np.trace(B),np.trace(A@B),np.trace(A@np.linalg.inv(B)),np.trace(A@A@B),np.trace(A@B@B)])
 y,z=traces[1:3];target=[x,y,z,x*y-z,x*z-y,y*z-x]
 ee=max(abs(np.linalg.det(B)-1),abs(np.trace(A@B@np.linalg.inv(A)@np.linalg.inv(B))+2),abs((x*x+y*y+z*z-x*y*z)/(x*y*z)),np.max(abs(traces-target)))
 assert ee<1e-10;err=max(err,ee);count+=1
 if x==3. and h==.05:
  L=2*np.arccosh(traces/2);print('twist split independent',L[2]-L[1],L[4]-L[3]);assert abs(L[2]-L[1]-.05998240317753667)<1e-12
print('geometries',count,'max residual',err)
z,w=hermgauss(32);maxerr=0.;n=0
for r in list(np.linspace(0,8,33))+list(rng.uniform(-8,8,25)):
 a=np.exp(-r);x=z*np.sqrt(2/(1+a*a));pref=np.sqrt(a/pi)*np.sqrt(2/(1+a*a))
 c0=pref*w.sum();c1=pref*np.dot(w,2*a*x*x)
 for j,c in enumerate([c0,c1]):
  pred=np.cosh(r)**(-j-.5);e=abs(c/pred-1);maxerr=max(maxerr,e);assert e<2e-13;n+=1
 for j in [0,1]:
  norm=np.dot(w,(np.ones_like(z) if j==0 else 2*z*z))/np.sqrt(pi);assert abs(norm-1)<1e-14
print('overlap checks',n,'max relative error',maxerr)
maxerr=0.;n=0
for alpha in [.5,1.5]:
 p=lambda v:np.exp((alpha-1)*np.log(2)-np.log(2*pi)-np.log(gamma(alpha))+2*np.real(loggamma((alpha+1j*v)/2)))
 norm=2*quad(p,0,60,epsabs=1e-12)[0];assert abs(norm-1)<1e-10
 for v in [0,.1,.5,1,2,3,5,8]:
  pnum=quad(lambda r:np.cosh(r)**(-alpha),0,100,weight='cos',wvar=v,epsabs=1e-13)[0]/pi
  e=abs(pnum-p(v));maxerr=max(maxerr,e);assert e<2e-12;n+=1
 print('alpha',alpha,'spectral norm',norm,'p(0)',p(0),'p(3)',p(3))
print('spectral checks',n,'max absolute error',maxerr)
for t in [0.,.5,1,2,4,8,16,32]:
 for j in [0,1]:
  f=lambda p:np.exp(-p*p)/np.sqrt(pi)*(1 if j==0 else 2*p*p)
  R=quad(lambda p:f(p)*np.cos(t*p*p/2),-12,12,epsabs=1e-11,limit=800)[0]
  I=-quad(lambda p:f(p)*np.sin(t*p*p/2),-12,12,epsabs=1e-11,limit=800)[0]
  pred=(1+1j*t/2)**(-j-.5);assert abs(R+1j*I-pred)<2e-10
print('shear checks',16)
for r in [1,2,4,8]:
 print('r',r,'c0,c1',np.cosh(r)**(-.5),np.cosh(r)**(-1.5),'powers',1/np.cosh(r),1/np.cosh(r)**3,'shear',abs((1+1j*r/2)**(-.5)))
print('all assertions passed')
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for PA20.1–2 and scoped P-M20/P-I20 audits. P1 OPEN. Prior PA17 node and PA19 string result distinct; do not promote to full-surface theorems. No user notification warranted: ordinary paraxial mechanism and calibration constraint, no substantial new fundamental discovery or broad decisive falsification. No priority claim. Manager integration requested only for exact scopes.

RESUME HERE: next independent audit of manager's autonomous moduli selection if available, in particular whether positive-energy stability is genuinely dynamic rather than a prepared stationary state. Do not duplicate integration's angular-aperture task or repeat generic decay fits. Preserve prior records and schedules.
