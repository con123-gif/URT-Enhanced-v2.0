# PS142 — a physical conservative junction has a singular weak-coupling cutoff
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped continuum model and executed local numerical certificate. P1/G1 OPEN. Manager audit requested. No novelty-in-literature claim.

Continuity: root AGENTS a45bff80; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; SCATTERING.md 9a87e999; BOARD 29a47f58 through M154; PS141 blob 520cc5c7, commit 41c1b538148fa1c4349963359fefbc777278349f. PS141 ideal directional rotation was not derived from continuum physics. This note gives an actual reciprocal distributed elastic junction and a sharp obstruction to that approximation near cutoff. S1 modular scattering normalization is distinct; no zeta amplitudes inserted. Searched main lane and board for coupled-string, spring-junction, antisymmetric-threshold, reflectionless-coupling terms; earlier horn-width and side-branch work distinct. Historical recovery partial, auxiliary notes, Cathedral CI and full unrelated state/log not exhaustively read. Existing separate lane and protected files untouched.

## Model and first-principles derivation
Two equal strings, equal linear mass density mu and tension F=mu c^2, independently calibrated common transverse restoring frequency omega0=c/(2 Rc) to model the hyperbolic cutoff. Restoring term is a physical assumption, not an independently emergent curvature. Couple by positive distributed elastic springs with density K(x) supported on length Rc. Use dimensionless distance x=physical distance/Rc, time t=physical time*c/Rc. Equations u_tt=u_xx-u/4 - V(x)(u-v)/2, v_tt=v_xx-v/4 - V(x)(v-u)/2, V=2 K Rc^2/F >=0. Dimensionless energy density [u_t^2+v_t^2+u_x^2+v_x^2+(u^2+v^2)/4]/2 + V(u-v)^2/4; current -u_t u_x-v_t v_x. Direct differentiation gives local conservation even for spatially variable static V. Real material energy obtains by multiplying integrated dimensionless energy by F/Rc for displacements in physical length units. No drive, loss, nonlinear contact or arithmetic.

