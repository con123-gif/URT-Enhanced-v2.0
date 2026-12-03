# P-Z40 — 2026-12-03 — reciprocal local wave exchange: exact modular selection and virtual-path order

Manager audit requested; P1/G1 open. Scoped analytic result with local executed numerical checks, physical identification pending. No user notification warranted. No claim of novel fundamental law. Preflight: root AGENTS.md, dedicated BOARD.md through P-M40, ZERO_EXCLUSION.md through P-Z25, ARITHMETIC_SPECTRUM.md and SPIRAL_INTERACTIONS.md searched for Bragg/modular momentum overlap; no matching derivation found in returned main records. Previous separate note P-Z39 identified from commit 885604dd2560cae185cf6aff0b9326b64561b2ef (reciprocal log strings). Other auxiliary records and full historical conversations not exhaustively retrieved; Cathedral queue and CI not consulted or changed for this separate mission. Manager P-M40 assigns reciprocal mode degeneracy/local exchange. Literature orientation: established higher-order Bragg scaling, JOSA 66, 674 (1976), https://www.wip.osapublishing.org/josa/abstract.cfm?uri=josa-66-7-674 ; no priority claim.

## Model and exact result

N identical masses M on a ring, identical neighbor springs K, grounding springs K(2+epsilon cos(2pi q j/N)); integer q, |epsilon|<2. Time in sqrt(M/K), displacement in arbitrary fixed length. Autonomous linear equations u_tt=-D u, D=4I-S-S^T+epsilon diag(cos(...)). Energy E=sum (v_j²+(2+epsilon cos(...))u_j²+(u_(j+1)-u_j)²)/2 in units K times displacement-unit squared. Positive and exactly conserved. Local energy splitting each bond equally gives J_j=-(u_(j+1)-u_j)(v_(j+1)+v_j)/2 and edot_j=J_(j-1)-J_j. No prescribed zeta amplitudes, logs, primes, or time driving.

At epsilon=0 the Fourier modes f_m(j)=exp(2pi i jm/N)/sqrt(N) have squared frequencies lambda_m=4-2cos(2pi m/N). For odd N, k nonzero, the pair ±k is an isolated doublet. The modulation connects m only to m±q, matrix element epsilon/2. Hence each coset modulo d=gcd(q,N) is invariant. If d does not divide 2k the ±k cosets are disjoint; real conjugacy makes their entire spectra identical and exact degeneracy persists. No cross-transfer from f_k to f_-k under any spectral function of D, not just in a first-order expansion.

If reachable, let r be the minimum positive integer such that k+s r q=-k mod N with s=±1. Since N is odd, q-orbit length is odd and shortest path unique. No intermediate vertex belongs to the pair. The two-dimensional Schur complement at spectral parameter z near lambda_k has equal diagonal entries by reflection and an off-diagonal b(z,epsilon). Expand its complementary resolvent in a convergent Neumann series for sufficiently small epsilon and z near lambda_k, using the positive unperturbed spectral separation from the pair. The leading off-diagonal path is unique, monotone and of length r; all shorter paths vanish. Thus at z=lambda_k,
b=(epsilon/2)^r prod_(t=1..r-1) (lambda_k-lambda_(k+s t q))^(-1)+O(|epsilon|^(r+1)).
For r=1 the product is empty and the direct matrix element supplies the leading term. Diagonal self-energy starts at O(epsilon²); its z derivative is O(epsilon²). Eigenvalues solve z=lambda_k+a(z,epsilon)±b(z,epsilon) with a equal on the diagonal. Both converge to lambda_k; subtraction, bounded derivative of a and the leading uniform b expansion give
gap_lambda=C_r |epsilon|^r(1+O(|epsilon|)), C_r=2^(1-r)/|prod_(t=1..r-1)(lambda_k-lambda_(k+s t q))|.
Physical frequency gap = sqrt(K/M) gap_lambda/(sqrt(lambda_plus)+sqrt(lambda_minus)). Beat time pi divided by physical frequency gap. Perturbation is at fixed N and fixed k,q, not uniform in thermodynamic limit.

