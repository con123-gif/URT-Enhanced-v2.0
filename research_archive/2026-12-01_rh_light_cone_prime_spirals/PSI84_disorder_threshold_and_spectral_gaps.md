# PSI84 — disorder robustness of the branching infrared threshold and spectral gaps
2026-12-05. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated spring tree; P1/G1 OPEN. Read root AGENTS.md, openings of state/log/protocol/continuity, BOARD.md and SPIRAL_INTERACTIONS.md; exact PSI83 commit ae5c2ca4e0096cd4915ea46b0453e9a8ccacc226 retrieved with derivation and code. Dedicated AGENTS.md returned 404; full historical conversations, board remainder and CI verdict not retrieved. No old files, gates, registry, workflows or schedules changed. Standard min-max background (no novelty claim): https://math.leidenuniv.nl/scripties/EllensMaster.pdf ; weighted spring-mass formulation https://www.cs.cmu.edu/~glmiller/Publications/Papers/MillerHardy19.pdf .

## Exact obstruction and observable
PSI83 derived a complete b-ary tree with free boundary, equal masses m and springs k0, D generations, N=(b^(D+1)-1)/(b-1). Its unweighted Laplacian L0 has soft eigenvalues l_h=(b-1)^2 b^(-h-1)(1+O_b(h b^-h)), multiplicity (b-1)b^(D-h), h=1..D. All other nonzero modes are >=c_b=(sqrt(b)-1)^2. This is an archived analytic result, not independently re-proved here. The present question is whether disorder erases the logarithmic staircase while preserving the critical response. It does not universally erase the staircase.

Replace edge stiffnesses by k0*k_e, with arbitrary dimensionless k_e in [1,r] (r>=1), still equal masses. No fitting, no arithmetic frequencies. Energy E=m sum qdot^2/2+k0 sum k_e(q_i-q_j)^2/2 is exactly conserved by m qddot=-k0 L_k q. With frequency unit sqrt(k0/m), squared frequencies are eigenvalues of L_k. Since L0<=L_k<=r L0 as quadratic forms, min-max yields l_j^0<=l_j^k<=r l_j^0 for ordered eigenvalues including the common zero. This is deterministic, applies to correlated, random, golden or adversarial edge weights. For bounded unequal masses m_i/m in [u,v], generalized min-max gives l_j^0/v<=l_j^k<=r*l_j^0/u instead (not used in the numerical certificate).

For any a>=0, define normalized nonzero inverse moment I_D(a)=N^-1 sum_j lambda_j^-a. Then r^-a I_D^0(a)<=I_D^k(a)<=I_D^0(a). PSI83 implies bounded depth-uniform response iff a<1, logarithmically divergent at a=1 (Theta(D)), and divergent at a>1. In particular finite bounded stiffness disorder cannot move the critical inverse-frequency-square threshold, regardless of any individual frequency splitting. This does not assert convergence of the disordered empirical spectral measure itself. For the integrated mode count, F_D^0(x/r)<=F_D^k(x)<=F_D^0(x), with x squared frequency and zero excluded. In any infinite-depth counting limit, where it exists, this gives Theta(x) at small x, rather than a prime-specific logarithmic factor.

More specifically the open interval (r*l_h,l_(h-1)) has NO eigenvalues whenever r*l_h<l_(h-1)<c_b. There are exactly b^(D-h+1)-1 nonzero eigenvalues below its midpoint, from the soft depths h..D. Proof: these are the only unweighted levels below the next soft value; ordered comparison moves the entire lower group at most by r and the upper group cannot shift downward. The formula for the count sums the geometric multiplicities; exact root radial block is gapped. Since l_(h-1)/l_h -> b, every r<b guarantees an infinite family of such gaps in the large depth limit. In log angular frequency the guaranteed empty interval width tends to (log(b/r))/2. With unequal mass contrast the sufficient condition becomes r*v/u<b. This is a falsifiable bound: the observed spectrum of a passive scalar spring network of this topology must obey it irrespective of stiffness realization. For r>=b the comparison ceases to guarantee the gaps, not a proof that they disappear. This provides a sharp distinction from the robust infrared moment; regularity can only be lost beyond the sufficient contrast condition, and the critical threshold alone is not evidence for prime dynamics.

