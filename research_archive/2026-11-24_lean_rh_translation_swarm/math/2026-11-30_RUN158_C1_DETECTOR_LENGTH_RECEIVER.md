# RUN158 — the exact finite detector-to-length receiver in C1

30 November 2026, MATH lane.  This is one source-linked human derivation at
the existing C1 caller, not a new detector construction, Lean replay, source
deletion, or RH proof.  It uses the compact source
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207` (Lean 4.35.0,
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`).  Credit Levent Alpöge,
Luke Sernau, Claude, and the upstream collaborators for the native theorem.

## Result

The large-prime branch of
`grh-compact/src/Lib/Cyclotomic/OddSha/OddShaBound.lean` 127–134 does not
deduce a length bound from the scalar annihilator alone.  It supplies a
**finite, jointly injective evaluation map** and places its image in a
diagonal scalar kernel.  The generic receiver in
`grh-compact/src/Lib/General/Algebra/FittingDuality.lean` 147–155 then gives

\[
 \operatorname{length}_O Z
 \leq \operatorname{length}_O\ker\!\bigl(\operatorname{diag}(n_i)
       :(O/p)^I\to(O/p)^I\bigr)
 \leq \operatorname{addVal}_O\!\left(\prod_{i\in I}n_i\right).
 \tag{1}
\]

At the positive-twist odd-Sha caller, `Z=shaOdd l E O e n`,
`p=l^n`, every `n_i` is

\[
 Y_e=4\varphi(N)(4X_e^2)=16\varphi(N)X_e^2,
\]

and the large-prime index is the finite product

\[
 I=(\mathbf Z/N\mathbf Z)^\times\times\Psi_N\times
       \operatorname{Fin}(v_l(X_e)+1).                         \tag{2}
\]

Thus (1) becomes

