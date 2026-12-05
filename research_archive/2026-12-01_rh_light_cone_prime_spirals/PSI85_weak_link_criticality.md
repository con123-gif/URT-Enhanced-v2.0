# PSI85 — rare weak links move the infrared critical exponent
2026-12-05. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for specified model; RH discovery OPEN. Read root AGENTS.md, openings of state/log/protocol/continuity, BOARD.md and SPIRAL_INTERACTIONS.md, and exact PSI84 commit 4c6944cf2306d3aab65458bc13f480f45630eecb (derivation and code). Dedicated AGENTS absent; full historical transcripts, board remainder and CI verdict not recovered. Previous PSI84 bounded-disorder result is the starting point; not rerun independently. Initial new-file write conflicted with moving branch head; retry non-forced with new-file API. No previous files, gates, queues, registry, workflows or schedules changed.

## Exact result
Complete free b-ary spring tree (b>=2, D generations, N=(b^(D+1)-1)/(b-1)), equal masses m, edge stiffness k0/R_e. Independently distributed Pareto resistances P(R_e>r)=r^(-alpha), r>=1, alpha>0. Distribution and topology investigator-selected, not fitted. Dimensionless L=B diag(1/R) B^T with oriented incidence B; omega^2=(k0/m)lambda. Energy m sum qdot^2/2+k0 sum (q_i-q_j)^2/(2R_e) is conserved exactly. Remove translation. I_D(a)=tr[(L^+)^a]/N, a>0.
- For 0<a<min(1,alpha), sup_D E I_D(a)<infinity.
- For a>=min(1,alpha), I_D(a)->infinity almost surely (any coupling across depths of within-depth iid ensembles).
Thus critical inverse-frequency exponent is 2 min(1,alpha), not always two. Counterexample to universality within this conservative model family, not to RH itself.

Proof: B has full column rank, range 1-perp. V=B(B^T B)^(-1); L^+=V diag(R)V^T by inversion on 1-perp. Column v_e is the mean-zero step function across cut e with difference one, since B^T v_e=e_e. Thus ||v_e||^2=d_e=s_e(N-s_e)/N for subtree size s_e. Gram diag(sqrt R)V^T V diag(sqrt R) has same nonzero eigenvalues and diagonal R_e d_e. Concavity of x^a for 0<a<=1 applied to each diagonal (convex combination of eigenvalues) gives tr[(L^+)^a]<=sum (R_e d_e)^a. Height h=0,...,D-1 has b^(D-h) edges of subtree size s_h=(b^(h+1)-1)/(b-1), d_e<=s_h, so N^-1 sum d_e^a bounded by C_b,a sum_h b^((a-1)h) for a<1. E R^a=alpha/(alpha-a) for a<alpha.

For lower bound, restrict to M=b^D leaf coordinates of sum zero. Quadratic form is compression of diag(1/R_leaf) to codimension one. Min-max and interlacing imply i-th positive eigenvalue <= (i+1)-th smallest leaf stiffness for i=1,...,M-1. Thus I_D(a)>=N^-1(sum_leaf R_e^a-max_leaf R_e^a). For a>=alpha, lower bound >=N^-1(sum_leaf min(R_e^a,K)-K). Hoeffding for bounded variables, exponential growth of M and Borel-Cantelli yield liminf >= (b-1)/b E min(R^a,K) simultaneously for integer K, hence infinity. For a>=1, R>=1 implies L<=L0 and I_D(1)>=I_D^0(1)=D+O_b(1), by PSI84 tree edge formula (also directly summing weights below); Jensen on N-1 positive inverse eigenvalues gives divergence for all a>=1. No almost-sure uniform bound asserted on finite-expectation side.

## Three independent static response predictions
C_D=I_D(1)=sum_e w_e R_e with w_e=d_e/N, measured by static compliance or thermal mean displacement variance relative to center of mass = (k_B Theta/k0) C_D.
For alpha>1, C_D/D -> alpha/(alpha-1) in probability: sum w_e=D+O(1), sum w_e^2<=1/(b-1) (PSI84). Truncate R at K; bounded variance makes normalized sample concentrate at E min(R,K). Remaining expectation <=(1+O(1/D))E(R-K)_+ ->0 as K->infty.
For alpha=1, C_D/D^2 -> (log b)/2 in probability. Set Q=D^2, Y_e=w_e R_e, D>=2. P(any Y_e>Q)<=sum w_e/Q=O(1/D). E[Y_e 1_(Y_e<=Q)]=w_e log(Q/w_e); E[Y_e^2 1_(Y_e<=Q)]<=Q w_e. Total truncated variance O(D^3), negligible after D^4 normalization. At depth j=1..D, w_e=b^-j times uniformly bounded positive factor (exact s_h expression, 1-s_h/N>=1-1/b), sum weights at that depth=1+O_b(b^-j+b^(-(D-j+1))). Hence sum w_e log(1/w_e)=(log b)D(D+1)/2+O_b(D); extra log Q sum w_e=O(D log D).
For 0<alpha<1, C_D/N^(1/alpha-1) converges in distribution to positive stable Z:
E exp(-t Z)=exp[-Gamma(1-alpha) A_b,alpha t^alpha],
A_b,alpha=sum_(h>=0) (b-1)b^(-h-1)s_h^alpha.
Scaled coefficients c_e=d_e/N^(1/alpha) have max <=N^(1-1/alpha)/4->0 and sum c_e^alpha ->A_b,alpha by dominated convergence with geometric bound above. Pareto Laplace expansion 1-E exp(-u R)=u integral_0^infty exp(-u r)P(R>r)dr ~Gamma(1-alpha)u^alpha by substitution; uniform small-argument log expansion and independence prove transform convergence. Continuity theorem gives claimed distribution. For alpha=.5 exact one-edge transform exp(-u)-sqrt(pi*u) erfc(sqrt(u)).
Prediction: at fixed topology and energy conservation vary only stiffness tail; compliance grows as log N, (log N)^2/(2 log b), or N^(1/alpha-1) with nondegenerate sample variation, respectively. For alpha<=1 mean is infinite at every depth; compare sample distributions. Neither spectral gap disappearance nor RH connection follows.

