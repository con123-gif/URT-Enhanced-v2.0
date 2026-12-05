# P-Z79 — symmetry-protected doublet does not uniquely select energy exchange
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for fixed-time weak-coupling selection law and executed finite model; P1/G1 OPEN. No notification warranted. Manager: audit below, then test independently generated detuning and slow-time backreaction rather than another static wall sweep.

Continuity: root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, ZERO_EXCLUSION 9dcabf1b initial 70 lines each. Current BOARD (full text retrieved, latest M81 tail read, search for spin-2, spin 2, breathing mode, circular polarization, quadrupolar mediator, degenerate oscillator, angular momentum exchange, second harmonic; no directly matching model found; angular momentum exchange appears once in earlier geometry handoff). Latest M81 explicitly assigns native symmetry-protected degeneracy with reciprocal exchange. P-Z78 commit 1108a87226719899c9a475043877ee1e539c474e full note retrieved; its uniform scattering remainder remains OPEN, not needed here. Earlier P-Z results available as conversation summaries. Complete auxiliary records and earlier transcripts not recovered. No edits to prior research, BOARD, schedules, protected workflows or Cathedral gates. This is a physical hypothesis/model, not the native Cathedral operator or proof of RH. No priority claim.

## Model and exact conservation

A two-component harmonic displacement x=(x1,x2) with conjugate p, and internal elastic mediator Q,P (one or two components), with positive autonomous Hamiltonian in oscillator units:
H=(|p|²+|x|²+|P|²+nu²|Q-g F(x)/nu²|²)/2.
Physical time tau=omega0 t_phys; x,Q measured in a common length L, p,P in M omega0 L, H in M omega0² L² (equal effective masses assumed). nu=omega_m/omega0 and g dimensionless; g_phys in an unscaled cubic interaction has units energy/length³. No prime or zeta quantities enter. The positive completed square is an explicit material constitutive assumption, not derived from geometry or URT; parameters chosen for experiment. Compare scalar F0=|x|² with weight-two (quadrupolar) F2=(x1²-x2²,2 x1 x2). Both have exactly the same norm |F|=|x|² and identical bare wave doublet. At origin the harmonic Hessian is diagonal, wave frequencies both 1, mediator frequencies nu. Invariant under rotations: x,p rotate by theta, scalar Q,P fixed or tensor Q,P rotate by 2theta. Thus degeneracy of the linear wave doublet is protected in either representation, not a claim about the nonlinear periodic-orbit frequencies. Hamilton equations x'=p, p'=-x+g DF^T Z, Q'=P, P'=-nu² Z, Z=Q-gF/nu², conserve H exactly. Noether gives J=x cross p for scalar or J=x cross p+2 Q cross P for quadrupolar mediator. Here cross is the signed planar scalar cross product. No external drive: the source F evolves with the wave. Bare subsystem energies are observable but not additive without interaction term; H rather than their sum is conserved. The physical distinction is direct reciprocal angular-momentum transfer permitted in the second representation.

Exact nonexchange example: scalar, circular orbit x=(a cos tau,a sin tau), p=x', Q=g a²/nu², P=0. Then Z=0, all equations satisfied, angular momentum fixed. In quadrupolar case F rotates at 2 even for circular motion; Q=P=0 initially is not a stationary mediator and the same circular orbit with constant Q cannot solve its forced equation. Symmetry does not by itself protect circular waves from exchange. No assertion all tensor initial conditions exchange or all scalar initial conditions are protected.

## Fixed-time weak-coupling polarization selection law

