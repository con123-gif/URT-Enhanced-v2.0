# RUN109 — B2: integral Eichler lift by one trace-one cancellation
28 November 2026. PARTIAL / source-matched human derivation and exact finite algebra regressions, not a fresh Lean replay. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau and collaborators.

Scope: current mission 3adc76221a978016e3505cdf3e36ad688354d7d7, live spine 4cf51182430d4eb527a76c329ef1269d7fe6dc34 and ledger 579ecc1cafdb28eae7d1c97565700c571dfa7484 (B2), manuscript, SWARM, HANDOFF, AGENTS and binding amendment 99cfbd1f04c3a4c6d02c21a8fde207f2121aef20 consulted. Latest RH peer commit titles inspected; no overlapping Eichler task identified. RUN108 3f6329426c5a9c9a4bb4a5537345320c9801e933 explicitly retained this supplier; do not redo its graded induction. RUN107 retains the scalar volume result.

Source anchors relative to grh-compact/src:
- New/Filling/BoxPartition.lean 53f11966247a892d94cf688e8b366e887a92f641, exists_mem_classUnip 227–250, exists_eichler_classUnip 252–263; classCoord_eq_fromBlocks 76–78; actual additional consumer isBoxPartition_epsilon 453–479.
- New/Filling/UnipotentCovolume.lean 3bbfaa6cfa132887711385962f2baf09a234809b, lintegral_classCutoff_eq_unipCovolume 54–92 (RUN108 actual consumer).
- New/Filling/Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727, termPosition, classUnip, classUnip₀ 231–244.
- Lib/General/LinearAlgebra/ColumnLattices.lean 4a9b69675ffb6de2569fdf497b3e585a76ba4c91, mem_besselU 70–71, IsUnimodular.mem_unitaryLevel 88–95.
- Lib/General/LinearAlgebra/AdelicRingDefs.lean 868168201f51f7fce6ea57bf492629294dbac8f8, unitaryLevel 102–106.
- Lib/DiscreteSeries/Bessel/UnipotentCoords.lean 4dbc16d9e327b2b9667b1bb7982e497d5fb6ef78, IsFreeEntry 78–83.

## 1. One matrix identity for the native multicolumn lift

Retain Field E, CMType E, StablyUnram E and native Filling S, class c, finite index m, map p:m→Fin ϱ, x with columns e_(p(b)), u and skew matrix s satisfying the actual hypotheses of 227–232. Write J=S.ratGram, Q=u*Ju, star meaning conjugate transpose on matrices. Let t be the SAME integral trace-one element supplied by StablyUnram.exists_i_c₀ at line 233 (retain this native primitive, t+bar(t)=1). The coefficient returned by the source is g t, not t. The rational g=S.g is fixed by conjugation.

The zero-row hypothesis gives x*Ju=0; x*Jx=0 since all e_a are isotropic and mutually orthogonal. Thus u*Jx=0 as well. Define

    M = x u* - u x* + x(s - g t Q)x*
    G = I + g M J.                                      (109.1)

Then Q*=Q and s*=-s give the linear identity M+M*=-g xQx*. The same two orthogonality relations kill every term in M J M* except (x u*)J(u x*), giving M J M*=xQx*. Hence

    G J^(-1) G* - J^(-1)
      = g(M+M*) + g² M J M* = 0.                       (109.2)

Since J is nonsingular over E, this proves G invertible and G*JG=J (no need for x to have independent columns, no positivity of J). This is exactly the native rational matrix in exists_mem_classUnip with existential τ=g t. The calculation is also valid for m empty: M=0.

## 2. Triangularity, frame fixing and actual finite congruence

Use the native flag order: e_a ascending, all middle indices at the middle level, e*_a descending. In x u*J, any row e_(p(b)) can have a nonzero column e_a only when a>p(b), by the full native h₀; middle and dual columns are later. In u x*J every column is e*_(p(b)); a nonzero dual row e*_a must have a>p(b) and is earlier, and isotropic and middle rows are earlier automatically. The remaining x(s-g t Q)x*J has only isotropic rows and dual columns. Thus G-I is strictly upper in the flag-level sense of mem_besselU, including the equal-level middle block. This argument does not require p injective. If the retained frame premise u*J f=0 holds for every native frame vector f (including z), then x*J f=0 also, so (109.1) fixes each such f. This proves the optional classUnip₀ conclusion after finite level membership.

For the finite part, put C=classCoord c and B=(classBasis c).1=C^(-1), and J₀=(S.latMiddle (𝔸f E)).splitGram. Use precisely the native classCoord_conj_splitGram identity C*J₀C=J after finite embedding. Here and below rational entries in finite matrix formulas mean their finite adelic images. Put X=Cx and U=Cu. X integral follows from the native classCoord identity on the isotropic block (76–78); U integral is hu, s integral is hs. The finite matrix of termPosition c c G is CGC^(-1) by coe_termPosition. Its normalized difference is exactly

    g^(-1)(CGC^(-1)-I)
      = [ X U* - U X* + X(s - g t U*J₀U)X* ] J₀.      (109.3)

