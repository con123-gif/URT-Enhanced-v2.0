# AS157 — local mode conversion shifts a mechanical horizon threshold but does not discretize it
2026-12-08 | Arithmetic Spectrum | scoped exact obstruction and executed numerical certificate | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING | not notification-level.

Manager handoff: continuation of AS156 (8206ea289aa459e3f687cf0c9ee5585f58f9f43b) and AS155 (9921c84476b91c283157c294c0978a6cdd43587b), exact archive notes read. AS155: harmonic trap force balance yields T/rho=Omega² x²/2 and optical continuum threshold 3 Omega/sqrt(8). AS156: positive uniform shear/rotation stiffness removes horizon but yields linear full counting, not omega log omega. AGENTS, openings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL and BOARD read. Latest unrelated Cathedral CI PASS 48007828742, b280364; not evidence for this run. Dedicated independent RH-as-physics instructions take precedence over Cathedral gate work. Historical archive audit incomplete; no protected file, gate, board or schedule changes. This note is the handoff, direct receipt not confirmed.

## Physical hypothesis
Can a mechanically generated vanishing propagation speed survive coupling to an independent gapped, ordinary causal field while becoming discretely confined? Consider two parallel ideal transverse strings with equal mass density rho, linear local springs between them, one in the AS155 harmonic external force and one maintained at regular tension rho B by external supports. An independent restoring field of strength D produces the second gap. The transverse coupling does not change the straight equilibrium. Energy divided by rho:
E=1/2 integral [u_t²+q_t²+T(x)/rho u_x²+C(x)u²+B q_x²+D q²+h(x)(u-q)²] dx.
T/rho is speed², B is speed², C,D,h are frequency²; fields u,q have length units. Harmonic case T/rho=Omega² x²/2, C=Omega². Equations u_tt=partial_x[(T/rho)u_x]-Cu-h(u-q), q_tt=B q_xx-Dq+h(u-q). Conserved positive energy by integration by parts for clamped endpoints, and the ideal limit by the positive Friedrichs energy evolution. Principal speeds sqrt(T/rho), sqrt(B), finite, with the first approaching zero at the tip; local coupling is not a nonlocal jump. This is a causal effective mechanical theory, not a microscopic or relativistic derivation. L=Omega=rho=1; choose B=.2,D=4,h0=.5, independent illustrative values, not fitted. Physical frequency is Omega times dimensionless frequency. No zeta or prime inputs.

## Exact obstruction
On x in (0,1), s=-log x and U=sqrt(x)u, the harmonic soft-string diagonal in the full system is A=-1/2 d_s²+9/8+h0. The second diagonal Cq=-B d_x²+D+h0 on the regular finite interval with Dirichlet conditions has compact resolvent. The coupling V is bounded self-adjoint off-diagonal multiplication by -h0 (with the unitary transform on the first coordinate). More generally h(x) positive bounded, approaching h0 at the tip, and smooth harmonic-force perturbations used below yield coefficients a(s)->1/2 and potential ->9/8+h0. For these smooth profiles a, a' and potential converge exponentially, so tail wave packets provide all lambda>=9/8+h0 in essential spectrum, while finite-interval compactness and tail form lower bound exclude essential spectrum below it. This is a statement about the soft diagonal only. For full H=H0+V with H0=diag(A,Cq), let R0=(H0-z)^(-1) with z nonreal. Each off-diagonal block of R0 V R0 contains the compact regular-string resolvent. Thus R-R0=-(I+R0 V)^(-1) R0 V R0 is compact. Essential spectrum is unchanged (self-adjoint resolvent compactness criterion): [9/8+h0,infinity) in frequency², i.e. threshold sqrt(9/8+h0) in frequency. This does not exclude isolated bound states below threshold, embedded states, or specify full spectral type. Coupling cannot turn the entire spectrum into discrete modes. In units, threshold²=9 Omega²/8+h0_phys. The optical continuum survives even though the regular string alone is compact and gapped.

