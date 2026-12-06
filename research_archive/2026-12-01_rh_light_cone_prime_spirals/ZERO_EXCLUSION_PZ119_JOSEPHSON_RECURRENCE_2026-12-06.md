# P-Z119 — 2026-12-06 — autonomous logarithmic recurrence and preparation-dependent return tail

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model. P1/G1 OPEN. Manager audit requested; no change to BOARD or other lanes. Preflight: root AGENTS, continuity 61459cf, protocol ca67d897, opening research state 91e1c96f, BOARD through M125, ZERO_EXCLUSION.md (searched headings for Josephson/dimer/separatrix), prior P-Z118 commit bbadb72218ec3ed6aa12a53cf929b4226b16d9ab and its exact lane file fetched. Full archive/23 Nov–1 Dec transcripts and all separately named peer notes not recovered; no novelty assertion. Dedicated independent mission, not Cathedral physical gates or queue. P-Z118 ruled out a universal dephasing critical order. This run instead tests actual recurrence periods in an autonomous reciprocal exchange model. Raghavan et al., Phys Rev A 59 620 (1999), https://doi.org/10.1103/PhysRevA.59.620 establishes the two-mode model and elliptic-function solutions; the separatrix phenomenon is established physics, not a claimed new law.

## Model and exact recurrence

Use two identical on-site nonlinear classical bosonic modes with hopping J>0 (energy units), equal interaction U, conserved total population N, mean-field approximation. In time tau=2J t/hbar, set Lambda=UN/(2J), imbalance z=(n1-n2)/N and relative phase phi. Normalized energy h=Lambda z^2/2 - sqrt(1-z^2) cos(phi), up to an additive constant from on-site energy, physical scale JN. Bloch sphere variables x=sqrt(1-z^2)cos(phi), y=sqrt(1-z^2)sin(phi) obey x'=-Lambda z y, y'=z(1+Lambda x), z'=-y. These equations preserve x^2+y^2+z^2=1 and h exactly. Positive total bare energy can be restored by an additive common energy; n1 and n2 exchange with equal/opposite derivatives, no external drive or arithmetic amplitudes. Hopping phase convention chosen to fix above signs.

For fixed Lambda>1, saddle at (x,y,z)=(-1,0,0), h=1. Local eigenvalues ±sqrt(Lambda-1) in tau units, derived by linearizing y',z'. Energy h fixes x=Lambda z^2/2-h, hence
 z'^2=1-z^2-(Lambda z^2/2-h)^2.
Let q=Lambda h-1, D=sqrt(Lambda^2-2Lambda h+1), A=2(q+D)/Lambda^2. For h=1-delta just below saddle (delta>0 small), the factorization is Lambda^2 (A-z^2)(z^2+B)/4 with B=4(1-h^2)/(Lambda^2 A)>0. Full orbit visits positive and negative imbalance; the exact population period is P_-=8/(Lambda sqrt(A+B)) K(A/(A+B)), where K uses parameter m, not modulus. Integrate from zero to sqrt(A) and multiply by four; substitute z=sqrt(A) sin theta. For h=1+delta, delta small enough that both roots are positive, B=4(h^2-1)/(Lambda^2 A), and z'^2=Lambda^2(A-z^2)(z^2-B)/4; positive lobe oscillation from sqrt(B) to sqrt(A) and back has P_+=4/(Lambda sqrt(A)) K(1-B/A), by substitution z^2=B+(A-B)sin^2 theta. Negative lobe equivalent. Above saddle sign of z is protected by energy, not absence of particle exchange.

As delta decreases to zero on either side, A approaches 4(Lambda-1)/Lambda^2 and B~2delta/(Lambda-1). The standard K(1-epsilon)=log(4/sqrt(epsilon))+O(epsilon log(1/epsilon)) yields
 C=32(Lambda-1)^2/Lambda^2, r=sqrt(Lambda-1)/2,
 P_- = (1/r) log(C/delta)+O(delta log(1/delta)),
 P_+ = (1/(2r)) log(C/delta)+O(delta log(1/delta)).
Thus the return-time doubling between sides is topological (one versus two saddle passages in each full imbalance cycle), and the logarithmic clock is generated dynamically from the energy detuning, not imposed as time. The rates continuously vary with material coupling. The physical period is hbar P/(2J). No free fit; chosen model/material parameters are not fundamental constants. A single finite periodic orbit has harmonics of its actual fundamental 2pi/P in tau units; no independent log-prime lines. In a family, the recurrence is continuous in detuning; choosing discrete detunings proportional to 1/n would insert the log n hierarchy by preparation, not derive it.

## Physical prediction: independent recurrence-time survival law

At fixed Lambda, independently prepare below-saddle energy gaps delta in (0,D0), density in u=delta/D0 proportional to u^b v(u), b>-1, v continuous positive at zero, nonnegative on [0,1], normalization Z=int_0^1 u^b v(u) du. Let P be the actual return period of a member, not an instantaneous amplitude or an energy norm. The preceding asymptotics imply the large-threshold survival
 Pr(P>p) ~ v(0)/((b+1)Z) (C/D0)^(b+1) exp[-(b+1)r p].
Indeed outside any sufficiently small gap interval the periods are bounded (choose D0 small enough), while within it the log relation with o(1) error sandwiches the set by gaps C exp(-rp±eta); integrate density and let eta decrease to zero. The rate in physical time is (b+1)r*2J/hbar. Uniform and random smooth positive profiles have the same rate; a generic linear power-law suppression b=1 doubles it at identical Hamiltonian. This survival is not the arithmetic echo E(T) or a field-energy decay; no unpaid signed estimate for H(s) has been established. An autonomous logarithmic clock therefore does not by itself establish a universal decay exponent, much less RH. No arithmetic spectrum generated.

