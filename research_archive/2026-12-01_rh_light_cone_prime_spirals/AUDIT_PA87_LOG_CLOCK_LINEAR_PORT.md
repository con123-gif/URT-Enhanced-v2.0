# PA87 — logarithmic clock audit and finite-winding obstruction from a reciprocal linear radiation port
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped ideal oscillator; P1/G1 OPEN.

Preflight: root AGENTS, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY 61459cfd, AUDIT e667c91f, OBLIGATIONS f1b44be5, BOARD 1b52819e7cb5dc4c2ddc5cd6b5ed421654f8cb4e (M87), PA86 supplement 87b2021b9 (commit 7eb0be0224857a5408161741614c1f26e5d9d00c). CI summary fbc5f9e7, run 47503087239, predates this calculation. Prior M78 tuned rotor, M86/PA86 geometric quartic clock, M87 homogeneous sextic clock with chosen linkage; M87 already anticipated generic lower-order port sensitivity, but no finite-turn theorem or cutoff count was given there. Available conversation history and board consulted; full historical transcripts and auxiliary records not recovered. Targeted literature search for nonlinear quintic restoring force with quadratic damping did not establish priority; no claim of novelty in nonlinear oscillator theory. Separate user-directed RH lane; do not change old gates, workflow, board or other owners' files.

## Independent M87 audit: accept within ideal constraints
m q''+d q² q'+k q^5=0, m,k,d positive, E=m q'^2/2+k q^6/6, outgoing work derivative d q² q'^2. A spring X=bq³ gives k=3 K_s b² and string Y=aq² gives d=4Za². [a]=L^-1, [b]=L^-2, [d]=M/(T L²), [k]=M/(T² L^4), D=d/sqrt(mk) dimensionless. Let v=q'/q³ for q≠0; dv/dt=-(3m v²+d v+k)q²/m, d log|q|/dv=-mv/(3m v²+d v+k). When d²<12mk the denominator is strictly positive. Integrating from rest to negative infinite v gives |q|~C|v|^-1/3 and finite nonzero crossing speed, so finite crossing; across crossing the positive infinite v branch has same C by continuity. At the opposite turning point the acceleration is positive nonzero. Matching equal cutoffs gives log R=lim_L integral_-L^L mv/(3mv²+dv+k) dv=-pi d/(3 sqrt(12mk-d²)). The odd log-derivative contribution vanishes as the cutoff grows. At/above threshold the first negative root (double at equality) prevents passing to -infinity; q'=v q³ with bounded v forbids finite crossing. Scaling gives successive opposite turning intervals multiplied by R^-2; exact log law at events only. Accept; not a stationary spectrum, not universal in D. Chosen mechanical linkage is not derived from spontaneous material selection.

## New result: an arbitrarily weak independent linear radiation port terminates the logarithmic clock
Couple an additional independent semi-infinite string through Y_0=cq, with positive impedance Z_0, no incoming waves. The reduced equation is
 m q''+(gamma+dq²)q'+kq^5=0, gamma=Z_0 c²>0.
Here c is dimensionless, [gamma]=M/T. Both reservoirs are passive and reciprocal, stored energy satisfies E'=-(gamma+dq²)q'^2 and total oscillator+two outgoing fields conserves energy. The linear port is deliberately added as a perturbation/control; not a claim that every apparatus has it. Using a separate string avoids artificial interference terms. No prime, zeta, golden ratio or observed constant is input.

For any rest release at q=A>0, define C=2k/gamma and B=(gamma²/(20mk))^(1/4). If A<=B, the region 0<q<=B, -Cq^5<=q'<=0 is positively invariant (until possible q=0). At q'=0 acceleration=-kq^5/m<0. On q'=-Cq^5 the derivative of F=q'+Cq^5 equals
 q^5[((gamma+dq²)C-k)/m -5 C² q^4] >=0.
