# PA57 — Moving pure-gauge links: exact tree impulse ceiling and cycle counterexample

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for specified finite Hamiltonian. P1/G1 OPEN. Read root AGENTS, RESEARCH_STATE (opening), RESEARCH_LOG (latest entry), RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL, BOARD through M57 (including M56), AUDIT_PA56 (commit 35bc287f64fc5bd3274e0c99a7d8c17b11aa18e0), CERTIFICATION C63 tail. Separate native CI PASS 03:38:29 UTC, run 47257927278, unrelated to this result. PA57 path absent (404) at preflight. Prior recovered user instructions and prior PA56 handoff used. Board search for Gauss, Peierls, cut population, bridge, cycle space and rotor: earlier PG35 discrete Gauss count, homogeneous quantum gauge mode, rotor holonomy, PCE-HESSIAN and static chiral chain are distinct; no prior identical moving-link cut/loop test located in board, not exhaustive historical or literature recovery. I54/C60/X59 auxiliary records not newly recovered. Established lattice Gauss-law context: https://doi.org/10.1103/PhysRevD.102.114517 (no novelty claim). No protected files or earlier records edited.

## M57 independent analytical audit — ACCEPT scoped
With constant positive carrier omega_c I removed by a common phase, the physical wave Hamiltonian is J(omega_c+psi†H psi) for conserved wave action J>0 and norm-one psi. A carrier chosen above a uniform maximum absolute row sum makes all frequencies positive. For any finite real bipartite graph with fixed partition Gamma and arbitrary differentiable real intersublattice hoppings, C=Gamma conjugation anticommutes with H and each parameter derivative. Antilinearity implies C commutes with the Schrödinger flow along every realized q(t). The C-real sector is invariant and its expectation of every such derivative is zero (Hermitian expectation real and sign-reversed). Thus force exclusion is exact for reciprocal mechanics, not an instantaneous eigenmode claim. A varying carrier or diagonal material force is outside premise; likewise nonlinear wave self-interaction unless separately shown to preserve the structure. The M57 bound optimizes global phase: write psi=u+i v in C-real coordinates, use real coordinates in the fixed C-real basis, where bilinear z=psi^T Gamma psi=||u||²-||v||²+2i Re<u,v>. Rotate to z>=0, giving <u,v>=0 and eps²=(1-|z|)/2. Then 2 eps sqrt(1-eps²)=sqrt(1-|z|²). In physical units |F_j|<=J ||partial_j H|| sqrt(1-|z|²). This bound is independent of carrier frame. Duhamel estimate correct for constant harmonic mechanical mass/stiffness with appropriate factors of mass; no asymptotic stability inferred. Manager numerical receipts not replayed. C63 paired asymptotic: two successive edge conductances exp(-a q_i) in the C63 convention; their inverse mean cosh(a). Z/N->cosh(a)^2 (equivalently (1+cosh(2a))/2), uniform partial mass sums by SLLN; tail weights W T_j approach 1-j/N uniformly. Hence B/N->cosh(a)/3, sufficient linewidth N d_s->sqrt(3eps)/cosh(a)^(3/2). Scope fixed paired random ensemble, no necessary threshold claim.

## Moving-link counterexample and bridge theorem
The fixed antiunitary cannot be replaced by an instantaneous real gauge when the phase is a dynamical mechanical coordinate. Take a finite connected graph with oriented edges e=(a,b), incidence B_{ae}=+1, B_{be}=-1. Wave amplitudes norm one, independently calibrated constant hopping g_e>0 (angular frequency), link rotor angle theta_e (dimensionless), inertia I_e>0, angular momentum p_e. No external pump, rotor potential or damping. H_ab=g_e exp(i theta_e), H_ba=conj(H_ab). Hamiltonian E=sum p_e²/(2I_e)+J psi†(omega_c I+H)psi, i psi_dot=H psi in rotating frame; J in action units (J*frequency is energy); theta_dot=p/I. Let z_e=conj(psi_a) g_e exp(i theta_e) psi_b. The wave current i_e=2 Im z_e (population per time) is directed into a, and n_dot=B i, n_a=|psi_a|². From the reciprocal force p_dot=-J partial_theta psi†Hpsi=J i. Thus B p-J n is conserved exactly; norm and total E are conserved. This is the classical coupled-mode analogue of a Gauss invariant, not derived fundamental electrodynamics. For any bridge e, sum over component A_e on its positive incidence side: p_e(t)-p_e(0)=J [sum_{a in A_e} n_a(t)-sum_{a in A_e} n_a(0)]. Thus |Delta p_e|<=J for all time irrespective of coupling, initial phase, or I_e. The sharper interval is [-J N_A(0), J(1-N_A(0))]. This applies also with extra reciprocal rotor-independent amplitude coordinates if they preserve the stated hopping form and there is no additional theta-dependent energy. It bounds momentum impulse, not angle winding. |Delta kinetic energy|<=(2 |p0| J+J²)/(2I_e). More general graph: only divergence of p is fixed by charge; circulation component is not similarly bounded by J. Finite energy still bounds p for fixed finite inertia and bounded hopping.

