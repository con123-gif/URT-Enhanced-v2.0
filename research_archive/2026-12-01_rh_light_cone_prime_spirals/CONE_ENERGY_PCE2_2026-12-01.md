# PCE2 — extensive-action conservative wave/rotor experiment (1 Dec 2026)

Manager handoff: BOARD.md blob 0c6a06e0ce52d043476fe82101604c65c40ab082, P1, exclusive Cone Energy lane. Read AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), CONE_ENERGY.md (7fa56a671886dd13dfbcb58d49c594a29f4dd926), critical-threshold and log-time peer tails. PCE1 single-root fixed-action obstruction does not apply at fixed action density. No old files, board, native gates, CI/registry or schedule changed. This new owned note is a local finite experiment; independent audit pending. No prime or zeta data used.

## Model and exact energy constraints
Reuse PCE1 Hamiltonian, with tree coupling J=1/sqrt(b), sibling link coupling g=0.5/(b-1), I in units of action*time, a in sqrt(action), p in action. Reduced H=V+K, K=sum p²/(2I), full positive carrier term omega0 sum|a|² removable by a common phase, omega0=8. Initial amplitude magnitude 1 at EVERY site, phases uniform independently (also all equal control), link theta uniform independently, p=0. Thus N=number of sites and total action extensive. Equations i a_dot=A(theta)a, theta_dot=p/I, p_dot=2g Im(conj(a_u)exp(i theta)a_v). Norm and H conserved; V(t)-V(0)=-K(t). Row-sum bound ||A||<=sqrt(b)+1/sqrt(b)+0.5 implies 0<=K/N<=V(0)/N+sqrt(b)+1/sqrt(b)+0.5. PCE1 flux-displacement bound becomes g d N t²/(2IE), no longer vanishes with depth. Negative CHANGE in hopping energy does not require negative mean of cos(theta); wave phase differences enter the bond energy. In particular at fixed theta=0, a_v=-a_u gives negative real bond energy despite cos theta=1; this is an instantaneous counterexample, not an asserted equilibrium of the whole tree.

Topology control: independent uniform permutation of vertices within each level then partition into b-tuples, replacing sibling bonds while retaining the original tree edges, degrees and level populations; theta remains a fixed-tree-gauge holonomy relative to each link's tree return path. The control changes cycle lengths, not simply phase samples. Frozen I=infinity control retains initial flux. Random seeds 0..7, topology seed +8271. Time averages over latter half of interval, not equilibrium. Branching b=2,3 are generic non-golden controls. Leaf vs internal reported because boundary fraction does not vanish. Random-phase initial data correspond to extensive wave action, not a single drive. No infinite-time or physical-material claim.

## Executed local Python certificate
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, both commands exit 0. 160 random-phase trajectories at stop=16, 32 coherent-phase at stop=16, 64 random-phase additional at stop=8,32; one extra baseline/fine pair. DOP853 not symplectic, explicit drift checks. Code below reproduces both runs. All assertions executed successfully. Max norm drift <1e-7, max reduced energy density drift <1.16e-6, fine tolerance change in 6 observables 5.402e-8.

