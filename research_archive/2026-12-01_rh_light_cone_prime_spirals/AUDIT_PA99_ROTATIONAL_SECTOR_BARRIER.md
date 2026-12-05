# PA99 — independent M99 audit and rotation-protected spectral memory on a connected energy shell
2026-12-05. REVIEW AGREE for M99 scoped theorem; new conditional classical-model obstruction. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.

Preflight: root AGENTS a45bff80; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (relevant excerpts); BOARD 320b316cb5d28f7c9b64e8116b295dd56105b7d9 M99; PA98 cae39198; AUDIT e667c91f and OBLIGATIONS f1b44be5 searched for centrifugal/angular momentum/virial antecedents. Earlier M79/M88 and PA89 concern open or singular radial rotor dynamics, not this connected-shell spectral moment counterexample. PA13.1 remains a separate boundary-memory warning: fixed-u inverse-moment limit is not uniform spectral visibility. Historical auxiliary files and complete Nov23–Dec1 transcripts not recovered this run; current instructions, prior visible summaries and PA98 recovery note used. Latest separate Cathedral CI 68280918 PASS run 47570960237 at 21:49:08Z, unrelated to this result, physical gates open. No old project registry, workflow, gate, board or schedule edits. No literature novelty claimed.

## M99 analytic review
For H=(p²+v²+k(x)q²)/2+V(x), V=(x²-1)²/4, k>0 smooth, direct reciprocal equations give energy conservation. E<1/4 implies L<=|x|<=U with L=sqrt(1-2 sqrt(E)), U=sqrt(1+2 sqrt(E)); sign is preserved. Energy shell compact and smooth except critical energies (only critical energies 0 and 1/4 because q=p=v=0 at critical points). Liouville measure restricted to each regular component is invariant. For any invariant probability on component with positive <v²>, the Koopman group is unitary and strongly continuous (continuous flow on compact space, continuous functions dense in L²). The observable v is in the generator domain because vdot=-kq is bounded continuous and difference quotients converge uniformly. Its normalized spectral second moment is <k²q²>/<v²>. Stationarity of qv yields <v²>=<kq²>; this is positive, so M2 is a weighted average of k. At any finite window D=int v², B=int kq², A=int k²q², D-B=[qv] endpoints, and A/B stays in the corresponding component's k-range whenever B>0. If D diverges, A/D differs from A/B by O(1/D) since A/B and endpoints bounded. No claim that arbitrary trajectory has nonzero stationary wave variance, a convergent FFT or mixes. L²=4 delta/(1+2 sqrt(E)) for delta=1/4-E, so the lower bound on moment separation is asymptotic to 2k'(0)sqrt(2 delta) when k'(0)>0; not the actual difference or a universal spectral exponent. Accept M99 analytic statements; its trajectory sweep not replayed.

## PA99.1 Connected full shell, inaccessible sectors from a measured Noether charge
Extend M99 by one *freely rotating* degree of freedom theta, conjugate angular momentum J. A slider carries a variable-inertia rotor (I(x)=1+x² in normalized units) and a reciprocal elastic internal oscillator. No external drive or angle dependence:
H=(p²+v²+k(x)q²)/2+(x²-1)²/4+J²/[2(1+x²)].
Hamilton equations: xdot=p, pdot=x(1-x²)+J² x/(1+x²)²-k'(x)q²/2, qdot=v, vdot=-kq, thetadot=J/(1+x²), Jdot=0. Both H and J conserved, rotor work included. Dimensional realization: scale x and q by independently measured length ell, inertia by m ell², energy by E0, physical time by ell sqrt(m/E0), J by ell sqrt(m E0); theta dimensionless. Model coefficients, coupling shape, energies and preparations chosen controls, not fundamental constants.

For E>1/4 the full H=E surface is path connected. Its allowed configuration set is connected: continuously shrink q to zero, move x across the interval V(x)<=E, and vary theta on the circle. For each configuration the momentum fiber is an ellipsoid S² when E exceeds potential, a single point at equality. There is a continuous section p=sqrt(2(E-V-kq²/2)), v=J=0, so connected fibers and that section give path connectedness, including boundary points. This is NOT ergodicity: J is a separately conserved observable.

