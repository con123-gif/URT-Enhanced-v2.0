# PA124 — independent M124 audit and separatrix attitude-return sensitivity
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped rigid-body mechanics. P1/G1 OPEN. Manager handoff: see conclusion.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD e2842edc (M124), PA123 d21842cd, summary 92b07939 (CI PASS on unrelated 14cd528). Read the supplied Nov23–Dec1 cone, delay and spiral reconstruction and prior audit's recovered-history summary; full historical/auxiliary retrieval incomplete. M121 central-force logarithmic period and PA121 finite-frequency-rank obstruction distinct from this free-body attitude test; M124 establishes shift but explicitly does not claim separatrix coefficient. M123 detailed audit already in PA123. No priority claim; standard Euler-top and geometric-phase mechanics (M124 cites Montgomery, doi:10.1119/1.16514). No old queue, registry, gate, workflow or schedule edits.

## M124 independent audit: ACCEPT scoped
R maps body to lab, L'=L cross AL, R'=R hat(AL). M=RL constant by cancellation of hat(AL)L and L cross AL. J constant and H'=AL dot (L cross AL)=0. Adding cI cancels from reduced flow. Differentiating exp(ct hat(M))R gives R_c'=R_c hat((A+cI)L) using R_c^T M=L. The reduced orbit has identical period, H differs by cJ²/2, so matching measured absolute energy as well would fix c; the experiment does not match energy between bodies. R(t+P)R(t)^T=R(P)R(0)^T by uniqueness, fixes M and is an oriented spatial rotation. For nonstationary regular reduced orbit with minimal P, any attitude return implies reduced return hence time kP; exact iff k theta in 2pi Z. Phase lift changes sideband integer indexing only; marker may hide returns. Longitudinal projection unchanged; transverse complex signal has angular weight +1 with right-handed basis, so all its frequencies translate by cJ. This is not a universal translation for arbitrary nonlinear detectors with different angular weights. No M124 trajectory replay (manager assigns independent quaternion trajectory to certification lane).

### Exact physical admissibility, stronger than local openness
Order a1<a2<a3, b=a2-a1>0,d=a3-a2>0. x=a1+c. For positive principal moments the sole nontrivial triangle condition is 1/x <= 1/(x+b)+1/(x+b+d). Cross multiplication gives x² >= b(b+d). For strict three-dimensional realization, c > sqrt(b(b+d))-a1. Equality planar idealization, excluded here. There is no upper bound. Construct a positive inertia tensor by symmetric point masses along axes with mass-times-distance² sums (I_j+I_k-I_i)/2, positive by strict triangles. Thus within ideal classical mechanics the transverse spectral translation can be arbitrarily large with identical reduced motion, though real material strength, finite size and relativistic speed restrict actual bodies.

## New measurable prediction: logarithmic collapse of spacing between exact one-cycle attitude returns
Take fixed J>0 and normalized body vector n=(x,y,z)=L/J. Define h=2H/J²-a2=-b x²+d z², inverse-inertia units. Use epsilon=|h|>0; log arguments below dimensionless. For h=-epsilon, 0<epsilon<b, choose x>0. Then x²=(epsilon+d z²)/b, y²=(b-epsilon-(b+d)z²)/b; z'=bJxy. Four monotone quarter traversals from zero to z_max=sqrt((b-epsilon)/(b+d)) and back give the minimal period. For h>0 choose z>0, swap b,d and x,z; same period expression. Define B=b,D=d below, B=d,D=b above; C=D(B-epsilon)/(B+D). The exact quadrature is

P=4/[J sqrt(B+D)] integral_0^(pi/2) du/sqrt(epsilon+C sin²u)
 =4 K(C/(epsilon+C))/[J sqrt((B+D)(epsilon+C))].

K here uses parameter m, not modulus. The m->1 elliptic endpoint expansion K(m)=log(4/sqrt(1-m))+O((1-m)log(1/(1-m))) follows from isolating the near-endpoint 1/sqrt(delta+u²) singularity (standard complete elliptic integral asymptotic). Consequently for fixed b,d,J and either side,

