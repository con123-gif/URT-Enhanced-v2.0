# PCE55 — native third-harmonic generation breaks cubic multiplicative superselection

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite-Galerkin Taylor coefficient and scoped obstruction; P1/G1 OPEN. Manager audit requested. Direct continuation of PCE54 9240c0f2e347588b02517ec1b1abbbc65bab117a, whose full note and certificate were fetched; PCE53 and earlier summaries remain provenance, not rerun here. Read AGENTS, BOARD (M58 tail), continuity, research state/log/protocol, CONE_ENERGY (66f5f61a) and separate Cathedral CI summary 1482c0c1 (PASS 1255e39, not this certificate). Local AGENTS absent. Historical auxiliary and full conversation records not exhaustively recovered. User redirects this lane separately; no previous files, gates, registry, workflows or schedules modified. Related established nonlinear-string work: Leamy and Gottlieb, https://doi.org/10.1006/jsvi.2000.3039 (abstract checked; no literature priority assertion).

## Question and exact result

PCE54 found finite multiplicative components for exact cubic resonances at c=(p+q)/(p-q), q>1. Does this imply superselection for the native wave dynamics? No: the leading higher-order resonant source takes a pure mode n directly to 3n for every nondispersive c>1 except c=2, which is already a cubic resonance case. For q>1 these vertices necessarily belong to different PCE54 components: (p/q)^j cannot equal 3 for any nonzero integer j. No arithmetic weights or resonance frequencies inserted.

Use scalar native string on [0,pi], fixed endpoints, <f>=2/pi integral f, transverse density and tension normalized to 1; longitudinal density mu>0 and stretch modulus kappa>0, c=sqrt(kappa/mu). Add optional positive bending coefficient beta with sine modes (simply supported bending). H=< (u_t²+mu*w_t²+u_x²+beta*u_xx²+kappa*(w_x+u_x²/2)²)/2 >. All units nondimensional, time in inverse fundamental nondispersive transverse frequency. Each finite sine Galerkin truncation with N>=3n conserves H exactly. Start u=A sin(nx), u_t=w=w_t=0. Analytic ODE dependence on A on any fixed finite observation interval follows from polynomial RHS and the equilibrium at A=0; parity u->-u and w unchanged implies u odd and w even in A. Therefore u=A cos(omega*t)sin(nx)+O(A³), omega²=n²+beta*n⁴, and only axial 2n is forced at order A². With w=A² W(t)sin(2nx)+O(A⁴), orthogonality gives

W''+4c²n² W=-(c² n³/2) cos²(omega*t), W(0)=W'(0)=0.

For cn!=omega, its solution is
W= -n/16 - c² n³/[16(c²n²-omega²)] cos(2omega*t)
    + [n/16+c²n³/(16(c²n²-omega²))]cos(2cn*t).

The strain e=w_x+u_x²/2 has a uniform part plus A² times cos(2nx) with coefficient B cos(2omega*t)+C cos(2cn*t), where
B=-n² omega²/[8(c²n²-omega²)], C=n²[1+c²n²/(c²n²-omega²)]/8.
In particular the static cos(2nx) contribution cancels exactly. The third transverse harmonic q_3n=A³ Q(t)+O(A⁵) obeys the exact coefficient equation
Q''+Omega² Q = -(3 kappa n²/4){B[cos(3omega*t)+cos(omega*t)] + C[cos((2cn+omega)t)+cos((2cn-omega)t)]},
Omega²=(3n)²+beta*(3n)^4, Q(0)=Q'(0)=0.
This uses <cos(3nx)cos(2nx)cos(nx)>=1/2. Each forcing F cos(nu*t) contributes F(cos(nu*t)-cos(Omega*t))/(Omega²-nu²), or F t sin(Omega*t)/(2Omega) at resonance. This is an exact finite-time amplitude coefficient, not a uniform long-time approximation.

At beta=0, c>1, c!=2, the only resonant term is 3omega=Omega, yielding
**q_3n(t) = A³ { [kappa n³/(64(c²-1))] t sin(3nt) + bounded oscillatory terms } + O_T(A⁵).**
At integer c>=3 and integer numbers of transverse periods T=2pi*j/n, all bounded terms have zero velocity there and
**v_3n(T)/A³ = 3 kappa n⁴ T/[64(c²-1)] + O_T(A²).**
For c=5, n=1 (isolated vertex in cubic graph), mode 3 (different component) thus develops a definite coherent signal without an initial seed or external drive. The new logarithmic step is log 3, but this arises from third harmonic generation, not prime statistics. Even transverse harmonics remain absent in this preparation: the invariant trigonometric subspace has odd multiples of n in u and even multiples of n in w. Products in e are even, and e*u_x has odd multiples; projection and differentiation preserve that selection. This does not prove that all odd harmonics are populated, nor that arbitrary sectors communicate on long times.

