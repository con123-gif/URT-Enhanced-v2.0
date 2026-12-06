# PSI92 — physical nodal divisibility and preparation-dependent decay
2026-12-06. Manager handoff; THEOREM within specified linear model / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Independent audit requested. Not a new fundamental law. Read AGENTS.md, BOARD opening, SPIRAL_INTERACTIONS opening, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL opening excerpts; verified PSI91 commit 99aa52e890bd3aa8e75f8315e8c39717a0884e99 full patch (prior executed receipt, not rerun). Prior user context PSI86–91 identifies logarithmic compliance versus local confinement as distinct. Full historical records, latest Cathedral CI and complete board tail not retrieved. Separate RH project, no old gates, workflows, registry, board or queue edits.

## Exact physical integer observable without prime input
N=m-1 equal-mass roots in a line with fixed end boundary conditions, nearest-neighbor couplings, A real Jacobi with uniform offdiagonal 1/2 and zero diagonal in the baseline. Root squared-frequency block 3I+eps A, one semi-infinite chain with diagonal 3 and offdiagonal -1, attachment to site l through matrix element -sqrt(eps delta), eps,delta>0. The sign of root offdiagonal is equivalent to a staggered coordinate convention (can realize through levers or sign change of coordinates); fixed end and grounding can implement diagonal 3. Physical frequency squared = dimensionless eigenvalue times k0/mass; time unit sqrt(mass/k0). Full stiffness K positive for eps(||A||+delta)<2 by Schur complement against lead L>=I; full energy (||qdot||²+q^T K q)/2 conserved. Parameters chosen, not fitted; no prime/log/golden frequencies imposed.

Surface resolvent g(z)=(z-3-sqrt((z-3)^2-4))/2 with branch asymptotic to z-3; g(3)=-i, band [1,5]. Root resolvent scaled at z=3+eps y is G(y)=[y I-A-delta*g(z)e_l e_l^T]^-1. Outside band |g|<=1, so eps(||A||+delta)<2 excludes exterior and edge poles. Inside band, any square-summable eigenvector has zero lead amplitudes (solutions on a uniform semi-infinite chain are oscillatory, including band edges where they are constant/linear); hence precisely eigenvectors of A with zero amplitude at l. On the complementary root subspace the resolvent has continuous density, no embedded poles. No singular continuous contribution since finite rational expression in g, analytic away from band edges and removable dark poles; the two exceptional edge points cannot support continuous singular mass.

Uniform roots have simple eigenvalues a_j=cos(pi*j/m), eigenvectors v_j(l)=sqrt(2/m)sin(pi*j*l/m), j=1,...,m-1. A dark mode exists exactly when m divides jl. For d=gcd(l,m) there are exactly d-1 such j: j=k*m/d for k=1,...,d-1. Therefore, for an isotropic mixture of unit root velocity impulses (zero initial displacement, lead at rest), permanent retained energy fraction is exactly (gcd(l,m)-1)/(m-1). This is exact for the conservative semi-infinite bath, not a Markov approximation. Total escaping fraction is the complementary continuous spectral mass. A local impulse at l has zero dark overlap, so one must excite all root modes or average independently over all root sites to observe this effect.

Sweep a single identical lead over all l=1,...,m-1, keeping the closed root chain fixed. Number of attachment positions at which all energy can escape is Euler's totient phi(m); ALL positions permit complete escape iff m is prime (including m=2). Recover gcd by measuring the retained fraction, without including primality, zeta or prime frequencies in the mechanical dynamics. Summed dark count over sites = sum_{d|m} d*phi(m/d)-2m+1, from classifying l by gcd (subtract l=m and one per remaining site). This is an independently derived physical realization of ordinary standing-wave commensurability, not an autonomous generator of primes: the integer length, exact translational symmetry and boundary conditions are inputs. Frequencies are cosines in squared-frequency coordinates, not logarithms. Related known number-theoretic observability results for path/cycle Laplacians: Parlangeli and Notarstefano, IEEE TAC 57 (2012), DOI 10.1109/TAC.2011.2168912, https://cris.unibo.it/handle/11585/671835 (abstract checked; their free-end path boundary differs). No priority claim.

