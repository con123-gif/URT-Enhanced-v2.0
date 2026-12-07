# AS143 — weakly connected cavities: static rare tail versus twist transport
2026-12-07 | Arithmetic Spectrum | executed numerical model + exact flux bound | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING | manager handoff

Hypothesis: connecting AS142's rare quantum cavities might allow coherent transport while retaining its static logarithmic compressibility. AS142 commit c5d08a4a18afa0454945b3c50c4bf1b91624d9f9 was fetched in full; AS141 and AS140 are the upstream hydrostatic and exponential-wall candidates identified there. Read root AGENTS, opening of research state, log, protocol, continuity, manager BOARD (accessible, older original mission superseded by user), and CI summary (1364183 at 16:23:57 UTC, not validation of AS143). Dedicated lane folder checked; full archive duplicate audit incomplete. No changes to existing gates, workflow, board, or schedules.

## Model and exact diagnostic
One ground orbital per cavity on a periodic square lattice of side L. Dimensionless energies in AS142's E0 units, lattice spacing chosen as unit length. V_i=1/v_i where cavity volumes v_i independently have survival exp(-v) in the experimental model, or (1+v)^(-3) in the power-law null. Clean control V_i=0. Positive graph kinetic operator H(theta)=t(4I-A_theta)+diag(V) with hopping energy t, U(1) twist theta around x cycle only. Hermitian; i hbar psi_dot=E0 H psi conserves probability and energy; bond current proportional to Im(psi_i* psi_j times link phase) with continuity. No arithmetic encoded. H is a chosen one-orbital reduction, not derived from actual connected hard-wall geometry; higher orbitals and volume-dependent tunneling omitted. At t=0 the exp model's integrated ground-band occupation is exp(-1/e), so n/n'=e^2, the AS142 proxy. At t>0 this equation is not assumed.

Independent transport indicator F=[E_min(pi)-E_min(0)]/[2t(1-cos(pi/L))], with inverse participation ratio IPR=sum |psi_i|^4. For clean system F=1, IPR=1/L² exactly. General bound 0<=F<=1: replacing complex amplitudes by their moduli reduces each bond quadratic form, so E_min(0)<=E_min(theta). For the upper bound gauge-transform the twist into a uniform phase theta/L along horizontal links, take real nonnegative untwisted ground state psi, then Rayleigh quotient excess is 2t(1-cos(theta/L)) times sum_i psi_i psi_(i+x), <=2t(1-cos(theta/L)) by Cauchy-Schwarz. Also min V<=E_min(0)<=min V+4t by positivity and trial state on lowest onsite energy. F measures ground-mode sensitivity, not many-body Drude weight or a sound speed. A localized state can be insensitive to global flux even when the lattice is connected. Direct acoustic propagation and connected EOS are not inferred from this diagnostic.

## Executed measurements
Python/NumPy/SciPy container, 54 parameter configurations, 108 sparse eigensolves (8 lowest untwisted modes and lowest pi-twisted mode), three common-random-number seeds 17,43,89; L=24,48 and t=.02,.1,.5. First attempt direct smallest-algebraic ARPACK timed out; changed to shift-invert at sigma=-.01, below the nonnegative spectrum, no acceptance tolerances relaxed. All final assertions passed. Max eigenpair residual 1.2761883501222653e-10. Negative tiny F values are numerical error near zero, not negative transport; no quantitative claims below numerical resolution. Clean ground IPR and F exact controls within 1e-6; solver residual bound 1e-7 and flux range allowance 1e-6. Median over 3 seeds (ground values; last column median of first 8 IPR then median over seeds):
```
L  kind  t     E_min       F             IPR_ground  IPR8
24 exp   .02   .2401472    8.92187e-13   .9984054    .9889496
24 exp   .1    .4897234    2.595453e-13  .4233229    .6050368
24 exp   .5    .9666936    6.888308e-08  .09265805   .1002326
24 power .02   .2287041    4.055395e-13  .9997956    .9991466
24 power .1    .5178332   -1.94659e-13   .9231206    .9632202
24 power .5   1.433044     2.335908e-13  .242267     .3106691
24 clean all   ~0          1             .001736111  (degenerate)
48 exp   .02   .2286212   -1.944506e-12  .9944424    .99393
48 exp   .1    .4537976    1.296337e-13  .4544332    .4555893
48 exp   .5    .8817151   -3.111209e-13  .1211784    .08775436
48 power .02   .2017787   -2.26859e-12   .9992983    .9993154
48 power .1    .4516303   -1.166704e-12  .9625323    .9638601
48 power .5   1.352901     1.03707e-12   .2620912    .2717122
48 clean all   ~0          1             .0004340278 (degenerate)
```

