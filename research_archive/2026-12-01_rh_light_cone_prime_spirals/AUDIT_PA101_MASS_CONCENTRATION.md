# PA101 — 2026-12-05 — independent junction scattering audit and mass-concentration discriminator

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped theorem and local numerical certificate). P1/G1 remain OPEN. No notification warranted. This is an audit of manager M101, not a claim of a new fundamental physical law.

## Provenance / continuity
Read root AGENTS blob a45bff80, BOARD blob 07282d4107477a173224b7e65762002d57805e43 (M100/M101 tail), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (displayed leading excerpts for long Cathedral documents), prior audit PA100 commit 95d5915df7c9c409bdf5f0d1f8cc545e5a5e5db8 (file/diff tail). Unrelated Cathedral CI summary a829672c, 23:27:58Z run 47580512637, gates open; not execution of this certificate. The directory API returned empty content; no exhaustive auxiliary file inventory. Recovered conversation excerpts include 30 Nov 17:50 prime resonators with imposed p^(-1/2) and log phases, 30 Nov 18:10 group-delay observations, 1 Dec 06:14 light-cone question, 1 Dec 14:19 removable single Golden Tunnel phase, earlier passive redshifted-wave scattering and M101 summary. Those historical results are not independently replayed. No full 23 Nov–1 Dec transcripts recovered. M101 itself distinguishes discrete rational port notches from collective transmission; PA100 distinguishes detector spectral features from carrier spectra. Here the new premise is extensive concentration of side mass and the converse to M101 homogenization, not another fixed-stub count or pulse sweep. No literature novelty claimed. Explicit user separation takes precedence over Cathedral queue; no old project, registry, gates, workflows or schedules edited.

## Independent audit M101: AGREE within stated scope
Equal m,K, free side tips, rail infinite, dimensionless k in (0,pi), dispersion w²=2-2cos k. Side l has recurrence u_(j+1)+u_(j-1)=(2-w²)u_j and free end u_(l+1)=u_l. Its solution is u_j=t cos(k(l+1/2-j))/cos(k(l+1/2)). Force on junction F_l=u_1-t=t[cos k-1+sin k tan(k(l+1/2))]. At site 0, u0=t=1+r, the two rail bonds plus w²u0 give 2i sin k r, hence 2i r+B t=0, B=sum[tan(k(l+1/2))-tan(k/2)]. Thus t=2i/(2i+B), r=-B/(2i+B), transmission 4/(4+B²), reflection B²/(4+B²), total one. Phase convention matches incident exp(ikj-iwt). Pole residues of tan terms in k are -1/(l+1/2), never cancel; T extends as zero at poles even if unobservable dark states coexist. For staircase l=1,...,N, odd numerator and denominator reduce to odd numerator and denominator; any reduced fraction a/d with odd a,d, 0<a<d<=2N+1, appears for l=(d-1)/2. Pair a with d-a to get half totient(d) per odd d. Not prime-log spectra. For bounded x and k=x/M, uniform Taylor estimate B=x+O_X((max(l+1/2)/M)²) holds if max/M->0. On first interval B'>0 since each a=l+1/2>1/2 and sec² increases on [0,pi/2). B diverges at first pole. Unique first half-power B=2; convergence brackets root at x=2. M101 sign, count, compact convergence and root accepted. Its numerical pulse integrations not independently replayed. Coarse sampled spectral average is not the continuum packet integral, and observation-window deficit cannot be assigned solely to trapping (multiple changed variables).

## New physical discriminator: mass concentration is necessary and sufficient for failure of collective profile
Let positive integer stub lengths l_j, M=sum l_j, x=Mk, L=max l_j. In the lossless model the normalized low-frequency half-power point x_h depends on size concentration. Exactly, put c=x/(2M), f(l)=tan(c+xl/M)-tan(c). For 0<x<pi M/(2M+1), all arguments lie below pi/2; f(0)=0, f' increasing for l>=0, so f is superadditive by integrating f'(a+s)>=f'(s). Thus B(x/M)<=f(M). Also, on the first pole interval, tan' >=1 gives B>=x. The first B=2 crossing therefore satisfies x_h([M]) <= x_h(partition) <= 2 (if first pole <2, crossing precedes it; otherwise B at 2>=2). Since x_h([M])->atan(2), every asymptotic half-power limit lies between atan(2) and 2. These bounds are sharp; single and diffuse stubs realize endpoints. For fixed M,N, convexity of f likewise gives balanced lengths minimizing B and one long stub plus N-1 unit stubs maximizing B on their common pre-pole interval by integer transfers, with reverse ordering of first half-power roots (if first pole intervenes the earlier crossing argument still applies).

