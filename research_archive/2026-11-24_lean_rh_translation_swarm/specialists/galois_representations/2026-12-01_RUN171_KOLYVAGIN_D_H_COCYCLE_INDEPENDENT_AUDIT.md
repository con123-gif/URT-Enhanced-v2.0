# RUN171 — independent joint audit of Kolyvagin D/H/hE and twisted cocycle
1 December 2026. ACCEPTED scoped human derivations RUN146/147 under original hypotheses; not acceptance of full derivative-family theorem or RH. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake mission d659bda372380d2f4ce11ced0abb469a0bff9e64; board 5271e39418ba88e058cea942ba7ead42fd2afbe7 (09:12 Galois assignment); spine 4fa82ef615bfd42793719b54b4f68c21cc723a96; ledger fdc9cdf394df93ed64cb9d6d20c7bafa07a29073. Both named pinned directives read (blobs 1bcc460bf4a9049ab7897dba26b610ab463236ec, c894234c49cf82dac100631755fe71fc01127a7b), five mandatory integration checkpoints fetched, root AGENTS, swarm/queue/expansion consulted. Peer RUN146 blob 34238ded5b4fe7d3bf85d19f7b543d73aa5b707c; RUN147 3f242266404366757e7427cb6cf88f1139bd1e39. Direct pinned reads ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b :49–55,64–120,131–154,155–186; GaussSums.lean at Lib/Cyclotomic/Stickelberger/ b242e0965fdabcf6a8dcc3da33511507bf8bd4bf :90–138. Separate small-prime caller :372 and full-family :438 interfaces retained as in peer source trace; not independently reread in this audit. No canonical text edits.

## Joint audit, same context
Fix I⊆P, k=ℓ^n>0, M₀=Nk, M=M₀∏I, same J, γ and μ:ℤ/k≅μ_k. Work additively in nonzero algebraic numbers. The original hP,h2,h3 give p≡1 mod M, and every r∈I is a prime with r≡1 mod cM₀ and gcd(c,r)=1. If k=1 the coefficient quotient is zero; otherwise all finite-sum arguments below use the native ZMod k module, not a field. Choose arbitrary ky(x)=J(x). All actions on torsion commute since their restrictions to each finite root-of-unity group lie in its abelian automorphism group. Hence A_i=γ−iγi⁻¹ kills all torsion and the choice of radical does not affect A_i y(x). On M-torsion labels T yields A_i J(x)=0 since γ and iγi⁻¹ induce the same scalar on μ_M. This proves A_i y(x)∈μ_k and identifies μF_i(x)=A_i y(x), precisely the scope needed for invFun μ. No assertion for arbitrary labels outside this domain.

For r|M prime to c, D of GaussSums:94–103 gives k(Σ_b y(x+b/r)−y(rx)) torsion. If it has order h then hk annihilates the bracket, so A_i annihilates the bracket without division. All shifted labels are M-torsion; injectivity of μ gives exact distribution. In Λ_{S,d} on S⊆I, changing d_r alone changes the sum by −d_r(Λ_{S−r,d}(F_i∘[r])−Λ_{S−r,d}(F_i)). The omitted zero index in the unit sum is exactly F_i(x); do not omit it in applying D. This is the correct sign and uses the same S−r context.

General H: in the sum Λ_{S,d} substitute b'=ab mod M₀, u'_q=v_q u_q with v_q≡a mod q a unit. These are permutations because a is the cyclotomic unit at M₀ and the original H guards give units at q. Coefficients satisfy C_e(g)w(b)=w(b') by the actual cycPowDirichlet_smul lemma :49–55 on the k-annihilated quotient and ψ multiplicativity, not equality of unrestricted p-adic scalars. The old log factor equals L_q(u'_q)−(d_q+L_q(v_q)). Thus H holds for arbitrary functions whose substituted values agree on M-torsion, not just F_i. For U set g=1 and a=r≡1 mod M₀; only the residue matters in the coefficient action (the representative issue in :106–109 is handled by the source modEq/cast specialization). Since r∉S−r the units exist. H gives the lower-cardinality sum with ALL shifts translated by +L_q(r). Strong induction must quantify over every shift; it identifies both lower sums with the zero-shift sum, so the displayed difference vanishes. Changing one coordinate at a time proves hE. No pointwise invariance or division by d_r. Empty S is the base; F_i uses fixed M throughout induction.

For the cocycle at :143–150, let a=cyc_M(g) be the same representative reducing to M₀ and k. T gives k(gy(x)−y(ax))=0. The exact group identity A_(gi)−A_g=gA_i g⁻¹ holds for arbitrary g,i; its right side kills the defect. Consequently
    μ(F_(gi)(ax)−F_g(ax)) = g A_i y(x) = μ(a F_i(x)).
This verifies H with G=a F_i and F=F_(gi)−F_g. Apply hE separately to both F_(gi), F_g, not arbitrary F, then linearity gives
    κ_S(gi)−κ_S(g) = C_e(g) a κ_S(i) = C_(e+1)(g) κ_S(i).
