# RUN111 — B2: audit quotient Gram and extend the exact identity block to the cut side
28 November 2026. PARTIAL / source-matched human audit and new local consequence; no fresh native Lean replay. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau and collaborators.

Preflight: read latest mission (3adc76221a978016e3505cdf3e36ad688354d7d7), spine (4cf51182430d4eb527a76c329ef1269d7fe6dc34), obligations (579ecc1cafdb28eae7d1c97565700c571dfa7484), manuscript (619ae01be98c32e053eef1c8bcd44ccddd0664e7), SWARM, HANDOFF, AGENTS, lane allocation amendment 99cfbd1f04c3a4c6d02c21a8fde207f2121aef20 and relevant continuity records. RUN110 e5524a1b056db893214d56c38c0325fb1b73f94c explicitly resumes at BesselSystem.orthonormal. The manuscript and positivity RUN67 already have the full scalar Gram argument: reuse it, independently audit the quotient transport, and derive a new cut-side consequence instead of claiming rediscovery. Latest 15 branch commit titles inspected through cb86e85e7e3c1126e6999b8d6743aaa3fde64990; no competing cut identity work identified in those titles. Partial duplicate-search scope: manuscript and recent titles, not all specialist archives.

## 1. Exact native premises and quotient transport
Sources (paths relative to grh-compact/src):
- New/RealPlace/BesselOrthonormal.lean 10–26, blob 7d412ab10f96adecb5ede2bfa386efc89916ec9c.
- New/Filling/BesselSystem.lean 85–109, blob 847e2869ed2c189c30f6efef85e7c1c1f2451058: both sides Bessel equivariant, full L1, full squared norm integral m=card I>0, cut squared norm integral ≤m, difference squared norm ≤m b^(-10 r²), scalar commutant.
- Lib/DiscreteSeries/CuspKernel/BesselSchurBound.lean 16–21 and lintegral_enorm_sq, blob b952a0f44ada9a6691c1a98b8fe0ba1544615d26: unit-modulus U-character and unitary H-equivariance, bounded measurability.
- Lib/DiscreteSeries/Bessel/UnipotentCoords.lean 242–244, blob 4dbc16d9e327b2b9667b1bb7982e497d5fb6ef78: Q=orbitMeasure besselHaar volume.
- Lib/DiscreteSeries/Bessel/RealMeasures.lean 54–73, blob 4978795502441b9137a2caf7234b7b0beef8db34: native measurePreserving_conj_bessel; retain its normalization and subgroup premises.
- Lib/Adelic/QuotientMeasure/Unimodular.lean 150–160, blob a253efdd4fce00cbe9381ee274ebbbd35b941df2: identDistrib_orbitMeasure_comp.

For a fixed actual Bessel system, H=U(k), U=besselU, G=G1, Q as above. Write X=W.full, Y=W.cut, and R(h)=rep(h). For A,B independently X or Y, every A_i conjugate(B_j) is integrable: both sides L² by their actual finite squared norm integrals, and |A_i conjugate B_j|≤(|A_i|²+|B_j|²)/2. This uses neither finite total quotient measure nor L1 of Y (not supplied in IsCutPair). The native full proof instead uses full L1 and L∞. This L² argument suffices for all four mixed Gram integrals.

P(y)=A(y)B(y)* is left U-invariant because the SAME wave(simpleRootSum u) multiplies both factors and has modulus one. For h∈H embedded in G, put T(y)=embedH(h)y, σ(u)=embedH(h)u embedH(h)^(-1). T preserves ambient left Haar, σ preserves the exact U Haar by RealMeasures 54–73 with the normalizer and floor-group guards used in BesselOrthonormal 16–18. The equivariance T(uy)=σ(u)T(y) is an exact group identity. Apply identDistrib_orbitMeasure_comp separately to each measurable scalar entry of P: the entry integrals of P(Ty) and P(y) are equal. This is NOT a claim that the chosen cutoff-weighted measure Q is itself invariant under left H on all test functions. By H-equivariance P(Ty)=R(h)P(y)R(h)*, and finite entrywise integration commutes with the constant matrix factors. Hence

    M_AB := ∫ A B* dQ = R(h) M_AB R(h)*.       (111.1)

As R(h) is unitary, M_AB commutes with every R(h); BesselSystem.irreducible gives M_AB=c_AB I. In particular trace gives c_XX=1, c_YY=a=(∫||Y||²)/m∈[0,1], c_YX=z, c_XY=conj(z). The trace identifies c_XX even though its initial scalar is complex; m>0 is native. This completes the independent audit of the already integrated full orthonormality proof, and extends it to mixed and cut Gram (not cut orthonormality).

## 2. One two-side Gram matrix, exact local bounds
With ε=b^(-5 r²)≤1 by the native size guard, trace of the difference Gram gives

    0≤1+a−2 Re z = (1/m) ∫||X−Y||² dQ ≤ ε².    (111.2)

The joint 2×2 scalar Gram [[1,conj z],[z,a]] is PSD, since for any two complex coefficients the corresponding block of the joint Gram integrates a squared absolute value. Thus |z|²≤a, equivalently a−|z|²≥0. Consequently (1−√a)²≤1+a−2 Re z≤ε², so (1−ε)²≤a≤1. Also |1−z|²≤ε² since 1+a−2 Re z = |1−z|²+(a−|z|²). No coordinate count appears in these per-coordinate bounds. This uses one common decomposition rather than separately estimating each coordinate. The mixed scalar need not be real under the abstract IsCutPair premises, even if a particular construction is a real multiplier.

