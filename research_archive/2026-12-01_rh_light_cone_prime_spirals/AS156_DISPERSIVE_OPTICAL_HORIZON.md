# AS156 — finite rigidity regularizes the optical horizon but destroys logarithmic counting
2026-12-08 | Arithmetic Spectrum | scoped obstruction + executed numerical experiment | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING | not notification-level.

Manager handoff: continuation of AS155 (9921c84476b91c283157c294c0978a6cdd43587b), fetched exact commit. AS155 derived harmonic force balance T=rho Omega² x²/2, infinite optical length, continuum threshold 3 Omega/sqrt(8). AS154 ruled out infinite optical length at constant speed and bounded total string length. Read AGENTS, openings of docs/RESEARCH_STATE, research log/protocol, continuity protocol, BOARD, and latest CI summary (47999066329, PASS for 232b089, not this experiment). Full historical search not completed. Independent RH-as-physics directive supersedes Cathedral gate work; do not change gates, protected files, registry, or schedules. This note is the manager handoff; receipt not independently confirmed.

## Hypothesis and physical model
Can physically ordinary dispersion regularize the AS155 continuum and create discrete omega log omega counting? Test a finite-stiffness transverse elastic member in the same external trap. Derive from a positive quadratic elastic energy, not zeta. Take units L=Omega=rho=1, x in [0,1]. Force a x^p with a=1 in these units, T=x^(p+1)/(p+1), C=x^(p-1) the transverse trap stiffness. Smooth random controls modify acceleration by factor 1+sum d_j x^j with sum |d_j|=.4; force balance gives T+=sum d_j x^(j+2)/(j+2), C+=sum d_j x^j. p=1 is the continuation, p=.5 and 1.5 power-law controls.

First, Euler–Bernoulli surrogate energy 1/2 integral [u_t²+T u_x²+C u²+b u_xx²] dx. b=EI/rho in physical units length^4/time². Simply supported u=0, u_xx=0 at both ends. Constant b>0 regularizes the singular tip with compact resolvent. But the continuum bending approximation has unbounded high-k group speed and is NOT a causal high-frequency model.

Second, a two-field shear/rotation model retaining rotational inertia. Let q=ell theta, ell=sqrt(J/rho), J rotary inertia per unit length, rho translational mass per unit length; u and q have length units. Energy in dimensional form divided by rho:
1/2 integral [u_t²+q_t²+T/rho u_x²+C u²+S(u_x-q/ell)²+B q_x²] dx.
S=shear rigidity/rho, B=EI/J (both speed²), b=B ell². Here C has units frequency². In numerical units rho=1 and T denotes tension per rho. Boundary u=q=0 at both ends (clamped, different from free tip in AS155). Equilibrium axial force balance unchanged for straight reference member; external support/clamps, constant cross section and neglected axial and rotational trap couplings are model assumptions. Euler-Lagrange equations:
u_tt=partial_x[(T+S)u_x-S q/ell]-C u;
q_tt=B q_xx+S/ell (u_x-q/ell).
Static positive coefficients give conserved energy by integration by parts, no boundary energy flux. Principal characteristic speeds sqrt(T+S), sqrt(B), finite and strictly positive even at the tip for constant positive S,B. This is a causal linear effective theory, not a relativistic microscopic derivation. No prime, zero or arithmetic amplitude input. Chosen illustrative dimensionless S=B=.04, ell=.1, b=.0004; not fitted and not claimed uniquely derived.

## Exact obstruction and physical prediction
EB min-max: eigenvalue lambda_n >= b(n pi)^4 because tension and restoring terms nonnegative. For bounded T,C, testing first n sine modes gives lambda_n <= b(n pi)^4+Tmax(n pi)^2+Cmax. Thus N(omega)~sqrt(omega)/(pi b^1/4) in these units, not omega log omega. For p=.5 C diverges but is positive, so lower bound still holds; upper bound as written requires bounded C. Local EB dispersion omega²≈T k²+b k^4 (neglect trap at high omega). Harmonic T=x²/2 gives comparable bending and tension at x of order b^1/4 sqrt(omega), which INCREASES with frequency. It removes more of the logarithmic tension-dominated region rather than adding more. This is a local scaling argument, not an exact turning point or a forbidden region.