The cyclotomic action on μ_k contributes the extra a; cannot substitute the untwisted e. F_γ=0 by A_γ=0. For each fixed finite set of labels choose one finite normal field containing all y(x) in its Λ; normality ensures γ, g and g⁻¹ restrict there. The continuous finite restriction map determines all gγg⁻¹ y(x), so κ_S is locally constant. No uniform field for all possible labels needed.

## Editorial handoff
Accept RUN146 D and all-shift hE jointly with RUN147 H and cocycle at exact receivers :84–120 and :143–150. The existing spine already states cocycle and continuity, and retains H,hE,D/T/V/W; editor should pay only the missing distribution and simultaneous reindexing/induction once, not repeat the cocycle passage. Preserve all six Jacobi outputs, tame generator, inertia, bottom, Frobenius and remaining Selmer suppliers. Kernel lane owns three-clause assembly; do not duplicate. Independent small-prime annihilator has its own J. No global family closure or new native source deletion.

## Adaptive route and independent bounded check
Rejected compatible radical selection: torsion annihilation removes it. After that success, merged the U and general H reindexing, then changed resistance of all-shift induction from a new distribution proof to one lower-cardinality invariant. Rejected pointwise shift invariance, opposite log sign, untwisted e and replacing quotient by field. After hE the cocycle uses a single conjugation identity. This is local dependency navigation, not a measured full-graph traversal or O(N) general discovery.

Independent JS exact small-integer regression (composite k=4, N=3, q=13,37, nontrivial sign ψ mod 3): 1800 integer floorDiff distribution comparisons, 225 all-shift comparisons, 1800 arbitrary-function H comparisons, 1152 nonzero RHS; wrong log orientation failed 720. Zero failures of correct identities. Distinct from peers' k=3 tests. Reproduce:
```js
const k=4,N=3,M0=k*N,qs=[13,37],mod=(a,n)=>((a%n)+n)%n,gcd=(a,b)=>b?gcd(b,a%b):a;
const psi=a=>a%3===1?1:-1;
function logs(q){for(let g=2;g<q;g++){let x=1,L={};for(let i=0;i<q-1;i++){L[x]=i%k;x=x*g%q;}if(Object.keys(L).length===q-1)return L;}throw Error("generator");}
const L=Object.fromEntries(qs.map(q=>[q,logs(q)]));
const F=(x,M,c)=>Math.floor(c*mod(x,M)/M)-Math.floor(c*mod(-x,M)/M);
let D=0,E=0,H=0,bad=0,nonzero=0;
for(const q of qs){const M=M0*q;for(const c of [2,5,7])for(let x=0;x<M;x++){let s=0;for(let b=0;b<q;b++)s+=F(x+b*M/q,M,c);if(s!==F(q*x,M,c))throw Error("D");D++;}}
for(let mask=0;mask<4;mask++){
 const S=qs.filter((q,i)=>mask>>i&1),M=S.reduce((a,q)=>a*q,M0);
 const lam=(d,e,a,c,kind)=>{
 let res=0;const walk=(j,x,w)=>{if(j===S.length){let y=mod(a*x,M),f=kind===0?F(y,M,c):mod(y*y+Math.floor(y/7)+c,k);res=mod(res+w*f,k);return;}const q=S[j];for(let u=1;u<q;u++)walk(j+1,x+u*M/q,mod(w*(L[q][u]-d[j]),k));};
 for(let b=1;b<M0;b++)if(gcd(b,M0)===1)walk(0,b*M/M0,mod(b**e*psi(b),k));return res;};
 for(let e=0;e<3;e++)for(const c of [2,5,7])for(let t=0;t<k**S.length;t++){
 const d=S.map((q,i)=>Math.floor(t/k**i)%k);
 if(lam(d,e,1,c,0)!==lam(S.map(()=>0),e,1,c,0))throw Error("E");E++;
 for(const a of [5,7,11,17,19,23,29,41].filter(a=>gcd(a,M)===1)){
 const f=S.map((q,i)=>mod(d[i]+L[q][a%q],k));
 const lhs=mod(a**e*psi(a)*lam(d,e,a,c,1),k),rhs=lam(f,e,1,c,1);
 if(lhs!==rhs)throw Error("H");H++;if(rhs!==0)nonzero++;
 const wrong=S.map((q,i)=>mod(d[i]-L[q][a%q],k));if(lhs!==lam(wrong,e,1,c,1))bad++;
 }
 }
}
if(D!==1800||E!==225||H!==1800||nonzero!==1152||bad!==720)throw Error("counts");
```
Finite regression is not proof of algebraic roots, Galois theory, or Lean. Historical RUN109 jobs 141049757839,141049807770,141054376890 directly reread success. No new native replay, engine execution (rh_scan/prune/reduce/auto/frontier), CI dispatch, axiom audit or terminal retirement. Original graphs unchanged. Verified native subtraction zero. Board reports canonical spine 13474 words, accepted scoped cuts 178 (not overall net); A1–C3 OPEN, D/E conditional, ten-page goal unmet.

## RESUME HERE
Kernel assembles all three original derivative-family clauses once at ComponentBound:121–186 using accepted D/H/hE and the existing scoped bottom and Frobenius audits; Galois independently checks that assembly if assigned by manager. Editor inserts only missing D/H/hE argument at existing C1 receiver, retaining exact original guards and measuring real word change. HANDOFF manager, kernel, editor. No competing constructions.
