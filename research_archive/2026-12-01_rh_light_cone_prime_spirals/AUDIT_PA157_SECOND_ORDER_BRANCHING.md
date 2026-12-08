# PA157 — a silent first-order scattering channel still branches at second order (2026-12-08)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic perturbation theorem and executed finite-section certificate. P1/G1 OPEN. Manager handoff. Sources: BOARD 07e68e68b30c315020d4c9435e3f3cf3ce383f9d (M158), AGENTS.md, CONTINUITY_PROTOCOL 61459cfd, RESEARCH_PROTOCOL ca67d897, AUDIT e667c91f, MANUSCRIPT 0c49851f, PA156 commit 6e6fc16ce20bad279184c6ab8afdcd135466bbf3. Read current conversation corrections and these records; main board searched for Melnikov (one occurrence, M158). Full historical transcripts, other specialist auxiliary notes, unrelated Cathedral queue and CI not retrieved. Preserve all other files. No claim of literature novelty.

## Independent M158 audit: ACCEPT with exact symmetry strengthening

Hamiltonian H=p²/2+J²/2-w(q)+epsilon F(q) cos(theta), w=1-cos q, F=a w+b w². The stated periodic saddle q=p=0,J=Omega is exact. Its Floquet multipliers at epsilon=0 are exp(±2pi/Omega). On fixed energy Omega²/2, positive p is locally uniquely determined at q=pi, and smooth stable/unstable graphs persist. Along the increasing separatrix q=4 atan(exp x), w=2 sech² x. Integrating Jdot=epsilon F sin theta from each tail with the same section theta gives the positive sign for J_u-J_s. Fourier transforms of w and w² give C=2pi Omega/sinh(pi Omega/2) [a+b(Omega²+4)/3]. Nonnegative nonzero a,b ensure simple zeros; no such sign restriction follows from conservation. Exponential tail domination permits differentiation; the local invariant manifolds are smooth in epsilon and section phase. At epsilon=0, theta advances at constant Omega, and for sufficiently small epsilon the compact connecting segment has J>0. Transverse section intersections therefore imply transverse homoclinics of an iterate of a local return map, not typical chaos or any prescribed temporal spectrum.

The system is reversible under R:(q,p,theta,J)->(2pi-q,p,-theta,J), with time reversed. Thus on the chosen section J_s(theta)=J_u(-theta) exactly. The splitting D(epsilon,theta) is odd and 2pi-periodic in theta, vanishing at theta=0,pi exactly. Also D(-epsilon,theta)=D(epsilon,theta+pi). At theta=pi/2 this implies odd dependence on epsilon. These are not assumptions of random phases. M158 author numerical runs not rerun; independent implementations below test its formula and new signed-coupling case.

## New physical result: second-order homoclinic splitting at the exact first-order null

Choose an independently specified signed shape F=w²-2w=-4 sech² x tanh² x, and Omega=sqrt(2) (the predicted null of C for this shape). This is a material/rotor preparation, not a fitted arithmetic constant. The coupling is conservative and bounded, with fixed support as in M158. F does not vanish identically, but C=0 for every section phase. The actual splitting is
D(epsilon,theta)=epsilon² C2 sin(2theta)+O(epsilon³) in C¹(theta),
C2=(106/45) [2pi k/sinh(pi k/2)], k=2sqrt(2), C2=0.9848923213117754.
In particular there are four simple zeros near 0,pi/2,pi,3pi/2 for sufficiently small nonzero epsilon. First-order silence is NOT absence of transverse homoclinic branching. The zeros 0,pi are exact; the other two may shift. This is a conditional mechanical result, not a physical universal law, not evidence for RH or prime emergence.