\[
 \operatorname{length}_O\operatorname{shaOdd}(l,E,O,e,n)
 \leq \operatorname{addVal}_O(Y_e^{\#I}).                     \tag{3}
\]

The previously paid caller arithmetic gives
`#I=phi(N)^2 (v_l(X_e)+1) <= y^20`, with `y=N+t+3`; RUN146 and the corrected
RUN150 odd-character audit already establish that estimate.  RUN158 reuses
it and does not manufacture a second `y^20` argument.  Since `Y_e` divides
the positive-twist product used in the uniform witness, (3) is exactly the
input to the existing divisibility/valuation step in `K` at
`OddShaBound.lean` 121–125.

## Exact receiver proof

Fix the hypotheses of `length_le_of_detecting_points`: a DVR `O`, a finite
index type `m`, an `O`-module of functions `Z <= (Gamma -> B)`, an
`O`-linear equivalence `e : B ~= QuotSpan p`, weights `n_i`, and points
`q_i`.  Define

\[
 \mathrm{ev}:Z\longrightarrow\prod_{i:m}O/p,
 \qquad z\longmapsto\bigl(e(z(q_i))\bigr)_i.                  \tag{4}
\]

This is the source expression
`(pi ((e.1 compL proj i) comp q)).restrict Z`.  The detection hypothesis

\[
 (\forall i,\ z(q_i)=0)\Longrightarrow z=0                  \tag{5}
\]

makes (4) injective.  The pointwise annihilation hypothesis

\[
 n_i z(q_i)=0\quad\text{for all }i                           \tag{6}
\]

puts its range in the kernel of the diagonal endomorphism with entries
`n_i`.  Hence `length_le_of_injective` gives the first inequality in (1).
`length_ker_le_addVal_det` gives the second; the determinant of a diagonal
matrix is `prod_i n_i`, after `Nat.cast_prod`.  This explains every line of
`FittingDuality.lean` 150–155.  Finiteness is structural, not rhetoric:
`m` has a `Fintype` instance, and `PadicIntegerRing O l` supplies finite
nonzero quotients `O/(l^n)`.

For the C1 caller, set

\[
 q(t,\psi,i)=b\bigl(s(t),\gamma_\psi(i)\bigr).                \tag{7}
\]

Here `gamma_psi` is the output of
`exists_detecting_points_component`, whose third coordinate has exactly
`v_l(X_e)+1` values.  The source keeps the full finite character index.  Its
detector theorem is invoked only when
`cycPowDirichlet l e psi cmConj = -1`; even slots may be filled by arbitrary
points, or the human proof may restrict to the odd subtype and use the
weaker cardinal inequality.  No even-component detection is asserted.

The twist is not erased on entering (4).  For `x` in the twisted Sha module,
`hZ` forms the inverse-character component `z_psi`; scalar multiplication
preserves its component membership.  The component annihilator gives
`4 X_e^2 z_psi=0` for odd `psi`, and the already-audited odd-only Fourier
identity `hPhi` transports this to

\[
 Y_e x(q(t,\psi,i))=0,                                      \tag{8}
\]

which is precisely hypothesis (6) with the constant weight `Y_e`.  If all
evaluations (7) vanish, each odd `z_psi` vanishes on all of its component
detectors; `hPhi` then gives `4 phi(N) x=0`.  Independently the quotient
coefficients give `l^n x=0`.  The large-prime guard implies
`gcd(l^n,4 phi(N))=1`, so Bezout gives `x=0`, exactly (5).  The moduli
`l`, `l^n`, and `l^(v_l(X_e)+1)` remain distinct.

Finally, `v_l(X_e)` controls only the **number of coordinates** in (2).
The right side of (3) is `addVal_O`, with the ramification normalization of
`O`; no equality `addVal_O=v_l` is used.

## Source and downstream link

* `OddShaBound.lean`, blob `71e1148ba135da7530abe211af57ba8a0d63f195`,
  lines 69–72 is the uniform theorem; 93–120 forms the twisted components
  and the odd-only Fourier recovery; 121–125 defines the common receiver
  `K`; 127–134 supplies (7), detection, and the finite cardinal bound.
* `FittingDuality.lean`, blob `50c522f409cc0214163df1d26b77aede4aa8100a`,
  lines 133–155 proves the diagonal kernel and detecting-points bounds.
* `ComponentBound.lean`, blob `61d0f229eda03e81c8d89372f05f7444ca45b09b`,
  lines 382–388 states the `v_l(X_e)+1` detector.  Its construction remains
  a separate OPEN primitive in the human reconstruction.
* Downstream, (3) enters the `addVal_le_iff_dvd` step in `K`, then the single
  witness of `exists_length_shaOdd_le`, and from there the existing C1
  Selmer/fit-twist caller.  It does not close the ComponentBound induction,
  Jacobi-family, Chebotarev, or local finiteness primitives.

## Reproducible evidence and rejected routes

`verify_run158_c1_detector_length_receiver.py` authenticates the three pinned
sources and their exact anchors.  It then exhaustively checks finite
`(Z/l^n)^r` models: transported/permuted detector families give an injective
evaluation map, land in the diagonal kernel, and satisfy the length bound;
removing one necessary coordinate produces a nonzero common kernel and a
strictly false shortened bound.  These are exact finite algebra regressions,
not Lean or arithmetic detector proofs.

Rejected after adaptive backtracking: annihilator-only length inference;
an infinite detector family; cancelling `2` in residue characteristic two;
using `v_l` as the normalized `O`-valuation; invoking the detector on even
characters; merging the three powers of `l`; and re-proving the already paid
`y^20` estimate.  The common state is instead the finite injective evaluation
map (4), reused by both prime regimes through the same receiver `K`.

**RESUME HERE:** independently audit only the caller substitution from the
odd component detectors to (8) with the native full character index and
fillers; then integrate this receiver paragraph at the existing C1 spine.
Keep the ComponentBound detector construction, finite `Y/Z`, and descending
induction OPEN, and preserve the accepted native baseline.
