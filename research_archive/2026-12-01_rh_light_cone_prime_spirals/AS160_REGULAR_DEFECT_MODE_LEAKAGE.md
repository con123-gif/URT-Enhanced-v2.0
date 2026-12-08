# AS160 — regular two-field defect: embedded-mode leakage and all-open no-go
2026-12-08 | Arithmetic Spectrum | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped model); not notification-level.
Manager handoff: AS159 commit c3ed56e0864fdf815b893994ae2b86e7ca80a3ec read, including its singular kinetic metric and regularization failure. AGENTS, openings of research state/log/protocol/continuity, manager BOARD and unrelated Cathedral CI 48034998671 read. Older arithmetic obligations superseded by latest user physics directive. No protected files, board, schedules or Cathedral gates edited. Historical archive duplication audit incomplete; direct manager receipt unconfirmed.

## Hypothesis
Can an exact sector symmetry hide discrete waves from a smooth, regular vacuum continuum, and does that protection survive mode conversion? Choose two real canonical fields Q=(u,v), unit principal wave speed, with conserved quadratic energy (1/2) integral (|Q_t|²+|Q_x|²+Q^T M Q) dx. In units x/L, ct/L, E=(omega L/c)^2, take M=[[1,g w],[g w,9-2 sech² x]]. Profile may arise from the previous canonical kink phi=tanh x, since sech² x=1-phi². The mass and mixing choices are investigator-selected, not universal. For |g|<=.2 and |w|<=1, M positive by diagonal dominance. Hyperbolic equations Q_tt-Q_xx+MQ=0; total energy conserved, no loss except outgoing flux from a finite region. No primes, zeta amplitudes or frequencies inserted.

At g=0 the second channel has exact normalized eigenfunction b=sech(x)/sqrt(2), squared frequency E0=8 (direct differentiation), below its own gap 9 but above first channel gap 1. This is a symmetry-separated bound state in the continuum of the full operator, not a discrete full spectrum. At small nonzero g it radiates through the first channel. The free outgoing resolvent at E=8 has imaginary kernel -cos(k(x-y))/(2k), k=sqrt(7), by solving the Helmholtz Green function and its derivative jump. Projecting onto b, the second-order self-energy g²<bw,(E-H1+i0)^(-1)wb> has imaginary part -g²|F|²/(2k), where F=integral bw exp(-ikx) dx. Hence weak coupling predicts squared-frequency spectral linewidth (FWHM) Gamma_E/g² -> |F|²/k, for F nonzero. Frequency linewidth in physical units is (c/L) Gamma_E/(2 sqrt(8)) to leading order. The width is radiation, not violation of total conservation. This is a perturbative model prediction, not a statement that all embedded eigenvalues vanish.

## Exact high-frequency obstruction
For any finite number of canonical channels on the line with constant finite asymptotic mass matrix (same on both ends for simplicity) and integrable localized matrix perturbation W, there cannot be a nonzero L² eigenfunction at squared frequency E strictly above the largest asymptotic eigenvalue. Diagonalize the asymptotic mass matrix; all k_j are then positive real. Write the ODE as a first-order system Y'=A0 Y+B(x)Y with B integrable. Conjugate by exp(A0 x), which is bounded with bounded inverse because each channel is oscillatory and k_j>0. The transformed system Z'=C(x)Z has integrable C; its fundamental matrix has an invertible limit (Gronwall applied to it and its inverse, followed by Cauchy convergence). Thus a nonzero solution has nonzero limiting oscillatory coefficients. Its position component has positive limiting mean-square spatial average (each channel sinusoidal, with the O(1) correction tending to zero), incompatible with L². This holds above all finite gaps irrespective of mixing, including a finite number of regular constraints if their reduced physical equations satisfy the same canonical hypotheses. It does not cover threshold eigenvalues, infinitely many channels, nonlocal constraints, long-range nonintegrable potentials, singular metrics or noncanonical dispersion. It rules out an unbounded discrete omega log omega spectrum in this model class, not the wider RH-as-physics hypothesis.

## Executed test
Local Python NumPy/SciPy, open lattice leads with exact outgoing self-energy; no artificial absorbing coefficient. 8 grid/profile configurations, 24 peak-width measurements, finite-box second-channel bound eigenvalue as a reference. Mesh/domain pairs (.04,16), (.02,24); g=.2,.1,.05. Controls: even, odd, generic integrable power-law, seeded oscillatory mixing. At zero coupling the exact embedded mode has zero radiation. All final assertions passed; exploratory run used a deterministic oscillatory profile before replacing it with seeded random coefficients, no acceptance threshold relaxed. Measured Gamma_E/g²:
profile | analytic | fine g=.2 | .1 | .05
even | .02930130018 | .029140237 | .029258600 | .029288265
odd | .02278990014 | .022785568 | .022789563 | .022790562
power | .02255246745 | .022422745 | .022518666 | .022542761
random | .10138335253 | .101380908 | .101399576 | .101404261

