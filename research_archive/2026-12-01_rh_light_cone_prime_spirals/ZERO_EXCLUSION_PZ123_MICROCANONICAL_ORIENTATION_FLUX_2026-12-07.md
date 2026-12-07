# P-Z123 — 2026-12-07 — Exact directional orientation flux at fixed angular momentum

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped Hamiltonian identity and local certificate. P1/G1 OPEN. Manager audit requested. Read root AGENTS, research state/log openings, protocol, continuity, BOARD through P-M130 (blob 17477847), own ZERO_EXCLUSION 9dcabf1b, CONE_ENERGY 66f5f61a, SCATTERING 9a87e999, and direct predecessor P-Z122 commit c9f848cdebcf9f30c874044d7f6a319086daadf4. Searched board and these specialist files for rotor/orientation microcanonical and orthogonal flux. Prior I111 and M-series already use shell/section flux identities, not the exact radial integral below for this specific receiver. No novelty claim for microcanonical transition-state methods. Auxiliary files and full historical chats not exhaustively recovered; no new root CI read this cycle. No old files, gates, workflows, schedules modified.

## Autonomous model and exact physical prediction

Use P-Z122 planar harmonic receiver x, canonical momentum v, two free stiffness rotors theta_i with angular momenta L_i and inertia I_i, nonnegative couplings g_i, base w>0. H=(|v|²+w²|x|²+sum_i [L_i²/I_i+g_i(n_i dot x)²])/2, n_i=(cos theta_i,sin theta_i). Conserved total J=cross(x,v)+L1+L2, I=I1+I2. Use the same dimensionless units as P-Z122 (time 1/omega_ref, energy m ell² omega_ref², inertia m ell², angular momentum m ell² omega_ref). No arithmetic input or fitted coefficients. Unlike P-Z122, observable is stationary directional crossing flux, not a selected trajectory's crossing count.

Canonical coordinates alpha=theta1, delta=theta2-theta1, y=R(-alpha)x, p=R(-alpha)v. The canonical one-form becomes p dot dy + J d alpha + L2 d delta. Fix J and divide out common rotation; measure dy dp d delta d L2. Writing c=cross(y,p), Ired=I1 I2/I, square completion gives
H_J = h0(y,p,delta) + (L2-I2(J-c)/I)²/(2 Ired),
h0 = |p|²/2 + (J-c)²/(2 I) + V(y,delta).
At the specific section delta=pi/2 (one section modulo 2pi), the two stiffness axes are orthogonal. Then V=k(theta)r²/2 with r=|y|, theta measured from the softer axis and k(theta)=k0+d sin² theta, k0=w²+min(g1,g2), d=|g1-g2|. Positive directional flux at fixed E,J is the integral of delta_D(E-H_J) times max(delta_dot,0) over the section, where delta_D denotes Dirac delta. Substitute u=(L2-I2(J-c)/I)²/(2 Ired) on the positive-speed half-line; du=delta_dot dL2. This gives exactly
Fplus(E,J)= integral_{h0<E} dy dp.
No dependence on inertia partition at fixed I, including unequal g. The shell normalization (density of states Z) DOES depend on partition; integrate L2 against shell delta, obtaining sqrt(2 Ired)/sqrt(E-h0) wherever E>h0. Thus Z is proportional to sqrt(Ired) at fixed I,E,J,g,w. With invariant normalized microcanonical initial ensemble the expected positive crossing count per unit time is Fplus/Z by the section flux identity (regular shell, transverse hits a.e.). It scales as Ired^(-1/2), even though the unnormalized flux is invariant. No ergodicity assumed, and this is not an individual return-time distribution.

