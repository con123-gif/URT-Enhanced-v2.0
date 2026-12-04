# P-G74 — Exact nonlinear transfer of a nonconserved logarithmic mode product

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified four-mode Galerkin Hamiltonian. Finite executed certificate; P1/G1 OPEN. No notification: this is a scoped physical-model obstruction, not a universal falsification or new fundamental law.

## Provenance and decisions
Root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd and latest M74 BOARD read. PG73 commit 21d3bae2f099717a4f58703fed8b8fe201425101 reviewed (direct spectral flux and interaction storage; finite isolated system no sustained net flux at fixed cutoff). Recovered conversation excerpts also identify PG56 Gaussian-integer resonance channels, PG57 collision invariants and explicit 2,8 -> 5,5 resonance, PG61 finite-width receiver, and earlier Dec 1 four/six-wave experiment with stipulated logarithmic dispersion. Full historical transcripts and exact PG56/57 raw receipts were not recovered this run. Hence this is explicitly a follow-up to PG57, not a new resonance classification: determine whether its kinematic change of product can actually occur at order-one amplitude in autonomous nonlinear dynamics. No duplication of manager billiard/capture lane. External context: Hart et al., Phys Rev A 50, 1807 (1994), doi:10.1103/PhysRevA.50.1807; Ott et al., Phys Rev A 88, 043805 (2013), doi:10.1103/PhysRevA.88.043805; nonlinear detuning doi:10.1364/JOSAB.10.001856. Four-wave mixing, action invariants and Hamiltonian reduction are established literature, not originality claims. No fitted parameters, primes, zeta or golden frequencies in equations. Model and units selected independently; no old gates, queues, workflows or schedules modified.

## Exact mechanics and discriminating prediction
A conservative cubic field on a periodic two-dimensional domain, projected onto the four vertices k0=b, k1=b+u, k2=b+v, k3=b+u+v of a nondegenerate rectangle (u perpendicular v). Mode amplitudes a_j normalized so I_j=|a_j|^2 is action in fixed units. In dimensionless variables i a_dot=partial H/partial conjugate(a), with H=sum omega_j I_j + g/2 sum I_j^2 + 2g sum_{i<j} I_i I_j + 2g(conj(a0 a3) a1 a2 + c.c.), g>0. This is precisely the quartic Fourier Galerkin interaction for these four distinct rectangular vertices. In physical units omega and g times action have inverse-time units. The exact momentum relation k0+k3=k1+k2 permits the phase-matched term; no prime data used. The four-mode projection is a model restriction, not an invariant four-mode sector of the unrestricted cubic PDE.

Take equal diagonal pump actions I0=I3=1-J and equal receiver actions I1=I2=J; Q=2. Differences within each diagonal, Q, momentum and H are conserved. Rotate individual phases by a frequency vector satisfying f0+f3=f1+f2; the transformed linear frequencies are (0,d,d,0), where d=(omega1+omega2-omega0-omega3)/2. Let theta=arg(a1 a2 conj(a0 a3)). Then
H=3g+2d J+2g J(1-J)(1+2 cos theta).
Writing C=(H-3g)/2 gives the exact allowed-action constraint
|C-d J-g J(1-J)| <= 2g J(1-J).
The Hamilton equations give J_dot=-4g J(1-J) sin theta and theta_dot=-2[d+g(1-2J)(1+2 cos theta)] away from zero amplitudes. At J~0 the unstable eigenvalue is lambda=sqrt(4g^2-(d+g)^2) if -3g<d<g; outside this interval there is no exponential linear instability in this sector. The asymmetric detuning interval includes nonlinear phase shifts. For an infinitesimal pump seed limit C->0, access to a nonzero J requires -3g(1-J)<=d<=g(1-J). Thus for d>0 the converted fraction is bounded by 1-d/g, for d<0 by 1-|d|/(3g). This is a necessary energy bound, not a claim of finite-time attainment for arbitrary initial phases.

For independent quadratic dispersion omega=D|k|^2, D>0, every orthogonal rectangle has d=0. The invariant curve theta=-2pi/3, C=0 gives **exact nonlinear logistic action exchange**:
J(t)=[1+(J(0)^(-1)-1) exp(-2 sqrt(3) g t)]^(-1).
This is an exact solution of the projected autonomous Hamiltonian, starting with nonzero prepared seed J(0), not a fit. Exactly zero seed stays zero. Finite-time approach to complete transfer is asymptotic; no literal finite-time attainment. In dimensional units replace g by g times total action per diagonal.

