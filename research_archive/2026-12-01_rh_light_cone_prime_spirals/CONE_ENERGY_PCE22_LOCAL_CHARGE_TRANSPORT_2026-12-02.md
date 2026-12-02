# PCE22 — Autonomous local charge and inertial transport capacity (2026-12-02)

Manager board P-M23 blob dc0758a76fd17acfa837bdf9e7b9991b7a1c24dd; root AGENTS.md 8db0201d, continuity 61459cfd, own PCE21 commit c1abd3cfa22623b708c6b11d40da12c3ff885594, PCE18–20 and CONE_ENERGY.md 66f5f61a read. PCE21 requests localized corrected charge across cuts, not further event sweeps. New premise: *all* edge phases are autonomous (rather than tree phases fixed), so the corrected density is a local conserved quantity. Prior records and other lanes unchanged. Full historical transcripts and unrelated Cathedral state not retrieved; no claims taken from them. No protected workflow, gate, registry or schedule change.

## Model and exact local conservation

On a finite connected undirected graph orient every edge u->v for notation, with incidence B (+1 at u, -1 at v), positive hopping w_e and positive rotor inertia I_e. All phases are now dynamical. Use H=-2 sum w_e Re(a_u* exp(i theta_e) a_v)+sum P_e²/(2I_e), i adot=partial H/partial a*, theta_dot=P/I, P_dot=j=-2 w Im(a_u* exp(i theta) a_v). Reference energy J0, time hbar/J0, reduced I; all equations dimensionless; total action N=sum |a|² conserved. Exact rho_dot=B j and P_dot=j give
 Q=rho-BP = constant at EACH site.                    (1)
This is local canonical charge conservation, not a propagating independent charge; wave density rho can move while the local Q cannot. In fact H is invariant under a_v->exp(i alpha_v)a_v, theta_e->theta_e+alpha_u-alpha_v, with generator of the corresponding canonical action proportional to Q (sign according to generator convention). No gauge field continuum or physical electric charge identification assumed. Compare PCE21's pinned tree phases, for which Q changes by pinned-edge current; the two models are physically distinct.

Let Lambda be largest eigenvalue of the positive zero-phase adjacency, r its positive Perron vector. PCE20 edge-square expansion applies with all phases free: H+Lambda N=sum w r_u r_v |a_u/r_u-exp(i theta)a_v/r_v|²+K, K=sum P²/(2I). Thus 0<=K<=E=H+Lambda N at every time, including nonlinear regimes.

Prepare a single root site with all action N (N=1 in experiment), theta=P=0, others empty. Then H=0, E=Lambda N. For graph distance from root, let M_k(t)=sum rho_v over dist(v)>=k. Every edge crosses at most one of these distance cuts. By (1), the net signed rotor momentum through cut k equals M_k up to the orientation signs. Cauchy-Schwarz, with C_k=sum I_e across that cut, yields
 K >= (1/2) sum_(k=1)^L M_k²/C_k >= (M_L²/2) sum_(k=1)^L 1/C_k.     (2)
All cuts must exist; arbitrary positive edge inertias; no independence or phase averaging. Consequently M_L <= sqrt(2 E / sum_(k<=L)1/C_k), and trivially M_L<=N. For a sequence of graphs with uniformly bounded E and diverging inverse cut-inertia sum, this establishes *uniform-in-time* spatial tightness of the initial wave action (uniform tail bound on that sequence). It does not establish exponential Anderson localization, decay of all observables or sufficiency of a finite sum for propagation. On a path with I constant, M_L<=sqrt(2 E I/L): the half-power is a capacity bound rather than a critical spectral exponent. For one edge per cut with I_k=I0 k^alpha, the inverse sum diverges if alpha<=1, with alpha<1 giving O(L^(-(1-alpha)/2)) and alpha=1 giving O((log L)^(-1/2)); for alpha>1 this bound does not enforce tightness. The threshold comes from externally specified inertial geometry, not arithmetic.

More general exact signed energy bound: let D=diag(I_e), L_I=B D B^T, delta=rho-rho(0) for P(0)=0. On connected finite graph sum delta=0. Minimum of P^T D^(-1)P subject to BP=delta is delta^T L_I^+ delta, attained at P*=D B^T L_I^+ delta; expansion P=P*+c with Bc=0 makes cross term vanish. Therefore
 K= (1/2) delta^T L_I^+ delta + (1/2) c^T D^(-1)c.     (3)
