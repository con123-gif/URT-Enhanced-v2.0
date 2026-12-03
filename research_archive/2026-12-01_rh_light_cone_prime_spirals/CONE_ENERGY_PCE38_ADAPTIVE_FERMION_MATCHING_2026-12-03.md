# PCE38 — adaptive hopping, exact matching ground state, and flux survival under finite pinning
2026-12-03. Cone Energy lane. Preflight: root AGENTS blob 8db0201d, continuity protocol, manager BOARD through P-M39, and direct predecessor PCE37 at cb5594dfc2bdd77d233c903c97d97eff7c18c246 (full commit patch checked). PCE37 clean fixed-magnitude opposite-parity ring generated nonzero flux, but heterogeneous fixed links suppressed it in sampled controls. It explicitly left finite elastic adaptation open. PCE35 single-wave ground zero-flux and PCE36 excited-branch saddle are predecessor results as recorded in PCE37, not independently rerun here. Full auxiliary archive and historical conversation transcripts not recovered; no old Cathedral gate or queue changes. Manager owns BOARD; this file is the handoff. Scope: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the following exact results, numerical checks locally executed, P1/G1 OPEN. No originality or empirical claim.

## 1. Exact adaptive matching theorem (native zero-rest quadratic springs)
Let G be any finite simple bipartite graph with parts a,b and matching number r=min(a,b), and q independent distinguishable spinless fermion species, each in a fixed number sector 0<=m_i<=n=a+b. No interactions, diagonal site potentials or mandatory nonzero links. All species see the same hopping matrix B (a by b), B_uv=t_uv exp(i theta_uv) on edges and zero elsewhere. H1=-[[0,B],[B*,0]]. Hopping t has energy units. Each signed hopping is an independent elastic coordinate with energy k t_e^2/2, k>0 equal effective stiffness in hopping coordinates (units inverse energy); kinetic terms positive and minimized at zero momentum. Arbitrary field variables F enter phases; their field energy U(F)>=0, with U(0)=0 and U(F)>0 for F!=0. No imposed arithmetic, no external field bias.

Singular values s_j>=0 in decreasing order give one-body eigenvalues -s_1,...,-s_r, |a-b| additional zeros, +s_r,...,+s_1 (including singular zero values). The fixed-number many-fermion ground energy for a species is -sum_(j=1)^min(m,n-m,r) s_j by filling the lowest eigenvalues and particle-hole symmetry. Hence define nonincreasing c_j = # species with min(m_i,n-m_i,r)>=j. The total ground matter energy is -sum_j c_j s_j. Frobenius equality sum_e t_e^2=sum_j s_j^2 gives the exact global completion of squares
 E(t,F) = -sum_j c_j^2/(2k) + (k/2) sum_j (s_j-c_j/k)^2 + U(F).
Here E is the Born-Oppenheimer lowest matter energy plus static elastic and field energies; any non-ground-state matter vector or finite kinetic energy can only raise the total. The bound is achievable at F=0: select any matching of size r, assign its jth edge t=c_j/k, zero all remaining edges. B then has exactly the desired singular values, independent of link phases. Thus EVERY global ground configuration has F=0, with singular spectrum c/k; not every minimizer need have matching support. Inertia and graph cycle lengths are irrelevant under these assumptions. This is not a claim of convergence under conservative dynamics, or that there is a unique ground state.

Consequences: for any even ring with shared signed elastic links and uniform zero-rest quadratic costs, opposite parity alone cannot generate ground-state flux once amplitudes can relax, even though the fixed-magnitude ring in PCE37 does. For fillings (1,2), c=(2,1,0,...); minimum -5/(2k), independently of ring length >=4. Occupied one-body scales are integer multiples of 1/k, not log primes. A physical test would independently calibrate spring energy vs hopping and verify that permitting links to weaken to zero removes equilibrium flux while giving the predicted ground energy and singular spectrum. Distinguish equilibrium from metastable circulation. For unequal k_e >= k_min, same lower bound with k_min holds, and is saturated if minimum-cost edges contain a matching supporting all positive c_j. Other heterogeneous cost patterns, nonzero-rest springs, constrained hopping signs/magnitudes, interactions, nonbipartite graphs and field-dependent spring energies are outside this theorem.

## 2. Constructive finite-pinning survival bound (different physical model)
Now on an even cycle choose preferred positive magnitudes b_e, sign-symmetric potential K sum_e (|t_e|-b_e)^2/2. It is quadratic in each magnitude well (not native zero-rest springs; cusp at t_e=0). Let W_b(F)=min over shared hopping sign patterns of fixed-magnitude ground matter energy plus kappa F^2/2, kappa>0. Since only total phase matters on a cycle, signs are equivalent to one common shift 0 or pi. Let W_K(F) also minimize over freely relaxed nonnegative magnitudes. The one-body ground-state projector P for each species obeys 0<=P<=I, hence |P_uv|<=1/2: positivity of both P and I-P gives |P_uv|²<=min(P_uu P_vv,(1-P_uu)(1-P_vv))<=1/4 (or use ||2P-I||<=1). Thus the absolute matter energy change between t and b at fixed signs and phases is bounded by q sum_e |t_e-b_e| via the variational principle. Minimizing over signs preserves the Lipschitz bound. Complete squares in magnitude deviations to obtain the uniform two-sided bound
 W_b(F)-q² L/(2K) <= W_K(F) <= W_b(F),   L=# links.