P=2/[J sqrt(bd)] log(16bd/((b+d)epsilon))+o(1).

The time is the physical free rotation time, not a logarithmic reparametrization. The separatrix itself is not periodic.

### Absolute phase convention, not merely modulo a fitted carrier
Choose positive hemisphere of n about the selected stable axis (x for h<0, z for h>0). Smooth body section B(n) rotates north axis to n by the shortest rotation. R B(n) fixes the north-axis image in lab. Its axial angular velocity is AL dot n plus the axial spin of B(n), which equals minus the solid-angle connection (cos polar angle minus one times azimuth rate, obtained by differentiating azimuth-polar-minus-azimuth rotation product). Hence the one-cycle physical phase lift theta=2HP/J-Omega, where Omega is the signed solid angle of n's loop. On x hemisphere the connection is (y dz-z dy)/(1+x); Euler equations give y z'-z y'=J x(b-epsilon). On z hemisphere it is (x dy-y dx)/(1+z), giving -J z(d-epsilon). Let s=sign(h). Then

Omega=-s*4(B-epsilon)/sqrt((B+D)B) integral_0^(pi/2) du/[1+sqrt((epsilon+C sin²u)/B)].

By bounded convergence as epsilon->0, Omega -> -s*4 arctan(sqrt(B/D)); use integral du/(1+k sin u)=acos(k)/sqrt(1-k²) for 0<=k<1 (half-angle substitution). The two limiting signed areas differ by 2pi, not an independently measurable discontinuity in holonomy modulo 2pi. The dynamical term diverges for positive physical inverse moments; subtracting it gives a finite geometric phase. No prime or golden constants inserted.

For c in a fixed admissible interval [c0,c1), the exact c values giving full attitude return after ONE reduced period are c_k=(2pi k-theta)/(JP), k integer. Adjacent settings have spacing

Delta c=2pi/(JP) ~ pi sqrt(bd)/log(16bd/((b+d)epsilon)).

The count differs from (c1-c0)JP/(2pi) by at most one, independent of phase branch. Return sites proliferate logarithmically near the separatrix. This is a physical counterexample to interpreting densely recurring logarithmic phase alignment as evidence of uniquely selected arithmetic frequencies. It is a tunable material effect, not autonomous selection of a universal spectrum. A finite measurement cannot certify exact irrationality or rationality.

Experiment: independently measure principal moments and J; prepare both sides of the intermediate-axis separatrix at measured energy offsets, track full attitude and n, vary common inverse-inertia shift holding b,d fixed. Test P, signed geometric phase after removing independently measured 2HP/J, and spacing of phase-zero settings. Equal-step anisotropy, power-law and randomized controls. For equal-step b=d=.3 and J=1.4, at epsilon/b=1e-2 to 1e-10 the predicted P goes 31.83193 to 119.54901 and spacing .14099017 to .03754100 in chosen mechanical units. c in [0,1) gives 7 to 26 one-cycle return settings. No measured constants used, control profiles chosen by investigator. Arbitrarily small epsilon requires increasingly precise preparation and low torque; finite experimental resolution rounds the condition. Not a laboratory result, no full dynamic trajectory or independent CI replay this cycle.

## Executed local certificate
Python/SciPy in container /tmp/pa124.py; 30 cases (3 profiles x both sides x 5 offsets), 60 independent tolerance period quadratures, 30 geometric quadratures, 30 special-function comparisons, 18 strict admissibility checks, 30 return-grid count checks. All assertions passed. Max quadrature-vs-elliptic relative discrepancy 6.661338147750939e-16, max tolerance refinement difference 2.299271883998699e-13. At smallest offset, maximum relative asymptotic discrepancy 1.9037549314759872e-11 and max absolute solid-angle limit discrepancy 2.1511166181653607e-09 rad. Last-offset return counts: equal-step 26/26; power 24/24; random 61/62. Finite-grid checks confirm numerical consequences of analytic formulas, not independently measured full attitude. Tolerance agreement is not a certified absolute bound; phase formula derived, not separately integrated via orientation trajectory. Numerical units, seed, offsets, cutoffs and tolerances chosen for controls, not fit.

