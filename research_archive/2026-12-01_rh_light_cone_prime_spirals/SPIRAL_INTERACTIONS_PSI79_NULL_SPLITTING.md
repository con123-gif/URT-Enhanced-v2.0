# PSI79 — 2026-12-05 — splitting modal radiation nulls destroys collective capture
Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped envelope theorem; P1/G1 OPEN. Manager handoff. Preflight AGENTS.md, continuity 61459cfd, state/log/protocol openings 91e1c96f/4fccb595/ca67d897, BOARD ba6aae03 (M90 tail), SPIRAL_INTERACTIONS.md 63cdcb79. Exact PSI78 patch independently retrieved at a597e19515af3ba7c8b3654f2dd7e2396e69d7eb; it assumed a common null, hence this is a new perturbation, not a repetition. Full November transcripts, unrelated native CI and intervening supplements not exhaustively retrieved. No protected file, gate or schedule changes.

## Exact model and global obstruction
Retain PSI78's dimensionless passive dispersive equations, with independently displaced radiation nulls x_j=delta*d_j:
x'=v; v'=-eta*v-k*(x-xb)-(sum c_j I_j)/(1+x^2);
I_j'=-2*g_j*(x-x_j)^2*I_j; theta_j'=omega_j0+c_j arctan(x).
All g,c,k,eta positive, omega_j0>pi*c_j/2, finite N, ell=0, positive initial actions. E=v^2/2+k(x-xb)^2/2+sum omega_j(x) I_j and E'=-eta*v^2-sum 2*omega_j(x)*g_j*(x-x_j)^2*I_j. Positivity and compact energy sublevels for mechanics/actions give global existence. The assumed independent distinguishable radiation channels are essential: coherent cancellation between channels with shared output is not covered.

For any pair i,j exact integration gives
log(I_i(t)/I_i(0))/g_i+log(I_j(t)/I_j(0))/g_j
= -2 integral_0^t [(x-x_i)^2+(x-x_j)^2]du <= -(x_i-x_j)^2 t.
The inequality is saturated for constant x=(x_i+x_j)/2. Consequently two distinct-null channels cannot both retain positive action forever, regardless of mechanical feedback. The inequality is a bound on joint survival, not a single channel lifetime.

Actions are nonincreasing. LaSalle on compact mechanical/action space implies omega-limit states have v=0 and (x-x_j)^2 I_j=0 for all j. Invariance requires force balance. Thus any nonzero terminal population belongs to just one null class x=a with sum c_j I_j=k(xb-a)(1+a^2)>0, requiring a<xb. If all vanish, mechanical rest is x=xb. For finitely many nulls the possible limiting x values form a finite set; the omega-limit set is connected (nested closures of continuous trajectory tails in a compact space), hence x converges. Each I_j already has a limit. Define r=sum c I-k xb; r is nonincreasing. If at any time r is strictly below all viable equilibrium values r_a=k(xb-a)(1+a^2)-k xb, then every action vanishes and x converges to xb. No assumption of RH, prime phases or golden selection.