This expression is integral in Ô E: each factor is integral, star preserves Ô E, J₀ is integral unimodular by the native S.isUnimodular_latMiddle.splitGram, and g t is integral. The source uses gIdele for the scalar unit at this interface; no assertion that g is a unit of Ô E is needed. IsUnimodular.mem_unitaryLevel gives integral inverse as well (use J₀^(-1) G_f* J₀). The native principalLevel_eq_unitaryLevel converts this into K(g) membership. Thus the SAME rational G lies in classUnip c, not just in unrelated local subgroups. Retain those class-basis, congruence, trace-one and integral-unimodular data as named suppliers. No assumption that C itself is integral or unitary for the same J is used.

## 3. Exact one-row free coordinates, including the exceptional column

Fix a and a row l supported on IsFreeEntry(a,j). Since J is nonsingular there is a unique column u with u*J=l, namely u=J^(-1)l*. With x=e_a, the full h₀ is precisely l(e_b)=0 for b≤a, which holds by the support premise. The other half of free support, l(e*_b)=0 for b≤a, is retained in the native statement. From the given integral row lB and the class Gram identity,

    U* J₀ = (Cu)*J₀ = lB,
    U = J₀^(-1)(lB)*.

The second equality proves U integral using the native integral inverse of J₀; no rational integrality of u in an arbitrary unmarked basis is asserted. Take s the given integral skew scalar and apply sections 1–2. Since x*J is the coordinate row at e*_a, the second term of the source formula is supported entirely in that column. For every isotropic row e_b and j≠e*_a,

    G_(e_b,j) = δ_(e_b,j) + g δ_(b,a) l_j.             (109.4)

If l=0, then u=0 and Q=0, so G=I+g x s x*J and the same formula extends to all columns with the additional g δ_(b,a)δ_(j,e*_a)s. These two cases give exactly the disjunct j≠e*_a OR l=0 in exists_eichler_classUnip. For l≠0 the diagonal dual entry cannot simply be assigned the skew scalar: the quadratic correction matters, and other rows in this column may change. This is why the source excludes the column.

At RUN108's graded consumer all earlier free rows b>a still need attention at j=e*_a. That column is not free in those rows, and their skew diagonal e*_b is a different column. Therefore (109.4) gives every earlier coordinate zero; the skew lift l=0 gives exactly the specified coordinate and all others zero. The native frame-reduction consumer 464–473 also uses (109.4) at frame columns e_b or z, never the exceptional dual column. This completes the conditional human lift derivation at both actual interfaces.

## 4. Rejected routes / actual verification

- Taking τ=t rather than g t in the returned matrix loses a factor of g in (109.2).
- Dropping the quadratic Gram term violates unitarity even in rank one with a nonisotropic u.
- Taking an arbitrary rational half in place of the native integral trace-one element is not an integral construction at dyadic primes.
- Inverting the class basis in the wrong direction loses (109.3); class basis need not be integral.
- Checking only G integral does not by itself prove integral inverse over Ô E; unimodularity supplies it.
- An independent choice of τ at each place does not give the rational class element.
- A diagonal skew coordinate cannot be set freely for nonzero l without handling the quadratic term and source column exception.
- Neither p injectivity nor positivity of Q is needed, so do not add either hypothesis.

Executed local exact SymPy regressions (not Lean): 36 positive block cases over Q(sqrt(-3)), using integral trace-one t=(1+i sqrt(3))/2, rank/middle pairs (1,1),(2,0),(2,1),(3,2), p lists [0],[r-1],[0,r-1], g in {1,2,5}, seed 109. For each p construct u with entries random a+b t, a,b integers in [-1,1], except dual rows with index ≤max(p) set to zero; choose s=T-T* with T from same generator. J has e/dual cross identities and middle diag(I_k,-1). Assert exact symbolic M+M*+g xQx*=0, M J M*-xQx*=0, G*JG-J=0 and all prohibited flag entries of G-I zero. All 36 cases passed. Two exact negative controls at g=2, J=[[0,0,1],[0,1,0],[1,0,0]], x=e_0, u=e_1, s=0, using coefficient t or 0 instead of 2t, both violated G*JG=J as expected. These are field-algebra controls, NOT a test of actual adelic class data, native Lean compilation, full RH replay or URT performance. The proof above is universal under stated premises; finite controls are corroboration only. No protected workflows, physical gates, live spine, other lanes or schedules modified.

RESUME HERE: audit the retained coordinate-Haar supplier measurePreserving_freeEntries_besselHaar in Lib/DiscreteSeries/Bessel/RealMeasures.lean 192–211 and its use in UnipotentCovolume.lean; specifically identify the triangular free-coordinate Jacobian and diagonal skew normalization rather than assume a product Haar measure.

HANDOFF TO integration/audit: combine (109.1)–(109.4) with RUN108 and RUN107; the Eichler construction is now human-derived conditional on native trace-one, class Gram and principal-level primitives. No root B2 closure, native replacement replay or global dependency retirement.
