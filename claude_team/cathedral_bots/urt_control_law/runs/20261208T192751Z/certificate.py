"""Conditional autonomous rotor + native cubic wave radiation. Run with NOV7 source path."""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(z for z in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not z.startswith(('Delta=','eta='))),ns)
D=ns['D'];idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(D@D+ns['Cbridge'])[np.ix_(idx,idx)];R=ns['C']@ns['Plinear'];w,U=eigh(K)
# invariant bright cyclic space: project R^T into each eigenspace, retaining its range
B=[]
for a in np.unique(np.round(w,9)):
    V=U[:,abs(w-a)<1e-7];u,s,_=np.linalg.svd(V.T@R.T,full_matrices=False);B.extend((V@u[:,s>1e-9]).T)
B=np.array(B).T;assert np.linalg.norm(K@B-B@(B.T@K@B))<1e-10 and np.linalg.norm(R-R@B@B.T)<1e-10
K=B.T@K@B;R=R@B;Q=np.column_stack([eigh(ns['P'+str(s)])[1][:,-4:] for s in (3,5)]);H=np.r_[np.full(4,18.),np.full(4,16.)];r=ns['r'];theta=ns['theta'];N=ns['N'];d=len(K);M=d+8;print('bright dim',d,'r',r,'theta',theta)
# all fields in the conjugate convention for opposite physical charges; each winding k is in this convention
# norm per clock site; H=2*V stripped unit gain, rotor mass I=1, radiation chain mass 1 spring r^2 (new hypotheses)
def matter(a,Z,ks):
    z=Z[:,:d];y=Z[:,d:];x=z@R.T;h=(x*x)@Q;v=a-ks;c1=2*r*r*(1-np.cos(v));c2=2*r*r*(1-np.cos(2*v));f=.5*h-y
    energy=np.sum((z.conj()*(z@K.T+c1[:,None]*z)).real)+np.sum((H+c2[:,None])*abs(y)**2)+.5*np.sum(abs(h)**2)-2*np.vdot(y,h).real
    gradz=z@K.T+c1[:,None]*z+2*((x.conj()*(f@Q.T))@R);grady=(H+c2[:,None])*y-h
    n=np.sum(abs(z)**2,axis=1);b=np.sum(abs(y)**2,axis=1);force=2*r*r*np.sum(n*np.sin(v)+2*b*np.sin(2*v))
    return energy,np.column_stack([gradz,grady]),force,n,b

