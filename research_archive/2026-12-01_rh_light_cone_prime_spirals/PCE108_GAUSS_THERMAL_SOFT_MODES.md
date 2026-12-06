# PCE108 — thermal soft modes in the locally generated Gauss-balanced lattice
2026-12-06. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped equilibrium asymptotic and local numerical checks. P1/G1 OPEN. Manager audit requested. Follow-up to PCE107 (14c2bc89a675109bbeade76678931bf213067079) and PCE106 (96aabff816b59cd750c63dbe9a89b057c2ec1edb). AGENTS, state/log/protocol/continuity heads, BOARD M112 tail and CONE_ENERGY tail read. Board M112 concerns reciprocal contact stability, not this thermal model. Full historical reconciliation and fresh CI not recovered. No old gates, other lane files, workflows or schedules changed.

## Physical model, exact soft gap and independent thermal observable

Same one-dimensional ring, N sites, p hard-core charges with gcd(p,N)=1, rho=p/N. Link displacement e_j has discrete Gauss increment e_j-e_(j-1)=b_j-rho, b_j in {0,1}; fixed fractional flux class. U=U0 sum e_j^2/2, U0 independently calibrated energy, tau=k_B T_phys/U0. This is the canonical classical distribution over all allowed integer lifts in that flux class, not real-time Hamiltonian dynamics or a claim of thermalization. Nearest-neighbor charge hops can change one link by one integer; coupling to a heat bath obeying detailed balance is the proposed preparation. No primes, golden ratio or zeta frequencies enter the energy. Density and temperature are independent controls.

Ground field g_j is the unique nearest-zero representative of each residue, all in (-1/2,1/2), equally spaced, as in PCE107. Write e_j=g_j+m_j, m_j integer. Excess energy in units U0 is D=sum_j (m_j^2/2+g_j m_j). Each nonzero m_j costs at least d_j=1/2-|g_j|. At the global max/min, the corresponding 10/01 hop is allowed, by Gauss increments. Hence the exact first excitation gap is min_j d_j, not a size-independent activation energy. For residue class g_j congruent to (1/3-j*p)/N modulo 1, N*gap=1/6 for odd N and 1/3 for even N, checked numerically below. This is a thermal energy gap, NOT the normal-mode frequency gap. It excludes a uniform Arrhenius activation energy in the thermodynamic limit for this fixed-density family.

## Rigorous low-temperature partition sandwich
Assume rho remains in [a,1-a], a>0, and consider tau down to zero with N*tau tending to infinity. Choose fixed r in (0,a/2), for instance r=a/3. The soft set S={j:d_j<r} consists of links near extrema. Each admits its preferred single hop (m=-sign(g)): e_j near +1/2 cannot have predecessor greater or successor greater, since any positive increment is 1-rho>=a and any negative increment is -rho<=-a. The opposite holds near -1/2. No two soft links are adjacent: two same-sign extremal links differ by <r<a; opposite signs differ by >1-2r>1-a, whereas a Gauss increment has magnitude in [a,1-a]. Thus any subset of these hops is compatible, with additive cost d_j. Lower bound on the relative partition function Z=sum_allowed exp(-D/tau) is product over S of (1+exp(-d_j/tau)). Upper bound drops all Gauss constraints on the m_j and is product_j sum_m exp(-(m²/2+g_j*m)/tau). Besides the preferred lift, all nonzero lifts cost at least 1/2 (the opposite unit lift), and those |m|>=2 cost at least |m|(|m|-1)/2. Uniformly in g, the upper product logarithm per site differs from (1/N)sum log(1+exp(-d_j/tau)) by O(exp(-1/(2tau))). The lower differs by at most exp(-r/tau). Riemann sum of this bounded-variation function on the equally spaced residues differs from its integral by O(1/N), uniform in tau. Integral =2 tau integral_0^(1/(2tau)) log(1+exp(-u)) du = pi² tau/6 + O(tau exp(-1/(2tau))); the infinite integral is pi²/12 by the absolutely integrated alternating exponential series. Consequently

log Z/N = pi² tau/6 + O(1/N + exp(-r/tau)).
F-F0 = -U0*tau*log Z, so excess free energy per site is -U0*pi²*tau²/6 + o(U0*tau²).

