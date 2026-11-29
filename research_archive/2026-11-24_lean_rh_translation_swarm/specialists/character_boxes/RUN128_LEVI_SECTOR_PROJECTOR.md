# RUN128 — exact Levi-sector separation of the depth-two Hecke obstruction
29 November 2026. Human source-matched conditional reduction, exact finite combinatorial checks executed. General mixed-sector supplier OPEN; no new Lean replay or terminal deletion. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. Credit Alpöge, Sernau, Claude and collaborators.

Read current mission c894234c49cf82dac100631755fe71fc01127a7b, live spine and ledger 20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a, swarm/handoff/expansion/AGENTS, five URT checkpoints 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c. Current lane RUN127 70efc065b1a7a73ce84af3c8b7d2ee53d9b8a418; latest peer editor RUN129 c75f25ee63629850c31f66acb6e608fd385f7368 (paired terminal/embedding mean, separate). Baseline actual audit d37774def985d483a16867f2a034044b61da829c: 207825 nodes, 8747620 edges, zero missing, standard axiom agreement, no sorryAx or unsafe/partial nodes. Retain run 46167991747 and original graphs.

## Actual interface
TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144: twoBlock, letterMatrix, letterRep, translatesIn, excessWeight, excessCond. ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307: exists_projector and its actual caller hasType_twisted_hecke. ClassMeans.lean b0cc77bf52f463d3c62d755b43030f964d32f8cf: exists_invariant_diagonal_form. Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48: Columns.hasType_markOperator. Actual b is product of single-letter invariant diagonal entries, not arbitrary. Let f=o0*N, B=k*f*N, K=(k+k^2)*f*N, a0=p^K, c=2K+2, t=w^c=p^(K+1), gap g=4c+2, theta=y. The degree hypothesis implies n<q=p^f. For every monomial beta, source invariant diagonal gives b_beta*product_s multinomial(beta_s)=p^B. Thus b_beta nonzero and divides p^B, which divides a0. Preserve hρ from that source, both depth factorizations and the physical operator inclusion. L_h denotes excessCond at threshold h and modulus t, first for one monomial slice.

## Exact block separation, without residue interpolation
For each letter s, define d_s=sum_{j<r} beta_{j,s}; the complementary degree is n-d_s. Group monomials by the tuple d=(d_s)_s. Since g in the native Levi is block diagonal on the same twoBlock r, so are g^{-1}, g^{-T} and all their entrywise images. Substitution therefore preserves EACH of these degrees, for every letter, even and odd. Thus letterRep is block diagonal in d integrally, not only modulo p. Let V_d be the span of that sector, P_d its coordinate projection. All P_d commute with letterRep and with the diagonal Bmat=diag b. This does not require extracting roots of unity or assuming semisimplicity, and follows from the expansion of each monomial substitution. In particular L_h=direct sum_d (L_h intersect V_d): applying P_d retains exactly the original tested coefficients in the sector and sets all others to zero. The row space of forbidden translate constraints modulo t similarly splits (each individual row has support in its own d). The outer-slice copies preserve the same decomposition. No claim that Q' itself is block diagonal; apply P_d to Q'ξ instead, which is valid without changing its column coordinates.

Write e_i(beta)=weight(excessWeight i (r-1) r,beta), and for each letter s let W_isj denote the actual coefficient of this weight. Then exact extremal values within a sector are
  U_i(d)=sum_s [d_s max_{j<r} W_isj +(n-d_s) max_{j>=r} W_isj],
  L_i(d)=sum_s [d_s min_{j<r} W_isj +(n-d_s) min_{j>=r} W_isj].
Proof: independent linear optimization on nonnegative integer compositions of d_s and n-d_s, attained by placing the whole degree on a maximizing/minimizing coordinate. Each i optimized separately, no simultaneous extremizer assumption.

## Three live branches, two resolved directly
Safe sector: U_i(d)<=theta for all i. Every vector there belongs to L_theta, even at every Levi translate, because substitution cannot leave d. On this sector take Z_d diagonal a0/b_beta, an integral exact quotient. It maps into L_theta and Bmat Z_d=a0 I exactly. No class mean or Frobenius factor construction needed.

Inactive sector: for every beta in d there exists i with e_i(beta)>theta-g. This implies every coordinate of every y in L_(theta-g) is divisible by t (take identity translate); the sufficient cheap test is some L_i(d)>theta-g. Take Z_d=0. Then y^T(Bmat Z_d-a0 I)F=0 mod t for all y in the low lattice. This also handles a sector that is both safe and inactive by selecting either valid construction.

Mixed sector: neither proved safe nor proved inactive. Only these require a remaining construction. If max_i(U_i-L_i)<=g, the sector is automatically resolved: if not safe then some U_i>theta, hence L_i>=U_i-g>theta-g, so inactive. Strict > is necessary here. This is an exact sufficient test, not a claim that every unresolved sector has active low coordinates. For k=2, r=1 the sectors are singleton, U_i=L_i for all i, so this proves the COMPLETE native exists_projector statement at that rank, using the original diagonal form but not ClassMean.exists_mean or frobOperator. For higher rank it proves the same if all sectors pass the width test (or the sharper safe/inactive test). Actual caller D.k is not established to be 2 and the full width hypothesis is not established. Do not remove those suppliers globally.

The original projector statement is recovered by direct sum of the above Z_d and any valid mixed-sector witnesses, with the original hρ unchanged. Indeed low y and F split into orthogonal coordinate sectors; their congruences sum and the image conditions hold componentwise. Conversely any existing full Z can be restricted to each mixed sector by P_d Z P_d: P_d preserves both lattices and commutes with Bmat, so the restricted congruence and image follow. Thus this is an exact sectorwise replacement interface, not an assumed new supplier.