For the remaining two momenta, Hessian A=Id+(J0 y)(J0 y)^T/I, J0 a positive right-angle rotation, det A=1+r²/I. The minimum in p occurs at p=J J0 y/(I+r²), giving U=J²/[2(I+r²)]+k(theta)r²/2. Ellipse area 2pi(E-U)_+/sqrt(1+r²/I). Therefore
Fplus = 2pi integral_0^{2pi} integral_0^infty (E-U)_+ r dr dtheta /sqrt(1+r²/I).
Take J> I sqrt(k0+d), E<J²/(2I), and define B(k)=J sqrt(k)-I k/2. Substitute s=sqrt(I+r²), so r dr/sqrt(1+r²/I)=sqrt(I) ds. For each accessible angle the positive interval is s_-<s<s_+, both above sqrt(I), roots of k s^4-2(E+k I/2)s²+J²=0. Their product s_-s_+=J/sqrt(k); difference squared 2(E-B(k))/k. The primitive of E-U is (E+k I/2)s-k s³/6+J²/(2s). Evaluating at both roots gives k(s_+-s_-)³/3 exactly. Consequently the section flux is
Fplus(E,J) = C integral_0^{2pi} (E-B(k(theta)))_+^(3/2) / sqrt(k(theta)) dtheta,
C=2pi sqrt(I) 2^(3/2)/3.
No asymptotic approximation in this formula within the stated energy and J regime. The conditional energy threshold is the one from P-Z122, not a new RH criterion.

