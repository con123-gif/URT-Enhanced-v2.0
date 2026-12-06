# C109 — neutral coexpanding pair plasma: local Maxwell dynamics produces the logarithmic clock
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Manager handoff: scoped constructive result with conventional plasma physics; no routine user notification. No claim of RH, prime statistics or novel fundamental law.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 1264e117. Latest CI summary read (Cathedral, not this experiment). C108 exact commit 55301022aeebaf8b4eee2dc3c14df382a5c57ced read; C107 blob bee08c19 read. C105 fixed nonneutral Maxwell field divergence and C106 fixed neutral source suppression concern separated localized bodies; this experiment instead expands overlapping neutral charge distributions with conserved particle counts. Commit searches for plasma expansion, plasma oscillation, neutral plasma, coexpanding, Maxwell expansion and radial plasma returned no matches; not exhaustive. Known related physics: Dawson 1959, doi:10.1103/PhysRev.113.383 (nonlinear cold plasma oscillations and multistream flow); Kulin et al. 2000, doi:10.1103/PhysRevLett.85.318 (observed oscillations in expanding ultracold neutral plasma). Abstracts checked; no claim of literature novelty. Preserve Cathedral queue, prior files, workflows and schedules.

Physical hypothesis: ordinary electromagnetic interaction, not selected scale-free elastic constitutive law, can maintain a marginal restoring coefficient if a globally neutral pair plasma expands homothetically. Test cold radial two-fluid mechanics in intrinsic 2 spatial dimensions (alternatively infinite cylindrical symmetry in 3D, energy per unit axial length, not a finite total 3D system); compare finite spherical 3D expansion. No arithmetic inputs.

For radial labels a in [0,L], initial number density n0 h(a) per species, equal particle mass m and charges +/-q, let Q(a)=integral_0^a n0 h(s)s^(d-1) ds. The sphere-area factor cancels in Gauss' law. Before shell crossing, radial Lagrangian coordinates r_+(a,t), r_-(a,t) are invertible. Electric field is E(r)=q[Q(a_+(r))-Q(a_-(r))]/(epsilon0 r^(d-1)), with inverse labels clamped at outer edges. Each species satisfies r_j,tt=(q²/(m epsilon0))[Q(a)-Q(a_other(r_j))]/r_j^(d-1). No imposed force or background charges. Each species has independently conserved number; equal total charges ensure E=0 outside the support. Exact radial Maxwell sector has B=0, curl E=0; charge continuity and Gauss imply partial_t E=-J/epsilon0, the radial Ampere-Maxwell equation (regular at center). It is not an instantaneous long-range field update beyond the constraint-preserving symmetric sector. There are no transverse propagating modes in this sector. Fluid momentum here is nonrelativistic; physical validity requires all velocities much smaller than c. No full relativistic or nonsymmetric finite-speed propagation simulation claimed.

Exact energy (divided by sphere-area factor) = m/2 sum_j integral n0 h(a) a^(d-1) r_j,t² da + epsilon0/2 integral E² r^(d-1) dr. Differentiate kinetic energy via Lorentz force to get integral EJ r^(d-1)dr; Maxwell identity gives negative of this for field energy. Thus energy is conserved, finite for finite planar neutral cloud, unlike C105 fixed isolated charge separation. Exact background r_+=r_-=R(t)a, R=1+vt, all electric fields vanish and free motion follows. v has units time^-1, radius L fixes velocity scale vL. There is no positive bulk stiffness: cold pressureless model, not a generalization to warm plasma yet.

Linearize about background, with difference D=r_+-r_-. The inverse label of the other species at r_j differs from a by (r_j-r_other)/R to first order. Thus D_tt + [2q² n0 h(a)/(m epsilon0 R^d)]D=0. Set tau=ln R, z=D/R, g(a)=2q² n0 h(a)/(m epsilon0 v²) dimensionless (plasma frequency squared divided by expansion rate squared). Then z_tau_tau+z_tau+g(a)exp[(2-d)tau]z=0. In d=2, z=e^(-tau/2) times an oscillator of frequency sqrt(g(a)-1/4) when g(a)>1/4, repeated root at equality, real exponents below it. Relative charge displacement decays, physical displacement may grow. This is not dissipation of total energy. The marginal scaling comes from number conservation and Gauss, not a chosen angular potential. Predicted spacing of successive zero crossings in log radius is pi/sqrt(g(a)-1/4). In d=3 restoring coefficient in log coordinates vanishes exponentially; no persistent finite log frequency. This is a dimension- and local-density-dependent threshold, not a universal critical energy.

