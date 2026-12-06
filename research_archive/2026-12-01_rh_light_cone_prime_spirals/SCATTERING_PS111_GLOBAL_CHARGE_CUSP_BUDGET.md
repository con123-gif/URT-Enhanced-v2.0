# PS111 — 2026-12-06 — global charge, cusp radiation budget and failure of shape protection under mixing

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped energy inequality and reduced-model counterexample. P1 OPEN. Manager audit requested. No notification-level discovery. 
Preflight AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (heads inspected), BOARD 84d9e91d (M122), PS110 commit 98e52586426638546502bc48b63a11602e6a069e, PS107/108/109 prior results in current history. Earlier complete conversations and CI not recovered; prior numerical claims not independently replayed. Separate project directive supersedes old queue/registry. No old files, board, workflow, gate or schedule changes. New focus is PS110's explicit remaining obstruction, not repeating independent-charge stability.

## 1. Exact energy price of charge radiation
Let A be a time-independent nonnegative self-adjoint spatial wave operator, complex field u_tt=-A u, E=(||u_t||²+||sqrt(A)u||²)/2, J=Im <u,u_t> (inner product conjugate-linear first). E,J conserved. On any spectral subspace A>=w² I, Cauchy-Schwarz and AM-GM give E_sub>=w |J_sub|. This inequality allows both frequency signs, no adiabatic or zeta assumption. Sharp for a circular eigenmode, or approached by narrowband packets at a spectral endpoint. For fixed hyperbolic surface curvature -1/R², cusp metric dr²+e^(-2r/R) dx², the zero transverse harmonic reduces by u=e^(-r/(2R)) psi (psi physical wave) to -d²/dr²+1/(4R²). Indeed psi_rr-psi_r/R is the radial Laplacian and the conjugation removes its first derivative. Wave speed c gives propagating threshold w_c=c/(2R), not an amplitude decay rate. Assumes trivial cusp holonomy, static coefficients and finite-energy states, no mass term; nonzero transverse cusp momentum generates a growing potential. If the bound sector has floor w_b<w_c (possibly zero), orthogonal spectral decomposition gives
E >= w_b |J_b| + w_c |J_c| >= w_b |J|+(w_c-w_b)|J_c|,
so |J_c| <= (E-w_b |J|)/(w_c-w_b).
This is an upper bound on NET continuum charge, not total emitted unsigned particles, radiation energy fraction, local charge density, pole width or spectral gap claim. If E<w_c |J|, not all net charge can reside in the propagating continuum. Threshold lower bound can hold without primes. If geometry changes, spectral projectors and component charges are not conserved; the inequality can be applied at a stationary asymptotic endpoint only if residual kinetic/field/geometry energy is nonnegative and included in the conserved total budget. Fixed metric linear evolution does not generate transfer between spectral sectors; we prepare both sectors and observe transport. No actual moving hyperbolic surface solved.

Exact test fixture: zero-mode half-line transformed cusp operator A=-d²/dr²+1/4, Robin core u'(0)=-a u(0), 0<a<1/2, units c=R=1. Its bound eigenfunction sqrt(2a)e^(-ar) has w_b=sqrt(1/4-a²), with continuum w(k)=sqrt(1/4+k²). Robin condition is an investigator-chosen effective core, not the modular surface scattering matrix. A nonarithmetic control with identical dispersion has identical energy budget. Predict measurable net charge flux into a long exponentially tapered waveguide cannot exhaust a prepared subthreshold energy/charge ratio, conditional on conserved complex wave phase and no other channels. Compare Gaussian, algebraic power-profile and seeded random-envelope wavepackets. A complex field or two real fields with exact phase symmetry is required, ordinary real acoustic pressure has J=0. Frequencies are inverse physical time; E/J has frequency units.

## 2. Global charge does not enforce geometric selection
PS110 used separate charges J_i and q_i=a_i² y+(a_i x-b_i)²/y. Allow common-phase invariant mixing by adding V_mix=kappa sum_(i<j)(Q_i dot Q_j)², kappa>0, to its Hamiltonian. This positive quartic interaction preserves total J=sum J_i, but generally dJ_i/dt=-2 kappa sum_(j!=i)(Q_i dot Q_j)(Q_i cross Q_j), canceling pairwise. No assumed synchronization. At fixed shape, the energy infimum at given total J is |J| min_i w_i sqrt(f_i): lower bound by the spectral argument for the diagonal quadratic part and V_mix>=0; attained by placing circular charge entirely in one lowest sector, for which V_mix=0. Thus no uniform positive shape barrier: along a geodesic f_1=e^(-r), the infimum tends to zero. Stronger exact dynamical counterexample: choose x=0,y=e^(-r), f_1=y (normalize y0=1), Q_2=Q_3=P_2=P_3=0. This is an invariant submanifold even with nonzero mixing coefficient, x remains zero with px=0. With R=|Q_1|, signed J=1, mass M>0,
H=M rdot²/2+Rdot²/2+J²/(2R²)+w_1² e^(-r)R²/2,
M rddot=w_1² e^(-r)R²/2>0.
Initial r=rdot=Rdot=0 except R=sqrt(|J|/w_1)>0. Then rdot becomes positive and remains at least its value at any positive time; r->infinity at least linearly. Finite conserved energy bounds velocities and R away from zero; no finite-time blowup. Exact runaway in marked shape distance; degeneration y->0 is pinching in this specific vertical direction (unmarked cusp equivalent under inversion). Nonzero total charge and a positive reciprocal interaction are compatible with this escape, not a proof that arbitrary mixed states escape or that actual hyperbolic PDE degenerates. The invariant trajectory does not actively exchange charge; independent full mixed simulations below verify charge exchange is possible in the same Hamiltonian class. Stronger claim that total charge alone protects all geometries is false in this class. Separate-sector PS110 remains correct. No relation to zeta zeros or logarithmic prime statistics established.

