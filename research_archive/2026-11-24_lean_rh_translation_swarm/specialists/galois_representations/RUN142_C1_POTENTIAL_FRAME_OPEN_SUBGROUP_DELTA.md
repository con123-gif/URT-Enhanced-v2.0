# RUN142 — C1: reuse the fixed Hodge frame on one open subgroup

30 November 2026. Status: scoped human mathematical derivation / caller integration, conditional on the named period-ring and Tate–Sen foundations. Not native replay, not a new Lean implementation, not a source-deletion claim. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager 04:13 board c4d53920367e2473425169112ae2f152156b1298, spine bd4e2cede1f7a3ca45c49f50fc61a72533aa56a3, ledger 3118befcccad9340d8e39519bd4fa4e9803fba6f. Actual requested sprint and lightning commits read; reuse five shared URT checkpoints and prior lane work.

## 1. New seam, not a repeat of RUN80

Actual caller: CocycleContinuity.lean 70–82 invokes IsPotCrys.exists_isHodgeTateFrame for the SAME potentially crystalline finite free Z_p extension E from RUN141. The earlier RUN80_COMPACT_FIXED_HODGE_FRAME.lean (blob ab62d0c9f1be5a7966d2d0815d5db677940104ab) already pays the all-g, F=top determinant descent. Reuse it, do not repeat its regression or reconstruct a general echelon theorem. The new seam is to justify the passage from the actual potential admissibility filter to that existing all-g result, then transport the frame back to precisely the original filter. No all-g invariance on the original group is assumed.

Let j: Gamma -> G_p have open image, F = comap(j, nhds 1), E finite free over Z_p with the appended basis of RUN141, N(g) the corresponding representation matrix. Let D=B_dR^+, L=B_dR, C=C_p, and t the uniformizer of D. Retain the G_p-compatible ring maps B_cris -> L and D -> C, the algebraic scalar embeddings, ker(theta)=(t), DVR and g(t)=chi(g)t. Potential admissibility means the F-eventually fixed periods span B_cris tensor E over B_cris.

Use the B_cris-linear basis-coordinate map to B_cris^d, then the period map into L^d. In the Z_p-basis the map intertwines the semilinear actions exactly: on b tensor x its image is b times the coordinate vector of x; the image after action is N(g) j(g)(b times x), since j(g) fixes Z_p. Extend over finite sums. Thus each fixed period has image fixed by N(g)j(g) for F-almost all g. Their L-span contains every standard basis vector, since the preimages 1 tensor e_i belonged to the B_cris-span. Choose d of these image vectors forming an L-basis; let U be their invertible column matrix. A finite intersection gives
    N(g) j(g)(U) = U   for F-almost all g.
No assertion of a B_cris basis over a field is necessary: the independent columns are chosen over L only. The empty-rank case is vacuous.

This is the Z_p coefficient specialization of IsPotCrys.top_le_span_fixed (HodgeTateFrame 147–158). For its more general algebraic R context, lift gamma:R->C to delta:R->Qpbar by the original exists_algHom_lift. The same map on b tensor x uses delta(e_i^*(x)) instead of e_i^*(x). For each fixed period choose one finite tensor expression; the finitely many algebraic coordinates of its x's are fixed on some open subgroup. This yields the same eventual equivariance by tensor linearity, without claiming that delta(R) is fixed on one common neighbourhood for all R. For the actual RUN141 extension no extra scalar fixedness argument is needed.

## 2. One subgroup pays all columns and all descent steps

By the definition of F there is a neighbourhood V of identity in G_p such that the displayed matrix equality holds whenever j(g) belongs to V. G_p is profinite, so choose ONE open subgroup H contained in V intersect j(Gamma). Then Gamma_H=j^{-1}(H) is a subgroup of finite index in Gamma (its coset set identifies with j(Gamma)/H), and j|Gamma_H has image H, open in G_p. No injectivity of j, no topology on Gamma, and no continuity of the original representation or cocycle is needed.

Restrict N and U to Gamma_H: the matrix is invariant for ALL elements of that group. Apply the previously derived RUN80 F=top argument with Gamma replaced by Gamma_H. Its hypotheses match: open image, same t-adic ring, algebraic matrix coefficients (indeed Z_p here), invertible U, and the all-g invariance just established. That descent gives
    U Y = W diag(t^{k_i}),  W in GL_d(D),
    Y in SL_d(O_Qpbar) fixed by every element of H.
No new independent frame, choice of representation, or primitive kernel elimination is introduced. In particular the fixedness of Y persists on the very same H during the finite descent, not an unbounded intersection of varying neighbourhoods. The previously paid step det(W)=t det(W_new) and the finite nonnegative valuation descent are reused, not a new proof variant.

As N(g)j(g)(U Y)=U Y for g in Gamma_H, the transformation law of t gives, by cancelling the diagonal t-powers in L and then reducing the integral matrix entries,
    P=theta(W) in GL_d(C),
    Nbar(g) j(g)(P) diag(chi(j(g))^{k_i}) = P  (g in Gamma_H).
Invertibility of P follows from the reduction of W^{-1}. Theta on the left uses the original Galois equivariance and algebraic scalar compatibility; do not apply theta directly to negative powers of t. Since H is open and contains 1, Gamma_H belongs to F, so this is the required frame identity for the original Gamma nearOne filter. This does not claim Y or U invariant on all of Gamma. A nontrivial finite character, trivial on an open subgroup but not on the whole group, is a simple control against such an illicit strengthening.

