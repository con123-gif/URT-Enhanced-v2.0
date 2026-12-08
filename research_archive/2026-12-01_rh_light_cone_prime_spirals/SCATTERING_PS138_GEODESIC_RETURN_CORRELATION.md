# PS138 — modular return-map stretching correlations and independent-tail control
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite-return law; numerical ray-map model only. P1/G1 OPEN. Manager audit requested. No claim of literature novelty or RH.

Continuity: fetched AGENTS.md, opening of docs/RESEARCH_STATE.md (91e1c96f), research protocol (ca67d897), continuity protocol, SCATTERING.md opening, BOARD.md (dfd032f0) including M150 tail, and complete PS137 (prior commit 93c29ad671f344ba67a90182c1b00c45c0087713). BOARD search found previous Hecke trace necklaces, marked geodesic-length correlations, integer torus map periodic orbit obstruction and inverse-square ladders. Do not repeat those. Here the observable is joint successive *unstable stretching* under the actual modular geodesic return-map factor, not marked orbit trace multiplicity or a prescribed logarithmic clock. No full transcript recovery, exhaustive auxiliary archive or native CI/log review; no changes to old gates, protocols, board, or registry. Separate research lane. Source for the classical geometric coding: https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.70588 ; natural extension density also https://mathoverflow.net/questions/433366/natural-extension-of-the-gauss-map . These classical structures are not our discoveries.

## Derivation and falsifiable prediction
On the curvature-normalized modular geodesic cross-section, the classical Gauss factor is G(x)=1/x-floor(1/x) for 0<x<1. The invertible natural extension is (x,y)->(G(x),1/(a+y)), a=floor(1/x). Its invariant normalized section measure is dx dy/[log(2)(1+xy)^2]. On each branch, absolute Jacobian is 1/[x(a+y)]^2 and 1+X Y=(1+xy)/[x(a+y)], so weighted phase-space measure is conserved exactly. Its marginal is f(x)=1/[log(2)(1+x)]. Define R(x)=log|G'(x)|=-2 log x, dimensionless log stretching, not automatically a continuous physical flight time. Rays in the geodesic model conserve speed; this computation concerns the section, not propagation of coherent waves or a physical Hamiltonian reconstruction.

Single-return tail P(R>=r)=log(1+exp(-r/2))/log(2). Its exponent is exactly 1/2, and E exp(qR) diverges for q>=1/2. This comes from the inverse-square derivative and finite nonzero density at x=0. A uniform-x independent control has exactly the same threshold. A fixed golden-ratio inverse x=1/phi has constant R=2 log(phi), no broad distribution or critical moment.

Successive stretching is not independent. For integers N>=1 and 0<b<=1, event x<=1/N is exactly a>=N up to null boundaries. P(x<=1/N,G(x)<=b) is the integral from 0 to b of sum_(n>=N) f(1/(n+y))/(n+y)^2. The summand equals [1/(n+y)-1/(n+y+1)]/log(2), so the exact density after the restricted return is f_N(y)=1/[log(2)(N+y)]. Therefore
P(x<=1/N,G(x)<=b)=log(1+b/N)/log(2).
The independent control with matching marginal gives log(1+1/N) log(1+b)/log(2)^2. Conditional density for the next x tends to uniform as N increases; at b=1/N the joint/matched-independent ratio tends to log(2), not 1. For N>1 and b<1 it is strictly less than independence: the ratio of the normalized conditional density 1/[(N+y)log(1+1/N)] to the stationary density is strictly increasing in y, so its cumulative distribution is strictly lower inside the interval. Physical discriminator: compare consecutive large log magnification events with a shuffled record having identical one-return histogram.

Three-return law: after restrictions x<=1/N and Gx<=1/M, next density is sum_(m>=M) 1/[log(2)(m+z)(N(m+z)+1)]. Integrate z in [0,b] to obtain the triple probability. The summand is [1/(m+z)-1/(m+z+1/N)]/log(2), allowing digamma evaluation and independent integral-test bounds. More generally for fixed k, thresholds N_1,...,N_k all tending to infinity, the joint probability is asymptotic to 1/[log(2) product N_i]. Indeed initial density after the first restriction/return is uniformly (1+O(1/N_1))/(log(2)N_1); for an approximately constant incoming density, each restricted transfer multiplies it uniformly by (1+O(1/N_i))/N_i because sum_(n>=N_i)(n+y)^(-2)=(1+O(1/N_i))/N_i uniformly in y in [0,1], by monotone integral bounds. Integrating over the last restricted interval proves the asymptotic by induction, fixed k only. Matched independent ratio -> (log(2))^(k-1). For k=3 the limit .480453... differs from both unity and single-return probability. This is a geometry-generated memory signature, not arithmetic-prime statistics. No claim of uniformity as k grows.

