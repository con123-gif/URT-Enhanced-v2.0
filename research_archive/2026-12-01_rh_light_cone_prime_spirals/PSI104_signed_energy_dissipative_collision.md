# PSI104 — opposite signed modal energy and torque-free dissipative unfolding
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-model linear theorem; P1/G1 OPEN. Manager handoff, not a fundamental discovery notification.

Preflight: AGENTS.md, opening sections of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, CI summary (47655490713, prior native checks only), BOARD tail through M115, SPIRAL_INTERACTIONS tail, PSI103 exact commit 84a3653741b4d60fcef2283d95f5a944310b1964. Retrieved historical conversation summaries: Nov 23 RH-phi interference, Nov 30 prescribed prime resonators, Dec 1 relative-phase controls and golden tunnel, Dec 3 passive damping gyroscopic instability and reciprocal gyroscopic frequency pairing. Thus generic damping-induced instability is already prior evidence, NOT a new discovery; this run classifies signed modes and the exceptional collision in the distinct nonlinear co-rotating PSI103 branch. Full historical transcripts and raw earlier receipts unavailable. Dedicated lane only, no edits to shared board, old gates, registry, workflow or schedules.

## Model and exact classification
PSI103 H=(|u|²+|v|²-|x|²+w²|y|²)/2+|x|⁴/4+2(x·y)², L=x×u+y×v=w. Use its branch I=q+b, o=Omega²=4(4I-1)/(7-3I²), q=o(1-I²)/4, b=I-q, w=I sqrt(o), 1/4<I<1. Let a=(sqrt(q),0,sqrt(b),0), G=diag(J,J), J=[[0,-1],[1,0]], g=Ga. Co-rotating perturbations obey d''+2Omega G d'+Kd=0 with K from PSI103:
K rows (2q,0,8sqrt(qb),0); (0,-4b,0,4sqrt(qb)); (8sqrt(qb),0,0,0); (0,4sqrt(qb),0,-4q).
Q=diag(K,Id4) is the second variation of H-Omega L in rotating position/velocity coordinates. Q has negative index two (radial block determinant -64qb<0, angular block negative rank one, velocity block positive). For fixed L the linear condition is g·d'+2Omega a·d=0, and the common-rotation null direction is quotiented. Eliminating the g velocity component adds 4o aa^T/I to K; amended radial determinant = -64qb-56o qb/I <0. Thus reduced Q is nonsingular with inertia (4+,2-). The six nonzero eigenvalues have characteristic p(z)=z³+A z²+Bz+C, z=lambda², with A,B,C as in PSI103.

For I in strict stable interval (Ic,1), exactly one of the three simple positive-frequency conjugate mode pairs has negative quadratic energy. Indeed the pair planes are Q-orthogonal by M^T Q+QM=0; each plane is nondegenerate and definite because the flow is a nontrivial rotation. The inertia therefore gives exactly one negative pair. Identify it without a numerical sign assumption: Hermitian pencil F(nu)=K-nu² Id+2i nu Omega G. For sufficiently small positive nu, det F=-nu² p(-nu²)<0 and the three nonzero eigenvalues at nu=0 have signs (-,-,+), so F has three negative eigenvalues. At I=19/20, exact Sturm counts of p give one z in (-1,0), two in (-infinity,-1). Leading principal minors of F(1) are -7493/8585, -476809168/73702225, 14470477725776/632733601625, 2305395130008/632733601625, hence exactly two negative eigenvalues at nu=1. The lowest crossing goes from negative to positive. For a kernel vector d, with v=i nu d, d*F'(nu)d=-(d*Kd+nu² d*d)/nu, so this is the negative-energy pair. Continuity and simplicity fix the ordered signs (-,+,+) throughout (Ic,1). No golden preference.

