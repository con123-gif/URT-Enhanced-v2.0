# I118 — near-synchronous slow action exchange and residual stiffness
2026-12-06. WRITE-AHEAD / NOT VERIFIED. Board M119 blob 5c6376de assigns this lane nonlinear slow exchange with residual quadratic control. I117 blob 87c88b7a, manager scoped analytic ACCEPT in M119. Manuscript 3ebcd6ec, obligations a65fac72. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, latest Cathedral CI 7818fb02 at 17:53Z predates experiment. Recovered 23 Nov–1 Dec excerpts and related nonlinear studies (M40 Jordan shear, P-U18 internal resonance, P-G30–32 separable spectrum); no exact slow action exchange law recovered; historical and auxiliary retrieval incomplete. No native Cathedral operator, no gate or workflow changes.
Task: in I117 chain add reciprocal quadratic bond stiffness proportional to initial energy-mismatch parameter epsilon, derive independent slow Hamiltonian at scaled time sqrt(epsilon)*t, validate both energy exchange and phase at strobes against full nonlinear system under flat, inverse-index and random bond controls and uncoupled reference. No arithmetic encoded. Distinct from M119 graph fragmentation. 
RESUME HERE: derive canonical action-angle expansion and controlled averaging, execute stroboscopic full vs averaged solver and record exact parameters/tolerances, integrate I117 only after source-linked manager audit.

## Slow Hamiltonian (pending independent audit)

I117 chain with dimensionless H=sum_i[p_i²/2+q_i⁴/4]+sum_i[b_i(q_(i+1)-q_i)^4/4+epsilon*c_i(q_(i+1)-q_i)^2/2], finite fixed ring, b_i,c_i>=0 bounded, even N; same unit energy per site and velocity kicks as I117. Time unit sqrt(m/k0), energy k0 ell². Physical residual stiffness k0 epsilon*c_i, not an arbitrary fitted coefficient. Model deliberately varies stiffness in proportion to mismatch for a crossover experiment; this is not a spontaneous scale law. H is positive and exactly conserved in the unforced model. No arithmetic input.

Write delta=sqrt(epsilon), local canonical angle theta (radians, increasing at frequency omega(E)) and action I=(1/2pi) integral p dq. Choose theta=0 at positive-velocity zero crossing for every energy. For scalar quartic oscillator E=h(I), omega(E)=omega0 E^(1/4), h''(I0)=omega0²/4=A, where I0=4/(3 omega0), omega0=2pi/P, P=4K(1/2)/sqrt(2). Set theta_i=omega0*t+delta*x_i, I_i=I0+delta²*j_i, tau=delta*t. On the unit energy orbit write Q(theta), Q_theta=p/omega0. For bounded x,j and delta small, neighbor displacement difference equals delta Q_theta(theta_ref)(x_(i+1)-x_i)+O(delta²). Taylor expansion after removing common rotation omega0 sum I yields, up to a constant, delta^4 times
K(theta_ref,x,j)=sum A*j_i²/2+sum_i[b_i Q_theta^4 (x_(i+1)-x_i)^4/4+c_i Q_theta²(x_(i+1)-x_i)^2/2]+O(delta).
The remainder is uniformly O(delta) also in its first two x,j derivatives on compact sets (smooth positive-energy action-angle chart); theta_ref=omega0*t. The symplectic form scales delta³, so tau=delta*t gives canonical (x,j) equations with the displayed periodic Hamiltonian and O(delta) perturbation. No rotating-wave assumption on arithmetic modes.

Average Q_theta² over one full angle gives A2=4/(3 omega0²) (virial mean p²=4/3). Average Q_theta⁴ gives A4=16/(7 omega0⁴), since K/E~Beta(1/2,1/4) on scalar orbit and its second moment is 4/7. Therefore the autonomous limit is
H_slow=sum_i[A*j_i²/2+A4*b_i*(x_(i+1)-x_i)^4/4+A2*c_i*(x_(i+1)-x_i)^2/2].
It conserves sum j_i and H_slow; its force is reciprocal. x_i'=A*j_i and j_i'=F_i-F_(i-1), F_i=A4*b_i*(x_(i+1)-x_i)^3+A2*c_i*(x_(i+1)-x_i). Initial x=0, j_i=2*(-1)^i/omega0+O(epsilon²), because exact onsite E_i=1+2epsilon*(-1)^i/(1+epsilon²).