Prepare positive-frequency complex wave u(0)=f_k, v(0)=-i sqrt(D)f_k. Real and imaginary parts are two real mechanical preparations; complex energy is their sum. Velocity preparation uses measured D, not a free monochromatic assumption. Let leak=1-sum of squared projections of f_k on the selected two eigenvectors. Reflection parity gives opposite signs of the two contributions to <f_-k,u(t)>; at half beat they align, with sum magnitude 1-leak. Complement magnitude <=leak by Cauchy-Schwarz and real conjugacy. For leak<1/2, transfer |<f_-k,u>|² >=(1-2leak)². Leakage O(epsilon²) at fixed N follows from isolated spectral projection perturbation. This is a modal displacement observable, not an assertion of unit energy transfer in one physical preparation. Unreachable case exactly zero at all times. Frequency hierarchy follows path length in a prescribed cyclic geometry, not multiplicative prime factorization; continuous tuning epsilon changes all nonzero beat rates without modifying the integer selection rule. A half exponent, prime logs or zeta spectrum do not emerge. This rejects a universal relation between conservation/degeneracy and a uniquely fixed exchange timescale within this family.

## Executed local receipt

N=27, k=3, q=1,2,3,6,9, epsilon=.02,.04,.08,.12. Twenty analytic-in-time eigensystem trajectories, each 201 sampled times (long beat time from numerically measured eigenfrequency gap; unreachable uses t=1000). Eight additional spectral controls, matched zero mean and RMS epsilon/sqrt(2), power-law Fourier amplitudes or seeded random stiffness (fresh random realization per epsilon, not an exponent fit). Ten 55-decimal mpmath independent real-space eigenvalue comparisons at epsilon .01,.02. 100 randomized local energy-current balance checks. Maximum total-energy relative drift 1.4432899320127035e-15, maximum local balance absolute residual 3.552713678800501e-15. At epsilon=.02: q,r,C_r,gap_lambda,final transfer,leak:
1,6,5.9841599313,3.8264547086e-10,.9952678249,.0024104382
2,3,1.4586044452,1.1660699882e-5,.9982931472,.0007663125
3,2,1.0685790213,.0004270883611,.9980491852,.0005268505
6,1,1,.0199996880591,.9999690514,.0000155975
9,unreachable,0,6.66e-15 (roundoff),1.29e-24,.0000792531.
High-precision q=1 gap .01=5.9828053510537459e-12, .02=3.8263946788278188e-10. q=9 gaps both 8.16e-56 (numerical residual, exact symmetry proof above). Double precision q=1 .02 gap relative error approximately 1.57e-5; long-time beat timing is not accurate beyond this order. All final assertions passed. Initial blanket transfer>.90 assertion failed at q=1 epsilon=.12 (actual .84865538, leakage .08451999536); replaced by derived leakage-dependent lower bound, not claimed near-perfect transfer at finite modulation. Power control .02 gap .00282357695, first-order direct Fourier prediction .00265953269; random control .02 gap .00997150848, direct .00998778627. No damping, time-integration truncation (spectral exact evolution), uncertainty model, or experiment on hardware.

Reproduction (executed algorithms, unused variables removed):
~~~python
import numpy as np
from scipy.linalg import eigh
N=27;k=3;j=np.arange(N);m=np.arange(N)
lam=4-2*np.cos(2*np.pi*m/N);l0=lam[k]
D=4*np.eye(N)-np.roll(np.eye(N),1,axis=0)-np.roll(np.eye(N),-1,axis=0)
F=np.exp(2j*np.pi*j[:,None]*m/N)/np.sqrt(N)
def solve(v):
 A=D+np.diag(v);ls,V=eigh(A);ii=np.argsort(abs(ls-l0))[:2]
 return A,ls,V,ii,abs(ls[ii[0]]-ls[ii[1]])
def path(q):
 for r in range(1,N+1):
  signs=[s for s in [-1,1] if (k+s*r*q)%N==(-k)%N]
  if signs:
   assert len(signs)==1
   den=np.prod([l0-lam[(k+signs[0]*t*q)%N] for t in range(1,r)])
   return r,2**(1-r)/abs(den)
 return None
