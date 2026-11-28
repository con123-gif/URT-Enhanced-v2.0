# Joint terminal and interior congruence orbit: exact stabilizer linearization
28 Nov 2026. Human source-matched finite algebra and endpoint covariance argument, not a compact Lean replay, not an RH proof. Continues d1b73de86888e9ab05aebc46c5258f3f4badc6bd. Native pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. Credit the native authors for the graph and theta machinery.

## 1. Native support and allowed families
GridMove.lean blob c1cb8b1e2cf780d03ae869204320c3f25573cc02: IsMuEdge, LeftInvOnMuEdges, IsTidy, path, tupleAction, endPeriod and IsTidy.exists_square_move. At stage m the path consists only of row edges in both grids. Every true-grid row edge is a mu-edge, since z=true and first index increases. Hence every nonzero term in the native final tidy witness has split-injective true-grid matrices B_j: V_j->V_(j+1), j=0,...,m-1. Use the final-square G(d) witness, with false last matrix M and true last matrix B_(m-1)=[T;k] in the final diagonal coordinates. The final graph matrix [M,T] has a right inverse. This last property is from the specific square witness, not arbitrary IsTidy. Define a=r+2mt, n=r+(2m-1)t, t=D.t; M,T each a by n; k is the one free row. V_j true rank r_j=r+1+j(t+1)+m(t-1), final r_m=a+1. These formulas follow from GridParameters.lean card_gridIndex.

For one chosen local factor R=O_w/p_w^h, residue size q_w, select 1<=s<=h, h=b1. Write K_d=ker(GL_d(R)->GL_d(R/p_w^s)), order q_w^((h-s)d²). Extend by identity on other CRT factors. Define P=K_a x prod_(1<=j<m) K_(r_j), acting at the two final diagonal nodes by H, diag(H,1), at true intermediate nodes by J_j, and identity elsewhere (in particular J_0=I). These are admissible families: only final diagonal touched, intermediate true nodes (j,m) off the diagonal, both initial nodes fixed. Edge character is 1 since each action is identity on residue fields and the chosen chars are tame. Thus native tidy functional Lambda is invariant under P.

## 2. Endpoint test invariance
Use actual Kernel.lift_equivariant (Lib/Weil/CompactLift/BranchingPeriod.lean) for arbitrary finite points, not restricted chain_equivariant. Lift each node action by reductionK0 surjectivity, at final true node use actual block(u,1) of final false lift. For each edge, pairWeil_modDatum_single and gridChar_det convert its moved point datum to omega of the old one with unit character 1; successive translations cancel at intermediate nodes because the same lift is used on both adjacent edges. Both initial forms unchanged. The two final forms are simultaneously right translated by u and block(u,1). ClassMean.lean classIntegral_sum (singleton right translate) gives invariance of the integrated F(S), since endBlockPoint(h)=block(h,flipScalar^m). No need for F to factor through a shallow level or for pointwise integrands to be invariant. In particular if H=I the entire chain outputs are unchanged, not just the period. A terminal action diag(I,v) with v nontrivial would instead change the fixed line coordinate of endBlockPoint; native admissibility requires v=1. Independent shallow invariance of free row k cannot be inferred from this.

## 3. Exact stabilizer and linearization
Under tupleAction a tuple is fixed precisely when
    H M=M,
    diag(H,1) B_(m-1)=B_(m-1) J_(m-1),
    J_(j+1) B_j=B_j J_j (j<m-1), J_0=I.
Other path matrices are unchanged. We consider projected path tuples only, not arbitrary off-path data. Support conditions persist. If H is specified, each J_j is uniquely determined working backwards, because B_j has a left inverse. Thus stabilizer injects into H fixing M. If M has residue rank rho, choose rho columns independent mod p and extend to basis of R^a. H fixing M fixes those columns, so conjugated H-I has rho zero columns, and its remaining entries are in p_w^s. Count <=q_w^((h-s)a(a-rho)). Since [M,T] is surjective, rho>=a-n=t. Orbit-stabilizer gives
    |orbit| >= q_w^((h-s)(sum_(1<=j<m) r_j² + a*rho)).
The subgroup with H=I is free by backwards induction. The terminal-only subgroup with every J_j=I is free since H fixes [M,T], a surjective matrix. Since P is a p-group, every orbit size is a power of p; each of these lower bounds is itself a power of p. Therefore all orbit sizes are divisible by
    D_w=q_w^((h-s) max(a², sum_(1<=j<m) r_j² + a*t)).
No assumption that the two free actions combine freely. In fact they need not. Taking product over chosen CRT factors gives fixed
    D_joint=gProd^(f (h-s) max(a², sum r_j²+a*t)).
This includes the earlier terminal-only factor, and for sufficiently many lifts gives the additional internal-rank sum. There is no guarantee that it compensates h*W.

Stronger exact per-configuration certificate: write H=I+pi_w^s X, J_j=I+pi_w^s Y_j, variables over R'=O_w/p_w^(h-s). Every such lift invertible and parametrization bijective. The stabilizer equations become LINEAR over R':
    X M=0,
    X T-T Y_(m-1)=0,
    k Y_(m-1)=0,
    Y_(j+1)B_j-B_jY_j=0, Y_0=0.
Let L_S be this linear map on a²+sum r_j² coordinates. Stabilizer size is |ker L_S|, orbit size exactly |im L_S|. No approximation, no need to exponentiate or enumerate GL groups. If Smith pivots over the DVR have valuations c_i, capped at h-s (including zero pivots), the exact orbit size is q_w^(sum_i max(h-s-c_i,0)). Equivalently if rank modulo p is R0, orbit size divisible by q_w^((h-s)R0), since R0 unit pivots split off. At h-s=1 the residue rank gives the exact orbit size. This is a structure reduction for computing individual orbit sizes, not a uniform better rank bound beyond the displayed D_w. Standard modular linear algebra supplies the certificate; no claim of an O(N) bound for unstructured Smith form. Backwards uniqueness provides a further elimination avenue.