For the earlier PG57 example b=(1,1),u=(1,0),v=(0,1), squared integer lengths n=(2,5,5,8). Define the measurable dimensionless logarithmic action observable L=sum I_j log(omega_j/omega_ref) for quadratic dispersion with any fixed positive reference frequency. Since Q is conserved, its change is independent of reference. Along this trajectory L(t)-L(0)=(J(t)-J(0)) log(25/16). Thus nearly complete transfer changes L by nearly log(25/16)=0.4462871 in action units, while total action, momentum, quadratic energy and full Hamiltonian remain fixed. Initial product of diagonal labels 16 is a prime power, final product 25 is another prime power; both have zero cone defect, so this example alone demonstrates change in T, not crossing the null boundary. A further independent rectangle b=(2,1),u=(1,0),v=(0,2) has n=(5,10,13,18), pump product 90 and receiver product 130; mixed-prime support changes. Neither log product nor prime-exponent labels are protected by the physical conservation laws. This explicitly realizes the earlier kinematic counterexample dynamically, without an imposed logarithmic dispersion. It does not say arithmetic observables cannot emerge in other systems. Off-quadratic controls alter detuning and gain, rather than choosing arithmetic labels.

## Executed experiment
Local Python NumPy/SciPy DOP853, nine rectangles (four explicitly specified plus five deterministic random orthogonal rectangles), five dispersion/coupling cases each, two accuracy settings: 90 integrations. Quadratic, linear power-law, fourth-power, independently randomized frequency detuning, and uncoupled controls. All final assertions for this original run passed. Maximum sampled absolute Hamiltonian drift 1.57429625e-13, action drift 1.28785871e-14, momentum drift 1.31450406e-13, allowed-action inequality violation 2.75302953e-15 (roundoff scale). Maximum sampled peak J difference between accuracy settings 9.99200722e-14. Initial amplitude growth discrepancy from lambda 7.53216689e-8 across phase-selected unstable cases. Minimum peak J among all nine quadratic runs 0.9999999999999944; do not interpret last digits as physically accurate or proof of complete finite-time transfer. Example random rectangular case n=(89,185,125,221): quadratic peak J~1; linear peak .7247080; fourth power peak 1.00070099e-7; random detuning d=.26108360 peak .25404591; uncoupled J=1e-7. Random controls were not matched in detuning or bandwidth; they test material sensitivity, not a statistical prime hypothesis. An attempted expanded run with random-phase and zero-seed controls hit the execution time limit; no results from that attempted expansion claimed. Zero-seed behavior is exact from equations. The reported successful certificate is the original five-case script below. No CI or independent replay claim.

Physical discriminator: use a calibrated weakly nonlinear periodic cavity or a mode-selective cold-atom/optical analogue with four accessible wavevectors, measure pump and receiver occupations, relative phase and frequency mismatch, compare gain and maximum transfer to independently measured Kerr coefficient. A deliberately detuned geometry and an uncoupled control distinguish phase matching from a logarithmic conservation law. Additional modes, leakage, finite aperture and pump preparation must be measured independently. Model is a classical effective Hamiltonian, not a material derivation. No continuum/full PDE validity, physical observation, random-phase statistics or robust spontaneous selection established. Finite solver tolerances are not error enclosures.

## Exact replay of successful run
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(741204)
Q=2.; g=.35; q=.4; j0=1e-7
pairs=[((1,1),(1,0),(0,1)),((2,1),(1,0),(0,2)),((1,2),(1,1),(-1,1)),((3,1),(0,2),(1,0))]
for _ in range(5):
    u=rng.integers(1,4,size=2); v=np.array([-u[1],u[0]]); b=rng.integers(1,5,size=2)+[4,4]; pairs.append((tuple(b),tuple(u),tuple(v)))
