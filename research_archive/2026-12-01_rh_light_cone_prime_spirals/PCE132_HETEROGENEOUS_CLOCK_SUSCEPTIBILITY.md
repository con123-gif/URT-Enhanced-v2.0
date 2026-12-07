# PCE132 — heterogeneous conservative clocks: periodic continuation and susceptibility
2026-12-07. Exact conditional mechanics / physical identification pending; numerical orbit existence and continuation only. P1/G1 OPEN. Manager audit requested. No routine notification.

Preflight: AGENTS.md, PCE131_SHARED_MEDIATOR_TRANSVERSE_STABILITY.md (reported commit e3c663335e17ac1d4a6666a2e2e6d6280337b234; complete content read), BOARD.md opening, CONE_ENERGY.md opening (66f5f61a), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, native CI summary d1e60414 (2026-12-07 12:44:25 UTC, PASS at 5078277, not this certificate). Dedicated lane overrides native queue. Prior PCE131 establishes transverse stability is separate from longitudinal stability for identical clocks. This run tests whether slightly different material frequencies admit same-period rotations and whether the physical phase defect follows from an independently derived susceptibility. Full historical transcripts and board reconciliation not checked. No claim of literature novelty.

## Exact mechanical response
Use the PCE131 Hamiltonian with two pendulum coefficients 1+d and 1-d:
H=(p1²+p2²)/2+(1+d)(1-cos q1)+(1-d)(1-cos q2)+Y²+w²y²+eps*y*(2+cos q1+cos q2).
Here y=x/sqrt(2), Y=ydot; canonical mediator momentum for y is 2Y. Unit masses and energy/time units as PCE131. Hamiltonian is autonomous; d dimensionless, |d|<1, w in units of inverse small-angle time. The sum barrier remains 4, so at a common barrier crossing absolute energy can be held fixed across detuning. Set Q=(q1+q2)/2 and eta=(q1-q2)/2. Exact equations:
Q''=-(1-eps*y)sin Q cos eta-d cos Q sin eta,
eta''=-(1-eps*y)cos Q sin eta-d sin Q cos eta,
y''=-w²y-eps*(1+cos Q cos eta).
If d!=0, exact synchrony eta=0 throughout a rotation is impossible. But a periodic relative phase lag is possible; this is not dissipative phase locking.

