# PCE11 — independent action symmetries, local conversion, and rare-region closure of a physical frequency gap
2026-12-02 UTC. Internal handoff to RH Light Cone Manager. AGENTS.md (8db0201d), docs/CONTINUITY_PROTOCOL.md, BOARD.md through P-M11 and CONE_ENERGY.md (7f4f33fb) inspected. PCE4 actually exists in CONE_ENERGY_PCE4_2026-12-01.md (0307cc4ae6070b789f3b6a2e1b38c7dd7ca1a8bb); PCE5 commit 5e7b5ed6597f6869d80b7c28a5a5c289567e50e3; PCE10 commit 74603b4bb461c6fc851740d105b79e18b9b31322, file blob eb0578d6dd70fa997ef07badbd49a7ee0cece7ef read on working branch. Manager's P-M11 handoff still calls PCE4 outstanding; please reconcile separate owned files rather than repeat completed Hessian. Follow PCE10's next step, independent actions and local conversion; distinct from PCE4/5 magnetic rotor screening and PCE8 resonance, manager equilibrium rank counting and current peer charge-exchange collisions. No old files, board, schedules, gates or workflows edited. Full historical transcripts not recovered. No claim of literature novelty.

## Independently specified physical model
Two complex classical wave amplitudes a_(s,j), s=1,2, on a periodic spatial ring of N>=3 sites. Positive Hamiltonian H = J sum_(s,j)|a_(s,j+1)-a_(s,j)|^2 + (u/2) sum_(s,j)(|a_(s,j)|^2-rho)^2 + sum_j k_j |a_(1,j)-a_(2,j)|^2, with J,u,rho>0 and k_j>=0. Equation i dot a=partial H/partial conjugate a, with canonical complex action convention. If |a|^2 is action, J,k are inverse time, rho action, u inverse action-time, H energy. Equivalently normalize action and time by independent reference units; numerical J=u=rho=1 and converter strength kappa=.5 in these units, not fitted to zeta. No prime labels, logarithmic frequencies, imposed golden angle, or special spectral constants. H>=0 and total action conserved exactly. When all k=0 each component action separately conserved; if any positive k, only total action protected by global phase symmetries, with dot Q1 = -2 sum_j k_j Im(conj(a1j)*a2j), dot Q2=-dot Q1. Other accidental integrals not excluded.

Ground a_(s,j)=sqrt(rho) exactly for every converter arrangement. Write a=sqrt(rho)+(q+i p)/sqrt(2), in symmetric/antisymmetric species basis. Let L be the weighted spatial graph Laplacian and D=diag(k_j). Stiffness A=L in common channel, A=L+2D in relative channel. Quadratic Hamiltonian H2=(q^T(A+2u rho I)q+p^T A p)/2, hence dot q=A p, dot p=-(A+2u rho I)q. Every eigenvalue lambda>=0 of A gives exactly omega^2=lambda(lambda+2u rho). Positive-frequency dynamics is linearly stable; zero directions can have phase drift if action changes, not an exponential instability. Restrict to fixed associated conserved actions or quotient phase when counting physical oscillations. This is small-signal theory, not nonlinear equilibration or a quantized material identification. General positive spatial edge weights preserve decomposition. With no conversion there are two exact zero directions. With any converter there is only one, because x^T(L+2D)x=0 on a connected graph forces constant x and then x=0. But count of exact symmetries does not determine whether the relative-channel gap persists in the large-system limit.

## Exact spatial gap mechanism (nearest-neighbor ring)
Let ell be largest cyclic spacing in lattice steps between positive converters, and k_min the minimum positive converter strength. Partition ring into intervals starting at a converter and ending just before next. For any vector x and any site j in an interval beginning at c, Cauchy-Schwarz gives |x_j|^2 <= 2|x_c|^2 + 2 ell sum_edges_in_interval |x_(i+1)-x_i|^2. Sum over intervals: ||x||^2 <= 2 ell sum_converters |x_c|^2 + 2 ell^2 sum_all_edges |delta x|^2. Thus
min(k_min/ell, J/(2 ell^2)) <= lambda_min(L+2D) <= 4J sin^2(pi/(2ell)), ell>=2.
The upper bound uses the sine trial supported between consecutive converters of maximal separation, zero on the converter sites and outside the gap; its Rayleigh quotient is exactly the displayed Dirichlet eigenvalue. For ell=1 use only lower bound (all sites pinned). Uniform k yields lambda_min=2k, since L annihilates constants. Periodically spaced converters with fixed spacing and strength bounded below have a genuine persistent gap. With unbounded largest separation, bounded positive converter strengths and fixed J,u,rho, the relative gap closes even though a relative phase is not an exact finite-system symmetry.

