# PCE101 — spatially separated wave ports and the first detectable inertia response

2026-12-06. Manager audit requested. Scoped exact finite-model identities CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. No fundamental discovery notification. Preflight: root AGENTS, opening excerpts RESEARCH_STATE (91e1c96f), RESEARCH_LOG (4fccb595), RESEARCH_PROTOCOL (ca67d897), CONTINUITY_PROTOCOL (61459cfd), CONE_ENERGY (66f5f61a), PCE100 from branch and BOARD M105 latest handoff (inertia/frequency derivatives in existing rotor). Unrelated Cathedral CI 47602138388 at 03:40 UTC PASS, all gates open; not validation of this work. Full historical reconciliation and auxiliary files not recovered. Existing research, gates, protected workflows, schedules unchanged.

## Observable and exact result

Follow PCE100 without another frequency sweep: vary only one rotor inertia I_j from I1 to I2, all other inertias and equilibrium stiffness K fixed. In the reduced gauge sector K,M positive definite, force ports a,b purely wave (no rotor component). The response to unit force impulse a read at b is y_ba(t)=b^T x(t), x(0)=0, M x'(0)=a. Time in reference hopping units as in PCE100; calibrated phase difference is measured, not intensity. Let G=(K+s²M)^(-1), e_j the rotor coordinate, delta=I2-I1. Exact finite-change response transform:

Delta chi_ba(s) = -delta s² (b^T G e_j)(e_j^T G a)/(1+delta s² G_jj).

This follows from Sherman-Morrison, valid s>0 and positive inertias. The denominator is positive since the updated matrix is positive definite (or the determinant lemma). Collocated response is nonpositive for increasing inertia, but cross-port sign depends on the two independently measured transfers; reversing port orientation changes it, so no universal physical sign at separated ports.

Set S=M^-1, B=SK and c_{p,k}=e_j^T B^k S p. Let k_p be the first index with nonzero c_{p,k}. If none exists, by Cayley-Hamilton the corresponding transfer is identically zero, hence the inertia change is entirely invisible at that port. Otherwise the convergent large-s resolvent expansion has first nonzero term (-1)^k_p c_{p,k_p} s^(-2k_p-2). Since p is wave only, k_p>=1. Also s² G_jj→1/I1. Inverting the power series, or comparing the analytic Taylor series of the impulse response, gives the first inertia-dependent derivative at order

d = 2(k_a+k_b)+1,
Delta y_ba(t) = [-delta (I1/I2) (-1)^(k_a+k_b) c_{a,k_a} c_{b,k_b}] t^d/d! + O(t^(d+2)).

No preceding derivative changes. In particular even a collocated wave port cannot observe the inertia change before the fifth derivative, and spatially separated ports can require much higher derivative order. This is an onset in Taylor order, not finite propagation speed or a light cone. No logarithmic spectrum assumed.

Use unreduced Perron wave coordinates for sparsity: m=lambda_max(A) Id-A, r the positive Perron vector, C columns supported on sibling links with entries -sqrt(2)g r_v,+sqrt(2)g r_u. K=[[m,C],[C^T,D]], S=diag(m,I^-1), B=SK. The invariant r-perpendicular wave space gives exactly the reduced PCE100 dynamics; r^T C=0 and m r=0. Ports p supported on pair (u,v) with entries r_v,-r_u, normalized, are orthogonal to r. Directed support paths of B from support of S p to j give lower bound on k_p. Walk cancellation can postpone or extinguish transfer. In uniform binary tree, exchange of two sibling leaves and reversal of their rotor angle is an exact symmetry; their odd port is in an invariant odd sector while root rotor j (pair 1,2, L>=2) is even. Transfer to j is identically zero. Thus geometric connectivity alone does not guarantee observability. Breaking that symmetry with independent power/random weights can expose a previously dark response. This is a finite linear mechanical model, not native Cathedral operator, not an arithmetic selector.