Converse: for fixed 0<x<1, all tangent arguments <=1.5x<pi/2; tan'(y)=1+tan² y>=1+y², hence
 B(x/M)-x >= (x³/(3M³)) sum[(l_j+1/2)^3-(1/2)^3] >= (x³/3)(L/M)^3.
Thus convergence to the Lorentzian 4/(4+x²) at even one fixed 0<x<1 forces B->x (positive sign), hence L/M->0. Together with M101, diffuse mass is necessary and sufficient for local collective Lorentzian convergence. Energy/momentum conservation alone does not imply it.

Finite extensive-branch theorem: suppose r fixed branches have l_i/M->a_i>0, i=1,...,r, sum a_i=A<=1, all remaining branch lengths have max/M->0. Their contribution converges to (1-A)x (the same Taylor bound, using remaining total <=M), while finite macroscopic branches contribute tan(a_i x). Thus
 B_lim(x)=(1-A)x+sum_i tan(a_i x),
 T_lim=4/(4+B_lim²)
 for each x away from macroscopic poles, uniformly on compact subsets away from those poles. At poles no convergence assertion needed for integrals. First half-power limit is the unique root B_lim=2 in (0,min_i pi/(2a_i)), by continuity and strict monotonicity; if no macroscopic branch root=2. Uniform bounds 0<=T<=1 and dominated convergence imply any fixed integrable nonnegative packet energy weight on a bounded x interval yields the corresponding limiting total scattering energy average. No zeta or prime data used. For rightgoing incoming free-rail scattering states energy weights account for group velocity when represented as flux/frequency; here w(x) is specified *energy per dx*, not displacement amplitude per dω. Thus quadrature models asymptotic scattering of an incident packet, not finite-time excitation at a junction. It does not establish asymptotic completeness for arbitrary locally initialized bound-mode components. For M large and x∈[0,4], k=x/M is within open band except the measure-zero endpoint; frequency in physical units is 2 sqrt(K/m) sin(x/(2M)). Dimensions correct.

Physical test: construct exchangeable equal-cell mechanical stubs, same total attached mass M, compare diffuse equal, power and random against one branch carrying 1/2 mass, two carrying 1/3 each, and single long branch. Measure incident/reflected/transmitted energy after separation, half-power k and integrated fraction for independently prepared packet with normalized energy weight x² exp(-x²/2) on 0<x<4. Predicted limiting x_h 2, 1.70706023, 1.82408158, 1.10714872; packet fractions .62955328, .55022126, .59111170, .48694046 respectively. These are different at fixed total side mass despite exact conservative dynamics. The packet shape and concentration fractions are experimental controls, not fitted or derived universal constants. This is conventional scattering, a specific counterexample to profile independence without diffuseness, not a broad falsification of RH as physical law. No arithmetic emerges beyond imposed integer graph.

## Executed local certificate
Container Python/NumPy/SciPy, 30 configurations (5 M sizes, 6 profiles), 144 independent forced-stub direct linear solves at random frequency samples plus 12 independently integrated direct-solve packet quadratures, exact Fraction count at five staircase sizes. All assertions passed. Max direct spectral discrepancy 4.551692356358217e-12, max packet average discrepancy 4.639622019908529e-13. M=16384: equal x_h 1.99983535, packet .62952549; power 1.99932628/.62943947; random 1.99975312/.62951161; half 1.70701097/.55020581; two 1.82406430/.59110710; single 1.10712169/.48694515. Exact count 32,116,436,1705,6743. Adaptive continuous quadrature explicitly split at poles; direct independent tridiagonal solves include physical forced endpoint rather than tangent recurrence. No certified quadrature error bound, no new time-domain pulse integrations, no laboratory validation or independent CI replay. Numeric tests do not prove convergence; above analytical estimates do. Choices of finite packet cutoff and profiles made by auditor; no claim of autonomous branch formation.

Replay of executed certificate:

~~~python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.linalg import solve_banded
from fractions import Fraction
from math import gcd,pi
rng=np.random.default_rng(10117)
def B(x,l):
    M=sum(l);k=x/M
    return np.tan(k*(np.asarray(l)+.5)).sum()-len(l)*np.tan(k/2)
