# PS123 — smooth cap geometry destroys an unprotected axisymmetric cusp threshold resonance even at fixed area
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated scalar metric model; P1/G1 OPEN. Manager audit requested. Not a notification-level discovery of the broad hypothesis.

Continuity: root AGENTS.md read; native state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, unrelated native CI a1ba3b22 PASS at 1c20671. BOARD ec422494 through M134; SCATTERING 9a87e999; immediate predecessor PS122 d6d28cf2eb5f37023467a81f69a3d38ae729a2c4 read. PS122's odd angular obstruction was restricted to the chosen contact h=1; its detuned contact was not a geometric law. Here remove the contact entirely, use j=0, and prove instability of any threshold resonance to smooth area-preserving metric perturbation. Prior PS115 cusp tail and PS122 pole transition are background, not claimed anew. Full older transcripts and specific SC47/PSI73/108 records not recovered in this run; no delay experiment performed. No change to shared board, prior files, physical gates or protected workflows. Related literature (abstract only): Levitin and Strohmaier, Computations of Eigenvalues and Resonances on Perturbed Hyperbolic Surfaces with Cusps, https://doi.org/10.1093/IMRN/RNZ157 ; established DtN/NtD matching and perturbation methods. No priority claim.

## Exact geometric matching
Take smooth complete rotational metric R^2(dx^2+f(x)^2 dtheta^2), theta period 2pi, f positive for x>0, smooth regular pole f(x)=x+O(x^3) with odd Taylor jet, and f(x)=f(L) exp(-(x-L)) for x>=L. Scalar wave with speed c; dimensionless squared frequency E=(omega R/c)^2. Axisymmetric energy proportional to int f(u_t^2+u_x^2) dx, with regular pole, is nonnegative and conserved on complete geometry (finite-energy states). Harmonic equation -(f u')'=E f u. Unique regular solution with u(0)=1, u'(0)=0. Set v=sqrt(f)u: exterior -v''+(1/4)v=Ev. Thus k^2=E-1/4, independently of the cap. At any E where u(L) nonzero the natural logarithmic derivative is
B(E)=v'(L)/v(L)=u'(L)/u(L)-1/2.
No boundary spring or adjustable coupling. Incoming and outgoing exterior v=e^(-ik(x-L))+S e^(ik(x-L)) give S=(ik+B)/(ik-B), |S|=1 for real E,k. At E0=1/4 a bounded nonzero transformed exterior is a threshold resonance precisely when B(E0)=0; if u(L)=0, regular matching would require u'(L)=0 too, impossible. Distinguish from true constant physical field u=1 at E=0, always square integrable because total area finite. That zero mode is geometrically protected, not a threshold resonance. The spectral threshold remains fixed under cap changes.

## Area-preserving transversality theorem
Suppose B(E0)=0 for any such smooth f. For smooth real g supported strictly within (0,L), let f_delta=f+delta*g, positive for sufficiently small |delta|, leaving tip and exterior unchanged. Normalize U(x)=u(x)/u(L) so U(L)=1. Multiplying the radial equation by U and integrating gives
f(L) (B(E)+1/2)=int_0^L f (U'^2-E U^2) dx.
For fixed E, differentiate with respect to delta. Variation in U has zero boundary value at L; at the pole f=0 and the regular solution is finite. Integration by parts using the original equation cancels the solution variation. Therefore the exact shape derivative at delta=0 is
D_g B(E)= [int_0^L g (u'^2-Eu^2) dx]/[f(L)u(L)^2].
Smooth dependence follows from regular ODE dependence beyond the fixed neighborhood of the tip, and nonzero boundary amplitude. For E0>0, regularity at the pole implies
u=1-E0 x^2/4+O(x^4),
u'^2-E0 u^2=-E0+3 E0^2 x^2/4+O(x^4).
This function is not constant on any sufficiently small pole neighborhood. Pick two compact nonnegative C-infinity bumps in disjoint nearby intervals with equal integrals, where the second has strictly greater integrand values. Their difference g has int g=0 but D_g B(E0)>0. Thus there exist arbitrarily small smooth *exactly area-preserving* perturbations breaking every axisymmetric threshold resonance. Total curvature is preserved too: K=-f''/(R^2 f), integral K dA=-2pi[f'(infinity)-f'(0)]=2pi, unaffected by the compact changes. Pole regularity, topology, cusp curvature, exterior width, total area and integrated curvature all unchanged. This proves transversality in the permitted shape space, not impossibility of special fixed geometries or autonomous stabilization. The cap need not have everywhere negative curvature; in fact a smooth rotational pole with one cusp must have positive integrated curvature. This does not cover constant-negative-curvature modular surfaces, other angular sectors or arbitrary coupled fields.

Pole equation below threshold: k=i*kappa and decaying v imply kappa+B(E0-kappa^2,delta)=0. Analytic in kappa, delta locally; partial derivative in kappa at zero is one. Hence kappa=-D_g B*delta+O(delta^2), and E=1/4-(D_g B)^2 delta^2+O(delta^3). Negative delta is a genuine new local bound-state branch, positive delta a virtual pole on the continued sheet, in this sign convention. Neither changes the existing E=0 state. At critical cap S tends to +1 as k->0; generic cap S tends to -1. In the joint scaling k=|B(E0,delta)| z, S tends to (iz+sign(delta))/(iz-sign(delta)) for fixed z>0. Prediction: change the cap by moving equal amounts of radius integral between two localized regions; measure near-cutoff reflection phase and new subthreshold decay length R/kappa, with cutoff omega=c/(2R) unchanged. This distinguishes genuine threshold protection from geometric tuning, without prescribed contact. Total curvature/area constraints alone cannot select it.

## Numerical experiment
Use sin(x) regular tip blended smoothly to radius 1 over x=.8..1.5; insert a cylinder of length l then a smooth unit-length taper to exp(-1), matching exponential exterior with all derivatives. Three taper controls: exponential blend, power-law-shaped contribution blended away at both ends, and one seeded random smooth perturbation. All share the exact same hyperbolic exterior (NOT power-law exterior); controls do not match one another's area, but each paired +/-delta deformation exactly preserves its own area. Plateau transfer at E0 is a rotation of (u,p/sqrt(E0)), p=f u', so the threshold matching residual is a nonzero sinusoid of l with period 4pi and zeros separated by 2pi. Deliberately find one zero in [0,2pi] as positive control, not spontaneous tuning or an arithmetic result. Perturb tip using equal translated bumps, reusing the same l within each geometry and tolerance. No prime or zeta amplitudes or frequencies supplied.

Executed local /tmp/ps123.py NumPy/SciPy DOP853, exit 0 for final run, three geometries at two tolerances, 36 signed pole solves plus 36 phase and flux checks, six derivative comparisons and six critical phase checks. Plateau lengths (fine) 3.7443363778780405, 3.7531275884527435, 3.706981093377152; derivative D respectively .002741180134160908, .0025497604184077476, .002924462837832443. Max relative derivative error 1.6090733105933452e-6; max relative pole error versus -B(E0,delta) .0003544099851917615; max joint phase absolute error .0003545984687613055; max flux defect 2.220446049250313e-16; max tolerance difference in plateau length and D 2.6857856216810916e-15 (not a certified error bound or global convergence result). Initial tolerance 1e-9 and step .035 failed derivative assertion (1.7471191199358582e-4 relative error); reducing step to .015 and using .0002 FD increment still failed (1.0109186190288e-4). Final tolerance refinement to 1e-11 and 1e-13, FD step .001, retained original assertion <1e-4. No failed run suppressed. ODE starts at x=1e-5 using regular leading series, not interval-certified; no moving metric, laboratory or CI validation. Shapes, tuned plateau, bump locations, widths, perturbations, solver tolerances and random seed investigator-selected. No fitted experimental values.

Executed replay (final):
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
w=.08
G=lambda x:bump(x,.55,w)-bump(x,.25,w)
def tip(x,d):return np.exp((1-smooth((x-.8)/.7))*np.log(np.sin(x)))+d*G(x)
def taper(s,kind):
 h=smooth(s)
 log=-s*h
 if kind=='power':log=-(1-h)*2*np.log1p(s)*h-s*h
 if kind=='random':log+=bump(s,.5,.49)*sum(co[j]*np.sin((j+1)*np.pi*s) for j in range(3))
 return np.exp(log)
def iv(f,E,interval,y,tol,dense=False):
 def rhs(x,y):
  v=f(x);return [y[1]/v,-E*v*y[0]]
 r=solve_ivp(rhs,interval,y,rtol=tol,atol=tol*.03,max_step=.015,dense_output=dense,method='DOP853');assert r.success;return r
def tsol(E,d,tol):
 x=1e-5;return iv(lambda x:tip(x,d),E,(x,a),[1-E*x*x/4,-E*x*x/2],tol,True)
def output(E,d,l,kind,tol):
 y=tsol(E,d,tol).y[:,-1];k=np.sqrt(E);c=np.cos(k*l);s=np.sin(k*l);z=[c*y[0]+s*y[1]/k,-k*s*y[0]+c*y[1]]
 return iv(lambda x:taper(x,kind),E,(0,1),z,tol).y[:,-1]
def B(E,d,l,kind,tol):
 u,p=output(E,d,l,kind,tol);return p/(end*u)-.5
maxder=maxpole=maxphase=maxflux=maxgrid=0.;old={};count=0
for tol in [1e-11,1e-13]:
 for kind in ['exp','power','random']:
  def F(l):
   u,p=output(m2,0,l,kind,tol);return p-end*u/2
  l=brentq(F,0,2*np.pi,xtol=1e-13);u,p=output(m2,0,l,kind,tol);assert abs(B(m2,0,l,kind,tol))<1e-9
  r=tsol(m2,0,tol);D=quad(lambda x:G(x)*((r.sol(x)[1]/tip(x,0))**2-m2*r.sol(x)[0]**2),.17,.63,points=[.17,.25,.33,.47,.55,.63],epsabs=1e-12)[0]/(end*u*u);assert D>0
  fd=(B(m2,.001,l,kind,tol)-B(m2,-.001,l,kind,tol))/.002;err=abs(fd/D-1);maxder=max(maxder,err);print("deriv",D,fd,err,flush=True);assert err<1e-4
  for d in [-.02,-.005,-.001,.001,.005,.02]:
   beta=B(m2,d,l,kind,tol);assert np.sign(beta)==np.sign(d)
   kappa=brentq(lambda k:k+B(m2-k*k,d,l,kind,tol),-2*abs(beta),2*abs(beta),xtol=1e-14);err=abs(kappa/(-beta)-1);maxpole=max(maxpole,err);assert err<.03 and np.sign(kappa)==-np.sign(d)
   k=abs(beta);b=B(m2+k*k,d,l,kind,tol);S=(1j*k+b)/(1j*k-b);pred=(1j+np.sign(d))/(1j-np.sign(d));maxphase=max(maxphase,abs(S-pred));maxflux=max(maxflux,abs(abs(S)-1));assert abs(S-pred)<.03;count+=1
  k=1e-4;b=B(m2+k*k,0,l,kind,tol);S=(1j*k+b)/(1j*k-b);assert abs(S-1)<.01
  if kind in old:maxgrid=max(maxgrid,abs(l-old[kind][0]),abs(D-old[kind][1]))
  old[kind]=(l,D)
  print(tol,kind,'Lplateau',l,'u',u,'D',D,'FD',fd,'critical phase defect',abs(S-1),flush=True)
print('count',count,'maxder',maxder,'maxpole',maxpole,'maxphase',maxphase,'maxflux',maxflux,'maxrefinement',maxgrid)
~~~

Manager audit request: check fixed-energy shape derivative including normalization, pole jet, global area and Gauss curvature constraints, pole sheet and scope (NOT constant-curvature modular surface). No independent audit claimed. RESUME HERE: test whether the *true* bound mode on negative detuning provides a reciprocal restoring generalized force toward threshold under conserved wave action, versus away from it, including independent elastic energy and localization normalization. Do not repeat generic phase/delay scans or the previous artificial transducer. A static shape law alone is not dynamics. No arithmetic-specific selection or broad decisive falsification. Schedules unchanged.
