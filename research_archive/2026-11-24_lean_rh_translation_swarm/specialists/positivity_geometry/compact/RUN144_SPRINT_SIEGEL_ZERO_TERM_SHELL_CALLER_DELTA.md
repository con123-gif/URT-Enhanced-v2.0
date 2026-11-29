# RUN144 — one geometric series at the existing Siegel–Weil/Rallis caller

29 November 2026, 20:54 GMT. PARTIAL human reconstruction, no new native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read requested mission snapshots 6369213f (blob 1bcc460bf4a9049ab7897dba26b610ab463236ec) and 915f23be (c894234c49cf82dac100631755fe71fc01127a7b), latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager 20:15 board f961c9112856aa449d9b06f9565d72a6efcf800d, spine 735a7b1dcbbdb86653fb6aa1f884aa6af60e8d12, ledger 104c4414488b6ca3df7ecf8303aae5866bc3dbf7, five lightning checkpoints, prior RUN143 and SWARM/HANDOFF/EXPANSION. Follow board's B1/C2 assignment. Retain native original route, not a new Siegel–Weil wrapper.

## Manuscript insertion: why the operator norms sum

Fix the very same E, split source S, target T, complete splitting P, native datum norm and native Weil action as in SharpData 150–165. Let p=card of the split frame, M=rank T, f=numInfPlaces E>=1 and M>2p (in doubled Rallis p=rank of the original source, NOT twice that rank). Write A_x=normalisedTorus T P x, x in N^p, E_L=Lagrangian.zeroTerm T L. SiegelSets 135–184 associates one profile t(L) in N^p to every rational Lagrangian L, and uniform finite nonnegative constants R,C,F, with

    ||E_L A_x|| <= R 2^(-f M sum_i t(L)_i)       for every x,L,
    # {L : t(L)=t} <= C F 2^(2 f p sum_i t_i).

Consequently by nonnegative grouping by t, and finite-dimensional product of geometric series,

    sum_L ||E_L A_x|| <= sum_L R 2^(-f M sum_i t(L)_i)
      <= C F R (1-2^(-f(M-2p)))^(-p) < infinity.

In particular A_0=1 gives the C_E of RUN142–143, uniformly on the entire native datum space, not just on a dense set of scalar test vectors. The stronger summable termwise envelope also serves the cusp dominated-convergence step in SiegelWeilFormula. The empty profile p=0 has product 1; the strict range is essential to this bound when p>0. This is not the independent theta majorant C_N.

## Exact geometric suppliers and the reduction of the count

Use the source compact parabolic normal form with g=1, rational gamma(L), delta(L), frame change y(L), unipotent coordinate nu(L), integer profile x(L), common compact Omega. Orthogonality of gamma(L)k to L and the normal-form frame equality gamma(L)k=delta(L)k y(L) imply delta(L)span(k)=L (both maximal isotropic). The rational column of delta(L)k cannot vanish by full frame rank. Uniform compact adelic column bounds and rational discreteness therefore give coordinate lower thresholds d_j<=x(L)_j, so t(L)=x(L)-d>=0. This uses the exact source threshold exists_eq_zero_of_zpow_mul_mem; no per-L compact set. Write D_t=dyadicDiag t, whose entries are 2^t_j at infinity and 1 at all finite places. Choose rational matrix b(L) so u=b(L)+D_t nu(L) D_t* lies in the fixed compact cover N. The source compact set is

    K = n(N) (a_d^(-1) pr_2(Omega)),
    g_L = n(b(L)) a_t ratEmbed(delta(L)^(-1)) in K,

where n(b)=radicalElt P 0 b and a_t=P.levi(D_t,1); n depends only on b+b*. This is the same E_1 witness at SiegelSets 163–164. Keep the native isometry and adelic coordinate normalizations.

For fixed t, the pair
    (b(L)+b(L)*, epsilon(Q_L) delta(L)^(-1))
