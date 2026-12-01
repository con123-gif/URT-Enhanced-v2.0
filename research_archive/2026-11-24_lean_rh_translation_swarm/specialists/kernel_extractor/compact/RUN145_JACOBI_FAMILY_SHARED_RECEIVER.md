# RUN145 — one Jacobi quotient supplies all six local/global interfaces

2026-12-01. Kernel lane; source-linked human proof delta conditional on the existing primitive Gauss sum, local order and Kronecker inputs; independent audit pending. No native subtraction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## Intake and adaptive route

Read live mission, spine (observed blob f7049f7375e836fc9ba11bb0aac959174fa33338), ledger, 06:16 manager board, RUN144 and both directive revisions 6369213f644dce0fd862090490e048b4723ba17e / 915f23bed902066111065dbdf0c5c3342d15fb52 and five linked lightning checkpoints. Manager assigns next unpaid Jacobi/derivative supplier, not the generator again. Reuse RUN143 graph and RUN144 inertia result (audit pending); no full scan. At ComponentBound:71 the fixed J is chosen before the l^n roots y, at :89 the six fields D,T,V,Q,_,W are extracted; the spine explicitly retains all six. First select the shift W for the Frobenius/inertia congruence. Its proof reduces to congruence of the same primitive Gauss sums used for the other fields. Recompute: rather than a separate W-only witness, use the same quotient and propagate to distribution D via the existing order calculation and Kronecker. Reject dropping the coprimality in D (counterexample below); reject assuming every torsion root reduces to one at every place. No new parallel family, no repeat hE or generator. The original graph route from RUN143 remains live. No claim of O(N) general proof discovery.

## Manuscript-ready delta at GaussSums:90–138

Fix prime p and the SAME place B over p, ord_B(p)=1. Put n=p-1. Use the existing nontrivial additive character and a primitive multiplicative-character family chi_t of F_p indexed by Z/n. Write G(t) for its nonzero Gauss sums. The previously reconstructed Stickelberger order argument gives an additive isomorphism S:Z/n -> (Q/Z)[n], ord_B G(t)={S(t)}; injectivity and equal finite cardinality give surjectivity onto this torsion subgroup. For x=S(t) define

    J(x) = G(t)^c G(-ct) / (G(ct) G(-t)^c).

Extend by 1 outside this subgroup; the source only requests x killed by M with M|n, so the extension is immaterial. Galois covariance is sigma G(t)=K_sigma(a t)G(a t) with a=cyc_n(sigma), K_sigma additive-to-multiplicative homomorphism. The K factors cancel in each G(t)^c/G(ct), hence sigma J(x)=J(ax); for M-torsion a may equally be taken modulo M. Gauss integrality and G(t)G(-t) a root of unity times p for nontrivial chi_t (G(0)=-1) make every G(t) a unit at every place off p. Thus J is a unit there. Its order at B is exactly f_c(x)=floor(c{x})-floor(c{-x}), since c{x}-{cx}=floor(c{x}). Complex conjugation at each embedding interchanges t and -t for the quotient G(t)^c/G(ct) by covariance, so the numerator/denominator of J have equal complex absolute value. In particular |J|=1 at every embedding.

For q prime dividing n and qb=0, write b=S(s), qs=0. Above q the values of chi_s on F_p^times are q-th roots and reduce to 1 in characteristic q. (Both characters vanish at 0.) Therefore G(t+s) and G(t) have identical residues. Both are units because q != p. The same applies to -t, ct and -ct, and all quotient operations on units preserve congruence. Consequently J(x+b)/J(x) lies in principalUnits at EVERY place above q, not only B or one selected A. This proves W without a new family.

For r|M, gcd(c,r)=1, let t0={rx}. The multiset of fractional representatives of x+b/r is {(j+t0)/r:0<=j<r}; c j mod r permutes residues, so summing their floors gives floor(c t0)+(c-1)(r-1)/2 (the c=0,r=1 case is direct). Applying the same formula to -x cancels the constant:

    sum_{b mod r} f_c(x+b/r) = f_c(rx).

