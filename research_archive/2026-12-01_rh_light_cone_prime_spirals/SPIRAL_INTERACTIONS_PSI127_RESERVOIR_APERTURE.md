# PSI127 — finite reservoir phase volume changes the competing escape exponent

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped theorem and executed local certificate; P1/G1 OPEN. Manager handoff. Preflight root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 48863250 (M141 tail), owned main 63cdcb79, CI summary 1bb9e069 (2026-12-07 15:01:53Z, earlier Cathedral run, not this certificate), exact PSI126 commit 0734cd9a0b9a313000a7a3c8c963aef829d0c478 and its full diff. Personal context recovered original cone/spiral discussion summaries and I110–I112 reservoir results; no complete historical transcripts. Board I110 establishes microcanonical harmonic bath weighting for a pendulum, I111 local directional flux and sign, I112 suspension/return intervals. This is distinct: joint two-unstable-channel finite-aperture first-hit probability at a critical total energy. PSI126 supplies the no-bath aperture theorem. No literature novelty claimed. M141's primitive return count is unrelated.

## Model and physical scope

In detector-length R, mass M, time 1/omega units (energy M R² omega²), use autonomous Hamiltonian
H=(p_x²+p_z²-a² x²-z²)/2 + H_b,
H_b=sum_(j=1)^d (P_j²+Omega_j² Q_j²)/2, Omega_j>0, a>2, integer d>=1.
The negative local quadratic potentials can be smoothly extended to confining potentials beyond |x|=1, |z|=1, unchanged throughout the first-hit box, so a finite invariant microcanonical reservoir exists. Consider the outgoing section z=0, |x|<=L, p_z>0, total energy E=e²/2>0. Sample crossings of the stationary microcanonical ensemble (intensity measure, not time-uniform initial positions or unconditioned first-ever crossings). For the compact smooth extension choose a regular shell or use a shell limit; the local directional measure follows directly by integrating p_z delta(H-E) dp_z. Detectors classify the first subsequent arrival at |x|=1 or z=1, not final dissociation. No external time-dependent driving. Bath is separable: no ergodicity, energy redistribution or generic reservoir equilibration claimed. This tests a physically specified equilibrium preparation against the conditional bath-free aperture law, not an arbitrary uniform phase axiom.

Let q=2H_b, u=x+p_x/a, restrict by reflection to x>=0. Bath density in q is proportional to q^(d-1), since rescaled coordinates (Omega_j Q_j,P_j) form a 2d-ball; the frequency-dependent positive constant cancels in conditional probabilities. After integrating out p_z the crossing measure is proportional to dx dp_x q^(d-1)dq, domain 0<=q<e²+a²x²-p_x². Axial speed w=sqrt(e²-q+a²u(2x-u)). Axial first-hit time t=asinh(1/w); fast position F=x exp(-at)+u sinh(at). As in PSI126, |x(t)| is convex, so slow wins iff |F|<1, ties ignored. The event has no dependence on bath phases and all frequencies cancel from the ensemble fraction.

## Exact asymptotic

Choose fixed sufficiently small L as in PSI126: sqrt(2)aL<=1 and C(4a²L)^(a/2)(3L)^(a/2-1)<1, C=(1+L)2^(2-a), 0<e<=aL. Then |u|<3L and w<=1. Any winner satisfies |u|<=C w^a by the sinh lower bound.

**No winning event has q>=e².** If so, w²>0 implies u>0 and w²<=2a²Lu. The winning bound implies 1<=C(2a²L)^(a/2)u^(a/2-1), impossible by the stated aperture condition. This excludes the higher bath-energy domain exactly, not by numerical sampling. For 0<=q<e² put r=sqrt(e²-q). The event is precisely the PSI126 bath-free event with residual launch parameter r. Its unnormalized measure N0(r)=int_win dx dp_x obeys N0(r)~2aL*2^(2-a)*r^a as r↓0, and N0(r)<=constant*r^a (uniform support bound). For d>=1 the unnormalized numerator is therefore
N_d(e)=int_0^(e²) q^(d-1) N0(sqrt(e²-q)) dq
~2aL*2^(2-a)*B(d,1+a/2)*e^(a+2d).
This follows by q=e²v and dominated convergence; B is the usual beta integral, not a fitted coefficient.

