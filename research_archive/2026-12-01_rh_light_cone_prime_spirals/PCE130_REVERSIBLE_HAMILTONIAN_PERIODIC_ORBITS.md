# PCE130 — reversible full Hamiltonian periodic orbits and stability under detuning
2026-12-07. Exact conditional stability identity: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; numerical orbit evidence, not interval-certified. P1/G1 OPEN. Manager audit requested. No routine notification.

Preflight: root AGENTS.md a45bff80, BOARD.md 93da496a (opening), PCE129_LONG_HORIZON_HAMILTONIAN_RETENTION.md 8023ce08 (complete; reported commit e3c4c25f9c42a926a2ba2e09b9029a4e1434250b), CONE_ENERGY.md 66f5f61a, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (openings). PCE129 demonstrated finite 64-pass retention, not invariant islands. Current conversation recovered; not complete historical reconciliation or fresh CI. User's dedicated project overrides native queue. No prior PCE130 result recovered. No claim of literature novelty.

## Exact full-model section, not the approximate return map
Use PCE129 Hamiltonian H=p²/2+1-cos q+(P²+w²x²)/2+eps*x*(1+cos q). Set A=2*pi²*w²/sinh²(pi*w/2), H=2+eps²*A*D, X=w*x/(eps sqrt(2A)), Y=P/(eps sqrt(2A)), v=1+cos q. On forward branches p>0, energy determines p²=2[v+eps²*A*(D-X²-Y²)-eps²*sqrt(2A)*X*v/w]. Thus d(X,Y)/dq=(wY,-wX-v/sqrt(2A))/p. All times nondimensional as in PCE129; w is frequency ratio. Physical time per crossing is integral dq/p. No prime or zeta information. This is exact energy reduction, not a small-coupling approximation. The Hamiltonian section preserves dx wedge dP, hence dX wedge dY; alternatively divergence of the displayed reduced field is zero by direct differentiation. Restrict to regular crossing trajectories where p stays strictly positive.

Let F be the half-section map q=-pi to 0. Reflection in q combined with time reversal has R(X,Y)=(X,-Y); potential even in q. Consequently full return G=R F^{-1} R F. Every initial state (X,0) such that F(X,0) has Y=0 gives an exact periodic orbit, provided the crossing is regular. Write L=DF at such a solution, det L=1, L=[[a,b],[c,d]]. Then DG=R L^{-1} R L and tr DG=2(ad+bc)=2+4bc. Eigenvalues are reciprocal, elliptic when -1<bc<0, hyperbolic when bc>0 or bc<-1. This is an exact signed stability identity; conservation alone fixes determinant, not trace. At a nondegenerate fixed point tr DG != 2, the implicit function theorem continues the fixed point locally in w and other regular parameters. Its time period is continuous. Neither conservation nor logarithmic return timing imposes an isolated arithmetic period. Area preservation also prevents a regular periodic orbit from attracting a positive-area set: a positive-area subset uniformly entering arbitrarily small neighborhoods would contradict preserved area (pointwise convergence gives such subsets by Egorov on a finite-area set). This does not preclude neutral islands, phase locking, or energy-dependent frequency structure. Ellipticity alone does not prove nonlinear KAM stability.

