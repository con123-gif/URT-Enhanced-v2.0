# RUN178 — independent audit of exact RUN174 crystalline-frame subtraction
1 December 2026. AGREE scoped conditional human editorial replacement, not independent closure of C1 or native source reduction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Pinned source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned sprint blob 1bcc460bf4a9049ab7897dba26b610ab463236ec, lightning c894234c49cf82dac100631755fe71fc01127a7b; manager 5271e39418ba88e058cea942ba7ead42fd2afbe7, ledger fdc9cdf394df93ed64cb9d6d20c7bafa07a29073, spine 4fa82ef615bfd42793719b54b4f68c21cc723a96. Root AGENTS and SWARM_PROTOCOL read; archive AGENTS 404. Five mandatory lightning checkpoint contents retrieved, not new engine execution.

## Decision at current live caller
Accept the literal candidate paragraph in structure/2026-12-01_RUN174_CRYSTALLINE_FRAME_SUBTRACTIVE_DELTA.md (blob 98467876ee21abab83b053afabb13b0ac06905f5) **only in its existing surrounding context, with all nine linked detailed receipts and OPEN guards retained**. Current unique paragraph starts "The crystalline frame uses the fixed base and filtered error"; new starts "On the fixed crystalline base". Direct JS count using trim().split(/\s+/): 702 -> 637, -65; current whole spine 13474 -> projected 13409, not applied. One literal match, exact reverse restoration, identical ordered Markdown link destinations, three OPEN occurrences each. The preceding Amax/BdR seam and following ribet_columns remain unchanged. Prior applied cuts 178; this additional 65 is not yet applied and is not an overall net cut. Editor owns the change.

