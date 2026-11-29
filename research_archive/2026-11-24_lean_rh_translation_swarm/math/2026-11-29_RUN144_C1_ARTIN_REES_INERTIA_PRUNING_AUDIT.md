# RUN144 — C1 Artin–Rees graph and two-stage inertia pruning at `ribet_columns`

**Status:** SOURCE-MATCHED caller audit; finite set/graph regression executed; no Lean replay.  
**Compact pin:** `72fead102f663d5c7a407964a13dc0cf9d977207`.  
**Primary caller:** `New/Selmer/RibetElement.lean` 139–210, blob `188eeb68d437bfa58bcc30042d4eee66c2111e18`.  
**Credit:** Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the formal source; Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex, for this reconstruction.

## Result

There is no missing graph-existence lemma between the first-order relation module and the Selmer class at this caller. The source already constructs the required invariant graph by Artin–Rees and uses its injective first projection for exactly two purposes: inertia vanishing and local constancy. The caller then removes the non-`ℓ` auxiliary places and the triangle places in two distinct `IsNewPlaces.mem_selmerModule_of_tame_eq_zero` calls. The first genuinely surviving local obligation is the `hasTriangleCost_tateTwist` length premise, not another graph or trace-ideal construction.

This run followed three local branches. Repeating the conjugate trace correction was rejected because RUN143 already fixes that interface. Replacing the Artin–Rees graph was rejected because the existing theorem has the exact quotient modulus and action required by `mem_selmerModule_iff`. The selected branch traces the two changes of allowed ramification and isolates the still-live length theorem.

## 1. What the Artin–Rees graph proves

In `BlocksAndCocycles.lean` 19–37, for

\[
c\in\operatorname{obeyingCocycles}(u,\rho,b),
\]

`exists_graph_subrepresentation` gives an exponent `k`, a `G`-stable subrepresentation

\[
Y\subseteq \left(\prod_x O^{\sigma\times\sigma}\right)\times O^d/(b),
\]

and an injective first projection such that

\[
((u(g)-1)+b^k v,\ c(g))\in Y
\qquad(g\in G,\ v\in\prod_x O^{\sigma\times\sigma}).
\]

The inputs are the existing Noetherian coefficient ring, finite family of representations, group action, `[NeZero b]`, and the full `obeyingCocycles` relation. Continuity and ramification are not smuggled into this existence theorem.

`obeyingCocycles.mem_selmerModule` in `RibetElement.lean` 42–50 uses the graph as follows.

- Equivariance of `Y`, followed by injectivity of its first projection, gives the `ρ`-cocycle identity/action field.
- If `g` lies in `inertiaAbove Sᶜ`, the separate hypothesis `u_x(g)=1` makes the first coordinate of `((u(g)-1),c(g))` zero; comparison with the zero vector in `Y` forces `c(g)=0`.
- Continuity of every reduced matrix `u_x mod (b^k)` gives an open neighbourhood on which `u(h)-u(g)=b^k w`. The two graph points for `(h,0)` and `(g,w)` have equal first coordinates, so injectivity gives `c(h)=c(g)`. This is exactly local constancy.
- Membership in `obeying L _` is passed unchanged as the local-relation field.

These are precisely the four fields of `mem_selmerModule_iff` (`SelmerMembership.lean` 17–19). No finite-residue-field premise, freeness of the quotient, or new inverse matrix appears.

## 2. Exact allowed-ramification flow in `ribet_columns`

Let

\[
P=\operatorname{placesDividing}(E,\ell),\quad
G_0=\operatorname{placesAboveG}(D),\quad
W=\operatorname{range}(w),
\]

and write `cl` for conjugation closure. The labelled-column hypothesis has level `cl(Q) ∪ cl(W)`. Consequently `IsColumn.eq_one_of_mem_inertiaAbove`, transported to the lattice `u'` by `hL`, gives the exact `U` used at line 170:

\[
u'_x(g)=1\quad\text{for }g\in\operatorname{inertiaAbove}
\bigl(P\cup G_0\cup\operatorname{cl}(Q)\cup\operatorname{cl}(W)\bigr)^c.
\]

Thus `obeyingCocycles.mem_selmerModule hC U` initially permits ramification only in that union. Define

\[
G_1=G_0\setminus P,
\qquad z=\sigma\oplus
  (v\in G_1\mapsto\text{the chosen tame generator above }v).
\]

