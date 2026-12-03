# PA33 — 2026-12-03 — independent M33 audit and transverse receiver acceptance crossover

Manager handoff (internal; no user notification). Preflight: root AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 096a9973ecb5b9393076a6e55e8b9039efe12fec through M33, AUDIT_PA32 f658052257254d3da8e7048f9c39f4a0c8e84423, AUDIT e667c91f, CERTIFICATION e585c3d9 through C39, OBLIGATIONS through I33. Recovered relevant prior conversation excerpts: SC6/8/9/11 graded strings and branching, M32/M33, earlier projected detector dark modes, and 23 Nov RH/golden interaction controls. Earlier complete transcripts, all separate specialist files and CI not exhaustively recovered. M31 and M32 already audited in PA31/32. P-I2 (unredshifted transverse gradient) and M33 (lapse-weighted transverse gradient) are distinct models. C38/C39 concern product-array readout; prior detector examples do not provide the moving angular cutoff asymptotic below. Do not claim literature priority: conventional Rindler transverse spectra have been studied, e.g. Lenz/Ohta/Yazaki https://arxiv.org/abs/1402.6142; M33 already cites the imaginary-order Bessel counting literature. Only this new separate audit note written; no protected files, prior research, schedules, gate statuses or board changed.

## M33 independent algebraic audit: accept within scope

In units c=1, the lapse N=kappa x, positive constant proper mass mu, flat spatial metric, KG action (up to constant normalization) is 1/2 int dt dx dy [N^-1 u_t²-N(u_x²+u_y²+mu²u²)]. Set s=log(x/a), Y=y/a and dimensionless tau=kappa t, g0=a mu. All common factors cancel, giving 1/2 int d tau ds dY [u_tau²-u_s²-exp(2s)(u_Y²+g0²u²)]. Restoring units g0=a m c/hbar, angular frequency relative to t is kappa w, proper angular frequency at x is c w/x. Variation gives M33's equation and its positive conserved boost energy. Multiplication by u_tau yields precisely J_s=-u_tau u_s and J_Y=-exp(2s)u_tau u_Y. No inertial-energy conservation claim for accelerated supports. The wall at s=0, periodic Y of dimensionless circumference C, g0>0 and decaying tail are essential. There is no free choice of p in actual flat Rindler: p=1; p>0 below is a separately engineered exponential-coefficient control.

Fourier decomposition gives H_j=-d²/ds²+g_j² exp(2ps), g_j²=g0²+(2pi j/C)². Real-field j>0 sine and cosine count as two independent modes, not two necessarily distinct frequencies. With z=g_j exp(ps)/p and nu=w/p the decaying solution satisfies z²u_zz+z u_z+(nu²-z²)u=0, hence K_(i nu)(z). Incoming wave exp(iws) at s→-infinity in the open comparison (not the closed cavity) has coefficient Gamma(-i nu)(g/(2p))^(i nu)/2. Reflected exp(-iws) has coefficient Gamma(i nu)(g/(2p))^(-i nu)/2. Ratio and phase derivative in M33 are correct for exp(-iw tau) convention; the derivative is a de-embedded phase delay, not a local proper-clock measurement. Analytic branch chosen by continuous unwrapping, no principal-log discontinuities. Fixed-sector large-w asymptotic and bounded-disorder min-max argument accepted; the latter cannot be applied to arbitrary unbounded/nonlocal disorder. M33 full-count Dirichlet/Neumann bracketing and summation accepted; exact projection crossover follows below with a separate uniform error argument. No claim to have independently replayed M33's original Bessel root computations.

## New result: detector acceptance changes the observed power law continuously

Define N_J(w)=sum_(|j|<=J) n_j(w), counting eigenvalues of H_j strictly below w², with multiplicity, for a complete calibrated set of orthogonal ports spanning these Fourier sectors. Assume g0,C,p fixed positive. An arbitrarily bright single port is not equivalent to this trace. Set b=2pi/C, f(x)=arcosh(1/x)-sqrt(1-x²) for 0<x<1 and f=0 for x>=1. Classical action A_j=int_0^infinity sqrt((w²-g_j² exp(2ps))_+) ds = (w/p) f(g_j/w); substitute r=sqrt(1-(g_j exp(ps)/w)²) to integrate.

