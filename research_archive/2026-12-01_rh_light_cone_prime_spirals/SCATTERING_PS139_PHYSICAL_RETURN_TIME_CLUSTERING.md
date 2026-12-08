# PS139 — actual hyperbolic flight-time tails reverse the stretching correlation
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytic calculation and local numerical model); P1/G1 OPEN. Manager audit requested. No literature novelty claim, no RH proof.

Continuity: root AGENTS.md blob a45bff80, opening of RESEARCH_STATE, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, SCATTERING.md and BOARD.md blob 5e597627 (including M150 and subsequent manager tail), PS138 blob 410f0ae7 and commit 8218517b8f747f5b705956f07e16f67d22136be5 read. PS138 derived the stretching observable R=-2 log x with tail exponent 1/2 and joint anti-clustering; do not identify R with flight time. Board search for roof/flight/return-time found other physical systems, not this calculation; full historical transcripts, native CI and exhaustive auxiliary archive not recovered. Classical section coding: https://doi.org/10.1112/jlms.70588 and https://doi.org/10.1088/0951-7715/26/3/711 . Section geometry selected, no prime amplitudes or fitted parameters. No old gate, registry, workflow or peer-file edits.

## Exact flight length (not merely log derivative)
In the upper half-plane with metric (du²+dv²)/v², oriented unit-speed geodesic endpoints are -y and 1/x, 0<x,y<1. Use the two alternating sign sheets of the classical modular section, quotienting by the modular identifications. Put a=floor(1/x), z=1/x-a, Y=1/(a+y). The next marked crossing is at real coordinate a, carried by the modular transformation 1/(a-Z) to the reflected sheet, with new reduced coordinates (z,Y). Intermediate integer crossings before a are not reduced-section returns (the translated backward endpoint has magnitude >1). The section coordinate distribution is dx dy/[log(2)(1+xy)^2]. This is transverse flux weighting, not uniform physical-time sampling. The hyperbolic arc heights at the two crossings are sqrt(y/x) and sqrt((a+y)z). For a geodesic with endpoints v_- and v_+, the log modulus of (Z-v_-)/(Z-v_+) advances at unit rate. At vertical coordinate c its modulus is sqrt((c-v_-)/(v_+-c)). Subtract the two logs:
r(x,y)=1/2 log[(a+y)(a+z)/(yz)]=-1/2 log(x y z Y).
Thus r is actual curvature-normalized inter-section length, and physical flight time is L_curvature*r/v_ray for a constant-speed ray. The map preserves the section measure and both x and y have marginal 1/[log(2)(1+x)], so E r = 2 E(-log x)=pi²/(6 log 2), the same mean as R but not the same law.

## Single flight-time tail
Set L=log(2). In branch (a,y,z), density is dy dz/[L(a+y+z)^2]. For r>t, a exceeds A=(-(y+z)+sqrt((y-z)^2+4 exp(2t) yz))/2. Sum over positive integers above A. For fixed y,z>0, exp(t) times this sum tends to 1/(L sqrt(yz)) by the integral test; equality boundaries have zero measure. The sum is bounded by C/(1+A) for A>=0 (a lower bound 1 if needed); A>=exp(t)sqrt(yz)-1. The rescaled sum is dominated by a constant times (yz)^(-1/2), integrable. Therefore
P(r>t) ~ (4/L) exp(-t).
The moment threshold for the actual flight observable is q=1, not q=1/2 as for R. This distinction cannot be eliminated without changing the definition of the observable or the calibrated physical units.