At g=.05 worst relative discrepancy from leading formula across both resolutions <0.088%; fine/coarse width coefficient agreement <0.067%. Reference E0=7.999937762707462 and 7.999984443503147, consistent with exact 8. Nonzero linewidth observed in all controls; ordinary radiation physics explains it, not arithmetic. No direct zeta comparison, time propagation measurement, physical constraint uniquely derived, or independent validation. Finite grid and cutoff, selected masses/coupling, one random seed, perturbative widths rather than proof of resonance poles. The experiment demonstrates why isolated bound branches do not generally constitute a robust all-frequency discrete physical spectrum. Next: investigate a dynamically generated unbounded sequence of independent gaps (e.g. a constrained compact internal geometry) and full rather than selected spectral density, or a genuinely nonlocal but causal constraint. Avoid re-testing finite regular channels without a new premise.

## Certificate
Extract as as160.py; run OPENBLAS_NUM_THREADS=1 python as160.py with NumPy/SciPy.
```python
import numpy as np
from scipy.linalg import solve_banded, eigh_tridiagonal
from scipy.optimize import minimize_scalar, brentq
from scipy.integrate import simpson
from scipy.special import expit
import json
# Units: c=L=1, E=omega^2. 2 canonical fields, potential diag(1,9-2sech^2 x), offdiag g*w.
# Infinite uniform lattice outgoing leads, interleaved grid; truncation of defect only.
def experiment(h,R,kind,gs):
    n=round(2*R/h)+1; x=np.linspace(-R,R,n); t=h**-2; s=1/np.cosh(x)
    rng=np.random.default_rng(160); a,b=rng.uniform(1,3,2); p,q=rng.uniform(-np.pi,np.pi,2)
    w={'even':s*s,'odd':s*s*np.tanh(x),'power':1/(1+x*x),'random':s*s*(.7*np.cos(a*x+p)+.3*np.sin(b*x+q))}[kind]
    E0, v=eigh_tridiagonal(2*t+9-2*s*s,np.full(n-1,-t),select='i',select_range=(0,0))
    E0=float(E0[0]); v=v[:,0]; src=np.zeros(2*n,complex); src[1::2]=v
    # outgoing self energy Sigma=-t z, z = decaying or outgoing root of E=m^2+2t-t(z+1/z)
    def z(E,m2):
        a=(m2+2*t-E)/(2*t)
        if a>1: return 1/(a+np.sqrt(a*a-1))
        if a<-1: return 1/(a-np.sqrt(a*a-1))
        return a+1j*np.sqrt(1-a*a)
    def spectral(E,g):
        ab=np.zeros((5,2*n),complex)
        ab[2,::2]=E-2*t-1; ab[2,1::2]=E-2*t-9+2*s*s
        ab[0,2:]=t; ab[4,:-2]=t
        ab[1,1::2]=-g*w; ab[3,::2]=-g*w
        for i,m2 in [(0,1),(1,9),(-2,1),(-1,9)]: ab[2,i]+=t*z(E,m2)
        y=solve_banded((2,2),ab,src)
        return -np.imag(np.vdot(src,y))/np.pi
    k=np.sqrt(7); F=simpson(w*s/np.sqrt(2)*np.exp(-1j*k*x),x=x); coeff=abs(F)**2/k
    out=[]
    for g in gs:
        # find peak; bracket on scale of shift and width, positive spectral peak
        opt=minimize_scalar(lambda E:-spectral(E,g),bounds=(E0-.3*g*g,E0+.3*g*g),method='bounded',options={'xatol':1e-12})
        e=opt.x; p=-opt.fun
        lo=brentq(lambda E:spectral(E,g)-p/2,e-1.5*g*g,e,xtol=1e-13)
        hi=brentq(lambda E:spectral(E,g)-p/2,e,e+1.5*g*g,xtol=1e-13)
        width=hi-lo
        out.append([g,e,width,width/g**2, width/(g*g*coeff)])
    return dict(h=h,R=R,kind=kind,E0=E0,coeff=coeff,results=out)
if __name__=='__main__':
    rows=[experiment(h,R,kind,[.2,.1,.05]) for h,R in [(.04,16),(.02,24)] for kind in ['even','odd','power','random']]
    for r in rows:
        assert abs(r['E0']-8)<1e-3
        assert abs(r['results'][-1][-1]-1)<.03,(r['kind'],r['results'])
    for a,b in zip(rows[:4],rows[4:]): assert abs(a['results'][-1][3]/b['results'][-1][3]-1)<.02
    print(json.dumps(rows,indent=2))
```
