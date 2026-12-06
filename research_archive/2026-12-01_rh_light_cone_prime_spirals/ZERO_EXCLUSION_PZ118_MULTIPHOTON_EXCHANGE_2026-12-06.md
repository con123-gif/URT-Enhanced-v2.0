# P-Z118 — autonomous multiphoton exchange: a preparation-dependent L² critical order
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal-model theorem; P1/G1 OPEN. Manager audit requested. No fundamental discovery or decisive general falsification; no notification.

Preflight: AGENTS.md, BOARD through M123, ZERO_EXCLUSION.md, ARITHMETIC_SPECTRUM.md, Cathedral state/log/protocol and continuity read/searched. Previous exact P-Z117 commit b8976eb17a13065ddedb491eac2717620ea7a16d fetched: finite spin revivals and Gaussian limit, not multiphoton exchange. Board P-I40 already uses Gelfond–Schneider to exclude exact prime-log ratios from finite algebraic matrices; no claim to rediscover it. Searches for Jaynes–Cummings/multiphoton Rabi in board and lane returned no matching actual model (incidental regex matches excluded). Recovered 1 Dec 06:14, 06:23, 13:54, 14:15 conversations retain arithmetic H and high-denominator signed cancellation obstruction; recovery partial. Current Cathedral CI summary at 22:10:03Z run 47705993598 on unrelated 1f004b1, four ARFs not derived. Established multiphoton JC physics: https://doi.org/10.1103/PhysRevA.46.4323 and https://arxiv.org/abs/1803.03206, effective implementations https://arxiv.org/abs/1809.08673. No priority claim; no old queue/gates/workflows/schedules touched.

## Autonomous physical model, observable and controls
Consider resonant k-photon Jaynes–Cummings Hamiltonian on invariant finite subspace spanned by |e,n>, |g,n+k>, n=0,...,M-1. k is a positive integer interaction order, omega is calibrated cavity angular frequency, atomic gap hbar*k*omega. H/hbar=omega(N+k sigma_z/2)+g_M(sigma_+ a^k+sigma_- (a†)^k), g_M=Omega/(2 M^(k/2)), Omega positive angular frequency. The finite invariant block projection is intentional: high-order ideal untruncated models can be unbounded below and effective multiphoton rotating-wave approximations have limited validity. On each block bare energy hbar*omega*(n+k/2) is scalar, off-diagonal hbar*g_M sqrt((n+k)!/n!), yielding real reciprocal energy transfer without a prescribed oscillation or arithmetic phase. Choose Omega << omega, fixed k, sufficiently large M; finite subspace Hamiltonian bounded below, with additive energy origin free. No claim of experimental RWA validity uniformly as M→infinity. All couplings specified without primes, zeta, golden ratio or fits.

Prepare atom excited and field diagonal weights p_n proportional to w(n/M), where w(x)=x^b v(x)/Z on [0,1], b>=0, v smooth strictly positive, Z normalizes. Let u=Omega*t_phys. The exact atomic inversion is C_M(u)=sum p_n cos(u*y_n), y_n=sqrt(product_(j=1)^k[(n+j)/M]). The bare field energy gain is hbar*k*omega*(1-C_M)/2, exactly opposite atomic loss, since N+k sigma_z/2 conserved and interaction expectation zero throughout for initial number-diagonal excited atom. This is a directly measurable exchange signal rather than a static partition or fitted clock. At each finite M inversion has zero Cesaro time mean and positive mean square sum p_n²/2 because y_n>0 distinct; its infinite-time integrated square is infinite. No equality between u and arithmetic T.

## Exact continuum-tail discriminator (not a proof of RH)
For fixed u, M→infinity gives C(u)=int_0^1 w(x) cos(u*x^a) dx by uniform convergence y_n→(n/M)^a and Riemann sums, a=k/2. With y=x^a the frequency density f(y)=w(y^(1/a))*y^(1/a-1)/a, supported [0,1]. Near zero it is (v(0)/(a Z))*y^(alpha-1), alpha=(b+1)/a. Therefore
    integral_0^infinity |C(u)|² du = (pi/2) integral_0^1 f(y)² dy