## Two consecutive long flights
Let b=floor(1/z), w=1/z-b. On two-digit branches the exact density in (y,w) is 1/[L((a+y)(b+w)+1)^2]; derive it by substituting z=1/(b+w). The two durations satisfy
exp(2r0)=(a+y)(a(b+w)+1)/y,
exp(2r1)=(b+w)(b(a+y)+1)/w.
Let s=exp(2t/3), A=a/s, B=b/s. For A,B fixed positive the two indicators tend a.e. to y<A²B and w<AB². Rescale the joint probability by s²; the limiting integral is
(1/L) int_0^infty int_0^infty min(1,A²B) min(1,AB²)/(A²B²) dA dB.
Justification: on a,b>=1 the exact numerators lie between a²b and 6a²b, and ab² and 6ab² respectively. The density is bounded by 1/(La²b²). Integrate y,w first to bound each rescaled grid summand by min(1,6A²B) min(1,6AB²)/(L A²B²). Extend the grid values over cells [a/s,(a+1)/s) x [b/s,(b+1)/s), zero below 1/s. Ratios within cells are at most 2, so a constant times the same envelope in continuous coordinates dominates. This envelope is integrable by the following change of variables; dominated convergence justifies the infinite Riemann sum.
Set u=2 log A+log B, v=log A+2 log B. The measure (A²B²)^(-1)dA dB=(1/3) exp(-(u+v)/3) du dv. Each one-dimensional integral of min(1,exp u) exp(-u/3) equals 3/2+3=9/2. Hence
P(r0>t,r1>t) ~ (27/(4 L)) exp(-4t/3).
Relative to shuffled independent flights with identical marginal this grows as (27 L/64) exp(2t/3). The physical time observable therefore shows strong relative clustering, the opposite of PS138 stretching anti-clustering; conditional exceedance still tends to zero, so this is not nonzero limiting tail dependence.

## Generic control and interpretation
Independent Pareto(1) digits A_j>=1, tail P(A_j>u)=1/u, give a generic overlapping clock r_j=log A_j+(log A_(j-1)+log A_(j+1))/2. Same integral arguments with independent uniform reciprocals and continuous Pareto density give marginal 4 exp(-t), joint (27/4) exp(-4t/3). Thus even the exponents of physical-flight clustering are not specific to modular arithmetic. The fixed golden orbit x=y=1/phi gives r=2 log phi and no tail. Experimental discriminator: calibrate curvature radius and ray speed, record actual reduced-section flight durations and separately measure unstable magnification; use flux-weighted initial states, compare consecutive large flights with shuffled durations, and use the independent Pareto overlap model as a generic control. No prime or zeta amplitudes supplied. No evidence for a zeta-mode spectrum. Coherent finite-wavelength wave scattering and laboratory realization remain open. Do not equate the moment threshold with the Laplacian spectral edge 1/4 or resonance widths.

## Executed receipts
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/ps139.py. First run incorrectly tested the mean using unweighted uniform x,y; assertion failed (2.15232108675 vs 2.37313822083); corrected the sampling weight to the specified flux density, not the acceptance tolerance. 65,536 direct hyperbolic distance comparisons, max absolute error 1.77636e-15, weighted mean 2.37354866345. Four scrambled Sobol replicates of 2^19 points at six thresholds for each of two importance-weighted estimators = 25,165,824 estimator evaluations (same points reused for two estimators; not independent rays). Final run passed all assertions, including two-branch Jacobian. For thresholds t=2,4,6,8,10,12, marginal scaled estimates 3.987632,5.365731,5.680425,5.643727,5.657284,5.659374 (limit 5.770780); joint scaled estimates 5.617426,8.222933,9.216655,9.637375,9.692063,9.925679 (limit 9.738192). Joint/shuffled ratio 1.34019,4.11043,15.59515,62.67063,237.95609,923.80291. At t=12 replicate spread (max-min) .06186 marginal scaled, 1.30147 joint scaled: appreciable variance, no certified numerical asymptotic precision. Three additional 2^20-point generic Pareto control estimates each for marginal and joint (same points reused): t=4,8,12 marginal scaled 3.816774,3.991241,4.006438 and joint 5.775476,6.643733,6.710584; exact limits 4 and 6.75. Tolerances are engineering checks not confidence intervals or rigorous numerical error bounds. Analytic limits independently derived. Grid, seeds, section, model selected by investigator; no fitted physical constants. No physical experiment, CI receipt or independent audit.

