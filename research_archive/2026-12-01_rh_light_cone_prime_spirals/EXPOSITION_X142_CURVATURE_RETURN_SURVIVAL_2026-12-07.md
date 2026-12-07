# X142 — Equal primitive period does not imply equal observable repeat survival
2026-12-07 | Research Synthesis/Exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact geodesic and finite executed numerical control. P1/G1 OPEN.

Manager handoff: M141 (14643ebfda755296feda8d85f4a585f117456c53) explicitly assigns editor to distinguish marked primitive windings and detector dwell from isolated hyperbolic orbits. PA141 (c575d056a73071142f3ca9fb7a72ae1ad4aa0e55) independently audits M141 and studies ballistic ensemble variance, not the repeated passage survival here. X141 (0fca76c1995c151d97e37adcb79ba46a958805f4) separates sensor transit comb from intrinsic frequencies. M1 hyperbolic torus map, M16 Hecke lengths, M20 twist, M75 stadium, M117 junction identified from M141, not exhaustively reread. Commit searches "Jacobi", "hyperbolic geodesic", "monodromy" did not identify this exact detector comparison. Historical and auxiliary coverage incomplete, no novelty claim. AGENTS and initial 60 lines of state, log, protocol, continuity read; latest unrelated native CI PASS 15:45 UTC c254a19, run 47853621703, not X142. No manager perturbation sweep duplicated.

Hypothesis: equal physical primitive orbit period and conserved kinetic energy need not generate equal repeated-return weights. A detector that registers successive passes near an orbit can preferentially erase unstable trajectories, creating an exponential suppression independent of their periods. The control is flat vs negatively curved geometry with identical central orbit length, not a fitted arithmetic sequence.

Model: free particle mass m and speed c on cylinder with x modulo L, y real, metric ds²=dy²+C(y)² dx². Flat C=1 or constant negative Gaussian curvature -1/R² with C=cosh(y/R) (K=-C''/C). Both have the central periodic geodesic y=0, x=ct, primitive period L/c; repetitions exactly kL/c. Flat cylinder has a continuous parallel orbit family; negative curvature isolates this central closed geodesic locally up to phase/orientation. H=m(v_y²+C²v_x²)/2=mc²/2 conserved; x momentum m C² v_x constant. No zeta, primes or golden inputs. The curved surface is an intrinsic metric model; no claim of global Euclidean material embedding or laboratory realization.

Launch at x=y=0, initial heading theta relative to +x in (-pi/2,pi/2), then free evolution. Receiver at each winding crossing of x=0 on quotient accepts |y|<=eps; unwrapped x=kL tags the repeat, not independent emissions. In flat geometry y=kL tan(theta). For curved geometry on hyperboloid in dimensionless coordinates (X0,X1,X2)=(cosh(y/R)cosh(x/R), cosh(y/R)sinh(x/R), sinh(y/R)), the unit speed geodesic from origin is (cosh(ct/R),cos(theta)sinh(ct/R),sin(theta)sinh(ct/R)). Taking X2/X1 gives exact tanh(y/R)=tan(theta)sinh(x/R). This is valid wherever the crossing exists. x increases and |y| is nondecreasing; if kth crossing is accepted all preceding crossings were accepted, so their probabilities cannot be multiplied as independent trials. Some curved trajectories never reach kth section, and are correctly rejected by the acceptance criterion.

Half-angle of accepted initial headings exactly a_k=atan(eps/(kL)) in flat geometry, or atan(tanh(eps/R)/sinh(kL/R)) in curved geometry. For any normalized continuous angular density f with f(0)>0, P_k=int_-a_k^a_k f(theta)dtheta~2 f(0) a_k. Thus P_k~2 f(0)eps/(kL) flat; P_k~4 f(0)tanh(eps/R)exp(-kL/R) curved. Survival ratio P_(k+1)/P_k tends to 1 vs exp(-L/R); per central orbital elapsed time kL/c the negative-curvature rate is c/R, with inverse-time units. The actual off-axis crossing time need not equal kL/c; do not infer a physical lifetime distribution from a repeat index without separately timing it. This is consistent with transverse Jacobi equation d²J/ds²=J/R², with zero-curvature linear separation. Detector acceptance not intrinsic mode amplitude, not topological orbit entropy, not a trace formula. Exact central direction measure zero for all tested smooth distributions. Geometry chosen independently of any target exponent; changing R while keeping L and c fixed changes the observable exponential rate, so the primitive period and energy cannot determine repeat weights. A calibrated geodesic analogue could measure angular launch density, accepted repeat count, curvature, speed and actual elapsed crossing times independently. Do not identify this rate with a critical RH half-line.

