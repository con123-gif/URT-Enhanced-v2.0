# RUN113 — finite Bessel orbit Fourier duality and exact rank-one cancellation
28 November 2026. PARTIAL. New independently checkable human mathematics, exact finite-model tests; no fresh Lean replay, no terminal dependency deletion, no assertion of a complete RH proof. Credit Alpöge, Sernau, Claude and collaborators for the native proof. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## 1. Preflight and live dependency
Read latest ONE_EQUATION_MISSION, LIVE_PROOF_SPINE, LIVE_OBLIGATIONS, targeted HUMAN_PROOF_COMPACT, AGENTS, SWARM, HANDOFF, EXPANSION and applicable state/protocol records; read all five mandatory 28-November URT checkpoints (cyclotomic, adaptive, linear traversal, propagation and direct chain). Binding amendment 99cfbd1f04c3a4c6d02c21a8fde207f2121aef20 and new directive 915f23bed902066111065dbdf0c5c3342d15fb52 retained. Latest peer head inspected db939f386835e1a95fe35a9f9a8a2e87fdf5771f; recent peer work on A/C and terminal integration is distinct. RUN112 367feb245a7b7c90f7bc4d639d614cca366ef2b8 supplies the exact normalized character and induced rank identity. Re-read original Moments.lean and the exact reduction/phase definitions below. Baseline run 46167991747 jobs pick/run/record success; actual audit-5.json at 8cf590a71ded71a5ebd00fbdea29d6fa45c39427 reports 207825 nodes, 8747620 edges, missing=0, standard axiom count=3, no sorryAx, no unsafe/partial nodes. Do not disturb it.

Exact target: New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444 lines 38–100, re_trace_besselS_le, especially existing floorZeroForm bound lines 50–72 and support transport 75–100. RUN112 reduces its remaining quantitative local trace supplier to sum_s |a(s)|² <= 2, where a is the conjugation average of the supported character on the SAME residual level component. No change to the other level, actual data S, central idempotent, trace normalization or B4 caller.

## 2. Split local model, with exact premises
New/Filling/Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727 lines 28–55, 91, 115–124, 389–396 gives star-disjoint chosen places, level g, finite product GL and character. Lib/DiscreteSeries/Bruhat/FloorGroups.lean ec03810781f335ba1c19f6b818b015f6d4014bac lines 17–38, 71, 93, 120–122 identifies the unipotent with the strict block-unitriangular group for levels, ordered as r singleton lines, a middle space M of dimension m=k+1, then r reversed dual singleton lines. Lib/Adelic/Poincare/BesselSubgroup.lean 4cfedb82d9c709e48f4c7ada365b284a9e68642d lines 48–63 defines additive simpleRootSum. New/Filling/GlobalToLocal.lean 6b717f446ef9a78dc4ae91400a2394bba8d91610 lines 76–97, 231–243 supplies local lifts integral off T, integral membership, reduction equality and phase. New/Filling/StandardLevel.lean ec149f4a38c54931f75c7e106ce94d1d6e65c5a4 lines 70–81 supplies unimodular integral Gram.

For a chosen split pair w,star(w) use the first matrix coordinate X; the other coordinate is the inverse transpose of X conjugated by the invertible pairing Gram. The Gram pairs opposite singleton levels and restricts to an invertible middle block. This maps strict block-unitriangular matrices to strict block-unitriangular matrices with the reversed paired order. Every residue matrix 1+A in this block group lifts by lifting its strict upper-block entries; the inverse is a finite geometric sum, integral; the paired coordinate is integral by unimodularity. Take identity at other pairs, use exists_toPlaces_eq and mem_latStabilizer_iff. Conversely native unipotence gives precisely this block pattern after reduction. Thus the intended H factor is 1+J, J the F_q vector space of strictly upper block matrices for sizes (1^r,m,1^r). The local character is an additive residue character of adjacent-block entries: first component simple-root chain on the first r lines and into the distinguished middle line; paired inverse transpose contributes the chain out of the middle and across the dual singleton levels. Higher powers in the inverse do not contribute to adjacent blocks. All these adjacent-block functionals have rank one (the middle one uses a nonzero row/column of the invertible middle Gram). Self-duality and g the local level modulus give nontrivial residue additive characters (use the single-place supported elements in the self-dual pairing). Distinct adjacent blocks cannot cancel each other. The global phase is the product over pairs.

