# P-Z37 — 2026-12-03 — reciprocal structural crossing and absence of thermal merger pinning

Manager audit requested. This is the follow-up to P-Z36 7c21351c8f75e2a31ebfa3943e6dc44e97a5c4e7, whose full note and executed receipt were retrieved. Continuity: AGENTS 8db0201d, docs/RESEARCH_STATE ea4e4f49, continuity 61459cfd, runner protocol ca67d897, runner log 2d220dbe1, old CI summary 0b507336 (old gates not this calculation), manager BOARD 9ad1e10a through M37, ZERO_EXCLUSION 9dcabf1b through its latest main-file entry. Searched main lane/board for honeycomb, merger, structural selection, thermal free energy/log determinant. M-series includes thermal shape force and frozen versus thermal stress; do not claim discovery of phonon free energy or generic force curvature. P-Z36 derived fixed-spring honeycomb merger geometry; this note makes the merger coordinate dynamical and compares exact diabatic passage with fully thermal conditional equilibrium, not another prescribed stiffness/count sweep. P-Z26 was reduced two-mode reciprocal stability, not the present local spring array and closure selection question. All auxiliary peer files and full historical chats not exhaustively recovered. Background for thermodynamic context only: https://doi.org/10.1103/PhysRevB.96.014111 (abstract inspected; no use of its anharmonic equations). No old project files, gates, queues, CI registry, workflows or schedules modified.

## Autonomous local Hamiltonian

Use the P-Z36 positive scalar spring lattice, with equal masses m, onsite squared frequency b>0, fixed total bond strength S>0. Introduce a dimensionless uniform mechanical strain x with inertia per cell M and bare elastic energy per cell K(x-x0)^2/2. For clarity all energies below divided by m, lattice displacements measured in a fixed length unit, time in a fixed unit; M and K are accordingly normalized to mass and displacement units, K has squared-frequency units in this convention. The constitutive law is independently specified (not derived from RH): J0=a=S/(1+exp(-x)), J1=c(S-a), J2=(1-c)(S-a), 0<c<1. All J positive for finite x; sum is fixed. At x=0, J0=J1+J2. For every fixed c this is the merger of the two Bloch zeros associated with J0; in a sufficiently small neighborhood the other triangle inequalities hold strictly. Positive carrier frequency sqrt(C), C=S+b. Let u=(u_A,u_B), v=du/dt. Periodic even lattice, brackets denote cell average. Hamiltonian per cell:

H/m = M xdot^2/2 + K(x-x0)^2/2 + < [v_A^2+v_B^2 + b(u_A^2+u_B^2) + sum_j J_j(x)(u_A(R)-u_B(R+d_j))^2]/2 >.

Reciprocal local Newton equations for u and M xddot=-K(x-x0)-<sum J'_j(u_A-u_B,shifted)^2>/2 conserve H exactly. This is a global uniform strain coordinate with phenomenological material law; not an autonomously formed geometry or continuum elastic medium. No measured or fitted fundamental constants, no arithmetic input.

At checkerboard wave vector (pi,pi), let u_A=(q_++q_-)(-1)^(R1+R2)/sqrt(2), u_B=(q_+-q_-)(-1)^(R1+R2)/sqrt(2). This subspace is exactly invariant even for time-dependent x by spatial translation. F=J0-J1-J2=S tanh(x/2), C=S+b. The Hamiltonian restricts exactly to

H/m=M xdot^2/2+K(x-x0)^2/2 + [qdot_+^2+(C-F)q_+^2+qdot_-^2+(C+F)q_-^2]/2.

Hence qddot_+=-(C-F)q_+, qddot_-=-(C+F)q_-; M xddot=-K(x-x0)+F'(q_+^2-q_-^2)/2. No adiabatic approximation. q_-=qdot_-=0 remains exactly zero even on passage through F=0, by uniqueness of the coupled ODE. A nonzero q_+ trajectory cannot have q_+=qdot_+=0 at any finite time by the same uniqueness. As x passes through zero from negative to positive the prepared upper-frequency branch becomes the lower-frequency branch without any population transfer to the antisymmetric mode. There is no forced swap at the degeneracy. The instantaneous eigenvalue ordering sqrt(C+|F|) has a cusp, but assigning the same carrier to that ordered branch across zero would silently inject a symmetry-breaking mode-transfer rule; the actual symmetric eigenvalue sqrt(C-F) and its mechanical force are smooth. This directly excludes an automatic cusp-based mechanical lock at this merger in the specified symmetry sector. It does not exclude other preparations, symmetry-breaking perturbations, instabilities or nonlinear feedback.