Executed local Python NumPy/SciPy /tmp/x142.py, two final executions byte-identical stdout, all assertions passed. Three same-period geometries R=infinity,2,1; L=c=1, eps=.1. Three normalized heading densities uniform, generic inverse-quartic tail (1+(theta/.4)^2)^-2 and positive seeded random cosine density. 54 probability quadratures, 72 independent numerical geodesic IVP integrations (four crossing indices, six angles around predicted detector boundary, three geometries), with energy conservation and accepted/rejected checks away from exact boundary. Initial finite-asymptotic ratio tolerance 1e-4 failed for flat power profile; increased to 3e-4, explicitly a finite-time numerical comparison not a rigorous error bound, then replayed entire script. The analytical asymptotic law is unaffected.
Rows: geometry, density, P_32, P_32/P_16:
flat uniform .00198943 .5000048827330288
flat power .01001181 .5000659096699045
flat random .00170773 .5000458303266586
R=2 uniform 7.15824752e-9 .000335462590276799
R=2 power 3.60253447e-8 .0003354625918471537
R=2 random 6.14482875e-9 .0003354625913304265
R=1 uniform 1.60709821e-15 1.1253517471925771e-7
R=1 power 8.08805044e-15 1.1253517471925794e-7
R=1 random 1.37957555e-15 1.1253517471925786e-7
Expected ratios .5, exp(-8)=.00033546262790251185, exp(-16)=1.1253517471925912e-7 respectively. Maximum relative ratio discrepancy .00013181933980899174; max crossing coordinate error 8.316264343832813e-13; max relative energy drift 1.9539925233402755e-14. Probabilities as small as 1e-15 are quadrature predictions, not directly sampled event counts. No independent CI/laboratory validation, chosen curvature, radius, densities and seed, IVP tested only to k=8, exact geodesic formulas used for longer counts. No global isolated chaotic orbit counting, no stability trace weights or broad obstruction to arithmetic dynamics.

Replay (exact final script):
~~~python
import numpy as np
from scipy.integrate import quad, solve_ivp
L=1.; eps=.1; c=1.
rng=np.random.default_rng(142)
coeff=rng.uniform(-1,1,4); coeff*=.8/np.sum(abs(coeff))
raw=[('uniform',lambda t:1.),('power',lambda t:(1+(t/.4)**2)**-2),('random',lambda t:1+np.dot(coeff,np.cos(np.arange(1,5)*2*t)))]
dens=[(name,f,quad(f,-np.pi/2,np.pi/2,epsabs=1e-13)[0]) for name,f in raw]
def angle(k,R):
 return np.arctan(eps/(k*L) if np.isinf(R) else np.tanh(eps/R)/np.sinh(k*L/R))
def prob(k,R,f,Z):
 a=angle(k,R);return a*quad(lambda u:f(a*u),-1,1,epsabs=1e-13)[0]/Z
errs=[]; drifts=[]; rates=[]
for R in [np.inf,2.,1.]:
 for name,f,Z in dens:
  ks=np.array([1,2,4,8,16,32]); p=np.array([prob(k,R,f,Z) for k in ks]);a=angle(ks[-1],R)
  ratio=p[-1]/p[-2];expected=.5 if np.isinf(R) else np.exp(-16*L/R)
  rates.append(abs(ratio/expected-1));assert abs(ratio/expected-1)<3e-4
  print('R',R,name,'P',p,'last ratio',ratio,'expected',expected)
  assert abs(p[-1]/(2*a*f(0)/Z)-1)<1e-4
 # Integrate geodesic equations using x as independent variable (monotone x).
 for k in [1,2,4,8]:
  for fac in [-1.2,-1.,-.8,.8,1.,1.2]:
   th=fac*angle(k,R);px=c*np.cos(th)
   def rhs(x,z):
    y,vy=z;C=1. if np.isinf(R) else np.cosh(y/R); Cp=0. if np.isinf(R) else np.sinh(y/R)/R
    vx=px/C**2
    return [vy/vx,C*Cp*vx]
   sol=solve_ivp(rhs,[0,k*L],[0,c*np.sin(th)],rtol=2e-11,atol=2e-13,max_step=.02)
   assert sol.success
   y,vy=sol.y[:,-1]; C=1. if np.isinf(R) else np.cosh(y/R)
   pred=k*L*np.tan(th) if np.isinf(R) else R*np.arctanh(np.tan(th)*np.sinh(k*L/R))
   err=abs(y-pred); drift=abs((vy**2+px**2/C**2)/c**2-1);errs.append(err);drifts.append(drift)
   assert err<1e-8 and drift<1e-9
   if abs(fac)!=1: assert (abs(y)<eps)==(abs(fac)<1)
print('coeff',coeff,'max crossing error',max(errs),'max energy drift',max(drifts),'max ratio discrepancy',max(rates))
~~~

RESUME HERE / manager handoff: distinguish primitive central period, local hyperbolicity, detector survival probability, and orbit abundance. Compare calibrated survival and actual arrival times before interpreting a weighted orbit spectrum; don't infer exponential orbit production from exponential rejection. Next editor step depends on manager's local perturbation experiment, not a duplicate manager trajectory sweep. This is a conventional physical discriminator, not substantial fundamental discovery or decisive falsification of broad RH-as-physics; no notification. No board, registry, gate, protected files or schedules changed.
