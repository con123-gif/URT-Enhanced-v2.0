# C121 — full mass-weighted physical junction certificate (M117)
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite model and scoped identities; P1/G1 OPEN.
Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M117 7ab48088, OBLIGATIONS e92a3903, CERTIFICATION, C120 and synthesis M116 112e6d2f read (large records inspected in relevant portions). Latest Cathedral CI 1f9948cc, run 47661806150, predates this work. M117 is a scalar-channel counting result, not full physical matrix validation; this is its assigned independent full-network check, distinct from M116 detectors. Other historical auxiliaries not exhaustively recovered. No protected or prior files modified.

## Hypothesis and prediction
Can adding independently calibrated junction inertia change the spectrum visible at a local receiver without changing the mode-count difference from separated guides? Build m identical arms of length 4, far end fixed, discretize at h=4/J. Interior node mass h, spring stiffness 1/h, onsite stiffness h V(s). Shared node mass mu=M+m h/2, stiffness m/h+m h V(0)/2, and each first node coupled to it with stiffness matrix entry -1/h. M is additional junction mass; half cells are required for the massless continuum boundary limit, not an arbitrary zero mass row. Units: length ell, wave speed c, linear mass density rho, mass unit rho ell, spring unit rho c^2/ell, time ell/c. All masses and potentials positive. Exact conserved H=(qdot^T mass qdot+q^T K q)/2; independent physical oscillator network, no zeta input.

Mass-normalized matrix A=mass^(-1/2) K mass^(-1/2). Clamped arm matrix is its principal submatrix after deleting the shared coordinate. Cauchy interlacing gives full-minus-clamped counting difference in {0,1} at EVERY cutoff, including unequal arms, for every finite M>=0. Identical arms yield a symmetric block with central-arm entry -sqrt(m)/h before mass normalization, and m-1 clamped blocks. Central-port force/displacement susceptibility at squared frequency z is chi(z)=e0^T(K-z mass)^(-1)e0 = sum_j w_j/(lambda_j-z), with w_j=U[0,j]^2/mu. Basis-independent residues are summed within degenerate clusters. Antisymmetric modes have zero residue exactly, but nearly unresolved eigenvalues must not be assigned individual eigenvector weights numerically. Exact sum w_j=1/mu and sum w_j/lambda_j=C=(K^-1)_00, a static compliance independent of added mass. Increasing M weakly decreases every generalized eigenvalue by the min-max principle. This is a physical counterexample to inferring the receiver spectrum from mode counts.

In block form K=[[k,b^T],[b,B]], define k_eff=k-b^T B^-1 b=1/C>0. The low pole solves k-mu*lambda-b^T(B-lambda*h I)^(-1)b=0 below the smallest clamped eigenvalue. Taylor expansion gives lambda_low=k_eff/mu+O(mu^-2) as M->infinity at fixed mesh; its normalized eigenvector is concentrated at central coordinate since interior physical displacement is -(B-lambda*h I)^(-1)b times central displacement, and central mass diverges. Thus mu*w_low->1 and (w_low/lambda_low)/C->1. All other finite-network eigenvalues tend to the clamped eigenvalues by convergence of A as mu->infinity; no claim of uniformity under continuum refinement. Static force/displacement compliance remains unchanged while the lowest common-port resonance moves to zero. Measure impulse response and independent quasistatic compliance while attaching known inertial mass to the junction; expect omega_low~1/sqrt(mu*C). This is ordinary mechanics, not an emergent arithmetic spectrum. Asymmetry can remove symmetry-protected dark subspaces but localization and resolution can still obscure lines.

## Executed local certificate
81 full-network eigensolves in container Python/SciPy; 72 identical-arm models, nine unequal-arm controls; additional independent clamped/reduced eigensolves and stiffness solves. Three potentials (exp, quartic power, bounded seeded smooth random perturbation of exp), m=2,4,7, J=32,64, M=0,.5,5,500. First run rejected an absolute minimum-gap assertion >1e-8: far-localized high modes can be numerically unresolved. Replaced this incorrect numerical assumption with cluster projection comparisons at 1e-9 times largest squared frequency, rather than claiming all individual eigenvectors resolvable. Final assertions passed. Max normalized full/reduced eigenvalue discrepancy 2.85583832e-15; max summed normalized residue in resolved dark-only clusters 5.60127723e-24; max absolute cluster weight discrepancy 6.99440506e-15; max relative sum-rule residual 1.19015908e-13. Max lowest-frequency relative mesh discrepancy .00111653785 (M=0). At M=500, fine grid, mu*C*lambda_low=.99500509 to .99897920; low-pole static compliance fraction .99999035 to .99999960. For exponential m=4, lowest frequency changes from 1.91657847 to .10681569 while compliance is invariant to asserted 1e-10 relative precision. Unequal-arm controls preserve count interlacing and both sum rules; not all lines have numerically detectable residues (e.g. exp m=4, 81/125 above 1e-14 normalized weight; not a claim that others are exactly zero).
Limitations: finite aperture, linear lossless dynamics, no time stepping or lab validation, investigator-selected potentials/masses/mesh/seed/cluster threshold; mesh check only lowest M=0 frequency; exact energy identity analytic rather than trajectory receipt; no interval arithmetic, independent CI replay or continuum convergence proof. Static geometry and junction prescribed; no autonomous topology selection or logarithmic mode emergence. No fundamental RH discovery. No claim of literature novelty.

