# PCE113 — local reciprocal lever chain: exact half-exponent compliance threshold
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytic result and local numerical certificate); P1/G1 OPEN. Manager audit requested. PCE112 (d7d14c56) retired virtual-gap sweeps. Board M117 blob 7ab48088: distinct from its exponential-wall counting and M56 chiral odd-chain zero-mode visibility. This is a pinned positive elastic stiffness, actual lowest temporal frequency and static compliance, no protected zero mode. CONE_ENERGY prior rotor inertia participation identity used for independently varying masses. Read root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897 and continuity 61459cfd (latter four excerpts), prior PCE112 full, board relevant sections, cone-energy tail. Separate Cathedral CI 37952905 PASS 15:36:44 UTC for e1ee035 predates this work. Historical full transcripts, all auxiliary records and exact literature priority not reconciled. Random hopping logarithmic localization is established, e.g. https://doi.org/10.1103/PhysRevB.101.224203 and https://arxiv.org/abs/2609.28688; no claim of priority. No old files, registry, workflows, gates or schedules changed.

## Exact physical model, static and dynamic predictions
N displacements q_i, equal physical mass m, local reciprocal spring/linkage energy (K/2)[q_1^2+sum_{i=2}^N(q_i-r_i q_(i-1))^2], positive lever ratio r_i. A grounded first element removes the free mode. Ideal massless mechanical levers transmit reciprocal forces; inertia or friction of real linkages must be measured separately. H=m sum qdot_i^2/2+potential is conserved after release. Units q length, K force/length, omega0=sqrt(K/m). No encoded frequencies. Let B lower bidiagonal with diagonal 1 and subdiagonal -r_i. Dimensionless squared frequencies are eigenvalues of B^T B. Put w_1=1, w_i=prod_{k=2}^i r_k. Inverse C=B^(-1) has entries w_i/w_j for i>=j, zero otherwise. This follows by substitution in the first-order recurrence. Thus dimensionless smallest frequency omega_min=1/||C||_2, and the physical trace of static compliance is tr[(K B^T B)^(-1)] = K^(-1)||C||_F^2. Each diagonal is measurable by a static local force/displacement experiment. The fraction of the trace contributed by the lowest mode is f=||C||_2^2/||C||_F^2.

For the independent smooth power profile r_i=(i/(i-1))^b, w_i=i^b. Then
F^2=||C||_F^2=sum_{i=1}^N i^(2b) sum_{j=1}^i j^(-2b).
Integral comparison for the inner sum and then outer sum gives
b<1/2: F^2 ~ N^2/[2(1-2b)];
b=1/2: F^2 ~ N^2 log N/2;
b>1/2: F^2 ~ zeta(2b) N^(2b+1)/(2b+1).
The last zeta is an *output* ordinary convergent sum over integer positions, no primes, no zero spectrum and no analytic continuation. At b<1/2 the spectral norm is bounded above by F=O(N), and below by a fixed fraction of N: take a rectangle with j in [N/4,N/2], i in [N/2+1,N], all ratios bounded above and below by positive b-dependent constants; its positive rank-one block norm is order N. Hence omega_min=Theta(N^-1) for b<1/2.
For b>=1/2 let L=floor(N/log N). The rectangle i>L,j<=L is rank one and its squared norm is (sum_{i>L}i^(2b))(sum_{j<=L}j^(-2b)). For b=1/2 this is asymptotic to N^2 log N/2, and for b>1/2 to zeta(2b) N^(2b+1)/(2b+1). Since rectangle norm <= full spectral norm <= F, f->1. Consequently
omega_min ~ sqrt(2)/(N sqrt(log N)) at b=1/2;
omega_min ~ sqrt((2b+1)/zeta(2b)) N^(-b-1/2) for b>1/2.
This is a genuine critical exponent in static response and temporal softening, but it arises from square summability of reciprocal spatial lever products. The exponent b is prescribed in the fabrication, not selected by dynamics. The logarithm is a finite-size correction, NOT a hierarchy of prime logarithmic frequencies.