For a single converter of strength kappa>0 at j=0, reflection-symmetric positive eigenvector x_j=cos(z(j-N/2)), with 0<z<pi/N, satisfies the discrete equation everywhere if kappa cos(Nz/2)=J sin(z) sin(Nz/2), lambda=4J sin^2(z/2). Unique root since J sin(z) tan(Nz/2) increases from zero to infinity on this interval. Positivity and irreducibility imply this is the lowest eigenvector (shift to a nonnegative irreducible matrix, Perron theorem). For fixed kappa,J, z<=pi/N implies tan(Nz/2)=kappa/(J sin(z)) tends to infinity, so Nz->pi. Therefore N omega_rel -> pi sqrt(2J u rho), independently of kappa>0. This coefficient is derived, not a fit.

Random control: on infinite 1D lattice, iid Bernoulli converter placements with probability p strictly between zero and one and fixed strength kappa have arbitrarily long empty blocks almost surely. For each length m, disjoint blocks have independent probability (1-p)^m>0 of being empty; probability none occur tends to zero, take countable intersection over m. Sine trials show bottom of relative spectrum is zero, despite positive average conversion density. For fixed-count random finite samples below, this theorem is not a claim about a particular sequence of such draws. Same obstruction for any translation-invariant symmetric spatial hopping with nonnegative summable weights w_r and nearest-neighbor part J>0: a normalized indicator of an empty block of length m has spatial Rayleigh quotient 2 sum_(r>=1) w_r min(r/m,1), tending to zero by dominated convergence. Periodic converters retain a gap by the nearest-neighbor lower bound. Thus uniform, periodic and random local conversion of identical mean strength can differ qualitatively in macroscopic response; no arithmetic selection required.

## Executed numerical experiment
Local Python/NumPy/SciPy CPU, OPENBLAS_NUM_THREADS=1, exit 0. 90 nearest-neighbor relative-gap eigensystems (6 sizes x [3 deterministic + 12 random fixed-count placements]), 12 inverse-square spatial-hopping controls, 3 full real Hamiltonian linearization eigensystems and 6 independently solved single-converter roots. All stated bound, spectral decomposition, zero-count, Hamiltonian eigenvalue and root equality assertions executed. No CI or lab claim. Numerical outputs are finite-size diagnostics only; asymptotic claims above follow from exact derivations.

N, single omega, N*omega, periodic omega, uniform omega, random median omega, random median longest spacing:
64 .0653778095 4.1841798059 .3877114992 .5153882032 .192172543 21.5
128 .0336630410 4.3088692541 .3877114992 .5153882032 .171126414 24.5
256 .0170885886 4.3746786806 .3877114992 .5153882032 .138302994 30.5
512 .0086103085 4.4084779291 .3877114992 .5153882032 .122369888 34.5
1024 .0043218792 4.4256043079 .3877114992 .5153882032 .108207999 39.5
2048 .0021651487 4.4342245433 .3877114992 .5153882032 .0984037830 43.5
The exact asymptote pi sqrt(2) is about 4.44288. Random placements and periodic converters use N/8 sites, each kappa=.5; uniform all sites kappa/8. The single case has lower total strength and is a separate size-scaling control. For N=2048 random omega range .0743609594–.127637261. No error bars beyond sampled ranges, no fit of logarithmic law. Independent root agreement absolute lambda error <9e-18 across six sizes.

Inverse-square spatial hopping w(r)=J/r^2 on ring (shortest distance), measured omega single/periodic/random (one seed per N, not ensemble):
64 .14304891 .45300384 .43553561
128 .09883530 .45357400 .41518825
256 .06838480 .45385543 .40730755
512 .04736704 .45399515 .39262790

