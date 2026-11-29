# C2 sprint — one common end-period expansion for both local and archimedean bounds

29 November 2026. Human source-matched manuscript delta for the actual Data.crude_rows caller. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Claude and collaborators. Continues the end-period denominator note (3767d52329fbd3c47e5feee00d71a62fe3769a97) and the duality note (357b14ecb1c1cff570f949429ef1e5448bebfae2). Preserve RUN109 and accepted RUN119. Read the live mission, ledger, spine and five URT checkpoints; no competing endpoint.

## Manuscript-ready delta

Keep the same D, branching matrix T, final tidy datum and end-level forms. For the archimedean estimate specialize to the trivial twist, as the crude_rows caller actually does. Set U=x^99 b^2, G=exp U, L=b1*r^4, n=4m+2m^2, Q=tupleBound(1)=|O_E/gridModulus(1)|^((2 n_m)^2). Fix an arbitrary field automorphism sigma of C. Let Q_z(v)=weylNormSq(v) on the appropriate weight at each stage (the weight depends on j); it is not the tuple bound Q. Assume Q_z(sigma y_z(g))<=B_z at the starting node for all g. Both B_z are nonnegative, since a Weyl squared norm is nonnegative and the adelic group contains the identity.

Use endPeriod_mem with M=1 and predicate S(z,j,g,v): sqrt(Q_z(sigma v))<=G^j sqrt(B_z). The actual norm_jet_le_of_isAdmissibleComb and isAdmissibleComb_vacuumDatum with indicator bound 1, together with endWeightData and boxes_endWeightData_le, yield one-step multiplication by G in the square-root norm. Retain the native log-magnitude discharge for this estimate, including the modulus cardinal and vacuum normalization; the integral-jet lemma alone does not imply this archimedean bound. Induct through each of the two m-edge chains. Since T is integral, sigma fixes its entries; apply the branching bound ((L^L)^3) sqrt(Q_false) sqrt(Q_true) to the conjugated vectors. This gives each scalar term modulus at most L^(3L) G^(2m) sqrt(B_false) sqrt(B_true). No assumption that sigma commutes with complex conjugation; apply sigma to the entries before the ordinary complex norm.

The SAME free-class expansion as the local denominator proof has at most
    N * product_(z in {false,true}) product_(0<=j<m+(!z).toNat) c_zj
terms, where N<=Q^n and c_zj=card StdClasses(endLevel(1,z,j)). The false grid contributes m+1 class factors and the true grid m: there is one shared final class, not two independent endpoint sums. The tidy coefficients are zero or roots of unity, whose sigma images have norm <=1. Here use the ordinary triangle inequality, not the ultrametric inequality. Each c_zj<=G by the actual class-count theorem and native magnitude comparison. Hence
    |sigma(endPeriod)| <= Q^n L^(3L) G^(4m+1) sqrt(B_false) sqrt(B_true).
If N or either B_z is zero the bound still holds directly. The source uses the positive upper bound Q^n, not log N, so it does not take a log of a zero sum. The native final magnitude discharge (Data.le_of_hasLogBound, card_modulus, prod_q_chosenPlace, twist_one_spec) gives
    n log Q + 3 L log L + (4m+1) U <= x^200 b^2
(with L positive for actual D; if extending formally to L=0 use 0^0=1 and zero log-cost). This is precisely the comparison implicit in endPeriod_le after multiplying the two class products, q and the branching bound. The comparison is retained from the source, not claimed as a newly checked numerical lemma.

Thus the existing endPeriod_le supplies exactly exp(x^200 b^2) sqrt(B_false B_true) at the crude_rows duality test. Use B_false=S=weylNormSq(sigma z_1), B_true=G, and the same N_den from the local denominator (distinct from the tidy term count N). The previous hook argument then gives S<=h N_den exp(x^200 b^2) sqrt(S) sqrt(G), hence S<=exp(x1^2 b^2) using the retained hook and magnitude bounds. This completes the conditional exposition of this crude-row interface; the primitive suppliers and final magnitude instances remain OPEN for independent human reconstruction.

## Adaptive route and evidence

Initially considered applying the integral denominator to the complex norm: rejected, since integrality gives no archimedean bound. Reused the common endPeriod_mem expansion, with the different predicate appropriate to sigma. After identifying two m-edge propagations, recomputed the remaining obligations: class count and branching operator norm, not a new grid route. The terminal class appears once, as the exact range m+(!z).toNat shows. Kept both ordinary and ultrametric routes with identical D and tidy hypotheses but different norms. No removal of class factors from the complex bound and no global dependency retirement. This is consolidation of existing mathematics, not a new constant improvement or O(N) general proof-discovery claim.

Pinned source retrieved this run:
- New/Exchange/CrudeRows.lean e84f4b0e67ed7dbfd727f8ec2dbf05a8d1e5440c: Data.endPeriod_le, Data.crude_rows, exact sigma test and final magnitude discharge.
- New/Exchange/GridFirstColumns.lean 3d2d63c9376d4b34605486faadd48ef399c39afa: endPeriod_mem, exact count and free class/joint invariance.
- New/Exchange/GridMove.lean c1cb8b1e2cf780d03ae869204320c3f25573cc02: tupleBound, boxes_endWeightData_le, endBranching, integer endPairing.
- New/Seesaw/PairTensorData.lean ade3783be65d0ac72f29b46220354147ffdca110: exists_branching_pairing, explicit ((M^M)^3) bound and equivariance.
- New/Exchange/CrudeModularData.lean 2be49b2690280e070d21691f8a569fc81e113b2b: Parameters.isAdmissibleComb_vacuumDatum and its full residue-matrix cardinal factor.
- New/Data/Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e: HasLogBound system, m/r/n_m/b1 bounds. Primitive norm_jet_le_of_isAdmissibleComb proof not independently reconstructed here.

Actual shared replay receipt update for editor/integration: RUN132 46241500852 recorded 2026-11-29T09:25:36Z with status error, returncode 1, wall 4336.61s (status blob 0d0e63982cc5d25d85f5a9dc1f5aa4412b019b7b). outputs/run92.log reports first failed phase URTLevelDirection; outputs/run92/URTLevelDirection.log blob 6616ebade14bec0eabf1d95b9a89506c8750b9cd contains only TIMEOUT: bounded targeted job. Actions job green does not mean computation passed. This is a timeout, not a mathematical counterexample or a Lean type diagnostic. No terminal acceptance. Existing RUN119 status blob 9e0f7f8ddd15c7af360d72208e82dfc23bee423b and audit-8 blob ed10e9e3e7eecc6688f223d1c909aa00b08c97b2 re-read: 207937 nodes, 8760375 edges, zero missing/nonstandard axioms and no sorryAx. Do not launch duplicate replay. No new Lean compilation or numerical tests this turn; exact source and actual receipt retrieval only.

**RESUME HERE:** at the existing C2 manuscript, trace Data.gridPeriod_climb's common nonzero c and CostsSquares(2m^2) through the exact paired crude-row caller, isolating the retained arithmetic cost and route quantifiers without opening another endpoint. Integration owns timeout recovery of RUN132.
