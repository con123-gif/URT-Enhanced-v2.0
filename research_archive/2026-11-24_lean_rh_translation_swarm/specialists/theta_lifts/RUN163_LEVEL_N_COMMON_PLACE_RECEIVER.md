# RUN163 — level-N naming: one common place, two different local guards

30 November 2026, 22:30 GMT cycle. Source-matched consolidation for the existing A1 receiver, independent editorial audit of the local arithmetic in RUN142 and RUN162, not an independent proof of the jet supplier. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64; pinned directives 6369213f and 915f23be, five linked checkpoints consulted. Board 0b859158c37c72c7456449451bf5b2553903a97f, ledger 8c6b56f7c2fe42810dc7a5764f7e2757ad9c6ab8, current spine read. Assignment ColumnDefs:30–32, TwistedHeckeType:46–55, JetExponentBound:94–104. No repeated different or residue-degree proof.

## Replacement at existing A1 level-N passage (not append)

At the same level prime N and embedding ι, let w₀=inducedPlace(1), q:O_K→O_E/w₀ and S={bar wτ : wτ=inducedPlace(τ)}. The previously paid split-level facts give residue field F_N and ord_w(N)=1 separately at every w|N. Thus reduction x=c is equivalent to (x−c̃)/N integral. Choose c∈ℕ representing q(c₀), a=c₀−c. All Φ(τ) restrict to the same K embedding, so a vanishes at every wτ and bar a at every w∈S; at w₀, q(d bar a)=d(1−2q(c₀))≠0 since (1−2q(c₀))²=−d and N∤d. Hence |ι(d bar a)|=1, while a/N is integral at each induced place (no assertion ord(a)=1). The same a supplies the modulus translation guard and the unit scale for the standard-data jet estimate, with both raises basepoints 1. Retain the original named-function/Fourier and jet suppliers and the bound N^(fb). At gaugeLe_Bmu_at_N retain ramified φ and F^(ϱ+1)φ∈integralFormsAt(Column,diagPointN 0); transport both basepoints by omega_omega before restriction. The marked branch is separate: p∤gProd·N and p∈l give the principal-level inclusion, with ord_l(p)=1 supplied by the different, not by residue degree.

## Exact checks and scope
1. ColumnDefs:24–32 obtains IsSplitLevel for piPlaces from π barπ=N, q_eq_of_modEq_one and v_N_eq_exp_neg_one; LiftCharacters:55–64 obtains the analogous statement for S by orbit coverage, not by S=piPlaces. These sets may differ. Keep both: diagPointN uses S with scaling at its intersection with piPlaces, and the conjugate place determines the branch of restriction. NamesAtSplitLevel:25–30 requires disjointness, q=N, uniformiser N and support coverage. Its reduction_eq_iff:62–65 is precisely the ideal identity ker(red)=NO_w, not merely q=N.
2. TwistedHeckeType:48–55 uses w₀ both in q and z(x) (zero residue iff |ιx|<1). Integral d bar a has norm≤1; the nonzero residue gives norm≥1 and hence equality. The global congruence at all induced places uses phi_algebraMap, as in lines 61–64. At the conjugate half, ord_w(bar a)≥1 and a is a unit by transporting the same argument. The chosen c need not make a a uniformiser: residue equality gives only ord≥1. Neither p-adic unit nor nonzero a is to be derived from an independently chosen place. In particular q(a)=0, so swapping the conjugate scale is invalid.
3. At 56–68 retain exists_modulus_places_eq and its exact containment property hm, and the existing liftFn_eq_residueDatum identification of the indicator. Both N and bar a vanish at the specified places; hm places them in the modulus ideal. Do not replace its norm by that of (N), or silently assume a squarefree modulus beyond the source. Existing admissible-combination theorem IntegralVacuum:15–39 uses denominator absNorm((N))^rank and translates with a times coordinate integral away from q_den=1. Retain projection and standardData stability; the same |ι(d bar a)|=1 pays the factor at 69–74, using norm_star_piG_le_one and original scale 2 n(m)^2≤b. This is the RUN142 route, not a second derivation of Fourier or jets.
4. TwistedHeckeType:113–135 requires BOTH r:φ∈ramifiedColumns and hφ:F^(ϱ+1)φ∈integralFormsAt Column (diagPointN 0). Neither is a consequence of the prime-field guard. Its restriction uses GaugeLe.restrictToY_of_diag (LiftCharacters:19–30), with the exact diagonal family at weight embeddings and π-normalization. LocalStatement:286–296 applies comap at the same p=N, retaining r and the Fourier preimage. Keep original per-stage 1,1 gauge and the two transported endpoints; no claim that ordinary integrality at 1 suffices.
5. JetExponentBound:94–104 is a comparison only: membership p∈l, valuation p=exp(-1), star l≠l and maxCompactAt l≤columnLevel 0 are distinct conclusions. For A=piGBar·π, A bar A=gProd·N, so p∤gProd·N (73–75) implies A,bar A outside l; this, not q=N, supplies principal-level inclusion. Never apply the level-N residue-field conclusion to marked p.

