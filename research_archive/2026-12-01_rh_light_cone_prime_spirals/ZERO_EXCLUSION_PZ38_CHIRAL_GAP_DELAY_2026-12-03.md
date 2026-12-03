# P-Z38 — 2026-12-03 — reciprocal chiral spring chain: identical transmission, different emergent spectral gap and delay

Manager audit requested. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite model identities and local numerical certificate. P1/G1 OPEN. Follow-up to P-Z37 (8ba6eb5e4433832910cfa3a9d3d089020868e40f, note blob 92fbf20f), not further honeycomb strain sweeps. Read AGENTS 8db0201d, continuity 61459cf, BOARD 9ad1e10a (M37), main ZERO_EXCLUSION 9dcabf1b, directory listing, PS32 d59a0b69 and PSI19 9f660834, and searched board and six main lane files for chiral disorder, Dyson and bidiagonal gap terms. Prior spiral-interactions result already has the odd-site zero-mode product under compensated grounding; do not claim that mechanism as new. PS32 proves phase-dependent multiplicative transmission at a fixed frequency; this note compares equal transmission with independently measured finite even-chain normal-mode splitting and delay. Literature context: Krishna and Bhatt, Phys Rev B 101 224203 (2020), DOI https://doi.org/10.1103/PhysRevB.101.224203, abstract inspected: random hopping Dyson anomaly and its nonuniversality are established. No novelty claim for the chiral chain, random walk mechanism or scattering-delay identities. Full historical conversations and all auxiliary archives not recovered. Separate Cathedral queues/CI not run or changed.

## Model and exact discriminator

Identical masses m0 on a one-dimensional line, positive nearest-neighbor springs of stiffness m0 omega0^2 t_j, local grounding m0 omega0^2 g_j. Time in units 1/omega0 and displacements in a fixed length unit. Choose g_j=C-t_(j-1)-t_j, C=4 in numerical example, positive for all tested bonds, including unit contacts; when isolated remove contacts and increase corresponding ground springs by the removed contact stiffness to keep C fixed. This boundary calibration is an experimental assumption. Bulk local Newton equations are u_ddot=-D u, D=C I-H, H the symmetric nearest-neighbor hopping matrix with off-diagonals t_j. Positive conservative mechanical energy is the sum of kinetic, bond and grounding energies. No primes, zeta or fitted physical constants. Ground compensation is engineered, not dynamically generated.

Finite open chain with 2m sites: alternating hoppings a_j=exp(x_j)>0, j=1..m, b_j=1, j=1..m-1. Leads uniform unit bonds including contacts. Chiral H anticommutes with the alternating site-sign operator. On odd/even reordering H=[[0,B],[B^T,0]], B lower bidiagonal, diagonal a_j, subdiagonal 1. The closest pair to center C in squared normal frequency is C +/- delta with delta=s_min(B)>0. Actual angular-frequency splitting is omega0*2 delta/[sqrt(C+delta)+sqrt(C-delta)], provided C>||H||, as guaranteed by positive grounding. This is a native measured frequency difference rather than a spectral variable assigned afterward.

Let S_0=0, S_i=sum_(j<=i)x_j. Direct inversion gives (B^-1)_(ij)=(-1)^(i-j)exp(S_(j-1)-S_i) for i>=j, zero otherwise. Let M=max_(0<=l<r<=m)(S_l-S_r). Since max entry <= spectral norm <= Frobenius norm <= m max entry,

    -M-log(m) <= log(delta) <= -M.

No spectral approximation, RH or stochastic premise. Thus the smallest positive chiral eigenvalue depends on the largest directed partial-sum drop, not only the endpoint. Stable evaluation uses a scaled inverse and its largest singular value, not subtraction of close eigenfrequencies.

At lead center E=C-omega^2=0, k=pi/2, lead solution exp(ikj)+r exp(-ikj), transmitted wave with coefficient t (reference plane at site zero). Zero-energy recurrence implies odd and even amplitudes accumulate reciprocal factors and gives R=tanh^2(S_m), T=sech^2(S_m), with unit contacts. For example take incident u_0=1+r,u_1=i(1-r). Iterate odd amplitudes u_(2j-1)=i(-1)^(j-1)exp(S_(j-1))(1-r), even amplitudes u_(2j)=(-1)^j exp(-S_j)(1+r). Right matching u_(2m+1)=i u_(2m) implies exp(S_m)(1-r)=exp(-S_m)(1+r), hence r=tanh(S_m). Energy current at each bond is (m0 omega0^3 omega/2) t_j Im(conj(u_j)u_(j+1)) for unit physical displacement scale (multiply by its square otherwise); divide by incident current to obtain t_j Im(conj(u_j)u_(j+1)) at k=pi/2. This is exact local time-averaged energy transport. T+R=1. Equal S_m=0 implies exact perfect center transparency for every ordering, even if the isolated splitting differs exponentially.