def run(modes,offset,seed,L=128,tf=60,tol=2e-9,frozen=False,spring=True):
    ks=np.array(modes)*2*np.pi/N;a0=theta+offset;mid=ks.mean();rng=np.random.default_rng(seed);v=rng.normal(size=d)+1j*rng.normal(size=d);# start in lowest bright multiplet with small generic admixture
    ew,ev=eigh(K);v=ev[:,ew<ew[0]+1e-8]@(ev[:,ew<ew[0]+1e-8].T@v)+.1*v;v/=np.linalg.norm(v);Z=np.zeros((2,M),complex);Z[:,:d]=v
    def pack(Z,a,u,pv,p):return np.r_[Z.real.ravel(),Z.imag.ravel(),a,u,pv,p]
    def unpack(x):return (x[:2*M]+1j*x[2*M:4*M]).reshape(2,M),x[4*M],x[4*M+1:4*M+1+L],x[4*M+1+L],x[4*M+2+L:]
    u0=np.full(L,a0);x0=pack(Z,a0,u0,0,np.zeros(L));kap=r*r if spring else 0.
    def rhs(t,x):
        Z,a,u,pv,p=unpack(x);_,g,F,_,_=matter(a,Z,ks);diff=np.diff(np.r_[a,u]);du=kap*(np.r_[diff[1:],0]-diff);return pack(0*g if frozen else -1j*g,pv,p,-F+kap*diff[0],du)
    def checks(x):
        Z,a,u,pv,p=unpack(x);e,g,F,n,b=matter(a,Z,ks);E=e+.5*(pv*pv+p@p+kap*np.sum(np.diff(np.r_[a,u])**2));return E,n+2*b,a,b[1],b.sum(),F,.5*(p@p+kap*np.sum(np.diff(np.r_[a,u])**2)),np.sum(abs(Z[:,d+4:])**2)
    e,g,F,*_=matter(a0,Z,ks);eps=1e-6;assert abs((matter(a0+eps,Z,ks)[0]-matter(a0-eps,Z,ks)[0])/(2*eps)-F)<1e-6
    vtest=rng.normal(size=Z.shape)+1j*rng.normal(size=Z.shape);assert abs((matter(a0,Z+eps*vtest,ks)[0]-matter(a0,Z-eps*vtest,ks)[0])/(2*eps)-2*np.vdot(g,vtest).real)<1e-6
    t=np.linspace(0,tf,601);sol=solve_ivp(rhs,(0,tf),x0,t_eval=t,rtol=tol,atol=tol/20,method='DOP853');assert sol.success
    vals=[checks(x) for x in sol.y.T];E=np.array([v[0] for v in vals]);charge=np.array([v[1] for v in vals]);a=np.array([v[2] for v in vals]);bs=np.array([v[4] for v in vals]);p5=np.array([v[7] for v in vals]);F=np.array([v[5] for v in vals]);rad=np.array([v[6] for v in vals]);err=max(abs(E-E[0]));qe=np.max(abs(charge-charge[0]));assert err<1e-6 and qe<1e-6
    q=unpack(sol.y[:,-1])[0];root=mid if ks[0]==ks[1] else brentq(lambda x:matter(x,q,ks)[2],min(ks),max(ks));tail=slice(-101,None);frac=np.sum(p5[tail])/max(np.sum(bs[tail]),1e-300)
    print('modes',modes,'offset',offset,'seed',seed,'L',L,'frozen',frozen,'spring',spring,'a final/mean/std/root',*(float(v) for v in (a[-1],a[tail].mean(),a[tail].std(),root)),'radiated',rad[-1],'p5 fraction',frac,'energy err',err,'charge err',qe,'nfev',sol.nfev,flush=True)
    return np.array([a[-1],a[tail].mean(),a[tail].std(),frac])
if __name__=='__main__':
    m=int(np.floor(theta*N/(2*np.pi)));print('adjacent windings',m,m+1,'midpoint',(m+.5)*2*np.pi/N)
    for off in [-.12,0,.12]:run([m,m+1],off,3,frozen=True)
    for off,seed in [(-.12,3),(0,7),(.12,11)]:run([m,m+1],off,seed)
    a=run([m,m+1],0,7,L=256,tol=4e-10);b=run([m,m+1],0,7,L=128,tol=4e-10);print('length refinement',abs(a-b));assert max(abs(a-b))<1e-6
    run([m+1,m+1],0,7);run([m,m+1],0,7,spring=False);print('ALL PROGRAMMED CHECKS PASSED')

# Distinct repair: continuum outgoing string with density 1, tension r^2,
# exact retarded impedance r. No Markov approximation to this continuum.
def continuum(modes,offset,seed,tf=100,frozen=False):
    ks=np.array(modes)*2*np.pi/N;a0=theta+offset;rng=np.random.default_rng(seed);v=rng.normal(size=d)+1j*rng.normal(size=d);ew,ev=eigh(K);v=ev[:,ew<ew[0]+1e-8]@(ev[:,ew<ew[0]+1e-8].T@v)+.1*v;v/=np.linalg.norm(v);Z=np.zeros((2,M),complex);Z[:,:d]=v
    def pack(Z,a,p,E):return np.r_[Z.real.ravel(),Z.imag.ravel(),a,p,E]
    def unpack(x):return (x[:2*M]+1j*x[2*M:4*M]).reshape(2,M),*x[-3:]
    def rhs(t,x):
        Z,a,p,E=unpack(x);_,g,F,_,_=matter(a,Z,ks);return pack(0*g if frozen else -1j*g,p,-F-r*p,r*p*p)
    def checks(x):
        Z,a,p,Er=unpack(x);e,g,F,n,b=matter(a,Z,ks);return e+.5*p*p+Er,n+2*b,a,p,Er,b.sum(),np.sum(abs(Z[:,d+4:])**2),F
    sol=solve_ivp(rhs,(0,tf),pack(Z,a0,0,0),t_eval=np.linspace(0,tf,1001),rtol=2e-10,atol=1e-11,method='DOP853');assert sol.success
    V=[checks(x) for x in sol.y.T];E=np.array([v[0] for v in V]);charge=np.array([v[1] for v in V]);a=np.array([v[2] for v in V]);rad=np.array([v[4] for v in V]);b=np.array([v[5] for v in V]);p5=np.array([v[6] for v in V]);F=np.array([v[7] for v in V]);tail=slice(-101,None);err=max(abs(E-E[0]));qe=np.max(abs(charge-charge[0]));assert err<1e-6 and qe<1e-6 and min(np.diff(rad))>-1e-12
    print('continuum modes',modes,'offset',offset,'seed',seed,'frozen',frozen,'phase mean/std',a[tail].mean(),a[tail].std(),'force rms',np.sqrt(np.mean(F[tail]**2)),'radiated',rad[-1],'p5 fraction',sum(p5[tail])/max(sum(b[tail]),1e-300),'energy err',err,'charge err',qe,flush=True)
    if frozen:assert abs(a[-1]-ks.mean())<1e-9
