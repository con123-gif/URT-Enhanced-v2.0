# PS147 — Continuum torque sign reversal and energy-resolved reciprocal dynamics
2026-12-08. OPEN physical identification; P1/G1 OPEN. Scoped analytic counterexample to universal phase alignment in the PS7/PS146 model, not a falsification of RH-as-physics or an arithmetic-specific discovery.

## Continuity and audit
Read AGENTS, RESEARCH_STATE (91e1c96f excerpt), RESEARCH_LOG (4fccb595 excerpt), RESEARCH_PROTOCOL (ca67d897 excerpt), CONTINUITY_PROTOCOL (61459cfd excerpt), SCATTERING.md PS7 (9a87e999), full prior PS146 (f47384ba43a2bb74afdd5c44e778405e7e319edf), and BOARD tail M159 (540f00d5). Manager still assigns scattering eigenbranch torque. Full historical conversations, native CI and complete research archive search not recovered; no claim of literature novelty. No edits to board, other lanes, prior files, workflows, gates or schedules. Manager audit request: check Green factorization and signs, distinguish sampled discrete energy convergence from continuum dynamics and exact separatrix. This cycle uses investigator-selected shape supports, controls and grid; no measured zeta data, no fitted constants.

## Derive a continuum spatial sign discriminator
Use PS146 metric and energy with a(x)=a0(x)(1+eps[f0(x)cos(theta+q0)+f1(x)cos(theta+q1)]), x in [0,2], Dirichlet ends, periodic theta, length unit ell, time ell/c. Let a0 positive smooth, and f_j smooth nonnegative bumps with ordered disjoint support. Unperturbed ground eigenvalue lambda>0 and positive radial v satisfy -(a0 v')'=lambda a0 v, normalized 2 pi integral a0 v²=1. In harmonic m=1 the operator L=-(a0 d/dx)'+1/a0-lambda a0 is strictly positive as a quadratic form: radial ground-state Rayleigh bound plus positive angular energy. Therefore its Dirichlet Green function is positive; the zero-energy left and right solutions Y_L,Y_R (endpoint values zero, slopes +1,-1 respectively) are positive in the interior. A zero of Y_L before the right endpoint, for example, would contradict strict positivity via extending the truncated solution by zero. Their constant W=a0(Y_L'Y_R-Y_L Y_R')>0, and G(x,y)=Y_L(x)Y_R(y)/W for x<y, with symmetric extension. The factorization is exact for disjoint ordered supports.

The first deformation source is g_j=-a0 f_j' v' in the radial m=1 coefficient (weak form integral a0 f_j(v' w'-lambda v w); integrate by parts with ground equation). The angular inner product of aligned cosines is pi, and general orientations give pi cos(q1-q0). The mixed second-order direct stiffness/mass variations vanish for disjoint supports. Rayleigh perturbation gives the mixed term -2 eps² pi/W times (integral g0 Y_L)(integral g1 Y_R) cos(delta) in lambda(delta). Thus
    D := lim_(eps->0) [omega(pi)-omega(0)]/eps²
       = 2 pi A_L A_R/(sqrt(lambda) W),
    A_L=integral a0 f0 (v'Y_L'-lambda v Y_L),
    A_R=integral a0 f1 (v'Y_R'-lambda v Y_R).
Analyticity near eps=0 follows from simple isolated ground eigenvalue and positive smooth metric; global pi angular shift eliminates odd powers. This formula is exact for the limiting coefficient, not for arbitrary finite eps. Weak torque on relative angle has leading sign from D via omega(delta)=constant-eps² D cos(delta)/2; the stable minimum is aligned if D>0, antialigned if D<0. The conserved wave-action approximation gives force -J omega_j in PS146 units; physical energy scale E0 and time ell/c must be separately calibrated.

Sign is NOT fixed even for positive bumps and fixed background geometry. Near x=0, v',Y_L'>0 and v,Y_L tend to zero, so the left integrand (without f0) is positive; near x=2, v',Y_R'<0 and v,Y_R tend to zero, so the right integrand is positive. Choose small positive bumps there: D>0. At an interior maximum x* of v, v'=0 and v,Y_R>0, so the right integrand is strictly negative. Keep the left bump near 0, move the right bump sufficiently close to x*, preserving disjoint support: D<0. By continuity there is a support position with D=0 (higher orders can still lift degeneracy). This is a continuum sign counterexample valid for any smooth positive background on this interval; no sign monotonicity assumption. It excludes an invariant universal ground-mode alignment preference within this geometry family, not spontaneous phase selection in all systems. Does not establish logarithmic prime spectrum.

## Executed numerical experiment
Local Python NumPy 2.3.5, SciPy 1.17.0, Numba 0.65.1, OPENBLAS_NUM_THREADS=1. Continuum shooting, Wronskian check at 31 locations, quadrature, compared with independent full 2D generalized eigensolves. Backgrounds exp(-x), (1+x/2)^(-2), and flat 1. Bumps sin^4(pi*(x-lo)/(hi-lo)) inside support, zero outside (C^3 suffices). Original [0,1],[1,2]; ends [.05,.35],[1.65,1.95]; reversed [.05,.35],[x*-.12,x*+.12]. For exp/power/flat x*=1.196186523905/1.135854313444/1.000000000000. lambda=2.717401100270/2.699459843001/2.467401100272. Predicted D and finest computed difference/eps² (192 radial cells, 24 angular, eps=.03):
exp original .000415820822681 / .000410252644202; ends .000569530449226 / .000577630277437; reversed -.002802455400592 / -.002825607172686.
power original .000804071588631 / .000793901794181; ends .001869210945540 / .001891142431543; reversed -.005241970678463 / -.005280995535934.
flat original .000790982957497 / .000791614268951; ends .024612915770252 / .024797577445520; reversed -.029018817525958 / -.029199215846937.
Max relative discrepancy 0.01422194 (angular grid fixed; no rigorous numerical error enclosure). 54 main eigensolves + 48 random-control eigensolves =102; random seed 147, 10 candidate pairs per background, exclude centers within .22, bump halfwidth .1, 24 accepted pairs. All assertions passed (including sign check for random cases with abs(D)>1e-5; no statistical significance claimed). Both torque signs appear without zeta input; power and flat controls give same mechanism. Main assertion tolerance .20, actual much smaller. No lab or independent audit.

## Improve PS146 reciprocal integration
Same Hamiltonian and discrete gradient as PS146. Correct numerical resolution problem without altering physical force: symmetric second-order map S(h) for rotor kinetic / field potential / field kinetic / field potential / rotor kinetic. Fourth-order composition S(w h) S((1-2w)h) S(w h), w=1/(2-2^(1/3)); each subflow exact for its split Hamiltonian, including the mass-dependent torque. Negative internal step is numerical, not physical reversed time. Exponential background, 16 radial/16 angular, eps=.3, I=J=1, initial wave phase .731, zero total initial rotor momentum. Original starts delta=0, reversed starts delta=pi; relative velocity 0.95 or 1.05 times frozen barrier prediction vc=2 sqrt(bar/I), bar=omega(delta0+pi)-omega(delta0). Same coarse-grid branch used for preparation, not continuum result. Observe first turning or first crossing delta0+pi only. Sample energy every 20 macrosteps and final point; no all-time bound.
Observed rows (shape,h,factor, first event,time,max relative displacement, max sampled abs(H-H0)/bar, final mode action):
original,.01,.95,turn,511.69,2.462849078,.0001827024,.9999999953
original,.01,1.05,cross,482.87,3.141623945,.0001827058,.9999999892
original,.005,.95,turn,511.69,2.462849009,.0000114175,.9999999972
original,.005,1.05,cross,482.865,3.141607140,.0000114175,.9999999904
reversed,.01,.95,turn,232.77,2.505712910,.0000387741,.9999999943
reversed,.01,1.05,cross,216.84,3.141620297,.0000387757,.9999999891
reversed,.005,.95,turn,232.765,2.505712843,.0000024234,.9999999940
reversed,.005,1.05,cross,216.84,3.141620235,.0000024237,.9999999909
Barriers original .00002767982997853302 and reversed .00013180044654359513. All eight classification and <.01 energy/bar assertions passed; halving h reduces sampled error about 16x, and errors now far below the 9.75%/10.25% launch energy margins. This resolves the specific integration-energy concern for these eight discrete tests. Still no rigorous separatrix, full angular resolution, time-uniform error, or independent numerical audit; one phase, no long-time trapping certification. Finite-width bumps can be poorly resolved on 16 grid, so dynamics are tests of the discrete model only.

## Reproduction: continuum and full eigenmode comparison (executed)
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.optimize import brentq
pi=np.pi
def geom(kind):
    if kind=='exp':return lambda x:np.exp(-x),lambda x:-1.
    if kind=='flat':return lambda x:1.+0*x,lambda x:0.
    if kind=='power':return lambda x:(1+x/2)**-2,lambda x:-2/(2+x)
    raise ValueError(kind)
def continuum(kind):
    a,b=geom(kind)
    def sol(l,m,right=False):
        def rhs(x,z):return [z[1],-b(x)*z[1]+(m*m/a(x)**2-l)*z[0]]
        s=solve_ivp(rhs,[2,0] if right else [0,2],[0,-1 if right else 1],dense_output=True,rtol=2e-12,atol=2e-14,max_step=.015)
        assert s.success
        return s.sol
    lam=brentq(lambda l:sol(l,0)(2)[0],1,4,xtol=1e-12)
    v0=sol(lam,0);norm=np.sqrt(2*pi*quad(lambda x:a(x)*v0(x)[0]**2,0,2,epsabs=1e-12)[0]);v=lambda x:v0(x)/norm
    L,R=sol(lam,1),sol(lam,1,True)
    W=lambda x:a(x)*(L(x)[1]*R(x)[0]-L(x)[0]*R(x)[1]);w=W(1)
    assert w>0 and max(abs(W(x)/w-1) for x in np.linspace(0,2,31))<1e-9
    def coeff(intervals):
        z=[]
        for (lo,hi),y in zip(intervals,[L,R]):
            def fun(x):
                u,du=v(x);r,dr=y(x);f=np.sin(pi*(x-lo)/(hi-lo))**4
                return a(x)*f*(du*dr-lam*u*r)
            z.append(quad(fun,lo,hi,epsabs=1e-13,epsrel=1e-10)[0])
        return 2*pi*z[0]*z[1]/w/np.sqrt(lam),z
    peak=brentq(lambda x:v(x)[1],.5,1.5)
    return coeff,peak,lam
def fd(kind,intervals,n,eps):
    a0,_=geom(kind);x=np.linspace(0,2,n+1);nt=24;th=np.arange(nt)*2*pi/nt;dx=2/n;dt=2*pi/nt;vol=dx*dt
    f=np.array([np.where((x>=lo)&(x<=hi),np.sin(pi*(x-lo)/(hi-lo))**4,0) for lo,hi in intervals]);idx=np.arange((n+1)*nt).reshape(n+1,nt);ii=idx[1:-1].ravel();l=np.r_[idx[:-1].ravel(),idx.ravel()];r=np.r_[idx[1:].ravel(),np.roll(idx,-1,axis=1).ravel()]
    def omega(d):
        a=a0(x)[:,None]*(1+eps*(f[0,:,None]*np.cos(th)+f[1,:,None]*np.cos(th+d)))
        A=(a[1:]+a[:-1])/2;B=(a+np.roll(a,-1,axis=1))/2;w=np.r_[(vol/dx**2*A).ravel(),(vol/dt**2/B).ravel()]
        K=coo_matrix((np.r_[w,w,-w,-w],(np.r_[l,r,l,r],np.r_[l,r,r,l])),shape=(idx.size,idx.size)).tocsr()[ii][:,ii];M=(vol*a).ravel()[ii];D=diags(1/np.sqrt(M));ev=eigsh(D@K@D,k=1,sigma=0,which='LM',v0=np.ones(len(M)),return_eigenvectors=False,tol=1e-12)[0];return np.sqrt(ev)
    return (omega(pi)-omega(0))/eps**2
rng=np.random.default_rng(147);err=[];count=0
for kind in ['exp','power','flat']:
    c,peak,lam=continuum(kind);print(kind,'peak',peak,'lam',lam,flush=True)
    shapes={'original':[(0,1),(1,2)],'ends':[(.05,.35),(1.65,1.95)],'reversed':[(.05,.35),(peak-.12,peak+.12)]}
    for name,iv in shapes.items():
        pred,z=c(iv);res=[fd(kind,iv,n,e) for n,e in [(64,.06),(128,.06),(192,.03)]];count+=6
        print(name,'pred',pred,'integrals',z,'fd',res,flush=True)
        assert pred*res[-1]>0
        assert abs(res[-1]/pred-1)<.20,(kind,name,res,pred)
        if name=='ends':assert pred>0
        if name=='reversed':assert pred<0
        err.append(abs(res[-1]/pred-1))
    for i in range(10):
        cen=np.sort(rng.uniform(.25,1.75,2))
        if cen[1]-cen[0]<.22:continue
        iv=[(v-.1,v+.1) for v in cen];pred,_=c(iv);r=fd(kind,iv,128,.05);count+=2
        print('random',iv,pred,r,flush=True)
        if abs(pred)>1e-5:assert pred*r>0
print('max relative main',max(err),'eigensolves',count,flush=True)
~~~

## Reciprocal dynamics replay
Reuse PS146 geom, pot and setup mode construction (no change to spatial discretization). Replace f in setup by interval bumps specified above (exp reversed exact endpoints 1.0761865239046687,1.3161865239046687; omit explicit endpoint zeroing because already zero). Below are the exact split-map and energy-monitor algorithm used in this run. The execution used a stand-alone copy in /tmp/ps147dyn.py; this replay uses the equivalent PS146 setup and initial normalization (not independently replayed after transcription).
~~~python
@njit
def step(q,P,u,p,a0,f,th,e,I,dx,dt,h):
    vol=dx*dt;q+=.5*h*P/I;a,da=geom(q,a0,f,th,e)
    _,gu,ga=pot(u,a,dx,dt);p-=.5*h*gu
    for j in range(2):P[j]-=.5*h*np.sum(ga*da[j])
    v=p/(vol*a);u+=h*v
    for j in range(2):P[j]+=.5*h*vol*np.sum(v*v*da[j])
    _,gu,ga=pot(u,a,dx,dt);p-=.5*h*gu
    for j in range(2):P[j]-=.5*h*np.sum(ga*da[j])
    q+=.5*h*P/I
@njit
def energy(q,P,u,p,a0,f,th,e,I,dx,dt):
    a,_=geom(q,a0,f,th,e);V,_,_=pot(u,a,dx,dt);return V+.5*np.sum(p*p/(dx*dt*a))+.5*np.sum(P*P)/I
@njit
def sim(q,P,u,p,a0,f,th,e,I,dx,dt,h,tmax):
    H0=energy(q,P,u,p,a0,f,th,e,I,dx,dt);d0=q[1]-q[0];err=0.;md=0.;typ=0
    w=1/(2-2**(1/3))
    for i in range(int(tmax/h)):
        for c in [w,1-2*w,w]:step(q,P,u,p,a0,f,th,e,I,dx,dt,c*h)
        d=q[1]-q[0]-d0;md=max(md,d)
        if i%20==0:err=max(err,abs(energy(q,P,u,p,a0,f,th,e,I,dx,dt)-H0))
        if d>=np.pi:typ=1;break
        if d<md-.002:typ=-1;break
    err=max(err,abs(energy(q,P,u,p,a0,f,th,e,I,dx,dt)-H0))
    return typ,(i+1)*h,md,err,q,P,u,p
# Use m,a0,f,th,dx,dt=setup('exp',16,.3) with prescribed bumps.
# For each shape and h=.01,.005, fac=.95,1.05:
# d0=0 for original, pi for reversed.
# q=np.array([-d0/2,d0/2]); ev,u=m(q); w=ev[0]
# d=d0+np.pi; bar=m([-d/2,d/2])[0][0]-w; assert bar>0
# a,_=geom(q,a0,f,th,.3); p=-np.sqrt(2*w)*np.sin(.731)*dx*dt*a*u
# u*=np.sqrt(2/w)*np.cos(.731); vc=2*np.sqrt(bar); P=np.array([-1.,1.])*vc*fac/2
# typ,t,md,err,q,P,u,p=sim(q,P,u,p,a0,f,th,.3,1.,dx,dt,h,12/vc)
# ev,v=m(q); a,_=geom(q,a0,f,th,.3); Q=np.sum(dx*dt*a*u*v); pp=np.sum(p*v)
# act=(pp**2+ev[0]**2*Q**2)/(2*ev[0])
# assert typ==(1 if fac>1 else -1); assert err/bar<.01
~~~

## Physical discriminator and next
At fixed undeformed metric, independently measure ground-frequency shift under aligned versus antialigned equal-amplitude bumps, then move one support from the outer boundary toward the measured ground-mode maximum. The sign of the small-amplitude normalized frequency contrast must reverse, with predicted product of two independently calculable localized overlaps. No physical law selects one phase irrespective of geometry. Observe the shift versus amplitude, not just relative rotor motion; validate mass and stiffness calibration, nonzero spectral gap, finite wave action, damping and actuator work. Numerical evidence is not a laboratory measurement. This is generic wave mechanics, also found in flat/power controls; no user-facing discovery notification requested. RESUME HERE: P1/G1 OPEN. Fixed two-bump single-mode torque does not select arithmetic phases. Next examine whether reciprocal *multimode* action competition independently selects an incommensurate geometric scale or whether the sign-controllable overlaps make such scale selection equally nonuniversal. Use a distinct falsifiable discriminator, not more sweeps of the same two-bump model. Do not infer RH or prime structure from this.
