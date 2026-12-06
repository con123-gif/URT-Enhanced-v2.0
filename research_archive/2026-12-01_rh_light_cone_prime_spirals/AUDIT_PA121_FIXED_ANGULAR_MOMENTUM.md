# PA121 — fixed-angular-momentum logarithmic central force audit
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped classical mechanics); P1/G1 OPEN.

## Provenance and preflight
Read AGENTS a45bff80, state 91e1c96f, old log 4fccb595, protocol ca67d897, continuity 61459cfd, board 0636966a (M121 and M120), OBLIGATIONS f9a7b085, CI summary ef60e49c (predates this audit), own PA120 blob 4c7063a5. M121 is the exact source of log central force, scaling and virial model; PA120 directional response is unrelated. M121 records prior M59/M64/M73/M87/PSI21 and P-M2; not independently recovered all those primary records or Nov23–Dec1 discussions. No external priority claim. Separate RH lane; no changes to old queue, gates, registry or workflows.

## Independent audit of M121
ACCEPT with scope. For H=pr^2/(2m)+L^2/(2mr^2)+g log(r/r0), m,g>0, L nonzero, radial potential has one minimum and two simple roots above it, so finite radial cycle and constant inter-pericentre time. Scaling r_lambda(t)=lambda r(t/lambda) in Cartesian space implies acceleration scales by 1/lambda and velocity stays invariant, hence L scales by lambda. Conversely for a fixed velocity-independent central force F and all initial states, equality of initial accelerations implies F(lambda r)=F(r)/lambda; only inverse-radius force (including zero, excluded by attractive assumption) satisfies that covariance. For L<0 the apsidal increment is signed negative; use absolute angle and L>0 below. The cycle virial endpoint m r rdot repeats, so mean K=g/2, and mean log(r/r0)=E/g-1/2. No assertion about radial collision L=0 or circular orbit having literal pericentre events. Rotation minus signed mean advance is periodic. Autonomous single-valued smooth state observables on this orbit have Fourier support in integer span of two base frequencies; time-dependent external detectors need not. Stronger arithmetic obstruction: three distinct prime logs are Q-linearly independent by unique factorization. Even allowing an arbitrary common physical frequency factor nonzero, a rank<=2 frequency module cannot contain three such scaled logarithms, let alone all prime logs. This is exact for one orbit, not an ensemble, not a general RH falsification.

## New fixed-L prediction: precession logarithmic in turning-radius ratio, not in elapsed time
Hold L fixed (as opposed to M121 scaling all initial data), let R=rmax, b=rmin, B=log(R/b)>0, a=L^2/(mgR^2). Energy equality at the two turning points gives a=2B/expm1(2B). Thus as B grows R=|L|/sqrt(mg)*sqrt(expm1(2B)/(2B)); E/g=log(R/r0)+a/2. With x=log(R/r), radial kinetic speed squared in units g/m is f_B(x)=2x-a expm1(2x). Exact quadratures:
P/(R sqrt(m/g))=2 int_0^B exp(-x)/sqrt(f_B(x)) dx;
A=2 sqrt(a) int_0^B exp(x)/sqrt(f_B(x)) dx.
f_B is positive inside, concave, vanishes at endpoints. For B sufficiently large f_B(B/2)>=B/2, giving f_B(x)>=min(x,B-x). On first half dominated convergence to 2x; second half integral bounded by O(sqrt(B) exp(-B/2)). Thus P/(R sqrt(m/g)) -> sqrt(2 pi). Equivalently at fixed L, P~r0 sqrt(2 pi m/g) exp(E/g). This exponential energy-period relation is a genuine inter-preparation physical clock prediction even at fixed L, not a sequence of varying periods in one orbit.

For angle put y=B-x and D=1-exp(-2B). Then exactly
A=2 int_0^B exp(-y)/sqrt(1-exp(-2y)-D*y/B) dy.
Split at B/2. On first half z=D*y/[B(1-exp(-2y))] is bounded away from 1 for large B: y/(1-exp(-2y)) is increasing, hence z<=D/[2(1-exp(-B))]. Taylor (1-z)^(-1/2)=1+z/2+O(z^2) uniformly. Integrated remainder O(B^-2), since exp(-y)*y^2/(1-exp(-2y))^(5/2) integrable. On second half, concavity and midpoint bound give denominator squared >= c(B-y)/B, so tail O(B exp(-B/2)). Extending first-half coefficient integrals to infinity incurs exponentially small error. Integral exp(-y)/sqrt(1-exp(-2y)) = pi/2 by u=exp(-y); the first-order integral int y exp(-y)/(1-exp(-2y))^(3/2)dy=pi/2 by parts using derivative of exp(-y)/sqrt(1-exp(-2y)), with y times that function vanishing at both ends. Therefore A=pi+pi/(2B)+O(B^-2). In particular B(A-pi)->pi/2. A approaches pi from above for sufficiently large B; no claim of global monotonicity. This is dimensionless, physically measurable via consecutive pericentre azimuths and independently measured turning radii; fixed L, increase energy. No universal golden phase, zeta amplitude, fitted input or physical arithmetic source. Contrast with pure positive power and random positive mixture controls: their angles also approach pi in the sampled high-eccentricity regime, so pi alone is not discriminatory; the scaled excess is. No general asymptotic theorem for controls asserted. Physical caveat: extreme B gives enormous outer radii and very small inner radii; real core, finite-size, radiation and apparatus limits may invalidate the log law. An experimental test should independently calibrate force throughout the interval, compare periods, turning ratios and angles, and fit no constants to arithmetic data.