Energy follows rigorously from convexity of f(beta)=log Z/N in beta=1/tau, whose derivative is -<D>/N. Apply upper/lower secant inequalities at beta(1±epsilon), use above asymptotic along N/beta -> infinity, then epsilon down to zero. This gives <D>/N ~ pi² tau²/6. No heat-capacity derivative asymptotic is claimed. Likewise include a bounded source h times count of m_j !=0 in the log weights. Same sandwich, uniform for h in a compact interval, gives log Z(h)/(N*tau) -> 2 integral_0^infinity log(1+exp(h-u))du. Convex secants at h=0 yield mean fraction of non-ground field links ~ 2 log(2)*tau. These are field defects, not necessarily the same as changed occupation sites. Thus arbitrarily soft excitations coexist with a quadratic energy correction. Neither exponent nor coefficient is unique to golden fillings; only density away from endpoints and coprimality are required.

## Exact flux/arrangement factorization and wave prediction
Let Q/N=Var_j(e_j), and c=mean_j e_j. U/U0=N*(Q/N+c²)/2. For a fixed occupation word the allowed global lifts give c modulo 1. Translation by one site changes this offset by ±p/N modulo 1 to restore fixed residues. Coprimality ensures each cyclic orbit has exactly N distinct words (otherwise a repeated block would imply a common divisor). Thus summing the N translations and all global integer lifts runs through c=c0+l/N exactly once for each orbit; the offset c0 modulo 1/N is common to all words since sum_j e_j modulo 1 is fixed by the residue class. Q/N is unchanged by translations or lifts. The canonical measure factors EXACTLY into an arrangement-orbit weight and a discrete Gaussian in c, with weights exp(-N*c²/(2*tau)). In the joint limit N*tau->infinity a rescaled Gaussian Riemann sum gives <c²>~tau/N=o(tau²). Ground <g²>=(1-N^-2)/12+c_ground² with c_ground=O(1/N). Therefore

< Q/N > = 1/12 + (pi²/3)*tau² + o(tau²).

Prediction: prepare a charged inertial ring in canonical equilibrium, freeze occupations for each wave measurement, attach inertias I0*(1+b_j) and identical torsion springs J. PCE106 gives dimensionless squared frequency lambda=I0*omega²/J=k²/mu - B*k^4+O_N(k^6), mu=1+rho, B=1/(12mu)+(Q/N)/mu³. Thus the mean quartic dispersion coefficient increases from its balanced thermodynamic value by pi²*tau²/(3*mu³)+o(tau²), with a separately measurable linear field-defect fraction and soft gap. Order of limits: extract finite-cell derivative k->0 first, then N*tau->infinity and tau->0. No assertion of uniform finite-k or annealed/mobile-charge wave dynamics. The prediction requires calibrated U0, thermal bath, frozen-readout separation, and no additional interactions. No physical experiment performed.

## Executed local certificate
OPENBLAS_NUM_THREADS=1 python /tmp/pce108.py in local sandbox, final exit 0. Transfer-matrix sum exactly enumerates constrained configurations within |m_j|<=M via trace, with propagated moments; 8 fillings (including even N=144 and two non-golden N=1597 fills), 5 temperatures, two truncations M=1,2: 80 partition/moment calculations. 512 frozen occupation controls (32 random and 32 power-law biased at each filling; not Gibbs ensembles). Maximum difference in first six physical outputs between truncations 1.013e-13. Checked product bounds, exact gap scaling and discrete Gaussian mean-square flux at every temperature. At N=1597,p=610, tau=.005,.01,.02, energy ratios to pi²*tau²/6 were .999867575,.999966894,.999990597; Q/N=.083412449,.083656058,.084636756; defect fractions .006932017,.013863216,.027726020. Random/power-law frozen controls at that filling gave mean Q/N=34.90552 and 2624.09355. At tau=.08 energy ratio fell to .87616 (as expected outside asymptotic regime); non-golden p=667,593 gave .90095,.86699. Finite calculations use double precision and numerical truncation comparison, not certified infinite-moment errors. Initial run failed because comparison incorrectly included the distinct independent-field upper partition bounds for the two truncations; corrected comparison to physical outputs only, bounds still separately asserted. No wave eigensystem was recomputed in this run; dispersion follows from the prior finite-cell derivative, not a fresh wave simulation. No CI, laboratory test, independent replay or novelty claim. Investigator chose flux sector, classical model, bath, density, temperatures, random seeds and control preparation laws without fitting. No universal arithmetic frequency generation found.

## Replay (final executed code)
~~~python
import numpy as np
from math import gcd,pi