For balanced S_m=0, obtain also exact transmission delay at the center, from the phase of u_(2m) relative to the input at site zero. It includes the ordinary traversal time. Let N=2m, k(E)=arccos(E/2), prime denote E derivative. The scattering equation is (H-E)u=0 including lead values. Differentiate and telescope the discrete Wronskian:
sum_(j=1)^N |u_j|^2 = conj(u_N)u'_(N+1)-conj(u_(N+1))u'_N + conj(u_1)u'_0-conj(u_0)u'_1.
At zero reflection the right boundary term is 2i conj(u_N)u'_N-k', left term k', so sum=-2 d arg(u_N)/dE (transmitted modulus stationary there by flux conservation). With dE/domega=-2omega, the physical delay in units 1/omega0 is

    tau = omega sum_(j=1)^N |u_j|^2
        = sqrt(C) sum_(j=1)^m [exp(2 S_(j-1))+exp(-2 S_j)].

This is an independently observable phase derivative, not a claim about infinite-time decay or an RH pole. In particular for all balanced profiles, tau is controlled by the maximum absolute excursion L=max|S_j|, with sqrt(C) exp(2L) <= tau <= 2m sqrt(C) exp(2L). Endpoints are zero so a maximum positive or negative excursion contributes to the appropriate term. The physical time is tau/omega0. At sufficiently narrow bandwidth the group delay can be measured by a long pulse; a finite pulse too broad for the extremely narrow transmission feature need not show this delay. Loss and finite measurement noise strongly limit observation of large values.

**Independent ordering controls** with same number of a_j and product one: choose x_j=+/-alpha, alpha>0. Alternating (-alpha,+alpha) gives M=alpha, L=alpha; all negative followed by all positive gives M=L=m alpha/2. Thus at fixed center transparency the former has algebraic gap bounds delta>=exp(-alpha)/m, while the latter has delta<=exp(-m alpha/2). Delays grow respectively linearly and exponentially (bounded above by m times the exponential). For alternating profile, an all-ones vector after removing alternating signs in the inverse also gives ||B^-1||>=exp(-alpha) sqrt(sum_i i^2/m), hence delta=Theta(1/m). A generic power control x_j=-alpha/j^p then +alpha/j^p (j=1..m/2) gives M=L=alpha sum j^-p and log(delta)=-M+O(log m). For 0<p<1 this produces stretched exponential scaling without arithmetic input. Interleave the very same power coefficients in negative/positive pairs and M=L=alpha, delta again Theta(1/m). Random permutation of balanced signs provides a conditioned-walk excursion control; finite numerical scaling below, no inferred prime law or infinite random-spectrum theorem. An additional biased control has nonzero endpoint, no exact transparency. This isolates endpoint vs path geometry even with positive local dynamics and independently measured flux.

## Executed local certificate

Python NumPy/SciPy on sandbox, OPENBLAS_NUM_THREADS=1. 36 scaled-inverse finite spectra, 18 independent SVD and scattering/current comparisons, 15 additional differentiated scattering delay comparisons, 4000 seeded balanced-permutation excursion calculations (not 4000 full spectra). All assertions passed. Maximum absolute T/reflection/current discrepancy 1.4433e-15, max log-gap discrepancy against direct SVD 5.4304e-12, max relative delay discrepancy 2.2205e-15. Values for large chains use scaled inverse; direct SVD comparison only m<=64. No CI, experimental, interval-arithmetic or infinite-chain validation.

log(delta), rows m=16,32,64,128,256,512:
- alternating: -2.385044377,-3.061642380,-3.746510739,-4.435517804,-5.126594797,-5.818706858.
- block: -3.130863106,-5.168472460,-9.169789740,-17.169790622,-33.169790622,-65.169790622.
- power p=.5: -2.523807807,-3.380037853,-4.425656119,-5.775064190,-7.592941910,-10.096753308.
- interleaved power: -2.333459369,-3.009513301,-3.696645456,-4.388927037,-5.083315254,-5.778339385.
- random: -2.265638409,-3.767109567,-3.536659725,-6.390840982,-5.522077710,-8.597956106.
- biased x=.03: -2.147118445,-2.658440300,-3.057430800,-3.309342925,-3.429631715,-3.473422677.
First five profiles balanced. At m=64 the respective delay times are 272.33612355, 72563768.17753816, 3730.98322738, 258.04616656, 545.42672866 (normalized units), all at T=1. The block vs alternating delay ratio exceeds 266000. At m=512 their delta ratio (alternating/block) is exp(59.35108), about 6e25. These are predictions of the exact ideal model, not attainable precision in a physical device. Random excursion sample means M/(alpha sqrt(m)) for m=64,256,1024,4096: 1.016625,1.0775625,1.12934375,1.134421875. Finite samples only; no extrapolated asymptotic claim. For biased control at m>=16 all x positive so M=-.03 (definition excludes empty intervals).

