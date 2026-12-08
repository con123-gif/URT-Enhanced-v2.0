# PSI145 — exact joint first-exit exponent with a dynamically coupled reservoir
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic theorem and local numerical model; P1/G1 OPEN. Manager handoff. Preflight AGENTS.md, RESEARCH_STATE 91e1c96f, old log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 0bf57300 (M160 tail), main lane 63cdcb79 (PSI21 single-channel linear Floquet recurrence), PSI144 e41731ed1543c5d978c674d156cbe5755fe50fc3 exact commit. Supplied conversation summaries also read; full historical transcripts, all auxiliary notes, old CI and independent audit not retrieved. The board assigns many-channel escape statistics; this extends PSI144 from an uncoupled reservoir and PSI21 from linear recurrence to a nonlinear joint-survival exponent. No edits to prior work, protected files, manager board or schedules. No priority claim.

## Autonomous model and theorem
Use dimensionless common mass, length and time units. Two escape coordinates q_i with momenta u_i, and reservoir y,v. Hamiltonian
H = sum_i [u_i^2/2 - lambda_i^2 q_i^2/2 + lambda_i^2 q_i^4/4] + c q_1^2 q_2^2/2 + (v^2 + Omega^2 y^2 + sum_i g_i q_i^2 y^2)/2.
All terms are energy after restoring common units, c,g_i>=0, lambda_i,Omega>0. Equations q_i''=(lambda_i^2(1-q_i^2)-c q_j^2-g_i y^2)q_i, y''=-(Omega^2+sum g_i q_i^2)y. Exact reciprocal work cancellation by Hamilton's equations; bounded below, no forcing. Reservoir energy including coupling has derivative sum_i g_i q_i u_i y^2; bare escape energy including interchannel coupling has the opposite derivative. Initial positions zero, velocity uniformly distributed on sphere of radius R>0, fixed H=R^2/2. Reflection symmetry permits positive initial velocities. Joint survival S(t) means both |q_i|<b_i throughout [0,t], with 0<b_i<1. This is a prepared directional ensemble, not an invariant full-dimensional ensemble.

Define Y=sqrt(R^2+sum lambda_i^2 b_i^2)/Omega, a_i^2=lambda_i^2(1-b_i^2)-c b_j^2-g_i Y^2. Assume each a_i^2>0. The invariant reservoir-only orbit is y0(t)=R sin(Omega t)/Omega. Let A_i(t)=lambda_i^2-g_i y0(t)^2>0, P=pi/Omega, and mu_i>0 the unstable Floquet exponent of x''=A_i(t)x, obtained independently of any exit measurements. Then
lim_{t->infty} -log S(t)/t = mu_1+mu_2.
This is an exact nonlinear first-exit result under the barrier assumptions, not merely a tangent prediction. It also proves that a dynamical conservative reservoir can change the joint exponent while bare curvature remains fixed. No prime inputs.

Proof: energy implies |y|<=Y before exit. For either channel, positive initial u_i and a_i^2 q_i<=q_i''<=lambda_i^2 q_i imply monotonicity and u_i^2+a_i^2 q_i^2<=q_i'^2<=u_i^2+lambda_i^2 q_i^2 (u_i denotes initial speed in bounds below). Thus q_i(s)<=b_i exp[-a_i(t-s)] for any interval ending at time t before or at first exit. In particular integral q_i^2<=b_i^2/(2a_i), integral (t-s)q_i^2<=b_i^2/(4a_i^2). On any such interval t>=1, u_i<=b_i/t. For t<1 the same ensuing bounds hold for launches with u_i<=b_i.

Duhamel for y-y0 gives |y(s)-y0(s)|<=|v(0)-R|/Omega+(Y/Omega)sum g_i integral_0^s q_i(r)^2 dr. Since v(0)=sqrt(R^2-u_1^2-u_2^2) in folded coordinates, |v(0)-R|<=sum u_i^2/R. Consequently integral_0^t |y-y0| <= J, where
J=sum b_i^2/(R Omega)+(Y/Omega)sum g_i b_i^2/(4a_i^2).
Writing actual coefficient as A_i+delta_i, integral |delta_i|<=D_i=lambda_i^2 b_i^2/(2a_i)+c b_j^2/(2a_j)+g_i(Y+R/Omega)J. Crucial: reciprocal reservoir phase/amplitude drift is controlled in integrated norm uniformly in observation time; it need not vanish at the exit.

For positive periodic A_i, forward monodromy is positive with determinant one (Wronskian); stable Floquet solution f_->0, f_-'<0 follows by applying positive monodromy to the time-reversed system with reversed momentum, then continuing with periodic Floquet scaling. Set k_i=-f_-'/f_->0 periodic; k_i'=k_i^2-A_i, mean k_i=mu_i. At its extrema k_i^2=A_i, so k0_i=sqrt(lambda_i^2-g_i(R/Omega)^2)<=k_i<=lambda_i (constant case included). Define w_i=q_i'+k_i q_i. Direct differentiation gives w_i'=k_i w_i+delta_i q_i. Since 0<=q_i/w_i<=1/k0_i, integrating yields
u_i exp(mu_i t-F_i)<=w_i(t)<=u_i exp(mu_i t+F_i),
F_i=(lambda_i-k0_i)P+D_i/k0_i.
Here the incomplete-period integral of k_i-mu_i is bounded by (lambda_i-k0_i)P. This works for u_i>0; zero launch is invariant and handled by continuity.