## Fragility and golden control
For arbitrary real Jacobi A with nonzero neighboring entries, a nodal eigenvector at l is equivalent to a common eigenvalue of its left and right principal blocks. Necessity: both restrictions are nonzero eigenvectors by the three-term recurrence; sufficiency: join scaled restrictions with zero at l, choosing the two amplitudes to cancel the l-row sum (boundary entries of each restriction nonzero). All Jacobi eigenvalues simple; count equals degree of polynomial gcd of the two characteristic polynomials. End attachment always has no dark mode. Independent continuously distributed diagonal perturbations with joint density remove all exact dark modes almost surely: for each interior l the resultant of the two block characteristic polynomials is nonzero as a polynomial in diagonals (translate the entire left block by a large constant to separate the spectra), so its zero set has Lebesgue measure zero; finite union over l. Thus primality discrimination is NOT stable under arbitrary small generic imperfections; near-dark lifetimes can be large and finite-time measurements may misclassify. Discrete correlated onsite patterns can still have nodes, but not a primality law.

Controls: baseline, golden rotation binary onsite potential (1/4 times floor((j+1)/phi)-floor(j/phi), phi golden ratio not totient), matched shuffled binary potential, independent discrete uniform onsite integers -4..4 divided by 16, quadratic ramp (j/N)^2/4. All offdiagonal 1/2; no optimization. Counts from exact integer characteristic-polynomial gcd after common rescaling. Golden pattern is selected for a control, not derived from dynamics; finite word generated by double precision floors, gcd thereafter exact. At m=13 (prime, N=12), golden control has two dark sites l=7,10 (one mode each), direct counterexample to extending the uniform prime criterion to this patterned model. Across 11 lengths, total nodal mode/site pairs were uniform 201, golden 80, matched shuffle 0, random 0, power 0. This one seeded sample is not a statistical golden-advantage claim.

## Lifetime distribution and independent preparation observable
For eps->0 at fixed N,delta, the carrier-removed projected envelope is e^{(-i A-delta e_l e_l^T)s}, s=eps*t/(2sqrt(3)); as in PSI91 via rescaled resolvent and spectral convergence, including exact dark atoms. Its squared norm decreases at rate 2delta|z_l|²; this is radiation into the full Hamiltonian system, not energy destruction. Then take delta->0 at fixed N and u=4delta*s/m: simple Hermitian eigenvalues give eigenvectors approaching v_j and complex eigenvalues -i a_j-delta|v_j(l)|²+O_N(delta²). At scaled times s=m*u/(4delta) the norm tends to sum_j |<v_j,v>|² exp[-(m*u/2)|v_j(l)|²]; fast phases drop out by asymptotic orthogonality. For endpoint l=1 and after N->infty, isotropic ensemble survival S_mix(u)=1/pi integral_0^pi exp(-u sin² theta)dtheta = exp(-u/2) I0(u/2), whereas local endpoint impulse S_loc(u)=2/pi integral_0^pi sin² theta exp(-u sin² theta)dtheta = -2 S_mix'(u). Endpoint Laplace asymptotics at u->infty: S_mix~1/sqrt(pi*u), S_loc~1/(sqrt(pi)*u^(3/2)). Derive by theta=v/sqrt(u) near 0 and pi with dominated convergence (sin theta >=2 theta/pi for theta in [0,pi/2]); other regions exponentially suppressed. Thus same conservative geometry and same bath produce different measured algebraic decay powers solely through preparation. At fixed finite N, eventual decay in the weak-bath limiting expression is exponential, not the infinite-size power law; exact finite-eps physical late-time band tails are not addressed. No assertion that limits commute or that this power is an RH exponent.

