# Prime-window RUN171 — independent ordered marked-chain audit
1 December 2026, 07:16 cycle. ACCEPTED conditional human receiver, with explicit separation of empty/unserved branch. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager board 1f04329041521cf99e919039b0447bbca12e812d assigns this exact independent audit, not new theta scalar derivations. Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64; pinned sprint 6369213f644dce0fd862090490e048b4723ba17e (blob 1bcc460bf4a9049ab7897dba26b610ab463236ec), pinned URT 915f23bed902066111065dbdf0c5c3342d15fb52 (c894234c49cf82dac100631755fe71fc01127a7b), five checkpoints read. Spine f7049f7375e836fc9ba11bb0aac959174fa33338, ledger e62829224ddec516fe7c27c54e5d9b878ddce422, AGENTS, continuity, swarm, handoff, expansion consulted. Peer RUN171_MARKED_JET_TO_CHAIN_EXACT_RECEIVER.md blob 06cb3583a171242f332e700451fc5c560a2a1875; reuse prior independent RUN170 audit b830fc690c6cd18f1939aa87227cd05496fb07ce, do not repeat collision/row derivation.

## Independent mathematical check at actual caller
Fix the original good datum Ψ for ϑ, p prime with PadicPlace and coprime to levelNorm, original marked Λ, actual support x, j, and column level. Let C_j(x) be the original chain, r=ceilLogM(p), A_l=markExponent(l), δ=deltaP(p), and L a duplicate-free ordered list of members of Λ. The three conjuncts of LocalStatement:146–156 are essential: equivariance with all original G_f×Kf actions, exact lift equality for every column y, and raising for j<m and the specified tuple g. The latter tuple has g_l=1 on L, basicDoubleCoset index ≤r off L. The End t is chosen before x∈supp Ψ, not separately per x. Base t=1 uses the already accepted mem_raises (106–143) and preserves all three clauses.

For l∉L, choose transfer coefficients c_i from exists_hecke_transfer:50–99, one choice before x, with integrality only required for j<m. Put s=p^A_l/p^δ and T=(Σ_{i≤r} c_i s heckeSplit(ρ,l,i))t_L, in this order. The original Kf/local-level containment and previous equivariance give maxCompactAt-l invariance of t_L Φ; retain the precise local compact Hecke commutation, not an arbitrary operator commutation rule. These give the first conjunct for T. Apply the flip-lift equivariance to pass the left datum Hecke sum through the lift. The preceding lift identity puts C_(j+1)(Y_L y) in the transfer expression; this input is spherical by markOperator's column-level preservation and maxCompactAt_le_columnLevel. Transfer pays p^δ, cancelling the denominator of s; linearity yields C_(j+1)(Y_l Y_L y). No need to assume commuting Y_l, and the equality conjunct is not restricted to j<m (only coefficient norm and raising are). Here Y_l is the actual restricted integral-column operator, not a datum Hecke operator.

For the third conjunct expand the Hecke sum into its original finite double-coset representatives. As g_l=1 and l is absent from L, each term gives an old admissible tuple with l-component in the basic double coset indexed by i≤r, all other components unchanged. Old L components stay 1. Thus the previous raising bound applies before the coefficient norm. Since |p|_p=p^(-1), the bound |c_i s|≤p^(δ−A_l) has precisely this sign; the ultrametric sum closure does not incur the number of representatives. Therefore the exponent is
  E(L)=liftLoss(Λ,j)+Σ_(l∈Λ) A_l+Σ_(l∈L)(δ−A_l)
      =liftLoss(Λ,j)+Σ_(l∈Λ\L) A_l+|L|δ.
The second equality needs Nodup. After one extension, recompute the surviving mark sum by deleting just l. Neither separate |A_l| costs nor repeated-mark cancellation is licensed. Full list Λ.attach.toList has Nodup and exhausts Λ, so E=liftLoss+|Λ|δ at g=1.

For each j choose this same t_j for all support x. Write Y=(Λ.attach.toList.map markOperator).prod and Ĉ_j for chain of t_j-modified data. Induct on j using the lift equality:
  Ĉ_0(v)=v=C_0(Y^0v);
  Ĉ_(j+1)(v)=lift(t_j Φ_j, C_j(Y^jv))=C_(j+1)(Y(Y^jv))=C_(j+1)(Y^(j+1)v).
This is composition by pow_succ' (left multiplication), not a rearrangement of individual factors. The original H.gaugeLe_chain uses the equivariance, unit start, hv.2 and raising at g=1 for j<m; the original GaugeLe.restrictToY uses p≠D.N from hΛ.not_dvd_gProd_mul_N. Hence GaugeLe 1 p^(Σ_(j<m)(|Λ|δ+liftLoss(Λ,j))) (Bμ ϑ Ψ (Y^m v)). Preserve all original integralColumns membership, ramification, good datum, fixed p/place, kernel, support and restriction premises. This is the actual LocalStatement:184–196 caller.

At the full mark, put T=|tops∩evenPlaces Λ|a/x₁, F=f(log B)^2(a/p). The exact scalar suppliers JetExponentBound:168–204 and 208–221, full-mark zero collision (148–151), inert χ=−1 and F≤loss (30) give
  U_j=|Λ|δ+rΣ_ev lowColumns≤loss/m+T,
  J_j=jetExponent≥gain/m+T−F/m,
  U_j−J_j≤(loss+F−gain)/m≤(2loss−gain)/m.
Sum over precisely m stages (m>0) and use p>1 to obtain the actual gauge at LocalStatement:254–260. The equal T cancels before estimating, no sign restriction on gain−loss is needed. This application is accepted; the two scalar suppliers themselves remain OPEN in the human reconstruction, owned by theta lane.