On a tree c=0, unique edge momentum. On graphs with cycles the excess is nonnegative circulation energy and may be dynamically generated. This is an exact inertial network resistance identity for the instantaneous density shift, not an assumption that dynamics minimizes K. For root to one target with all action moved, delta=N(e_target-e_root), the first term is N² times ordinary effective resistance with conductances I_e, divided by two. The formal infinite graph limit only uses finite-graph uniform estimates; no infinite Hamiltonian well-posedness claimed.

## Native binary tree vs matched path

On complete binary tree depth L, equal edge inertia I0, hopping 1/sqrt(2), root wave initial condition as above, rooted tree automorphisms preserve the solution exactly by uniqueness. Each layer k has 2^k sites and edges entering it. Let b_k=2^(k/2) a_site,k (complex wave). All entering edge phases agree, theta_k, and all entering momenta agree P_site,k. Then reduced action=sum |b|², reduced hopping between consecutive layers exactly 1, canonical reduced momentum p_k=2^k P_site,k, and reduced inertia I_k=2^k I0. Indeed theta_dot=p_k/I_k, p_dot equals the radial path bond current, and total K=sum p_k²/(2 I_k). This is an exact autonomous *nonlinear* equivalence to a path with increasing rotor inertia, not just a spectral surrogate. Uniform path hopping is matched to tree radial hopping; Lambda=2 cos(pi/(L+2)) for either, since positive Perron is radial. On both radial path and tree the bound (2) is attained as a kinetic identity with the actual M_k (not its coarser replacement by M_L). For uniform tree, C_k=2^k I0 and the sum approaches 1/I0. Thus no capacity-induced tightness from (2) for a binary tree. A one-dimensional chain with suitably graded inertia duplicates its entire radial evolution, so logarithmic branching alone is not identifiable from such transport. Neither finite resistance nor symmetry ensures actual escape at long times.

## Executed numerical certificate

Local Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, exit 0. 28 primary radial-path integrations: L=20, time [0,20], I0 in .02,.1,.5,2; uniform inertia, geometric tree-equivalent inertia, ordinary k² inertia, four seeded permutations of k² inertia (same multiset, not same as uniform/tree). 8 integrations for four refinement pairs at I0=.1, and six independent integrations comparing direct full binary tree to reduced radial path, depths 3,4,5, time [0,6]. Every run asserts local Q, H, N, and for reduced path verifies cut bounds and exact K formula. No prime, golden or zeta data.
Primary summary: sampled maximum mass beyond layer 12, maximum mean layer, maximum K (not simultaneous); random rows mean of four seeds.
```
 I0   geometry    max M12    max mean layer    max K
 .02  uniform     .00511129  .34894811         .78604645
 .02  tree        .10366620  2.03820057        .87801940
 .02  power       .06807041  1.32532311        .745617996
 .02  random      .08223293  4.27022900        1.35858931
 .1   uniform     .02320504  1.13646497        1.23622938
 .1   tree        .29154333  5.63225366        1.03985831
 .1   power       .20463968  4.04756236        .994032348
 .1   random      .32644140  8.34226884        1.17692677
 .5   uniform     .11311696  3.72152925        1.42865200
 .5   tree        .70877541 13.55533466         .732397184
 .5   power       .55564814 10.73193442         .801208489
 .5   random      .76887552 15.17122200         .827687243
 2    uniform     .43922228  9.49665355        1.34727166
 2    tree        .92887580 17.58745748         .247095139
 2    power       .89913214 17.05757069         .385378878
 2    random      .93381392 17.66886490         .317150656
```
Max sampled primary conservation discrepancy <=2.74e-9. At I0=.1 random M12 max ranged .16420 to .52435; no statistical generalization. Refinement differences in the five sampled extrema (including mean distance) at dt=.05 vs .025 and rtol 1e-10 vs 1e-12 respectively .003147, .000615, .003535, .000185; this is sampling and integration combined, not a rigorous error estimate. Direct tree versus reduced path max shell-density differences 2.68e-10,4.50e-10,3.59e-10; total K differences 6.81e-10,1.00e-9,7.92e-10. Assertions threshold 2e-7. Finite time and sizes; no infinite-escape inference. Random control can outperform geometric profile; no arithmetic-specific signature. No lab or CI run.

## Reproduction (executed script)

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal

