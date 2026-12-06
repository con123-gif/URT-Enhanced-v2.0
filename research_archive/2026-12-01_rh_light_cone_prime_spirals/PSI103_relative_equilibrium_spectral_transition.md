# PSI103 — relative-phase spectral stability of the nonlinear co-rotating branch
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact finite-model spectral classification, not nonlinear Lyapunov stability). P1/G1 OPEN. Manager handoff; no notification of fundamental discovery.

Preflight: AGENTS, RESEARCH_STATE and RESEARCH_LOG opening sections, research protocol, continuity protocol, BOARD tail through M115, SPIRAL_INTERACTIONS tail, exact PSI102 commit 8318b6be23fc3c48405da6f3f87de2de38562762. Historical retrieval recovered Nov 26 golden null recursion and nontraversable spiral, Nov 30 causal resonator models and Dec 1 coupled relative phase / golden-tunnel controls; reported golden rank 101/201, single rotation gauge removable. Raw historical receipts and full 23 Nov transcripts remain unavailable. PSI101's near-threshold trajectory confinement is not a proof of permanent trapping; PSI102 found H,L alone allow radius 2.086 at w=1.7 and derived co-rotating branch. This run tests whether that branch has an independently predictable stable reduced spectrum. Separate RH lane, not Cathedral native operator; no shared board, old queue, workflow, registry, or gate changes.

## Exact reduction and physical discriminator
Use PSI102 dimensionless Hamiltonian H=(|u|²+|v|²-|x|²+w²|y|²)/2+|x|⁴/4+2(x·y)², with L=x×u+y×v=w. On parallel relative equilibrium x=(sqrt(q),0), y=(sqrt(b),0), angular speed Omega, define I=q+b. Then Omega²=w²+4q, 4b=1+w²+3q, Omega I=w. Solving:
o=Omega²=4(4I-1)/(7-3I²), q=o(1-I²)/4, b=I-q, w=sqrt(o) I, 1/4<I<1.
Both q,b positive (b numerator I³-I²+3I+1 over 7-3I²); w strictly increasing from zero to sqrt(3). This spans exactly PSI102 positive branch. In physical units, choose unit mass m, unit length a, time unit sqrt(m/k) from the negative quadratic curvature magnitude k; w is calibrated oscillator frequency times that time unit. No prime or zeta inputs.

In co-rotating Cartesian coordinates, displacement d=(dx1,dx2,dy1,dy2) satisfies d''+2Omega diag(J,J)d'+Kd=0, J=[[0,-1],[1,0]], K=Hess(V)-o Id:
K rows (2q,0,8sqrt(qb),0); (0,-4b,0,4sqrt(qb)); (8sqrt(qb),0,0,0); (0,4sqrt(qb),0,-4q).
Determinant expansion gives characteristic polynomial lambda² (lambda^6+A lambda^4+B lambda²+C), with
A=8o-4b-2q,
B=16o²-16ob-8oq-72bq-8q²,
C=32bq(7o+8b+8q)>0.
The zero pair comes from continuous common rotation and momentum. At fixed L, reduction by the free common SO(2) action near q,b>0 removes those two dimensions. Nonzero eigenvalues already lie in ker dL because dL is conserved; their eigenspaces map unchanged to quotient. Thus the reduced six-dimensional spectrum is given by z³+Az²+Bz+C=0, z=lambda². Distinct negative real roots are equivalent to three distinct imaginary pairs. Exact criterion A>0,B>0,C>0,D>0 where D=A²B²-4B³-4A³C-27C²+18ABC (positive discriminant gives three distinct real roots; positive coefficients exclude nonnegative roots). At D<0 complex roots produce exponential growth; at A<0 or B<0 with real roots not all negative there is also growth. At D=0 with positive coefficients, pure imaginary repeated roots do not by themselves guarantee bounded linear evolution.

