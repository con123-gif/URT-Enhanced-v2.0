# PSI126 — finite aperture changes the slow escape exponent even without coupling

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic theorem, executed local numerical certificate; P1/G1 OPEN. Manager handoff. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board a2939a99 (M140 tail), threshold 64f1e0be, owned main 63cdcb79, CI summary c22a999c (native unrelated to this computation), exact PSI125 commit 57fb0aeea6cd9404435305d7496456bde965d46c. Personal history search retrieved unrelated arithmetic cusp and I111 local flux reports, no identical finite-aperture saddle result. Full historical transcripts/archive search incomplete. I111 board audit concerns a bath ball and local signed exit, not this finite-width two-unstable-coordinate section. Previous PSI125 proves symmetry-protected exponent (a-1)/2 under local point-conditioned flux, PSI124 breaks symmetry. Here remove the point-conditioning, retain reflection symmetry, and test the simplest g=0 control before interpreting nonlinear results. No literature novelty claim.

## Exact mechanical model and section

Same units as PSI125 (length detector R, time 1/omega, energy m R^2 omega^2). H=(p_x^2+p_z^2-a^2 x^2-z^2)/2, a>1. Can smoothly cut off potential outside detector box as before. Use fixed energy E=e^2/2 and outgoing section z=0, |x|<=L<1, p_z>0. Microcanonical flux density is dx dp_x after integrating p_z delta(H-E) dp_z, on |p_x|<sqrt(e^2+a^2 x^2). This is conditional on local flux, not a claim of spontaneous equilibrium. Unlike point launches, the kinetic energy varies over the section; the total energy is fixed. The detector is first arrival |x|=1 or z=1, not final dissociation.

By reflection take 0<=x<=L and set u=x+p_x/a, w=p_z=sqrt(e^2+a^2 u(2x-u)). The exact slow arrival time is t=asinh(1/w); the fast position at that time is F=x exp(-a t)+u sinh(a t). |x(t)| is convex (piecewise x''=a²x, absolute value convex across zero), so the slow detector wins iff |F|<1, up to ties. This is an exact first-hit test even when the fast coordinate initially moves inward. Total flux on both signs is
D(e)=2[L sqrt(e²+a²L²)+(e²/a) asinh(aL/e)] -> 2a L².

## Fixed-aperture theorem for a>2

Take L sufficiently small that sqrt(2) aL<=1 and C (4a²L)^(a/2) (3L)^(a/2-1)<1, C=(1+L)2^(2-a). For 0<e<=aL, |u|<3L, w<=1. Since sinh(a asinh(1/w))>=2^(a-2)w^(-a), a winning launch satisfies |u|<=C w^a. For u<=0, w<=e, hence |u|<=C e^a. For u>0, w²<=e²+2a²L u. If 2a²L u>=e², then 1<=C (4a²L)^(a/2) u^(a/2-1), contradicting the stated aperture bound. Therefore every winning launch obeys |u|<=C 2^(a/2)e^a, uniformly in x. On that scaled compact set write u=e^a y. Then w/e->1 uniformly (a>2), F->2^(a-1)y uniformly. For small e the entire compact scaled set lies in the allowed flux region. By bounded convergence (two boundary y-values are null), winning u-width integrated over x is asymptotic to L*2^(2-a)e^a. Including both signs and Jacobian dp_x=a du gives numerator asymptotic 2aL*2^(2-a)e^a. Hence

P_slow(e,L) ~ 2^(2-a) e^a / L   (fixed small L, a>2).

At x=0 the PSI125 g=0 point result is P~a 2^(1-a)e^(a-1). Thus the energy exponent shifts from (a-1)/2 to a/2, with exact same Hamiltonian, rates, reflection symmetry and detector geometry, solely by conditioning on actual finite aperture instead of zero transverse position. The inward stable-manifold strip |u|=O(e^a) is now a vanishing subset of a section whose flux stays finite. The order of L->0 and e->0 matters. No claim for arbitrary L or nonlinear g.