is an injection of that fibre into the product of the scaled rational Hermitian matrices and S.ratEmbed^(-1)(K^(-1)K). Here Q_L(rho) says n(b(L)) a_t ratEmbed(rho^(-1)) is in K, and epsilon(Q_L) is one fixed choice satisfying that predicate. The second coordinate is rational and belongs to the indicated compact difference because g_epsilon^(-1) g_delta=ratEmbed(epsilon delta^(-1)). If two L have the same first coordinate, their radical factors and Q predicates are identical at fixed t, hence the same chosen epsilon; equality of second coordinates gives the same delta and therefore the same L. Rational discreteness gives a finite cardinal F for that compact difference. No count of all possible choices of normal form is necessary.

For the first coordinate observe exactly
    D_t^(-1)(b+b*)D_t^(-*) =
        D_t^(-1)(u+u*)D_t^(-*) - (nu+nu*).
This is in one compact B because u in N, nu in pr_1(Omega), D_t^(-1) ranges in the fixed compact product of unit archimedean balls and finite integral adeles. Thus the source encard_hermitian_le applies to the actual same t.

Here is a short human proof of that counting estimate, using rational additive discreteness in the native adeles. For a compact B in adelic matrices and arbitrary integer coordinate exponents s_ij, ordinary rational matrices whose scaled coordinates 2^(-s_ij) at infinity (unchanged at finite places) lie in B have cardinal at most C0 2^(2 f sum_ij max(s_ij,0)). Indeed enclose the archimedean projection of B in a fixed coordinate box and its finite-adele projection in a compact open additive subgroup U (possible by compactness). Choose a product identity neighbourhood V of fixed positive finite Haar mass with finite part inside U and (V-V) intersecting the diagonal rational lattice only at zero. Distinct rational matrix translates of V are disjoint. All these translates fit in a product box of side bounded by a fixed constant times 2^max(s_ij,0) in each of the two real coordinates at each complex place, and finite part U. Haar volume of the enclosing box divided by volume(V) yields the stated bound for every finite subset, hence for the whole set. This uses no lower bound on individual determinants. It is the elementary packing interpretation of MinkowskiSecond 201–213.

For Hermitian matrices H1,H2 in the SAME scaled compact B choose a fixed rational theta with theta != conjugate(theta), possible in a CM field. The map (H1,H2) -> H1+theta H2 is injective: subtract its conjugate transpose from the value to recover (theta-conjugate(theta)) H2, then H1. Scaling coordinates by the same real symmetric s_ij=t_i+t_j commutes with addition and scalar multiplication, so the image is in the ordinary rational-matrix count for B+theta B. Squaring the Hermitian count and taking the nonnegative square root therefore bounds it by C 2^(f sum_ij(t_i+t_j))=C 2^(2 f p sum_i t_i), since every t_i>=0. This recovers the exact source exponent rather than counting all complex entries independently. Multiply by F using the injection above, yielding the second inequality in the insertion.

For the first inequality apply the ORIGINAL compact operator bound exists_zeroTerm_normalisedTorus_le with P'=P, Z=P.kCoord, compact K, and the two torus profiles both x (the matching equality is reflexive). It gives ||E_(span k) omega(g_L,1) A_x v|| <= R||v||. Zero-term rational covariance and parabolic frame scaling (ZeroTermHeight 88–90,150–156) identify its left side with sqrt(ideleAbs(det D_t))^M ||E_L A_x v|| = 2^(f M sum t_i)||E_L A_x v||: n fixes the frame, so its factor is 1; the CM idele modulus squares the archimedean scaling, and the square root removes that square. Divide by the positive factor and take the operator norm. This is precisely the final simp/normalisation at SiegelSets 182–184, with no extra factor or independently chosen Haar. Together with the count this proves summability CONDITIONAL on the source normal-form/compact-operator inputs.

## Reconcile prior bridge and propagate to the real caller

