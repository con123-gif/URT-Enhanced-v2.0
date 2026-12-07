# P-G136 — Regular core scalar, total screening, and independent dilation test
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical identities and local finite tests; P1/G1 OPEN. Manager handoff: conventional screened field relations, not a new fundamental law. Continue homogeneous mixed-mode traction lane after controlling actual background.

Preflight: live AGENTS a45bff80, state 91e1c96f and log 4fccb595 opening excerpts, protocol ca67d897, continuity 61459cfd, BOARD M136 tail (manager retains mixed-mode traction), PRIME_GEOMETRY tail c633efb8, PG134 0858e861, exact PG135 commit 98f7090b4c4c358a6bf5cd8f2814e5c4afe09127. Latest CI summary 2026-12-07 10:09:18Z run 47792009194 PASS for 3428805 predates this work. Prior conversation reports recovered in current context, not full transcripts. Full unrelated Cathedral ledgers/registry not read; protected workflows, gates, queue and old records unchanged.

## Actual core: remove possible scalar logarithmic singularity

Use PG135's radial minimizer in the subcritical constant-M model, N>=2, lambda>0 and lambda*M<4, in x=log r (fixed screening-length units). The energy is
E=1/2 int [e (f_x^2+N^2 sin^2 f)+k sin^2 f f_x^2+a_x^2+M exp(2x)a^2] dx,
e=exp(-2a), k=lambda*N^2 exp(-2x).
Choose the clipped minimizer 0<=f<=pi, a>=0; PG135's compactness proof gives it and classical local Euler equations. Set g=e(f_x^2+N^2 sin^2 f)>=0. Scalar equation a_xx=M exp(2x)a-g. Both a_x in L2 and g in L1. The following argument also applies to a smooth clipped finite-energy stationary profile with the prescribed endpoints, and to positive varying M(x) locally bounded near -infty, assuming it has such a profile.

Near -infty put u=pi-f, 0<=u<pi/4, A=e+k sin^2 u, P=A u_x. Euler equation P_x=(e N^2+k u_x^2) sin u cos u>=0. P cannot be negative on this tail: otherwise u would strictly decrease throughout an earlier interval extending to -infty, incompatible with u>=0 and u(-infty)=0. Thus 0<=P<=P(X0) for x<=X0 sufficiently negative. Since sin u>=c u there, u^2 u_x<=C exp(2x); integration gives u=O(exp(2x/3)). Also (Pu)_x=P_x u + A u_x^2>= e u_x^2. Since P bounded and u->0, integration gives int_-infty^X e u_x^2 <= P(X)u(X). With a>=0, e<=1, the potential part of g is integrable there with tail O(exp(4X/3)). Consequently int_-infty^X g = O(exp(2X/3)). This uses the native quartic gradient term, not imposed f~r^N asymptotics.

By Cauchy-Schwarz on a_x, a=O(1+sqrt(|x|)) near -infty. Thus M exp(2x)a-g is absolutely integrable there, so a_x has a finite left limit, which must be zero since a_x in L2. Integrating gives a_x=O(exp(2x/3)) and a(x)=a_c+O(exp(2x/3)) for finite a_c>=0. In physical radius the scalar is continuous at the origin, with r a_r=O(r^(2/3)). There is no logarithmic point source: the flux through an origin circle tends to zero. The bound does NOT yet imply bounded a_r, C1 regularity, or the stronger smooth winding asymptotic f-pi=O(r^N). It establishes a removable scalar charge singularity in the weak distributional equation, not all origin regularity.

Optional strengthening: P(-infty)=0. If its nonnegative limit were L>0, bounded a gives A<=C exp(-2x/3) using the u bound. Then u_x>=c exp(2x/3), hence u>=c' exp(2x/3); k u_x^2 sin u cos u is bounded below by a positive constant on the entire left tail, contradicting bounded P via its Euler equation. This is not used to assume a power-law exponent N.

## Exact total screening and Green measurement
Let Q=M exp(2x)a. With nonnegative Q, test -a_xx+Q=g with smooth compact cutoffs chi_L equal to 1 on [-L,L], between zero and one, supported on [-2L,2L], and ||chi_L'||_2=O(L^-1/2). Then int chi_L Q=int chi_L g-int a_x chi_L'. Fatou first proves Q in L1, then dominated convergence proves int Q=int g. Consequently a_xx in L1 on the whole axis and a_x tends to zero at both ends. This identity holds also for the stated variable mass controls. In radial coordinates it is equality of integrated scalar screening M(r)r a(r) and tangent source density r e (f_r^2+N^2 sin^2 f/r^2), with a common angular factor. No assumption about arithmetic frequencies.