## Propagation to RUN127 dual criterion
For any ξ, put x=Q'ξ; hQ' places every outer slice in L_(theta-g). If Bmat x lies in the forbidden row space modulo t, projection preserves that relation. In a safe sector this row space is zero (there are no forbidden monomials), so t divides b_beta*x_beta. Since b_beta divides p^B, multiplication by the quotient and cancellation in the domain gives p^(K+1-B)|x_beta, stronger than p|x_beta. In inactive sectors t|x_beta follows directly from hQ'. Only mixed sectors remain. If those are proved to have p-divisible x coordinates, all of x is p-divisible and R'Q'=I gives ξ in pE. This proves D* in the resolved-width case with actual normalization, and reduces general D* to the live mixed-sector row relation. We do not infer it merely from nested lattices: over Z/25, take x=(1,7), C=(7,-1), Bmat=I, low=high=ker C. Then Cx=0, x=18 C^T mod 25 and x is primitive. This rejects a general nested-lattice shortcut even with diagonal unit and primitive Q'. Actual excess constraints may rule out this example, so it is not an RH counterexample.

## Executed regression and dynamic search
Compared full group averaging, torus interpolation, and integral block-degree preservation. The latter is exact before reducing mod p and needs no new field-extension or interpolation premise. After splitting, safe and inactive states merge with the proved zero-obstruction state under their own sector contexts; mixed states retained. Scalar cancellation strengthens the safe result; nested lattice-only route rejected by explicit negative control. No general O(N) proof discovery claim: explicit sectors number (n+1)^N, potentially enormous; computing a specified sector's extrema needs O(N^2 k) arithmetic, not counting coefficient sizes. No actual root body replaced; no native rh_scan/prune/reduce/auto/frontier execution (Lean absent locally); no new CI PASS.

Executed Python 3 script SHA256 d23aea749d1b93032c49eeb422f7adade281805972c005a31ac4bc8f7d729eed. Output {"classification_checks":9880,"inactive":5313,"mixed":927,"mixed_negative_controls":1,"monomials":12074,"safe":3640,"scalar_checks":508,"sector_extrema":1120}. Each classification uses source formula with even s and actual cyclic powers; sample gaps/thresholds are small model values, NOT the actual HeckeSizes parameters or measured RH improvement. Reproduction core below: multiply all weights by q and enumerate integer compositions. No assertion failures.

```python
from itertools import product
from collections import defaultdict,Counter
def comps(n,k):
 if k==1: yield (n,);return
 for i in range(n+1):
  for rest in comps(n-i,k-1):yield (i,)+rest
def weights(k,N,P,r):
 a=r-1
 return [[[(P**(1+(s-1-i)%N) if b==(r if s%2==0 else a) else 0)-(P**((s-i)%N) if b==(a if s%2==0 else r) else 0) for b in range(k)] for s in range(N)] for i in range(N)]
counts=Counter()
for k,N,n,P in [(2,2,4,5),(3,2,5,5),(4,2,4,5),(3,4,2,5),(5,2,3,7)]:
 for r in range(1,k):
  W=weights(k,N,P,r);q=P**N; sectors=defaultdict(list)
  for x in product(list(comps(n,k)),repeat=N):
   d=tuple(sum(a[:r]) for a in x)
   e=tuple(sum(W[i][s][b]*x[s][b] for s in range(N) for b in range(k)) for i in range(N))
   sectors[d].append(e);counts['monomials']+=1
  for d,es in sectors.items():
   lo=tuple(sum(d[s]*min(W[i][s][:r])+(n-d[s])*min(W[i][s][r:]) for s in range(N)) for i in range(N))
   hi=tuple(sum(d[s]*max(W[i][s][:r])+(n-d[s])*max(W[i][s][r:]) for s in range(N)) for i in range(N))
   assert lo==tuple(min(e[i] for e in es) for i in range(N));assert hi==tuple(max(e[i] for e in es) for i in range(N))
   counts['sector_extrema']+=N
   for gap in (0,1,2,4):
    for theta in range(-1,n+2):
     safe=max(hi)<=theta*q
     inactive=all(max(e)>(theta-gap)*q for e in es)
     if max(h-l for h,l in zip(hi,lo))<=gap*q and not inactive:assert safe
     if k==2:assert safe or inactive
     counts['classification_checks']+=1
     counts['safe' if safe else 'inactive' if inactive else 'mixed']+=1
assert (1+7*7)%25==0 and (18*7)%25==1 and (-18)%25==7
counts['mixed_negative_controls']=1
for p,B,K in [(2,2,4),(3,1,3),(5,1,2)]:
 t=p**(K+1)
 for j in range(B+1):
  for x in range(t):
   if p**j*x%t==0:assert x%p**(K+1-B)==0
   counts['scalar_checks']+=1
import json
print(json.dumps(counts,sort_keys=True))
```

RESUME HERE: derive a uniform mixed-sector pairing using the native Levi root inequalities in the fixed d chart (start with RootLemma and the exact width formula); determine whether actual HeckeSizes makes all active sectors small-width, without assuming k=2 or scanning all sectors. HANDOFF TO integration/theta/kernel: rank-two complete conditional supplier and general sector splitting are human derivations only, not native closure; retain all mixed-sector obligations, original suppliers, and baseline graphs. Independent human RH OPEN.