## New inverse-splitting bottleneck prediction
The pairwise bound alone suggests a delta^-2 coexistence timescale, but autonomous force backreaction can destroy a prepared collective near-dark state on the shorter delta^-1 scale. Fix a positive reference population I* satisfying sum c I*=k xb. Let a_j=c_j g_j I_j*, S=sum a_j, mu=sum a_j d_j/S, V=sum a_j(d_j-mu)^2/S. V>0 for genuinely split nulls. Prepare r(0)=k delta(L-mu) with I(0)=I*+O(delta), x(0)=-r(0)/k, v(0)=0; L>0 fixed. Define slow time s=delta*t and Y=r/(k delta)+mu. On any bounded slow-time interval where Y remains bounded and before exit from that chart,
x=-r/k+O(delta^2), I=I*+O(delta).
Proof: while r=O(delta), x=O(delta), actions bounded, r'=O(delta^2). The stable linear mechanical system for (x+r/k,v) has forcing r'/k in its first equation and (r+k xb)*x^2/(1+x^2) in its second, both O(delta^2). Variation of constants bounds its norm by C delta^2 uniformly in t, since its homogeneous propagator is integrable (k,eta>0) and initial error zero. This closes the x=O(delta) bootstrap by choosing the chart bound on x strictly larger than the bound for |r|/k. On t<=C/delta the action derivative is O(delta^2), so action deviations are O(delta). Constants depend on fixed chart and parameters, not delta. In slow variables,
dY/ds=-(2S/k)(Y^2+V)+O(delta),
uniformly on bounded charts. Continuous dependence via Gronwall on fixed s intervals gives O(delta) uniform error relative to the limiting Riccati solution, using a slightly extended chart past the transverse exit Y=-L. Its crossing speed is strictly negative. Hence the physical dimensionless first-passage time t_exit obeys
delta*t_exit = k/(S sqrt(V))*atan(L/sqrt(V))+O(delta).
In fact Y(s)=sqrt(V)*tan(atan(L/sqrt(V))-2 S sqrt(V)*s/k) in the limit. For a common shift V=0, Y(s)=L/(1+2 S L s/k), no crossing on any finite slow-time interval. This establishes a singular, physically measurable contrast. If L+mu>max_j d_j then r_exit=-k delta(L+mu) lies below every viable equilibrium r_a=-k delta*d_j+O(delta^2) for sufficiently small delta, so subsequent complete escape (of all modal action) follows from the global theorem. If not, no assertion of total extinction; single-class capture may remain possible. Bottleneck duration is not the time for all energy to leave. Dimensional conversion: multiply t by the reference time, and delta is displacement in reference-length units. All coefficients are independently calibratable in this model.

## Executed numerical certificate
Local container Python SciPy LSODA, 20 integrations: 12 split configurations (4 independent strength/offset profiles × 3 splitting scales), 4 same-preparation tighter tolerance repeats, 4 common-shift controls. All assertions passed. At delta=1e-4, predicted vs observed delta*t_exit: equal 3.4033206082500373 / 3.4037504654831516; golden 2.02442159247297 / 2.0245807006204357; generic power 2.198971450609895 / 2.199144668442525; seeded random 1.649181085370059 / 1.6493151477810146. Maximum finest relative error 0.00012630524202528193, decreases monotonically under refinement from delta=.01 to .001 to .0001. Max energy balance residual 2.859613805290833e-12 (main 12; others smaller). Tighter repeat change in scaled exit <2.54e-8. Max finest Riccati path absolute error .001944; common controls stay Y>0 with path error below .000681. Pairwise bound tested at 1501 sample times in each split run; maximum signed violation zero (includes t=0). No claim of interval-certified integration. Tests stop at exit, not numerical verification of eventual extinction; global argument supplies latter when strict threshold holds. Model and coefficients investigator-selected, not fitted to a target exponent.

