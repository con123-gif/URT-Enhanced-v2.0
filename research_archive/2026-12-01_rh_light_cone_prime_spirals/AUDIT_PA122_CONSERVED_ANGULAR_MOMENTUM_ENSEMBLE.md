# PA122 — angular-momentum conditioning changes the logarithmic collapse threshold
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated classical ensemble theorem. P1/G1 OPEN.

## Preflight / scope
Read AGENTS, state 91e1c96f, old log 4fccb595, protocol ca67d897, continuity 61459cfd, board 84d9e91d (M122), OBLIGATIONS 19270988, PA121 b3b93f5b; CI summary d5ec0854 (predates this note). M122 is the direct source of the planar three-body log Hamiltonian and unconstrained ensemble theorem. PA121 fixed angular momentum pertains to an isolated two-body orbit, not this ensemble. M121 and M122 distinguish earlier M69/M73; not all primary historical files or Nov23-Dec1 discussions recovered. No priority claim. Separate RH lane: no edits to old queue, registry, physical gates or protected workflows.

## Audit of M122: ACCEPT with scope
Use equal unit masses after COM removal, orthonormal planar Jacobi x,y, q=(x,y) in R^4, R=|q|, n=q/R, Hamiltonian H=p^2/2+G log R+U(n), G=sum g_ij>0, reference radius 1. All logarithms act on dimensionless distances. Binary collision circles in S^3 are disjoint because simultaneous distinct binary collisions imply q=0. Each has transverse dimension two; near pair ij the shape factor exp(-4U/G) is comparable to s^(-4g_ij/G) and area to s ds times bounded angular measures. Thus full sublevel and shell measure finite iff all g_ij/G<1/2. Direct radius integration gives Omega(E)=exp(4E/G)/4 times Gaussian integral times angular integral; shell density is 4 Omega/G when finite. On shell integrate R first with delta(E-H), obtaining exp(-4K/G), so momentum Gaussian in four dimensions and K Gamma(2,4/G) (shape, rate). Mean G/2, variance G^2/8. Canonical radial integral diverges at one or both ends for every inverse temperature. For confining positive homogeneous degree a, integrating radius yields (E-K)^(4/a-1) on shell, hence K/E Beta(2,4/a), correctly normalized. These are ensemble statements, not trajectory ergodicity. M122's individual angular momentum exchange and conservation measurements are author-only; not independently replayed here.

## New exact discriminator: fix the actual conserved total angular momentum
Let J act as 90-degree rotation on both Jacobi planes, L=(Jq) dot p, and define D(E,l)=integral delta(E-H) delta(l-L) dq dp (density per angular momentum, not division by a rotation-group volume). For R>0 resolve p into component along Jn and three perpendicular components. Delta(l-L) fixes that component to l/R and gives factor 1/R. Consequently
D(E,l)=4 pi sqrt(2) integral_S3 dn integral_0^infty R^2 [E-U(n)-G log R-l^2/(2R^2)]_+^(1/2) dR.
The formula is valid for shell density, with extended nonnegative integrals; it is not a probability until finite and positive. The angular momentum and its square retain their physical dimensions (mass=1 in these coordinates). In general use mass-weighted Jacobi coordinates and restore r0. With R*=exp((E-U)/G) and t=log(R*/R),
D(E,l)=4 pi sqrt(2) exp(3E/G) integral exp(-3U/G) F(l/R*) dn,
F(b)=integral_0^infty exp(-3t) [G t - b^2 exp(2t)/2]_+^(1/2) dt.
F(0)=sqrt(G) Gamma(3/2)/3^(3/2), and 0<=F(b)<=F(0). Dominated convergence gives F(b)->F(0) as b->0. Near any binary circle U tends to -infinity (all bonds attractive), so R* tends to infinity and l/R* tends uniformly to zero for each FIXED finite l. Away from these circles all factors are bounded. Thus for EVERY finite l and E, D(E,l) is finite and positive iff max(g_ij/G)<2/3; equality has logarithmic divergence and stronger bonds power divergence. This is a different threshold from M122's 1/2, not a contradiction: integrating over all l changes the measure, and can diverge even if each fixed-l density is finite. The critical fractions are codimension/constraint effects and cannot be evidence of RH. No fixed-L inference from unconstrained canonical statistics. Under exact scale transformation D(E+G log lambda,lambda l)=lambda^3 D(E,l). At l=0 the kinetic distribution is exactly Gamma(3/2,3/G) by radius-first integration of the remaining three Cartesian momentum components in an orthonormal local frame. Mean still G/2, but variance G^2/6, a factor 4/3 over the unconstrained variance G^2/8 when both ensembles exist. For confining homogeneous V>0 of degree a at l=0, K/E instead Beta(3/2,3/a). No fixed nonzero-l Gamma claim.

