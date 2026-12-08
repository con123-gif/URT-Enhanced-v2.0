# PSI146 — autonomous rotating saddle: bounded stabilization window and reentrant instability
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped linear theorem and locally executed finite nonlinear certificate. P1/G1 OPEN. Manager handoff. No claim of priority or new fundamental physics; rotating-saddle stabilization is familiar mechanics.

Continuity: AGENTS a45bff80, RESEARCH_STATE 91e1c96f, old log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 0bf57300 (M160 tail), lane SPIRAL_INTERACTIONS 63cdcb79 (PSI21 linear Floquet recurrence), PSI145 commit 77a867b13328375f053223856628ef748b0bc620 exact diff. The main lane contains no rotating-saddle/gyroscopic/Krein terms; auxiliary notes not exhaustively searched, full historical transcripts and independent CI not retrieved. The user redirects this lane away from old Cathedral gates. This directly extends PSI145 beyond positive transverse stiffness and diagonal channels; no edits to other research, board, registry, schedules or protected workflows.

## Model and derivation
Use common mass, length and time units, particle mass one. Let q,p in R², rotor angle theta, rotor canonical momentum h, inertia I>0, quartic confinement k>0, D=diag(-a,b), a,b>0 (squared frequencies), R(theta) rotation, J=[[0,-1],[1,0]]. Autonomous Hamiltonian
H=|p|²/2+q^T R D R^T q/2+k|q|⁴/4+h²/(2I).
K=R D R^T; qdot=p, pdot=-Kq-k|q|²q, thetadot=h/I, hdot=(Jq)·Kq. The torque sign follows from K'=JK-KJ. H is bounded below; L=h+(Jq)·p is exactly conserved from rotational symmetry. The rotating anisotropy is not a prescribed external energy source. q=p=0, h=I Omega is an invariant rotating solution. Rotor backreaction is quadratic in transverse perturbations.

In rotating coordinates x=R^T q, y=R^T p, l=(Jx)·y, fix L. Reduced canonical Hamiltonian H_L=|y|²/2+x^TDx/2+k|x|⁴/4+(L-l)²/(2I). At L=I Omega, its tangent equations xdot=y-Omega Jx, ydot=-Dx-Omega Jy. Equivalently x''+2 Omega J x'+(D-Omega² Id)x=0. Define z=Omega². The exact characteristic polynomial is
lambda⁴+B lambda²+C=0,
B=b-a+2z, C=(a+z)(z-b),
discriminant Delta=B²-4C=(a+b)²+8z(b-a).
All terms dimensionally consistent: B has inverse time², C and Delta inverse time⁴. Floquet period of lab stiffness P=pi/Omega and lab monodromy is -exp(A P), A=[[-Omega J,Id],[-D,-Omega J]]. Thus growth exponent mu=max Re(lambda) in physical time, without re-normalization.

Strictly oscillatory, bounded tangent motion with distinct imaginary frequencies occurs iff B>0,C>0,Delta>0 (both lambda² negative real and distinct). Below z=b, C<0 and there is an unstable real pair. If a<=b, every z>b is strictly oscillatory. If b<a<3b, exact stable interval is b<z<(a+b)²/[8(a-b)], with complex-quartet instability above the upper boundary. To check, zstar-b=(a-3b)²/[8(a-b)], and B at z=b is 3b-a; for a>=3b no open interval satisfies all three inequalities since B(zstar)=(3b-a)(3a-b)/[4(a-b)]<=0. Marginal boundaries are excluded from the boundedness theorem. For a>b, at large z, lambda²=-z+(a-b)/2 ± i sqrt(2z(a-b)-(a+b)²/4); hence mu tends to sqrt((a-b)/2), not zero. Faster rotation is NOT always stabilizing. In the stable band frequencies squared are (B±sqrt(Delta))/2. These are material and speed dependent, not a logarithmic prime spectrum. A gold ratio in a/b is not selected by equations.