Necessity on survivors at t>=1: w_i<=b_i(sqrt(1+lambda_i^2)+lambda_i), hence u_i<=C_i exp(-mu_i t), C_i=b_i(sqrt(1+lambda_i^2)+lambda_i)exp(F_i).
Sufficiency for sufficiently large T: u_i<k0_i b_i exp(-F_i-mu_i T) ensures u_i<=b_i initially. If first exit at t<=T, upper w_i(t)<k0_i b_i for both coordinates, contradicting w_i>=k0_i q_i at first exit. All integrated bounds apply up to that time. The folded sphere density in the positive u1,u2 quarter disk is 2/(pi R sqrt(R^2-u1^2-u2^2)), tending to 2/(pi R^2) at zero. Integrating sufficient and necessary rectangles bounds S(T) above and below by positive constants times exp[-(mu1+mu2)T]. No independence assumption and no claim of limiting scaled prefactor. At g_i=0 recovers PSI144 exponent, with c still nonzero in the tested control. For g_i>0, positive growing Floquet solution has periodic log derivative r>0 with r'=A_i-r^2, mean r=mu_i. Therefore mu_i^2=lambda_i^2-g_i R^2/(2 Omega^2)-Var_period(r), strictly below the mean-stiffness prediction for g_i>0. No universal half-exponent. All rate comparisons use fixed physical time units, not a redefined time designed to normalize a rate.

## Local execution
Python NumPy/SciPy/Numba, independent linear Floquet calculation then nonlinear Verlet trajectories. Four curvature sets (equal, golden diagnostic, generic power, seeded random); two reservoir couplings (0,0) and (.35,.5); b=(.25,.30), R=1,c=.2, Omega=1.3 except random. All barrier inequalities hold. Initial vectorized script timed out after the golden coupled T=13 row; do not count unfinished experiments. Replayed all cases using compiled scalar trajectory loop with phase-matched times 2P,4P,6P and refinement. Matched phase is a measurement choice to reduce periodic modulation, not required by theorem. 81920 completed launches (24 x2048 + 8 x4096) in final run, 64 monodromy integrations (two per test invocation). Importance quadrature on proven necessary rectangle with exact folded sphere density; same scrambled Sobol seed deliberately paired. All final assertions passed. Max sampled absolute energy discrepancy 8.444432297372018e-5; refined max 2.9937655590339673e-5. Max monodromy determinant discrepancy 5.568878691519785e-13. Slope comparison against independent sum of Floquet rates:
equal g=0 2.0000000000 vs 1.9998413942; coupled 1.8690301952 vs 1.8690301955.
golden g=0 2.6180339887 vs 2.6177499785; coupled 2.5179840663 vs 2.5176952995.
power g=0 2.6245047927 vs 2.6242209773; coupled 2.5246469486 vs 2.5246469487.
random g=0 2.4084620383 vs 2.4084620387; coupled 2.3312269313 vs 2.3312269322.
Scaled survivals S(T) exp(sum mu_i T) for coupled cases at 2P,4P,6P:
equal .1798323424,.1798302398,.1798302395; refined .1798302395.
golden .3009236326,.3013432302,.3017641005; refined .3017641005.
power .3028067086,.3032271591,.3032271590; refined .3030162917.
random .2688813859,.2688768280,.2688768271; refined .2685709377.
Uncoupled scaled final values .1952145513,.3160007100,.3172806263,.2804622340; refined .1949153719,.3153505028,.3166282329,.2801696795. Numerical finite windows only; first crossing on discrete steps, energy sampled every 100 steps and final step if alive, no certified error bounds or independent lab/CI. Random lambda=(1.32044139,1.08802065) rounded, Omega=1.5481471978330614. No zeta amplitudes, prime periods or target-zero fits.

