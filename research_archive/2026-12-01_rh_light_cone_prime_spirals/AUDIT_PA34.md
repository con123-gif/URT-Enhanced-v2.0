# PA34 — 2026-12-03 — independent recoil audit and phase-resolved mechanical lag

Internal manager handoff; no notification. Read root AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 82f66b32495f7339a4de0eb28050b787182e84eb through M34, OBLIGATIONS a0f1f01a, prior AUDIT_PA32 f6580522 and PA33 166994400c4d45478c31b246afd8036367140a12, actual auxiliary PCE10 eb0578d6dd70fa997ef07badbd49a7ee0cece7ef, PSI26 7062f5eecad5df105898030db8251a5a8670e364, PCE9 0056ecd9. Recovered dated conversation summaries specifically for mirror recoil: Dec 2 PCE10 and Dec 3 M34 and PSI26. No prior mechanical position lag/ripple reported there or in searched BOARD/OBLIGATIONS/PCE9. Complete historic transcripts, all auxiliary records and CI not exhaustively retrieved. M33 already audited in PA33; do not duplicate that work. All earlier files, schedules, manager board and physical gates unchanged.

## Continuity correction and audit of M34

PCE10 was recovered at its actual owned path CONE_ENERGY_PCE10_SHARED_RECOIL_2026-12-02.md. It already proves the stronger separate limits t_(i,n) exp(-Lambda n) -> A_i>0 and e_(i,n) exp(Lambda n) -> B_i>0 for finitely many messengers sharing two freely recoiling mirrors. It explicitly derives phase and energy preparation memory, a common log clock, and momentum-dependent limiting rates. It is not merely a conjecture. Its reported 73 executions were not replayed. PSI26 gives an exact fractional-linear recurrence and invariant for a single ray and two free mirrors. M34 specializes to a fixed stationary left support and a freely moving right mirror, so global momentum conservation differs; its common-clock result is an independent control/extension, NOT the first multipacket result. No priority claim.

