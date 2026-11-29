# C2 sprint — exact Hecke product count and level-unit transport
29 November 2026, 15:43 GMT cycle. Manager board e3e9bbd5bd608f14783bed0fc2a764c713641882 (15:14 GMT), mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502, spine 1cf60df7786e96edd19e06a5081897de24908a91, ledger and five URT checkpoints consulted. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Conditional human manuscript delta, not a new native theorem. Follows 2026-11-29_SPRINT_C2_COMPRESSED_GRAM_HEIGHT_DELTA.md (7336f7e0a513793ebad0d3cd8c04de3520dfd928) at the same lift-height caller.

## Insert once after the compressed Gram identity
Fix the SAME admissible D, fit proof o : IsFitFamily θ and j : LiftIndex. Set v_i=(θ_i).powTwist j for each PrimePadicIso i=(ℓ,embedding), and N_i=(θ_i).levelNorm. No fresh prime or twist selection. In this paragraph let a range over Option ℤˣ = {none,+1,-1}, p_a=linePair j a, s_a=a.getD 1, z_a=p_a.z, and r_{a,u}(i)=(p_a.lowerPoint u).ratio v_i s_a. Thus the sign at none is +1, not zero. Keep the native rank-one and ramified height suppliers and their hypotheses.

By Separation:44–65 and native parity m_even,k_even, the three upper endpoints are E=(7m+k)/2, m, m/2. On every interval 1≤u≤z_a, lowerPoint clamps to u and preserves the character. Split the DISJOINT tagged index set {(a,u):1≤u≤z_a} into A={(none,u):7m/2<u≤E} and its complement B. Then
    |A|=E-7m/2=k/2,
    |B|=7m/2+m+m/2=5m.
No comparison of signed heights is needed to perform this split; in particular the directional cost 6B₀-dirCost may be negative, so do not bound the cardinality in the wrong direction. On A, native HeckeValueHeight:226–227 supplies IsRankOne j (including native rank, range, tame part ω^j and weights); apply heightLe_inv_ratio o j to obtain HeightLe(6B₀-dirCost,r_{a,u}⁻¹). On B, retain the native IsRamified proof at lines 228–230, from omega_zpow_ne_one at the chosen places with the native sign/nonzero exponents and triviality off them. Apply o.height_le j p_a.lowerPoint(u) s_a to get HeightLe(x^999,r_{a,u}⁻¹). These are not deductions from mere cardinality or a new claim of nonvanishing of L-values.

By finite height products, then the natural power 2, the single family
    Y_i = (∏_{(a,u)∈A∪B} r_{a,u}(i)⁻¹)^2
has HeightLe(C_H,Y) with EXACT cost
    C_H = 2[(k/2)(6B₀-dirCost)+5m x^999]
        = k(6B₀-dirCost)+10m x^999.
All products share the same index i, j and fit. Finite-product height witnesses multiply; no separate archimedean or local estimate of the level norm is needed.

Now use native Pair.lValueProd_eq (TriangleLevelExponent:166–168) for each a with this same v_i and s_a. The untwisted baseline has Q=empty. The ratio identity, retaining the native nonvanishing used for division (ratio_ne_zero_and_real and the nonzero comparison ratio), is
    Γ(v_i)/Γ(1) = N_i^M ∏_{a,u} r_{a,u}(i)^2,
    M=Σ_a z_a²=E²+m²+(m/2)²=((k+7m)²+5m²)/4.
Indeed powTwist retains the original finite set Q, and levelNorm is the product of w.q over Q. The m-fold hypothesis is what licenses the powered character as a twist. Hence N(v_i)=N_i, NOT N_i^j. The inverse target T_i=(Γ(v_i)/Γ(1))⁻¹ is precisely N_i^(−M) Y_i. This agrees with the actual witness −Σ_a (linePair j a).z² at HeckeValueHeight:232. For every i, o.coprime i gives ℓ∤N_i and hence |embedding(N_i)|=1. Integer negative powers preserve this norm, so |embedding(T_i)|=|embedding(Y_i)| (the native lemma also admits a zero target by monotonicity). If W, α, e_ℓ witness HeightLe(C_H,Y), use the identical W, α, e_ℓ for T: the local norms are equal, the arch bound on W unchanged and the eventual sum bound identical. In particular this is NOT a claim that a varying N_i is a global unit or has zero archimedean height. This is the exact scope of IsFitFamily.heightLe_of_eq_zpow_mul.
    HeightLe(10m x^999 + k(6B₀-dirCost), i↦(Γ(v_i)/Γ(1))⁻¹).