Discriminating negative result for arithmetic: linear radial modes are independent at each material label, not an interacting discrete spectrum. Constant h gives one degenerate plasma frequency; continuous nonconstant h gives a continuum of local frequencies and phase mixing. No special primes, zeta zero spectrum, golden-ratio selection or level repulsion is implied. To obtain a testable arithmetic hypothesis requires a different, independently generated coupling between modes. The 1/4 itself is a generic Euler-Cauchy discriminant. Do not fit h to zeta zeros.

Executed in local Python/SciPy sandbox: ten case families, each with coarse (129 labels), fine (257), and half-amplitude fine nonlinear integrations over tau=0..9; one direct physical-time nonlinear integration to t=40; two 3D linear reference integrations per resolution/amplitude family (six total); five independent prescribed-power-law linear controls. Each case includes both charged species, except disconnected q=0 keeps nonzero masses. Uniform d=2 g=.1,.25,1,4 zero crossings at midpoint: 0,0,2,5; d=3 g=1,4: 0,1; random b=-.59751656,.01103718,.62188905 with h=1+b a² and central g=1: 2,2,3. Null g=0: zero crossings and max normalized modal deviation 1.11e-14. Generic p=-1,-.5,0,.3,1 controls at g=4: 1,2,5,12,113 crossings. Counts are finite sampled windows, not infinite-time or exact counts (high p potentially undersampled). Maximum fine normalized difference from linear reference 3.2953e-4; halving amplitude reduces difference by factors 3.9963..3.9995 in charged cases, consistent with exchange-symmetric leading cubic difference. Max relative total energy discrepancy 9.726e-10; max energy discrepancy divided by initial field energy 4.6982e-5 (stronger perturbative check); maximum coarse/fine trajectory discrepancy 4.0626e-8. Direct physical-time test compares with independent analytic linear reference, not pointwise with log-integrated nonlinear trajectory: error 3.3193e-4, relative energy error 1.0439e-9, field-energy-normalized error 1.2997e-5. All final assertions passed. Earlier control had n0=0 and no mass; corrected to fixed n0=1 and q²=g/2, then reran all cases. Random density profiles initially accidentally clustered; stratified random profiles and reran. Time and radial quadrature refinements coupled, not independent interval bounds. Pchip interpolation is not a symplectic method or continuum convergence proof. No observed shell crossing at solver force evaluations. Initial profile, density, expansion, charge strengths, dimension, time range, quadrature and tolerances investigator-selected. No experimental validation or independent CI replay. No claim that this known physical class is new.

Next: test a genuinely coupled transverse field on this self-consistent neutral expanding background, including wave propagation and energy accounting; compare spectra with generic density profiles before any arithmetic comparison. C109 removes imposed constitutive scaling in a restricted longitudinal sector but does not establish the project's desired interacting spectrum.

Replay: save as c109.py and execute with Python 3, NumPy, SciPy. Units L=v=m=epsilon0=n0=1, q²=g/2; energy is per sphere-area factor.
~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.interpolate import PchipInterpolator
from scipy.special import gamma
import json

