# P-U18 asymmetric control — 2026-12-02 UTC

P1 OPEN. Scoped reduced model CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Read AGENTS.md, continuity protocol blob 61459cfddab270c187cf628ed60b84749d290a0c, BOARD blob dc0758a76fd17acfa837bdf9e7b9991b7a1c24dd (M23), U17 at fd9042311ae78b5c62573f1714bdff3632cb0103. During save, discovered existing U18 blob fddef9d9ac7d7870a8b01e0a4c10f8ee5a8efc7b on live branch; that result treats reflection-symmetric quartic/sextic interference and explicitly requests an asymmetric control. This independent experiment supplies that complementary control, not a replacement. No prior files changed. Full earlier transcripts and unrelated Cathedral queue not retrieved. No claim of literature priority.

## Hypothesis and derivation

Can reciprocal nonlinear transfer eliminate U17's preparation-dependent modal actions when reflection symmetry is broken? Test a positive elastic two-coordinate Hamiltonian, with unit masses, time in inverse fundamental angular frequency, common displacement unit Q and energy unit mass*Q²*fundamental angular frequency². Let w=2+delta>0:
 H=(p1²+q1²+p2²)/2 + w²/2 (q2+g q1²/w²)².
The square describes an elastic coordinate with curved equilibrium path, not an exact string-mode overlap derivation. It gives cubic g q1² q2 and its positive quartic completion. In a reflection-symmetric string this cubic is forbidden (see U18); here inversion asymmetry is an explicit physical premise. No external clock, imposed spiral or prime/zeta inputs. Equations q1'=p1, q2'=p2, p1'=-q1-2g q1 q2-2g²q1³/w², p2'=-w²q2-g q1² conserve H exactly. The g=0 null control conserves each independent harmonic action.

Define a=(q1+i p1)/sqrt(2), b=(w q2+i p2)/sqrt(2w), so {a,a*}={b,b*}=-i. In the frame rotating at 1 and 2, retain the slow cubic a² b* and conjugate, coefficient g/(2 sqrt(2w)). For delta=O(g), kappa=g/4+O(g²); leading first-order resonant Hamiltonian
 H_R=delta |b|²+kappa(a² b*+a*² b).
Other cubic monomials oscillate at nonzero integer harmonics and quartic completion is O(g²). On bounded slow-time intervals at fixed amplitude, integrating the fast harmonics by parts (or bounded near-identity averaging transformation) yields O(g) slow-variable error by Gronwall; no infinite-time estimate. Exact only as a reduced model. Weighted action N=|a|²+2|b|² is exactly conserved in H_R by (a,b)->(e^(i alpha)a,e^(2i alpha)b), not exactly in H.

Write y=|b|²/N in (0,1/2), psi=2 arg(a)-arg(b), d=delta/(kappa sqrt(N)), tau=kappa sqrt(N)t. Scaled energy F=H_R/(kappa N^(3/2)) is
 F=d y+2(1-2y)sqrt(y) cos(psi).
Interior phase-locked states have sin(psi)=0 and d=(6y-1)cos(psi)/sqrt(y). For psi=0,
 y(d)=[(d+sqrt(d²+24))/12]², when d<2sqrt(2).
At exact resonance d=0, both branches give y=1/6 and I2/I1=1/4; bare energy ratio E2/E1=1/2. This is independent of coupling strength and total action ONLY at resonance in the leading reduced model. With f=(1-2y)sqrt(y), f''=-1/(4y^(3/2))-3/(2sqrt(y))<0. Hessian at psi=0 has F_yy=2 f''<0, F_psipsi=-2 f<0, mixed zero; strict local maximum, elliptic fixed point. Psi=pi gives strict local minimum. At resonance the reduced canonical bracket has magnitude 1 and Hessian determinant 8, so small-oscillation angular frequency in tau is sqrt(8); physical exchange frequency sqrt(8) kappa sqrt(N) times bare fundamental frequency. No attractor: generic initial states with distinct conserved F cannot converge to this fixed point. Ratio depends continuously on d, including on N at fixed nonzero physical detuning.

Generic nonlinear control: add h |b|^4 in normalized slow Hamiltonian, yielding F_h=F+h y² at N=1. This can arise from a quartic modal restoring term; negative h is local/effective, requiring high-amplitude stabilization in a physical device. At d=0, psi=0, y=1/6, derivative becomes h/3, so the special locked ratio is lost for every nonzero h. General power shift h y^m (m>1) yields h m (1/6)^(m-1). No fitting. The U17 weak-loading formula would give conditional r=b(2pi)/(2b(pi)) at I2/I1=1/4, and separation arccos(1/(4r))/pi, still material-dependent (1/3 for constant b). No self-consistent moving-junction solution; the actual string's detuning must be derived. No independently generated logarithmic or arithmetic spectrum; 1:2 was a bare linear hypothesis.

## Executed numerical results

Local Python NumPy/SciPy DOP853 sandbox, exit 0, no lab or CI. 29 integrations: 5 reduced locked, 5 full locked, 1 tolerance refinement, 8 seeded random reduced preparations, 4 quartic controls, 3 paired full/reduced random preparations. At d=-2,-1,0,1,2, reduced y=.0752360383,.1111111111,.1666666667,.25,.3692084062; action ratios .0885621722,.1428571429,.25,.5,1.4114378278. Exact locked excursions below 8e-16. Random reduced finite-time means .175064 to .312787, global observed min .00053598, max .483368. At g=.04,.02,.01 and d=0 full mean y=.1650646055,.1658678700,.1662683360; min/max (.15531123,.17382267),(.16099374,.17026922),(.16383132,.16847432). Approximate action drift .02507275,.01239088,.00615934 is consistent with O(g) micromotion, not exact action conservation. At g=.02, d=-2,+2 full means .0751477009,.3690508731. Max full relative energy error <2.31e-7. Refined g=.02,d=0 mean .1658678757, min .1609937477, max .1702692151, relative energy drift 5.9068761e-10. Quartic h=-2,-.5,.5,2 starting at unperturbed lock gives mean y=.13539118,.15618606,.17914429,.27079194. Reduced action/energy errors below 6e-15. Full random (y,phase)=(.08,.8),(.35,1.6),(.25,-2.2) means .21313584,.34132666,.22714228 versus reduced .21605155,.35674414,.22732845. Near-separatrix case .35,1.6 has substantial endpoint disagreement (full .06202 versus reduced .30833), so finite-g trajectory agreement is limited. All finite-horizon results, not thermalization.