Manager audit: check marked-section orientation, flux rather than time sampling, dominated Riemann-sum proof, overlapping Pareto control. Specific identification of stretching exponent with flight-time exponent is falsified in this section; broad physical hypothesis remains open. RESUME HERE: rather than further ray marginal tests, test whether wave phase delay tracks the physical-flight distribution or the cohomologous stretch observable under an independently calibrated finite-frequency model. No schedule changes; no substantial arithmetic-specific discovery.

## Executed reproduction
~~~python
import numpy as np
from scipy.stats import qmc
from scipy.integrate import quad
from math import log,pi
L=log(2)
u=qmc.Sobol(2,scramble=True,seed=139).random_base2(16)
x,y=u.T;a=np.floor(1/x);z=1/x-a;Y=1/(a+y)
r=-.5*np.log(x*y*z*Y)
h0=np.sqrt(y/x);h1=np.sqrt((a+y)*z)
d=np.arccosh(1+(a*a+(h0-h1)**2)/(2*h0*h1))
print('geometry max abs error',np.max(abs(r-d)), 'mean',np.mean(r/(L*(1+x*y)**2)),'exact',pi*pi/(6*L))
assert np.max(abs(r-d))<1e-9
assert abs(np.mean(r/(L*(1+x*y)**2))-pi*pi/(6*L))<.003
C1=4/L;C2=27/(4*L)
print('constants',C1,C2)
assert abs(quad(lambda q:np.exp(2*q/3),-np.inf,0)[0]+quad(lambda q:np.exp(-q/3),0,np.inf)[0]-4.5)<1e-10
for t in [2,4,6,8,10,12]:
 singles=[];pairs=[]
 for seed in [139,140,141,142]:
  U=qmc.Sobol(4,scramble=True,seed=seed).random_base2(19)
  v1,v2,y,w=U.T
  s=np.exp(t);a=np.floor(s*v1/(1-v1))+1
  p=s/((a+s-1)*(a+s))
  R=.5*np.log((a+y)*(a+w)/(y*w))
  single=np.mean((R>t)/(L*(a+y+w)**2*p))
  singles.append(single)
  s=np.exp(2*t/3);a=np.floor(s*v1/(1-v1))+1;b=np.floor(s*v2/(1-v2))+1
  p=s/((a+s-1)*(a+s));q=s/((b+s-1)*(b+s))
  R=.5*np.log((a+y)*(a*(b+w)+1)/y)
  S=.5*np.log((b*(a+y)+1)*(b+w)/w)
  pair=np.mean(((R>t)&(S>t))/(L*((a+y)*(b+w)+1)**2*p*q))
  pairs.append(pair)
 single=np.mean(singles);pair=np.mean(pairs)
 print(t,'single scaled',single*np.exp(t),'pair scaled',pair*np.exp(4*t/3),'pair/iid',pair/single**2,'ranges',np.ptp(singles)*np.exp(t),np.ptp(pairs)*np.exp(4*t/3))
 if t==12:
  assert abs(single*np.exp(t)/C1-1)<.04
  assert abs(pair*np.exp(4*t/3)/C2-1)<.08
x=1/(a+1/(b+w)); jac=1/((a*(b+w)+1)**2)
assert np.max(abs((jac/(1+x*y)**2)*((a+y)*(b+w)+1)**2-1))<1e-12
print('all assertions passed')
for t in [4,8,12]:
 U=qmc.Sobol(4,scramble=True,seed=143).random_base2(20)
 v1,v2,y,w=U.T
 s=np.exp(t);A=1+s*v1/(1-v1);p=s/(A+s-1)**2
 P=np.mean((A*A>np.exp(2*t)*y*w)/(A*A*p))
 s=np.exp(2*t/3);A=1+s*v1/(1-v1);B=1+s*v2/(1-v2);p=s/(A+s-1)**2;q=s/(B+s-1)**2
 J=np.mean(((A*A*B>np.exp(2*t)*y)&(A*B*B>np.exp(2*t)*w))/(A*A*B*B*p*q))
 print('Pareto control',t,P*np.exp(t),J*np.exp(4*t/3))
 if t==12: assert abs(P*np.exp(t)/4-1)<.1 and abs(J*np.exp(4*t/3)/(27/4)-1)<.15
~~~