## Executed local Python certificate

12 geometries (L=2,3,4; uniform tree, ordinary path, inverse-square-root weights, seeded random rewiring/weights), 100 port pairs with fixed drive root pair, I1=1, I2=2 only at root rotor. 71 numerically resolved first coefficients in first eight indices; 29 unresolved (not all certified dark). All resolved indices equalled directed support distance; the exact leaf symmetry above is a separate theorem. 300 reduced-coordinate resolvent comparisons, 16 independently evaluated matrix-exponential early-time ratios at t=.15 with lead magnitude >1e-12. Max relative leading coefficient error / normalized preceding residual 1.111e-13; max absolute resolvent discrepancy 3.548e-16. Early ratios 0.95833–0.99195. All final assertions passed. Initial scipy shortest path on noncontiguous array failed, corrected by contiguous copy. Initial fixed absolute threshold on high-degree moments falsely classified numerical roundoff as a late signal and failed (error 35.04); replaced with a scale-aware threshold 1e-12 ||S||inf ||B||inf^k using max of both B norms, and scaled the preceding zero residual by the same norm bound, explicitly treating unresolved coefficients as unknown rather than exact zeros. Leading nonzero relative check retained. This is floating-point evidence, not an interval proof.

At L=4, root collocated derivative order five, coefficient (before division by d!) tree -20.9071252, path -.82734236, power -20.75672568, random -3.08462171. Farthest indexed power pair 14 first order seven coefficient +.000245981249; random pair 14 first order nine coefficient -7.31850399. Uniform tree and ordinary path final indexed pair unresolved within tested orders (tree leaf symmetry exact, path no exact darkness claimed). Strong material dependence. Laboratory discriminator: apply equal calibrated short impulses, swap only root inertia, read phase at selected separated pair, measure earliest resolvable difference and its signed coefficient against independently calibrated cross-port ringdowns. Need sufficient bandwidth and sensitivity, and fixed equilibrium/stiffness; a finite-duration pulse convolves and changes the onset exponent. No lab, continuum, nonlinear, interval or fresh CI check; no literature novelty claim. Investigator selected ports, geometries, materials, times and tolerances, no fits or zeta inputs. No substantial new fundamental physics or decisive broad RH falsification.

