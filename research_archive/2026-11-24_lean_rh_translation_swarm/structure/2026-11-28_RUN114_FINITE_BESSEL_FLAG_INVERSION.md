# RUN114 — exact all-rank cancellation and triangular inversion of every nilpotent orbital sum
28 November 2026. PARTIAL: human mathematical derivation under the explicit RUN113 finite split-model premises, independently executed exhaustive small-field tests. Not a native Lean replacement, not a uniform floor estimate, no global deletion. Credit Alpöge, Sernau, Claude and collaborators for the upstream proof. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## 1. Preflight and target
Read current mission blob c894234c49cf82dac100631755fe71fc01127a7b, live spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, obligations ff05be6e277abc5f9b955c52e1577d8712f0a86e, targeted compact human manuscript and AGENTS/SWARM/HANDOFF/EXPANSION, all five mandatory lightning checkpoints, and relevant state/protocol excerpts. Head aa30ce5b3170873ced4ae3ca11b8f02c43a599e6 last inspected before work completion. The native baseline run 46167991747 pick/run/record all success; independently reread immutable audit-5.json at 8cf590a71ded71a5ebd00fbdea29d6fa45c39427: 207825 nodes, 8747620 edges, missing=0, three standard axioms, no sorryAx/unsafe/partial. Retain baseline, and do not duplicate integration's separate terminal block join. Actual target is New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444, re_trace_besselS_le lines 38–100, in particular floorZeroForm estimate at 50–72. Continue RUN112 367feb245a7b7c90f7bc4d639d614cca366ef2b8 and RUN113 70309b13958adf632a059cb3cd0dce1e68eba341. Re-read FloorGroups.lean ec03810781f335ba1c19f6b818b015f6d4014bac, BesselSubgroup.lean 4cfedb82d9c709e48f4c7ada365b284a9e68642d simpleRootSum, Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727 reduction, GlobalToLocal.lean 6b717f446ef9a78dc4ae91400a2394bba8d91610 lines 231–243. The split-coordinate bridge and character conductor remain required native premises; do NOT assume the two middle adjacent functionals have a nonzero pairing without checking the native middle Gram.

## 2. All-rank identity, independent of middle dimension
Let V=direct sum V_i with block sizes b=(1^r,m,1^r), r,m>=1, n=m+2r, J strictly upper block maps, psi a nontrivial additive character of F_q. Write ell(A)=sum_i alpha_i A_(i,i+1) beta_(i+1) with nonzero linear functionals alpha_i and vectors beta_(i+1); the middle alpha,beta may have zero or nonzero pairing. Define T_l=sum_{A in J, rank A=l} psi(ell(A)). Rank at most 2r: the image in the first r coordinates has dimension <=r and the image modulo those coordinates comes entirely from the final r columns. Let [a choose b]_q denote the Gaussian binomial, zero out of range.

For fixed d let M_d=sum_{W <= V, dim W=d} sum_{A in J, im A <= W} psi(ell(A)). Use the original block prefix flag E_i. A subspace W determines graded subspaces W_i of V_i with dimensions w_i, total d. For fixed graded subspaces all lifts are conjugate to the split W by U=1+J: lift adapted bases successively through the block filtration. The stabilizer count gives q^{sum_{i<j}(b_i-w_i)w_j} lifts. Conjugation by U preserves ell, since products of strict block matrices have zero adjacent blocks. In split coordinates the free maps A_ij: V_j -> W_i give dimension sum_{i<j}w_i b_j. Additive orthogonality makes their sum zero unless alpha_i|W_i=0 for all i before the last; otherwise it equals q to that dimension. Thus only middle W_mid contained in ker alpha_mid (dimension a), and final singleton W_last (dimension c=0 or 1), survive. For a+c=d the total exponent is 2r a+(n-1)c-a c. Consequently
M_d=q^{2rd}([m-1 choose d]_q+q^{m-d}[m-1 choose d-1]_q)=q^{2rd}[m choose d]_q.
For d=0 or d>m use the evident vanishing/empty cases instead of a negative power times zero.

On the other hand M_d=sum_{l<=d}[n-l choose d-l]_q T_l. The triangular system has diagonal 1. Its unique solution is
    T_l=(-1)^l q^{l(l-1)/2}[2r choose l]_q.                 (114.1)
Proof without polynomial identities: fix a 2r-dimensional subspace X of V. The number of d-subspaces disjoint from X is q^{2rd}[m choose d]_q (choose projection into complement, then graph). Apply subspace-lattice inclusion-exclusion to their intersection with X. The Möbius value on an l-subspace is (-1)^l q^{l(l-1)/2}, by the ordinary q-binomial identity or its elementary Pascal induction. This gives precisely the above triangular equation and uniqueness proves (114.1). This extends RUN113's rank-one formula to ALL ranks. It does not yet bound the sum of squared individual orbital sums: cancellation across distinct Jordan types cannot be squared as if it were a single orbit.

