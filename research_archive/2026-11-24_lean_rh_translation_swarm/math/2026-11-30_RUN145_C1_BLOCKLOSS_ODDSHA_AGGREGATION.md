# RUN145 — C1 block-loss, Selmer-length and odd-Sha aggregation

**Status:** SOURCE-MATCHED quantitative caller derivation; finite arithmetic regression executed; no Lean replay.  
**Compact pin:** `72fead102f663d5c7a407964a13dc0cf9d977207`.  
**Caller:** `New/Selmer/RibetElement.lean` 80–114 and 134–223, blob `188eeb68d437bfa58bcc30042d4eee66c2111e18`.  
**Credit:** Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the formal source; Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex, for this reconstruction.

## Result

The quantitative input isolated in RUN144 is not paid independently for every use. At the actual caller, one `sum_blockLoss_le` estimate simultaneously covers the distinguished row block and all `t = V.rankDiff` Tate-character blocks. The row's global `SelmerLengthLe` term is paid once; the single uniform `exists_length_shaOdd_le` witness is paid `t` times, once for each exponent. This yields an exact aggregation seam and prevents both an omitted odd-Sha multiplicity and a duplicated row-Selmer cost.

Adaptive branch choice: a new Artin–Rees or inertia argument was rejected after RUN144; expanding the final `rowBudget` algebra was rejected because that would repeat the existing final-budget proof. The selected least-resistance branch is the shared block-loss junction consumed by both the `hb₀` and `hasTriangleCost_tateTwist` arguments.

## 1. Name the exact losses

Put `t = V.rankDiff` and retain the caller's same coefficient DVR `O'`, family `u'`, row lattice `T π`, and moduli. For the option-indexed block family in `BlocksAndCocycles.lean`, define