At q=B the velocity is nonpositive. Comparison with q'=-Cq^5 gives q(t)>0 at every finite t. Thus the motion from a sufficiently small turning point never crosses again. Same reflected argument for negative q. All finite-energy solutions are bounded, and LaSalle on the compact energy sublevel implies convergence to the only invariant subset of E'=0, namely (q,q')=(0,0). Hence even without the next bound, infinite alternating turning points would contradict the wedge, and no infinite log winding survives for any gamma>0. This is an exact singular asymptotic instability in the enlarged constitutive family, not merely a visible departure in finite time.

For d²<12mk there is also a quantitative bound. Compare a perturbed and unperturbed descending half-orbit from the same rest amplitude. With s=A-q increasing and W=q'^2 on the negative-velocity segment, dW/ds=2[k(A-s)^5-(gamma+d(A-s)^2)sqrt(W)]/m. On the common interval W_gamma<=W_0 by scalar comparison: whenever W_gamma>W_0 its derivative difference is nonpositive, so the positive part cannot grow from zero. Thus a perturbed orbit that reaches an opposite turning point has amplitude at most R A; if it fails to cross it has no opposite turn. The perturbed orbit cannot have W>0 at the unperturbed opposite turning coordinate by this inequality. Repeated half-turns shrink amplitudes by at least R, so from initial A0>0 the number N of completed opposite turning intervals satisfies
 N <= max(0, ceil(log(A0/B)/(-log R))).
No floor or bound claimed for phase between events. Define the dimensionless perturbation g=gamma/(sqrt(mk) A0²), and note B/A0=sqrt(g)/20^(1/4). In particular the upper count grows at most logarithmically in 1/g.

Stronger asymptotic count as g->0 at fixed D in (0,sqrt(12)): N/log(1/g) -> 1/(2 |log R|). For any 0<epsilon<R, continuous dependence on the dimensionless damping G=gamma/(sqrt(mk) A²) near zero, and transversality of the opposite turn at G=0, give a fixed delta>0 such that for 0<=G<=delta a half-turn exists and its ratio is >=R-epsilon. Inductively at the jth turning point the amplitude is >=A0(R-epsilon)^j as long as g/(R-epsilon)^(2j)<=delta. This guarantees at least floor(log(delta/g)/(2|log(R-epsilon)|)) half-turns for g small. Divide the lower and upper bounds by log(1/g), then send epsilon down to zero. Thus finite apparent log oscillation trains can become arbitrarily long under a vanishing linear port while never being genuinely asymptotic at any fixed positive port. Noncommuting perturbation and long-time limits. Count slope is material dependent, not arithmetic.

## Local execution
OPENBLAS_NUM_THREADS=1 python /tmp/pa87.py, NumPy/SciPy DOP853, exit 0. Eight dimensionless materials (4 specified, 4 seeded random); zero-port exact-ratio controls, 5 positive g per material at two tolerances, 80 chains/786 integrations total. Each chain reinitializes the exact autonomous reflection-related next half-turn at its measured amplitude; no claim of one uninterrupted high dynamic range trajectory. Stop only if the rest wedge threshold holds or final state lies strictly in the invariant wedge, not just when a finite integration horizon shows no crossing. Assertions include the analytical upper count. Maximum normalized energy+outgoing-work error 8.382283755992148e-11; max relative change in terminal amplitude/time ledger under tolerance refinement 1.830244333866915e-8. Both tolerances returned identical integer counts. Counts at g=1e-1,1e-2,1e-3,1e-4,1e-5:
D=.35: [3,11,21,32,43]; .7: [2,7,12,17,23]; 1.4: [1,4,6,9,11]; 2.4: [0,2,3,4,5]; 1.911737492: [1,2,4,6,7]; 1.460927595: [1,3,6,8,10]; .716589398: [2,7,12,17,22]; 1.290705554: [1,4,7,9,12]. All assertions passed; no interval-certified trajectories, no independent CI replay or lab validation. The stopping time in the code is a certificate time (or last turn when rest threshold suffices), NOT the exact time the motion ceases, which need not be finite.

Exact replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(8712051)
# dimensionless parameters D=d/sqrt(mk), G=gamma/(sqrt(mk)*A^2)
def half(D,G,tol):
 def rhs(t,s):
  q,v,w=s; a=G+D*q*q
  return [v,-q**5-a*v,a*v*v]
 def turn(t,s):return s[1]
 turn.direction=1;turn.terminal=True
 # initial downward motion excludes initial root
 sol=solve_ivp(rhs,[0,120],[1,0,0],events=turn,method='DOP853',rtol=tol,atol=tol*.001,max_step=.2)
 assert sol.success
 err=np.max(abs(3*sol.y[1]**2+sol.y[0]**6+6*sol.y[2]-1))
 assert err<2e-8
 q,v,w=sol.y[:,-1]
 if len(sol.t_events[0]):
  assert q<0
  return -q,sol.t[-1],err
 assert G>0 and q>0 and v<0 and q**4<G*G/20 and v> -2*q**5/G, (D,G,q,v)
 return None,sol.t[-1],err

def chain(D,gamma,tol):
 A=1.;time=0.;n=0;err=0.;calls=0
 while n<200:
  G=gamma/A**2
  if G>=np.sqrt(20):return n,time,A,err,calls
  R,t,e=half(D,G,tol);calls+=1;err=max(err,e)
  time+=t/A**2
  if R is None:return n,time,A,err,calls
  A*=R;n+=1
 raise AssertionError('too many turns')
Ds=[.35,.7,1.4,2.4,*rng.uniform(.4,2.3,4)]
err=ref=0.;calls=0
for D in Ds:
 R=np.exp(-np.pi*D/(3*np.sqrt(12-D*D)))
 r,t,e=half(D,0,2e-10);calls+=1;err=max(err,e);assert abs(r/R-1)<1e-8
 counts=[]
 for g in [1e-1,1e-2,1e-3,1e-4,1e-5]:
  a=chain(D,g,2e-10);b=chain(D,g,2e-12);calls+=a[4]+b[4];err=max(err,a[3],b[3]);assert a[0]==b[0]
  upper=max(0,int(np.ceil(np.log(20**.25/np.sqrt(g))/-np.log(R))));assert a[0]<=upper
  ref=max(ref,abs(a[2]/b[2]-1),abs(a[1]/b[1]-1));counts.append(a[0])
 assert counts==sorted(counts) and counts[0]<counts[-1]
 print(f'D={D:.9f} R={R:.9f} counts={counts}')
print('profiles',len(Ds),'chains',len(Ds)*10,'integrations',calls,'max energy residual',err,'max relative refinement',ref)
assert ref<1e-6
~~~

## Manager handoff and physical test
Calibrate separate outgoing port impedance and displacement derivative, static sextic potential and inertia. Vary only linear-port impedance, measure completed turning count from fixed amplitude, test material-dependent slope against log(1/g) and terminal monotone motion. Distinguish a finite preasymptotic log chirp from indefinite self-similarity. The zero-linear-coupling ideal mechanism remains mathematically valid, but its open region in m,k,d is not an open region in the full allowed port-coupling family. A symmetry would need to forbid every such linear port or otherwise protect the leading order. Positive dissipation does not enforce that protection. Neither the underlying arithmetic spectrum nor RH as a fundamental law established/falsified. This is not a claim of broad physical discovery; no user notification. No direct dispatch, manager may read this note.

RESUME HERE: check whether a specific independently derived symmetry forbids *all* linear radiation couplings while allowing quadratic coupling and sextic restoration; if no such symmetry, test actual radiated waveform rather than event timing. Do not claim generic failure of every nonlinear wave geometry from this counterexample. Existing research, physical gates, workflows, schedules untouched.
