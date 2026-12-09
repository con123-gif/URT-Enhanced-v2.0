"""
# Manager 20261209T090802Z — interacting native-step Euclidean transfer
Conditional constructive model, no physical gate closure. No RH work, measured inputs or frozen targets. 
Provenance: AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd. All seven requested December 8 archives materialized and principal reports inspected, including actual original NOV7 action. Read 13 latest specialist ZIP reports plus entropy public report 053434Z (private MD located but not decoded), previous manager and newest native 090041Z. Original NOV7 path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, checked by certificate. Geometry prefix excludes Delta and eta. Not exhaustive archive/CI reconciliation. Use only active positive vertex bands and hidden quartets, equal stripped unit portal gains, omit rail-weighted entropy feedback. This is not the original frozen full action. Null spectators not declared gauge. Their full trace diverges. Here the clock is conditionally a Euclidean time ring, not an internal winding with extra canonical Lorentzian time.

## Construction and proof
Let X be active vertex modes, Y both hidden quartets, R=C Plinear, h_s=P_s(RX)^2, K native geometric stiffness and H=18P3+16P5. Use U_g=(X*KX+Y*HY)/2+gV+g^2W, V=-Re(Y*h), W=||h||^2/4, g=1 in stripped model (g is diagnostic perturbation and control only). Young: |g Re(Y*h)|<=4||Y||^2+g^2||h||^2/16, hence U_g>=X*KX/2+4||Y||^2+3g^2||h||^2/16. Positive active spectrum. For q=(X,Y) in d real coordinates exact one-link transfer kernel
T_g(q',q)=(r^2/2pi)^(d/2) exp[-r^2||q'-q||^2/2-(U_g(q')+U_g(q))/2].
T_g=M exp(Laplacian/(2r^2)) M, M=exp(-U_g/2); positive self-adjoint trace class by heat half-kernel Hilbert-Schmidt factorization and integrability of exp(-U_g). Strictly positive kernel has simple maximal eigenvalue with positive eigenvector. U(1) charges 1,2 commute with transfer, so uniqueness/positivity imply neutral ground. The 24-link twisted trace Tr(T_g^24 U(Phi)) is well-defined in active model; Haar integral projects neutral trace. No ground selection by Lorentzian dynamics or full action gauge quotient established. Unit link step defines -log(T_g), not a chosen square-root stiffness.

Free Mehler frequency E=2 asinh(sqrt(lambda)/(2r)), t=exp(-E), complex variance c=1/(r^2 sinh E), effective mass r^2 sinh(E)/E. Normalize T0 maximal eigenvalue to 1. On excited eigenstate with eigenvalue tau=exp(-E_n), first ground eigenvector derivative is -(1+tau)V_n0/[2(1-tau)] from T1=-(V T0+T0 V)/2. T2 Taylor coefficient is (V^2/8-W/2)T0+T0(V^2/8-W/2)+V T0 V/4. Reduced resolvent yields relative ground log-energy second Taylor coefficient <W>-sum_n |V_n0|^2 coth(E_n/2)/2. Differentiability to second order follows from Young bound and polynomial factors dominated by Gaussian, isolated simple eigenvalue. First derivative vanishes by vacuum parity. Cubic creates two vertex quanta and opposite-sign hidden quantum, both charge signs. Q_sij=Tr[P_s(G_i elementwise G_j)], G_i=R Pi_i R^T. Ordered pair total squared amplitude C_sij=Q_sij c_i c_j d_s (2 Wick, 2 signs, 1/4 from Re). d_s history complex covariance. E_n=E_i+E_j+E_s. S_s=sum C_sij coth(E_n/2)^2/4 is leading virtual number coefficient, not physical stationary population. W0=sum Q_sij c_i c_j/2. Continuous canonical square-root comparator is a different kinetic law, not a physical equivalence.

## Nonperturbative branch
Free ground joint two-endpoint measure psi0(q)T0(q,q')psi0(q') is stationary Gaussian after normalization, correlation exp(-E) per mode. Integrate history exactly in trial Rayleigh ratio:
R(g)=E exp(-g^2 D),
D=sum_s [(||h_s||^2+||h'_s||^2)/8-d_s (||h_s||^2+||h'_s||^2+2 exp(-E_s)Re<h_s,h'_s>)/16].
D>=0 since d_s(1+exp(-E_s))<2. Rayleigh plus Jensen give rigorous relative energy upper bound <= -log R(g) <= g^2 E D. E D=W0-sum C_sij(1+exp(-E_n))/4. At g=1 finite-sum upper bound numerical evaluation 2.070701212578431 (not interval certified). MC estimates trial upper 1.5772,1.5778, 2 independent 131072-draw streams, SE not certified bound. Independent real two-oscillator quadrature verifies perturbative factor at 3 grid orders and 3 steps. All assertions passed locally. No full interacting active eigenstate computed or physical population predicted. No extrapolation of S to unit g.

Independent review: replayed proof_integration 090119Z deterministic first section on pinned NOV7; all assertions passed: Gram total 26.733126291998932, continuous internal-clock virtual P5 share .13871137249681023 at archived holonomy, conservative variational energy shift 61.05703702642889. MC quartic section not rerun. This is a different time model. No conflict with prepared Q2, neutral finite collision, coherent capture or static directional susceptibility; different observables and preparations. No physical identification.

## Dependency and publication audit, distinct next tasks
Root: native Euclidean vs internal-clock time and compact local electric law -> common neutral transfer and state -> joint source and charge-current correlators -> continuum and physical observable identification. Asynchronous shared-repository handoff, not claimed live execution. All 15 lanes have path-specific public evidence; latest observed commits below. Full historical backfill not completed. Selected missing output excerpts follow, not manager re-validation.
- source_interactions 59ddf151de7fd02e51446aed54d2d9dc40eb2620: construct local two-cell transfer with compact Gauss heat kernel and neutral source; derive electric kinetic law, not assume unit inertia.
- exact_certification 8cf0d38a377e689a47096f7e090306a70f78ba29: rigorous active interacting transfer eigenvalue/gap using optimized Gaussian and complement bound, not continuous Hessian repeat.
- proof_integration 18f082e315713aafe360c98b3c9acd135e6f1e70: neutral Ritz corrections in Mehler basis, exact norm/residual; continuous prior control.
- hidden_selector d859c11c45af2e2cb5d300785ac4aed27207609a results, 7eae876618b77f557278ef4c3ddd76055029ced6 code, 5d3ca1b913616c975275b9315cc2f41817f46b6b report: all eight bands, neutral mediator, cutoff convergence with parity; distinguish transfer virtual number from on-shell response.
- energy_exchange 68bd03ca31ae13beff2539662831bc9a33dab887: on-shell neutral 3/4-body recoil and reverse channel, physical packet, no imposed reset.
- geometric_transfer c061c6d440b607ca4c983d5760c15a26dceb6674: normalized finite axial bound-pole packet, captured energy and inverse with backreaction, include all P3 continuum.
- urt_control_law 0b5758a07d094b71e4a88f47f2db896e227269ee: local source pulse energy aperture, causal Volterra kernel plus negative frequencies and recoil, no external filter.
- independent_audit 5cdacb960c2aa53d87a15f8676e1c4d5b1746a9c: independently derive discrete Mehler cubic prefactors with explicit native Fock basis and direct quadrature; audit finite packet nullspace.
- native_computation 59a6d2ccdffafca8445799be7896e88dee139485: two-square Gauss Wilson sectors, increase flux/occupation cutoff, exact positive transfer in manager convention. Latest private 090041Z read.
- gauge_pole b167af9fe0e236a4e322270e9b0f36cf10e76ca0: exact toron stationarity/winding symmetry, uniform quotient stability and temporal Wilson spectral decay.
- spectral_normalization abaed5889e317c9f762779a8ff7df3f22f50969f: correlated integer cycle basis compact marginal with local charged source and charge-one residues, no divisor.
- continuum_metric 5da8a5e54d40e03c091f890d074d7d47e2a1ee3c: continuum BZ variational bump and controlled binding radius; compare retarded transverse/scalar exchange in same Hamiltonian.
- physical_observables ee16371b8e4814fb1e0712ef57dcb6f87c286aa1 last inspected public 075734Z; private 090004Z not matched to publication: quotient interval Newton at rho=.1 and sidebands/dynamical mediator, source two-point residues only with common charge action.
- entropy_dynamics 17616930b896cdf038b52cb505a755ec6b47dfdd public 053434Z, private MD located, no newer recovered: neutral-projected transfer probabilities, electric flux entropy vs physical marginal, thermal trace vs ground.
- research_manager 2f36dbc250692b4f7c2cfb36988b9a21436933a2 prior: next compute interacting transfer eigenstate via stochastic/Ritz and local compact projector with sourced current.

Backfill selected missing output summaries from private reports:
continuum 083223Z: 22 completed Ritz checks; L12 final bare K=1 timed out; screened even-step squared slopes L6 .26620439, L8 .63651541, L12 .84839152.
physical 090004Z: source parity odd norm .042926853..., three rho=1 40-unit DOP853 trajectories norm drift <=5.78e-15, energy drift <=2.46e-14, max sum projective excursions <=2.09e-4. Not interval certified.
native 090041Z: cut2 M2 portal-off V1=.9875539456352236, V2=1.9742954749715587, chi=.05842398375585963 versus .049934845016756414 on; external flux cutoff near 1, not converged.
energy 085104Z: pure P3 minimum s-wave loss exceeds pure P5 maximum at clocks 6,18; intermediate E P5 share .628484, not selected odds.
source 081401Z: neutral projection beta0 relative R .433807518981 -> .00909629810663, not 4D EM.
These are scoped report excerpts, full historical backfill outstanding. No qualifying breakthrough, no physical gate promotion, no RH work or changes to original sources or schedules. No external CI/lab or exact arithmetic spectral bounds.

Reproduce: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python -u CHECKPOINT.py nov7.py
Python NumPy SciPy. Local exact stdout:
native bands [2.0, 2.380853306, 4.0, 6.0, 6.302083262, 7.407563052, 8.437364426, 9.0] portal Gram total 26.733126291998932
Mehler energies [1.1578822873269692, 1.251752557648068, 1.5656357552093694, 1.8459528900838837, 1.8818842033299303, 2.002947542279371, 2.1034942803698664, 2.1543204643686837] [2.735090250017087, 2.632376432256414] complex covariances [0.5218954049595973, 0.46639259823621626, 0.3271605603683445, 0.2424341502014774, 0.23346400532943232, 0.2057930259348045, 0.18548083073564361, 0.1760319192556582] [0.09757016877703018, 0.10822910690969685]
transfer W S3 S5 conditional_virtual_P5 F2 Jensen_upper 2.1789205097366824 0.09511876053264544 0.014637846940471544 0.1333664302994864 1.9614605627073605 2.070701212578431
continuous canonical comparator 0.03211696652071785 0.004999730196251032 0.1347029945680827
unit portal Gaussian trial 901 draws 131072 meanD,meanR [2.0652531670410066, 0.2065504775149686] SE [0.003856770091509657, 0.00051846635821032] estimated upper free energy shift 1.577210453280653
unit portal Gaussian trial 902 draws 131072 meanD,meanR [2.0655306225638794, 0.20643329094359592] SE [0.003020065140416221, 0.00038424796023949387] estimated upper free energy shift 1.5777779650497246
independent real quadrature 16 zero shift 1.1102230246251565e-16 predicted 0.045204815302002994 FD [np.float64(0.04519971827925017), np.float64(0.04520354082395631), np.float64(0.0452044966605156)]
independent real quadrature 24 zero shift -0.0 predicted 0.045204815302002994 FD [np.float64(0.04519971827952773), np.float64(0.04520354082340119), np.float64(0.0452044966693974)]
independent real quadrature 32 zero shift -2.2204460492503128e-16 predicted 0.045204815302002994 FD [np.float64(0.04519971828008284), np.float64(0.045203540824511404), np.float64(0.04520449667605873)]
ALL ASSERTIONS PASSED
"""
import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.special import logsumexp
from numpy.polynomial.hermite import hermgauss
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
g={};exec('\n'.join(x for x in raw.decode().split('def hidden_source')[0].splitlines() if not x.startswith(('Delta=','eta='))),g)
r=g['r'];K=g['Cbridge'].copy();idx=[]
for a in g['geom'].values():
 o,V,E,F=[a[k] for k in ('offset','V','E','F')];b1,b2=a['b1'],a['b2'];idx.extend(range(o,o+V));K[o:o+V,o:o+V]+=b1@b1.T;K[o+V:o+V+E,o+V:o+V+E]+=b2@b2.T;K[o+V+E:o+V+E+F,o+V+E:o+V+E+F]+=b2.T@b2
