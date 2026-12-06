# PA105 — conservative fast mediator does not generally become static screening

2026-12-06. Independent audit lane; manager handoff for P-M105. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped equations and executed model; P1/G1 OPEN. No literature-novelty claim, no RH conclusion, no notification.

Preflight: AGENTS.md (read), BOARD.md blob 33ac32df068c8f925389a8f5dc68d36bdb542b99 (M105 latest), AUDIT.md e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd. Prior PA104 conversation reports local-vs-global onset; M105 explicitly leaves M->0 convergence unpaid. Board search for initial layer, ill-prepared, quasistatic and M->0 found no earlier treatment of the specific residual-force theorem below. Historical conversations and auxiliary files not exhaustively retrieved. Separate new audit file only; no edits to BOARD, other specialists, workflows, schedules or gates. No independent CI verdict or lab experiment claimed.

## Audit M105
With e_i=v_i^2/2+k_i d_i^2/2, derivative v_i(s_i-s_(i-1))+s_i(v_(i+1)-v_i)+P_i=s_i v_(i+1)-s_(i-1)v_i+P_i. Thus J_i=-s_i v_(i+1). The symmetric mediator bond split yields F_i=-K(y_(i+1)-y_i)(w_i+w_(i+1))/2 and local work -P_i; exact cancellation in total energy. Correct including last wave cell and absent bond terms. Summation gives cut currents for right region. Taylor induction: strain equation is nearest-neighbor stress difference; d_r=O(t^(2r)) from zero velocities and one initial strain. For y_r the earlier forcing is K y_(r-1); d_r^2=O(t^(4r)), higher order for r>=1. Divide coefficient by M(2r+1)(2r+2) to obtain -g A_initial^2 K^r/[M^(r+1)(2r+2)!]. Fixed finite lattice, analytic ODE, not strict finite speed. Static inverse positivity follows from maximum principle plus connectedness, since at a nonnegative maximum L y>=0 and diagonal onsite is positive; equality at zero propagates to the nonzero source, contradiction. Half-infinite tail solves quadratic R+R^-1=2+O/K and R<1, so phi^-2 at O/K=1 only; finite Neumann boundary reflects. Accept scoped equations, not manager numerical replay or physical identification.

## New falsifiable fast-limit counterexample
Choose clamped wave displacements (constant externally prepared d; actuator velocity exactly zero, hence no work after preparation), but leave the local mediator autonomous. This is a controlled subsystem of M105, not the full moving chain. Allow heterogeneous positive onsite O_i and bond K_i. Define A=diag(O_i+g d_i^2)+L_K, f=g d^2 (componentwise), y_*=-A^-1 f. A is SPD and symmetric irreducible tridiagonal for an open chain. Set y(0)=w(0)=0, as in M105 dynamic preparation. Exact equation M y''=-Ay-f. In orthonormal eigenvectors v_j with positive simple eigenvalues lambda_j, q=y-y_*=-sum_j c_j v_j cos(omega_j t), c_j=v_j^T y_*, omega_j=sqrt(lambda_j/M). The excess energy E_ex=M||q'||^2/2+q^T A q/2=y_*^T A y_*/2 >0 whenever d nonzero. It is independent of M. No damping, no arithmetic, no external time-dependent drive. Simple eigenvalues follow from the first row and recurrence determining any eigenvector from its first coordinate; first coordinate zero forces zero vector.

For any fixed T>0, average over [0,T]. Let S(x)=sin(xT)/(xT), S(0)=1. Then mean(q_i)=-sum_j c_j v_ji S(omega_j); mean(q_i^2)=sum_jl c_j c_l v_ji v_li [S(omega_j-omega_l)+S(omega_j+omega_l)]/2. At fixed N, distinct lambda_j, as M decreases to zero every nonconstant term vanishes at rate O(sqrt(M)/T) with constants depending on gaps and profile. Thus mean(y)->y_* but for the physically measured tangent-in-d coefficient k_i=b_i+g(1+y_i)^2 (instantaneous stiffness at fixed mediator position), and actual reaction stress s_i=d_i k_i,

    lim_(M->0) mean(k_i) = k_i(y_*) + (g/2) sum_j (c_j v_ji)^2.

The difference is strictly positive at every site: the lowest eigenvector can be chosen strictly positive (minimizing Rayleigh quotient permits absolute values and irreducibility forbids zeros); y_* strictly negative, hence its projection c_0 is nonzero. The sum of biases is exactly g||y_*||^2/2. At every strained bond the mean signed reaction differs from the static reaction by d_i times this bias; it is a force observable, not an inferred spectral density. For well-prepared y=y_*, w=0 the static response holds identically for any M, a preparation control. This falsifies unconditional substitution of the static minimizer even for time-averaged reaction in an undamped finite-inertia system. It does not disprove well-prepared or dissipative limits or establish the effective slow dynamics of the full mobile chain. Fixed N then M->0, not uniform under spatial refinement. Dimensionless units follow M105 (all force/stiffness scales independently calibrated); M is effective mass, not a fitted constant. The stiffness bias is a consequence of quadratic geometric coupling and persistent fast-mode energy, not golden scaling or RH.