Derivation: use x=log tan(q/4) as a monotone section coordinate, w=2 sech² x, dq/dx=sqrt(2w); energy gives p²=2w-2Omega d-d²-2epsilon F cos theta, d=J-Omega. Thus
theta'=(Omega+d) sqrt(2w/p²), d'=epsilon F sin(theta) sqrt(2w/p²).
At fixed section phase theta0, expand d=epsilon A+epsilon² A2+..., theta=Omega x+theta0+epsilon theta1+..., theta1(0)=0. Write c=cos(Omega x+theta0), s=sin(...), v=w'. Since w''=4w-3w² and Omega²=2, F=-(w''+Omega² w)/3. The convergent first-order integrals from -infinity are
A=(Omega w c-v s)/3, B=integral F c dx=-(v c+Omega w s)/3.
Put Q=(Omega A+F c)/(2w). Then theta1'=A+Omega Q and A2'=F(theta1 c+Q s). Integration by parts, using B'=F c, theta1(0)=0, B(-infinity)=0 and at most linear growth of theta1, gives A2(0)=integral_{-infinity}^0 [-B(A+Omega Q)+F Q s] dx. Validity: in a tail neighborhood the unstable graph has p proportional to q with positive coefficient bounded away from zero, d=O(epsilon q²), from smooth hyperbolicity and the vanishing quadratic torque; derivatives of the phase at epsilon=0 grow at most polynomially in |x|. Derivatives of the integrands are bounded by a polynomial times exp(2x), justifying differentiation and integration by parts. Compact segment smoothness and the smooth section graphs yield the C¹ Taylor remainder. Stable graph obtained by reversibility, no choice of inconsistent section phases.

Expand the local integrand using v²=4w²-2w³. It is P cos(2psi)+(R/2) sin(2psi), psi=Omega x+theta0,
P=Omega v(5w/18-2/9), R=13w³/18-4w²/3+4w/9.
Subtract the value at -theta0. P is odd, R even on the full real line. The coefficient of sin(2theta0) becomes integral_R [-P sin(kx)+(R/2) cos(kx)] dx. Since P=Omega (5w²/36-2w/9)', integration by parts gives the Fourier cosine transform of 13w³/36-w²/9-2w/3. At k²=8 the transforms of w²,w³ are respectively 4 and 48/5 times the transform of w, by differentiating powers of sech; hence the coefficient is (106/45) times the transform of w. Nonzero. This establishes transversality at second order by the implicit function theorem applied to D/epsilon². At theta=pi/2 the exact odd-epsilon symmetry further forces O(epsilon³), not zero to every order. The first-order half-excursion change A(0)=(2Omega/3)cos(theta0) is nonzero at theta0=pi/4 (2/3), despite zero first-order full splitting. A detector that sees only the first Fourier harmonic at first order misses a real branch-generating interaction.

## Physical test and controls

Torsion pendulum and finite-inertia rotor with independently calibrated angle-dependent coupling F, equal inertias I and bare energy scale V0. Restore physical time sqrt(I/V0), J in sqrt(I V0), rotor angular frequency Omega sqrt(V0/I). Match total energy and section phase, prepare two opposite asymptotic branches, measure signed rotor momentum difference. At the predicted null, halving coupling reduces the leading second-harmonic difference by four, and at pi/2 by at least eight asymptotically (nonzero cubic coefficient not analytically derived). Off-null rotor rates 1 and 2 have opposite first-order signs. Ordinary linear-in-w, uncoupled and random signed power-shape controls discriminate. A single pulse spectrum or first-order cancellation does not measure transverse branching. Exact material preparation is required; small detuning restores a first-order term. No claims about typical return statistics, selected arithmetic lines, RH, lab or independent CI.

