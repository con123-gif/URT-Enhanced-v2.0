# PS124 — genuine cusp bound mode repels the threshold under fixed wave action
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the local adiabatic scalar model; broad hypothesis and P1/G1 OPEN. Manager audit requested; no notification-level discovery.

Continuity: AGENTS.md, native state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, native CI summary 829e65759 (PASS at d1acae6, unrelated), SCATTERING 9a87e999, BOARD opening and immediate predecessor PS123 at d91077d177e2b86953f5c6073b2d79a36a10d23a read. No directory AGENTS.md (404). PS123's exact shape derivative and smooth horn used below. PS119/120 adiabatic/finite-inertia distinction preserved; this is the true weakly bound spatial eigenmode, not a contact model. Older full transcripts and later board entries not recovered. No old files, gates, workflows or schedules changed. No originality claim.

## Derivation and independent physical prediction

Use PS123 metric R²(dx²+f_delta(x)² dtheta²), f_delta=f+delta*g, g supported inside cap and integral g=0. Exterior f(L)e^{-(x-L)} fixed. E=(omega R/c)^2. Assume threshold tuning B(1/4,0)=0 and transverse shape derivative D0=B_delta(1/4,0)>0 (orientation chosen as in PS123). For the genuine bound state on delta<0, kappa>0 solves kappa+B(1/4-kappa²,delta)=0, so kappa=-D0 delta+O(delta²). Let u be the regular real solution and N=integral_0^infinity f_delta u² dx. Its exterior is u(L) exp((1/2-kappa)(x-L)), so exactly
N=I_cap+f(L)u(L)²/(2 kappa).
For E<1/4, differentiating the weak eigenvalue equation (both its stiffness and mass forms vary) gives
E_delta = integral g(u'²-Eu²) dx / N.
The derivative of the eigenfunction cancels by self-adjointness, including the exterior and the regular tip; for fixed delta<0 this is a simple isolated eigenvalue. Equivalently B_E=-I_cap/[f(L)u(L)²], B_delta=integral g(u'²-Eu²)/[f(L)u(L)²]; implicit differentiation gives E_delta=2 kappa B_delta/(1-2 kappa B_E), matching the normalized expression.

For a slowly varying mechanical coordinate delta and isolated wave with conserved adiabatic action J=wave energy/physical angular frequency (units joule second), wave energy is J(c/R)sqrt(E). The physical generalized force conjugate to dimensionless delta is
F_wave = -J(c/R) E_delta/(2 sqrt(E))
       = (2 J c/R) D0² delta + O(J c/R delta²).
It is negative on the bound side, thus drives the geometry AWAY from threshold, irrespective of the arbitrary sign convention for delta. The cap norm fraction is O(kappa), so normalization is essential; keeping u(L) fixed would silently increase wave action without bound. For independent elastic energy V=K delta²/2 + O(delta³) with K in joules, the local one-sided potential curvature is K-2J(c/R)D0². Threshold attraction in this adiabatic description is due to external restoring stiffness, not the bound mode. No conclusion at equality without higher terms; no extension through delta=0 where the bound state ceases to be square integrable. In particular, this is not a claim of actual static equilibrium at the threshold for nonzero J.

Exact full dynamical energy model if delta is itself a coordinate: use physical time, Lagrangian with scalar kinetic term proportional to integral f_delta u_t², gradient term proportional to -(c/R)² integral f_delta u_x², plus M delta_dot²/2-V(delta), with M units J s² and consistent scalar normalization. Time translation invariance conserves total energy; mechanical force at arbitrary times follows by varying f_delta, and its cycle average at fixed shape yields the expression above. J is not an exact invariant of this coupled model. The dynamical crossing is explicitly NOT established. As delta approaches zero, the exterior conditional normalized transformed profile is sqrt(2 kappa) exp(-kappa y) for y=x-L; its overlap with the profile at kappa' is exactly 2 sqrt(kappa kappa')/(kappa+kappa'). Its squared derivative norm is 1/(4 kappa²) (subtract mean y from 1/(2 kappa)). At the same time the physical frequency gap to continuum is (c/R)(1/2-sqrt(1/4-kappa²))~(c/R)kappa². These quantities show nonuniformity of isolated-mode approximation, not a proved quantitative adiabatic theorem. For finite action, a quasi-static local-force measurement on bound side, repeated at multiple negative detunings, should show linear repulsion and cap kinetic norm fraction linear in |delta| while cutoff is fixed. No primes or zeta frequencies are input. This rules out self-attraction by this single bound mode within the adiabatic regime only.

## Executed numerical check

Same three PS123 cap profiles (exponential, power-law-shaped taper, seeded random taper; same hyperbolic exterior). Tune plateau once per control as in PS123. Solve 24 bound state configurations, plus 48 perturbed root solves for finite-difference force, six threshold solves, two tolerances. Local NumPy/SciPy DOP853. Check exact exterior normalization and independently difference bound frequencies using difference of kappa² to avoid cancellation. All 24 final case assertions passed across two invocations: first command hit 120-second wall limit after 23 printed passing cases; final single missing case (3e-14 random -0.001) rerun separately exited 0. No claim the entire sweep exited 0 in one invocation. Maximum relative force FD discrepancy 1.348171283366284e-5; maximum relative leading-law discrepancy .032796324248509645; largest cap norm fraction .0002789812910563956. Finest D0 and dimensionless stiffness K/(J c/R) at the sign transition: exp .0027411801341609373 / 1.502813705583715e-5; power .002549760418407777 / 1.3002556382558005e-5; random .002924462837832527 / 1.7104965779726954e-5. At delta=-.001 fine forces divided by J c/R: -1.5088703331746828e-8, -1.3055046155795518e-8, -1.7173776409254437e-8 respectively. No fit.

Preserved failures: initial detunings [-.08,-.04,-.02,-.01] at max_step .02 and tolerances 1e-10,1e-12 failed leading-law tolerance .06 (first exp error .3945322153; FD error 5.24408e-8); near-threshold scaling not valid at those larger detunings. Then [-.008,-.004,-.002,-.001], FD step 1e-5, same integration tolerances failed FD tolerance 2e-5 (first exp .00060303884). Then max_step .015, tolerances 1e-12,1e-13 and FD step .0001 failed second exp FD tolerance (2.66981838e-5). Final max_step .008 and tolerances 1e-13,3e-14 retained all assertion thresholds. ODE starts at x=1e-5 with regular leading series. Numerical errors not interval certified; selected cap shapes, detunings and integration choices not physical predictions of RH. No autonomous moving-boundary simulation or laboratory data.

Replay (run with adequate wall time; last case may be isolated by selecting only 3e-14, random, -.001):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
m2=.25; a=1.5; end=np.exp(-1);rng=np.random.default_rng(123);co=rng.uniform(-.4,.4,3)
def smooth(s):
 if s<=0:return 0.
 if s>=1:return 1.
 v=np.exp(-1/s);w=np.exp(-1/(1-s));return v/(v+w)
def bump(x,c,w):
 z=(x-c)/w
 return np.exp(1-1/(1-z*z)) if abs(z)<1 else 0.
G=lambda x:bump(x,.55,.08)-bump(x,.25,.08)
def tip(x,d):return np.exp((1-smooth((x-.8)/.7))*np.log(np.sin(x)))+d*G(x)
def taper(s,kind):
 h=smooth(s);log=-s*h
 if kind=='power':log=-(1-h)*2*np.log1p(s)*h-s*h
 if kind=='random':log+=bump(s,.5,.49)*sum(co[j]*np.sin((j+1)*np.pi*s) for j in range(3))
 return np.exp(log)
def iv(f,E,interval,y,tol):
 def rhs(x,y):
  v=f(x);return [y[1]/v,-E*v*y[0],v*y[0]**2]
 r=solve_ivp(rhs,interval,y,rtol=tol,atol=tol*.03,max_step=.008,dense_output=True,method='DOP853');assert r.success;return r
def solve(E,d,l,kind,tol,detail=False):
 x=1e-5;r=iv(lambda x:tip(x,d),E,(x,a),[1-E*x*x/4,-E*x*x/2,x*x/2],tol)
 u,p,I=r.y[:,-1];k=np.sqrt(E);c=np.cos(k*l);s=np.sin(k*l);A=u;B=p/k
 I+=A*A*(l/2+np.sin(2*k*l)/(4*k))+B*B*(l/2-np.sin(2*k*l)/(4*k))+A*B*s*s/k
 z=[c*u+s*p/k,-k*s*u+c*p,I]
 y=iv(lambda x:taper(x,kind),E,(0,1),z,tol).y[:,-1];u,p,I=y
 if not detail:return p/(end*u)-.5
 D=quad(lambda x:G(x)*((r.sol(x)[1]/tip(x,d))**2-E*r.sol(x)[0]**2),.17,.63,points=[.17,.25,.33,.47,.55,.63],epsabs=1e-12)[0]
 return u,I,D
def bound(d,l,kind,tol):
 b=solve(m2,d,l,kind,tol);assert b<0
 return brentq(lambda k:k+solve(m2-k*k,d,l,kind,tol),0,-2*b,xtol=1e-14)
mx=[0.,0.,0.]; n=0
for tol in [1e-13,3e-14]:
 for kind in ['exp','power','random']:
  l=brentq(lambda l:solve(m2,0,l,kind,tol),3.6,3.85,xtol=1e-13)
  u,I,D=solve(m2,0,l,kind,tol,True);D0=D/(end*u*u);assert D0>0
  for d in [-.008,-.004,-.002,-.001]:
   k=bound(d,l,kind,tol);E=m2-k*k;om=np.sqrt(E);u,I,D=solve(E,d,l,kind,tol,True)
   N=I+end*u*u/(2*k); force=-D/(2*om*N);assert force<0
   h=.0001;kp=bound(d+h,l,kind,tol);km=bound(d-h,l,kind,tol)
   fd=(kp*kp-km*km)/(2*h*(np.sqrt(m2-kp*kp)+np.sqrt(m2-km*km)))
   err=abs(fd/force-1);asym=abs(force/(2*D0**2*d)-1);frac=I/N
   print("check",err,asym,frac,flush=True)
   assert err<2e-5 and asym<.06 and frac<.06
   mx=[max(mx[0],err),max(mx[1],asym),max(mx[2],frac)];n+=1
   print(tol,kind,d,'k',k,'force',force,'FDerr',err,'linearerr',asym,'cap_fraction',frac,flush=True)
  print('D0',D0,'critical K/J',2*D0**2,flush=True)
print('count',n,'maxima',mx)
~~~

Manager audit: confirm varying mass form, dimensions, sign, distinction between action and energy conservation and one-sided validity. No independent audit yet. RESUME HERE: derive threshold crossing in an independently time-dependent geometry using the outgoing continuum, with an energy-balanced moving-cap model and test whether radiative transfer can reverse the one-sided adiabatic prediction; avoid repeating static force. No substantial fundamental discovery or broad decisive falsification.