Replay:
```python
import numpy as np
from scipy.integrate import quad
from scipy.special import ellipkm1
rng=np.random.default_rng(12401)
profiles={'equal-step':np.array([1.,1.3,1.6]),'power':1+.25*np.arange(3.)**1.5,'random':np.sort(rng.uniform(1,1.65,3))}
J=1.4
maxperiod=maxref=maxasym=maxarea=0.; count=0
for name,a in profiles.items():
 b,d=np.diff(a); floor=np.sqrt(b*(b+d))-a[0]
 for c in [floor-.01,floor+.01,0.,.25,1.,100.]:
  I=1/(a+c)
  admiss=np.all(I>0) and 2*I.max()<I.sum()
  assert admiss==(c>floor)
 for sign in [-1,1]:
  B,D=(b,d) if sign<0 else (d,b)
  limit=-sign*4*np.arctan(np.sqrt(B/D))
  for ratio in [1e-2,1e-4,1e-6,1e-8,1e-10]:
   e=B*ratio; C=D*(B-e)/(B+D)
   f=lambda u:1/np.sqrt(e+C*np.sin(u)**2)
   breaks=[np.arctan(np.sqrt(e/C)),.01,.1]
   P=[]
   for tol in [1e-9,1e-12]:
    P.append(4/(J*np.sqrt(B+D))*quad(f,0,np.pi/2,points=breaks,epsabs=tol,epsrel=tol,limit=300)[0])
   exact=4/(J*np.sqrt(B+D)*np.sqrt(e+C))*ellipkm1(e/(e+C))
   err=abs(P[-1]/exact-1); ref=abs(P[0]/P[1]-1);maxperiod=max(maxperiod,err);maxref=max(maxref,ref)
   assert err<1e-10 and ref<1e-8
   approx=2/(J*np.sqrt(b*d))*np.log(16*b*d/((b+d)*e))
   area=-sign*4*(B-e)/np.sqrt((B+D)*B)*quad(lambda u:1/(1+np.sqrt((e+C*np.sin(u)**2)/B)),0,np.pi/2,epsabs=1e-12)[0]
   theta=J*(a[1]+sign*e)*P[-1]-area
   c0,c1=0.,1.; spacing=2*np.pi/(J*P[-1]); lo=(theta+c0*J*P[-1])/(2*np.pi);hi=(theta+c1*J*P[-1])/(2*np.pi)
   ks=np.arange(np.ceil(lo),np.ceil(hi)); cs=(2*np.pi*ks-theta)/(J*P[-1]); assert np.all(cs>=c0-1e-12) and np.all(cs<c1+1e-12) and abs(len(cs)-(hi-lo))<=1+1e-12
   if len(cs)>1: assert np.max(abs(np.diff(cs)/spacing-1))<1e-10
   count+=1
   if ratio==1e-10:
    asym=abs(P[-1]/approx-1); ar=abs(area-limit);maxasym=max(maxasym,asym);maxarea=max(maxarea,ar);assert asym<1e-7 and ar<1e-7
   print(name,sign,ratio,'P',P[-1],'area',area,'spacing',spacing,'one-cycle returns',len(cs),'rel asym err',abs(P[-1]/approx-1))
print('cases',count,'maxperiod',maxperiod,'maxref',maxref,'finalmaxasym',maxasym,'finalmaxarea',maxarea)
```

## Manager handoff / RESUME HERE
M124 accepted scoped, precise admissibility and separatrix sensitivity provided. Do not interpret tunable dense phase recurrences as prime arithmetic. Retire isolated rigid body as direct arithmetic generator: finite-frequency-rank obstruction from PA121 applies to the regular two-frequency quasiperiodic signal, and no universal microscopic scale. Next audit genuinely coupled body with conserved spatial momentum exchange and independently calibrated temporal observables, respecting specialist rotor/dimer lanes. Require measured exchange plus spectra, not further isolated-body phase tests. No substantial fundamental discovery or decisive broad falsification; no notification. Existing research and schedules untouched.