rows=[]
for idx,(b,u,v) in enumerate(pairs):
    b,u,v=map(np.array,(b,u,v)); assert u@v==0
    K=np.array([b,b+u,b+v,b+u+v]); n=np.sum(K*K,axis=1); assert min(n)>0
    assert n[0]+n[3]==n[1]+n[2]
    for kind in ['quadratic','linear','quartic','random','uncoupled']:
        if kind=='quadratic' or kind=='uncoupled': w=q*q*n
        elif kind=='linear': w=q*np.sqrt(n)
        elif kind=='quartic': w=q**4*n*n
        else: w=q*q*n+rng.uniform(-.8,.8,size=4)
        G=0. if kind=='uncoupled' else g
        d=(w[1]+w[2]-w[0]-w[3])/2
        f=np.array([0,d,d,0]); c=-(d+G)/(2*G) if G else 2.; lam=np.sqrt(max(0,4*G*G-(d+G)**2)); growing=abs(c)<1
        th=-np.arccos(c) if growing else rng.uniform(-np.pi,np.pi)
        a0=np.array([np.sqrt(1-j0),np.sqrt(j0)*np.exp(1j*th/2),np.sqrt(j0)*np.exp(1j*th/2),np.sqrt(1-j0)],complex)
        def rhs(t,a):
            I=abs(a)**2; r=np.array([a[1]*a[2]*a[3].conj(),a[0]*a[3]*a[2].conj(),a[0]*a[3]*a[1].conj(),a[1]*a[2]*a[0].conj()]); return -1j*((f+G*(2*sum(I)-I))*a+2*G*r)
        def energies(a):
            I=abs(a)**2; z=a[0].conj()*a[3].conj()*a[1]*a[2]; return f@I+G*(np.sum(I*I,axis=0)/2+2*sum(I[i]*I[j] for i in range(4) for j in range(i+1,4)))+4*G*z.real
        T=50 if growing else 12; ts=np.r_[0,.1,np.linspace(.2,T,2000)]
        ans=[]
        for tol in [1e-9,1e-11]:
            s=solve_ivp(rhs,(0,T),a0,t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853',max_step=.08 if tol==1e-9 else .04); assert s.success
            I=abs(s.y)**2; J=(I[1]+I[2])/2; H=energies(s.y); C=(H[0]-3*G)/2
            bound=np.max(np.maximum(0,abs(C-d*J-G*(1-J)*J)-2*G*(1-J)*J))
            e=np.max(abs(H-H[0])); mass=np.max(abs(np.sum(I,axis=0)-2)); sym=np.max(abs(I[0]-I[3])+abs(I[1]-I[2])); momentum=np.max(abs(K.T@I-(K.T@I[:,0])[:,None])); gain=np.log(J[1]/J[0])/.2
            logobs=np.log(n)@I; change=logobs[np.argmax(J)]-logobs[0]
            assert max(e,mass,sym,momentum,bound)<2e-6,(idx,kind,e,mass,sym,momentum,bound)
            if growing: assert abs(gain-lam)<2e-5,(idx,kind,gain,lam)
            if kind=='uncoupled': assert max(abs(J-j0))<1e-12
            ans.append((float(max(J)),float(gain),float(e),float(mass),float(momentum),float(bound),float(change)))
        if kind=='quadratic': assert ans[-1][0]>.99
        assert abs(ans[0][0]-ans[1][0])<.005,(idx,kind,ans)
        rows.append((idx,kind,n.tolist(),float(d),float(lam),growing,ans[-1],abs(ans[0][0]-ans[1][0])))
for r in rows:print(r)
print('summary',len(rows)*2,'max',np.max([r[6][2:6] for r in rows],axis=0),'refine',max(r[7] for r in rows),'growth err',max(abs(r[6][1]-r[4]) for r in rows if r[5]),'quadratic min max J',min(r[6][0] for r in rows if r[1]=='quadratic'))
~~~

RESUME HERE / manager handoff: PG57 product-changing resonance is dynamically accessible at order-one transfer in PG74's four-mode restriction. Audit the reduced Hamiltonian, phase convention, logistic curve and physical log observable. No claim about unrestricted PDE. Next distinct question: test leakage from the four-mode manifold in the actual Fourier PDE in weak-coupling versus dense-spectrum limits, using independently seeded broadband noise and a matched physical aperture, not more isolated quartet sweeps. If leakage destroys the predicted conversion, record where the projected model ceases to represent the field; if it preserves it, quantify independently measured error. No need to notify user absent a broader discovery.