if __name__=='__main__':
    k0=4*r*r*np.cos(np.pi/N);lam=1/(1-k0/r**2);freq=r*np.sqrt(2-lam-1/lam);assert abs(lam)<1 and freq>2*r
    print('frozen exact linear bound mode decay factor',lam,'frequency',freq,'band edge',2*r)
    for off in [-.12,0,.12]:continuum([m,m+1],off,3,frozen=True)
    for off,seed in [(-.12,3),(0,7),(.12,11)]:continuum([m,m+1],off,seed)
    continuum([m+1,m+1],0,7);print('CONTINUUM CHECKS PASSED')

"""

RESEARCH NOTE: Autonomous clock recoil and radiative phase locking in a native-source two-winding sector.
20261208T192751Z. Conditional constructive candidate for manager replay; not gate closure. No RH work.

PROVENANCE AND CONTINUITY
Read STATE.md blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE.md blob aff4ebd7e15b06b58411317ba87c669c79afe101, AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, strategy reset 53ecf509b4bf6655508e8009051b406c6586bff8. Materialized all seven specified Dec8 source packages and inspected the principal reports and actual native_exchange.py, especially native energy exchange and unit-charge blockers. Private Library title search returned no prior ZIP snippets; semantic retry recovered Nov5 phase-lock theorem, earlier physical stability audit and connected-response checkpoint. Nov5 already established a phase-lock point under imposed gradient relaxation of return moment, not the radiative controller here. Read own 182245Z coherent pair escape report, hidden_selector 183646Z continuum report, geometric_transfer 182417Z neutral source report and energy_exchange 185223Z certificate (blob 50c2e2ad6d9da21e11b007958b74f4cefb9eae5a). Their fixed-holonomy simulations are distinct. Not all archived work, queue and CI records reviewed. Original NOV7 file path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 verified by git hash-object on the materialized original. Run only native geometry prefix without frozen Delta/eta definitions. No target or measured quantity consumed.

CONSTRUCTION
Hypothesis: canonical first-order complex bosons with Hamiltonian twice the stripped NOV7 potential; two independent opposite-charge copies (conjugating the negative-charge physical fields to positive conventions; for actual canonical negative-charge copy use the corresponding conjugate symplectic sign if working in conjugate coordinates). The numerical benchmark explicitly evolves BOTH copies with positive complex symplectic convention. This is a two-species model in which the negative physical charge copy has reversed link winding/charge, and its own canonical complex coordinate is represented by winding-label reversal, not by changing its time convention; the real source matrices make the algebraic Hamiltonian identical at the sign-reversed winding. Uniform Fourier-mode restriction closes pointwise quadratic source on winding 2m. Independent copies omit neutral cross interactions. Each copy has prepared unit conserved Noether charge, giving opposite total physical gauge charge zero. No winding exchange, no spontaneous charge preparation. Work in dimensionless internal units, Hamiltonian per clock site. Choose rotor mass I=1 as benchmark, not an absolute gauge inertia derivation. The extra neutral radiation coordinate is a scalar lift of the uniform link angle, not the original electromagnetic gauge field. Both chain and continuum radiation extensions use native r=pi/e as stiffness scale, unit site mass/density and tension r^2, not selected by original geometry. Bright cyclic space is the smallest K-invariant space containing range R^T, K actual all-five vertex block D^2+Cbridge, R=C Plinear. Numerical 28-dimensional basis checked for invariance and source recovery; threshold rank not exact interval proof. Hidden Q spans actual two quartets. Hh=diag(18 I4,16 I4). The source h(z)=Q^T(Rz)^2 retains full pointwise-square cubic coupling and repulsive contact. Equal unsuppressed gains remove frozen relative gain, omit target-dependent entropy; explicitly new stripped benchmark. D6->H3 phase identity executed from original; golden phase sets initial a only, not a forcing or fixed point.

For each winding k_j=2pi m_j/N, set v_j=a-k_j, c_l=2r^2(1-cos(l v_j)). Matter H_m=sum_j[z* (K+c_1)z + y*(Hh+c_2)y + ||h||^2/2 - 2 Re(y*h)]. The native first-order canonical equations i dot z=partial_barz H_m and i dot y=partial_bary H_m follow from this chosen symplectic action. In particular partial_barz H_m=(K+c1)z+2R^T diag(conj(Rz))Q(h/2-y), partial_bary=(Hh+c2)y-h. Charge N_j=||z||^2+2||y||^2 conserved by exact global phase invariance. Energy positive by completing square in y: Hh+c2>=16, H_m >= z*(K+c1)z+(1/2-1/16)||h||^2. Rotor torque is derivative F=2r^2 sum_j[n_j sin(v_j)+2 b_j sin(2v_j)] where n_j=||z||^2, b_j=||y||^2. It is not a prescribed proportional feedback. For fixed shapes, adjacent windings give opposite force signs at endpoints and strictly positive F' throughout bracket (cos(v)>0, cos(2v)>0, nonzero charges). Unique instantaneous stable phase there. Frozen equal n=1,b=0 gives midpoint a*=(k1+k2)/2 and curvature K0=4r^2 cos(pi/N). For distinct adjacent windings the midpoint total holonomy N a* = pi mod 2pi, nonflat; same winding gives trivial holonomy. No proof that adjacent winding distribution is dynamically selected. A gauge change of uniform link representative shifts both winding labels together; the midpoint Wilson phase remains invariant.

CHAIN CONTROLLER
Couple rotor at boundary to neutral chain displacements u_i by H_rad=1/2 sum p_i^2 + r^2/2 sum (u_{i+1}-u_i)^2, u_0=a, free far end, and rotor kinetic p_a^2/2. Full Hamilton equations conserve total energy and separate charge; gradient and drift checks executed. Finite chain with initially uniform u=a0 and all momenta zero, L=128,256. No external feedback. Radiation transport has group velocity <=r in unit lattice spacing (not strict continuum light cone). Ten runs: frozen-shape, moving native matter, length refinement, same winding and disconnected radiation control. Adjacent m=9,10 bracket chosen around primitive initial theta, with three offsets and seeded low-bright preparations; prepared norm and offsets are controls. Mean phase approaches 2.48709 but substantial oscillations persist. Explanation: linearized infinite discrete chain has band omega<=2r. For an evanescent alternating eigenvector u_i-a*=lambda^i u_0, bulk omega^2=r^2(2-lambda-1/lambda), boundary omega^2=K0+r^2(1-lambda). Thus lambda=(1-K0/r^2)^-1, |lambda|<1 because K0/r^2>2; exact localized linear mode above band. The rotor cannot radiate this infinitesimal mode into the chain; nonlinear emission not excluded. Numerical time traces consistent with this mechanism, not a proof of global nonlinear trapping. Length comparison at t=60 eliminates appreciable far-boundary effects on reported sample, not infinite-time convergence.

CONTINUUM REPAIR
Use semi-infinite neutral string x>=0, density 1 and tension r^2. Initially uniform at a0 and at rest. With u(0,t)=a(t), exact outgoing solution u(x,t)=a(t-x/r) for t>=x/r, else a0. Its boundary force r^2 u_x=-r dot a, and radiated energy integral r dot a^2 dt. Thus rotor equation ddot a=-F-r dot a is exact retarded elimination for this declared continuum, not an imposed Markov rate. Together with full Hamiltonian matter dynamics, reduced mechanical energy obeys dE/dt=-r dot a^2, and E plus radiated energy is conserved. For frozen n=1,b=0 potential is shifted cosine with single minimum per 2pi; initial rest with energy below adjacent maxima stays in well and LaSalle implies convergence to midpoint; same-winding control locks at its own winding. No proof of convergence for full field variables because rotor damping alone leaves matter dynamics and possible undamped invariant sets. Seven continuum runs (three frozen, three moving, same-winding), t<=100, exact energy/charge identities checked numerically. Moving field phase std 1.5e-8..1.8e-7 over last ten time units; residual force nonzero. Hidden squared-amplitude fractions .6855.. .9189, not universal and not quantum transitions. Golden theta 2.39996 is initial, final phase determined by winding competition rather than theta. No Delta, alpha prediction, irreversible hidden occupation or Q161 normalization. No independent CI/manager replay. The script uses DOP853, numerical eigenbasis and finite time. No spatial moving-contact or neutral cross channel selected by original action. One correction in interpretation: finite chain group velocity is bounded but lattice propagation has tails; continuum has a strict finite signal speed. Radiation string is a new model, not physical gauge radiation derived from native action.

MANAGER HANDOFF
Next repair: replace declared scalar string by actual native spatial propagating neutral/gauge modes, derive inertia and impedance via conserved current, and allow winding phase slips in full 24-clock with coherent opposite-charge interactions (coordinate geometric_transfer and source_interactions). Test whether nonflat locked Wilson sectors survive dynamical winding exchange; calculate transition amplitudes from that model instead of confusing squared classical fields with stationary odds. This run establishes explicit conditional recoil/locking and a band-edge design criterion; no physical gate promotion.

REPRODUCE
From repository root: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/nov7.py
OPENBLAS_NUM_THREADS=1 python -u certificate.py /tmp/nov7.py
Python 3, NumPy, SciPy, git. Exact captured stdout below. Floating last digits may depend on eigensolver bases. Code above executed locally, not independent CI.

CAPTURED OUTPUT
bright dim 28 r 1.1557273497909217 theta 2.399963229728653
adjacent windings 9 10 midpoint 2.4870941840919194
modes [9, 10] offset -0.12 seed 3 L 128 frozen True spring True a final/mean/std/root 2.595230472534855 2.488488544194949 0.095046713538031 2.4870941840919194 radiated 0.05739558536691754 p5 fraction 0.0 energy err 1.5766121652660559e-07 charge err 0.0 nfev 4376
modes [9, 10] offset 0 seed 3 L 128 frozen True spring True a final/mean/std/root 2.536088176740529 2.4879904675318634 0.04012405305010534 2.4870941840919194 radiated 0.010447164282301781 p5 fraction 0.0 energy err 3.146349403237991e-08 charge err 0.0 nfev 4244
modes [9, 10] offset 0.12 seed 3 L 128 frozen True spring True a final/mean/std/root 2.4683872535511733 2.486734494388961 0.015147111004412031 2.4870941840919194 radiated 0.0014940349058556613 p5 fraction 0.0 energy err 8.679164054115063e-09 charge err 0.0 nfev 3965
modes [9, 10] offset -0.12 seed 3 L 128 frozen False spring True a final/mean/std/root 2.6012352973944783 2.4890104773607824 0.09523706496898489 2.487089314357845 radiated 0.058546694570166063 p5 fraction 0.917116712743933 energy err 3.77560667175203e-08 charge err 2.2959623091622916e-09 nfev 18221
modes [9, 10] offset 0 seed 7 L 128 frozen False spring True a final/mean/std/root 2.537884618267958 2.488167221989209 0.04019011097091626 2.4870929995534135 radiated 0.010599078734758858 p5 fraction 0.6538107517818155 energy err 3.813585358614091e-08 charge err 2.215349459433469e-09 nfev 18557
modes [9, 10] offset 0.12 seed 11 L 128 frozen False spring True a final/mean/std/root 2.4678948618451084 2.486684768257728 0.01517038860981043 2.487094838882247 radiated 0.0015099107715181733 p5 fraction 0.8519439199222562 energy err 3.0036777509678814e-08 charge err 1.7811777608400803e-09 nfev 17657
modes [9, 10] offset 0 seed 7 L 256 frozen False spring True a final/mean/std/root 2.5378846200635055 2.4881672221688693 0.0401901110273569 2.4870929995500948 radiated 0.010599078885475722 p5 fraction 0.653810953361529 energy err 8.36166602624644e-09 charge err 4.863232039298282e-10 nfev 21653
modes [9, 10] offset 0 seed 7 L 128 frozen False spring True a final/mean/std/root 2.537884620178851 2.4881672221804356 0.040190111031036556 2.4870929995498754 radiated 0.010599078895152884 p5 fraction 0.6538109716276845 energy err 6.35863717235452e-09 charge err 3.6957237270485166e-10 nfev 22277
length refinement [1.15345511e-10 1.15663035e-11 3.67965380e-12 1.82661556e-08]
modes [10, 10] offset 0 seed 7 L 128 frozen False spring True a final/mean/std/root 2.761364162867222 2.6231008789856 0.1018073200429837 2.6179938779914944 radiated 0.06999177586884885 p5 fraction 0.5720723802924791 energy err 4.0532643019730585e-08 charge err 2.333793713837906e-09 nfev 18653
modes [9, 10] offset 0 seed 7 L 128 frozen False spring False a final/mean/std/root 2.4006307635783286 2.4907151339658755 0.06187715480909524 2.4870937918711027 radiated 0.0 p5 fraction 0.6748164909279 energy err 3.7567552624295786e-08 charge err 2.1910806502489777e-09 nfev 18521
ALL PROGRAMMED CHECKS PASSED
frozen exact linear bound mode decay factor -0.3371794897017417 frequency 2.66142678163792 band edge 2.3114546995818435
continuum modes [9, 10] offset -0.12 seed 3 frozen True phase mean/std 2.487094184120415 5.6546829194737194e-08 force rms 2.9953505208864215e-07 radiated 0.11322597799045757 p5 fraction 0.0 energy err 4.710365431037644e-11 charge err 0.0
continuum modes [9, 10] offset 0 seed 3 frozen True phase mean/std 2.487094184090793 3.1864106310453833e-11 force rms 1.6889322417199215e-10 radiated 0.020094606751499284 p5 fraction 0.0 energy err 1.34745548052706e-11 charge err 0.0
continuum modes [9, 10] offset 0.12 seed 3 frozen True phase mean/std 2.487094184090545 1.631490279809201e-10 force rms 8.642497141860675e-10 radiated 0.0028611750673936684 p5 fraction 0.0 energy err 1.0039080677870516e-11 charge err 0.0
continuum modes [9, 10] offset -0.12 seed 3 frozen False phase mean/std 2.487091526856439 1.7694086313540023e-07 force rms 1.7703507554189636e-05 radiated 0.11341337052779071 p5 fraction 0.9188614105285929 energy err 2.7145823366936384e-09 charge err 1.6613377340490842e-10
continuum modes [9, 10] offset 0 seed 7 frozen False phase mean/std 2.48709327819549 7.040896466853659e-08 force rms 4.971274688494648e-06 radiated 0.02011378959977948 p5 fraction 0.6855279185715002 energy err 2.7824729187386765e-09 charge err 1.611606403884025e-10
continuum modes [9, 10] offset 0.12 seed 11 frozen False phase mean/std 2.4870943887917663 1.4981836208805724e-08 force rms 1.184180050922532e-06 radiated 0.002863272022310262 p5 fraction 0.8244700278686201 energy err 2.13402895354875e-09 charge err 1.2588063924567905e-10
continuum modes [10, 10] offset 0 seed 7 frozen False phase mean/std 2.6179938779914935 4.440892098500626e-16 force rms 2.378607872201572e-15 radiated 0.12661688087961726 p5 fraction 0.34586556969445154 energy err 3.581925867024438e-09 charge err 2.0381385468226654e-10
CONTINUUM CHECKS PASSED
"""