Finite cutoff x=exp(-R), clamped both strings, gives exact clean soft-diagonal frequencies²=9/8+h0+(n pi/R)²/2. At fixed frequency w above threshold, full count satisfies N_R(w)/R -> sqrt(2(w²-9/8-h0))/pi. Justification: bound the cross form by eta||U||²+hmax²/eta||q||² for arbitrary eta>0. The two bounding diagonal forms have soft potentials shifted by +/-eta and regular string shifted by fixed +/-hmax²/eta; regular count O(1) uniformly as R grows. The clean soft count is explicit. Smooth random profiles have the same count per R by Dirichlet/Neumann bracketing at a fixed large s, where a and potential are within arbitrarily small errors of limiting constants; the initial finite interval contributes O(1). Let R->infinity, then errors and eta->0. Testable prediction: the number of modes within a fixed frequency band above threshold grows with logarithm of inverse physical tip cutoff, not a finite discrete omega log omega counting in the ideal device. At fixed cutoff, full regular 1D operator has O(w) high-frequency counting. No frequency-dependent cutoff is derived. The squared threshold shift is the local coupling spring stiffness per mass, not an arithmetic universal constant.

## Executed results
Container Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Six profiles (harmonic, power law p=.9 and 1.1, three independently randomized smooth acceleration and spring profiles). Four optical cutoffs R=8,16,24,32; two sine Galerkin resolutions (12R and 24R soft basis; 32 and 64 regular basis). 48 full coupled eigenspectra, 96 diagonal reference eigenspectra (bare soft and spring-shifted soft), 720 distinct count values (5 thresholds x 3 spectra x 48 configurations). All assertions passed first run. 0 count differences across resolutions; max low-eight relative eigenvalue discrepancy 8.935798311104007e-6; max regular-basis overlap error 2.553793501751022e-12. Each full spectrum checked against nonnegative spring min-max and principal submatrix counts. Clean shifted diagonal checked against exact eigenvalues. No simulation of actual zeta frequencies or time-domain propagation claimed.

Counts in full model, thresholds [1.4,2,3,4,5]:
harmonic R8 [2,5,10,15,20], R16 [4,11,20,29,37], R24 [6,16,30,42,55], R32 [8,22,40,56,72].
soft R8 [0,3,8,12,16], R16 [0,4,12,19,25], R24 [0,4,14,22,30], R32 [0,4,14,23,33].
steep R8 [3,7,13,19,25], R16 [10,19,32,45,58], R24 [22,38,62,85,108], R32 [40,65,105,144,182].
random0 matches harmonic except R24 fourth count=43; random1 and random2 match harmonic counts. All harmonic/random R32 lowest frequency ~1.2765–1.2767 vs predicted threshold 1.2747548784; harmonic R8 lowest 1.3016616368. Soft R32 lowest 1.4454392645, steep R32 0.7529951376. Measured clean count slopes from R8 to R32 at frequencies 2,3,4,5: [0.70833333,1.25,1.70833333,2.16666667], asymptotic prediction [0.69374031,1.22249231,1.70674662,2.17641111]. R32 N(5)/R clean and randomized 2.25, soft 1.03125, steep 5.6875. Power-law profiles independently set by force balance T/rho=x^(p+1)/(p+1), C=x^(p-1) in units sqrt(a L^(p-1)); random harmonic force d coefficients integrated as in AS155. All control parameters and seed below.

Limitations: externally imposed trap and supports, investigator-selected B,D,h and control amplitudes, ideal linear strings and singular horizon, finite Galerkin cutoff, no laboratory test or independent CI of this note. At very small x real material and small-displacement approximations may fail. Bounded *local spring* mixing is tested, not arbitrary derivative couplings, nonlinear or gravitational dynamics. No prime/zeta spectrum or RH proof. Not a novelty claim. No notification warranted. Next: test a dynamical constraint which couples gradients without lifting the zero characteristic eigenvalue, or an autonomous singular stiffness with finite equilibrium energy; distinguish a true trapping mass from a change of coordinate or finite cutoff.

