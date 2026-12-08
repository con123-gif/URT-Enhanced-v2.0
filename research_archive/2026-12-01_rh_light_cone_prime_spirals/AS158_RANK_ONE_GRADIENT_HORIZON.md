# AS158 — rank-one gradient transmission retains a mechanical optical horizon
2026-12-08 | Arithmetic Spectrum | scoped result + executed numerical certificate | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING | not notification-level.

Manager handoff: exact AS157 archive (df021afd82963a75f9f8f4c2ffae87052a7d776f) read. AGENTS, openings of state, log, protocol, continuity, RH board and latest unrelated Cathedral CI (48016234294, PASS) read. Dedicated RH-as-physics user instruction takes precedence; no protected file, board or schedule changes. Historical archive audit incomplete, direct manager receipt unconfirmed.

## Physical hypothesis
Can derivative coupling, rather than the failed local springs of AS157, retain a vanishing characteristic speed but turn the optical continuum into discrete resonances? Two equal-density linear displacement fields u,q on 0<x<L, harmonic trap tension for u from AS155. A transmission with lever ratio g supplies a shared gradient strain q_x+g u_x (not two independently positive stiff gradients). In dimensionless L=Omega=rho=1, energy divided by rho:
E=1/2 integral [u_t²+q_t²+x² u_x²/2+B(x)(q_x+g u_x)²+u²+D q²] dx.
B>0 is a squared speed, D is a squared frequency, g dimensionless; physical coefficients scale with Omega,L as in AS157. Constant g is investigator selected, as are B=.2, D=4 and the external trap. Energy positive and conserved under clamped boundaries, using the symmetric divergence-form wave equation. Principal speeds are square roots of the eigenvalues of the gradient matrix diag(x²/2,0)+B(g,1)(g,1)^T. They are bounded; determinant B x²/2, so the slow speed vanishes linearly. No prime or zeta input.

## Exact scoped obstruction and physical crossing prediction
Rotate orthogonally to v=(u-gq)/sqrt(z), w=(gu+q)/sqrt(z), z=1+g². Then derivative energy is x²(v_x+g w_x)²/(2z)+Bz w_x². Potential is [(1+g²D)v²+2g(1-D)vw+(g²+D)w²]/z. In optical coordinate s=-log x, V=sqrt(x)v, the clamped soft diagonal is -d_s²/(2z)+T, T=(9/8+g²D)/z. The stiff branch alone has finite-interval compact resolvent. Mixed gradient form in original x is proportional to x² v_x w_x: on x<delta its absolute value is bounded by a constant times delta ||x v_x|| ||w_x||, since B bounded away from zero. For any eta>0 absorb this into eta times the soft gradient form and a small fraction of the stiff form by making delta small. Mixed potential bounded by eta||v||²+const(eta)||w||². Dirichlet/Neumann bracketing at fixed delta leaves a regular finite interval contributing O(1) at fixed frequency; the tail stiff counts remain O(1) as cutoff exp(-R) tends to zero (even with the fixed negative potential shift). Tail soft comparisons have gradient coefficients (1+/-eta)/(2z) and potentials (1+g²D)/z +/-eta. Optical Robin endpoints from Neumann change counts by at most O(1). For clamped soft endpoints the gradient contributes the constant (1+/-eta)/(8z) as well. Let R->infinity then eta->0:
N_R(omega)/R -> sqrt(2z max(omega²-T,0))/pi.
In particular the count diverges above T, not a finite discrete resonance count. Infimum of essential spectrum is T in squared-frequency units: the same bracketing lower bounds exclude essential spectrum below T (compact regular region, compact stiff form, arbitrarily small soft error), and arbitrarily many orthogonal soft trial packets on the optical tail approach T from above with w=0. This establishes noncompact resolvent, not full spectral type. Isolated subthreshold states are allowed and observed. No claim about singular g(x) or a stiffness matrix that loses the horizon.

Independent observable: if D>9/8, all finite-g asymptotic count slopes intersect exactly at omega=sqrt(D) because 2z(omega²-T)=2(D-9/8) there, independent of lever ratio and bounded positive B(x). Here omega=2 and slope=0.76328029. This is a mechanical prediction, not arithmetic universality. At fixed cutoff regular 1D high-frequency count is O(omega); no frequency-dependent cutoff arises. Power-law controls change x²/2 to x^(p+1)/(p+1) and restoring 1 to x^(p-1), from force balance. Harmonic formula is NOT a prediction for p != 1.