Exact tree reduction: choose mean-zero site phases phi=(B^T)^+ theta, then H=U H0 U†, U=diag(exp(i phi)); psi=U chi, i chi_dot=H0 chi+diag(phi_dot)chi. For a tree B has full column rank; p=p0+J B^+ (|chi|²-|chi0|²); phi_dot=(B^T)^+ diag(1/I) p. Therefore statically pure-gauge links with moving phases produce a real nonlinear scalar potential after the change of basis, not free-wave dynamics. This is Hamiltonian: in the mean-zero gauge the reduced energy is J chi†H0 chi + sum p(chi)^2/(2I), and variation in chi* divided by J gives the scalar potential since (B^+)^T=(B^T)^+. All time statements assume ideal finite conservative ODE; no branch ambiguity if use continuously unwrapped theta, and changing mean phase adds an unobservable common potential. No wave geometry or arithmetic labels imposed. Static phase removal does not remove a physical mechanical torque.

Exact cyclic contrast: even ring N divisible by 4 (positive orientation e=(a,a+1 mod N)), identical g,I, theta(0)=0 and p(0)=0, psi_a(0)=exp(i pi a/2)/sqrt(N). The field is C-real in M57 basis initially and hopping is real initially, but rotor derivatives are imaginary, outside M57. Uniform theta,p remain uniform and wave retains plane-wave shape with common dynamical phase; n_a=1/N for every t. Current i_e=(2g/N)cos theta. Therefore p_dot=(2Jg/N)cos theta, theta_dot=p/I, and p²/(2I)=(2Jg/N)sin theta on the initial increasing branch. First passage to theta=pi/2 occurs in finite time (integrable square-root turning integrand at theta=0); exact peak p=sqrt(4 I Jg/N). For I>N J/(4g) this exceeds the entire bridge impulse ceiling J despite no population transfer whatsoever. This is a circulation current, not a source of energy; wave energy decreases by 2Jg while total rotor kinetic energy increases by the same amount at that passage. No flux imposed initially; phase holonomy grows dynamically from zero, seeded by the prepared current. Momentum transfer can be large at high inertia without large kinetic energy. No unlimited acceleration, no spontaneous generation from arbitrary state. The exact finite-time contrast rules out extending M57's no-force theorem based only on instantaneous real gauge or on static gauge equivalence of a tree. It is NOT a broad falsification of RH as physics.

Physical discriminator: in an independently calibrated synthetic-phase resonator network with reciprocal free phase rotors, simultaneously measure rotor impulse, wave action, site intensity and total energy. Tree/bridge cut predicts an all-time equality; ring coherent quadrature preparation predicts changing flux and rotor impulse with fixed site intensities, plus the inertia-dependent peak. Match carrier, hopping units and total action, vary inertia independently; power-law and random tree controls below. Geometry changes in the ring comparison, so not a matched-spectrum/isoinertia claim. Real hardware must realize reciprocal phase-dependent hopping rather than externally imposed phase modulation, account for any rotor pinning/torques, losses, nonlinear wave shifts and gauge-calibrated phase readout. No physical experiment or arithmetic spectrum. Ordinary gauge/current mechanics; manager should not promote to fundamental discovery.

## Executed receipt
Local Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1. 36 tree runs (18 independent material/topology/initial preparations, each at two tolerances), plus 36 independently integrated reduced nonlinear wave equations. Path and random branching tree controls, uniform, generic power-law and random hopping, randomized initial phases/momenta and masses. Max sampled absolute E,N,Gauss,cut,reduction errors respectively 2.28708988e-8, 6.90128266e-9, 4.64100425e-9, 4.35694003e-9, 7.13401681e-8. Largest bridge impulse .972717615 vs J=1.3. Nine uniform ring trajectories and nine scalar-pendulum comparisons at N=4,8,12 and I=1,10,100. Max E,N,Gauss,theta,p,density errors 3.68810227e-9,1.88082672e-9,4.89849317e-10,3.43430062e-10,3.73788556e-9,3.76802645e-10. At N=4,I=100: p_max=11.4017493683 vs exact 11.4017542510, 8.77057644 times J. All assertions passed. Finite sample errors, not certified enclosures; ring prepared plane wave and uniform couplings, no autonomous arithmetic. Investigator-selected material parameters and controls, no fitting. DOP853 not symplectic; exact conservation is analytical. No independent CI for this experiment.

## Reproduction (exact executed script, save pa57.py)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(571204)
J=1.3