Additional analytic discriminators: when z>b, quadratic reduced energy is |y-Omega Jx|²/2+x^T(D-z Id)x/2, with two positive and two negative directions. So tangent oscillatory stability is not an energy-minimum argument, and nonlinear stability cannot be inferred from energy conservation. At the codimension-two point a=3b,z=b, put delta=z-b. Then lambda²=-delta±sqrt(-4b delta). For delta>0, mu²=(sqrt(delta²+4b delta)-delta)/2, so mu~b^(1/4) delta^(1/4); for delta<0, mu²=|delta|+2sqrt(b|delta|), so mu~sqrt(2)b^(1/4)|delta|^(1/4). This quarter-power is a local degeneracy in a dimensional physical growth rate, not the RH line or a universal decay exponent. The cusp prediction is analytic here, not separately numerically tested near the defective point.

## Executed local experiment
Python NumPy/SciPy; 6 stiffness pairs, 4 independently specified rotor speeds each, 24 lab-coordinate tangent monodromy integrations and 48 fully nonlinear reciprocal rotor launches. Equal, positive mean, golden, generic power, seeded random and strong negative stiffness controls. I=k=1 in common units. Fixed L at each launch; no feedback forcing and no prime or zeta numbers in equations. Random seed 146; two amplitudes per common random orientation. Observe 30 stiffness periods in stable cases, or min(30P,5/mu) otherwise; the unstable observation interval uses the independent predicted growth rate to keep amplitudes small. At 301 samples per run compare rotating coordinates divided by input amplitude with independent matrix exponential. This tests finite-time nonlinear approach to tangent dynamics, NOT nonlinear asymptotic first-exit rates or infinite-time stability. No measured data or parameters fitted. Initial attempt failed the fixed absolute matrix discrepancy threshold in strong negative control; used a relative matrix residual normalized by max(1,max|M|) to account for exponentially amplified entries and reran the entire script. This is a numerical criterion change explicitly recorded, not a theorem change. All final assertions passed; no certified interval error or independent lab/CI.

Final output: floquet 24, nonlinear 48, max absolute growth rate discrepancy 1.3389289676979388e-12, max |det M-1| 6.164402321928719e-11, max sampled absolute energy drift 7.549516567451064e-15, angular momentum drift 3.3306690738754696e-15, max normalized tangent deviation 9.543620789182113e-05. For z/b=.5,1.05,1.25,2 the calculated mu rows:
equal: .7071067812,0,0,0;
positive mean a=.6,b=1: .5655120712,0,0,0;
golden a=phi,b=1: .9250266450,0,0,.3249076999;
power a=2^.7,b=1: .9272914765,0,0,.3286834500;
random a=1.9905292448747827,b=.9758091262762698: 1.0579611056,0,.2937351226,.5084602658;
strong negative a=3.5,b=1: 1.5332257040,.5817944657,.7381479309,.8930867483.
Numerical zeros rounded from tiny floating residuals. Upper z thresholds golden 1.38627124297 and power 1.37869746705, random 1.08393969565. Strong negative has no stable interval despite formal Delta zero at 1.0125. At z=2,b=1, the golden control grows with mu=.3249 while equal/positive mean stable. No distinguished arithmetic response.