Physical discriminator: independently characterize quadratic equilibrium shift of second coordinate, prepare near-locked oscillations, vary detuning at fixed total bare action, measure population ratio and exchange frequency, compare parity-symmetric, uncoupled, Duffing and random-phase controls. No universal attraction in a closed low-loss device. Actual coupling overlap and apparatus uncalculated.

## Reproduction (executed source)

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import sqrt

def locked(d):
    return ((d+sqrt(d*d+24))/12)**2

def full(g,d,y,phase=0.,N=1.,tol=2e-9):
    kap=g/4; delta=d*kap*sqrt(N); w=2+delta
    I1=N*(1-2*y); I2=N*y
    init=[sqrt(2*I1),sqrt(2*I2/w)*np.cos(phase),0.,sqrt(2*I2*w)*np.sin(phase)]
    def rhs(t,z):
        q,x,p,v=z
        return [p,v,-q-2*g*q*x-2*g*g*q**3/w**2,-w*w*x-g*q*q]
    t=np.linspace(0,10/(kap*sqrt(N)),6001)
    sol=solve_ivp(rhs,(0,t[-1]),init,t_eval=t,method='DOP853',rtol=tol,atol=tol*.01,max_step=.35)
    assert sol.success
    q,x,p,v=sol.y
    a=(q+1j*p)/sqrt(2); b=(w*x+1j*v)/sqrt(2*w)
    A=abs(a)**2; B=abs(b)**2; C=A+2*B; Y=B/C
    H=(p*p+q*q+v*v)/2+w*w*(x+g*q*q/w**2)**2/2
    return np.mean(Y),np.min(Y),np.max(Y),np.max(abs(C/N-1)),np.max(abs(H/H[0]-1)),Y[-1]

def reduced(d,y,phase=0.,h=0.):
    a0=sqrt(1-2*y); b0=sqrt(y)*np.exp(1j*phase)
    def rhs(t,z):
        a,b=z
        return [-1j*2*a.conjugate()*b,-1j*(d*b+a*a+2*h*abs(b)**2*b)]
    t=np.linspace(0,10,6001)
    sol=solve_ivp(rhs,(0,10),[a0+0j,b0],t_eval=t,method='DOP853',rtol=2e-11,atol=2e-13,max_step=.025)
    assert sol.success
    a,b=sol.y; A=abs(a)**2; B=abs(b)**2; C=A+2*B; Y=B/C
    H=d*B+2*np.real(a*a*b.conjugate())+h*B**2
    return np.mean(Y),np.min(Y),np.max(Y),np.max(abs(C-1)),np.max(abs(H-H[0])),Y[-1]

if __name__=='__main__':
    print('locked reduced: d,y,I2/I1,mean/min/max,action err,energy err,last')
    for d in [-2.,-1.,0.,1.,2.]:
        y=locked(d); z=reduced(d,y); print(d,y,y/(1-2*y),*z); assert max(abs(z[1]-y),abs(z[2]-y))<1e-9
    print('full locked: g,d,y,mean/min/max,action err,energy relative err,last')
    for g,d in [(.04,0),(.02,0),(.01,0),(.02,-2),(.02,2)]:
        y=locked(d); z=full(g,d,y); print(g,d,y,*z); assert abs(z[0]-y)<.02 and z[4]<2e-5
    y=locked(0); z=full(.02,0,y,tol=2e-11); print('refined',*z); assert z[4]<2e-7
    print('seeded reduced random preparations and quartic controls: y,phase,h,mean/min/max,action err,energy err,last')
    rng=np.random.default_rng(20261202)
    for y,phase,h in [(float(rng.uniform(.04,.44)),float(rng.uniform(-np.pi,np.pi)),0.) for _ in range(8)]+[(1/6,0.,h) for h in [-2.,-.5,.5,2.]]:
        z=reduced(0,y,phase,h); print(y,phase,h,*z); assert z[3]<1e-8 and z[4]<1e-8
    print('full random initial phase controls: y,phase,full,averaged')
    for y,phase in [(.08,.8),(.35,1.6),(.25,-2.2)]:
        a=full(.02,0,y,phase); b=reduced(0,y,phase); print(y,phase,a,b); assert a[4]<2e-5
    print('uncoupled control exact: each I constant; no conversion for arbitrary initial populations')
~~~

## Manager handoff / resume

Audit g/4, phase-space Hessian, exact action conservation of reduced model vs approximate full action. This is the asymmetric control complementary to the existing symmetric U18 cancellation result. Both show ordinary material- and preparation-dependent conversion, not intrinsic arithmetic selection. Recommend retiring these particular two-mode cavity mechanisms as primary arithmetic generators. Next use a distinct native physical system or derive three-mode spatial overlaps as U18 requests only if that produces a discriminating new prediction; do not repeat two-mode sweeps. Manager alone edits BOARD. No user-facing notification recommended. No fundamental physical law or RH proof claimed; preserve previous evidence.