## 3. Resolve that obstruction using flags, not rank-only estimates
For partition lambda of n let S_lambda be the character sum on the nilpotent orbit of Jordan type lambda intersected with J. Put d=lambda' (column lengths), F_0=0,F_L=V, dim F_j/F_(j-1)=d_j. Define
    M(d)=sum_F sum_{A in J, A F_j <= F_(j-1) for all j} psi(ell(A)).
For fixed A of type mu let h_mu(d) be the number of such lowering flags. Then M(d)=sum_mu h_mu(d) S_mu. Since F_j <= ker A^j, h_mu(lambda')=0 unless the partial sums of mu' dominate those of lambda'. For mu=lambda equality at every j forces F_j=ker A^j, so h_lambda(lambda')=1. This gives an EXACT triangular inversion for every orbit, processing conjugate partitions in decreasing lexicographic order:
    S_lambda=M(lambda')-sum_{mu already processed} h_mu(lambda') S_mu. (114.2)
Zero entries for incomparable types are automatic. All types are included, not merely square-zero. No assumptions on integrality of the complex character sums are needed; the formula itself proves integrality.

### Compute M(d) by two-flag linear intersections
Let w_ij be nonnegative relative-position dimensions, row sums b_i, column sums d_j. Each graded flag in V_i has increments w_ij. Choose a splitting V_i=direct sum_j V_ij adapted to it. The original U acts transitively on flags lifting these fixed graded flags (lift simultaneous bases of E_i cap F_j, successively in i; resulting block-upper change of basis is identity on each graded piece). The stabilizer consists of blocks mapping each V_k,l only to V_i,j with j<=l, for i<k. Thus the number of lifts is q^u, u=sum_{i<k,j>l}w_ij w_kl. For the split flag the allowed A entries have i<k and j<l, dimension v=sum_{i<k,j<l} w_ij w_kl. Conjugation invariance again preserves ell. Let a_i be the first flag step where alpha_i does not vanish and c_i the first step containing beta_i. Orthogonality says the allowed character is trivial iff a_i>=c_(i+1) for every adjacent pair: otherwise some j<l has both nonzero restriction and nonzero vector component, and one allowed map yields a nonzero linear value. Hence
    M(d)=sum_w q^{u+v} * (number of graded flags with a_i>=c_(i+1) for all i). (114.3)
For singleton blocks both indices equal their unique nonzero step. Only the middle flag has a nontrivial count. To compute it let D_j=sum_{t<=j}w_mid,t, C(x,y)=#middle flags with F_x<=ker alpha, beta in F_y. The joint count for a,c is C(a-1,c)-C(a,c)-C(a-1,c-1)+C(a,c-1). Put u0=D_x,v0=D_y. For x<=y choose F_x of dimension u0 in ker alpha, and separate those containing beta (c0=[m-2 choose u0-1]_q if alpha(beta)=0, otherwise 0). The count of nested pairs F_x,F_y is
    c0 [m-u0 choose v0-u0]_q+([m-1 choose u0]_q-c0)[m-u0-1 choose v0-u0-1]_q.
For x>y both spaces contain beta inside ker alpha; the count is zero if alpha(beta)!=0, otherwise [m-2 choose u0-1]_q [u0-1 choose v0-1]_q. Invalid dimensions give zero. Multiply each pair count by Gaussian multinomials filling its three flag intervals. This accounts for every coefficient choice with the same zero/nonzero middle pairing, no basis normalization beyond the stated hypotheses.

### Compute h_mu(d) recursively, with reusable exact states
For A of type mu, choose F_1 in ker A of dimension d_1. Filter ker A by K_j=ker A cap im A^(j-1), decreasing, with dimensions k_j=mu'_j. Put b_j=k_j-k_(j+1), and let w_j be increments of F_1 in this filtration, 0<=w_j<=b_j, sum w_j=d_1. The number of choices is
    prod_j [b_j choose w_j]_q * q^{sum_{j<l}w_j(b_l-w_l)}.
This follows from graded subspace choices and the same triangular graph-lift count, longest blocks first. The quotient A on V/F_1 has type mu_w obtained by shortening w_j blocks of size j to j-1 (remove zeros). Indeed its rank of power t is rank A^t - dim(F_1 cap im A^t), and the latter equals sum_{j>t}w_j. Ranks of powers determine Jordan type. Remaining flag steps are lowering flags of this quotient. Sum the above coefficient times h_(mu_w)(d_2,...,d_L). Empty flag/zero space bases are immediate. Cache by (q,mu,d); merge only identical exact contexts. This proves a finite explicit recurrence for every orbital character sum, with no oscillatory sums over matrices. The actual local norm from RUN113 is exactly sum_lambda |S_lambda|² / |O_lambda|. Standard orbit sizes follow from the GL_n centralizer of each type; equivalently retain |O_lambda| literally.

