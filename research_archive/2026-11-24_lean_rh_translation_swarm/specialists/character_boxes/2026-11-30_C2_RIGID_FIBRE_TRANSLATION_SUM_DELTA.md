# C2 rigid-fibre translation sum — one finite reindexing, not a frame comparison

30 November 2026, manager 11:12 cycle. Manuscript-ready source-matched conditional derivation; independent scoped audit pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 1eb5ee5aeef2b8f9e0b41f5695de4b10b4a6661f, spine 2e3627c872fe50ac37ea8313a06c429fee58f027, obligations bf0a5659a74f052a8c578a5166a5c2f51aae356a and five lightning checkpoints. The manager's suggested Uniformisation/RigidFibres path returned 404; the pinned recursive tree and direct read authenticate the actual path **Lib/Shimura/ThetaGroup/RigidFibres.lean**, blob 14bbae52b66264c378408640299431ed179755ca, theorem ThetaObject.TorusModel.isRigid_pullback, lines 23–77. Direct pinned supporting reads: Uniformisation/ThetaCoords.lean b0e264cee20e4bc9c79c486b2a7fdceefec16e97 (96–110,120–141), ThetaGroup/ComplexComparison.lean c793a64ee6c2dfc39e5d47f28dc611056a1b1aad (18–21,69–92), ThetaGroup/SectionLifts.lean 10a2a6f648b48ff77ea48f81e908ec85da4044ac (98–123), Uniformisation/LiftedIsogenies.lean c6fb215b3a567ed117d6e6bbdb5801be6bda1d0d. Existing frame delta dce794f4 and orbit section delta 61df834e pay different interfaces. Directory listing shows no earlier lane note specifically on the rigid fibre translation sum. Manager selected this caller; exact independent terminal mask still pending, no native retirement.

## Exact payment at RigidFibres 53–62

Keep the original valuation arc O with fraction field C, abelian scheme of y, its uniformisation u=a.uniformisation, full period lattice L=ker u.expMap, line bundle N=y.lineBundle, and the chosen integer c>m whose image in k is nonzero (31). In particular c is nonzero as a complex scalar and is the SAME c throughout. The bundle M=[c]^*N and the finite group K of O-valued points killed by [c] are the ones at 32–43. F is the native chosen finite enumeration of K obtained from card_torsion. Write P_j=(F j).1. The group law and the proof (F j).2 that c P_j=0 give [c]∘t_{P_j}=[c]. Thus t_{P_j}^* M=M by pullback composition, with the actual canonical equality of pulled line bundles, not merely equality of Picard classes. The pullSections maps in 42–43 are precisely these transports. For any section theta of M (not necessarily a frame or nonzero), put omega=sum_j t_{P_j}^* theta using that equality.

Let v(z)=u.expMap(z/c). Since [c]v(z)=u.expMap(z), for every l in L,
    
    [c]v(l)=u.expMap(l)=0, hence v(l) belongs to K.

Also v(z+l)=v(z)+v(l) by additivity. The map j↦F^{-1}(P_j+v(l)) is therefore a permutation pi_l of the SAME finite index set, inverse obtained by adding -v(l). At the generic point of v(z), the chart of M inherited from N is selected by u.expMap(z). Every v(z)+P_j and v(z+l)+P_j lies over exactly that same point of N, since [c]P_j=0 and u.expMap(z+l)=u.expMap(z). Thus all section values can be compared in the same pulled chart (and the out-of-chart convention is unchanged). The canonical pullbacks do not insert arbitrary frame scalars. Componentwise in that chart,

    omega_i(atGeneric v(z+l))
       = sum_j theta_i(atGeneric (v(z)+v(l)+P_j))
       = sum_j theta_i(atGeneric (v(z)+P_{pi_l(j)}))
       = omega_i(atGeneric v(z)).

This is the precise Fintype.sum_equiv with the addLeft subtype permutation at 61–62. It uses no division by |K|, no character cancellation, no new representatives or choice of isogeny, and no assumption that omega is nonvanishing. It is a finite reindexing identity, valid even for a zero sum. It proves periodicity of the SECTION's local values, not periodicity of its scalar theta function.

The pullback theta family s=a.hasThetaCoords.pull 1 (J.symm) at 57 keeps the original B, chi, theta coordinates on the SAME lattice L: the identity linear map on V is used because the composite [c]v(z)=u.expMap(z) holds. Do not instead scale B by c^2 or replace L by cL. The zeroth power s.pow 0 supplies the trivial line bundle and zero form/unit multiplier. Apply the section theorem HasThetaCoords.exists_theta_of_isSection (not the frame theorem), to omega in M tensor trivial^(-1), with holomorphicity supplied by u.immersive composed with z↦z/c (60), and the periodicity just proved. It yields one r in B.thetaSpace chi and for every nonzero coordinate theta_i(z),

    omega_i(atGeneric v(z)) = r(z)/theta_i(z).

This is the interface needed at 63–73; retain the same r and theta coordinates, not independent choices per point. No use of Liouville: r can have zeros and its automorphy is generally nontrivial. Do not assert that omega descends to an integral section of N merely from this analytic periodicity.

## Adaptive route, exact scope, and next handoff

Initial routes: an averaging argument would add division and unnecessary hypotheses; a general frame classification cannot be applied to an arbitrary sum of sections; a permutation of all c-torsion points works because v(l) is in their group. After deriving [c]v(l)=0, the remaining resistance is chart compatibility, discharged by the common [c] image, so the reindexing gives the exact section-periodicity premise without separate coordinate comparisons. Reuse the section-gluing theorem in the frame delta, not its nowhere-zero consequence. Merge the chart-index states only for the same c, N and base point. Applying the section theorem pays the local 53–62 seam; remaining K/residue contradiction 63–77, initial large-power spanning and section-lift comparison 28–52 remain separate original premises. Existing ComplexComparison orbit theorem is used at 71–73, not assumed to prove full rigidity here. This is a symbolic derivation of the original proof step, not a new native candidate or an O(N) theorem about proof search. No synthetic regression or new CI dispatch per manager instruction.

Actual RUN109 46167991747, RUN119 46232195227, RUN132 46292558378 job lists directly read: all 9 pick/run/record jobs completed success, historical receipts only. No fresh native Lean execution, graph scan/prune, axiom replay or deletion. Latest board 8623 words; 76149 original versus 81138 alternate code lines inherited; verified net subtraction zero. Independent human reconstruction remains OPEN. Keep original native endpoint.

RESUME HERE: audit RigidFibres 63–70, the implication from the generic chart equality to Lambda y w=b omega and residue(b)=0, using the same c-isogeny, Q pullback and h_sigma; verify the exact two cases at 74–77 only after that implication. Manager/editor/audit handoff, no canonical or workflow edit.
