# PA40 — 2026-12-03 — nonlinear invariant of the bounded optical piston, and its event-order failure

Internal manager handoff. Preflight: AGENTS 8db0201d, continuity 61459cfd, state 9ae17501, log f75c47f2, protocol ca67d897, BOARD P-M40 d1ba6f1528297c051a4b46eb5f1c80f15999f61c; CERTIFICATION C46 ccd89b7a2d0237dd1a51ced204990b6f899fc37a; PA39 c9f579c2; OBLIGATIONS 4e1b8801; MANUSCRIPT 2775953f. C46's all-time bound and continuity argument already accepted by manager and is distinct. M35–39 previously audited PA35–39. P-M34/PA34 one-sided recoils and PCE10 freely moving two mirrors distinct. Searched BOARD, CERTIFICATION, OBLIGATIONS, MANUSCRIPT, CONE_ENERGY, SCATTERING, SPIRAL_INTERACTIONS and PA34 for QRT/McMillan/biquadratic/piston invariants; no matching prior invariant retrieved. Full auxiliary archive/transcripts not exhaustively recovered. No literature-priority claim. CI summary 62fe9740 fetched (unrelated archive failures, no regression reported); no independent CI for this new note. No old gates, queues, schedules or protected files changed.

## Independent audit M40
ACCEPT exact local alternating event map, Jacobian, secular tangent interpretation. In units L, L/c, Mc², moving-mirror energy gamma(A)=(A+1/A)/2 and velocity (A²-1)/(A²+1). Left impact changes forward light-cone component A to B=A+2l, with backward conservation giving outgoing l'=l/(AB). Right impact C=(1/B+2r)^(-1), outgoing r'=rBC. Fixed supports exchange momentum but no energy. Unfold left coordinate u=-position after left collision, right coordinate y=2-position after right collision. Next collision times are smallest positive of (position-u)/(1-v) and (y-position)/(1+v). Substituting the strictly alternating branch reproduces M40's two flight times, position and right phase; the periodic orbit is interior for each 0<a<1. Direct symbolic differentiation at fixed U exactly reproduced all 16 entries of M40 J; residual entry and R²=0 also checked exactly. The two diagonal 2x2 blocks have det 1 and trace T=a^4+2a²-1 in (-1,2); nonzero residual implies defective conjugate eigenvalues. Unit modulus does not mean bounded tangent response. No nonlinear Lyapunov instability follows solely from this result. The new check below specifically separates internal energy stability from geometric event-order stability.

