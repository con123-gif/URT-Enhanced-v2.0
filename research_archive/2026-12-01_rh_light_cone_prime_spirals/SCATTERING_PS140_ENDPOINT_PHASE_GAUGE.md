# PS140 — real-frequency phase equivalence is not complex-frequency equivalence
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped exact identities and executed local coherent delay model); P1/G1 OPEN. Manager audit requested. Not a new fundamental law or a literature novelty claim.

Continuity: root AGENTS.md, RESEARCH_STATE 91e1c96f, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd, SCATTERING.md 9a87e999, BOARD.md b8b2dcc3 (including M152), PS139 commit eb95fc77b67d2af062f13a45dc5a731ebefce663 read. Board earlier closed-ray and wave trace work distinguishes modular traces from prime lengths; do not duplicate. Recovered historical discussion summaries 30 Nov–1 Dec include all-pass group delays, golden phase controls and H echo; not full transcripts or raw receipts. No existing endpoint-gauge calculation found in searched main records; auxiliary archive not exhaustive. Section convention is PS139; classical context Arnoux–Schmidt, https://doi.org/10.1112/jlms.70588 . No old queue/gate/workflow/registry or peer-file edits.

## Physical observable and exact boundary correction
With curvature radius Rc and propagation speed c, let physical flight time be Rc*r/c. PS139's marked section map F(x,y)=(z,Y) where a=floor(1/x), z=1/x-a, Y=1/(a+y), both coordinates in (0,1), invariant flux measure dmu=dx dy/[ln(2)(1+xy)^2]. Ignore null boundary set. Define r=-0.5 log(x y z Y) (actual flight), R=-2 log x (unstable stretching clock). PS138/139 established different single-step tails. Nevertheless define
g(x,y)=0.5 log(y/x)-log(1+xy).
Since 1+zY=(1+xy)Y/x, log Y-log x=log(1+zY)-log(1+xy).
Direct substitution then gives r-R=g(F(x,y))-g(x,y).
Consequently physical accumulated time minus stretching-clock time is a pure endpoint correction for ANY finite number N of section steps:
S_N r-S_N R=g(F^N(x,y))-g(x,y).
In particular the accumulated clock rates differ in distribution by O(1) uniformly in N (tightness from measure invariance and finite g a.e.), despite different individual-flight distributions. For closed paths the difference vanishes exactly. The alternating sign sheet of the section must return too for a literal closed oriented ray; the identity holds on the double cover and for even periods. A fixed golden digit gives r=R=2 log phi, but no unique privilege.

Test coherent phase transport: take a narrowband ideal lossless delay channel following marked paths, dimensionless k=omega Rc/c. This is geometric optics / a coherent delay-network model, not a solution of the modular surface Helmholtz equation. Use Fourier convention e^(+i k time) for delay. On L2(dmu) let U_q f(x,y)=exp(i k q(x,y)) f(F(x,y)) for q=r or R. F is invertible a.e. and measure preserving. At real k both are unitary; with D= multiplication by exp(i k g), U_r=D^(-1) U_R D. Thus a physically prepared/detected open ray has different phase under the two clocks, but endpoint rephasing restores equality; every closed path phase is identical. Forward cyclic transfer matrices (column j to row j+1) instead have P=D Q D*. Detector and source phase reference matter; this is not equality of raw measured one-port responses. A common amplitude/holonomy factor would preserve the formal gauge relation, but arbitrary diffraction, mode mixing or clock-dependent amplitudes need not. No zeta or prime amplitudes inserted.