## Executed replay
~~~python
import numpy as np
from scipy.linalg import eigh, solve

def model(m,J,kind,M,asym=False):
    h=4/J; s=h*np.arange(1,J); n=J-1
    rng=np.random.default_rng(121)
    a=rng.uniform(-.04,.04,5); phase=rng.uniform(0,2*np.pi,5)
    def pot(s):
        if kind=='exp': return np.exp(2*s)
        if kind=='power': return 1+s**4
        return np.exp(2*s)+sum(ai*np.cos(k*s+pi) for k,(ai,pi) in enumerate(zip(a,phase),1))
    blocks=[]; K=np.zeros((1+m*n,1+m*n)); K[0,0]=m/h+m*h*pot(0)/2
    mass=np.full(len(K),h); mass[0]=M+m*h/2
    for j in range(m):
        B=np.diag(2/h+h*(pot(s)+(0.1*(j+1)*s/4 if asym else 0)))+np.diag(np.full(n-1,-1/h),1)+np.diag(np.full(n-1,-1/h),-1)
        sl=slice(1+j*n,1+(j+1)*n); K[sl,sl]=B; K[0,sl.start]=K[sl.start,0]=-1/h; blocks.append(B)
    A=K/np.sqrt(mass[:,None]*mass[None,:]); lam,U=eigh(A); assert lam[0]>0
    d=np.sort(np.concatenate([eigh(B/h,eigvals_only=True) for B in blocks]))
    tol=1e-9*max(lam[-1],1)
    assert np.max(lam[:-1]-d)<tol and np.max(d-lam[1:])<tol
    w=U[0]**2/mass[0]
    C=solve(K,np.eye(len(K))[:,0],assume_a='pos')[0]
    err=max(abs(w.sum()*mass[0]-1),abs(np.sum(w/lam)/C-1))
    assert err<1e-9
    if not asym:
        R=np.zeros((n+1,n+1)); R[0,0]=K[0,0];R[1:,1:]=blocks[0];R[0,1]=R[1,0]=-np.sqrt(m)/h
        rm=np.r_[mass[0],np.full(n,h)]; r,V=eigh(R/np.sqrt(rm[:,None]*rm[None,:]))
        ds=eigh(blocks[0]/h,eigvals_only=True)
        expected=np.sort(np.r_[r,np.tile(ds,m-1)])
        se=np.max(abs(lam-expected))/max(lam[-1],1)
        assert se<1e-11
        vals=np.r_[r,np.tile(ds,m-1)]; weights=np.r_[V[0]**2,np.zeros((m-1)*n)]
        order=np.argsort(vals); vals=vals[order]; weights=weights[order]
        edges=np.r_[0,np.where(np.diff(vals)>tol)[0]+1,len(vals)]
        de=pe=0.
        for lo,hi in zip(edges[:-1],edges[1:]):
            actual=np.sum(w[lo:hi])*mass[0]; target=np.sum(weights[lo:hi])
            pe=max(pe,abs(actual-target))
            if target==0: de+=actual
        assert de<1e-12 and pe<1e-8
    else: se=de=pe=np.nan
    return lam,w,C,mass[0],se,de,pe,err,d

def main():
    mx=np.zeros(4); count=0; ref=0
    for kind in ['exp','power','random']:
      for m in [2,4,7]:
        for J in [32,64]:
          rows=[model(m,J,kind,M) for M in [0,.5,5,500]];count+=len(rows)
          for z in rows: mx=np.maximum(mx,z[4:8])
          for x,y in zip(rows,rows[1:]):
            assert np.max(y[0]-x[0])<1e-8
            assert abs(x[2]/y[2]-1)<1e-10
          big=rows[-1]; low=big[0][0]*big[3]*big[2]; stat=big[1][0]/big[0][0]/big[2]
          assert abs(low-1)<.01 and stat>.99
          if J==32: coarse=rows[0][0][0]
          else:
            ref=max(ref,abs(np.sqrt(rows[0][0][0]/coarse)-1))
            print(kind,m,'w0',np.sqrt(rows[0][0][0]),'massive w0',np.sqrt(big[0][0]),'low scaled',low,'static fraction',stat)
        a=model(m,32,kind,.5,True);count+=1
        print('asym',kind,m,'positive residues >1e-14 of total',np.sum(a[1]*a[3]>1e-14),'of',len(a[0]))
    print('count',count,'max spectrum,dark,port,ledger',mx,'max lowest frequency mesh discrepancy',ref)
    assert ref<.02
if __name__=='__main__':main()
~~~

Manager handoff: M117 count and port claims confirmed independently in full mass-weighted finite network. Added mass produces a measurable low mode while retaining the count bound and exact static compliance. Use cluster rather than individual eigenvector residues for unresolved near-degeneracies. Do not infer arithmetic mode locations or autonomous junction selection. Next: certify a distinct autonomous junction candidate if manager produces one, with dynamic energy accounting and independent port rank measurement. No schedule changes. No notification.