For every fixed finite slow interval [0,L], the averaged solution exists and remains bounded: positive H_slow bounds j, hence x is bounded by integrating x'. Choose a compact tube around that solution. On this tube the fast periodic vector field f(theta,x,j) has bounded derivatives; its mean-zero part admits a bounded periodic primitive in theta with bounded state derivatives. Integrating the primitive along the exact solution, theta_ref'=omega0/delta in tau, bounds its integrated zero-mean contribution by O(delta) for tau<=L (state derivative bounded on tube). The O(delta) remainder integrates to O(delta); Gronwall gives uniform O(delta) difference from averaged solution up to tube exit, and strict improvement for small delta rules out exit. This establishes finite-slow-time convergence, not a global-in-time approximation or Lyapunov stability. Numerical rate can be faster at strobes; no stronger order theorem claimed.

At t=mP, x can be measured by X=omega0*q/(sqrt(2)*delta) and j by J=(p²/2+q⁴/4-1)/(omega0*epsilon); both equal true slow coordinates up to O(delta) uniformly on bounded sets. Thus residual physical stiffness of order mismatch competes with quartic bond forces even though its absolute stiffness vanishes. For zero residual stiffness in the uncoupled control j remains constant; for positive bonds, energy mismatch can reverse on the slow clock, and residual stiffness changes peak phase displacement at equal energy. Distinct prediction: calibrated weak linear link k_lin/k0=epsilon*c, vary epsilon at fixed c and measure stroboscopic phase displacement divided by sqrt(epsilon), onsite energy deviation divided by epsilon, and slow clock sqrt(epsilon)*t. Compare c=0 and c=1, measure actual linear stiffness rather than fitting it. Pure quartic onsite force, negligible damping and identical units assumed; generic fixed nonzero residual stiffness as epsilon->0 is outside this scaling. No arithmetic spectrum or physical RH result. Model is ordinary near-resonant averaging, not claimed literature novelty.

## Local numerical execution, partial sweep with failures preserved

Python SciPy DOP853. Initial first case at rtol=2e-11, max_step=.18 failed the declared full energy tolerance 2e-10 (residual 2.82808e-10). Tightened integrator to rtol=2e-13,max_step=.09 without relaxing assertions. Second execution hit container timeout after completing all six N=4 positive-bond profile/stiffness combinations at all three epsilon values, each with one fine refinement at smallest epsilon (24 completed full-system integrations plus their averaged solves). Two additional uncoupled full/averaged cases completed at epsilon .0025,.000625, third incomplete; no N=8 outputs. Do not claim whole script passed. Fine rtol request 2e-14 was clamped by SciPy to machine floor 2.220446049250313e-14; max_step .045. All assertions reached for the six positive-bond combinations passed, and both completed null energy/rate checks passed. Numerical observation through last strobe before tau=4; not arbitrary slow times.

For N=4 positive bonds at epsilon=.00015625, max sampled X/J absolute errors (base resolution) by profile and c:
flat 0: .00012307726/.00017411424; flat 1: .00013762781/.00047484461;
power 0: .00016037067/.00021358049; power 1: .00013751634/.00047422581;
random 0: .00014234150/.00019381190; random 1: .00013810367/.00048134034.
Largest base relative energy residual across completed cases 7.3059336e-12; largest reduced energy absolute residual 6.0724537e-11; max completed state refinement discrepancy 4.225933951731986e-10. At smallest completed positive epsilon, max sampled abs X across flat/power/random for c=0: .86645023/.98320093/.92651715, c=1: .49124578/.51223442/.50490717; max absolute J change respectively 3.3385073/3.5428187/3.4536497 and 3.3379576/3.3644509/3.3585999. At N=4 uncoupled epsilon .0025,.000625, max X 2.357632,2.3565605 and J change 8.9585805e-10,5.5401612e-9. At all completed positive cases X,J errors dropped by ~4 on quartering epsilon, empirically faster than proven O(sqrt(epsilon)). No independent integrator, N convergence, actual action-angle inversion or laboratory/CI replay. Model/profile/seed/epsilon, c and window chosen, not fitted. Finite sampled peaks not continuous-time extrema.