At d=0 use a synchronous rotating periodic orbit q(t),y(t) from PCE131, with q(0)=-pi, q(T/2)=0, q(T)=pi and Y(0)=Y(T/2)=0. Under exchange of the clocks d changes sign, so for a locally unique smooth reversible continuation with fixed total energy Q,y,T are even in d, eta is odd. First derivative r=partial_d eta at zero obeys
r''+k(t)r=-sin q(t), k=(1-eps*y)cos q.
With p=qdot>0, write r=p u. Exact equation for susceptibility: (p² u')'+eps*p*Y*sin q*u=-p*sin q. The forcing is physically measurable and independent of arithmetic. The PCE131 homogeneous Hill monodromy N has determinant one. General periodic forcing gives (I-N) v=g, where g is the terminal state of the zero-initial-data forced equation. Hence invertibility if trace N !=2; no positivity or energy condition alone guarantees this. Near trace 2 the response is not necessarily divergent: forcing projection matters. For the reversible preparation with r(0)=0 and half-time r(T/2)=0, set b=r'(0)=-g_half[0]/M_half[0,1], if denominator nonzero. Reflection of time and simultaneous sign of the lifted angles about the midpoint gives the full periodic response. To obtain nonlinear periodic orbits use two unknowns (initial mediator amplitude X and initial half momentum difference a); impose eta=Y=0 at mean-angle section Q=0. This produces the other half by reversibility of the autonomous equations. Local implicit-function existence is conditional on nonsingular half-section Jacobian. Numerical roots are not interval certified.

Independent comparator: uncoupled unit pendulum separatrix centered at zero is q(t)=4 arctan(exp(t))-pi. For a squared-frequency change 1+d its centered trajectory is q(sqrt(1+d)t), so the linear half-angle response to opposite detunings is t sech(t). Its maximum absolute value C=0.6627434193491816, from t tanh(t)=1 at t=1.199678640257734. This is a local isolated-passage comparator, NOT a theorem about the full coupled periodic orbit or its infinite-time stability. It was evaluated after the run, without fitting.

## Executed results
Local container Python NumPy/SciPy, DOP853. eps=.001; D=8; A(w)=2*pi²*w²/sinh²(pi*w/2); total H=4+2eps² A D. Initial y=eps sqrt(2A)*X/w, Y=0, p1=pbar+a,p2=pbar-a, pbar²=2eps² A(D-X²)-a². All detuning comparisons at each fixed w use identical absolute H; cross-w comparisons retain normalized rather than absolute energy. Uniform, geometric and seeded random four-point frequency grids [.6,2]; 41 X bracket points per w. 17 synchronous preparations (15 distinct, two endpoint duplicates), 34 nonlinear detuned periodic shooting experiments (30 distinct). d=1e-7,1e-6. Maximum periodic linear forced closure residual 1.633e-10; |b| in [.005297,.027347]. At d=1e-7 max relative momentum susceptibility discrepancy 8.438e-8; at d=1e-6 2.607e-8. Max full orbit closure norm 2.932e-10, max energy drift 6.462e-12, max half-section residual 1.417e-12. Observed peak |eta|/d across all tests in [.6625385,.6627357], within .000205 of the independent isolated-separatrix prediction (about .031% relative). Sampled peak over 501 evenly spaced physical times; not a certified supremum. At w=.6 the transverse-unstable base orbit (trace 2.00259266) nevertheless admits a numerically periodic detuned preparation with small phase lag, so existence and dynamical stability must be kept separate. The d=0 transverse trace across preparations ranged from -7.59758 to 6.28106. No generic arithmetic frequency scale appeared or was encoded. These are very small detunings, not a finite coherence boundary or proof of stability under mismatch; no perturbed-orbit monodromy or laboratory data here. Initial conditions, frequency grids, d, energy normalization and tolerances investigator-selected without fitting. No independent audit, interval certification or CI for this certificate. No RH-specific physical law established.

Physical prediction for a laboratory conservative pendulum pair with a shared elastic mediator: adjust initial momenta at fixed sum energy to make both rotations periodic; for small opposite fractional stiffness shifts d, near a separatrix and in the weak-mediator regime the measured maximum half-angle lag should be close to .663 |d| radians on the tested branch. Compare isolated pendulum passages and measure period, initial momentum split and total energy drift separately. A phase-matched periodic preparation need not be stable; measure perturbation monodromy independently. This is a conditional conventional-mechanics prediction, not evidence for RH.

## Replay (executed in local container)
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,root
E=.001; D=8

def A(w):return 2*np.pi**2*w*w/np.sinh(np.pi*w/2)**2

def section(X,w,end=0,tol=2e-11,vari=False):
    c=np.sqrt(2*A(w))
    def f(q,z):
        x,Y,t=z[:3];v=2*np.cos(q/2)**2
        p2=2*(v+E*E*A(w)*(D-x*x-Y*Y)-E*E*c*x*v/w)
        if p2<=0:raise ValueError('turning point')
        p=np.sqrt(p2); y=E*c*x/w
        dz=np.array([w*Y,-w*x-v/c,1])/p
        if not vari:return dz
        J=np.array([[0,1],[-(1-E*y)*np.cos(q),0]])/p
        return np.r_[dz,(J@z[3:7].reshape(2,2)).ravel(),J@z[7:9]+[0,-np.sin(q)/p]]
    z0=np.r_[X,0,0,np.eye(2).ravel(),0,0] if vari else [X,0,0]
    s=solve_ivp(f,(-np.pi,end),z0,method='DOP853',rtol=tol,atol=tol*.05)
    assert s.success
    return s.y[:,-1]

def shoot(w,X,a,d,tol=2e-12,full=False):
    c=np.sqrt(2*A(w));y=E*c*X/w
    pbar=np.sqrt(2*E*E*A(w)*(D-X*X)-a*a)
    z0=np.array([-np.pi,pbar+a,-np.pi,pbar-a,y,0.])
    def f(t,z):
        q1,p1,q2,p2,y,Y=z
        return [p1,-(1+d-E*y)*np.sin(q1),p2,-(1-d-E*y)*np.sin(q2),Y,-w*w*y-E*(2+np.cos(q1)+np.cos(q2))/2]
    def ev(t,z):return (z[0]+z[2])/2-(np.pi if full else 0)
    ev.terminal=True;ev.direction=1
    s=solve_ivp(f,(0,80),z0,events=ev,method='DOP853',rtol=tol,atol=tol*.05,dense_output=True)
    assert s.success and len(s.t_events[0])==1
    z=s.y[:,-1];T=s.t[-1]
    if not full:return np.array([(z[0]-z[2])/2,z[-1]/(E*c)])
    zz=s.sol(np.linspace(0,T,501));q1,p1,q2,p2,y,Y=zz
    h=(p1*p1+p2*p2)/2+(1+d)*(1-np.cos(q1))+(1-d)*(1-np.cos(q2))+Y*Y+w*w*y*y+E*y*(2+np.cos(q1)+np.cos(q2))
    err=np.linalg.norm(z-z0-np.array([2*np.pi,0,2*np.pi,0,0,0]))
    return T,err,np.max(abs(h-h[0])),np.max(abs(q1-q2))/2

def run():
    rng=np.random.default_rng(132);records=[]; tests=[]
    for name,ws in [('uniform',np.linspace(.6,2,4)),('power',np.geomspace(.6,2,4)),('random',rng.uniform(.6,2,4))]:
      for w in ws:
        xs=np.linspace(-.94*np.sqrt(D),.94*np.sqrt(D),41);vals=[section(x,w)[1] for x in xs]
        for l,r,u,v in zip(xs[:-1],xs[1:],vals[:-1],vals[1:]):
          if u*v>=0:continue
          X=brentq(lambda x:section(x,w,tol=2e-12)[1],l,r,xtol=1e-13)
          z=section(X,w,tol=2e-12,vari=True);M=z[3:7].reshape(2,2);b=-z[7]/M[0,1]
          f=section(X,w,end=np.pi,tol=2e-12,vari=True);N=f[3:7].reshape(2,2);g=f[7:9];periodic_err=np.linalg.norm((N-np.eye(2))@np.array([0,b])+g)
          rec=(name,w,X,b,np.trace(N),periodic_err);records.append(rec);print('base',rec,flush=True)
          for d in [1e-7,1e-6]:
            pscale=E*np.sqrt(2*A(w)); fun=lambda z:shoot(w,z[0],z[1]*pscale,d)
            s=root(fun,[X,d*b/pscale],tol=1e-10); residual=np.linalg.norm(fun(s.x));assert residual<1e-7
            Xd,ad=s.x[0],s.x[1]*pscale
            T,err,drift,eta=shoot(w,Xd,ad,d,tol=2e-13,full=True)
            re=abs(ad/d-b)/max(abs(b),1e-12)
            tests.append((d,re,err,drift,eta,abs(Xd-X),residual));print('test',d,re,err,drift,eta,abs(Xd-X),residual,flush=True)
    print('summary',len(records),len(tests),max(r[-1] for r in records),min(abs(r[3]) for r in records),max(abs(r[3]) for r in records),flush=True)
    for d in [1e-7,1e-6]:
      t=np.array([r[1:] for r in tests if r[0]==d]);print('max',d,t.max(axis=0),flush=True)
    assert max(r[2] for r in tests)<1e-6 and max(r[3] for r in tests)<1e-9
    assert max(r[1] for r in tests if r[0]==1e-7)<.01
if __name__=='__main__':run()
```
RESUME HERE: continue reversible periodic branches to finite stiffness detuning, holding absolute energy fixed within each continuation; use full 6-dimensional variational monodromy to distinguish existence from stability, and test whether first loss occurs at an energy-accessibility boundary or a dynamical bifurcation. No manager-board, schedule, old research, physical gate or protected workflow changes.
