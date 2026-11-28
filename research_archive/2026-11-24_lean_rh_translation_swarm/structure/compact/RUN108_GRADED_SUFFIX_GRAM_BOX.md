# RUN108 — B2: graded suffix Gram identity and arithmetic box realization
28 November 2026. PARTIAL / source-matched human proof; no fresh Lean replay. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau and collaborators.

## Scope and prior work
Read current mission 3adc76221a978016e3505cdf3e36ad688354d7d7, live spine 4cf51182430d4eb527a76c329ef1269d7fe6dc34, live obligations 579ecc1cafdb28eae7d1c97565700c571dfa7484 (B2), manuscript 619ae01be98c32e053eef1c8bcd44ccddd0664e7, AGENTS, SWARM, HANDOFF and binding amendment 99cfbd1f04c3a4c6d02c21a8fde207f2121aef20; inspected research state/log/protocol/continuity and current physical CI summary. The physical CI is not RH verification. RUN107 195aa6bbc7bff31f73ad6b0178f0709779d7adf3 derived the scalar row volumes, explicitly retaining graded group shifts. Current lane directory confirms RUN107 as latest numbered prior checkpoint. Do not redo its scalar calculation. This note supplies the actual graded-shift argument and the box assembly, retaining the native Eichler existence theorem and coordinate Haar theorem.

Source anchors (paths relative to grh-compact/src):
- New/Filling/UnipotentCovolume.lean 3bbfaa6cfa132887711385962f2baf09a234809b, Filling.lintegral_classCutoff_eq_unipCovolume 54–92 (especially w, R and its two uses); 93–99 actual consumer.
- Lib/General/NumberTheory/FundamentalDomains.lean 3ce465a2246727e7c635bf0fbebb276368bfad9c, Filling.existsUnique_mul_mem_box 39–51, additive lattice domains 15–37 and 53–74.
- Lib/General/LinearAlgebra/ColumnLattices.lean 4a9b69675ffb6de2569fdf497b3e585a76ba4c91, mem_besselU 70–71.
- Lib/DiscreteSeries/Bessel/UnipotentCoords.lean 4dbc16d9e327b2b9667b1bb7982e497d5fb6ef78, IsFreeEntry 78–83, J₁_eq 168–169, involution 102–105.
- New/Filling/Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727, basisScale 132–133, basisScaleGL/Gram 181–188, classUnip 239–241, ratToInf_apply 323–324.
- New/Filling/BoxPartition.lean 53f11966247a892d94cf688e8b366e887a92f641, exists_eichler_classUnip 252–263.
- Lib/DiscreteSeries/Bessel/RealMeasures.lean 4978795502441b9137a2caf7234b7b0beef8db34, injective_freeEntries_besselU 149–157, measurePreserving_freeEntries_besselHaar and unimodularity 197–211.

## 1. One suffix identity replaces the entrywise inverse argument

At a fixed infinite place use the native order of blocks (e_0,...,e_{r-1}; middle X0+z; e*_0,...,e*_{r-1}), with the dual labels in the same order as the e labels (their triangular order is reversed). From mem_besselU and the split Gram J=(0,0,I;0,H,0;I,0,0), H=diag(I_k,-1), every right factor u in U has blocks

    u = [ A B C ; 0 I D ; 0 0 F ],

where A is upper unitriangular, F lower unitriangular, H*=H=H^-1. Unitarity u J u*=J gives

    F=A^{-*},   D=-H B* A^{-*},
    A C* + C A* + B H B* = 0.                         (108.1)

The same form applies to arbitrary left factor x in U. These identities require the unitary condition, not merely unipotence.

For a suffix T={b>=t}, suppose A's rows on T are identity rows and B's rows on T vanish. Then A^-1's rows on T are identity rows (multiply e_b^T A=e_b^T on the right by A^-1). Therefore F's columns on T are identity columns and D's columns on T are zero. Restrict the third identity of (108.1) to T×T:

    C_TT + C_TT* = 0.                                 (108.2)