## Executed measurements
56 full Galerkin eigenspectra, 112 diagonal eigenspectra, 280 full count measurements, two resolutions at each of seven configurations and four optical cutoffs. Seed 158 randomized lever ratios and smooth stiff coefficients; uncoupled and two power-law controls. Initial steep p=1.1 control count guard failed (31 modes difference at R32); increased both resolutions for that control from 8R/16R to 24R/48R without relaxing guard. Final execution passed all assertions; zero count discrepancies, max relative low-eight eigenvalue discrepancy 4.582627217709321e-5. All full eigenvalues positive; clean harmonic diagonal verified against exact eigenvalues; principal submatrix interlacing checked. Count frequencies [1.5,2,3,4,5].
Clean R8 [1,6,13,18,24], R16 [1,12,25,35,46], R24 [1,18,37,52,68], R32 [1,24,49,69,90]. Clean predicted continuum threshold 1.49898339534; lowest mode converged to 1.48140217881 below threshold. Measured slopes between R8 and R32 at frequencies 2,3,4,5 [0.75,1.5,2.125,2.75], theoretical [0.76328029,1.49808685,2.13789583,2.74983635].
R32 soft p=.9 [0,5,18,30,42], steep p=1.1 [34,70,127,177,227], uncoupled [15,24,41,57,73], random0 [6,24,47,67,87], random1 [0,24,54,78,102], random2 [5,24,48,69,89]. All five harmonic configurations gave slope 0.75 at the predicted crossing omega=2, within finite count rounding of 0.76328029. No prime amplitudes, zeta modes or time-domain propagation simulated.

Limitations: ideal linear two-string transmission, imposed trap and selected constant lever and stiffness, finite resolution, no microscopic derivation or independent CI/laboratory validation. No novelty claim or RH proof; no broader falsification. Next: consider autonomous nonlinear material response with finite equilibrium energy and genuinely confining potential in optical coordinate, or move to a physically distinct mechanism if imposed-horizon models continue failing. In particular distinguish diverging mass from changing speed. No notification warranted.

## Reproducible certificate (extract as as158.py; run OPENBLAS_NUM_THREADS=1 python as158.py)
```python
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import eigvalsh
F=np.array([1.5,2,3,4,5]); B=.2; D=4.
def solve(R,n,m,p,g,b,eps=0):
    t,w=roots_legendre(8*n);s=(t+1)*R/2;w=w*R/2;x=np.exp(-s);ell=1-np.exp(-R)
    k=np.pi*np.arange(1,n+1)/R; j=np.pi*np.arange(1,m+1)/ell
    U=np.sqrt(2/R)*np.sin(s[:,None]*k)
    DU=np.sqrt(2/R)*np.cos(s[:,None]*k)*k+U/2
    Q=np.sqrt(2*x[:,None]/ell)*np.sin((x[:,None]-np.exp(-R))*j)
    Qx=np.sqrt(2*x[:,None]/ell)*np.cos((x[:,None]-np.exp(-R))*j)*j
    a=x**(p-1)/(p+1);c=x**(p-1);z=1+g*g
    bb=B*(1+sum(bi*x**i for i,bi in enumerate(b,1)))
    gram=lambda u,v,f:u.T@((w*f)[:,None]*v)
    A=gram(DU,DU,a/z+eps/x**2)+gram(U,U,(c+g*g*D)/z)
    C=gram(Qx,Qx,bb*z+x*x*a*g*g/z)+gram(Q,Q,(g*g*c+D)/z)
    K=gram(-DU,Qx,x*a*g/z)+gram(U,Q,g*(c-D)/z)
    H=np.block([[A,K],[K.T,C]])
    e=eigvalsh(H);ea=eigvalsh(A);ec=eigvalsh(C)
    assert e[0]>0 and np.max(abs(gram(Q,Q,np.ones_like(x))-np.eye(m)))<1e-9
    assert np.all(e[:n]<=ea+1e-7)
    if p==1 and eps==0:
        exact=(1/8+1+g*g*D+k*k/2)/z
        assert max(abs(ea-exact))<1e-7
    return e,np.searchsorted(e,F**2)
def main():
    rng=np.random.default_rng(158)
    cfg=[('clean',1,.8,[]),('soft',.9,.8,[]),('steep',1.1,.8,[]),('uncoupled',1,0,[])]
    for i in range(3):
        b=rng.uniform(-1,1,4);b*=.5/sum(abs(b));cfg.append((f'random{i}',1,rng.uniform(-1.5,1.5),b))
    worst=0;delta=0
    for name,p,g,b in cfg:
        rows=[]; print(name,p,g,list(b))
        for R in (8,16,24,32):
            n=(24 if p>1 else 8)*R; a,ca=solve(R,n,24,p,g,b);e,c=solve(R,2*n,48,p,g,b)
            err=max(abs(e[:8]-a[:8])/e[:8]);worst=max(worst,err);delta=max(delta,max(abs(c-ca)))
            rows.append(c);print(R,c.tolist(),np.sqrt(e[0]),err,max(abs(c-ca)))
        z=1+g*g;cut=(9/8+g*g*D)/z
        print('slopes',(rows[-1]-rows[0])/24,'prediction',np.sqrt(np.maximum(0,2*z*(F**2-cut)))/np.pi,'threshold',np.sqrt(cut))
    print('worst',worst,'delta',delta)
    assert worst<.003 and delta<=1
if __name__=='__main__':main()
```