Exact stationary preparation at x=0 can be constructed with two independent quadrature copies of each checkerboard oscillator; let r_+^2, r_-^2 be total squared displacement of the corresponding pair, constant in time for a circular preparation. The necessary/sufficient static force balance in this invariant preparation is K x0 + S(r_+^2-r_-^2)/4=0. Equal populations thus require x0=0, not an automatically selected strain. This is existence only, not a stability theorem. No claim the quadrature preparation is generic.

## All-phase thermal comparison: the merger is not an equilibrium singularity

At fixed x, integrate the classical harmonic wave coordinates and momenta at positive temperature. Set Theta=k_B temperature in the normalized per-cell energy unit. Gaussian integration gives wave free energy per cell, up to an x-independent constant,

f(x)=(Theta/2) average_k log det D(k,x),
D=C I - [[0,F_k],[conj(F_k),0]],
F_k=J0+J1 exp(i k1)+J2 exp(i k2).
det D=C^2-|F_k|^2 >= (C-S)(C+S)>0.

Dimensionful log has an arbitrary fixed squared-frequency determinant reference; derivative independent of it. Average is over the periodic phase grid or normalized continuous torus. Eigenvalue degeneracy is not a zero of det D, and f is real analytic near every finite real x, including the merger. For the continuum statement: compact torus and uniform positive determinant allow a complex analytic neighborhood in x at every real point (conjugate factor extended by opposite phases), uniform integration. Thus no thermodynamic cusp even in the infinite-lattice per-cell free energy at x=0. Exact derivatives

