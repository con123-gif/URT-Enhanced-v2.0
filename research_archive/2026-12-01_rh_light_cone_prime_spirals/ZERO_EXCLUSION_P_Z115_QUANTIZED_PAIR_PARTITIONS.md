# P-Z115 — finite quantum pump, degenerate pair creation, and a direct arithmetic partition discriminator
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the ideal Hamiltonian and executed local certificate. P1/G1 OPEN. Manager audit requested. No user notification: scoped mechanism exclusion, not a new fundamental law or decisive broad falsification.

## Continuity
Read root AGENTS.md, BOARD blob 0636966a (M1 and latest manager assignments), ZERO_EXCLUSION.md blob 9dcabf1b and P-Z114 commit b803bbd45761fc00f6cf02a75d9033474609764a. P-Z114 classical prepared multiplet conversion protected pump action; this study instead begins with quantum vacuum and a finite pump Fock state, generates occupation partitions, and tests the exact arithmetic M1 two-moment discriminator. Board keyword search for quantized pump, trilinear and SU(1,1) did not locate a prior matching model; exhaustive auxiliary files, full historical transcripts, separate Cathedral state/log/protocol and CI not retrieved in this run. No old gates, schedules, protected workflow or files changed. Standard quantized downconversion is established physics, e.g. Chinni and Quesada, Phys Rev A 110, 013712 (2024), https://doi.org/10.1103/PhysRevA.110.013712 ; no literature priority claim for the present combinatorics.

## Independently defined closed quantum system
K distinguishable orthogonal signal/idler mode pairs a_i,b_i with common pair energy hbar omega_p and a pump c. Assume a lossless resonant cavity, rotating-wave interaction H_I/hbar = sum_i g_i (c a_i^dag b_i^dag + c^dag a_i b_i), g_i real positive with units inverse time. All couplings independently calibrated. Free Hamiltonian commutes with H_I because omega_ai+omega_bi=omega_p for each i. Pair creation and annihilation conserve n_ai-n_bi and n_c+sum_i n_ai. Start |N>_c tensor vacuum. In accessible invariant subspace basis |n> = |N-q>_c product_i |n_i,n_i>, q=sum n_i<=N, exact matrix element from n to n+e_i is g_i sqrt(N-q)(n_i+1). Thus free energy hbar omega_p N, expectation of interaction energy and its variance are conserved; pump may deplete and reconvert. No external clock, prime frequencies, zeta amplitudes or RH assumption. The resonance frequencies and equality of couplings are prepared; not spontaneously selected.

For equal g, define C_q=binom(q+K-1,K-1), |B_q>=C_q^(-1/2) sum_{sum n_i=q}|n>. From each n' at q+1, sum of its predecessor matrix factors equals sum_i n'_i=q+1. From each n at q, sum of successor factors equals q+K. Thus bright space span{B_q} invariant under Hermitian H_I, starting at B_0. Off-diagonal Jacobi entries exactly g sqrt((N-q)(q+1)(q+K)). Conditional on any measured q with nonzero probability, the joint signal occupation probability is *uniform over weak compositions*, for every time, even during full reciprocal pump exchange. Conditional bipartite pure signal-idler state has Schmidt entropy log C_q; pump Fock measurement may be omitted if conditioning on total pairs since pump occupation then fixed. The full state need not factorize across pump and pair sector.

For unequal g, lowest-order transition amplitude to n at fixed q is (-it)^q sqrt(N!/(N-q)!) product_i g_i^n_i. Each path has boson factor product n_i! and number of orderings q!/product n_i!, canceling the Dyson q!. All other orders start at q+2 because each step changes q by one. At fixed finite N, positive couplings and q, as t->0 conditioned probabilities tend to product_i g_i^(2n_i) normalized over compositions, generally nonuniform. No assertion this law persists at finite time.