If also C_{bc}=0 for b,c in T, b<c, it follows that every off-diagonal entry of C_TT is zero, and diagonal entries are purely imaginary. If the imaginary diagonal coordinates vanish on any subset of T, the corresponding diagonal entries are exactly zero. This is the useful uniform suffix lemma.

Use the exact degrees in native 54–58: complex row p_a=(u_{e_a,j}) for j=e_b,e*_b with b>a or any middle column; degree 2(r-1-a). Skew coordinate s_a=Im u_{e_a,e*_a}, degree one higher. Identity has all coordinates zero. Native hL requires lower-degree coordinates of the RIGHT factor u to vanish, with NO such restriction on x.

**Complex row degree.** Lower degrees force p_b=s_b=0 for all b>a. Apply (108.2) to T={b>a}: C_TT=0. For j=e_c with c>a, or j middle, u-I has zero entries at rows e_b (b>a) and all middle/dual rows, by A/B suffix vanishing and triangularity. For j=e*_c with c>a, the same follows from C_TT=0, D[:,c]=0 and F[:,c]=e_c. Thus (u-I)_{kj}=0 except possibly at k=e_b with b<=a. But (x-I)_{e_a,e_b}=0 for b<=a. Hence the cross term vanishes:
    
    [(x-I)(u-I)]_{e_a,j}=0.

Consequently p_a(xu)=p_a(u)+p_a(x) for every x, at all infinite places.

**Skew degree.** Lower degrees now also force p_a=0. Take T={b>=a}; all off-diagonal entries of C_TT vanish, and diagonal entries vanish except possibly C_aa, which is purely imaginary. In column j=e*_a, u-I can be nonzero only at k=e_b for b<=a (including e_a itself); D and F contribute zero to u-I there. Again (x-I)_{e_a,k}=0 at every such row. Therefore the full complex entry, not just its imaginary part, adds:

    (xu)_{e_a,e*_a}=u_{e_a,e*_a}+x_{e_a,e*_a}.

Taking imaginary parts gives s_a(xu)=s_a(u)+s_a(x). The suffix argument covers the bottom row with empty strict suffix; for r=0 there are no coordinates and the native coordinate injection gives the trivial group.

## 2. Arithmetic membership and realization, using the same class basis

Retain S:Filling E shape, Field E, CMType E, StablyUnram E, S.IsAdmissible, c, g>0, same rational gamma in classUnip c, and phi(gamma)=ratToInf gamma. Let b=classBasis c, M_a its free-row square block transposed (RUN107), q_va=frameScaleSq v a. Native principal-level condition implies (R at lines 68–71)

    row_(e_a)(finAdeleMat((gamma-I)/g)) b is integral over Ô E.  (108.3)

For the complex row, let l_j=gamma_{e_a,j}/g on its free columns and zero elsewhere. Because b is identity on isotropic blocks and preserves the entire middle block, restricting (108.3) to the free columns equals M_a times the column l. This is exactly the class-lattice integrality condition (torsionClass_eq_zero) for F_a. Setup.ratToInf_apply gives p_a(phi(gamma))_j(v)=g basisScale(v,j)/basisScale(v,e_a) Phi_v(l_j), the native scaling of this lattice. Membership holds even without lower-degree vanishing; additivity needs that vanishing.

For the skew degree, (108.3) at column e*_a, fixed by b, gives s=gamma_{e_a,e*_a}/g integral in Ô E; since s is rational, it is in O_E. By the suffix lemma C_aa is purely imaginary at an infinite place. The scaling is q_va^-1, a nonzero real, hence Phi_v(s+bar s)=0. Injectivity of Phi_v implies s+bar s=0 in E; no independent choices of s by place. Thus s_a(phi(gamma))(v)=g/q_va Im Phi_v(s), in the exact skew lattice of F'_a.