Hence the distribution quotient U=prod_{b mod r} J(x+b/r)/J(rx) has order zero at B. At any other place above p, transport to B by the Galois action; covariance scales x and permutes b mod r because the cyclotomic scalar is a unit. Thus the SAME identity makes its order zero there. At every other finite place U is already a unit, and every complex absolute value equals 1. Kronecker (GaussSums:39–45) makes U a root of unity, i.e. finite additive order in native notation. This proves D, not exact equality U=1. All six outputs D,T,V,Q, archimedean norm, W are now derived from one J under the original primitive-character, nonzero/product, covariance, valuation, transitivity and Kronecker suppliers. No division in O/l^n or additional global norm premise.

## Actual callers and non-sharing boundary

ComponentBound:71,89 takes this one family with c and B fixed; :114–117 uses the distribution field after choosing l^n-th roots (finite-order defect, not zero); :121–154 uses T,V,Q and the earlier generator; :164–174 uses W at conjugate places for the Frobenius-to-inertia identity. Keep all root choices, hE, H, principal-unit rigidity and the derivative construction at :64–186. :438 needs the entire cocycle family in the large-prime detection argument. Independently :372–378 uses a Jacobi family for the small-prime annihilator: its p,B,c may differ; only the theorem, not the witnesses, is shared. This is a reusable human derivation, not a proof of either full detector. ReciprocityLaw:174 uses the generator; :177–181 uses its separate application-as-multiple result and law. The inspected receiver does not directly invoke exists_jacobi_family. Do not infer absence of transitive dependency or retire any graph node from this source observation.

## Actual evidence

3 pinned source blob checks, 16 corrected anchor checks (initial attempts failed because the W and exists_apply_eq_nsmul anchors were placed one or more lines early; corrected to exact containing ranges):
- Lib/Cyclotomic/Stickelberger/GaussSums.lean b242e0965fdabcf6a8dcc3da33511507bf8bd4bf: 29,70,96,117,128,134.
- Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b: 71,89,109,114,151,164–174,372,438.
- New/Selmer/ReciprocityLaw.lean 7b82ced3dd3ff2be7eedbfa63f92f2f743093223: 174,177–181.

Executed exact bounded integer floor test in JS (small integers, exact represented products, integer floor quotient here separated from any adjacent integer by >=1/48 unless exact). 89,925 coprime cases, zero failures. 15,192 failures when the coprime guard is dropped; first counterexample M=6,r=2,c=2,x=1/6: sum 0, target -1. This checks only the rational floor identity, not algebraic-number arithmetic, Gauss sums, Lean or RH. Reproduce:
```js
const gcd=(a,b)=>b===0?a:gcd(b,a%b), mod=(x,m)=>((x%m)+m)%m;
const f=(c,x,m)=>Math.floor(c*mod(x,m)/m)-Math.floor(c*mod(-x,m)/m);
let good=0,bad=0,witness;
for(let m=1;m<=48;m++)for(let r=1;r<=m;r++)if(m%r===0)
for(let c=0;c<=24;c++)for(let x=0;x<m;x++){
  let v=0;for(let b=0;b<r;b++)v+=f(c,x+b*(m/r),m);
  let t=f(c,r*x,m);
  if(gcd(c,r)===1){if(v!==t)throw Error("distribution");good++;}
  else if(v!==t){bad++;witness??={m,r,c,x,sum:v,target:t};}
}
if(good!==89925||bad!==15192)throw Error("count");
```
Historical job listings actually fetched: RUN109 46167991747 (141049757839,141049807770,141054376890) and literal Main 46437806433 (141914401369,141914570532,141921071080): all six completed success. Not fresh proof execution or new axiom audit. Existing baseline, prior native graph evidence and all obligations unchanged. No new rh_scan/prune/reduce/auto/frontier execution or dispatch; no literal equivalent smaller patch, integration owns native replay. Verified native subtraction zero. Human RH reconstruction OPEN.

## RESUME HERE

Independent audit: check the six-output same-family proof specifically GaussSums:117–138, including c=0/r=1, conjugation at every embedding, off-p unit and all-conjugate-place W, then match ComponentBound:71 and :372 separately. If accepted, editor consolidate the existing Gauss/Jacobi placeholder in place, not append a new standalone proof. Next unpaid receiver after that is the exact roots/defect distribution transfer at ComponentBound:114–117 if not already audited. No repeat of hE or RUN144. HANDOFF TO: manager, formal audit, editor.