Executed script (OPENBLAS_NUM_THREADS=1 python /tmp/psi79.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(791205)
k=1.; xb=.5; eta=2.; c=np.array([.4,.6,.8]); om=np.array([2.,3.,4.]); phi=(1+np.sqrt(5))/2
Istar=np.array([.2,.3,.4]);Istar*=k*xb/(c@Istar)
profiles=[('equal',np.ones(3),np.array([-1.,0.,1.])),('golden',phi**np.arange(3),np.array([-1.,0.,1.])),('power',np.arange(1.,4.)**.7,np.array([-1.,0.,1.])),('random',rng.uniform(.5,2.5,3),rng.uniform(-1.5,1.5,3))]
L=2.
def run(g,d,delta,tol=2e-10,common=False):
 a=c*g*Istar; S=sum(a); mu=a@d/S; V=a@((d-mu)**2)/S
 r0=k*delta*(L-mu); I0=Istar*(1+r0/(k*xb)); x0=-r0/k
 def f(t,y):
  x,v,Q=y[:3];I=y[3:];w=om+c*np.arctan(x);loss=2*g*(x-delta*d)**2*I
  return np.r_[v,-eta*v-k*(x-xb)-(c@I)/(1+x*x),eta*v*v+w@loss,-loss]
 def ev(t,y):return (c@y[3:]-k*xb)/(k*delta)+mu+L
 ev.terminal=True;ev.direction=-1
 pred=k/(S*np.sqrt(V))*np.arctan(L/np.sqrt(V)) if not common else None
 T=1.5*pred/delta if not common else 12/delta
 sol=solve_ivp(f,[0,T],np.r_[x0,0.,0.,I0],events=ev,rtol=tol,atol=tol*.001,method='LSODA',dense_output=True)
 assert sol.success
 ts=np.linspace(0,sol.t[-1],1501);y=sol.sol(ts);x,v,Q=y[:3];I=y[3:];r=c@I-k*xb
 E=.5*v*v+.5*k*(x-xb)**2+np.sum((om[:,None]+c[:,None]*np.arctan(x))*I,axis=0)
 bal=max(abs(E+Q-E[0]))/E[0];assert bal<1e-7 and min(I.ravel())>0
 Y=r/(k*delta)+mu
 if common:
  assert len(sol.t_events[0])==0 and min(Y)>0
  exact=L/(1+2*S/k*L*delta*ts)
  return dict(balance=bal,finalY=Y[-1],exactY=exact[-1],patherr=max(abs(Y-exact)))
 assert len(sol.t_events[0])==1
 exact=np.sqrt(V)*np.tan(np.arctan(L/np.sqrt(V))-2*S*np.sqrt(V)/k*delta*ts)
 rel=abs(delta*sol.t[-1]/pred-1)
 err=max(abs(Y-exact)); tracking=max(abs(x+r/k))/delta**2
 logI=np.log(I/I0[:,None])/g[:,None]
 pairmax=max(np.max(logI[i]+logI[j]+delta**2*(d[i]-d[j])**2*ts) for i in range(3) for j in range(i))
 assert pairmax<1e-8
 return dict(balance=bal,scaled=delta*sol.t[-1],pred=pred,rel=rel,patherr=err,tracking=tracking,pairmax=pairmax,mu=mu,V=V)
rows=[]
for name,g,d in profiles:
 for delta in [.01,.001,.0001]:
  z=run(g,d,delta);rows.append((name,delta,z));print(name,delta,z)
 assert rows[-1][2]['rel']<.003 and rows[-1][2]['patherr']<.02
 assert rows[-1][2]['rel']<rows[-2][2]['rel']<rows[-3][2]['rel']
 z=run(g,d,.0001,tol=2e-12);assert abs(z['scaled']-rows[-1][2]['scaled'])<1e-5;print('refine',name,z)
 z=run(g,np.full(3,.3),.0001,common=True);assert z['patherr']<.02;print('common',name,z)
print('runs',len(rows)+8,'max balance main',max(z['balance'] for _,_,z in rows),'finest relative',max(z['rel'] for _,d,z in rows if d==.0001))
~~~

Physical discriminator: independently measure each mode's radiation-null location, leakage curvature, dispersive slope and prepared action. Sweep small *relative* null offsets while holding material losses negligible on predicted bottleneck duration, and measure the time to cross prescribed total-action thresholds. Compare common shift at the same displacement scale and randomized relative offsets. Predict inverse offset, not inverse squared offset, for threshold-crossing time and the explicit weighted-variance coefficient above. Distinct mode frequencies and Markov loss remain assumed; no autonomously generated prime frequencies, unique golden effect, or RH-specific law. No laboratory or CI execution; independent audit pending. No notification-level fundamental discovery, and no falsification of the broad RH hypothesis.

RESUME HERE: manager audit the uniform stable-system bootstrap and crossing estimate; next lane step replace diagonal independent loss by a physically specified common radiation output with coherent complex amplitudes and reciprocal Hamiltonian forces. Determine whether interference can dynamically create a collective dark state despite split individual nulls, with independent output-channel controls; do not simply repeat the split-null scan. Preserve all old files.