Conversely any prescribed free-row lattice element has a rational free vector l with the above integrality, extended by zero. The fact that b preserves free columns and is identity on the complementary isotropic columns upgrades free-block integrality to the full row condition in exists_eichler_classUnip. Invoke that theorem with l and skew parameter 0. Its displayed entry formula fixes every other row's coordinates, and gives precisely the prescribed p_a. The possibly nonzero same-row skew coordinate has HIGHER degree, so is allowed. For a prescribed skew lattice element invoke the same theorem with l=0 and the given skew integer s. Its formula now covers even the diagonal dual entry, gives precisely s_a, and leaves all other coordinates zero. These are the required hL' lifts; they do not assume a direct-product decomposition of the arithmetic group.

## 3. Actual box supplier and consumer

In the graded-box theorem (FundamentalDomains 42–51), the degree order is finite and each coordinate lattice has a strict additive fundamental domain. For existence, process coordinates in ascending degree: right-multiply by the Eichler lift of the unique lattice correction. Section 1 ensures the current and every earlier coordinate transform by addition, and the lift has zero earlier coordinates. For uniqueness, if x gamma and x gamma' both lie in the box, put delta=gamma^-1 gamma'. Induct on degree: once all lower coordinates of delta vanish, Section 1 makes the difference of the two current box coordinates a lattice vector by Section 2. Strict uniqueness of the additive domain forces that vector zero. Coordinate injection then forces delta=1. The case r=0 is included. This independently explains the actual finite induction, not a claim that every group admits such coordinates.

The measurable set defined by the coordinates in the product box is therefore a strict right-multiplication fundamental domain for the image of classUnip. Use exactly the native coordinate injection and measure-preservation theorem, and the inverse of the box to get the left-translate domain used in 93–99. The native Haar is unimodular, so inversion preserves its measure. RUN107 (107.1–107.4) gives the product volume nu and Tonelli cutoff unfolding. Together these notes now cover the graded coordinate argument and its scalar application, CONDITIONAL on the named native Eichler construction, number-field lattice domain, Haar coordinate and partition-of-unity suppliers. No global dependency removed and no change to the B2 live root status.

## 4. Rejected routes and verification
- Applying lower-degree vanishing to x instead of the right factor u reverses the native hL.
- Mere upper triangularity does not kill the cross term: on three isotropic rows x has A_x=I+E_01, u has A_u=I+E_12 (other blocks zero except dual inverse and middle identity). Their product creates E_02. These are legitimate split-unitary block matrices, so the missing lower row restriction is essential.
- Zero imaginary diagonal alone does not force C_aa=0: for one hyperbolic pair and a positive middle direction, A=F=1, B=(1,0,...), D=-H B*, C=-1/2 satisfies (108.1). The free row must vanish first.
- C is not globally skew: only the indicated suffix under A/B constraints has that property. H is indefinite, not positive definite.
- Transposing the dual triangular orientation or using F=A^-1 instead of A^{-*} corrupts the argument.
- Do not force the same-row skew coordinate to vanish in the complex-row Eichler lift; its degree is later.
- Do not choose a different rational skew parameter at each place or infer skewness from a complex coordinate without the real nonzero scale.
- Do not infer group product or Haar normalization from the coordinate induction alone.

Verification: retrieved pinned native bodies and exact consumer; checked block products, both degree cutoffs, empty suffix, arithmetic restriction and lift quantifiers, and explicit symbolic counterexamples above by hand. No fresh Lean execution, no executable benchmark, no synthetic timings. Standard block algebra validates the candidate; URT-inspired recursive suffix grouping is a discovery/organization technique only. Existing native B2 receipts are for other declarations, not this replacement. No new native PASS asserted. No protected workflow, physical gate, schedule or live spine edits.

RESUME HERE: descend the retained actual Eichler lift exists_eichler_classUnip at BoxPartition.lean 252–263 into its exists_mem_classUnip supplier; verify the full free-row integrality and skew construction rather than repeating the now-derived graded induction.

HANDOFF TO integration/audit: use (108.1)–(108.3) with RUN107 for the class-independent covolume supplier; preserve the exact Eichler existence, class lattice, coordinate Haar and cutoff partition dependencies.