# RUN122 — accepted native conditional trace; remove the Fourier transform from its remaining finite norm proof
29 November 2026. PARTIAL: accepted native local conditional caller, new independently checkable human lemma and exact finite-model regressions. No unconditional native replacement or RH closure. Credit Alpöge, Sernau, Anthropic collaborators and Claude for upstream. Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## Preflight and accepted replay
Current mission c894234c49cf82dac100631755fe71fc01127a7b, live spine 7cf933971cff3eb7d48a6923e7741ccce16db415, live ledger 20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a, human manuscript 619ae01be98c32e053eef1c8bcd44ccddd0664e7 (targeted B), root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, SWARM, HANDOFF, EXPANSION and applicable continuity/state/protocol openings retrieved. Five mandatory lightning checkpoints retrieved: cyclotomic 99916ed1a2060ab6df89ed2c5e98304e71e887e3, adaptive 52b7e4ba0f017c3a381cfa300db940b6cbe514bc, linear e3ffa2510895ddfda715a50fed35d11c9a1d5352, propagation d1222a0c4b223842a4364dae820ff8caf80e2aee, direct chain da755b6ca49f64b39a6c97c120ceb68b8f956cb8. Baseline run 46167991747 pick/run/record reread as successful. Preserve it and later terminal baselines. C2 editor ledger additions concern distinct suppliers.

RUN121 repair actually passed: compute/rh-compact-urt-finite-mean-repair-20261129/status.json on cathedral-research-state, blob 67073eccd58c0baa4dc73459f75ef1b10b9d86d3, returncode 0, 303.3 s, 2026-11-29T03:57:58Z, run 46222270569. URTFiniteMeanTrace.log blob aa90bcedf23eabc009426f063e6f37f6be25715a contains URT_FINITE_MEAN_TRACE_GUARDS_OK and exactly propext, Classical.choice, Quot.sound for both new declarations. Three-root comparison blob 2240beb15e7e44d22000aa963f830af90d70afd9: all 15 guards true. Union summary blob 6f2f7306ce0e1089ee76bbcbfb6a001742150469: 98,890 nodes, 2,954,492 edges, zero missing, per-root exits 0. Mask histogram {1:5921,7:88346,5:4610,6:3,4:10}; old 98,877, pointwise 88,349, conditional 92,969. Independently summing masks: old=5921+88346+4610, conditional=88346+4610+3+10, old-only relative to conditional=5921, conditional-only=13, net difference=5908. The floor theorem mask is 1, pointwise 6, amplitude 7; neither New.grh nor riemannHypothesis in any root. These are DIFFERENT statements; the difference is not an actual terminal deletion. RUN121 file blob 2ff16cc7e74c3e892a548795b529c4a3de3b02a1. Its hNorm, level/section and original supplier conditions remain explicit. Do not rerun this accepted proof.

## Actual target and dynamic branch update
New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444, re_trace_besselS_le lines 38–100, original level/section existence 44–49. RUN121 now supplies the weighted trace conditional on the finite norm of the SAME supported phase and section. RUN113 (70309b13958adf632a059cb3cd0dce1e68eba341) established the norm/affine collision via unitary additive Fourier; RUN115 (8df02214817ba39fe3f9f31e97311ba68792cd8f, note 787d0ba6302e138f94e1480f9692146396dd2b1c) supplies its Krylov density bound, RUN116 (520ee07dc13a617f40787b6da87ae6a27e267d28, note b85212e29527ba31272af5b0e6c46f22a75d56) supplies the split coordinate derivation under the stated chart premises. RUN120's rational budget finishes the product. The direct finite character bridge is not yet native checked.

Search branches after the accepted replay: (A) formalize the entire unitary Fourier transform, normalization and commutation; (B) use only a single character sum on an intersection and its trace-dual affine intersection; (C) bound by absolute values before averaging. C fails: nonempty intersections may have character sum exactly zero (63 witnessed below). A remains valid but requires more machinery. B succeeds termwise below, so recompute remaining resistance: no need to define a Fourier operator or prove its isometry/intertwining for this route. Merge at the SAME density D(Y) of RUN115, keeping all finite split premises. No new graph scan or claim of general O(N) discovery.

## Lemma — direct pairwise collision identity (no Fourier transform)
Let F be a finite field of order q; W=Mat_n(F), N=n², G=GL_n(F). Let J be any F-linear subspace of W of dimension d (for application J is the strictly upper block space with block sizes (1^r,m,1^r)). Let ell:J→F be linear and psi:F_add→C^× a nontrivial additive character. Its values have modulus one by finiteness. Put f(A)=psi(ell(A)) for A in J and 0 otherwise. Let K={Y∈W : tr(YA)=ell(A) for ALL A∈J}. The trace pairing is nondegenerate (matrix units pair E_ij with E_ji); hence K is a nonempty affine subspace of codimension d. Let (P u)(A)=|G|⁻¹ sum_g u(g⁻¹Ag).