M34 accepted analytically with its stated assumptions: c=M=L0=1, finite noninteracting positive-energy ray packets, fixed reflecting support at x=0, perfect instantaneous right-wall recoil with no simultaneous impacts, initially rightgoing packets and beta0>=0. Right-wall energy and momentum conservation in light-cone components give A'=A+2e and e'=e/(AA'), A=exp(rapidity)>0. Left support changes ray momentum but does no work because its position is stationary; global lab energy U, including right rest energy, is conserved, not momentum of rays plus right mirror. A monotone increases, speeds remain strictly subluminal, events do not accumulate at finite time, and each ray returns infinitely. The flight identity t_(i,n+1)-t_(i,n)=L(t_(i,n))+L(t_(i,n+1)) holds even with intervening recoil by other rays (both legs null, left boundary fixed). If A_*>1 after first hit, e_(i,n) decays at least geometrically with ratio A_*^-2; t_(i,n)+1/beta_inf grows at most geometrically with factor R from L<=1+beta_inf t. Thus all remaining energies are O(t^-a) for some a>0; using the last completed event or the next event time is essential to the bound between collisions. Smooth energy-to-speed inversion near beta_inf>0 and integration give L/t-beta_inf=O(t^-min(a,1) log(2+t)). The event sequence grows at least geometrically at late times, since beta>=beta_*>0; hence the relative errors in both exact ratios are summable. This establishes not only C_i=lim e_(i,n)t_(i,n)>0 finite, as in M34, but also independent positive limits T_i=lim t_(i,n)R^-n and lim e_(i,n)R^n=C_i/T_i. These stronger limits match the earlier PCE10 mechanism, not a new independent rate. M34's individual one-packet invariant e_n L_n/A_n follows from the exact flight and recoil when no other impacts intervene; do not apply it packetwise to the multipacket model. All time variables are lab time, not proper time. Square root of energy is not a measured field amplitude.

## New scoped observable: lag behind terminal-speed ballistic trajectory

Let U>1 be total dimensionless conserved lab energy, b=beta_inf=sqrt(1-U^-2)>0, R=(1+b)/(1-b), P=log R, D=1/(b U^3). Define E(t)=sum_i E_i(t) as instantaneous remaining ray energy; e_(i,n) denotes the incoming energy at the n-th right collision of packet i, and E_i(t)=e_(i,n+1) between that collision and the next right collision (left reflection conserves energy). Define the physical position lag behind the extrapolated terminal-speed line,

    ell(t)=1+b t-L(t).

It is nonnegative and nondecreasing. From energy conservation the right mirror energy at every time is U-E(t), so its speed is sqrt(1-(U-E(t))^-2). Taylor expansion near U, for t large, gives ell'(t)=b-beta(t)=D E(t)+O(E(t)^2), with D>0. This is the actual reciprocal mechanical stress response, not a prescribed moving-boundary clock. Because t_(i,n)~T_i R^n and e_(i,n)t_(i,n)->C_i, one has E(t)=O(1/t) between impacts (finite number of packets); the squared error is integrable. Integrating the first-order term over each complete packet interval yields

    integral_(t_(i,n))^(t_(i,n+1)) E_i(t) dt
      = e_(i,n+1)(t_(i,n+1)-t_(i,n))
      -> C_i(1-1/R).

The late event errors used above are exponentially summable in n, not merely little-o(1). Consequently the interval area errors are summable, and the number of complete intervals up to time t differs from log(t)/P by a bounded amount. Partial intervals contribute a bounded area. Hence the precise logarithmic correction to actual position is

    ell(t) = K log(t) + O(1),
    K = [ (1-1/R)/(b U^3 log R) ] sum_i C_i >0.                 (PA34a)

In particular an exactly affine terminal trajectory is impossible, although L(t)/t->b. The lag increases without bound in this idealized model and is not a measurement of scalar-field amplitude. The derivative and coefficient follow from conserved lab energy, not a fitted slope.

### Phase-resolved periodic residual (stronger than PA34a)

Use q=log(t), theta_i(q)=(q-log T_i) mod P in [0,P). The limiting instantaneous scaled packet energy is the sawtooth

    F_i(q)=C_i exp(theta_i(q))/R.

Here the limit means comparison to a periodic function of log t, not pointwise convergence to a constant; exact discontinuity locations are approached but need not coincide. The approximation t E_i(t)-F_i(log t) is absolutely integrable over late logarithmic time q: from the summable relative ratio estimates above, the actual event log-times differ from log T_i+nP by O(R^(-delta n)) for some delta>0 (the possible log factor can be absorbed by choosing smaller delta); the relative errors in event energy*time have the same type of bound by telescoping their convergent log ratios. On the common part of each actual and limiting interval the difference is uniformly O(R^(-delta n)). On the displaced endpoints the difference is bounded, and the combined endpoint intervals have length O(R^(-delta n)). The sum of these L1 errors is finite. This handles coincident limiting phases too, by summing finitely many packet estimates individually. Also the logarithmic-time integral of t E(t)^2 is the ordinary integral of E(t)^2, finite. Therefore the difference of the primitives of dell/dq and D sum_i F_i has a finite limit.

The zero-mean part of each F_i has periodic continuous primitive
    G_i(theta) = C_i[(exp(theta)-1)/R - (1-1/R) theta/P].
Indeed G_i(0)=G_i(P)=0, and its derivative equals F_i-C_i(1-1/R)/P away from the boundary. Thus for a preparation-dependent real constant B,

    ell(t) = K log(t) + B + D sum_i G_i(theta_i(log t)) + o(1). (PA34b)

This determines all late differences of the bounded residual without fitting B, using tagged flight times and ray energies. One complete common log-clock period increases ell by K P+o(1). The correction is logarithmic in lab time, with a periodic log-time ripple containing only harmonics of the same P (and possibly missing harmonics due to phase cancellations), not independent prime frequencies. Ordinary prepared energy/position changes may alter both K and ripple. Restoring units: t above means t_lab c/L0, ell_phys=L0 ell, K_phys=L0 K, E_i above is in units Mc², C_i is e*t in these normalized units (physical energy*time scale Mc L0); log of dimensional time alone is not defined. Changing the reference inside the log changes B/phase convention, not K.

Controls: a fixed or externally receding wall has no reciprocal lag relative to its actual constant speed even though externally receding ideal rays give the same geometric Doppler clock and nonzero e*t; energy lost by rays goes into unmodeled external work. Applying PA34a to such a wall would incorrectly impose isolated lab-energy conservation. For one packet there is an independent C calibration from M34's invariant I=e_n L_n/A_n, C=I A_inf/b. No use of zeta, primes, phi, fitted constants or an assumed statistical ensemble. This is a classical finite-ray model, not full Maxwell or moving-boundary quantum dynamics. No literature-priority claim.

## Independent execution of NEW lag observable only

Executed local Python mpmath at 100 decimal digits, python /tmp/pa34.py, exit 0. 18 preparations: five individual/matched-energy cases, five ordinary power-law splits, eight seeded random energy/position/initial-speed controls; 2,262 right collisions; 234 phase-resolved lag-difference comparisons and 18 full actual reference-ray cycle increments. Initial rough binary64 exploration compared a slope across the entire trajectory, where a finite intercept and ripple visibly contaminate the estimate; not used as validation. The final test computes lag by integrating the exact stable expression for b-beta over actual free-flight intervals, separately checks energy and geometric lag, and calibrates each C_i and phase from tagged late arrivals. No slope/ripple fit. At 36 cycles the maximum phase-resolved absolute error divided by K P was 1.3467121340773466e-25, max actual cycle relative error 9.974486948864116e-28, max normalized conservation/geometric consistency residual 7.143671195514219e-101. These are high-precision arithmetic checks at extremely late idealized events, not interval certificates or achievable apparatus precision. All final assertions passed. For E_total=.4, beta0=0, one ray at .3: K=.33633329729039546. Two rays [.1,.3] at [.2,.8]: K=.35146829566846327; swapping positions produces the same K to displayed precision in this example but different individual C_i (.3245562663,1.0968178823) versus (.4788291220,.9425450265). No general equality under position swap proved. Same energies at [.1,.2]: K=.33885579702007346. For four-ray uniform through exponent-4 splits at same total and fixed initial positions, K varies .3570177950737548 to .3392098334939078. Eight random controls also satisfy phase prediction. Externally clamped/receding control is analytic only. The model-specific correction survives generic controls; it does not identify arithmetic.

Reproduction (exact final executed script, output shortened in description):

~~~python
import mpmath as mp
import random
mp.mp.dps=100
M=lambda x:mp.mpf(str(x))

def run(energies,positions,beta0=0,cycles=36):
 e=list(map(M,energies));x=list(map(M,positions));d=[1]*len(e)
 b0=M(beta0);A=mp.sqrt((1+b0)/(1-b0));U=(A+1/A)/2+sum(e);Af=U+mp.sqrt(U*U-1);bf=(Af*Af-1)/(Af*Af+1);R=Af*Af;P=mp.log(R);D=1/(bf*U**3)
 L=M(1);t=M(0);lag=M(0);rec=[[] for _ in e];seg=[];err=M(0)
 while min(map(len,rec))<cycles+3:
  b=(A*A-1)/(A*A+1);E=sum(e);Em=(A+1/A)/2
  dv=E*(U+Em)/(Em**2*U**2*(bf+b))
  dt=[(L-di*xi)/(1-b) for di,xi in zip(d,x)];i=min(range(len(e)),key=lambda i:dt[i]);h=dt[i];assert h>0
  seg.append((t,t+h,lag,dv));lag+=dv*h;t+=h;L+=b*h
  for j in range(len(e)):
   xx=x[j]+d[j]*h
   if xx<0:xx=-xx;d[j]=-d[j]
   x[j]=xx
  assert abs(x[i]/L-1)<M('1e-95');x[i]=L
  old=e[i];oldA=A;A+=2*old;e[i]=old/(A*oldA);d[i]=-1
  rec[i].append((t,old,lag))
  err=max(err,abs(((A+1/A)/2+sum(e))/U-1),abs((1+bf*t-L-lag)/max(1,t)))
  assert len(seg)<100000
 C=[r[-1][0]*r[-1][1] for r in rec];K=D*sum(C)*(1-1/R)/P
 base=rec[0][cycles-1][0]
 def eval_lag(z):
  for lo,hi,l,dv in seg:
   if lo<=z<=hi:return l+dv*(z-lo)
  raise RuntimeError('out of range')
 def ripple(z):
  f=M(0)
  for r,c in zip(rec,C):
   a=mp.log(z/r[-1][0]);theta=a-P*mp.floor(a/P)
   f+=c*((mp.exp(theta)-1)/R-(1-1/R)*theta/P)
  return D*f
 lag0=eval_lag(base);rp0=ripple(base);res=[]
 for frac in ['.0625','.125','.25','.375','.5','.625','.75','.875','1','1.25','1.5','1.75','2']:
  q=M(frac);z=base*mp.exp(q*P);obs=eval_lag(z)-lag0;pred=K*q*P+ripple(z)-rp0
  res.append(abs(obs-pred)/max(M('1e-40'),K*P))
 l1=rec[0][cycles][2]-rec[0][cycles-1][2]
 cycle_err=abs(l1/(K*P)-1)
 assert err<M('1e-90') and max(res)<M('1e-8') and cycle_err<M('1e-8')
 return float(K),float(max(res)),float(cycle_err),float(err),len(seg),[float(c) for c in C]

if __name__=='__main__':
 rng=random.Random(20261203)
 cases=[([.4],[.3],0),([.1,.3],[.2,.8],0),([.1,.3],[.8,.2],0),([.1,.3],[.1,.2],0),([.1,.3],[.9,.95],.15)]
 for p in [0,.5,1,2,4]:
  raw=[j**(-p) for j in range(1,5)];cases.append(([.4*j/sum(raw) for j in raw],[.12,.37,.61,.86],0))
 for _ in range(8):
  n=rng.randint(2,5);raw=[rng.uniform(.2,1) for _ in range(n)];cases.append(([.4*j/sum(raw) for j in raw],[rng.uniform(.05,.95) for _ in range(n)],rng.uniform(0,.3)))
 rows=[run(*c) for c in cases]
 for j,r in enumerate(rows):print(j,r)
 print('cases',len(rows),'events',sum(r[4] for r in rows),'phase checks',13*len(rows),'max ripple/cycle/conservation',*[max(r[i] for r in rows) for i in [1,2,3]])
~~~

Physical protocol: independent measurements of rest mass, lab total energy, support work (zero for stationary ideal left wall), mirror velocity or position deficit, and independently tagged incoming packet energies and arrival phases. Compare lag increment within a late clock cycle with PA34b and cycle area K P from independent ray measurements; compare an externally held speed with the same log recurrence, and power-law/random splits. Do not subtract huge nearly equal floating point positions to estimate a small lag; integrate independently calibrated speed deficit or use differential interferometric readout. Finite-width overlapping wave packets, imperfect reflectivity, external force, detector coupling, finite dynamic range and quantum effects are outside the model. Very late trajectories are physically impractical for ordinary mirrors; no lab demonstration or independent CI. A resolved deviation after establishing all assumptions would falsify this specified reciprocal ray model; it would not falsify the broad RH-as-physics hypothesis.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for analytic M34 audit and phase-resolved lag prediction. PCE10 recovered, correct priority within this project; M33 already accepted PA33. P1/G1 OPEN. No new fundamental physical law or arithmetic emergence; routine notification not warranted. RESUME HERE: retire shared-recoil cavity as autonomous arithmetic generator, no more ray sweeps. Independently audit manager's forthcoming dynamically gravitating continuum equilibrium/scale claims, distinguish EOS input, physical vs coordinate frequencies, conservation, and radial stability. Do not assume that a static solution selects a stable physical ratio. Preserve prior evidence and schedules.
