# PCE92 — self-consistent global vortex tail, material counterexample and local inertia response
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped derivation and local checks; P1/G1 OPEN. Manager audit requested. Previous PCE91 commit dae9484b4296c0d593ec00bc43aeb7f26ab580df fetched. Root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CONE_ENERGY 66f5f61a, BOARD 1cd99bc5 (M96) read; M96 specifically assigns protected ratio inertia derivative. Latest existing CI summary ec4544d0, 18:36:39 UTC, 708c89b PASS, not this experiment. Full historical/auxiliary reconciliation incomplete. No old gates, workflows, schedules or board changes.
 
## Independent physical origin, and why topology alone is insufficient
Use global complex scalar field in 2+1 dimensions, real two-component kinetic energy density 1/2(|psi_t|²+|grad psi|²), potential U(|psi|), all in dimensionless units (field vacuum amplitude, length reference ell, time ell/c, energy density corresponding stiffness times vacuum amplitude²/ell²). Winding n is an integer prepared by the boundary topological sector, not prime data. The finite disk energy is positive and conserved for fixed boundary; infinite-plane static vortex background has logarithmically divergent energy, so only local perturbation energy and large-aperture limits are claimed. No autonomous formation from generic initial conditions, no gauged vortex equivalence. Existing global-vortex massive bound modes are known: Blanco-Pillado et al., JCAP 10 (2021) 047, https://doi.org/10.1088/1475-7516/2021/10/047 and https://arxiv.org/abs/2107.02215. This is an extension/control of that conventional model, not discovery of vortices or their tower.

