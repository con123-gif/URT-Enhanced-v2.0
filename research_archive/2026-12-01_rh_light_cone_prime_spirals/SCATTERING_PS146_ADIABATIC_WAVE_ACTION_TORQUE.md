# PS146 — Wave-action torque and first reciprocal turning test in a deformable annular cavity
2026-12-08. OPEN (physical identification and numerical separatrix certification pending). P1/G1 OPEN. No claim of novel fundamental law or RH proof.

## Continuity
Root AGENTS, continuity protocol 61459cfd, research-state/log/protocol excerpts, SCATTERING.md PS7 (9a87e999), full PS145 (76254d63ca488c85d980d5eda7a26fa5f5472ea9), and manager BOARD tail through M158 (07e68e68) read on newtons-cathedral. PS145 retired the fixed junction mechanism in its stated regime; PS7 explicitly left the frozen eigenbranch and reciprocal trapping test open. M158 retains scattering eigenbranch torque assignment. Directory listing was truncated (1000-entry limit); cannot exclude a more recent auxiliary continuation not in the main record. Historical discussions in current context are partial, native CI and full transcripts not recovered. No old gate, workflow, registry, board or other specialist file changed. Manager audit request: distinguish frozen-eigenvalue torque (exact on discretization) from adiabatic action (approximation), and require integration error small compared with the tiny barrier before claiming a quantitatively certified separatrix.

## Independent model and derivation
Inherited PS7 scalar cavity, metric ds^2=ell^2(dx^2+a^2 dtheta^2), x in [0,2], periodic theta, Dirichlet radial ends; time unit ell/c. Shape a=a0(x)[1+eps sum_j f_j(x)cos(theta+q_j)], f_j=sin^4(pi(x-j)) on [j,j+1], zero otherwise, j=0,1. Two equal mechanical inertias I, no external drive, a0=exp(-x) or (1+x/2)^(-2). Chosen geometry and coupling amplitude are independent model inputs, not predictions of RH. With field canonical momentum p=a u_t and mechanical P=I qdot, Hamiltonian is integral (p^2/a+a u_x^2+u_theta^2/a)/2 plus sum P_j^2/(2I), dimensionless in PS7 energy units. Positive and exactly conserved for smooth solutions of its canonical equations (or their finite-dimensional discretization). Time-dependent metric kinetic contribution is essential; replacing by a frozen stiffness force alone is incorrect.

Let K(q) be the stiffness form, M(q) the mass form, K v=lambda M v, v^T M v=1, omega=sqrt(lambda). Differentiating a simple isolated eigenbranch gives omega_j=(v^T[K_j-lambda M_j]v)/(2omega). For a frozen single mode with action J=E_wave/omega, a period average of the canonical force gives -J omega_j: mean coordinate squared J/omega, mean scalar modal momentum squared J omega. The same formula includes the metric mass force. In a slow-rotation approximation the effective mechanical Hamiltonian is sum P_j^2/(2I)+J omega(q). Exact continuous common-rotation invariance reduces omega to omega(delta), delta=q1-q0 (angular grid only discretely invariant); for zero reduced total mechanical momentum the effective relative kinetic energy is I delta_dot^2/4. If omega is increasing from delta=0 to pi, the effective crossing threshold is 2 sqrt(J[omega(pi)-omega(0)]/I). This is an adiabatic prediction, not an exact separatrix theorem for the field-plus-rotor system. At finite rotor velocity, wave momentum exchange, nonadiabatic transitions and discretization can move the boundary. First crossing vs first turn does not establish indefinite trapping.

