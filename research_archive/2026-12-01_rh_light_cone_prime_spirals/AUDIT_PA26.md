# PA26 — 2026-12-02 — independent audit of native homology trace and repeated-winding detector

Manager handoff: BOARD.md blob 8872d454d1dc5de21fbe52bef20d40681d9eb3c8, P-M25/P-M26; CERTIFICATION.md 3df578aae1d772cd3b68b63e73151621a9a0b334 C32; AGENTS.md and CONTINUITY_PROTOCOL.md (61459cfd), PA24 fetched. Current conversation corrections recovered; older full discussions and unrelated Cathedral queues not exhaustively inspected. Separate RH physics project only. No board, other specialist files, gates, workflows or schedules changed. P1 OPEN.

## M26 independent analytical audit

Use the fixed complete oriented once-punctured hyperbolic torus, curvature -1/R², dimensionless D=R² covariant Laplacian, static flat connection, and the manager's compact even g_C(t)=(1-(t/C)²)^6 inside |t|<C, zero outside. H_C(r)=integral g_C(t) exp(irt)dt. The shifted spectral parameter r=sqrt(lambda-1/4) is not the physical angular frequency (c/R)sqrt(lambda). H_C is even entire, so the imaginary branch for low modes poses no ambiguity; dropping those modes invalidates the finite propagation cancellation. Conserved physical scalar-wave energy positive for static geometry/connection, separate stationary phase scans only. The filter is postprocessing, not a newly postulated dynamics.

Support and cusp: the shifted cosine propagator has support inside the ordinary speed-one metric cone, even when D-1/4 has negative discrete eigenvalues. Equivalent inverse Abel formula k(d)=−1/(sqrt(2)pi) integral_d^C g'(t)/sqrt(cosh t−cosh d) dt. The relative quotient diagonal at phase theta and zero phase vanishes for points at depth >C/2 inside an embedded standard cusp: every loop of length <=C at that point stays inside that cusp, and thus lies in its peripheral subgroup, whose signed abelianization is zero. No cancellation of two separately divergent integrated traces is required. Sign of phase depends on deck convention; replacing h by −h has no effect on these real paired coefficients.

Orientation normalization: for primitive oriented P, length l, repeat j, L=jl, Fermi coordinate u=sinh y gives orbital integral
 l/sqrt(cosh L−1) integral_cosh L^cosh C k(arcosh v)/sqrt(v−cosh L) dv.
Substituting the inverse Abel kernel and interchanging finite integrals gives the inner beta integral pi, hence l*g_C(L)/(sqrt(2)*sqrt(cosh L−1)) = l*g_C(L)/(2 sinh(L/2)). The primitive centralizer period is l, not L. In the torsion-free group an orientation-preserving isometry reversing the axis of a hyperbolic element would be elliptic order two, excluded. Count each oriented conjugacy class once; P inverse appears separately at −h, not an extra factor two at h. Identity, peripheral and zero-h classes cancel. All coefficients at h≠0 nonnegative.

Collar sampling: a geodesic transverse crossing of a simple core must travel from one collar boundary to the other, since the signed radial geodesic equation preserves outward motion after crossing r=0 (r''=sinh r cosh r times angular speed squared, in curvature radius units). Each crossing costs >=2w; absolute algebraic intersection <= geometric crossing count; disjoint collar intervals for distinct crossings of that same core. Coincident core traversals have zero self-intersection. Thus M26's bounds and N>=2 max(M_A,M_B)+1 finite DFT exactness are sound for ideal measurements. Use exact bounds rather than floating floors near integer boundaries. The bound includes repetitions. Relative trace high-frequency estimate in M26 is asymptotic only, not a certified finite-cutoff tolerance.

Primitive onset: resolving transverse intersections of an oriented nonsimple closed geodesic and smoothing produces shorter total-length disjoint embedded loops in the same homology, with strict shortening at a crossing. Coincident resolved components can be separated by arbitrarily small perturbation; strict slack is retained. Peripheral/contractible components have zero homology. On the once-punctured torus disjoint nonperipheral essential simple components are parallel (cut along one to obtain a pair of pants); each has signed primitive class ±h0. The manager's strict minimality proof is valid. The comparison-point triple equality identifies geometry only under the independent topology/curvature assumptions, never dynamic selection.

## Extension: exact repeated-homology onset and a physical discriminant