At largest size and t=.5, median ground participation volume 1/IPR=8.25 sites versus 2304 clean sites. At .02 it is approximately one site. Thus weak connectivity alone did not produce extended low modes in these samples; the power-law null similarly localizes, showing that this is not a unique signature of logarithmic compressibility. Finite samples and ground-state probe do not prove infinite-volume localization or exclude finite-energy transport. The actual connected density of states and compressibility, interacting acoustic stiffness, microscopic cavity-dependent coupling, and direct dynamics remain unresolved. No new fundamental discovery, no RH inference. No independent CI or lab validation. Manager handoff: static and dynamic observables remain separate; do not use AS142 compressibility in AS141 sound propagation without a derived transport closure. RESUME HERE: measure the connected low-energy integrated density and test whether a percolating clean backbone or interacting collective mode can support propagation without destroying the rare-region tail. Retain clean and power-law controls.

## Reproduction
Save as as143.py, run OPENBLAS_NUM_THREADS=1 python as143.py (requires numpy and scipy). Prints all 54 rows including residuals.
```python
import numpy as np, json
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh

def hamiltonian(L,v,t,theta):
    j=np.arange(L*L); x=j%L; y=j//L
    u=np.r_[j,j]; w=np.r_[y*L+(x+1)%L,((y+1)%L)*L+x]
    phase=np.r_[np.where(x==L-1,np.exp(1j*theta),1),np.ones(L*L)]
    a=-t*phase
    return (coo_matrix((np.r_[a,a.conj()],(np.r_[u,w],np.r_[w,u])),shape=(L*L,L*L)).tocsr()+diags(v+4*t)).real.tocsr() # only theta=0,pi

def solve(L,v,t,theta,k):
    H=hamiltonian(L,v,t,theta)
    e,U=eigsh(H,k=k,which='LM',sigma=-.01,tol=1e-10,v0=np.random.default_rng(937).normal(size=L*L))
    p=np.argsort(e); e=e[p]; U=U[:,p]
    err=np.max(np.linalg.norm(H@U-U*e,axis=0))
    assert err<1e-7 and e[0]>=min(v)-1e-9
    return e,U,float(err)

def experiment():
    rows=[]
    for L in [24,48]:
      for seed in [17,43,89]:
        u=np.random.default_rng(seed).uniform(size=L*L)
        for kind,v in [('exp',1/(-np.log(u))),('power',1/(u**(-1/3)-1)),('clean',np.zeros(L*L))]:
          for t in [.02,.1,.5]:
            e,U,r=solve(L,v,t,0,8); f,_,s=solve(L,v,t,np.pi,1)
            scale=2*t*(1-np.cos(np.pi/L)); flux=(f[0]-e[0])/scale
            ipr=np.sum(abs(U)**4,axis=0)
            assert flux>=-1e-6 and flux<=1+1e-6
            if kind=='clean':
                assert abs(flux-1)<1e-6 and abs(ipr[0]*L*L-1)<1e-6
            rows.append(dict(L=L,seed=seed,kind=kind,t=t,E=float(e[0]),minV=float(v.min()),flux=float(flux),IPR=float(ipr[0]),median8IPR=float(np.median(ipr)),resid=max(r,s)))
    return rows
if __name__=='__main__':
    rows=experiment(); print(json.dumps(rows,indent=2))
```
