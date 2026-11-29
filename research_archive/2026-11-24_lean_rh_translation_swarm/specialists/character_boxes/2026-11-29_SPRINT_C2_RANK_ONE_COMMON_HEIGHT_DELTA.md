# C2 sprint — rank-one common height witness at the actual Hecke caller
29 November 2026, 16:36 GMT cycle. Manager board 455578652bc292b8ed757f2fcc06e302ca2f85a2 (16:07 GMT), mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502, spine cc2c47ba6f3eaf6f28ffbf9051330ce7e6a56a19, ledger 93d8893caf2db0060b130be46702f34240c511c7 and five mandatory URT checkpoints fetched. Historical directives 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52 checked at those refs. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; credit Alpöge, Sernau, Anthropic collaborators and Claude. Conditional human reconstruction, not new Lean acceptance. Follows 2026-11-29_SPRINT_C2_HECKE_PRODUCT_HEIGHT_DELTA.md at its rank-one supplier, as assigned by manager.

## Manuscript insertion (one rank-one supplier, not another product proof)
Fix the same D, fit o:IsFitFamily θ, j:LiftIndex, p:IsRankOne j. In HeckeValueHeight:154–216, let G be the finite group of tame characters at the chosen places, q₂ the fixed rank-4 flat pair, q₁(χ),q₃(χ) the flat pairs supplied by exists_isFlat with the source indices. Write A_r(χ) for their untwisted intAlgPart (A₂ independent of χ), t≠0 for the common depth_indicator_jet witness. Choose V once by
    V^|G| = ∏χ A₃(χ) A₁(χ) t A₂.
All these factors are nonzero by the retained native intAlgPart nonvanishing and t≠0. N=card StdClasses(Unit,D.chosenLevel)>0 is also common, not the conductor of the varying twist. The same V works for every local embedding and every complex automorphism.

For any field embedding i into a normed field and any ψ∈G, the maps χ↦χ and χ↦ψχ⁻¹ are bijections. Put a=A₃, b=A₁·t·A₂. Multiplicativity gives exactly
    ∏χ |i(a(ψχ⁻¹)b(χ))|=|i(V)|^|G|.
The maximum of the nonnegative factors is at least their geometric mean, so some χ yields |i(a(ψχ⁻¹)b(χ))|≥|i(V)|. This proves exists_factorisation_le with ordered factors φχ=ψ, even for a noncommutative finite group; no arbitrary independent characters and no extra |G| cost. For the archimedean bound no choice of character is needed: each factor in the original product is bounded by the common flat-pair and t estimates (three flat factors each ≤exp(x^34), |σt|≤exp(fmb/k)). Taking the |G|-th root gives |σV|≤exp(3x^34+fmb/k)≤exp(B₀) using the retained native magnitude comparison (the source uses the maximum lemma at ψ=1 instead). This simpler proof only uses the same V, and works for σ and σ∘star.

At a local prime/embedding i let v=(θ_i).powTwist j, U=Pair.trivialLift(H,v), r=q₂.ratio(v), F_l=forcedPart(l). The source K at lines 168–170 is the exact retained local supplier:
    ∃Ξ test form at l: |i(V)| l^(−F_l) ≤ |i(N² ⟨Ξ,U⟩/r)|.
Its proof uses the retained depth indicator coefficient at the actual modulus, twisted class-sum lower bound, the preceding factorization with its actual ψ, and exists_test_form_inner_kernelForm for the resulting flat pair characters. Specifically 197–205 chooses α,x₀, then z,ψ, then ψ₃,ψ₁ with ψ₃ψ₁=ψ, and constructs the test form with b/ψ.1.1 (not b). Lines 207–216 identify the chosen class sum with N using trivial stabilizers and use the exact coefficient and kernel identity including t. Do not replace this with a bound on separate untwisted L-values; proof of these primitive coefficient/test-form suppliers remains OPEN in the human draft.

Apply K twice: at i and at i∘star (same prime, same v, same V; the source K is instantiated with changed PadicPlace at fixed i, not with a new θ evaluated at the conjugate index). Obtain Ξ,Ξ' and write A=⟨Ξ,U⟩, B=⟨Ξ',U⟩. Since r is real nonzero, multiply the two bounds:
    |i(V star V)| l^(−2F_l) ≤ |i(N⁴ A star B / r²)|.