## Executed certificate
Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, seed 8501. 4608 static samples (six sizes, three exponents, 256 each), 12 bounded golden/uniform controls, 24 full spectra. All code assertions passed. Max inverse spectrum relative product error 6.030487220698433e-11.
alpha=.5 empirical/exact finite/limiting E exp(-C_D/N):
b2 D5 .05958932/.05791961/.02396649; D9 .03371828/.03070359/.02396649; D13 .01899528/.02555642/.02396649.
b3 D4 .05865250/.07062516/.04506662; D6 .04816381/.05282863/.04506662; D8 .04598037/.04757998/.04506662.
All empirical errors within five sample standard errors (sanity check, not asymptotic proof); exact finite transforms approach limits. alpha=1 median C_D/D^2 b2 .70974,.68944,.58975 vs limit .34657; b3 1.15182,1.01298,.93172 vs .54931. Slow convergence, no finite-depth agreement claimed. alpha=2 median C_D/D b2 1.22835,1.50701,1.65292; b3 1.44097,1.61643,1.70568 vs limit 2. At largest depths bounded golden C_D/D=1.09101,1.11927; uniform .84634,.87516. No golden specificity or exponent fit.
Reproduce:
```python
import numpy as np
from scipy.special import erfc
from scipy.linalg import eigvalsh
from math import sqrt,log,pi
rng=np.random.default_rng(8501)
phi=(1+sqrt(5))/2
def weights(b,D):
    N=(b**(D+1)-1)//(b-1)
    h=np.arange(D); s=(b**(h+1)-1)/(b-1)
    m=b**(D-h)
    return N,s,m,np.repeat(s/N*(1-s/N),m)
def exact_half(b,D):
    N,s,m,a=weights(b,D)
    t=s*(1-s/N)/N**2
    lt=np.exp(-t)-np.sqrt(pi*t)*erfc(np.sqrt(t))
    return np.exp(m@np.log(lt))
def limit_half(b):
    h=np.arange(160,dtype=float)
    c=np.sum((b-1)*b**(-h-1)*np.sqrt((b**(h+1)-1)/(b-1)))
    return np.exp(-sqrt(pi)*c)
for b,depths in [(2,[5,9,13]),(3,[4,6,8])]:
    L=limit_half(b); errors=[]
    for D in depths:
        N,s,m,a=weights(b,D); vals={}
        for alpha in [.5,1.,2.]:
            C=np.array([a@(1-rng.random(N-1))**(-1/alpha) for _ in range(256)])
            if alpha==.5:
                z=np.exp(-C/N); mean=z.mean(); exact=exact_half(b,D); se=z.std(ddof=1)/16
                assert abs(mean-exact)<5*se
                errors.append(abs(exact-L)); vals['half']=(mean,exact,L,se)
            elif alpha==1: vals['one']=(np.median(C/D**2),log(b)/2)
            else: vals['two']=(np.median(C/D),2.)
        u=np.mod(np.arange(1,N)*phi**-2,1)
        vals['golden_bounded']=a@(phi**u)/D
        vals['uniform']=a.sum()/D
        print(b,D,N,vals)
    assert errors[-1]<errors[0]
maxerr=0; cases=0
for b,D in [(2,6),(3,4)]:
    N=(b**(D+1)-1)//(b-1); p=(np.arange(1,N)-1)//b
    B=np.zeros((N,N-1)); B[np.arange(1,N),np.arange(N-1)]=1; B[p,np.arange(N-1)]=-1
    V=np.linalg.pinv(B).T; diag=np.sum(V*V,axis=0)
    leaf=np.arange(N-b**D,N)-1
    for alpha in [.5,1.,2.]:
        for j in range(4):
            R=(1-rng.random(N-1))**(-1/alpha)
            G=(V*R)@V.T
            l=eigvalsh((B/R)@B.T)[1:]; z=eigvalsh(G)[1:]
            err=np.max(np.abs(z[::-1]*l-1)); maxerr=max(maxerr,err); assert err<1e-5
            for a in [.25,.5,.75,1.,1.5]:
                I=np.mean(l**(-a))*(N-1)/N
                low=np.sort(R[leaf]**a)[:-1].sum()/N
                assert I>=low*(1-1e-6)
                if a<=1: assert I<=np.sum((diag*R)**a)/N*(1+1e-6)
            cases+=1
print('spectral cases',cases,'max inverse spectrum relative product error',maxerr)
```
## Resume
Model-family universality of threshold disproved, not every RH-as-physics hypothesis. Distribution/topology external inputs; no autonomous prime-log spectrum, RH-specific law, experimental verification or literature novelty claim. Independent manager audit requested. Next derive conservative growth rule changing topology without externally assigning tail exponent, then test resulting subtree/stiffness statistics and spectral counting. No routine user notification requested.
