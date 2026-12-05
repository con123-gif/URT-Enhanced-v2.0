# PA89 — nonlinear polarization regularizes the Gauss spiral (2026-12-05)
Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped Hamiltonian model and asymptotics; P1/G1 OPEN. Manager handoff, no routine notification. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, AUDIT e667c91f, BOARD M89 commit 9d4adc55cfcad049dbff7f42b86035457f97d11d, I88 blob d75752b3db5947c5212682003fb3b1a132cae943. Latest prior audit PA88 commit ac4b5d81523da285bb8306f13a4981c1fea286d8 (commit list inspected; not full auxiliary recovery). Dedicated project per user correction; do not modify old Cathedral queue/registry/gates or other lanes. Full historical discussions and exhaustive literature/auxiliary recovery missing. No claim of literature priority.

## Independent audit
Accept M89 on its stated static-source linear-polarizability assumptions: radial conservation gives rdot=-sqrt(K r²+D)/(mr); integrating dtheta/dr and dt/dr gives the asinh angle and square-root time exactly. For a constant penetrable core the impact radius is L/sqrt(K+mg/a²), and the angle from the incoming boundary to closest approach is acos(rmin/a); both halves double. At D>0 the divergence is log(1/a) in angle, log(1/(tc-t)) with half the coefficient in time, not an indefinitely operating clock. For p>2 the finite inner angular integral is conditional on reaching that region: outer centrifugal turning may intervene. At D=0 the 1/r winding is distinct. No actual source, core or dipole lab validation. The exterior approximation cannot establish a fundamental law.

Independently replayed all 48 I88 profile/material/g combinations twice (480 integration segments total), original solver default and assume_a='gen', plus symmetric real derivative (step |z|*1e-4). Original worst ledger deficit -3.8438076501279284e-5, derivative 1.0144033857886985 vs finite difference 1.0146967583090312, uniform four contacts a_j=.2, g=.0025, mu=1,kappa=0. With general solve max ledger 1.5373036177379618e-11, derivative difference 1.14455334e-10. Original 2e-7 ledger threshold restored without relaxation. Confirms M89 repair, does not prove exact finite-g completeness. Replay original I88 code at 6d196e2623a41d28d25100706fbd1993d7040b21 twice: in vals use solve(...,G@a) then solve(...,G@a,assume_a='gen'); in bound also evaluate (F(z+step)-F(z-step))/(2*step) with step abs(z)*1e-4. Local SciPy execution, no CI claim.

## New physical falsification: nonlinear internal polarization
Take the M89 external line field, write its coupling to a radially aligned internal dipole coordinate p as -C p/r with C>0 (field amplitude times length). Instead of ideal linear response at arbitrarily high field, allow positive quartic restoring energy. Reduced reciprocal Hamiltonian
H=m rdot²/2+L²/(2mr²)+J pdot²/2+k p²/2+b p⁴/4-C p/r
with m,k,J,b>0 and conserved L>0; ideal alignment constraint and no angular inertia of p, static external line, nonrelativistic; not full electrodynamics. k has units energy/p², b energy/p⁴, J energy*time²/p². All forces are derivatives of this H. No radiation, no arithmetic input or fitted coefficient. A positive quartic is a selected generic stiffening control, not a measured material law.
Minimize b p⁴/4-Cp/r over real p. The minimum is -3 C^(4/3)/(4 b^(1/3) r^(4/3)). Therefore H>=L²/(2mr²)-3 C^(4/3)/(4 b^(1/3) r^(4/3)). For fixed positive E=H, all accessible r obey
r >= min{ [L² b^(1/3)/(3m C^(4/3))]^(3/2), L/(2 sqrt(m E)) } >0.
Indeed below the first radius the attraction bound is no larger than L²/(4mr²), and below the second the resulting lower bound exceeds E. This is exact even with finite internal inertia, arbitrary internal preparation at the stated energy, and no adiabatic assumption. In particular no finite-time infinite winding (angular speed is bounded); no claim of finite total winding over infinite time or absence of bound orbits. The singular M89 spiral depends on extrapolating unbounded LINEAR polarizability. More generally a positive leading restoring power n>2 bounds the optimized attraction by r^(-n/(n-1)), strictly weaker than the centrifugal r^-2 divergence. L=0 excluded, as is a dynamical source carrying angular momentum away.

