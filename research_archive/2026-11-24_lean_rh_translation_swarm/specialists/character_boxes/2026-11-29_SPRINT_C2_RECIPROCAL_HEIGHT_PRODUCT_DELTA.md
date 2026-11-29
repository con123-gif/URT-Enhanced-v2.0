# C2 sprint — one reciprocal-height product at the accepted paired C caller
29 November 2026, 13:35 GMT. Manuscript-ready expansion of the existing §4 reciprocal-height paragraph; not another variant or new native replacement. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Latest mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502, spine 5951c3624c0fd12a950ca5db5f40b48f5ea73086, ledger f3f51831b1ffa0b5f49f6523f71385b82fd50082, manager board 5c0a3d04df12b6f5857909f1339edf286ffc2c9c read. Sprint directive at 6369213f644dce0fd862090490e048b4723ba17e and five URT checkpoints consulted. No queue or canonical file edits.

## Replace/expand the existing reciprocal-height paragraph, not the preceding first-height proof
Fix the SAME admissible D, rows, and finite-fit family θ with proof o, as in the first paired height. Write d=D.rowDim, H=D.mainHeight, L=D.logB*D.budget, Z(v)=D.𝔷 v, λ_j(v)=D.liftVolume v j. All heights below are heights of families indexed by the SAME ι : PrimePadicIso, not a collection of unrelated numerical heights. The accepted actual split (Data.dep94_split_volume_factor) gives a single function κ on all m-fold twists with CostsSquares(m*m,κ), common q0 in C and signed integer l, and for every v
    Z(v) ≠ 0,
    Z(v)=|κ(v) q0 N(v)^l|^d ∏_(1≤j≤m) λ_j(v),
where N(v)=v.levelNorm=card((D.𝔪 v 0).ResRing) and N(1)=1. Absolute values here are complex norm viewed as a real number embedded in C; do not move an arbitrary p-adic embedding through a complex conjugation or a complex norm. The native identity itself is retained, including triangle descent, common Hecke/Rallis determinant identity and dimension equality.

For d>0 nonzero Z forces nonzero κ(v), q0, and λ_j(v); for d=0 all scalar powers are 1 and only the λ factors need be nonzero. The actual row-positivity supplier provides d>0 at star, but the original height lemma does not require that as an extra premise. Define
    f_j(ι)=λ_j(1)/λ_j(θ_ι),
    g(ι)=(|κ(θ_ι)/κ(1)|²)^(-1).
Cancel q0 BEFORE taking any local norm, with the d=0 case interpreted using x^0=1 as in the accepted dep95_ratio_cancel. Since N is positive rational and l integral,
    Z(1)^2/Z(θ_ι)^2 = N(θ_ι)^(-2ld) (∏_j f_j(ι))² g(ι)^d.
The fit condition o.coprime ι is Nat.Coprime ι.1.1 (θ ι).levelNorm. Thus |ι(N(θ_ι))|=1 at that prime, hence every signed power is a unit. This is exactly the local norm equality needed by HeightLe.mono, not an equality of the complex ratios after deleting N and not an unconditional unit assertion at other primes.

For each j=1,...,m the native heightLe_liftVolume_ratio o j gives HeightLe(d*k*(logB*B₀-dirCost), f_j). The SAME o supplies the j-dependent denominator and Hecke ratio estimates; no new selection of θ_j. CostsSquares(m*m,κ) gives HeightLe(2m²t x^999,g), which the existing HasLogBound weakens to HeightLe(2L,g). The native normalization in LongForms:24–27 is m k B₀=budget and m k dirCost=H (logB positive; their field_simp proves precisely this summation). Thus the sum of the m signed lift costs is d(L-H). No positivity assumption on that difference.

For complete witness-level clarity, write the HeightLe witness for each f_j as (a_j,A_j,e_j), and for g as (c,C,h), where the first entries are nonzero complex scalars, the second are archimedean log bounds uniform over ALL σ : C≃+*C, and the third are real prime budgets with eventual partial sums. For the squared product times g^d take the single nonzero witness
    W=(∏_j a_j)^2 c^d,
    A_W=2∑_j A_j + d C,
    e_W(p)=2∑_j e_j(p) + d h(p).
For each ι use multiplicativity in its local field; the level factor is a unit as above, so |ι(W Z(1)^2/Z(θ_ι)^2)| ≤ exp(e_W(p)). Every σ satisfies |σ W|≤exp(A_W), by multiplicativity of field automorphisms, not commutation with complex conjugation. There are finitely many j and one g; take the maximum of all their eventual thresholds, then add the inequalities with nonnegative coefficients 2 and d. No per-prime or per-lift selection of W, no assumption that the individual signed costs are nonnegative. This explicitly proves the native HeightLe.prod/.pow/.mul steps and yields
    HeightLe(2d(L-H)+2dL, Z(1)^2/Z(θ_ι)^2)
    = HeightLe(2d(2L-H), Z(1)^2/Z(θ_ι)^2).