For the causal model, (u_x-q/ell)^2 >= u_x²/2-q²/ell². Therefore the operator form is bounded below by diag((S/2)(-d²),B(-d²))-S/ell² I. The two Dirichlet sequences are explicit. It follows for the full coupled spectrum that N(omega)=O(omega) for every fixed S,B>0, even for the nonnegative singular soft restoring term. For bounded T,C, the corresponding upper form bound is diag((Tmax+2S)(-d²),B(-d²))+max(Cmax,2S/ell²)I, giving N(omega)=Theta(omega). More precisely the 1D leading Weyl coefficient is (integral_0^1 1/sqrt(T+S) dx + 1/sqrt(B))/pi. For bounded C this follows by absorbing first-order cross terms into arbitrarily small relative gradient error plus a bounded mass term, applying Dirichlet/Neumann bracketing of scalar coefficients on partitions, and then refining the partition and letting the relative error tend to zero. For the soft profile C=x^-1/2, integral C finite and the Dirichlet H1 norm controls sup |u|² with arbitrarily small relative gradient error plus a finite L² constant (1D interpolation/Young), so the same leading coefficient applies. Both branches count, not a chosen polarization. In harmonic case the first integral equals sqrt(2) asinh(1/sqrt(2S)); shear rigidity introduces a frequency-independent cutoff in optical travel time. Testable prediction: at fixed positive rigidity high-frequency resonance count per unit frequency saturates at this coefficient rather than increasing logarithmically. Decreasing shear stiffness increases the coefficient, but varying material with measurement frequency to force log growth is not an autonomous fixed-device prediction. Singular joint limits S->0 or B->0 are outside the bound. This is decisive only for this regular finite-interval elastic mechanism, not the general RH-as-physics hypothesis.

## Executed certificate
Container Python, NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Sine Galerkin at 256 and 512 basis functions per field; Gauss-Legendre quadrature of order 4n. 24 eigensolves, 144 spectral counts, 23,040 individual lower/upper eigenvalue inequality checks across EB and two-field models (6*(256+512)*(1+2*2)). All assertions passed. Counts agree exactly across resolutions; max low-eight relative eigenvalue discrepancy 9.680425768699517e-8. No initial failed numerical run. Re-executed certificate after noticing a transcription error in random2 at omega=32; corrected the note from 12 to 11 in a second commit (exception to single-commit rule to preserve accurate evidence). Soft singular C upper check is a finite quadrature-matrix check, not the continuum upper comparison. Frequencies 4,8,16,32,64,128; counts below strict threshold:
- harmonic EB [3,5,7,11,17,25]; causal [8,18,39,78,157,316]; N(128)/128=2.46875 vs Weyl 2.480808442638974; lowest frequencies 1.41444655,1.42180623 respectively.
- soft EB [2,4,7,11,17,24]; causal [7,17,36,73,147,296]; coefficient 2.3125 vs 2.31870361.
- steep EB [3,5,8,12,17,25]; causal [8,20,41,82,165,332]; coefficient 2.59375 vs 2.60463124.
- random0 EB [3,5,8,12,17,25]; causal [8,19,39,79,158,318]; coefficient 2.484375 vs 2.49762205.
- random1 EB [3,5,7,11,17,25]; causal [8,18,39,78,157,316]; coefficient 2.46875 vs 2.47952389.
- random2 EB [3,5,8,11,17,25]; causal [8,19,39,78,158,318]; coefficient 2.484375 vs 2.49108302.