Stationary psi=f(r) exp(i n theta) obeys f''+f'/r-n² f/r²=U'(f), f(0)=0, f(infty)=1. On regular positive branch, standard asymptotic expansion (assume smooth branch with vacuum limit; linear massive homogeneous growing solution excluded) f=1+a/r²+d/r⁴+O(r^-6), D=U''(1)>0, a=-n²/D, d=((4-n²)a-U'''(1)a²/2)/D. Radial real amplitude sector is invariant at linear order, with mass operator r dr, stiffness L=-d²/dr²-r^-1 d/dr+n²/r²+U''(f). Thus its threshold potential is D-A/r²+O(r^-4), A=n²(U'''(1)/D-1). Flat dr transformation u=sqrt(r)v adds -1/(4r²). No inverse-square potential inserted into scalar action: it follows from angular gradient and vacuum response. But even winding, vacuum mass and wave speed fixed do not select A. For U= (f²-1)²[1+b(f²-1)+c(f²-1)²]/4, D=2, U'''(1)=6+12b, A=n²(2+6b). Choose c=b²+1/4 or b=c=0. U>=0, U'(f)=f y (1+1.5b y+2c y²), y=f²-1; the bracket positive by discriminant. Positive radial Hessian: integration by parts with L0 f=0, L0=-d²-r^-1 d+n²/r²+U'(f)/f gives <v,L0 v>=integral r f² |(v/f)'|² dr. Remaining potential U''-U'/f=2 f²(1+3b y+6c y²)>0 away from core (positive bracket by discriminant). For fixed boundary perturbations and regularity, boundary terms vanish. This certifies radial linear positivity only, not all angular sectors (n=2 may split).

At threshold lambda=D, x=log r, v_xx+[A+O(exp(-2x))]v=0. For A>0, variation of constants after conjugating by bounded free oscillatory evolution gives invertible limiting coefficient map (integrable perturbation); nonzero solution approaches nonzero sinusoid with frequency nu=sqrt(A), derivative also converges. Successive zeros x_j have differences pi/nu+o(1); via Sturm oscillation infinitely many eigenvalues below D in infinite radial problem. A<0 instead gives nonoscillatory tail by comparison with v_xx=k(x)v, k>0 (two zeros impossible by multiplying by v and integrating); finite bound count. This directly removes the ladder at fixed n=1 and D=2 by choosing b< -1/3 with c positive as above. No arithmetic fitting. The critical radial zero separation is an aperture ratio exp(pi/nu), not physical time frequency. For A>0, finite disk threshold crossings at Dirichlet aperture R_j=exp(x_j) are physical eigenvalue crossings of the vacuum gap in an otherwise fixed background; approximate for re-equilibrated disk with controlled amplitude boundary. PCE91 contrast formula concerned exact exterior inverse square; its extension to this asymptotic tail is not used as a proved result here.

## Exact independent inertia derivative
Add positive localized ring kinetic term eta v_t(r0)^2/2 per unit azimuth (same term in full scalar kinetic energy leaves stationary equation unchanged). At fixed lambda=D, log-coordinate jump v_x(x0+)-v_x(x0-)=-eta D v(x0). Left solution regular and independent of eta. For w=partial_eta v, W=v w_x-v_x w is conserved outside ring and jumps from zero to -D v(x0)^2. At a simple threshold zero x_j, W=-v_x w and implicit differentiation yields
 d log R_j/d eta = -D v(x0)^2 / v_x(x_j)^2.
Signed response is negative, and tends to the same constant across large j by oscillatory asymptotic. Individual aperture crossings shift under independent inertia, but adjacent asymptotic aperture ratios are protected; no protection against b variation. Independent calibration of bulk vacuum mass, third derivative of local energy and winding predicts both presence/absence of ladder and aperture ratio, while a localized loading ring only shifts phase asymptotically. Physical test: amplitude-selective spectroscopy in a finite global-order-parameter film, fixed radial boundary, sweep independently calibrated local nonlinear susceptibility and ring inertia; monitor threshold-crossing radii, not arbitrary spectral peaks. Goldstone screening, finite boundaries, nonaxisymmetric coupling, damping and nonlinear decay can invalidate the ideal test.

## Executed local numerical experiment
9 self-consistent profile BVPs plus 3 refinements, corresponding threshold ODEs and finite disk radial eigenspectra; 27 loaded threshold ODE integrations plus 9 left segments (7 positive-A primary cases + 2 positive-A refinements). Random b controls seed 921205. The first attempt at BVP through r=20000 failed with max mesh nodes; repaired by matching at r=120 (refinement 180) to the explicitly stated two-term asymptotic. Thus the far-tail integration is hybrid, not independent validation of the tail there; coefficient measured directly from BVP at r=30,50,80,100. Finite disk eigensolver uses h=.05, R=500, not continuum error enclosure; refinements vary BVP tolerance and matching radius only. Core starts at r=.01 for threshold ODE with leading regular data; no core convergence claim. All final assertions passed. Largest absolute tail discrepancy at r=100 is .002404; maximum last log-spacing relative discrepancy 7.388e-5 (including case whose preceding zero is r=17, which was not subject to assertion); maximum scaled inertia finite difference discrepancy 1.4671e-6. Representative results:
- n=1,b=c=0: A=2, last log-spacing 2.22143367 vs 2.22144147; finite-disk squared frequencies 1.62655239,1.99591818,1.99995380. Last inertia derivative -.35747393 vs -.35747465.
- n=1,b=-.5,c=.5: A=-1, no threshold zeros to 10000 and no subgap eigenvalues in sampled disk. No claim absence at all apertures solely from numerics.
- n=1,b=-.25,c=.3125: A=.5, last spacing 4.44255472 vs 4.44288294, finite disk eigenvalue 1.99390720.
- n=1,b=.25,c=.3125: A=3.5, last spacing 1.67925075 vs 1.67925191; last inertia derivative -.36031094 vs -.36031143.
- n=2,b=c=0: A=8, last spacing 1.11072063 vs 1.11072073; radial sector only.
- randomized b=.00344202,-.05471312,-.18288165,-.44157014 gave A=2.02065214,1.67172131,.90271012,-.64942087, respectively; last log spacings 2.21005799,2.42978482,3.30655112,none. Negative case no finite disk subgap eigenvalues.
Parameters selected by investigator, no fit. Random controls are nonlinear material variations, not random spatial profiles; generic polynomial nonlinearities generate the same power tail or its sign reversal. No prime/zeta modes, no laboratory verification, no autonomous vortex nucleation, no full angular stability, no fresh CI or independent audit. Scope: direct material counterexample to topology-only spectral selection within conventional global vortex physics, not broad decisive falsification of RH-as-physics.

Replay (local Python NumPy/SciPy; first failed large-aperture BVP described above, final replay):
~~~python
import numpy as np
from scipy.integrate import solve_bvp,solve_ivp
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(921205)
def calc(n,b,c,rtol=2e-8,R=1e4,Rb=120):
    D=2.; A=n*n*(2+6*b)
    def up(f):
        y=f*f-1;return f*y*(1+1.5*b*y+2*c*y*y)
    def upp(f):
        y=f*f-1;return y*(1+1.5*b*y+2*c*y*y)+2*f*f*(1+3*b*y+6*c*y*y)
    a=-n*n/D; d=((4-n*n)*a-(6+12*b)*a*a/2)/D
    def asym(r):return 1+a/r**2+d/r**4
    x=np.linspace(np.log(1e-5),np.log(Rb),1400);r=np.exp(x)
    f=(r/np.sqrt(r*r+n*n))**n
    sol=solve_bvp(lambda x,z:np.vstack((z[1],n*n*z[0]+np.exp(2*x)*up(z[0]))),lambda l,h:np.array([l[1]-n*l[0],h[0]-asym(Rb)]),x,np.vstack((f,n*f*n*n/(r*r+n*n))),tol=rtol,max_nodes=30000)
    assert sol.success,sol.message
    def profile(x):
        return np.where(np.asarray(x)<=np.log(Rb),sol.sol(np.minimum(x,np.log(Rb)))[0],asym(np.exp(x)))
    sample=np.array([30,50,80,100]);fs=profile(np.log(sample));tails=sample**2*(D-upp(fs))-n*n
    assert max(abs(tails[-2:]-A))<.04,(n,b,c,tails,A)
    def ode(x,z):
        f=profile(x);return [z[1],(n*n+np.exp(2*x)*(upp(f)-D))*z[0]]
    def event(x,z):return z[0]
    ev=solve_ivp(ode,(np.log(.01),np.log(R)),[1.,n],rtol=rtol,atol=rtol*.01,max_step=.025,events=event)
    assert ev.success
    zeros=ev.t_events[0]; spacings=np.diff(zeros); last=spacings[-1] if len(spacings) else np.nan
    if A>0:
        expect=np.pi/np.sqrt(A);err=abs(last/expect-1) if len(spacings) else np.nan
        if len(spacings) and np.exp(zeros[-2])>30:assert err<.004,(zeros,last,expect,err)
    else: expect=np.nan;err=np.nan;assert not np.any(zeros>np.log(50))
    h=.05;rr=np.arange(h,500,h);f=profile(np.log(rr))
    diag=2/h**2+(n*n-.25)/rr**2+upp(f);off=np.full(len(rr)-1,-1/h**2)
    eig=eigh_tridiagonal(diag,off,select='v',select_range=(0,2),eigvals_only=True)
    assert np.all(eig>0)
    print('case',n,b,c,'A',A,'tail',tails,'zeros',np.exp(zeros),'spacing',last,'expected',expect,'err',err,'eigs',eig,'detunings',2-eig,flush=True)
    if A>0:
        x0=np.log(2.)
        left=solve_ivp(ode,(np.log(.01),x0),[1.,n],rtol=rtol,atol=rtol*.01,max_step=.025)
        u,v=left.y[:,-1]
        def loaded(eta):
            z=solve_ivp(ode,(x0,np.log(R)),[u,v-D*eta*u],rtol=rtol,atol=rtol*.01,max_step=.025,events=event)
            assert z.success
            return z.t_events[0],z.y_events[0][:,1]
        zz,sl=loaded(.15);zp,_=loaded(.15001);zm,_=loaded(.14999)
        assert len(zz)==len(zp)==len(zm)
        if len(zz):
            deriv=(zp-zm)/.00002;pred=-D*u*u/sl**2
            de=np.max(abs(deriv-pred)/(1+abs(pred)));assert de<2e-5,de
            print('inertia',len(zz),'last log radius derivative',deriv[-1],'pred',pred[-1],'error',de,flush=True)
    return np.array([tails[-1],last]),eig
cases=[(1,0,0),(1,-.5,.5),(1,-.25,.3125),(1,.25,.3125),(2,0,0)]+[(1,float(b),float(b*b+.25)) for b in rng.uniform(-.6,.6,4)]
results=[calc(*a) for a in cases]
for j in [0,1,3]:
    r,e=calc(*cases[j],rtol=2e-9,Rb=180)
    prev,ep=results[j];assert abs(r[0]-prev[0])<1e-5;assert len(e)==len(ep) and np.max(abs(e-ep),initial=0)<1e-6
    if np.isfinite(r[1]):assert abs(r[1]-prev[1])<1e-5
print('FINAL',len(cases),'profiles + 3 refinements')
~~~

RESUME HERE: Manager audit of tail sign, radial Hessian and ring derivative. Next concrete step: examine whether any exact symmetry or Ward identity fixes the dimensionless ratio U'''(1)/U''(1) independently of microscopic material variation, or whether gauge screening removes the tail; use a reciprocal field control and an independent readout. Do not repeat generic vortex profile sweeps. No routine user notification warranted; earlier research unchanged.