## Independent static prediction: quenched disorder
For equal masses at classical temperature Theta, remove translation and measure mean displacement variance relative to ordinary center of mass. It equals (k_B Theta/k0) C_D, C_D=tr(L_k^+)/N. On a tree, cutting edge e gives component size s_e. Its compliance factor r_e=1/k_e adds to the static resistance of every path containing that edge (unit force along unique path), so pair-summing gives C_D=sum_e a_e r_e, a_e=s_e(N-s_e)/N^2, exactly. This is both a measurable static force-response and a thermal prediction. For iid quenched bounded r_e with mean mu and variance v_r, E C_D=mu C_D^0 and Var C_D=v_r sum_e a_e^2. At depth j there are b^j edges and s_e/N=(b^(D-j+1)-1)/(b^(D+1)-1)<=b^-j, so sum_e a_e^2<=sum_j b^-j<=1/(b-1). Hence Var(C_D/D)<=v_r/((b-1)D^2), and Chebyshev plus Borel-Cantelli proves C_D/D -> mu almost surely under any coupling of the finite-depth iid ensembles. PSI83 gives C_D^0=D+O_b(1). Thus the leading logarithmic fluctuation coefficient is the mean reciprocal stiffness / log b; it is not fixed at a universal value. For k_e=r^U, U uniform [0,1], mu=(1-1/r)/log r, v_r=(1-r^-2)/(2 log r)-mu^2. No prime inputs, no physical measurements used. The variance bound concerns the ensemble of quenched samples, not dynamical thermal variance within one sample.

## Executed certificate
Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, 2026-12-05. 18 full spectra (2 uniform +16 disordered) and 64 large-tree compliance realizations =82 configurations. Uniform, golden-rotation log-uniform stiffness, permutation of same golden stiffness values, independent random log-uniform, generic power-law distribution; contrast r=phi and r=4, b=2,3. These are investigator-chosen controls, not fitted parameters or independently produced golden geometry. Weak contrast guaranteed six gaps at b=2,D=9 and four at b=3,D=6; all gap-count and empty-interval checks passed in every corresponding control. Strong contrast yielded no guaranteed intervals by the test; actual loss of gaps not asserted. Max min-max violation 0, max direct spectral/edge compliance discrepancy 8.522960115442402e-12. Log-phase concentration R=abs(mean(exp(2 pi i log(lambda)/log b))) on indices with unweighted lambda<c_b/r: for b=2 weak golden/shuffle/random/power 0.351650/0.358711/0.298736/0.303434; strong 0.441137/0.205653/0.372187/0.446766. For b=3 weak 0.724133/0.728149/0.714228/0.717142; strong 0.437563/0.431056/0.412046/0.542357. These finite diagnostic values neither quantify limiting order nor uniquely favor phi. Large ensemble measured mean/prediction and sample SD/predicted SD:
- b2 D16 r=phi: 11.0845316/11.1129107; .0802371/.0759264.
- b2 D16 r=4: 7.5232267/7.5743471; .1516077/.1470648.
- b3 D10 r=phi: 7.1216662/7.1439661; .0620503/.0590971.
- b3 D10 r=4: 4.8288854/4.8691904; .1156708/.1144675.
All programmed assertions passed. The five standard-error check is a sanity check, not an asymptotic statistical proof.