def run(n,edges,g,I,theta0,p0,psi0,T=18,rtol=2e-10,tree=True):
    m=len(edges); a,b=np.array(edges).T
    B=np.zeros((n,m));B[a,np.arange(m)]=1;B[b,np.arange(m)]=-1
    def wave(theta,psi):
        h=g*np.exp(1j*theta); z=np.conj(psi[a])*h*psi[b]
        Hpsi=np.zeros(n,complex);np.add.at(Hpsi,a,h*psi[b]);np.add.at(Hpsi,b,np.conj(h)*psi[a]);return Hpsi,z
    def rhs(t,y):
        theta=y[:m].real;p=y[m:2*m].real;psi=y[2*m:];hp,z=wave(theta,psi)
        return np.r_[p/I,2*J*z.imag,-1j*hp]
    ts=np.linspace(0,T,601);y0=np.r_[theta0,p0,psi0];s=solve_ivp(rhs,[0,T],y0,t_eval=ts,rtol=rtol,atol=rtol/20,method='DOP853');assert s.success
    Y=s.y.T;theta=Y[:,:m].real;p=Y[:,m:2*m].real;psi=Y[:,2*m:];den=abs(psi)**2
    energy=np.array([sum(pp**2/(2*I))+2*J*sum(wave(th,w)[1].real) for th,pp,w in zip(theta,p,psi)])
    gauss=np.max(abs((p-p0)@B.T-J*(den-den[0])));errE=np.max(abs(energy-energy[0]));errN=np.max(abs(den.sum(1)-1));assert max(gauss,errE,errN)<2e-7
    drift=np.max(abs(p-p0));reduce=0.;cut=0.
    if tree:
        L=np.linalg.pinv(B);R=np.linalg.pinv(B.T);cut=np.max(abs(p-p0-J*(den-den[0])@L.T));assert cut<2e-7 and drift<=J+2e-7
        phi0=R@theta0;chi0=np.exp(-1j*phi0)*psi0
        def red(t,chi):
            pp=p0+J*L@(abs(chi)**2-abs(chi0)**2);dphi=R@(pp/I);hp,_=wave(np.zeros(m),chi);return -1j*(hp+dphi*chi)
        rr=solve_ivp(red,[0,T],chi0,t_eval=ts,rtol=rtol,atol=rtol/20,method='DOP853');assert rr.success
        reduce=np.max(abs(rr.y.T-np.exp(-1j*theta@R.T)*psi));assert reduce<2e-7
    return np.array([errE,errN,gauss,cut,reduce,drift]),Y,ts

errs=[]
for n in [5,9,17]:
    for typ in range(3):
        for topology in ['path','branch']:
            edges=[(i-1 if topology=='path' else int(rng.integers(i)),i) for i in range(1,n)];m=n-1
            g=np.ones(m) if typ==0 else (1+np.arange(m)/m)**(-.7) if typ==1 else rng.uniform(.5,1.5,m)
            I=rng.uniform(.4,2,m);theta=rng.uniform(-np.pi,np.pi,m);p=rng.normal(0,.3,m);psi=rng.normal(size=n)+1j*rng.normal(size=n);psi/=np.linalg.norm(psi)
            for tol in [2e-9,2e-11]:
                e,_,_=run(n,edges,g,I,theta,p,psi,rtol=tol);errs.append(e)
print('tree runs',len(errs),'max E,N,Gauss,cut,reduce,impulse',np.max(errs,axis=0))
# uniform ring, k=pi/2, p0=0; exact scalar pendulum theta''=2 J g/(N I) cos(theta).
# at theta=pi/2, rotor momentum sqrt(4 I J g/N).
res=[]
for n in [4,8,12]:
    for inertia in [1.,10.,100.]:
        g=1.;edges=[(i,(i+1)%n) for i in range(n)];psi=np.exp(1j*np.pi*np.arange(n)/2)/np.sqrt(n);I=np.full(n,inertia);T=3*np.sqrt(n*inertia/(2*J*g))
        e,Y,ts=run(n,edges,np.ones(n),I,np.zeros(n),np.zeros(n),psi,T,tree=False)
        def pend(t,y):return [y[1]/inertia,2*J*g/n*np.cos(y[0])]
        s=solve_ivp(pend,[0,T],[0,0],t_eval=ts,rtol=1e-12,atol=1e-13,method='DOP853');assert s.success
        er=np.max(abs(Y[:,:n].real-s.y[0,:,None]));ep=np.max(abs(Y[:,n:2*n].real-s.y[1,:,None]));dens=np.max(abs(abs(Y[:,2*n:])**2-1/n));pmax=np.max(abs(Y[:,n:2*n].real));pred=np.sqrt(4*inertia*J*g/n);assert max(er,ep,dens)<2e-7 and abs(pmax/pred-1)<1e-4
        res.append([*e[:3],er,ep,dens,pmax,pred]);print('ring',n,inertia,'max p',pmax,'exact peak',pred,'p/J',pmax/J)
print('ring runs',len(res),'max E,N,Gauss,theta,p,density errors',np.max(res,axis=0)[:6])
~~~

Manager handoff: M57 accepted with optimized phase-invariant force bound. PA57 isolates distinction between fixed antiunitary and moving pure-gauge coordinates. If pursuing autonomous loop flux, test whether any spectrum survives generic unequal g,I and unprepared phase controls; the exactly invariant plane-wave subspace is not an attractor or prime generator. A next discriminating audit is whether reciprocal cycle flux has a preparation-independent spectral statistic after reducing the Gauss constraints, rather than repeating tuned ring pendulum scans. No changes to manager board, prior research, gates, workflows or schedules. No notification warranted.
