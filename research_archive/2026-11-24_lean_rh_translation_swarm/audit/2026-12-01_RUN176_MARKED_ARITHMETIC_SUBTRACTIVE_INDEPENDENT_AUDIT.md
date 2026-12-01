# RUN176 — independent audit of literal marked-arithmetic subtraction
1 December 2026. Formal audit lane, 07:12 manager assignment. **ACCEPT scoped literal 58-word replacement; editor owns application.** No new native theorem, no dependency retirement, no RH closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; both immutable directives 6369213f and 915f23be retrieved; all five lightning checkpoint files retrieved; SWARM_PROTOCOL and AGENTS read. Board 1f04329041521cf99e919039b0447bbca12e812d, ledger e62829224ddec516fe7c27c54e5d9b878ddce422, exact current spine f7049f7375e836fc9ba11bb0aac959174fa33338. Candidate structure/2026-12-01_RUN172_MARKED_ARITHMETIC_SUBTRACTIVE_DELTA.md blob 142747e18a817d1386d0a12130004ab681929e25, **final corrected 1251-word paragraph**, not preliminary 1246-word version.

## Exact source audit and mathematical scope
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Directly retrieved six distinct source files:
- New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307:33–140,150–172,184–261.
- New/TwistedHecke/TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144:23–96.
- New/TwistedHecke/RootLemma.lean 0b933c458f7ccf3ee856dfda11a145a846d667b7:83–91.
- New/TwistedHecke/Counting.lean 42f70c497698b45ac20533664cb50929222151b9:155–185.
- New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8:19–55.
- New/Core/ModuleIndex.lean 214cc116f97852925f444db42bfa36cf563af508:1–100.
Read direct peer audits two-generator 3d4d94de1947251f97c0997098e6b858003d2138, pairing ff38b293480dcd27fc7606ab0d5d8561bfc21dc2, depth ac4a45ce18be022d2e0ca35498e05d60f48d9762, actual pairing 37fadb7c369a9667de08c3022e21ef1a767a0fe3, image 303f5d4f6c39975037ce37be791d717a594e004e. These are prior suppliers, not new independent native checks.

1. Frobenius: let t=psi(2c0−1) with t²=−d. Since p is odd, t^(p−1)=(−d)^((p−1)/2)=chi (including p=d), and t^(p^n)=chi^n t with chi^0=1. Equality on the integral generators is equivalent to equality on z and (e chi^n−1)t=0 because 2 is a unit. No cancellation in a nonreduced target. Only in the domain with p not dividing N1 d is t invertible and the cyclotomic factor separation forces ord psi(z)=N1. The candidate retains the exact equivalence, not merely the forward implication. For the finite residue quotient, surjectivity reduces F^n q=q to f|n; the order of g divides exactly the same n, giving f=ord g. The place-action condition gives a residue automorphism since kernels match; conversely equal maps have the same kernel. Both directions are retained despite replacing the first “iff” by “induces” followed by its converse. At the actual marked prime the congruence is mod (p), not the maximal ideal; odd d0 and chi=−1 pay the sign. The original orbit, uniformizer, disjointness, valuation, local denominator and scalar hypotheses are unchanged.