Reproduce as psi84.py:
```python
import numpy as np
from scipy.linalg import eigvalsh, eigh_tridiagonal
from math import sqrt, log
phi=(1+sqrt(5))/2

def tree(b,D):
    N=(b**(D+1)-1)//(b-1)
    return (np.arange(1,N)-1)//b

def bare(b,h):
    d=np.full(h,b+1.); d[-1]=1
    return eigh_tridiagonal(d,np.full(h-1,-sqrt(b)),eigvals_only=True)[0]

def weights(p):
    N=len(p)+1; s=np.ones(N,dtype=np.int64)
    for i in range(N-1,0,-1): s[p[i-1]]+=s[i]
    a=s[1:]/N
    return a*(1-a)

def spectra(p,k):
    N=len(p)+1; L=np.zeros((N,N)); i=np.arange(1,N)
    np.add.at(L,(p,p),k); L[i,i]+=k; L[p,i]-=k; L[i,p]-=k
    return eigvalsh(L)[1:]

def springs(n,r,kind,seed):
    rng=np.random.default_rng(seed)
    if kind=='uniform': return np.ones(n)
    if kind in ('golden','shuffle'):
        u=np.mod(np.arange(1,n+1)*phi**-2,1)
        if kind=='shuffle': rng.shuffle(u)
        return r**u
    u=rng.random(n)
    if kind=='random': return r**u
    if kind=='power': return np.sqrt(1+(r*r-1)*u)
    raise ValueError(kind)

maxcomp=maxbound=0.; cases=0
for b,D in [(2,9),(3,6)]:
    p=tree(b,D); a=weights(p); N=len(p)+1; z=spectra(p,np.ones(N-1)); cases+=1
    for r in (phi,4.):
        gaps=[(r*bare(b,h),bare(b,h-1),sum((b-1)*b**(D-j) for j in range(h,D+1))) for h in range(3,D+1) if r*bare(b,h)<bare(b,h-1) and bare(b,h-1)<(sqrt(b)-1)**2]
        for kind in ('golden','shuffle','random','power'):
            k=springs(N-1,r,kind,42); v=spectra(p,k); cases+=1
            err=max(0.,max(z-v),max(v-r*z)); maxbound=max(maxbound,err); assert err<1e-10
            C=np.mean(1/v)*(N-1)/N; Cexact=a@(1/k); maxcomp=max(maxcomp,abs(C-Cexact)); assert abs(C-Cexact)<1e-9
            for lo,hi,count in gaps:
                assert np.searchsorted(v,(lo+hi)/2)==count,(b,r,kind,lo,hi,count)
                assert not np.any((v>lo+1e-10)&(v<hi-1e-10))
            sel=z<(sqrt(b)-1)**2/r
            assert np.any(sel)
            phase=2*np.pi*np.log(v[sel])/log(b)
            conc=abs(np.mean(np.exp(1j*phase)))
            print('spectrum',b,D,round(r,6),kind,'guaranteed gaps',len(gaps),'C',round(C,8),'phaseR',round(conc,6),'modes',sum(sel))
for b,D in [(2,16),(3,10)]:
    p=tree(b,D); a=weights(p); C0=a.sum(); n=len(p)
    for r in (phi,4.):
        mu=(1-1/r)/log(r)
        var=(1-r**-2)/(2*log(r))-mu**2
        vals=np.array([a@(1/springs(n,r,'random',seed)) for seed in range(16)])
        cases+=len(vals)
        sd=sqrt(var*(a@a)); assert a@a<=1/(b-1)+1e-12
        assert abs(vals.mean()-mu*C0)<5*sd/sqrt(len(vals))
        print('ensemble',b,D,round(r,6),'C0',round(C0,7),'mean',round(vals.mean(),7),'prediction',round(mu*C0,7),'sd',round(vals.std(ddof=1),7),'pred_sd',round(sd,7))
print('cases',cases,'max compliance error',maxcomp,'max spectral bound violation',maxbound)
```

## Resume here
The topology was prescribed and the result is not a new fundamental law or an RH-specific discovery. Bounded disorder cannot change the critical power, and weak disorder cannot fill all log-periodic gaps. The exact threshold and phase regularity remain distinct; the golden control has no unique benefit. No empirical validation or independent audit. Do not repeat bounded disorder controls: next investigate a conservative merging/branching rule or unbounded stiffness contrast with independently specified probability tail, separating rare weak-link infrared response from geometric subtree counting. In particular the resistance formula supplies a route to compare a finite-mean versus infinite-mean distribution and test whether the critical moment shifts without arithmetic inputs. No routine user notification requested.