def ground(n,p):
    e=(((-np.arange(n,dtype=np.int64)*p)*3+1+3*n//2)%(3*n)-3*n//2)/(3*n)
    b=np.rint(e-np.roll(e,1)+p/n).astype(int)
    assert np.all((b==0)|(b==1)) and b.sum()==p
    assert abs(np.var(e)-(1-n**-2)/12)<1e-14
    return e,b

def calc(n,p,t,mmax=2):
    e,b=ground(n,p); m=np.arange(-mmax,mmax+1); d=len(m)
    P=np.eye(d); U=np.zeros_like(P); S=U.copy(); S2=U.copy(); D=U.copy(); logZ=0.
    for j in range(n):
        x=e[j]+m; du=(x*x-e[j]**2)/2
        a=((b[j]+m[None,:]-m[:,None]>=0)&(b[j]+m[None,:]-m[:,None]<=1))*np.exp(-du/t)[None,:]
        P1=P@a; U1=U@a+P1*du; Sa=S@a; S1=Sa+P1*x; S21=S2@a+2*Sa*x+P1*x*x; D1=D@a+P1*(m!=0)
        scale=np.max(P1); logZ+=np.log(scale); P,U,S,S2,D=[v/scale for v in (P1,U1,S1,S21,D1)]
    z=np.trace(P); logZ+=np.log(z); u=np.trace(U)/z/n; mean=np.trace(S)/z/n; mean2=np.trace(S2)/z/n**2; defects=np.trace(D)/z/n
    q=np.mean(e*e)+2*u-mean2
    delta=.5-np.abs(e); r=min(p/n,1-p/n)/3
    lo=np.logaddexp(0,-delta[delta<r]/t).sum()/n
    xx=e[:,None]+m; du=(xx*xx-e[:,None]**2)/2; hi=np.log(np.exp(-du/t).sum(axis=1)).mean()
    assert lo-1e-12<=logZ/n<=hi+1e-12
    return np.array([logZ/n,u,q,defects,mean,mean2,lo,hi])

def controls(n,p):
    rng=np.random.default_rng(108+n+p); a=[]
    for power in [0,1.5]:
        w=np.arange(1,n+1,dtype=float)**power;w/=w.sum(); vals=[]
        for _ in range(32):
            b=np.zeros(n);b[rng.choice(n,p,replace=False,p=w)]=1
            vals.append(np.var(np.cumsum(b-p/n)))
        a.append(np.mean(vals))
    return a

if __name__=='__main__':
    maxdiff=0; nrun=0
    for n,p in [(55,21),(89,34),(144,55),(233,89),(987,377),(1597,610),(1597,667),(1597,593)]:
        assert gcd(n,p)==1
        e,b=ground(n,p);delta=.5-np.abs(e);j=np.argmin(delta)
        assert (b[j],b[(j+1)%n])==((1,0) if e[j]>0 else (0,1))
        print('gap',n,p,delta[j], 'N*gap',n*delta[j], 'controls',controls(n,p))
        for t in [.005,.01,.02,.04,.08]:
            a=calc(n,p,t);c=calc(n,p,t,1);maxdiff=max(maxdiff,np.max(abs(a[:6]-c[:6])));nrun+=2
            print(n,p,t,'logZ/u ratios',a[0]/(pi*pi*t/6),a[1]/(pi*pi*t*t/6),'Q,defect',a[2],a[3],'bounds',a[6:8], 'mean2',a[5])
            assert np.max(abs(a[:6]-c[:6]))<1e-7
            h=np.arange(-max(100,int(20*np.sqrt(n*t))),max(100,int(20*np.sqrt(n*t)))+1)/n+np.mean(e); w=np.exp(-n*h*h/(2*t)); theta2=np.sum(h*h*w)/np.sum(w); assert abs(a[5]-theta2)<1e-10
            assert abs(n*delta[j]-(1/6 if n%2 else 1/3))<1e-10
            if n>=987 and t<=.02: assert abs(a[0]/(pi*pi*t/6)-1)<.01 and abs(a[1]/(pi*pi*t*t/6)-1)<.025
    print('runs',nrun,'max trunc diff',maxdiff)
~~~

RESUME HERE: finite-temperature Gauss field generates universal low-T soft defect statistics across coprime densities, not a special golden or prime hierarchy. Manager audit requested. Next investigate real-time reversible charge-wave coupling and whether mobile charges screen the predicted frozen quartic wave observable, with detailed-balance bath and frozen versus annealed controls. Do not repeat static equilibrium sweeps. No substantial fundamental discovery or decisive broad falsification; no user notification. Preserve schedules.