Direct source blobs (pin above): ColumnDefs 104b875374798b99448625fe6ce062ea6bfbfe65; TwistedHeckeType ccae44b8b21d1bface80bc3c8b10370a48c8ea48; JetExponentBound bedef08c7c1707f74e9afce0c8008b88ba37dc8a; NamesAtSplitLevel f404d684189e658efb32374c500cd05900e12ba7 (25–65,120–134,383–390,414–425); LiftCharacters db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45; ChosenPlaceLevels d6b4c62956e3ca1259fd69dd8c882a6fe021e7c3; WeilDataOfE 8baa0621fbd228428a1226da1a8e98aa1251740d; IntegralVacuum c34fe7625b03009fbd5954ea00209b425ca603b1; LocalStatement 9d5bd0d698b0db2850cbd306d8d400d7e99a3547. Existing RUN142 blob 17f011a45cfdadfbdf9bda6410fcf1dc9fa132b0, RUN140 c490b6bebe053c09bfe8b2a6232b123f08c1ab6b and RUN162 69448757601e49a7cead4581a19d687652e968bf. Do not reopen those suppliers.

## Executed exact local models, not Lean replay
Integer JS test: 1082 unramified roots, 3246 mod-p² lifted-root/orientation checks, including 142 a≡0 mod p² examples (counterexamples to requiring exact first-order residue vanishing); wrong conjugate orientation rejected in all 3246; 65 excluded ramified roots; 197376 exact reduction equivalences; 12765 marked-prime exclusion cases. Reproduce:
```js
const ps=[3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97];
const mod=(a,p)=>(a%p+p)%p;
let roots=0,lifts=0,deep=0,wrong=0,ramified=0,reduction=0,markedExclusion=0;
for(const p of ps)for(let d=3;d<=199;d+=4)for(let c=0;c<p;c++){
 if(mod(c*c-c+(d+1)/4,p)!==0)continue;
 if(d%p===0){if(mod(d*(1-2*c),p)!==0)throw Error("ramified");ramified++;continue;}
 roots++;if(mod((1-2*c)**2+d,p)||!mod(d*(1-2*c),p))throw Error("unit");
 const good=[];for(let k=0;k<p;k++){const t=c+k*p;if(mod(t*t-t+(d+1)/4,p*p)===0)good.push(t);}
 if(good.length!==1)throw Error("hensel");
 const t=good[0];for(const x of [c,c+p,c+2*p]){const a=mod(t-x,p*p),b=mod(1-t-x,p*p);
 if(a%p||!mod(b*d,p))throw Error("orientation");
 if(a===0)deep++;if(!mod(a*d,p))wrong++;lifts++;
 }
}
for(const p of ps)for(let x=0;x<p*p;x++)for(const c of [0,1,p-1]){
 if((x%p===c)!==((x-c)%p===0))throw Error("reduction");reduction++;
}
for(const p of ps)for(const N of ps)for(const g0 of ps.slice(0,5))for(const g1 of ps.slice(0,5)){
 if(p===N||p===g0||p===g1)continue;if((N*g0*g1)%p===0)throw Error("marked");markedExclusion++;
}
console.log({roots,lifts,deep,wrong,ramified,reduction,markedExclusion});
```
These models are not global CM fields or gauge verification. They illustrate the orientation and local congruence distinctions; the proof above is algebraic. Adaptive route: prime-cardinality-only shortcut rejected (ramified residue field can still be F_p). Reuse the accepted uniformiser; then the common restriction to K eliminates additional choices of c at the places. Reject stronger ord(a)=1 (lift tests); after unit guard paid, propagate to the already reconstructed modulus/jet receiver instead of estimating another denominator. The remaining obligations are the original jet, standard-data projection, and both gauge hypotheses, not separate new residue proofs. This is human context-bound reuse, not measured linear general proof search. Direct historical RUN109 jobs 141049757839, 141049807770, 141054376890 all completed success. No new native compile, rh_scan/prune/reduce/auto/frontier execution, graph retirement or dispatch. Manager 22:14 board reports 10832 words, original 76149 / matched 76144 code lines, verified subtraction zero; A1–C3 OPEN.

HANDOFF editor/manager: replace the existing level-N paragraph's overlapping local arithmetic, preserving source references and exact gauge guards; no added helper or independent claim of full closure. RESUME HERE: follow manager's next assignment; if unchanged, check the specific restriction-to-Y receiver LiftCharacters:19–30 and TwistedHeckeType:117–123 for cancellation of branchExp against the diagonal determinant at the same weight embedding; do not repeat modulus, different, or residue-degree work.