For constant M, the homogeneous scalar solutions are I0(sqrt(M)r) and K0(sqrt(M)r); their Wronskian in x is -1 (standard modified Bessel ODE and Wronskian, or differentiate it and fix the coefficient by I0~1, K0~-log r at the origin). The Green representation with the bounded-left and decaying-right conditions is
a(x)=K0(sqrt(M)e^x) int_-infty^x I0(sqrt(M)e^s)g(s)ds
     +I0(sqrt(M)e^x) int_x^infty K0(sqrt(M)e^s)g(s)ds.
The integrals converge for finite x; the first term vanishes at -infty by the exponential source-tail bound, which also implies int_-infty^X |s|g(s)ds finite. Both terms vanish at +infty: split the first integral at fixed x0 and bound the rest by I0(r)K0(r) times ||g||_1; the second bounded by the same product times ||g||_1. I0 K0=O(1/r). The homogeneous difference vanishes by bounded-left and decaying-right conditions. Hence
a_c=int_R K0(sqrt(M)e^s)g(s)ds >0
because g is nonzero for nontrivial winding. This determines central scalar amplitude from the entire independently observable source profile, not from a fitted constant. For variable M this particular Bessel kernel does not apply.

## Independent dilation identity
For constant M define E4=1/2 int k sin^2 f f_x^2 and Em=1/2 int M exp(2x)a^2, with E2 the other two terms. Under dilation x->x-log S of both profiles, E(S)=E2+S^-2 E4+S^2 Em. A minimizer (or stationary under this global admissible variation) satisfies E4=Em. The second log-scale derivative is 8 E4>0 for nontrivial winding: strict restoring stiffness only in this one-dimensional dilation direction, not a spectral eigenfrequency or a full Hessian coercivity result. If M varies smoothly with bounded log derivative, differentiation under the integral is justified by a uniformly bounded mass ratio for shifts in a compact neighborhood. The corrected identity is E4=1/2 int (1+(log M)_x/2) M exp(2x)a^2. It applies to profiles stationary along dilation; existence for the varying-M controls not asserted here. This is a useful independent material discriminator: ordinary E4=Em fails under variable screening even though total screening survives.

Physical test: calibrate screening mass, stiffness and winding in fixed length units. Measure spatial tangent gradients and scalar a, compute the total scalar source versus screening integral and, for constant M, predict central a_c from the measured source using the Bessel kernel. Independently compare quartic and scalar mass energies or measure energy versus imposed small radius rescaling. Change calibrated mass spatially (power-law and smooth random controls): expect corrected virial, not the constant-M identity. Finite aperture, missing core data, spatial sensor response, nonradial departures and damping are practical limitations. No independently observed physical data.

## Executed numerical experiment
Local container Python/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pg136.py, exit 0 on final replay. 36 physical nonlinear BVP calculations (N=2,3,4, lambda=1; four M profiles; three cutoffs) plus 12 continuation calculations at noninteger N=3.25,3.5,3.75 used only for numerical initialization of N4. Initial direct N4 native BVP at L=4,R=32 exceeded mesh limit after 24 converged physical solves; repaired by continuation. Initial failure retained here. Final replay includes Bessel test, all programmed assertions passed. Boundary conditions impose a_x=0 at finite inner radius, approximate winding slope and a=0 at outer radius. They are NOT independent evidence for regularity or certified infinite-domain equilibria; theorem establishes core result separately. Fine cutoffs x=-8, R=128; each profile measured on 24001 points. Native and double M constant; power M=(1+r^2)^.125; seeded smooth random M=exp(c sin(log(1+r^2))+d sin(2log(1+r^2))), c=-.1490231916320268, d=-.1719102228414754. Fine results (E,a at inner radius, E4,Em), by N:
2 native 3.5675549619,.22434274245,.5189980622,.5189980608; double 3.8728971111,.05713009886,.3380994068,.3380994066; power 3.7131480569,.2116272402,.5322616609,.4804231034; random 3.5552289454,.2822785027,.5581055286,.5336213827.
3 native 5.3386321313,.07745190770,.7897840308,.7897840306; double 5.8035910145,.00769728927,.5181474984,.5181474984; power 5.6269501427,.06187395564,.7957303562,.7118403109; random 5.3311208169,.07868356680,.7360933788,.7805820627.
4 native 7.1126993481,.02194878945,1.0521368355,1.0521368355; double 7.7351099603,.00084862218,.6971666676,.6971666676; power 7.5643868601,.01267962585,1.0286970111,.9172891465; random 7.0741262256,.02538715501,1.0588214592,1.0501840348.
Fine maximum normalized integral equation residual 2.3521e-12 (includes boundary flux), corrected virial residual 4.0195e-9, outer scalar flux / total source 3.4417e-8. Fine constant-M Green relative central measurement discrepancies <=9.308e-7, versus coarse <=.001433. Max changes in E and a_inner from middle to fine 7.1975e-5 and 5.8035e-6; both cutoffs changed together, not certified error bounds. All sampled energies below 2N, not proof that BVPs are global minimizers. No independent replay, lab validation or current CI for this work. No spectrum or RH law inferred.