def tr(x,l):return 1/(1+(B(x,l)/2)**2)
def root(l):
    M=sum(l);p=pi*M/(2*max(l)+1)
    return brentq(lambda x:B(x,l)-2,0,min(2.00001,p*(1-1e-10)),xtol=1e-13)
def alloc(M,w):
    w=np.array(w);z=(M-len(w))*w/w.sum();l=np.floor(z).astype(int)+1
    rem=M-l.sum();l[np.argsort(z%1)[-rem:]]+=1 if rem else 0
    return l
def profiles(M):
    n=int(np.sqrt(M));a=M//2
    return {'equal':alloc(M,np.ones(n)), 'power':alloc(M,np.arange(1,n+1.)**-.5), 'random':alloc(M,rng.uniform(.25,1.75,n)), 'half':np.r_[a,alloc(M-a,np.ones(n-1))], 'two':np.r_[M//3,M//3,alloc(M-2*(M//3),np.ones(n-2))], 'single':np.array([M])}
def Tlim(x,atoms):
    b=(1-sum(atoms))*x+sum(np.tan(a*x) for a in atoms)
    return 1/(1+(b/2)**2)
def limroot(atoms):return brentq(lambda x:(1-sum(atoms))*x+sum(np.tan(a*x) for a in atoms)-2,0,min(2.00001,pi/(2*max(atoms,default=.1))*(1-1e-10)))
def poles(l):
    M=sum(l);return sorted({float(Fraction(j*M,2*n+1))*pi for n in l for j in range(1,2*n+1,2) if j*pi*M/(2*n+1)<4})
def packet(f,p):
    w=lambda x:x*x*np.exp(-x*x/2)
    return quad(lambda x:f(x)*w(x),0,4,points=p,epsabs=1e-11,epsrel=1e-11,limit=500)[0]/quad(w,0,4,epsabs=1e-12)[0]
def direct(x,l):
    k=x/sum(l);w2=4*np.sin(k/2)**2;F=0.
    for n in l:
        ab=np.zeros((3,n));ab[1]=2-w2;ab[1,-1]=1-w2;ab[0,1:]=-1;ab[2,:-1]=-1
        rhs=np.zeros(n);rhs[0]=1
        F+=solve_banded((1,1),ab,rhs)[0]-1
    return 1/(1+(F/(2*np.sin(k)))**2)
at={'equal':[], 'power':[], 'random':[], 'half':[.5], 'two':[1/3,1/3], 'single':[1.]}
maxerr=0;errq=0;rows=[]
for M in [64,256,1024,4096,16384]:
    for name,l in profiles(M).items():
        assert sum(l)==M and min(l)>0
        r=root(l);rr=limroot(at[name]);p=packet(lambda x:tr(x,l),poles(l));pl=packet(lambda x:Tlim(x,at[name]),[pi*(j+.5)/a for a in at[name] for j in range(2) if pi*(j+.5)/a<4])
        assert root([M])-1e-11<=r<=2+1e-11
        if M<=256:
            for x in rng.uniform(.02,4,12):maxerr=max(maxerr,abs(tr(x,l)-direct(x,l)))
            pd=packet(lambda x:direct(x,l),poles(l));errq=max(errq,abs(pd-p))
        rows.append((M,name,r,rr,p,pl));print(M,name,'root',r,rr,'packet',p,pl)
assert maxerr<1e-8 and errq<1e-8
for M,name,r,rr,p,pl in rows:
    if M==16384:assert abs(r-rr)<.002 and abs(p-pl)<.002
for n in [8,16,32,64,128]:
    a={Fraction(j,2*l+1) for l in range(1,n+1) for j in range(1,2*l+1,2)}
    b={Fraction(j,d) for d in range(3,2*n+2,2) for j in range(1,d,2) if gcd(j,d)==1};assert a==b;print('notches',n,len(a))
print('max direct discrepancy',maxerr,'max packet direct discrepancy',errq)
~~~

## RESUME HERE / manager handoff
M101 audited and accepted. PA101 exact converse and concentrated-mass control isolate the hypothesis that must be physically generated, rather than assumed: diffuseness of the side-mass distribution. In M102 mobile-junction investigation, independently measure whether reciprocal dynamics actually redistribute mass/coupling versus merely move a resonance; compare against these fixed-topology spectral controls, retain energy ledger, and do not interpret finite-window flux differences as asymptotic trapping. If fixed graph persists, no autonomous integer/log spectrum is selected. Keep distinct manager and audit lanes; no changes to BOARD by auditor. No substantial fundamental discovery or decisive broad falsification, no notification.
