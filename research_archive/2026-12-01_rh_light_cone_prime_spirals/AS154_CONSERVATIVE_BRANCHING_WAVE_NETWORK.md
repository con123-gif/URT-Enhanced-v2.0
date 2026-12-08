# AS154 — conservative branching strings: logarithmic counting without prime inputs, but finite-resource and degeneracy obstructions
2026-12-08 | Arithmetic Spectrum | exact scoped results + executed numerical experiment; physical identification pending; not notification-level.

Preflight: read root AGENTS, opening docs/RESEARCH_STATE, cathedral runner RESEARCH_LOG and RESEARCH_PROTOCOL, docs/CONTINUITY_PROTOCOL, shared BOARD, AS153 commit e611876564f7c3475195c3809ef24eef7af4c01f. Latest unrelated Cathedral CI PASS 47981712831 at 04:13 UTC; not validation of this work. First retrieval used incorrect schema and four incorrect root paths, corrected. Full historical duplicate audit and full protocol/log retrieval incomplete. Dedicated physics directive takes precedence; no Cathedral gates, schedules, board or protected files changed.

## Physical hypothesis and model
A network of conservative strings dividing an equal length budget between descendants could yield k log k mode counting without putting primes, zeta modes, or amplitudes into its equations. Test a binary tree with one root edge at level 0, 2^j edges at level j, and depths D=10,14,17. Identical linear mass density rho and tension T on every edge, speed c=sqrt(T/rho), continuous displacement at interior vertices, sum of outward slopes zero (Kirchhoff), fixed root and terminal ends. Hamiltonian E=sum integral (rho u_t^2 + T u_x^2)/2 dx, conserved because flux cancels at vertices and fixed ends. Propagation is local and causal at c. Frequency k=omega/c is inverse length; numerics use root length and c as units. No fitting or zeta data. Test l_child=l_parent/2, random partition r and 1-r with r uniform [.35,.65] (three seeds), and controls both child lengths q*l_parent with q=.4,.6. The geometry is prescribed by a local rule, not a dynamical growth law; conservation of daughter lengths is a construction rule, not derived from wave energy conservation.

## Exact finite-network theorem and resource cost
Write N_D(k) for the count strictly below k. Impose Dirichlet conditions at vertices to get a lower bound (sum of edge Dirichlet counts); relax continuity to Neumann endpoints for upper bounds. For a tail subtree whose top edge length is at most a and successive ratios <=q<1, with all terminal ends Dirichlet, a uniform gap follows: along a random descendant ray from point x on edge e to a terminal, Cauchy-Schwarz gives |u(x)|² <= (l_e/(1-q)) times the mean integral of |u'|² along the ray. Each descendant edge at distance d has probability 2^-d. Integrating over e and summing ancestors of each edge gives coefficient <= a²/(1-q) sum_{d>=0}2^-d =2a²/(1-q). Thus no tail eigenfrequency below sqrt((1-q)/2)/a, even with a free top endpoint. This is a finite-depth, uniform-in-depth proof. Cut before level m with maximum edge length below sqrt((1-q)/2)/k and decouple the tails; only levels <m contribute to the upper bound. For all tested k off edge poles, N_D lies between sum floor(k l_e/pi) on levels <m and that sum plus the number of those edges.

For q=1/2 take m=ceil(log2(2k))+1, D>=m. Each layer has total length 1, and the number of retained edges is O(k); hence the two bracketing sums give N_D(k)=(k/pi) log2 k+O(k), uniformly in D>=m. For a root length L0 and arbitrary c replace k by omega L0/c. This is a joint high-frequency and increasing-depth limit, not the fixed-network asymptotic. Every finite D crosses over to ordinary Weyl counting N_D(k)~k L_total/pi, L_total=D+1. For q<1/2, m=O(log k), edge count O(k^s) with s=log 2/log(1/q)<1 and retained length tends to 1/(1-2q), giving N_D(k)=k/[pi(1-2q)]+O(k^s) uniformly D>=m. For q>1/2, retained length grows geometrically, and upper bound is O(k^s); choose a level j with k q^j between 2pi and 2pi/q to get Dirichlet lower bound >=2^j=Omega(k^s), so N_D(k)=Theta(k^s) for sufficiently deep trees. No inference of an infinite-graph self-adjoint extension is needed.

