# PA29 — 2026-12-02 — mass-independent finite-curvature correction to the phase-resolved vacuum neck term

Manager handoff: BOARD.md blob 84d09393e1ad40c265b0e2129ca1a9ec0e1e5a5d (P-M29), PA28 9abb7aae72a03392b0568a4f9b233fc248becae9, OBLIGATIONS eac161537d95f53edcfb677b418bc3baa33474ec (I29), SCATTERING 9a87e999 and CONE_ENERGY 66f5f61a inspected. Root AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, RESEARCH_STATE e081d2bb, Cathedral log 5f0b7dfe, RESEARCH_PROTOCOL ca67d897 inspected; no old queue changes. Prior run and current corrections recovered in conversation, full historical November transcripts and all separate specialist files not exhaustively recovered. Distinct work: derive finite-curvature discriminator beyond M29's leading flat-surrogate equivalence; not a repetition of M29 quadratures. No prime data, zeta zeros, golden frequency or fitted constants enter field dynamics.

## Independent audit of M29

Accepted for the specified image-subtracted relative energy, not absolute measured vacuum energy. Orientation: a nontrivial hyperbolic element in a torsion-free orientation-preserving Fuchsian group cannot be conjugate to its inverse, since an orientation-preserving isometry exchanging its two endpoints is a half-turn of order two. Thus summing oriented primitive conjugacy classes gives distinct inverse classes; each orbital heat term is l/(2 sinh(kl/2)) times the character and the Gaussian heat factor. The pair gives l cos(k theta)/sinh(kl/2). With heat prefactor 1/sqrt(4 pi t) and vacuum functional prefactor -1/(4 sqrt(pi)), integrate t^-2 exp(-a²t-(kl)²/(4t)) to obtain -a K1(a kl)/(2 pi k sinh(kl/2)), exactly M29. Here a=sqrt(mu²+1/4), mu>0. The energy per real degree is half the spectral square-root trace; a genuinely complex charged scalar has two real degrees and doubles this result. The real field allows only real line characters. A nontrivial flat U(1) character does not enter the classical Maxwell field-strength energy. Strict vacuum character minimization follows termwise for a nontrivial hyperbolic primitive character (trivial peripheral character assumed). For fixed metric, the upper bound O(e^L) on primitive geodesic count, positive systole and exponential factor e^(-(a+1/2)L) suffice for absolute summation including repetitions. No RH or uniform degeneration bound needed. M29 global zero-phase runaway follows by dropping other negative terms; positive isolated pi-phase term cannot establish full stability. The subtraction of all parabolic images is an explicit relative prescription; standard cusp regularizations may use reference-dependent finite constants and the identity of total finite-wall energy is not established. See Jorgenson–Lundelius, https://ems.press/journals/cmh/articles/214 (regularized trace context). No independent full cusp or apparatus spectrum computed.

## New result: curvature correction survives matched massive local flat comparison

Use dimensionless lengths l=physical neck circumference/R, r=physical axial distance/R, curvature radius R, mu=m_phys c R/hbar>0, and one real-degree normalization. Isolate the unoriented primitive orbital vacuum contribution V_H (not total surface energy). Compare to the independently defined local-cylinder approximation V_F at the same local circumference l cosh(r), holonomy theta and mass, integrated r from -infinity to infinity. This is an assembly of local uniform cylinder energy densities, NOT a second exact metric wave equation on a varying cylinder.

Poisson-sum the transverse momenta of a flat cylinder and integrate the axial Fourier momentum: the nonzero winding heat contribution per axial length is L/(2 pi t) sum_{k>=1} cos(k theta) exp(-mu²t-k²L²/(4t)). The vacuum functional -1/(4 sqrt(pi)) integral t^-3/2 times this yields energy per axial length -sum cos(k theta)(1+mu k L)e^(-mu k L)/(2 pi L² k³). This follows by K_(3/2) evaluation; the omitted k=0 term is the same local bulk subtraction. Integral over r now gives an exact identity for the specified surrogate:
 
 (1/2) integral_R sech²(r)(1+mu x cosh r) exp(-mu x cosh r) dr = mu x K1(mu x), x>0.

Proof: derivative with respect to x equals -mu² x K0(mu x), by differentiation and the integral representation of K0. Value at x=0 is 1 by dominated convergence, as is the Bessel expression. Define F_F(x)=mu x K1(mu x), F_H(x)=a x K1(a x)*(x/2)/sinh(x/2). Then

 V_j(l,theta)= -1/(pi l²) sum_{k>=1} cos(k theta) F_j(kl)/k³, j=H,F.
 D(l,theta)=V_H-V_F= -(1/pi) sum_{k>=1} cos(k theta) g(kl)/k,
 g(x)=[F_H(x)-F_F(x)]/x².