## Reproducible certificate (extract as as157.py)
```python
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import eigvalsh
B,D,g0=.2,4.,.5
freq=np.array([1.4,2.,3.,4.,5.])
Rs=(8,16,24,32)

def model(R,n,m,p,d,g):
    z,w=roots_legendre(8*n); s=(z+1)*R/2; w=w*R/2
    x=np.exp(-s); eps=np.exp(-R); ell=1-eps
    k=np.pi*np.arange(1,n+1)/R
    U=np.sqrt(2/R)*np.sin(s[:,None]*k)
    DU=np.sqrt(2/R)*np.cos(s[:,None]*k)*k+U/2
    j=np.pi*np.arange(1,m+1)/ell
    Q=np.sqrt(2*x[:,None]/ell)*np.sin((x[:,None]-eps)*j)
    a=x**(p-1)/(p+1); c=x**(p-1); h=np.full_like(x,g0)
    if d is not None:
        for i,di in enumerate(d,1):
            a+=di*x**i/(i+2); c+=di*x**i
    if g is not None:
        for i,gi in enumerate(g,1): h+=g0*gi*x**i
    assert min(a)>0 and min(c)>0 and min(h)>0
    overlap=np.max(abs(Q.T@(w[:,None]*Q)-np.eye(m)))
    assert overlap<1e-9,overlap
    A=DU.T@((w*a)[:,None]*DU)+U.T@((w*(c+h))[:,None]*U)
    C=np.diag(B*j*j+D)+Q.T@((w*h)[:,None]*Q)
    K=-U.T@((w*h)[:,None]*Q)
    H=np.block([[A,K],[K.T,C]])
    bareA=A-U.T@((w*h)[:,None]*U)
    bareC=np.diag(B*j*j+D)
    bare=np.sort(np.r_[eigvalsh(bareA),np.diag(bareC)])
    E=eigvalsh(H); Esoft=eigvalsh(A)
    assert E[0]>0
    assert min(E-bare)>-1e-7 and max(E-bare)<2*max(h)+1e-7
    counts=lambda a:np.searchsorted(a,freq**2)
    assert np.all(counts(E)>=counts(Esoft))
    assert np.all(counts(E)<=counts(bare))
    if p==1 and d is None and g is None:
        exact=9/8+g0+k*k/2
        assert max(abs(Esoft-exact))<1e-7
    return E,counts(E),counts(Esoft),counts(bare),overlap

def main():
    rng=np.random.default_rng(157)
    cfg=[('harmonic',1,None,None),('soft',.9,None,None),('steep',1.1,None,None)]
    for i in range(3):
        d=rng.uniform(-1,1,4);d*=.35/sum(abs(d));g=rng.uniform(-1,1,4);g*=.6/sum(abs(g));cfg.append((f'random{i}',1,d,g))
    worst=0; diff=0; maxov=0
    for name,p,d,g in cfg:
        print(name,'d',None if d is None else d.tolist(),'g',None if g is None else g.tolist())
        rows=[]
        for R in Rs:
            n=12*R; m=32
            e0,c0,s0,b0,o0=model(R,n,m,p,d,g)
            e,c,s,b,o=model(R,2*n,2*m,p,d,g)
            err=max(abs(e[:8]-e0[:8])/e[:8]);worst=max(worst,err);diff=max(diff,max(abs(c-c0)));maxov=max(maxov,o,o0)
            rows.append(c)
            print(R,'full',c.tolist(),'softblock',s.tolist(),'bare',b.tolist(),'lowest',np.sqrt(e[0]),'err',err,'delta',max(abs(c-c0)))
        rows=np.array(rows)
        print('N5/R at R32',rows[-1,-1]/32,'slope N(2,3,4,5)',(rows[-1,1:]-rows[0,1:])/24)
    print('harmonic predicted slopes',np.sqrt(2*(freq**2-9/8-g0))/np.pi)
    print('max low-eight relative discrepancy',worst,'max count delta',diff,'max q overlap error',maxov)
    assert worst<.003 and diff<=1
if __name__=='__main__': main()
```