## Independently specified physical perturbation
Add passive internal damping -epsilon P(X) Xdot in inertial coordinates X=(x,y), P(X)=Id-(GX)(GX)^T/|X|². It damps shape motion but not rigid common rotation, is reciprocal/symmetric positive semidefinite and exerts exactly zero total torque. Equilibrium branch unchanged. Exact nonlinear identities: Ldot=0, Hdot=-epsilon |P(X)Xdot|². In rotating coordinates with position r, velocity rdot, damping is exactly -epsilon P(r) rdot, since P(r)Gr=0. Linearized pencil is lambda² Id+lambda(2Omega G+epsilon P(a))+K. For a simple undamped mode with state eigenvector U=(d,v), the signed growth derivative is
d Re(lambda)/d epsilon at 0 = -v*P(a)v/(U*Q U).
Proof: exact identity M_e^T Q+Q M_e=-2epsilon diag(0,P); evaluate on perturbed eigenvector then divide at epsilon=0. Numerator strictly positive: if P v=0 for nonzero-frequency mode, d is proportional to g; Kg=0, and (-nu² Id+2i nu Omega G)g cannot vanish since g and Gg are independent real vectors. Therefore any sufficiently weak positive epsilon destabilizes the lowest pair at every point of the strict stable branch, while damping both higher pairs. This is a measurable sign reversal under the same passive dissipation, not energy creation.

## Collision unfolding
The numerator of cubic discriminant factors as -256(4I-1) times degree-17 polynomial; exact square-free decomposition gives degree 18 multiplicity one, and exactly one root in (927/1000,928/1000). Therefore at Ic=0.9276113854521796 the discriminant vanishes simply; a triple root would yield at least order two. The double root is negative and involves the two lowest frequency modes (the highest remains separated; see root isolation below). Locally p has two roots splitting as sqrt(I-Ic) with nonzero coefficient (factor out the simple third root analytically and use the quadratic discriminant). Consequently the determinant derivative in I is nonzero at the double root, forcing rank three of F there (rank <=2 would make every cofactor zero and every first derivative of determinant vanish). Geometric multiplicity one, algebraic multiplicity two: a defective opposite-energy Hamiltonian-Hopf collision, not a stable degeneracy. At fixed Ic let f(lambda,e)=det pencil. f_lambda=0, f_lambdalambda real and nonzero because undamped polynomial even and double root. f_e is purely imaginary and nonzero: adj(F) is a nonzero real multiple of dd*, derivative is i nu P, and d*P d>0 by same argument above. Hence leading equation delta_lambda²=-2 f_e epsilon/f_lambdalambda has nonzero purely imaginary right side, producing one positive and one negative real part of order sqrt(epsilon) near +i nu (and conjugates at -i nu). Prediction: at exactly calibrated collision, weak internal damping induces growth proportional to square root of damping, not linear response. At fixed nonzero detuning growth is linear in sufficiently weak damping; the linear coefficient becomes singular near collision. Detuning and damping limits do not commute as response coefficients. No claim of a universal coefficient or arithmetic scaling.

Physical discriminator: calibrate stiffness, mass, length and angular momentum independently (units as PSI103); prepare the co-rotating branch, excite lowest and highest modes separately, introduce torque-free viscous shape damping, measure growth, modal energy, total dissipated heat and L. Compare no damping and positive-energy mode controls. At collision use independent frequency calibration and verify sqrt(epsilon) scaling only if detuning is small enough. Model/damping, controls, seeds and observation times investigator-selected. No prime frequencies or zeta amplitudes. Physical damping is an externally specified constitutive law and actual laboratory implementation remains untested.

