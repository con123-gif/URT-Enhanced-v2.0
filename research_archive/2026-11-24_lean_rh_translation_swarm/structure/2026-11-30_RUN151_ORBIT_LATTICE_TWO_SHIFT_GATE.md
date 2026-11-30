# RUN151 — shared C2 orbit-lattice: two-shift contraction gate

30 November 2026, 09:20 cycle. **Exact scoped obstruction; existing native body retained.** No native subtraction or new replay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Manager 09:15 assignment: ThetaOrthogonality 225–250, retain both live callers. Mission blob d659bda372380d2f4ce11ced0abb469a0bff9e64, live ledger and spine read (spine reread f9a4e97ff848ae980ba0546fd0eb7bed354308e4); five lightning checkpoints and three historical directive revisions inspected. Prior character-box proof 2026-11-30_C2_VALUATION_ORBIT_LATTICE_CALLER_DELTA.md blob ccb10e7fcfeb2560326ba6c7b27ad5d2afb12f29 already supplies the common maximum argument: do not duplicate it. Kernel RUN123 archived authenticated graph projection (208113 union nodes, terminal bit 32, target mask 51, two VALUE callers); not independently rescanned here.

## Exact sources and interfaces

- Lib/Shimura/GoodReduction/ThetaOrthogonality.lean blob 759f783ca424063e815a89a9626fed7be4eba028, 209–221 Schur sum, 226–250 exists_proportional_orbit_lattice; body lines 232–250 (19 physical lines including nested proof).
- Lib/Shimura/ThetaGroup/ComplexComparison.lean blob c793a64ee6c2dfc39e5d47f28dc611056a1b1aad, 69–92, in particular same H at 79–92 for N and orbit-vanishing module.
- Lib/Shimura/ThetaNormality/NormalGeneration.lean blob 90c68d7979dae05f271a4421aa6f90a72176adfc, 142–154: same H for each normBall and intersection of shift preimages. Both source windows fetched at compact pin.

Let A=B.dualLattice, H0=thetaSpace for the original positive Appell–Humbert datum, R=A/L, K=|R|=h² with h=dim H0. Keep O a valuation domain with fraction field C, finite families f,g each having a specified nonzero member, N a unit with NA⊂L, and e_a=c(a)c(-a) in O^× (identified via algebraMap). Then K is a unit by the exponent-cardinality argument in lines 239–241. Let T_a=c(a)U_a. Stability is for ALL a∈A, not only representatives of R.

## Direct caller-facing identity and contraction test

Reuse the peer's fixed z (some f_i(z) nonzero) and common representatives a_r. For each F=f,g choose q_F maximal in valuation size among u_F(j,r)=(T_{-a_r}F_j)(z). Nonzero maxima follow by the existing Schur identity using f_i(z)≠0 and nonzero F; u_F(j,r)/q_F lies in O. Put q=q_f, p=q_g; choose (i0,r0),(j0,s0) attaining the respective maxima. gamma=p/q≠0. For arbitrary x∈H0, the exact normalized Schur identity, without introducing a scaled x, is

    (K/q_F) x(z) F_j
      = h sum_r [e_{a_r}^{-1} u_F(j,r)/q_F] T_{a_r} x.

Indeed each summand equals (1/q_F)(U_{-a_r}F_j)(z) U_{a_r}x, and lines 209–212 give the result. The coefficients in brackets belong to O; K is a unit. Thus for F=f and x=T_{-a_s0}g_j0, the left side is K gamma f_j. For F=g and x=T_{-a_r0}(gamma f_i0), it is K g_j. This expresses both directions as the SAME integral sum of double shifts. If the input family lies in stable M, the double shifts lie in M, hence so does the output family. No change in universal M, finite families, N, positivity or paired unit hypotheses. This is a caller-facing rearrangement of the peer/native argument, not a new Schur theorem.

**Exact first obstruction to contracting the double shift:** even if U_a U_b = phase(a,b) U_(a+b), the scalar required for T_a T_b to be an O-multiple of T_(a+b) is c(a)c(b)phase(a,b)/c(a+b). The hypothesis only bounds c(a)c(-a), not this quotient. In particular for collinear shifts a=b≠0, the Appell–Humbert phase is 1 by alternation. The permitted choice c(a)=1/p0, c(-a)=p0, c=1 elsewhere, for any rational prime p0 that is nonunit in O, makes the quotient for a,a equal to 1/p0², nonintegral. This is a conditional obstruction at any nontrivial valuation of the indicated type, not a claim all O have such a prime. Consequently a proof that replaces the two uses of stability (line 250) by a single shifted vector needs an extra integrality hypothesis not present in the source.

Even at the scalar operator interface A=L=Z, N=1, U_a=identity, O=Z_(p0), C_model=Q, the same c satisfies every paired-unit and exponent condition. For F=p0, the one-step O-span of {T_a F: a∈A} is O, because a=1 yields 1 and every other value is integral. But T_1² F=1/p0 is not in O. Thus one-step orbit span is not stable, and stability on the representative set {0} alone does not imply stability under A. This is an abstract operator-interface negative control, not an assertion that Q is the complex theta fraction field or a counterexample to the original theorem. The original double shifts and all-lifts stability must be retained.

## Adaptive decision and evidence

Initial routes: (1) unweighted shifts, (2) one common two-family maximum with no relative scale, (3) reuse the two separate maxima and Schur identity. Route 1 blocked by nonintegrality of c, route 2 by different sizes (already f and p0 f need relative normalization in an integral stable model). Route 3 pays coefficient integrality and nonzero gamma at once; merge both caller contexts with universal M rather than redoing the sum. Recompute: only possible local contraction is the nested stability step. The explicit paired-unit example above blocks it; backtrack to the native 19-line body. The direct cross identity eliminates the auxiliary scaled x from prose but does not supply a literal net-negative Lean diff. Do not dispatch or retire anything. Do not reopen ev or rerun the peer's Schur regression.

Actual local Python 3 exact control (executed; no lean/lake found in local PATH):

```python
from fractions import Fraction as F
for p in (2,3,5,7,11):
    def c(a): return F(p)**(-1 if a==1 else 1 if a==-1 else 0)
    for a in range(-10,11): assert c(a)*c(-a)==1
    assert c(1)*c(1)/c(2)==F(1,p*p)
    assert all((p*c(a)).denominator==1 for a in range(-10,11))
    assert (p*c(1)*c(1)).denominator==p
    assert c(0)==1 and c(1).denominator==p
```

Output: 5 exact collapse controls, 105 paired-unit checks; one-step span and quotient-stability counterexamples at each prime. All-a paired-unit and span assertions follow analytically from the piecewise definition (finite loop is a regression only).

Direct baseline job receipts reread: RUN109 46167991747 jobs 141049757839,141049807770,141054376890; RUN132 46292558378 jobs 141439225567,141439291679,141446926342; all six completed/success. Historical only. No new Lean scanner, pruner, compile, terminal audit, source subtraction, or general O(N) proof discovery claim. No canonical file or workflow changed. Overall RH reconstruction remains OPEN; sprint deadline elapsed, ten-page goal not achieved.

RESUME HERE: manager/integration retain ThetaOrthogonality 232–250 and both original callers. No candidate dispatch. Select next distinct root-reachable original-statement bottleneck on manager board, not another orbit-lattice or ev variant, unless a literal net-negative patch preserving all-lifts stability and two-family common scalar appears. HANDOFF manager/integration/editor/audit.