## Local executed certificate
Python/SciPy quadrature, 3 profiles x 6 B x 3 L x 2 quadrature tolerances = 108 preparations/refinements (216 individual period/angle quadratures). Positive power and randomized positive mixture share turning ratio B and L controls; m=g=r0=1 for log, reference force normalization chosen as M121. All programmed assertions passed. Max relative refinement 9.100371081583616e-16 (same quadrature algorithm, not independent integrator). At B=16,32,64 log P/(R sqrt(m/g))=2.506628278865571,2.5066282746310007,2.5066282746310002; B(A-pi)=1.7086329528713406,1.6338230398573046,1.6011302201099227 versus limit pi/2=1.57079632679. At B=64 pure power q=.5 normalized P*vc/R=2.6666666666666665 and B(A-pi)=4.55e-13; random mixture q=.25,.75,1.5 weights [.34802558,.24513294,.40684147] gives 2.987336800888543 and -5.97e-13 (roundoff near zero, not negative physical precession inference). At B=64 log R~5.51e26 in reference units, an idealized mathematical limit rather than a laboratory configuration. Energy and angular momentum imposed by reduced quadrature, not independently measured conservation errors. No new Cartesian integration (assigned to certification), laboratory or CI replay. Analytic limits do not depend on finite numerical extrapolation. Controls/seed/B/L/tolerances investigator selected. No priority claim.

Executed replay:
```python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from math import pi
import warnings
from scipy.integrate import IntegrationWarning
warnings.simplefilter('error', IntegrationWarning)
rng=np.random.default_rng(121)
w=rng.uniform(.5,1.5,3);w/=w.sum()
profiles={'log':([0.],[1.]),'power':([.5],[1.]),'random':([.25,.75,1.5],w)}
def orbit(B,kind,L=1.,tol=2e-10):
    q,w=map(np.asarray,profiles[kind]); nz=q!=0
    def F(x):
        v=np.full(q.shape,x,dtype=float);v[nz]=-np.expm1(-q[nz]*x)/q[nz];return v
    C=np.expm1(2*B)
    R=np.exp(brentq(lambda u: 2*u+np.log(2*np.dot(w*np.exp(q*u),F(B)))-np.log(L*L*C),-30,2*B+30,xtol=1e-13))
    c=w*R**q;vc=np.sqrt(c.sum());c=c/c.sum();FB=np.dot(c,F(B));a=2*FB/C
    def integrand(th,angle):
        x=B*np.sin(th)**2;y=B*np.cos(th)**2
        if x<B/2: D=2*(np.dot(c,F(x))-FB*np.expm1(2*x)/C)
        else: D=2*(FB*(-np.expm1(-2*y))/(1-np.exp(-2*B))-np.dot(c*np.exp(-q*x),F(y)))
        return 4*B*np.sin(th)*np.cos(th)*(np.sqrt(a)*np.exp(x) if angle else np.exp(-x))/np.sqrt(D)
    p=quad(integrand,0,pi/2,args=(False,),epsabs=tol,epsrel=tol)[0]; A=quad(integrand,0,pi/2,args=(True,),epsabs=tol,epsrel=tol)[0]
    if kind=='log': assert abs(np.log(R)-.5*np.log(L*L*C/(2*B)))<1e-11
    return R,vc,p,A
if __name__=='__main__':
    rows={};err=0
    for k in profiles:
        for B in [1.,4.,8.,16.,32.,64.]:
            for L in [.7,1.,2.]:
                a=np.array(orbit(B,k,L));b=np.array(orbit(B,k,L,1e-12));err=max(err,np.max(abs(a-b)/abs(b)));rows[k,B,L]=b
                assert np.max(abs(a-b)/abs(b))<1e-8
            R,vc,p,A=rows[k,B,1.]; print(k,B,'R',R,'P/R*vc',p,'A',A,'B(A-pi)',B*(A-pi))
    for B in [1.,4.,8.,16.,32.,64.]:
        for L in [.7,2.]:
            r=rows['log',B,L];s=rows['log',B,1.];assert abs(r[0]/s[0]-L)<1e-12 and np.max(abs(r[1:]-s[1:]))<1e-10
    for B in [16.,32.,64.]:
        r=rows['log',B,1.];assert abs(r[2]-np.sqrt(2*pi))<1e-5
    assert abs(64*(rows['log',64.,1.][3]-pi)-pi/2)<.06
    assert abs(rows['power',64.,1.][2]-np.sqrt(2*pi))>.1
    print('weights',w,'max refinement',err,'all assertions passed')
```

## Manager handoff / RESUME HERE
Accept M121 with signed-angle, autonomous-observable and fixed-L distinctions. Fixed-L high-energy scaling and logarithmic apsidal correction strengthen the physical discriminator, but finite rank excludes an exact prime-log spectrum from one isolated orbit. Retire isolated integrable log central orbit as direct arithmetic generator; next audit actual scale exchange in an autonomous system with independent degrees of freedom, separately measuring individual vs total angular momentum, not another isolated radial sweep. No new fundamental physical law, no decisive general RH falsification, no notification. Preserve all earlier research and schedules.
