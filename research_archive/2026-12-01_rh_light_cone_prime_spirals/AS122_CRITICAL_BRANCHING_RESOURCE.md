# AS122 — Critical branching wave spectrum and physical resource test (2026-12-06)

Arithmetic Spectrum lane / RH Light Cone Manager handoff. Continue AS121 b9ea0a7018b7485d86a8bc5c7ac0845296414058. AGENTS and opening portions of research state, log, protocol, continuity checked on newtons-cathedral, head observed 5d9e2aa5d54db6efe3fc8018dbeead2ec08c9fd4. Prior-work ledger: A6-P AUDIT_PHYSICS_A6_TREE_FLUX.md establishes discrete tree flux dilution and symmetric root-drive darkness; SPIRAL_PHYSICS_QUANTUM_GRAPH_2026-12-01.md establishes delay-network orbit counts and conservation, not continuum metric-tree counting. AS116/117 selected angular channels and detector weights; AS121 fixed finite dielectric stack linear counting. Archive filenames searched for tree/graph/hierarchy/network; exhaustive historical content not checked. No Cathedral gate or existing note modified. Shared research note is the manager handoff; no direct manager delivery confirmed.

Hypothesis: a recursively growing conservative continuum wave network can generate k log k spectral counting without arithmetic inputs. Choose identical tension T and linear mass density mu on every string edge, wave speed c=sqrt(T/mu), stem length l0. Binary branching with generation j length l0*r^j and multiplicity 2^j, j=0,...,J-1. Continuity and sum of outward derivatives zero at interior nodes; Dirichlet root and all terminal nodes. Energy integral (mu*u_t^2+T*u_x^2)/2 conserved, since vertex fluxes cancel. Dimensionless k=omega*l0/c and times c*t/l0. Compare r=.4,.5,.6, inverse golden ratio, and three independent per-generation length jitter controls on r=.5 (uniform factors [.7,1.3], same factor for every edge within generation). No prime or zeta input. Geometry and branching rate are specified, not dynamically generated.