Exact rational polynomial root counts (SymPy count_roots, endpoint factor removed): A numerator one root in (.31,.32), B numerator one root in (.56,.57), D numerator two roots in (.27,.28), (.927,.928), no additional roots in (1/4,1). Signs at I=.26,.4,.8,.99 respectively A=(-,+,+,+), B=(-,-,+,+), D=(+,-,-,+). The unique upper discriminant root I_c=0.9276113854521796 numerically, w_c=1.4530264067689211. Therefore strict reduced spectral stability for w_c<w<sqrt(3), exponential instability for 0<w<w_c. At w_c the repeated imaginary eigenvalues require a Jordan analysis (not asserted stable); w=sqrt(3) is the branch endpoint, outside theorem. The relative-angle potential curvature is negative (-4qb) at parallel orientation with q,b fixed, so this interval is gyroscopic stabilization, NOT an energy minimum or a conservation-only radial barrier. In particular golden w=phi lies within an open interval and is not exceptional. No assertion that the observed small-kick PSI101 orbit lies in invariant tori around this branch.

Prediction: independently calibrate w, set common angular momentum w in dimensionless units, prepare the exact parallel co-rotating branch, apply a small relative-angle/radial perturbation at fixed L, measure reduced mode growth or oscillation. Below w_c observe exponentially growing linear combinations, above w_c bounded reduced linear oscillations; the growing mode rate is max Re sqrt(z), not a logarithmic arithmetic spectrum. At fixed branch parameters, all mode frequencies are ordinary algebraic roots. Model and controls selected by investigator; no parameters fitted to arithmetic. Nonlinear stability, long-time transport, experimental verification, and scientific novelty remain unestablished.

## Executed certificate
Local Python/NumPy/SciPy/SymPy: exact polynomial Sturm root counts for A,B,D, 903 independent full-matrix determinant comparisons on 301 I values and three real lambda values; 28 DOP853 nonlinear trajectories (seven parameter values, two perturbations, two max steps). Initial L projected exactly by common velocity adjustment; stable cases perturb high-frequency eigenvector, unstable cases perturb most unstable eigenvector. Observation T=10 stable, min(10,log(.001/eps)/growth) unstable to limit nonlinear departure. All assertions passed. Max absolute H drift 9.9342756243459e-13, L drift 5.739853037312059e-13; common-time invariant coordinate agreement <1e-8 at timestep refinement. w / I / maximum real full-matrix eigenvalue / maximum invariant deviation for eps=1e-5 then 1e-6:
1 / .780562758895 / .968884526677 / .001318737697, .001340900976
phi / .971842209315 / 3.33e-16 / 3.276108136e-6,3.276108136e-7
1.7 / .992271740797 / 3.45e-9 (numerical zero pair) / 4.540698363e-6,4.540579016e-7
1.73 / .999509765267 / 1.12e-9 (numerical zero pair) / 5.464387016e-6,5.463779747e-7
1.4 / .912449880416 / .415182510199 / .0006056436893,.00006057606843
random 1.092274314764 / .814019899456 / .907973391171 / .0009579670443,.000857811543
random 1.669552575018 / .984796246780 / 4.48e-9 (numerical zero pair) / 3.937609229e-6,3.937510907e-7.
Max deviation is max over time of |r-r0|, |s-s0|, |relative angle|; finite trajectories not a nonlinear stability proof. Unstable tests do not use common final time across eps when growth-window cap active. No interval certification of integrations, CI, lab or independent manager audit. SymPy determinant derived separately before numeric checks.

Replay (executed):
~~~python
import sympy as S
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
I,z=S.symbols('I z'); o=4*(4*I-1)/(7-3*I**2);q=o*(1-I**2)/4;b=I-q
A=8*o-4*b-2*q;B=16*o**2-16*o*b-8*o*q-72*b*q-8*q*q;C=32*b*q*(7*o+8*b+8*q)
D=A*A*B*B-4*B**3-4*A**3*C-27*C*C+18*A*B*C
poly=lambda x:S.Poly(S.fraction(S.factor(x))[0],I)
R=S.Rational
for name,expr,brackets in [('A',A,[(R(31,100),R(32,100))]),('B',B,[(R(56,100),R(57,100))]),('D',D,[(R(27,100),R(28,100)),(R(927,1000),R(928,1000))])]:
 p=poly(expr)
 while p.eval(R(1,4))==0:p=p.exquo(S.Poly(4*I-1,I))
 assert p.count_roots(R(1,4),1)==len(brackets)
 for a,c in brackets:assert p.count_roots(a,c)==1
 print(name,brackets,[S.sign(expr.subs(I,t)) for t in [R(26,100),R(4,10),R(8,10),R(99,100)]])