No smoothness of the ground energy required. For the uniform preferred magnitude clean ring and opposite parities, PCE37 gives explicit F_*>0 and delta=W_b(0)-W_b(F_*)>0. Therefore
 K > q² L/(2 delta)
 guarantees that EVERY global relaxed equilibrium has nonzero field: W_K(F_*)<=W_b(F_*)<W_K(0). More generally if W_b(F)-W_b(F_*)>=d>q²L/(2K) for |F|<=f0, all relaxed minima have |F|>f0. For fixed b and quadratic field penalty minima exist by continuity and coercivity. Continuity in b and kappa (or explicit bound q||delta b||_1 for each W_b) implies an open set of finite K, b and kappa where flux survives; no clean-ring exact degeneracy is needed once this strict gap condition holds. A sufficient robustness condition is delta -2q||b'-b||_1 > q²L/(2K), at unchanged kappa. This is conservative, not a necessary threshold. For same parity the PCE37 sign-compensation result still enforces zero field at every K. Quantitative physical discriminator: compare calibrated zero-rest springs against finite positive preferred magnitudes with same two particle populations; measure gap delta by constrained spectroscopy, then test the sufficient stiffness inequality and equilibrium field. No inertia tuning, zeta input or fitted parameter; inertia determines dynamics, not these static comparisons. A quantum dynamical field could preserve zero mean by tunneling between classical opposite minima; not modeled here.

## 3. Executed local experiment
NumPy/SciPy local container, single BLAS thread, no CI replay asserted. 540 randomized phase comparisons across 4 bipartite sizes, three graph families (cycle-support, complete, sparse random containing matching), five filling pairs/triples, three common stiffnesses and three uniform/power/random hopping profiles. 180 matching saturation evaluations (4*3*5*3). Max spectrum discrepancy 2.1316282072803006e-14; max bound violation 0; max matching saturation discrepancy 4.440892098500626e-16. All assertions passed. For rectangular case cycle-support leaves surplus sites isolated, permitted by theorem; no connectedness assumed.
576 L-BFGS-B starts (72 parameter cases, two sign sectors, four field starts), K=1,10,100,1000, kappa=.3, L=6,8,12, same/opposite parity, uniform/power/random preferred magnitudes. Zero reported optimization failures. 216 extra Lipschitz comparisons; max observed lower-bound and Lipschitz violations zero. These are finite heuristic minimizations, not certified global minima. Uniform opposite parity observed flux by K:
 L=6: 1.1e-7, .39587552, .37663692, .37465936.
 L=8: 2.2e-7, 7e-8, .24868076, .24748254.
 L=12: 5.3e-7, 0, .12731305, .12682728.
 Only L=6,K=1000 meets the deliberately conservative sufficient inequality among these cases; all observed nonzero values outside the sufficient region remain numerical candidates. For that certified case relaxed ||t-b||_2=.00214265; F=.37465936 vs fixed .37443896. All 24 opposite parity nonuniform cases had numerical F<=4.2e-7 (not a proof of zero for arbitrary disorder); all 36 same-parity cases F<=5.3e-7. Control ranges, sizes, stiffnesses, seed and numerical tolerance investigator-selected without fitting. No laboratory validation, dynamic relaxation simulation, independent audit, rigorous optimizer enclosure or comprehensive prior-art assessment. Distinct from PCE37 fixed-magnitude result: native quadratic exact exclusion extends to arbitrary species count and graphs with full matching, while finite nonzero-rest pinning has a rigorous sufficient existence/robustness region.

### Reproduction (executed local script, formatting normalized)
~~~python
import numpy as np
from scipy.optimize import minimize, brentq
rng=np.random.default_rng(381203)
def mat(a,b,edges,t,F):
    B=np.zeros((a,b),complex)
    for (i,j),x,phase in zip(edges,t,F): B[i,j]=x*np.exp(1j*phase)
    return B
def coeff(a,b,fill):
    n=a+b;r=min(a,b)
    return np.array([sum(min(m,n-m,r)>j for m in fill) for j in range(r)])
def matter(B,fill):
    H=np.block([[np.zeros((B.shape[0],B.shape[0])), -B],[-B.conj().T,np.zeros((B.shape[1],B.shape[1]))]])
    e=np.linalg.eigvalsh(H)
    return sum(e[:m].sum() for m in fill)