## Complex-frequency obstruction (not a spectral-gap assertion)
For b=Im k, |D|=exp(-b g). Both signs of g are unbounded on sets of positive measure. For any b !=0 neither D nor D^-1 is bounded on the whole flux L2. So real-frequency unitary equivalence cannot by this argument be continued as a bounded similarity on that fixed Hilbert space. This does not prove any particular resonance spectra differ: weighted spaces or genuine wave scattering might admit other continuation. Direct tail constants follow from the bounded density and g expression. For u→infty, g>u requires x<y exp(-2u)/(1+xy)^2; substitute x=e^(-2u) v, indicator tends v<y and is bounded by v<y. Dominated convergence gives P(g>u)~e^(-2u)/(2 ln2). For g<-u substitute y=e^(-2u) v, indicator v<x(1+xy)^2 bounded by v<4x, and limit v<x. Hence same negative-tail constant. Endpoint squared gain integrated against flux for a constant input is finite iff |b|<1, but this is NOT a bounded-operator strip. It is a statement about this input alone. For b>0, cutoff x,y>=exp(-M), moment I_b(M)=integral exp(2 b g) dmu on cutoff. At b=1, I_1(M)/M→1/(2 ln2); at b>1, exp(-(b-1)M) I_b(M)→1/[ln2 (b²-1)]. To verify, write integrand x^(-b)y^b/(ln2 (1+xy)^(2+2b)). Substitute x=e^(-M) v for b>1, dominate by v^(-b)y^b on v>=1. At b=1 use log-coordinate x=e^(-u), integrate u over [0,M] and use Cesaro convergence, bounded y integrand; omission y<e^(-M) is uniformly negligible after division by M. Similar finiteness for negative b via the two tails. This distinguishes real-frequency phase equivalence from the uncontrolled continuation needed for zeta scattering poles. Not a proof of RH or of an RH-equivalent bound.

Generic control: any positive digit sequence with l_j=log A_j, physical overlap clock q_j=l_j+0.5(l_(j-1)+l_(j+1)), R_j=2 l_j; G_j=0.5(l_j-l_(j-1)) gives q_j-R_j=G_(j+1)-G_j. Exact on arbitrary cycles, not arithmetic-specific. Includes Pareto, power-law and golden sequences. Shuffling endpoint correction destroys pathwise equivalence even while preserving its empirical unweighted marginal. Flux weights mean shuffled weighted marginal need not match exactly. No claim that this algebraic control realizes hyperbolic wave propagation.

## Falsifiable bench prediction
A phase-preserving ray/delay-network emulator with independent curvature and speed calibration, or a resolved geometrical-optics return channel, should measure open-path delay error equal to Rc/c times the endpoint g difference; a closed cycle should have no such error. At real frequency the known endpoint phase correction removes the mismatch; a randomized assignment of the same corrections does not. Measure complex phase (unwrapped across frequency) and absolute delay, not only intensity; use the same ray preparations and physical reference planes. Finite wavelength diffraction, loss, mode conversion, section detector resolution and boundary rephasing calibration are limitations. Off-real exponential weighting is a mathematical continuation diagnostic, not a direct gain measurement. A true modular coherent wave experiment remains open.

## Executed receipt
Local container Python NumPy/SciPy: OPENBLAS_NUM_THREADS=1 python /tmp/ps140.py. One run, all assertions passed. 131072 Sobol ray initial states propagated 16 steps (2097152 state updates; zero dropped). Five readout horizons x four frequencies = 20 ensemble coherent phase comparisons. Max time telescoping residual 3.67484e-14. At N=16,k=1, uncompensated RMS complex phase difference .95322434, shuffled correction RMS 1.16438099; compensated maximum pointwise residual 3.68194e-14. At N=16,k=14 maximum corrected residual 6.57206e-13. Five periodic words x four k = 20 actual unitary cyclic matrices per clock, test similarity and trace; four-digit golden control is repeated orbit, not primitive. Three 4096-element generic cyclic profiles, maximum residual 3.41061e-13. 20 cutoff moment quadratures, 160x160 Gauss-Legendre nodes each. At M=32 for b=.5,1,1.25,1.5 values 1.28789232,22.04211001,7641.46046967,10255954.32443048. Asymptotic rescaled checks passed. These finite tests supplement exact identities; no arbitrary fitted constants. Chosen section, ray sample, frequency grid, digit profiles, cutoffs and seed; finite numerical precision especially for chaotic trajectories (not rigorous orbit certification). No laboratory/native CI/independent audit. No new arithmetic-specific physical law; earlier work unchanged.

Manager audit request: verify boundary potential sign and complex-frequency domain obstruction. Reconcile with PS139 different single-return tails; these are compatible with accumulated-time equivalence. Do not infer equality of analytically continued scattering or claim that the Laplacian threshold 1/4 proves a decay law. RESUME HERE: next investigate a finite-wavelength mode-mixing correction to the phase-gauge identity in a conservatively coupled delay model, calibrated by geometry, rather than more single-flight statistics. Distinguish change of section basis from actual physical coupling; compare random and generic controls. No schedule changes.

