# RUN157 — two-generator Frobenius test, with the ramified nonreduced boundary
30 November 2026, 16:28 GMT cycle. Human source-matched reconstruction of the existing primitive, independent audit pending; no native replacement or RH discovery. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager board 6fc8ae429a2ea42d67af12d4a62a9f746aa2a6c8, live spine 19355e83564bf4f7b4dfc13125449bb10f8ec054, ledger 2852bd0d5cbdd37cf62f776f25b02c030664adff; latest mission and exact sprint/lightning directives at 6369213f and 915f23be, five URT checkpoints, protocols, root AGENTS consulted. Continue RUN156 24702b4aa4bd5d9c593346cd602484ab77d1a35d; finite-prime lane owns independent audit of its conductor premise. No repeat of that proof.

## Manuscript-ready supplier at existing A1/A2 callers
Fix the original admissible P,s, N=N1, K=Q(sqrt(-d)), E=K(zeta), d prime congruent to 7 mod 8. Use RUN156's reconstructed integer-generation conclusion O_E=Z[zeta,c0], c0=(1+sqrt(-d))/2 (pending its independent audit). Let p be prime with p not dividing N, so p odd since 2|N. Let R be ANY commutative ring of characteristic p, phi:O_E->R a unital ring map, n>=0, and (c,e) either (identity,+1) or (complex conjugation,-1). Define t=phi(sqrt(-d)), chi=(p/d) in {-1,0,1}, viewed in R. No assumption p!=d, domain, reducedness, perfectness, injectivity or Frobenius surjectivity.

Since t²=-d, Euler's criterion and quadratic reciprocity for d≡3 mod 4 give, in the prime field and hence R,
    t^(p-1)=(-d)^((p-1)/2)=(p/d)=chi.
For p=d both sides are zero; no Legendre symbol reciprocity at equal primes is necessary. Multiply by t and iterate the characteristic-p ring endomorphism F(x)=x^p, which fixes integer scalars:
    t^(p^n)=chi^n t.
The formula includes n=0 with chi^0=1 even at p=d. Write a=phi(c0). Then 2a-1=t and 2 is a unit in R. For any x in R, F^n(2a-1)=2 F^n(a)-1; hence
    x=a^(p^n) iff 2x-1=chi^n t.
This pays the exact QuadField.eq_map_c₀_pow_iff, and also the sign variant
    2 phi(c(c0))^(p^n)-1=e chi^n t.
In particular one never divides by t or infers that t²=0 implies t=0.

Compare the ring maps A=phi∘sigma_v and B=F^n∘phi∘c on O_E. Both preserve the integers, so generation by c0,zeta reduces equality on all x to equality on those two generators. The automorphism sigma_v fixes c0, and c sends zeta to zeta^e and t before reduction to e·sqrt(-d). Since p∤N, ep^n is a unit modulo N; sigma_u for u=placeOfInt(ep^n) takes zeta to zeta^(ep^n). All negative powers are legitimate because zeta and its image are units. Thus
    (forall x, A(x)=B(x)) iff
       phi(sigma_v zeta)=phi(sigma_u zeta) AND (e chi^n-1)t=0.
This is exactly Parameters.frob_ext, not the stronger field-only frob_iff_eq_frobElem_pow. The latter is not substituted into the characteristic-p quotient callers.

## Propagate only the new supplier, not duplicate existing frame proofs
1. New/Columns/MarkedPrimeType.lean 43–51: RUN136 prime lane f62d5e3193c49df6613afbb5039a033814ea0357 already reconstructs the parity/localization frame and explicitly assumes frob_ext. Its v=u, e=-1, chi=-1, odd iteration d_local=o0(p) give e chi^n=1. This pays precisely that formerly retained primitive, conditionally on integer generation; do not repeat the cyclic frame, count or localization. Quotient modulo (p) need not be reduced.
2. New/Curve/ThetaProducts.lean 57–76: acceleration RUN64 8c8ccef66c25a6fd7cb45b65ea353b4bf4457299 already gives the tight-frame row identity assuming frob_ext. In its arbitrary characteristic-p quotient Q, put phi=g∘f_v, take u=v in the notation of the supplier's automorphism (native place is placeOfInt(-p^j)), e=-1, and retain Odd j OR p=d. For chi=-1 and j odd the sign guard is automatic. For p=d the native norm threshold is p^(-1/2), and f_v(sqrt(-d)) has exactly this norm by its square -d. The explicit kernel hypothesis on g therefore kills t, including j=0; no appeal to reducedness. For p=d, n>0 the exact guard is t=0, not an automatic consequence of t²=0. This supplies the prior RUN64 Frobenius premise and no further null-cone or theta-product bound. In the original caller the symbol v for the embedding is independent of the automorphism's index; keep phi=g∘f_v unchanged. In both callers the first generator equality is reflexive because the chosen automorphism is exactly sigma_u.
3. Adjacent WeilDataOfE 59–69 does assume IsDomain R and p∤Nd; there one may cancel t (nonzero since t²=-d) and compare primitive-root exponents. That branch is not used to prove either of the above quotient identities. Its distinct proof of the decomposition-group/residue-cardinality supplier is the next frontier.

