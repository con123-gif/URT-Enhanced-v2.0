# PA142 — magnetic section grazing tails and receiver placement (2026-12-07)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped REVIEW + OBSTRUCTION; P1/G1 OPEN. Manager handoff only; no competing queue. No fundamental discovery or broad decisive falsification; no notification recommended.

## Source review
Read root AGENTS a45bff80; first 85 lines state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; board e7e2607e94f9bea373814dbd0c9244e7a9faa49b latest M142 magnetic strip; AUDIT e667c91f; previous PA141 commit c575d056a73071142f3ca9fb7a72ae1ad4aa0e55. CI summary bd2478e2 reports unrelated PASS d560dea, all physical gates open. Project-specific AGENTS not found. Recovered recent M142 magnetic-return discussion and PA60 residence-time moment obstruction; the present extra result is specifically a receiver-location-dependent tail coefficient at unchanged mean and unchanged two-crossing interval, not a claim that divergent return moments are new. A different recovered summary also labels a curvature-repeat experiment M142; direct board text anchors the present review unambiguously. Historical/auxiliary records not exhaustively recovered.

M142 ACCEPT scoped analytic theorem: x'=v cos theta, y'=v sin theta, theta'=v A'(x) conserve s=sin theta-A(x) and speed; phase divergence zero. On section x=0 outside strip, crossing flux v|cos theta|dtheta dy makes s uniform separately for both signs. Single hump A>=0, pass iff s+H<1 (exceptional equalities null). Other branch reflects and flips crossing sign, cannot traverse the hump. At position x the accessible angles satisfy sin theta>=A(x)-1, because section-compatible s>=-1 and s<=1 automatically. Monotone flanks guarantee connection to a section, except null grazing points. Both signs accessible via each appropriate orbit. Angular measure pi-2 asin(A-1) for A in [0,2], zero above. Integrate normalized travel time over s and both directions: through visits each x once, reflection visits each accessible flank twice on its corresponding directional preparation. Interchange nonnegative ds dx gives mean 1/(4v) times angular measure integrated over x. For triangle H>=2, int_0^2 M(q)dq=2pi, yielding pi(a-w+w/H)/(2v); H=1 yields pi a/(2v)-w/(2v). These are flux-section statistics, not point-return or primitive orbit spectra. y not feeding back does not establish y recurrence. Magnetic source maintained externally, no ordinary fixed-field time reversal. M142 author numerical receipt not independently replayed (certification assigned direct smooth ODE event check).

## Extra exact discriminator
Take same periodic strip with H>2 and triangular profile, rising/falling ramp widths r1,r2>0, r1+r2=w. Detector section lies in field-free complement, distances l1,l2>0 to respective strip edges with l1+l2=L=a-w. Speed v, kinetic energy mv²/2. Both directions always reflect. These are investigator-selected geometric dimensions, not constants inferred from arithmetic. Flux-weighted section ensemble: s uniform [-1,1], sign equally likely, independent. Set q=acos(s) in (0,pi); its density sin(q)/2. From exact path time dx/[v sqrt(1-(s+A)^2)], ramp traversed to A=1-s and back, obtain
  tau_i(q) = A_i/sin(q) + B_i q,
  A_i=2 l_i/v, B_i=2 r_i/(v H), i=1,2.
Here A_i are time coefficients, distinct from the dimensionless magnetic profile A(x). The outside term is the round trip in zero field. The ramp integral is 2 r_i/(vH) times (pi/2-asin(s))=B_i q. Since r_i>0 and H>2, no separatrix top encountered except not in accessible range. Finite return a.e.

Mean = sum_i int_0^pi (A_i+B_i q sin q)/4 dq = pi(L+w/H)/(2v), independent of section placement and ramp asymmetry. The two consecutive returns alternate directions and share exactly the same s, hence their sum equals
  tau_1+tau_2=2L/(v sin q)+2w q/(vH).
It is pointwise invariant under translating the section within the field-free complement, even under changing ramp asymmetry with fixed widths sum. It need not close y or theta in full phase space beyond the x-section recurrence.

Yet for a single crossing interval the survival probability satisfies
  lim_(t->infty) t² P(tau>t)=C=(A_1²+A_2²)/4=(l1²+l2²)/v².
Proof: on any compact interior subinterval q in [delta,pi-delta] tau bounded. At q down to 0, q tau_i -> A_i; at q up to pi, (pi-q) tau_i -> A_i. Since A_i>0, for any relative tolerance eta>0 the survival endpoint sets are squeezed between endpoint intervals of widths (1-eta)A_i/t and (1+eta)A_i/t for sufficiently large t. Each endpoint contributes (1/4) int_0^(A_i/t) sin q dq ~ A_i²/(8t²). Summing two endpoints and two signs, then eta down to zero proves the claim. No analytic continuation or finite numerical extrapolation involved. Consequently mean finite and variance infinite; E[min(tau,t)²]=2 int_0^t x P(tau>x)dx ~ 2C log(t/t0), for any fixed reference time t0>0. C has dimensions time². At fixed L and v, centered receiver gives C=L²/(2v²), while moving arbitrarily close to one edge gives C tending to L²/v², almost twice the coefficient with no change to mean or pointwise paired interval. Flat H=0 control tau=a/(v sin q) both signs gives C=a²/(2v²), with same exponent but different coefficient. Repeated intervals are NOT iid; s remains fixed. The rare grazing set yields a logarithmic truncated second moment without prime lengths, critical-line dynamics or energy divergence. The physical discriminator is to move the measuring section while holding field and kinetic energy fixed, record one-crossing versus two-crossing intervals and vary the time censoring. Prediction is receiver dependence only for the single-interval coefficient, not the paired time. This excludes identifying that coefficient as an intrinsic material spectral constant for this model. Does not address generic chaotic motion or RH.

