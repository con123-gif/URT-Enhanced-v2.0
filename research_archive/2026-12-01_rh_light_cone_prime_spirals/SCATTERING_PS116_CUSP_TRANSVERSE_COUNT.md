# PS116 — negative logarithmic spectral correction and cutoff cancellation in a true hyperbolic horn

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact spectral asymptotic below; executed local finite-difference test. No notification-level fundamental discovery. Manager audit requested. Continuity: PS115 at 8a321e0f47f4e32776e7e04b33693d0334f7aee1 read in full (blob ff1f0f6d). Root AGENTS a45bff80, BOARD 33edf684 (tail M127 and earlier overlap matches), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary a4025c64 (prior unrelated PASS, no claim for this work). No folder AGENTS. Recovered summaries: Nov30 angular mode operator, PS33 logarithmic reflection delay, PS41 nonzero angular trapping; SC8–11 branching graph log counts, X39/X117 detector multiplicities, P-I1 Bessel quantization, P-I2 different ordinary-transverse strip count, M33 Rindler count. This run is distinct: sum over all nonzero angular channels of the actual hyperbolic Laplacian, including negative logarithmic subleading coefficient and cancellation by a moving cutoff zero channel. Old raw historical receipts not all recovered. No priority claim: hyperbolic cusp Weyl literature exists (Bonthonneau, https://arxiv.org/abs/1512.05794, abstract consulted; not using its global theorem as a premise). User's distinct project supersedes native Cathedral queue and registration; do not edit protected files.

## Exact physical model and prediction

Take metric ds²=R²(dx²+f(x)² dtheta²), theta modulo 2pi, x>=0, f=e^(-x), Dirichlet at x=0, wave speed c. Scalar wave u_tt=(c/R)² Delta_dimensionless u conserves positive field energy (kinetic plus gradient) with zero flux at the wall; x and angular momentum label dimensionless. Separate e^(ik theta), unitary radial transform v=sqrt(f)u. Spatial positive Laplacian becomes -d²/dx²+k²/f²+q''/2+(q')²/4, q=log f. For exact cusp, potential k² exp(2x)+1/4. k=0 propagating continuum starts at physical frequency c/(2R); k≠0 has discrete confined modes, each ±k counted (real sine/cosine degeneracy). Let K=Omega R/c, r=sqrt(K²-1/4). Define N_perp(K) as count with multiplicity of all transverse bound eigenfrequencies <=Omega, excluding k=0. Then

N_perp(K) = r²/2 - (r/pi) log r + O(r), r→infinity.

In particular the logarithmic correction to area Weyl term is NEGATIVE, not a positive leading count of the Riemann zeros. Its units are fixed by measured R,c, no adjustable arithmetic frequency scale. This is a bound-mode count, not a resonance count of a globally matched core. A uniform angular drive has zero overlap with all k≠0 modes by rotational symmetry, and the k=0 half-line has reflection coefficient -1 referenced at the Dirichlet wall (plane waves after unitary transform); no intrinsic positive logarithmic resonance count. A real angular drive with sine/cosine projections can separately measure the transverse count and gap. Do not identify time with arithmetic log n.

### Derivation including uniform one-dimensional counting error

For integer k>=1 and k<r, turning point a=log(r/k), p(x)=sqrt(r²-k²e^(2x)), action I_k=integral_0^a p dx. k>=r contributes zero. We need N_k=I_k/pi+O(1) uniformly, not an unverified WKB count. For r sufficiently large choose P=r^(2/3). If p(0)>P split at p=P, otherwise the whole allowed interval is short. The portion with 0<=p<=P has length at most -(1/2)log(1-P²/r²)=O(r^(-2/3)); action O(1). On that portion comparison with constant kinetic energy P² and Dirichlet/Neumann bracketing gives O(1) eigenvalues. The forbidden tail, Neumann-split at a, has no eigenvalues <=r² (strict V>r² away from endpoint). Splits change the count by O(1) using the finite number of interface conditions and min-max. On the remaining oscillatory region use y=integral_0^x p, v=p^(-1/2)w(y), where w_yy+(1+Q)w=0 and Q=3p'^2/(4p^4)-p''/(2p³). For V=k² exp(2x), p'=-V/p, p''=-2V/p-V²/p³. Thus integral |Q|dy = integral [V/p³+5V²/(4p^5)]dx <= integral_0^(r²-P²) [1/(2p³)+5V/(8p^5)]dV = O(1/P+r²/P³)=O(1). Prüfer phase for w'=d w/dy obeys theta'=1+Q sin²(theta); Dirichlet count differs from total action/pi by O(1) by Sturm oscillation. Neumann conditions change count by at most two, so all bounds uniform in k. If p(0)<=P only short/forbidden intervals remain. Turning-point equality and integer rounding affect O(1) per mode. The proof also works for finite L>=a, with an additional Dirichlet wall in forbidden tail.

I_k = r F(k/r), F(v)=log((1+sqrt(1-v²))/v)-sqrt(1-v²). Integrating via the action integral F(v)=integral_v^1 sqrt(1-u²)/u du gives integral_0^1 F(v)dv=pi/4. Write F=-log v+G(v), G=log(1+sqrt(1-v²))-sqrt(1-v²), whose derivative v/(1+sqrt(1-v²)) is bounded. Hence sum_{1<=k<=r} G(k/r)=r integral G+O(1). Stirling (floor r handles noninteger) gives sum log(r/k)=r-(1/2)log r+O(1). Therefore sum F=r pi/4-(1/2)log r+O(1). Multiplying by 2r/pi and adding the O(r) uniform counting error proves the stated coefficient. No zeta function involved.

### Cutoff and control implications

For a closed finite collar with L=log r+b, fixed b>=0, transverse counts obey the same uniform estimate; the k=0 mode count is floor(rL/pi). Adding this zero channel cancels the logarithmic deficit exactly at order r log r: total N=r²/2+O(r). The area of this moving collar differs from infinite area by O(1/r), hence its Weyl count differs by O(r) only. The positive r log r in the zero sector arises from frequency-dependent artificial end-wall position, not an independently generated spectrum of a single fixed apparatus. A fixed L has ordinary finite-collar mode counting and cannot retain that positive leading term asymptotically. Test this by varying the physical termination location and independently exciting the angular uniform sector; count with and without it. A finite experimental horn, damping and imperfect axial symmetry require separate analysis. This explicitly distinguishes the PS33 logarithmic delay and graph positive counts from the true scalar hyperbolic collar.

Robustness of the logarithmic correction: for f=e^(-x+g(x)) with g bounded smooth, q' bounded strictly negative, q'' bounded, the geometric potential is bounded, so compare eigenvalue counts with pure k²/f² at K²±B (B bounds |q''/2+q'^2/4|). The preceding uniform Prüfer argument still works: V' comparable to V and V''=O(V), so |Q|dy bounded by constants times the same integrals; the short turning region has same order length. For the phase sum at each x put M=K f(x). For M>=1,
2 sum_{k>=1} sqrt(K²-k²/f²)_+ = (pi/2) K M -K + O(K M^(-1/2)).
Proof by trapezoid on sqrt(1-u²) with grid 1/M, endpoint sqrt singularity isolated within O(1/M) of 1, interior second derivative integral O(sqrt M); trapezoid error in unscaled sum O(M^-1/2), subtract half of the zero value and include ± signs. Bounded g implies last turning point log K+O(1), integrated error O(K) because integral M^(-1/2)dx bounded up to that point. Omitted area tail O(1/K), and O(K) uniform spectral count errors. Thus N_perp(K)=(K²/2) integral f - (K/pi)log K+O(K). Same log coefficient survives bounded monotone disorder, not arithmetic selection. For the power-law control f=(1+x)^(-2), turning distance grows as sqrt K and numerics below show area deficit near constant times K^(3/2), not K log K; no exact spectral power-control asymptotic claimed here.

Physical protocol: independently measure metric profile and speed, drive separated angular sectors, compare count with area prediction A Omega²/(4pi c²) and deficit predicted above. Use two nominally equal-area profiles (baseline and power law both integral f=1) and one bounded random exponential modulation with its own independently integrated area. No fitted constants or prime inputs. Angular degeneracies must be counted, not mistaken for distinct observed peaks. Conserved energy and threshold are not sufficient to select arithmetic spectrum.

## Executed numerical certificate

Python NumPy/SciPy/Numba container. Direct second-order finite difference with symmetric tridiagonal Sturm LDL count (not action-quantized eigenvalues), 45 counts (three geometries, five K, three spacings), six length checks, six analytic-action sum checks and five moving-cutoff counts. All assertions passed. Dimensionless K=32,64,128,256,512. Finest counts at those K:
cusp 448,1898,7874,32084,129540;
power 358,1624,6988,29392,121576;
random 416,1770,7348,29988,121278.
Areas /2pi: 1,1,.937009411711893. At K=512 deficit/(K log K/pi) 1.50685 (cusp), 9.34012 (power), 1.51246 (random); O(K) terms are still sizable, not a precise numerical measurement of limiting coefficient. Power deficit/K^(3/2) .85074,.82813,.83140,.82422,.81966. Largest coarse/fine count difference 62 (cusp at 512); mid/fine maximum 16 (cusp at 512). L+2 at K256 unchanged in all three controls. Analytic-action residual (I_total-K²/2+K log K/pi)/K tends numerically to -.4873401547 at K65536 (not the full spectral O(K) coefficient). Moving-cutoff full residual /K = -.28125,-.390625,-.3046875,-.2734375,-.37109375; direct transverse count recomputed at the moving wall. Uniform channel analytic count 55,125,279,614,1342. Actual numerical K includes the 1/4 potential, except action scaling check uses r as its argument. Controls, seed, frequency window, grid spacing and cutoff padding investigator-selected, no fits. Finite difference counts are not interval-certified and numerical O(K) remainder not established by finite data; analytic proof independent. No global core scattering determinant, physical laboratory test, or independent audit yet.

Replay (executed):
~~~python
import numpy as np
from scipy.integrate import quad
from numba import njit
rng=np.random.default_rng(116)
a=rng.uniform(-.12,.12,3); b=np.array([.7,1.3,2.1]); phase=rng.uniform(0,2*np.pi,3)
def geometry(x,kind):
    if kind=='cusp': return np.exp(-x),np.zeros_like(x)+.25
    if kind=='power': return (1+x)**-2,2/(1+x)**2
    x=np.asarray(x); ang=x[...,None]*b+phase
    q=-x+np.sum(a*(np.sin(ang)-np.sin(phase)),axis=-1)
    qp=-1+np.sum(a*b*np.cos(ang),axis=-1)
    qpp=-np.sum(a*b*b*np.sin(ang),axis=-1)
    return np.exp(q),qpp/2+qp*qp/4
@njit
def count(V,W,K,h):
    total=0
    off=1/h**2
    for k in range(1,int(K)+3):
        p=1.
        for j in range(len(V)):
            d=2*off+V[j]*k*k+W[j]-K*K
            p=d if j==0 else d-off*off/p
            if abs(p)<1e-12:p=-1e-12
            if p<0:total+=2
    return total
def spectral(K,kind,res):
    L=(np.sqrt(K)+2 if kind=='power' else np.log(K)+4)
    n=int(np.ceil(L*K/res)); h=L/n; x=h*np.arange(1,n)
    f,w=geometry(x,kind)
    return count(1/f**2,w,K,h)
def action(K):
    k=np.arange(1,int(K)+1); p=k/K; z=np.sqrt(np.maximum(0,1-p*p))
    return 2*K/np.pi*np.sum(np.log((1+z)/p)-z)
print('random a phase',a,phase)
for kind in ['cusp','power','random']:
    A=quad(lambda x:float(geometry(x,kind)[0]),0,np.inf,epsabs=1e-10)[0]
    print('kind area / 2pi',kind,A)
    for K in [32,64,128,256,512]:
        ns=[spectral(K,kind,r) for r in [.12,.06,.03]]
        deficits=[A*K*K/2-n for n in ns]
        print(K,ns,'def',deficits,'log ratio',deficits[-1]/(K*np.log(K)/np.pi),'power ratio',deficits[-1]/K**1.5,'action',action(np.sqrt(K*K-.25)) if kind=='cusp' else '-')
        assert max(abs(ns[i]-ns[-1]) for i in [0,1]) < .07*K*np.log(K)+6
for K in [64,256,1024,4096,16384,65536]:
    I=action(K); print('action scaling',K,(K*K/2-I)/(K*np.log(K)/np.pi),(I-K*K/2+K*np.log(K)/np.pi)/K)
    assert abs(I-K*K/2+K*np.log(K)/np.pi)<2*K
for kind in ['cusp','power','random']:
    K=256; r=.03
    base=(np.sqrt(K)+2 if kind=='power' else np.log(K)+4)
    vals=[]
    for L in [base,base+2]:
        n=int(np.ceil(L*K/r)); h=L/n; x=h*np.arange(1,n); f,w=geometry(x,kind)
        vals.append(count(1/f**2,w,K,h))
    print('length control',kind,vals)
    assert abs(vals[0]-vals[1])<=2
for K in [32,64,128,256,512]:
    r=np.sqrt(K*K-.25); L=np.log(r)+2
    n=int(np.ceil(L*K/.03)); h=L/n; x=h*np.arange(1,n); f,w=geometry(x,'cusp'); N=count(1/f**2,w,K,h); N0=int(r*L/np.pi)
    print('moving cutoff',K,'zero',N0,'combined residual / K',(N+N0-K*K/2)/K)
    assert abs(N+N0-K*K/2)<2*K
~~~

Manager audit: check uniform action-count bracketing, bounded-disorder proof and count vs resonance distinction. No board edits. RESUME HERE: investigate actual open-core coupling to the transverse trapped modes, especially selection rules and whether measurable scattering spectral shift can retain a positive logarithmic term without a moving cutoff. Avoid claiming total count is arithmetic. Previous research and schedules unchanged.
