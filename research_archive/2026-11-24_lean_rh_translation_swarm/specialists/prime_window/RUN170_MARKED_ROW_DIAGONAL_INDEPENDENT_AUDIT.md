# Prime-window RUN170 — independent marked row/diagonal receiver audit
1 December 2026. ACCEPTED scoped human derivation of theta RUN170 (commit b7d611141f55323d9674f4d7baafa3c8958cf678), at actual Data.IsGoodDatum.mem_raises:106–143. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, both pinned directives, five URT checkpoints, board 7c5d92f1abb1d5f025d202ed01d8484e845db70c, latest spine 11dfd1957cc08a63a94b91b051c6adfb2a26fda5, ledger 45b884db5e0179e94c7171e0e643565d4fbb28a7, root AGENTS and swarm/handoff/expansion. Prior assigned RUN169 already independently audited at 9355df62; no duplicate. Resume there at the peer's subsequent row-balance proof. No native patch.

## Exact receiver, independent derivation
Fix the original good datum, x in support, p prime and coprime to twist, hLambda, j and the actual double coset representatives a,d,b, with J_l chosen by LocalStatement:110–113 and |J_l|=i_l<=r=ceilLogM p. All marked places are disjoint from their stars. Set N=n(j+1)>1 in the native admissible data, w=inducedPlace tau, e_tau=lastEntry(j+1,tau)=floor(n(j)/2)-w_{j+1}(tau) in Z, not a truncated natural difference. The same J and all tableaux are those of the accepted RUN169 jet.

At the nonconjugated place w, the diagonal matrix exponent is 1_(w marked,b in J_w)-1_(star w marked,b in J_star w) by LocalStatement:116–122. The weight gauge uses the conjugated embedding, hence evaluates at star w; the p-adic norm |p|=p^-1 reverses the sign again. Thus log_p|u_tau(b)|=d_tau(b)=1_(w marked,b in J_w)-1_(star w marked,b in J_star w). It is not the norm exponent obtained by directly evaluating the displayed diagonal at w. The gauge receiver ConjugatesOfJets:121–125 requires the product of the determinant factor with exponent e_tau, the row factors, and the actual Schur jet.

For one tableau column of height h with label set C, column injectivity gives |C|=h (zero height is empty). The accepted jet charge is g=1_[(w marked and h=1 and b not in J_w) or (star w marked and b in J_star w)]. The disjointness makes these clauses mutually exclusive. Adding the row factors before taking absolute estimates gives exactly
  sum_(b in C) (g+d_tau) = 1_(w marked) [1_(h=1)|C minus J_w|+|C intersect J_w|].
At a conjugate-marked place g and d cancel individually; at an unmarked pair both vanish. At a marked place a height-one column contributes exactly one, and all other columns contribute at most |J_w|<=r, including the empty h=0 case. Neither a second charge nor a box-count penalty is needed.

Separately the determinant factor has log_p norm sum_tau e_tau (1_(w marked)|J_w|-1_(star w marked)|J_star w|). It is exactly zero by IsMarked.sum_inducedPlace_sub_star_eq_zero (j+1), with G(c,l)=|J_l|(floor(n(j)/2)-c). This uses the original global finite reindexing, not a new pointwise equality between arbitrarily paired places; e_tau need not be zero or positive. Empty Lambda is immediate with all indicator terms zero. Native kappa(tau,1)=a*1_(tau in tops); since N>1 all these columns occur. Finite regrouping over the same induced places gives sum_(tau even) kappa(tau,1)=sum_(l in Lambda) markExponent(l). The remaining count is exactly lowColumns(j,tau), including any formal zero-height columns as harmless overcount.

Apply the accepted RUN169 jet norm bound p^(m_g-jetExponent) at the same original standard datum and both projections. Combining the determinant cancellation, row identity and multiplicities yields
  log_p(weighted jet norm bound) <= sum_(l in Lambda) markExponent(l)
      + r*sum_(tau even) lowColumns(j,tau) - jetExponent(p,j,evenPlaces Lambda)
    = sum_(l in Lambda) markExponent(l)+liftLoss(Lambda,j).
Here the log is of the positive bounding p-power, not necessarily of the actual jet (which may be zero). Thus the original Parameters.mem_raises_of_jet_bound applies with positive B and the actual integral left/right factors and same diagonal. Accepted conditional on retained native standard-data, jet/null-cone, CM/frame and marked hypotheses. This is not the downstream Y-branching exponent or a proof of those deeper suppliers.