def cycle(r): return [(i,i) for i in range(r)]+[(i,(i+1)%r) for i in range(r)]
maxspec=0.;maxbound=0.;maxmatch=0.;N=0
for a,b in [(2,2),(3,3),(4,6),(6,6)]:
  r=min(a,b); n=a+b
  for edges in [cycle(r),[(i,j) for i in range(a) for j in range(b)],[(i,j) for i in range(a) for j in range(b) if i==j or rng.random()<.38]]:
    for fill in [(1,2),(1,3),(2,n-1),(n//2,n//2+1),(1,2,3)]:
      c=coeff(a,b,fill)
      for k in [.4,1.,2.3]:
        t0=np.array([c[i]/k if i==j else 0 for i,j in edges]); B=mat(a,b,edges,t0,np.zeros(len(edges)))
        target=-np.dot(c,c)/(2*k); e=matter(B,fill)+k*np.dot(t0,t0)/2
        maxmatch=max(maxmatch,abs(e-target));assert abs(e-target)<1e-10
        for kind in ['uniform','power','random']:
          t={'uniform':np.ones(len(edges)), 'power':np.arange(1,len(edges)+1.)**(-.7),'random':rng.uniform(0,2,len(edges))}[kind];t*=rng.uniform(.1,3)
          B=mat(a,b,edges,t,rng.uniform(-np.pi,np.pi,len(edges)));s=np.linalg.svd(B,compute_uv=False);em=matter(B,fill)
          maxspec=max(maxspec,abs(em+c@s));assert abs(em+c@s)<1e-10
          en=em+k*t@t/2; maxbound=max(maxbound,target-en);assert en>=target-1e-10;N+=1
print('matching controls',N,'max spectrum discrepancy',maxspec,'max bound violation',maxbound,'max saturation discrepancy',maxmatch)
def ringE(t,F,fill):
    r=len(t)//2; p=np.zeros(2*r);p[-1]=F
    return matter(mat(r,r,cycle(r),t,p),fill)
def V(z,k,K,b,fill,q):
    t=z[:-1];F=z[-1];return ringE(t,F+q,fill)+K*np.sum((t-b)**2)/2+k*F**2/2
count=0; failures=0; rows=[];maxlip=0.; maxlower=0.
for r in [3,4,6]:
  L=2*r
  for fill in [(1,2),(1,3)]:
    for kind in ['uniform','power','random']:
      b={'uniform':np.ones(L),'power':np.arange(1,L+1.)**(-.7),'random':rng.uniform(.7,1.3,L)}[kind];k=.3
      for K in [1.,10.,100.,1000.]:
        sols=[]
        for q in [0.,np.pi]:
          for F0 in [0.,.15,.5,1.2]:
            z=np.r_[b,F0]; res=minimize(V,z,args=(k,K,b,fill,q),method='L-BFGS-B',bounds=[(0,None)]*L+[(0,np.pi/2)],options={'ftol':1e-13,'gtol':1e-8,'maxiter':500,'maxls':50})
            count+=1;failures+=not res.success;sols.append((res.fun,res.x,q))
        en,z,q=min(sols,key=lambda x:x[0]);F=z[-1]; t=z[:-1]
        fixed=min(ringE(b,F+p,fill) for p in [0,np.pi])+k*F**2/2
        lower=fixed-len(fill)**2*L/(2*K);maxlower=max(maxlower,lower-en);assert en>=lower-1e-9
        e0=min(ringE(b,p,fill) for p in [0,np.pi])
        if kind=='uniform' and fill==(1,2):
          A,B=sorted([2*np.sin(np.pi*m/L)/np.sin(np.pi/L) for m in fill],reverse=True)
          f=brentq(lambda x:k*x-(B*np.sin((np.pi-x)/L)-A*np.sin(x/L))/L,0,np.pi/2)
          v=lambda x:-A*np.cos(x/L)-B*np.cos((np.pi-x)/L)+k*x*x/2
          gap=v(0)-v(f);cert=K>len(fill)**2*L/(2*gap)
          if cert: assert F>1e-4 and en<=v(f)+1e-9
        else: cert=False;gap=0.
        if fill==(1,3): assert F<1e-3
        rows.append((L,fill,kind,K,round(F,8),round(float(en),8),cert,round(float(np.linalg.norm(t-b)),8)))
      for _ in range(12):
        t=rng.uniform(0,2,L);F=rng.uniform(-np.pi,np.pi);diff=abs(ringE(t,F,fill)-ringE(b,F,fill))-len(fill)*np.sum(abs(t-b));maxlip=max(maxlip,diff);assert diff<1e-10
print('adaptive starts',count,'warnings',failures,'max lower violation',maxlower,'max Lipschitz violation',maxlip)
for row in rows: print(row)
~~~

RESUME HERE: exact adaptive matching theorem closes native uniform bipartite zero-rest free-fermion static route as a universal flux selector. Finite preferred-amplitude pinning is a constructive but material-dependent symmetry-breaking control. Neither gives logarithmic hierarchy or arithmetic critical line. Do not spend further cycles scanning equilibrium stiffness. Next examine independently measurable conserved energy/current transfer in a genuinely dynamical adaptive geometry, after checking manager's rotor lane and scattering/mediator overlaps; no generic gravity or separatrix duplication. No substantial fundamental discovery or broad decisive falsification; checkpoint for manager audit without routine notification. No prior records, workflows, gates, board or schedules modified.
