# PSI129 — transverse reciprocal action reservoir: exponent survives, coefficient and energy support do not

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped theorem and local checks); P1/G1 OPEN. Manager handoff. Preflight: root AGENTS, state 91e1c96f and log 4fccb595 (head/tail, not exhaustive), protocol ca67d897, continuity 61459cfd, BOARD e7e2607e (M142 tail), prior CI summary 3ac8e85c (unrelated b879e14, gates open), full PSI128 commit d560dea46c35732568a46123462391fba879ad10. Local directory AGENTS 404. Current conversation contains PSI119–128 summaries and the redirected instructions; full historical discussions not recovered. Prior PSI128 establishes passive axial coupling law including coefficient and initial B/E<=1+o(1); this is a different model with transverse reciprocal coupling. No native Cathedral gates, workflows or old notes touched.

## Model and exact distinction

Use PSI128 units: length R, time 1/omega, mass M, energy MR²omega², all variables below nondimensional. For a>2, define the autonomous canonical Hamiltonian
H=(p_x²-a²x²+p_z²-z²)/2+(1+c x)J, J=(P²+Q²)/2.
Take |c|<1/L on the launch aperture and |c| may exceed 1: the formula then has negative oscillator energy outside |x|<1/|c|. To keep the bath physically positive along slow-winning paths, use a positive smooth continuation of the frequency outside the launch region OR restrict |c|<1. The exact global calculation below uses the linear profile up to the detectors, so **positive bath throughout the detector domain requires |c|<1**. The larger-c controls are exact Hamiltonian stress tests, not positive-frequency physical reservoirs throughout. A separate positive-domain replay with |c|<1 is the next check if not executed below. The positivity distinction is essential; no claims about the modified continuation's coefficient are made here.

J is conserved, but B=(1+cx)J is not: Bdot=cJ p_x. Reaction force x''=a²x-cJ, oscillator angular velocity 1+cx, z''=z. The origin's instability rates stay a,1. This action-preserving coupling is a special reciprocal oscillator model (coordinate-dependent kinetic AND potential coefficients); it is not a generic fixed-mass spring or thermalizing reservoir.

At z=0, |x|<=L, p_z>0, take directional Liouville microcanonical flux dx dp_x dJ dtheta (theta constant factor cancels); first hit z=1 vs |x|=1. Let e=sqrt(2E), x_c=cJ/a², y=x-x_c, v=y+p_x/a and w=p_z(0)>0. Completing the square gives
H=(p_x²-a²(x-x_c)²)/2+(p_z²-z²)/2+J+c²J²/(2a²).
Hence w²=e²-2J-c²J²/a²+a²v(2y-v);
T=asinh(1/w), x(T)=x_c+y exp(-aT)+v sinh(aT).
When |x_c|<1, first arrival is equivalent (apart from ties) to |x(T)|<1: if x goes outside either wall, an interior excursion with both endpoints inside would require a forbidden maximum/minimum because x''=a²(x-x_c). This is exact even when B becomes negative outside the aperture in the mathematical stress tests.

Proof of localization: let e<=e_max, Jmax=(e_max²+a²L²)/(2(1-|c|L)), X=|c|Jmax/a², Y=L+X, V=Y+sqrt(e_max²+a²L²)/a. These bound |x_c|, |y|, |v| by initial energy and positive frequency on the aperture. Assume X<1, e_max²+a²L²<=1 and C(4a²Y)^(a/2) V^(a/2-1)<1, C=(1+L+2X)2^(2-a), as verified for the numerical controls. Since sinh(aT)>= (2/w)^a/4, a slow winner has |v|<=C w^a. If w²>=2e² then w²<=4a²Y |v|, impossible by the strict aperture inequality. Thus w²<2e², |v|=O(e^a), J<=e²/2+O(e^a). For fixed x, b=2J/e² in [0,1), s=v/e^a, w/e -> sqrt(1-b), x(T) -> 2^(a-1)s/(1-b)^(a/2). Ties and b=1 null; compact rescaled support yields dominated convergence. The accepted flux numerator after removing the theta factor is
N(e) ~ a L 2^(2-a)/(1+a/2) e^(a+2).
The denominator is D(e)=(2/3) integral_{-L}^L (e²+a²x²)^(3/2)/(1+cx) dx; hence D0=(2/3)a³ integral |x|³/(1+cx) dx. Pair x and -x to see D0 strictly exceeds the uncoupled value a³L⁴/3 for c!=0. Consequently the exponent a/2+1 is unchanged but the probability coefficient is strictly smaller. This is a phase-volume effect, not an arithmetic selection rule.

The stronger counterexample to transferring PSI128's energy-support assertion is exact even for 0<|c|<1: choose fixed x with cx>0 and b in (1/(1+cx),1), v=0, J=e² b/2. For sufficiently small e, w²>0, x(t)=x_c+y exp(-at) remains inside the detectors and z hits first, yet B_initial/E=(1+cx)b>1 independently of e. An open neighborhood in scaled coordinates also wins. The stable manifold is displaced by O(e²), larger than its O(e^a) acceptance width, so the bath's initial energy can exceed excess energy by a fixed fraction without changing the instability exponent. This is supplied by a different partition of the conserved Hamiltonian, not creation of energy. The coupled law is observable by measuring the launch aperture, bath action and energy separately, first-hit probability, and instability rates, with matched c=0 control. Exponent is continuously rate-dependent; no reason to identify it with RH.