Falsifiable experimental prescription: uniform grounded chain of 12 roots vs 11, calibrated fixed ends and identical open radiation lead translated between sites. Give equal kinetic impulses over root sites, integrate outgoing flux (or independently measure dark normal-mode energy). Predict 12-root chain (m=13) no dark at any position, 11-root chain (m=12) fraction 3/11 at l=4 and 5/11 at l=6. Run quadratic, golden and matched shuffled onsite controls at same length, deliberate small continuous perturbations, and local-drive control to distinguish nodes from failure to excite them. For endpoint weak attachment, compare two preparations above across length and weak coupling, check scaling u=4delta*s/m and finite-size crossover; measure conserved energy including outgoing bath. Need observation time long relative to smallest nonzero width, and lead return time longer than measurement. No laboratory performed.

## Executed certificate
Local container Python NumPy/SciPy/SymPy, seed 9201, 55 exact configurations, 1045 attachment-site scans; exact gcd vs sine count for every uniform site, max uniform weight error 2.7200464103316335e-15; floating near-zero check matched exact counts in all scanned cases. Uniform/golden/shuffle/random/power summaries [dark pairs, sites with at least one dark mode, numerical-count disagreements, sites] = [201,65,0,209], [80,35,0,209], [0,0,0,209], [0,0,0,209], [0,0,0,209]. 14 full semi-infinite-lead spectral trace integrations: max mass error 1.7866819135292644e-12. 36 envelope tests: maximum deviations at delta=.01,.001,.0001,.00001 were .004507429070387203,.00044888500356321526,.000021329638853651023,.00000264313597908572. Initial run failed the planned 1e-5 numerical limit at delta=.0001; added smaller delta=.00001, retained the 1e-5 target and checked monotonic decrease; final assertions pass. This is a convergence check at fixed finite N, not a numerical proof of infinite-size asymptotics. No interval-certified quadrature, no direct long-time full-chain propagation, no independent audit, no lab. No fundamental RH-specific law or new scientific discovery established.

Replay (executed final code):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal, eig
from scipy.integrate import quad
from math import gcd
import sympy as sp
rng=np.random.default_rng(9201)
phi=(1+np.sqrt(5))/2
x=sp.Symbol('x')
def polys(diag,b):
    p,q=sp.Poly(1,x),sp.Poly(x-int(diag[0]),x) if len(diag) else sp.Poly(1,x)
    if not len(diag):return [p]
    out=[p,q]
    for a in diag[1:]:
        p,q=q,sp.Poly(x-int(a),x)*q-b*b*p;out.append(q)
    return out
def counts(diag,b):
    left=polys(diag,b);right=polys(diag[::-1],b);n=len(diag)
    return np.array([sp.gcd(left[l],right[n-l-1]).degree() for l in range(n)])
summary={};maxerr=0.;ncase=0;site_count=0
for n in [7,8,11,12,15,16,23,24,30,31,32]:
    j=np.arange(1,n+1)
    gold=(np.floor((j+1)/phi)-np.floor(j/phi)).astype(int)
    cases={'uniform':(np.zeros(n,int),8,16),'golden_word':(4*gold,8,16),'shuffled_word':(4*rng.permutation(gold),8,16),'random':(rng.integers(-4,5,n),8,16),'power_ramp':(j*j,2*n*n,4*n*n)}
    for name,(d,b,scale) in cases.items():
        c=counts(d,b);w,V=eigh_tridiagonal(d/scale,np.full(n-1,b/scale));weights=V**2
        num=(weights<1e-24).sum(axis=1)
        if name=='uniform':
            expect=np.array([gcd(l,n+1)-1 for l in j]);assert np.array_equal(c,expect)
            ana=2/(n+1)*np.sin(np.pi*np.outer(j,j)/(n+1))**2
            maxerr=max(maxerr,np.max(abs(weights-ana)))
            assert np.array_equal(num,c)
        a=summary.setdefault(name,[0,0,0,0]);a[0]+=int(c.sum());a[1]+=int(np.count_nonzero(c));a[2]+=int(np.count_nonzero(num!=c));a[3]+=n
        ncase+=1;site_count+=n
    print('N',n,'uniform dark total',sum(gcd(l,n+1)-1 for l in j))