Physical distinction: prepare independently sampled COM-zero ensembles at fixed energy, with and without angular momentum conditioning, using calibrated log forces; compare kinetic-energy variance and occupancy in increasingly narrow binary shape annuli. The ratio 4/3 requires the ideal normalized ensembles; a finite core, box, finite angular momentum resolution or biased sampling can change it. The unconstrained and fixed-L shape-annulus thresholds are respectively 1/2 and 2/3. Fixed physical core is NOT fixed shape cutoff. For a specific binary pair set x small and y large in Jacobi coordinates, r=|x|, v=|y|; V=g log r+(G-g) log v+C+O(r/v) uniformly in angle. The outer radius v* grows as r^(-g/(G-g)); integrating v over a fixed fractional band below v* gives shell mass per dr of order r v*^2 unconditioned and r v* at fixed finite l (1/R factor, centrifugal term vanishes on band). This gives a local physical-cutoff divergent contribution when 2g/(G-g)>=2 or g/(G-g)>=2 respectively; equality logarithmic. In this sector the exponents for integrated power divergence as physical r cutoff tends to zero are 2g/(G-g)-2 and g/(G-g)-2, rather than the shape exponents 4g/G-2 and 3g/G-2. This is a local lower-bound mechanism, not an asserted complete finite-core asymptotic. A true smooth core modifies Hamiltonian and must be tested separately.

## Executed local certificate
Python/SciPy in container /tmp/pa122.py, 84 independent local band quadratures (seven profiles, three angular momentum conditions, two bands, two resolutions); plus 24 scalar normalization/moment quadratures for two dimensions and three homogeneous exponents. All assertions passed. G=1 E=0; u=|x|^2/R^2, relative phase uniform. Compare bands z=log u in [-30,-20] and [-40,-30]. Predicted ratio exp(-10*(1-d*g12/2)), d=4 unconstrained, 3 fixed L. For g12=.6 measured ratios 7.38905609845 (unconstrained), .367879441106 (L=0), .367881798967 (L=1): divergence becomes convergence with angular momentum conditioning. At g12=2/3 fixed-L ratio 1.00000114391 (L=1), versus unconstrained 28.0316248938. Strong .75: 148.413159102, 3.49034295731, 3.49034337092. Flat, inverse-square-root and random positive controls included. Max relative refinement discrepancy 1.22125e-14; max asymptotic ratio discrepancy .00319297 (flat L=1), expected finite-cutoff effect. Normalized kinetic-energy variances .125 and .166666666666281 for d=4 and 3. Homogeneous power controls a=.5,1,2 reproduced analytic Beta moments. No full angular normalization, physical-core numerical experiment, laboratory, independent CI replay, long-time sampling or new dynamical conservation simulation. Quadratures support exact local predictions, not infer asymptotic theorem from finite samples. Profile choices, seed, cutoffs and tolerances investigator-selected, no fitted constants or arithmetic inputs.

