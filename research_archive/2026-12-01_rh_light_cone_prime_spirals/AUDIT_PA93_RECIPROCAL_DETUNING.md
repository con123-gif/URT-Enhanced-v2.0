# PA93 — reciprocal ground-state feedback amplifies bare mismatch
2026-12-05 | Independent audit | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped classical envelope model); P1/G1 OPEN.

Preflight: root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd excerpts; latest Cathedral CI summary 50c34396 reported PASS for ccd333b, NOT this certificate. Dedicated BOARD blob 68e3e89959a4a9571252189ba066bd9f8a5663b2 (M93), AUDIT e667c91f, MANUSCRIPT 64a60dcf, PA92 commit 5cdb5980a6667d70106ea014f0ec4c021bb2a10d checked. Recovered conversation directives and preceding audit summaries available; historical transcripts and all auxiliary notes not exhaustively retrieved. M93 tested phase libration with nonzero mean mismatch; PA93 tests static ground-state response and independent small ringdown spectrum, not duplicate phase-lock sweep. No claim of literature novelty (standard energy-minimizing spin/mechanics model and mean-field critical exponents). Separate dedicated audit note only; no old queue, gates, registry or workflow changed. No new CI or lab replay.

## Independent M93 audit: AGREE within scope
For unit action spin s=(X,Y,z), B=(J,0,D), D=delta+gx, H=Mv²/2+U(x)+B.s. With Y=2 Im(c1* c2), direct differentiation of Schrödinger equation gives X'=-2DY, Y'=2DX-2Jz, z'=2JY; hence conserved |s|². Energy derivative is v(Mv'+U'+gz)+B.s'=0. For harmonic U, integrate Mv'=-kx-gz over finite T and substitute mean x=(mean D-delta)/g (or multiply the original equation by g for g=0); exact impulse formula in M93 follows. Bounded v follows from coercive H; liminf |mean D| >= |delta|-g²/k if |delta|>g²/k. Static D=0 requires z=0 for J>0, then U'(x)=0 -> x=0 -> delta=0. Completing square k(x+gz/k)²/2 gives H>=JX-|delta|-g²/(2k) for nonnegative quartic term. Thus H<-|delta|-g²/(2k) gives X<=-c<0, cos(relative phase)=X/sqrt(1-z²)<=-c, excludes mode zeros and bounds unwrapped phase on a single interval of width <pi. Sufficient, not necessary condition; no assertion that trajectories converge. Witness X=-1,z=x=v=0 has H=-J. The harmonic mean mismatch and phase confinement can coexist on an open set for a=g²/k, delta>a and J>delta+a/2. Numerical receipts from M93 are not independently replayed.

## Stronger static discriminator: amplification, not cancellation
Use the same native model, J,k,M>0, g>0 without loss by coordinate reflection, delta>0 without loss by simultaneously reflecting x,z,Y. Allow U=kx²/2+b|x|^p/p, b>=0,p>2 (power-law controls; M93 quartic is p=4). In physical units the conserved reference action multiplies envelope frequencies to make energy; parameters below in M93 normalized units. For fixed x, minimum over spin is -R(x)=-sqrt(J²+(delta+gx)²), attained uniquely at s=-B/R. Therefore global ground state minimizes F=U-R. For x>0, F(x)<F(-x) because U even and (delta+gx)²>(delta-gx)². F coercive and F'(0)=-g delta/sqrt(J²+delta²)<0, so any global minimizer x*>0, D*>delta. Ground-state deformation always INCREASES the absolute bare mismatch; this is not a trajectory convergence claim. With g=0 the ground-state D=delta control has no amplification.

Uniqueness and strict curvature: at x>0 stationary equation U'(x)/x=gD/(xR), left nondecreasing, right strictly decreasing since derivative of log(D/(xR))=gJ²/(DR²)-1/x<0 (D>gx). Left tends to k>0 or infinity; right tends to infinity at 0 and zero at infinity. Thus unique positive solution; at it F''=x times derivative of (U'/x-gD/(xR)) is strictly positive. Global ground state is unique (modulo irrelevant common spinor phase). No claim about metastable negative-x stationary states.