Executed locally in Python/SciPy: /tmp/pa157.py and /tmp/pa157_full.py. 714 successful energy-reduced section integrations including shooting trials; additional 314 successful full physical-time Hamilton integrations including both independently propagated branches, different integrators DOP853/RK45; 8 independent first-order cosine quadratures, second-order Fourier and 3 phase-sensitive variational quadratures. All assertions passed. Reduced energy is imposed algebraically, so only full trajectory energy error is an independent conservation check: max 3.704370143964297e-12 absolute dimensionless. At theta=pi/4 epsilon=.01,.005,.0025,.00125, measured D/epsilon²=.9879760514,.9864452666,.9856715436,.9852826171; expected .9848923213. Ratios upon halving 4.00620728,4.00313988,4.00157894. At pi/2 D/epsilon³=.158279568,.158252662,.158245818,.158243662 (empirical coefficient only), ratios 8.00136017,8.00034595,8.00010904. Refined reduced cutoff/solver changes at epsilon=.0025 <=3.10e-15; physical-time results at same epsilon D=6.1604472874e-6 (pi/4), 2.4727315751e-9 (pi/2). At Omega=1,2 first-order coefficients -.91009260044,+.72541081329; linear-in-w control at sqrt2 1.95030948068; uncoupled zero. Half excursion at pi/4 measured slope .6667159150 versus 2/3. Full physical-time runs use finite near-saddle launches, not exact invariant manifold; root shooting imposes phase and energy. One random seed, selected shape, finite coupling range, no lab/CI. Reduced and full implementations share Hamiltonian, but integrate different variables. No long-time trajectory or measured arithmetic statistic.