For avoidance of doubt the following theorem is stated with the exact explicit finite premises: field F_q, H=1+J, character chi(1+A)=psi(ell(A)), psi nontrivial additive, ell F_q-linear; for the rank-one formula each adjacent-block functional has rank one and ell has no non-adjacent terms. The above is the proposed source-matched split-coordinate bridge. A named Lean statement for this bridge, including the selfDualChar conductor and precise basis coefficients, is NOT yet checked; if the native identification fails, the finite theorem remains valid but cannot be substituted at Moments. Do not mark the local floor theorem retired.

## 3. Successful alternative: convert the oscillatory orbit sum to a positive collision identity
Put n=m+2r, d=dim J, W=Mat_n(F_q), G=GL_n(F_q). Let f(A)=1_J(A) psi(ell(A)) and P be averaging under conjugation by G on W with counting measure. Since J nilpotent, every I+A on its conjugate support is invertible. Thus the squared norm on W is EXACTLY the required sum over G of the squared centralized supported character, after translating by I; no missing singular contribution.

The trace pairing on W is nondegenerate: matrix units E_ij pair with E_ji. Choose L with ell(A)=tr(LA). Define Jperp={Y:tr(YA)=0 for all A in J} and K=L+Jperp. Fourier transform F(v)(Y)=q^(-n²/2) sum_A v(A) psi(-tr(YA)). Nontrivial additive-character orthogonality gives F unitary; the trace conjugation identity gives FP=PF. Direct summation on J gives Ff=q^(d-n²/2) 1_K. If O denotes a G-conjugacy orbit on all matrices, P1_K equals |O∩K|/|O| on O. Consequently

    sum_s |a(s)|² = q^(2d-n²) sum_O |O∩K|² / |O|
                  = sum_O p(O)²/u(O),                         (113.1)

where p(O)=|O∩K|/q^(n²-d) and u(O)=|O|/q^n². This is an exact positive collision norm; equivalently one plus the chi-squared divergence between the conjugacy-orbit laws of a uniform affine slice point and a uniform matrix. The dual slice has all upper block entries free, its diagonal blocks free, and prescribed strictly lower block entries given by L; no restriction that slice points be invertible. Formula (113.1) is valid over arbitrary finite fields, independently of r and the special adjacent-block shape. Different extensions of ell give the SAME affine slice.

For the actual finite product, conjugation, character, uniform measure and counting norm factorize. If the per-place norms are N_w, the required bound is product_w N_w <=2. A sufficient (not established) local target is N_w <=1+C/q_w with C small enough that sum C/q_w <= log 2. Use actual q_w>=b^10, number of places f<=b/1000; no uniformity in n or r has been proved. This reduces the retained floor supplier to a precise orbit-counting problem on affine matrices, alternative to the Mackey End count of RUN112.

## 4. New exact rank-one orbit sum — cancel before taking absolute values
Take r>=1, m>=1 and assume the explicit adjacent rank-one premises of section 2. All nonzero rank-one nilpotents form one conjugacy orbit O1 (Jordan type (2,1^(n-2))). Every rank-one A in J can be written A=u v^t with u,v nonzero, modulo exactly q-1 choices of common reciprocal scaling. Let t be the last nonzero block of u. The condition A in J is precisely that v vanishes on all blocks through t. Conversely that condition makes A strict block upper, so its trace is zero.

Let b_t be block size, P_t=sum_{j<t} b_j and R_t=sum_{j>t} b_j. The character on rank-one A, for fixed u, depends ONLY on the adjacent pair (t,t+1); all other terms vanish. Summing psi(ell(u v^t)) over v in the tail including zero yields q^R_t if u_t is in the kernel of the rank-one adjacent functional, and zero otherwise; excluding v=0 subtracts exactly 1 in both cases. There are q^P_t(q^b_t-1) possible u with last block t, of which q^P_t(q^(b_t-1)-1) give the zero functional. Therefore the rank-one character sum is

    (q-1) S1 =
    sum_{t < last} [q^(P_t+R_t)(q^(b_t-1)-1) - q^P_t(q^b_t-1)].

All singleton blocks give zero in the first term. The unique middle block contributes q^(2r)(q^(m-1)-1). The second terms telescope to q^(n-1)-1, because the last block is a singleton. Cancellation gives

    S1 = -(q^(2r)-1)/(q-1).                                  (113.2)