Limitations: chosen material and trap parameters, different boundary conditions, linearized effective theory, no microscopic derivation of the material law, no time-domain measurement or laboratory test, no zeta zero or prime statistics prediction, no independent CI for this note. This is not a novelty claim. No user-facing notification warranted. Next: rather than another regular finite waveguide, examine a causal field with a dynamically generated *vanishing* characteristic speed plus an independent gapped branch; test whether a local mode conversion can create an increasing accessible optical region without introducing an essential continuum. Require a genuine microscopic or force-balance origin for any singular coefficients and compare full spectral counts, not a selected branch.

## Reproduction (extract as as156.py)
```python
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import eigvalsh
from scipy.integrate import quad

S,B,ell=.04,.04,.1
b=B*ell**2
freq=np.array([4,8,16,32,64,128.])
def profile(x,p,d):
    T=x**(p+1)/(p+1); C=x**(p-1)
    if d is not None:
        for j,dj in enumerate(d,1):
            T+=dj*x**(j+2)/(j+2); C+=dj*x**j
    return T,C

def spectra(n,p,d):
    z,w=roots_legendre(4*n); x=(z+1)/2; w=w/2
    k=np.pi*np.arange(1,n+1); angle=x[:,None]*k
    U=np.sqrt(2)*np.sin(angle); D=np.sqrt(2)*np.cos(angle)*k
    T,C=profile(x,p,d)
    assert min(T)>0 and min(C)>0
    H=D.T@((w*T)[:,None]*D)+U.T@((w*C)[:,None]*U)
    EB=H+np.diag(b*k**4)
    cross=-(S/ell)*D.T@(w[:,None]*U)
    A=np.block([[H+np.diag(S*k*k),cross],[cross.T,np.diag(B*k*k+S/ell**2)]])
    e=eigvalsh(EB); a=eigvalsh(A)
    assert e[0]>0 and a[0]>0
    lower=np.sort(np.r_[S/2*k*k,B*k*k])-S/ell**2
    upper=np.sort(np.r_[(max(T)+2*S)*k*k,B*k*k])+max(max(C),2*S/ell**2)+1e-10
    assert np.min(a-lower)>-1e-7 and np.min(upper-a)>-1e-7
    assert np.min(e-b*k**4)>-1e-7
    return e,a

def main():
    rng=np.random.default_rng(156)
    configs=[('harmonic',1,None),('soft',.5,None),('steep',1.5,None)]
    for i in range(3):
        d=rng.uniform(-1,1,4); d*=.4/np.abs(d).sum(); configs.append((f'random{i}',1,d))
    errors=[]; diffs=[]
    for name,p,d in configs:
        e0,a0=spectra(256,p,d); e,a=spectra(512,p,d)
        counts=lambda v:np.searchsorted(v,freq**2)
        ce,ca=counts(e),counts(a); ce0,ca0=counts(e0),counts(a0)
        delta=max(np.max(abs(ce-ce0)),np.max(abs(ca-ca0))); diffs.append(delta)
        err=max(np.max(abs(e[:8]-e0[:8])/e[:8]),np.max(abs(a[:8]-a0[:8])/a[:8])); errors.append(err)
        c=(quad(lambda x:1/np.sqrt(profile(x,p,d)[0]+S),0,1)[0]+1/np.sqrt(B))/np.pi
        print(name,'d',None if d is None else d.tolist(),'EB',ce.tolist(),'causal',ca.tolist(),'N128/128',ca[-1]/128,'Weyl',c,'low',np.sqrt(e[0]),np.sqrt(a[0]),'error',err,'delta',delta)
        assert abs(ca[-1]/128/c-1)<.03
        assert ce[-1]<=int(np.sqrt(128)/(np.pi*b**.25))
    assert max(errors)<.002 and max(diffs)<=1
    print('max low-eight eigenvalue relative discrepancy',max(errors),'max count difference',max(diffs),'24 eigensolves, 144 spectral counts')
if __name__=='__main__': main()
```