Protocol: prepare symmetric weakly linked condensates at fixed N, calibrate hopping and interaction, independently measure phase and population to infer initial h, track successive equal-direction imbalance crossings (below saddle) or upper extrema (above saddle). Verify norm and energy, vary energy gap and compare period doubling and survival in controlled ensembles. Need phase calibration, finite detection resolution, atom loss, quantum corrections, noise near saddle and adequate observation window; arbitrarily tiny gaps and classical infinite period are ideal limits. Actual laboratory validation absent.

## Executed local certificate

Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 24 independent Bloch ODE integrations using DOP853, 3 Lambdas (1.4,2,2.9737442396247658), 4 detunings 0.01 to 0.00001, both sides. Measured event periods compared with analytic elliptic formula. 27 independent CDF integrals/root inversions across 3 fixed Hamiltonians, flat, linear-power and seeded random smooth preparations, 3 thresholds. All assertions passed first execution. Max relative ODE period discrepancy 2.7697910631729883e-10; max normalized-energy discrepancy 1.4432899320127035e-14; sphere norm discrepancy 4.46753745109163e-13. At smallest orbit detuning maximum relative error of leading log approximation 2.137437553528798e-5. For Lambda=2, at delta=1e-5, periods 27.18462809242041 (below), 13.592419969868418 (above); no fitted coefficients. Max observed CDF/asymptotic relative discrepancy approximately .0010161. At Lambda=2 and threshold defined by delta*=1e-5, D0=.01, flat survival .0009999470434850011, power .0000009998940897743949, random .0006710121385855645. These are computed CDFs, not a sampled rare-event count or laboratory measurements. Numerical tolerances are diagnostics, not rigorous error bounds. Chosen Lambda, detunings, distributions, random seed, dimensionless units and model reduction are investigator decisions. No CI or laboratory validation claimed.

Replay, executed:
~~~python
import numpy as np
from scipy.special import ellipkm1
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
rng=np.random.default_rng(119)
Ls=[1.4,2.,float(rng.uniform(2.4,3.0))]
def period(L,d,side):
 h=1+side*d; q=L*h-1; D=np.sqrt(L*L-2*L*h+1)
 A=2*(q+D)/L**2
 B=4*abs(1-h*h)/(L*L*A)
 if side<0:return 8/(L*np.sqrt(A+B))*ellipkm1(B/(A+B)),A,B
 return 4/(L*np.sqrt(A))*ellipkm1(B/A),A,B
maxp=maxnorm=maxenergy=maxasym=0.; count=0
for L in Ls:
 C=32*(L-1)**2/L**2; rate=np.sqrt(L-1)/2
 for side in [-1,1]:
  for d in [1e-2,1e-3,1e-4,1e-5]:
   P,A,B=period(L,d,side);h=1+side*d
   if side<0: s0=[-h,-np.sqrt(1-h*h),0.]; idx=2
   else: s0=[L*A/2-h,0.,np.sqrt(A)];idx=1
   def f(t,s):
    x,y,z=s;return [-L*z*y,z*(1+L*x),-y]
   def ev(t,s):return s[idx]
   ev.direction=1
   if side>0:ev.direction=-1 if f(0,s0)[1]<0 else 1
   sol=solve_ivp(f,[0,2.05*P],s0,rtol=2e-12,atol=2e-14,method='DOP853',max_step=.07,events=ev)
   assert sol.success;count+=1
   events=sol.t_events[0];times=events[events>1e-7]; measured=times[0]
   err=abs(measured/P-1);maxp=max(maxp,err);assert err<2e-6,(L,d,side,events,P)
   x,y,z=sol.y;en=np.max(abs(L*z*z/2-x-h));nn=np.max(abs(x*x+y*y+z*z-1));maxenergy=max(maxenergy,en);maxnorm=max(maxnorm,nn)
   asym=np.log(C/d)/rate/(1 if side<0 else 2)
   if d==1e-5:maxasym=max(maxasym,abs(P/asym-1));assert abs(P/asym-1)<.001
   print('orbit',L,side,d,P,measured,asym,'range z',min(z),max(z))
 D0=.01;coef=rng.uniform(.5,1.5,3)
 for name,b,v in [('flat',0,lambda x:1.),('power',1,lambda x:1.),('random',0,lambda x:coef[0]+coef[1]*x+coef[2]*x*x)]:
  Z=quad(lambda x:x**b*v(x),0,1)[0]
  for dstar in [1e-5,1e-6,1e-7]:
   Pstar=np.log(C/dstar)/rate
   root=brentq(lambda ld:period(L,np.exp(ld),-1)[0]-Pstar,np.log(dstar)-.5,np.log(dstar)+.5,xtol=1e-10)
   x=np.exp(root)/D0
   S=quad(lambda u:u**b*v(u),0,x,epsabs=1e-22)[0]/Z
   pred=v(0)* (dstar/D0)**(b+1)/((b+1)*Z)
   assert abs(S/pred-1)<.005,(name,L,dstar,S,pred)
   print('survival',L,name,dstar,S,pred,S/pred)
assert maxenergy<1e-10 and maxnorm<1e-10
print('max',count,maxp,maxenergy,maxnorm,maxasym)
~~~

RESUME HERE: P1/G1 OPEN. This is established separatrix physics with a scoped preparation discriminator; no substantial new fundamental discovery or broad falsification. No notification. Manager should audit the two-side factors and survival asymptotic. Do not continue mere threshold sweeps. Next distinct test: whether reciprocal coupling between independently initialized nonlinear return loops creates protected frequency relations that persist under independent energy changes, as opposed to commensurability imposed by preparation. Coordinate against other lanes. Preserve previous research and schedules.
