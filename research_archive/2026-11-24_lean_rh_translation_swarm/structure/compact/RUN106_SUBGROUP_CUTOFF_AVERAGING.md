# RUN106 — Exact cutoff-independence and mass-preserving Schur averaging

28 November 2026. URT specialist, B2. SOURCE-MATCHED HUMAN DERIVATION under retained native suppliers; no fresh Lean replay. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude.

## Actual target, prior work and source anchors

- New/Filling/SchurTest.lean (bcb1fd28783bdeb4d0e3c7d83559d0ef99cecdea), 142–169: Filling.lintegral_boxCutoff_le_of_average. Lines 151–159: native orbit disintegration and norm mass. Lines 160–165: chosen subgroup cutoff and reindexing. Lines 166–169: right Haar transport, averaging.
- New/Filling/Setup.lean (622e7ebe5c04b7ae87652e460762da7fb2e40727), 239–255, 341–357: classUnip, classUnip₀, IsBoxPartition, exists_cutoff_classUnip, classCutoff.
- New/Filling/BoxPartition.lean (53f11966247a892d94cf688e8b366e887a92f641), 453, 507–508, 563–564: chosen box partition, cutoff sum and measurability.
- Lib/DiscreteSeries/Bessel/RealMeasures.lean, 121–147: free-entry Haar coordinates and isUnimodularHaar_besselHaar₀. Lib/General/Measure/SubgroupIntegral.lean, 30–33: orbitMeasure is the ambient measure with a chosen cutoff density, not a selected cross-section.
- New/Filling/AmplitudeSums.lean (832e25af346bbbbdabdbec205b0e7f833170e0a1), 54–58: full unipotent disintegration for invariant product norms; New/Filling/UnipotentCovolume.lean (3bbfaa6cfa132887711385962f2baf09a234809b), 21–26: actual class cutoff mass nu.
- New/Filling/ThinClasses.lean (6ae40a38e407331b9954067c833c34a62277b2e5), 48–65: exact caller Filling.tsum_schurIntegral_le; RUN98/99 supplied pointwise translated-support/normalization bounds, RUN100 and RUN105 the subsequent amplitude estimate. HUMAN_PROOF_COMPACT.md line 405 already gives the averaging outline but does not display the two-cutoff exchange with its exact orientation. This is its independent audit and a small sharpening, not another full manuscript.

## 1. Separate the invariant and noninvariant factors

Keep [StablyUnram E], [S.IsAdmissible] and all hypotheses of SchurTest.145–150.
Let G be the native infinite-place product, U=prod_v besselU0 with product Haar du, and Lambda=(S.classUnip₀ c).subgroupOf(S.classUnip c), acting via r=ratToInf. Write p for the actual chosen cutoff from exists_cutoff_classUnip(Lambda), omega for the chosen IsBoxPartition, and beta=p omega. For every y in G,

    sum_(lambda in Lambda) p(r(lambda)y) = 1.        (106.1)

The group is countable (rational number-field points); p is nonnegative measurable, p<=1 from the identity term in (106.1). omega is nonnegative measurable and left U-invariant by Setup.255. The squared cut Bessel norm product W2 and the indicator of boxedPoints are left U-invariant by the native simp lemmas used at SchurTest.157–159 (unitary Bessel transformation, mul_mem_boxedPoints_iff). Thus

    a(y)=1_boxed(y) omega(y) W2(y),
    beta^0(y) W2(y)=a(y)p(y),
    a(u y)=a(y).

Do not assert p or beta is U-invariant. The full ambient disintegration from the native measurePreserving_pi_orbitMeasure besselHaar₀ (SchurTest.155) uses the base orbit measure dσ on the ambient points, with cutoff density, and left action (u,y) -> u y. No measurable choice of one representative per orbit is necessary. For the original F>=0 measurable and Lambda-left-invariant,

    L=∫_G beta^0(y) W2(y) F(y) dy
     =∫ a(y) [∫_U p(u y) F(u y) du] dσ(y).          (106.2)

The same formula with F=1 defines L0. All equalities in ENNReal with 0*infinity=0; no integrability or cancellation of infinite quantities assumed.

## 2. Two-cutoff exchange, exact left/right orientation

Fix y, t∈U. Define I_t=∫_U p(u y) F(u t y) du. The following identity is the precise version of the native e t at SchurTest.161–165:

    ∫_U p(u t y) F(u t y) du
    = sum_lambda ∫_U p(u t y) F(u t y) p(r(lambda)u y) du
    = sum_lambda ∫_U p(r(lambda)^(-1)u t y)
                      F(r(lambda)^(-1)u t y) p(u y) du
    = ∫_U p(u y) F(u t y)
                   [sum_lambda p(r(lambda)^(-1)u t y)] du
    = I_t.                                         (106.3)

First line inserts (106.1) at u y. Second substitutes u -> r(lambda)^(-1)u (left Haar), using the same lambda in both terms. Third uses exactly F's rational left invariance and Tonelli; the inverse-index sum is one by bijectivity of inversion and (106.1) at u t y. The first integral equals I_1 by RIGHT Haar invariance under u -> u t, available for the native unimodular U. Consequently I_t=I_1 for every t, not just almost every t. This does not require U abelian, Lambda normal, or F invariant under U. It remains valid for infinite I_t.

Equivalently the cutoff p_t(u y)=p(u t y) has the same Lambda-periodization as p(u y); quotient integration of the left-invariant function u -> F(u t y) is independent of these two cutoffs. This is a human grouping of the two native sums, not a new unproved quotient theorem.