Read integration/2026-11-27_COMPACT_SIEGEL_WEIL_NATIVE_BRIDGE.md (a51ebd8c94f0c26b46aa68b250e54d6eaf0c130d), §§4–6. Its vacuum peak inequality ||E_L||<=|E_L(e)| plus classical absolute Eisenstein convergence is an identity-torus-only alternative. It additionally needs the exact Schrödinger comparison, centred vacuum and scalar rational phase matching. It cannot replace the all-x uniform envelope in the native cusp induction. Do not mix its identity-only bound with an assumption of uniformity. Keep it as supporting archive; for the preferred original native proof use the single profile count above. Both at x=0 refer to the SAME E_L and norm; no double payment and no additional premise needed from the other path.

Adaptive local choices: first tried scalar pointwise convergence (insufficient for norm sum); retained the prior vacuum alternative for identity only; selected the actual profile proof because the same bound pays for the native uniform cusp use. After proving the injection, the remaining count resistance reduces to one Hermitian count; after the pair map and packing, it reduces to the existing compact normal form and operator bound. Group nonnegative terms before summing; no repeated L enumeration, no isolated native variant. Both x=0 consumers and the uniform cusp use share the exact P,T context. Propagate to SharpData 183–186 via graph-injection restriction of C_E, while independently keeping theta_normalisedTorus_le and its integrable N in 188–190. Do not infer C_N from C_E. No native dependency cut or general O(N) proof-search claim.

OPEN human primitives: exists_compact_parabolic_normal_form (SiegelSets 86–97) with exact compact cover/frame data, exists_zeroTerm_normalisedTorus_le (ZeroTermHeight 174–194) with compact determinant and representation bounds; the separate theta_normalisedTorus_le (126–142), including Space.lintegral_encard_ne_top, and the final Siegel–Weil equality/Hecke maximum principle. Keep all WeilData/CM/discreteness/measure hypotheses. The counting and convergence algebra above is human reasoning, not a fresh Lean replay. The original native theorem remains in place.

## Source/evidence and verification

Direct pinned reads:
- Lib/SiegelWeil/Formula/SiegelWeilFormula.lean 4277ff0a84d10e7e1f73516d9ff76505072899ea (25–39; cusp continuation).
- Lib/SiegelWeil/Formula/SiegelSets.lean b66ffc7b1f8383e88184259475bd735150e8d0bb (86–97,132–184).
- Lib/SiegelWeil/Formula/ZeroTermHeight.lean 0a910704dae028b30156fc8ab362d3425e50ada8 (88–90,116–142,150–194).
- Lib/Adelic/Reduction/Defs.lean efa24ee790c5ecc4189cecf94d8f9a165005adb5 (45–59,67–75).
- Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e (201–213).
- Lib/SiegelWeil/RallisInner/SharpData.lean ea9f665a9a89411f1353d098ff2e0a4e59a719f5 (150–195).
- Cross-check only, same commit but noncompact grh/src/Lib/SiegelWeil/Formula/WeilRange.lean 6fdb58c8aff32f5fc65eff4b7ed60908da67d902 (290–391); not transferred as compact kernel verification.

Direct persisted RUN132 receipt blob 0113addfc38a85722c7e958cffa2fbde04e62dbb rc0 at 18:24:03 UTC, terminal object SHA256 c48309b6593e144e830ce64b9aa12c90e1bbcee237b681bb4f072616aa55b89b; integration acceptance note 37e4ee3ae599bfbebc7365056f7509e6900e85cb reports independent artifact/graph checks; original Main full replay and human assembly false. No new native build, scalar regression, or graph traversal executed in this cycle; do not duplicate integration's corrected source preflight. RUN133 deletion remains rejected per manager board. No schedule, source or baseline modifications.

RESUME HERE: trace the exact compact determinant estimate in ZeroTermHeight.lean 174–194 (exists_zeroTerm_normalisedTorus_le) at the just-used P'=P, Z=P.kCoord, u=x context, identify whether the general determinant argument reduces there without losing uniformity; retain all compact operator premises until proved. HANDOFF TO editor/manager: insert only the geometric series and two profile bounds at the existing C_E sentence, link this note for the count, leave compact normal-form/operator and independent C_N primitives OPEN.