Prepare uncoupled ellipse x0=(a cos tau,b sin tau), p0=x0', with Q=P=0; E=(a²+b²)/2 and J0=ab, A=(a²-b²)/2, A²=E²-J0². Initial full energy is E+g²a^4/(2nu²) in both models, differs from E by O(g²), so identical across representations for fixed ellipse, not exactly across ellipticities. Analytic parameter dependence on each fixed finite time interval follows from smooth polynomial vector field and bounded trajectories from H: x=x0+O(g²), Q=g Q1+O(g³) by g->-g, Q,P->-Q,-P symmetry; same for derivatives. Q1 obeys independently derived forced harmonic equation Q1''+nu² Q1=F(x0). Scalar force E+A cos 2tau, tensor force (A+E cos 2tau,J0 sin 2tau). At nu=2, observation tau=2pi N, N positive integer, constant forces leave zero Q1,P1 at observation; cos amplitude C yields Q1=0, P1=C tau/2; sin amplitude S yields Q1=-S tau/4, P1=0. Define measurable bare mediator energy E_Q=(|P|²+nu²|Q|²)/2, and J_Q=2 Q cross P (tensor) or 0 (scalar). Therefore at fixed such tau as g->0,
E_Q_scalar/(g² tau²) -> (E²-J0²)/8,
E_Q_tensor/(g² tau²) -> (E²+J0²)/8,
J_Q_tensor/(g² tau²) -> E J0/4.
Errors O(g²) in normalized coefficients for fixed tau, not uniform for tau~1/g. For circular polarization |J0|=E, scalar resonant coefficient vanishes, tensor maximized at E²/4 and sign of angular transfer reverses with handedness; linear J0=0 yields E²/8 in either model. The two energy coefficients sum to E²/4 (comparison of separate preparations, not additive energy of one system). Exact inequality E_Q >= nu |J_Q|/2 follows by Cauchy and AM-GM in tensor case; circular resonant response saturates leading order at nu=2, not necessarily exact at finite g. For any fixed detuning nu !=2, forced Q1,P1 bounded in tau (nu>0), so the fixed-time coefficient has O(tau^-2) envelope after taking g->0. Do not exchange those limits. Ordinary harmonic resonance and Noether mechanics; no arithmetic spectrum is inferred.

## Executed local nonlinear experiment and controls

Python NumPy SciPy DOP853, OPENBLAS_NUM_THREADS=1. 72 primary cases (8 ellipticities x 2 representations x 3 couplings at nu=2 = 48; 3 ellipticities x 2 reps x 4 detuned frequencies =24), 16 tighter-tolerance repeats, independent linear forced ODE for each call (88 total nonlinear and 88 linear ODE integrations). tau=20pi, E=1, g=.002,.001,.0005; deterministic circular/linear/intermediate/handedness and seeded randomized ellipticities; nu=1,3,sqrt(2), random uniform [2.4,3.4] detuned controls. No fitting. All final assertions passed. Max normalized coefficient resolution discrepancy 5.359945820515577e-11. Max absolute full energy drift 1.2624523648696595e-10, max J drift 1.1076040085100658e-10 (primary trajectories sampled at 241 times, not continuous interval enclosures). Max normalized energy coefficient discrepancies from independent linear ODE at g=.002,.001,.0005: .0006565671680192064,.0001644171098389713,.00004112156240126952. Angular coefficient errors .000656567290750143,.00016441711753989452,.000041121562883078555. At g=.0005 circular scalar energy coefficient 4.81986976e-13, circular tensor .24995888 and angular coefficient +/- .24995888. Linear both .12498972. theta=pi/6 scalar .03124743, tensor .21871658, angular .21647296. Max off-resonant energy coefficient .0006388969026531995. The circular scalar zero linear coefficient is exact at stroboscopic observations; tiny finite-g residual is not proof of exact no exchange with unshifted initial Q. The shifted equilibrium circular orbit above is a different exact preparation. Random angles and detunings selected as controls, not statistically sampled materials. No power-law spectrum asserted; sqrt(2) detuning is a simple noninteger control, not a power-law ensemble. No laboratory validation, long-time resonant saturation, or autonomous frequency selection established. Model frequencies and resonance were deliberately compared, not claimed as dynamically selected.

Physical discriminator: calibrate the two wave frequencies and scalar or quadrupolar mechanical mediator independently; match wave action and change ellipticity/handedness while measuring both mediator displacement and momentum, full work/energy including coupling, and signed angular momentum. At 2:1 resonance and weak coupling observe predicted opposite polarization dependence and angular sign; detune while keeping identical wave degeneracy. At fixed tau, initial full energy difference can be measured or corrected at O(g²). Finite device anisotropy, damping, frequency drift and nonlinear self-shifts are independent nuisance controls. Neither the existence of a degenerate pair nor a circular wave alone fixes the exchange law. No connection to H(s), arithmetic h(T), or RH critical threshold has been derived.

## Exact replay (local executed script)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(791205)
T=20*np.pi
angles=[0,np.pi/12,np.pi/6,np.pi/4,-np.pi/4,*rng.uniform(-np.pi/4,np.pi/4,3)]
def F_D(x,m):
    a,b=x
    if m==0:return np.array([a*a+b*b]),np.array([[2*a,2*b]])
    return np.array([a*a-b*b,2*a*b]),np.array([[2*a,-2*b],[2*b,2*a]])