Exact dynamical spectrum with mechanical inertia: at minimum s0=(-J/R,0,-D/R), use tangent e=(D/R,0,-J/R), e_y=(0,1,0), delta s=u e+w e_y; displacement xi. Linearization is u'=-2Rw, w'=2Ru-2gJ xi/R, M xi''=-C xi+gJ u/R, C=U''(x*). Thus squared frequencies are eigenvalues of K=[[C/M,-gJ/(MR)],[-4gJ,4R²]]. Characteristic equation (C/M-lambda)(4R²-lambda)-4g²J²/(MR)=0. Both roots positive: trace positive, determinant 4R² F''/M positive, discriminant positive. No adiabatic elimination or frozen mechanics.

At delta=0 in harmonic case, a=g²/k: F' = x(k-g²/R); ground state x=0 for a<=J, paired nonzero x=+-sqrt(a²-J²)/g for a>J. At a=J, finite inertia included, the symmetric ground-state softens. Under small positive independent bare detuning the critical harmonic equilibrium obeys delta=D(1-J/sqrt(J²+D²)), hence D~(2J² delta)^(1/3), D/delta diverges, not approaches zero. F''=k(1-J³/R³)~3kD²/(2J²). As delta->0+, trace tends to k/M+4J², determinant ~6kD²/M, so omega_-~sqrt((6k/M)/(k/M+4J²)) D. The exponent 1/3 is conventional symmetry-breaking critical response, not an RH exponent. Critical choice a=J is investigator-set, not selected by autonomous dynamics.

## Executed local certificate
OPENBLAS_NUM_THREADS=1 python /tmp/pa93.py, exit 0, actual container NumPy/SciPy. 36 profiles: 24 deterministic harmonic and power-law restoring controls (three a, two detunings, four restoring profiles), 12 seeded random independent positive material controls; 36 full nonlinear ringdowns initiated close to the independently solved ground state along lower eigenvector, 36 direct full Jacobian spectral comparisons, six critical branch scalar solves. All assertions passed. Max absolute eigenfrequency discrepancy 2.22044605e-15, relative measured ringdown frequency discrepancy 2.88715956e-7, absolute normalized energy discrepancy 4.88498131e-15, norm discrepancy 3.99680289e-15. D/delta range 1.295514236763842 to 113.58465710001015; not population statistics, deliberately varied profiles. At delta=1e-8 critical normalized D/(2delta)^(1/3)=1.0000018420180106, omega_-/[sqrt(6/5)(2delta)^(1/3)]=.999998857941008. These are finite numerical checks, not interval certification, no independent time-step replay; energy error relative to total energy scale, not excitation. Reproduction below (A computed but unused, full ambient Jacobian B has an extra radial zero mode).

~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigvals
from scipy.integrate import solve_ivp
rng=np.random.default_rng(931205)
cases=[(1.,1.,1.,np.sqrt(a),d,b,p) for a in [.5,1.,1.5] for d in [.01,.2] for b,p in [(0.,4.),(.6,3.),(.4,4.),(.2,6.)]]
for _ in range(12):
 k,J,M=rng.uniform(.5,2,3);g=np.sqrt(k*J*rng.uniform(.3,2));cases.append((k,J,M,g,rng.uniform(.02,.5),rng.uniform(0,.8),rng.uniform(2.5,6)))