Replay (final executed code):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
J=np.array([[0.,-1.],[1.,0.]])
I=1.;k=1.;phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(146)
cases=[('equal',1.,1.),('positive_mean',.6,1.),('golden',phi,1.),('power',2**.7,1.),('random',rng.uniform(1.15,2.2),rng.uniform(.9,1.1)),('strong_negative',3.5,1.)]
max_rate=0.;max_det=0.;max_E=0.;max_L=0.;max_dev=0.;runs=0;floq=0
for name,a,b in cases:
 D=np.diag([-a,b]);eye=np.eye(2);zero=np.zeros((2,2));zstar=(a+b)**2/(8*(a-b)) if a>b else np.inf
 for z in [.5*b,1.05*b,1.25*b,2.0*b]:
  w=np.sqrt(z);P=np.pi/w;B=b-a+2*z;C=(a+z)*(z-b)
  roots=np.roots([1.,0.,B,0.,C]);mu=max(roots.real)
  A=np.block([[-w*J,eye],[-D,-w*J]])
  def tangent(t,Z):
   R=np.array([[np.cos(w*t),-np.sin(w*t)],[np.sin(w*t),np.cos(w*t)]])
   return (np.block([[zero,eye],[-R@D@R.T,zero]])@Z.reshape(4,4)).ravel()
  M=solve_ivp(tangent,[0,P],np.eye(4).ravel(),method='DOP853',rtol=2e-12,atol=2e-14).y[:,-1].reshape(4,4);floq+=1
  mu_num=np.log(max(abs(np.linalg.eigvals(M))))/P
  er=abs(mu_num-mu);det=abs(np.linalg.det(M)-1);max_rate=max(max_rate,er);max_det=max(max_det,det)
  assert er<1e-9 and det<1e-9
  relmat=np.max(abs(M+expm(A*P)))/max(1.,np.max(abs(M)));assert relmat<2e-10
  def rhs(t,s):
   q=s[:2];p=s[2:4];theta,h=s[4:];R=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]]);K=R@D@R.T;f=K@q
   return np.r_[p,-f-k*(q@q)*q,h/I,(J@q)@f]
  def obs(s):
   q=s[:2];p=s[2:4];theta=s[4];h=s[5];R=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]]);x=R.T@q
   return p@p/2+x@D@x/2+k*(q@q)**2/4+h*h/(2*I),h+(J@q)@p
  v=rng.normal(size=4);v/=np.linalg.norm(v)
  T=min(30*P,5/mu) if mu>1e-8 else 30*P
  ts=np.linspace(0,T,301);ref=np.array([expm(A*t)@v for t in ts]);devs=[];ampl=[]
  for eps in [1e-5,1e-6]:
   q,p=eps*v[:2],eps*v[2:];h=I*w-(J@q)@p;s0=np.r_[q,p,0.,h]
   sol=solve_ivp(rhs,[0,T],s0,t_eval=ts,method='DOP853',rtol=2e-11,atol=2e-14,max_step=P/10);assert sol.success;runs+=1
   vals=np.array([obs(s) for s in sol.y.T]);err=np.max(abs(vals-vals[0]),axis=0);max_E=max(max_E,err[0]);max_L=max(max_L,err[1]);assert max(err)<1e-8
   zz=[]
   for s in sol.y.T:
    theta=s[4];R=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]]);zz.append(np.r_[R.T@s[:2],R.T@s[2:4]]/eps)
   zz=np.array(zz);dev=np.max(np.linalg.norm(zz-ref,axis=1))/max(np.linalg.norm(ref,axis=1));devs.append(dev);ampl.append(max(np.linalg.norm(zz,axis=1)));max_dev=max(max_dev,dev);assert dev<.005
  print(name,'a,b',a,b,'Omega2',z,'upper',zstar,'mu',mu,'mu_num',mu_num,'T',T,'ampl',ampl,'dev',devs,flush=True)
print('floquet',floq,'nonlinear',runs,'max rate error',max_rate,'max det error',max_det,'max E drift',max_E,'max L drift',max_L,'max normalized tangent deviation',max_dev)
~~~

## Manager handoff / resume
Bench test: suspended two-coordinate oscillator with freely rotating anisotropic stiffness assembly, measure a,b via stationary force-displacement, rotor speed and small transverse perturbation spectrum. At b<a<3b sweep initial rotor momentum across the two predicted thresholds, measuring onset of complex-quartet growth. Equal-curvature and generic power/random stiffness controls, fixed units; no target-zero fits. Finite amplitude, friction, external supports, measurement noise and deviations from ideal stiffness are limitations. No universal energy critical exponent or arithmetic line emerges. This is known-class mechanics with a scoped autonomous extension, not a substantial fundamental discovery; no user notification. Next investigate whether a reciprocal passive load destabilizes the negative-energy oscillatory branch even when total energy including load is conserved, and distinguish this from merely introducing friction or imposing arithmetic. Avoid repeating linear stability parameter sweeps. P1/G1 OPEN. Preserve old work and schedules.