def run(d,g,b,eps,N,tol,stop=9,physical=False):
    a=np.linspace(0,1,N); h=(1+b*a*a); n0=1.; q2=g/2
    f=a*(1-a*a)**2; f/=max(f)
    def Q(x): return n0*(x**d/d+b*x**(d+2)/(d+2))
    def force(y):
        assert np.min(np.diff(y,axis=1))>0, 'shell crossing'
        A=[]
        for j in range(2):
            oth=PchipInterpolator(y[1-j],a,extrapolate=False)(np.clip(y[j],y[1-j,0],y[1-j,-1]))
            z=np.zeros(N); z[1:]=q2*(Q(a[1:])-Q(oth[1:]))/y[j,1:]**(d-1); A.append(z)
        return np.array(A)
    y0=np.array([a+eps*f/2,a-eps*f/2]); u0=np.zeros_like(y0)
    if physical:
        def rhs(t,z):
            r,p=z.reshape(2,2,N); return np.array([p,force(r)]).ravel()
        t=np.linspace(0,stop,181); init=np.array([y0,y0]).ravel()
        sol=solve_ivp(rhs,(0,t[-1]),init,t_eval=t,rtol=tol,atol=tol*.01,method='DOP853')
        assert sol.success
        tau=np.log1p(t); Y,P=sol.y.T.reshape(-1,2,2,N).transpose(1,0,2,3); Y=Y/np.exp(tau)[:,None,None]; U=P-Y
    else:
        tau=np.linspace(0,stop,181)
        def rhs(s,z):
            y,u=z.reshape(2,2,N); return np.array([u,-u+np.exp((2-d)*s)*force(y)]).ravel()
        sol=solve_ivp(rhs,(0,stop),np.array([y0,u0]).ravel(),t_eval=tau,rtol=tol,atol=tol*.01,method='DOP853'); assert sol.success
        Y,U=sol.y.T.reshape(-1,2,2,N).transpose(1,0,2,3); P=Y+U
    z=(Y[:,0]-Y[:,1])/eps
    if d==2:
        w2=g*h-.25; w=np.sqrt(abs(w2)); wt=tau[:,None]*w
        sinc=np.ones_like(wt); np.divide(np.sin(wt),wt,out=sinc,where=wt!=0)
        sinhc=np.ones_like(wt); np.divide(np.sinh(wt),wt,out=sinhc,where=wt!=0)
        ref=f*np.exp(-tau[:,None]/2)*np.where(w2>=0,np.cos(wt)+tau[:,None]/2*sinc,np.cosh(wt)+tau[:,None]/2*sinhc)
    else:
        def linear(s,z):
            x,u=z.reshape(2,N); return np.array([u,-u-g*h*np.exp((2-d)*s)*x]).ravel()
        ref=solve_ivp(linear,(0,tau[-1]),np.array([f,np.zeros(N)]).ravel(),t_eval=tau,rtol=1e-12,atol=1e-14,method='DOP853').y[:N].T
    grid=np.linspace(0,1,2*N-1); energy=[]; field=[]; kinetic=[]
    for s,y,p in zip(tau,Y,P):
        inv=[PchipInterpolator(y[j],a,extrapolate=False)(np.clip(grid,y[j,0],y[j,-1])) for j in range(2)]
        dq=Q(inv[0])-Q(inv[1]); w=np.zeros_like(grid); w[1:]=dq[1:]**2/grid[1:]**(d-1)
        V=.5*q2*np.exp((2-d)*s)*simpson(w,x=grid); K=.5*simpson(n0*h*a**(d-1)*np.sum(p*p,axis=0),x=a)
        field.append(V); kinetic.append(K); energy.append(V+K)
    energy=np.array(energy); field=np.array(field); kinetic=np.array(kinetic)
    scale=max(field[0],1e-30)
    err=np.max(abs(energy-energy[0])); mid=N//2
    return dict(d=d,g=g,b=b,eps=eps,N=N,error=float(np.max(abs(z-ref))),energy=float(err/energy[0]) if energy[0] else 0.,pert_energy=float(err/scale) if g else 0.,field0=float(field[0]),field_end_ratio=float(field[-1]/scale),speed=float(np.max(abs(P))),cross=int(np.sum(z[:-1,mid]*z[1:,mid]<0)),end=float(z[-1,mid]),tau=tau,z=z,a=a)

def main():
    rng=np.random.default_rng(1091206)
    cases=[(2,g,0.) for g in [.1,.25,1.,4.]]+[(3,g,0.) for g in [1.,4.]]+[(2,1.,float(b)) for b in [rng.uniform(-.8,-.4),rng.uniform(-.2,.2),rng.uniform(.4,.8)]]+[(2,0.,0.)]
    rows=[]; summary=[]
    for d,g,b in cases:
        c=run(d,g,b,.01,129,1e-9); fine=run(d,g,b,.01,257,1e-11); half=run(d,g,b,.005,257,1e-11)
        diff=float(np.max(abs(c['z']-fine['z'][:,::2])))
        r={k:v for k,v in fine.items() if k not in ['tau','z','a']}; r.update(refine=diff,half_error=half['error'],ratio=fine['error']/max(half['error'],1e-30)); rows.append(r)
        assert fine['error']<.003 and diff<.001 and fine['energy']<1e-6 and fine['pert_energy']<.015,(r,'tolerance')
        print(json.dumps(r),flush=True)
    direct=run(2,4.,.2,.01,257,1e-11,stop=40,physical=True)
    assert direct['error']<.003 and direct['pert_energy']<.015
    print('DIRECT',json.dumps({k:v for k,v in direct.items() if k not in ['tau','z','a']}))
    for p in [-1.,-.5,0.,.3,1.]:
        def rhs(s,x): return [x[1],-x[1]-4*np.exp(p*s)*x[0]]
        t=np.linspace(0,9,1801); x=solve_ivp(rhs,(0,9),[1.,0.],t_eval=t,rtol=1e-11,atol=1e-13,method='DOP853').y[0]
        crossings=np.sum(x[1:]*x[:-1]<0); print('POWER',p,int(crossings))
    print('SUMMARY',json.dumps({k:max(r[k] for r in rows) for k in ['error','energy','pert_energy','refine','speed']}))
if __name__=='__main__': main()
~~~