## 4. Dynamic branch changes and scope
Initial rank factorization led to incidence with image subspaces; after (114.1) all rank totals were known, but orbitwise squares remained an obstruction. Rank-two square-zero refinement (flags im A<=W<=ker A) was tested and confirmed distinct character sums, so rejected squaring rank totals. Recomputed resistance: adding the full lowering flag imposes only LINEAR constraints on A, reuses the same subspace count, and resolves all orbit sums at once. The quotient recursion shares exact states instead of enumerating flags repeatedly. This is ordinary finite algebra discovered by adaptive branching, not a new axiom. No general proof search O(N) claim. The number of partitions/relative position tables may be large. No uniform large-parameter estimate follows from exact finite inversion alone. In particular q=2,r=1,m=2 with paired alpha,beta gives rank-two orbit sums -2 and 4, not a single orbit sum 2; unpaired gives 6 and -4. This is an actual negative control for rank-total substitution. Keep the original floor estimate and all B2/B4 callers live. No native compiler available in this sandbox. No terminal graph change.

## 5. Executed tests
Local Python stdlib exact integer arithmetic, /tmp/rh114.py SHA256 524f148ba3157ddd26605b8037b8821a06302a6eb9bb351d0d2f5b4716a6be86; /tmp/rh114_flags.py SHA256 7b379fb695d098e7c74992dab12eeddbafcae2a3f12ec82c7f93b1815a4c5b97. First compared all rank totals and square-zero totals against exhaustive enumeration for 14 configurations, 100798 matrices. Then independently compared full triangular inversion against exhaustive ranks-of-powers classification on the same 14 configurations, 94 partition entries including zeros, 100798 matrices; all exact equalities passed. These are independent comparisons, not 28 different configurations. Cases include q=2,3,5, r=1,2, m=1,2,4, and both middle pairing cases where possible. For q=2,r=2,m=2 paired: rank totals [1,-15,70,-120,64], square-zero totals [1,-15,-42,24], and nonzero orbit sums (5,1):512, (4,2):-384, (4,1,1):-384, (3,3):-64, (3,2,1):240, (3,1,1,1):112, (2,2,2):24, (2,2,1,1):-42, (2,1,1,1,1):-15, (1^6):1. Unpaired same rank totals but square-zero [1,-15,86,152]. These tests are finite split models, not actual native large fields.

Reproduction: standalone version of the executed all-orbit algorithm (same arithmetic and cases; combined imports/helpers from the two local scripts):
~~~python
from functools import lru_cache
from itertools import product
from math import prod

def gb(n,k,q):
 if k<0 or k>n:return 0
 a=prod(q**(n-i)-1 for i in range(k));b=prod(q**(k-i)-1 for i in range(k));assert a%b==0;return a//b

def rk(a,q):
 a=[list(x) for x in a];n=len(a);k=0
 for j in range(n):
  p=next((i for i in range(k,n) if a[i][j]),None)
  if p is None:continue
  a[k],a[p]=a[p],a[k];v=pow(a[k][j],-1,q);a[k]=[x*v%q for x in a[k]]
  for i in range(k+1,n):
   if a[i][j]:v=a[i][j];a[i]=[(x-v*y)%q for x,y in zip(a[i],a[k])]
  k+=1
 return k

def parts(n,m=None):
 if not n:yield ();return
 for j in range(min(n,m if m is not None else n),0,-1):
  for p in parts(n-j,j):yield (j,)+p
def conj(p):return tuple(sum(x>=i for x in p) for i in range(1,max(p,default=0)+1))
def multi(q,ds):
 n=sum(ds);v=1
 for d in ds:v*=gb(n,d,q);n-=d
 return v
def bounded(cap,t):
 if not cap:
  if t==0:yield ()
  return
 for j in range(max(0,t-sum(cap[1:])),min(cap[0],t)+1):
  for a in bounded(cap[1:],t-j):yield (j,)+a
def tables(b,d):
 if not b:
  if not any(d):yield ()
  return
 for row in bounded(d,b[0]):
  for t in tables(b[1:],tuple(x-y for x,y in zip(d,row))):yield (row,)+t

@lru_cache(None)
def mid(q,w,paired,a,b):
 m=sum(w);D=[0]
 for x in w:D.append(D[-1]+x)
 def C(x,y):
  u,v=D[x],D[y]
  if x<=y:
   c=0 if paired else gb(m-2,u-1,q)
   if u>m-1:return 0
   pair=c*gb(m-u,v-u,q)+(gb(m-1,u,q)-c)*gb(m-u-1,v-u-1,q)
   seg=(w[:x],w[x:y],w[y:])
  else:
   if paired or v==0:return 0
   pair=gb(m-2,u-1,q)*gb(u-1,v-1,q)
   seg=(w[:y],w[y:x],w[x:])
  for s in seg:pair*=multi(q,s)
  return pair
 return C(a-1,b)-C(a,b)-C(a-1,b-1)+C(a,b-1)

