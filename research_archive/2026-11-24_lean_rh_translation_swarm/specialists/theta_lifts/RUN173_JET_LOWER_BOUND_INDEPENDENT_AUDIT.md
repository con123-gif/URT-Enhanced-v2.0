# Theta RUN173 — independent audit of RUN63 §§1–3 at the actual lower jet receiver
1 December 2026. HUMAN scope audit ACCEPTS the existing lower numerical supplier at New/Columns/JetExponentBound.lean:154–204, with all original admissible-data hypotheses. No new native theorem, no new proof variant, no dependency retirement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine fde2f4bbce5329014b5f52d376492f6da5fffafa, ledger d2496c70afee545c59361fd82e6323a8b39214b2, 08:12 manager board 4fa3d63996292eb20243e28d92151590367b597d. Both pinned mission revisions, five checkpoints, root AGENTS and swarm/handoff/expansion consulted. Audit existing RUN63 b4dba667bafbbdf8bb997c403d4be105541fe2e9; do not repeat accepted §4 (RUN172 e51d31f3d940475e00673ee2c8716c5421cf887b).

## Exact source scope and derivation
Fix the original D, prime p with p<x₁ and χ_K(p)≠1, j<m, ANY ev (no markedness in this lemma). Put n=n(j+1), u=a/(pm), E=x^60, Sσ=a·1_top(σ), wσ=nominalWeight σ, rσ=lowColumns j σ, Bσ=lowBoxes j σ. Use r for lowColumns only in this note, not ceilLogM. The source n=k+(j+1)(t+1)>k>1. At height k the natural subtraction is nontruncated because w_1≥wσ+h₂ and h₂≥floor((k+t+1)/2): r_rank≥1, k≤r_rank, t=5r_rank and h₂=r_rank^8, with actual rank≫2. Thus k wσ≤Bσ. The κ definition bounds the other non-height-one counts by h=2h₂ and the height-k count by w_1≤wσ+x^42 (the index 1≤2m); therefore rσ≤wσ+x^42+nh, Bσ≤kwσ+kx^42+n²h. The native bounds n≤n_m≤x^6, k≤x^6, h≤x^41 imply the two errors ≤E (x enormously large). Height zero contributes zero; height one is excluded only from these low counts.

Write X=log x,Y=log x₁,L=log b, l=log L. Admissibility gives l≥10^12 c≥64·10^12, X≥100l, Y≥10^6 X, L≥10^6 Y, c≤X/10^14. Magnitudes: n_m≤exp(5.5X+12), h≤exp(40X+27), f≤exp(11X+l/5+c)≤x^12, a∈[exp(L+X),exp(L+X+1)], m≤2√x≤x/2. Thus log u≥L+X−Y−X/2−log2≥100X, E≤u/2, n³≤u. Because wσ≤a/x and E≤a/(2m), rσ≤a/m and rσ/p^e≤u for e≥1. In the ramified case p=d, d≤c, dm≤x/2 and kdm≤x₁/2 by the same scales: rσ≤u at ALL places, Bσ≤u at NONTHICK places (wσ=a/x₁ there). Do not apply the latter to thick places. These are exact magnitude deductions, not additional assumptions.

Let q=p^e, σ'=placeOfInt(-p^e)σ, tσ=Sσ·1_(σ∉ev), C=min(tσ/q,rσ'+tσ')+rσ/q+min(Bσ/q,Bσ'). For a positive live e, the unweighted ask A=1_top(σ)(a/q−wσ')_+ + k(wσ/q−wσ')_+ and rebate T_e=1_(e=1,σ∈tops∩ev)a/x₁. The original collision indicator I is 1 iff both endpoints are unmarked tops (positive live e only).
**Finite live inequality:** C+A+T_e≤(Sσ+Bσ+Ia)/q+4u. In the box minimum, split wσ/q≤wσ' versus >; in the latter use Bσ'≤kwσ'+E and Bσ≥kwσ, so the target weight cancels, leaving Bσ/q+E. Height one: non-top gives zero; marked top has no coupling and ask+rebate≤a/q because e=1 implies wσ'≥a/x₁ and p<x₁; at e>1 rebate is zero. Unmarked top with tσ'=0 has min(a/q,rσ')+ask≤a/q+E by the same positive-part cancellation using rσ'≤wσ'+E. Both unmarked tops pay Ia/q. Add rσ/q≤u; 2E+u≤2u≤4u. No symmetry or topology assumption on arbitrary ev.