## Executed experiment (local Python SciPy DOP853)
D=8, eps=.001, 18 prescribed w preparations: six each linear, geometric, seeded uniform random on [.6,2], shared endpoints counted twice. Scan 41 X points in [-.94 sqrt(D),.94 sqrt(D)] at Y=0, bracket sign changes of half-section Y, then solve with Brent; solve variational ODE independently at two tolerances. 28 bracketed roots including duplicate endpoint preparations: 22 elliptic, six hyperbolic. Max refinement differences in X 1.366e-10, trace 2.751e-9; max |det L-1| 2.654e-12. Scan not exhaustive (may miss tangent roots or roots between grid points or outside interval).
At w=1.16 and identical Hamiltonian and energy, two distinct periodic preparations: X=-2.580522592642347, trace 6.230024063867364, period 15.913422761651777; X=-.5344356403088882, trace -1.444373804496520, period 14.163653931611504. Direct full return errors 2.375e-10 and 1.552e-11. Thus same parameters permit distinct recurrence periods and stability; numerical counterexample to unique recurrence period in this model, not a theorem about all physical systems.
Four selected orbit branches (w=.6, 1.16 twice, 2) checked at w and w±.001, holding normalized D and eps fixed (physical H changes with A; not fixed absolute H). All 12 direct full-return errors <2.57e-10 and stability classification unchanged. At w=2 period changes from 16.05530360935695 to 16.04571709237030 across detuning; at w=.6 period changes 13.46225579337923 to 13.46294532077497. Finite differences of full map (8 Jacobians) max discrepancy 4.26e-7 against derived matrix. Six perturbed elliptic trajectories of 64 crossings (initial X displacements .001,.01) give rotation counts per crossing near 0.29074, 0.37845, 0.20333 at w=.6,1.16,2 respectively, predictions .29075172,.37843148,.20325800. Maximum absolute rotation discrepancy <6.81e-5 and maximum displacement/radius 1.517. Hyperbolic branch at w=1.16, displacement 1e-7 along unstable eigenvector, four returns: amplification 6.06752,36.80596,223.23866,1353.94328; eigenvalue modulus 6.065147615. Programmed full-return/rotation/growth assertions all passed. No independent CI, no interval bounds or laboratory results. Energy imposed by exact reduction, not an independent measured conservation test. The model, energy, coupling, grids, selected branches, tolerances and perturbations are investigator-selected, not fitted. This experiment has no zeta or prime comparison because the model already permits continuous nonunique periods; no claim of RH-specific discovery. Finite-time stability does not prove invariant regions. Next: compute physically normalized recurrence action and test whether coupling multiple independently generated cycles creates a parameter-independent observable beyond ordinary phase locking. Manager audit requested via this file.

## Replay (Python, NumPy/SciPy)
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def A(w): return 2*np.pi**2*w*w/np.sinh(np.pi*w/2)**2

def half(X,Y,w,D,e,rtol=2e-10,vari=False):
    a=A(w); c=np.sqrt(2*a); ee=e*e
    def f(q,z):
        x,y=z[:2]; v=2*np.cos(q/2)**2
        p2=2*(v+ee*a*(D-x*x-y*y)-ee*c*x*v/w)
        if p2<=0: raise ValueError('turning point')
        p=np.sqrt(p2); n=np.array([w*y,-w*x-v/c]); vel=n/p
        if not vari:return vel
        dp2=np.array([-4*ee*a*x-2*ee*c*v/w,-4*ee*a*y])
        J=np.array([[0,w],[-w,0]])/p-n[:,None]*dp2[None,:]/(2*p**3)
        return np.r_[vel,(J@z[2:].reshape(2,2)).ravel()]
    z=np.r_[X,Y,np.eye(2).ravel()] if vari else [X,Y]
    s=solve_ivp(f,(-np.pi,0),z,method='DOP853',rtol=rtol,atol=rtol*.1)
    if not s.success:raise ValueError(s.message)
    return s.y[:,-1]

def scan(w,D,e):
    xs=np.linspace(-.94*np.sqrt(D),.94*np.sqrt(D),41)
    vals=[half(x,0,w,D,e)[1] for x in xs]; roots=[]
    for l,r,vl,vr in zip(xs[:-1],xs[1:],vals[:-1],vals[1:]):
        if vl*vr<0:
            x=brentq(lambda x:half(x,0,w,D,e)[1],l,r,xtol=1e-11)
            z=half(x,0,w,D,e,vari=True); L=z[2:].reshape(2,2)
            tr=2+4*L[0,1]*L[1,0]
            x2=brentq(lambda x:half(x,0,w,D,e,rtol=2e-12)[1],l,r,xtol=1e-13)
            z2=half(x2,0,w,D,e,rtol=2e-12,vari=True); M=z2[2:].reshape(2,2)
            tr2=2+4*M[0,1]*M[1,0]
            roots.append((x2,tr2,abs(x-x2),abs(tr-tr2),abs(np.linalg.det(M)-1)))
    return roots