\[
B_0=\operatorname{blockLoss}(\operatorname{blockRep}(T\pi,\mathrm{none}),u',m_0),
\]

and, for `e : Fin t`,

\[
B_e=\operatorname{blockLoss}(\operatorname{blockRep}(T\pi,\mathrm{some}(e)),u',\nu).
\]

By `DeterminantBound.lean` 45–48,

\[
B_e=\operatorname{relLength}\!\left(
 \operatorname{obeyingCocycles}(u',O(-e),\ell^\nu),
 \operatorname{obeying}(\operatorname{crysRels}(O(-e)))
\right),
\]

while `B₀` is the identical construction for the row representation modulo `ℓ^m₀`. The caller specializes the modulus function to `none ↦ m₀` and `some e ↦ ν` at lines 219–221. Therefore `sum_blockLoss_le` gives the single bound

\[
\|B_0\|+\sum_{e<t}\|B_e\|
\le 4\,r f\,\operatorname{loss}(D,\ell),
\tag{1}
\]

where `r = card(row block)` and `‖-‖` is `O'.normLength`. The row loss is not a second estimate outside this sum.

## 2. The row term is paid once

Let

\[
S_0=\operatorname{length}_{O'}\!\left(
 \operatorname{Selmer}(T\pi;\ P\cup\operatorname{placesAboveG}(D)\cup\operatorname{cl}(Q),
 \operatorname{crysRels},\ O'/(\ell^{m_0}))
 \cap\ker(\operatorname{ev}_{\gamma\pi})
\right).
\]

`SelmerLengthLe` supplies, after applying `normLength`,

\[
\|S_0\|\le (10fr+1)\operatorname{crudeUnit}(\ell,D).
\tag{2}
\]

At `RibetElement.lean` 186–191, `relLength_add_length_inf` splits the row `obeyingCocycles` length into `B₀` plus the crystalline intersection. Monotonicity, the already-audited Selmer conversion, and triangle-place pruning embed that intersection into the exact Selmer module defining `S₀`. Consequently the `ribet_first_order` hypothesis `hb₀` is bounded by

\[
b_0\le B_0+S_0.
\tag{3}
\]

No copy of `S₀` occurs in a character-block triangle cost.

## 3. The odd-Sha term is uniform but paid `t` times

`exists_length_shaOdd_le` chooses one nonzero integer `X_D` depending on `D.E` and `D.t`, before `ℓ`, `O'`, `e`, or `ν`. The primitive root `ζ` selected at the caller provides its `HasEnoughRootsOfUnity` premise. For every `e : Fin t`,

\[
e<D.t
\]

follows exactly from `e.2.trans_le hJ.t_le`, so the same witness gives

\[
\operatorname{length}_{O'}\operatorname{shaOdd}(\ell,D.E,O',e,\nu)
\le A,
\qquad A=\operatorname{addVal}_{O'}(X_D).
\tag{4}
\]

RUN144 established the needed Selmer inclusion. At lines 204–206, `relLength_mono (H ...).1` supplies the `B_e` part and `(4)` supplies the odd-Sha part of `hasTriangleCost_tateTwist`. Thus its exact usable cost is

\[
b_e=B_e+A.
\tag{5}
\]

Although `X_D` is uniform, `(5)` occurs for every `e`; the total odd-Sha payment is `tA`, not `A`.

## 4. The aggregation equation

Combining `(3)` and `(5)` before applying any coarse bound gives the decisive bookkeeping identity

\[
b_0+\sum_{e<t}b_e
\le
\left(B_0+\sum_{e<t}B_e\right)+S_0+tA.
\tag{6}
\]

After `normLength`, `(1)` and `(2)` yield

\[
\left\|b_0+\sum_{e<t}b_e\right\|
\le
4rf\,\operatorname{loss}(D,\ell)
+(10fr+1)\operatorname{crudeUnit}(\ell,D)
+t\,\operatorname{padicValNat}(\ell,X_D).
\tag{7}
\]

The final caller absorbs the last term using `t ≤ D.t < D.h₂`, `1 ≤ r`, and the much coarser factor `D.h₂^27` already present in `rowBudget`. Equation `(7)` is only the C1 local/odd-Sha seam; the auxiliary-prime, triangle, detector, chosen-group-order, and final `rowBudget` terms at lines 210–223 remain unchanged.

## What remains OPEN

This derivation connects existing source theorems; it does not independently prove either quantitative primitive:

1. `SelmerLengthLe`, namely the normalized bound `(2)` for the row's crystalline Selmer intersection;
2. `exists_length_shaOdd_le`, namely the uniform integer `X_D` and bound `(4)`.

The crystalline block estimate `(1)` is also a deep source theorem whose human reconstruction depends on the local chart, potential crystallinity, jumps, and block-defect estimates. None of these are retired. The corrected ledger entry should say that graph/inertia bookkeeping is complete and that the remaining C1 quantitative primitives are exactly `(1)`, `(2)`, and `(4)`.

## Editor-ready replacement

For the row block write `B₀=blockLoss(Tπ,u',m₀)`, and for each Tate exponent `e<t` write `B_e=blockLoss(O(−e),u',ν)`. The single source estimate is `‖B₀‖+Σ_e‖B_e‖≤4rf·loss`; it already includes the row block. The row first-order length is at most `B₀+S₀`, where `SelmerLengthLe` gives `‖S₀‖≤(10fr+1)crudeUnit`. A single integer `X_D` from `exists_length_shaOdd_le` works for every `e<t` and `ν`, but `hasTriangleCost_tateTwist` pays its valuation once for each exponent: `b_e=B_e+addVal(X_D)`. Hence `b₀+Σ_e b_e≤B₀+Σ_eB_e+S₀+t addVal(X_D)`. The graph and inertia steps add no further cost; the block-defect, SelmerLengthLe, and odd-Sha estimates remain the exact OPEN quantitative suppliers.

## Verification

Run:

```bash
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run145_c1_blockloss_oddsha.py \
  --compact-src /path/to/grh-compact/src
```

The script checks seven exact source blobs and 30 source anchors, then exhaustively checks `(6)` and the required multiplicities on deterministic finite nonnegative models. It is not Lean execution and proves neither the three quantitative primitives nor RH.

## RESUME HERE

Editor/integration should replace any undifferentiated C1 “local length” sentence by the editor-ready paragraph, retaining `(1)`, `(2)`, and `(4)` as three named OPEN suppliers and avoiding a second payment of `S₀` or a single-payment mistake for `X_D`.