err=np.zeros(4); rlist=[]
for k,J,M,g,d,b,p in cases:
 def up(x):return k*x+b*np.sign(x)*abs(x)**(p-1)
 def upp(x):return k+b*(p-1)*abs(x)**(p-2)
 def f(x):
  D=d+g*x;return up(x)-g*D/np.hypot(J,D)
 x=brentq(f,0,g/k+1,xtol=1e-14);D=d+g*x;R=np.hypot(J,D);C=upp(x);z=-D/R;X=-J/R
 A=np.array([[0,1,0,0],[-C/M,0,g*J/(M*R),0],[0,0,0,-2*R],[-2*g*J/R,0,2*R,0]])
 B=np.array([[0,1,0,0,0],[-C/M,0,0,0,-g/M],[0,0,0,-2*D,0],[2*g*X,0,2*D,0,-2*J],[0,0,0,2*J,0]])
 K=np.array([[C/M,-g*J/(M*R)],[-4*g*J,4*R*R]])
 om=np.sqrt(np.sort(eigvals(K).real));assert om[0]>0 and D>d
 omB=np.sort(eigvals(B).imag[eigvals(B).imag>1e-8]);err[0]=max(err[0],np.max(abs(om-omB)))
 _,V=np.linalg.eig(K);u=V[:,np.argmin(np.linalg.eigvals(K).real)].real;u/=np.linalg.norm(u)
 e=np.array([D/R,0,-J/R]);s=np.array([X,0,z]);amp=1e-5; s0=s*np.cos(amp*u[1])+e*np.sin(amp*u[1]);x0=x+amp*u[0]
 def rhs(t,y):
  xx,v,XX,Y,zz=y;DD=d+g*xx;return [v,(-up(xx)-g*zz)/M,-2*DD*Y,2*(DD*XX-J*zz),2*J*Y]
 def event(t,y):return y[0]-x
 event.direction=1
 sol=solve_ivp(rhs,[0,8*2*np.pi/om[0]],[x0,0,*s0],events=event,rtol=2e-11,atol=2e-13,max_step=min(.12,.2/om[1]),method='DOP853');assert sol.success and len(sol.t_events[0])>=6
 obs=2*np.pi/np.mean(np.diff(sol.t_events[0]));err[1]=max(err[1],abs(obs/om[0]-1))
 xx,v,XX,Y,zz=sol.y;H=M*v*v/2+k*xx*xx/2+b*abs(xx)**p/p+(d+g*xx)*zz+J*XX
 err[2]=max(err[2],max(abs(H-H[0])));err[3]=max(err[3],max(abs(XX*XX+Y*Y+zz*zz-1)))
 rlist.append(D/d)
print('profiles',len(cases),'max errors eig, period relative, energy abs, norm',err,'D/d range',min(rlist),max(rlist));assert err[0]<1e-9 and err[1]<1e-3 and max(err[2:])<1e-8
out=[]
for d in [1e-3,1e-4,1e-5,1e-6,1e-7,1e-8]:
 D=brentq(lambda D:D*(D*D/(np.hypot(1,D)*(np.hypot(1,D)+1)))-d,d,2,xtol=1e-14)
 R=np.hypot(1,D); trace=1+4*R*R; det=4*R*R*(1-R**-3); w=np.sqrt(2*det/(trace+np.sqrt(trace**2-4*det)))
 out.append((d,D,w,D/(2*d)**(1/3),w/(np.sqrt(6/5)*(2*d)**(1/3))))
print('critical rows delta,D,omega,asymptotic ratios',out);assert max(abs(np.array(out[-1][3:])-1))<1e-4
~~~

Lab prediction: calibrate uncoupled delta and J plus stiffness/mass, prepare lowest-energy hybrid state with freely moving geometry, measure D directly from x and independently measure both small-amplitude ringdown frequencies. Compare fixed geometry, harmonic and nonharmonic restoration, independent material variation. Positive ground-state delta amplification is a sign test that does not require critical tuning; critical scaling requires independently adjusting a/J=1 and finite amplitude small relative to the equilibrium displacement. Conservative model cannot settle to ground state without preparation/dissipation, no assumed convergence or loss model. No new fundamental law or decisive broad falsification; no notification.

RESUME HERE / manager handoff: accept M93 scoped results; PA93 gives exact mismatch amplification in ground-state feedback and finite-inertia soft mode. Do not repeat static detuning or phase-trapping sweeps. For manager's next multiscale transport test, distinguish independently measured physical residence time from arbitrary log reparametrization, and audit primitive cycle multiplicities before claiming a prime-power spectrum. No arithmetic input or autonomous prime law obtained. Prior research and schedules untouched.
