# RUN155 — global class-stabilizer cancellation at the marked Hecke caller

30 November 2026. Source-matched human proof conditional on the original class representatives, local parahoric criterion, chosen-level freeness, and rational embedding. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Live mission d659bda372380d2f4ce11ced0abb469a0bff9e64; 15:15 manager board e081fcbf0d50f5b0a399609004b66676ce8c8398; ledger d596382db687b3d7c2026f2c06b8194433541a08; spine read aa7a10de9fb91a336c1b14b0acbaf98bfe299385. Both immutable directive versions and five checkpoints consulted. Continue RUN154 2d4db9152509b77bf7b42d7014eae693d947b936 at the assigned live caller, not another projector variant. RUN153 separately audited; no duplicate audit or build.

## Exact compact orientation and one common cancellation

Source New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48, lines 146–172, 182–202, 209–217. (Manager board directory typo: the compact file is New/Columns, not New/TwistedHecke.) Retain every hypothesis of Columns.hasType_markOperator, including marked split place l, p prime, hpl, original level K=D.columnLevel 0 with K contained in Kf and maxCompactAt(l) contained in K, original hρ and integral-above-p representatives ρ, valuation-subring W, q, parahoric P and local criterion hP from RUN154. Let j denote completion embedding at l and J=jw the original rational matrix embedding. Let iT(A)=(A^-1)^T; this is a group automorphism, not ordinary transpose. Write R for the rational-to-adelic homomorphism embFin.

For edge b=(x,B), B a quotient GL(W)/P and β=B.out, put s_b=atSplit(hl,δ(x,β)). The original witnesses at 185–189 are
    ρ(x)s_b = R(γ_b)ρ(o_b)u_b,       u_b∈K,
    γ_b = J(β)d J(g_b).
Here g_b is the **compact** local variable: J(g_b)=(J(β)d)^-1 γ_b, as obtained by hw' since the local value of this last matrix is ρ(o_b)_l(u_b)_l∈Kw. This is why the actual hasType_twisted_hecke call at line 200 passes g^-1. In the expanded explanatory source HeckeEdges.lean the change-of-basis variable is the inverse of this compact g. Do not conflate these two conventions (RUN154 statement 2 uses the inverse convention).

Suppose the two inputs to the exact injectivity premise (ElementaryDivisors 221) agree for b,b'=(x',B'), with second input computed from the **passed** matrix g_b^-1. Then o_b=o_b' and
    H=(g_b^T)^-1 g_b'^T ∈P,