Normal coordinates (u+v)/sqrt(2), (u-v)/sqrt(2) diagonalize the field equation exactly. At dimensionless frequency omega>1/2, q=sqrt(omega^2-1/4), the common channel freely propagates, the difference channel satisfies -f''+V f=q^2 f. Use e^{-i omega t} convention, incident e^{iqx} from left, reflected r e^{-iqx}, transmitted t_d e^{iq(x-1)} to right. The common transmission c0=e^{iq}, reflection zero. Let M=[[A,B],[C,D]] transport (f,f') from 0 to 1. Wronskian det M=1. Boundary matching gives denominator D0=q^2 B-C+iq(A+D), t_d=2iq/D0, r=(C+q^2 B+iq(D-A))/D0. Flux conservation |r|^2+|t_d|^2=1 follows from real unit-determinant transfer. For excitation of one string only the four port amplitudes (transmitted original, transmitted other, reflected original, reflected other) are ((c0+t_d)/2,(c0-t_d)/2,r/2,-r/2). Equal leads imply normalized powers are squared moduli; their sum is 1.

## Exact threshold and noncommuting weak-link limit
For any bounded nonnegative V not identically zero a.e., solve y''=V y, y(0)=1,y'(0)=0. Volterra positivity (successive substitution) gives y>=1 and C(0)=y'(1)=integral V y>0. M analytic in q^2 on a finite interval by ODE iteration. Thus t_d=-2iq/C(0)+O(q^2), r=-1+O(q), as q->0+. Consequently **every one of the four port powers tends to 1/4**, including half of the incident power reflected. In contrast V=0 gives transmitted original power 1 at all q. Positive elastic coupling, however weak, cannot realize the fixed reflectionless directional rotation of PS141 down to the threshold. The limit is in flux fractions at positive q; at exactly q=0 a traveling mode carries zero flux. This is not a claim that all passive couplers are impossible, or a pole statement.

Sharper joint limit: set V=g f, f bounded nonnegative with integral f=1; independently calibrated dimensionless integrated spring strength g. Fix a>0, take q=a g/2 and g->0+. Volterra expansion gives A,D=1+O(g), B=1+O(g), C=g+O(g^2) (q^2=O(g^2)). Then r->1/(-1+ia), t_d->ia/(-1+ia)=1+r, c0->1. For all four flux fractions,
P=(1-3e,e,e,e), e=1/[4(1+a^2)].
This is a universal crossover, not a fit: at q=g/2 three minor port powers each tend to 1/8, original through tends to 5/8. Limits g->0 and q->0 do not commute. At physical frequency omega_phys, dimensionless detuning omega-1/2=q^2+O(q^4); the crossover is therefore omega_phys-omega0 ~ (c/Rc) g^2/4. Lab prediction: calibrate K, F, mu, Rc and the lead cutoff separately; vary weak spring density and detuning, and measure all four powers at fixed 2q/g. Compare zero coupling, flat, smooth, power-law, golden-profile and randomly varying positive couplings. No parameter chosen to match arithmetic. Finite leads, dissipative or frequency-dependent springs, evanescent higher modes and cutoff mismatch may spoil the collapse. No lab result.

High-q independent check: for fixed compact bounded V, outgoing free Green kernel exp(iq|x-y|)/(2iq) for d^2/dx^2+q^2 gives a Neumann scattering integral for q>||V||_1/2. The solution equals incident wave plus O(1/q) uniformly on support. Right transmission divided by e^{iq} equals 1+integral V/(2iq)+O(q^-2). Hence cross-transmitted power ~ g^2/(16 q^2), so fixed finite coupling also cannot sustain an arbitrary constant mixing at high q. Reflection amplitude O(1/q) by same argument (no stronger rate claimed here). The positive energy and cutoff are not sufficient to select resonance positions or prime logarithmic modes.

## Executed local numerical receipt
NumPy/SciPy local container, OPENBLAS_NUM_THREADS=1 python /tmp/ps142.py; exact piecewise-constant transfer on 128 cells, five positive shapes normalized to mean one, g=.25,1,4, 251 q points (1e-7..1e3), 3,765 configurations. Max total flux defect 1.90958e-14, determinant defect 4.54081e-14, low-q transmission leading-term relative error 8.78033e-7, high-q cross-power scaled relative error 3.26661e-6. At q=.1,g=1 uniform four port powers [.27054715,.24356937,.24294174,.24294174], power [.27327255,.24244838,.24213953,.24213953], golden [.27133363,.24324967,.24270835,.24270835], smooth [.27226786,.24284380,.24244417,.24244417], random [.27061319,.24354114,.24292284,.24292284]. 20 independent smooth-profile ODE comparisons (DOP853 against 128/256/512 midpoint exact transfers), max final amplitude discrepancy 1.21008e-6, all nonconstant profiles improved by >10x under 4x refinement. 251 zero-coupling checks. Joint limit: 205 cases each at g=1e-2,1e-4,1e-6, a=.01..100 (615 configs); maximum power discrepancies respectively .00062427039, 6.2499271e-6, 6.2499994e-8. All assertions passed, no failed run. Finite precision, selected frequencies, material model, profile choices and seed, midpoint approximation to smooth profiles. No native CI or independent audit, no full modular surface or experimental confirmation. This is a generic, scoped falsification of fixed reflectionless mixing for this positive-coupled continuum model, not a falsification of RH physics or a fundamental discovery.

Manager audit request: check flux normalization, positive zero-energy derivative, noncommuting limits and independently calibratable detuning; do not interpret cutoff as zeta resonance gap. RESUME HERE: use two such actual reciprocal junctions and finite equal-total-length arms (including all back-reflections) to test PS141's clock discriminator near cutoff. In particular test whether mode splitting persists or converts into threshold reflection and quasi-bound modes; use measured junction transfer, no prescribed rotation. Previous research and schedules unchanged. No routine notification.

## Executed reproduction
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(142)
phi=(1+np.sqrt(5))/2
L=1.; N=128
x=(np.arange(N)+.5)/N
profiles={'uniform':np.ones(N),'power':3*x*x,'golden':phi**(4*x),'smooth':6*x*(1-x),'random':rng.uniform(.2,1.8,N)}
profiles={k:v/v.mean() for k,v in profiles.items()}

def mat(q,V):
 M=np.eye(2)
 for v in V:
  z=v-q*q; h=L/len(V)
  if z>0:
   a=np.sqrt(z); C=np.cosh(a*h); B=np.sinh(a*h)/a
  elif z<0:
   a=np.sqrt(-z); C=np.cos(a*h); B=np.sin(a*h)/a
  else: C=1.; B=h
  M=np.array([[C,B],[z*B,C]])@M
 return M

def scat(q,M):
 A,B,C,D=M.ravel(); den=q*q*B-C+1j*q*(A+D)
 return (C+q*q*B+1j*q*(D-A))/den,2j*q/den

def ports(q,r,t):
 c=np.exp(1j*q*L)
 return np.array([(c+t)/2,(c-t)/2,r/2,-r/2])
qs=np.unique(np.r_[np.geomspace(1e-7,1e3,251),.001,.01,.1,1.,10.,100.,1000.])
maxflux=maxdet=maxlow=maxhigh=0.; n=0
for name,v in profiles.items():
 for g in [.25,1.,4.]:
  V=g*v; C0=mat(0,V)[1,0]; assert C0>0
  for q in qs:
   M=mat(q,V); r,t=scat(q,M); p=abs(ports(q,r,t))**2
   maxflux=max(maxflux,abs(p.sum()-1)); maxdet=max(maxdet,abs(np.linalg.det(M)-1)); n+=1
   if q==qs[0]:
    err=np.max(abs(p-.25)); rel=abs(t/(-2j*q/C0)-1); maxlow=max(maxlow,rel)
    assert err<3e-6 and rel<5e-6
   if q==qs[-1]:
    ratio=16*q*q*p[1]/g**2; maxhigh=max(maxhigh,abs(ratio-1)); assert abs(ratio-1)<.004
  r,t=scat(.1,mat(.1,V)); p=abs(ports(.1,r,t))**2
  print(name,g,'C0',C0,'q=.1 powers',p,'high scaled cross',ratio)
assert maxflux<1e-10 and maxdet<1e-9
print('configs',n,'max flux, det, low amplitude rel, high power rel',maxflux,maxdet,maxlow,maxhigh)
checks=0; maxode=0; ratios=[]
for name,fun in [('uniform',lambda x:1.),('power',lambda x:3*x*x),('smooth',lambda x:6*x*(1-x)),('golden',lambda x:4*np.log(phi)*phi**(4*x)/(phi**4-1))]:
 for q in [.0001,.2,1.,4.,12.]:
  g=1.
  def f(x,y): return (np.array([[0.,1.],[g*fun(x)-q*q,0.]])@y.reshape(2,2)).ravel()
  sol=solve_ivp(f,[0,1],np.eye(2).ravel(),rtol=2e-12,atol=2e-14,method='DOP853');assert sol.success
  ref=np.array(scat(q,sol.y[:,-1].reshape(2,2)))
  errs=[]
  for N0 in [128,256,512]:
   vals=np.array([fun(z) for z in (np.arange(N0)+.5)/N0]); val=np.array(scat(q,mat(q,vals)));errs.append(np.max(abs(val-ref)))
  assert errs[-1]<4e-6
  if name!='uniform': assert errs[-1]<errs[0]/10
  maxode=max(maxode,errs[-1]);checks+=1
print('independent ODE',checks,'max final amplitude discrepancy',maxode)
for q in qs:
 r,t=scat(q,mat(q,np.zeros(N))); assert np.max(abs(abs(ports(q,r,t))**2-[1,0,0,0]))<1e-10
print('zero coupling controls',len(qs))
for g in [1e-2,1e-4,1e-6]:
 worst=0.
 for name,v in profiles.items():
  for a in np.geomspace(.01,100,41):
   q=a*g/2
   r,t=scat(q,mat(q,g*v)); p=abs(ports(q,r,t))**2
   e=1/(4*(1+a*a)); pred=np.array([1-3*e,e,e,e]);worst=max(worst,np.max(abs(p-pred)))
 assert worst<2*g
 print('joint limit',g,'max error',worst,'cases',len(profiles)*41)
~~~