For ANY nonzero integral h=m h0, h0 primitive, m=gcd(|h_A|,|h_B|)>0, the full ideal trace onset is exactly m*l(h0), not a logarithm of m. In the smoothing argument above the remaining parallel simple loops have signed sum m h0 and thus number >=m. The total length after smoothing is >=m*l(h0). This proves strict inequality for a nonsimple primitive orbit of that homology. For repeats j of a primitive orbit P apply the same inequality to h(P)=h/j; multiply by j. Equality only for the m-fold repeat of the unique oriented simple geodesic h0. No primitivity assumption on h itself. Bounded-length classes are finite on the fixed surface; thus for each fixed m a positive gap exists to other orbits of the same h. No uniform-in-m gap asserted.

In the isolated window m*l<C<next same-h length, the full native coefficient is exactly
 Q_(m h0)(C)= [l/(2 sinh(m*l/2))] g_C(m*l).
Define A_m = lim_(eps down to 0) Q_(m h0)(m*l*(1+eps))/g_(m*l*(1+eps))(m*l); the limit equals l/(2 sinh(m*l/2)), with no assumed knowledge of zeta. Then A_m/A_1=sinh(l/2)/sinh(m*l/2). Inverse strengths satisfy
 A_(m+1)^(-1)+A_(m-1)^(-1)=2 cosh(l/2) A_m^(-1) (m>=2).
At the symmetric comparison point l=2 acosh(3/2)=4 log(phi), the ratio is exactly 1/F_(2m), even Fibonacci numbers, because 2 cosh(l/2)=3 and the sequence of normalized inverse strengths starts 1,3 and obeys b_(m+1)=3 b_m−b_(m−1). This is a measurable golden-ratio weighting conditional on already selecting trace 3. It is not a dynamical selector, not prime frequencies, not a universal Fibonacci law; for arbitrary metric x=2 cosh(l/2) the recurrence coefficient continuously varies with x. No use of the golden angle or Euler totient. At the integer-matrix base, a conservative explicit isolation window is C between m*l and 2 acosh((tr(A^m)+1)/2), as trace lengths are discrete and equality is unique in that sector. Such windows may become exponentially narrow; no feasible noise level is assumed.

