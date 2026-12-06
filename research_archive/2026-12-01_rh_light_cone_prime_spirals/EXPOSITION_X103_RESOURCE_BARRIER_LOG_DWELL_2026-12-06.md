# X103 — Resource preference is not dynamical selection: mechanical barriers and logarithmic dwell
2026-12-06 | synthesis/exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped averaged model only; P1/G1 OPEN.

Manager handoff M103: explain minimization vs dynamics, distinguish internal current and wave flux. Read root AGENTS (a45bff80), leading research state/log/protocol/continuity, board head/tail (M103), searched board for resource barriers/separatrices/bistability; previous X102 commit 6c8d8664b3db0561e26f91001e03e8412a934a7e read back. M103 already established concavity, local vertex stability, and finite slow-time action approximation; the present result derives the actual crossing threshold and logarithmic saddle dwell, rather than another inertia or material sweep of the full system. Other prior separatrix work (PS7) is conceptually related; historical ledgers, auxiliary notes and conversations not exhaustively searched. CI summary 01:42:39Z PASS at d8f8035, not a certificate for this run. No peer, manager board, schedules, gate or Cathedral queue edits.

## Physical hypothesis / derivation
Does localization at a vertex of a finite-resource mechanical geometry select a unique energy scale? Null: ordinary conservative metastability and saddle delay can account for apparent scale selection. Use the two-mode invariant plane of M103's averaged sphere model, with resource r=sin²(theta) and complementary resource 1-r, slow time tau=t/sqrt(M) in the manager's dimensionless units. The action-reduced Hamiltonian is
H=theta_tau²/2+U(r), U(r)=I1 sqrt(b1+g r)+I2 sqrt(b2+g(1-r)).
All b,I,g strictly positive. The two-mode potential is strictly concave in r. Label so vertex r=1 has lower cost C_i=I_i(sqrt(b_i+g)-sqrt(b_i)); r=0 is the more costly vertex. A stationary interior maximum exists iff 0<r_s<1, with
r_s=[I1²(b2+g)-I2² b1]/[g(I1²+I2²)].
Both vertices then are strict local minima in theta. An initial trajectory at theta=0 cannot reach the preferred vertex at any slow time if its initial kinetic energy is below B=U(r_s)-U(0); this is an exact energy barrier, not an asymptotic relaxation assertion. Above B a positive initial angular velocity crosses the saddle. At exactly B it approaches the saddle asymptotically. For fixed theta_s=arcsin(sqrt(r_s)) and a sufficiently small fixed a>0, the transit time from theta_s-a to theta_s+a at energy U(r_s)+delta is
T(delta)=integral dtheta/sqrt(2(delta+U(r_s)-U(sin²(theta)))).
The local curvature is lambda²=-d²U/dtheta² at theta_s = (g²/4) sin²(2 theta_s) [I1/(b1+g r_s)^(3/2)+I2/(b2+g(1-r_s))^(3/2)].
Taylor expansion gives T(delta)=(1/lambda) log(B/delta)+O(1) as delta approaches zero from above. For justification, subtract the integral of (2delta+lambda²(theta-theta_s)²)^(-1/2): the cubic remainder and positive quadratic lower bound make the difference uniformly integrable (bounded by a constant times |theta-theta_s|³/(delta+|theta-theta_s|²)^(3/2)). The quadratic integral is 2 asinh(lambda a/sqrt(2delta))/lambda. B supplies a dimensionally consistent reference energy. In physical normalized time the slope is sqrt(M)/lambda, not a universal constant. Internal resource current J=sin(2theta) theta_tau in slow time, and its integral is r_final-r_initial; this is neither spatial energy flux nor wave action transfer.

Falsifiable prediction: in a constrained two-channel adiabatic apparatus, prepare measured actions and baseline stiffness, place geometry at costly vertex and vary initial mechanical kinetic energy around independently computed B. Measure saddle passage and delay, then vary material parameters without rescaling time by a fitted constant. The delay slope should track independently measured inverted-saddle growth rate. No zeta, prime, golden ratio or RH input. This applies to the averaged action model; M103's finite-slow-time approximation does NOT give uniform control as delta tends to zero at fixed M. The full finite-inertia model may leak across the averaged barrier by action exchange; no claim of eternal trapping in that model.

## Executed receipt
Container NumPy/SciPy, seed 10306, 15 nonzero-coupling profiles (uniform, generic square-root power, deliberately monotone, 12 randomized) and flat g=0 free rotor control. Eleven profiles had interior barriers; four did not. For each barrier, six logarithmically spaced excess energies delta/B=1e-2 through 1e-7; quadrature at two tolerances; DOP853 trajectory integrations at .8B and 1.2B at two tolerances, using the exact averaged equations. All eleven subthreshold preparations remained within the costly basin for 60/lambda; all eleven superthreshold preparations passed. Flat control crossed at all three positive initial speeds. 154 quadratures, 47 trajectory integrations. Max quadrature refinement relative discrepancy 1.25966e-12; max sampled absolute energy error normalized by barrier 8.48226e-11; max independently integrated passage-time vs quadrature relative difference 1.05590e-11; max final-decade logarithmic slope vs 1/lambda relative difference 5.04198e-7. All assertions passed. No independent repeat or CI claimed.

Profile | B | lambda | measured slope
---|---:|---:|---:
uniform | .0192437193063 | .515017705974 | 1.94168155009
power | .0245499400346 | .485670825001 | 2.05900880333
random1 | .00786882491892 | .411222977434 | 2.43177165184
random2 | .00578489398778 | .406733818069 | 2.45861146405
random3 | .00907604004831 | .458048151024 | 2.18317744809
random4 | .00187431199267 | .323151460027 | 3.09452569678
random5 | .0254864464201 | .543906277706 | 1.83855271881
random6 | .0156295910759 | .486031640568 | 2.05748002076
random7 | .0144993742657 | .457720918995 | 2.18473825321
random8 | .00404360737973 | .342186826072 | 2.92238144065
random11 | .0141643957959 | .486772350412 | 2.05434923860