Stronger finite-resource obstruction: any finite connected metric graph with total length L, Kirchhoff or extra Dirichlet constraints and equal wave speed, embeds isometrically up to a common factor sqrt(2) into periodic H1 on an interval of length 2L by an Euler tour of the doubled graph (each edge traversed twice). Both norm squared and gradient energy double. By min-max its count cannot exceed that of the periodic interval, <=1+2kL/pi. Therefore no family with bounded total length can sustain k log k counts at arbitrarily large k, regardless of number of edges or topology. With constant linear density, this is a material-mass bound. Equal split achieves the counting order only by growing total material. It does not derive the Riemann-von Mangoldt coefficient or subleading terms. Frequency rescaling could match the leading coefficient but would be a fit. Finite-depth physical discriminator: count modes vs omega and add a generation; each added layer adds fixed string mass and delays the eventual linear-count crossover.

Degeneracy discriminator: symmetric equal splitting creates repeated modes. At a vertex with two identical child subtrees, extend a Dirichlet-top subtree eigenfunction with opposite signs on the two children, and zero elsewhere. Continuity and Kirchhoff hold. For subtrees rooted at level j there are 2^(j-1) distinct such disjoint pairs, hence that eigenfrequency has at least that multiplicity. Random splits lift the exact symmetry generically; not evidence for GUE statistics. No prime arithmetic, actual zeta-mode prediction or critical energy threshold established.