if __name__=='__main__':
    rng=np.random.default_rng(130)
    for profile,ws in [('linear',np.linspace(.6,2,6)),('power',np.geomspace(.6,2,6)),('random',rng.uniform(.6,2,6))]:
      for w in ws:
        r=scan(w,8,.001); print(profile,w,r,flush=True)

def full(z,w,D,e,rtol=2e-11):
    a=A(w); c=np.sqrt(2*a); ee=e*e
    def f(q,v):
        x,y,t=v; u=2*np.cos(q/2)**2
        p2=2*(u+ee*a*(D-x*x-y*y)-ee*c*x*u/w)
        if p2<=0:raise ValueError('turning point')
        p=np.sqrt(p2);return np.array([w*y,-w*x-u/c,1])/p
    s=solve_ivp(f,(-np.pi,np.pi),[*z,0],method='DOP853',rtol=rtol,atol=rtol*.1)
    if not s.success:raise ValueError(s.message)
    return s.y[:,-1]

if __name__=='__main__':
 for w,br in [(0.6,(.5,.8)),(1.16,(-2.63,-2.5)),(1.16,(-.65,-.4)),(2.,(1.3,1.7))]:
    for dw in [-.001,0,.001]:
     v=w+dw; D=8; e=.001
     x=brentq(lambda x:half(x,0,v,D,e,rtol=2e-12)[1],*br,xtol=1e-13)
     z=np.array([x,0.])
     L=half(x,0,v,D,e,rtol=2e-12,vari=True)[2:].reshape(2,2)
     R=np.diag([1,-1]); M=R@np.linalg.inv(L)@R@L; tr=np.trace(M)
     out=full(z,v,D,e); err=np.linalg.norm(out[:2]-z); T=out[2]
     print('DETUNE',w,dw,x,tr,T,err,flush=True); assert err<2e-8
     if dw==0:
      for h in [1e-5,1e-6]:
       jac=np.column_stack([(full(z+h*b,v,D,e)[:2]-full(z-h*b,v,D,e)[:2])/(2*h) for b in np.eye(2)])
       print('JAC',w,x,h,np.max(abs(jac-M)),flush=True)
      eig,vec=np.linalg.eig(M)
      if abs(tr)<2:
       for radius in [1e-3,1e-2]:
        pos=z+np.array([radius,0]); path=[pos-z]
        for k in range(64):
         pos=full(pos,v,D,e)[:2];path.append(pos-z)
        path=np.array(path); angles=np.unwrap(np.angle(path[:,0]+1j*path[:,1]))
        rot=abs(angles[-1]-angles[0])/(2*np.pi*64); theory=np.arccos(tr/2)/(2*np.pi)
        print('ROT',w,x,radius,rot,theory,np.max(np.linalg.norm(path,axis=1))/radius,flush=True)
        assert abs(rot-theory)<.02
      else:
       i=np.argmax(abs(eig)); u=np.real(vec[:,i]); u/=np.linalg.norm(u)
       eps=1e-7; pos=z+eps*u; a=[]
       for k in range(4):
        pos=full(pos,v,D,e)[:2];a.append(np.linalg.norm(pos-z)/eps)
       print('GROWTH',w,x,abs(eig[i]),a,flush=True)
       assert abs(a[-1]/abs(eig[i])**4-1)<.02
```
RESUME HERE: test multi-cycle recurrence actions and observables, not a further one-cycle retention scan. No schedule, prior research, manager board or protected workflow changes.
