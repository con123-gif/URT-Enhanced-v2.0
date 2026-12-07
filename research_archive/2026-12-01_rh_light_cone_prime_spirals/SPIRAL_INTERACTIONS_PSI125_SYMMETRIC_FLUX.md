# PSI125 — reflection symmetry protects the slow escape exponent under reciprocal coupling

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped theorem; numerical certificate executed locally. P1/G1 OPEN. Manager handoff. Preflight: AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD a6576808 (latest M139 tail), threshold 64f1e0be, owned main record 63cdcb79, CI summary f4200e475 (native unrelated to this calculation), exact PSI124 commit d6219cbecf4b77f14b373b7c95531dec49cfdce0. PSI124 cubic reciprocal forcing destroys one-sided slow escape and displaces the signed window; PSI123 separable rates give power-law escape. New premise: enforce exact transverse reflection symmetry, compare nonlinear coupling with zero coupling, and derive a local equilibrium flux ensemble rather than assuming uniform angles. No identical result in retrieved excerpts; complete historical conversations, full archive search, and independent audit remain unavailable. No claim of literature novelty.

## Autonomous Hamiltonian and physical flux measure

Use detector distance R, slow rate omega, common mass m. Time unit 1/omega; energy unit m R^2 omega^2. In detector box |x|<=1, 0<=z<=1, use H=(p_x^2+p_z^2-a^2 x^2-z^2)/2-g x^2 z^2, a>1, g>=0. Physical quartic coefficient g m omega^2/R^2. A smooth compact cutoff equal to one on a neighborhood of the box yields globally bounded-below potential without affecting first-hit dynamics. Equations x''=(a^2+2g z^2)x, z''=(1+2g x^2)z. Exact energy conservation and x-reflection symmetry; the plane x=p_x=0 is invariant. Unlike the prior cubic case, no fast-mode force is seeded at x=0.

Condition the outgoing microcanonical crossing flux on position x=z=0 at energy e^2/2 (the flux density per unit transverse position at that point, not the entire finite-width launch section). In polar momentum coordinates p_x=r sin(theta), p_z=r cos(theta)>0, the measure delta((r^2-e^2)/2) p_z r dr dtheta yields normalized angular density cos(theta)/2 for -pi/2<theta<pi/2. Thus q=|sin(theta)| is uniform on [0,1]. No claim that a general isolated reservoir equilibrates to this local flux or that a finite aperture has the same asymptotic law; the microcanonical flux assumption is explicit and experimentally testable. Reflection reduces signed launches to x>=0, z>=0, initial speeds e q, e sqrt(1-q^2).

## Exact nonlinear exponent bounds

Until first hit both coordinates are nonnegative and increasing, and x'>=a x, z'>=z: differentiate x'^2-a^2 x^2 and z'^2-z^2, which are nondecreasing. For positive initial speeds, this gives integral_0^t x^2 ds <=1/(2a), integral_0^t z^2 ds<=1/2 by integrating derivatives of squares. Zero-speed cases follow directly or by continuity.

For x, Duhamel and 2 sinh(a(t-s))sinh(as)<=sinh(at) for 0<=s<=t imply

1<=x(t)/(e q sinh(at)/a)<=1+(g/a) integral_0^t z(s)^2 [x(s)/(e q sinh(as)/a)] ds.

The upper inequality is for the ratio; the ratio tends to one at zero. Gronwall gives an upper bound C=exp(g/(2a)). For z the identical argument with rate 1 and the integral bound for x yields the same C. Hence up to first hit,

e q sinh(at)/a <= x(t) <= C e q sinh(at)/a,
e sqrt(1-q^2) sinh(t) <= z(t) <= C e sqrt(1-q^2) sinh(t).

Define F_B(q)= e q sinh(a asinh(1/(B e sqrt(1-q^2))))/a, B>0. Strictly increasing for 0<q<1, from zero to infinity. If C F_1(q)<1, x cannot reach one before z: the latter hits no later than t0=asinh(1/(e sqrt(1-q^2))) unless x hits first, and the x upper bound excludes that event at or before t0. Conversely if z hits first, its time is at least tC=asinh(1/(C e sqrt(1-q^2))), so F_C(q)<=1. Ties may be assigned either way without changing these strict interior/exterior bounds.

Let L solve C F_1(L)=1 and U solve F_C(U)=1. Thus L<=P_slow<=U, because q is uniform under the local flux; no monotonicity of the actual coupled exit map is needed. For fixed a,g as e->0, both roots tend to zero (for every fixed q>0 the respective F diverges), and using sinh(a asinh y)~2^(a-1)y^a gives

L~a 2^(1-a) C^(-1) e^(a-1), U~a 2^(1-a) C^a e^(a-1).

In particular the log-log probability exponent is exactly a-1 for every fixed finite nonnegative g, despite arbitrary reciprocal quartic coupling within this model. The launch kinetic energy exponent is (a-1)/2. The prefactor is bracketed but not solved. This is a symmetry-protected scoped result, contrasted with PSI124 extinction at unchanged rates when reflection symmetry is broken by a cubic term; it is NOT a universal escape law, a proof for all even potentials, or a connection to RH. A half-power energy exponent occurs at a=2 and not generically. Golden ratio has no special role. Independent physical discriminator: measure both linear rates, quartic cross-force and outgoing flux distribution at the saddle; compare probability slope across fixed g and e while preserving reflection symmetry, then introduce a calibrated odd cubic term and compare one-sided launches. Thermal noise, finite aperture and detector resolution matter; no fitting to arithmetic.

