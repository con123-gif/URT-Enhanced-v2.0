# I122 — physical energy exchange and the two-sided separatrix line spectrum (2026-12-06)
CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped two-mode classical model; independent manager audit pending. P1/G1 OPEN. Preflight AGENTS.md, continuity, state, protocol, log, BOARD M123 (0379e471d3aada0118936fd15370214a37aac1ce), manuscript and obligations fetched; relevant tails and keyword matches inspected. M123 accepts I121 cc9c0967, not its independent numerical replay. Prior I109/I110 concern pendulum energy ensembles and local spectral weight; C46 DNLS concerns all-time trapping, not the two-sided exchange pulse spectral measure below. I121 distinguishes work and angular-invariant change; new observable is actual time-dependent energy difference. Earlier full discussions, auxiliary records and all native gate materials not fully retrieved. User-directed separate lane, no changes to old queue, gates, workflows or schedules. Conventional model context: Raghavan et al., Phys Rev A 59, 620 (1999), https://doi.org/10.1103/PhysRevA.59.620 and Smerzi et al. (1997), https://doi.org/10.1103/PhysRevLett.79.4950. No priority claim.

## Prediction and derivation
Two classical complex amplitudes a,b obey i hbar da/dt = partial H/partial a*, likewise b, with H=U/2(|a|^4+|b|^4)-J(a*b+b*a), J>0, U>0, N=|a|²+|b|² conserved. Define x=2Re(a*b)/N, y=2Im(a*b)/N, z=(|a|²-|b|²)/N; x²+y²+z²=1. Dimensionless time tau=2Jt/hbar, Lambda=UN/(2J), h=H/(JN)-UN/(4J)=Lambda z²/2-x. Depending on the y orientation, choose the sign giving z'=-y, x'=-Lambda z y, y'=z+Lambda zx (with a*b=conj(a)*b these signs follow directly). Both sphere norm and h conserved. Partition H equally in hopping energy: E1=U|a|^4/2-J Re(a*b), E2=U|b|^4/2-J Re(a*b), so E1-E2=UN² z/2 and E1'=-(UN²/4)y in tau units. Thus z and y are respectively normalized physical subsystem energy difference and energy transfer rate, not a constructed arithmetic amplitude. Physical rate multiplies by 2J/hbar. The share convention is explicit; the bare onsite energy difference is identical.

Eliminate x,y:
z'^2 = 1-h²+(Lambda h-1)z²-Lambda² z⁴/4.
Take Lambda>1 fixed, h=1±d, d>0 sufficiently small, and initial z=positive outer turning point, y=0. Write w±=2(B±sqrt(B²+Lambda²(1-h²)))/Lambda², B=Lambda h-1. Factor =Lambda²/4 (w+-z²)(z²-w-). w+→A² with A=2k/Lambda, k=sqrt(Lambda-1), w-∼(h²-1)/k². Above h=1, w->0 positive, sign of z preserved. Below, w- negative, z crosses zero and z(t+P/2)=-z(t) exactly by scalar conservative ODE and uniqueness. Use P as full imbalance period, not the global complex phase period. Integrating the factorized equation gives P+=4/(Lambda sqrt(w+)) K(1-w-/w+) above; P-=8/(Lambda sqrt(w+-w-)) K(w+/(w+-w-)) below; K uses elliptic parameter m. K(m)=log(4/sqrt(1-m))+o(1) gives P+~log(1/d)/k, P-~2log(1/d)/k. The logarithm arises from saddle residence, not prime factors. No externally driven waveform.