## Physical inertia discriminator, not merely a resonance fit

The secular coefficient kappa/(64(c²-1))=mu*kappa/[64(kappa-mu)] (c>1) tends to mu/64 as kappa->infinity at fixed mu, but to zero as mu->0 at fixed kappa. These are *sequential weak-amplitude coefficient limits*, not uniform finite-amplitude stiff-string limits; nonlinear mean-tension shift grows with kappa A². Hence large longitudinal speed by increased stiffness is not equivalent to removal of longitudinal inertia in the leading intersector force. If longitudinal inertia is set to zero first, the constrained axial equilibrium sets strain spatially constant, with its value equal to the spatial mean of u_x²/2. The transverse single-mode subspace is then exactly invariant (for arbitrary amplitude in the constrained model), and no third harmonic emerges. The constraint preparation is different from w(0)=0 at finite inertia; the secular coefficient is independent of the homogeneous free axial term for c>1,c!=2. For a bending control with Omega != 3omega and no other forcing coincidence, all Q terms are bounded, so the secular source is absent even though finite forced response survives. Near resonance bounds depend on detuning; no claim of uniformity as detuning vanishes.

Lab prediction: measure third-harmonic displacement and velocity following a calibrated pure standing transverse mode with no initial axial excitation. Independently calibrate longitudinal speed, stretch modulus, transverse and axial effective mass and bending dispersion. At c=5 or 7 with small amplitude, sample at fixed whole transverse periods, divide third-mode velocity by A³, test the coefficient above and repeat at half amplitude. Compare a dispersive tension-plus-bending guide and a quasi-static constraint model. Changing physical axial mass independently may require an engineered guide; the mu-control is an effective model, not a claim that homogeneous string density can be varied by polarization. Damping, nonideal endpoints and finite initial mode purity require calibration. No actual laboratory data, continuum convergence or averaging theorem on t~A^-2. The fixed-time Taylor result establishes intersector transfer, not a cascade, universal logarithmic hierarchy or arithmetic law.

## Executed certificate (local Python/NumPy/SciPy)

18 full Galerkin integrations: 16 cases (8 preparations each at A=.004,.002) plus two cutoff checks; all final assertions passed. No zeta inputs, random material controls seed 551204, dispersion control adds n^4 power-law term to omega². Parameters chosen by investigator, not fitted. Each run samples 301 times, compares full native third harmonic position and velocity against the independent forced-oscillator Taylor solution and checks conservation and symmetry. Maximum normalized joint waveform discrepancy 0.005341401422215319; halving A reduced discrepancy approximately fourfold in all eight matched controls. Maximum relative total H drift among 16 runs 1.7252865802674933e-13. Whole-period v3/A³ for c=5, n=1: 1.2272497228353472 and 1.2272014773361255 vs exact coefficient 1.2271846303085356. c=7: 1.2029289815004562 and 1.2027152442397968 vs 1.2026409377023577. Fixed kappa=25, mu=.25: .29754579444114077 and .2975110791432639 vs .29749930431722527. Bending beta=.02: .025072083421480592 and .025241724664227888 vs .02529841435986202 (sampling time still 8pi, not bending fundamental periods). beta=.08: -.4471190638754954 and -.44687110635346783 vs -.44678820695187116. n=2, c=5: 9.819264809306702 and 9.817997721096555 vs 9.817477042468285. Two random stiffness values 15.089790428260294 and 31.07086525128362 (latter beta=.03): errors .0007850646273/.0001962790095 and .0008623469151/.0002155952562 respectively. Cutoffs 6 and 12 yielded v3/A³=1.2272497228353472 and 1.2272497223977614. This is a limited observable cutoff check, not proof of continuum convergence. No separate nonlinear long-time power cascade test.