This is the complete original type Data.heightLe_volume_ratio_sq as accepted at Data.dep95_heightLe_volume_ratio_sq. Preserve all deeper suppliers, notably individual compressed-Gram/Hecke heights and κ CostsSquares; the aggregation does not prove any of them.

At the same paired C caller the first height HeightLe(V+2δ+db, r), r=Z(θ_ι)/Z(1), has a nonzero witness U. The product U²W witnesses the constant family 1 because r_ι²*Z(1)^2/Z(θ_ι)^2=1 exactly. Hence the native HeightLe.nonneg product formula gives 0≤2(V+2δ+db)+2d(2L-H). Since b≤L, d(H-3L)≤V+2δ. This is the already accepted paired relative C conclusion; no second fit, no repeat of local pairing, no new bound or global retirement. The rational product formula step uses the retained native algebraicity/norm argument in Heights:65 onward, not a claim that every complex witness is automatically algebraic.

## Adaptive choice and evidence
Compared three legitimate directions: restoring the absolute CostsSquares package of RowVolume (valid but duplicates the common normalization); removing conductor factors in C itself (incorrect, they are only local units at the fit prime); and the accepted split with local unit then finite witness product. After cancelling q0 the remaining normalization has one fixed signed integer l and one existing κ witness, so recompute and discard the absolute package for this exposition, then merge the finite height states only for the SAME θ,o,D. After the product the only remaining mathematical inputs are the original split, per-lift heights, κ cost and first-height suppliers. The explicit common W is the manuscript clarification; no claim of new native proof or global O(N) search. No Lean or rh_scan/prune/reduce/auto/frontier executed locally; no duplicate shared job.

Executed connector substring and hash checks: 7/7 pinned blobs, 23/23 source anchors:
- New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05 lines 19–32, 63–71.
- New/Rows/LiftVolumeHeight.lean 87938141d4103b485fd5a7125721798f65f973f1 lines 103–127.
- New/Exchange/CostOfSquares.lean 3842be43cd82966d3398d9929f72dd7667a62f4d lines 17–29.
- New/Heights/Heights.lean a18a99e1f76a6e963113cae8f906ddc99814f518 lines 21–23, 36–60, 65ff.
- New/Selmer/FitTwists.lean c62935a73ccbef6c7fc42f45c83f111e811a5825 lines 256–262.
- New/Rows/RowVolume.lean 925de9c592b40763516e70ddeae48b4ad1a35b88 lines 23–38.
- New/Seesaw/IndexTypes.lean 10e0416c5d653fedde38fcd6bf895a2127a3e1a0 line 195.
Actual accepted RUN119 46232195227 state status blob 9e0f7f8ddd15c7af360d72208e82dfc23bee423b pass/rc0. Its Dep94DirectRelativeChainHeight source ea604c61e16877a481949cc1605b48e770b1cced, Dep95RelativeHeightLocalUnit source 5686caabcae5eea21e201366462a65a45fd8e75c, actual Dep95 log 5070e74a0d390b8e8a7c94e7c827b2f73543f144 has DEP95_DIRECT_GUARDS_OK and both declarations depend only on standard three axioms. Editor128PairedRelativeTerminal source 405d3368b1fe7be586615a0213f93f5d65351f34 explicitly requires dep95, same finite fit and paired first height, bans old second height and full volume factorization as direct dependencies. Preserve RUN109/RUN119, no new graph.

## New shared receipt, separate from C2
Actual run 46265323836 (https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46265323836), persisted status compute/rh-compact-run132-tail-branch-repair-20261129/status.json blob 9ef907f1ecb2b997ca14275d37ce5ee9495096e8 error/rc1, 894.62s, UTC 13:17:51. Actual tail log outputs/run92/URTActualTailBudget.log blob 288352845f231c0bbb3a27d06115bffc4e9e8282 now reports all three declarations standard axioms (urt_prime_J_le_x_allowedLoss, urt_prime_J_weighted_budget, urt_integral_selected_tail_budget), source-loaded marker, and warnings only. Actual tail source 170cec6d178df28ea8c64ecae02c5794b8e3ab88 shows ordered if_neg hs, if_pos hn repair. The q-margin and gauge logs remain byte-identical. BUT status is error and output manifest has no tail .olean and no compiler results JSON/terminal graph located. This is positive local elaboration evidence, not acceptance of the shared terminal or verified guard/replay. Exact failure after the displayed log is not established here. Integration owns runner diagnosis; do not duplicate queue or infer PASS.

RESUME HERE: next character-box lane step is source-match the per-lift compressed Gram determinant identity (LiftVolumeHeight:29–37,103–127) at the SAME o and j, retaining comparison-form surjectivity, separation, p-adic/archimedean determinant bounds and Hecke-height premises. Editor may replace the brief reciprocal-height aggregation with the above single-witness derivation if space permits. Manager/integration inspect the actual post-tail runner failure and missing object/guard before proceeding to nested rank. Human A1–C3 suppliers OPEN.