In particular the entire m-dependent leading term vanishes exactly. The proof does NOT require the incoming and outgoing middle linear functionals to be the same, nor any relation between their coefficients: only their nonzero ranks matter. The rank-one orbit has size (q^n-1)(q^(n-1)-1)/(q-1), by choosing u nonzero, v a nonzero functional annihilating u, then dividing by q-1. Hence its exact contribution to the local norm is

    |S1|²/|O1| = (q^(2r)-1)² / ((q-1)(q^n-1)(q^(n-1)-1)).   (113.3)

This is independent of any analytic estimate; it is very small for the actual m=k+1. The identity orbit contributes exactly 1. Rank >=2 contributions remain nonnegative and are NOT bounded here. The trivial-character replacement is invalid: it loses the cancellation and can have norm >2 even at small rank (tests below).

## 5. Dynamic search / rejected branches / propagation
Start at RUN112 finite End count: tried rank/size-only support bound; rejected since dropping character cancellation changes the answer, and rank-one count itself grows with m. Recomputed resistance: the actual local group is an algebra group after the split chart, so use additive Fourier and merge identical orbit laws with same q, J, ell. This eliminates complex arithmetic in one exact alternative formulation. After obtaining it, recomputed remaining obligations: general positive slice count remains difficult; instead isolate first nontrivial nilpotent orbit on primal side, whose rank-one factorization makes exact cancellation immediate. This provides (113.2)-(113.3) and a concrete residual sum over rank>=2, NOT a proof of the full bound. Product factorization shares local dependencies without conflating different fields, characters or levels. Preserve existing Haar/phase/floor supplier, RUN112 trace and all B2/B4 roots; no actual graph deletion. No claim of O(N) general proof search or improvement in measured runtime. The new method is ordinary finite Fourier duality and rank factorization chosen by adaptive URT search, not an extra premise. Conventional baseline remains native geometric floor estimate. Full native replay and source-matched coordinate certificate remain open.

## 6. Executed exact finite models
Python standard library, /tmp/rh113.py; SHA256 8d3ba369c749ea2b65860b701db8756f5f582a9da9584b008a7daa44831e66c4. Enumerated all matrices for each of six (field,block,character) cases, conjugation orbits by elementary transvections and a diagonal generator for F3 (generate GL); exact integer root-of-unity norm, Fraction division. All six independent primal/dual sums agree. Three nontrivial-character and three trivial-character controls:

q=2 blocks=(1,1,1): native-like 32/21; trivial 16/7; 14 orbits.
q=2 blocks=(1,2,1): native-like 352/315; trivial 304/105; 34 orbits.
q=3 blocks=(1,1,1): native-like 243/208; trivial 81/26; 39 orbits.

All three trivial controls exceed 2; all three nontrivial models below 2, not a proof for large fields/dimensions. Also twelve independent exact rank-one enumerations: (q,r,m,count,S1):
(2,1,1,5,-3), (2,1,2,13,-3), (2,1,5,125,-3),
(2,2,1,49,-15), (2,2,3,241,-15), (2,3,1,321,-63),
(3,1,1,14,-4), (3,1,3,158,-4), (3,2,1,284,-40),
(3,2,2,932,-40), (5,1,1,44,-6), (5,1,2,244,-6).
Every enumeration matched (113.2). These are finite split-model regressions, not the actual native immense parameters or Lean proof.