Reproduction (executed code):
~~~python
import numpy as np
from scipy.linalg import svdvals, solve_banded
rng=np.random.default_rng(20261203)
alpha=.25
def gap(x):
 m=len(x);s=np.r_[0,np.cumsum(x)];z=s[:-1][None,:]-s[1:][:,None];mask=np.tri(m,dtype=bool);M=z[mask].max();R=np.zeros((m,m));R[mask]=np.exp(z[mask]-M)
 logg=-M-np.log(svdvals(R)[0]);assert -M-np.log(m)-1e-11<=logg<=-M+1e-11
 return logg,M
def check(x):
 m=len(x);a=np.exp(x);b=np.ones(m-1);t=np.empty(2*m-1);t[::2]=a;t[1::2]=b
 C=4.;ground=C-np.r_[1,t]-np.r_[t,1];assert min(ground)>0
 ab=np.zeros((3,2*m),complex);ab[0,1:]=t;ab[2,:-1]=t;ab[1,[0,-1]]=1j
 rhs=np.zeros(2*m,complex);rhs[0]=-2
 u=solve_banded((1,1),ab,rhs);T=abs(u[-1])**2;R=abs(1+1j*u[0])**2;J=t*np.imag(u[:-1].conj()*u[1:]);expected=1/np.cosh(sum(x))**2
 e=max(abs(T-expected),abs(T+R-1),np.max(abs(J-T)));assert e<1e-8,(m,e)
 B=np.diag(a)+np.diag(b,-1);exact=svdvals(B)[-1];lg,M=gap(x);err=abs(np.log(exact)-lg);assert err<1e-7,(m,err)
 return e,err
def profiles(m):
 n=m//2;p=alpha/(1+np.arange(n))**.5
 return {'alternating':np.tile([-alpha,alpha],n),'block':np.r_[np.full(n,-alpha),np.full(n,alpha)],'power':np.r_[-p,p],'power_interleaved':np.column_stack([-p,p]).ravel(),'random':rng.permutation(np.r_[np.full(n,-alpha),np.full(n,alpha)]),'biased':np.full(m,.03)}
errs=[]
for m in [16,32,64,128,256,512]:
 for name,x in profiles(m).items():
  lg,M=gap(x)
  if m<=64:errs.append(check(x))
  print(m,name,round(lg,9),round(M,9))
for m in [64,256,1024,4096]:
 n=m//2;base=np.r_[np.full(n,-alpha),np.full(n,alpha)];vals=[]
 for _ in range(1000):
  s=np.r_[0,np.cumsum(rng.permutation(base))];vals.append(np.max(np.maximum.accumulate(s[:-1])-s[1:]))
 print('bridge',m,np.mean(vals),np.mean(vals)/(alpha*np.sqrt(m)),np.quantile(vals,[.1,.5,.9]))
print('checks',len(errs),np.max(errs,axis=0))
rng=np.random.default_rng(20261203);de=[]
for m in [16,32,64]:
 for name,x in profiles(m).items():
  if name=='biased':continue
  t=np.ones(2*m-1);t[::2]=np.exp(x);ab=np.zeros((3,2*m),complex);ab[0,1:]=t;ab[2,:-1]=t;ab[1,[0,-1]]=1j
  rhs=np.zeros(2*m,complex);rhs[0]=-2;u=solve_banded((1,1),ab,rhs)
  # A(E)=H-EI+exp(ik)P, A'(0)=-I+.5P, rhs'(0)=i e1
  rhs=u.copy();rhs[[0,-1]]*=.5;rhs[0]+=1j;up=solve_banded((1,1),ab,rhs)
  S=np.r_[0,np.cumsum(x)];pred=2*np.sum(np.exp(2*S[:-1])+np.exp(-2*S[1:]));d=-4*np.imag(up[-1]/u[-1]);err=abs(d/pred-1);de.append(err);assert err<1e-10
  print('delay',m,name,d,err)
print('delay checks',len(de),max(de))
~~~

Physical discriminator: construct two equal-length arrays of the same calibrated masses and spring multiset, rearrange bonds while recalibrating local grounding, measure center transmission, narrowband phase derivative, internal displacement envelope and isolated splitting in a separate end-calibrated configuration. Measure dissipation and disorder rather than assuming exact balance; C, alpha, power p and sizes investigator-selected, not fundamental. No time-dependent structural self-assembly, nonlinear motion, prime spectrum, logarithmic frequency hierarchy or RH mode recovered. The logarithms here are transfer ratios and low-energy splitting statistics, not log-time Fourier lines. Same real-axis transfer value alone cannot determine the temporal spectrum, even with flux conservation. This is a decisive counterexample to that narrow premise, not to a general physical RH hypothesis; no user notification warranted.

RESUME HERE: retire fixed-endpoint transmission as sufficient for universal spectral selection. Next distinct candidate: independently generated bond-order dynamics and compare actual spectral evolution with frozen-chain prediction, only if a concrete mechanism can select an excursion statistic rather than prescribing disorder; check PCE adaptive-bond lane to avoid duplication. No further arbitrary ordering sweeps, no old project/physical gate/workflow/schedule changes.