Replay first script (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
rng=np.random.default_rng(157)
count=0
def section(om,a,b,e,th,L=15,method='DOP853'):
 def shoot(phase):
  global count
  def f(x,z):
   w=2/np.cosh(x)**2; F=w*(a+b*w); angle,d=z
   rad=2*w-2*om*d-d*d-2*e*F*np.cos(angle)
   assert rad>0
   factor=np.sqrt(2*w/rad)
   return [factor*(om+d),factor*e*F*np.sin(angle)]
  sol=solve_ivp(f,[-L,0],[phase,0.],method=method,rtol=3e-12,atol=[1e-12,1e-15],max_step=.18)
  assert sol.success
  ang,d=sol.y[:,-1];count+=1
  return ang-th,d
 guess=th-om*L
 phase=brentq(lambda v:shoot(v)[0],guess-.7,guess+.7,xtol=2e-13)
 return shoot(phase)[1]
def split(om,a,b,e,th,L=15,method='DOP853'):
 return section(om,a,b,e,th,L,method)-section(om,a,b,e,-th,L,method)
def coeff(om,a,b):return 2*np.pi*om/np.sinh(np.pi*om/2)*(a+b*(om*om+4)/3)
models=[(np.sqrt(2),-2.,1.),(1.,-2.,1.),(2.,-2.,1.),(np.sqrt(2),1.,0.),(np.sqrt(2),0.,0.)]+[(rng.uniform(.7,2),*rng.uniform(-1,1,2)) for _ in range(3)]
for om,a,b in models:
 c=coeff(om,a,b);cq=quad(lambda x:(2*a/np.cosh(x)**2+4*b/np.cosh(x)**4)*np.cos(om*x),-25,25,epsabs=1e-12)[0];assert abs(c-cq)<1e-11
 for th in [np.pi/4,np.pi/2,rng.uniform(.2,2.9)]:
  e=1e-4;d=split(om,a,b,e,th);assert abs(d/e-c*np.sin(th))<.003
 print('control',om,a,b,'C',c,'measured slope',split(om,a,b,1e-4,np.pi/2)/1e-4)
om=np.sqrt(2);a=-2.;b=1.
for th in [np.pi/4,np.pi/2]:
 vals=[]
 for e in [.01,.005,.0025,.00125]:
  d=split(om,a,b,e,th); neg=split(om,a,b,-e,th);vals.append(d)
  print('cancel',th,e,d,neg,'scaled',d/e**(2 if th<1 else 3))
  if th>1:assert abs(d+neg)<2e-13
 ratios=np.array(vals[:-1])/vals[1:];print('ratios',ratios)
 assert np.max(abs(ratios[-2:]-(4 if th<1 else 8)))<.15
 e=.0025;ref=split(om,a,b,e,th,17,'RK45');print('refined',ref,'difference',ref-vals[2]);assert abs(ref-vals[2])<2e-12
for th in [np.pi/4,np.pi/2]:
 expected=quad(lambda x:(-4/np.cosh(x)**2+4/np.cosh(x)**4)*np.sin(om*x+th),-25,0,epsabs=1e-12)[0]
 measured=section(om,a,b,1e-4,th)/1e-4
 print('half',th,expected,measured);assert abs(expected-measured)<.001
print('integrations',count)
~~~

Replay second script (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
maxH=0; count=0
om=np.sqrt(2); a=-2.; b=1.; L=14.; q0=4*np.arctan(np.exp(-L))
def sect(e,theta,side,method):
 def shoot(phase):
  global count,maxH
  qstart=q0 if side==1 else 2*np.pi-q0
  w=2*np.sin(qstart/2)**2; F=w*(a+b*w); p0=np.sqrt(2*w-2*e*F*np.cos(phase))
  def f(t,z):
   q,p,th,J=z; w=2*np.sin(q/2)**2
   return [p,np.sin(q)*(1-e*(a+2*b*w)*np.cos(th)),J,e*w*(a+b*w)*np.sin(th)]
  def hit(t,z):return z[0]-np.pi
  hit.terminal=True
  sol=solve_ivp(f,[0,side*40],[qstart,p0,phase,om],events=hit,method=method,rtol=2e-12,atol=2e-14,max_step=.1)
  assert sol.success and len(sol.t_events[0])==1
  q,p,th,J=sol.y;w=2*np.sin(q/2)**2;H=p*p/2+J*J/2-w+e*w*(a+b*w)*np.cos(th);maxH=max(maxH,max(abs(H-om*om/2)));count+=1
  return th[-1]-theta,J[-1]-om
 guess=theta-side*om*L;phase=brentq(lambda th:shoot(th)[0],guess-.7,guess+.7,xtol=1e-12)
 return shoot(phase)[1]
k=2*om;C=106/45*2*np.pi*k/np.sinh(np.pi*k/2)
print('analytic second harmonic',C)
for e in [.01,.005,.0025]:
 for theta in [np.pi/4,-np.pi/4,np.pi/2,0.,np.pi]:
  d=sect(e,theta,1,'DOP853')-sect(e,theta,-1,'RK45');scaled=d/e**2
  print(e,theta,d,scaled,C*np.sin(2*theta));assert abs(scaled-C*np.sin(2*theta))<.006
print('physical-time integrations',count,'max energy drift',maxH);assert maxH<1e-9
c2=quad(lambda x:(13*(2/np.cosh(x)**2)**3/36-(2/np.cosh(x)**2)**2/9-2*(2/np.cosh(x)**2)/3)*np.cos(k*x),-25,25,epsabs=1e-12)[0];assert abs(c2-C)<1e-11
for th in [np.pi/4,.3,1.2]:
 def g(x,theta):
  w=2/np.cosh(x)**2;v=-2*w*np.tanh(x);c=np.cos(om*x+theta);s=np.sin(om*x+theta);F=w*(w-2);A=(om*w*c-v*s)/3;B=-(v*c+om*w*s)/3;Q=(om*A+F*c)/(2*w);return -B*(A+om*Q)+F*Q*s
 v=quad(lambda x:g(x,th)-g(x,-th),-25,0,epsabs=1e-12)[0];assert abs(v-C*np.sin(2*th))<1e-11;print('variational',th,v)
~~~

RESUME HERE / manager handoff: M158 accepted at scoped strength. A material-calibrated first-order scattering null still supports four transverse homoclinic section intersections through a second harmonic, analytically and independently numerically. Do not infer no branch dynamics from a first-order spectral null; measure phase-resolved second harmonic and control detuning. For actual physical temporal spectrum, manager owns return-time statistics; audit next measure/coding identification (a symbolic itinerary is not a temporal frequency) or independent flux calculation, not another splitting sweep. No arithmetic spectrum or fundamental discovery, no notification. No changes to board, old research, gates, workflows or schedules.