Direct source reads: Lib/General/NumberTheory/QuadFieldSplitting.lean faf8fcaa6259e6d318fbe9ca59d43e63a8aaa68f lines 36–60 (Euler/reciprocity and affine equivalence); QuadField.lean 5cb62593e63a4eb887c97d6290bb8a2f5718b34b (c0, star, square and integral generation); New/Data/Different.lean 44f64349db3642e89b752cc92979999edac5c185 (admissible parameters, relDifferent_spec, cyclotomic automorphism); New/Data/WeilDataOfE.lean 8baa0621fbd228428a1226da1a8e98aa1251740d 46–56, 59–91; New/Curve/ThetaProducts.lean 044e906a110715710a4a60c0b06d73d70483afda 57–76; New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8 43–51. Static source caller matches, not fresh kernel graph. Adaptive decision: field-only cancellation branch rejected at quotient callers; direct exponent identity needs only t²=-d and odd p, then merge identical generator context and propagate to the two existing frame derivations. Recompute remaining work: domain-only Frobenius identification and its residue cardinality theorem, not another frame proof. Retain all existing evidence and hypotheses.

## Exact finite quotient regression (actually executed JS)
Use the universal quadratic algebra F_p[T]/(T²+d), including split, inert and ramified cases. Every instance of the above t-relation in a characteristic-p ring is a map out of this algebra. Test the affine iff for every x in that finite algebra, both signs and n=0..5. These tests support but do not replace the proof; d,p sample sets are local algebra parameters, not all full native P.
```js
const primes=[3,5,7,11,13,17,19,23,29,31,37,41,43,47], ds=[7,23,31,47,71,79,103,127,151,167,191,199];let checks=0,ram=0,nonzeroNilpotent=0,zeroBoundary=0;
for(const p of primes)for(const d of ds){
 const m=x=>((x%p)+p)%p, mul=([a,b],[c,e])=>[m(a*c-d*b*e),m(a*e+b*c)], eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],pow=(x,n)=>{let y=[1,0];while(n){if(n%2)y=mul(y,x);x=mul(x,x);n=Math.floor(n/2)}return y};
 const chi=p%d===0?0:Array.from({length:d-1},(_,i)=>i+1).some(x=>x*x%d===p%d)?1:-1;
 const t=[0,1], inv2=(p+1)/2, a=[inv2,inv2];
 if(!eq(pow(t,p),[0,m(chi)]))throw Error("Euler/reciprocity");
 for(const e of [1,-1]){let y=[inv2,m(e*inv2)],k=1;
 for(let n=0;n<=5;n++){let rhs=[0,m(k*e)];let good=eq([0,1],rhs);
 if(!eq(y,[inv2,m(k*e*inv2)]))throw Error("Frobenius");
 if(eq(a,y)!==good)throw Error("generator guard");
 for(let u=0;u<p;u++)for(let v=0;v<p;v++){let x=[u,v];if(eq(x,y)!==eq([m(2*u-1),m(2*v)],rhs))throw Error("affine equivalence");checks++;}
 if(p===d){ram++;if(n===0)zeroBoundary++;if(n>0&&eq(pow(t,p),[0,0])&&!eq(t,[0,0])&&!good)nonzeroNilpotent++;}
 y=pow(y,p);k*=chi;
 }}
}
console.log({pairs:primes.length*ds.length,checks,ram,zeroBoundary,nonzeroNilpotent});
```
Actual output {"pairs":168,"checks":1506528,"ram":48,"zeroBoundary":8,"nonzeroNilpotent":40}. The 40 are sign/iteration controls in four ramified local algebras, not distinct native number-field counterexamples. Concrete obstruction: in F_d[T]/T² with phi(sqrt(-d))=T≠0, t²=0 but t^d=0; for n>=1 the quadratic generator equality fails for both signs. Killing T is essential for the ramified theta caller. For n=0,e=-1 the guard also requires t=0. The field-only route cannot recover this boundary.

Actual GitHub job-list reads: 46167991747 (141049757839,141049807770,141054376890), 46292558378 (141439225567,141439291679,141446926342), 46437806433 (141914401369,141914570532,141921071080), all nine completed success. No new native compilation, no rh_scan/prune/reduce/auto/frontier execution, no new wrappers or dispatch, zero verified native source subtraction. Existing native endpoints/graphs frozen. Source-matched human argument only, pending independent audit of RUN156 and this delta; editor owns intake, no canonical changes. Full human RH proof and ten-page target OPEN.

RESUME HERE: at WeilDataOfE.lean 59–91, use the generator criterion with the additional native IsDomain R and p∤Nd to reconstruct the exact equivalence (v,e)=frobElem^n and its residue-degree receiver q_eq_pow; consult existing decomposition-group and marked-frame notes first. Preserve n=0, both sign branches and primitive order of the reduced zeta. If already proved, pivot to the next missing source-owned primitive, not repeat a peer proof.
