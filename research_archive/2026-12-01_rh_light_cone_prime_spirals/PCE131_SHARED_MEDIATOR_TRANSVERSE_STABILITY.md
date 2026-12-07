# PCE131 — two autonomous cycles sharing a conservative mediator
2026-12-07. Exact conditional transverse dynamics: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Numerical evidence only for orbit existence and stability classifications. P1/G1 OPEN. Manager audit requested; no routine notification.

Preflight: AGENTS.md, BOARD.md opening, PCE130_REVERSIBLE_HAMILTONIAN_PERIODIC_ORBITS.md (complete, reported commit d3dec5af7fd89b407883bf532fcd62f17a6ff73f), CONE_ENERGY.md opening (66f5f61a), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd. Current conversation recovered; complete history, latest CI and full board reconciliation not checked. Dedicated research lane overrides native queue. PCE130's symmetric single-cycle return stability does not establish stability when a second cycle interacts through a common field. No literature novelty claim.

## Physical model and signed transverse action
Nondimensional Hamiltonian H = sum_{j=1,2}[p_j²/2+1-cos q_j] +(P²+w²x²)/2+eps*x*(2+cos q1+cos q2)/sqrt(2). Equal unit masses, w positive, no arithmetic inputs. Physical dimensional realization: divide energy by pendulum barrier unit (half the uncoupled barrier) and time by inverse small-angle frequency; x scaled so mediator has unit mass in these units. Choose y=x/sqrt(2), Y=ydot. Then qj''=-(1-eps*y) sin qj and y''=-w²y-eps*(2+cos q1+cos q2)/2. Total H conserved exactly. The invariant synchronous manifold q1=q2=q, p1=p2=p gives H/2 equal to PCE130's single-cycle Hamiltonian with oscillator coordinates y,Y and the same eps,w. A synchronous rotating orbit therefore comes from the prior reversible half-section construction, no matching of zeta frequencies.

Put eta=(q1-q2)/2. Exactly eta''=-(1-eps*y)cos((q1+q2)/2) sin eta. Linearized about synchrony, antisymmetric mediator forcing cancels to first order; eta''+k(t)eta=0, k=(1-eps*y)cos q. This is a separate mode from the longitudinal return map. The Wronskian is conserved, det M=1 for its fundamental matrix over one longitudinal period. Signed transverse instantaneous energy Eperp=(eta_dot²+k eta²)/2 has derivative kdot eta²/2, not zero; the longitudinal energy does not provide transverse coercivity. k changes sign in a regular rotation if 1-eps*y stays positive.

More precisely, p=qdot>0 and p''+kp=eps*ydot*sin q. For eta=p u, the exact linearized equation becomes (p² udot)'=-eps*p*ydot*sin q*u. Hence the relative-clock quadratic action Q=p² udot²/2 + eps*p*ydot*sin q*u²/2 obeys Qdot= -p*pdot*udot² + (eps*p*ydot*sin q)'*u²/2. The sign-changing interaction coefficient, not energy conservation, determines relative-clock stability; at eps=0 the constant u time-shift solution and shear u(t)=u(0)+C int dt/p² yield trace 2. This establishes a testable distinction: even a longitudinal elliptic periodic orbit can fail to synchronize two identical pendula sharing a conservative mediator. In a mechanical implementation measure relative angle and relative angular velocity once per synchronous revolution, and compare against the Hill monodromy calculated from measured q,y. Elliptic classification does not establish nonlinear stability or attraction.

## Executed results (local container, Python NumPy/SciPy)
Use A(w)=2*pi²*w²/sinh²(pi*w/2) as PCE130 normalization, D=8, eps=.001, H=4+2 eps² A D. Exact forward section uses X=w*y/(eps sqrt(2A)), Y=ydot/(eps sqrt(2A)), p²=2[(1+cos q)+eps² A(D-X²-Y²)-eps² sqrt(2A)*X*(1+cos q)/w]. This normalized energy budget changes absolute energy with w. Scan 41 X samples, solve half-section Y(0)=0, refine, then integrate full synchronous section plus transverse variational equation at rtol 2e-10 and 2e-12. Three five-point uniform/geometric/seeded random frequency grids on [.6,2]. 19 bracketed preparations (17 distinct, endpoints duplicated), 10 transverse elliptic, 9 transverse hyperbolic. Maximum determinant error 3.838e-10, full synchronous return error 3.387e-11, trace refinement discrepancy 9.121e-6. At w=.6 the previously longitudinal elliptic PCE130 orbit X=.6397485168 now has transverse trace 2.0025926531, positive growth (approximately 1.0523 per revolution); classification separated from 2 by far more than observed trace refinement difference, not interval certified. At w=1.48016560898, X=2.63865578057, transverse trace 8.84768428092 and unstable multiplier 8.73317843318. At w=1.65, X=-1.85168814989, transverse trace .50335465012. Independent full two-pendulum nonlinear integrations: h=1e-7,1e-8 antisymmetric perturbations, one longitudinal period. Four distinct preparations (two additional duplicate runs because min trace and min absolute trace coincided); max relative vector discrepancy 1.247e-5 and energy drift 2.058e-12. All programmed assertions passed. Model, coupling, energy budget, profile grids, tolerances, selected perturbations investigator-selected without fitting. No prime-specific or golden ratio observable found. Scan not exhaustive; fixed-energy exact reduction does not measure energy drift independently except in full nonlinear integration. No lab, interval certification, fresh CI or independent audit. This is a conditional falsification of inferring transverse stability from single-cycle longitudinal ellipticity, not the RH-as-physics hypothesis.

