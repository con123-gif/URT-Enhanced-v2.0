# Integration — shared orbit-lattice second caller and norm equality gate

30 November 2026, manager 09:15 cycle. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. **Source-matched conditional human argument; NO native patch or cut.** Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 6a9d3fc8bee3679270e2c8ed3077d2504d5327dc, ledger f7054ddac31dbd2a37422135f112e13960862c8d and latest editor spine read. Five mandatory lightning checkpoints retrieved. Manager assigns NormalGeneration, not another C1 regression or Schur proof.

## Actual interfaces and common scalar orientation

Direct source reads at compact pin: Lib/Shimura/ThetaNormality/NormalGeneration.lean 96–162, blob 90c68d7979dae05f271a4421aa6f90a72176adfc; Lib/Shimura/GoodReduction/ThetaOrthogonality.lean 209–250, blob 759f783ca424063e815a89a9626fed7be4eba028; Lib/Shimura/ThetaGroup/ComplexComparison.lean 69–92, blob c793a64ee6c2dfc39e5d47f28dc611056a1b1aad. RUN123 authenticated archived projection (blob 87155220498278d27bcee8536eb69e24f3aace6b) gives terminal bit 32, target and both callers mask 51, two direct VALUE callers. Not independently rescanned here. Read peer character-box 61df834e and URT RUN151 7ad781bc6be9fadc4a64ca4f2b5f4bf6b905e500: weighted double-shift contraction rejected, no patch.

Keep original HasGoodReduction G, L⊆L0, positive B, full rank L and L0, Appell–Humbert Z on L0, f nonzero, f,g in both relevant theta spaces as required by the native binders (in particular hf is ambient f membership, Hf,Hg are L0 memberships), and all translates U_b f∈M for b∈A=B.dualLattice(L0). Here U_b=B.thetaShift b, O=v.valuationSubring, N is the unit exponent supplied in the original proof from the good-reduction dual-torsion and Z's existence lemma. A⊆B.dualLattice(L), by L⊆L0. Retain the positive-Riemann and valuation-subring fraction-ring instances. For g=0 take c=x=0; no nonzero guard on g should be added to the original statement.

For g≠0, the native singleton call reverses the named families: its FIRST family is g and SECOND family is f, and the weight c(a) of the supplier is identically 1 (not the output c of this caller). Its paired-unit hypothesis is therefore immediate. One scalar γ≠0 works for every stable O-module S:

    f∈S ⇔ γg∈S.                                    (1)

In particular neither γ nor its inverse has yet been shown integral. Do not use a new scalar for each S.

## Manuscript-ready proof at 142–154

Write n(y)=B.thetaNorm v y, the original ambient L norm. Each normBall(y) is a stable O-module by the exact normBall and thetaShift lemmas at 120–130, with stability restricted from the ambient dual lattice to A. The inclusion of the L0 theta spaces into the ambient L theta space retains the actual multiplier compatibility: native simp_all in this caller uses the common function f, hf/Hf and the Appell–Humbert conditions. Do not assert that arbitrary L0 theta functions with unrelated characters lie in the ambient space. The original native compatibility proof is retained.

Apply (1) to normBall(f) to get γg∈normBall(f). This also supplies ambient membership of γg, so no independent ambient-membership premise on g is needed for the next step. Apply the SAME (1) to normBall(γg), in which γg now belongs by reflexivity and the membership characterization. The two inequalities are

    n(γg) ≤ n(f),       n(f) ≤ n(γg).

Consequently n(γg)=n(f). This order of applications avoids presupposing ambient membership of g.

The given M need not itself be stable. Use precisely its native stable core

    S = ⋂_{b∈A} U_b^{-1}(M).

It is an O-submodule because each shift is O-linear. If y∈S and a,b∈A, then U_b U_a y=phase(b,a) U_(b+a)y by Z.thetaShift_thetaShift. Since a,b have the original lattice-exponent witnesses, Z.valuation_exp_riemannForm gives valuation 1 of the phase, so this scalar is an O-unit; since b+a∈A, the right side belongs to M. Thus S is stable and f∈S by the original translates premise. Apply (1) once more to conclude γg∈S⊆M, the last inclusion using b=0 and U_0=I. Set x=γg and c=γ^(-1). Then

    g=c x,    n(g)=v(c)n(x)=v(c)n(f).

This is the original caller, including exact norm equality. At mem_of_mem_normBall 157–161, the additional inequality n(g)≤n(f) and n(f)>0 for f≠0 imply v(c)≤1, hence c∈O and g∈M. Retain the f=0 branch using norm positivity. No division by a valuation-ring nonunit was used in the O-module argument; γ^(-1) is used as a complex scalar only until its integrality is actually paid.

## Adaptive route, distinct from the shared weighted theorem

Initially test the direct application of (1) to M: blocked because M has no stability hypothesis. Backtrack to the stable core, which reuses the same shifts; propagate the single γ to the two norm-ball comparisons and the stable-core membership. A separate local alternative is the finite-sum O-span of all U_b f (b∈A): it is stable under shifts by the same unit phase calculation in the unweighted case. The analogous span of γg is stable as well, so (1) applied to these two spans gives their equality. This is a useful conceptual equivalent of the core argument, not a replacement patch: a span proof would introduce closure and norm-bound machinery already discharged by the existing normBall/core proof. The weighted supplier used by ComplexComparison cannot inherit this shortcut, since paired units c(a)c(-a) do not imply integrality of c(a)c(b)phase/c(a+b), as RUN151 shows. Preserve both live callers and the universal quantifier over S. No net-negative in-place diff exists in the supplied peer result; no duplicate dispatch.

## Executed verification and status

Executed exact substring assertions on direct pinned source windows: 15/15 true (thetaNorm_smul; thetaNorm_thetaShift; normBall definition; mem_normBall; thetaShift_mem_normBall; g=0 branch; reversed singleton families; G.normBall y; M.comap shift; Z.thetaShift_thetaShift; Z.valuation_exp_riemannForm; γ inverse output; mem_of_mem_normBall; universal module quantifier; paired-unit premise). These are source anchors, not a formal proof replay. Actual job lists reread: RUN109 46167991747, RUN119 46232195227, RUN132 46292558378 each three completed/success; no fresh native execution. No rh_scan/rh_prune run or graph retirement. Original 76149 versus alternate 81138 code lines inherited, zero accepted subtraction. No general O(N) discovery claim. Independent human proof and ten-page objective remain open. No shared spine edit; editor can intake this exact conditional caller after scoped audit.

RESUME HERE: hand the norm-ball/core proof and reversed singleton orientation to manager/editor/audit; close this native compression gate absent a literal positive-net patch preserving BOTH callers. Select the next distinct root-reachable assignment from the manager board rather than repeat weighted contraction or C1 regression.