For each fixed g define J_g=gJg⁻¹, ell_g(A)=ell(g⁻¹Ag) on J_g, K_g=gKg⁻¹, I_g=J∩J_g and h=dim I_g. Then

    sum_A conj(f(A)) f(g⁻¹Ag) = q^(2d-N) |K∩K_g|.       (122.1)

Proof: left side is sum_{A∈I_g} psi(ell_g(A)-ell(A)). If the restricted difference is zero this is q^h. Otherwise the difference is a nonzero F-linear map onto F, and some translation A0∈I_g multiplies the sum by psi(diff(A0))≠1, forcing zero. On the right the two affine conditions are compatible exactly when ell and ell_g agree on I_g: necessity is immediate, and sufficiency follows by defining the functional on J+J_g by a+b↦ell(a)+ell_g(b), well-defined by agreement. Extend it linearly to W and use the nondegenerate trace pairing. In the compatible case the solution set is a translate of (J+J_g)^perp, of dimension N-2d+h; in the incompatible case it is empty. This proves (122.1) without choosing a Fourier normalization, complex square root or Jordan orbit classification.

For any function u on W with the counting inner product, P is self-adjoint (change g to g⁻¹ and change A by conjugation), and P²=P (for each product of two group elements there are |G| pairs). Thus
    ||Pf||² = <f,Pf> = E_g sum_A conj(f(A)) f(g⁻¹Ag).
The identical identity for the real indicator 1_K gives
    ||P 1_K||² = E_g |K∩K_g|.
Combining with (122.1), and setting D(Y)=q^d P1_K(Y), yields
    ||Pf||² = q^(2d-N) ||P1_K||² = E_{Y uniform W} D(Y)^2.   (122.2)
This recovers RUN113's exact dual norm with elementary finite averages only. No division by a potentially zero intersection or column dimension. For the actual nilpotent J, f and its conjugation average are supported on nilpotent matrices. Translation A↦1+A maps this support into GL_n, is conjugation-equivariant, and is a bijection between W and itself; hence the same counting norm is exactly that of the centralized supported character on GL_n. Retain nilpotence here; (122.1) alone does not require it.

This is a replacement proof of the existing RUN113 identity, not a new numerical estimate. RUN115's uniform bound applies to the identical K and D, with both middle pairing cases and explicit r,m,q premises. Its normalization is unchanged. Product factorization over the SAME selected places and the rational budget of RUN120 then prove the desired norm <=2 conditional on the native phase model. No new native theorem claimed this run.

## Source anchors and remaining formal steps
New/Filling/Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727 lines 28–58 (split primes, g_dvd_iff, actual scales), 91, 115–124 (GRes, reduction, reducedImage), 142 (selfDualChar), 391 (unipotentChar). New/Filling/GlobalToLocal.lean 6b717f446ef9a78dc4ae91400a2394bba8d91610 lines 76–97 (local lift and lattice membership), 118–119 (self-dual annihilator), 235–243 (reduction equivalence and phase character). Lib/Adelic/Poincare/BesselSubgroup.lean 4cfedb82d9c709e48f4c7ada365b284a9e68642d lines 48–63 (adjacent simple-root functional). These support RUN116's proposed native identification, not a checked finite-field adapter.

Preferred native decomposition: (1) finite conjugation mean norm as mean of correlations (same proof for complex f and indicator); (2) intersection character orthogonality and compatible restrictions, with finite submodule dimension/cardinality and trace pairing; (3) combine as (122.2), then reuse RUN115 counting and RUN120 scale. This avoids introducing Fourier transform declarations just to immediately eliminate them. Actual native phase descent, block representation, Krylov count and quantitative supplier still require proofs/replay. Preserve original floor theorem and other callers. No Lean execution for the new lemma in this run.

## Executed independent regressions
Python stdlib exact modular arithmetic in the current tool container, /tmp/run122.py SHA256 1af089174c8fd730d649c28221f35dbcd50a420d5d38a52bc6fc6f8ba58bd313. Seed 122. 204 per-conjugate comparisons across eight configurations, including both middle pairings, a non-adjacent functional control and q=2,3. Enumerate primal intersection and its character exponent histogram; independently compute dual affine cardinality by rank/augmented rank. For 80 of the same cases independently enumerate all matrices on the dual side. All exact comparisons passed; 63 inconsistent cases had a nonempty primal intersection but zero signed sum. No statistical inference. Output:
q=2 blocks(1,1): (24,0,24)
q=3 blocks(1,1): (24,1,24)
q=2 blocks(1,1,1): (32,9,32)
q=2 blocks(1,2,1), first middle pair: (32,15,0)
q=2 blocks(1,2,1), second middle pair: (32,16,0)
q=3 blocks(1,2,1): (32,10,0)
q=2 blocks(1,1,1,1,1): (12,7,0)
q=3 blocks(1,2,1), non-adjacent control: (16,5,0)
Totals (comparisons, inconsistent, explicitly enumerated dual): (204,63,80).