At d=0 the positive homoclinic pulse is q(tau)=A sech(k tau), directly satisfies the squared equation and second-order ODE. For h>1 use centered period [-P/2,P/2]; below take positive segment [-P/4,P/4] and its negative translated copy. Extend positive segments by zero outside. Compact-time convergence follows from smooth ODE with turning-point initial conditions. Uniform L1 tails: for z<=eta and small d, use dt=2 dz/(Lambda sqrt((w+-z²)(z²-w-))); the integral of z is bounded by C eta, above via sqrt(eta²-w-), below via sqrt(eta²+|w-|)-sqrt(|w-|). Hence L1 convergence to q as d↓0 by compact convergence followed by eta↓0; similarly L2 since z bounded. Integral y² per segment converges via integral sqrt(polynomial) dz and dominated convergence over the turning intervals. Exact limit integrals: int q²=2A²/k, int (q')²=2A² k/3. Thus P mean z² and P mean y² converge respectively to these constants times n=1 above or 2 below; mean exchange-rate squared decreases as inverse log residence, not as a universal arithmetic power.

For Fourier coefficients c_m=(1/P) int over P z exp(-i 2pi m tau/P)d tau, upper branch P c_m converges to A pi/k sech(pi omega/(2k)) for any sequence 2pi m/P→finite omega (time origin positive peak). Lower branch exact factor 1-(-1)^m multiplies the positive-segment integral; even lines zero, odd lines have twice the limiting envelope. Uniform error on sampled frequencies follows L1 convergence and exact Fourier transform of sech (can derive by t=exp(k tau), Beta integral). Energy-rate coefficient is -(UN²/4) times y_m, with y_m=-i omega_m c_m; physical angular frequency=2J omega_m/hbar. Every finite-d spectrum is periodic harmonics (integer multiples of one continuously tunable base), not a prime-log spectrum. In particular the model supplies a physically real logarithmic clock and a nonzero energy exchange, yet the line structure is still harmonic with continuously tunable spacing. No logarithmic prime hierarchy or zeta amplitudes encoded or generated. Scope: single symmetric dimer and chosen orbit family, not all nonlinear waves. No claim against broader RH-as-physics.

Independent power-law control: replace dimensionless onsite imbalance term by g(z)=Lambda z²/2+beta z⁴/4 (symmetric higher-power onsite energy realizable at fixed norm), h=g(z)-x. Same sphere flow with Lambda z replaced by g'(z). Near z=0, h=1±d, squared equation =1-h²+(Lambda h-1)z²+O(z⁴); for simple outer root and no extra turning points on the relevant branch, this preserves leading saddle log coefficients by splitting integral at small eta, evaluating the local quadratic turning integral and then eta↓0; pulse shape and Fourier envelope need not survive. Linear Lambda=0 Rabi control has period 2pi regardless of h for nonconstant imbalance. Parameter choices and prepared energies are controls, not autonomous selection of d.

## Executed numerical certificate
Local Python/NumPy/SciPy, two scripts below. 36 full sphere-flow integrations (18 distinct preparations x two solvers), 3 linear controls, 16 additional event integrations (8 preparations x two solvers) including genuine quartic power control. All programmed assertions passed. Uniform Lambda=1.8; inverse-index scalar 1+1.8*(1+1/2+1/3)/3=2.1; one seeded random Lambda in [1.5,2.5]. These vary a scalar model coefficient, not a network. At d=1e-6 full P below/above: uniform 35.01542977/17.50773676; inverse-index 30.48789454/15.24395748; random 28.06862578/14.03431921. Moment and flux normalized ratios differ from limiting values by at most 2.826e-5; sampled harmonic envelope relative error <=1.12e-6, below even line absolute integral <=4.16e-10. Sampled dimensionless absolute energy error 1.19083e-12, norm error 2.94976e-12, cross-solver state difference 6.08714e-7. Main integrations used analytic predicted periods as time windows; separate turning event integration independently measures period for uniform quadratic and quartic control beta=.7. Quartic P below/above at d=1e-6: 34.20024795/17.10012191; slope ratios to asymptotic prediction .999984808/1.000015146; quadratic 1.000132930/.999866977. Event times across solvers differ <=2.81e-7. Finite sampling, prepared near-saddle energies, one random scalar, two deterministic solvers not independent investigator, no full complex amplitude dynamics replay, finite d and chosen sampled harmonics, no laboratory, no native CI. Tolerances investigator-selected, not certified absolute numerical errors. No fitted constants. The analytic theorem is independent of finite numerics.

~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.special import ellipk
rng=np.random.default_rng(122)
profiles={'uniform':1.8,'inverse_index':1.8*(1+1/2+1/3)/3+1,'random':rng.uniform(1.5,2.5)}
maxenergy=maxnorm=maxref=0.; rows=[]
for name,L in profiles.items():
 k=np.sqrt(L-1);A=2*k/L
 for sign in [-1,1]:
  periods=[]
  for d in [1e-2,1e-4,1e-6]:
   h=1+sign*d;b=L*h-1;r=np.sqrt(b*b+L*L*(1-h*h));wp=2*(b+r)/L**2;wm=4*(h*h-1)/(L**2*wp)
   T=4/(L*np.sqrt(wp))*ellipk(1-wm/wp) if sign>0 else 8/(L*np.sqrt(wp-wm))*ellipk(wp/(wp-wm))
   periods.append(T);t=np.linspace(0,T,32769);z0=np.sqrt(wp);x0=L*wp/2-h
   def f(t,v):
    x,y,z=v;return [-L*z*y,z+L*z*x,-y]
   vs=[]
   for method,step in [('DOP853',.04),('RK45',.02)]:
    s=solve_ivp(f,(0,T),[x0,0,z0],t_eval=t,method=method,max_step=step,rtol=1e-12,atol=1e-14);assert s.success
    x,y,z=s.y;en=np.max(abs(L*z*z/2-x-h));no=np.max(abs(x*x+y*y+z*z-1));maxenergy=max(maxenergy,en);maxnorm=max(maxnorm,no);assert max(en,no)<2e-9;vs.append(s.y)
   ref=np.max(abs(vs[0]-vs[1]));maxref=max(maxref,ref);assert ref<5e-5
   x,y,z=vs[0];n=1 if sign>0 else 2
   moment=simpson(z*z,x=t)/(n*2*A*A/k);flux=simpson(y*y,x=t)/(n*2*A*A*k/3)
   m=max(1,round(k*T/(2*np.pi)));m=m+(m%2==0) if sign<0 else m
   w=2*np.pi*m/T;coef=abs(simpson(z*np.exp(-1j*w*t),x=t));pred=n*A*np.pi/k/np.cosh(np.pi*w/(2*k));ratio=coef/pred
   even=abs(simpson(z*np.exp(-4j*np.pi*t/T),x=t)) if sign<0 else 0
   if d==1e-6:assert max(abs(moment-1),abs(flux-1),abs(ratio-1))<.015 and even<1e-4
   rows.append((name,sign,d,T,moment,flux,ratio,even));print(rows[-1])
  slope=(periods[-1]-periods[-2])/np.log(100);target=(1 if sign>0 else 2)/k;assert abs(slope/target-1)<.003;print('slope',slope,target)
for h in [.1,.9,.999999]:
 s=solve_ivp(lambda t,v:[0,v[2],-v[1]],(0,2*np.pi),[-h,0,np.sqrt(1-h*h)],rtol=1e-12,atol=1e-14);assert np.max(abs(s.y[:,-1]-s.y[:,0]))<1e-10
print('maxenergy maxnorm maxref',maxenergy,maxnorm,maxref)
~~~
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
for beta in [0.,.7]:
 L=1.8; k=np.sqrt(L-1)
 def g(z):return L*z*z/2+beta*z**4/4
 def f(t,v):
  x,y,z=v;gp=L*z+beta*z**3;return [-gp*y,z+gp*x,-y]
 def event(t,v):return v[1]
 event.direction=-1;event.terminal=True
 for sign in [-1,1]:
  periods=[]
  for d in [1e-4,1e-6]:
   h=1+sign*d;wp=brentq(lambda z:1-z*z-(g(z)-h)**2,.8,1,xtol=1e-14);v0=[g(wp)-h,0,wp]
   times=[]
   for method in ['DOP853','RK45']:
    s=solve_ivp(f,(0,60),v0,events=event,rtol=1e-12,atol=1e-14,max_step=.025,method=method);assert s.success and len(s.t_events[0])==1
    times.append(2*s.t_events[0][0]);x,y,z=s.y;assert np.max(abs(g(z)-x-h))<1e-9;assert np.max(abs(x*x+y*y+z*z-1))<1e-9
   assert abs(times[0]-times[1])<2e-5;periods.append(times[0]);print(beta,sign,d,times)
  ratio=(periods[1]-periods[0])/np.log(100)/((1 if sign>0 else 2)/k);assert abs(ratio-1)<.003;print('slope ratio',ratio)
~~~
## Resume here
Manager audit requested: Bloch sign, energy split and rate units, elliptic periods and positive segment convergence, Fourier parity and sampling limits. Do not promote before audit. Distinct next question: whether autonomous coupled dimers generate nonharmonic exchange frequencies with a topology-independent event-rate law and whether any arithmetic statistic survives generic parameter perturbations; do not repeat isolated separatrix ensembles. No user-facing discovery threshold met.