def graph(u,v,w,I,n,T=20,dt=.05,rtol=1e-10):
    e=len(u); x=np.zeros(n+2*e,complex); x[0]=1
    def rhs(t,x):
        a=x[:n]; th=x[n:n+e].real; P=x[n+e:].real; b=w*np.exp(1j*th); z=np.zeros(n,complex)
        np.add.at(z,u,b*a[v]); np.add.at(z,v,b.conj()*a[u]); j=-2*np.imag(a[u].conj()*b*a[v]); return np.r_[1j*z,P/I,j]
    t=np.linspace(0,T,round(T/dt)+1); sol=solve_ivp(rhs,(0,T),x,t_eval=t,method='DOP853',rtol=rtol,atol=rtol*.01); assert sol.success
    a=sol.y[:n];th=sol.y[n:n+e].real;P=sol.y[n+e:].real;rho=abs(a)**2;K=P*P/(2*I[:,None]);H=K.sum(axis=0)-2*np.sum(w[:,None]*np.real(a[u].conj()*np.exp(1j*th)*a[v]),axis=0)
    Q=rho.copy();np.add.at(Q,u,-P);np.add.at(Q,v,P);Q[0]-=1
    err=max(np.max(abs(Q)),np.max(abs(H)),np.max(abs(rho.sum(axis=0)-1)));assert err<2e-7,err
    return rho,P,K,err

def run(L,I0,kind,seed=0,dt=.05,rtol=1e-10,T=20):
    k=np.arange(1,L+1,dtype=float);I=np.full(L,I0)
    if kind=='tree': I*=2**k
    if kind=='power': I*=k**2
    if kind=='random': I*=np.random.default_rng(seed).permutation(k**2)
    u=np.arange(L);v=u+1;rho,P,K,err=graph(u,v,np.ones(L),I,L+1,T,dt,rtol)
    M=np.cumsum(rho[:0:-1],axis=0)[::-1]; assert np.max(abs(P+M))<2e-7
    B=2*np.cos(np.pi/(L+2)); caps=np.sqrt(2*B/np.cumsum(1/I)); assert np.max(M-caps[:,None])<2e-7
    assert np.max(abs(K.sum(axis=0)-np.sum(M*M/(2*I[:,None]),axis=0)))<2e-7
    return np.array([M[3].max(),M[7].max(),M[11].max(),np.dot(np.arange(L+1),rho).max(),K.sum(axis=0).max(),err]),rho

if __name__=='__main__':
 for I in [.02,.1,.5,2.]:
    for kind in ['path','tree','power','random']:
      seeds=range(4) if kind=='random' else [0];z=np.array([run(20,I,kind,s)[0] for s in seeds]);print(I,kind,'mean',z.mean(axis=0),'range',z.min(axis=0)[:4],z.max(axis=0)[:4])
 for kind in ['path','tree','power','random']:
    a,_=run(20,.1,kind);b,_=run(20,.1,kind,dt=.025,rtol=1e-12);print('refine',kind,np.max(abs(a[:5]-b[:5])))
 for L in [3,4,5]:
    n=2**(L+1)-1;v=np.arange(1,n);u=(v-1)//2;lev=np.floor(np.log2(np.arange(n)+1)).astype(int);I=.1
    rho,P,K,err=graph(u,v,np.full(n-1,1/np.sqrt(2)),np.full(n-1,I),n,T=6)
    rad=np.array([rho[lev==k].sum(axis=0) for k in range(L+1)])
    rr,pp,kk,er=graph(np.arange(L),np.arange(1,L+1),np.ones(L),I*2.**np.arange(1,L+1),L+1,T=6)
    de=np.max(abs(rad-rr)); ke=np.max(abs(K.sum(axis=0)-kk.sum(axis=0)));print('tree direct',L,de,ke,err);assert max(de,ke)<2e-7
~~~

## Manager handoff

Prediction for a reciprocal phase-link wave/rotor realization: independently calibrate all link inertias and hopping, prepare root wave and zero rotor momentum, release every link without external phase pinning. Measure wave actions and signed rotor angular momenta at each vertex. Q remains constant despite moving wave density; on a uniform path, any measured mass M_L requires at least L M_L²/(2 I0) kinetic energy. Compare tree to path with independently fabricated I_k=2^k I0, using matched radial hopping and initial state. Exact matching is predicted only with layer symmetry and reciprocal isolated dynamics. Monitor energy and preparation mismatch; phase pinning, dissipation, rotor noncanonical couplings and nonsymmetric initial conditions can break the inference. Generic graded and random inertias are alternative physical controls. No physical apparatus tested. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for (1)–(3), tree equivalence and local numerical certificate. No claim of literature novelty or new fundamental physical law. P1 remains OPEN; no routine notification.

RESUME: test nonzero circulation c in (3) on independently prepared loops with equal effective resistance, matched density transfer and measured rotor circulation energy; examine whether there is any protected phase-sensitive discriminator after subtracting the resistance cost, not another radial path sweep. Manager should audit exact orientation, local charge, capacity bound and equivalence; previous work preserved.