## Executed local certificate

The following original stress-test script was run in the container via OPENBLAS_NUM_THREADS=1 python /tmp/psi129.py, exit 0. It verifies 648 boundary roots, 48 direct canonical ODE integrations and 12 denominator comparisons. Rates [2.25,2.618033988749895,2.6074530975063865], c=[0,8,-8,-4.789730188583555], L=.025. Max relative local width errors for e=.01,.001,.0001: .006418481027300249, .000366234949724209, .00011592571600238522. Max absolute energy discrepancy 8.766761357928855e-16; max final coordinate error 5.594084351301376e-08. Max B_initial/E 1.121; fractional bath change 5.095785748692414 (not a physical positive-energy result in general because of the strong profiles). Coefficient ratio D00/D0=.973242497713606 for |c|=8, .990429525413353 for random c; no arithmetic distinction. Golden, generic rational and seeded random rates chosen as controls, not as fits.

~~~python
import numpy as np
from math import sqrt,asinh,sinh,exp
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(129); L=.025
rates=[2.25,(3+sqrt(5))/2,float(rng.uniform(2.3,3.1))]
cs=[0.,8.,-8.,float(rng.uniform(-9,9))]
es=[.01,.001,.0001]
roots=0; runs=0; max_energy=0; max_state=0; excess=0; max_bath_change=0; err={e:0 for e in es}; denominator=[]
for a in rates:
 for c in cs:
  D0=2/3*a**3*quad(lambda x:abs(x)**3/(1+c*x),-L,L,epsabs=1e-18)[0]
  D00=a**3*L**4/3
  assert D0>=D00*(1-1e-12)
  denominator.append((a,c,D00/D0))
  emax=max(es); Jmax=(emax**2+a*a*L*L)/(2*(1-abs(c)*L)); xcmax=abs(c)*Jmax/a**2
  Y=L+xcmax; V=Y+sqrt(emax**2+a*a*L*L)/a
  C=(1+L+2*xcmax)*2**(2-a)
  assert xcmax<1 and emax**2+a*a*L*L<=1 and C*(4*a*a*Y)**(a/2)*V**(a/2-1)<1
  for e in es:
   for x in [-.9*L,0.,.9*L]:
    for b in [.2,.65,.95]:
     J=e*e*b/2; xc=c*J/a**2; y=x-xc; v0=2**(1-a)*(1-b)**(a/2)*e**a
     def state(r):
      v=r*v0; px=a*(v-y); w2=e*e-2*J-c*c*J*J/a**2+a*a*v*(2*y-v)
      assert w2>0
      w=sqrt(w2); T=asinh(1/w); xf=xc+y*exp(-a*T)+v*sinh(a*T)
      return xf,px,w,T
     hi=brentq(lambda r:state(r)[0]-1,.1,2,xtol=1e-12); lo=brentq(lambda r:state(r)[0]+1,-2,-.1,xtol=1e-12); roots+=2
     err[e]=max(err[e],abs((hi-lo)/2-1))
     if b==.95 and c*x>0:
      assert abs(state(0)[0])<1
      excess=max(excess,(1+c*x)*b)
     if e==.001 and x!=0 and b in [.2,.95]:
      r=.5*hi; xf,px,w,T=state(r); Q=sqrt(2*J)*np.cos(.37); P=sqrt(2*J)*np.sin(.37)
      def rhs(t,s):
       x,px,z,pz,Q,P=s; O=1+c*x; return [px,a*a*x-c*(Q*Q+P*P)/2,pz,z,O*P,-O*Q]
      sol=solve_ivp(rhs,[0,T],[x,px,0,w,Q,P],method='DOP853',rtol=2e-12,atol=2e-15,max_step=.04)
      assert sol.success
      X,VX,Z,VZ,Q,P=sol.y; B=(1+c*X)*(Q*Q+P*P)/2; H=(VX*VX-a*a*X*X+VZ*VZ-Z*Z)/2+B
      max_energy=max(max_energy,max(abs(H-e*e/2))); max_state=max(max_state,abs(X[-1]-xf),abs(Z[-1]-1)); max_bath_change=max(max_bath_change,abs(B[-1]/B[0]-1)); runs+=1
assert roots==648 and runs==48
assert err[es[-1]]<err[es[0]] and err[es[-1]]<.1
assert max_energy<1e-9 and max_state<1e-4 and excess>1
print('rates',rates,'couplings',cs,'roots',roots,'ODE runs',runs)
print('max width error',err,'energy drift',max_energy,'state error',max_state,'max initial B/E for slow winner',excess,'max fractional bath change',max_bath_change)
print('coefficient ratios',denominator)
~~~

Limitations: selected Hamiltonian, action conserved, prepared directional flux, no generic mixing, no interval numerics, no independent audit or CI of this note, incomplete historical retrieval. The mathematical theorem covers |c|<1 as well as the larger controls, but physical positivity is restricted as stated. No prime logarithms or zeta data in dynamics. No fundamental discovery or broad falsification, no user notification. Manager: audit support inequality, completed square, flux denominator, positive-domain distinction and energy-excess counterexample. RESUME HERE: perform physically positive transverse controls with b near one, then pivot from separable/near-integrable escape to autonomous mixed oscillator spectra with independent spectral observables (coordinate with M136; avoid other specialists' lane).