This is the source-matched human reconstruction of heightLe_inv_heckeValueProd_div, which LiftVolumeHeight:121 combines with the 3drB₀ Gram witness. Combining exactly once gives d[3rB₀+10m x^999+k(6B₀-dirCost)]; the existing native magnitude comparison bounds it by dk(logB B₀-dirCost). Keep the latter comparison and the two primitive determinant bounds. There is no extra factor j, conductor-height term, or double counting of the rank-one direction.

## Adaptive path and boundaries
Started at actual heightLe_inv_heckeValueProd_div rather than reopening fit selection or deriving all L-values from scratch. Candidate separate bounds on the three level factors would introduce an uncontrolled arch cost and miss the shared fit; reject. Candidate bound via total count would lose the signed rank-one repayment; retain exact tagged partition. After counting, the shared budget reduces to A and B primitive heights and one level scalar. Recomputed remaining cost after applying lValueProd_eq: conductor unit transport eliminates the latter completely at the actual local HeightLe interface, preserving its common witness. Merge the three level factors only at the identical (D,o,j,i) state; no cross-fit sharing. Native rank-one and ramified classifications/height primitives, lValueProd_eq and the native magnitude inequality remain scoped citations/obligations, not independent derivations. No Lean/rh_scan/rh_prune/rh_reduce/rh_auto/frontier locally executed, no new native job; no dependency retirement or O(N) proof-search claim.

## Executed source checks
Contents fetched at the compact pin; six previously known blob hashes matched, seventh recorded; 37/37 requested substring checks present. Reproduce via contents API and these anchor sets:
- New/Rows/HeckeValueHeight.lean f61d2e3c521863d4f814e3338e37c4e2c2fd1f84: heightLe_inv_ratio (154), heightLe_inv_heckeValueProd_div (223), Ioc rank-one range (226), univ.sigma (228), hf.3 j (229), omega_zpow_ne_one (176 and caller 230), parity (231), negative exponent witness (232), lValueProd_eq (234), prod_Ioc_consecutive (235).
- New/Rows/Separation.lean cbd60ebb20b771dc6107f3d54df0397ee7707e4d: eSign, heckeCount, linePair, heckeValueProd, sign i.getD 1 (44–65).
- New/Exchange/TriangleLevelExponent.lean e1b3a17423c1f003c1d5311ef484638973750ac4: ratio_ne_zero_and_real (125), heightLe_of_eq_zpow_mul and norm_natCast_eq_one (151–154), lowerPoint (160), lValueProd_eq and levelNorm exponent (166–168).
- New/Exchange/LValueRatio.lean 6572e057107f38d8ca6a1e057b4b216b730a0bf4: TameChar.pow, pow_ne_one, MFoldTwist.powTwist, twist_one_spec, ratio (22–48).
- New/Selmer/FitTwists.lean c62935a73ccbef6c7fc42f45c83f111e811a5825: IsRamified, IsRankOne, IsFitFamily, coprime, height_le (241–263).
- New/Heights/Heights.lean a18a99e1f76a6e963113cae8f906ddc99814f518: HeightLe, mono, prod, pow (21,36,54,59).
- New/Seesaw/IndexTypes.lean 10e0416c5d653fedde38fcd6bf895a2127a3e1a0: levelNorm definition and product over Q (195).
These checks establish source anchors, not fresh kernel verification or proof of cited primitive mathematics.

## Shared native receipts, separate from this proof
Direct read of persisted compute/rh-compact-run132-nested-binder-repair-20261129/status.json (5e275153a894f41c422ab458423916b8a8a37817) confirms run 46275673409 exit 1 overall, 924.84s, 15:13:47 GMT. Manager board independently records accepted nested basis/three standard-axiom probes from authenticated artifact 15316122455, first same-q error. Direct read of compute/rh-compact-run132-same-q-span-transport-20261129/status.json (6b06ec64e0583c07918731f81b11c69a13) confirms run 46277799297 exit 1 overall, 734.55s, 15:32:53 GMT. Its manifest lists URTSameQRankFamilyJunction.log 281 bytes SHA256 42f56de7b39b0220215a4f182572581848f8bcc03aef617469cc01c1eed43e7d; direct log fetch 404, cannot diagnose from manifest. Integration owns the single retry; no terminal acceptance inferred. Frozen RUN109/RUN119 and accepted descendants untouched.

RESUME HERE: audit the actual rank-one supplier heightLe_inv_ratio (HeckeValueHeight:154–216) starting with the multiplicative pigeonhole exists_factorisation_le and the common V, N witness at 167–188; connect exactly to the already consolidated Hecke product, retaining native rank_one_bound and forcedPart budget. Do not duplicate Galois fit or start another native job. HANDOFF TO: editor and manager; insert this exact count/unit paragraph immediately after compressed Gram and before reciprocal product. C2 and independent RH reconstruction remain OPEN.