```python
import numpy as np
from scipy.integrate import solve_ivp

def run(b,L,I,seed,rewire=False,stop=16.,rtol=3e-8,coherent=False):
    n=(b**(L+1)-1)//(b-1); c=np.arange(1,n); p=(c-1)//b
    rng=np.random.default_rng(seed); rngtop=np.random.default_rng(seed+8271)
    group=np.arange(1,n).reshape(-1,b)
    if rewire:
        for j in range(1,L+1):
            start=(b**j-1)//(b-1)-1; end=(b**(j+1)-1)//(b-1)-1
            group[start//b:end//b]=rngtop.permutation(np.arange(start+1,end+1)).reshape(-1,b)
    if b==2:u,v=group[:,0],group[:,1]
    else:u,v=group.ravel(),np.roll(group,-1,axis=1).ravel()
    e=len(u); J=1/np.sqrt(b); g=.5/(b-1)
    th0=rng.uniform(-np.pi,np.pi,e); phase=rng.uniform(-np.pi,np.pi,n)
    a0=np.ones(n,complex) if coherent else np.exp(1j*phase)
    x0=np.r_[a0,th0,np.zeros(e)]
    def terms(x):
        a=x[:n];th=x[n:n+e].real;mom=x[n+e:].real
        z=g*np.exp(1j*th); A=np.zeros(n,complex)
        np.add.at(A,p,J*a[c]);np.add.at(A,c,J*a[p]);np.add.at(A,u,z*a[v]);np.add.at(A,v,z.conj()*a[u]);bond=a[u].conj()*z*a[v]
        return a,th,mom,A,bond
    def rhs(t,x):
        a,th,mom,A,bond=terms(x)
        return np.r_[-1j*A,np.zeros(2*e) if np.isinf(I) else np.r_[mom/I,2*bond.imag]]
    ts=np.linspace(0,stop,161); sol=solve_ivp(rhs,(0,stop),x0,t_eval=ts,method='DOP853',rtol=rtol,atol=rtol*.01);assert sol.success
    a=sol.y[:n];th=sol.y[n:n+e].real;mom=sol.y[n+e:].real
    norm=np.sum(abs(a)**2,axis=0)/n;V=(2*J*np.sum((a[p].conj()*a[c]).real,axis=0)+2*g*np.sum((a[u].conj()*np.exp(1j*th)*a[v]).real,axis=0))/n
    K=np.zeros(len(ts)) if np.isinf(I) else np.sum(mom**2,axis=0)/(2*I*n)
    dcos=np.cos(th)-np.cos(th0[:,None]); leaf=u>=(b**L-1)//(b-1);late=ts>=stop/2
    w=abs(a[u]*a[v]); wc=(w*np.cos(th)).sum(axis=0)/w.sum(axis=0)
    err=max(abs(norm-1)); ed=max(abs(V+K-V[0]));assert max(err,ed)<2e-6
    rel=np.real(a[u].conj()*np.exp(1j*th)*a[v]); corr=rel.sum(axis=0)/w.sum(axis=0)
    return np.array([dcos[:,late].mean(),dcos[leaf][:,late].mean(),dcos[~leaf][:,late].mean(),K[late].mean(),wc[late].mean(),corr[late].mean(),err,ed])
def summary(b,L,I,re,stop=16.,coherent=False):
    ar=np.array([run(b,L,I,s,re,stop=stop,coherent=coherent) for s in range(8)])
    print(b,L,I,re,stop,coherent,'mean',np.round(ar[:,:6].mean(0),6),'sd',np.round(ar[:,:6].std(0,ddof=1),6),'err',ar[:,6:].max(0),flush=True)
if __name__=='__main__':
    for b,L in [(2,3),(2,5),(2,7),(3,3),(3,5)]:
        for I,re in [(np.inf,False),(1.,False),(1.,True),(.1,False)]: summary(b,L,I,re)
    for b,L in [(2,5),(2,7)]:
        for re in [False,True]:summary(b,L,1.,re,coherent=True)
    a=run(2,5,1.,0);bb=run(2,5,1.,0,rtol=3e-10);print('resolution',max(abs(a[:6]-bb[:6])))
    for b,L in [(2,7),(3,5)]:
        for stop in [8.,32.]:
            for re in [False,True]:summary(b,L,1.,re,stop)
```

Measured results, rounded. Each row means of 8 seeds, columns unweighted flux change (SD across seeds), leaf change, interior change, K/N, amplitude-weighted cos flux, signed bond correlator (real complex bond / amplitude product). F=frozen, R=rewired, S=original siblings. Time horizon 16 unless given.