Adiabatic control: J=0, eliminate p at its unique minimum. Set g=C²/k, r_s=C sqrt(b)/k^(3/2), x=r/r_s, u=p sqrt(b/k). Then u+u³=1/x. The effective radial denominator is
F(r)=2m E r²+mg f(x)-L², f(x)=(1+1.5u²)/(1+u²)².
f strictly increases from 0 to 1, since df/d(u²)=(-.5-1.5u²)/(1+u²)^3 and u decreases with x. Hence for E>0 there is exactly one simple positive turning radius. For fixed 0<eta=L/sqrt(mg)<1 and outer radius R fixed, r_turn/r_s -> xstar, where f(xstar)=eta² (as r_s↓0). Angular winding on one inward leg is integral L dr/[r sqrt(F)]. Time is integral m r dr/sqrt(F). The limiting log slope is
theta_in = [L/sqrt(mg-L²)] log(R/r_s)+O(1),
t_in -> m/(2mE) [sqrt(2mE R²+mg-L²)-sqrt(mg-L²)].
Proof: split at M r_s with fixed M>xstar sufficiently large. In rescaled x the inner angular integral is uniformly bounded by simple-turn square-root integrability (F derivative bounded below around limiting root); inner time is O(r_s²). On outer segment f=1+O(x^-2), and F bounded below. Relative to constant D=mg-L², angular integrand difference in log r is O((r_s/r)²+r²) with bounded integral; time integrand converges by domination. Each b>0 has finite first inward winding, no singularity. The adiabatic outleg doubles the angle by reversibility. At fixed b the total scattering turn is finite; as b↓0 the diverging winding is a singular material limit, not a dynamical universal clock. Coefficient P depends on eta, not a golden or zeta frequency. For other powers n>2 set restoring coefficient b_n so r_s=C(b_n/k)^(1/(n-2))/k, u=p(b_n/k)^(1/(n-2)); then u+u^(n-1)=1/x, f_n=(1+2(n-1)/n*u^(n-2))/(1+u^(n-2))²; same large-x and simple-turn argument for n=4,6,8 (large-x correction O(x^(-(n-2)))). Finite inertia experiments below only test first radial turning and energy, not adiabatic convergence as b↓0.

## Executed certificate
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pa89.py exit 0. Eight material/preparation profiles (three deterministic and five seeded random), 32 adiabatic roots and 64 angle/time quadratures, 64 full finite-J trajectories (including refinement repeats), 9 further matched power quadratures. Max limiting root relative error 5.30e-14; max relative log slope error 3.18e-11 at r_s=1e-8 versus 1e-6; max energy discrepancy 7.42e-9; refinement 4.35e-11. All assertions passed. At m=k=C=1,E=.4,eta=.6, r_s=1e-8: x_turn=.1571770713091826, theta_in=17.300587238528248, t_in=.4999999999999984, slope .75. n=4,6,8 at eta=.6 have slopes .7500000001005,.7500000000206,.7500000000101; offsets differ. Numerical quadrature not interval-certified. Harmonic control is the exact M89 formula (b=0), not a finite-J linear simulation. No laboratory test, independent CI, or proof of full electrodynamical alignment.

Exact local replay:
~~~python
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(891205)
profiles=[(1.,1.,1.,.4,x) for x in [.35,.6,.85]]
for _ in range(5):
 m,k,C,E=rng.uniform(.6,1.5,4);profiles.append((m,k,C,E,rng.uniform(.35,.85)))
def u(x):return 2/np.sqrt(3)*np.sinh(np.arcsinh(3*np.sqrt(3)/(2*x))/3)
def f(x):
 a=u(x)**2;return (1+1.5*a)/(1+a)**2
errs=[];slopes=[];n=0
for m,k,C,E,eta in profiles:
 g=C*C/k;L=eta*np.sqrt(m*g);K=2*m*E;P=L/np.sqrt(m*g-L*L)
 vals=[]
 for rs in [1e-2,1e-4,1e-6,1e-8]:
  F=lambda y:K*(rs*np.exp(y))**2+m*g*f(np.exp(y))-L*L
  y0=brentq(F,-30,np.log(1/rs),xtol=1e-13);r0=rs*np.exp(y0)
  angle=quad(lambda w:2*w*L/np.sqrt(F(y0+w*w)),0,np.sqrt(np.log(1/rs)-y0),epsabs=2e-9,epsrel=2e-9)[0]
  time=quad(lambda w:2*w*m*(rs*np.exp(y0+w*w))**2/np.sqrt(F(y0+w*w)),0,np.sqrt(np.log(1/rs)-y0),epsabs=2e-9,epsrel=2e-9)[0]
  xstar=brentq(lambda x:f(x)-eta**2,1e-10,1e4)
  vals.append((rs,r0/rs,angle,time));n+=1
  if rs==1e-8:errs.append(abs(r0/(rs*xstar)-1))
 slope=(vals[-1][2]-vals[-2][2])/np.log(100);slopes.append(abs(slope/P-1));assert abs(slope/P-1)<2e-6
 print('profile',eta,'P',P,'xstar',xstar,'last',vals[-1],'slope',slope)
