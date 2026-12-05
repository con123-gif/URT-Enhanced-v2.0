# PA91 — finite-amplitude rounding of the endogenous geometric soft mode
2026-12-05. Independent audit / manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped theorem; P1/G1 OPEN. No claim of literature novelty or new fundamental law.

## Provenance and audit
Root AGENTS read; RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd excerpts inspected. Shared BOARD b1ff5b8f6d2ea6061eab4c8e6b07a11e4c2ed4b7, M91, checked; prior PA90 commit 4ebdfc0c4d55200b41398217d5795bc2fb2577a1 confirms own separate file. Board heading search for related quartic/pitchfork/critical work did not identify this finite-amplitude crossover, but historical transcripts and auxiliary files not exhaustively searched. Cathedral CI summary 2026-12-05 13:44:58Z reports PASS at b368819; this does NOT certify PA91. User-directed separate RH lane supersedes Cathedral queue; no changes to protected files/gates/workflows or schedules.

Accept M91 scoped static Hessian and quartic. For power p>0 let q=p+2, h=2^(-p-1), a0^q=p(1+h), lambda_c=3/(1+h). In straight configuration pair Laplacian has edge weights 1,1,h/2 and eigenvalues 0,1+h,3, multiplied by 1/(1+h). Axial mass-normalized Hessian I+(p+1)L; transverse lambda I-L, mixed block vanishes. Thus only even zigzag mode is soft at lambda_c. Reduced invariant sector coordinates X=sqrt(2)a, Y=sqrt(6)b, kinetic energy (Xdot²+Ydot²)/2, potential V=a²+lambda Y²/2+(2a)^(-p)+2(a²+3Y²/2)^(-p/2). The axial curvature is q. Direct Taylor expansion at straight branch gives fixed-X quartic coefficient 9p q a0^(-p-4)/16, and derivative w.r.t. X of Y² coefficient c=3p q a0^(-q-1)/(2sqrt(2)). Eliminating axial stationarity subtracts c²/(2q) from the quartic coefficient. The relaxed quartic stiffness (four times the resulting coefficient) is
k=9 q h/[4 a0²(1+h)²]>0.
This independently equals M91's 1/(6B). At zigzag branch the low eigenvalue equals Schur complement plus O(delta²): characteristic equation low eigenvalue mu=H_YY-H_XY²/(H_XX-mu), mu=O(delta), H_XY²=O(delta), H_XX bounded away from 0. Therefore the linear soft-mode sqrt(2) matched-detuning ratio is correct. M91 numerical receipt not independently replayed; distinct finite-amplitude experiment below.

## New scoped theorem: finite probe amplitude changes the observed critical frequency
Use precisely M91's dimensionless conservative planar model (time in 1/wx, length in (C/(m wx²))^(1/(p+2))). Fix p>0 and scaled detuning r>=0. Set lambda=lambda_c+r k A², A>0, and release from Y=A, X=X_*(A), both velocities zero, where X_*(Y) is the local axial stationary branch. It exists by implicit function theorem, even in Y, independent of lambda. The initial relaxed axial preparation is investigator-selected and does not eliminate its dynamical inertia. No carrier frequencies or arithmetic imposed.

Let t0 be first crossing Y=0. Then as A tends to zero,
A sqrt(k) t0 -> Q(r) = integral_0^1 [r(1-u²)+(1-u^4)/2]^(-1/2) du.
This is a genuine full two-coordinate dynamical asymptotic on the first crossing, not an assumed quasistatic equality or a claim of indefinitely periodic full motion. The experimentally defined quarter-crossing frequency pi/(2 t0) has leading scale A sqrt(k) pi/(2 Q(r)). At r=0 it is nonzero to leading order for finite A, whereas infinitesimal linear response predicts zero at threshold. The crossover is delta=lambda-lambda_c of order k A²; increasing r in the scaling function recovers Q(r)~pi/(2 sqrt(r)), hence the linear sqrt(delta) prediction in the iterated large-r limit. No uniform-in-r or fixed-A all-detuning theorem.