def solve(theta,m,g,nu,tol):
    a,b=np.sqrt(2)*np.array([np.cos(theta),np.sin(theta)])
    J=a*b; A=(a*a-b*b)/2
    n=1 if m==0 else 2
    y0=np.r_[a,0,0,b,np.zeros(2*n)]
    def rhs(t,y):
        x,p,Q,P=y[:2],y[2:4],y[4:4+n],y[4+n:]
        F,D=F_D(x,m); Z=Q-g*F/nu**2
        return np.r_[p,-x+g*D.T@Z,P,-nu**2*Z]
    sol=solve_ivp(rhs,[0,T],y0,t_eval=np.linspace(0,T,241),method='DOP853',rtol=tol,atol=tol*.01)
    assert sol.success
    Es=[];Js=[];EQ=[];JQ=[]
    for y in sol.y.T:
        x,p,Q,P=y[:2],y[2:4],y[4:4+n],y[4+n:]
        F,_=F_D(x,m);Z=Q-g*F/nu**2
        jq=0 if m==0 else 2*(Q[0]*P[1]-Q[1]*P[0]);
        Es.append((x@x+p@p+P@P+nu**2*(Z@Z))/2);Js.append(x[0]*p[1]-x[1]*p[0]+jq)
        EQ.append((P@P+nu**2*(Q@Q))/2);JQ.append(jq)
    def src(t):
        if m==0:return np.array([1+A*np.cos(2*t)])
        return np.array([A+np.cos(2*t),J*np.sin(2*t)])
    def linear(t,y):return np.r_[y[n:],src(t)-nu**2*y[:n]]
    lin=solve_ivp(linear,[0,T],np.zeros(2*n),method='DOP853',rtol=1e-12,atol=1e-14)
    assert lin.success
    q,p=lin.y[:n,-1],lin.y[n:,-1]
    le=(p@p+nu**2*(q@q))/2/T**2
    lj=(0 if m==0 else 2*(q[0]*p[1]-q[1]*p[0]))/T**2
    return np.array([EQ[-1]/(g*T)**2,JQ[-1]/(g*T)**2,le,lj,max(abs(np.array(Es)-Es[0])),max(abs(np.array(Js)-Js[0]))])
rows=[];ref=0
for th in angles:
 for m in [0,2]:
  for g in [.002,.001,.0005]:
   r=solve(th,m,g,2,2e-11);rows.append((th,m,g,2,r))
   if g==.0005:
    s=solve(th,m,g,2,2e-13);ref=max(ref,max(abs(r[:2]-s[:2])))
for th in [0,np.pi/6,np.pi/4]:
 for m in [0,2]:
  for nu in [1,3,2**.5, rng.uniform(2.4,3.4)]:
   r=solve(th,m,.0005,nu,2e-11);rows.append((th,m,.0005,nu,r))
print('cases',len(rows),'refinement',16,'max ref',ref,'max energy',max(r[-1][4] for r in rows),'max J',max(r[-1][5] for r in rows))
for g in [.002,.001,.0005]:
 rr=[r for th,m,gg,nu,r in rows if gg==g and nu==2]
 print('g',g,'max e error',max(abs(r[0]-r[2]) for r in rr),'max J error',max(abs(r[1]-r[3]) for r in rr))
for th,m,g,nu,r in rows:
 if nu==2:
  j=np.sin(2*th); pe=(1-j*j)/8 if m==0 else (1+j*j)/8;pj=0 if m==0 else j/4
  assert abs(r[2]-pe)<1e-9 and abs(r[3]-pj)<1e-9
  if g==.0005: assert abs(r[0]-pe)<.001 and abs(r[1]-pj)<.001
  if g==.0005 and th in [0,np.pi/6,np.pi/4,-np.pi/4]:print('resonant',th,m,r[:4])
 else:
  assert abs(r[0]-r[2])<.001 and abs(r[1]-r[3])<.001
print('max off-resonant energy coefficient',max(r[0] for th,m,g,nu,r in rows if nu!=2))
assert max(r[4] for *_,r in rows)<1e-8 and max(r[5] for *_,r in rows)<1e-8 and ref<1e-7
~~~

RESUME HERE: derive slow-time resonant Hamiltonian and check whether reciprocal exchange creates or destroys locking when nu is independently detuned by O(g), with linear split-doublet control; do not claim fixed-time perturbation theorem at tau~1/g. Require autonomous spectrum beyond the single conventional 2:1 resonance before arithmetic comparison. P1/G1 OPEN. No fundamental discovery or decisive general falsification.