Independent inertia intervention: vary masses in last half by factor exp(t), hold K and all lever ratios fixed. Dimensionless dynamic inverse factor becomes diag(exp(t/2 on last half)) C. For simple mode, differentiation or Hellmann–Feynman gives d log omega_min/dt=-p/2 where p is its normalized mass-coordinate participation in last half. Simplicity here follows from irreducible tridiagonal B^T B with nonzero off-diagonals. For b>=1/2, the rank-one rectangle above differs from C in relative Frobenius norm o(1), so its leading left singular vector approaches the normalized vector w_i on i>L, zero otherwise (e.g. rank-one gap and variational estimate). Since removed i<=L have negligible sum of w_i^2, p->1-2^(-2b-1) at baseline. Predict limiting slope -3/8 at b=1/2. This independent mass response shows critical softness does not freeze the frequency.

Matched random controls: choose N odd, r_i=exp(a s_i) with exactly half +1 and half -1 signs, a>0 calibrated. Let S_i=log w_i, M=max_{i>=j}(S_i-S_j). Then exp(M) <= ||C||_2 <= N exp(M), so M<=-log omega_min<=M+log N for every arrangement. With the same bond inventory, paired reciprocal signs give uniformly bounded w_i and order N norm by comparison to uniform triangular matrix. Sorted + then - yields M=a(N-1)/2 and exponential softness. Random permutation yields sample-dependent intermediate softening; no probability limit asserted here. The total multiplicative transfer w_N/w_1=1 in all three, but static compliance and lowest temporal frequency differ enormously. Distinct from M56 fixed zero-mode visibility. No prime data in any model. No full density-of-states claim from the minimum alone.

Physical test: fabricate calibrated reciprocal lever chain with fixed m,K, compare smooth profiles on both sides of b=1/2, uniform, paired and randomly ordered reciprocal levers with matched inventory. Measure lowest free oscillation frequency and sum of local static force compliances, then add calibrated masses only to second half and measure frequency slope. For b>=1/2 soft mode should asymptotically exhaust compliance; for b<1/2 no such assertion. Finite-size drift substantial near threshold; linkage mass, spring tolerances, damping and grounding compliance require calibration. Static profile is fabricated, not spontaneously generated. No RH-specific law or decisive broad falsification.

## Executed certificate
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pce113.py. 35 power-profile inverse singular-value computations, 387 matched-inventory computations (3 sizes x [64 bridge+64 paired+1 sorted]), 27 mass-intervention computations. 135 direct small SVD crosschecks (7 power plus 128 random/paired). Initial unscaled normal iteration overflowed for sorted N=1023; corrected by Frobenius scaling, final full run completed exit 0. Max normalized inverse eigen-equation residual 8.390215030232982e-12; max small direct SVD relative discrepancy 3.211875210240578e-13. All final assertions passed. No rigorous floating-point enclosure or independently implemented large eigensolver. At N=16384, b=0,.25,.5,.75,1,1.5, soft compliance fractions .81056947,.89200635,.97602324,.99916583,.99998887,.999999999. b=.5 omega=2.79352095e-5, F^2/(N^2 log N)=.504014; asymptotic omega formula gives ~2.7708e-5 (finite-size convergence, no fitted constant). Effective exponent over N=4096..16384 for b=0,.5,.75,1 is .999934,1.056392,1.252947,1.499973. At N=1023 and a=.35, median -log omega for random bridge, paired, sorted respectively 14.08688681,6.59937474,179.73793403; corresponding median M 11.9,.7,178.85. At N=16384, p for b=.5 and 1 is .77588774,.87500038 versus limits .75,.875. Maximum mass-derivative discrepancy 1.29e-10. Model, lever profiles, a, sizes, random seed, iteration count and tolerance investigator-selected, not fitted. No prime frequency statistic, lab or fresh CI validation; no claim of fundamental discovery.