Replay (executed):
~~~python
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import lambertw, gamma, beta
from scipy.integrate import quad
rng=np.random.default_rng(122)
profiles={'flat':np.ones(3)/3,'power':np.array([1.,2**-.5,3**-.5]),'random':rng.uniform(.8,1.2,3),'half':np.array([.5,.25,.25]),'between':np.array([.6,.2,.2]),'two-thirds':np.array([2/3,1/6,1/6]),'strong':np.array([.75,.125,.125])}
profiles={k:g/g.sum() for k,g in profiles.items()}
F0=gamma(1.5)/3**1.5
def band(g,lo,hi,L,N):
    a,w=leggauss(N); z=(lo+hi)/2+(hi-lo)*a/2; u=np.exp(z)[:,None]
    c=np.cos(2*np.pi*np.arange(N)/N)[None,:]
    A=.5*u+1.5*(1-u); B=np.sqrt(3*u*(1-u))
    U=.5*(g[0]*np.log(2*u)+g[1]*np.log(A+B*c)+g[2]*np.log(A-B*c))
    if L is None: y=np.exp(z[:,None]-4*U)
    elif L==0: y=np.exp(z[:,None]-3*U)
    else:
        lam2=L**2*np.exp(2*U); ok=lam2<1/np.e
        x=np.where(ok,lam2,0.1)
        low=-lambertw(-x,0).real/2; high=-lambertw(-x,-1).real/2
        v=(a+1)*np.pi/2; t=low[...,None]+(high-low)[...,None]*(1-np.cos(v))/2
        jac=(high-low)[...,None]*np.sin(v)*np.pi/4
        f=np.sum(w*np.exp(-3*t)*np.sqrt(np.maximum(t-x[...,None]*np.exp(2*t)/2,0))*jac,axis=-1)/F0
        y=np.exp(z[:,None]-3*U)*np.where(ok,f,0)
    return np.dot(w,np.mean(y,axis=1))*(hi-lo)/2
max_ref=max_pred=0.; count=0
for k,g in profiles.items():
    for L in [None,0,1]:
        vals=[]
        for N in [48,96]:
            vals.append(np.array([band(g,-30,-20,L,N),band(g,-40,-30,L,N)])); count+=2
        ref=np.max(abs(vals[0]/vals[1]-1)); max_ref=max(max_ref,ref)
        ratio=vals[1][1]/vals[1][0]
        p=np.exp(-10*(1-(4 if L is None else 3)*g[0]/2))
        err=abs(ratio/p-1); max_pred=max(max_pred,err)
        assert ref<1e-8 and err<(0.005 if L==1 else 1e-7),(k,L,ref,err)
        print(k,L,ratio,p,err)
print('band quadratures',count,'max refinement',max_ref,'max asymptotic discrepancy',max_pred)
for d in [4,3]:
    b=d/2; rate=d
    moments=[quad(lambda k: k**(b-1+j)*np.exp(-rate*k)*rate**b/gamma(b),0,np.inf,epsabs=1e-11)[0] for j in range(3)]
    assert np.allclose(moments,[1,.5,.25+1/(2*d)],rtol=1e-9,atol=1e-10)
    print('log dimension',d,'mean',moments[1],'variance',moments[2]-moments[1]**2)
    for s in [.5,1.,2.]:
        a=d/s
        m=[quad(lambda k:k**(b-1+j)*(1-k)**(a-1)/beta(b,a),0,1,epsabs=1e-11)[0] for j in range(3)]
        assert np.allclose(m,[1,b/(b+a),b*(b+1)/((b+a)*(b+a+1))],rtol=1e-9,atol=1e-10)
        print('power dimension',d,'s',s,'mean',m[1],'var',m[2]-m[1]**2)
~~~

## Manager handoff / RESUME HERE
M122 accepted; the additional fixed-L threshold explicitly demonstrates that a half threshold in this mechanical system is ensemble-dependent rather than a universal critical line. The model contains no independently generated arithmetic spectrum. No general RH physical-law falsification. Before further scale-free ensemble claims, specify conserved-charge conditioning and distinguish shape cutoff from physical core. Certification lane owns full angular/core quadrature; no duplication. Move to genuinely autonomous scale-selection mechanism, unless a new independent observable requires this ensemble. No notification; no old research or schedule edits.