## New exact nonlinear energy invariant
At pre-left collision define x=1/A, y=A+2l (here y is an ENERGY coordinate, not M40's unfolded right ray). Then x>0,y>0, xy>1, x+y<2U; recover A=1/x, l=(y-1/x)/2, r=(2U-x-y)/2. After a left then right collision, at the next pre-left section,
  x' = 2U-y-x+1/y,
  y' = 2U-x'-y+1/x'.
This is a symmetric rational (QRT-type) recurrence: alternating scalar coordinates obey w_(n+1)+w_(n-1)=2U-w_n+1/w_n. It has a conserved cubic
  I(x,y)=xy(x+y-2U)-x-y.
For fixed y the quadratic in x has roots x and x'=2U-y+1/y-x at each fixed I, hence I(x',y)=I(x,y); symmetry gives I(x',y')=I(x',y). No numerical conjecture, no zeta/prime input. Physically this is an additional invariant of alternating internal impulse dynamics, not a newly conserved global quantity of the full event system.

Write c=1/a>1, 2U=3c-1/c at M40's symmetric preparation. Put s=x+y, d=x-y, Delta=I-I(c,c). Direct factorization:
  4 Delta=(s-2c)^2(s+c+1/c)+(2U-s)d².
Thus Delta>=0 throughout the physical domain, with equality only at the symmetric state. Exact uniform nonlinear bounds at every physically admissible alternating return:
  |s-2c| <= B=2 sqrt(Delta/(c+1/c));
  if B<c-1/c, |d| <= 2 sqrt(Delta/(c-1/c-B)).
In particular internal energy coordinates stay O(sqrt(Delta)) close to equilibrium, all the way until a switch of collision order. This is stronger than the bounded powers of the isolated linear energy block; no small perturbation expansion in the inequalities. It does NOT imply all-time alternating motion or stability of positions. Recover physical packet energies and rapidity by the smooth inverse above near c. No universal logarithmic energy quantization, and continuous energy control remains possible.

Same-side control: if two successive moving-mirror events are left (no intervening right), the pre-left energy coordinates instead transform (x,y)->(1/y,y+x-1/y). Exact invariant increment:
  I_new-I_old=(y²-1)(xy-1)(2U-x-y)/y².
This is nonzero generically even though total energy and each local collision conservation law still hold. For y>1 it is strictly positive. Branch switching is therefore a physical mechanism which destroys the extra invariant; it is not equivalent to dissipation or a violation of total energy conservation. Do not extrapolate the alternating recurrence beyond its branch. The new result distinguishes nonlinear energy stability within the branch from secular geometry and loss of branch validity. It supplies a falsifiable simultaneous energy/position readout, not an arithmetic law.

## Executed tests
Local Python SymPy exact identities, NumPy double-precision independent earliest-event integration. Five prepared rapidity parameters .35,.55,.75,.90,.97, four power-law-spaced perturbation magnitudes 1e-5 through 1e-2, one pure energy redistribution and two independently seeded random directions at each magnitude: 60 trajectories, 20,817 admissible left returns (up to 500 per trajectory), 25 actually encountered a nonalternating next collision (first switch impact index 5 through 970, zero-based). Remaining 35 right-censored by the finite horizon, not asserted permanently alternating. Max absolute invariant/gap discrepancy 1.42108547e-14, relative total energy drift 1.99840144e-15, no bound violation. Five physically realized repeated-left controls at initial mirror x=.04, unfolded right coordinate 1.9, symmetric energies, all strictly positive event times and left before right. Observed invariant increments 15.7593115889, 2.03959795267, .198495370370, .00940877914952, .000226176375329; exact predicted increments agree within 1e-12. All assertions passed. No actual apparatus, interval arithmetic, full electromagnetic wave model or generic power-law *dynamics* control in this rigid optical impact problem; power-law spaced preparation amplitudes and random preparations are not independent constitutive laws. Control here is actual nonalternating branch of same conservative physical system. Investigator selected preparations and tolerances, not arithmetic fitting. No autonomous arithmetic generation, new fundamental law or decisive broad falsification.

Physical experiment: independently measure pulse energies and mirror velocity immediately before each left collision; compute I and Delta in calibrated dimensionless units and check bounds while alternation holds. Simultaneously record collision positions and event ordering. Trigger repeated-left branch with phase displacement at fixed total energy; measure jump predicted above. Photon packet finite width, reflectivity, huge relativistic energies, mechanical compliance and collision-order ambiguity limit real apparatus. No detector backreaction model beyond ideal nondestructive readout.

Reproduction (executed, first script /tmp/pa40.py):
~~~python
import sympy as sp
import numpy as np
x,y,U,c,s,d=sp.symbols('x y U c s d', positive=True)
I=lambda x,y:x*y*(x+y-2*U)-x-y
xp=2*U-y-x+1/y;yp=2*U-xp-y+1/xp
assert sp.factor(I(xp,y)-I(x,y))==0
assert sp.factor(I(xp,yp)-I(x,y))==0
expr=I((s+d)/2,(s-d)/2)-I(c,c)
pred=((s-2*c)**2*(s+c+1/c)+(2*U-s)*d*d)/4
assert sp.factor((expr-pred).subs(U,(3*c-1/c)/2))==0
rep=sp.factor(I(1/y,y+x-1/y)-I(x,y))
assert sp.factor(rep-(y*y-1)*(x*y-1)*(2*U-x-y)/y**2)==0
print('symbolic identities passed',rep)
rng=np.random.default_rng(401203)
def gam(a):return (a+1/a)/2
def vel(a):return (a*a-1)/(a*a+1)
def inv(a,l,U):return I0(1/a,a+2*l,U)
def I0(x,y,U):return x*y*(x+y-2*U)-x-y
def eventrun(a,z,cap=500):
 e=(1/a-a)/2;U=gam(a)+2*e;beta=-vel(a);pos=1/(2+beta)+z[0];y=1+z[1];A=a+z[2];l=e+z[3];r=U-gam(A)-l;u=pos
 assert 0<pos<1 and l>0 and r>0
 c=1/a;Istar=I0(c,c,U);start=inv(A,l,U);delta=start-Istar
 err=ed=bounderr=0.;count=0;first=None
 for j in range(2*cap):
  if j==0:side=0;t=0
  else:
   v=vel(A);tl=(pos-u)/(1-v);tr=(y-pos)/(1+v);side=int(tr<tl);t=min(tl,tr);assert t>0
   pos+=v*t;u+=t;y-=t
  assert 0<pos<1 and l>0 and r>0
  if side!=j%2:
   first=j;break
  if side==0:
   X=1/A;Y=A+2*l;S=X+Y;D=X-Y
   gap=((S-2*c)**2*(S+c+1/c)+(2*U-S)*D*D)/4
   err=max(err,abs(inv(A,l,U)-start),abs(gap-delta));b=2*np.sqrt(max(delta,0)/(c+1/c));bounderr=max(bounderr,abs(S-2*c)-b)
   if c-1/c>b: bounderr=max(bounderr,abs(D)-2*np.sqrt(max(delta,0)/(c-1/c-b)))
   count+=1
   B=A+2*l;l=l/(A*B);A=B;u=-pos
  else:
   B=1/(1/A+2*r);r=r*A*B;A=B;y=2-pos
  ed=max(ed,abs((gam(A)+l+r)/U-1))
 assert err<1e-10 and ed<1e-11 and bounderr<1e-9
 return count,first,err,ed,bounderr
rows=[]
for a in [.35,.55,.75,.9,.97]:
 for h in [1e-5,1e-4,1e-3,1e-2]:
  for k in range(3):
   v=np.array([0.,0.,0.,1.]) if k==0 else rng.normal(size=4);v/=np.linalg.norm(v)
   rows.append(eventrun(a,h*v))
print('runs',len(rows),'returns',sum(r[0] for r in rows),'branch breaks',sum(r[1]!=None for r in rows),'max invariant gap/conservation/bound',np.max([r[2:] for r in rows],axis=0))
print('first switch range',min(r[1] for r in rows if r[1]!=None),max(r[1] for r in rows if r[1]!=None))
for a in [.35,.55,.75,.9,.97]:
 e=(1/a-a)/2;U=gam(a)+2*e;A=a; l=e;r=e;pos=.04; u=pos;y=1.9
 X=1/A;Y=A+2*l;before=inv(A,l,U);B=A+2*l;lp=l/(A*B);u=-pos
 tl=(pos-u)/(1-vel(B));tr=(y-pos)/(1+vel(B));assert tl<tr
 change=inv(B,lp,U)-before;pred=(Y*Y-1)*(X*Y-1)*(2*U-X-Y)/Y**2
 assert abs(change-pred)<1e-12 and change>0
 print('same-side',a,change,tl,tr)
~~~
Second script /tmp/pa40jac.py (executed):
~~~python
import sympy as S
x,y,A,l,a,U=S.symbols('x y A l a U',positive=True)
V=lambda A:(A*A-1)/(A*A+1)
G=lambda A:(A+1/A)/2
B=A+2*l;v=V(B);t=(y-x)/(1+v);X=x+v*t
C=1/(1/B+2*(U-G(A)-l));w=V(C);d=(X+x-t)/(1-w);Z=X+w*d
F=S.Matrix([Z,2-X-d,C,l/(A*B)]);q=a*a;T=q*q+2*q-1;D=q+3;e=(1/a-a)/2
zstar={x:1/(2-V(a)),y:1,A:a,l:e,U:G(a)+2*e}
J=S.Matrix([[T/2,(1-q*q)/2,2*a*(1+q)*(2*q-1)/D,4*a**3*(2*q+1)/D],[-(1+q)*D/2,T/2,-2*a*(2*q*q+3*q-1)/D,-4*a**3*(2*q+3)/D],[0,0,q*q+q-1,2*q*(1+q)],[0,0,(q-1)*(q+1)/(2*q),q]])
assert all(S.factor(v)==0 for v in F.jacobian([x,y,A,l]).subs(zstar,simultaneous=True)-J)
R=J*J-T*J+S.eye(4)
assert S.factor(R[0,2]-4*a**3*(a-1)*(a+1)*(a*a+1)*(a*a+2)/D)==0
assert all(S.factor(v)==0 for v in R*R)
print('M40 exact Jacobian and residual checked')
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped branch invariant and bounds; global nonlinear piston stability OPEN and not a research priority. P1/G1 OPEN. Independent manager audit requested for PA40 invariant, not another piston sweep. RESUME HERE: follow manager's next distinct finite-propagation interacting geometry; audit whether any multiplicative action law survives local energy exchange and measurement backreaction. No notification warranted. Prior research and schedules unchanged.