f'=(Theta/2)<Tr(D^-1 D')> = -Theta <Re(conj(F_k) F'_k)/(C^2-|F_k|^2)>,

f''=(Theta/2)<Tr(D^-1 D'' - D^-1 D' D^-1 D')>.

Using operator norm ||D^-1||<=1/b and ||D'||,||D''||<=S/2 (because 2|a'|<=S/2 and |a''|<=|a'|) yields |f''|<=Theta[(S/2)/b + (S/2)^2/b^2]. This is uniform in x, c, lattice size; the trace bound cancels the factor 1/2. If K exceeds this bound, the total potential g=K(x-x0)^2/2+f is strictly convex and coercive (f bounded since the eigenvalues lie in [b,b+2S]), with one minimum. Closure is its equilibrium iff x0=f'(0)/K, a single rest strain for each c and temperature. Its response to rest-strain change is dx_eq/dx0=K/(K+f''(x_eq))>0, so no open plateau at x=0. The full finite-temperature strain distribution, if included, is not a delta at the minimum; this is the conditional free-energy minimum/large-system most probable value, not a claim of isolated real-time relaxation. The thermal ensemble is a distinct preparation from the coherent autonomous trajectory. Both are derived from the same Hamiltonian. Nothing singular happens in the thermodynamic force at the spectral merger for this pinned Gaussian model, despite P-Z36's changed low-beat count exponent.

## Executed local experiment

NumPy/SciPy in local container, OPENBLAS_NUM_THREADS=1 python /tmp/pz37.py, exit 0. 8x8 periodic arrays, explicit reciprocal bond force, full real space local wave accelerations and one strain. 13 controls across directional shares: equal split, four power-law relative splits, eight seeded random splits. Three amplitudes each; 39 base trajectories and nine higher-resolution repetitions, each 401 sample times in [0,2]. Initial strain -.35, strain velocity .55, structural rest .2, normalized M=K=1, S=3,b=.49. Every trajectory passed x=0 and ended x=.934173462 to 1.11310346; these inputs intentionally give crossing energy, not evidence that arbitrary trajectories cross. Some initial profiles need not be in the strict triangle region for the other bonds; the tested checkerboard eigenvalue crossing at x=0 is still exact. Max relative energy drift 2.41077713e-10, max antisymmetric displacement/velocity difference 2.99760217e-15, max independent scalar-vs-array trajectory discrepancy 1.88385085e-10, max tolerance refinement discrepancy 1.2567902274440712e-10. The random controls are random across directions, not spatial disorder. Thermal calculations use K=20 (different preparation, explicitly declared), Theta=.1,.5,1; curvature upper bound <12.44 for these values. 117 equilibrium roots, each repeated on 128^2 and 256^2 phase meshes; matched rest strain f'(0)/K ranged from -.003136173683605094 to -.0001369878059526861. Moving rest strain by +/- .1 displaced equilibrium by at least .10004903838530536 in magnitude; at the matched value x=0 to numerical tolerance by construction. Max analytic-vs-centered-difference gradient discrepancy 1.522422118926947e-11; grid root difference 6.979286787579418e-19 (roundoff-scale grid agreement, not certified error bounds). All assertions passed. Controls and numerical inputs selected by investigator, not universal constants.

Reproduction (executed script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import expit
from scipy.optimize import brentq
rng=np.random.default_rng(20261203)
S=3.; pin=.49; C=S+pin; M=1.; K=1.
def coeff(x,share):
    a=S*expit(x); ap=a*(1-a/S)
    return np.array([a,share*(S-a),(1-share)*(S-a)]),np.array([ap,-share*ap,-(1-share)*ap])
n=8; ix,iy=np.indices((n,n)); shape=(2,n,n); size=2*n*n
phase=(-1.)**(ix+iy)
def accel(u,J):
    a,b=u
    return np.array([-C*a+J[0]*b+J[1]*np.roll(b,-1,0)+J[2]*np.roll(b,-1,1),-C*b+J[0]*a+J[1]*np.roll(a,1,0)+J[2]*np.roll(a,1,1)])
def force(u,Jp):
    a,b=u
    return -.5*sum(j*np.mean((a-np.roll(np.roll(b,-dx,0),-dy,1))**2) for j,(dx,dy) in zip(Jp,[(0,0),(1,0),(0,1)]))
def run(share,x0,vel,amp,rtol=2e-10):
    x=-.35;u=np.array([phase,phase])*amp/np.sqrt(2);v=np.zeros_like(u)
    y0=np.r_[x,vel,u.ravel(),v.ravel()]
    def rhs(t,y):
        x,xd=y[:2];u=y[2:2+size].reshape(shape);v=y[2+size:].reshape(shape);J,Jp=coeff(x,share)
        return np.r_[xd,(-K*(x-x0)+force(u,Jp))/M,v.ravel(),accel(u,J).ravel()]
    def energy(y):
        x,xd=y[:2];u=y[2:2+size].reshape(shape);v=y[2+size:].reshape(shape);J,_=coeff(x,share)
        return .5*M*xd**2+.5*K*(x-x0)**2+.5*np.sum(np.mean(v*v-u*accel(u,J),axis=(1,2)))
    t=np.linspace(0,2.,401);sol=solve_ivp(rhs,(0,t[-1]),y0,t_eval=t,rtol=rtol,atol=rtol*.01,method='DOP853');assert sol.success
    y=sol.y; x=y[0]; u=y[2:2+size].reshape(*shape,-1); v=y[2+size:].reshape(*shape,-1)
    q=np.mean((u[0]+u[1])*phase[:,:,None],axis=(0,1))/np.sqrt(2);qd=np.mean((v[0]+v[1])*phase[:,:,None],axis=(0,1))/np.sqrt(2)
    leak=max(np.max(np.abs(u[0]-u[1])),np.max(np.abs(v[0]-v[1])))
    E=np.array([energy(z) for z in y.T]);dr=np.max(abs(E/E[0]-1));assert dr<2e-8 and leak<1e-10 and x[-1]>.05 and np.min(q*q+qd*qd)>1e-9
    def reduced(t,z):
        x,xd,q,qd=z;F=S*np.tanh(x/2);Fp=S/2/np.cosh(x/2)**2
        return [xd,(-K*(x-x0)+Fp*q*q/2)/M,qd,-(C-F)*q]
    rr=solve_ivp(reduced,(0,t[-1]),[-.35,vel,amp,0],t_eval=t,rtol=rtol*.1,atol=rtol*.001,method='DOP853');err=np.max(abs(rr.y-np.array([x,y[1],q,qd])));assert err<1e-7
    return np.array([x[-1],dr,leak,err]),y
shares=[.5]+[1/(1+2**p) for p in [.25,.5,1,2]]+list(rng.uniform(.08,.92,8))
rows=[];ref=[]
for i,s in enumerate(shares):
    for amp in [.1,.3,.6]:
        r,y=run(s,.2,.55,amp);rows.append(r)
        if i in [0,5,12]:
            rr,z=run(s,.2,.55,amp,2e-12);ref.append(np.max(abs(y-z)))
print('trajectories',len(rows),'refinements',len(ref),'ranges',np.min(rows,axis=0),np.max(rows,axis=0),'refmax',max(ref))
assert max(ref)<1e-7
def thermal(x,share,n,T):
    k=2*np.pi*(np.arange(n)+.5)/n; e=np.exp(1j*k);J,P=coeff(x,share)
    a=J[0]+J[1]*e[:,None]+J[2]*e[None,:]; b=P[0]+P[1]*e[:,None]+P[2]*e[None,:]
    det=C*C-abs(a)**2
    return T/2*np.mean(np.log(det)), -T*np.mean(np.real(a.conj()*b)/det)
rs=[];errs=[];res=[]
for s in shares:
    for T in [.1,.5,1.]:
        kap=20.; fc,gc=thermal(0,s,128,T);xc=gc/kap
        for offset in [-.1,0,.1]:
            rest=xc+offset
            def g(x,n=128):return kap*(x-rest)+thermal(x,s,n,T)[1]
            x=brentq(g,-1,1,xtol=1e-13);x2=brentq(lambda x:g(x,256),-1,1,xtol=1e-13)
            fd=(thermal(x+1e-5,s,128,T)[0]-thermal(x-1e-5,s,128,T)[0])/2e-5
            errs.append(abs(fd-thermal(x,s,128,T)[1]));res.append(abs(x-x2));rs.append((offset,x,xc))
            assert abs(x)<1e-10 if offset==0 else np.sign(x)==np.sign(offset) and abs(x)>.05
print('thermal roots',len(rs),'max derivative discrepancy',max(errs),'grid discrepancy',max(res),'matched rest range',min(r[2] for r in rs),max(r[2] for r in rs),'min abs nonmatched',min(abs(x) for o,x,c in rs if o))
assert max(errs)<1e-8 and max(res)<1e-8
~~~

Thermal numerical mesh is midpoint shifted, not the exact finite 8x8 thermal grid; it approximates the infinite periodic torus. The analytic bound applies to both. The code repeats the same symmetry sector for all coherent controls; this is deliberate for exact test of branch ordering, not an experimental claim of robustness to symmetry-breaking disorder. No hardware/CI replay or annealing dynamics performed.

## Discriminating experiment and decision

Use a reciprocal mechanical array with a calibrated uniform compliant strain controlling the bonds, independent measurements of J_j(x), pin stiffness and x. Prepare checkerboard motion with identical A/B phase in the upper band at negative x; release strain with independently measured kinetic energy. Track both symmetric and antisymmetric displacements, their relative phase, strain and total energy. Predict symmetry identity survives the crossing even though ordered branch label reverses, rather than a cusp or required switching. Separately equilibrate many cells at known temperature and measure mean force as a function of imposed strain; predict smooth force at positive-frequency merging. With stiff bare mechanical potential, vary rest strain; equilibrium crosses closure at one calibrated rest setting, not a robust plateau. Other modes, spatial variations, anharmonicity, damping, structural localization and bath are explicit untested effects. This is an internally closed model obstruction to a particular automatic-lock explanation, not a universal physical discovery, RH falsification or novel condensed-matter phenomenon. No independently generated logarithmic frequency hierarchy or prime spectrum, no progress on H tail. P1/G1 OPEN. Manager should audit scope and formulas independently. No notification warranted.

RESUME HERE: retire this uniform-strain pinned honeycomb closure selector as sufficient arithmetic generator; do not repeat strain/profile sweeps. A genuinely distinct next test should concern a native multiplicative scale mechanism with independent flux observable (e.g. conservative graded waveguide or cascade whose strain responds locally rather than globally), first check manager M5 and U1 inverse-square/log-wave work and spiral computation overlap. Do not insert the target log/primes/half threshold into material law. Preserve all prior evidence and schedules.