Equal stiffness couplings d=0: Fplus=(2pi C/sqrt(k0)) epsilon^(3/2), exactly, for epsilon=E-B(k0)>0 in the stated regime. Unequal d>0: B'(k0)=(J/sqrt(k0)-I)/2>0. Two isolated angular minima replace the circle of minima. Near each, B(k(theta))-B(k0)=(d B'(k0)) theta²+O(theta^4). Rescale theta by sqrt(epsilon/[d B'(k0)]); compact rescaled support and dominated convergence give
Fplus ~ [C/sqrt(k0)] [3pi/(4 sqrt(d B'(k0)))] epsilon².
Here integral_{-1}^1(1-u²)^(3/2)du=3pi/8; there are two minima. Hence changing symmetry at fixed total stiffness shifts the crossing-flux exponent by 1/2 despite energy and angular momentum remaining conserved. This is a phase-space degeneracy effect, not an arithmetic selector. Further, for d=O(epsilon) and k0 tending to a fixed admissible value, Fplus/epsilon^(3/2) tends to C/sqrt(k0) times integral (1-lambda sin² theta)_+^(3/2) dtheta, lambda=lim d B'(k0)/epsilon. This analytic crossover (not numerically tested here) explains noncommutation of d->0 and epsilon->0 in the fixed-d exponent. No fitted scale.

Physical protocol: calibrated planar mass/stiffness resonator with independently free anisotropy axes. Prepare fixed E,J shell ensemble rather than a common handpicked initial rotor phase. Measure signed crossings of delta=pi/2 and independently estimate shell volume Z (or compare rates at fixed Ired); infer Fplus. Scan epsilon relative to independently calibrated threshold for equal, power-law-asymmetric and randomized positive stiffness profiles at same total stiffness. Vary Ired separately while preserving I; rate ratio prediction is sqrt(Ired_old/Ired_new), not a claim that each trajectory speeds up this way. Need sufficiently long stationary ensemble sampling, actual torque-free isolation, measured inertia, energy/angle calibration, and account for loss, finite section width and crossing-direction resolution. The shell rate formula assumes invariant ensemble preparation and regular energy; no assertion of mixing or relaxation. No laboratory experiment or numerical time-trajectory sampling of normalized flux. The zero receiver invariant is not used as an ensemble proxy.

## Executed local certificate

Python NumPy/SciPy /tmp/pz123.py, local exit 0. 15 section-flux calculations and 15 independent radial quadrature comparisons at J=5,I=2,w=1,total g=2 and epsilon=10^-2 through 10^-6. Seed 123. Equal g=(1,1): B=5.0710678118654755, prefactor 37.220609064740685, last ratio to asymptotic 1.0000000002096674, last decade slope 1.4999999998842806. Power g=(1.27036621,.72963379): B=4.846143330136405, prefactor 21.504002553782588, ratio 1.0000001999696224, slope 2.00000079127918. Random g=(1.44804186,.55195814): B=4.67692245497118, prefactor 16.68199215580929, ratio 1.0000001062405321, slope 2.0000004696173703. Maximum relative closed-radial versus quadrature discrepancy 1.4721557306529576e-13. Both use common angular quadrature and analytic radial roots; not independent full phase-space simulations. 27 algebraic positive momentum root/speed checks over three inertia splits, three c and three excess energies. All programmed assertions passed. No claimed numerical verification of normalized rate scaling, which is an analytic consequence of the shell measure. No finite numerical extrapolation used as proof.

Executed replay:

~~~python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
I,J,w,G=2.,5.,1.,2.
rng=np.random.default_rng(123)
profiles={'flat':np.ones(2),'power':np.arange(1,3,dtype=float)**(-.8),'random':rng.uniform(.4,1.6,2)}
profiles={n: G*a/a.sum() for n,a in profiles.items()}
F=lambda k:J*np.sqrt(k)-I*k/2
C=2*np.pi*np.sqrt(I)*2**1.5/3

def flux(g,eps,numeric=False):
 k0=w*w+min(g);d=abs(g[0]-g[1]);E=F(k0)+eps
 assert E<J*J/(2*I) and J>I*np.sqrt(k0+d)
 def k(t):return k0+d*np.sin(t)**2
 if d==0 or E>=F(k0+d): upper=np.pi/2
 else: upper=brentq(lambda t:F(k(t))-E,0,np.pi/2,xtol=1e-14)
 def calc(t):
  a=k(t); e=E-F(a)
  if e<=0:return 0.
  if not numeric:return C*e**1.5/np.sqrt(a)
  A=E+a*I/2;disc=np.sqrt(e*(2*J*np.sqrt(a)+e));lo=np.sqrt((A-disc)/a);hi=np.sqrt((A+disc)/a)
  def rint(s):
   return a*(hi*hi-s*s)*(s*s-lo*lo)/(2*s*s)
  return 2*np.pi*np.sqrt(I)*quad(rint,lo,hi,epsabs=1e-16,epsrel=1e-10)[0]
 return 4*quad(calc,0,upper,epsabs=1e-16,epsrel=1e-9)[0]
maxerr=0
for n,g in profiles.items():
 k0=w*w+min(g);d=abs(g[0]-g[1]);z=J/np.sqrt(k0)-I
 pref=C/np.sqrt(k0)*(2*np.pi if d==0 else 3*np.pi/(4*np.sqrt(z*d/2)))
 p=1.5 if d==0 else 2.
 es=np.array([1e-2,1e-3,1e-4,1e-5,1e-6]);out=[]
 for e in es:
  f=flux(g,e);direct=flux(g,e,True);err=abs(f/direct-1);maxerr=max(maxerr,err);assert err<1e-7;out.append(f)
 ratio=out[-1]/(pref*es[-1]**p);assert abs(ratio-1)<1e-4
 if d==0:assert max(abs(np.array(out)/(pref*es**p)-1))<1e-8
 print(n,g,'barrier',F(k0),'pref',pref,'flux',out,'final ratio',ratio,'slope',np.log(out[-2]/out[-1])/np.log(10))
for i1 in [.2,1.,1.8]:
 i2=I-i1;red=i1*i2/I
 for q in [-3.,.1,2.]:
  center=i2/I*(J-q)
  for e in [.002,.03,.4]:
   L=center+np.sqrt(2*red*e);speed=(L-center)/red
   assert abs((L-center)**2/(2*red)/e-1)<1e-12
   assert abs(speed/((L-center)/i2+(L-center)/i1)-1)<1e-12
print('max radial check',maxerr)
~~~

RESUME HERE: P1/G1 OPEN. This is a scoped standard-mechanics discriminator; no independently generated prime-log spectrum, no substantial new fundamental discovery or decisive broad falsification. No routine user notification. Manager audit requested of the symplectic reduction, exact radial primitive and normalization. Do not continue another static threshold sweep; retire this rotor flux family unless an independent time-resolved observable discriminates endogenous dynamics from phase-space measure. Arithmetic echo tail remains unpaid. Investigator-selected model, profiles and ensemble; no independent CI/lab. Historical retrieval incomplete. Preserve all old work and schedules.
