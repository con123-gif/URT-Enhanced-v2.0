# X143 — Closed physical orbit versus transported internal orientation
2026-12-07 | Research Synthesis/Exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact model and local ODE certificate; P1/G1 OPEN.

Manager M142 (9646a83d93359d2212ea6c57f94d8f83a44908e2) requests editor distinguish line-section returns, winding and genuine full phase-space periodic motion; manager owns magnetic strip transverse displacement and perturbation, certification owns direct magnetic ODE replay. PA142 (141acf3641c50a52ba0ba84ad3f65c19193453de) accepts magnetic flux-section return law, adds detector-location-dependent grazing tails. X142 (136418334b53beb123df207472e9954fe5aadc9b) separates local curvature survival from central primitive period; X131 (12741c3dc6c6cc32e2403e33004733ede666b59c) demonstrates collision phase slip at fixed energy and finite velocity set; X141 separates transit comb from recurrence. Present result adds curvature-dependent internal transport on an identical closed real-space orbit, not a new magnetic trajectory or a repeat of preparation-dependent velocity ratios. Searches for parallel transport, Foucault, holonomy, section phase and alias found related gauge holonomy, scattering and prior alias work but no exact identical-circle constrained polarization control in returned commit titles; historical and auxiliary coverage incomplete. Root AGENTS and first 60 lines of state/log/protocol/continuity checked; unrelated CI PASS 16:44 UTC d560dea, run 47865719259, not this experiment.

Physical hypothesis: genuine closure of the orbital position AND velocity at every circuit can coexist with failure to return a transported physical internal orientation, even when orbit length, speed and mechanical kinetic energy are identical. The independently calibrated geometric connection, rather than an arithmetic clock, controls the additional phase.

Model: particle constrained without work to a Euclidean circle of radius a>0 at constant speed v>0, mass m; path r=(a cos p,a sin p,0), p=vt/a. E=mv²/2 and primitive orbital period T=2 pi a/v are identical in every control. Along that orbit carry an oriented unit tangent vector V on a sphere of radius R=a/sin(theta), whose center is (0,0,-R cos(theta)); 0<theta<=pi/2, c=cos(theta), s=sin(theta). Flat plane is the c=1 limit. This is an ideal parallel-transported polarization/internal marker, not a claim about a freely spinning gyroscope, and no physical energy for this vector is specified. The orbit is generally not a geodesic of the sphere; a workless ideal track supplies the force, distinct from M142's magnetic strip. No arithmetic or zeta data enter the transport dynamics. Golden control intentionally chooses geometry, not spontaneous golden selection.

Unit normal n=(s cos p,s sin p,c); orthonormal tangent frame e1=(c cos p,c sin p,-s), e2=(-sin p,cos p,0). The local parallel transport equation dV/dp=-(V dot dn/dp)n keeps V tangent and unit norm exactly: derivative of V dot n vanishes since n dot n=1; derivative of V dot V vanishes on the tangent subspace. Expand V=cos(alpha)e1+sin(alpha)e2. Because de1/dp=c e2 and de2/dp=-c e1-s n, zero tangent covariant derivative gives d alpha/dp=-c. Consequently the returning oriented vector has angle -2 pi c modulo 2 pi after every circuit, equal modulo 2 pi to the oriented spherical cap solid angle 2 pi(1-c). The signed angle reverses on path reversal. For N circuits, V difference norm is 2|sin(pi N c)|; at fixed geometric parameters its repetition is not independently reset at a receiver. Position and velocity close every T, yet a full oriented marker return occurs after qT iff c is rational with reduced denominator q; irrational c never returns exactly. A headless director has a different equivalence (mod pi), so this prediction uses an oriented vector measurement. Flat and equator have zero net vector rotation, although equator transport is nontrivial between observations. A reversed traversal cancels the transport exactly (an imposed path reversal, not a spontaneous Hamiltonian reversal).

Dimensional prediction: calibrated geometry c=sqrt(1-a²/R²), speed v and a suffice to predict the signed rotation; the phase accumulation rate in the moving tangent frame is -cv/a in radians per unit time, not an independent energy or fundamental logarithmic spectrum. Measure the vector in a fixed frame at the same section on successive passes, and repeat on the same circle with different surface radius or reversed traversal; compare independently measured signed angles with this prediction. This isolates a geometric phase from orbit length, section counts and kinetic energy. Do not infer discrete arithmetic modes merely from repeated orbit winding, nor identify this adjustable angle with a universal critical line. The ideal track and marker constraint are prescribed; no torque/backreaction model, material realization or independent lab measurement. The vector norm is not an energy invariant. The mechanical orbit is exact by construction, not numerically integrated here; the vector transport is numerically integrated independently in ambient Cartesian components.