w,U=eigh(K);B=g['C']@g['Plinear'];G=[];bands=[]
for a in np.unique(np.round(w,9)):
 X=B@U[idx,:][:,abs(w-a)<1e-8];M=X@X.T
 if np.trace(M)>1e-9: bands.append(a);G.append(M)
G=np.array(G);bands=np.array(bands);P=np.array([g['P3'],g['P5']]);Q=np.einsum('sij,gij,hij->sgh',P,G,G);assert Q.min()>-1e-10;Q=np.maximum(Q,0)
assert np.linalg.norm(G.sum(axis=0)-B@B.T)<1e-10
print('native bands',bands.tolist(),'portal Gram total',Q.sum())
# Exact native time step (one clock edge), active source carrier only.
def params(lam):
 e=2*np.arcsinh(np.sqrt(lam)/(2*r));c=1/(r*r*np.sinh(e));return e,c,np.exp(-e)
e,c,t=params(bands);f,d,u=params(np.array([18.,16.]));E=f[:,None,None]+e[None,:,None]+e[None,None,:];T=np.exp(-E);C=Q*d[:,None,None]*c[None,:,None]*c[None,None,:];W=.5*np.einsum('sij,i,j->',Q,c,c)
S=(C*(.5/np.tanh(E/2))**2).sum(axis=(1,2));D=W-np.sum(C*(1+T))/4;F2=W-np.sum(C/np.tanh(E/2))/2
print('Mehler energies',e.tolist(),f.tolist(),'complex covariances',c.tolist(),d.tolist())
print('transfer W S3 S5 conditional_virtual_P5 F2 Jensen_upper',W,*S,S[1]/S.sum(),F2,D)
assert F2<=D and D>0
# Same potential, continuous canonical kinetic comparator, not a physical equivalence.
a=np.sqrt(bands);b=np.sqrt([18.,16.]);C0=Q/(b[:,None,None]*a[None,:,None]*a[None,None,:]);S0=(C0/(b[:,None,None]+a[None,:,None]+a[None,None,:])**2).sum(axis=(1,2));print('continuous canonical comparator',*S0,S0[1]/S0.sum())
# Exact two-time Gaussian trial Rayleigh ratio at unit portal; integrate history analytically.
roots=[]
for M in G:
 vals,U=eigh(M);roots.append(U[:,vals>1e-10]*np.sqrt(vals[vals>1e-10]))