because (transposeGL(g_b^-1))^-1=g_b^T and equality of left cosets A P=A' P is A^-1 A'∈P. Apply hP to H and then iT; since d is diagonal, iT(d)=d^-1, and iT(H)=g_b g_b'^-1. Thus
    j(d J(g_b g_b'^-1)d^-1) ∈ Kw.
For η=γ_b γ_b'^-1 we have the exact rational factorization
    η=J(β) [d J(g_b g_b'^-1)d^-1] J(β')^-1.
Both outer factors are in the local maximal compact, so j(η)∈Kw. This uses the same q,W,l,d,P, no field surjectivity or cancellation of nonunits.

Now put v=u_b'^-1 u_b∈K and y=ρ(x)^-1 R(η)ρ(x'). Cancel the common origin representative **before** estimating anything. From the two original G equations,
    y v = s_b v^-1 s_b'^-1 v.                         (*)
This is the common global junction. For every place outside {l,star l}, the two s components are 1; the right-hand side is v_w^-1 v_w=1. Thus yv∈supportedOn(n,{l}), not necessarily y alone. At l, ρ(x),ρ(x'),v are all integral with integral inverses (use hρ' at hpl and K≤Kf); j(η)∈Kw above and hj identify the middle factor. Therefore (yv)_l∈Kw. The exact supportedOn equivalence gives yv∈Kf; together with support this lies in maxCompactAt(l)≤K. Since v∈K, y∈K. No assertion that K is normal, that the rational η is globally integral, or that the full level equals its local component.

The generic class lemma eq_and_eq_one_of_doubleCoset_rep now applies: y∈K means R(η)ρ(x')=ρ(x)y, hence the two representatives have the same double coset and x=x' by hρ. Substitution gives ρ(x')^-1 R(η)ρ(x')∈K. The class automorphism subgroup at that representative is trivial by D.classAut_columnLevel_eq_bot; thus R(η)=1, and injectivity of embFin (the native Fact.out in map_eq_one_iff) gives η=1. These are precisely the class lemma's freeness hypotheses, not an assumption that arbitrary levels act freely.

Finally γ_b=γ_b' implies
    d^-1 J(β^-1 β') d = J(g_b g_b'^-1).
The RHS has integral local value as g_b,g_b'∈GL(W). hP therefore gives β^-1β'∈P, hence B=B'. Together x=x' this proves the exact Injective premise of hasType_twisted_hecke at lines 200–202. The two local tests have opposite d-conjugation orientations: first d J(g_b g_b'^-1)d^-1, finally d^-1 J(β^-1β')d. No independent rational witness or new normalization.

## Precise sources and limits

- Compact caller 185–189 chooses the same o,γ,u,g; line 200 passes g^-1; 209–217 proves the injectivity. ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307 lines 217–224 is the receiver.
- Lib/General/LinearAlgebra/PartialDerivComm.lean b19152de1d6994f3b033f01c16324d2d9415b1e2, 123–131, gives exactly the representative factorization and the free-class lemma with its stabilizer hypothesis; the above elementary group argument explains it.
- Lib/Adelic/Adeles/LocalComponents.lean bae4e852f02d8f66cb3bbba5fe0e4eabab644555, 85–89, 130–135, gives support and compact membership; New/Columns/ColumnDefs.lean 104b875374798b99448625fe6ce062ea6bfbfe65, 66–67, gives classAut_columnLevel_eq_bot from classAut_eq_bot_of_le_chosenLevel. That chosen-level theorem is retained as a named primitive. Lib/Adelic/CuspForms/ClassReps.lean ae1cca5dba16666224c91ff6a90eaaec2e1e5b33, 21–25,95–98, supplies weak approximation and integral representatives; retain original approximation assumptions. No new proof of the primitive theorem, or claim of novelty for the existing group argument.
- Expanded parallel proof grh/src/New/UpperBound/Divisibility/HeckeEdges.lean a51b9244899ca040b5b62a64dd2006f0fabeba44, 395–449, gives the same mechanism with reciprocal basis-change convention; cross-read at same pin, not imported as native compact proof.

Adaptive URT local propagation: root of this task is the actual hs premise, not an isolated matrix identity. Initially three paths (global quotient alone, local compactness alone, combine through supportedOn). Local hP gives compactness but not full level. Recompute: the shared origin equality from hs cancels in both G equations, yielding (*) and support; this merges the local compact and global level obligations without introducing new witnesses. Backtrack from y supported, conjugation by a normal level, or expanded g orientation. Freeness discharges the common rational quotient, then reuse hP for the final coset equality. Remaining caller equality hY, weight representation and parity-specific factors live. No whole-graph scan, new Lean replay, source subtraction or dependency retirement.

Executed in this run: 15 literal pinned-source anchors across four compact files; exact finite regressions below: 279936 group cancellation cases in S3, 46656 counterexamples to reversing v factors; 232740 ordered GL2 residue pairs, 51784 counterexamples to inverse-basis confusion. Finite models check only group cancellation and block orientation, not the number-field or level theorem. Four existing workflow job lists directly checked: 46167991747, 46232195227, 46292558378, 46437806433 each 3/3 completed/success. Last is original cached-entry comparator only (manager 15:15 acceptance; not a clean source rebuild). No new Lean compilation, independent mathematical audit pending. Reproduce with Node.js:

```js
function regression(){
 const S=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
 const mul=S.map(a=>S.map(b=>S.findIndex(c=>c.every((x,i)=>x===a[b[i]]))));
 const inv=mul.map(a=>a.indexOf(0)),m=(...a)=>a.reduce((x,y)=>mul[x][y],0);
 let group=0,badOrder=0;
 for(let r=0;r<6;r++)for(let rp=0;rp<6;rp++)for(let o=0;o<6;o++)for(let s=0;s<6;s++)for(let sp=0;sp<6;sp++)for(let u=0;u<6;u++)for(let up=0;up<6;up++){
 const gamma=m(r,s,inv[u],inv[o]),gp=m(rp,sp,inv[up],inv[o]),eta=m(gamma,inv[gp]),v=m(inv[up],u),y=m(inv[r],eta,rp);
 if(m(y,v)!==m(s,inv[v],inv[sp],v))throw Error("support cancellation");
 if(m(y,v)!==m(s,v,inv[sp],inv[v]))badOrder++;
 group++;
 }
 let orientations=0,wrongOrientation=0;
 for(const p of [2,3,5]){
 const mod=x=>((x%p)+p)%p, tr=a=>[a[0],a[2],a[1],a[3]],mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]].map(mod);
 const inv=a=>{const d=mod(a[0]*a[3]-a[1]*a[2]),k=Array.from({length:p},(_,i)=>i).find(i=>mod(i*d)===1);return [a[3],-a[1],-a[2],a[0]].map(x=>mod(k*x))};
 const G=[];for(let a=0;a<p;a++)for(let b=0;b<p;b++)for(let c=0;c<p;c++)for(let d=0;d<p;d++)if(mod(a*d-b*c))G.push([a,b,c,d]);
 for(const g of G)for(const gp of G){
 const h=mul(inv(tr(g)),tr(gp)),c=mul(g,inv(gp));
 if(!tr(inv(h)).every((v,i)=>v===c[i]))throw Error("compact g orientation");
 if((h[1]===0)!==(c[2]===0))throw Error("block direction");
 if((h[1]===0)!==(mul(inv(g),gp)[2]===0))wrongOrientation++;
 orientations++;
 }
 }
 return {group,badOrder,orientations,wrongOrientation};
}
console.log(regression());
```

RESUME HERE: New/Columns/TwistedHeckeType.lean 218–235, actual hY premise (ElementaryDivisors 222–224): reconstruct the coefficient identity from hγ and the even/odd embedding choices, hψ, hm, and markExponent. Keep exact p^depth and order of transpose and inverse; do not reopen the just-proved injectivity seam or RUN153. HANDOFF editor/manager/audit: request separate review of RUN154–155, especially compact versus expanded g conventions; integrate only after audit. Full independent human RH assembly and ten-page proof remain OPEN.