Reproduction (same arithmetic and random sequence):
```python
from itertools import product
from collections import Counter
from fractions import Fraction
import random
rng=random.Random(122)
def mm(a,b,q):
 n=len(a);return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(n))%q for j in range(n)) for i in range(n))
def inv(a,q):
 n=len(a); b=[list(row)+[int(i==j) for j in range(n)] for i,row in enumerate(a)]
 for j in range(n):
  k=next((k for k in range(j,n) if b[k][j]%q),None)
  if k is None:return None
  b[j],b[k]=b[k],b[j]; b[j]=[x*pow(b[j][j],-1,q)%q for x in b[j]]
  for k in range(n):
   if k!=j:b[k]=[(x-b[k][j]*y)%q for x,y in zip(b[k],b[j])]
 return tuple(tuple(row[n:]) for row in b)
def rank(rows,q):
 b={}
 for row in rows:
  a=list(row)
  for j in sorted(b):
   if a[j]:a=[(x-a[j]*y)%q for x,y in zip(a,b[j])]
  j=next((j for j,x in enumerate(a) if x),None)
  if j is not None:b[j]=[x*pow(a[j],-1,q)%q for x in a]
 return len(b)
def mk(n,pos,vals):
 a=[[0]*n for _ in range(n)]
 for (i,j),v in zip(pos,vals):a[i][j]=v
 return tuple(map(tuple,a))
def random_gl(n,q):
 while True:
  a=tuple(tuple(rng.randrange(q) for _ in range(n)) for _ in range(n));b=inv(a,q)
  if b is not None:return a,b
def transpose_flat(a):return tuple(a[j][i] for i in range(len(a)) for j in range(len(a)))
def check(q,blocks,weights,tests,enumerate_dual):
 n=sum(blocks);N=n*n;lev=[i for i,b in enumerate(blocks) for _ in range(b)]
 pos=[(i,j) for i in range(n) for j in range(n) if lev[i]<lev[j]];d=len(pos);w=[weights.get(ij,0)%q for ij in pos];J=set(pos)
 basis=[mk(n,[ij],[1]) for ij in pos];linear=[transpose_flat(a) for a in basis]; num=bad=explicit=0
 for _ in range(tests):
  g,gi=random_gl(n,q);conj=lambda a:mm(mm(g,a,q),gi,q);unconj=lambda a:mm(mm(gi,a,q),g,q)
  counts=Counter()
  for vals in product(range(q),repeat=d):
   a=mk(n,pos,vals);b=unconj(a)
   if any(b[i][j] for i in range(n) for j in range(n) if (i,j) not in J):continue
   counts[sum(t*(b[i][j]-v) for t,(i,j),v in zip(w,pos,vals))%q]+=1
  assert len({counts[i] for i in range(1,q)})==1
  primal=counts[0]-counts[1]
  equations=linear+[transpose_flat(conj(a)) for a in basis];rhs=w+w
  R=rank(equations,q);consistent=rank([(*row,z) for row,z in zip(equations,rhs)],q)==R
  dual=q**(N-R) if consistent else 0
  assert sum(counts.values())==q**(2*d-R)
  assert primal==Fraction(q)**(2*d-N)*dual
  if enumerate_dual:
   actual=sum(all(sum(a*b for a,b in zip(row,y))%q==z for row,z in zip(equations,rhs)) for y in product(range(q),repeat=N))
   assert actual==dual;explicit+=1
  if not consistent:
   assert primal==0 and sum(counts.values())>0;bad+=1
  num+=1
 return num,bad,explicit
cases=[(2,(1,1),{(0,1):1},24,True),(3,(1,1),{(0,1):1},24,True),(2,(1,1,1),{(0,1):1,(1,2):1},32,True),(2,(1,2,1),{(0,1):1,(2,3):1},32,False),(2,(1,2,1),{(0,1):1,(1,3):1},32,False),(3,(1,2,1),{(0,1):1,(2,3):2},32,False),(2,(1,1,1,1,1),{(i,i+1):1 for i in range(4)},12,False),(3,(1,2,1),{(0,3):1,(1,3):2},16,False)]
total=[0,0,0]
for q,blocks,w,k,ex in cases:
 r=check(q,blocks,w,k,ex);print(q,blocks,w,r);total=[a+b for a,b in zip(total,r)]
print('total comparisons, inconsistent, explicit dual enumeration:',total)
assert total==[204,63,80]
```

HANDOFF integration/audit: accept the RUN121 conditional trace receipt at local scope, prefer (122.1)–(122.2) as the elementary norm adapter; retain all original suppliers and prior proof evidence. RESUME HERE: implement the generic finite conjugation-average correlation identity in Lean in the authenticated RUN121 environment, with the complex and indicator instances and no Fourier assumptions, then use the termwise affine-intersection lemma as its sole local quantitative input. No schedule or protected workflow changes.