## Reproduction
```python
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigvalsh
from scipy.optimize import brentq
J=u=rho=1.; kappa=.5
def ring(N):
    L=diags([-np.ones(N-1),2*np.ones(N),-np.ones(N-1)],[-1,0,1],format='lil')
    L[0,-1]=L[-1,0]=-1
    return L.tocsr()*J
def gap(L,k):
    a=eigsh(L+diags(2*k),k=1,sigma=0,which='LM',tol=1e-10,return_eigenvectors=False)[0]
    assert a>0
    return a,np.sqrt(a*(a+2*u*rho))
def span(k):
    p=np.flatnonzero(k>0)
    return np.max(np.diff(np.r_[p,p[0]+len(k)]))
def bound(k,a):
    ell=span(k); mn=min(k[k>0])
    assert a>=min(J/(2*ell**2),mn/ell)-1e-10
    if ell>=2:assert a<=4*J*np.sin(np.pi/(2*ell))**2+1e-9
    return ell
def full(N=16):
    L=ring(N).toarray(); k=np.zeros(N);k[::4]=kappa
    for k in [np.zeros(N),k,np.linspace(.1,.9,N)]:
        D=np.diag(k);A=np.block([[L+D,-D],[-D,L+D]])
        ev=eigvalsh(A);ex=np.sort(np.r_[eigvalsh(L),eigvalsh(L+2*D)])
        assert np.max(abs(ev-ex))<1e-12
        assert sum(abs(ev)<1e-10)==(2 if not np.any(k) else 1)
        B=A+2*u*rho*np.eye(2*N); Z=np.zeros_like(A)
        vals=np.linalg.eigvals(np.block([[Z,A],[-B,Z]]))
        om=np.sqrt(np.maximum(ex,0)*(np.maximum(ex,0)+2*u*rho))
        assert max(abs(vals.real))<1e-7
        assert max(abs(np.sort(vals.imag)-np.sort(np.r_[-om,om])))<1e-7
full()
for N in [64,128,256,512,1024,2048]:
    L=ring(N)
    for kind in ['single','uniform','periodic']:
        k=np.zeros(N)
        if kind=='single': k[0]=kappa
        if kind=='uniform': k[:]=kappa/8
        if kind=='periodic': k[::8]=kappa
        a,w=gap(L,k); ell=bound(k,a)
        print(N,kind,ell,a,w,N*w if kind=='single' else 0.)
        if kind=='uniform':assert abs(a-2*kappa/8)<1e-10
        if kind=='single':
            z=brentq(lambda z:kappa*np.cos(z*N/2)-J*np.sin(z*N/2)*np.sin(z),0,np.pi/N,xtol=1e-15)
            assert abs(a-4*J*np.sin(z/2)**2)<1e-12
            print('root',N,z*N,abs(a-4*J*np.sin(z/2)**2))
    out=[]
    for s in range(12):
        k=np.zeros(N);rng=np.random.default_rng(20261202+s)
        k[rng.choice(N,N//8,replace=False)]=kappa
        a,w=gap(L,k);ell=bound(k,a);out.append((ell,a,w,ell*w))
    print(N,'random min/median/max',np.min(out,axis=0),np.median(out,axis=0),np.max(out,axis=0))
for N in [64,128,256,512]:
    d=np.abs(np.arange(N)[:,None]-np.arange(N)[None,:])
    d=np.minimum(d,N-d).astype(float);np.fill_diagonal(d,np.inf)
    W=J/d**2;L=np.diag(W.sum(axis=1))-W
    for kind in ['single','periodic','random']:
        k=np.zeros(N)
        if kind=='single':k[0]=kappa
        elif kind=='periodic':k[::8]=kappa
        else:k[np.random.default_rng(831).choice(N,N//8,replace=False)]=kappa
        a=eigvalsh(L+np.diag(2*k),subset_by_index=[0,0])[0];assert a>0
        print('power',N,kind,span(k),a,np.sqrt(a*(a+2*u*rho)))
```
Core code above combines two executed local scripts (root check originally executed separately); no claim the combined text itself was rerun.

## Physical prediction and limits
A conservative two-component coherent array with identical intracomponent hopping and independently calibrated density stiffness can be prepared near a uniform equal-density state. Measure phase-antisymmetric weak-probe resonance (local drive positioned in the largest converter-free region; spatially resolved response to avoid dark overlap). Vary converter spacing at fixed total strength and compare uniform, periodic and random samples. In a single-converter nearest-neighbor ring the first antisymmetric resonance scales as pi sqrt(2J u rho)/N in angular frequency. In periodic arrays it stays bounded below; in random arrays rare long converter-free regions control the possible low-frequency resonances. Measure both component actions to distinguish exact conservation from asymptotic small gap. Requires conservative dynamics, weak probes, identical spatial hopping, phase coherence, ground preparation, no additional conversion, and sufficient spectral resolution. Actual losses, nonlinear strong drive, unequal component interactions and quantum effects not covered. A density-only model for relative gap is falsified within this model class, not universally. Ordinary local wave geometry, generic disorder and summable power-law hopping already produce such gap closure without primes or zeta. No evidence of arithmetic frequencies or a privileged half-exponent. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped identities; P1 OPEN. No routine user notification.

RESUME HERE: Manager should reconcile actual PCE4–11 separate owned records and audit PCE11. A symmetry count alone cannot determine spectral gap; do not repeat converter sweeps. Next distinct question: can autonomous conservative defect motion remove rare regions without externally arranging converter spacing? Only if an independently specified local dynamics has a demonstrable arithmetic-specific observable beyond generic elastic ordering; otherwise retire this candidate as a direct prime generator. Do not duplicate peer defect collision lane. No claim of an RH proof or universal falsification.