The rank_one_bound at the same fit gives |i(N⟨Ξ,P_U Ξ'⟩)|≤exp(γ_l) where P_U projects onto ℂ U, and ∑γ_l≤B₀ over every finite prime set. Scalar normalization of U does not change the line (the scalar and U are nonzero). Under the convention conjugate-linear in the first slot, ⟨Ξ,P_U Ξ'⟩=A star B / ||U||². Thus factor the right side exactly before norms, as (N⟨Ξ,P_U Ξ'⟩)(N³||U||²/r²). Dividing by the nonzero latter factor gives
    |i((V star V) r²/(N³||U||²))| ≤ exp(γ_l+2F_l log l).
The power N³ is essential for this specific witness (two N² factors minus one N in the projection); N need not be an l-adic unit. The uniform archimedean bound on V star V is exp(2B₀). Hence HeightLe for the family r²/(N³||U||²) has common witness W=V star V, α=2B₀ and e_l=γ_l+2F_l log l. At every sufficiently large cutoff M≥ceil(x₁), the actual primeSum_eq_sum_localAsk and nominalWeight≤a give exactly
    2∑_{l<M prime} F_l log l = ∑σ primeSum(nominalWeight(σ),σ)=S_P.
Consequently this height is at most 3B₀+S_P. All cutoffs must be eventual, not a single selected window.

Multiply that family by the two existing HeightLe suppliers: the constant ||U₀||² at cost B₀−S_J, S_J=∑σ jetSize(w(0,σ)), and r⁻² at cost 2x^999, since q₂ is ramified with the native ω-character. Exact product is ||U₀||²/(N³||U||²). Total budget
    (B₀−S_J)+2x^999+(3B₀+S_P)=4B₀+2x^999−dirCost≤6B₀−dirCost.
Here dirCost=S_J−S_P, not the sum. Finally intAlgPart definition and ratio_eq_intAlgPart_div cancel the fixed chosenGroupOrder and denomBound². They give p.ratio(v)⁻¹=||U₀||²/||U||² · levelNorm(v)^(card(RankOneIndex p.z)−1). Both N and levelNorm(v) are positive integers of local norm ≤1 (the latter is even a unit at this fit). Therefore |i(p.ratio(v)⁻¹)|≤|i(||U₀||²/(N³||U||²))|. Apply HeightLe.mono without assuming N is a local unit. This is heightLe_inv_ratio, used on the already-counted k/2 tagged rank-one factors of heightLe_inv_heckeValueProd_div. No extra character, fit, class-number cost or conductor archimedean estimate. Keep the prior ramified and Gram paragraphs.

## Adaptive decisions and limits
Started with the common V and compared two local paths: independent heights of each character (loses uniform witness), or exact permutation product (preserves witness). Reject former. After proving factorization the arch branch has no remaining character search: use geometric mean directly. Recompute local remaining obligations: two K calls with same v and changed local embedding, then one retained rank_one_bound, not two independent denominators. Combine via exact projection identity before norms; do not cancel N as a unit. At the final budget, eliminate repeated forcedPart terms by the exact eventual primeSum identity and combine signed costs, not separate absolute estimates. Merge states only at fixed D,o,j,p,V,N; no cross-fit sharing. The local K coefficient/test-form derivation and rank-one denominator are retained native supplier citations, not newly proved independent primitives; flat norm bounds, depth estimate and untwisted norm height remain explicit. No native Lean or rh_scan/prune/reduce/auto execution in this cycle; no new dependency removal, no general O(N) discovery claim.

## Source evidence (actual pinned content fetched)
- New/Rows/HeckeValueHeight.lean f61d2e3c521863d4f814e3338e37c4e2c2fd1f84: exists_factorisation_le 49–56; common V,N and K 165–174; three height factors and budget 175–196; exact K construction 197–216; consumer 223–231.
- New/Heights/Heights.lean a18a99e1f76a6e963113cae8f906ddc99814f518: definition HeightLe, monotonicity, multiplication, powers.
- New/Selmer/FitTwists.lean c62935a73ccbef6c7fc42f45c83f111e811a5825: rank-one and fit definitions 241–263.
- New/Rows/Separation.lean cbd60ebb20b771dc6107f3d54df0397ee7707e4d: heightLe_norm_trivialLift_sq 80–92.
- New/Selmer/RankOneDenominator.lean 18776ac0e6b71a1f66075e9c7276e3aff757f18b: exact N-weighted projection 40–59.
- New/Rows/MonomialCoefficientVector.lean 18eefab455e1da09f1ad14995afb31a9da4c1959: flat all-conjugate bound 18–21.
- New/Rows/GluedFormTheta.lean c5f883f964a7a968320874ac8edad52a14678c3e: single t and local forcedPart lower bound 27–38.
- New/Curve/LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b: forcedPart 22–24.
- New/Columns/SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473: eventual primeSum 27–33.
- New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834: dirCost 149–151.
- New/Exchange/AlgebraicPartDefs.lean 7d791291bd2f9b6e9bd1a21b20254632c3a3606c: normalization 247–255.
- New/Exchange/LValueRatio.lean 6572e057107f38d8ca6a1e057b4b216b730a0bf4: ratio 45–48. The TriangleLevelExponent ratio_eq_intAlgPart_div was found by code search; previous pinned note records e1b3a17423c1f003c1d5311ef484638973750ac4. No claim of executable mathematical tests from source inspection.

## Shared native intake
Direct same-q log read 4c10a5e69b6370136cafe86f562e20196df5bb2f shows SAME_Q_FAMILY_GUARDS_OK and all three probes standard axioms. New persisted rank-interface status 025024a5c3a6bd39f0055fc94f488ddc5a389043, run 46281867550, 16:19:11 GMT, rc1, 878.65s, first failed phase run92. Direct rank log at outputs/run92/URTRun131RankStar.log returns 404; no precise new diagnostic or terminal PASS inferred. Integration/audit own artifact retrieval; no duplicate dispatch. Frozen RUN109/RUN119 retained.

RESUME HERE: audit K at HeckeValueHeight 197–216, specifically twisted class-sum normalization and three xiSum test-form pairing at 60–146, keeping the exact same V,t,N,ψ and fit, and identify the remaining primitive coefficient obligation. HANDOFF editor/manager: insert the common witness and signed budget paragraph at heightLe_inv_ratio before the existing product paragraph. Human C2 and independent RH remain OPEN.