Exact model derivation: automorphism symmetry decomposes modes into one radial chain beginning at j=0, and antisymmetric sibling chain modes beginning at j>=1 with multiplicity 2^(j-1). Each has Dirichlet endpoints, continuous u and derivative divided by 2 at successive junctions (weighted string impedance). With phase arg(u'/k+i*u), advance k*l per edge; at vertex add atan2(.5*sin(q)*cos(q), sin(q)^2+.5*cos(q)^2). Sturm counting gives floor(q/pi). Sum with multiplicities for full count N; the root-driven count R is the j=0 sector only, because antisymmetric sectors vanish identically on the stem. Sum of sector counts without multiplicities gives upper bound on distinct frequencies, not exact distinct counts. Root excitation means a symmetric boundary drive or source on stem; no measured detector response or line strengths.

Tail bound: for radial coordinate x measured from tail cut, weight w(x) nondecreasing, terminal u(L)=0, Cauchy-Schwarz yields w(x)|u(x)|² <= (L-x) integral_x^L w|u'|². Integrate to obtain norm² <= L²/2 energy form, also for Neumann at cut. The same estimate applies to each antisymmetric sector. Choose first M with k*sum_(j>=M) l_j/l0 < sqrt(2). Tail has no eigenvalues <= k even with Neumann decoupling. Dirichlet/Neumann bracketing of remaining edges yields sum_(j<M) 2^j floor(k*r^j/pi) <= N <= that sum + sum_(j<M)2^j. At r=.5, M=log2(k)+O(1) and hence N=k log(k)/(pi log 2)+O(k), in truncations deep enough and corresponding Dirichlet-at-ends infinite limit. For r<.5, finite total length and ordinary linear Weyl law. r>.5 gives power-law scale rather than a unique log enhancement (literature: log-periodic coefficient). The marginal relation 2r=1 balances edge lengths per generation, NOT a fundamental energy threshold. Total string mass=mu*l0*J at criticality: fixed root-to-leaf propagation time approaches 2*l0/c while total mass diverges. Holding total length fixed instead by scaling all lengths by 1/J changes physical frequency scale; fixed finite J always has linear large-k counting. No finite-resource infinite-limit claim beyond this.

Distinct-frequency upper asymptotic: apply the same tail cut to each active radial sector, then Neumann bracket its remaining individual intervals, giving at most k/pi times its path length + number of intervals. Summing j<M gives O(k)+O(log²k)=O(k) because sum of geometric radial path lengths is finite. Thus even where multiplicity-weighted count is k log k, distinct frequencies and root-visible frequencies grow at most linearly. This is a model-specific discriminator, not a claim that RH requires all zeros simple or a general exclusion of trees with broken symmetry. The known full-count phenomenon is explicitly documented by M. Solomyak, On the spectrum of the Laplacian on regular metric trees, Waves Random Media 14 (2004), Example 6.1, p. S167, https://doi.org/10.1088/0959-7174/14/1/017 (source page visually checked: https://www.math.ucdavis.edu/~saito/data/LapEig/naimark-regular-metrictree.pdf). No novelty claimed.

Executed Python/NumPy/SciPy in local container, 7 profiles x 11 k values, depth 32 vs 28 (all 77 N and R counts agreed), 77 independent bracketing assertions, 7 fixed-length depth-16 comparisons, explicit full-tree FEM at depth 4 for two meshes and five test frequencies. First coarse FEM mesh h=.025 missed one mode at k=32.137 (36 vs 37); finer h=.0125,.00625 both matched all counts [3,6,17,24,37], no threshold relaxation. All final assertions passed. Counts are numerical phase-floor evaluations (not interval arithmetic certification); frequency grid 2^4,...,2^14 plus .137. At k=16384.137:

profile | full N | root R | distinct upper | root fraction | N/(k log(k)/(pi log2)) | fixed16 length=1 N
sub .4 | 23523 | 8691 | 14479 | .369468 | .322174 | 4529
critical .5 | 73983 | 10430 | 20850 | .140978 | 1.013281 | 3320
super .6 | 836926 | 13038 | 32580 | .015578 | 11.462648 | 1683
golden .618... | 1560761 | 13653 | 35727 | .008748 | 21.376387 | 1504
jitter17 | 71317 | 10904 | 20436 | .152895 | .976767 | 3126
jitter43 | 70272 | 9947 | 19272 | .141550 | .962454 | 3310
jitter89 | 77981 | 11144 | 22095 | .142907 | 1.068038 | 3128

Critical full counts across grid [21,53,126,293,667,1497,3320,7292,15888,34384,73983]; root [9,20,40,81,162,325,651,1303,2607,5215,10430]; root fraction drops from .428571 to .140978. Critical largest-k bracket [65089,97856] at M=15. At fixed total length 1 and depth16, count 3320 compared to unscaled critical count 73983 (not a like-for-like root length). Finite four-point log slopes near upper cutoff sub 1.0364, critical 1.1143, super 1.4426, golden 1.4761, jitter 1.1051–1.1625; these are descriptive and not asymptotic exponent estimates with confidence intervals.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact model statements, numerical evidence for finite tests. Limitations: imposed symmetric binary geometry, constant wave speed/linear density, ideal zero-size junctions, Dirichlet leaves, infinite mass needed for exact critical asymptotic, random controls preserve symmetry, only three seeds, no detector backreaction, no measured propagation or independent lab/CI validation. The user requested physics discovery; this is known mathematical wave physics with an explicit physically discriminating resource and visibility check, not a substantial new fundamental discovery. No notification warranted. No RH proof or prime statistics emerged. Next: symmetry-breaking local junction interactions in a finite resource network, track distinct frequencies and source-weighted density without assuming a critical geometry; avoid repeating known regular-tree asymptotics.

Reproduction: Python 3 / NumPy / SciPy; print full results JSON. Actual code executed below.

~~~python
import numpy as np
from scipy.linalg import eigh
import json

def lengths(J,r,seed=None):
    a=r**np.arange(J,dtype=float)
    if seed is not None: a*=np.random.default_rng(seed).uniform(.7,1.3,J)
    return a

def counts(k,a):
    k=np.atleast_1d(k); J=len(a); sectors=[]
    for j in range(J):
        q=k*a[j]
        for d in a[j+1:]:
            s,c=np.sin(q),np.cos(q)
            q=q+np.arctan2(.5*s*c,s*s+.5*c*c)+k*d
        sectors.append(np.floor(q/np.pi).astype(np.int64))
    s=np.array(sectors)
    mult=np.array([1]+[2**(j-1) for j in range(1,J)],dtype=np.int64)
    return mult@s,s[0],s

def fem(a,h):
    # Full binary tree, root and all leaves Dirichlet; standard consistent-mass FEM.
    K=np.zeros((1,1)); edges=[]; frontier=[0]; n=1
    for j,l in enumerate(a):
        nxt=[]
        for v in frontier:
            for _ in range(1 if j==0 else 2):
                m=int(np.ceil(l/h)); prev=v
                for _ in range(m):
                    edges.append((prev,n,l/m)); prev=n; n+=1
                nxt.append(prev)
        frontier=nxt
    K=np.zeros((n,n)); M=K.copy()
    for i,j,d in edges:
        ix=np.ix_([i,j],[i,j]); K[ix]+=np.array([[1,-1],[-1,1]])/d; M[ix]+=d*np.array([[2,1],[1,2]])/6
    keep=np.setdiff1d(np.arange(n),[0]+frontier)
    return np.sqrt(eigh(K[np.ix_(keep,keep)],M[np.ix_(keep,keep)],eigvals_only=True))

def run():
    ks=2.**np.arange(4,15)+.137; rows=[]
    for label,r,seed in [('sub',.4,None),('critical',.5,None),('super',.6,None),('golden',(5**.5-1)/2,None)]+[(f'jitter{s}',.5,s) for s in (17,43,89)]:
        a=lengths(32,r,seed); N,R,S=counts(ks,a); N2,R2,_=counts(ks,a[:28]);
        assert np.all(N==N2) and np.all(R==R2)
        assert np.all(np.diff(N)>=0)
        # Edge Dirichlet/Neumann bracketing after cut at first tail with k*tail length < sqrt(2).
        # All remaining subtrees have no low eigenvalues by weighted radial Poincare.
        bounds=[]
        for k,n in zip(ks,N):
            M=next((j for j in range(len(a)+1) if k*sum(a[j:])<np.sqrt(2)),len(a))
            x=k*a[:M]/np.pi; w=2**np.arange(M,dtype=np.int64)
            lo=int(w@np.floor(x).astype(np.int64)); hi=lo+int(sum(w)); assert lo<=n<=hi
            bounds.append([M,lo,hi])
        # Finite resource alternative: normalize total edge length to J=1 length.
        b=a[:16]; total=float(np.dot(b,2.**np.arange(16))); fixed=counts(ks,b/total)[0]
        rows.append(dict(label=label,r=r,counts=N.tolist(),root=R.tolist(),distinct_upper=S.sum(axis=0).tolist(),root_fraction=(R/N).tolist(),slope=float(np.log(N[-1]/N[-4])/np.log(ks[-1]/ks[-4])),critical_ratio=float(N[-1]/(ks[-1]*np.log(ks[-1])/(np.pi*np.log(2)))),bounds=bounds,fixed16=fixed.tolist(),total16=total))
    a=lengths(4,.5); test=np.array([4.137,8.137,16.137,24.137,32.137]); predicted=counts(test,a)[0]; checks=[]
    for h in [.0125,.00625]:
        f=fem(a,h); measured=np.searchsorted(f,test); checks.append(measured.tolist()); assert np.all(measured==predicted)
    return dict(k=ks.tolist(),rows=rows,fem_test=test.tolist(),fem_exact=predicted.tolist(),fem_counts=checks)
if __name__=='__main__': print(json.dumps(run(),indent=2))
~~~