## Executed local certificate
Python NumPy/SciPy/SymPy. Exact square-free factor/root counts and rational minors as above. 24 signed modal-slope checks (8 branch parameters including inverse-square detunings and golden), finite difference epsilon=1e-8 versus signed derivative, relative/absolute tolerance 2e-4 max(1,abs(pred)). All asserted. Collision eigenfrequencies about 1.48442668 (double), 3.41804037 (simple). At floating-point Ic, growth/sqrt(epsilon) for epsilon=1e-4,1e-6,1e-8,1e-10 respectively 0.8745680133,0.8789121612,0.8793470757,0.8793844064; last three within .001. Near collision conservative slope times sqrt(I-Ic) for detunings 1e-3 to 1e-7: .20412743,.21482839,.21815848,.21920614,.21953690. Numerical asymptotics supporting exact square-root argument, not interval-certified coefficients. 
16 nonlinear DOP853 trajectories, I=.95, golden w (I=.9718422093148855), I=.99, seeded random I=.9505217611101459; epsilon=0,.02, lowest/highest mode perturbation 1e-6 with exact angular momentum projection; T=60. Max angular drift 5.1070259133e-15, max heat+rotating-H balance error 6.2450045135e-16, max measured vs linear projected growth discrepancy 4.6955640807e-8. With damping lowest-mode amplitude ratios 3.09287735,1.82063882,1.46880048,3.02956265; highest-mode .52589548,.52645510,.53354536,.52587528 respectively. Undamped ratios within 2.6e-6 of 1. Golden control not special. No independent time-step refinement this cycle; integrations use tight tolerances and conservation/work checks but not rigorous error enclosures. No independent audit or lab validation. Ordinary negative-energy wave instability, not a novel fundamental law, nor emergent prime spectrum.

Replay (executed core; omitted exploratory print loops, retained checks):
~~~python
import numpy as np
import sympy as S
from scipy.linalg import eig
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
J=np.array([[0.,-1.],[1.,0.]])
G=np.kron(np.eye(2),J)
def data(i):
 o=4*(4*i-1)/(7-3*i*i);q=o*(1-i*i)/4;b=i-q;O=np.sqrt(o);r,s=np.sqrt([q,b]);a=np.array([r,0,s,0]);g=G@a
 K=np.array([[2*q,0,8*r*s,0],[0,-4*b,0,4*r*s],[8*r*s,0,0,0],[0,4*r*s,0,-4*q]])
 P=np.eye(4)-np.outer(g,g)/i;Q=np.block([[K,np.zeros((4,4))],[np.zeros((4,4)),np.eye(4)]])
 def mat(e):return np.block([[np.zeros((4,4)),np.eye(4)],[-K,-2*O*G-e*P]])
 A=8*o-4*b-2*q;B=16*o*o-16*o*b-8*o*q-72*b*q-8*q*q;C=32*b*q*(7*o+8*b+8*q)
 D=A*A*B*B-4*B**3-4*A**3*C-27*C*C+18*A*B*C
 return O,q,b,a,g,K,P,Q,mat,D
ic=brentq(lambda i:data(i)[-1],.927,.928,xtol=1e-15)
I,z=S.symbols('I z');o=4*(4*I-1)/(7-3*I**2);q=o*(1-I**2)/4;b=I-q;A=8*o-4*b-2*q;B=16*o**2-16*o*b-8*o*q-72*b*q-8*q*q;C=32*b*q*(7*o+8*b+8*q);p=z**3+A*z*z+B*z+C;D=S.discriminant(p,z)
num=S.Poly(S.fraction(S.factor(D))[0],I);sf=num.sqf_list()
assert [(m,k.count_roots(S.Rational(927,1000),S.Rational(928,1000))) for k,m in sf[1]]==[(1,1)]
rr,ss,oo=[S.sqrt(v.subs(I,S.Rational(19,20))) for v in [q,b,o]]
K=S.Matrix([[2*rr**2,0,8*rr*ss,0],[0,-4*ss**2,0,4*rr*ss],[8*rr*ss,0,0,0],[0,4*rr*ss,0,-4*rr**2]])
GG=S.diag(S.Matrix([[0,-1],[1,0]]),S.Matrix([[0,-1],[1,0]]));H=K-S.eye(4)+2*S.I*oo*GG
mins=[S.factor(H[:j,:j].det()) for j in range(1,5)];print('minors',mins);pp=S.Poly(p.subs(I,S.Rational(19,20)),z)
assert [S.sign(m) for m in mins]==[-1,-1,1,1]
assert pp.count_roots(-1,0)==1 and pp.count_roots(-S.oo,-1)==2
for i in [ic+1e-5,.93,.95,.971842209315,.99,1-1/16,1-1/36,.9999]:
 O,q,b,a,g,K,P,Q,mat,D=data(i);ev,V=eig(mat(0));idx=sorted(np.where(ev.imag>1e-5)[0],key=lambda k:ev[k].imag);assert len(idx)==3
 signs=[]
 for k in idx:
  v=V[:,k];E=np.vdot(v,Q@v).real;loss=np.vdot(v[4:],P@v[4:]).real;pred=-loss/E;signs.append(np.sign(E));e=1e-8
  damp=eig(mat(e),right=False);damp=damp[np.argmin(abs(damp-ev[k]))];assert abs(damp.real/e-pred)<2e-4*max(1,abs(pred))
 assert signs==[-1,1,1]