## 4. Extract a common divisor even with varying stabilizers
On projected path tuples with nonzero support, choose a representative of each P orbit, indicator I. Define w(S)=I(S)*|orbit(S)|/D_joint; zero off support locus, well-defined nonnegative integer. For every allowed tuple sum_(g in P) w(g.S)=|P|/D_joint. Using Lambda and integrated test invariance yields
    Lambda(F)=D_joint Lambda(w F).
This avoids assuming every orbit has the same size. The modified functional Lambda_w retains restricted endLevel equivariance used in the native endPeriod_mem proof: w depends only on chosen CRT components, which endLevel actions fix individually (PairTensorData.lean nodeLevel). It retains left-inverse support, and coefficients of the old short sum multiplied by integer weights. To restore unit-coefficient short-sum form, repeat each term w times; its support-count bound increases by at most |P|/D_joint, independent of twist. For p-adic integral bounds this causes no loss by ultrametricity. The exact restricted endPeriod_mem caller change identified in d1b73de is still required. Do NOT claim Lambda_w is fully tidy. Conditional on that human-to-Lean caller adaptation, for any common clearing factor N_end from the actual gauge proof, (N_end/D_joint)*endPeriod(Lambda) is integral at each evaluating place; the scalar may be rational. Retain all other jet and branching factors, and audit normalization in crude_rows. This is an extension of the prior terminal-divisor argument, not a completed global improvement.

## 5. Executed test, 28 Nov
Python exact modular arithmetic, deterministic seed 20261128, p=2,h=2,s=1,a=3,n=2,t=1, true chain dimensions 1,2,4. Generate 20 random allowed configurations with [M,T] full row rank mod p, [T;k] and B_0 split-injective mod p. Congruence group sizes K_a=512, K_2=16, product 8192. Tested 163840 candidate pairs by exact modular multiplication. Stabilizer sizes 1,2,4, hence orbit sizes 8192,4096,2048. In every case orbit divisible by both terminal-only bound and joint bound using actual rho. Exact independent residue rank calculation on the linear equations yielded rank 11,12,13 respectively, agreeing in 20/20 cases. No failures. This is an actual run of a small finite model, not a native theta evaluation. Executed code:
```python
import itertools,random
import numpy as np
rng=random.Random(20261128)
def rankmod(A,p):
 A=np.asarray(A,dtype=np.int64).copy()%p
 i=0
 for j in range(A.shape[1]):
  k=next((k for k in range(i,A.shape[0]) if A[k,j]),None)
  if k is None:continue
  A[[i,k]]=A[[k,i]]; A[i]=A[i]*pow(int(A[i,j]),-1,p)%p
  for k in range(i+1,A.shape[0]): A[k]=(A[k]-A[k,j]*A[i])%p
  i+=1
  if i==A.shape[0]:break
 return i
def group(r,p,h,s):
 return np.array([np.eye(r,dtype=np.int64)+p**s*np.array(x,dtype=np.int64).reshape(r,r) for x in itertools.product(range(p**(h-s)),repeat=r*r)])
p,h,s=2,2,1;q=p**h;a,n,t=3,2,1
Hs=group(a,p,h,s);Js=group(n,p,h,s)
for trial in range(20):
 while True:
  M=np.array([rng.randrange(q) for _ in range(a*n)]).reshape(a,n)
  T=np.array([rng.randrange(q) for _ in range(a*n)]).reshape(a,n)
  k=np.array([rng.randrange(q) for _ in range(n)]).reshape(1,n)
  A=np.array([rng.randrange(q) for _ in range(n)]).reshape(n,1)
  if rankmod(np.concatenate([M,T],axis=1),p)==a and rankmod(np.vstack([T,k]),p)==n and rankmod(A,p)==1:break
 st=0
 for J in Js:
  if np.any((J@A-A)%q) or np.any((k@J-k)%q):continue
  ok=np.all((Hs@M-M)%q==0,axis=(1,2)) & np.all((Hs@T-T@J)%q==0,axis=(1,2))
  st+=int(ok.sum())
 assert st>0 and len(Hs)*len(Js)%st==0
 orb=len(Hs)*len(Js)//st
 assert orb%p**((h-s)*(n*n+a*rankmod(M,p)))==0
 assert orb%len(Hs)==0
 cols=[]
 for z in range(a*a+n*n):
  X=np.zeros((a,a),dtype=np.int64);Y=np.zeros((n,n),dtype=np.int64)
  if z<a*a:X.flat[z]=1
  else:Y.flat[z-a*a]=1
  cols.append(np.concatenate([(X@M).ravel(),(X@T-T@Y).ravel(),(k@Y).ravel(),(Y@A).ravel()]))
 assert orb==p**rankmod(np.array(cols).T,p)
 print(trial,st,orb)
```

## 6. Boundary
FormalParameter.lean, CMLattice.jet_theta_prod_integral, still scales translated theta derivatives using conjugate torsion annihilator. None of the above proves the independent free-row depth approximation or replaces h*W by log W. The group-size exponent is polynomial in ranks, whereas W grows with b. Do not keep optimizing orbit sizes as a substitute for the weight-dependent arithmetic estimate. The exact linearization does make it possible to test stronger uniform orbit ranks, but the remaining main frontier is arithmetic or the original rank-filling route. No full-chain comparator, compact Lean verification or RH closure.