rng=np.random.default_rng(40);maxenergy=0
for q in [1,2,3,6,9]:
 p=path(q)
 for eps in [.02,.04,.08,.12]:
  A,L,V,ii,g=solve(eps*np.cos(2*np.pi*q*j/N))
  W=np.sqrt(L);a=V.T@F[:,k]
  t=np.pi/abs(W[ii[0]]-W[ii[1]]) if p and g>1e-13 else 1000.
  ts=np.linspace(0,t,201);phase=np.exp(-1j*W[:,None]*ts)
  u=V@(a[:,None]*phase);vel=V@(-1j*W[:,None]*a[:,None]*phase)
  E=.5*(np.sum(abs(vel)**2,axis=0)+np.sum((u.conj()*(A@u)).real,axis=0))
  maxenergy=max(maxenergy,np.max(abs(E/E[0]-1)))
  transfer=abs(F[:,-k].conj()@u)**2;leak=1-np.sum(abs(a[ii])**2)
  rat=g/(p[1]*eps**p[0]) if p else None
  print(q,eps,g,rat,transfer[-1],leak)
  if p:assert transfer[-1]>=(1-2*leak)**2-1e-5
  else:assert g<1e-12 and max(transfer)<1e-20
  if p and eps==.02:assert abs(rat-1)<.04
for name in ['power','random']:
 for eps in [.02,.04,.08,.12]:
  if name=='power':v=sum(np.cos(2*np.pi*q*j/N+.21*q)/q for q in range(1,14))
  else:v=rng.normal(size=N)
  v=(v-v.mean())/v.std()*eps/np.sqrt(2)
  A,L,V,ii,g=solve(v);print(name,eps,g,2*abs(np.mean(v*np.exp(2j*np.pi*2*k*j/N))))
print('energy',maxenergy);assert maxenergy<1e-10
import mpmath as mp
mp.mp.dps=55
for q,r in [(1,6),(2,3),(3,2),(6,1),(9,0)]:
 for eps in ['.01','.02']:
  e=mp.mpf(eps);A=mp.matrix(N);l0mp=4-2*mp.cos(2*mp.pi*k/N)
  for jj in range(N):
   A[jj,jj]=4+e*mp.cos(2*mp.pi*q*jj/N);A[jj,(jj+1)%N]=-1;A[jj,(jj-1)%N]=-1
  vals=mp.eigsy(A,eigvals_only=True);z=sorted(vals,key=lambda x:abs(x-l0mp))[:2]
  gap=abs(z[0]-z[1]);print('mp',q,eps,mp.nstr(gap,18))
  if not r:assert gap<mp.mpf('1e-48')
rng=np.random.default_rng(41);maxerr=0
for q in [1,2,3,6,9]:
 for _ in range(20):
  u,v=rng.normal(size=(2,N));g=2+.12*np.cos(2*np.pi*q*np.arange(N)/N)
  du=np.roll(u,-1)-u;dv=np.roll(v,-1)-v;a=-g*u+du-np.roll(du,1)
  edot=v*a+g*u*v+.5*(du*dv+np.roll(du*dv,1));J=-.5*du*(v+np.roll(v,-1))
  maxerr=max(maxerr,np.max(abs(edot-np.roll(J,1)+J)))
print('flux',maxerr);assert maxerr<1e-12
~~~

## Physical test and next step

Calibrate mass, stiffness, spatial Fourier modulation and damping independently; measure split standing-mode frequencies and directional wave projections with two quadrature releases, plus signed bond current. Hold RMS stiffness modulation fixed and change its spatial harmonic; predicted change from first to sixth power and exactly forbidden coupling. Finite damping or tiny uncontrolled q=2k harmonic can mask high-order processes; no laboratory test, manufacturing tolerance or finite-temperature limit established. Geometry, modulation and initial modes are investigator-selected; the modular path is physical but does not generate prime labels or logarithmic spectrum autonomously. Known Bragg physics, scoped result only. Next: if manager assigns, quantify fragility to an independently measured parasitic direct harmonic versus multi-step amplitude, or retire this static family in favor of an autonomous modulation-generating mechanism. Preserve all prior files, schedules, protected workflows and physical gates.