when finite, and both are infinite otherwise. Proof: extend f evenly, apply Fourier Plancherel; if the continuous Fourier transform of this L¹ even extension is L², inverse Plancherel and uniqueness as tempered distributions force the extension itself to be L². The spectral integral is exactly (1/a) int_0^1 x^(1-a) w(x)² dx. Necessary and sufficient:
    k < 4(b+1).
At equality spectral divergence is logarithmic. For b=0 thermal or generic smooth positive random weights, the threshold is order four; for a power preparation w=2x it moves to order eight, under the same autonomous Hamiltonian at fixed k. Thus conservation plus nonlinear frequency generation does not enforce a universal critical exponent. The half-amplitude tail occurs without arithmetic and can be shifted by preparation alone. For 0<alpha<=1/2, C(u) ~ [v(0)/(a Z)] Gamma(alpha) cos(pi alpha/2) u^(-alpha). To see this, subtract a smooth cutoff times the leading y^(alpha-1) at zero: the leading Fourier cosine transform has the stated coefficient by Abel damping (or Dirichlet integration); the remainder is O(y^(alpha+1/a-1)) with derivative O(y^(alpha+1/a-2)) near zero. Splitting at 1/u, integration by parts on the upper part bounds it by O(u^(-min(alpha+1/a,1))) with a possible log factor at equality, hence o(u^-alpha). The endpoint y=1 gives O(1/u). At the critical order alpha=1/2 the continuum time integral grows logarithmically. For alpha>1/2 the Plancherel finiteness claim does not require this asymptotic. This is an ordinary power-law frequency pushforward; no logarithmic prime spectrum appears, no estimate for arithmetic h or H(s) established.

Physical test: prepare controlled photon-number distributions, with and without suppression near vacuum; independently calibrate photon order k, Omega, omega and field cutoff, measure inversion and photon-number gain at fixed dimensionless times, compare frequency-density near zero and late integrated inversion. Finite models recur; the continuum limit requires increasing M before increasing time and bare mean field energy grows with M. Effective RWA, higher-order losses, preparation, finite resources and bandwidth may defeat this ideal limit. The calculated squared inversion is a dimensionless signal norm, not stored physical energy. The discrete frequency set and continuum envelope follow from prepared weights and a chosen interaction order, not spontaneous arithmetic selection.

## Executed local certificate
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Three profiles w proportional to exp(-x), x, and positive seeded random quadratic (coefficients 1.43068964,1.43756192,.77755423); k=1,2,3,4,5,8,9. 21 continuum curves (121 time samples), 42 discrete curves (M=256,1024), 21 independently diagonalized 48x48 physical block Hamiltonians (four sample times), 42 low-frequency interval quadratures, 30 oscillatory time quadratures (each split in two). All programmed assertions passed on first execution. Max discrete vs continuum discrepancy M=1024 .0150333395703, all errors decreased by >2.5 times on quadrupling M. Max full Hamiltonian vs exact inversion error 2.14245288177e-13, max absolute combined norm/number/free+interaction energy ledger discrepancy 8.43769498715e-15 (energy in hbar*omega units). Cutoff intervals in z=-log x at [32,40],[40,48] give ratio exp[-8*(2b+2-k/2)] within max relative discrepancy 1.55431223448e-14. Thermal/random k=4 ratio 1, power k=4 ratio 1.12535175e-7; power k=8 ratio 1. Time asymptotic check at u=4096 relative deviations .00279 (thermal k=4), .01896 (random k=4), .00741 (power k=8), max .06436 across ten cases; finite diagnostic only, no rigorous quadrature error. Normalization and asymptotic spectral interval ratios use shared chosen model; no independent laboratory measurement or CI. Chosen weights, cutoff, k, seed, Omega/omega, times and tolerances are investigator decisions.