Executed final replay:
~~~python
import numpy as np
from scipy.integrate import solve_bvp, simpson
from scipy.special import expit,k0
rng=np.random.default_rng(136); c,d=rng.uniform(-.2,.2,2)
def mat(x,kind):
 z=np.logaddexp(0,2*x); dz=2*expit(2*x)
 if kind=='native':return np.ones_like(x),np.zeros_like(x)
 if kind=='double':return np.full_like(x,2.),np.zeros_like(x)
 if kind=='power':return np.exp(.125*z),.125*dz
 return np.exp(c*np.sin(z)+d*np.sin(2*z)),dz*(c*np.cos(z)+2*d*np.cos(2*z))
def solve(N,lam,kind,L,R,old=None):
 x=np.linspace(-L,np.log(R),1200)
 def fun(x,y):
  f,v,a,b=y;r2=np.exp(2*x);e=np.exp(np.clip(-2*a,-100,100));s=np.sin(f);cs=np.cos(f);k=lam*N*N/r2;A=e+k*s*s;M,_=mat(x,kind)
  return np.array([v,(e*N*N*s*cs+2*e*b*v+2*k*s*s*v-k*s*cs*v*v)/A,b,r2*M*a-e*(v*v+N*N*s*s)])
 def bc(l,r):return np.array([l[1]-N*(l[0]-np.pi),l[3],r[1]+N*r[0],r[2]])
 scale=lam**.25*(N/2)**.5;z=x-np.log(scale);f=2*np.arctan(np.exp(-N*z));v=-N*np.sin(f);a=.7*expit(-2*z);b=-1.4*expit(2*z)*expit(-2*z)
 y=np.array([f,v,a,b]) if old is None else old.sol(np.clip(x,old.x[0],old.x[-1]))
 if old is not None:
  lo=x<old.x[0];hi=x>old.x[-1];y[0,lo]=np.pi+(old.y[0,0]-np.pi)*np.exp(N*(x[lo]-old.x[0]));y[1,lo]=N*(y[0,lo]-np.pi);y[3,lo]=0
  y[0,hi]=old.y[0,-1]*np.exp(-N*(x[hi]-old.x[-1]));y[1,hi]=-N*y[0,hi];y[2:,hi]=0
 s=solve_bvp(fun,bc,x,y,tol=2e-9,max_nodes=40000);assert s.success,(N,lam,kind,L,R,s.message);return s
def measure(s,N,lam,kind):
 x=np.linspace(s.x[0],s.x[-1],24001);f,v,a,b=s.sol(x);r2=np.exp(2*x);M,dM=mat(x,kind);g=np.exp(-2*a)*(v*v+N*N*np.sin(f)**2);q=r2*M*a;mass=q*a/2;quart=lam*N*N*np.sin(f)**2*v*v/(2*r2)
 it=lambda z:simpson(z,x=x)
 Eg=it(g);Em=it(mass);E4=it(quart);Et=Eg/2+Em+E4+it(b*b)/2
 charge=abs(it(q-g)-(b[-1]-b[0]))/Eg
 virial=abs(E4-it((1+dM/2)*mass))/E4
 core=abs(it(k0(np.sqrt(M)*np.exp(x))*g)-a[0])/a[0] if kind in ("native","double") else 0.
 return np.array([Et,a[0],it(q)/Eg,charge,virial,abs(b[-1])/Eg, E4,Em, np.min(a),core])
print('random',c,d)
maxerr=np.zeros(3);diff=[]; cache={}
for N in (2,3,4):
 for kind in ('native','double','power','random'):
  prev=None; rows=[]
  if N==4:
   prev=cache[kind]
   for n in (3.25,3.5,3.75):prev=solve(n,1.,kind,4,32,prev)
  for L,R in [(4,32),(6,64),(8,128)]:
   prev=solve(N,1.,kind,L,R,prev);z=measure(prev,N,1.,kind);rows.append(z)
   if N==3 and L==4:cache[kind]=prev
   assert z[0]<2*N and z[1]>0 and z[-2]>-1e-10 and z[3]<2e-6
  rows=np.array(rows);print(N,kind,rows.tolist(),flush=True)
  maxerr=np.maximum(maxerr,rows[-1,3:6]);diff.append(abs(rows[-1,:2]-rows[-2,:2]));assert rows[-1,4]<1e-5 and abs(rows[-1,2]-1)<1e-5 and rows[-1,-1]<1e-5
print('summary',maxerr,np.max(diff,axis=0))
~~~

RESUME HERE: prove actual minimizer far-field tangent decay without imposing PG134's weak-trace envelope; then obtain matching trace/traction for the true core. Origin continuity/no point charge now established but C1 and full f asymptotics still open. Keep physical checks distinct from numerical BVP convergence. Manager independent audit requested for core monotone momentum and integrated screening; no user notification because the result does not discriminate an arithmetic physical law from generic screened texture dynamics. No changes to schedules, prior records or other lanes.