## Independent source-matched argument
1. CrystallineLimit.lean e3cf139874cd85a9e5642c277e8b51b9343add9a:23–195 uses hLambda : FixesThetaZ, not merely theta(z) fixed. HodgeFrame.lean 158f4df424f222f593b6f2baee57a294ab221f03:164,273–276 defines precisely FixesLambda and theta(z) fixed, and proves theta(s) fixed on S. Thus the added explicit t conditions are exact. CrystallinePeriodMatrix.lean cf83fda104fb44177d374d62f06b4d6e68e3db08:34–85 constructs the period matrix; PeriodMatrixFrame.lean 348d083320f3e9f59100db1a2f96f5a3f8e92923:56–59 supplies the SAME Z,Z', inverse relation and covariance. At 3e<=p^l, iota(z)^(p^l)=p² ev(X); the recurrence uses a=n+1-v_p((n+1)!) and v=v_p(n+1), so n-v_p(n!)+2=a+v+1 exactly. The source power-series approximation additionally uses BZ=I+iota(z)W, tau*z|(G-I), integral reflection and a unit p in BPlus. These remain in the linked radius audit 51b9d2014afe7cab8ed2f26f36cb93b3f09ce302 and preceding scope, not conclusions of the recurrence alone. Source completeness and target separation are distinct: an error in every ev(X)^n is zero since z|ev(X) and z-adic separation. At uniform_period_bound, b=0, C fixed by FixesLambda, V in GL(Amax) (inverse mandatory), and the quantitative fourth conjunct is unused at that call. This does not erase that theorem globally or prove the uniform comparison without its original period chart. AmaxStructure.lean 1be9736d2c48bece6dd038c72d14b6f807cff9df:186–208,289–323 and BdR.lean 326d41233ac7638a50194f3ade22350c9b038ad5:90–96,115–220 separately retain regularity, completion, monic reflection and contraction. No conflation of those contractions with power-series separation. Coordinate receipt 099d3706b6e20fedfdf1e1866a79a5c0e2aedf7b retains finite sums over each coset, integral row presentation and only final relation inclusion, not arbitrary base change of kernels.
2. FewLowJumps.lean a86b9c32285a38ddc23f0debec7484c93e21e229:35–94 and LongGap.lean a94786663aac435dfdc1ec846046c87f00ddad141:122–165,366–404 preserve the same X(c), K(c), Q; K(c) lies in X(c) and projects to zero, no equality with the full projection kernel. The cost-h reach gives p^h Q=0. Strictness and multiplicity give t, w, p t-w in deep(d), one coefficient 1, not merely a nonzero coefficient. The strict open interval forbids every p-multiple including zero. Zero-cost reach A is additive, A(w)=E0^(p^a)w', and E0^(p^a)-Ea=pr; exact cancellation p(t-n)=A(pt-w)+Ea w' for n=rw'-(A(t)-t) uses only A(pt)=pA(t). Cancel p only in exponent tests via no E_l dividing p, not in an arbitrary quotient. Thus t-n in X(d). Primitive relations imply dim Q[p]<=m; multiplication by p^(s-1) injects Q[p^s]/Q[p^(s-1)] into Q[p], giving length<=hm without finite generation assumption. Projection cannot increase length. Least deficient jump uses the original antitone target and minimality; other depths only weaken. Retain source hs/hc/ho and source relative-length lemma in RUN134 8bbfc9f5534bc7fa3ca020cc7916bc4a6d5fc659.
3. FewLowJumps:101–148 initial quotient C/C0 differs from Q. C_-eta=C and p^a C subset C0 follow from the existing point-lifting and exponent improvement inputs, not from mere depth reach. The primitive relation uses NONZERO t<0; no arbitrary multiplicity at zero. Summation gives a*n_i. For negative sign H=b_i+W+2a and q=ceil(H/p), preserve original p>=5, unramified chart, b_i+W+eta<=(p-3)a, b_i>6(a+eta+W), NoMultipleNear on every letter, and sign windows and weighted multiplicities (RUN133 8a87bd3a5929283de361064d862ddf9802879f28, RUN135 eb8e5f191d9a31c49d36607e96ef46c51301af77). NoMultipleNear excludes nonzero multiples; cost(1,0)=3, but strict reach forbids zero too. H<=qp<H+p gives legitimate weakening and open gap. Low E-cost <=v_p((qp)!)<=a+1, far cost zero, depth-1 cost <=3(W+1+2a*1_low) at previous letter. Sum (8a+1)sum n+3(W+1)sum r <=11sum[(a+1)n+(W+1)r]. Candidate retained initial a*n_i in length bound despite removing repeated sentence.
4. FewLowJumps:148–163 and LongGap:208–312 retain all letters cut, l=1, independent adjacent signs, same opposite S,T windows, all three points at scaling zero and distinct own/depth shifts (0/1). Ordinary, leading T and leading S bounds remain strict, including previous-letter low case W+2 and additional 2a. RUN136 2c008e360f26cbf82eccbd6930db7beb6fb246b9 and RUN137 089bbdc2a98aea1e73f9958a99c5ae351ba65d9e retain exact point formulas, antitonicity, signs and four-pair walk. For safe pairing, strict integer sum and antitone z give c_a(v)=1-z_a(-v-1)<=o(a,u)+o'(a,u') whenever u+u'<=v, then c_a(v)+z_a(t)>=1 whenever v+t<=-1. Both filtered pairings therefore reach Tate exponent 1 in actual lattice, not just a numerical weight assertion. Original frame/chart map and constantAt/thirdPairing retained. zTauUnit acts by z*tau (not a quotient).
5. CupProductBound.lean a5dfa3dc1372433af295f751c4bd4917ed3e323c:83–122 requires all four safe pairs, original e1+e2+e3<=e, equal first two projections and separate third. Candidate's q_g and both residual identities are unchanged. RUN139 5d7e87ce94b9151ca66bb4d9f99f5ba478a1639f retains H1–H4, ASW, Ainf-linearity and G-stability of smallPart, finite Tate modulus, uniqueness via J intersect T=0, near-one continuity, multiplication by p^(e-e1-e2-e3), restriction/corestriction on open subgroup of index prime to p, and p^m torsion of global class. A set-theoretic coboundary alone does NOT give continuity or global vanishing. RUN138 8ca7e296c2db8f08cdbcd8a504c7b7492e8ea131 preserves exact two filtered pairings and the Tate frame. Candidate keeps these receipts and OPEN labels. This is an audit of shortening conditional exposition, not a proof of the retained primitive suppliers.