## Executed receipts
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/ps138.py, exit 0 on first run. 64 pair and 64 triple calculations for N,M in {1,2,4,8,16,32,64,128}; pair direct finite summation plus exact tail max relative error 3.33067e-16; triple digamma quadrature bracketed by independent monotone integral tail bounds (floating point bounds, not interval-certified), max relative bracket width 1.29004e-6. At N=128 equal thresholds, pair and triple joint/independent ratios .69854460 and .48797185 (limits .69314718 and .48045301). At N=32 the corresponding exact ratios .71451561 and .51064695. Four independently scrambled Sobol sets each 2^20 draws, total 4,194,304 initial rays, two return iterates per sample; matching IID Gauss marginal and uniform-x independent controls, all assertions passed. At N=32 measured pair .00142216682 vs exact .00140819439 and IID .00197148323; measured triple .000040769577 vs exact .000044678345 and IID .000087976456. Only 171 triple events, so finite-sample uncertainty is substantial. At N=8 triple measured .00293851, exact .00295226, IID .00490594. The broad seven-binomial-standard-error tolerance is an engineering check, not a confidence statement for scrambled QMC. 65,536 further points gave maximum invariant weighted-Jacobian relative residual 8.88178e-16. No failed assertions. Samples are independently initialized sections (not one very long chaotic floating-point orbit), not an actual optical bench.

Experimental scope: curvature units and modular quotient chosen by investigator; no adjustable fitted constants, no prime or zeta amplitudes. In a ray-tracing or geodesic optical simulator with modular identifications, calibrate the return map and measure unstable-coordinate magnification, sample the invariant section measure, compare joint exceedance with shuffled records and uniform-x controls. A literal hardware realization, wave effects, continuous-time return roof, optical loss, finite precision sensitivity in long orbits, and independent audit are outstanding. This specific mechanism produces a logarithmic observable, 1/2 threshold, and anti-clustering, but no zeta-zero spectrum or evidence of a fundamental prime law. The same exponent in the independent control refutes its sufficiency only, not the broad hypothesis.

Manager audit: verify section-vs-flight-time distinction, telescoping restricted transfer, fixed-k asymptotic and triple-tail bounds. Next step: derive a continuous ray return-time roof from the full section geometry and compare its joint tails with R; do not call the unstable expansion coordinate physical time. Then decide if finite-frequency wave scattering sees the memory effect or washes it out. No schedule changes.

## Executed reproduction
~~~python
import numpy as np
from scipy.special import digamma
from scipy.integrate import quad
from scipy.stats import qmc
from math import log, log1p, sqrt
L=log(2)
def pair(N,b):return log1p(b/N)/L
def triple(N,M,b):
 f=lambda y:(digamma(M+y+1/N)-digamma(M+y))/L
 return quad(f,0,b,epsabs=1e-15,epsrel=1e-11)[0]
def pair_check(N,b,K):
 m=np.arange(N,K,dtype=float)
 v=np.sum(np.log1p(b/(m*(m+b+1))))/L
 return v+pair(K,b)
def triple_bounds(N,M,b,K):
 m=np.arange(M,K,dtype=float)
 s=np.sum(np.log1p(b/N/(m*(m+b+1/N))))/L
 f=lambda y:log1p(1/(N*y))/L
 lo=s+b*f(K+b); hi=s+b*f(K-1)
 return lo,hi
mx=0.; width=0.;rows=[]
for N in [1,2,4,8,16,32,64,128]:
 for M in [1,2,4,8,16,32,64,128]:
  b=1/M;p=pair(N,b);a=pair_check(N,b,10000)
  mx=max(mx,abs(a/p-1));assert abs(a/p-1)<1e-12
  assert p<=log1p(1/N)*log1p(b)/L**2+1e-14
  t=triple(N,M,b);lo,hi=triple_bounds(N,M,b,10000)
  assert lo-1e-14<=t<=hi+1e-14
  width=max(width,(hi-lo)/t)
  if N==M:rows.append((N,p/(log1p(1/N)/L)**2,t/(log1p(1/N)/L)**3))
print('pair max relative error',mx,'triple max bracket relative width',width,'diagonal ratios',rows)
thresholds=np.array([2,4,8,16,32]); totals=np.zeros((3,5)); iid=np.zeros_like(totals); uniform=np.zeros_like(totals)
for seed in [138,139,140,141]:
 u=qmc.Sobol(3,scramble=True,seed=seed).random_base2(20)
 x=np.expm1(L*u[:,0]); y=np.remainder(1/x,1); z=np.remainder(1/y,1)
 for target,arr in [(totals,np.stack([x,y,z],1)),(iid,np.expm1(L*u)),(uniform,u)]:
  for j,N in enumerate(thresholds):
   target[:,j]+=np.cumprod(arr<=1/N,axis=1).sum(0)
S=4*2**20
for j,N in enumerate(thresholds):
 P=log1p(1/N)/L; expected=np.array([P,pair(N,1/N),triple(N,N,1/N)])
 print('N',N,'count',totals[:,j].astype(int),'measured',totals[:,j]/S,'pred',expected,'iid',iid[:,j]/S,'uniform',uniform[:,j]/S)
 assert np.all(abs(totals[:,j]/S-expected)<7*np.sqrt(expected*(1-expected)/S)+2/S)
 assert np.all(abs(iid[:,j]/S-P**np.arange(1,4))<7*np.sqrt(P**np.arange(1,4)/S)+2/S)
u=qmc.Sobol(2,scramble=True,seed=142).random_base2(16);x,y=u.T;a=np.floor(1/x);X=1/x-a;Y=1/(a+y);J=1/(x*(a+y))**2
res=np.max(abs(J*(1+x*y)**2/(1+X*Y)**2-1));assert res<1e-12
print('invariant measure max relative error',res)
print('golden fixed roof',2*log((1+sqrt(5))/2))
~~~