## 3. Preserve the actual auxiliary measure instead of replacing it by one

Let μ=m.restrict B (m as in the native theorem, [SFinite m]); M_B=μ(X)=m(B)≥1. Use the native measurable map s:X→U, with its subgroup-membership premise. By (106.3), for every x, I_1=I_{s(x)}. Nonnegative Tonelli gives, for boxed y,

    M_B I_1
    = ∫_X ∫_U p(u y) F(u s(x) y) du dμ(x)
    = ∫_U p(u y) [∫_X F(u s(x)y) dμ(x)] du
    ≤ C ∫_U p(u y) du.                             (106.4)

Here C is the exact uniform bound in SchurTest.148–149, not a bound only at u=1 or at a selected y. Joint measurability follows from the measurable p,F,s and group multiplication. Using the restricted measure directly avoids introducing an extra assumption that B is measurable when the native theorem states none. Outside boxedPoints a(y)=0, so multiplication by a(y) and integration in (106.2) give

    M_B L ≤ C L0.                                  (106.5)

The native mass bound is

    L0 ≤ ∫ beta(y) W2(y) dy
       = ofReal(nu) prod_v ∫ ||W_v^cut||² dbesselQuotMeasure
       ≤ ofReal(nu) #BesselCoord = M0.

This is exactly AmplitudeSums.54–58 and the retained local tail.lintegral_sq_cut_le at SchurTest.152 plus Fintype.card_pi. Neither the covolume nor the local Bessel L2 bound is re-proved here. Thus the stronger mass-preserving inequality is

    M_B L ≤ C M0.                                  (106.6)

Since M_B≥1, L≤M_B L≤C M0, giving the precise source statement. If 1≤M_B<∞, one can also keep L≤(C M0)/M_B, with extended-valued C allowed. If M_B=∞ and C M0<∞ then L=0; do not divide by infinity without this finiteness. If C M0 is infinite the source bound is still valid but may be vacuous. This sharpening simply retains a factor discarded at SchurTest.166; no claim of global improved constants.

## 4. Connect the actual thin double-coset caller

ThinClasses.48–65 uses D=Lambda_left gamma Lambda_right and F(y)=sum_(delta in D) schurWeight(c',delta,y). Each term is measurable and the index countable. For a in Lambda_left, set delta'=a^(-1)delta; this is a bijection D→D. Then r(delta)^(-1)r(a)y=r(delta')^(-1)y and the numerator frameVolume(r(a)y) equals frameVolume(y) because r(a)∈U fixes the frame. Hence schurWeight(c',delta,r(a)y)=schurWeight(c',delta',y) and F(r(a)y)=F(y) without assuming the right cutoff invariant under r(a). This supplies exactly hF, not a stronger false U-invariance.

The native shift is s(x)_v=unipotentOf(inclMatrix * (x_v R_v)^H,0), R_v diagonal with entries pi*g/(b*basisScale_v); its continuity and membership in besselU0 are retained at ThinClasses.54–63. The auxiliary set is the actual unit ball in the product matrix coordinates with volume≥1 by the product-ball and pi≥2 argument at 63–65. The uniform C bound is the subsequent RUN98/99 weighted-fibre and kernel estimate, not inferred from Haar averaging. Tonelli identifies L with sum_D schurIntegral, so the original class Schur bound and RUN105 remain unchanged. Keeping M_B would optionally sharpen this caller only if its exact measure is carried into the numeric budget; no such downstream replacement attempted.

## 5. Invalid routes and verification boundary

- Translating the global G-integral by s(x) while keeping beta fixed: p is not U-invariant; (106.3) is essential.
- Treating beta as an everywhere invariant cutoff or replacing it by omega: loses the lattice normalization.
- Using only left Haar for the right substitution: needs native unimodularity, retained.
- Reversing the rational index or using right instead of left double-coset multiplication: breaks the argument of schurWeight.
- Replacing boxed support by all G before applying the uniform average: hypothesis is restricted to boxed y.
- Assuming B has finite measure or dividing by m(B) without a guard: use (106.6) directly.
- Supposing the average bound at one u suffices or replacing the integral by a selected shift: not the native premise.
- Declaring covolume/local Bessel mass or the whole RH root discharged: these remain suppliers.

Verification performed: read pinned source and actual caller, compared RUN105 and existing manuscript outline, checked the noncommutative change-of-variable orientation, partition reindexing, all nonnegative Tonelli steps and zero/infinity cases. No native Lean replay, no synthetic benchmark, no claim of URT speedup. The existing native theorem already contains the exchange; the added human contribution is an explicit reusable identity, its exact caller invariance, and retention of the auxiliary mass factor. No global dependency deletion. Existing B2 accepted native graph scopes and open root ledger unchanged.

RESUME HERE: audit the actual class-independent covolume calculation New/Filling/UnipotentCovolume.lean Filling.lintegral_classCutoff_eq_unipCovolume, lines 24 onward, focusing on determinant/covolume normalization for classBasis and genIndex; compare prior manuscript and retain the native lattice-Haar premises. Do not repeat (106.3) or RUN98–105.

HANDOFF TO integration/audit: (106.3)–(106.6) gives a source-matched independent averaging proof under the retained covolume and local tail bounds, exact caller at ThinClasses.60; optional stronger factor not a proposed native graph deletion. No schedule, protected workflow, or physical gate changes.
