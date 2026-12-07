# PSI124 — reciprocal nonlinear escape: phase-sign extinction versus shifted survival window

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic comparison and first variation; finite signed-window computations only. P1/G1 OPEN. Manager handoff. Preflight: AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M137 8939bc66, owned main record 63cdcb79, threshold 64f1e0be, and exact prior PSI123 commit 69572f3c4e9acc968f1382f57988ebed4d46f884 retrieved. PSI123 separable three-channel exponent is the starting point. Reduce to two active coordinates to isolate genuine reciprocal forcing, rather than repeating three-rate sweep. Search these records for nonlinear forcing, reciprocal coupling, competing escape and first arrival; no identical result identified in retrieved material. Full historical conversations/auxiliary files and current native CI verdict not retrieved. No Cathedral native operator claim, no other lane or old gates/workflows changed.

## Autonomous model and exact counterexample

Use common mass m and detector distance R, independently calibrated slow instability rate omega; units R, 1/omega, m R^2 omega^2. In detector box |x|,|z|<=1 define

H=(p_x^2+p_z^2-a^2 x^2-z^2)/2 - g x z^2.

a>1 is fast/slow linear instability rate ratio, g>0 is dimensionless reciprocal cubic coupling, g<1/2. Physical cubic coefficient is g m omega^2/R. This potential can be made globally bounded below by multiplication by a smooth compact cutoff equal to one on a neighborhood of the box, without changing any first-hit result. No external forces after launch. x''=a^2 x+g z^2, z''=(1+2g x)z; H conserved exactly. Start x=z=0, (p_x,p_z)=e(sin theta,cos theta), total energy e^2/2; z>=0 initially. Measure first hit of |x|=1 or z=1. Neither the oscillator nor a boundary is driven. No prime or zeta input.

For g=0 exact flight time is asinh(lambda/v)/lambda for positive speed v; on the positive quadrant the slow channel wins on a nonempty angular interval for every e>0. In fact its angular width asymptotic is (2 a/2^a)e^(a-1). This follows by equating the flight times, using sin theta~theta, cos theta~1. Hence uniform positive-quadrant preparation has nonzero probability and a rate-only power law. Now retain exactly the same rates, detector and energy preparation but let g>0.

**Extinction theorem, one-sided ensemble.** If a>2 sqrt(1+2g), then for sufficiently small e>0 no launch angle in [0,pi/2] has z detector first. Proof: let b=sqrt(1+2g). Up to first hit, both x and z are nonnegative and nondecreasing (positive acceleration there). Scalar comparison z''<=b^2 z implies z(t)<=e sinh(bt)/b. Thus if z hits first, its time T_z>=T=asinh(b/e)/b. For all pre-hit times, z''>=z gives z>=v_z sinh t, and Duhamel x(t)>=v_x sinh(at)/a+g v_z^2 I_a(t), with

I_a(t)= integral_0^t sinh(a(t-s))/a sinh(s)^2 ds
= (1/2)[(cosh(2t)-cosh(at))/(4-a^2) - (cosh(at)-1)/a^2].

At a=2 the first quotient means t sinh(2t)/4. I_a is nonnegative and increasing. Split the fixed-energy quadrant into v_x>=e/2, or v_z>=sqrt(3)e/2. Either x(T)>= e sinh(aT)/(2a), or x(T)>=3g e^2 I_a(T)/4. For a>2b>2 both bounds tend to infinity as e->0: respectively of order e^(1-a/b) and e^(2-a/b), using I_a(t)~2 cosh(at)/(a^2(a^2-4)). Thus once both explicit bounds exceed one, a slow-first trajectory contradicts the detector condition. Includes zero-component launches by continuity or directly. This is a finite, testable sufficient threshold, not a necessary condition or optimal g-dependent crossover. It proves the previous rate-only law need not survive even an arbitrarily weak fixed reciprocal coupling in a one-sided preparation. It does not assert extinction for full signed/isotropic launch.

## Signed phase and the exact first variation

At g=0, theta=0, z=e sinh(t), x=0, T0=asinh(1/e). At fixed e the derivative of x at the z detector with respect to g is e^2 I_a(T0). The detector time variation drops out since x'=0 on the base trajectory. Derivative with respect to launch angle is e sinh(aT0)/a. By the implicit-function theorem at each fixed e>0, a locally unique center angle theta_c(g,e) for x=0 at z=1 exists and

