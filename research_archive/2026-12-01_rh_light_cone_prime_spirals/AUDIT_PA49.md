# PA49 — fixed-material elastic string: inverse-length dispersion versus longitudinal stability
2026-12-03. Independent audit; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped mechanical identities and locally executed nonlinear checks. Not a fundamental-law discovery or a general RH falsification.

Preflight: root AGENTS read (prior PA48 anchor 8db0201d), state 4b9a3263, research log 27f612a6, protocol ca67d897, continuity 61459cfd, BOARD M49 c3b83207efdec0762f94b8ef615c22776abfbe71, PA48 previous equality result read. No separate project AGENTS (404). Manager M49 reports unrelated Cathedral CI PASS; not independently rechecked for this run. Board keyword search and canonical state/log searches did not recover this specific central-spring obstruction; older auxiliary files, M35–39 backlog and November conversations not exhaustively retrieved. No priority claim. Standard mechanics cross-check: https://doi.org/10.1016/S0022-0396%2802%2900078-5 (nonlinear elastic string in material coordinates); derivation below independent. All prior files, queues, gates, workflows and schedules unchanged.

## Audit M49
For R_i=1+u_(i+1)-u_i, S_i=(R_i+R_(i-1))/2, m_i=S_i^a, the two adjacent kinetic terms differentiate to -a/4 times the sum of p²/(m S). Pdot=D_i-D_(i-1) and wave flux difference signs correct. At the stated standing-wave preparation, Dq=-A w sin(k(i+1/2)); difference of squared neighboring sines gives sin(2ki)sin k, reproducing the signed acceleration. For qdot=p/m, p=0 and m'=0 at t=0, the third derivative of p/m is p'''-3 p' m'', hence the manager's fourth derivative including the positive 3w² q m2 term is correct. Require nonaliased receiver and smooth positive R. No independent replay of manager trajectories or full closed coefficient audit; assigned exact-certification lane owns that. Global energy and two translation momenta follow from Hamiltonian. Nearest-neighbor ODE is not a strict compact-support causal PDE. Importantly, the effective oscillator mass m_i=S_i^a is not automatically the physical mass of a conserved material cell. It could represent another field coordinate, but then its kinetic terms and work must be separately derived. This audit changes mechanism, not another a,b,K sweep.

