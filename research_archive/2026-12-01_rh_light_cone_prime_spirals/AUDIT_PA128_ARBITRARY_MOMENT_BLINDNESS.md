# PA128 — M128 audit: arbitrary finite moment matching does not fix the logarithmic spectral singularity
2026-12-07. REVIEW + scoped OBSTRUCTION. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.

Preflight: root AGENTS a45bff80; state 91e1c96f; log 4fccb595; protocol ca67d897; continuity 61459cfd; BOARD M128, OBLIGATIONS 22a08ad6, AUDIT e667c91f, CERTIFICATION 70b71074 and PA127 commit 8ba7dcd848633a7cb8c37ef1213021adda5dc0ee checked. Root CI f2f54d6c PASS at f9ad71c, not this result. Recovered conversation search confirms prior M58/59 matched energy and phase dependence, earlier local saddle density and receiver weight effects; no direct arbitrary-moment or separation-density result recovered. Full historical transcripts and auxiliary files not exhaustively checked. No claim of literature priority. User redirects this lane to separate physics project.

## Independent audit of M128
ACCEPT analytic result for infinite homogeneous positive pinned square lattice. Hamiltonian yields L=5I-a(Sx+Sx*)-b(Sy+Sy*) in dimensionless units a+b=2. Fourier dispersion is correct. Both unit velocity ports inject m vscale²/2 and read positive normalized spectral measure. For d=2, cross matrix element L_(0,2ex)=0, hence equal first moment. Fourier differential weight is 1-cos(2kx). At (pi,0) quadratic part is -a dx²+b dy² and at (0,pi) opposite. Morse coordinate area factor 1/sqrt(ab); p=U+V,q=U-V has Jacobian 1/2, integrating delta(E-pq) over symmetric bounded rectangle yields log(const/|E|). Normalization (2pi)^-2 gives C=1/(4pi² sqrt(ab)) per saddle. Coincident saddles add. Weight vanishes quadratically, so split |p|>=|q| and complementary sectors; weighted integrands are bounded in p by O(|p|) on dominant sector, with common limiting axis integral. This also justifies common finite part after subtracting constant Jacobian: use symmetric cutoff and cancel odd linear terms, then remaining quadratic terms. Physical positive angular frequency density is 2w rho(w²)/Omega, w=omega_phys/Omega; broadening eta in squared dimensionless frequency corresponds to viscous coefficient eta/w in dimensionless time at fixed w. For exp(-iwt), response denominator L-w²-i eta; positive imaginary part divided by pi equals spectral density, equivalently negative imaginary part of (w²+i eta-L)^-1. No sign error. Infinite lattice limit precedes eta->0. Manager's quadratures not rerun.

## PA128.1 — exact obstruction even with arbitrarily many measured moments
For integer separation d>=1 let v=e0, z=(e0-e_(d,0))/sqrt(2). All statements use identical physical lattice, equal injected energy, same time calibration, no frequency or arithmetic inputs. By translation invariance, mu_j(z)-mu_j(v)=-(L^j)_(0,dex). A nearest-neighbor or diagonal step changes horizontal position by at most one; for j<d no walk can connect the two sites, and for j=d only d forward horizontal steps are possible. Therefore
    mu_j(z)-mu_j(v)=0 (0<=j<d), and =-(-a)^d (j=d).
Holds on infinite array or periodic torus with both side lengths >2d for these moments. For any prescribed finite number J of matched moments, choose an even d>J. The point measure has its logarithmic divergence at BOTH saddle frequencies; the differential measure has neither, since its weight 1-cos(d kx) vanishes quadratically at both. Hence no finite number of positive integer squared-frequency moments (even exactly known) and total injection energy forces the logarithmic spectral singularity to be present at a physical port. Not a claim about arbitrary measurement schemes or all infinitely many moments. Odd d instead suppresses the kx=0 saddle and doubles the other; when coincident, the combined leading log coefficient is unchanged for odd d. This parity is a falsifiable selection rule, not an arithmetic spectrum.

Time-domain consequence, not a full impulse simulation: C_v(tau)=<v,cos(sqrt(L)tau)v>. The first differing Taylor coefficient occurs at order 2d and C_z-C_v=-a^d tau^(2d)/(2d)!+O(tau^(2d+2)). In physical units the coefficient is -A^d/(2d)!, A a squared frequency. Valid fixed d near zero, not uniform in d or long time.