for seed in [901,902]:
 rng=np.random.default_rng(seed);blocks=[]
 for j in range(64):
  n=2048;X=np.zeros((n,20),complex);Y=X.copy()
  for i,R in enumerate(roots):
   z=(rng.normal(size=(n,R.shape[1]))+1j*rng.normal(size=(n,R.shape[1])))*np.sqrt(c[i]/2)
   v=(rng.normal(size=z.shape)+1j*rng.normal(size=z.shape))*np.sqrt(c[i]/2)
   X+=z@R.T;Y+=(t[i]*z+np.sqrt(1-t[i]**2)*v)@R.T
  h=np.einsum('sij,bj->bsi',P,X**2);k=np.einsum('sij,bj->bsi',P,Y**2)
  a=np.sum(abs(h)**2+abs(k)**2,axis=2);b=np.sum((h.conj()*k).real,axis=2)
  v=np.sum(a/8-d[None,:]*(a+2*u[None,:]*b)/16,axis=1);assert v.min()>=0
  blocks.append([v.mean(),np.exp(-v).mean()])
 blocks=np.array(blocks);mean=blocks.mean(axis=0);se=blocks.std(axis=0,ddof=1)/8
 assert abs(mean[0]-D)<5*se[0];assert -np.log(mean[1])<=D+5*se[1]/mean[1]
 print('unit portal Gaussian trial',seed,'draws',64*2048,'meanD,meanR',mean.tolist(),'SE',se.tolist(),'estimated upper free energy shift',-np.log(mean[1]))