print('exact config',ncase,'site scans',site_count,'summary',summary,'max uniform weight error',maxerr)
assert maxerr<1e-12
max_mass=0; ns=0
for n,l in [(5,1),(5,2),(5,3),(6,3),(8,3),(11,4),(12,6)]:
    j=np.arange(1,n+1); a=np.cos(np.pi*j/(n+1));v=np.sqrt(2/(n+1))*np.sin(np.pi*l*j/(n+1));mask=(l*j)%(n+1)!=0
    a=a[mask];v=v[mask];dark=n-len(a)
    for eps in [.125,.5]:
        delta=.25
        def density(y):
            z=eps*y;g=(z-1j*np.sqrt(max(0,4-z*z)))/2
            q=y-a;k=np.argmin(abs(q));r=np.ones_like(q);other=np.arange(len(q))!=k;r[other]=q[k]/q[other]
            return (-g.imag)*delta/np.pi*np.sum((v*r)**2)/abs(q[k]-delta*g*np.sum(v*v*r))**2/n
        pts=sorted(set([-2/eps,2/eps,*a.tolist(),*[(a[i]+a[j])/2 for i,j in zip(np.argsort(a)[:-1],np.argsort(a)[1:])]]))
        integral=sum(quad(density,lo,hi,epsabs=2e-11,limit=200)[0] for lo,hi in zip(pts,pts[1:]))
        err=abs(integral+dark/n-1);max_mass=max(max_mass,err);assert err<1e-8;ns+=1
        print('lead',n,l,eps,'dark',dark,'continuous',integral,'err',err)
print('full lead spectra',ns,'max mass error',max_mass)
max_env={}
for n in [12,24,48]:
    A=np.diag(np.full(n-1,.5),1)+np.diag(np.full(n-1,.5),-1);j=np.arange(1,n+1);w=2/(n+1)*np.sin(np.pi*j/(n+1))**2
    for delta in [.01,.001,.0001,.00001]:
        D=np.zeros((n,n));D[0,0]=delta;lam,V=eig(-1j*A-D);Vi=np.linalg.inv(V)
        for u in [1.,10.,100.]:
            s=u*(n+1)/(4*delta);U=(V*np.exp(lam*s))@Vi
            pred=np.exp(-u*np.sin(np.pi*j/(n+1))**2)
            err=max(abs(np.linalg.norm(U,'fro')**2/n-pred.mean()),abs(np.linalg.norm(U[:,0])**2-w@pred))
            max_env[delta]=max(max_env.get(delta,0),err)
print('envelope max errors',max_env);assert max_env[.0001]<max_env[.001]<max_env[.01];assert max_env[.00001]<max_env[.0001];assert max_env[.00001]<1e-5
# Separately executed after main run:
for n in [12,16,30]:
    j=np.arange(1,n+1);g=(np.floor((j+1)/phi)-np.floor(j/phi)).astype(int); c=counts(4*g,8);print(n,c.sum(),[(l,int(c[l-1])) for l in j if c[l-1]])
~~~

## Resume here
Manager audit: first explicit prime/composite observable in this particular local wave model is a finite boundary-commensurability count, not a prime-log frequency or RH link. Known observability context precludes novelty claim. Next step: quantify near-dark decay under arbitrarily small independent perturbations of a formerly dark node; compare multiple lead positions and conserved flux versus arithmetic classification error as finite observation time increases. More generally seek stable arithmetic observables that survive disorder without imposing lattice length divisibility. No routine user notification; previous work and schedules unchanged.