## Replay (executed in local container)
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def A(w): return 2*np.pi**2*w*w/np.sinh(np.pi*w/2)**2
def section(X,w,D=8,e=.001,end=np.pi,tol=2e-10,trans=False):
    a=A(w); c=np.sqrt(2*a)
    def f(q,z):
        x,Y,t=z[:3]; v=2*np.cos(q/2)**2
        p2=2*(v+e*e*a*(D-x*x-Y*Y)-e*e*c*x*v/w)
        if p2<=0: raise ValueError('turning point')
        p=np.sqrt(p2); y=e*c*x/w
        dz=np.array([w*Y,-w*x-v/c,1])/p
        if not trans:return dz
        J=np.array([[0,1],[-(1-e*y)*np.cos(q),0]])/p
        return np.r_[dz,(J@z[3:].reshape(2,2)).ravel()]
    s=solve_ivp(f,(-np.pi,end),np.r_[X,0,0,np.eye(2).ravel()] if trans else [X,0,0],method='DOP853',rtol=tol,atol=tol*.05)
    assert s.success
    return s.y[:,-1]
def run():
    rng=np.random.default_rng(131); records=[]
    for name,ws in [('uniform',np.linspace(.6,2,5)),('power',np.geomspace(.6,2,5)),('random',rng.uniform(.6,2,5))]:
      for w in ws:
        xs=np.linspace(-.94*np.sqrt(8),.94*np.sqrt(8),41)
        vals=[section(x,w,end=0)[1] for x in xs]
        for l,r,u,v in zip(xs[:-1],xs[1:],vals[:-1],vals[1:]):
          if u*v>=0:continue
          roots=[brentq(lambda x:section(x,w,end=0,tol=t)[1],l,r,xtol=1e-13) for t in [2e-10,2e-12]]
          z,zz=[section(x,w,tol=t,trans=True) for x,t in zip(roots,[2e-10,2e-12])]; X=roots[1]; M=zz[3:].reshape(2,2)
          tr=np.trace(M); det=np.linalg.det(M); err=np.linalg.norm(zz[:2]-[X,0]); diff=abs(tr-np.trace(z[3:].reshape(2,2)))
          records.append((name,w,X,tr,det,err,diff,zz[2],M));print(name,w,X,tr,det,err,diff,zz[2],flush=True)
    print('summary',len(records),sum(abs(r[3])<2 for r in records),max(abs(r[4]-1) for r in records),max(r[5] for r in records),max(r[6] for r in records),flush=True)
    assert max(r[5] for r in records)<1e-7 and max(abs(r[4]-1) for r in records)<1e-6 and max(r[6] for r in records)<1e-5
    def full(r,h):
        name,w,X,tr,det,err,diff,T,M=r; e=.001;c=np.sqrt(2*A(w)); y=e*c*X/w; p=np.sqrt(2*e*e*A(w)*(8-X*X))
        ev,vec=np.linalg.eig(M);v=np.real(vec[:,np.argmax(abs(ev))]);v/=np.linalg.norm(v)
        z=np.array([-np.pi+h*v[0],p+h*v[1],-np.pi-h*v[0],p-h*v[1],y,0.])
        def f(t,z):
            q1,p1,q2,p2,y,Y=z
            return [p1,-(1-e*y)*np.sin(q1),p2,-(1-e*y)*np.sin(q2),Y,-w*w*y-e*(2+np.cos(q1)+np.cos(q2))/2]
        def energy(z):
            q1,p1,q2,p2,y,Y=z
            return (p1*p1+p2*p2)/2+2-np.cos(q1)-np.cos(q2)+Y*Y+w*w*y*y+e*y*(2+np.cos(q1)+np.cos(q2))
        s=solve_ivp(f,(0,T),z,method='DOP853',rtol=2e-13,atol=1e-14,t_eval=np.linspace(0,T,301));assert s.success
        q1,p1,q2,p2=s.y[:4,-1];obs=np.array([q1-q2,p1-p2])/(2*h);pred=M@v
        return np.linalg.norm(obs-pred)/max(1,np.linalg.norm(pred)),np.max(abs(energy(s.y)-energy(z))),np.linalg.norm(obs),np.linalg.norm(pred)
    out=[]
    for r in [min(records,key=lambda r:abs(r[3])),max(records,key=lambda r:r[3]),min(records,key=lambda r:r[3])]:
      for h in [1e-7,1e-8]:
        a=full(r,h);out.append(a);print('full',r[:4],h,a,flush=True)
    print('full maxima',max(x[0] for x in out),max(x[1] for x in out));assert max(x[0] for x in out)<.02 and max(x[1] for x in out)<1e-9
if __name__=='__main__':run()
```
RESUME HERE: investigate the relative-clock action under heterogeneous pendulum masses/frequencies, or directly derive an interaction-dependent stability boundary from the Hill equation rather than scanning more identical preparations. No manager-board, schedule, previous research or protected workflow changes.