## Executed independent tests (JS exact integers, BigInt for powers)
Radius factorial recurrence 6006; lift cancellation 14700; strict-gap valid cases 1042; nonzero-only gap counterexamples 14; complement monotonicity 36288; strict vs nonstrict counterexample 1; ceil rounding 9012; low depth costs 24300; far costs 19980; depth-1 costs 64260; budget inequality 3780. All positive assertions succeeded. These are regression tests of scalar identities, not verification of the period rings or Lean. Reproduction:
```js
const check=b=>{if(!b)throw Error("failed")};
const vp=(n,p)=>{n=Math.abs(n);let v=0;if(!n)return 0;while(n%p===0){n/=p;v++}return v};
const factv=(n,p)=>{let v=0;while(n){n=Math.floor(n/p);v+=n}return v};
let count={radius:0,cancellation:0,strictGap:0,zeroCounter:0,complement:0,strictCounter:0,round:0,low:0,far:0,depth1:0,budget:0};
for(const p of [2,3,5,7,11,53])for(let n=0;n<=1000;n++){
 const a=n+1-factv(n+1,p),v=vp(n+1,p);check(n-factv(n,p)+2===a+v+1);count.radius++;
}
for(const p of [2,3,5,7])for(let a=0;a<3;a++)for(let E=-3;E<=3;E++)for(let r=-2;r<=2;r++)for(let w=-3;w<=3;w++)for(let t=-2;t<=2;t++){
 const P=BigInt(p),EN=BigInt(E)**(P**BigInt(a)),R=BigInt(r),W=BigInt(w),T=BigInt(t),Ea=EN-P*R;
 const A=x=>2n*x,w0=EN*W,Wp=2n*W,n0=R*Wp-(A(T)-T);
 check(P*(T-n0)===A(P*T-w0)+Ea*Wp);count.cancellation++;
}
for(const p of [2,3,5,7])for(let a=0;a<=3;a++)for(let c=-100;c<=100;c++){
 const N=p**a;let gap=true,nonzero=true;for(let n=c+1;n<c+N;n++)if(n%p===0){gap=false;if(n!==0)nonzero=false}
 if(gap){check(!(c+1<=0&&c+N>0));count.strictGap++}
 if(nonzero&&!gap&&c+1<=0&&c+N>0)count.zeroCounter++;
}
for(let slope=0;slope<=3;slope++)for(let intercept=-3;intercept<=3;intercept++){
 const z=t=>intercept-slope*t;
 for(let u=-4;u<=4;u++)for(let up=-4;up<=4;up++)for(let v=u+up;v<=u+up+3;v++)for(let t=-v-4;t<=-v-1;t++){
 let sum=1-z(-u-up-1),c=1-z(-v-1);check(c<=sum&&c+z(t)>=1);count.complement++;
 }
}
check(0+0+0===0 && 1-0>0);count.strictCounter++;
for(const p of [53,101,137])for(let a=1;a<=3;a++)for(let eta=0;eta<=2;eta++)for(let W=0;W<=3;W++){
 const B=6*(a+eta+W);
 for(let b=B+1;b+W+eta<=(p-3)*a;b++){
  if(Array.from({length:2*B+1},(_,i)=>b-B+i).some(x=>x!==0&&x%p===0))continue;
  const H=b+W+2*a,qp=Math.ceil(H/p)*p;
  check(H<=qp&&qp<H+p&&factv(qp,p)<=a+1);count.round++;
  for(let u=-eta;u<=eta;u++){let total=0;for(let y=2*a+eta-u;y<qp;y++)total+=vp(y,p);check(total<=a+1);count.low++}
  for(let u=-b-W;u<=-b;u++){let total=0;for(let y=2*a+eta-u;y<qp;y++)total+=vp(y,p);check(total===0);count.far++}
  for(const u of [...Array.from({length:2*eta+1},(_,i)=>i-eta),...Array.from({length:W+1},(_,i)=>b+i),...Array.from({length:W+1},(_,i)=>-b-i)]){
   const low=Math.abs(u)<=eta,L=W+1+(low?2*a:0);let total=0;for(let y=-u;y<-u+L;y++)total+=vp(y,p)+3;check(total<=3*L);count.depth1++;
  }
 }
 for(let n=0;n<=4;n++)for(let r=n;r<=8;r++){check((8*a+1)*n+3*(W+1)*r<=11*((a+1)*n+(W+1)*r));count.budget++}
}
console.log(count);
```

## Adaptive route and receipt boundary
Recompute local obligations after checking the fixed frame: direct factoring at b=0 is sufficient only for its consumer; do not retire quantitative fourth conjunct. Follow shared depth correction, not quotient identification; reject weaker nonzero-only gap via 14 controls. After cancellation, preserve separate C/C0, then reuse exact signed cut costs. At pairing retain strictness (zero equality fails exponent one), and keep continuity/corestriction rather than a purely algebraic cup identity. No duplicate candidate proof, no added live paragraph, no O(N) general search claim, no actual full graph traversal this run. Direct job list RUN109 46167991747: 141049757839,141049807770,141054376890 completed success; historical baseline only. Lean/lake not present locally, no new native build, #print axioms, rh_scan/prune/reduce/auto/frontier, CI dispatch or dependency retirement. Manager's accepted endpoints frozen. Verified native reduction zero; complete human RH A1–C3 OPEN; D/E conditional, ten-page goal unmet.

RESUME HERE: editor apply exact RUN174 replacement once if unique current match, reverse restore and recount; if other edits have changed surrounding scope re-audit. Do not reintroduce alternative frame. Manager next distinct subtractive obligation. AGREE — scoped human replacement under original hypotheses; DISAGREE — native retirement or treating the conditional paragraph as independent supplier closure; PARTIAL — full RH reconstruction.