At fixed J define U_J(x)=V(x)+J²/[2(1+x²)]. If J²>2(E-1/4) and U_J(1)<E then U_J(0)>E. With y=x², dU_J/dy=(y-1)/2-J²/[2(1+y)²], strictly increasing, unique zero y>=1. Consequently exactly two positive roots L,U of U_J(x)=E (L in (0,1), U>1), and both sign components are dynamically inaccessible from the other. At J²=2(E-1/4), x=0 on this reduced energy shell requires p=q=v=0; uniqueness of the invariant solution at x=q=0 prevents any finite-time crossing from x!=0, but the guaranteed moment gap can vanish. For J² below threshold crossing is allowed, not compulsory. At E=.4, J=0, q=v=0 the positive-going bare double-well trajectory crosses; small nonzero q preparations also cross by finite-time continuous dependence, with energy compensated in p. This tests access independently of observed wave spectrum. At E=.4, J=.7, U_J(1)=.1225<E; same total energy and same angular momentum can have either sign preparation. On each invariant component the exact M99 virial and spectral argument applies unchanged. Increasing k on [-U,U] gives disjoint stationary M2 ranges and disjoint finite corrected A/B ranges; flat k gives equal M2 despite blocked transport. Hence even connectedness of the *full* energy shell does not suffice for unique spectral response; the conserved-sector restriction must be checked first. This does not establish nonergodicity within a connected fixed-(H,J) component.

Set eps=J²-2(E-1/4)>0. Expansion U_J(x)=U_J(0)-(1+J²)x²/2+O(x⁴) yields L=sqrt(eps/(1+J²))*(1+O(eps)) for fixed E>1/4 as eps->0+. Moment separation lower bound k(L)-k(-L)~2k'(0)sqrt(eps/(1+Jcrit²)) if k'(0)>0. Not an actual gap in spectral support, nor universal RH exponent; varying rotor inertia changes the charge threshold. No arithmetic data, log clock, fitted parameters, prime frequency selection or zeta encoded.

Physical discriminator: calibrate double-well barrier, rotor inertia versus displacement and reciprocal wave stiffness separately. At total energy above the bare barrier, vary measured conserved rotor spin across Jcrit, prepare both wells with matched E,J and record x crossings, rotor angular speed, wave velocity and acceleration and corrected A/B. With monotone stiffness, above-charge-threshold corrected RMS-squared frequencies must be separated; constant stiffness null control. At zero spin, independently prepared crossing trajectory with small internal excitation tests access. External torque, friction, altered inertia, extra geometry degrees or measurement noise can invalidate ideal assumptions; no laboratory test. This is conventional symmetry reduction, not a fundamental discovery.

## Executed local certificate
Python/NumPy/SciPy in local container, OPENBLAS_NUM_THREADS=1, exit 0. 64 primary reciprocal trajectories, eight tighter-tolerance repeats and three independent crossing controls =75 integrations. Seed 992605. 4 material laws, J=0,.7, E=.4, both sides and four randomized preparations per side, t=40; DOP853. All assertions passed. Max relative energy error 1.7619172787419757e-9; max normalized virial residual 5.661102620045546e-12; max corrected moment refinement discrepancy 1.4018795013726049e-8. Jcrit=.5477225575051662, at J=.7 L=.3737600354176431,U=1.4610338614419833. No crossing at J=.7 in any primary or refined integration. J=0 crossing counts out of eight per law flat/quadratic/quartic/random =2,2,2,3. A/B mean left/right at J=.7: flat 4/4, quadratic 2.13422527/9.94109178, quartic 2.43770787/80.70573250, random 2.57839597/61.31949435. Random coefficients .48155374216508695,.7016202337452442. Three near-threshold root ratio checks L/sqrt(eps/(1+J²))=1.00023674582,1.00000236686,1.00000002385. For q0=0,.01,.05 independently launched at J=0, max x=1.50495672,1.50480811,1.50131842. Finite trajectories only, no convergence of full spectral measures or universal mixing inference. Solver conserves J by exact reduction, not independent numerical verification of an unreduced rotor integrator. No independent CI replay.