No interior barrier: monotone, random0, random9, random10 (static classification only, not integrated). Material/action profiles, windows and seed investigator-selected. The logarithmic delay is ordinary saddle dynamics, not a logarithmically spaced frequency spectrum. No full oscillator simulation this run, intermode exchange, laboratory or independent audit. Finite observation cannot by itself establish trapping; the energy-barrier argument is exact only in the reduced model. No substantial new fundamental discovery or decisive broad falsification; no notification.

Replay code:
~~~python
import numpy as np
from scipy.integrate import quad,solve_ivp
rng=np.random.default_rng(10306)
profiles=[('uniform',[1.,1.],[1.,1.1]),('power',[1.,2**.5],[1.,1.1]),('monotone',[1.,1.],[1.,2.])]+[(f'random{i}',rng.uniform(.7,1.6,2),rng.uniform(.8,1.3,2)) for i in range(12)]
rows=[];err=0.;energyerr=0.;timeerr=0.;slopeerr=0.;nquad=0;ntraj=0
for name,b,I in profiles:
 b=np.array(b);I=np.array(I);g=1.
 cost=I*(np.sqrt(b+g)-np.sqrt(b));order=np.argsort(cost);b=b[order];I=I[order]
 def U(t):
  r=np.sin(t)**2;return I[0]*np.sqrt(b[0]+g*r)+I[1]*np.sqrt(b[1]+g*(1-r))
 def dU(t):
  r=np.sin(t)**2;return .5*g*np.sin(2*t)*(I[0]/np.sqrt(b[0]+g*r)-I[1]/np.sqrt(b[1]+g*(1-r)))
 r=(I[0]**2*(b[1]+g)-I[1]**2*b[0])/(g*np.sum(I**2))
 if not 0<r<1:
  print(name,'no interior barrier',r);continue
 s=np.arcsin(np.sqrt(r));H=U(s);B=H-U(0.);k=.25*g*g*(I[0]/(b[0]+g*r)**1.5+I[1]/(b[1]+g*(1-r))**1.5)*np.sin(2*s)**2;lam=np.sqrt(k)
 assert B>0 and abs(dU(s))<1e-12
 a=.4*min(s,np.pi/2-s);lo=s-a;hi=s+a
 def gap(t):
  dr=np.sin(t)**2-r;A=b[0]+g*r;C=b[1]+g*(1-r)
  return (g*dr)**2*(I[0]/(2*np.sqrt(A)*(np.sqrt(A+g*dr)+np.sqrt(A))**2)+I[1]/(2*np.sqrt(C)*(np.sqrt(C-g*dr)+np.sqrt(C))**2))
 ds=B*10.**(-np.arange(2,8));ts=[]
 for d in ds:
  f=lambda t:1/np.sqrt(2*(d+gap(t)))
  q=quad(f,lo,hi,points=[s],epsabs=1e-9,epsrel=1e-9)[0];q2=quad(f,lo,hi,points=[s],epsabs=1e-11,epsrel=1e-11)[0];nquad+=2;err=max(err,abs(q/q2-1));ts.append(q2)
 slope=(ts[-1]-ts[-2])/np.log(10);se=abs(slope*lam-1);slopeerr=max(slopeerr,se)
 for factor in [.8,1.2]:
  E=U(0)+factor*B
  def ev(t,y):return y[0]-hi
  ev.terminal=True;ev.direction=1
  tout=[]
  for tol in [1e-9,1e-11]:
   sol=solve_ivp(lambda t,y:[y[1],-dU(y[0])],(0,60/lam),[0,np.sqrt(2*factor*B)],events=ev,rtol=tol,atol=tol*.1,method='DOP853',max_step=.2/lam);ntraj+=1
   energyerr=max(energyerr,np.max(abs(.5*sol.y[1]**2+U(sol.y[0])-E))/B)
   if factor<1:assert not len(sol.t_events[0]) and np.max(abs(sol.y[0]))<s
   else:
    assert len(sol.t_events[0])==1
    expected=quad(lambda t:1/np.sqrt(2*((factor-1)*B+gap(t))),0,hi,epsabs=1e-10,epsrel=1e-10)[0];nquad+=1
    tout.append(sol.t_events[0][0]);timeerr=max(timeerr,abs(tout[-1]/expected-1))
  if tout:assert abs(tout[0]/tout[1]-1)<1e-6
 assert se<.003
 rows.append((name,B,lam,slope,se));print(name,'barrier',B,'lambda',lam,'slope',slope,'relative',se,'cost',cost[order])
for speed in [.01,.1,1.]:
 sol=solve_ivp(lambda t,y:[y[1],0.],(0,1.1/speed),[0,speed],rtol=1e-10,atol=1e-12);ntraj+=1
 assert abs(sol.y[0,-1]-1.1)<1e-10
assert err<1e-7 and energyerr<1e-5 and timeerr<1e-6
print('summary',len(rows),'barriers',nquad,'quadratures',ntraj,'trajectories','max errors',err,energyerr,timeerr,slopeerr)
~~~

Manager handoff: before interpreting localized allocations as selection, measure the actual energy barrier and distinguish conservative trapping/dwell from attractors. For exchange-enabled M104, track instantaneous actions and compare changes in computed barrier with actual resource transport; slow-time averaging cannot justify the near-separatrix long-time limit. Manager owns the exchange experiment. Resume from manager's latest handoff, not another static minimization.