**Finite cutoff versus tail:** put N=boxes κ n=#tops·a+Σ Bσ>0 (identity is top; a>0), J=floor(log_p N). The receiver includes C only for e≤J and live-or-ramified. For e>J (positive live), use A+T_e≤(Sσ+Bσ)/q, without any constant error; this remains valid if J=0 and the e=1 rebate is in the tail. For positive nonlive e, all three terms are zero. The source subtracts 4u on *every* e≤J (including nonlive); using this uniform allowance is legitimate but extending it to the infinite tail would diverge. No need to truncate the geometric baseline or the ask.

**Exceptional e=0:** only ramified p=d includes C. The partner is placeOfInt(-1)σ, NOT σ (Lean parses -p^0=-(p^0)). By Different:199–202,211–220 the class of -1 is -1≠1 mod N₀; tops class 1, thick class -1. The two endpoint classes therefore cannot both be tops or both be thick. If tσ>0, tσ'=0 so its min is ≤rσ'≤u; otherwise min=0. rσ≤u; at least one endpoint is nonthick, so the box min≤u. Hence C≤3u≤4u. A, T_e, I and positive-live base all vanish at zero. For inert p, e=0 is excluded by the finite filter. This also follows from ne_d_of_placeClass_eq at exponent zero; no assumption of a fixed point or full mark.

**Summation:** weight the WHOLE unweighted inequality by ω=(1−χ)/2∈{1/2,1}. Let C_fin=sum over actual finite filter, T=#(tops∩ev)a/x₁, coll=collisionSum. The positive-live geometric identity (LiveSum:94–102) is ωΣ_live q^-1=1/(p−1)−nonsplitWeight. Asks are summable by positive-part comparison (DepthPairs:22–25), collision by geometric domination. Then
ω C_fin+gain/m+ωT ≤ (1/(p−1)−nonsplitWeight)N + ω coll +4ω f u(J+1).
The sign in the definition is jetExponent=base−ω C_fin−f n³(J+1), not +ω C_fin. Consequently jetExponent≥gain/m−coll+ωT−f(4u+n³)(J+1), using nonnegative coll and ω≤1 only AFTER preserving the exact rebate. From N≤f(a+k a/x+E)≤3fka, log N≤L+19X+1+log3≤2L, so J≤2L/log2 and 5(J+1)≤L² (L astronomically large). This yields precisely
    jetExponent ≥ gain/m − coll + ωT − f L² a/(pm).
No new p-adic coefficient norm premise: this numerical bound plugs into the existing unchanged Schur/Hecke/jet receiver, not a replacement for its analytic norm estimate.

## Manuscript-ready receiver handoff (reuse, not another overlay)
RUN172 upper bound is already audited/applied. With the SAME marked Λ, p, j, ev=evenPlaces Λ in LocalStatement:254–260, full marks imply served/inert (identity top forces nonempty) and coll=0. Put U=f L² a/p≤loss by le_loss. Then the accepted upper and audited lower give
    (|Λ|δ + ceilLogM(p)Σ_ev lowColumns) − jetExponent
       ≤ (loss+U−gain)/m ≤ (2loss−gain)/m.
The shared T cancels exactly before the ordered m-stage sum. The unmarked branch ev=∅ instead has T=0 and retains coll, as at LocalStatement:262–278. This pays the lower scalar supplier in the existing conditional chain argument only; retain all good datum, coprime twist, integral column, standard-data, same local embedding, collision/Schur and Hecke transfer, ordered product, full-mark and index hypotheses. No new main proof or manuscript edit; prime-window owns literal in-place pricing.

