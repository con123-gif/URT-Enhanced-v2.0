# PSI111 — local inductive circuit removes the constant-hopping flat geometry
2026-12-06. Manager handoff; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact frozen circuit results and conservation. P1/G1 OPEN. No discovery notification.

Preflight: read AGENTS.md, opening RESEARCH_STATE, RESEARCH_LOG and protocol/continuity sections, BOARD tail through M122 (84d9e91ddccb40331f89354598b0220d295d1a73), SPIRAL_INTERACTIONS and SCATTERING tails. Native CI summary e38d2d55a8f5acfb631bc347101e70339a001d48 at 21:10:26Z PASS for 4bd3b34, not this work. PSI110 commit 708d34a3d2de336f92661a328bfb72090cf17d13 actual patch read: constant all-to-all hopping has flat ground manifold at gN=1. Personal context retrieval: P-U14 fixed actions select square-root ratios, P-U15 transmissive junction midpoint, PS110 conserved individual circular charges stabilize geometry, PS111 open cusp charge radiation breaks protection; these are distinct and not independently re-executed. Full historical transcripts, other ledgers and raw historical certificates not all recovered. The new model uses real circuit energies rather than prescribing constant complex hopping, and does not assert equivalence to the open scattering network. No other specialist files, native registry, old gates or workflows edited.

## Physically specified reciprocal model

N >= 3 electrically isolated ideal LC nodes on a connected cycle, one ground inductor L0 per node, one inductor Llink per edge, variable overlap capacitances C_i=C0*x_i, x_i>0 and sum x_i=N, mechanical equal masses constrained to redistribute total overlap. Fixed gap and linear overlap, negligible fringe field, no elastic restoring potential or losses. For node flux Phi_i the electrical Lagrangian is (1/2) sum C_i dot(Phi_i)^2 minus (1/2L0) sum Phi_i^2 minus (1/2Llink) sum_edges (Phi_i-Phi_j)^2. Add mechanical kinetic energy and impose the area constraint. The conjugate charge is Q_i=C_i dot(Phi_i). This circuit follows standard node-flux energy, e.g. https://doi.org/10.1002/qute.202100054 Appendix A (general LC Hamiltonian, not a source for the present theorem). No number-theoretic input.

Dimensionless time omega0*t_phys, omega0=(L0*C0)^(-1/2), voltage V0, energy E0=C0*V0^2, flux V0/omega0, charge C0*V0. If physical overlap length is ell0*x, M=m*ell0^2*omega0^2/E0. Let g=L0/Llink>0, K=I+g L_cycle, D=diag(x). The Hamiltonian is
H=M |v|^2/2 + q^T D^-1 q/2 + f^T K f/2,
dot(f)=D^-1 q, dot(q)=-K f,
M dot(v)=P ( (q_i/x_i)^2/2 ), dot(x)=v,
where P=I-11^T/N, initially sum v=0. Conservation follows by differentiating: electrical work -sum(q_i/x_i)^2 v_i/2 cancels mechanical work; magnetic and electrical terms cancel exactly. Individual capacitor energies and wave mode actions need not be conserved. Frozen squared frequencies are generalized eigenvalues K u=omega^2 D u; in normalized electrical coordinates the reciprocal link stiffness is -g/sqrt(x_i*x_j), not constant. This is a different physically implementable lumped regime from PSI110's bare frequency 1/x; therefore not an isolated experiment changing hopping alone. The frequency law here is 1/sqrt(x) for an isolated node.

## Exact geometry theorem

For arbitrary connected positive-inductor graph with identical ground inductors, define mu(x)=omega_min(x)^(-2)=lambda_max(K^-1/2 D K^-1/2). It is convex because it is the supremum of linear functions. For x strictly positive the maximizing vector corresponds to u with strictly positive components: K^-1 is strictly positive (irreducible nonsingular M-matrix, or geometric series after positive diagonal shift), and Perron applied to D^1/2 K^-1 D^1/2 establishes simplicity/positivity. If equality holds in convexity for two distinct positive x,y, a common maximizing vector gives D(x)u=mu(x)Ku and D(y)u=mu(y)Ku. Since no u component vanishes, x/mu(x)=y/mu(y). Equal sums imply x=y, contradiction. Thus strict convexity on the interior simplex. A convex function cannot have a local maximum there unless flat; strict convexity excludes this. Consequently omega_min has no interior local minimum at any g>0. No isolated golden or logarithmic geometry is selected on this single-mode fixed-action ground energy surface.