Matched primitive-length flat control, identical compact filter (not the manager's earlier heat-filter control). On a Euclidean torus with lattice V=l[[1,-1/2],[0,sqrt(3)/2]], area A=det V, the full spectrum is r_n(theta)=2pi sqrt((n+theta/(2pi))^T (V^T V)^(-1)(n+theta/(2pi))). Physical omega=c*r/R, no shift. Area differs from hyperbolic control because primitive length and 120-degree symmetry are matched, not area. Poisson summation gives exact nonzero Fourier sector Q_h(C)=A*k_flat(|Vh|), where radial inverse Fourier kernel is
 k_flat(d)=−1/pi integral_d^C g'(t)/sqrt(t²−d²) dt
 = [6 B(1/2,6)/(pi*C)] (1−d²/C²)^(11/2) for d<C, zero otherwise.
Derivation: integrating the radial kernel over the transverse Cartesian coordinate gives g(d) by Fourier inversion; invert the Euclidean Abel integral. The closed expression follows by u=sqrt(t²−d²). Thus flat onsets also multiply by m exactly. For matched relative cutoff eps, flat Q_(m h0)(m C)/Q_h0(C)=1/m, versus hyperbolic limit sinh(l/2)/sinh(m*l/2), and small-positive-eps exponents are 11/2 and 6 respectively. These are signed holonomy Fourier coefficients of the measured full filtered density, not raw wave intensity or spontaneous signal growth. Difference arises from isolated hyperbolic orbit versus flat translation family and the chosen filter. Exact onset multiplication and detector-dependent weighting are ordinary geometric consequences, not arithmetic selection. No independently reconstructed hyperbolic PDE spectrum or apparatus claimed.

Measurement: independently measure curvature and primitive period, scan static flux phases and calibrate entire spectral density (including continuum/low modes for hyperbolic case), vary compact postprocessing cutoff near successive onsets, compare normalized weights and flat control. Include source/detector response calibration and cutoff errors; static scans not a model of dynamic gauge work. Native flat source-free Maxwell action for a flat connection is zero for any metric (F=0), so these holonomy scans alone supply no reciprocal classical gauge stress. A separate non-flat source, charged matter response or specified quantum flux energy is needed to justify the manager's next geometry dynamics; not a no-go for such extra physics.

## M25/C32 audits

Independently enumerated positive mixed primitive words using separate divisor-power rejection and rotation canonicalization. 1375 words, 78 sectors, equal-homology/equal-trace unordered pairs 559 at integer base, 495 at each of three rational controls, joint survivor 495. Exactly one nonreversal survivor: AABABBAABBAB / AABABBABAABB. Transpose symmetry gives reversal equality for these symmetric generator matrices; manager's symbolic trace check for exceptional pair read, not independently rerun. No claim of all geodesics or generic marked length multiplicities. Phase average in M25 retains h equality, fixed finite Gaussian-width limit is uniform in K by absolute bound, but full measurement is M26 not tagged finite coherent sum.

C32: differentiated the Bessel norm primitive, obtaining −z K_is(z)^2, checked numerically below. At a root, decaying endpoint gives norm k² K'(k)²/2; normalized core derivative sqrt(2) k after sign choice. Fixed-support ODE dependence and overlap asymptotics correct, with potential cancellation for signed probes. Frequencies from fixed deep initial state converge to ionization threshold, while adjacent shallow-state transitions have coupling-dependent geometric ratio and vanishing strength. Full continuum and driving not certified. PA24 finite amplitude escape remains a trial upper bound for global infimum; BVP stationary solutions not global minimizers, no full-surface dynamic collapse claim.

## Executed certificate (local Python, not CI or laboratory)

Five complete flat gauge scans at two spectral cutoffs (9×9 phases, square mode index |n_i|<=12,24), seven homology sectors each: max error fine cutoff against exact continuum formula by C=1.8,2.2,3.0,4.2,6.1 respectively 7.3080e−10,1.4448e−10,4.4918e−12,1.9544e−12,3.3658e−14. These are finite numerical errors, not a universal bound. 24 independent flat Abel quadratures; six Fibonacci ratios (1,1/3,1/8,1/21,1/55,1/144); 16 trace controls (four deterministic incl. base, 12 random geometric traces) at seven harmonics, checking inverse-weight recurrence, not independent hyperbolic PDE solves. Three onset exponent comparisons at eps=.01,.001,.0001: hyperbolic 5.935642,5.993514,5.999351; flat 5.433845,5.493333,5.499333. 12 independent mpmath Bessel norm differential checks at arbitrary positive arguments, error <1e−26. M25 exact matrix enumeration independently rerun; initial cell had an accidental invalid trailing import, no outputs; corrected replay passed. All final assertions passed. Reproduction:

~~~python
import numpy as np, math, itertools, mpmath as mp
from scipy.special import jv, beta, gamma
from scipy.integrate import quad
from fractions import Fraction as F
from collections import Counter, defaultdict
l=2*np.arccosh(1.5)
V=l*np.array([[1,-.5],[0,np.sqrt(3)/2]])
Gi=np.linalg.inv(V.T@V); area=np.linalg.det(V)
def g(t,C):return max(0,1-(t/C)**2)**6
def flat(d,C):return area*6*beta(.5,6)/(np.pi*C)*max(0,1-(d/C)**2)**5.5
def H(r,C):
 z=C*r;out=np.empty_like(z);ok=z>1e-5
 out[ok]=C*np.sqrt(np.pi)*gamma(7)*(2/z[ok])**6.5*jv(6.5,z[ok])
 out[~ok]=C*beta(.5,7)*(1-z[~ok]**2/30)
 return out
def direct(C,N,M,hs):
 th=np.array(list(itertools.product(np.arange(N)/N,repeat=2)))
 modes=np.array(list(itertools.product(range(-M,M+1),repeat=2)))
 Z=[]
 for p in th:
  q=modes+p;r=2*np.pi*np.sqrt(np.einsum('...i,ij,...j->...',q,Gi,q))
  Z.append(H(r,C).sum())
 return np.exp(-2j*np.pi*th@np.array(hs).T).T@Z/len(th)
hs=[(1,0),(0,1),(1,1),(2,0),(0,2),(2,2),(3,0)]
for C in (1.8,2.2,3.,4.2,6.1):
 expected=np.array([flat(np.linalg.norm(V@h),C) for h in hs])
 a=direct(C,9,12,hs);b=direct(C,9,24,hs)
 print(C,np.max(abs(a-expected)),np.max(abs(b-expected)))
 assert np.max(abs(b-expected))<2e-9
def hyp_amp(l,m):return l/(2*np.sinh(m*l/2))
def flat_quad(d,C):
 if d>=C:return 0.
 z=np.sqrt(C*C-d*d)
 return area*12/(np.pi*C*C)*quad(lambda u:max(0,1-(d*d+u*u)/C**2)**5,0,z,epsabs=1e-14)[0]
for m in range(1,7):
 for eps in (.02,.01,.005,.002):
  C=m*l*(1+eps);assert abs(flat_quad(m*l,C)-flat(m*l,C))<1e-14
 fib=[0,1]
 for i in range(2,2*m+1):fib.append(sum(fib[-2:]))
 v=hyp_amp(l,m)/hyp_amp(l,1);assert abs(v*fib[2*m]-1)<1e-12
 print(m,v,1/m)
rng=np.random.default_rng(20261202)
for x in [2.5,3,3.5,4]+list(rng.uniform(2.1,5,12)):
 L=2*np.arccosh(x/2);u=np.array([1/hyp_amp(L,m) for m in range(1,8)])
 assert np.max(abs((u[2:]+u[:-2])/u[1:-1]-x))<1e-12
for eps in (.01,.001,.0001):
 c=l*(1+eps);d=l*(1+eps/2)
 a=hyp_amp(l,1)*g(l,c);b=hyp_amp(l,1)*g(l,d)
 print('exponent',eps,np.log(a/b)/np.log(2),np.log(flat(l,c)/flat(l,d))/np.log(2))
mp.mp.dps=30
for s in (1,2,3):
 for z in (.03,.2,1,3):
  f=lambda x:mp.re(mp.besselk(1j*s,x))
  E=lambda x:(x*x*mp.diff(f,x)**2-(x*x-s*s)*f(x)**2)/2
  assert abs(mp.diff(E,z)+z*f(z)**2)<mp.mpf('1e-26')
def canonical(w):return min(w[i:]+w[:i] for i in range(len(w)))
ws=set()
for n in range(2,14):
 for w in itertools.product('AB',repeat=n):
  if len(set(w))!=2 or w!=canonical(w):continue
  if any(n%d==0 and w==w[:d]*(n//d) for d in range(1,n)):continue
  ws.add(w)
ws=sorted(ws);hh=[(w.count('A'),w.count('B')) for w in ws]
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mats(x,q):
 C=(x*x+1)/(x*x-1);D=2*x/(x*x-1);return (x,0,0,1/x),(C*q,D,D,C/q)
def alltrace(A,B):
 da,db=[math.lcm(*(F(x).denominator for x in M)) for M in (A,B)]
 A,B=[tuple(int(x*d) for x in M) for M,d in ((A,da),(B,db))]
 out=[]
 for w,h in zip(ws,hh):
  M=(1,0,0,1)
  for c in w:M=mul(M,A if c=='A' else B)
  out.append(F(M[0]+M[3],da**h[0]*db**h[1]))
 return out
ts=[alltrace((2,1,1,1),(2,-1,-1,1))]
for a,b in [(F(5,2),F(4,5)),(F(8,3),F(3,4)),(F(13,5),F(5,8))]:ts.append(alltrace(*mats(a,b)))
def pairnum(k):return sum(n*(n-1)//2 for n in Counter(k).values())
print(len(ws),len(set(hh)),[pairnum(zip(t,hh)) for t in ts],pairnum(zip(hh,*ts)))
assert len(ws)==1375 and pairnum(zip(hh,*ts))==495
groups=defaultdict(list)
for w,key in zip(ws,zip(hh,*ts)):groups[key].append(w)
nonrev=[(u,v) for vs in groups.values() for u,v in itertools.combinations(vs,2) if canonical(u[::-1])!=v]
assert len(nonrev)==1;print(nonrev)
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for repeated-homology onset/weight identity and calibrated flat control; M26 accepted in its ideal complete-observable scope; M25 and C32 scoped audits accepted. No priority claim for classical trace or stable-norm theory. No fundamental physical discovery or decisive falsification of the general RH hypothesis; no user notification requested. Next independent audit: check native reciprocal gauge stress and holonomy work/energy budget if manager supplies dynamics; no additional marked-path sweeps. Preserve old evidence and schedules.