Proof: put z=X-X_*(Y). Locally V=V0+delta Y²/2+kY^4/4+O(Y^6)+a(X,Y) z²/2, a smooth strictly positive function. For fixed r>=0 and small A, initial excess energy O(A^4) traps the trajectory in the local well, giving Y=O(A), z=O(A²), and velocities O(A²). Local coercivity and a positive energy barrier on the boundary of a sufficiently small neighborhood justify remaining there. Since V_Y=delta Y+kY³+O(Y^5)+O(zY) (evenness in Y and stationarity), Yddot=O(A³). Also X_*'=O(A), X_*''=O(1). Write zddot+d(t)z=f, where d(t)=integral_0^1 V_XX(X_*(Y)+u z,Y)du is bounded positive, d'=O(A²), and f=-X_*'' Ydot²-X_*' Yddot=O(A^4). Initial z=zdot=0. For axial energy J=(zdot²+d z²)/2, J'=(d'/2)z²+zdot f, so sqrt(J) obeys the integrated bound from (sqrt(J))'<=C A² sqrt(J)+C A^4 (regularize at zero). On any fixed scaled time interval of length O(1/A), sqrt(J)=O(A³). Thus z=O(A³), improving the original energy estimate. In tau=A sqrt(k)t, u=Y/A, the equation is u''=-r u-u³+O(A), uniformly on each fixed tau interval, with u(0)=1,u'(0)=0. Continuous dependence gives C1 convergence to the Duffing solution. Its first zero is simple, derivative -sqrt(r+1/2); convergence and positivity before the zero yield first-crossing convergence. Integrating its conserved energy yields Q(r). This proof does not assume a dissipative axial relaxation or neglect the recoil term. It applies only to prepared small energy and invariant reflection sector.

## Local executed certificate
Six p profiles (0.5,1,2,3, two seeded random powers), r=0,1,10, A=.12,.06,.03; 54 integrations and six tighter repeats at r=0,A=.03. Actual first-crossing event in coupled nonlinear Newton equations vs independent smooth quadrature. All assertions passed. Max relative crossing-time discrepancies at successive A were .01496256,.00314121,.00074192. Max conservation discrepancy relative to excess excitation energy (not large static background) 1.330920888385434e-08; maximum time-refinement discrepancy 6.13620265710324e-13. For p=1, r=0 discrepancies .00278211746,.00067011999,.00016606746; r=1 .00648322658,.00157302120,.00039022844; r=10 .01114925411,.00224959819,.00053669448. No interval certification, laboratory data or independent CI. Power controls are selected alternatives, not random microscopic models. This is standard nonlinear critical rounding in a specified geometry, not a new universal physical law.

Exact local replay: OPENBLAS_NUM_THREADS=1 python pa91.py
```python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
rng=np.random.default_rng(911206)
def grad(z,p,l):
 a,b=z/np.sqrt([2,6]);d=np.hypot(a,3*b)
 return np.array([2*a-p*2**(-p)*a**(-p-1)-2*p*a*d**(-p-2),6*l*b-18*p*b*d**(-p-2)])/np.sqrt([2,6])
def potential(z,p,l):
 a,b=z/np.sqrt([2,6]);return a*a+3*l*b*b+(2*a)**(-p)+2*np.hypot(a,3*b)**(-p)
def run(p,A,r,refine=False):
 h=2**(-p-1);q=p+2;lc=3/(1+h);a0=(p*(1+h))**(1/q);k=9*q*h/(4*a0*a0*(1+h)**2);l=lc+r*k*A*A
 X=brentq(lambda X:grad([X,A],p,l)[0],np.sqrt(2)*a0*.8,np.sqrt(2)*a0*1.2,xtol=1e-14)
 Q=quad(lambda th:1/np.sqrt(r+(1+np.sin(th)**2)/2),0,np.pi/2,epsabs=1e-12)[0]
 pred=Q/(A*np.sqrt(k))
 def rhs(t,s):return np.r_[s[2:],-grad(s[:2],p,l)]
 def ev(t,s):return s[1]
 ev.direction=-1;ev.terminal=True
 sol=solve_ivp(rhs,[0,1.2*pred],[X,A,0.,0.],method='DOP853',events=ev,rtol=2e-13 if refine else 2e-11,atol=2e-15 if refine else 2e-13,max_step=.25 if refine else .6)
 assert len(sol.t_events[0])==1
 t=sol.t[-1]; E=np.array([potential(s[:2],p,l)+s[2:]@s[2:]/2 for s in sol.y.T]);excess=E[0]-potential([np.sqrt(2)*a0,0],p,l)
 return t/pred-1, max(abs(E-E[0]))/excess,t
rows=[];err=[];ref=[]
for p in [.5,1,2,3,*rng.uniform(.3,3.5,2)]:
 for r in [0.,1.,10.]:
  vals=[]
  for A in [.12,.06,.03]:
   e,en,t=run(p,A,r); vals.append(abs(e));err.append(en)
  rows.append((p,r,*vals));assert vals[-1]<.001 and vals[-1]<vals[0]/5
  if r==0:
   e,en,t2=run(p,.03,r,True);ref.append(abs(t2/t-1));err.append(en)
print('runs',len(rows)*3+len(ref),'max errors at each amplitude',np.max(np.array(rows)[:,2:],axis=0),'max energy discrepancy relative to excess',max(err),'max refinement',max(ref))
print('Coulomb rows',[x for x in rows if x[0]==1]);assert max(err)<1e-6 and max(ref)<1e-7
```

## Discriminator and RESUME HERE
Calibrate trap frequencies and interaction independently; measure axial equilibrium and quartic coefficient from static shape/forces. Release from independently measured Y amplitude with the axial coordinate prepared on stationary valley; observe first passage through Y=0. Compare A scan at threshold and detuning scan at fixed scaled r; use weak-amplitude harmonic reference and other p profiles above. Physical time is normalized by wx, physical Y by L; no dimensional identification of frequency with zeta imaginary coordinate. Finite temperature, out-of-sector motion, preparation and detector resolution can spoil the scaling. The mechanism generates geometry and a generic crossover but no prime spectrum or temporal log clock. Manager: accept M91 scoped result, require independent amplitude extrapolation when using half-exponent observations; do not infer a physical critical line from pitchfork universality. Next audit should focus on whether independently generated nonlinear modes lock without preselected resonance and on stability under symmetry-allowed perturbations, not repeat M91's static sweep. No substantial fundamental discovery or decisive broad falsification; checkpoint only.