Small-deformation perturbation: write K=K0+eps K1+eps^2 K2+..., M similarly (M2=0 here). At zero deformation the ground mode is radial. The two first-order perturbations carry angular harmonic one, giving lambda1=0. In continuum the two local second-order cross terms vanish because f0 f1=0 (also on the aligned radial face grid used here). Let B_j=(K1j-lambda0 M1j)v0 and R be the inverse of K0-lambda0 M0 on the compatible orthogonal complement, with the solution normalized M0-orthogonal to v0. Eigenvector first variation is -R sum B_j, plus a normalization component that has no effect because lambda1=0. The second-order cross contribution to lambda is -2 B0^T R B1 cos(delta), with B_j evaluated at aligned angles, by angular rotation symmetry of the undeformed operator. Sine and cosine channels are orthogonal and have the same resolvent (also true for the uniform discrete angular grid). Consequently omega(pi)-omega(0)=2 eps^2 B0^T R B1/omega0+O(eps^4), for the aligned comparison and an analytic simple branch: global sign reversal eps is an exact common pi rotation (even angular grid), eliminating odd orders. This coefficient is shape-dependent, not a universal arithmetic invariant; its positivity here is numerical evidence, not an all-profile theorem. The resolvent coefficient itself has not been independently computed in this run.

## Executed local experiment
Python/NumPy/SciPy/Numba local container. Frozen ground/next frequencies at 3 angles on 12,24,48 radial and angular grids, for both profiles (18 generalized eigenproblems). Ground omega(0), omega(pi) at eps=.3:
- exp 12: 1.64333144,1.64334542; 24: 1.64347038,1.64350805; 48: 1.64346536,1.64350916.
- power 12: 1.63646743,1.63652312; 24: 1.63730042,1.63738155; 48: 1.63746780,1.63755574.
Gap to next frequency >1 in these samples. Midpoint frequencies lay between endpoints. No full phase monotonicity proof.
Eight independent centered eigenfrequency finite-difference gradient checks at delta=0,.37,1.2,2.7, on 24x24. Max absolute mismatch <1e-8 (observed <8e-12). Both give restoring torque near the sampled positive angles.
Additional 48 eigenproblems: eps=0,.025,.05,.1,.2,.3, both profiles and 24/48 grids, aligned and antialigned. Zero coupling difference exactly zero numerically; normalized barrier /eps^2 for nonzero eps in order:
exp24 .00033666609,.00033831406,.00034493442,.00037187863,.00041848881;
exp48 .00039640948,.00039822194,.00040550531,.00043518360,.00048665774;
power24 .00072713410,.00073062310,.00074464872,.00080188264,.00090144090;
power48 .00078568462,.00078950240,.00080485520,.00086759607,.00097707711.
All final frozen checks passed. Barrier at eps=.3 differs by about factor 2 on the fine grid. The relative barrier discretization error between 24 and 48 remains sizable; not a continuum extrapolation.

12 full reciprocal discrete wave+rotor trajectories, 16x16, eps=.3, J=1, q=(0,0), P=(-I v/2,I v/2), v chosen relative to independently calculated frozen barrier speed. First run hit a container time limit after 11 completed trajectories; the twelfth was executed separately with same function. Wave temporal phases 0,1.137 and .731 radians are selected controls, not sampled random ensemble. I=1, dt=.005, factors .8 and 1.2, both phases 0 and 1.137, both profiles: all four below first turned, all four above crossed pi. At factor .8 exp first-turn max delta 1.79121,1.79098; power 1.79463,1.79422. I=4, dt=.0025, phase .731, factors .95,1.05: exp turns at 2.46528 (time1024.2725) and crosses (963.6775); power turns at 2.46765 (642.685) and crosses (604.42). Final projected instantaneous mode actions ranged .99998560 to 1.00001228. All 12 classification assertions passed. However maximum sampled absolute energy error divided by barrier was 1.00228 at dt=.005 (exp); power .39037. At dt=.0025 this ratio was .13890 (exp) and .05410 (power). Although the absolute energy error is tiny relative to total wave energy, it is not uniformly small relative to the barrier and exceeds the margin for some near-threshold launches. Therefore the crossing classifications are only preliminary observations, NOT a certified separatrix or precise threshold test. This is an important numerical failure of the required resolution, not hidden by quoting total energy conservation. No independently randomized shape control or actual laboratory experiment this run. No prime or zeta data enter. Generic power profile produces the same mechanism with a different scale. No arithmetic-specific discovery.