Empty Λ is permitted in the general chain theorem: Y=1, ev=∅, exponent Σ_j(−J_j). It does NOT by itself license full-mark zero collision or inert χ. Use instead LocalStatement:262–270 with original small-nonsplit premise: J_j≥gain/m−collisionSum(p,∅)−F/m, giving exponent m·collisionSum+loss−gain. Only with not-served and JetExponentBound:135–145 does m·collisionSum≤loss follow. For p^jetCeil multiples use original scalar linearity/valuation and separate collisionSum_le ceiling as at 272–278. Do not conflate the two branches or delete the independent index/submodule construction (LocalStatement:230–246). No duplicated marked row proof.

## Editor intake (one exact caller, not separate new manuscript)
After the accepted row/diagonal bound, define E(L)=liftLoss+Σ_(l∉L)A_l+|L|δ for a Nodup ordered list. The original uniform Hecke transfer extends t_L by left multiplication with Σ_i c_i p^(A_l−δ) T_(l,i); compact equivariance preserves spherical inputs and transfer pays p^δ, giving lift on Y_l Y_L. Off-list double-coset insertion preserves the old tuple and the coefficient norm pays δ−A_l for j<m, so exactly one mark cancels. For the full list, the same t_j for every support x gives Ĉ_j(v)=C_j(Y^jv) by ordered induction; gaugeLe_chain and restrictToY (p≠N) yield the sum of |Λ|δ+liftLoss. For full marks, collision=0 and χ=−1, and the original scalar estimates U_j≤loss/m+T, J_j≥gain/m+T−F/m with F≤loss cancel T and give 2loss−gain after summing m stages. For empty Λ retain the separate collision bound m·collisionSum+loss−gain and original small-nonsplit/not-served conditions, not the full-mark gain argument. Keep all scalar suppliers and index OPEN. Do not overwrite the current spine; manager/editor may merge once at exact caller.

## Executed independent finite controls (JavaScript)
Models only, not actual theta representations or native replay. Noncommuting unimodular matrices with stage-dependent conjugacy model the ordered equality; integer exponent controls model the Nodup cancellation and full/empty collision distinction.
```js
const mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]], inv=a=>[a[3],-a[1],-a[2],a[0]], I=[1,0,0,1], eq=(a,b)=>a.every((x,i)=>x===b[i]);
const U=[1,1,0,1],V=[1,0,1,1],W=[1,-1,0,1];let chains=0,badOrder=0,prefix=0,repeated=0,scalar=0,badCollision=0;
for(const A of [U,V,W])for(const B of [U,V,W])for(const L0 of [U,V,W])for(const L1 of [U,V,W]){
 const Y=mul(A,B);let C=I,Cm=I,Ypow=I;
 for(const L of [L0,L1,L0,L1]){
  C=mul(L,C);const T1=mul(mul(C,A),inv(C)),T2=mul(mul(C,B),inv(C));Cm=mul(mul(mul(T1,T2),L),Cm);Ypow=mul(Y,Ypow);
  if(!eq(Cm,mul(C,Ypow)))throw Error("chain");
  if(!eq(mul(mul(T2,T1),C),mul(C,Y)))badOrder++;chains++;
 }
}
for(let a=0;a<6;a++)for(let b=0;b<6;b++)for(let d=0;d<6;d++)for(let ell=-5;ell<=5;ell++){
 let E=ell+a+b; E+=d-b;if(E!==ell+a+d)throw Error("tail");prefix++;
 E+=d-a;if(E!==ell+2*d)throw Error("full");prefix++;
 if(E+d-a!==E)repeated++;
}
for(let m=1;m<8;m++)for(let T=0;T<8;T++)for(let e=0;e<8;e++)for(let G=-8;G<=8;G++)for(let c=0;c<4;c++){
 const U=e+T,J=G+T-e-m*c;
 if(U-J!==2*e-G+m*c)throw Error("scalar");
 if(c>0 && U-J>2*e-G)badCollision++;scalar++;
}
console.log({chains,badOrder,prefix,repeated,scalar,badCollision});
```
Actual output: chains=324, badOrder=144, prefix=4752, repeated=1980, scalar=30464, badCollision=22848. Negative controls count order reversal differences, extra duplicate mark contributions, and violation of the no-collision target in the saturated scalar model. Finite models are not a proof of native transfer.

Adaptive URT: preserve the paid row supplier, choose exact transfer normalization over estimating absolute mark charges, then update live residual after each cancellation, follow ordered chain instead of commuting, and use full-mark zero collision only when its guard survives. Backtrack to separate empty branch otherwise. Remaining quantitative scalars already assigned to theta lane; no duplicate work. No O(N) claim for discovery, no native rh_scan/prune/reduce/auto/frontier run, no new CI dispatch/compilation or terminal dependency retirement. Directly fetched original RUN109 46167991747 three jobs completed success IDs 141049757839,141049807770,141054376890 (historical baseline only). Direct source reads: LocalStatement.lean blob 9d5bd0d698b0db2850cbd306d8d400d7e99a3547:38–99,106–196,230–278; JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a:30,86–151,152–221. Manager's 07:12 board reports 13559 words (candidate 58-word reduction pending independent formal audit), verified native subtraction zero; A1–C3 OPEN, D/E conditional.

RESUME HERE: check manager board and editor intake of this accepted RUN171 exact receiver; independently audit theta lane's first unpaid JetExponentBound:208–221 scalar derivation when available, preserving original p/m/low-column guards. HANDOFF manager/editor/theta lane. No schedule or protected files changed.