Reproduction (standard Python; the original run used the following code):
```python
from itertools import product
from collections import deque
from fractions import Fraction

def run(q,blocks,mode='native'):
 n=sum(blocks); N=n*n; w=[q**i for i in range(N)]; size=q**N
 lev=[j for j,b in enumerate(blocks) for _ in range(b)]
 J=[i*n+j for i in range(n) for j in range(n) if lev[i]<lev[j]]
 r=(len(blocks)-1)//2
 # chain of the first r lines, one distinguished middle vector, last r lines
 mid=r; idx=list(range(r))+[mid]+list(range(n-r,n))
 edges=[(idx[i],idx[i+1]) for i in range(len(idx)-1)] if mode=='native' else []
 # Conjugate by elementary transvection I+Eab and a diagonal generator for F3.
 gs=[(i,j) for i in range(n) for j in range(n) if i!=j]
 def digits(t):
  v=[]
  for _ in range(N):v.append(t%q);t//=q
  return v
 def encode(v):return sum(x*y for x,y in zip(v,w))
 def trans(v,a,b):
  u=v.copy()
  for j in range(n):u[a*n+j]=(u[a*n+j]+u[b*n+j])%q
  for i in range(n):u[i*n+b]=(u[i*n+b]-u[i*n+a])%q
  return encode(u)
 def diag(v):
  u=v.copy()
  for j in range(1,n):u[j]=(-u[j])%q;u[j*n]=(-u[j*n])%q
  return encode(u)
 seen=bytearray(size); lhs=Fraction(0);rhs=Fraction(0);classes=0; nonzero_l=0; nonzero_r=0
 # trace pairing constraint Y[j,i]=1 for selected edges, zero for other J positions
 lower=[((i%n)*n+i//n, int((i//n,i%n) in edges)) for i in J]
 Jset=set(J); other=[i for i in range(N) if i not in Jset]
 for start in range(size):
  if seen[start]:continue
  seen[start]=1; queue=[start]; c=[0]*q; h=0
  for t in queue:
   v=digits(t)
   if all(v[i]==0 for i in other):c[sum(v[i*n+j] for i,j in edges)%q]+=1
   if all(v[i]==x for i,x in lower):h+=1
   ns=[trans(v,a,b) for a,b in gs]
   if q==3:ns.append(diag(v))
   for s in ns:
    if not seen[s]:seen[s]=1;queue.append(s)
  # q prime: |sum c_j omega^j|^2 for q=2 or 3
  if q==2: ss=(c[0]-c[1])**2
  else:ss=sum(x*x for x in c)-sum(c[i]*c[j] for i in range(q) for j in range(i+1,q))
  lhs+=Fraction(ss,len(queue));rhs+=Fraction(h*h,len(queue));classes+=1
  nonzero_l+=ss!=0;nonzero_r+=h!=0
 rhs*=Fraction(q**(2*len(J)),size)
 assert lhs==rhs,(q,blocks,lhs,rhs)
 print(q,blocks,mode,'Jdim',len(J),'classes',classes,'support_classes',nonzero_l,'slice_classes',nonzero_r,'norm',lhs,flush=True)
 return lhs
if __name__=='__main__':
 for q,b in [(2,(1,1,1)),(2,(1,2,1)),(3,(1,1,1))]:
  run(q,b);run(q,b,'trivial')

def rankone(q,r,m):
 n=2*r+m; blocks=(1,)*r+(m,)+(1,)*r
 ends=[]; acc=0
 for b in blocks:acc+=b;ends.append(acc)
 idx=list(range(r))+[r]+list(range(n-r,n));edges=list(zip(idx,idx[1:])); counts=[0]*q
 # Normalize first nonzero entry of u to 1: exactly one representative per image line.
 for i in range(n):
  for tail in product(range(q),repeat=n-i-1):
   u=(0,)*i+(1,)+tail;last=max(j for j,x in enumerate(u) if x);end=next(e for e in ends if last<e)
   for rest in product(range(q),repeat=n-end):
    if not any(rest):continue
    v=(0,)*end+rest
    counts[sum(u[a]*v[b] for a,b in edges)%q]+=1
 assert len(set(counts[1:]))==1
 actual=counts[0]-counts[1];expected=-(q**(2*r)-1)//(q-1)
 assert actual==expected,(q,r,m,actual,expected)
 print('rank1',q,r,m,'count',sum(counts),'sum',actual,flush=True)
for q,r,m in [(2,1,1),(2,1,2),(2,1,5),(2,2,1),(2,2,3),(2,3,1),(3,1,1),(3,1,3),(3,2,1),(3,2,2),(5,1,1),(5,1,2)]:rankone(q,r,m)
```

RESUME HERE: derive a rank>=2 orbital-character estimate for the SAME finite split model by factoring A=UV with rank d and grouping by the induced flag on im A; retain the exact sum over all Jordan types (not only square-zero types), compare to positive affine-slice collision (113.1), and leave original floorZeroForm live until complete local product bound, precise native split-coordinate bridge and terminal audit pass. Hand off (113.1)-(113.3) as source-linked human lemmas, not a verified B2 replacement. Other workers proceed independently.