Uniform estimate: bracket each sector on cells [ih,(i+1)h] by constant potentials at left and right with all Neumann or all Dirichlet cuts, respectively. Only cells with left potential <w² are relevant. The rest of the infinite tail contributes zero. For constant cell potential V and x=h sqrt((w²-V)_+)/pi, strict-below count is max(0,ceil(x)-1) for Dirichlet and ceil(x) for Neumann (including n=0 only for V<w²). Each floor error is at most 1 per active cell. Monotone rectangle approximation to the action has upper-minus-lower sum exactly h sqrt((w²-g_j²)_+); the number of active cells is <=1+log(w/g0)/(p h). Thus for all j and w>max(g0,1),
|n_j(w)-w f(g_j/w)/(pi p)| <= h w/pi +1+log(w/g0)/(p h).
Taking h=w^(-1/2) gives O(sqrt(w) log(w)) independent of j, including the turning-point region (n_j=0 if g_j>=w). It is an analytic continuum bound, not a finite-difference extrapolation.

Three distinct limits:
1. Fixed J: N_J(w) ~ (2J+1) w log(w)/(pi p), reproducing M33 at J=0.
2. J→infinity, J/w→0: uniform f(x)=log(2/x)-1+O(x²) for small x, and log g_j=log(b j)+O(j^-2) for j>=1. Sum using log(J!)=J log J-J+O(log J). Leading term N_J(w) ~ 2 J w log(w/J)/(pi p). The central j=0 contributes O(w log w), negligible since J log(w/J)/log w→infinity for any such J (split J<=sqrt(w) and J>sqrt(w)). The O(J sqrt(w) log w) bracketing error is negligible as well. In particular J=floor(w^beta) for 0<beta<1 yields N_J(w) ~ [2(1-beta)/(pi p)] w^(1+beta) log w. An observer's calibrated transverse resolution can therefore change the apparent spectral exponent without any change to the material operator.
3. b J/w→r>0: clip r at 1, since forbidden j have n_j=0. Riemann sum yields
N_J(w)/w² → C/(pi² p) int_0^r f(x) dx.
The integrable logarithmic singularity is controlled by f(g_j/w)<=log(2w/(b j)) for j>=1 and f(g0/w)=O(log w); the first eta w/b indices contribute O(eta(1+|log eta|)) after division by w. Thus no unjustified uniform limit at j=0. The total bracketing remainder O(w^(3/2) log w) is o(w²). For r=1 this independently reproduces M33's C/(4pi p).

Exact limiting accepted fraction of all modes:
F(r) = (4/pi)[r arcosh(1/r) - (r/2)sqrt(1-r²) + (1/2)arcsin(r)], 0<r<=1, F(0)=0.
Derive by integrating f'(x)=-sqrt(1-x²)/x, integration by parts. F'=4 f/pi>0 for 0<r<1, F(1)=1. This is not a linear fraction of transverse momentum range; accepting the first 10% of permitted |j| captures about 38.1535% of all modes, 25% captures 66.3573%, 50% captures 89.6070%. These ratios do not depend on g0, p or C once r is physically calibrated. The logarithm is entirely generated by the imposed spatial coefficient and receiver projection, not prime/zeta dynamics.

For a real bounded additive potential W(s) with sup norm B<g0², each sector remains positive and independent. Min-max gives n_j^0(sqrt(w²-B)) <= n_j^W(w) <= n_j^0(sqrt(w²+B)) for w²>B. Sum over THE SAME J(w) at both bounds; these displaced frequency cutoffs have relative shift O(w^-2), so all three leading asymptotics above survive. This robustness claim is not valid for a W(s,Y) mixing sectors, for unbounded disorder, or for a detector response that weights unknown intensities rather than counting calibrated independent eigenvectors.

## Local executable certificate and controls