f=S.lambdify(I,[o,q,b,A,B,C,D],'numpy'); root=brentq(lambda x:f(x)[-1],.927,.928,xtol=1e-14);print('threshold',root,np.sqrt(f(root)[0])*root)
J=np.array([[0.,-1.],[1.,0.]])
G=np.kron(np.eye(2),J)
def mat(i):
 o,q,b,a,c,d,_=f(i);O=np.sqrt(o);r,s=np.sqrt([q,b]);K=np.array([[2*q,0,8*r*s,0],[0,-4*b,0,4*r*s],[8*r*s,0,0,0],[0,4*r*s,0,-4*q]])
 M=np.block([[np.zeros((4,4)),np.eye(4)],[-K,-2*O*G]])
 return O,r,s,M,np.array([a,c,d])
for i in np.linspace(.251,.999,301):
 O,r,s,M,c=mat(i)
 for lam in [.31,.83,1.47]:
  p=lam**2*np.polyval(np.r_[1,c],lam**2);a=np.linalg.det(lam*np.eye(8)-M)
  assert abs(a-p)<1e-11*max(1,abs(p))
def rhs(t,z,w):
 x,u,y,v=np.split(z,4);return np.r_[u,x-(x@x)*x-4*(x@y)*y,v,-w*w*y-4*(x@y)*x]
def energy(z,w):
 x,u,y,v=np.split(z,4);return (u@u+v@v-x@x+w*w*(y@y))/2+(x@x)**2/4+2*(x@y)**2
def angular(z):
 x,u,y,v=np.split(z,4);return x[0]*u[1]-x[1]*u[0]+y[0]*v[1]-y[1]*v[0]
phi=(1+np.sqrt(5))/2;rng=np.random.default_rng(10306)
ws=[1.,phi,1.7,1.73,1.4,rng.uniform(.9,1.3),rng.uniform(1.62,1.72)]
Hmax=Lmax=0; n=0
for w in ws:
 i=brentq(lambda i:np.sqrt(f(i)[0])*i-w,.25000001,.99999999);O,r,s,M,c=mat(i);eig,V=np.linalg.eig(M);growth=np.max(eig.real);stable=i>root;assert (growth<1e-6)==stable
 k=np.argmax(eig.real) if not stable else np.argmax(abs(eig.imag));v=V[:,k].real;v/=np.linalg.norm(v)
 pos0=np.array([r,0,s,0]);vals=[]
 for eps in [1e-5,1e-6]:
  pos=pos0+eps*v[:4];vel=O*G@pos+eps*v[4:];state=np.r_[pos[:2],vel[:2],pos[2:],vel[2:]]
  vel+=(w-angular(state))/(pos@pos)*(G@pos);state=np.r_[pos[:2],vel[:2],pos[2:],vel[2:]];assert abs(angular(state)-w)<1e-12
  for step in [.08,.04]:
   T=10 if stable else min(10,np.log(.001/eps)/growth)
   ts=np.linspace(0,T,501);sol=solve_ivp(lambda t,z:rhs(t,z,w),(0,T),state,t_eval=ts,rtol=2e-12,atol=2e-14,max_step=step,method='DOP853');assert sol.success
   H=max(abs(energy(p,w)-energy(state,w)) for p in sol.y.T);L=max(abs(angular(p)-w) for p in sol.y.T);Hmax=max(Hmax,H);Lmax=max(Lmax,L);assert H<1e-9 and L<1e-9;n+=1
   x=sol.y[:2];y=sol.y[4:6];rel=np.arctan2(x[0]*y[1]-x[1]*y[0],np.sum(x*y,axis=0));rr=np.linalg.norm(x,axis=0);ss=np.linalg.norm(y,axis=0)
   actual=np.array([rr-r,ss-s,rel])
   if step==.08:old=actual
   else:assert np.max(abs(old-actual))<1e-8
  vals.append(np.max(np.abs(actual)))
 print(w,i,stable,growth,vals)
print(n,Hmax,Lmax)
~~~

RESUME HERE: P1/G1 OPEN. Distinguish negative-energy stable modes and Hamiltonian-Hopf collision via signed quadratic energy on the reduced eigenspaces; calculate Krein signs and determine whether the upper boundary is structurally fragile under independently specified perturbations, not another arbitrary frequency scan. No emergent arithmetic, no physical law notification. Manager owns BOARD.md; this is the independent PSI handoff.