## Executed reproduction
~~~python
import numpy as np
from scipy.stats import qmc
from scipy.special import roots_legendre
from math import log
L=log(2)
U=qmc.Sobol(2,scramble=True,seed=140).random_base2(17)
x,y=U.T.copy(); weights=1/(L*(1+x*y)**2);weights/=weights.sum()
def g(x,y):return .5*(np.log(y)-np.log(x))-np.log1p(x*y)
def step(x,y):
 a=np.floor(1/x);z=1/x-a;Y=1/(a+y)
 return z,Y,-.5*(np.log(x)+np.log(y)+np.log(z)+np.log(Y)),-2*np.log(x)
g0=g(x,y);rr=np.zeros_like(x);RR=rr.copy();maxe=0
alive=np.ones(x.shape,dtype=bool);rng=np.random.default_rng(140)
for n in range(1,17):
 z,Y,r,R=step(x,y);valid=(z>0)&(z<1)&np.isfinite(r);alive &=valid
 z=np.where(valid,z,.5);Y=np.where(valid,Y,.5);r=np.where(valid,r,0);R=np.where(valid,R,0)
 rr+=r;RR+=R;x,y=z,Y
 if n not in [1,2,4,8,16]:continue
 w=weights[alive];w/=w.sum();d=(g(x,y)-g0)[alive];a=rr[alive];b=RR[alive];e=max(abs(a-b-d));maxe=max(maxe,e);assert e<1e-10
 for k in [.25,1,4,14]:
  P=np.exp(1j*k*a);Q=np.exp(1j*k*b);G=np.exp(1j*k*d);err=max(abs(P-Q*G));assert err<1e-9
  raw=abs(np.dot(w,P-Q));bad=np.sqrt(np.dot(w,abs(P-Q*G[rng.permutation(len(G))])**2));rms=np.sqrt(np.dot(w,abs(P-Q)**2));print('open',n,k,'nvalid',sum(alive),'mean diff',raw,'rms',rms,'shuffled correction rms',bad,'max compensated',err)
print('max time residual',maxe)
for digits in [[1]*4,[1,2,3,4],[1,4,9,16],[2,1,7,3,5,2],rng.integers(1,20,10).tolist()]:
 A=np.array(digits);n=len(A);x=np.full(n,.5);y=x.copy()
 for i in range(100):x=1/(A+np.roll(x,-1));y=1/(np.roll(A,1)+np.roll(y,1))
 z,Y,r,R=step(x,y);assert max(abs(z-np.roll(x,-1)))<1e-12;assert max(abs(Y-np.roll(y,-1)))<1e-12
 for k in [.25,1,4,14]:
  def matrix(t):return np.roll(np.diag(np.exp(1j*k*t)),1,axis=0)
  P=matrix(r);Q=matrix(R);D=np.diag(np.exp(1j*k*g(x,y)));err=np.max(abs(P-D@Q@D.conj().T));assert err<1e-10
  assert np.max(abs(P.conj().T@P-np.eye(n)))<1e-12
  assert abs(np.trace(np.linalg.matrix_power(P,n))-np.trace(np.linalg.matrix_power(Q,n)))<1e-9
  print('cycle',digits,k,'sum',sum(r),'gauge error',err)
for a in [np.log(np.arange(1.,4097)),np.log(1+rng.pareto(1,4096)),np.arange(4096)*log((1+5**.5)/2)]:
 r=a+.5*(np.roll(a,1)+np.roll(a,-1));R=2*a;G=.5*(a-np.roll(a,1));err=max(abs(r-R-(np.roll(G,-1)-G)));assert err<1e-11
 print('generic cyclic',err)
v,w=roots_legendre(160)
for M in [4,8,16,24,32]:
 u=(v+1)*M/2;W=w*M/2;X=np.exp(-u[:,None]);Y=np.exp(-u[None,:]);G=g(X,Y);density=X*Y/(L*(1+X*Y)**2);W2=W[:,None]*W[None,:]
 vals=[np.sum(W2*density*np.exp(2*b*G)) for b in [.5,1,1.25,1.5]]
 print('complex moments',M,*vals)
 if M==32:
  assert abs(vals[1]/M-1/(2*L))<.08
  for b,val in zip([1.25,1.5],vals[2:]):assert abs(val*np.exp(-(b-1)*M)-1/(L*(b*b-1)))<.002
print('all assertions passed')
~~~