The total weighted section intensity is
D_d(e)= (1/d) int_(-L)^L dx int_(-sqrt(e²+a²x²))^(sqrt(e²+a²x²)) (e²+a²x²-p_x²)^d dp_x
= (2/d) B(1/2,d+1) int_0^L (e²+a²x²)^(d+1/2) dx
-> 2 a^(2d+1)L^(2d+2) B(1/2,d+1)/(d(2d+2)).
All integrals positive, finite, no analytic continuation. Therefore

P_slow(E) ~ C_(a,d,L) (2E)^(a/2+d),
C_(a,d,L)=d(2d+2)2^(2-a) B(d,1+a/2)/(a^(2d)L^(2d+1) B(1/2,d+1)).

The d=0 reference PSI126 is P~2^(2-a)e^a/L, not obtained by substituting d=0 in the density formula. Each extra harmonic bath degree raises the total-energy exponent by one while the unstable rates, detector geometry and local reflection symmetry remain unchanged. Dimensional version uses 2E/(MR²omega²) and dimensionless L. The extra suppression comes from joint constraints: stable-manifold compensation and residual energy availability. At E=0 the denominator is nonzero because negative transverse potential supplies positive bath and kinetic energy, whereas winning events require small bath energy. This does not extend to coupled baths without new dynamical estimates.

Physical prediction: independently measure the instability rates and aperture; vary the number of thermally isolated harmonic modes contributing to the fixed-total-energy ensemble; classify outgoing section crossings by first detector arrival, and record their bath energies. The slow events must have H_b<E under the aperture assumptions and log-log slope increases by one per additional mode. This is an equilibrium ensemble prediction, not a mechanism that autonomously thermalizes an individual trajectory. No prime or zeta frequencies inserted. Generic rate, golden-squared rate and seeded random rate controls use identical geometry. No arithmetic selection or universal half exponent.

## Executed local certificate

Container /tmp/psi127.py, OPENBLAS_NUM_THREADS=1 python /tmp/psi127.py, exit 0. 51,840 boundary root solves, 36 independent ODE first-hit comparisons including two bath oscillators, 36 pairs of 12/24-node tensor quadratures. All programmed assertions passed. Maximum relative quadrature discrepancy 1.702480014009744e-05; maximum absolute energy discrepancy 4.628110738658505e-15. The rare probabilities are computed by deterministic quadrature with analytically excluded support and checked monotonic brackets; not direct Monte Carlo detection of probabilities as small as 1e-64. At e=1e-7, rows (a,d,P,ratio to theorem,last-decade e exponent):
2.25,1,2.6688265179794916e-26,1.000001347093885,4.250001339747773
2.25,2,1.0121768886003744e-37,1.0000010707584954,6.250001240374398
2.25,4,1.2553865175710303e-60,1.0000003005083697,10.250001114793761
2.618033988749895,1,3.729398767101942e-29,.9999999418634311,4.618033988547075
2.618033988749895,2,9.865985120666408e-41,.9999998070588906,6.618033988456348
2.618033988749895,4,6.169018139196029e-64,.9999992601446546,10.618033988250234
2.3499732541866982,1,4.451983687809285e-27,.9999999818931049,4.349973363512251
2.3499732541866982,2,1.523480837166045e-38,.9999997986573546,6.349973352527438
2.3499732541866982,4,1.5537815980643775e-61,.9999991150116216,10.349973338877035

Executed replay (same code):
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.special import beta
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
from math import sqrt,asinh,sinh,exp,log
L=.025; phi=(1+sqrt(5))/2; rng=np.random.default_rng(127)
rates=[2.25,phi**2,float(rng.uniform(2.3,3.1))]
roots=0; maxref=0.; drift=0.; shots=0

def F(a,r,x,u):
    w2=r*r+a*a*u*(2*x-u); assert w2>0
    t=asinh(1/sqrt(w2)); return x*exp(-a*t)+u*sinh(a*t)

def width(a,r,x):
    global roots
    C=(1+L)*2**(2-a); B=C*2**(a/2)
    assert r<=a*L and sqrt(2)*a*L<=1 and C*(4*a*a*L)**(a/2)*(3*L)**(a/2-1)<1
    scale=r**a
    # analytic support exclusion from PSI126. Verify monotonicity on bracket.
    Wlo=r*r-a*a*B*scale*(2*L+B*scale); Whi=r*r+a*a*B*scale*(2*L+B*scale)
    assert Wlo>0
    tmin=asinh(1/sqrt(Whi));tmax=asinh(1/sqrt(Wlo));tp=a*a*(L+B*scale)/Wlo
    assert a*tp*(L*exp(-a*tmin)/sinh(a*tmin)+B*scale/np.tanh(a*tmin))<1
    f=lambda y:F(a,r,x,y*scale)
    assert f(-B)<-1 and f(B)>1
    lo=brentq(lambda y:f(y)+1,-B,B,xtol=2e-13);hi=brentq(lambda y:f(y)-1,-B,B,xtol=2e-13);roots+=2
    return (hi-lo)*scale

