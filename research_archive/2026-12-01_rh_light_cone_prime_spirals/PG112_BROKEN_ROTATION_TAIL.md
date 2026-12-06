# P-G112 — Symmetry-breaking control of massless continuum tail
2026-12-06. Finite model experiment + conditional analytic asymptotic. PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff M112+. No fundamental-discovery notification.

Preflight: root AGENTS a45bff80; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, PRIME_GEOMETRY c633efb8, BOARD 3b48bd13 (retain open traction, physics primary). CI summary 115cce3d, run 47634891169 10:06:29 UTC precedes this result. Exact source commits PG97 528b4f0a1a4c7e5711825f8d203960e7be556122; PG108 717f91afb6a7d2aa891b26c5a8fc439cdf0221f6; PG110 db394a012a315f6b92192c6769a3bf28bad542db; PG111 86ce7acfded684099e7bdc6c0e5782d57e9e9b53. PG111 derived rotational threshold solution and native 1/t tail but did not execute time controls. Current session fills those controls, not a fresh fitted resonance. Full historical transcripts and exhaustive old ledgers not retrieved. No old gates, workflows, peer files or schedule edits.

## Conditional analytic prediction; matching radius dependence
Use PG111's static Schur stiffness q and real source overlap vector a, in the normalized order-zero exterior channel. For q>0 the frozen low-frequency model (dimensionless angular frequency w) yields (2/pi) Im G = (a/q)(a/q)^T / [(log(1/w)+C)^2+(pi/2)^2] to leading logarithmic order, C=1/q-log R+log 2-EulerGamma. If q=0 the leading value instead equals aa^T. These are not RH-dependent formulas. For an exact vacuum static annulus R<r<R', solve the zero-frequency order-zero radial equation u=A+B log(r/R), with B=q_R A. Hence q_R'=q_R/(1+q_R log(R'/R)); a_R'=a_R/(1+q_R log(R'/R)) by rescaling the static lift inside R. In the decoupled annulus, the other exterior channels must retain their exact decaying traction; then C and a/q are radius invariant for q nonzero. The actual native exterior is not exactly vacuum (including a noncompact decaying pin), and finite element errors matter, so this is a diagnostic not an exact assertion about native q.

