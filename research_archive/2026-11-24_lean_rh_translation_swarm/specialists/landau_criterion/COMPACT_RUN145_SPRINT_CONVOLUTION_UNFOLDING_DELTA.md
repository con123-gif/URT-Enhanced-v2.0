# RUN145 — one fibre identity pays the finite-place convolution tower
30 November 2026, post-06:15 milestone. Manager board 06:12 assignment: StandardLevel.lean 218–226. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Latest mission, sprint revision, five URT checkpoints, live spine/ledger, board and RUN144 read. Human source-matched delta; no native body replacement.

## Manuscript-ready substitution at the actual caller
Keep the SAME standard level, self-conjugate A-unit g integral in R, and K=unitaryLevel R g T.splitGram. Let N_j=unipotentBelow j, eta_l=heisenbergMeasure l, A_j=eta_0*...*eta_(j-1), A_0=dirac(1). Convolution means pushforward of product measures by multiplication, with s-finite factors. BigCell:455–462 supplies right N_j-invariance of A_j and A_j-almost-everywhere membership in N_j, with its original Hermitian invertibility, subgroup factorization and Haar assumptions.

For any fixed c,y in T.G define E_y={x:x y c in K}, S={y:exists u in N_j, u y c in K}. If y in S choose u in N_j with u y c in K. Then E_y=K u, since x y c in K iff x u^(-1) in K. Right translation by u preserves A_j, so A_j(E_y)=A_j(K). If y is not in S, E_y is disjoint from N_j and A_j(E_y)=0 by its a.e. support. Thus the single exact fibre formula is

    A_j({x:x y c in K}) = 1_S(y) A_j(K).

No measurable choice of u is needed: the fibre equality is pointwise. K is open by FinitePlaceDensity:184–187; S is a union over u in N_j of open inverse images, so it is open, and E_y and {z:z c in K} are measurable. Tonelli for the s-finite measures gives, for every s-finite theta,

    (A_j * theta)({z:z c in K}) = A_j(K) theta(S).

Use ENNReal conventions (zero times infinity is zero), not division or subtraction of masses. This reconstructs IntegralPlace.ascConv_mconv_unfolding, not an extra assumption.

Specialize to theta=eta_j, c=1 and j<rho. RUN144 at S=N_j (le_rfl) supplies eta_j(S)=F.floorModulus j g. The SAME A_j(K) occurs in every fibre; the recursion A_(j+1)=A_j*eta_j and base 1 in K imply

    A_(j+1)(K)=A_j(K) F.floorModulus j g,
    A_j(K)=product_(l<j) F.floorModulus l g    (j<=rho).

The two subsequent eta_rho and eta_(rho+1) are dirac(1), not additional floor masses, so A_(rho+2)=A_rho. FloorGroups:122 gives N_(rho+2)=T.besselU (also at rho). Apply the SAME fibre identity to theta and c arbitrary:

    (A_(rho+2)*theta)({z:z c in K})
     = (product_(l<rho) F.floorModulus l g)
       theta({y:exists u in T.besselU, u(y c) in K}).

The case rho=0 has empty product 1 and N_0={1}; no extra nonzero rank hypothesis. Preserve right placement of c and right coset K u even if K is not normal. This is precisely StandardLevel.ascConv_unitaryLevel and unfold_besselU.

## Source and remaining premises
- New/Filling/StandardLevel.lean ec149f4a38c54931f75c7e106ce94d1d6e65c5a4:200–226 (RUN144 mass and both callers); 230–235 next actual groupMeasure_boxSet_le.
- Lib/Adelic/Adeles/FinitePlaceDensity.lean d53185b90cb994c0af5ed56e7cf23aba91230271:184–187,282–301 (open level, measurable saturation, general unfolding).
- Lib/DiscreteSeries/Bruhat/BigCell.lean da06dcfda1a1401b8ad51f94649da9b760907a87:197–203 (floor factorization induction),302–317 (normalized chart and s-finiteness),351–370 (support and translation/conjugation invariance of each floor),378–382 (ascending convolution),399–405 (Tonelli, support),447–462 (ascending invariance and support).
- Lib/DiscreteSeries/Bruhat/FloorGroups.lean ec03810781f335ba1c19f6b818b015f6d4014bac:120–122 (Bessel saturation).
- New/RealPlace/LevelGauge.lean 05b4a710e4192b2f3d289a8e52161a6d12a2866e:191–196 (stackMeasure_zero_eq, needed at next actual caller).
Retain the native Haar normalization from RUN144, BigCell's noncommutative floor factorization and conjugation invariance, measurability and s-finiteness. The abstract invariance/support suppliers are precisely cited, not newly independently reconstructed. No general Haar uniqueness shortcut, no assumption that all floor subgroups commute or K is normal. No new native scanner/pruner execution or accepted source deletion.