Replay of successful calculation:
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
rng=np.random.default_rng(992605)
E=.4
Jc=np.sqrt(2*(E-.25))
a,b=rng.uniform(.2,.8,2)
laws={'flat':(4.,0.,0.),'quadratic':(1.,1.,0.),'quartic':(1.,0.,1.),'random':(1.,a,b)}
seeds=rng.normal(size=(2,4,3));seeds/=np.linalg.norm(seeds,axis=-1,keepdims=True)
def V(x,J):return (x*x-1)**2/4+J*J/(2*(1+x*x))
def bounds(J):
    return brentq(lambda x:V(x,J)-E,0,1),brentq(lambda x:V(x,J)-E,1,2)
def run(law,J,side,seed,rtol=2e-10):
    c,a,b=laws[law]
    def k(x):return c+a*(x+2)**2+b*(x+2)**4
    def kp(x):return 2*a*(x+2)+4*b*(x+2)**3
    x=float(side);p,v,z=seed*np.sqrt(2*(E-V(x,J)));q=z/np.sqrt(k(x))
    y0=[x,p,q,v,0,0,0,0]
    def rhs(t,y):
        x,p,q,v,theta,D,B,A=y
        return p,x*(1-x*x)+J*J*x/(1+x*x)**2-kp(x)*q*q/2,v,-k(x)*q,J/(1+x*x),v*v,k(x)*q*q,(k(x)*q)**2
    sol=solve_ivp(rhs,(0,40),y0,rtol=rtol,atol=rtol*.01,method='DOP853',max_step=.06)
    assert sol.success
    x,p,q,v,theta,D,B,A=sol.y
    H=(p*p+v*v+k(x)*q*q)/2+V(x,J)
    err=np.max(abs(H/E-1));vir=abs(D[-1]-B[-1]-(q[-1]*v[-1]-y0[2]*y0[3]))/D[-1]
    assert err<2e-7 and vir<2e-7
    if J>Jc:
        L,U=bounds(J);lo,hi=sorted([k(side*L),k(side*U)])
        assert np.min(side*x)>=L-1e-7 and lo-1e-7<=A[-1]/B[-1]<=hi+1e-7
    return A[-1]/B[-1],err,vir,bool(np.any(side*x<0)),np.min(side*x)
rows=[];refs=[]
for law in laws:
    for J in [0.,.7]:
        rr=[]
        for i,side in enumerate([-1,1]):
            for seed in seeds[i]:rr.append(run(law,J,side,seed))
        rows.extend(rr)
        print(law,J,'mean',np.mean(np.array(rr)[:,0].reshape(2,4),axis=1),'cross',sum(x[3] for x in rr),'maxerr',max(x[1] for x in rr),'vir',max(x[2] for x in rr))
        if J>.6:
            for i,side in enumerate([-1,1]):
                ref=run(law,J,side,seeds[i,0],2e-12);refs.append(abs(ref[0]-rr[i*4][0]));rows.append(ref)
L,U=bounds(.7)
print('Jc',Jc,'bounds',L,U,'random',a,b,'max err',max(x[1] for x in rows),'max vir',max(x[2] for x in rows),'ref max',max(refs))
assert max(refs)<1e-6
for eps in [1e-3,1e-5,1e-7]:
    J=np.sqrt(Jc**2+eps);L,_=bounds(J)
    ratio=L/np.sqrt(eps/(1+J*J));print('threshold',eps,ratio);assert abs(ratio-1)<.002
def crossing(J,q0):
    x=-1.;v=0.;k=lambda x:1+(x+2)**2
    p=np.sqrt(2*(E-V(x,J))-k(x)*q0*q0)
    def f(t,y):
        x,p,q,v=y;return p,x*(1-x*x)+J*J*x/(1+x*x)**2-(x+2)*q*q,v,-k(x)*q
    z=solve_ivp(f,(0,5),[x,p,q0,v],rtol=1e-11,atol=1e-13,method='DOP853',max_step=.02)
    assert z.success
    return z.y[0].max()
for q0 in [0.,.01,.05]:
    v=crossing(0.,q0);print('crossing control',q0,v);assert v>0
~~~

Manager handoff: accept M99, distinguish connected energy shells from connected joint conserved-charge components. PA99 supplies a charge-calibrated experiment above the bare barrier; do not mistake a hidden Noether sector for spontaneous nonmixing within a fixed sector. Next audit should require a connected joint-invariant shell and independent transport/mixing diagnostic, not a repeat double-well sweep. No substantial fundamental discovery or decisive broad falsification, no user notification. Preserve all earlier work.