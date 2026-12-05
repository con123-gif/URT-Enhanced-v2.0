# PSI86 — local attachment produces a marginal spring-tree response without prescribed regular branching
2026-12-05. Manager handoff; scoped theorem, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this model; RH discovery OPEN. Read root AGENTS, openings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, original SPIRAL_INTERACTIONS, BOARD opening and latest M98 tail, latest Cathedral CI summary (PASS at 262a6e9, unrelated to this certificate), and exact PSI85 commit cb678c4e3e65666d39edf14033acc526d168dd75. Full older transcripts, board middle and historical raw receipts not recovered. PSI85 had regular topology and external Pareto stiffness. Here resume its growth question, with a distinct variable-topology ensemble. M98 requests many-channel return/escape distributions; this run establishes the static and integrated return-response baseline, not an open-channel escape distribution. No shared board edit.

## Model and limitations
Start one stationary mass; add one identical stationary mass at a time, selecting its parent uniformly among existing vertices, and attach a spring at its natural length (scalar displacement model). No primes, golden scale, exponent or zeta input. During unloaded assembly the total mechanical energy is zero; the parent-selection rule is stochastic and externally specified, not derived from an autonomous mechanical Hamiltonian. Geometry is an abstract graph, not a verified embedding in physical 3-space. Once assembled, isolate network and excite it; H=m sum v_i²/2+k0 sum_edges(q_i-q_j)²/2 and total momentum are conserved. All springs identical; time scale sqrt(m/k0). No fitted coefficients. Compare golden deterministic parent selection, generic power-law-biased parent selection, star and chain.

## Exact theorem
N vertices, rooted at the initial mass. Let s_e be the descendant count beyond each edge and d_e=s_e(1-s_e/N). Dimensionless Laplacian L=B B^T; positive frequencies omega=sqrt(k0/m)*sqrt(lambda). By PSI85 edge inverse formula (or B full column rank and V=B(B^T B)^(-1)), C_N=tr(L^+)/N=sum_e d_e/N. For 0<a<=1, I_N(a)=tr[(L^+)^a]/N<=sum_e d_e^a/N by concavity on the diagonal of V^T V. 
Let X_{n,s} count *nonroot* vertices with descendant subtree size s. When new vertex attaches uniformly, any given size-s subtree grows with probability s/n. Thus for 1<=s<n+1,
E X_{n+1,s}=(1-s/n)E X_{n,s}+(s-1)/n E X_{n,s-1}+1_{s=1},
where nonexistent classes are zero; at s=n the incoming term gives 1/n. Starting n=2, induction yields E X_{n,s}=n/[s(s+1)] for 1<=s<n (at s=n, incoming value is (n-1)/n * n/[(n-1)n]=1/n=(n+1)/[n(n+1)]). Consequently:
E C_N=(1+1/N)H_N-2, where H_N=sum_{j=1}^N 1/j. 
For 0<a<1, sup_N E I_N(a)<=sum_{s>=1} s^(a-1)/(s+1)<infinity. 
Moreover C_N/log N -> 1 in probability. Proof: let A_n=sum depth(v), B_n=sum depth(v)^2. Given tree, new depth=1+depth(U) with U uniform. Hence A_n/n-(H_n-1) is a martingale; its increment conditional variance is <= (B_n/n)/(n+1)^2. Taking expectations, E B_{n+1}/(n+1)=E B_n/n + [1+2 E A_n/n]/(n+1)=O(log² n) after summation, using E A_n/n=H_n-1. Martingale increments have summable variances, so centered A_n/n is bounded in L² and converges almost surely. C_N=A_N/N-sum_e(s_e/N)^2 because sum subtree sizes equals total depth. Expected subtracted term is N^-1 sum_{s=1}^{N-1} s/(s+1)<1, so its ratio to log N vanishes in probability by Markov. Jensen on N-1 inverse eigenvalues gives I_N(a)>=((N-1)/N)^(1-a) C_N^a for a>=1. Therefore all a>=1 diverge in probability, while a<1 is bounded in expectation (not claiming a.s. uniform boundedness). Critical inverse-frequency exponent is two, without regular branching or weak links; it is generic in this attachment model, not a demonstration of RH.

## Physical response and controls
For zero-mean isotropic random velocity preparation with covariance v0² P onto 1-perp, q(0)=0, the spatial mean displacement variance at time t is (v0²/N) sum_{lambda>0} sin²(omega t)/omega². Its infinite-time Cesaro mean is v0² m/(2 k0) C_N (finite N first). In thermal equilibrium the center-of-mass-subtracted variance is k_B Theta C_N/k0. Both offer independent physical readouts of the predicted log N growth, coefficient fixed by units. Star C_N=(N-1)^2/N², chain C_N=(N²-1)/(6N), both same masses/springs and conserved quantities after construction, contrasting bounded versus linear response. No logarithmic prime-frequency spectrum follows from logarithmic compliance. No time-domain simulation or laboratory experiment claimed; modal formula is exact analytic at finite N. Next: replace external growth by a reciprocal attachment mechanism, or test root-local and open-channel return spectra against random topology; distinguish static logarithm from actual log-spaced wave frequencies.