Executed Python/NumPy/SciPy in local container (OPENBLAS_NUM_THREADS=1 python /tmp/pa33.py). Initial quadrature check failed because absolute tolerance 1e-12 was set with default relative tolerance; tightened both to 1e-12, reran from beginning, final exit 0. Seven analytic formula vs quadrature checks; 6 profiles (native p=1, two p=.5,2 power controls, three independently seeded bounded perturbations), four cutoffs w=128,512,2048,8192, five fractions r=.1,.25,.5,.75,1: 120 projected count comparisons, plus fixed-J and sqrt(w)-J comparisons. 72 separate finite-difference count comparisons at two resolutions for sparse individual sectors at w=128. All final assertions passed. The continuum upper/lower expressions are exact mathematically; their floating point evaluation is not directed-rounding certified. FD approximations with remote outer wall only cross-check, not the proof. All 120 limiting fractions happened to lie in the computed finite brackets; this is an observation, not a general guarantee. Max bracket width across all tested cutoffs .52294921875 in units of asymptotic full count. Finite intervals narrow with w; no asymptotic conclusion is inferred from the finite tests alone.

Native p=1, C=2pi, g0=1 at w=8192, brackets for N_J/(C w²/(4pi p)):
r=.1 [.37232,.38830]; .25 [.64757,.67740]; .5 [.87291,.91704]; .75 [.95645,1.00857]; 1 [.97133,1.02655].
The asymptotic predictions respectively .381534662675862, .663572554042518, .8960703221804031, .9835978564740225, 1. The finite ratio to complete count itself can be bounded by dividing lower partial count by upper full count and vice versa (not the displayed normalization). Native sqrt(w) port count divided by its leading asymptotic was bounded [1.12557,1.17047] at w=8192, reflecting slow logarithmic convergence; fixed J=2 gave [.89060,.92475]. The power and random controls reproduce the fraction law. No fit, golden geometry or zeta input.

Reproduction (as executed after correcting quadrature tolerance):
~~~python
import numpy as np
from math import pi
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal

def f(x):
    x=np.asarray(x); r=np.sqrt(np.maximum(0,1-x*x))
    return np.where(x<1,np.log((1+r)/x)-r,0)

def frac(r):
    if r<=0:return 0.
    if r>=1:return 1.
    return 4/pi*(r*np.arccosh(1/r)-.5*r*np.sqrt(1-r*r)+.5*np.arcsin(r))

def brackets(w,p,C,g0,a=0,b=0):
    B=abs(a)+abs(b); lip=abs(a)+2*abs(b)
    assert B<g0*g0
    j=np.arange(1+int(C*np.sqrt(max(0,w*w+B-g0*g0))/(2*pi)))
    g2=g0*g0+(2*pi*j/C)**2
    h=w**-.5
    L=np.log(np.sqrt(w*w+B)/g0)/p
    n=int(np.ceil(L/h))+1
    lo=np.zeros(len(j),dtype=np.int64);hi=lo.copy()
    for i in range(n):
        s=i*h; m=s+h/2
        v=a*np.sin(m)+b*np.cos(2*m)
        Vlow=g2*np.exp(2*p*s)+v-lip*h/2
        Vhigh=g2*np.exp(2*p*(s+h))+v+lip*h/2
        x=h/pi*np.sqrt(np.maximum(0,w*w-Vhigh));y=h/pi*np.sqrt(np.maximum(0,w*w-Vlow))
        lo+=np.maximum(0,np.ceil(x).astype(np.int64)-1)
        hi+=np.ceil(y).astype(np.int64)
    lo[1:]*=2;hi[1:]*=2
    return j,np.cumsum(lo),np.cumsum(hi)

def clipped(c,J):return c[min(J,len(c)-1)]

for r in [.01,.05,.1,.25,.5,.75,1.]:
    assert abs(frac(r)-4/pi*quad(lambda x:float(f(x)),0,r,epsabs=1e-12,epsrel=1e-12)[0])<1e-11
