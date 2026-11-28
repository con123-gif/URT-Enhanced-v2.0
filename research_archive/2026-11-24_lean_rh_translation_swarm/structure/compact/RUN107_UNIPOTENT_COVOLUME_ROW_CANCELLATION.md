# RUN107 — B2: class-independent unipotent covolume, rowwise cancellation
28 November 2026. PARTIAL / independent human source-matched audit; not a native replay or full RH proof.

## Scope and anchors
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau and collaborators. Mission blob 3adc76221a978016e3505cdf3e36ad688354d7d7; live ledger read, B2 owner URT/Landau/geometry. Live spine 1c4608f2190154fd4bc4b38fc77db10ec5e60e64, manuscript 619ae01be98c32e053eef1c8bcd44ccddd0664e7. Read AGENTS, SWARM, HANDOFF, binding amendment 99cfbd1f04c3a4c6d02c21a8fde207f2121aef20, continuity/protocol/state/log openings and current physical CI summary. RUN106 db200953 supplies the cutoff averaging, retaining exactly the covolume now audited. Prior manuscript treats nu as a supplied factor (e.g. full-cut error and identity term); prior covolume search hits 755b9251 and 38b6cc25 concern different old-pin quotient/covolume theorems, not this compact Bessel unipotent calculation.

Source:
- New/Filling/UnipotentCovolume.lean blob 3bbfaa6cfa132887711385962f2baf09a234809b, Filling.lintegral_classCutoff_eq_unipCovolume 24–107.
- New/Filling/Setup.lean blob 622e7ebe5c04b7ae87652e460762da7fb2e40727, 23–31,132–133,148–157,181–192.
- New/Filling/LevelBridge.lean e2d344c09aa5a8da8707dc49b49f407005ddc487, 55–64.
- Lib/General/NumberTheory/FundamentalDomains.lean 3ce465a2246727e7c635bf0fbebb276368bfad9c, exists_fundamental_domain_classLattice, Filling.existsUnique_mul_mem_box, Filling.exists_fundamental_domain_im_skew.
- Lib/DiscreteSeries/Bessel/UnipotentCoords.lean 4dbc16d9e327b2b9667b1bb7982e497d5fb6ef78, 78–83; RealMeasures.lean 4978795502441b9137a2caf7234b7b0beef8db34, 193–211.
- New/Filling/BoxPartition.lean 53f11966247a892d94cf688e8b366e887a92f641, exists_eichler_classUnip (253 onward).
- New/Filling/AmplitudeSums.lean 832e25af346bbbbdabdbec205b0e1aa1cb0a1, 54–58 and 198–220.

Retain actual S:Filling E shape, Field E, CMType E, StablyUnram E, S.IsAdmissible; same c, y, Haar, lattice, N, g, scales and representative. Write r=rho, k=shape.k, f=numInfPlaces E, V=volÔ E, D=|discr E|, q_va=frameScaleSq v a>0 for 0<=a<=r. In particular q_vr=1/N. N>0, g>0, V>0, D>0. No generic Haar normalization may replace the native one.

## 1. Determinant cancellation
By classBasis and the middle embedding, B_c=diag(I_r,M_c,I_r). The middle block is the product of diag(h_c,1) (h_c unitary on X0) and the lattice-basis change replacing one X0 vector by x_k0/bar(pi)+z/N. The latter is triangular with determinant bar(pi)^(-1). The generalized index I(x)=genIndex x is multiplicative, positive on units and star invariant (Lib/General/Algebra/GeneralisedIndex.genIndex_star); I(N)=N^(2f) (genIndex_natCast in LatticeComplement). Therefore I(det h_c)^2=1 and I(pi)^2=N^(2f) by pi*bar(pi)=N; positivity selects I(det h_c)=1, I(pi)=N^f. Thus I(det M_c)=N^(-f). This matches lines 30–37. Do not assume det h_c=1, or replace the index by the complex absolute value at one place.

For row a<r, free columns J_a={e_b,e*_b:b>a} union the entire middle block X0+z. d_a=|J_a|=k+1+2(r-1-a). B_c acts by identity on both isotropic blocks and preserves the middle block; hence its complementary block outside J_a is identity. The transpose m_a of its J_a block has det m_a=det B_c=det M_c, and row-vector times B_c on the free entries equals m_a times the column of row coordinates (lines 38–43). Consequently the classLattice fundamental-domain lemma uses the SAME determinant index N^(-f) for every a, with no extra multiplicity from |J_a|.

## 2. Exact rowwise volume (new explicit cancellation)
Let t_vaj=g*basisScale(v,j)/basisScale(v,e_a). The product of squared absolute basis scales over J_a equals q_vr, because each pair (e_b,e*_b) contributes q_vb*q_vb^(-1)=1 and every X0 column contributes 1. Therefore

  prod_(j in J_a) |t_vaj|^2 = g^(2d_a) q_va^(-d_a) / N.

The complex-coordinate box F_a furnished by exists_fundamental_domain_classLattice has real measure
  vol(F_a) = [prod_v prod_j |t_vaj|^2] / [I(det m_a) V^d_a]
           = g^(2f d_a) V^(-d_a) prod_v q_va^(-d_a).     (107.1)