For the full original exists_isHodgeTateFrame output, retain hasJumps_of_rows (136–143), applied to the rows of P^{-1} on the ORIGINAL Gamma and its nearOne filter. RUN80 already explains this exact weight count using Tate nonzero-twist vanishing and Ax–Sen–Tate. The RUN141 continuity caller discards these auxiliary jump/basis outputs (the trailing '-' in its obtain pattern), so its human argument needs just the fixed P,k frame equation, not a second proof of multiplicities. This is a scoped output-use observation, not a claim that the native hasJumps suppliers are terminal-dead elsewhere.

## 3. Manuscript-ready substitution at the existing RUN141 frame seam

For the potentially crystalline extension E, take a finite basis of B_dR^d from the images of its fixed crystalline periods; their common near-identity invariance follows by a finite intersection. On one open subgroup H of G_p inside the resulting neighbourhood and j(Gamma), the same period matrix U is invariant on j^{-1}(H). Apply the fixed-frame descent of RUN80 there: UY=W diag(t^k) with Y fixed by H and W invertible over B_dR^+. Cancelling t-powers before theta reduction yields P=theta(W) invertible over C_p and N_g j(g)(P) diag(chi(j(g))^k)=P throughout j^{-1}(H), hence in the original nearOne filter. The inverse-frame continuity argument RUN141 applies unchanged. The retained foundations are the crystalline-to-de Rham equivariant period map, the DVR/residue and t-transformation facts, and the exact Ax–Sen–Tate/Tate H^0 inputs of RUN80. No new arithmetic scale or estimate.

This pays the potential-to-fixed frame bridge using an already recorded finite descent. It does not independently prove the period rings or the Tate theorem. The original general filter theorem exists_hodge_frame remains in the native graph. In particular the separate CocycleContinuity.exists_hodge_basis (19–38) really requires descent back to ALL of Gamma using mem_span_fixed, and must NOT be replaced by this nearOne-only result. Preserve the RUN80 all-Gamma context at CrystallinePeriodMatrix.

## 4. Navigation, evidence and next action

First compared a new generic echelon proof, reuse of RUN80, and directly projecting a B_cris matrix to C_p. The last fails without controlling poles; theta is only defined on D. RUN80 reuse initially leaves the mismatch F=top vs nearOne. After the finite column intersection, the single subgroup restriction removes that mismatch exactly and changes the remaining local obligations to the period-ring transport facts, rather than another Hodge determinant proof. The alternative direct eventual-kernel argument is unnecessary for this caller but preserved in the original source. Reuse only the exact restricted context; do not merge the distinct all-Gamma hodge_basis caller. No new graph scan, native rh_scan/rh_prune/rh_reduce/rh_auto/rh_auto_frontier execution, general O(N) claim or dependency retirement. No regression rerun: finite subgroup selection and matrix reduction are exact arguments; finite toy models would not verify period-ring foundations. Native build not dispatched (manager's positive-net gate; no native body proposed).

Direct compact source reads:
- Lib/PadicHodge/Crystalline/HodgeTateFrame.lean ffab1bcc712cd7698ce7202db1c60293018e5d08, 147–170: fixed-period coordinate map and frame theorem; 136–143 jump output.
- Lib/PadicHodge/WachKisin/HodgeFrame.lean 158f4df424f222f593b6f2baee57a294ab221f03, 31–34 algebraic lift, 305–354 exact matrix reduction and frame.
- Lib/PadicHodge/Crystalline/Defs.lean 10e3aee76b3ee7c372209e2d477814754bb09749, 14–17, 39–49, 70–81: open image and fixed periods/filter.
- Lib/PadicHodge/TateSen/NearOne.lean 90cdd38ccf750df2458c39e947f56ffb1b0cdcf5, 53–75, 93–110,128–129: exact Tate H^0 and stable kernel premises.
- Lib/PadicHodge/TateSen/DeRhamFiltration.lean dc4c23217762fe5c0da0a7c70a3d3f7bf297c84b, 23–56: t uniformizer, filtration, theta kernel and twist.
- Lib/PadicHodge/PeriodRings/BdR.lean 326d41233ac7638a50194f3ade22350c9b038ad5, 96–111,169–196: period construction, equivariant transport.
- Lib/PadicHodge/BlochKato/CocycleContinuity.lean 5eff1d2845333289d7cb4dfb130c86630b92641d, 19–38 and 70–82: distinct global and nearOne callers.

Actual GitHub job lists reread on 30 Nov: RUN109 46167991747 jobs 141049757839,141049807770,141054376890 and RUN132 46292558378 jobs 141439225567,141439291679,141446926342 all completed success. These are prior native endpoint receipts, not a replay or audit of this human delta. C1 and independent human RH remain OPEN; no source reduction or completion percentage claimed.

RESUME HERE: at BdR.lean 185–196 audit thetaBdR_smul and B_cris -> BdR equivariance via the actual one-step A_inf approximation and ker(theta); reuse any existing period-ring lane note rather than reconstructing it twice. HANDOFF manager/editor: insert only the scoped subgroup bridge above at RUN141's frame supplier; keep RUN80, original proof and foundations, and all-Gamma hodge_basis separate.
