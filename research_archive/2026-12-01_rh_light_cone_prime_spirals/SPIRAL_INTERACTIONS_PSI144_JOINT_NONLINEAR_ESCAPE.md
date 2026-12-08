# PSI144 — joint first-passage survival of reciprocal nonlinear escape channels
2026-12-08. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped theorem and numerical model; P1/G1 OPEN. Preflight AGENTS 8db0201d, continuity 61459cfd, old state/log/protocol read (log 4fccb595), board 540f00d5 (M159 tail), main lane 63cdcb79 (PSI21), PSI143 exact commit 23664a03676df5fae631c9e8b968bf58780a3fec and supplied preceding summaries. Board explicitly assigns many-channel joint escape statistics, distinct from manager's recurrent section. Full historical conversations, all auxiliary records and CI not retrieved; directory listing capped at 1000. No edits to prior work, board, other lanes, physical gates, workflow or schedule. No literature priority claim.

## Independently specified physical model
Two mechanical escape coordinates q1,q2, scaled mass and length units, momenta u1,u2, and an independent harmonic reservoir q3,u3. Autonomous dimensionless Hamiltonian
H=sum_i=1,2 [u_i²/2 - lambda_i² q_i²/2 + lambda_i² q_i^4/4] + g q1² q2²/2 + (u3²+q3²)/2.
All terms have consistent energy units after restoring common mass/length/time scales. lambda_i are positive calibrated inverse-time saddle curvatures in those units, g is a reciprocal quartic stiffness, g>=0. The potential is bounded below; no driving or damping. The equations are q_i'=u_i, u_i'=(lambda_i²(1-q_i²)-g q_j²)q_i, q3'=u3,u3'=-q3. Exact H conservation follows by Hamilton's equations. Each escape channel alone has E_i'= -g q_i u_i q_j²; the interaction energy derivative cancels both terms. Not a model of a specific material; ideal nonlinear mechanical springs in a two-coordinate saddle and an uncoupled energy reservoir. All q start at zero; u on a uniform sphere of radius R (fixed total launch energy R²/2). This is a prepared isotropic directional ensemble, not a stationary invariant distribution in the full phase space. By reflection symmetries use |u1|,|u2|. Define tau_i as first crossing of |q_i|=b_i, 0<b_i<1. Observable joint survival S(t)=P(tau_1>t AND tau_2>t), i.e. neither detector has triggered. No primes, zeta, logarithmic time or golden ratio enters the general equations. Coupled initial momentum correlations arise from fixed total energy, not independent ensembles.

## Exact joint exponent
Assume a_i²=lambda_i²(1-b_i²)-g b_j²>0. Until either detector triggers, q_i>=0, u_i>=0, and a_i² q_i <= q_i'' <= lambda_i² q_i. Initial zero velocities are allowed and keep that coordinate zero. For positive launches, multiply by q_i' and integrate: u_i(0)²+a_i² q_i² <= q_i'² <= u_i(0)²+lambda_i² q_i². Thus q_i' >= a_i q_i and integral_0^t q_i² ds <= b_i²/(2a_i) on joint survivors. Comparison with the linear solution (or positive hyperbolic Duhamel kernel) gives q_i(s)<=u_i(0)sinh(lambda_i s)/lambda_i before first exit. Consequently the rectangle u_i(0)<lambda_i b_i/sinh(lambda_i t) is sufficient for joint survival up to t; first-exit contradiction proves this even for coupled dynamics.

Necessity with the full calibrated saddle rates rather than the weaker a_i: define w_i=q_i'+lambda_i q_i. Then
w_i'=lambda_i w_i - (lambda_i² q_i²+g q_j²) q_i
>= [lambda_i -(lambda_i² q_i²+g q_j²)/lambda_i] w_i.
Integrate using the preceding bounded integrals. For t>=1, joint survival implies u_i(0)<=b_i/t<=b_i, because q_i''>=0. Hence w_i(t)<=b_i(sqrt(1+lambda_i²)+lambda_i), and necessarily
u_i(0)<=C_i exp(-lambda_i t),
C_i=b_i(sqrt(1+lambda_i²)+lambda_i) exp[(lambda_i² b_i²/(2a_i)+g b_j²/(2a_j))/lambda_i].
Here 1 is one fixed time unit; dimensional version chooses a positive reference time and replaces the 1 under the square root by its inverse square. Bounds are uniform in t; no independence assumed.