## Adaptive navigation
Considered (a) expand all floor coordinates in the product; (b) identify A_j by general Haar uniqueness, requiring extra infrastructure; (c) use its existing right invariance and a.e. support on N_j. Route (c) closes the fibre without any new chart or normalization. Recompute after paying the fibre: two consumers need only the same j-context, with theta=eta_j or arbitrary theta, and c=1 only in the recursion. Merge these by specializing the shared identity rather than duplicating it. Reject assuming normality of K or moving c to the left (finite counterexample below). Keep both Dirac tails; no unproved global dependency retirement. No O(N) general proof-discovery claim.

## Actual executed finite regression
Noncommutative S3 model, counting weights 2 on A3 and 3 on an order-two subgroup, followed by two identity Diracs. All subgroups K, all c,y and three nonuniform theta measures. Reproduce in JS:
```js
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],G=perms.map((_,i)=>i),mul=(a,b)=>perms.findIndex(p=>p.every((x,i)=>x===perms[a][perms[b][i]])),inv=a=>G.find(b=>mul(a,b)===0),subsets=Array.from({length:64},(_,m)=>G.filter(i=>m>>i&1)).filter(S=>S.includes(0)&&S.every(a=>S.includes(inv(a))&&S.every(b=>S.includes(mul(a,b))))),measure=(S,w)=>G.map(i=>S.includes(i)?w:0),conv=(a,b)=>G.map(g=>G.reduce((s,x)=>s+a[x]*b[mul(inv(x),g)],0)),mass=(a,S)=>S.reduce((s,i)=>s+a[i],0);
const U=[[0],[0,3,4],G,G,G],eta=[measure(U[1],2),measure([0,1],3),measure([0],1),measure([0],1)];let A=[measure([0],1)];for(let j=0;j<4;j++)A.push(conv(A[j],eta[j]));let unfolding=0,product=0,fibre=0,wrong=0;
for(const K of subsets){let expected=1;for(let j=0;j<5;j++){if(mass(A[j],K)!==expected)throw Error("product");product++;if(j<4)expected*=mass(eta[j],G.filter(y=>U[j].some(u=>K.includes(mul(u,y)))));
for(const c of G){const sat=y=>U[j].some(u=>K.includes(mul(mul(u,y),c)));const target=G.filter(y=>K.includes(mul(y,c)));
for(const y of G){const actual=mass(A[j],G.filter(x=>K.includes(mul(mul(x,y),c))));if(actual!==(sat(y)?mass(A[j],K):0))throw Error("fibre");fibre++;}
for(let t=0;t<3;t++){const theta=G.map(i=>(i+2*t)%4);const lhs=mass(conv(A[j],theta),target),rhs=mass(A[j],K)*mass(theta,G.filter(sat));if(lhs!==rhs)throw Error("unfold");unfolding++;const incorrect=mass(A[j],K)*mass(theta,G.filter(y=>U[j].some(u=>K.includes(mul(mul(u,c),y)))));if(lhs!==incorrect)wrong++;}}}}
console.log({subgroups:subsets.length,product,fibre,unfolding,wrongOrientationDetected:wrong});
```
Actual output: subgroups=6, product=30, fibre=1080, unfolding=540, wrongOrientationDetected=30. Finite regression only, not verification of the p-adic measures or Lean. Direct GitHub job listings for RUN109 46167991747, RUN119 46232195227, RUN132 46292558378 each show pick/run/record completed success. No new Lean execution or dispatch, all accepted baselines unchanged.

## Deadline accounting / handoff
Manager 06:12 checkpoint and editor 0ec091285abe893271657ac31d5bab52bd0b551e: conditional draft 7297 whitespace words, not self-contained and no normal typeset page count. Current live read including manager metadata 7347 whitespace words. A1–C3 OPEN, D/E conditional, original Main and independent human assembly OPEN. Native original 76149 vs accepted alternate 81138 lines (manager census), zero verified net reduction. Deadline produced a conditional draft, not a complete ten-page proof. No canonical spine/ledger edit.
HANDOFF editor/manager/audit: substitute the shared fibre calculation at the StandardLevel caller, keep original invariant/support and normalized mass premises, no new wrapper necessary.
RESUME HERE: StandardLevel.lean 230–235 groupMeasure_boxSet_le at g=c=1: combine the exact unfolding with stackMeasure_zero_eq and upperMeasure_isNear_le, preserving the same theta, zeta_rank, floor gauge and quadric cone supplier; identify first unpaid quantitative input rather than repeating the convolution.