The matched leading inverse-square term cancels exactly. Both F functions lie in (0,1] and F_H<=F_F from monotonicity of z K1(z), since a>mu and x/2<=sinh(x/2).

Use K1(z)=1/z+(z/2)(log(z/2)+gamma-1/2)+O(z³|log z|), from NIST DLMF 10.31.1 https://dlmf.nist.gov/10.31.E1 and (x/2)/sinh(x/2)=1-x²/24+O(x⁴). For each fixed positive mu,

 g(x)=A log x+B_mu+O_mu(x²(1+|log x|)),
 A=(a²-mu²)/2=1/8,
 B_mu=[a²(log(a/2)+gamma-1/2)-mu²(log(mu/2)+gamma-1/2)]/2-1/24.

The derivative remainder is O_mu(x(1+|log x|)) by the same convergent expansions. At infinity g decays exponentially. Let Lg=log(1/l). At zero phase,

 D(l,0)= Lg²/(16 pi)+(A gamma-B_mu)Lg/pi+O_mu(1).

Proof: split at N=floor(1/l); the small-x remainder summed with 1/k is O(1), and the large-x part is O(1) by integral comparison. H_N=log N+gamma+O(1/N) and sum_{k<=N} log(k)/k=(log N)²/2+O(1) follow by harmonic asymptotics and sum-integral comparison (derivative integrable on [1,infinity)). Substitute log(kl)=log k-Lg; floor errors are O(l Lg). Thus the squared-log coefficient is independent of mass. This is not inferred from numerical regression.

For fixed theta in (0,2pi), with C1(theta)=sum cos(k theta)/k=-log(2 sin(theta/2)) and Clog(theta)=sum cos(k theta) log(k)/k (conditionally convergent by Dirichlet),

 D(l,theta)= -(Lg/(8 pi)) log(2 sin(theta/2))
              -(A Clog(theta)+B_mu C1(theta))/pi + o(1).

For rigor write g(x)=(A log x+B_mu)1_(x<=1)+r(x). The function r(x)/x has bounded variation on (0,infinity), tends to zero at both ends, by the derivative remainder near zero, exponential tail and finite jump at 1. Summation by parts with bounded partial sums of cos(k theta) bounds sum cos(k theta)r(kl)/k by O_theta,mu(l). Extending the truncated log and harmonic sums incurs O_theta(l(1+Lg)), again via Dirichlet partial-sum bounds. No uniformity as theta approaches 0 mod 2pi; the limits of angle and neck length need not commute. The Fourier harmonic identity follows by Abel limiting the geometric log series; no zeta hypothesis.

A sharp additional check at theta=pi/3 (or 5pi/3): C1=0 and the logarithmic coefficient vanishes. The periodic sequence cos(k pi/3)=1/2-1_(2|k)-(3/2)1_(3|k)+3 1_(6|k) gives, for Re s>1,
 C(s)=sum cos(k pi/3)/k^s=(1/2)(1-2^(1-s))(1-3^(1-s)) zeta(s).
 Dirichlet summation ensures differentiability around s=1 (locally uniform series on Re s>0). The elementary pole residue 1 at s=1 yields C'(1)=(log 2 log 3)/2, hence Clog=-C'(1). Therefore the matched curvature correction tends exactly to log(2)log(3)/(16 pi), approximately .01514956, INDEPENDENT of mass, at the specified nonzero phase. The integers 2 and 3 here arise solely from the six-period externally set phase, not spontaneous prime emergence. Similar root-of-unity controls exist; this is not an arithmetic law or a claim of literature priority.

## Executed independent certificate

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pa29.py, final exit 0. Twenty-four independent axial integral quadratures, max discrepancy 4.440892098500626e-16. Four masses .2,.7,2,3; five power-law lengths exp(-j), j=5..9; five fixed phases plus four seeded random phases = 180 energy differences, and 36 additional increased-cutoff differences at the smallest length. Subtraction done at the summand level (avoid direct subtraction of leading l^-2 total energies). At Lg=9, zero-phase D values 2.40691446,2.10791369,1.73738923,1.59352252; pi/3 values all .01514956. Predicted second finite difference in Lg with step one is 1/(8 pi)=.039788735772973836; observed values .039788733638366436,.039788726095709714,.0397887290076222,.03978871673874218. Maximum untwisted quadratic/linear diagnostic discrepancy 1.9034231656112066e-08. Maximum fixed-phase slope discrepancy 1.5674459986209088e-07; increased-cutoff change 1.56008539420327e-12. All final assertions passed, including the pi/3 mass-independent limit check; this is finite numerical corroboration, not a rigorous floating-point enclosure.