Folded first-two-coordinate density on the positive quarter-disk of the uniform S² launch sphere is f(u,v)=2/[pi R sqrt(R²-u²-v²)] (sum the two graph Jacobians and four reflections). Continuous and strictly positive at zero; on shrinking rectangles the density tends uniformly to 2/(pi R²). The sufficient and necessary rectangles then give exact two-sided constants times exp[-(lambda_1+lambda_2)t] for sufficiently large t. In particular
lim_(t->infinity) -log S(t)/t = lambda_1+lambda_2.
The quartic coupling changes the observed prefactor without changing the joint exponent within the stated barrier conditions. This proves the exponent only, not convergence of a coupled prefactor, individual escape after the other channel has exited, ergodic trapping, or recurrent survival. Reservoir is physically important for this particular launch ensemble: with just two initial velocities at fixed nonzero total energy, the necessary shrinking rectangle eventually misses the energy circle and joint survival vanishes exactly after a finite time. No distinguished rate 1/2, even though individual launch energy is quadratic. It is an additive local instability law in physical time, not a prime spectrum or RH theorem.

Uncoupled control: exact marginal delay D_i(u)=integral_0^b_i dx/sqrt(u²+lambda_i² x²-lambda_i² x^4/2). Strictly decreasing for u>0; threshold is unique. Its separatrix prefactor follows by subtracting the linear integrand and taking u->0: lambda_i D_i=log(2 lambda_i b_i/u)+integral_0^b_i [(1-x²/2)^(-1/2)-1] dx/x+o(1). The integral equals log[2/(1+sqrt(1-b_i²/2))]. Hence u_i(t) exp(lambda_i t) -> 4 lambda_i b_i/(1+sqrt(1-b_i²/2)), equivalently 4sqrt(2) lambda_i exp(-arcosh(sqrt(2)/b_i)). Exact joint probability obtained by integrating the quarter-disk density over the two independent threshold intervals; they are not statistically independent. These expressions give a non-fitted numerical control.

## Executed experiment
Local Python NumPy/SciPy, vectorized velocity Verlet. 4 curvature pairs x 2 quartic couplings x 3 observation times, 8192 directional integration launches per case, plus 8 refined cases of 16384 launches each; total 327680 launch integrations including stopped trajectories. Same scrambled Sobol seed reused deliberately for paired comparisons. Numerical sampling restricted to the *proved necessary* rectangle in rescaled velocity coordinates, weighting by exact sphere density and Jacobian. It is importance quadrature, not brute-force samples of rare escapes. Only first crossing on discrete integration grid, energy residual sampled every 100 steps and final step, no interpolation or continuous error enclosure. The exact sufficient rectangle was checked with a 0.1% margin. Model parameters chosen independently of arithmetic except deliberate golden and power-law controls. First command hit the 120s execution cap after random g=0 main rows; resumed random g=0 refinement and random g=.4 rows with identical seeds/settings. All completed assertions passed (random g=0 slope assertion evaluated in resumed run). No CI/lab or independent second solver. Max sampled two-channel absolute energy discrepancy 1.41309166e-5; refined max 3.53289093e-6, reservoir analytic. T=4,8,12; scaled S(t) exp[(lambda1+lambda2)t] (rounded):
- equal (1,1): g=0 .828755,.828829,.829025; exact .828402,.828570,.828571; refined .828730. g=.4 .838468,.838581,.838581; refined .838342.
- golden (1,phi): g=0 1.340449,1.340654,1.340940; exact 1.340631,1.340656,1.340656; refined 1.340654. g=.4 1.350506,1.351069,1.351069; refined 1.350260.
- power (1,2^.7): g=0 1.345873,1.346078,1.346366; exact 1.345993,1.346017,1.346017; refined 1.346078. g=.4 1.355451,1.356016,1.356664; refined 1.355043.
- random (1.5134856559993142,.8537186298945392): g=0 1.070171,1.071163,1.071162; exact 1.070251,1.070586,1.070589; refined 1.070554. g=.4 1.080788,1.080844,1.080844; refined 1.081130.
All uncoupled comparisons within 2.5% (asserted deliberately loose sampling tolerance), all finite-window slope errors <.03, all refinements within 2.5%. These finite numerical checks support but do not prove asymptotic results; the analytic rectangle proof does. Coupled prefactor changes are estimates, not exact or rigorous error bars.

Replay (same script; if execution cap, run individual cases separately):
~~~python
import numpy as np
from scipy.stats import qmc
from scipy.integrate import quad
from scipy.optimize import brentq
B=np.array([.5,.6]); R=1.
def setup(l,g):
 l=np.array(l); a=np.sqrt(l*l*(1-B*B)-g*B[::-1]**2)
 C=B*(np.sqrt(1+l*l)+l)*np.exp((l*l*B*B/(2*a)+g*B[::-1]**2/(2*a[::-1]))/l)
 return l,a,C