## 3. Actual identity block and sharper cut scalar via existing absolute error
New/Filling/AmplitudeSums.lean, blob 832e25af346bbbbdabdbec205b0e7f833170e0a1: hasSum_amplitudeSum_change_of_weight is Side-polymorphic (lines 109ff); amplitudeSum_besselS_one 200–220 is the full caller. Its proof applies verbatim in the human argument to cut up to replacing local orthonormality by M_YY=aI. More explicitly:
- Set T to (S.ratMiddle E).besselS and reduction s=1. If c≠c', the native eq_and_mem_classUnip_of_besselS makes the term set empty for either side.
- If c=c', use exactly the original weight φ(γ,y)=1_{γ=1} β_c(y). The equation uγv^(-1)=1 fixes v=uγ; the remaining sum is the native cutoff partition of unity. The Side-polymorphic weight-change theorem applies, with the same S, class and measure. Its integrability and absolute-error conclusions are retained.
- Only γ=1 survives. Unipotent phases cancel, the native product orbit-measure unfolding (AmplitudeSums 21–24 and 212–220) integrates β_c to ν, and the finite product of local Gram entries gives, writing D=card S.BesselCoord=∏_v m_v>0 and A=∏_v a_v,

    A_full(c,1,c') = 1_{c=c'} ν I_D,
    A_cut (c,1,c') = 1_{c=c'} ν A I_D.           (111.3)

All measures are the actual ones of RUN107–110, not renormalized to force the result. The cut-side extension is a candidate human replacement at the same interface, not a source declaration already compiled. In particular (1−ε)^(2f)≤A≤1 for f infinite places, but the existing much stronger absolute kernel error gives an even sharper consequence WITHOUT multiplying ε by f.

Use the third conclusion of hasSum_amplitudeSum_change_of_weight with Side.full, T and φ above. Only the identity term survives. Triangle inequality for its vector integral in the Euclidean coordinate-pair space implies

    ||A_full(c,1,c)−A_cut(c,1,c)||₂ ≤ ν b^(-k³f)/2.

The L² norm here is the finite coordinate-pair Euclidean norm, i.e. Hilbert–Schmidt, NOT matrix operator norm. Substituting (111.3) and dividing by native ν>0 and √D>0 yields

    0 ≤ 1−A ≤ b^(-k³f)/(2√D).                  (111.4)

This gives an explicit scalar error, and because each a_v∈[0,1] and A≤a_v, the same bound holds for each 1−a_v. The sharper bound consumes the original absolute-error supplier; it does NOT prove that supplier or remove its dependencies. Do not use it circularly to derive amplitudeAbs_lt_top_and_cut_le. The SchurTest 145–155 consumer already uses the cut L² upper bound m; (111.2) shows that each cut coordinate has that upper bound normalized to 1, but does not improve the arbitrary weighted Schur integral absent further invariance. Moments.lean (ec2cb964ede0d5eeae41a077dc6dbfface9c0444) lines 84–87, 323–327 consumes the FULL identity only. Preserve that exact normalization, and do not replace it by a cut identity. The local new result is available if a subsequent proof works on a normalized cut identity block.

## 4. Rejected shortcuts and verification
- Quotient measure itself invariant under arbitrary left G: not supplied; use entrywise invariant functions and the exact conjugation-Haar law.
- Cut is automatically orthonormal: false for Y=tX with 0<t<1, t sufficiently near 1 to satisfy the tail bound. It then has a=t².
- Mixed scalar automatically real: abstract equivariance permits Y=e^{iθ}X, with |1−e^{iθ}|≤ε.
- Bound |1−z| by assuming z=√a: only |z|²≤a holds.
- Assume L1 cut because L2 cut: false on infinite measure; use L2 products.
- Divide by m, D or ν without positivity: each is separately native positive.
- Drop sqrt(D) by interpreting the coordinate norm as operator norm; that loses the exact factor.
- Claim stronger scalar identity controls arbitrary nonidentity terms: it does not.
- Claim (111.4) is a new proof of the global cut error: it is a consequence of that retained supplier.
- Do not infer fresh native proof replay from human algebra or prior CI.

Verification actually performed: retrieved pinned declaration bodies and exact caller lines (BesselOrthonormal, IsCutPair, equivariance, quotient transport, Haar conjugation, amplitude weight change and identity, SchurTest, Moments). Independent human derivation of (111.1)–(111.4), with ordinary matrix algebra and finite-sum/Tonelli logic. No fresh Lean execution or numerical tests; no new CI PASS, graph pruning, axiom retirement, or URT speed claim. Conventional proof compared with source's coordinatewise L1×L∞ proof: L² product estimate plus joint scalar Gram gives cut/mixed extensions from the SAME native premises. No protected files modified.

HANDOFF TO integration/audit: preserve existing full identity paragraph, add the exact quotient-transport guard and optional cut-side scalar bound (111.4); not necessary to expand the live spine unless a cut-side consumer benefits. B2 remains OPEN.

RESUME HERE: inspect Moments.lean 60–98, the actual reduced Bessel-subgroup coefficient/trace caller using amplitudeSum_besselS_one at 84–87. Audit the arithmetic character transport and the empty-terms branch at 88–98, reusing the already normalized full identity; do not repeat the scalar Gram proof.