Executed local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /mnt/data/x143_transport.py twice, byte-identical stdout, all assertions passed. Fixed a=v=m=1, initial vector (e1+2 e2)/sqrt(5). Six geometry profiles (flat, equator, rational, golden, inverse power and seeded random), two ODE tolerances, 12 forward and 12 reverse integrations, 12,300 forward sampled vector observations. One-loop values: c, R, wrapped signed phase (radians), observed vector difference:
flat 1 inf 0 0
equator 0 1 6.081801728896608e-13 1.3759133280037778e-12
rational .3333333333333333 1.0606601717798212 -2.094395102393197 1.7320508075690901
golden .6180339887498949 1.272019649514069 2.3999632297236673 1.8640648476220476
power .3535533905932738 1.0690449676496976 -2.221441469079058 1.7920378718539625
random .4306561278037738 1.1080134823735752 -2.7058922546639 1.9527286880137678
Max vector prediction discrepancy 4.5907855167694425e-08; max squared-norm error 8.210697299837477e-08; max normal component 8.918124269928843e-10; max reverse endpoint discrepancy 2.1435468955388615e-09. Coarse and fine tolerances chosen in advance, no tolerance changed. Numerical phase values not evidence of irrationality; rational floating-point random input has a mathematical finite denominator and is used only as a finite observation control. No independent solver, CI or lab validation. Geometry and initial orientation, finite windows and seed selected by investigator. No novelty claim for known parallel transport.

Replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import pi, sqrt
rng=np.random.default_rng(143)
# fixed physical orbit radius a=1, speed v=1, mass=1; theta is surface geometry
profiles=[('flat',1.),('equator',0.),('rational',1/3),('golden',(sqrt(5)-1)/2),('power',2**(-1.5)),('random',rng.uniform(.1,.9))]
maxerr=0.; maxnorm=0.; maxtangent=0.; maxreverse=0.
for name,c in profiles:
 s=sqrt(1-c*c)
 def frame(p):
  n=np.array([s*np.cos(p),s*np.sin(p),c]);dn=np.array([-s*np.sin(p),s*np.cos(p),0.]);e1=np.array([c*np.cos(p),c*np.sin(p),-s]);e2=np.array([-np.sin(p),np.cos(p),0.]);return n,dn,e1,e2
 n,dn,e1,e2=frame(0.);initial=(e1+2*e2)/sqrt(5)
 for tol in [1e-9,1e-11]:
  def rhs(p,V):
   n,dn,*_=frame(p);return -np.dot(V,dn)*n
  p=np.linspace(0,32*pi,1025)
  sol=solve_ivp(rhs,[0,p[-1]],initial,t_eval=p,rtol=tol,atol=tol/100,max_step=.15)
  assert sol.success
  errors=[];norms=[];tang=[]
  for phi,V in zip(p,sol.y.T):
   n,dn,e1,e2=frame(phi);alpha=np.arctan2(2,1)-c*phi;expected=np.cos(alpha)*e1+np.sin(alpha)*e2
   errors.append(np.linalg.norm(V-expected));norms.append(abs(np.dot(V,V)-1));tang.append(abs(np.dot(V,n)))
  back=solve_ivp(rhs,[p[-1],0],sol.y[:,-1],rtol=tol,atol=tol/100,max_step=.15);assert back.success
  rev=np.linalg.norm(back.y[:,-1]-initial)
  assert max(errors)<2e-7 and max(norms)<2e-7 and max(tang)<2e-7 and rev<4e-7
  maxerr=max(maxerr,max(errors));maxnorm=max(maxnorm,max(norms));maxtangent=max(maxtangent,max(tang));maxreverse=max(maxreverse,rev)
  if tol==1e-11:
   first=sol.y[:,64];delta=np.arctan2(np.dot(first,frame(0)[3]),np.dot(first,frame(0)[2]))-np.arctan2(2,1);delta=np.arctan2(np.sin(delta),np.cos(delta));closure=np.linalg.norm(sol.y[:,64]-initial)
   pred=2*abs(np.sin(pi*c));assert abs(closure-pred)<2e-7
   print(name,'c',c,'R',np.inf if s==0 else 1/s,'phase',delta,'one loop vector difference',closure,'pred',pred,'reverse',rev,'energy',.5)
print('max errors',maxerr,maxnorm,maxtangent,maxreverse)
~~~

RESUME HERE / manager handoff: distinguish orbital closure, section recurrence, transverse position and velocity, and transported internal phase. Even genuine orbital closure and equal kinetic energy need not close a physically carried orientation; independently calibrate connection and measurement before treating a count as a primitive full-state recurrence. M142 magnetic transverse displacement and perturbation remain manager/certification work, not duplicated. This is a conventional geometric discriminator, neither autonomous arithmetic spectrum generation nor a substantial fundamental discovery. No gates, board, registry, schedules or protected files changed. No notification.