## Replay
Below is the executed discretization and integration algorithm, compactly combined into one script (same arithmetic; output formatting simplified). The production run used Numba scalar edge loops for potential/gradient and splitting, and SciPy sparse shift-invert for modes. Run individual cases with sufficient time; do not infer continuum convergence from this replay.

~~~python
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from numba import njit
@njit
def geom(q,a0,f,th,e):
    nx=len(a0);nt=len(th);a=np.empty((nx,nt));da=np.empty((2,nx,nt))
    for i in range(nx):
        for k in range(nt):
            a[i,k]=a0[i]*(1+e*(f[0,i]*np.cos(th[k]+q[0])+f[1,i]*np.cos(th[k]+q[1])))
            for j in range(2):da[j,i,k]=-e*a0[i]*f[j,i]*np.sin(th[k]+q[j])
    return a,da
@njit
def pot(u,a,dx,dt):
    nx,nt=u.shape;vol=dx*dt;V=0.;gu=np.zeros_like(u);ga=np.zeros_like(a)
    for i in range(nx):
        for k in range(nt):
            if i<nx-1:
                A=(a[i,k]+a[i+1,k])/2;du=u[i+1,k]-u[i,k];b=vol/dx**2;w=b*A*du;V+=.5*w*du;gu[i,k]-=w;gu[i+1,k]+=w;w=.25*b*du**2;ga[i,k]+=w;ga[i+1,k]+=w
            j=(k+1)%nt;B=(a[i,k]+a[i,j])/2;du=u[i,j]-u[i,k];b=vol/dt**2;w=b*du/B;V+=.5*w*du;gu[i,k]-=w;gu[i,j]+=w;w=-.25*b*(du/B)**2;ga[i,k]+=w;ga[i,j]+=w
    gu[0,:]=0;gu[-1,:]=0
    return V,gu,ga
def setup(kind,n,e):
    x=np.linspace(0,2,n+1);dx=x[1];dt=2*np.pi/n;vol=dx*dt;th=np.arange(n)*dt
    a0=np.exp(-x) if kind=='exp' else (1+x/2)**-2
    f=np.stack([np.where((x>=j)&(x<=j+1),np.sin(np.pi*(x-j))**4,0.) for j in [0,1]])
    f[:,[0,-1]]=0
    idx=np.arange((n+1)*n).reshape(n+1,n);ii=idx[1:-1].ravel()
    l=np.r_[idx[:-1].ravel(),idx.ravel()];r=np.r_[idx[1:].ravel(),np.roll(idx,-1,axis=1).ravel()]
    def mode(q):
        a,_=geom(np.asarray(q,dtype=float),a0,f,th,e);A=(a[1:]+a[:-1])/2;B=(a+np.roll(a,-1,axis=1))/2
        w=np.r_[(vol/dx**2*A).ravel(),(vol/dt**2/B).ravel()]
        K=coo_matrix((np.r_[w,w,-w,-w],(np.r_[l,r,l,r],np.r_[l,r,r,l])),shape=(idx.size,idx.size)).tocsr()[ii][:,ii]
        M=(vol*a).ravel()[ii];D=diags(1/np.sqrt(M));ev,v=eigsh(D@K@D,k=2,sigma=0,which='LM',v0=np.ones(len(M)))
        u=np.zeros(idx.shape);u[1:-1]=(v[:,0]/np.sqrt(M)).reshape(n-1,n)
        return np.sqrt(ev),u
    return mode,a0,f,th,dx,dt