## Executed exact finite controls (JS; synthetic counts, not admissible D)
The positive-live toy model runs all positive e (a stronger local scalar check); actual live filtering is handled symbolically above. Each inequality is multiplied by q, with integer W and no floating-point error. The zero model uses a cyclic group with nontrivial order-two class; wrongPartner and wrongTail are negative controls, not counterexamples to the upstream theorem.
```js
let finite=0,tail=0,zero=0,wrongPartner=0,wrongTail=0,rebateTail=0;
const max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
for(let p of [2n,3n,5n,7n])for(let e=1;e<=4;e++){
 const q=p**BigInt(e), a=840n, x1=12n,W=a/x1,k=3n,E=10n,u=100n;
 for(let w of [W,2n*W])for(let wp of [W,2n*W])
 for(let r of [w,w+E])for(let rp of [wp,wp+E])
 for(let b of [k*w,k*w+E])for(let bp of [k*wp,k*wp+E])
 for(let s of [0n,a])for(let sp of [0n,a])
 for(let mark of [false,true])for(let markp of [false,true]){
  const t=mark?0n:s,tp=markp?0n:sp;
  if(r>p*u)continue;
  const collision=t===a&&tp===a?a:0n, rebate=e===1&&s===a&&mark?W:0n;
  const ask=(s===a?max(a-q*wp,0n):0n)+k*max(w-q*wp,0n);
  const coupling=min(t,q*(rp+tp))+r+min(b,q*bp);
  if(coupling+ask+q*rebate>s+b+collision+4n*q*u)throw Error("finite");
  if(ask+q*rebate>s+b)throw Error("tail");
  finite++;tail++;if(rebate)rebateTail++;
  if(coupling+ask+q*rebate>s+b+collision)wrongTail++;
 }
}
for(let n=4;n<=28;n+=2)for(let s=0;s<n;s++){
 let partner=(s+n/2)%n;const isTop=(i)=>i===0,isThick=(i)=>i===n/2;
 let a=1000n,u=100n, r=90n,b=isThick(s)?700n:80n,bp=isThick(partner)?700n:80n;
 for(let mark of [false,true])for(let markp of [false,true]){
 let t=isTop(s)&&!mark?a:0n,tp=isTop(partner)&&!markp?a:0n;
 if(min(t,r+tp)+r+min(b,bp)>3n*u)throw Error("zero");
 zero++;
 let badt=isTop(s)&&!mark?a:0n;
 if(min(badt,r+badt)+r+b>4n*u)wrongPartner++;
 }
}
console.log({finite,tail,rebateTail,zero,wrongPartner,wrongTail});
```
Actual executed output: finite=16384, tail=16384, rebateTail=1024, zero=832, wrongPartner=78, wrongTail=11814. The tail test is the same model with C absent; don't add the counts as independent sampled datasets. No native Lean execution here.

## Sources / adaptive routing / disposition
Pinned blobs: JetExponentBound bedef08c7c1707f74e9afce0c8008b88ba37dc8a (154–204, 208–221); LiveSum 3efab3907b063bb2c59d182df981ad62862f8a1b (17–28,59–81,94–102); CrudeModularData 2be49b2690280e070d21691f8a569fc81e113b2b (100–106); Weights 8749d68da003347685ca36817b32cafda51a3a6a (14–37); Magnitudes 306fe7e22378322422d11b1f8415fcdac75ffd6e (23,34,131–177,195–199); AdmissibleData 04208a5044bb7cf6464ef142a14d939148bed834 (15–30,82–116,126–134); Different 44f64349db3642e89b752cc92979999edac5c185 (133–139,199–220); DepthPairs d53a0d9e22baa06916be8cc331c4394340483e3e (18–25); LocalStatement 9d5bd0d698b0db2850cbd306d8d400d7e99a3547 (254–278). RUN171 prior receiver 06cb3583a171242f332e700451fc5c560a2a1875. Reused its exact caller and RUN172 §4 rather than deriving again. Adaptive: reject identity partner at e=0, follow class(-1) and nonthick guard; reject extending finite error to tail, split finite coupling from all positive live asks; merge via exact geometric identity; recompute remaining scalar obligations (both now human-audited); use existing full-mark cancel rather than new gauge or graph. Not a complexity claim, no native scan/prune/reduce/auto/frontier execution or global retirement. No duplicate CI or registry change. Direct historical RUN109 status b79fa2f7645c9a43ba4568bea712d13dbb1a847c at 8cf590a71ded71a5ebd00fbdea29d6fa45c39427: rc0 928.49s, run 46167991747; three jobs 141049757839,141049807770,141054376890 completed success. Historical only. Manager's 08:12 spine 13501 words, 151 words cumulative scoped cuts (not net project reduction); zero verified native line subtraction; A1–C3 OPEN, D/E conditional; ten-page target unmet.

RESUME HERE: hand off this audited lower scalar receiver to prime-window and editor for their exact existing marked-chain literal replacement; next theta step only at a manager-confirmed live unpaid receiver, not another proof of RUN63. HANDOFF TO manager, editor, integration, prime-window. Preserve all original graphs, source and accepted native receipts.
