# AS153 — finite canonical field energy obstructs logarithmic mode counting from linear dynamical mass
2026-12-08 | Arithmetic Spectrum | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Exact scoped obstruction + executed finite-difference certificate. Manager handoff; not notification-level.

Preflight: root AGENTS, opening RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD and AS152 commit 2bd2747123951e65d8ce33ce2da3e4d046d7d925 read. Latest unrelated Cathedral CI run 47974038946 PASS at 03:15 UTC. Dedicated physics directive takes precedence over Cathedral queue. No physical gate, schedule, board or protected files changed. Full archive duplicate audit incomplete.

## Physical hypothesis
A self-consistent finite-energy scalar background may generate the unbounded confining mass that AS152 externally imposed. Test a canonical two-field relativistic model with Lagrangian density (in c=hbar=1 units) L=1/2 (partial phi)^2-U(phi)+1/2 (partial chi)^2-1/2 g^2 phi^2 chi^2. Both fields propagate with characteristic speed c; autonomous dynamics conserve total energy; chi=0 is an exact equilibrium sector if phi solves phi''=U'(phi). Linear probe chi then obeys -chi''+g² phi² chi=omega² chi. In 1+1 dimensions phi and chi are dimensionless in natural units, g has inverse-length units and U inverse-length²; numerical units set the characteristic length and g to one. No prime or zeta data or fit.

## General finite-energy obstruction (linear mass coupling)
Suppose U>=0 and total static field energy is finite, so B=1/2 integral |phi'|² dx < infinity. Cauchy-Schwarz gives |phi(x)-phi(0)| <= sqrt(2B|x|). For phi(0)=0, on |x|<=r=omega²/(4g² B), g² phi²<=omega²/2. Dirichlet trial functions supported in this interval give at least ceil(2r omega/(pi sqrt(2)))-1 eigenvalues strictly below omega², by min-max. For general finite phi(0), choose omega>=4g|phi(0)| and r=omega²/(32g² B); then |g phi|<=omega/2 on the interval, with an analogous cubic lower bound. B=0 means constant field, no confinement. If the spectrum is discrete, its positive-frequency count grows at least cubically, not omega log omega. If essential spectrum is present, the count of spectral states below threshold need not be a discrete count at all. This does not constrain every nonlinear mass coupling, noncanonical kinetic metric, higher-dimensional geometry or gravitational redshift.

For U=phi²/2, finite energy on R implies phi identically zero for static source-free equilibrium (solve phi''=phi). Even without equilibrium, completing the square on each half-line gives E>=|phi(x)|² for every x (H1 field decays at infinity). For a forced symmetric finite box [-L,L], phi=A cosh x has E=A² sinh(2L)/2. Keeping E=1 makes A decay exponentially; the edge amplitude tends to one. Thus the exponentially increasing profile with fixed central amplitude requires exponentially increasing stored energy. Boundary-driven controls are not closed systems unless the boundary degrees of freedom are included.