@njit
def sim(q,P,u,p,a0,f,th,e,I,dx,dt,h,tmax):
    vol=dx*dt;a,_=geom(q,a0,f,th,e);V,_,_=pot(u,a,dx,dt)
    H0=V+.5*np.sum(p*p/(vol*a))+.5*np.sum(P*P)/I
    err=0.;md=0.;typ=0
    for i in range(int(tmax/h)):
        q+=.5*h*P/I;a,da=geom(q,a0,f,th,e)
        _,gu,ga=pot(u,a,dx,dt);p-=.5*h*gu
        for j in range(2):P[j]-=.5*h*np.sum(ga*da[j])
        v=p/(vol*a);u+=h*v
        for j in range(2):P[j]+=.5*h*vol*np.sum(v*v*da[j])
        _,gu,ga=pot(u,a,dx,dt);p-=.5*h*gu
        for j in range(2):P[j]-=.5*h*np.sum(ga*da[j])
        q+=.5*h*P/I;d=q[1]-q[0];md=max(md,d)
        if i%100==0:
            aa,_=geom(q,a0,f,th,e);V,_,_=pot(u,aa,dx,dt)
            H=V+.5*np.sum(p*p/(vol*aa))+.5*np.sum(P*P)/I;err=max(err,abs(H-H0))
        if d>=np.pi:typ=1;break
        if d<md-.002:typ=-1;break
    return typ,(i+1)*h,md,err,q,P,u,p
def dynamics(kind,I,phase,fac,h):
    m,a0,f,th,dx,dt=setup(kind,16,.3);vol=dx*dt
    ev,u=m([0,0]);w=ev[0];bar=m([-np.pi/2,np.pi/2])[0][0]-w
    q=np.zeros(2);a,_=geom(q,a0,f,th,.3);p=-np.sqrt(2*w)*np.sin(phase)*vol*a*u
    u*=np.sqrt(2/w)*np.cos(phase);vc=2*np.sqrt(bar/I);P=np.array([-1.,1.])*I*vc*fac/2
    typ,t,md,err,q,P,u,p=sim(q,P,u,p,a0,f,th,.3,I,dx,dt,h,12/vc)
    ev,v=m(q);a,_=geom(q,a0,f,th,.3);Q=np.sum(vol*a*u*v);pp=np.sum(p*v)
    act=(pp**2+ev[0]**2*Q**2)/(2*ev[0])
    print(kind,I,phase,fac,h,typ,t,md,err/bar,act,flush=True)
    assert typ==(1 if fac>1 else -1)
for kind in ['exp','power']:
    for n in [12,24,48]:
        m,*_=setup(kind,n,.3)
        for d in [0,np.pi/2,np.pi]:print(kind,n,d,m([0,d])[0])
    m,a0,f,th,dx,dt=setup(kind,24,.3)
    for d in [0,.37,1.2,2.7]:
        q=np.array([-d/2,d/2]);w,u=m(q);a,da=geom(q,a0,f,th,.3);_,_,ga=pot(u,a,dx,dt)
        grad=np.array([np.sum((ga-.5*w[0]**2*dx*dt*u*u)*dai)/w[0] for dai in da]);h=1e-4
        fd=np.array([(m(q+h*np.eye(2)[j])[0][0]-m(q-h*np.eye(2)[j])[0][0])/(2*h) for j in range(2)])
        assert np.max(abs(grad-fd))<1e-8
    for n in [24,48]:
        vals=[]
        for e in [0,.025,.05,.1,.2,.3]:
            m,*_=setup(kind,n,e);bar=m([0,np.pi])[0][0]-m([0,0])[0][0];vals.append(bar/e**2 if e else bar)
        print(kind,n,vals);assert abs(vals[0])<1e-12 and max(abs(np.array(vals[1:3])/vals[1]-1))<.02
    for ph in [0,1.137]:
        for fac in [.8,1.2]:dynamics(kind,1.,ph,fac,.005)
    for fac in [.95,1.05]:dynamics(kind,4.,.731,fac,.0025)
~~~

RESUME HERE: improve time integrator (higher-order symmetric composition or energy-accurate independent solver) until absolute H drift <1% of the measured barrier and repeat the near-threshold pair with random wave phase and larger inertia. Independently compute the second-order resolvent coefficient and refine radial grid; then test whether general shape perturbations switch torque sign. Keep finite cavity frequencies separate from open scattering and do not infer RH. No routine notification.