## Executed results
Container Python NumPy/SciPy OPENBLAS_NUM_THREADS=1. Dynamic stiffness count: off edge Dirichlet poles, decompose form integral (|u'|²-k²|u|²) into edge-zero-endpoint functions and Helmholtz extensions of vertex values, orthogonal in that form. Edge Dirichlet inertia plus negative inertia of vertex matrix gives exact count mathematically; matrix/k has cot(kl) diagonal contributions and -csc(kl) off diagonal; eliminate leaves to root by Schur pivots. Floating point results not interval certified. 126 large-tree counts and 126 bracketing checks; 12 independent dense generalized FEM eigenspectra and 48 count crosschecks, 24 dynamic-stiffness reference counts. Initial 12-subdivision FEM missed one short-control mode at k=6.19; increased to 24/48 subdivisions, retained all k and exact integer comparisons. A 35-step resonance bisection hit the predeclared near-zero-pivot guard; used 25 steps and a wider 1e-4 count window, keeping guard unchanged. All final assertions passed. No CI or lab verification.

D=17, 262143 edges. k=[8.13,16.13,32.13,64.13,128.13,256.13,512.13]:
- half: [8,21,53,126,293,667,1497], length 18; pi*N/k rises from 3.0914 to 9.1831.
- short: [5,13,27,64,138,302,613], length 4.909928; pi*N/k 1.9321 to 3.7604 (limiting length 5).
- long: [15,43,116,380,918,2328,7067], length 128.1166664; pi*N/k 5.7963 to 43.3516.
- random 154: [7,20,50,119,278,646,1452], length 18.
- random 155: [7,20,48,120,280,645,1453], length 18.
- random 156: [7,21,51,122,283,653,1466], length 18.
D=14 and 17 counts agree at every tested threshold for all six configurations. D=10 half count 1369 at k=512.13 vs 1497 for D>=14. Equal-split symmetry test at j=6, D=17: resonance near k=126.40827662467953, halfwidth 0.0001, count jump exactly 32, three random controls jump 0 in that same window. This is a selected symmetry-predicted resonance, not a distributional spacing test. Root and fixed leaves do not absorb energy. No material realization or direct time-domain propagation measurement. Random geometry rule not independently derived, no global finite-energy construction for infinite material, and no proof of randomized asymptotic count. This is a known-style bracketing argument applied to a specific candidate, no priority claim.

Manager handoff: a local equal-length splitting rule can produce full logarithmic counts in finite deep conservative networks without prime inputs, but uniform finite total string length rules out that asymptotic, and symmetric splitting has macroscopic degeneracy. This is not a fundamental discovery. RESUME: test a mechanism with nontrivial dynamical geometry/variable impedance in which the *physical* resource budget is finite but optical length is not, while requiring a causal signal and distinguishing physical from optical length. Do not simply tune a static profile to reproduce zeta counting. Direct manager receipt unconfirmed.

## Reproduction (extract to as154.py)
```python
import numpy as np
from scipy.linalg import eigh

def lengths(D,kind,seed=0):
    a=[np.ones(1)]; rng=np.random.default_rng(seed)
    for j in range(D):
        if kind=='split': r=rng.uniform(.35,.65,len(a[-1])); z=np.column_stack([r,1-r])
        else:
            q={'half':.5,'short':.4,'long':.6}[kind]; z=np.full((len(a[-1]),2),q)
        a.append((a[-1][:,None]*z).ravel())
    return a

def count(a,k):
    t=[k*l for l in a]; n=sum(np.floor(x/np.pi).astype(np.int64).sum() for x in t)
    assert min(np.min(abs(np.sin(x))) for x in t)>1e-11
    cot=[1/np.tan(x) for x in t]; csc2=[1/np.sin(x)**2 for x in t]
    p=None
    for j in range(len(a)-2,-1,-1):
        p0=cot[j]+cot[j+1].reshape(-1,2).sum(1)
        if p is not None: p0-=(csc2[j+1]/p).reshape(-1,2).sum(1)
        assert np.min(abs(p0))>1e-10
        n+=np.count_nonzero(p0<0); p=p0
    return int(n)

def bounds(a,k,q):
    m=next((j for j,l in enumerate(a) if k*l.max()*np.sqrt(2/(1-q))<1),len(a))
    lo=sum(np.floor(k*l/np.pi).astype(np.int64).sum() for l in a[:m])
    hi=lo+sum(len(l) for l in a[:m])
    return int(lo),int(hi),m

def fem(a,sub):
    nedge=sum(map(len,a)); n=1+nedge*sub; K=np.zeros((n,n)); M=K.copy(); ends=np.arange(1); nxt=1
    for lev,l in enumerate(a):
        last=[]
        for i,L in enumerate(l):
            p=0 if lev==0 else ends[i//2]; h=L/sub
            for z in range(sub):
                r=nxt; nxt+=1; ix=np.ix_([p,r],[p,r]); K[ix]+=np.array([[1,-1],[-1,1]])/h; M[ix]+=h*np.array([[2,1],[1,2]])/6; p=r
            last.append(p)
        ends=np.array(last)
    keep=np.setdiff1d(np.arange(n),np.r_[0,ends]); ix=np.ix_(keep,keep)
    return np.sqrt(eigh(K[ix],M[ix],eigvals_only=True))

def main():
    ks=np.array([8.13,16.13,32.13,64.13,128.13,256.13,512.13]); cases=[('half',0,.5),('short',0,.4),('long',0,.6),('split',154,.65),('split',155,.65),('split',156,.65)]
    for kind,seed,q in cases:
        a=lengths(4,kind,seed); e=fem(a,48); f=fem(a,24)
        for k in [1.23,3.27,6.19,9.73]:
            n=count(a,k); assert np.sum(e<k)==n, (kind,k,n,np.sum(e<k)); assert np.sum(f<k)==n,(kind,k,n,np.sum(f<k))
        print('FEM',kind,seed,'counts',[count(a,k) for k in [1.23,3.27,6.19,9.73]],flush=True)
        for D in [10,14,17]:
            a=lengths(D,kind,seed); ns=[]; bs=[]
            for k in ks:
                n=count(a,k); lo,hi,m=bounds(a,k,q); assert lo<=n<=hi,(kind,D,k,lo,n,hi); ns.append(n); bs.append((lo,hi,m))
            if kind=='split' or kind=='half': assert max(abs(l.sum()-1) for l in a)<1e-12
            print(kind,seed,D,'L',sum(l.sum() for l in a),'N',ns,'bounds',bs,'ratio',np.round(np.array(ns)*np.pi/ks,4).tolist(),flush=True)
if __name__=='__main__': main()

a=lengths(11,'half'); lo,hi=.6,3.13
assert count(a,lo)==0 and count(a,hi)>0
for _ in range(25):
    mid=(lo+hi)/2
    if count(a,mid): hi=mid
    else: lo=mid
k0=64*(lo+hi)/2
print('resonance',k0,'window halfwidth',1e-4)
for kind,seed in [('half',0),('split',154),('split',155),('split',156)]:
    a=lengths(17,kind,seed); mult=count(a,k0+1e-4)-count(a,k0-1e-4)
    print('window',kind,seed,mult); assert mult>=32 if kind=='half' else mult==0
```