Physical test: clamp a single strained bond, prepare mediator at its unstrained rest geometry and release it at fixed strain; measure mean reaction force and mediator displacement independently as inertia decreases, with fixed observation duration and bandwidth adequate to resolve fast modes. Compare to a mediator equilibrated at fixed strain before release. Vary uniform, graded and random material profiles. Detect the predicted force bias despite mean displacement approaching static value. Real damping, release work, force-sensor bandwidth, temperature and parameter drift must be controlled; damping could destroy the persistent energy, so measure it independently. No actual laboratory test yet.

## Executed certificate (local Python NumPy/SciPy)
N=16, d_0=.7, other d=0, g=b_i=1, T=20; selected model inputs, no fitting. Three profiles x three masses (1,.01,.0001), each 40,001 time samples and independent closed-form finite-window averages. Three independent DOP853 integrations at M=.01, three well-prepared residual controls. All programmed assertions passed. Maximum relative excess-energy discrepancy 2.1094237467877974e-15; maximum quadrature versus analytic mean discrepancy 2.6237416017593773e-8; maximum independent trajectory discrepancy 3.9888287117761934e-11.
Rows [static stiffness at strained bond, measured mean at M=.0001, exact small-M limit, sum of limiting stiffness biases, excess energy]:
uniform [1.5891421057096986,1.5919108137323925,1.5919668188758787,.03162985674064786,.056948797144967284]
power [1.5863916261196347,1.5888751900974836,1.5888998454969585,.03259116276702349,.05738828032921003]
random [1.6114893777417536,1.614569119685506,1.6146040402819222,.026903251551797215,.053415423640239816].
Mean-force excess is .7 times the stiffness excess. Numerical quadrature uses exact trajectories, not a second independent ODE for all nine cases. Three ODE replays test the formula separately. No uniform mesh limit, damping control or actual experimental validation. The finite-time guard is intentionally loose relative to bias; theorem, not that guard, proves a nonzero asymptote.

Replay:
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(105)
N=16;g=1.;b=np.ones(N);d=np.zeros(N);d[0]=.7
profiles={'uniform':(np.ones(N),np.ones(N-1)), 'power':((1+np.arange(N)/8)**-.5,(1+np.arange(N-1)/8)**-.5),'random':(rng.uniform(.6,1.4,N),rng.uniform(.6,1.4,N-1))}
maxe=maxq=maxa=0.
for name,(O,K) in profiles.items():
 A=np.diag(O+g*d*d);i=np.arange(N-1);A[i,i]+=K;A[i+1,i+1]+=K;A[i,i+1]-=K;A[i+1,i]-=K
 lam,V=eigh(A);ys=np.linalg.solve(A,-g*d*d);c=V.T@ys;B=V*c;ks=b+g*(1+ys)**2;target=g/2*(B*B).sum(axis=1);E=.5*ys@A@ys
 assert np.all(ys<0) and np.all(target>0) and abs(target.sum()-g/2*(ys@ys))<1e-14
 for M in [1.,.01,.0001]:
  T=20.;om=np.sqrt(lam/M);S=lambda z:np.sinc(z*T/np.pi)
  C=.5*(S(om[:,None]-om[None,:])+S(om[:,None]+om[None,:]));mu=-B@S(om);var=np.einsum('ij,jk,ik->i',B,C,B);mean=ks+g*(2*(1+ys)*mu+var)
  t=np.linspace(0,T,40001);q=-B@np.cos(om[:,None]*t);w=(B*om)@np.sin(om[:,None]*t)
  e=.5*M*np.sum(w*w,axis=0)+.5*np.sum(q*(A@q),axis=0);actual=np.trapz(b[:,None]+g*(1+ys[:,None]+q)**2,t,axis=1)/T
  ee=np.max(abs(e/E-1));qe=np.max(abs(actual-mean));maxe=max(maxe,ee);maxq=max(maxq,qe);assert ee<1e-12 and qe<3e-6
  if M==.0001: assert abs(mean[0]-ks[0]-target[0])<.003
  print(name,M,'static',ks[0],'mean',mean[0],'limit',ks[0]+target[0],'totalbias',target.sum(),'excessE',E,'energy',ee,'quad',qe)
 M=.01;T=2.;t=np.linspace(0,T,1001)
 def rhs(t,z):return np.r_[z[N:],(-A@z[:N]-g*d*d)/M]
 sol=solve_ivp(rhs,[0,T],np.zeros(2*N),t_eval=t,rtol=1e-10,atol=1e-12,method='DOP853');ex=ys[:,None]-B@np.cos(np.sqrt(lam/M)[:,None]*t);ae=np.max(abs(sol.y[:N]-ex));maxa=max(maxa,ae);assert sol.success and ae<1e-9
 assert np.linalg.norm(A@ys+g*d*d)<1e-14
 print('ODE',ae,'well-prepared residual',np.linalg.norm(A@ys+g*d*d))
print('max errors',maxe,maxq,maxa)
~~~

RESUME HERE / manager handoff: keep static screening and the conservative fast-mass limit distinct. For full mobile strain, independently derive slow-force correction from fast actions or give conditions that ensure those actions vanish. For continuum refinement hold physical density and stiffness fixed and do not interchange the mass, mesh and time limits without uniform estimates. This is a conventional mechanics counterexample to a scoped limit, not a substantial fundamental discovery or decisive falsification of RH-as-physics. No notification.