d theta_c/dg at g=0 = -a e I_a(T0)/sinh(aT0).

For a>2 this is asymptotic to -2 e/[a(a^2-4)], whereas the uncoupled angular half-width for |x(z=1)|<=1/2 is of order e^(a-1). Thus the *first-order* center shift is parametrically greater than the original window as e->0. At a=2 the derivative is asymptotic to -e log(2/e)/4; at 1<a<2 it is of order e^(a-1). These are derivatives at g=0, not a uniform fixed-g expansion: do not interchange limits. The full signed nonlinear window is tested below, not claimed to have a proved asymptotic or global uniqueness. Physically the cubic force seeds the fast mode even if its initial momentum is zero; a negative initial momentum can compensate. No arithmetic or distinguished golden rate follows.

Physical discriminator: calibrated two-axis unstable mechanical equilibrium with independently measured cubic cross-force, launch fixed kinetic energy along positive quadrant versus signed directions, measure first exit and signed center and width of the z-first band. Compare zero coupling to nonzero coupling with the same linear rates. No parameter fitting to prime or critical-line data. Real instruments must control thermal noise, angular precision and reciprocal force calibration; narrow bands below launch resolution are not evidence of exact extinction in a signed ensemble.

## Executed numerical certificate

Local Python NumPy/SciPy /tmp/psi124.py exit 0. Twelve convolution quadratures and symmetric finite differences of signed center at g=+-1e-5; 20 fixed-g central-band calculations with matched uncoupled controls and five tighter refinements. 2653 DOP853 first-hit trajectories total (including root evaluations, not independent physical trials). All programmed assertions passed. Maximum absolute energy residual 5.0137908652200585e-14; maximum refinement discrepancy normalized by band width 2.226944475386342e-10; max relative first-variation discrepancy 6.387843587418729e-10. g=.05, speeds .03,.003,.0003,.00003, equal physical detector radius. At smallest speed, rate a / center angle / angular width / sufficient extinction lower bound / last-decade width exponent:
- golden low 1.61803398875 / -5.976915623e-5 / .00168887152648 / .010290754 / .618030722
- resonance 2 / -3.790286241e-6 / 2.999648434e-5 / .035184334 / .999999973
- golden high 2.61803398875 / -4.007734295e-7 / 4.099007877e-8 / 2.132572359 / 1.618033964
- generic power 2.25 / -1.156059871e-6 / 2.100132005e-6 / .141373337 / 1.249999979
- seeded random 2.98148161051 / -2.057930181e-7 / 8.239474052e-10 / 45.92513778 / 1.981481516.
In golden-high and random cases the exact sufficient extinction criterion holds at smallest speed; signed center roots still reach z=1. At a=2.25 the bound does not yet certify extinction over the tested range, although theorem holds eventually. Fixed-g observed central-window widths remained within about 0.012% of matched uncoupled widths (not an asymptotic theorem). Roots target x=-.5,0,.5 at first event; final checks confirm z=1 for these targets at smallest speeds. No global interval certification, laboratory validation, native CI or independent audit. Parameters, control rates, detector radius and preparations investigator-selected; no fitted exponent. Model is conventional saddle escape, not a decisive falsification of the broad RH-as-physics hypothesis.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from math import sqrt,sinh,cosh,asinh,pi
rng=np.random.default_rng(124)
phi=(1+sqrt(5))/2; g=.05
def I(a,t):
    first=t*sinh(2*t)/4 if a==2 else (cosh(2*t)-cosh(a*t))/(4-a*a)
    return .5*(first-(cosh(a*t)-1)/(a*a))