## Fixed aperture 1<a<2

At e=0, any fixed x in (0,L), take u>0 approaching zero. w~a sqrt(2xu), and F~2^(a-1)u/[a sqrt(2xu)]^a ->0. Choose a strict interior point with w>0 and |F|<1. Continuity gives an open rectangle of positive measure in (x,u) that still wins for all sufficiently small e. D(e) tends to 2aL², so liminf P_slow>0. In particular the point-conditioned positive exponent cannot persist for this fixed-aperture preparation. This proof does not assert the full zero-energy probability limit, nor treat a=2. No golden specificity: the golden rate is one of a whole interval, and phi² belongs to the other interval. All controls use same geometry and energy definition. Physical discriminator: scan fixed total excess energy with independently calibrated rates, compare point-conditioned injection against Liouville flux across an independently measured finite-width aperture, record first detector arrivals and initial (x,p_x). No primes/zeta encoded, no laboratory experiment or general RH falsification.

## Executed local certificate

Container /tmp/psi126.py, Python NumPy/SciPy, exit 0. 3456 scalar root solves, 99 independent ODE first-hit comparisons (72 high-rate and 27 low-rate shots), 12 pairs of 48/96-node quadratures. All assertions passed. Max relative quadrature refinement 2.1094237467877974e-15, max absolute energy drift 3.577837475072535e-15 (not relative at tiny energy). ODE integrations check selected launches, not direct rare-event Monte Carlo; quadrature exploits analytic exclusion and checked monotonicity over the winning bracket. Fixed L=.025, e=1e-4 through 1e-7. At e=1e-7: rate, fixed aperture P, ratio to theorem, final-decade e exponent:
- generic power 2.25: 5.981404664953298e-15, 1.0000015949570658, 2.25000149617688
- golden squared 2.618033988749895: 1.229632408786708e-17, .999999999983662, 2.618033987644054
- seeded random 2.304940860774927: 2.375077291851403e-15, 1.0000002935260586, 2.304941250959602.
Zero-energy strict winning neighborhoods at x=L/2 for rates phi, 1.4, seeded random 1.6296153375954774: u=2.5576893165846717e-7, 8.4442615495539e-5, 1.555906577900997e-7 respectively; F=.76737205349,.65504778950,.77356443229. All nine nearby points per rate checked analytically and via ODE. Investigator-selected rates, detector and aperture, ideal separable saddle, microcanonical outgoing flux not demonstrated for a generic reservoir, no independent replay, native CI or lab validation.

Executed replay (the original local code, with nonessential commentary condensed):
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
from math import sqrt,asinh,sinh,exp,log,cosh
phi=(1+sqrt(5))/2
rng=np.random.default_rng(126)
L=.025
rates=[2.25,phi**2,float(rng.uniform(2.3,3.1))]
small=[phi,1.4,float(rng.uniform(1.3,1.65))]
calls=0; maxref=0.; maxenergy=0.; shots=0
def final(a,e,x,u):
    w2=e*e+a*a*u*(2*x-u)
    assert w2>0
    t=asinh(1/sqrt(w2))
    return x*exp(-a*t)+u*sinh(a*t)