Stronger: uniform x=1 uniquely maximizes omega_min, with value 1. Testing Rayleigh quotient u=1 gives omega_min^2<=1 since K1=1 and sum x=N; equality requires 1 to be an eigenvector, hence x=1. At the boundary, mu(x)<=N max_i (K^-1)_ii, by convex decomposition into simplex vertices. Bound attained at a vertex with largest inverse diagonal. For every interior x the inequality is strict: the maximizing vector would otherwise simultaneously maximize at all vertices, impossible since the vertex matrices are rank-one with nonparallel K^-1/2 e_i. Thus inf omega_min=1/sqrt(N max_i(K^-1)_ii), approached by concentrating capacitance at one site. No assertion that singular zero capacitance is physically reachable or that an undamped trajectory converges. On the cycle all vertices are equivalent; equal-ground frequency has no flat critical coupling. Exact ground-surface prediction does not require adiabatic dynamics, but interpreting it as mechanical potential J*omega assumes prepared single mode and adiabatic invariance of J; full Hamiltonian does not conserve J in general.

Uniform curvature: for sum-zero unit perturbation d in a K-eigenspace with kappa>1, expand K u=lambda D u about normalized u0=1/sqrt(N), lambda0=1. First derivative lambda'=0, u'=d/(sqrt(N)*(kappa-1)) up to a multiple of u0; differentiating again and projecting onto u0 yields lambda''=-2/[N*(kappa-1)]. Thus omega_min''=-1/[N*(kappa-1)]. With peak voltage A and uniform single-mode action J=N*A^2/2, the slow adiabatic mechanical growth prediction is r=A/sqrt(2*M*(kappa-1)). This is a slow-response approximation, not a uniform-in-g Floquet theorem. The optical gap closes when g approaches zero or N grows at fixed g.

## Exact dynamical linearization and numerical falsification of finite-mass extrapolation

Uniform periodic orbit x=1, v=0, f=A sin(t)1, q=A cos(t)1 is exact because equal voltage gives zero projected mechanical force. For transverse K-eigenmode kappa, let (d,v,F,Q) be perturbations of shape, shape velocity, flux and charge. With c=A cos(t):
d'=v; M v'=-c^2 d+cQ; F'=Q-cd; Q'=-kappa F.
Real periodic matrix, trace zero so its monodromy determinant is exactly one. Integrate its fundamental matrix through 2pi, extract max log modulus / period. Slow heuristic F~A sin(t)d/(kappa-1) and average cos^2=1/2 gives the growth prediction above (no rigorous error estimate). Physical discriminator: vary mechanically calibrated mass and independently measured Llink, compare mode-resolved perturbation growth, using voltage probes and overlap displacement; distinguish uniform electrical eigenfrequency from mechanical growth, and fixed-action energy surface from actual trajectories. A sufficiently slow wall response should approach the predicted rate, while fast or near-degenerate systems need full Floquet dynamics. No prime delays or zeta amplitudes were used.

Executed in local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 45 curvature checks max relative finite difference error 9.63996148e-6; 378 strict convexity tests (golden geometric profile, generic sqrt profile and seeded random profiles), min Jensen gap 0.000303679745; min sampled interior omega gap 0.0942299032; 27 approach-to-vertex checks. 33 Floquet integrations for kappa=1.4,2,3,5,7,1+2phi and 5 seeded random kappa, M=100,10000,1000000; determinant discrepancy <=4.5163873e-13; at M=1e6 rate prediction max relative discrepancy 2.4138852e-5. Numerical not interval enclosed. 18 full reciprocal nonlinear trajectories (N=4,6,8, M=100,1000), no frozen approximation; peak relative energy drift 5.13141662e-9, length sum drift 2.22044605e-14. Observed amplification over 5 nominal slow e-folds from initially zero mechanical velocity:
M100: 37.5711,72.1539,74.0890,46.3212,73.1974,74.0179,15.5531,72.1540,74.0179.
M1000: 66.4069,74.0031,74.1993,69.5809,74.0869,74.1905,39.4492,74.0032,74.1905.
Adiabatic cosh(5)=74.20995. Original preliminary assertion growth>20 at M100 failed for N8,g=.3,j1: actual 15.5531. Preserved as a counterexample to unjustified finite-mass quantitative extrapolation; removed this unsupported growth assertion (not a conservation tolerance change), reran complete certificate and added M1000 measurements. Final assertions on conservation, interior bounds, frozen curvature and slow Floquet agreement all passed. Finite nonlinear trajectories are not proof of long-time collapse, not independent solver validation and not laboratory measurements. Geometry, inductance ratios, masses, initial preparations, seed, time windows and tolerance are selected controls, not universal derived constants. No golden-specific selection, logarithmic spectrum or RH law.

Replay of executed final certificate:
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(11101)
def matrices(n,g):
    L=2*np.eye(n)-np.roll(np.eye(n),1,axis=0)-np.roll(np.eye(n),-1,axis=0)
    return np.eye(n)+g*L,L