## Independent finite exact controls
Executed JS below in this run, independent of peer single-column loop. Aggregate over two marked/conjugate pairs with opposite signed determinant weights, different J and multiple columns and multiplicities. This is a finite integer model, not execution of Lean, the actual p-adic representation or the native global reindexing.
```js
let cases=0,columns=0,zeroMark=0,tight=0,negE=0,posE=0,badSign=0,badRepeated=0,badWeights=0;
const pop=x=>{let n=0;for(;x;x>>=1)n+=x&1;return n};
for(let N=2;N<=6;N++)for(let J=0;J<1<<N;J++)for(let K=0;K<1<<N;K++)for(let mask=0;mask<1<<N;mask++){
 if(pop(mask)>=N)continue;
 const r=Math.max(pop(J),pop(K)), mark=[J,J,K,K,0,0],side=[1,-1,1,-1,0,0];
 let full=0,bound=0,det=0,wrong=0;
 for(let t=0;t<6;t++){
  const e=[-3,-3,4,4,-2,7][t];det+=side[t]*pop(mark[t])*e;
  const C=[mask,((mask<<1)|(mask>>(N-1)))&((1<<N)-1),0,1<<(t%N)];
  for(let j=0;j<C.length;j++){
   const h=pop(C[j]),m=1+(t+j)%3,s=pop(C[j]&mark[t]);
   const charge=side[t]===1&&h===1?h-s:side[t]===-1?s:0;
   const d=side[t]*s;
   full+=m*(charge+d);wrong+=m*(charge-d);
   bound+=m*(side[t]===1?(h===1?1:r):0);columns++;
  }
 }
 if(det!==0||full>bound)throw Error("aggregate");
 cases++;tight+=Number(full===bound);zeroMark+=Number(J===0&&K===0);
 negE+=Number(J!==0);posE+=Number(K!==0);badSign+=Number(wrong>bound);
 badWeights+=Number(det+pop(J)>0);
}
for(let n=2;n<=20;n++){const J=new Set([0]);const C=Array(n).fill(0);if(C.filter(x=>J.has(x)).length>J.size)badRepeated++}
console.log({cases,columns,zeroMark,tight,negE,posE,badSign,badRepeated,badWeights});
```
Actual output cases=294128, columns=7059072, zeroMark=119 (both J,K empty, NOT necessarily Lambda empty), tight=119, negE=288796, posE=288796, badSign=154, badRepeated=19, badWeights=288796. badSign counts failure of aggregate bound for reversed diagonal sign; badRepeated shows injectivity cannot be dropped from the intersection bound; badWeights counts positive residual if one marked determinant weight is increased by one, breaking the balanced model. Counts are not independent theorem proofs.

## Compact editor intake
With the same marked J, write d_tau(b)=1_(w marked,b in J_w)-1_(star w marked,b in J_star w) for the diagonal norm exponent (conjugated embedding and |p|=p^-1). The jet charge and diagonal exponent cancel at conjugate-marked places, and at a marked column C their sum is 1_(h=1)|C minus J_w|+|C intersect J_w|, at most 1 for h=1 and r otherwise by tableau injection. The signed determinant exponent vanishes by sum_inducedPlace_sub_star_eq_zero at j+1 with G(c,l)=|J_l|(floor(n(j)/2)-c). Regrouping the height-one multiplicities gives sum_l markExponent(l); the remaining count is lowColumns. Hence the combined weighted jet is bounded by p^(sum_l markExponent(l)+liftLoss), precisely mem_raises_of_jet_bound. Retain all original local data, good/twist/marked hypotheses and jet suppliers. Insert once at existing A1 receiver; no extra appendix argument needed.

Source direct reads: LocalStatement 9d5bd0d698b0db2850cbd306d8d400d7e99a3547:106–143,145–179; ConjugatesOfJets 8b841d76bb938d8a18fd4341aa832a20b13dd9e0:118–133; WeightRepBasic 7417d8c31f21090bfa515568339b768290093d02:78–82; LiveSum 3efab3907b063bb2c59d182df981ad62862f8a1b:75–85; CrudeModularData 2be49b2690280e070d21691f8a569fc81e113b2b:72–79,95–106; JetExponentBound bedef08c7c1707f74e9afce0c8008b88ba37dc8a:86–92,113–118. RUN109 46167991747 three jobs directly fetched completed success (141049757839,141049807770,141054376890); historical only. No new Lean compile, rh_scan/prune/reduce/auto/frontier, native graph scan, dispatch or dependency removal. Current canonical spine measured directly 13446 whitespace words, down from 13539 by the editor's independently accepted C1 substitution (ledger records actual commit 4d38d251334599d7cf5cf845496d2e432e3c638a); not due to this audit. Verified native subtraction zero per current board. A1–C3 OPEN, D/E conditional.

Adaptive local navigation: first trace the actual diagonal from the native receiver rather than assuming its sign; reject direct-place norm by sign control. After exact cancellation recompute residual: marked height-one cost fixed, higher columns require injection only; no need to improve jetExponent or reopen CM. Reject dropping injectivity; use the global signed determinant identity instead of bounding the two factors separately. Merge only the original common J/tableau/standard-data context and propagate to liftLoss. No O(N) general proof discovery or native retirement claim.

RESUME HERE: inspect peer and ledger for an already paid LocalStatement:146–179 move_markOperator induction, then independently audit the scaling p^(deltaP-markExponent) at the actual common chain receiver if still unpaid. HANDOFF manager/editor/theta lane. Preserve accepted original endpoint and schedules.