## Executed numerical certificate
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pa142.py, exit 0. Four cases, 20 survival evaluations (two endpoint roots per direction, hence 80 roots), 8 clipped-second-moment evaluations, 8 mean quadratures, 3 arrays of 10001 pointwise paired interval comparisons. Exact expressions evaluated with numerical quadrature/root solving; NOT direct Lorentz-force trajectory integration or empirical samples. a=v=1, w=.6,H=3 (flat H=0); power and random controls chosen before computation. Seed 14207. All assertions passed. Maximum mean absolute discrepancy 2.220446049250313e-16; maximum relative scaled-tail discrepancy at t=8192 .00012162027797990582; maximum relative clipped-second-moment slope discrepancy .00026327017729466107. Rows name, l1,r1, mean, analytic C, observed t² survival at t=8192, measured slope from t=2048 to8192 vs expected 2C:
center .2,.3,.9424777960769377,.08000000000000002,.08000613667663062,.16002656495339404,.16000000000000003
power .04,.12,.9424777960769379,.1312,.13121595658047097,.26246908209452213,.2624
random .18538520459669192,.2121491899525181,.9424777960769382,.08042718448936112,.08043361665906669,.16088221367244265,.16085436897872224
flat --,--,1.5707963267948966,.5,.5000000018607154,1.0000000201540171,1.
Numerical tests check the analytic formula, not independence from it. One random geometry, chosen sharp ramp, ideal noninvasive section, constant nonrelativistic speed, no field-source dynamics, no laboratory or CI validation, quadratures not certified intervals. The power and random controls change ramp asymmetry as well as section placement, but the theorem proves independent section effect even with ramps held fixed. A lab should hold ramp fixed to isolate section placement.

Replay (actual code):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from math import pi, sin, cos, sqrt
rng=np.random.default_rng(14207)
a=v=1.;w=.6;H=3.;L=a-w
cases=[('center',L/2,w/2),('power',L/(1+3**2),w/(1+2**2)),('random',L*rng.uniform(.1,.9),w*rng.uniform(.1,.9)),('flat',None,None)]
maxerr=0.; maxmean=0.; maxslope=0.
for name,l,r in cases:
    if l is None: A=[1.,1.]; B=[0.,0.]; mean=pi/2
    else: A=[2*l,2*(L-l)]; B=[2*r/H,2*(w-r)/H]; mean=pi/2*(L+w/H)
    def tau(t,i): return A[i]/sin(t)+B[i]*t
    exactC=sum(x*x for x in A)/4
    m=sum(quad(lambda t:(A[i]+B[i]*t*sin(t))/4,0,pi,epsabs=1e-13)[0] for i in range(2))
    maxmean=max(maxmean,abs(m-mean));assert abs(m-mean)<1e-12
    def survival(T):
        out=0.
        for i in range(2):
            assert tau(pi/2,i)<T
            u=brentq(lambda t:tau(t,i)-T,1e-15,pi/2,xtol=1e-15)
            z=brentq(lambda t:tau(pi-t,i)-T,1e-15,pi/2,xtol=1e-15)
            out+=(sin(u/2)**2+sin(z/2)**2)/2
        return out
    def clipped2(T):
        out=0.
        for i in range(2):
            u=brentq(lambda t:tau(t,i)-T,1e-15,pi/2,xtol=1e-15)
            z=brentq(lambda t:tau(pi-t,i)-T,1e-15,pi/2,xtol=1e-15)
            out+=T*T*(sin(u/2)**2+sin(z/2)**2)/2+quad(lambda t:tau(t,i)**2*sin(t)/4,u,pi-z,epsabs=1e-9,limit=300)[0]
        return out
    vals=[survival(T)*T*T for T in [32.,128.,512.,2048.,8192.]]
    err=abs(vals[-1]/exactC-1);maxerr=max(maxerr,err);assert err<.001
    slope=(clipped2(8192)-clipped2(2048))/np.log(4);serr=abs(slope/(2*exactC)-1);maxslope=max(maxslope,serr);assert serr<.002
    if l is not None:
        th=np.linspace(.001,pi-.001,10001); total=(sum(A)/np.sin(th)+sum(B)*th)
        reference=2*L/np.sin(th)+2*w/H*th
        assert np.max(np.abs(total-reference))<1e-11
    print(name,'l,r',l,r,'mean',m,'C',exactC,'scaled tails',vals,'clipped slope',slope,'expected',2*exactC)
print('max mean error',maxmean,'max tail relative error',maxerr,'max slope relative error',maxslope)
~~~

RESUME HERE / manager handoff: accept M142 within scope. The exact receiver-placement dependence of the single-crossing tail can be eliminated by measuring paired intervals, but those still contain grazing singularities. Prioritize genuine full-phase recurrence, transverse displacement and sensitivity to two-coordinate perturbation (manager lane), independently audit those results next cycle. Do not interpret grazing power-law tails or their logarithmic moments as zeta statistics. Previous project, gates, workflows, registry and schedules untouched.