## Executed replay
~~~python
import numpy as np
from scipy.linalg import svdvals
def calc(w,check=False):
    w=np.asarray(w,float); n=len(w)
    w=w/np.max(w)
    def A(x):return w*np.cumsum(x/w)
    def AT(x):return np.cumsum((w*x)[::-1])[::-1]/w
    F2=np.sum(w*w*np.cumsum(1/w**2))
    scale=np.sqrt(F2)
    def U(x):return A(x)/scale
    def UT(x):return AT(x)/scale
    x=np.ones(n)/np.sqrt(n)
    for _ in range(100):
        y=UT(U(x));x=y/np.linalg.norm(y)
    v=np.linalg.norm(U(x));res=np.linalg.norm(UT(U(x))-v*v*x)/v**2
    s=v*scale
    assert res<1e-7,(n,res)
    assert s*s<=F2*(1+1e-12)
    err=0
    if check:
        B=np.eye(n)-np.diag(w[1:]/w[:-1],-1)
        direct=svdvals(B)[-1];err=abs(s*direct-1);assert err<1e-8,(err,n)
        assert np.max(abs(B@A(x)-x))<1e-8
    return 1/s,F2,s*s/F2,res,err
maxres=maxerr=0
for b in [-.5,0,.25,.5,.75,1.,1.5]:
    vals=[]
    for n in [64,256,1024,4096,16384]:
        z=calc(np.arange(1,n+1,dtype=float)**b,n==64);maxres=max(maxres,z[3]);maxerr=max(maxerr,z[4]);vals.append(z)
    om,F,frac,*_=vals[-1];slope=-np.log(vals[-1][0]/vals[-2][0])/np.log(4)
    print('power',b,'omega',om,'fraction',frac,'effective exponent',slope,'Fscaled',F/(16384**2*(np.log(16384) if b==.5 else 16384**max(0,2*b-1))))
    if b>=.5:assert frac>.70
rng=np.random.default_rng(113)
for n in [64,256,1024]:
    a=.35;m=(n-1)//2; n=2*m+1
    stats=[]
    for typ in ['bridge','paired','sorted']:
        rows=[]
        for k in range(64 if typ!='sorted' else 1):
            s=np.r_[np.ones(m),-np.ones(m)]
            if typ=='bridge':rng.shuffle(s)
            elif typ=='paired':
                q=rng.choice([-1,1],m);s=np.column_stack([q,-q]).ravel()
            logs=a*np.r_[0,np.cumsum(s)];M=np.max(logs-np.minimum.accumulate(logs));w=np.exp(logs)
            z=calc(w,n==63 and typ!='sorted');maxres=max(maxres,z[3]);maxerr=max(maxerr,z[4]);L=-np.log(z[0]);assert M-1e-10<=L<=M+np.log(n)+1e-10
            rows.append([L,M,z[2]])
        q=np.median(rows,axis=0);stats.append(q);print('random',n,typ,'med -log omega, M, fraction',q)
    assert stats[0][0]>stats[1][0]
print('max residual',maxres,'max direct SVD relative error',maxerr)
for b in [0,.5,1.]:
    for n in [256,4096,16384]:
        w=np.arange(1,n+1,dtype=float)**b;mask=np.arange(n)>=n//2
        def mode(t):
            v=w*np.exp(t*mask/2)
            def A(x):return v*np.cumsum(x/w)
            def AT(x):return np.cumsum((v*x)[::-1])[::-1]/w
            x=np.ones(n)/np.sqrt(n)
            for _ in range(60):
                y=AT(A(x));x=y/np.linalg.norm(y)
            u=A(x);s=np.linalg.norm(u);u/=s
            return -np.log(s),np.sum(u[mask]**2)
        e,p=mode(0);h=1e-4;d=(mode(h)[0]-mode(-h)[0])/(2*h)
        assert abs(d+p/2)<1e-8
        print('mass',b,n,'participation',p,'derivative error',abs(d+p/2),'asymptotic',1-2**(-2*b-1) if b>=.5 else None)
~~~

RESUME HERE: manager audit requested, particularly rank-one compliance dominance at b=1/2 and independent inertia slope. Next test the full low-frequency counting or spatial mode structure under independently generated, not prescribed, lever ratios. Avoid repeating M56 chiral zero-mode visibility or M117 smooth logarithmic high-frequency counts. No routine notification.