def test(l,g,T,m=13,dt=.0125,seed=144):
 l,a,C=setup(l,g); xy=qmc.Sobol(2,scramble=True,seed=seed).random_base2(m); V=xy*C; u0=V*np.exp(-l*T)
 assert np.max(np.sum(u0*u0,axis=1))<R*R
 x=np.zeros_like(u0);u=u0.copy();alive=np.ones(len(x),bool);steps=int(np.ceil(T/dt));dt=T/steps
 def acc(x):return (l*l*(1-x*x)-g*x[:,::-1]**2)*x
 def E(x,u):return np.sum(u*u/2-l*l*x*x/2+l*l*x**4/4,axis=1)+g/2*np.prod(x*x,axis=1)
 E0=E(x,u);maxerr=0.
 for j in range(steps):
  ids=np.flatnonzero(alive)
  if not len(ids):break
  xx=x[ids];uu=u[ids];uh=uu+dt/2*acc(xx);xn=xx+dt*uh;un=uh+dt/2*acc(xn)
  x[ids]=xn;u[ids]=un;alive[ids]=np.all(xn<B,axis=1)
  if j%100==0 or j==steps-1:maxerr=max(maxerr,np.max(np.abs(E(x,u)-E0)))
 assert np.all(alive[np.all(V<.999*l*B*np.exp(l*T)/np.sinh(l*T),axis=1)])
 w=2/(np.pi*R*np.sqrt(R*R-np.sum(u0*u0,axis=1)))
 scaled=np.prod(C)*np.mean(w*alive)
 assert scaled>0 and maxerr<1e-4
 return scaled,maxerr,int(alive.sum()),C
def exact(l,T):
 l=np.array(l);thresh=[]
 for b,L in zip(B,l):
  def delay(u):return quad(lambda x:1/np.sqrt(u*u+L*L*x*x-L*L*x**4/2),0,b,epsabs=1e-10,epsrel=1e-10)[0]
  v=brentq(lambda v:delay(v*np.exp(-L*T))-T,1e-6,10,xtol=1e-11)
  thresh.append(v*np.exp(-L*T))
 u,v=thresh
 P=quad(lambda x:2/(np.pi*R)*np.arcsin(v/np.sqrt(R*R-x*x)),0,u,epsabs=1e-20,epsrel=1e-10)[0]
 return P*np.exp(sum(l)*T)
if __name__=='__main__':
 phi=(1+np.sqrt(5))/2;rng=np.random.default_rng(144)
 cases=[('equal',(1,1)),('golden',(1,phi)),('power',(1,2**.7)),('random',tuple(rng.uniform(.8,1.7,2)))]
 errs=[];counts=0;rows=[]
 for name,l in cases:
  for g in [0,.4]:
   vals=[]
   for T in [4.,8.,12.]:
    s,err,n,C=test(l,g,T);errs.append(err);counts+=2**13;vals.append(s)
    ref=exact(l,T) if g==0 else None
    if ref is not None:assert abs(s/ref-1)<.025,(name,g,T,s,ref)
    print(name,l,g,T,'scaled',s,'exact',ref,'survived',n,'C',C,'err',err,flush=True)
   slope=sum(l)-np.log(vals[-1]/vals[-2])/4
   assert abs(slope-sum(l))<.03
   rows.append((name,g,slope,vals))
   s,err,n,_=test(l,g,12.,m=14,dt=.00625,seed=144);errs.append(err);counts+=2**14
   assert abs(s/vals[-1]-1)<.025
   print('refine',name,g,s,err,n,flush=True)
 print('rows',rows,'max energy error',max(errs),'launches',counts,flush=True)
~~~

## Manager handoff / physical test
Use independently measured local saddle curvatures and quartic forces, calibrated fixed energy and angular launch distribution, two physical crossing detectors, and test slope of log joint survival against the sum of independently measured curvature rates. Vary coupling without retuning curvatures, and compare three-coordinate launches against the no-reservoir energy circle. Sampling rare events at large times, finite precision in preparation, friction and coupling to the nominal reservoir are major lab limitations. The uncoupled reservoir is intentionally an ideal ensemble dimension, not a demonstrated thermal bath. No unique arithmetic selection; the golden case is indistinguishable in exponent mechanism from the generic and random controls. The scoped result is an ordinary nonlinear local-instability mechanism, not a substantial new fundamental law or broad decisive falsification. No routine notification. Next: consider dynamically coupled reservoir changing the near-saddle transverse rates (independent linearization/Floquet prediction, flux and conditional phase distribution) rather than more quartic parameter sweeps, while avoiding manager's recurrent return-map lane. Preserve all earlier evidence.
