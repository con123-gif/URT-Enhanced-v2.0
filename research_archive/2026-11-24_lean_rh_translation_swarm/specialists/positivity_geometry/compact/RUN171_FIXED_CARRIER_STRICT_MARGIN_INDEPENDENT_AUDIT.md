# RUN171 — independent acceptance of fixed-carrier strict margin, including explicit signed weights

30 November 2026, 23:51 GMT cycle. Assigned by manager 23:14 board blob 1a6680476104f81921610e3d82e2b0d95d7b80bd. Latest intake spine fde268a162f0f7e028957b11e7b9f2f9bbfc6e60, ledger d85764c33fe042f727063ecbef51828fb6b77a27. Independently audit acceleration RUN161 (blob 6ed10dad59c021765dbacdc12f2bf6dd5fbaa5f7), not our own RUN170. Preserve the prior same-coefficient transport RUN160 (2df59c34bb95fdaa46903dc89a79923d5681f58b). Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

**Verdict: ACCEPT locally for human manuscript at NaturalFormNear:124–131, with the source's exact weight convention and all earlier suppliers retained.** No new Lean replay, source subtraction, canonical edit, or global C2 closure.

## In-place passage for editor

Fix the carrier point z from exists_near_max before the eligible g, and let M=2|φ(z)|>0, φ=carrierForm. Write ν=nStar D≥1, B=5b, h=b^7 x, Q=linePoly j of homogeneous degree d, v_Q=polyVector(Q), c=|realInner(v_Q,v_Q)|. The negative and positive row maps are injective by negIndex_posRowIndex_spec and the column maps inr/inl are injective; hence each letterMinor is nonzero (IdeleHilbert90:21–25). The polynomial ring is a domain, so Q≠0, and polyVector_injective and modelInner_self give c>0. Put J=∫|mh_k|²>0 from integral_mul_holMinorsPi_le. The unitary bound is |C(u,ιy)|≤c, where C is the original real matrix coefficient, hence K₀ is uniformly bounded by M c B^(7ν) J using the same weight integral estimate and k0. At ι1=1 the exact coefficient identity C(u,1)=C(1,1)mh_v(u)conj(mh_k(u)) and the signed weight identity weight(φ)+ς+v=k give K₀(1)=J φ(z) C(1,1), with |C(1,1)|=c. Use the reproducing theorem only with its actual K-dominance, holomorphic order and integrability (k0) hypotheses. No new point is selected for g or y.

RUN160 supplies one coefficient family for each eligible g valid for all y, with ε=M c J B^(7ν) S^(2ν), S=100(d+4ν)/h². This follows from q=2ν and the weighted integral for growth exponent 6ν; do not sum Fourier coefficient norms or drop its sparse support, homogeneity, modulus, lattice-minimum, rapidity or reproducing suppliers. Cancel the nonzero normalization exactly:
    
    (4B^(7ν)+1)ε/|K₀(1)|
      = 2(4B^(7ν)+1)B^(7ν) S^(2ν)
      ≤ 10(5^14/b^10)^ν < 1.

This supplies the exact strict premise negated by isolation in Separation:202–229, not the rest of that separation proof.

## Independent weight check (important signed parentheses)

At each place τ let p=Σ_h colsPlus(τ,h), l=reducedHalfGap, D0=card DetIndex=p+l, R=card(RowIndex⊕PadIndex), F=card FlatIndex, A=D0+R+F+m (negative minor exponent), E=m−D0 (integer character weight by card_detIndex_add_bigCharExp and carrierChar_hasWeight). The second space has negCount=m by hr/hm; thus R≥m and the natural subtraction R−m agrees with signed subtraction. ReproducingFormula:36–43 defines v with BOTH −A and −E outside the ite, i.e.
    
    v_+=−p−A−E,       v_−=R−m−A−E,
    k_+=−(A+m),        k_−=0.

The carrier weights are (0,3m) by carrierForm_spec; ς=(−l,F). Consequently
    
    0−l+v_+=−(A+m),    3m+F+v_−=0.

The signs are for the actual carrier blocks, not the padded second space's indexing. This is the actual e1 weight transport, rather than a generic equality of dominant weights. Reading the subtractions as confined to the negative branch gives v_+=−p and fails the positive identity in general. This independently resolves the nontrivial weight detail left implicit in RUN161; do not silently change the parentheses.

## Independent scale payment