def omega(K,x):return np.sqrt(eigh(K,np.diag(x),eigvals_only=True)[0])
phi=(1+np.sqrt(5))/2
curv=[];convex=[];bounds=[]
for n in [4,6,8]:
 for g in [.2,1.,3.]:
    K,L=matrices(n,g);k,U=eigh(K);B=np.linalg.inv(K);lower=1/np.sqrt(n*np.max(np.diag(B)))
    for j in range(1,n):
        d=U[:,j];h=1e-3;actual=(omega(K,1+h*d)+omega(K,1-h*d)-2)/h**2
        pred=-1/(n*(k[j]-1));curv.append(abs(actual/pred-1));assert abs(actual/pred-1)<2e-5
    def v(x):return 1/omega(K,x)**2
    profiles=[phi**np.arange(n),(1+np.arange(n))**.5,*rng.uniform(.2,2,(40,n))]
    for x in profiles:
        x=x*n/x.sum();y=rng.uniform(.2,2,n);y*=n/y.sum();t=.37
        err=t*v(x)+(1-t)*v(y)-v(t*x+(1-t)*y);convex.append(err);assert err>0
        b=omega(K,x)-lower;bounds.append(b);assert b>0
    for eps in [1e-2,1e-4,1e-6]:
        x=np.full(n,eps);x[0]=n-(n-1)*eps
        assert 0<omega(K,x)-lower<2*eps
print('curvature checks',len(curv),'max rel',max(curv),'strict convex checks',len(convex),'min Jensen gap',min(convex),'min interior spectral gap',min(bounds))
def floq(k,M,A=1.):
    def f(t,Y):
        c=A*np.cos(t);B=np.array([[0,1,0,0],[-c*c/M,0,0,c/M],[-c,0,0,1],[0,0,-k,0]])
        return (B@Y.reshape(4,4)).ravel()
    z=solve_ivp(f,[0,2*np.pi],np.eye(4).ravel(),rtol=2e-12,atol=2e-14,method='DOP853');assert z.success
    Y=z.y[:,-1].reshape(4,4);ev=np.linalg.eigvals(Y);growth=np.log(max(abs(ev)))/(2*np.pi)
    return growth,abs(np.linalg.det(Y)-1)
fl=[]
for k in [1.4,2.,3.,5.,7.,1+2*phi,*rng.uniform(1.3,8,5)]:
 for M in [100,10000,1000000]:
    rate,det=floq(k,M);pred=1/np.sqrt(2*M*(k-1));fl.append((k,M,rate,pred,det));assert det<1e-9
    if M==1000000:assert abs(rate/pred-1)<.002
print('floquet',len(fl),'max det error',max(r[4] for r in fl),'slow max relative error',max(abs(r[2]/r[3]-1) for r in fl if r[1]==1000000))
def run(n,g,M,j,eps=1e-4):
    K,L=matrices(n,g);k,U=eigh(K);d=U[:,j];d-=d.mean();d/=np.linalg.norm(d);kappa=k[j]
    x=1+eps*d;lam,u=eigh(K,np.diag(x));u=u[:,0];u*=np.sign(u.sum())*np.sqrt(n)
    q=x*u;f0=np.zeros(n);v0=np.zeros(n)
    pred=1/np.sqrt(2*M*(kappa-1));T=5/pred
    def f(t,z):
        x,v,y,q=np.split(z,4);voltage=q/x;F=voltage**2/2
        return np.r_[v,(F-F.mean())/M,voltage,-K@y]
    sol=solve_ivp(f,[0,T],np.r_[x,v0,f0,q],method='DOP853',rtol=2e-10,atol=2e-12,max_step=.8,t_eval=np.linspace(0,T,1001));assert sol.success
    x,v,y,q=np.split(sol.y,4,axis=0);E=M/2*np.sum(v*v,axis=0)+.5*np.sum(q*q/x,axis=0)+.5*np.sum(y*(K@y),axis=0)
    err=max(abs(E/E[0]-1));con=max(abs(x.sum(axis=0)-n));amp=d@(x-1);growth=amp[-1]/eps
    assert err<1e-7 and con<1e-9 and x.min()>.95
    theory=np.cosh(5);print('trajectory',n,g,M,j,'ratio',growth,'cosh',theory,'err',err,'sum',con)
    return err,con,growth
rows=[run(n,g,M,j) for M in [100,1000] for n,g,j in [(4,.2,1),(4,1,2),(4,3,3),(6,.5,1),(6,1,3),(6,2,5),(8,.3,1),(8,1,4),(8,2,7)]]
print('nonlinear',len(rows),'max errors',np.max(rows,axis=0)[:2])
~~~

Manager handoff: this local circuit ground branch has no interior minimum at any positive inductive coupling; reciprocal coupling by itself does not supply stable discrete geometry. Do not generalize to all circuits, multi-action states, nonlinear elastic walls, or RH. Independent audit requested. Next distinct task: return to M122 many-channel escape; derive multichannel escape distribution using dynamically exchanging internal actions rather than independently prescribed delays or another static cavity parameter sweep. No old archive, gate, workflow or schedule edits.