## 3. Executed certificate (local Python/SciPy, not CI)
Six actual semi-discrete cusp wave propagations (two spatial resolutions, three prepared profiles), 3 exact-submanifold shape trajectories, 6 full interacting/uncoupled shape integrations. All programmed assertions passed. Finite interval 480, far Dirichlet wall, mass-lumped linear elements dx=.2,.1, spectral cutoff lambda<=2.5, measure beyond r=70 over t=0..420. Prepared J_b=.8, J_c=.2. The endpoint net charge beyond detector is a local observable, not exactly spectral charge, and includes interference. Flux integrated from discrete continuity equation; equality checked. At dx=.1:
profile | w_b | E | continuum-charge cap | Q_out(420)
---|---|---|---|---
Gaussian | .300106562493 | .351221763036 | .255712249390 | .199043349170
power | .300106562493 | .353113148220 | .265174216765 | .188717293401
random | .300106562493 | .350903957948 | .254122376847 | .199908736555
Max charge conservation discrepancy 8.882e-15, integrated detector flux balance discrepancy 2.360e-9. Change of final detector charge on mesh refinement <=1.061e-5. Bound frequency error .000425006 at coarse mesh. Finite cutoff/finite wall not certified against infinite-domain error; no direct real surface or laboratory measurement. Near-threshold packet not exact threshold eigenmode. Prepared charge and chosen core not emergent. 
Escape distances at t=40: 48.6777658863 (uniform and power), 42.8837403404 (random). The uniform/power escape first frequencies equal so same trajectory; random differs. Max energy discrepancy 1.206e-13. 
Full three-sector mixed simulations begin at balanced circular preparation, reference (.5,sqrt(3)/2), phases [0,.37,1.25], M=20, compare kappa=0 and .03. At kappa=0, shape stays fixed and individual charge drift <1.2e-14. At .03 maximum individual charge changes .566154/.759125/.695261 and max shape displacements .719046/.702452/.814736 for uniform/power/random frequency profiles respectively. Max sampled energy error 1.817e-13 and total charge error 1.315e-13. This is finite-time departure, not proof of instability for arbitrarily small mixing. Frequency profiles, mixing law, coefficient, phase prep, geometry, inertia, cutoff, seed and time windows investigator-selected controls, not derived physical constants. Quartic mixing is a separate reduced model from the linear cusp wave; no simultaneous coupled radiation/shape calculation.

Reproduction (executed code, condensed formatting; local /tmp/ps111.py):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import trapezoid, solve_ivp
def cusp(dx,a=.4):
    L=480.; n=round(L/dx); x=np.arange(n)*dx; mass=np.full(n,dx); mass[0]=dx/2
    diag=np.full(n,2/dx);diag[0]=1/dx-a
    diag=diag/mass+.25;off=-1/dx/np.sqrt(mass[:-1]*mass[1:])
    ev,V=eigh_tridiagonal(diag,off,select='v',select_range=(0,2.5)); w=np.sqrt(ev)
    assert abs(w[0]-np.sqrt(.25-a*a))<.0005 and ev[1]>.25
    rng=np.random.default_rng(111);r=rng.uniform(.5,1.5,3);z=(x-30)/10
    profiles={'gaussian':np.exp(-z*z/2),'power':(1+z*z)**-2,'random':sum(r[j]*np.exp(-((x-(20+10*j))/8)**2/2) for j in range(3))}
    ts=np.linspace(0,420,841);cut=round(70/dx)
    for name,env in profiles.items():
        c=V.T@(np.sqrt(mass)*env*np.exp(-.23j*x));c[0]=0
        c*=np.sqrt(.2/np.sum(w*abs(c)**2));c[0]=np.sqrt(.8/w[0])
        J=np.sum(w*abs(c)**2); E=np.sum(w*w*abs(c)**2);Jc=np.sum(w[1:]*abs(c[1:])**2)
        cap=(E-w[0]*abs(J))/(.5-w[0]); assert Jc<=cap+1e-12
        Z=c[:,None]*np.exp(1j*w[:,None]*ts);Y=V@Z;P=V@(1j*w[:,None]*Z)
        charges=np.imag(np.conj(Y)*P);qout=charges[cut:].sum(axis=0)
        flux=-off[cut-1]*np.imag(np.conj(Y[cut])*Y[cut-1]);fint=trapezoid(flux,ts)
        qerr=np.max(abs(charges.sum(axis=0)-J));ferr=abs(fint-(qout[-1]-qout[0]))
        assert qerr<1e-9 and ferr<1e-5 and qout[-1]>.12 and qout[-1]<cap+1e-5
        print('cusp',name,dx,w[0],E,Jc,cap,qout[0],qout[-1],ferr,qerr)