Lines 139–142 prove `N : IsNewPlaces 0 (Q ⊕ G₁) z 1`; line 141 also proves that both `withConjInv z` copies lie in the required inertia group. The premise `(H c k).2.1` from `ribet_first_order` vanishes on every such copy. Therefore the first pruning call at lines 208–209 removes `cl(Q)` and all of `G₀` outside `P`, leaving

\[
P\cup\operatorname{cl}(W).
\]

The second pruning is separate. The triangle's `tri.isNewPlaces` and the vanishing required at every `withConjInv τ` remove `cl(W)`, leaving precisely `P`. A proof that vanishes only on the true copy is insufficient: the lemma quantifies over `J × Bool`, and the conjugate place is part of the allowed set being removed.

The finite regression accompanying this note checks the set identity

\[
P\cup G_0\cup\operatorname{cl}(Q)\cup\operatorname{cl}(W)
=
\bigl(P\cup\operatorname{cl}(W)\bigr)
 \cup\operatorname{cl}\bigl(Q\cup(G_0\setminus P)\bigr)
\]

for conjugation-stable `P,G₀`, and includes negative controls omitting `G₀\setminus P` or a conjugate copy. This models only the place bookkeeping; the formal group/cohomology argument remains the cited Lean source.

## 3. The first surviving local theorem

After the two pruning calls, the graph and ramification fields are complete. The next nonformalized human obligation on this branch is the exact premise of `hasTriangleCost_tateTwist` (`TateTwistSteps.lean` 28–34). For every `e : Fin t` and submodule `Z`, one needs

\[
Z\leq \operatorname{Selmer}
 \left(O(-e),\ P\cup\operatorname{cl}(W),\ \varnothing,\ O/(\ell^\nu)\right),
\]

the original coboundary-annihilation hypothesis

\[
\forall c\in Z\ \forall m,
 \bigl[c(g)=(\operatorname{cycInv}(g)^e-1)m\ \forall g\bigr]
 \Longrightarrow
 (\operatorname{cycInv}(\gamma)^e-1)c(g)=0\ \forall g,
\]

and the length inequality

\[
\operatorname{relLength}\!\left(Z,
 \operatorname{obeying}(\operatorname{crysRels}(O(-e)))\right)
+\operatorname{length}_O\operatorname{shaOdd}(\ell,E,O,e,\nu)
\le b.
\tag{C1-local}
\]

At `ribet_columns` 204–210, the Selmer inclusion is exactly what the two pruning calls establish; the coboundary clause is `(H c k).2.2`; and `(C1-local)` is supplied by monotonicity into the existing `SelmerLengthLe` witness together with `exists_length_shaOdd_le` and the crystalline loss bound. Hence the graph/inertia seam itself is closed in the pinned source, while the independent human reconstruction of those quantitative Selmer/crystalline and odd-Sha suppliers remains OPEN. Do not list an additional Artin–Rees or conjugate-trace gap.

## Editor-ready replacement

The first-order relation module enters Selmer through the existing Artin–Rees invariant graph: injectivity of its first projection gives the cocycle action, forces inertia values to vanish when every `u'_x(g)=1`, and turns equality modulo `b^k` on an open neighbourhood into local constancy. The initial allowed set is `P ∪ placesAboveG(D) ∪ cl(Q) ∪ cl(range w)`. Vanishing on both conjugate copies of the auxiliary generators removes `cl(Q)` and `placesAboveG(D)\P`; vanishing on both copies of the triangle generators then removes `cl(range w)`, leaving only `P`. The surviving input is not graph existence but the exact local bound `(C1-local)`, supplied in the source by `SelmerLengthLe`, crystalline loss, and the odd-Sha length estimate; these quantitative suppliers remain OPEN in the independent human reconstruction.

## Verification

Run:

```bash
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run144_c1_artin_rees_inertia.py \
  --compact-src /path/to/grh-compact/src
```

The script checks seven exact source blobs and 35 literal anchors, exhaustively checks the place-set identity on a four-place involutive model, and checks the two injective-projection consequences on finite graph data. This is not Lean execution and does not prove the quantitative length bound, RH, or any dependency deletion.

## RESUME HERE

Editor/integration should replace any separate “Artin–Rees graph gap” or undifferentiated “inertia removal gap” by the editor-ready paragraph, then keep exactly `(C1-local)` and its named quantitative suppliers OPEN at the existing C1 paragraph.