Tail bound for D at any phase: from K1(z)=z integral_1^infty exp(-zu)sqrt(u²-1)du <=(1+1/z)e^-z, one has 0<=F_F-F_H<=F_F<=(1+mu x)e^(-mu x). Since the last upper bound decreases, the omitted absolute tail at k>N is at most (1+mu Nl)e^(-mu Nl)/(2 pi l² N²). The cutoff N=ceil(16/(l min(mu,.5))) gives small absolute truncation in the tested domain; no roundoff bound claimed. The asymptotics require l->0 after continuum regularization, mu fixed. No finite-scale engineering fit.

Reproduction (executed):
~~~python
import numpy as np
from scipy.special import k1
from scipy.integrate import quad
from math import pi,sqrt,log,exp,cosh
from numpy import euler_gamma as gam
rng=np.random.default_rng(20261202)
def FF(x,m):return m*x*k1(m*x)
def FH(x,m):
 a=sqrt(.25+m*m);z=x/2
 return a*x*k1(a*x)*(x*np.exp(-z)/(-np.expm1(-x)))
def calc(l,m,ths,scale=16):
 N=int(np.ceil(scale/(l*min(m,.5))))
 out=np.zeros(len(ths))
 for i in range(1,N+1,200000):
  k=np.arange(i,min(i+200000,N+1),dtype=float); x=l*k
  w=-(FH(x,m)-FF(x,m))/(pi*l*l*k**3)
  out+=np.cos(np.outer(ths,k))@w
 return out
mx=0.
for m in [.2,.7,2.]+list(rng.uniform(.2,2,5)):
 for x in [.04,.6,3.]:
  q=quad(lambda r:(1+m*x*cosh(r))*exp(-m*x*cosh(r))/cosh(r)**2,0,30,epsabs=1e-12)[0]
  e=abs(q-FF(x,m));mx=max(mx,e);assert e<1e-11
print('quadratures',24,'max error',mx)
A=1/8
ths=np.array([0.,pi/6,pi/3,pi/2,pi]+list(rng.uniform(.35,2*pi-.35,4)))
L=np.array([5.,6.,7.,8.,9.]);ls=np.exp(-L)
err0=0.;err1=0.;tail=0.
for m in [.2,.7,2.,3.]:
 a=sqrt(.25+m*m)
 B=(a*a*(log(a/2)+gam-.5)-m*m*(log(m/2)+gam-.5))/2-1/24
 vv=np.array([calc(l,m,ths) for l in ls]); vv2=calc(ls[-1],m,ths,24)
 tail=max(tail,np.max(abs(vv[-1]-vv2)));assert np.max(abs(vv[-1]-vv2))<1e-8
 target2=A/pi
 assert abs(vv[-1,2]-log(2)*log(3)/(16*pi))<2e-6
 second=vv[-1,0]-2*vv[-2,0]+vv[-3,0]
 linear=vv[-1,0]-vv[-2,0]-A/(2*pi)*(L[-1]**2-L[-2]**2)
 targetlinear=(A*gam-B)/pi
 slopes=vv[-1,1:]-vv[-2,1:];target=-A/pi*np.log(2*np.sin(ths[1:]/2))
 err0=max(err0,abs(second-target2),abs(linear-targetlinear));err1=max(err1,max(abs(slopes-target)))
 print('mu',m,'D9',vv[-1,:5],'second',second,'target',target2,'linear',linear,'target',targetlinear,'phase maxerr',max(abs(slopes-target)))
 assert abs(second-target2)<.0002 and abs(linear-targetlinear)<.0003
 assert max(abs(slopes-target))<.00015
print('fixed phase slopes predicted',-A/pi*np.log(2*np.sin(ths[1:]/2)))
print('max untwisted diagnostic error',err0,'max phase slope error',err1,'max cutoff change',tail)
print('all assertions passed')
~~~

Physical discriminator and limits: if an orbit-resolved regulated scalar response can be measured and calibrated against the independently defined matched flat-cylinder reference, compare successive equal increments of log(R/physical circumference); the zero-holonomy second energy difference per real degree tends to hbar*c/(8 pi R) for unit log steps; at fixed pi/3 phase the correction tends to hbar*c/R times log(2)log(3)/(16 pi). Multiply by 2 for a charged complex scalar. The reference is a local-energy surrogate, not a claim that a single flat varying cylinder realizes it exactly. No separation of the orbit contribution in a full experimental vacuum signal is yet supplied; other geodesics, boundaries, finite wall terms and local material forces may dominate. The result is generic hyperbolic wave curvature, not arithmetic specificity, and does not select a geometry, holonomy or RH frequencies. No lab or CI run claimed. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped relative orbital/surrogate formulas; P1 OPEN. No new fundamental RH physical discovery. Manager audit requested via this note. RESUME HERE: test whether the phase-resolved finite-curvature correction survives the full matched surface sum or whether other degenerating geodesics contribute at the same logarithmic order; require explicit uniform remainder and regulator matching, not another fixed-cutoff energy sweep. Existing research, protected files, board and schedules unchanged.