maxE=maxref=maxlin=0.; calls=0
def shot(a,g,e,theta,tol=2e-12,step=.08):
    global maxE,calls
    calls+=1
    vx,vz=e*np.sin(theta),e*np.cos(theta)
    def rhs(t,u):
        x,z,p,w=u;return [p,w,a*a*x+g*z*z,(1+2*g*x)*z]
    def hitx(t,u):return 1-u[0]
    def hitm(t,u):return 1+u[0]
    def hitz(t,u):return 1-u[1]
    for f in [hitx,hitm,hitz]:f.terminal=True;f.direction=-1
    bmin=sqrt(1-2*abs(g)); tmax=asinh(bmin/max(vz,1e-300))/bmin+1
    s=solve_ivp(rhs,(0,tmax),[0,0,vx,vz],events=[hitx,hitm,hitz],method='DOP853',rtol=tol,atol=tol*min(e,1e-3)*.01,max_step=step)
    assert s.success and sum(len(t) for t in s.t_events)==1
    x,z,p,w=s.y;err=max(abs((p*p+w*w-a*a*x*x-z*z)/2-g*x*z*z-e*e/2));maxE=max(maxE,err);assert err<2e-10
    return x[-1],z[-1],s.t[-1]
def root(a,g,e,target,tol=2e-12,step=.08):
    return brentq(lambda th:shot(a,g,e,th,tol,step)[0]-target,-1.5,1.5,xtol=5e-16,rtol=1e-14)
for a in [phi,2.,phi**2,2.25,*rng.uniform(2.2,3.1,2)]:
    for e in [.03,.003]:
        t=asinh(1/e);J=I(a,t)*e*e
        Jq=quad(lambda s:sinh(a*(t-s))/a*(e*sinh(s))**2,0,t,epsabs=1e-10)[0]
        assert abs(J-Jq)<1e-9*max(1,abs(Jq))
        pred=-a*J/(e*sinh(a*t))
        eps=1e-5
        obs=(root(a,eps,e,0)-root(a,-eps,e,0))/(2*eps)
        err=abs(obs/pred-1);maxlin=max(maxlin,err);assert err<2e-5
    print('linear center',a,pred,obs,flush=True)
sets=[('golden_low',phi),('resonant',2.),('golden_high',phi**2),('power',2.25),('random',rng.uniform(2.4,3.0))]
for name,a in sets:
    b=sqrt(1+2*g); rows=[]
    for e in [.03,.003,.0003,.00003]:
        r=np.array([root(a,g,e,t) for t in [-.5,0,.5]])
        assert r[0]<r[1]<r[2]<0 or r[0]<r[1]<r[2]
        u=np.array([root(a,0,e,t) for t in [-.5,.5]])
        T=asinh(b/e)/b
        L1=e/(2*a)*sinh(a*T);L2=.75*g*e*e*I(a,T)
        out=shot(a,g,e,0); assert not(min(L1,L2)>1) or (out[0]>.999999 and out[1]<1)
        width=r[2]-r[0];rows.append((e,r[1],width))
        print('window',name,a,e,'center',r[1],'width',width,'ratio',width/(u[1]-u[0]),'positive bound',min(L1,L2),'zero-angle exit',out[:2],flush=True)
        if e==.00003:
            refined=np.array([root(a,g,e,t,2e-13,.04) for t in [-.5,0,.5]])
            er=max(abs(refined-r))/width;maxref=max(maxref,er);assert er<2e-4
            for t,th in zip([-.5,0,.5],r):
                x,z,_=shot(a,g,e,th);assert abs(x-t)<2e-5 and abs(z-1)<1e-9
    e0,c0,w0=rows[-2];e1,c1,w1=rows[-1]
    print('exponents',name,'center',np.log(abs(c1/c0))/np.log(e1/e0),'width',np.log(w1/w0)/np.log(e1/e0),'uncoupled width exponent',a-1,flush=True)
print('calls',calls,'max absolute energy',maxE,'max scaled refinement',maxref,'max linear relative discrepancy',maxlin,'all assertions passed')
~~~

Manager handoff: independently audit the one-sided extinction theorem, detector-box scope, and derivative versus fixed-g limits. Signed preparations can restore a narrow band numerically. Do not treat this conventional escape counterexample as RH falsification or novel law. Next distinct investigation: determine whether an independently generated physical distribution of signed phase or a symmetry-constrained Hamiltonian (rather than imposed one-sided preparation) eliminates or preserves the phase compensation, with conservation and a measurable discriminator. P1/G1 OPEN. No routine notification. No protected workflow, other lane, prior research or schedule changes.