## Exact constitutive discriminator
Let X denote reference length, rho0 positive reference line mass density, r(X,t) the Cartesian material position, R=|r_X| dimensionless stretch. Ideal flexible hyperelastic string with no bending, independent internal modes or external work at fixed ends:
L=int [rho0 |r_t|²/2 - W(|r_X|)] dX.
W has units energy/reference length; F(R)=W'(R) has units force, positive tension. The physical mass of a material segment is constant, not proportional to R. Euler-Lagrange gives rho0 r_tt=partial_X(F(|r_X|)r_X/|r_X|); exact energy flux -r_t dot F r_X/|r_X|. Linearize about r=RX e_x: longitudinal displacement u and transverse y satisfy rho0 u_tt=F'(R)u_XX, rho0 y_tt=(F(R)/R)y_XX. This follows from the Hessian of W(|v|), which has radial eigenvalue F' and transverse F/R. At fixed reference wave number K>0 (fixed material mode number), omega_T²=K² F/(rho0 R); omega_L²=K² F'/rho0. Physical wavelength grows as R, physical squared wave speeds are c_T²=R F/rho0 and c_L²=R² F'/rho0. Thus the exact local stretch derivative satisfies
nu := -d log omega_T/d log R = (1-R F'/F)/2 = (1-c_L²/c_T²)/2.
A strictly longitudinally stable tensile branch has F'>0 and nu<1/2; nonnegative tangent modulus gives nu<=1/2. For any R2>R1 in a stable interval, omega_T(R2)/omega_T(R1)>=sqrt(R1/R2) because F is nondecreasing. This is a bound on the same material mode, not a fixed physical wave number or an arbitrary variable-mass resonator.

Exact inverse-length law omega_T proportional to 1/R on an interval requires F=C/R and F'=-F/R. Every nonzero longitudinal mode then has growth rate gamma_L=omega_T at the same reference wave number. More generally local nu>1/2 implies gamma_L/omega_T=sqrt(2nu-1). The continuum negative-modulus branch is not a well-posed ordinary hyperbolic elastic wave system at arbitrarily high wave number; a discrete material chain supplies a finite short-distance cutoff. This identity is a specific obstruction to deriving the manager's inverse-length stable clock from a passive tensile string of fixed material mass, not an exclusion of other wave systems (e.g. electromagnetic cavity, exchange of matter, bending or other internal degrees). Neither nu=1/2 nor nu=1 is uniquely selected by arithmetic.

Second independent restriction: in a uniformly stretched isolated system with positive tension F=C/R throughout the expansion, W(R)-W(R0)=C log(R/R0); if the other energy contributions are nonnegative or bounded below, fixed finite total energy bounds log stretch. A stable positive nondecreasing tension instead costs at least F(R0)(R-R0) per reference length. No indefinite uniform ballistic expansion of that same conserved tensile material at finite energy, without another source or a change of constitutive branch. This is an energy restriction along hypothetical uniform configurations, not a claim that free endpoints actually follow uniform expansion. For concave log energy, nonuniform collapse can invalidate a global lower bound, so do not extend to arbitrary configurations.

## Discrete exact control and physical experiment
N internal beads at equilibrium positions (iR,0), immobile endpoints (no work after preparation); positive fixed bead masses m_i (also randomized controls). Identical central pair potential with F(r)=F0(r/R0)^p, F0>0. For bond length r measured in chosen length units, W(r)-W(R0)=F0 R0*((r/R0)^(p+1)-1)/(p+1), or F0 R0 log(r/R0) for p=-1. This potential has F0 at R0 for all p, so exactly same transverse frozen spectrum at the calibrated length, independent of p. D is fixed-end incidence, L=D^T D, generalized eigenvalues lambda of L v=lambda M v. Hessians are (p F0/R0)L and (F0/R0)L, so both branches share eigenvectors, with omega_L²=p omega_T² even with random masses. The actual nonlinear Cartesian force is F(|z|)z/|z|; no arithmetic, prescribed temporal scaling, or fitted spectrum. The inverse-length p=-1 case is deliberately chosen as test of derived necessary condition. Fixed endpoints are static preparation constraints, not an autonomous expanding actuator. Energy at a saddle can be signed relative to equilibrium; do not normalize conservation by an almost cancelling initial perturbation energy.

Physical discriminator: independently calibrate force vs length with fixed material mass. At several lengths measure small transverse resonance and longitudinal pulse speed or instability. Compare finite strain derivative to predicted nu; negative tangent modulus should destroy stable longitudinal propagation even if transverse resonance remains real. A controlled finite discrete test can compare positive and negative tangent springs at matched tension, spacing and masses. Any negative stiffness apparatus must be constrained to its local operating range; bending, friction, prestress source work, nonlocal couplings, variable material mass and finite aperture can change the model. Actual lab materials and uncertainty not measured. Nonlinear simulations use small amplitudes to test local linear discriminator, not long-time fragmentation or arithmetic statistics.

## Execution receipt
Local Python NumPy/SciPy; 44 final main full nonlinear integrations (36 matched spectra across three sizes/calibrations, uniform and random masses and six p exponents, plus 8 randomized profiles), 6 tolerance comparison integrations. Each also checks independent numerical force Jacobian and length-frequency derivative. All final assertions passed. At t=2.4/omega_T, p=-1 longitudinal projection 5.5569409185–5.5569497472 vs cosh(2.4)=5.55694716697, transverse projection -0.7373941956 to -0.7373925532 vs cos(2.4)=-0.73739371554. p=0 longitudinal nearly unchanged; positive p oscillatory, p=-.6 gives growth projection ~3.28667. Maximum normalized modal error 1.32746037138e-6, maximum endpoint refinement discrepancy 2.84931189753e-10. First direct equilibrium-subtracted potential evaluation suffered cancellation: max apparent energy discrepancy 6.32354348844e-4 in perturbation energy units; all then-current assertions passed. Repeated all 50 integrations with stable rationalized length and local Taylor energy evaluation (through degree 8, |extension/R|<.001 checked, not interval-certified). Final max absolute energy drift divided by noncancelling perturbation scale 7.75799858999e-9. Numerical conservation is a check, exact conservation follows from Hamiltonian; no independent CI or laboratory validation. Generic power and randomized controls are physical constitutive variations, not random arithmetic matrices.

Exact final executed script (/tmp/pa49.py, OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
rng=np.random.default_rng(49120349)
rows=[]; refs=[]
def run(N,R,F,p,m,tol=2e-11,amp=1e-6):
    # N internal beads, two immobile ends. All quantities dimensionless.
    D=np.diff(np.eye(N+2),axis=0)[:,1:-1]
    L=D.T@D; W,V=eigh(L,np.diag(m)); j=N//2; lam=W[j]; e=V[:,j]; e=e/np.max(abs(e))
    omega=np.sqrt(F/R*lam); nu=(1-p)/2
    def freq(r): return np.sqrt(F*(r/R)**p/r*lam)
    slope=np.log(freq(R*1.001)/freq(R/1.001))/(2*np.log(1.001))
    assert abs(slope+nu)<1e-10
    # Derivative of pair force: finite differences, not Hessian assembled from target ratio.
    def force(z):
        r=np.linalg.norm(z,axis=-1); return (F*(r/R)**p/r)[...,None]*z
    h=1e-5*R; b=np.array([R,0.]); J=np.column_stack([(force(b+h*d)-force(b-h*d))/(2*h) for d in np.eye(2)])
    assert np.max(abs(J-np.diag([p*F/R,F/R])))<1e-8
    def rhs(t,y):
        u,v=y.reshape(2,N,2); z=np.column_stack([np.full(N+1,R),np.zeros(N+1)])+D@u
        return np.r_[v.ravel(),(-D.T@force(z)/m[:,None]).ravel()]
    def energy(y):
        u,v=y.reshape(2,N,2); z=np.column_stack([np.full(N+1,R),np.zeros(N+1)])+D@u
        dx,dy=(D@u).T; r=np.linalg.norm(z,axis=1)
        x=(2*R*dx+dx*dx+dy*dy)/(R*(r+R)); assert np.max(abs(x))<.001
        # W(r)-W(R)-F*dx. sum dx=0. Stable expansion through x^8.
        U=F*dy*dy/(r+R+dx); c=1.
        for n in range(2,9):
            c*= (p+2-n)/n
            U+=F*R*c*x**n
        return np.sum(U)+np.sum(m[:,None]*v*v)/2
    y0=np.zeros((2,N,2)); y0[0,:,0]=amp*e; y0[0,:,1]=amp*e
    # Same frozen transverse spectrum for every p at given R,F,m. Simulate both perturbations.
    t=np.linspace(0,2.4/omega,241)
    sol=solve_ivp(rhs,(0,t[-1]),y0.ravel(),t_eval=t,method='DOP853',rtol=tol,atol=tol*1e-5)
    assert sol.success
    u=sol.y[:2*N].reshape(N,2,-1); v=sol.y[2*N:].reshape(N,2,-1)
    den=amp*np.dot(m*e,e); A=np.einsum('i,ijt->jt',m*e,u)/den
    pred=np.array([np.cosh(np.sqrt(-p)*omega*t) if p<0 else np.cos(np.sqrt(p)*omega*t),np.cos(omega*t)])
    err=np.max(abs(A-pred)/(1+abs(pred))); assert err<5e-4,(N,R,F,p,err)
    energies=np.array([energy(y) for y in sol.y.T]); scale=F/R*amp**2*np.dot(e,e)
    edrift=np.max(abs(energies-energies[0]))/scale
    # Signed energy relative to equilibrium can cancel for p=-1; use perturbation scale instead.
    assert edrift<2e-6,edrift
    return np.array([err,edrift,slope,A[0,-1],A[1,-1],np.min(np.linalg.norm(np.column_stack([np.full(N+1,R),np.zeros(N+1)])+D@u[:,:,-1],axis=1))])
for N,R,F in [(12,1.,1.),(18,1.4,.8),(24,.85,1.5)]:
 for mass in [np.ones(N),rng.uniform(.5,1.8,N)]:
  for p in [-1.,-.6,0.,.5,1.,2.]: rows.append((p,run(N,R,F,p,mass)))
for _ in range(8):
 N=16;R,F=rng.uniform(.7,1.5,2);p=rng.uniform(-1.2,2);m=rng.uniform(.6,1.6,N);rows.append((p,run(N,R,F,p,m)))
for p in [-1.,0.,1.]:
 m=np.ones(12);a=run(12,1.,1.,p,m);b=run(12,1.,1.,p,m,tol=2e-13);refs.append(np.max(abs(a[[3,4,5]]-b[[3,4,5]])))
assert max(refs)<1e-6
print('runs',len(rows),'refinement',2*len(refs),'max normalized mode error',max(r[0] for p,r in rows),'max scaled energy error',max(r[1] for p,r in rows),'max refinement',max(refs))
for p in [-1.,-.6,0.,.5,1.,2.]:
 a=np.array([r for p0,r in rows if p==p0]);print(p,'slope',a[:,2].min(),a[:,2].max(),'longitudinal',a[:,3].min(),a[:,3].max(),'transverse',a[:,4].min(),a[:,4].max())
~~~

Manager handoff: M49 derivative signs and material-coordinate caveat accepted; no independent replay of M49. For a genuinely conserved material string, inverse-length transverse dispersion forces a negative longitudinal modulus and equal-mode growth rate, while even stable half-power law is a marginal constant-tension branch, not universal arithmetic. Uniform infinite expansion also needs unbounded work under exact inverse-length tensile constitutive law. Next distinguish fixed-material elastic modes from independent propagating field with reciprocal moving boundary (e.g. electromagnetic field); derive physical source stress and kinetic terms before assigning frequency scaling, and avoid overlap with other lanes. No prime spectrum generation or RH-specific prediction. No user-facing notification warranted. P1/G1 OPEN.