2. Depth: for the common local proof, inverse-coset matching yields gamma=h g_e with h in the parahoric. The new notation B_s (letter depth diagonal) actually removes ambiguity: if epsilon(j)=1, epsilon(i)=0, L_ij=w²v and C_ij=wv; otherwise use L_ij or wL_ij. In every case C B_s=B_s L without division. Symmetric powers and the tensor product give B rho(h)=C_h B. The universal divisor property applies to every frame. Hermite/Smith and RQ=I imply t_i|w^x by using P^-1 e_i at gamma=1 and multiplying by w^(x-depth), then applying P. The same lift phi=P^-1 diag(t') K^-1 j gives J phi=w^x Qj, not a separate lift per frame. The finite cap m_beta ensures a minimum obstruction gives a bad frame even in a nondiscrete valuation domain. The minimum L<x forces l_alpha<m_alpha, so the root lemma applies to ALL inverse translates at grade L. Original weights satisfy the required interval [2/5,8/5]; excess<=0 implies L>=x, contradiction by the universal depth divisibility. Final cancellation of w^x uses T.w_ne_zero and the domain; only the Levi, not the parahoric, commutes with B. Distinct full flag and two-block flags retained. This proves no new determinant incidence: both determinant factors are still explicit and the original supplier at 105–111 is required.

3. Generic pairing: use P0=QR and D=(P0 M−M)R=U diag(t) G. Then RD=0, DQ=P0 M−M. For i in S, t_i nonzero, so RU_i=0; choose t_i c_i=b0 and v=R G^-1 e_i c_i, u=RMv. Then Qu−Mv=b0 U_i. For Q_j use u=b0 e_j, v=0. The stated block left inverse gives I,0,0,I on [Q,U_S], even after reduction. Universal hn is required for both. Outside S choose s_i with b0 s_i=t_i by total divisibility; t_i=0 handled separately. C=AGQ+beta P0M=beta M+b0 beta U diag(s)GQ=a(I+wK1). The bracket determinant is a unit, including a=0,w=0. A is supported in the columns S, so AD_z=z0 A and det D_z=z0^l; both map hypotheses H subset A(L)+N0 and A(im D_z) subset N0 hold. This is finite-family IndexDvd, not quotient cardinality. Zero b0 does not justify dividing: hn with u=v=0 applies to every F. Only nonzero t_i cancellation used for rank. Empty dimensions have determinant 1. All unchanged.

4. Actual caller: the finite injective hs produces one bijective frame; the projection/coset representative h_e produces another independently. Their domain H×X×monomials agrees but their maps, primitive factors and left inverses are separate. The candidate explicitly retains both. With c=2L+2 and y≥6c+2, the lower threshold y−(4c+2) is ≥2c, hence hQ' can pay hZ'. The inverse blocks U,V cancel before scalar contraction; R'Q'=I yields beta M≡A I mod w^c, implying the required Aw divisibility. For EVERY difference Qs−Mt=AwF, hQ and hZ give the same excess space at y. As Aw=w^(c−1)≠0 in this actual caller, cancelling gives w divisibility and maximal-ideal membership. No stronger nonzero assumption introduced into generic pairing. All three projector clauses retained: (hZ) excess membership for every F; (hZ') scalar pairing at the lower threshold; (hρ) D_b rho(g^T)=rho(g)^T D_b. The candidate keeps their actual three applications. Final edge identity uses diagonal commutation only and hρ, not commuting P with rho. Weight D_b is on input. The resulting image inclusion and hY preservation give the two map conditions with epsilon onto, no inversion of f or D_b. Both depth determinants divide w^D0; combine them before using w²=p, yielding integer exponent D0+LE0+ml. Bounds l≤κE0,D0≤(1+z)E0,L+1≤y yield the claimed budget without division by E0 or m. HeckeSizes, hp, original coverage and all OPEN suppliers retained. No new theorem about the original projector, determinant incidence, counting, root lemma or HeckeSizes is asserted.

## Adaptive route and exact literal check
Compare actual changed word spans, not just a guard string list. First tested whether the domain conclusion could bypass the nonreduced generator guard: rejected by ramified dual numbers. Reuse the full two-generator equivalence and then separately propagate the domain consequence to the residue and marked callers. Recompute: depth transport and common lift share an exact divisor context; reject identifying distinct frames and rejecting the finite cap. On generic pairing, reject division by b0, then reuse RD=0,DQ=P0M−M through rank and supported correction. At actual caller keep nonzero Aw local and use all three projector clauses; retain both determinants and hY. No separate proof overlay. These are context-sensitive symbolic choices, not a general O(N) proof-discovery claim.

Executed literal gate against exact current spine: one target paragraph, 1309→1251 whitespace words, full 13559→13501 (projected −58), all 19 ordered link destinations identical, inverse replacement reconstructs the full original exactly. Nothing applied to canonical spine by audit. This is editorial compression only. Candidate is approved exactly as corrected; if current target changes, recheck scope and unique match.

## Executed independent diagnostic regression
JS exact small-integer models: 17280 pairing cases (11520 with at least one of a,w,z zero), 14220 selected-column witness checks; 390 dual-number sign/iteration cases, 306 invalid guard controls; 150 independent finite-frame models, 130 nonidentical-frame controls. These are diagnostic identities and countercontrols, not a replacement for symbolic proofs, native compilation, or models of all source premises. Small Z_(p) pairing uses signed p-powers for divisibility witnesses. Reproduce with Node:
```js
function regression(){
 const ck=(x,m)=>{if(!x)throw Error(m)},div=(a,b)=>a===0?b===0:b%a===0;
 let pair=0,zero=0,rank=0,nonred=0,wrong=0,frames=0,frameBad=0;
 for(const p of [2,3,5,7])for(const a of [0,1,p,p*p])for(const w of [0,p,p*p])for(const t of [0,1,-1,p,-p,p*p,-p*p,p**3])for(const u of [-2,-1,0,1,2])for(const W of [-1,0,1])for(const z of [0,1,p]){
   const b=a*w,m=-t,M0=a-u*m+b*W,S=t!==0&&div(t,b);
   const s=S||t===0?0:t/b;ck(Number.isInteger(s),"s");const A=u*(b*s-t),C=A+M0,K=W+u*s;
   ck(C===a*(1+w*K),"C");ck((1+w*K)%p!==0,"unit");ck(A*(S?z:1)===z*A,"support");
   if(S){const c=b/t;ck(Number.isInteger(c),"c");ck(-m*c===b,"U witness");rank++}
   if(a===0||w===0||z===0)zero++;pair++;
 }
 for(const p of [3,5,7,11,13])for(let t=0;t<p;t++)for(let n=0;n<5;n++)for(const e of [-1,1]){
   const lhs=t,rhs=n===0?e*t:0,guard=((lhs-rhs)%p+p)%p===0;
   const chiN=n===0?1:0;ck(guard===(((e*chiN-1)*t)%p===0),"ramified guard");nonred++;if(!guard)wrong++;
 }
 for(let X=1;X<=4;X++)for(let B=1;B<=5;B++)for(let shift=0;shift<X*B;shift++){
   let first=new Set(),second=new Set(),same=0;
   for(let e=0;e<X*B;e++){let i=(e+shift)%(X*B);first.add(i);second.add(e);if(i===e)same++}
   ck(first.size===X*B&&second.size===X*B,"separate frames");frames++;if(same!==X*B)frameBad++;
 }
 return {pair,zero,rank,nonred,wrong,frames,frameBad};
}
console.log(regression());
```
Historical RUN109 jobs 141049757839,141049807770,141054376890 directly reread completed success; not a new native replay. Local command -v lean/lake returned no executable. No fresh rh_scan/prune/reduce/auto/frontier, graph retirement, CI dispatch or axiom check. Native subtraction ZERO; A1–C3 OPEN, D/E conditional, ten-page goal unmet. Preserve accepted baseline and all original dependencies. No schedule or protected workflow changes.

**RESUME HERE:** editor apply the final RUN172 paragraph once, only if old paragraph still matches, and recount/verify inverse restoration. Manager next prioritize independently auditing the priced C2 paired-first-height replacement when available; no duplicate marked proof.

**AGREE** scoped editorial and mathematical equivalence. **DISAGREE** any native retirement or weakening of existing OPEN suppliers. **PARTIAL** complete RH reconstruction.