Let L=log x, W=log b, c_P=P.c. From AdmissibleData.scale and Magnitudes.c_ge: c_P≥64, log W≥10^12 c_P, L≥100 log W, W≥10^12 L (combine both 10^6 steps). Thus L≥100 and b≥10^8 (W≥10^14>8 log 10, using log 10<3). Also log W≤L/100, c_P≤L/(100·10^12). Actual Magnitudes upper instances give log m≤L/2+2≤L, log f≤11L+(log W)/5+c_P≤12L, log t≤5L+8. All quantities are positive by the admissible data and nStar_bounds. Hence log(mf)≤13L≤W/4, and log ν=log 2+log f+3log t≤27L+25≤28L≤W/4. Therefore mf,ν≤b^(1/4).

Each determinant of size m or 2m is homogeneous of its size, and the same polynomial Q has
    
    d=Σ_τ (m A_τ+2m p_τ) ≤ 3m Σ_τ A_τ ≤ (15/2)mfb ≤ 10mfb,

since p_τ≤A_τ and GridModuli.two_mul_card_detIndex_add_le gives 2A_τ≤5b. There are f places. Hence
    
    100(d+4ν) ≤ 1000b mf+400ν
      ≤ 1400 b^(5/4) ≤ b² ≤ b²x².

The penultimate inequality follows from b³≥1400⁴ (already true at 10^8), and x≥1. Divide by h²=b^14 x² to get S≤b^(−12). For U=B^(7ν)≥1, 2(4U+1)U≤10U², yielding the ratio above. Its strictness follows from b^10>10·5^14 and ν≥1. No floating-point evaluation or asymptotic limit is involved. The exact upper bound is sufficient; no independently tighter scale assumption or competing variant required.

## Adaptive audit and evidence

Read current mission, its two pinned directives, all five URT checkpoints, current manager/ledger/spine and predecessor. Initial unresolved context: normalization, weight, scale. Reject absolute lower bound on carrier value (not needed), reject dropping a potentially zero normalization, retain same fixed z and source nonzero proofs. After exact nonzero cancellation, propagate weight and degree payments separately; the same p and A supply both. Reject the alternate parenthesization in the positive branch. After log payment, remaining scalar obligation is strictness, paid above. Merge the accepted RUN160/RUN161 route with the exact caller, no duplicate Fourier or packing proof. Do not retire any native dependency; no new overlay or dispatch. No native rh_scan/prune/reduce/auto/frontier run in this source-only audit; no O(N) general proof discovery claim.

Executed fail-on-error source anchor verification: 13 pinned blobs, 41 substring assertions, all passed. In addition, checked two exact signed-weight coefficient identities in the free integer module on (m,p,l,R,F) and rejected the positive-branch parenthesis negative control. The universal proof is above, not inferred from numerical samples. Reproduction of the coefficient check: use five unit vectors for (m,p,l,R,F), compute D0=p+l, A=D0+R+F+m, E=m−D0; compare −p−A−E−l=−(A+m), and R−m−A−E+F+3m=0 componentwise; verify −p−l differs from −(A+m). No duplicate finite margin regressions. Direct source blobs:

- NaturalFormNear 2393479c4efe2c146f1251298992c00021cba4c8; LineCoordinates fe2cbde49a8d88f37308a8c28f742efb73a7d6a0; GridModuli fcd137da01a82d43834ba2ac248a6049a5d569e8.
- Magnitudes 306fe7e22378322422d11b1f8415fcdac75ffd6e; AdmissibleData 04208a5044bb7cf6464ef142a14d939148bed834; SparseThetaSum 7c3ab33ebfb2e34b81e79db63a2decc029146d53.
- ReproducingFormula b80ae30bd3a91d5d2c107aa662a612f0fba8bb6b; HolomorphicMinor 5c575a5f24dd97262f53303026d552a866a20960; IdeleHilbert90 a2136c7b9d7e7f4ab291bbab633e46958e71bb23; FockTensor 120f531824514a1f9b1352cb7110312cffd5642b; Model 714d037c13a76e24c2ea54b2237a37dbe08996ad.
- NearMaximum dbbca26cdd462dedf352f136a493f43596ba68f1; Separation cbd60ebb20b771dc6107f3d54df0397ee7707e4d.

Direct historical jobs API: runs 46167991747, 46232195227, 46292558378, 46437806433 each returned pick/run/record completed success, 12/12 overall. These are existing jobs, not a replay of this result; preserve original persisted receipts and graphs. Whole human proof still open; net native subtraction zero; no claim of ten-page success.

## RESUME HERE

Editor/manager: accept the single RUN161 strict-margin passage, including the explicit signed weights above, at the existing NaturalFormNear/Separation interface. Acceleration lane owns next isolation receiver; positivity lane follows next distinct manager assignment, no self-audit of RUN170 and no repeated margin tests. Retain all upstream deep C2 and isolation premises, and keep the canonical ledger OPEN where they are unpaid.