```
b L I topology     flux change (SD)       leaf      interior   K/N       weighted     bond
2 3 F S             0 (0)                 0          0          0         -.011923      .009454
2 3 1 S             .020824 (.271713)     .051610   -.020226    .430269   -.034055     -.202341
2 3 1 R            -.051895 (.215858)    -.062718   -.037465    .310444   -.092433     -.203709
2 3 .1 S           -.030053 (.231116)    -.060396    .010405    .247639   -.058458     -.239384
2 5 F S             0 (0)                 0          0          0          .016045     -.019075
2 5 1 S            -.047499 (.141670)    -.096036    .004273    .426806   -.038180     -.246990
2 5 1 R            -.027080 (.124051)    -.027722   -.026394    .377745    .000118     -.236794
2 5 .1 S           -.016240 (.100241)    -.030169   -.001383    .291138   -.000622     -.259135
2 7 F S             0 (0)                 0          0          0          .015138     -.021807
2 7 1 S            -.023810 (.079391)    -.041491   -.005849    .418836   -.020248     -.249636
2 7 1 R            -.002635 (.057600)     .002190   -.007537    .415481   -.000980     -.228883
2 7 .1 S           -.020217 (.064825)    -.024864   -.015496    .287865   -.035111     -.279354
3 3 F S             0 (0)                 0          0          0          .012519     -.010778
3 3 1 S            -.041762 (.114851)    -.069259    .020105    .417749   -.024957     -.229192
3 3 1 R            -.031291 (.104155)    -.046893    .003813    .393950    .007367     -.214909
3 3 .1 S           -.035760 (.093056)    -.044179   -.016818    .324441   -.027930     -.240922
3 5 F S             0 (0)                 0          0          0         -.015831     -.008721
3 5 1 S            -.018640 (.042818)    -.019970   -.015949    .417268   -.035536     -.208229
3 5 1 R             .008165 (.028961)     .021026   -.017879    .422107    .008059     -.214024
3 5 .1 S           -.001722 (.035893)    -.002624    .000104    .333021   -.029958     -.243049
2 5 1 S coherent   -.073081 (.122428)    -.143856    .002413   1.049439   -.014783     -.001551
2 5 1 R coherent   -.004769 (.084328)    -.027390    .019360   1.088943    .020660      .005029
2 7 1 S coherent   -.039613 (.050561)    -.065294   -.013525   1.042418   -.009023     -.022795
2 7 1 R coherent   -.001255 (.051757)     .000631   -.003170   1.027033    .019124      .017365
2 7 1 S t8         -.022076 (.082310)    -.048410    .004675    .336690   -.019408     -.239025
2 7 1 R t8         -.012378 (.073069)     .013427   -.038592    .341170    .002865     -.235969
2 7 1 S t32        -.018803 (.066765)    -.005132   -.032692    .465363   -.038243     -.260863
2 7 1 R t32        -.017295 (.062152)    -.011186   -.023501    .478044   -.007137     -.251839
3 5 1 S t8         -.043018 (.045823)    -.053255   -.022288    .307246   -.038005     -.198410
3 5 1 R t8         -.007122 (.038181)     .001272   -.024120    .298802   -.013738     -.213406
3 5 1 S t32        -.010912 (.036384)    -.011782   -.009150    .521977   -.042520     -.214808
3 5 1 R t32        -.001759 (.033744)     .007256   -.020014    .513406   -.014510     -.222825
```

## Interpretation / manager handoff
Fixed density rescues extensive energy transfer, not obvious global holonomy ordering. At b=2,L=7 and b=3,L=5,I=1 the rotor energy density is approximately .42 in both original and shuffled graphs, and signed bond correlators are negative around -.21 to -.25 for both. At t=32 K/N is .47-.52 but flux change remains about -.0018 to -.019, smaller than seed SD; initial phases matter (coherent state produces ~1.04 energy density). The active-link weighted cos at t=32 is more negative for original triangles than rewired controls; this is a finite observation, not a thermodynamic conclusion. No predeclared statistical test, no robust long-time lock, no spectral half threshold or arithmetic emergence. Distinct observables predict that measuring rotor heating alone would not establish a selected holonomy. A future synthetic circuit wave-rotor test should measure actual complex field correlations as well as phase distributions. This is a scoped inconclusive test, no user alert recommended.

RESUME HERE: manager can read this note. Single next action: isolate geometry dependence of weighted holonomy using a fixed-degree boundary-free periodic graph (e.g. triangular vs square cycles with matched degree and coupling budget), independently measure spatial correlation length and spectral response of rotor fluctuations under random extensive initial wave action. Check board before work to avoid another lane's graph model. No zeta frequencies inserted. No CI or independent audit claimed.