The N^(-f) factor from z's archimedean scale cancels the finite lattice index N^(-f) row by row. Both are essential before cancellation. The additional real skew coordinate box F'_a from exists_fundamental_domain_im_skew uses t_v=g/q_va and has measure
  vol(F'_a)=g^f D^(1/4) prod_v q_va^(-1).                (107.2)
Its quartic-root discriminant is paid ONCE per real skew row, not per complex free entry. The two boxes together contribute
  vol(F_a) vol(F'_a) =
    g^(f(2d_a+1)) V^(-d_a) D^(1/4) prod_v q_va^(-(d_a+1)).
With d=sum_a d_a=r(k+r) and d_a+1=k+2(r-a), this gives the equivalent positive constant
  nu = g^(f(2d+r)) D^(r/4) /
       [V^d prod_v prod_(a<r) q_va^(k+2(r-a))].          (107.3)
No N disappears from the q_va's themselves. To recover the exact native expression, frameScaleProd includes the endpoint a=r, whose extra factor is prod_v q_vr^k=N^(-kf). Therefore
  nu = (g^(2d+r)/N^k)^f * D^(r/4)/(V^d frameScaleProd).
This proves the scalar identity at lines 100–107 without a separate global index/exponent expansion. Empty-row case r=0 also gives nu=1 with endpoint factor cancellation; no division by r. Source comments are not substituted for actual definitions.

## 3. Retained group and measure suppliers; actual cutoff caller
The row boxes cannot be declared an arithmetic group product: cross terms in multiplication are real. Use the exact native graded-box argument (54–92), with degrees 2*a.rev and 2*a.rev+1, injective free-entry coordinates, Eichler lifts from BoxPartition and principal-level integrality, and the vanishing-lower-degree additive-shift property checked by the native matrix/Gram calculation. These are retained source premises for this scalar audit; their deepest algebra is not newly proved here. The graded existence/uniqueness lemma yields a measurable fundamental box under the native coordinate equivalence, whose volume is the product of (107.1),(107.2) by measurePreserving_freeEntries_besselHaar and product measure. Inversion converts the right-translate domain to the left-translate domain used for the cutoff; unimodular Haar preserves inversion and gives the same measure.

Let Gamma be the countable image of classUnip c under ratToInf, injective by the native field embedding, and F the resulting left fundamental domain. For each y, the exact native cutoff partition is sum_(gamma in Gamma) beta_c(gamma u y)=1. For the nonnegative measurable cutoff, Tonelli and left Haar transport give
  integral_U beta_c(u y) du
    = integral_F sum_(gamma in Gamma) beta_c(gamma u y) du
    = vol(F) = nu.                                     (107.4)
This also proves finiteness before converting to real measures. In AmplitudeSums.54–58 the factors w_v are measurable and left U-invariant, so the native orbit disintegration factors out their product and (107.4) pays exactly nu, independent of c and y. In the actual identity term 201–220 the remaining integral is the product of the native local Bessel orthonormal pairings; this yields nu on c=c' and i=j, zero otherwise, with the separate native support and weight-change arguments retained. RUN106 and the existing class-amplitude bounds consume the same nu. Not an assertion that any positive constant would suffice or that local Bessel orthogonality has been established independently.

## 4. Rejected reductions and verification boundary
- Ignoring the free middle z column would remove N^(-f) and corrupt the exponent.
- Replacing det h_c by 1 rather than its index by 1 imposes a false determinant restriction.
- Treating every row as having k complex entries drops both free isotropic pairs and the middle z.
- Treating the skew coordinate as complex doubles its scale exponent and changes its discriminant.
- Omitting the endpoint a=r of frameScaleProd while retaining N^(-kf) double-counts the endpoint.
- Treating the graded box as a direct product of groups loses cross terms; only the measure product is used.
- Assuming any normalization of Haar would give nu, or omitting inversion when switching fundamental-domain sides, is invalid.
- Replacing the partition of unity by an indicator without proving it is not justified.

Verification performed: pinned source and exact downstream consumers read; checked row cardinality, transpose/block determinant, star-invariant index signs, free pair scale cancellation, endpoint and empty-row cases, nonnegative unfolding and group/measure boundaries. This is a source-matched independent human scalar derivation under named native lattice/graded/Haar suppliers, not fresh Lean compilation or proof-term pruning. No synthetic timings or URT speedup asserted. The structural tactic is to pair inverse scales before multiplying and cancel the finite determinant within each row. Existing native receipts in LIVE_OBLIGATIONS cover other B2 declarations, not this human replacement; no new native pass or root deletion. Original/reduced graph and axiom ledger untouched. Physical CI summary was inspected for continuity, not used as RH verification.

RESUME HERE: descend the retained graded-coordinate additive-shift premise at UnipotentCovolume.lean 67–92, using the actual unitriangular and unitary inverse/Gram identities, to justify the common row box for every class rather than optimizing (107.3) again.

HANDOFF TO integration/audit: equations (107.1)–(107.4) replace the scalar part of the class-independent covolume explanation; retain the exact graded-box realization and Haar/number-field lattice theorems. No protected workflow, schedule, or physical gate changes.