## Executed local Python certificate

Container /tmp/psi125.py, NumPy/SciPy, exit 0. 992 DOP853 first-hit trajectories including root evaluations, not independent physical trials. 60 rate/coupling/energy combinations, 15 tightened tolerance repeats; two points strictly outside each analytic transition bracket checked in each combination. Maximum absolute energy discrepancy 1.2021666588253032e-10 (not relative accuracy at tiny launch energy); maximum relative numerical boundary refinement 1.262471682750288e-09. All programmed assertions passed. Boundary roots are numerical sign changes, NOT global uniqueness or exact measured ensemble probabilities; the analytic sandwich proves the probability exponent without that assumption.

At e=3e-5 and g=1: a, q_root, normalized root q/(a*2^(1-a)*e^(a-1)), lower/upper normalized analytic bounds, last-decade q exponent:
- golden 1.61803398875, .00168254782243, .996137609, .73416738/1.64871093, .618017929
- integer 2, 2.98843962549e-5, .996146542, .778800782/1.64872127, 1.00000002
- golden squared 2.61803398875, 4.08649170082e-8, .996835836, .826146627/1.64872127, 1.61803402
- generic power 2.25, 2.0927880947e-6, .996388403, .800737403/1.64872127, 1.25000004
- seeded random 2.96657453524, 9.64909929696e-10, .997258167, .844893613/1.64872127, 1.96657456.

Uncoupled and g=.3 controls included. Across g=0,.3,1 the numerical slopes agree with the analytic exponent to within 1.7e-5 (finite-e). Parameters, equal detector radii, energy scan and local flux section investigator-selected, not fitted. No physical experiment, independent replay, or native CI validation of this new model. No autonomous prime frequencies or decisive broad RH-as-physics falsification.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from math import sinh,asinh,sqrt,exp
rng=np.random.default_rng(125)
phi=(1+sqrt(5))/2
rates=[phi,2.,phi**2,2.25,float(rng.uniform(2.2,3.1))]
maxerr=maxref=0.; calls=0

def shot(a,g,e,q,tol=2e-11,step=.15):
    global maxerr,calls
    calls+=1
    def rhs(t,u):
        x,z,p,w=u
        return p,w,(a*a+2*g*z*z)*x,(1+2*g*x*x)*z
    def hitx(t,u):return 1-u[0]
    def hitz(t,u):return 1-u[1]
    for f in [hitx,hitz]: f.terminal=True;f.direction=-1
    vz=e*sqrt(1-q*q)
    s=solve_ivp(rhs,(0,asinh(1/max(vz,1e-30))+1),[0,0,e*q,vz],events=[hitx,hitz],method='DOP853',rtol=tol,atol=tol*e*.01,max_step=step)
    assert s.success and sum(map(len,s.t_events))==1
    x,z,p,w=s.y
    err=max(abs((p*p+w*w-a*a*x*x-z*z)/2-g*x*x*z*z-e*e/2));maxerr=max(maxerr,err)
    assert err<2e-9
    return x[-1]-z[-1]

def bound(a,g,e,q,B,D):
    return D*e*q/a*sinh(a*asinh(1/(B*e*sqrt(1-q*q))))-1

def root(a,g,e,tol=2e-11,step=.15):
    C=exp(g/(2*a));A=a*2**(1-a)*e**(a-1)
    low=brentq(lambda q:bound(a,g,e,q,1,C),0,.999,xtol=1e-15)
    high=brentq(lambda q:bound(a,g,e,q,C,1),0,.999,xtol=1e-15)
    r=brentq(lambda q:shot(a,g,e,q,tol,step),0,min(.999,high*1.02+1e-14),xtol=1e-15)
    assert low*(1-1e-7)<=r<=high*(1+1e-7),(a,g,e,low,r,high)
    return r,low,high,A
for a in rates:
    for g in [0.,.3,1.]:
        rows=[]
        for e in [.03,.003,.0003,.00003]:
            r,l,h,A=root(a,g,e);rows.append(r)
            for q in [.5*l,min(.999,1.05*h)]:
                assert (shot(a,g,e,q)<0)==(q<l)
            if e==.00003:
                r2,*_=root(a,g,e,2e-12,.075);err=abs(r2/r-1);maxref=max(maxref,err);assert err<2e-6
                print(f'a={a:.12g} g={g:.1f} q={r:.12g} normalized={r/A:.9g} bounds={l/A:.9g},{h/A:.9g} slope={np.log(rows[-1]/rows[-2])/np.log(.1):.9g}',flush=True)
print('calls',calls,'max absolute energy',maxerr,'max relative refinement',maxref)
~~~

Manager handoff: audit Gronwall ratio, local flux conditioning, and probability sandwich (not numerical boundary uniqueness). Pair with PSI124 as symmetry-sensitive mechanism, not arithmetic selection. No user notification. RESUME HERE: avoid more rate/coupling sweeps. Next distinct question: whether a finite-width physical launch section and its actual Liouville flux invalidate the protected exponent when initial transverse position is not constrained to zero; distinguish stable-manifold preparation from dynamical selection. Preserve other lanes, previous evidence, protected workflows and schedules.