## Arithmetic discriminator, not a proposed proof
Manager M1: for arithmetic probability n^(-s)/zeta(s), s down to 1, normalized cone statistic U=sum_p (v_p(n) log p/log n)^2 has limiting mean 1/2 and variance 1/24. Here independent observable is the normalized pair-energy concentration U_q=sum_i(n_i/q)^2 for q>0. It is dimensionless because each pair has identical total free energy. For uniform compositions, factorial moment E product_i (n_i)_(r_i falling) = (q)_(R falling) product_i r_i!/(K)_(R rising), R=sum r_i; this follows by taking coefficients of product_i r_i! z^r_i/(1-z)^(r_i+1), then dividing by C_q. Hence E U_q=1/q+2(q-1)/(q(K+1)). As q->infinity at fixed K (requiring a sequence of increasing finite pump N>=q), uniform compositions become uniform simplex measure by Riemann sums. E U ->2/(K+1) and E U² ->4(K+5)/[(K+1)(K+2)(K+3)]. No integer K can match both arithmetic moments: K=3 uniquely matches mean 1/2, yet variance=1/60 not 1/24. If K grows with q, mean tends to zero, also not arithmetic. This is an exact exclusion of the symmetric finite-pump vacuum pair-creation family as a generator of that specific arithmetic partition law. It does not rule out unequal couplings, multimode continuum, cascade networks, other observables, or RH as a physical law. In particular physical time t is not log q and these occupation partitions are not prime factorizations; do not infer zeta poles from the Jacobi spectrum. Conditional large-q limit is not a claim of appreciable probability of obtaining arbitrary q.

## Executed certificate
Local container Python/NumPy/SciPy sparse matrix exponential (no CI/lab). 15 independently specified evolutions: (N,K)=(8,2),(8,3),(16,3),(24,3),(12,4), each flat, inverse-square-root channel-index and seeded random positive g normalized to common rms=1, times 61 per run up to 2.4/sqrt(N). 15 additional short-time exponentials, 5 reduced tridiagonal spectral comparisons, 12 finite rational moment enumerations q=4,12,48,96 K=2,3,4. All assertions passed. Maximum norm error 1.55431223e-15, absolute expectation interaction-energy error in hbar g_rms units 2.38772263e-15, relative second moment error 6.37268016e-14 (initial <(H_I/hbar)^2>=N K g_rms²), short-time conditional TV discrepancy 9.00439840e-7, full-vs-reduced q distribution discrepancy 7.10542736e-15. At N=24,K=3,q=12 sampled maximal-sector probabilities flat .07026258, power .05953396, random .06202531; conditional U means .54166667,.60245807,.62002108; variances .02546296,.03336506,.03124079; TV from uniform 3.41e-16,.41009825,.49718128. Peaks selected separately by sampled sector mass, not identical times. K=3,q=96 exact enumeration mean .50520833, variance .01771715, approaching .5 and 1/60. No simulation extrapolation used for limiting theorem. No independent full unequal-coupling solver check. Free energy conservation enforced by basis sector, not independently reconstructed laboratory measurement. Finite Fock pump, exact degeneracy, chosen sizes, profiles, seed, sample window and tolerance are model/preparation choices, not fitted physical constants.

Executed replay (Python):
~~~python
import numpy as np
from math import comb, factorial
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh_tridiagonal
def comp(q,k):
    if k==1:
        yield (q,);return
    for x in range(q+1):
        for a in comp(q-x,k-1):yield (x,)+a
def model(N,K,g):
    states=[a for q in range(N+1) for a in comp(q,K)]
    lookup={a:i for i,a in enumerate(states)}
    q=np.array([sum(a) for a in states]); rows=[];cols=[];data=[]
    for i,a in enumerate(states):
        if q[i]==N:continue
        for j in range(K):
            b=list(a);b[j]+=1;l=lookup[tuple(b)]
            v=g[j]*np.sqrt(N-q[i])*(a[j]+1)
            rows.extend([i,l]);cols.extend([l,i]);data.extend([v,v])
    H=coo_matrix((data,(rows,cols)),shape=(len(q),len(q))).tocsr()
    return np.array(states),q,H