def prob(a,e,d,n):
    z,w=leggauss(n); v=(z+1)/2; w=w/2; x=L*v
    # q=2H_b=e² v; full weighted flux has constant cancelled.
    N=0.
    for q,wt in zip(v,w):
        r=e*sqrt(1-q)
        N+=wt*q**(d-1)*sum(wx*width(a,r,xx) for xx,wx in zip(x,w))
    N*=2*a*L*e**(2*d)
    D=2*L*beta(.5,d+1)/d*sum(w*(e*e+a*a*x*x)**(d+.5))
    return N/D

def coef(a,d):return d*(2*d+2)*2**(2-a)*beta(d,1+a/2)/(a**(2*d)*L**(2*d+1)*beta(.5,d+1))

for a in rates:
    for d in [1,2,4]:
        vals=[]
        for e in [1e-4,1e-5,1e-6,1e-7]:
            p=prob(a,e,d,12);q=prob(a,e,d,24);maxref=max(maxref,abs(p/q-1));assert abs(p/q-1)<.002
            vals.append(q)
        slope=log(vals[-1]/vals[-2])/log(.1)
        ratio=vals[-1]/(coef(a,d)*1e-7**(a+2*d));assert abs(slope-a-2*d)<.015 and abs(ratio-1)<.015
        print('rate,d,p,last ratio, e slope',a,d,vals[-1],ratio,slope)
    # Actual autonomous trajectories with 2 oscillator modes; independently test first-hit and energy.
    d=2; freq=np.array([1.,1.37]); e=1e-4;x=L/2
    for qfrac in [.1,.7,.95]:
        r=e*sqrt(1-qfrac); Q=e*e*qfrac
        for fac in [-1.3,-.5,.5,1.3]:
            u=fac*2**(1-a)*r**a;p=a*(u-x);pz=sqrt(r*r+a*a*u*(2*x-u));b=np.array([sqrt(Q/2)/freq[0],0.]);bp=np.array([0.,sqrt(Q/2)])
            y=np.r_[x,0.,p,pz,b,bp]
            def rhs(t,Y):return np.r_[Y[2],Y[3],a*a*Y[0],Y[1],Y[6:8],-freq**2*Y[4:6]]
            def ex(t,Y):return 1-abs(Y[0])
            def ez(t,Y):return 1-Y[1]
            for f in [ex,ez]:f.terminal=True;f.direction=-1
            s=solve_ivp(rhs,[0,asinh(1/pz)+1],y,events=[ex,ez],rtol=2e-12,atol=1e-14,method='DOP853',max_step=.1)
            assert s.success and sum(map(len,s.t_events))==1
            X,Z,P,W=s.y[:4];H=(P*P+W*W-a*a*X*X-Z*Z+np.sum(s.y[6:8]**2+(freq[:,None]*s.y[4:6])**2,axis=0))/2
            drift=max(drift,max(abs(H-e*e/2)));assert max(abs(H-e*e/2))<1e-9
            assert (abs(F(a,r,x,u))<1)==bool(len(s.t_events[1]));shots+=1
print('roots',roots,'shots',shots,'max relative quadrature discrepancy',maxref,'max absolute energy drift',drift)
~~~

Limitations: investigator-selected small aperture, separable harmonic reservoir, ideal saddle, stationary ensemble not trajectory mixing, no interval-certified numerical quadrature, independent replay, lab or native CI validation; incomplete historical retrieval. This is ordinary phase-volume physics and a scoped counterexample to extending a rate-only exponent across reservoir dimensions, not substantial fundamental discovery or decisive broad falsification. No notification.

Manager handoff: audit q>=e² exclusion, microcanonical flux weighting, beta coefficient and distinction from I110–I112. RESUME HERE: no further bath dimension sweeps. Test whether a reciprocal coupling that leaves the unstable linear rates intact permits winning events with initial H_b>E by energy transfer, and whether that actually changes the section exponent; if no useful physical distinction, pivot to a separate autonomous geometry. Old project, protected workflows, gates and schedules unchanged.
