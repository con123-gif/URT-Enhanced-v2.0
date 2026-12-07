# AS132 — dynamic local compatibility and probe-dependent logarithmic spectra
2026-12-07. Arithmetic Spectrum lane, manager handoff. Resumes AS131 (761f06af025333069b60119239a758ff25107d3a). Read AGENTS, opening research state/log/protocol, continuity protocol and latest CI summary (prior PASS 47752817152, NOT validation of AS132). AS131 confirmed on branch. RH_BOARD.md at archive path returned 404; direct manager delivery unconfirmed. Full historical archive not audited. No prior evidence, gates or schedules changed.

## Hypothesis and result
Can dynamical internal mechanical coordinates realize the AS131 mixed-gradient dispersion without directly prescribing a plaquette spring, and can a local probe actually see the logarithmic enhancement? Take two length coordinates u,v per cell, unit mass and stiffness, periodic square lattice, local compatibility energy H=(||p_u||²+||p_v||²+||v-Dx u||²+||Dy v||²+eta||v||²)/2. Physical time unit sqrt(M/K). The v coordinate may be interpreted as a lever displacement, not an instantaneous eliminated field; the coupling requires mechanical realization. No primes, RH or zeta input. All couplings are investigator-selected, not dynamically selected.

At eta=0 the constraints admit u=f(x)+g(y), v=Dx f. Thus 2n-1 exact null directions; positive spring disorder preserves the kernel. Noether momenta for these joint shifts are conserved (not just bare u row/column momenta). Energy exactly conserved by Hamiltonian dynamics; real-space interactions finite range. With a=4sin²(kx/2), b=4sin²(ky/2), squared frequencies solve lambda²-(1+a+b+eta)lambda+a(b+eta)=0. Upper branch >=1; lower branch lambda=det/lambda_plus. At eta=0, crossing of two nodal lines yields F(w)~w log(1/w)/pi² per cell (count of positive modes divided by cells, not by 2n²); near the crossing lambda_minus~a b. Away from crossing each line contributes O(w). This is a LOW-frequency effect on a bounded band, not high-frequency RH counting. At fixed eta>0 only kx=0 line remains, and F(w)~w/pi times the uniform ky mean of sqrt((1+b+eta)/(b+eta)); ordinary independent acoustic modes in 2D instead give F~w². Neither case supplies intrinsic dimensional threshold.

New probe-dependent prediction within this model: normalized v-component of lower eigenmode q=(a-lambda_minus)/(lambda_plus-lambda_minus). Integrated squared local displacement spectral weight V(w)=mean(q * indicator(0<lambda_minus<=w²)), for uniform site average and equal masses, not the full driven response (which has frequency factors). At eta=0, near ky=0 with kx fixed, q→a/(1+a), lambda_minus~ab/(1+a). Integrating ky gives V(w)/w→mean_kx sqrt(a/(1+a))/pi = 2 atan(2)/pi² = .2243552371; near kx=0 the q=O(a) factor eliminates the logarithmic divergence. One can justify the limit by splitting the integration away from and near the nodal crossing; near crossing q=O(a), whose integral over |kx|<delta is O(w delta²)+O(w³). Thus u probe retains leading log while v probe has only linear integrated weight. At eta>0, near kx=0, q~a/(1+b+eta)², so V=O(w³). This is a discriminating observable prediction, not a claim of fundamental novelty. Related established nodal-line physics: https://doi.org/10.1103/PhysRevB.106.L081106; mechanical zero-mode engineering context https://doi.org/10.1002/advs.202511227. No exhaustive novelty review.

## Executed results
Python NumPy/SciPy container, 9 Fourier-grid cases (n=1024,2048,4096, eta=0,.1,1), 15 independent continuum quadratures, 14 real-space eigenspectra (two sizes, each clean + 3 random + 3 matched controls). At w=.04, n=4096, V/w=.221274 (1.37% below limiting coefficient); at w=.08,.16 values .2224235,.2227125. F(w) at [.01,.02,.04,.08,.16] = [.01088142,.02075839,.03930521,.07340050,.13597894]. At eta=.1 V/w at [.01,.02,.04,.08,.16] = [.0000310,.0001246,.0005020,.0020775,.0097250], approximately quadratic in w as predicted. At eta=1 corresponding [.0000022,.0000088,.0000348,.0001402,.0005713]. At low w grid errors significant; continuum independent count uses analytic cutoff in ky. For eta=0 at w=1e-5,1e-4,1e-3,.01,.1, F/w=[1.83438671,1.60108606,1.36778533,1.13447918,.90090377]; low-decade slope .10132118 agrees with 1/pi². Fixed eta=.1 gives limiting F/w=.47532180, eta=1 gives .38145793; no logarithmic enhancement. Three random K seeds in [.5,1.5] preserve exact kernel and min-max bounds for both branches. n=20 gap .08492194,.08468975,.08419625, control .09026856,.09027642,.09026073; positive counts at .3 all 76 vs 65. At n=10 controls have more positive modes below .3 (9 vs 4) because pinning lifts previously excluded zero modes, not a contradiction to ordered eigenvalue monotonicity. All programmed assertions passed. No independent CI/lab validation. No time-domain simulation in this run, no random-probe-weight validation; analytic conservation only. Generic 2D acoustic reference is analytical, not a separately simulated third lattice. Model is ideal scalar lever compatibility; no actual autonomous geometry selection, full microscopic mechanical design or arithmetic spectral comparison. The log mechanism is deliberately installed through constraints, not spontaneously selected.

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the model-specific spectral result. No fundamental discovery or decisive falsification of general RH-as-physics hypothesis. Next: test whether a physically independent geometric packing or marginal constraint process selects crossing nodal lines without engineering them, rather than installing another equivalent mixed-gradient model. Manager can independently audit probe weights and novelty. No user notification warranted.