Executed code (OPENBLAS_NUM_THREADS=1 python pce55.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import pi
rng=np.random.default_rng(551204)
def run(n0,mu,kappa,beta,A,N,T):
    c=np.sqrt(kappa/mu); n=np.arange(1,N+1); x=pi*(np.arange(8*N)+.5)/(8*N); f=2/len(x)
    D=np.cos(x[:,None]*n)*n; w2=n*n+beta*n**4
    q=np.zeros(N); q[n0-1]=A; z=np.r_[q,np.zeros(3*N)]
    def rhs(t,z):
        q,w,v,d=np.split(z,4); u=D@q; e=D@w+.5*u*u
        return np.r_[v,d,-w2*q-kappa*f*D.T@(e*u),-kappa/mu*f*D.T@e]
    t=np.linspace(0,T,301); sol=solve_ivp(rhs,(0,T),z,t_eval=t,rtol=2e-11,atol=2e-14,method='DOP853',max_step=min(.04, .8/(c*N)))
    assert sol.success
    q,w,v,d=np.split(sol.y,4,axis=0); e=D@w+.5*(D@q)**2
    E=.5*(np.sum(v*v+mu*d*d+w2[:,None]*q*q,axis=0)+kappa*f*np.sum(e*e,axis=0)); drift=max(abs(E/E[0]-1)); assert drift<1e-8
    om=np.sqrt(w2[n0-1]); Om=np.sqrt(w2[3*n0-1]); b=-n0*n0*om*om/(8*((c*n0)**2-om*om)); C=n0*n0/8*(1+(c*n0)**2/((c*n0)**2-om*om)); pred=np.zeros_like(t); predv=pred.copy()
    for coeff,nu in [(b,3*om),(b,om),(C,2*c*n0+om),(C,2*c*n0-om)]:
        F=-3*kappa*n0*n0/4*coeff
        if abs(Om-abs(nu))<1e-9:
            pred+=F*t*np.sin(Om*t)/(2*Om);predv+=F*(np.sin(Om*t)+Om*t*np.cos(Om*t))/(2*Om)
        else:
            pred+=F*(np.cos(nu*t)-np.cos(Om*t))/(Om*Om-nu*nu);predv+=F*(-nu*np.sin(nu*t)+Om*np.sin(Om*t))/(Om*Om-nu*nu)
    actual=q[3*n0-1]/A**3; actualv=v[3*n0-1]/A**3
    err=np.linalg.norm(np.r_[actual-pred,(actualv-predv)/Om])/np.linalg.norm(np.r_[pred,predv/Om])
    even=np.max(abs(q[2*n0-1::2*n0])) if N>=2*n0 else 0
    return err,drift,float(actualv[-1]),float(predv[-1]),float(np.max(np.hypot(actual,actualv/Om))),float(np.max(np.hypot(pred,predv/Om))),float(even)
rows=[]
for n,mu,k,beta in [(1,1,25,0),(1,1,49,0),(1,.25,25,0),(1,1,25,.02),(1,1,25,.08),(2,1,25,0), (1,1,float(rng.uniform(10,40)),0),(1,1,float(rng.uniform(10,40)),.03)]:
    for A in [.004,.002]:
        T=8*pi/n
        r=run(n,mu,k,beta,A,3*n+3,T);rows.append((n,mu,k,beta,A,*r));print('run',rows[-1],flush=True)
        assert r[0]<.025 and r[6]<1e-11
    assert rows[-1][5]<rows[-2][5]*.45+1e-7
for row in rows:
    n,mu,k,beta,A,err,drift,v,pv,peak,pp,even=row;c=np.sqrt(k/mu)
    if beta==0 and abs(c-round(c))<1e-12 and c>2:
        exact=3*k*n**4/(64*(c*c-1))*(8*pi/n)
        assert abs(pv/exact-1)<1e-12
r1=run(1,1,25,0,.004,6,8*pi);r2=run(1,1,25,0,.004,12,8*pi)
assert abs(r1[2]-r2[2])/abs(r2[2])<1e-5
print('cutoff v3/A^3',r1[2],r2[2]);print('max error',max(r[5] for r in rows),'max energy drift',max(r[6] for r in rows))
~~~

RESUME HERE: derive the resonant quartic effective Hamiltonian for the scalar string including virtual axial propagation and mean-strain self-detuning; determine whether other nonzero resonances connect all odd multiples or only special ladders, and whether nonlinear frequency shifts prevent significant long-time transfer. Manager may audit PCE55 exact coefficient, sequential inertia limit and scope. No claim of an arithmetic-specific physical discovery or of RH progress.