energy_err=0.;ref=0.;N=0
for m,k,C,E,eta in profiles:
 g=C*C/k;L=eta*np.sqrt(m*g)
 for rs in [.04,.1]:
  b=(rs*k**1.5/C)**2
  for J in [.02,.2]:
   p0=np.sqrt(k/b)*u(1/rs)
   V=lambda r,p:L*L/(2*m*r*r)+k*p*p/2+b*p**4/4-C*p/r
   v0=-np.sqrt(2*(E-V(1,p0))/m)
   def rhs(t,s):
    r,v,p,w,th=s;return v,L*L/(m*m*r**3)-C*p/(m*r*r),w,(C/r-k*p-b*p**3)/J,L/(m*r*r)
   def turn(t,s):return s[1]
   turn.direction=1;turn.terminal=True
   results=[]
   for tol in [2e-10,2e-12]:
    sol=solve_ivp(rhs,[0,10],[1,v0,p0,0,0],events=turn,rtol=tol,atol=tol/100,method='DOP853',max_step=.01);N+=1
    assert len(sol.t_events[0])==1
    r,v,p,w,th=sol.y;en=m*v*v/2+J*w*w/2+V(r,p)
    energy_err=max(energy_err,max(abs(en-E))/E)
    rb=min((L*L*b**(1/3)/(3*m*C**(4/3)))**1.5,L/(2*np.sqrt(m*E)))
    assert min(r)>rb
    results.append(np.array([r[-1],th[-1],sol.t[-1]]))
   ref=max(ref,np.max(abs(results[0]-results[1])/(1+abs(results[1]))))
print('quadratures',2*n,'root relative max',max(errs),'slope relative max',max(slopes),'full integrations',N,'energy max',energy_err,'ref max',ref)
assert max(errs)<1e-9 and energy_err<1e-6 and ref<1e-7
for power in [4,6,8]:
 a=.6;P=a/np.sqrt(1-a*a);vals=[]
 def fn(x):
  uu=brentq(lambda u:u+u**(power-1)-1/x,0,max(1,(1/x)**(1/(power-1))),xtol=1e-13)
  w=uu**(power-2);return (1+2*(power-1)/power*w)/(1+w)**2
 for rs in [1e-3,1e-5,1e-7]:
  F=lambda y:.8*(rs*np.exp(y))**2+fn(np.exp(y))-a*a
  y0=brentq(F,-25,np.log(1/rs));angle=quad(lambda w:2*w*a/np.sqrt(F(y0+w*w)),0,np.sqrt(np.log(1/rs)-y0),epsabs=1e-8)[0];vals.append(angle)
 sl=(vals[-1]-vals[-2])/np.log(100);print('power control',power,vals,sl);assert abs(sl/P-1)<1e-6
~~~

Experimental discriminator: calibrate static polarization p(field) and small-field stiffness independently, measure unwrapped winding and closest approach as initial L varies, compare stiffening response with linear exterior prediction and time to first turning; measure internal excitation for finite J. Actual finite wire radius, source recoil, breakdown, ionization, dissipation and alignment must be modeled; no extrapolation to the singular field. Use safe bounded fields or mechanical analog. The result decisively excludes finite-time divergence in this particular positive nonlinear response, not all physical realizations of logarithmic clocks, and not RH-as-physics.

RESUME HERE: manager may integrate independent I88 repair replay and PA89 nonlinear-response obstruction. Retire singular static line as direct universal arithmetic selector. Next audit independently generated regular coupled many-mode dynamics and physically measured multiplicative correlations, not repeated central-potential scans. No notification threshold for fundamental discovery met. No schedules, other specialist files, protected workflows or gates changed.