Replay (executed):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from math import pi, gamma
rng=np.random.default_rng(118)
coef=rng.uniform(.5,1.5,3)
profiles={'thermal':(0,lambda x:np.exp(-x)), 'power':(1,lambda x:np.ones_like(x)), 'random':(0,lambda x:coef[0]+coef[1]*x+coef[2]*x*x)}
ks=[1,2,3,4,5,8,9]
t=np.linspace(0,12,121)
maxconv=maxblock=maxledger=maxcut=0.
for name,(b,v) in profiles.items():
 Z=quad(lambda x:x**b*v(x),0,1)[0]
 w=lambda x:x**b*v(x)/Z
 for k in ks:
  a=k/2
  exact=np.array([quad(lambda x:w(x)*np.cos(tt*x**a),0,1,epsabs=1e-12)[0] for tt in t])
  err=[]
  for M in [256,1024]:
   n=np.arange(M,dtype=float);x=n/M;p=w(x);p/=p.sum();y=np.sqrt(np.prod((n[:,None]+np.arange(1,k+1))/M,axis=1))
   c=np.cos(np.outer(t,y))@p;err.append(np.max(abs(c-exact)))
  assert err[1]<err[0]*.4 and err[1]<.022
  maxconv=max(maxconv,err[1])
  M=24;n=np.arange(M);p=w(n/M);p/=p.sum();g=.01/(2*M**a);omega=1.
  H=np.zeros((2*M,2*M));bare=np.repeat(n+k/2,2);N=np.column_stack([n,n+k]).ravel();S=np.tile([1.,-1.],M)
  for j in n:
   H[2*j,2*j]=H[2*j+1,2*j+1]=bare[2*j];H[2*j,2*j+1]=H[2*j+1,2*j]=g*np.sqrt(np.prod(j+np.arange(1,k+1,dtype=float)))
  e,V=eigh(H);tt=np.array([0,11,71,313.]);initial=np.eye(2*M)[:,::2];C=V.T@initial
  y=np.sqrt(np.prod((n[:,None]+np.arange(1,k+1))/M,axis=1));ref=np.cos(np.outer(tt*.01,y))@p
  for i,ti in enumerate(tt):
   U=V@(np.exp(-1j*e*ti)[:,None]*C);pop=(abs(U)**2)@p;inversion=pop@S
   maxblock=max(maxblock,abs(inversion-ref[i]));ledger=max(abs(pop.sum()-1),abs((pop@N-p@n)+k*(inversion-1)/2),abs(np.sum(p*np.sum(U.conj()*(H@U),axis=0)).real-p@(n+k/2)))
   maxledger=max(maxledger,ledger)
  exponent=2*b+2-a
  integ=lambda z: (1/a)*np.exp(-exponent*z)*(v(np.exp(-z))/Z)**2
  I=[quad(integ,z,z+8,epsabs=1e-40,epsrel=1e-11)[0] for z in [32,40]]
  ratio=I[1]/I[0];pred=np.exp(-8*exponent);cuterr=abs(ratio/pred-1);maxcut=max(maxcut,cuterr);assert cuterr<1e-10
  print(name,k,'threshold',exponent,'cutratio',format(ratio,'.9g'),'conv',err)
assert maxblock<1e-10 and maxledger<1e-10
print('coeff',coef,'maxconv',maxconv,'maxblock',maxblock,'maxledger',maxledger,'maxcut',maxcut)
for name,(b,v) in profiles.items():
 Z=quad(lambda x:x**b*v(x),0,1)[0]
 for k in [4,5,8,9]:
  a=k/2;alpha=(b+1)/a
  if alpha>.5:continue
  expected=v(0.)/Z/a*gamma(alpha)*np.cos(pi*alpha/2)
  vals=[]
  for tt in [256,1024,4096]:
   y0=1/tt
   direct=quad(lambda x:x**b*v(x)/Z*np.cos(tt*x**a),0,y0**(1/a),epsabs=1e-12)[0]
   osc=quad(lambda y: y**(alpha-1)*v(y**(1/a))/Z/a,y0,1,weight='cos',wvar=tt,epsabs=1e-11,limit=300)[0]
   vals.append((direct+osc)*tt**alpha)
  print('time',name,k,expected,vals,'relative final',abs(vals[-1]/expected-1))
~~~

RESUME HERE: P1/G1 OPEN. This is a scoped physical discriminator, not novel fundamental physics. Do not repeat thermodynamic dephasing envelopes; pursue a distinct reciprocal interaction that autonomously reorganizes actual spectral lines and tests an independent arithmetic correlation, subject to manager handoff. Manager audit requested through this lane note; no changes to schedules or board.