## Reproduction
Save as as132.py and run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as132.py. Code executed in container, not CI.
```python
import numpy as np
from scipy import sparse, linalg, integrate
from math import pi,atan
# Unit masses, stiffness, lattice spacing; v and u both length coordinates.
# H = (p_u^2+p_v^2+|v-Dx u|^2+|Dy v|^2+eta|v|^2)/2.
ws=np.array([.01,.02,.04,.08,.16]); coeff=2*atan(2)/pi**2
for n in (1024,2048,4096):
    a=(4*np.sin(pi*np.arange(n)/n)**2)[:,None]; b=a.T
    for eta in (0.,.1,1.):
        tr=1+a+b+eta; det=a*(b+eta)
        gap=np.sqrt(tr*tr-4*det); hi=(tr+gap)/2; lo=det/hi
        # Lower-branch v projection: (a-lo)/(hi-lo).
        # At isolated degeneracy choose v weight 1/2; not in low window.
        q=np.divide(a-lo,gap,out=np.full_like(lo,.5),where=gap>1e-13)
        assert np.min(lo)>=0 and np.min(q)>-1e-12 and np.max(q)<1+1e-12
        F=[];V=[]
        for w in ws:
            m=(lo>0)&(lo<=w*w); F.append(m.sum()/n**2);V.append(q[m].sum()/n**2)
        print('grid',n,eta,'F',np.round(F,9),'V/w',np.round(np.array(V)/ws,7))
        if n==4096 and eta==0:
            assert abs(V[2]/ws[2]/coeff-1)<.06
        del tr,det,gap,hi,lo,q,m
# Exact continuum count from uniform kx and ky, not finite-grid fitted.
def cdf(w,eta):
    lam=w*w
    def frac(x):
        a=4*np.sin(x/2)**2
        if a<=lam:return 1.
        b=(lam*(1+a+eta)-lam*lam-a*eta)/(a-lam)
        return 2/pi*np.arcsin(np.sqrt(np.clip(b/4,0,1)))
    # transition points a where b=4 or 0; include boundaries for quadrature.
    aa=[lam,lam*(5+eta-lam)/(4+eta-lam)]
    if eta>lam:aa.append(lam*(1+eta-lam)/(eta-lam))
    pts=[2*np.arcsin(np.sqrt(x/4)) for x in aa if 0<x<4]
    return integrate.quad(frac,0,pi,points=sorted(pts),epsabs=1e-12,limit=200)[0]/pi
for eta in (0.,.1,1.):
    w=np.array([1e-5,1e-4,1e-3,.01,.1]); f=np.array([cdf(x,eta) for x in w]); print('continuum',eta,'w',w,'F/w',f/w,'decade slopes',np.diff(f/w)/np.diff(np.log(1/w)))
    if eta==0:assert abs((f[0]/w[0]-f[1]/w[1])/np.log(10)*pi**2-1)<1e-3
    else:assert abs(f[0]/w[0]-f[1]/w[1])<1e-4
# Independent real-space compatibility and random positive spring stiffness.
for n in (10,20):
    I=sparse.eye(n,format='csr'); d=sparse.csr_matrix((np.ones(n),(np.arange(n),(np.arange(n)+1)%n)),shape=(n,n))-I
    X=sparse.kron(d,I);Y=sparse.kron(I,d);J=sparse.eye(n*n);Z=sparse.csr_matrix(J.shape)
    B=sparse.bmat([[-X,J],[Z,Y]],format='csr'); P=sparse.bmat([[Z,J]],format='csr')
    ref=linalg.eigvalsh((B.T@B).toarray()); k=2*n-1
    assert np.max(abs(ref[:k]))<1e-10 and ref[k]>0
    a=4*np.sin(pi*np.arange(n)/n)**2; tr=1+a[:,None]+a[None,:]; det=a[:,None]*a[None,:]; hi=(tr+np.sqrt(tr*tr-4*det))/2
    assert np.max(abs(ref-np.sort(np.r_[hi.ravel(),(det/hi).ravel()])))<1e-10
    for seed in (17,43,89):
        rng=np.random.default_rng(seed); K=rng.uniform(.5,1.5,2*n*n)
        H=B.T@sparse.diags(K)@B
        ev=linalg.eigvalsh(H.toarray()); ctl=linalg.eigvalsh((H+.1*(P.T@P)).toarray()); assert np.max(abs(ev[:k]))<1e-10 and ev[k]>0
        assert np.max(.5*ref[k:]-ev[k:])<1e-10 and np.max(ev[k:]-1.5*ref[k:])<1e-10
        assert np.max(abs(ctl[:n]))<1e-10 and ctl[n]>0
        print('random',n,seed,'gap',np.sqrt(ev[k]),np.sqrt(ctl[n]),'counts at .3',np.sum(ev[k:]<=.09),np.sum(ctl[n:]<=.09))
print('ALL ASSERTIONS PASSED; v asymptotic slope',coeff)
```