def escape(w):
    M=1.;J=1.;omega=w[0]
    def fun(t,Y):
        r,v,R,p=Y;f=np.exp(-r)
        return [v,omega**2*f*R**2/(2*M),p,J**2/R**3-omega**2*f*R]
    def H(Y):
        r,v,R,p=Y;return M*v*v/2+p*p/2+J*J/(2*R*R)+omega**2*np.exp(-r)*R*R/2
    init=[0,0,1/np.sqrt(omega),0]
    sol=solve_ivp(fun,[0,40],init,t_eval=np.linspace(0,40,801),rtol=1e-11,atol=1e-13,method='DOP853',max_step=.15)
    assert sol.success and np.min(sol.y[2])>0 and sol.y[0,-1]>10
    err=np.max(abs(H(sol.y)-H(np.array(init))));assert err<1e-8
    print('escape',w,sol.y[0,-1],sol.y[1,-1],err)
def mixed(w,kappa):
    x0,y0=.5,np.sqrt(3)/2;th=2*np.pi*np.arange(3)/3
    a=np.cos(th/2)/np.sqrt(y0);b=a*x0-np.sqrt(y0)*np.sin(th/2);M=20.
    def geo(x,y):
        z=a*x-b
        return a*a*y+z*z/y,2*a*z/y,a*a-z*z/y**2
    def value(Y):
        x,y,px,py=Y[:4];Q=Y[4:10].reshape(3,2);P=Y[10:16].reshape(3,2)
        G=Q@Q.T;np.fill_diagonal(G,0)
        E=y*y*(px*px+py*py)/(2*M)+.5*np.sum(P*P+w[:,None]**2*geo(x,y)[0][:,None]*Q*Q)+kappa/2*np.sum(G*G)
        J=Q[:,0]*P[:,1]-Q[:,1]*P[:,0]
        return E,J,2*np.arcsinh(np.sqrt(((x-x0)**2+(y-y0)**2)/(4*y*y0)))
    def fun(t,Y):
        x,y,px,py=Y[:4];Q=Y[4:10].reshape(3,2);P=Y[10:16].reshape(3,2);f,fx,fy=geo(x,y);W=w*w*np.sum(Q*Q,axis=1)/2
        G=Q@Q.T;np.fill_diagonal(G,0)
        return np.r_[y*y*px/M,y*y*py/M,-W@fx,-y*(px*px+py*py)/M-W@fy,P.ravel(),(-w[:,None]**2*f[:,None]*Q-2*kappa*G@Q).ravel()]
    ph=np.array([0.,.37,1.25]);Q=np.c_[np.cos(ph),np.sin(ph)]/w[:,None];P=np.c_[-np.sin(ph),np.cos(ph)]
    Y=np.r_[x0,y0,0.,0.,Q.ravel(),P.ravel()];E0,J0,_=value(Y)
    sol=solve_ivp(fun,[0,50],Y,t_eval=np.linspace(0,50,1001),rtol=1e-10,atol=1e-12,method='DOP853',max_step=.08)
    assert sol.success
    vv=[value(s) for s in sol.y.T];E=np.array([s[0] for s in vv]);J=np.array([s[1] for s in vv]);d=np.array([s[2] for s in vv])
    err=np.max(abs(E-E0));jerr=np.max(abs(J.sum(axis=1)-J0.sum()));ex=np.max(abs(J-J0));assert max(err,jerr)<1e-7
    if kappa:assert ex>.001
    else:assert ex<1e-7 and max(d)<1e-7
    print('mixed',w,kappa,ex,max(d),err,jerr)
if __name__=='__main__':
    for dx in [.2,.1]:cusp(dx)
    for w in [np.ones(3),np.arange(1.,4.)**-.5,np.random.default_rng(111).uniform(.7,1.4,3)]:
        escape(w)
        for k in [0,.03]:mixed(w,k)
~~~

Manager audit: check spectral charge sign and dimensional scale, the distinction between net spectral charge and local detector signal, the exact invariant escape trajectory versus finite mixed evolution, and distinguish prior P-Z98 charge floor from new cusp channel budget. No novelty priority claim; these are standard spectral/Noether mechanics applied to a specific model. No full physical discovery. RESUME HERE: construct a genuinely reciprocal core-to-cusp interaction with a dynamical soft bound frequency, and measure charge and energy flux separately; determine whether radiation itself can destabilize or arrest geometry. No zeta inputs; compare equal-threshold nonarithmetic controls. No changes to old research or schedules.