Replay of final executed calculation (same operations, combined into one script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import qmc
from numba import njit
B=np.array([.25,.3]);R=1.;c=.2
def setup(l,w,g):
 l=np.array(l);g=np.array(g);P=np.pi/w;Y=np.sqrt(R*R+np.sum(l*l*B*B))/w
 a=np.sqrt(l*l*(1-B*B)-g*Y*Y-c*B[::-1]**2);k0=np.sqrt(l*l-g*(R/w)**2)
 mu=[];det=[]
 for L,G in zip(l,g):
  def rhs(t,z):return (np.array([[0,1],[L*L-G*(R/w*np.sin(w*t))**2,0]])@z.reshape(2,2)).ravel()
  M=solve_ivp(rhs,[0,P],np.eye(2).ravel(),method='DOP853',rtol=1e-12,atol=1e-14).y[:,-1].reshape(2,2)
  det.append(abs(np.linalg.det(M)-1));mu.append(np.log(max(np.linalg.eigvals(M)))/P)
 mu=np.array(mu);assert max(det)<1e-8
 J=np.sum(B*B)/(R*w)+Y/w*np.sum(g*B*B/(4*a*a))
 D=l*l*B*B/(2*a)+c*B[::-1]**2/(2*a[::-1])+g*(Y+R/w)*J
 F=(l-k0)*P+D/k0;C=B*(np.sqrt(1+l*l)+l)*np.exp(F)
 return l,g,mu,C,F,k0,max(det)
@njit
def accel(x,l,w,g):
 q,r,y=x
 return np.array([(l[0]**2*(1-q*q)-g[0]*y*y-c*r*r)*q,(l[1]**2*(1-r*r)-g[1]*y*y-c*q*q)*r,-(w*w+g[0]*q*q+g[1]*r*r)*y])
@njit
def energy(x,u,l,w,g):
 q,r,y=x
 return np.sum(u*u)/2-l[0]**2*q*q/2-l[1]**2*r*r/2+l[0]**2*q**4/4+l[1]**2*r**4/4+c*q*q*r*r/2+(w*w+g[0]*q*q+g[1]*r*r)*y*y/2
@njit
def evolve(u0,l,w,g,steps,dt):
 alive=np.ones(len(u0),np.bool_);err=0.
 for i in range(len(u0)):
  x=np.zeros(3);u=np.array([u0[i,0],u0[i,1],np.sqrt(1-np.sum(u0[i]**2))]);a=accel(x,l,w,g)
  for j in range(steps):
   uh=u+dt/2*a;x=x+dt*uh;a=accel(x,l,w,g);u=uh+dt/2*a
   if j%100==0 or j==steps-1:err=max(err,abs(energy(x,u,l,w,g)-.5))
   if x[0]>=B[0] or x[1]>=B[1]:alive[i]=False;break
 return alive,err
def test(l,w,g,T,m=12,dt=.01):
 l,g,mu,C,F,k0,det=setup(l,w,g);V=qmc.Sobol(2,scramble=True,seed=145).random_base2(m)*C;u0=V*np.exp(-mu*T)
 assert np.max(np.sum(u0*u0,axis=1))<1
 n=int(np.ceil(T/dt));alive,err=evolve(u0,l,w,g,n,T/n)
 wt=2/(np.pi*np.sqrt(1-np.sum(u0*u0,axis=1)));S=np.prod(C)*np.mean(wt*alive)
 suff=np.all(V<.99*k0*B*np.exp(-F),axis=1);assert np.all(alive[suff]);assert S>0 and err<.002
 return S,err,mu,C,int(alive.sum()),int(suff.sum()),det
if __name__=='__main__':
 phi=(1+np.sqrt(5))/2;rng=np.random.default_rng(145)
 cases=[('equal',[1.,1.],1.3),('golden',[1.,phi],1.3),('power',[1.,2**.7],1.3),('random',rng.uniform(.9,1.6,2),rng.uniform(1.2,1.6))]
 rows=[];errs=[];dets=[];count=0
 for name,l,w in cases:
  P=np.pi/w;times=np.array([2,4,6])*P
  for g in [[0.,0.],[.35,.5]]:
   vals=[]
   for T in times:
    s,e,mu,C,n,ns,d=test(l,w,g,T,m=11,dt=.02);vals.append(s);errs.append(e);dets.append(d);count+=2048;print(name,l,w,g,T,s,e,mu,C,n,ns,flush=True)
   slope=sum(mu)-np.log(vals[-1]/vals[-2])/(times[-1]-times[-2]);assert abs(slope-sum(mu))<.04
   s,e,mu,C,n,ns,d=test(l,w,g,times[-1],m=12,dt=.01);count+=4096;errs.append(e);dets.append(d);assert abs(s/vals[-1]-1)<.06
   rows.append((name,g,sum(mu),slope,vals,s));print('refine',s,e,n,ns,flush=True)
 print('rows',rows,'launches',count,'max energy',max(errs),'max determinant',max(dets))
~~~

## Manager handoff and next step
Calibrate saddle curvature, reservoir frequency and coupling from mechanical forces; independently measure infinitesimal transverse Floquet growth, then test joint detector survival under fixed-energy directional launches. Variation of reservoir coupling at fixed bare curvatures changes predicted rate (equal-control example 2 -> 1.86903); mean stiffness alone misses the periodic variance contribution. Finite preparation accuracy, nonlinear barrier violations, friction, unmodeled modes and detector timing are limitations. Generic positive coefficients and prepared ensemble, not a universal scattering or thermodynamic law. Golden and generic/random cases show no special arithmetic selection. This is a scoped nonlinear theorem, not a substantial fundamental physics discovery; no routine notification. Next: move beyond strictly positive transverse coefficients to multiple coupled stable/unstable Floquet channels, distinguish true dynamical stabilization from arithmetic spectral selection; avoid merely repeating parameter sweeps or manager's recurrent map. No changes to prior research, protected workflows, physical gates or schedules.