def flux(a,e,N):
    global calls
    b=2**(1-a); C=(1+L)*2**(2-a)
    assert e<=a*L and sqrt(2)*a*L<=1
    assert C*(4*a*a*L)**(a/2)*(3*L)**(a/2-1)<1
    xx,ww=leggauss(N); num=0.; scale=e**a
    for x,w in zip(L*(xx+1)/2,ww):
        def f(y):return final(a,e,x,y*scale)
        B=C*2**(a/2)
        assert f(-B)<-1 and f(B)>1
        Wlo=e*e-a*a*B*scale*(2*L+B*scale)
        assert Wlo>0
        W_hi=e*e+a*a*B*scale*(2*L+B*scale)
        tmin=asinh(1/sqrt(W_hi));tmax=asinh(1/sqrt(Wlo))
        tprime=a*a*(L+B*scale)/Wlo
        rel=a*tprime*(L*exp(-a*tmin)/sinh(a*tmin)+B*scale*cosh(a*tmin)/sinh(a*tmin))
        assert rel<1,(a,e,rel)
        lo=brentq(lambda y:f(y)+1,-B,B,xtol=1e-13)
        hi=brentq(lambda y:f(y)-1,-B,B,xtol=1e-13)
        num+=w*(hi-lo)*scale;calls+=2
    num*=a*L
    den=2*(L*sqrt(e*e+a*a*L*L)+(e*e/a)*asinh(a*L/e))
    return num/den
def shot(a,e,x,u):
    global shots,maxenergy
    w=sqrt(e*e+a*a*u*(2*x-u));p=a*(u-x)
    def rhs(t,y):return y[2],y[3],a*a*y[0],y[1]
    def hit(t,y):return 1-abs(y[0])
    def hitz(t,y):return 1-y[1]
    for f in [hit,hitz]:f.terminal=True;f.direction=-1
    s=solve_ivp(rhs,[0,asinh(1/w)+1],[x,0,p,w],events=[hit,hitz],rtol=2e-12,atol=1e-14,max_step=.1,method='DOP853')
    assert s.success and sum(map(len,s.t_events))==1
    X,Z,P,W=s.y; drift=max(abs((P*P+W*W-a*a*X*X-Z*Z-e*e)/2));maxenergy=max(maxenergy,drift);shots+=1
    assert drift<1e-9
    pred=abs(final(a,e,x,u))<1
    assert pred==bool(len(s.t_events[1])),(a,e,x,u,pred,s.t_events)
for a in rates:
    rows=[]
    for e in [1e-4,1e-5,1e-6,1e-7]:
        p=flux(a,e,48);q=flux(a,e,96);maxref=max(maxref,abs(p/q-1));assert abs(p/q-1)<1e-8
        rows.append(q)
        point=brentq(lambda q:e*q/a*sinh(a*asinh(1/(e*sqrt(1-q*q))))-1,0,.99,xtol=1e-15)
        print('fixed',a,e,q,q/(2**(2-a)*e**a/L),'point',point,flush=True)
        if e>=1e-5:
            for x in [0.,L/2,L]:
                for y in [-1.3,-.5,.5,1.3]:shot(a,e,x,y*2**(1-a)*e**a)
    slope=log(rows[-1]/rows[-2])/log(.1);assert abs(slope-a)<.01
    print('slope',a,slope)
for a in small:
    x=L/2
    root=exp(brentq(lambda lu:final(a,0.,x,exp(lu))-1,-150,log(x)))
    u=root/4
    f=final(a,0,x,u);assert f<.95
    print('zero-energy',a,'u',u,'arrival',f,'upper root',root)
    for x1 in [x*.99,x,x*1.01]:
        for u1 in [u*.99,u,u*1.01]:
            assert abs(final(a,0,x1,u1))<1
            if u1>1e-10*x1:shot(a,0,x1,u1)
print('roots',calls,'trajectories',shots,'max relative quadrature refinement',maxref,'max absolute energy drift',maxenergy)
~~~

Manager handoff: audit finite-section Liouville measure, scaled support exclusion and stable-manifold strip. This is a decisive counterexample only to extending PSI125's point-conditioned exponent to a fixed aperture, not to the broad RH-as-physics hypothesis. No notification. RESUME HERE: no further parameter sweeps. Next concrete question: calculate how a physically produced incoming flux from a finite reservoir or a return map populates the stable-manifold strip (without imposing a uniform flux), or pivot to independently generated phase mixing if manager directs. The coupled finite-width problem and borderline a=2 are not resolved. Previous research, protected workflows and schedules unchanged.