print('F fractions:',[(r,frac(r)) for r in [.05,.1,.25,.5,.75,1.]])
rng=np.random.default_rng(20261203)
profiles=[(1,2*pi,1,0,0),(.5,pi,1,0,0),(2,3*pi,2,0,0)]
profiles += [(1, rng.uniform(pi,3*pi),rng.uniform(1,2),*rng.uniform(-.15,.15,2)) for _ in range(3)]
max_gap=0.;max_dist=0.;checks=0;fd_checks=0
for p,C,g,a,b in profiles:
    prev=None
    for w in [128.,512.,2048.,8192.]:
        j,lo,hi=brackets(w,p,C,g,a,b)
        assert np.all(lo<=hi)
        A=C*w*w/(4*pi*p)
        if w==128:
            L=np.log(np.sqrt(w*w+abs(a)+abs(b))/g)/p+1/p
            for jj in sorted(set([0,1,len(j)//4,len(j)//2,3*len(j)//4,len(j)-1])):
                l=(lo[jj]-(lo[jj-1] if jj else 0))/(1 if jj==0 else 2)
                u=(hi[jj]-(hi[jj-1] if jj else 0))/(1 if jj==0 else 2)
                counts=[]
                for N in [4095,8191]:
                    h=L/(N+1);s=h*np.arange(1,N+1)
                    V=(g*g+(2*pi*jj/C)**2)*np.exp(2*p*s)+a*np.sin(s)+b*np.cos(2*s)
                    lam=eigh_tridiagonal(2/h**2+V,np.full(N-1,-1/h**2),select='v',select_range=(0,w*w),eigvals_only=True)
                    counts.append(len(lam));assert l<=len(lam)<=u;fd_checks+=1
                assert abs(counts[0]-counts[1])<=1
        row=[]
        for r in [.1,.25,.5,.75,1.]:
            J=int(r*C*w/(2*pi));L=clipped(lo,J)/A;U=clipped(hi,J)/A
            pred=frac(r);dist=max(L-pred,pred-U,0.)
            if w==8192.:assert dist<.02
            max_dist=max(max_dist,dist);max_gap=max(max_gap,U-L);checks+=1
            row.append((r,round(L,5),round(U,5)))
        J=int(w**.5);aJ=2*J*w*np.log(w/J)/(pi*p)
        beta=(clipped(lo,J)/aJ,clipped(hi,J)/aJ)
        fixed=(clipped(lo,2)/(5*w*np.log(w)/(pi*p)),clipped(hi,2)/(5*w*np.log(w)/(pi*p)))
        if w==8192.: assert beta[0]>.7 and beta[1]<1.4 and fixed[0]>.6 and fixed[1]<1.4
        if p==1 and C==2*pi or w==8192.:print('p,C,g,a,b,w',p,C,g,a,b,w,'intervals',row,'sqrtJ norm',beta,'J2 norm',fixed)
print('projection checks',checks,'FD checks',fd_checks,'max interval width',max_gap,'max limiting fraction distance outside intervals',max_dist)
~~~

Physical test: use the same calibrated conservative periodic-transverse waveguide throughout; keep mass, geometry and lapse/material coefficients fixed. Independently excite and detect Fourier sine/cosine channels at a common frequency reference, resolving radial resonances and counting multiplicities, then impose nested acceptance cuts J=constant, J~sqrt(w), or J=floor(r C w/(2pi)). No frequency fitted to zeta. Compare measured cumulative count ratios and their uncertainty to F and finite action brackets; compare power-profile and bounded-disorder controls. A failure after calibrating modal completeness, transverse mode separation, outer wall, dispersion, finite detection time and driver work falsifies this specified model/receiver prediction, not RH. A finite physical cavity cannot reproduce the infinite-wall high-frequency limit without extending the forbidden tail beyond its turning points; material short-distance cutoff is likewise an independent limitation. This is an analytic acceptance-control result, not laboratory verification or a mechanism for prime selection.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped audit and projection law. M33 accepted, stronger concrete discriminator available for integration: distinguish apparent projected counting exponent from invariant full modal dynamics. P1/G1 OPEN. Generic controls reproduce the new law; no substantial fundamental discovery or decisive broad falsification warranting notification. RESUME HERE: M33 audited; manager should retire fixed-background accelerated/graded passive propagation as autonomous arithmetic selector and independently audit forthcoming moving-boundary stress/energy exchange, including support work and adiabatic versus actual energy conservation. Avoid duplicated M33 or product-array sweeps.