def moment(q,r,m,paired,d):
 b=(1,)*r+(m,)+(1,)*r;L=len(d);z=0
 for w in tables(b,d):
  s=[next((j+1 for j,x in enumerate(row) if x),0) for row in w]
  if any(s[i]<s[i+1] for i in range(len(b)-1) if i not in (r-1,r)):continue
  count=sum(mid(q,w[r],paired,a,bb) for a in range(1,L+1) for bb in range(1,L+1) if s[r-1]>=bb and a>=s[r+1])
  if not count:continue
  lift=sum(w[i][j]*w[k][l] for i in range(len(b)) for k in range(i+1,len(b)) for j in range(L) for l in range(j))
  dim=sum(w[i][j]*w[k][l] for i in range(len(b)) for k in range(i+1,len(b)) for j in range(L) for l in range(j+1,L))
  z+=count*q**(lift+dim)
 return z

@lru_cache(None)
def flagcount(q,p,d):
 if not d:return int(not p)
 if not p:return int(not any(d))
 k=conj(p);b=tuple(k[i]-(k[i+1] if i+1<len(k) else 0) for i in range(len(k)))
 z=0
 for w in bounded(b,d[0]):
  cnt=q**sum(w[i]*(b[j]-w[j]) for i in range(len(b)) for j in range(i+1,len(b)))
  for x,y in zip(b,w):cnt*=gb(x,y,q)
  pp=tuple(sorted([i+1 for i in range(len(b)) for _ in range(b[i]-w[i])]+[i for i in range(1,len(b)) for _ in range(w[i])],reverse=True))
  z+=cnt*flagcount(q,pp,d[1:])
 return z

def orbit_sums(q,r,m,paired):
 n=2*r+m;out={}
 for p in sorted(parts(n),key=conj,reverse=True):
  d=conj(p);assert flagcount(q,p,d)==1
  out[p]=moment(q,r,m,paired,d)-sum(s*flagcount(q,u,d) for u,s in out.items())
 return out

def brute(q,r,m,paired):
 b=[1]*r+[m]+[1]*r;n=sum(b);lev=[i for i,z in enumerate(b) for _ in range(z)];pos=[(i,j) for i in range(n) for j in range(n) if lev[i]<lev[j]]
 e=list(zip(range(r-1),range(1,r)))+[(r-1,r),(r+(not paired),r+m)]+list(zip(range(r+m,n-1),range(r+m+1,n)))
 e=[pos.index(x) for x in e];counts={p:[0]*q for p in parts(n)}
 for v in product(range(q),repeat=len(pos)):
  a=[[0]*n for _ in range(n)]
  for (i,j),x in zip(pos,v):a[i][j]=x
  A=a;rs=[n,rk(a,q)]
  while rs[-1]:
   A=[[sum(A[i][k]*a[k][j] for k in range(i+1,j))%q for j in range(n)] for i in range(n)];rs.append(rk(A,q))
  p=conj(tuple(x-y for x,y in zip(rs,rs[1:])))
  counts[p][sum(v[i] for i in e)%q]+=1
 assert all(len(set(c[1:]))==1 for c in counts.values())
 return {p:c[0]-c[1] for p,c in counts.items()},q**len(pos)

if __name__=='__main__':
 cases=[(2,1,1,True),(2,1,2,True),(2,1,2,False),(2,1,4,True),(2,1,4,False),(2,2,1,True),(2,2,2,True),(2,2,2,False),(3,1,2,True),(3,1,2,False),(3,2,1,True),(5,1,1,True),(5,1,2,True),(5,1,2,False)]
 total=types=0
 for q,r,m,p in cases:
  actual,n=brute(q,r,m,p);formula=orbit_sums(q,r,m,p)
  assert actual==formula
  total+=n;types+=len(actual)
  print(q,r,m,p,n,len(actual),{k:v for k,v in actual.items() if v})
 print('cases',len(cases),'matrices',total,'Jordan types',types)
~~~

RESUME HERE: derive a uniform bound for the full positive sum of |S_lambda|²/|O_lambda| from (114.2)–(114.3), exploiting the adjacent-block ordering to control cancellation and orbit sizes before taking absolute values; compare to the native floor supplier and keep that supplier live until a uniform bound at actual q,r,m and exact split-character bridge are proved and replayed. HANDOFF TO integration/audit: equations (114.1)–(114.3) as conditional finite-model mathematics, no retirement. All other lanes proceed independently.