## Executed certificate
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, seed 8601. 512 uniform static samples, 128 power-biased samples, 12 deterministic static controls, 33 full spectral solves. All assertions passed, max relative spectral/static compliance discrepancy 3.569699049210843e-12. Uniform mean / exact / standard error, golden / power / star / chain compliance:
N256: 4.15832162 / 4.14826819 / .02602780; 3.88571167 / 2.83760643 / .99220276 / 42.66601563.
N1024: 5.47888894 / 5.51650885 / .02171698; 5.36137581 / 3.56949854 / .99804783 / 170.66650391.
N4096: 6.87742032 / 6.89727555 / .02325926; 6.73984486 / 4.30362832 / .99951178 / 682.66662598.
N16384: 8.29753440 / 8.28193423 / .02315390; 8.11460671 / 4.91953896 / .99987793 / 2730.66665649.
Largest N uniform mean subtree fractions sizes 1..5: .50011396,.16652822,.08348227,.04995680,.03333330. Five-SE assertions are sanity checks, not confidence guarantees for the entire study. Golden deterministic control is one configuration per size; no asymptotic exponent fit or special advantage asserted. Finite samples do not establish the theorem; analytic proof above does. No independent literature novelty claim.
Reproduce:
```python
import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import digamma
from math import log,sqrt
rng=np.random.default_rng(8601)
phi=(1+sqrt(5))/2

def parent(n,kind):
    j=np.arange(1,n)
    if kind=='uniform': u=rng.random(n-1)
    elif kind=='golden': u=np.mod(j/phi**2,1)
    elif kind=='power': u=rng.random(n-1)**2
    elif kind=='star': return np.zeros(n-1,dtype=int)
    elif kind=='chain': return j-1
    else: raise ValueError(kind)
    return (j*u).astype(int)

def static(p):
    n=len(p)+1; s=np.ones(n,dtype=np.int64); depth=np.zeros(n,dtype=np.int64)
    for j in range(1,n): depth[j]=depth[p[j-1]]+1
    for j in range(n-1,0,-1): s[p[j-1]]+=s[j]
    c=np.sum(s[1:]/n*(1-s[1:]/n))
    assert abs(c-(depth.mean()-np.sum((s[1:]/n)**2)))<1e-8
    return c,s[1:]

for n in [256,1024,4096,16384]:
    H=digamma(n+1)+np.euler_gamma; exact=(1+1/n)*H-2
    x=[]; counts=[]
    for _ in range(128):
        c,s=static(parent(n,'uniform')); x.append(c); counts.append(np.bincount(s,minlength=6)[1:6]/n)
    x=np.array(x); counts=np.array(counts); target=1/(np.arange(1,6)*np.arange(2,7))
    se=x.std(ddof=1)/sqrt(len(x)); assert abs(x.mean()-exact)<5*se
    assert np.all(abs(counts.mean(0)-target)<5*counts.std(0,ddof=1)/sqrt(len(x)))
    control={k:np.mean([static(parent(n,k))[0] for _ in range(32 if k=='power' else 1)]) for k in ['golden','power','star','chain']}
    assert abs(control['star']-((n-1)**2/n**2))<1e-8
    assert abs(control['chain']-(n*n-1)/(6*n))<1e-8
    print('static',n,'mean',x.mean(),'exact',exact,'se',se,'counts',counts.mean(0),'controls',control)
maxerr=0; cases=0
for n in [64,256,512]:
    for kind in ['uniform','golden','power','star','chain']:
        for _ in range(4 if kind in ['uniform','power'] else 1):
            p=parent(n,kind); c,s=static(p)
            B=np.zeros((n,n-1)); j=np.arange(n-1); B[j+1,j]=1; B[p,j]=-1
            l=eigvalsh(B@B.T)[1:]; assert l[0]>0
            err=abs(np.sum(1/l)/n-c)/c; maxerr=max(err,maxerr); assert err<1e-7
            for a in [.25,.5,.75,1.]:
                upper=np.sum((s*(1-s/n))**a)/n
                assert np.sum(l**(-a))/n<=upper*(1+1e-7)
            cases+=1
print('spectral cases',cases,'max relative static discrepancy',maxerr)
```

## Resume
No autonomous RH-specific law, prime spectrum, or fundamental discovery established. Manager audit requested via this owned checkpoint; no routine notification. No old files, gates, protected workflows, schedules or registry changes.