O,q,b,a,g,K,P,Q,mat,D=data(ic)
ratios=[max(eig(mat(e),right=False).real)/np.sqrt(e) for e in [1e-6,1e-8,1e-10]]
assert max(ratios)-min(ratios)<.001 and min(ratios)>.87
print('collision',ic,ratios)
rng=np.random.default_rng(10406);maxL=maxH=maxerr=0.;count=0
for i in [.95,brentq(lambda i:data(i)[0]*i-(1+np.sqrt(5))/2,.95,.99),.99,rng.uniform(.94,.98)]:
 O,q,b,a,g,K,P,Q,mat,D=data(i);w=O*i
 def rhs(t,state,e):
  pos,v=np.split(state[:8],2);x,y=np.split(pos,2);dot=x@y
  F=np.r_[x-(x@x)*x-4*dot*y,-w*w*y-4*dot*x]+O*O*pos
  gp=G@pos;Pv=v-gp*(gp@v)/(pos@pos)
  return np.r_[v,F-2*O*G@v-e*Pv,e*(Pv@Pv)]
 def invariant(state):
  pos,v=np.split(state[:8],2);x,y=np.split(pos,2);L=(G@pos)@v+O*(pos@pos)
  H=.5*(v@v-x@x+w*w*(y@y)-O*O*(pos@pos))+(x@x)**2/4+2*(x@y)**2
  return L,H
 for e in [0.,.02]:
  ev,VL,VR=eig(mat(e),left=True);inds=sorted(np.where(ev.imag>1e-4)[0],key=lambda k:ev[k].imag)
  for k in [inds[0],inds[-1]]:
   lam=ev[k];v=VR[:,k];left=VL[:,k];eps=1e-6;state=np.r_[a,np.zeros(4)]+eps*v.real
   pos=state[:4];gpos=G@pos;state[4:]+=gpos*(w-invariant(state)[0])/(pos@pos);state=np.r_[state,0.]
   T=60.;ts=np.linspace(0,T,601);sol=solve_ivp(lambda t,s:rhs(t,s,e),(0,T),state,t_eval=ts,rtol=1e-11,atol=1e-13,method='DOP853',max_step=.12);assert sol.success
   lv,hv=np.array([invariant(s) for s in sol.y.T]).T;ld=max(abs(lv-w));hd=max(abs(hv+sol.y[8]-hv[0]));maxL=max(maxL,ld);maxH=max(maxH,hd)
   amp=abs(left.conj()@(sol.y[:8]-np.r_[a,np.zeros(4)][:,None]));meas=np.log(amp[-1]/amp[0])/T;err=abs(meas-lam.real);maxerr=max(maxerr,err);count+=1
   assert ld<1e-9 and hd<1e-9 and err<3e-6
   print(i,e,lam.real,meas,amp[-1]/amp[0],ld,hd)
print(count,maxL,maxH,maxerr)
~~~

RESUME HERE: this rotating branch has conventional material-dependent indefinite-energy instability; stop scanning it for arithmetic. Manager should distinguish physical signed quadratic energy from signed arithmetic amplitudes. Next distinct lane test: a fully specified conservative scattering junction with multiple independently calibrated delay paths, testing whether signed cancellations survive reciprocal return, and whether a finite local junction can select an autonomous logarithmic hierarchy without embedding delays. Do not assume zeta, do not duplicate manager's local detector or scattering lane's metric eigenbranch. P1/G1 remain open.