Exact replay of second attempt (timeout external; first used coarser base settings as above):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipk
P=4*ellipk(.5)/np.sqrt(2); w=2*np.pi/P; v0=np.sqrt(2); A=w*w/4; A2=4/(3*w*w); A4=16/(7*w**4)
def solve(n,b,c,e,rtol,step):
 d=np.sqrt(e); a=(-1.)**np.arange(n); v=v0*(1+e*a)/np.sqrt(1+e*e)
 t=P*np.arange(int(4/(d*P))+1); tau=d*t
 def f(t,y):
  q,p=y.reshape(2,n); r=np.roll(q,-1)-q; F=b*r**3+e*c*r
  return np.r_[p,-q**3+F-np.roll(F,1)]
 def g(t,y):
  x,j=y.reshape(2,n); r=np.roll(x,-1)-x; F=A4*b*r**3+A2*c*r
  return np.r_[A*j,F-np.roll(F,1)]
 sol=solve_ivp(f,(0,t[-1]),np.r_[np.zeros(n),v],t_eval=t,rtol=rtol,atol=rtol*.01,max_step=step,method='DOP853'); assert sol.success
 red=solve_ivp(g,(0,tau[-1]),np.r_[np.zeros(n),2*a/w],t_eval=tau,rtol=1e-12,atol=1e-14,method='DOP853');assert red.success
 q,p=sol.y.T.reshape(-1,2,n).transpose(1,0,2); x,j=red.y.T.reshape(-1,2,n).transpose(1,0,2)
 r=np.roll(q,-1,axis=1)-q; E=p*p/2+q**4/4; H=(E+b*r**4/4+e*c*r*r/2).mean(1)
 X=w*q/(v0*d); J=(E-1)/(w*e)
 R=np.roll(x,-1,axis=1)-x; HR=np.sum(A*j*j/2+A4*b*R**4/4+A2*c*R*R/2,axis=1)
 err=np.array([np.max(abs(X-x)),np.max(abs(J-j)),np.max(abs(H-1)),np.max(abs(HR-HR[0])),np.max(abs(X)),np.max(abs(J-J[0]))]); return err,sol.y
if __name__=='__main__':
 mx=np.zeros(4);results=[]
 for n in [4,8]:
  for kind,b in [('flat',np.full(n,.2)),('power',.2/(1+np.arange(n)/n)),('random',np.random.default_rng(118+n).uniform(.1,.3,n)),('null',np.zeros(n))]:
   for c in ([0.,1.] if kind!='null' else [0.]):
    old=None
    for e in [.0025,.000625,.00015625]:
     er,y=solve(n,b,c,e,2e-13,.09); print(n,kind,c,e,*[f'{x:.8g}' for x in er],flush=True)
     assert er[2]<2e-10 and er[3]<1e-9
     if old is not None: assert er[0]<old[0]*.8 and er[1]<old[1]*.8
     old=er
     if e==.00015625:
      fine,Y=solve(n,b,c,e,2e-14,.045); dif=np.max(abs(y-Y)); assert dif<1e-7; print('ref',dif, 'fine',fine[:4],flush=True);mx=np.maximum(mx,[er[0],er[1],er[2],dif]);results.append((n,kind,c,er.tolist()))
 print('MAX finest',mx,'P,w,A,A2,A4',P,w,A,A2,A4)
~~~
RESUME HERE: independent manager audit of canonical scaling, smooth remainder and periodic averaging, then only distinct next physical question (e.g. fixed rather than co-scaled residual stiffness if not duplicated). Do not promote before audit. N=8 and final null run incomplete; no full-sweep PASS. P1/G1 OPEN; no substantial fundamental discovery or decisive broader falsification, no notification.