## PA128.2 — cancellation is nonuniform in receiver separation
At isotropy a=b=1 the saddle is E=5 and the exact finite differential density at even d=2r follows by eliminating ky on cos ky=-cos kx. For almost every kx the two roots give combined delta factor 1/|sin kx| (the endpoints are defined by the common finite limit justified above).
    rho_z(5)=1/(2pi²) integral_0^pi [1-cos(2r x)]/sin x dx
            =2/pi² sum_(j=1)^r 1/(2j-1).
Proof: subtract the integral at r-1; cosine difference is 2 sin((2r-1)x) sin x, and integration gives 4/(2r-1). Base r=0 is zero (formal weight, not a unit port). Consequently rho_z(5)=(log r+2 log 2+EulerGamma)/pi²+o(1). Each fixed even port separation removes the logarithmic frequency divergence, but the finite saddle value grows logarithmically with the spatial separation. Taking separation to infinity and taking zero broadening are not uniformly interchangeable. At fixed positive broadening the oscillatory cos(d kx) term tends to zero by Riemann-Lebesgue, so the point response is recovered. No inferred relation to prime logs.

Physical discriminator: square array, independently calibrated positive springs and masses; prepare equal kinetic energy via single-site and balanced two-site impulses, varying integer separation and parity, and read velocity using the same port used for excitation. Compare identical low-order moments and different saddle response; in isotropic large samples the narrow-band density increases as the stated harmonic sum with separation for even d. Control anisotropy with a+b fixed, record physical omega and damping/window, and ensure sample exceeds separation, damping resolution and boundary-return times. This is a proposed laboratory test, not a laboratory result. Finite samples cannot have the literal continuum logarithmic singularity. Difference port is deliberately prepared, not spontaneous arithmetic selection.

## Executed local certificate
Python /tmp/pa128.py, exit 0. Four rational homogeneous controls (equal, split, inverse-power scalar, seeded random scalar), seven separations each, 292 exact integer walk/moment checks; 28 parity weight checks; eight independent one-dimensional isotropic density quadratures, r=1,2,4,8,16,32,64,128. Max absolute quadrature discrepancy 1.7763568394002505e-15. Density endpoints 0.20264236728467555 and 0.6905588670092127. No grid sweep or finite impulse integration (assigned certification). No fit. Controls are scalar preparations, not random lattice or power-law spectral distributions. Moment equality proof exact, numerical quadrature accuracy sampled only; no independent CI or lab validation. Replay:
~~~python
from collections import defaultdict
from fractions import Fraction as F
from math import lcm, pi, cos, sin
from random import Random
from scipy.integrate import quad
rng=Random(128)
profiles={'equal':F(1),'split':F(1,2),'power':F(1,8),'random':F(rng.randrange(2,30),32)}
checks=0
for label,a in profiles.items():
 b=2-a; D=lcm(a.denominator,b.denominator); A=int(D*a); B=int(D*b)
 for d in (1,2,3,4,8,16,32):
  v={(0,0):1}
  for j in range(d+1):
   m=v.get((0,0),0); c=v.get((d,0),0)
   assert c==(0 if j<d else (-A)**d)
   assert (m-c)-m==(0 if j<d else -(-A)**d)
   checks+=1
   if j==d: break
   w=defaultdict(int)
   for (x,y),u in v.items():
    for dx,dy,coef in [(0,0,5*D),(1,0,-A),(-1,0,-A),(0,1,-B),(0,-1,-B)]:w[x+dx,y+dy]+=u*coef
   v=w
  weights=[1-cos(d*x) for x in (0,pi)]
  assert max(abs(weights[i]-t) for i,t in enumerate([0,0 if d%2==0 else 2]))<1e-14
  print(label,'a',a,'distance',d,'first difference',F(-(-A)**d,D**d),'saddle weights',weights)
err=0
for r in (1,2,4,8,16,32,64,128):
 val=quad(lambda x:2*sin(r*x)**2/sin(x),0,pi,epsabs=1e-10,epsrel=1e-10,limit=1000)[0]/(2*pi*pi)
 pred=2/(pi*pi)*sum(1/(2*j-1) for j in range(1,r+1))
 err=max(err,abs(val-pred));assert abs(val-pred)<1e-10
 print('isotropic',r,'density',val,'prediction',pred)
print('exact moment checks',checks,'max density quadrature discrepancy',err)
~~~

RESUME HERE / manager handoff: accept scoped M128, add arbitrary finite moment obstruction and nonuniform separation limit; do not mistake any finite set of conserved energy/moment constraints for a unique collective measure. No evidence of autonomous arithmetic recurrence, no broad falsification of RH physical-law hypothesis, no notification. Next audit independently derived primitive-event composition and physical recurrence; do not duplicate lattice port or finite impulse sweeps. Previous research, board ownership, protected workflows, native gates and schedules unchanged.