## Constructive escape from bounded field, but not from spectral obstruction
Choose U(phi)=1/2 sech²(phi), a nonnegative runaway potential. The exact static solution phi=asinh x satisfies phi'=sech(phi), hence phi''=U'(phi), and its total energy is integral dx/(1+x²)=pi. It minimizes the energy among fields with the same +/- infinity boundary behavior: E=1/2 integral (phi'-sech phi)² dx + integral sech(phi) dphi, whose boundary contribution equals pi. It is a mathematical finite-energy runaway wall, not a laboratory material prediction. Its unbounded mass g phi does give discrete confinement but the turning point (g=1) is sinh(omega), not log omega. Dirichlet trial functions on |x|<=sinh(omega-1) give N(omega)>=ceil(2 sinh(omega-1) sqrt(2omega-1)/pi)-1 for omega>1. Neumann bracketing at +/-sinh(omega), with no subthreshold exterior states and interior potential nonnegative, gives N(omega)<=1+2 omega sinh(omega)/pi. Therefore log N(omega)/omega ->1, an exact exponential rather than logarithmically corrected linear count. For the bounded kink U=1/2 (1-phi²)², phi=tanh x, E=4/3, probe mass bounded by one and extended states above the continuum threshold. These are independently defined autonomous scalar models, but potentials and coupling selected by investigator, no claim of uniqueness. Randomized and algebraic control profiles are imposed, not equilibria.

Physical discriminator: measure a static scalar field's gradient-energy budget and the wave turning-point distance versus frequency. A canonical finite-energy one-dimensional background with a linearly coupled probe cannot sustain logarithmic turning-point growth at high frequency; either continuum modes or a much larger confined count are required. The runaway-wall test gives exponential rather than logarithmic turning-point growth. This is a model-specific prediction; no experiment on nature yet.

## Executed numerical tests
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 156 finite-difference Sturm spectral counts (18 configurations at six energies except the three power controls at four energies, plus five independent dense tridiagonal cross-check configurations, three bounded boxes and one repeated gradient-bound check: 102+30+18+6=156). Five forced-box energy checks and six quadrature energy checks. All final assertions passed. Initial test failed because the power profile's E=6,7 turning points exceed the tested boxes (e.g. N(7)=2485 vs 3337); restrict this generic power control to E<=5, report the failure, retain original grid/box acceptance tolerances. Imposed exponential profile uses smaller boxes to avoid overflow; its turning points are safely inside. The cross-check was against an independent SciPy tridiagonal routine (not an independent agent or CI). Counts are numerical, not interval-certified.

| profile | frequencies | fine-grid counts (larger box) |
|---|---|---|
| runaway | 2..7 | 3,12,39,122,368,1093 |
| random 153,154,155 (each) | 2..7 | 3,12,39,122,368,1093 |
| power | 2..5 | 11,83,348,1061 |
| imposed cosh | 2..7 | 1,3,4,6,8,10 |
| bounded, L=20 | 2..7 | 22,36,49,62,75,88 |
| bounded, L=40 | 2..7 | 44,72,98,124,150,176 |
| bounded, L=80 | 2..7 | 88,144,197,249,301,353 |

Fine-grid box extension changed no confined counts; coarse-to-fine change at most one count per threshold. Runaway log ratio log(N(7)/N(6))=1.08859855. Gradient bound at frequencies 2..7: [0,1,4,8,15,24]. Numerical energy at L=1000: runaway 3.1395926542564263, bounded kink 1.3333333333333333. Forced cosh field E at A=1, L=32: 1.5587872702029042e27; at fixed E=1 center amplitude 2.5328331098188354e-14, edge amplitude 1. The exact analytical statements, not the modest finite-energy range, establish asymptotic exclusion. No zeta frequencies, no prime data, no independent CI/lab validation. No novelty priority claim; elementary variational bound applied to a specific physical candidate.

Manager handoff: linear mass from a canonical finite-energy scalar is excluded as the omega log omega confinement mechanism even for unbounded runaway fields; do not repeat fixed mass profiles. RESUME: investigate a conservative sparse wave-network with dynamically generated channel lengths or a noncanonical field metric only if its physical origin is independent of the target spectrum. Compare full mode count, mode correlations and causal transport against random and power controls. Direct manager receipt unconfirmed.

## Reproduction (extract to as153.py)
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import trapezoid
# Units c=hbar=ell=1; canonical field and probe coupling g=1.
K=np.arange(2.,8.)

def sturm(d,b,z):
    q=d[0]-z; n=int(q<0)
    for a in d[1:]:
        if abs(q)<1e-14: q=-1e-14
        q=a-z-b*b/q; n+=int(q<0)
    return n

def profile(x,kind,seed=0):
    if kind=='runaway': return np.arcsinh(x)
    if kind=='bounded': return np.tanh(x)
    if kind=='power': return x/(1+x*x)**.375
    if kind=='imposed': return np.cosh(x)
    rng=np.random.default_rng(seed); j=np.arange(1,5); a=rng.uniform(-.2,.2,4)
    return np.arcsinh(x)+np.exp(-x*x/4)*(np.sin(x[:,None]*j)@a)

def count(L,h,kind,seed=0,energies=K):
    n=round(2*L/h)-1; h=2*L/(n+1); x=-L+h*np.arange(1,n+1)
    m=profile(x,kind,seed); d=2/h**2+m*m; b=-1/h**2
    return np.array([sturm(d,b,e*e) for e in energies])

def main():
    # Analytic finite-interval equilibrium of massive canonical field.
    for L in [2,4,8,16,32]:
        raw=.5*np.sinh(2*L); A=1/np.sqrt(raw)
        edge=A*np.cosh(L)
        print('boundary',L,raw,A,edge,flush=True)
        assert abs(raw*A*A-1)<1e-14 and edge <= np.sqrt(1/np.tanh(L))+1e-12
    # Exact runaway equilibrium and bounded kink numerical energy checks.
    for L in [10,100,1000]:
        x=np.linspace(-L,L,round(2*L/.01)+1)
        e=trapezoid(1/(1+x*x),x); eb=trapezoid((1-np.tanh(x)**2)**2,x)
        assert abs(e-2*np.arctan(L))<1e-6 and abs(eb-4/3)<1e-6
        print('energy',L,e,eb,flush=True)
    # Sturm count cross-check against independent tridiagonal solver.
    for kind in ['runaway','bounded','power','imposed','random']:
        L=8.; h=.05; n=round(2*L/h)-1; x=-L+h*np.arange(1,n+1)
        d=2/h**2+profile(x,kind,153)**2; b=-1/h**2
        ev=eigh_tridiagonal(d,np.full(n-1,b),eigvals_only=True)
        assert np.array_equal(count(L,h,kind,153),[np.sum(ev<k*k) for k in K])
    # Boxes exceed the runaway classical turning point sinh(7)=548.3.
    for kind,seed in [('runaway',0),('power',0),('imposed',0),('random',153),('random',154),('random',155)]:
        energies=K[:4] if kind=='power' else K
        L,R=(12,16) if kind=='imposed' else (700,1000)
        a=count(L,.05,kind,seed,energies); b=count(L,.025,kind,seed,energies); c=count(R,.025,kind,seed,energies)
        print('spectrum',kind,seed,a.tolist(),b.tolist(),c.tolist(),'last log slope',np.log(c[-1]/c[-2]),flush=True)
        assert np.max(abs(b-c))<=1
        # Second-order dispersion error can accumulate in the long runaway well.
        assert np.max(abs(a-b)/np.maximum(1,b))<.01
    for L in [20,40,80]:
        n=count(L,.025,'bounded'); print('bounded',L,n.tolist(),flush=True)
        # Exact continuum min/max comparison 0<=m²<=1, with small grid dispersion slack.
        lo=np.floor(2*L*np.sqrt(K*K-1)/np.pi).astype(int)-1
        hi=np.floor(2*L*K/np.pi).astype(int)+2
        assert np.all((n>=lo)&(n<=hi))
    # Conservative continuum lower bound from gradient energy B<=pi/2.
    n=count(1000,.025,'runaway'); r=K*K/(2*np.pi)
    lower=np.ceil(2*r*K/(np.pi*np.sqrt(2))).astype(int)-1
    print('gradient-bound',lower.tolist(),n.tolist()); assert np.all(n>=lower)
if __name__=='__main__': main()
```