# Independent real two-oscillator Gauss-Hermite Nyström control of transfer perturbation.
# Real x,y portal V=-y*x^2, W=x^4/4. x^2 excites zero or two quanta.
for n in [16,24,32]:
 z,wt=hermgauss(n);ex,cy,tx=params(2.);ey,dy,ty=params(16.);xx,yy=np.meshgrid(z*np.sqrt(cy),z*np.sqrt(dy),indexing='ij');x=xx.ravel();y=yy.ravel();weights=np.outer(wt,wt).ravel()/np.pi
 def kernel(v,c,t):
  return np.exp((2*t*np.outer(v,v)-t*t*(v[:,None]**2+v[None,:]**2))/(c*(1-t*t)))/np.sqrt(1-t*t)
 A=kernel(x,cy,tx)*kernel(y,dy,ty)*np.sqrt(np.outer(weights,weights));V=-y*x*x;W0=x**4/4
 # analytic matrix element weights: real ground variances c/2, d/2.
 C1=dy/2*(cy/2)**2;C3=2*C1;coef=3*(cy/2)**2/4-.5*(C1/np.tanh(ey/2)+C3/np.tanh((ey+2*ex)/2))
 def shift(h):
  p=np.exp(-.5*(h*V+h*h*W0));return -np.log(eigh(A*p[:,None]*p[None,:],subset_by_index=[len(p)-1,len(p)-1],eigvals_only=True)[0])
 ref=shift(0);out=[]
 for h in [.02,.01,.005]:out.append(((shift(h)+shift(-h))/2-ref)/h**2)
 print('independent real quadrature',n,'zero shift',ref,'predicted',coef,'FD',out)
 assert abs(out[-1]-coef)<2e-6
print('ALL ASSERTIONS PASSED')