def run(N,K,kind):
    rng=np.random.default_rng(115+K)
    g={'flat':np.ones(K),'power':1/np.sqrt(np.arange(1,K+1)),'random':rng.uniform(.45,1.55,K)}[kind];g=g/np.sqrt(np.mean(g*g))
    a,q,H=model(N,K,g); x=np.zeros(len(q),complex);x[0]=1
    t=np.linspace(0,2.4/np.sqrt(N),61)
    Y=expm_multiply(-1j*H,x,start=0,stop=t[-1],num=len(t),traceA=0)
    P=abs(Y)**2;norm=np.max(abs(P.sum(axis=1)-1));energy=np.max(abs(np.sum(Y.conj()*(H@Y.T).T,axis=1)))
    E2=np.sum(abs((H@Y.T).T)**2,axis=1);varerr=np.max(abs(E2/(N*K)-1));assert max(norm,energy,varerr)<1e-9
    qstar=N//2;mask=q==qstar; C=comb(qstar+K-1,K-1);u=(a[mask]**2).sum(axis=1)/qstar**2
    mass=P[:,mask].sum(axis=1);j=np.argmax(mass);p=P[j,mask]/mass[j]
    tv=.5*np.sum(abs(p-1/C));m=p@u;v=p@(u*u)-m*m
    z=expm_multiply(-1j*H*(.002/np.sqrt(N)),x,traceA=0);small=(q==2);r=abs(z[small])**2;r/=r.sum();ref=np.prod(g[None,:]**(2*a[small]),axis=1);ref/=ref.sum();early=.5*np.sum(abs(r-ref));assert early<1e-4
    reducederr=0
    if kind=='flat':
        J=np.sqrt((N-np.arange(N))*(np.arange(N)+1)*(np.arange(N)+K));lam,U=eigh_tridiagonal(np.zeros(N+1),J)
        Z=(np.exp(-1j*t[:,None]*lam)*U[0])@U.T
        W=np.array([P[:,q==i].sum(axis=1) for i in range(N+1)]).T
        reducederr=np.max(abs(W-abs(Z)**2));assert reducederr<1e-10 and tv<1e-10
        exact=1/qstar+2*(qstar-1)/(qstar*(K+1));assert abs(m-exact)<1e-10
        for i in range(N+1):
            z=Y[:,q==i];assert np.max(abs(z-z[:,0,None]))<1e-10
    print(N,K,kind,'peak',mass[j],'t',t[j],'TV',tv,'U',m,'var',v,'early',early,'norm',norm,'energy',energy,'varerr',varerr,'reduced',reducederr,flush=True)
    return tv,norm,energy,varerr,early,reducederr
if __name__=='__main__':
    out=[]
    for N,K in [(8,2),(8,3),(16,3),(24,3),(12,4)]:
        for kind in ['flat','power','random']:out.append(run(N,K,kind))
    from fractions import Fraction as F
    for K in [2,3,4]:
        for q in [4,12,48,96]:
            a=np.array(list(comp(q,K)),dtype=np.int64);s=(a*a).sum(1);m=F(int(s.sum()),len(a)*q*q);m2=F(int((s*s).sum()),len(a)*q**4)
            assert m==F(1,q)+F(2*(q-1),q*(K+1))
            def f(r):
                if r>q:return F(0)
                return F(factorial(q)//factorial(q-r),factorial(K+r-1)//factorial(K-1))
            exact2=(K*(24*f(4)+36*f(3)+14*f(2)+f(1))+K*(K-1)*(4*f(4)+4*f(3)+f(2)))/q**4
            assert m2==exact2
            print('moments',K,q,float(m),float(m2-m*m),flush=True)
    print('MAX',np.max(out,axis=0),flush=True)
~~~

## Physical test and resume
Use a lossless-cavity approximation with calibrated degenerate pair channels, pump number preparation or heralded photon count, and number-resolving outputs. Release interaction without external replenishment, measure pump depletion and channel pair counts at controlled time, condition on q, measure distribution and concentration variance. Compare same total coupling-square with unequal power-law or random channel couplings, independently calibrate frequency detuning, detector efficiency and loss. Finite pump Fock preparation and high-q conditioning may be difficult; multimode loss, imperfect degeneracy, dark-channel seeding or extra nonlinear terms invalidate the invariant bright subspace. No lab validation, no CI, no priority assertion. Explicit observable beyond scalar threshold; yet no independently generated arithmetic law. Manager should independently audit factorial moments and compare to M1. Next if justified: independently generated distribution of pair-energy scales through additional physical degrees of freedom, not merely another unequal-g sweep or imposing primes; otherwise retire this family. Exact H(s) transfer and prior wavefront obstructions unchanged.