Replay (executed algorithm, Python NumPy/SciPy):
```python
import numpy as np
from scipy.linalg import eigh, null_space, block_diag, expm
from scipy.sparse.csgraph import shortest_path
from math import factorial
def model(L,kind):
 n=2**(L+1)-1;c=np.arange(1,n);p=(c-1)//2
 u=c[::2];v=c[1::2];e=len(u);rng=np.random.default_rng(100+L)
 if kind=='path':p=c-1
 if kind=='random':v=rng.permutation(v)
 w=np.ones(n-1);g=np.full(e,.5)
 if kind=='power':w=(1+np.arange(n-1))**(-.5);g=.5*(1+np.arange(e))**(-.5)
 if kind=='random':w=rng.uniform(.6,1.4,n-1);g=rng.uniform(.3,.7,e)
 A=np.zeros((n,n))
 for a,b,h in [(p,c,w),(u,v,g)]:np.add.at(A,(a,b),h);np.add.at(A,(b,a),h)
 vals,V=eigh(A);r=abs(V[:,-1])*np.sqrt(n);Q=null_space(r[None,:]);m=vals[-1]*np.eye(n)-A
 C=np.zeros((n,e));C[u,np.arange(e)]=-np.sqrt(2)*g*r[v];C[v,np.arange(e)]=np.sqrt(2)*g*r[u];D=np.diag(2*g*r[u]*r[v]);K=np.block([[m,C],[C.T,D]])
 return m,C,K,Q,u,v,r,A
def run():
 rows=[];err=0.;ncase=0;dark=0;viol=0;ref=0.;early=[]
 for L in [2,3,4]:
  for kind in ['tree','path','power','random']:
   m,C,K,Q,u,v,r,A=model(L,kind);n=len(m);e=len(u);j=n;N=n+e
   S=block_diag(m,np.eye(e));B=S@K;S2=S.copy();S2[j,j]=.5;B2=S2@K
   adj=abs(B)>1e-12;dist=shortest_path(np.ascontiguousarray(adj.T,dtype=float),directed=True,unweighted=True)
   ports=[]
   for i in range(e):
    b=np.zeros(N);b[u[i]]=r[v[i]];b[v[i]]=-r[u[i]];b/=np.linalg.norm(b);ports.append(b)
   a=ports[0]
   def seq(b):
    x=S@b;z=[]
    for k in range(8):z.append(x[j]);x=B@x
    return np.array(z)
   scaleB=max(np.linalg.norm(B,np.inf),np.linalg.norm(B2,np.inf));bounds=1e-12*scaleB**np.arange(8)*np.linalg.norm(S,np.inf);sa=seq(a);ka=np.flatnonzero(abs(sa)>bounds)[0]
   for i,b in enumerate(ports):
    sb=seq(b);support=np.flatnonzero(abs(S@b)>1e-12);dd=min(dist[support,j]);d=int(dd) if np.isfinite(dd) else 999
    if not np.any(abs(sb)>bounds):dark+=1;continue
    kb=np.flatnonzero(abs(sb)>bounds)[0];assert kb>=d
    if kb>d:viol+=1
    k=ka+kb;pred=-.5*(-1.)**k*sa[ka]*sb[kb]
    x=S@a;delta=np.zeros(N);assert np.allclose(S2@a,x)
    observed=[]
    for l in range(k+2):
     observed.append((-1.)**l*(b@delta));delta=B2@delta+(B2-B)@x;x=B@x
    scale=max(abs(pred),1e-12);normbound=scaleB**np.arange(k+1)*np.linalg.norm(S,np.inf);err=max(err,abs(observed[k]-pred)/scale,max(abs(np.array(observed[:k]))/normbound[:k]));ncase+=1
    if i in [0,e-1] and k<=4:
     def resp(B,t):
      H=np.block([[np.zeros((N,N)),np.eye(N)],[-B,np.zeros((N,N))]])
      return b@(expm(t*H)[:N,N:]@(S@a))
     t=.15;lead=pred*t**(2*k+1)/factorial(2*k+1);val=resp(B2,t)-resp(B,t)
     if abs(lead)>1e-12:early.append((kind,L,i,k,float(val/lead)));assert abs(val/lead-1)<.12
    if L==4 and i in [0,e-1]:rows.append((kind,i,d,int(kb),int(2*k+1),float(pred)))
   Q2=block_diag(Q,np.eye(e));Kr=Q2.T@K@Q2;Mr=block_diag(np.linalg.inv(Q.T@m@Q),np.eye(e));P=np.zeros_like(Mr);P[n-1,n-1]=1
   for s in [.2,1,4]:
    G=np.linalg.inv(Kr+s*s*Mr);G2=np.linalg.inv(Kr+s*s*(Mr+P));ar=Q2.T@a
    for b in ports:
     br=Q2.T@b;target=-s*s*(br@G[:,n-1])*(G[n-1,:]@ar)/(1+s*s*G[n-1,n-1]);actual=br@(G2-G)@ar;ref=max(ref,abs(actual-target))
 print('cases',ncase,'unresolved_first8',dark,'delayed_vs_support',viol,'max_coefficient_error',err,'max_resolvent_error',ref);print('rows',rows);print('early',early)
 assert err<1e-4 and ref<1e-10
if __name__=='__main__':run()
```

RESUME: follow manager handoff if changed; otherwise derive and test how a controlled small symmetry-breaking perturbation exposes the exactly dark sibling-leaf port, including amplitude scaling and independent radiation/linewidth controls, not another mass or frequency sweep. Distinguish exact darkness, finite precision and physical observability.