Let f(w)=B/[(log(1/w)+C)^2+(pi/2)^2] with B=(a/q)(a/q)^T, multiplied by a smooth low-frequency cutoff equal to one near zero. Then for each matrix element
integral_0^infty sin(w t) f(w) dw ~ B/[t log^2(t)]
as t -> infinity when B nonzero. Proof: f(0)=0, integrate by parts once to obtain t^-1 integral cos(wt) f'(w) dw. On (0,1/t) replace cos(wt) by 1: error <= O(log^-3 t) since |cos(wt)-1| <= (wt)^2/2 and |f'| <= const/[w log^3(1/w)]. This interval contributes f(1/t). On (1/t,eta) choose fixed small eta so the scalar positive derivative of the model is monotone decreasing; the oscillatory integral is O(f'(1/t)/t)=O(log^-3 t) by integration of the bounded primitive of cos. The smooth cutoff part away from zero contributes O(1/t). The scalar derivation extends entrywise. This proves the frozen threshold model's contribution, not the full native operator tail; transferring it requires uniform derivative bounds for the exact spectral correction and controlling all other thresholds/resonance/bound terms. For q=0 recover the earlier constant-density 1/t model. The crossover is logarithmic and not uniform as q tends to zero. No arithmetic input. A physical symmetry-breaking control changes the projected low-frequency response while scalar-only pins preserve the rotational direction.

## Executed experiment
Local NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Same PG97 background, PG108 regularized hybrid FE with inner=-12, PG110 three unit-mass compact velocity/readout profiles, N=m=3, lambda=.7. Pin break adds pp*(g^2+j^2) in addition to scalar pp*h^2, pp=.12*r^2/(1+(r/2)^2)^2; scalar power and seeded random pins unchanged from PG111. Vacuum calibration unchanged.

10 static reductions (R=24,48; dx=.0125; none,break,power,random,vac) and 50 real-frequency complex solves/150 RHS, w=1e-3,1e-4,1e-6,1e-8,1e-12. All optical identity assertions (<1e-6) passed. Frozen relative discrepancy <=1.372e-4 at w<=1e-4, <=9.93e-8 at w<=1e-6 (actual max there ~2.68e-8; conservative bound). For break:
R24 q=.1161107318754, a=(.33450434,.43970553,-.06430181), 1/q-log R=5.43441449, a/q=(2.88090805,3.78694994,-.55379732).
R48 q=.1085206011860, a=(.30944698,.40676765,-.05948503), 1/q-log R=5.34363920, a/q=(2.85150443,3.74829892,-.54814506).
The annulus-normalized overlaps agree to roughly 1.1% and the intercept differs by .0908, so no exact matching claim. Break G11 imaginary at the five frequencies R24: .082679976,.059166332,.034534832,.022591471,.011814570; R48: .082175660,.058676168,.034150796,.022300529,.011638081. Native R48: .773722822,.773696993,.773519026,.773340094,.772982419. Power/random agree with native to ~2e-7 in those samples. Vacuum R48 ~1.12602469. Native q at R24/R48 .0001045751/.0000251260 (discretization/exterior artifact; do not use fixed finite R to infer native asymptotic). Vacuum q ~1e-11 roundoff.

Independent implicit-midpoint autonomous release, u(0)=0, v(0)=P; 8 configurations x 3 initial velocities =24 completed trajectories to t=320. Measurement W_ij=average[t F_i^T u_j(t)] with sin^2 window weights exactly as PG111; all energy conservation assertions passed, maximum normalized relative discrepancy 1.94e-13. Same grid and material choices as source notes. Three windows [80,120], [160,220], [240,320], all at R360 dx=.05 dt=.2 unless stated. W11:
none .62101865,.51105347,.49515587;
break .02010175,.07763507,.05630331;
power .60763267,.51069861,.49514269;
random .60599579,.51065493,.49514121;
vac .72040511,.72030170,.72028047.
Last window W22/W12/W33:
none .80115034,.62964234,.000106934;
break .09638775,.07363704,.002088522;
power .80113486,.62963084,.000103803;
random .80113279,.62962934,.000103420;
vac 1.93663376,-1.18106709,-1.9077e-9.
Break W11 at R400 dx=.05 dt=.2: .02010175,.07763507,.05630331; at R360 dx=.025 dt=.2: .02071848,.07740746,.05613716; at R360 dx=.05 dt=.1: .01980616,.07749654,.05632531. Last-window W11 reduced ~88.6% by break versus native, robust to these separate controls; vacuum's nonzero tail also agrees with ordinary 2D propagation. The nonmonotone early window is explicitly retained. No claim that the asymptotic exponent was measured at t<=320; other spectrum contributes. Native finest PG111 result .49490648 in last window provides prior comparison.

Illustrative *frozen log model only*, not independent full wave prediction: R48 break q and a[0] as above, Gaussian cutoff exp(-(w/.02)^2), numerical sine integration w in [0,.2] using scipy.integrate.quad(weight='sin',wvar=t,epsabs=1e-12,limit=300). t=100,200,280,1000,1e4,1e5,1e6: t times integral .08601067,.07901889,.06359406,.04720520,.03415040,.02593414,.02034934; leading expression with C retained .07835944,.06879110,.06476251,.05231743,.03735443,.02798676,.02174107. Maximum reported quadrature error 6.79e-13 (not certified). The cutoff .02 is outside tested static accuracy range; do not interpret agreement at t=280 as full physical prediction.

## Reproduction delta (exact operations; packaged extraction not separately rerun)
Extract PG97 background, PG108 form and hybrid assemble (return x,K,M without endpoint slicing, include inner emb), PG110 profiles, PG111 static/ring implementation. Fix inner=-12, N=m=3, lambda=.7, pin break as above. Replace PG111 static frequency list with [1e-3,1e-4,1e-6,1e-8,1e-12]; append print of 1/q-log(R), a/q. Run:
~~~python
for pin in ['none','break','power','random','vac']:
    for R in [24,48]:
        static(R,.0125,pin)
for pin in ['none','break','power','random','vac']:
    ring(360,.05,.2,pin)
for R,dx,dt,pin in [(400,.05,.2,'break'),(360,.025,.2,'break'),(360,.05,.1,'break')]:
    ring(R,dx,dt,pin)
# All ring trajectories to t=320; sample at integer times; use full 3x3 output.
from scipy.integrate import quad
q=.10852060118596919; a=.30944698; R=48
C=1/q-np.log(R)+np.log(2)-np.euler_gamma
def f(w):
    if w==0:return 0.
    return (a/q)**2*np.exp(-(w/.02)**2)/((np.log(1/w)+C)**2+(np.pi/2)**2)
for t in [100,200,280,1000,10000,100000,1000000]:
    v,e=quad(f,0,.2,weight='sin',wvar=t,epsabs=1e-12,limit=300)
    print(t,t*v,(a/q)**2/((np.log(t)+C)**2+(np.pi/2)**2),e)
~~~
Executed standalone combined script used same formulas and operations; no assertion for numerical asymptotic fit. No measured physical values or zeta frequencies entered. Investigator-selected material parameters, perturbation shape and readouts, approximate exterior/origin, finite grids/time, no interval or continuum certification, no laboratory validation. No full-spectrum asymptotic proof. Positive breaking pin changes both threshold and ordinary poles; the time response alone cannot isolate the two contributions. This is a scoped physical-model confirmation of ordinary symmetry and logarithmic 2D scattering, not an autonomous prime hierarchy or fundamental RH law. No notification.

RESUME HERE: Manager can audit annulus running, derivative assumptions and finite-window control. Retire the low-frequency symmetry tail as a direct arithmetic generator absent a distinct independent observable. Next identify the massive threshold contribution and test whether angular-order suppression of its radiation yields the predicted threshold exponent (including coupling to the massless open channel and possible threshold poles); no further routine pin sweeps. Preserve open P1/G1.
