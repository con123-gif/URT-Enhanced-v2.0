# Theta RUN133 — actual ramifying range inclusion into the common-q rank caller
29 November 2026, 16:29 GMT cycle. PARTIAL: human source-matched caller delta; no new native theorem acceptance. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502, directive 6369213f644dce0fd862090490e048b4723ba17e, manager board 455578652bc292b8ed757f2fcc06e302ca2f85a2, ledger 93d8893caf2db0060b130be46702f34240c511c7, spine cc2c47ba6f3eaf6f28ffbf9051330ce7e6a56a19. Five lightning checkpoints directly retrieved; SWARM/HANDOFF/EXPANSION and AGENTS consulted. Assigned rangeY/rangeZ only; no duplicate scalar comparison or repair.

## Actual caller and manuscript paragraph (replace existing factorization sentence in §3, do not add another proof)
Fix the SAME admissible D, V=D.Column, W=D.rows, E=D.ramifyingOp(univ)=D.centralRep.asAlgebraHom(product_(w|pi)(1-[centralGen(w)])), and U=range E=D.ramifiedColumns, with inclusion i:U→V. Write c=D.seesaw.choose.1, the chosen nonzero complex scalar (the seesaw theorem returns a unit). Define the canonical map E_U:V→U by E_U(v)=(Ev, witness v with equality Ev=Ev). Thus i E_U=E. For each actual s∈D.G put L_s=D.goodProjTranslate(s)∘D.poincare, P_s=D.projectedPoincare(s)=L_s∘(c i), and A_s=L_s∘(c E), exactly the map in D.ramifiedColumns_fill_rows_run122 applied to D.seesaw.choose. The pointwise identity is

    A_s(v) = L_s(c E v) = P_s(E_U(v)).

For every T⊆D.G, if w∈range(A_s) with s∈T, choose the actual v with A_s(v)=w. Then (s,E_U(v)) witnesses w∈image2(P,T,univ_U), using the SAME s and v and the range proof ⟨v,rfl⟩. Hence

    sum_{s∈T} range(A_s) ⊆ span_C {P_s(u): s∈T, u∈U}.

Here sum means subspace join, not arithmetic sum. Apply this once with T=t (the actual single prefix from exists_few_translates) to rangeY and once pointwise with T=G to rangeZ, the latter feeding urt_spread_enclosing_rank. No division, norm bound or surjectivity onto V or W is needed. The range-restricted E_U is onto U by definition, but that stronger fact is unnecessary; do not infer E onto all columns or P_s onto all rows. The native rank comparison uses inclusion in the forward direction, not reverse. Do not replace dim V in the spread hypothesis by dim U. The old native enough_forms proof uses the identical element witness, but we do not import the bundled theorem as a shortcut.

Only after these raw ranks are established, invoke the locally accepted Data.audit_same_q_hybrid_star t ht hp hf: its nonzero rational q, spanning S⊆integralRamified, and common prefix/tail are unchanged. The raw witness E_U(v) need not be short or integral; shortness applies to the separately selected S, and the already accepted audit_span_same_q transfers spans from U to q P_s(S). Do not insert q in A_s or choose a new c, s, v, D or q. This closes the human type/witness explanation of the range interface, conditional on the native spread, positive dimensions, prefix and scale inputs; it does not prove the deep filling theorem.

## Exact sources and existing implementation
- Pinned New/Columns/ChainValuation.lean lines 195–202, blob 19e853dfa8c645bfcdf3b3e21183f9b432620ef7: E and U as range. Lines 251–254 separately use the surjectivity of rangeRestrict for short spanning; do not conflate that separate premise with this range inclusion.
- Pinned New/Endgame/ShortAndEnough.lean lines 114–126, 170–178, blob b99eea0689be372d84362c58272b705e104b6a3a: actual c-scaled subtype and projectedPoincare; native witness ⟨⟨_, φ, rfl⟩, e⟩. Here e has orientation A_s(φ)=w from range membership.
- Pinned New/Filling/FillingTheorem.lean lines 16–23, blob 801448ae9b895babd0d69dc4f7967d86eb006e76: exact A_s at arbitrary complex unit c. SeesawTheorem blob 0e6f5541f15ddb75c30751d22163bfdbd4194d91 directly fetched by SHA, lemma seesaw : ∃ c : ℂˣ, ... .
- integration/2026-11-29_RUN131_DIRECT_FULL_RANK_STAR.lean blob f212a090edb0aef061f68467c6d680295f4ea5e5, actual Data.urt_actual_nested_raw_ranks body:
```lean
  have rangeY : (⨆ s ∈ t, (A s).range) ≤ Y := by
    refine iSup₂_le fun s hs ↦ ?_
    rintro w ⟨φ,e⟩
    exact subset_span ⟨s,hs,⟨_,φ,rfl⟩,Set.mem_univ _,e⟩
  have rangeZ (s : D.G) : (A s).range ≤ Z := by
    rintro w ⟨φ,e⟩
    exact subset_span ⟨s,Set.mem_univ _,⟨_,φ,rfl⟩,Set.mem_univ _,e⟩
```
These exact existing blocks are unchanged by integration/RUN132_RANK_INTERFACE_REPAIR.py 58dcf53a4bcf947329fc0c15cda200f1aadb6152 (only universes, Parameters and explicit A lambda changed). No new declaration or queue job. Existing same-q consumer audit/2026-11-29_SAME_Q_RANK_FAMILY_JUNCTION.lean f548f859c87069975ad2a2aeb07da7ecdfe00782 transports both ranks through audit_span_same_q and invokes the original selected-tail callback.

## Executed source audit and adaptive choices
18/18 actual JS checks: three pinned blob equalities; definition of U and E; c-scaled inclusion; P domain and composition; native spread map; native witness; rank chosen c and matching spread call; exact rangeY/rangeZ witness blocks; both rank consumers; repaired A lambda still uses L_s and cE; driver leaves witness blocks untouched; same-q consumer and both span transfers. Three deliberately damaged source controls rejected: wrong group witness s', different preimage ψ, reversed range equality e.symm. These are source-string compatibility checks, not kernel or native operator tests. Reproduce by fetching the six named source blobs, slicing RUN131 from '  have rangeY' to '  have hfull', and checking both exact subset_span lines above, rintro w ⟨φ,e⟩, iSup₂_le fun s hs, finrank_mono rangeY, Z rangeZ, matching c and actual same-q call. Mutate first occurrence of ⟨s,hs,⟨_,φ,rfl⟩ / ⟨_,φ,rfl⟩ / Set.mem_univ _,e⟩ respectively and require the exact witness check to reject each. No synthetic numeric test or new native search-engine execution.

Adaptive resistance: initial branches were onto-column surjectivity, new q-normalized rank selection, and direct range witness. Reject the first (e.g. E=diag(1,0) has proper range in C²), and the second (changes the context and may lose shortness). The direct factorization costs no new premises; after it, both Y/Z share the same context and pointwise inclusion, so reuse rather than re-prove. Do not assert arbitrary reverse span inclusion as a general lemma. The next outstanding dependency is the shared rank declaration's actual native replay, not another ramifying proof.

## Actual receipts
Directly fetched earlier same-q log 4c10a5e69b6370136cafe86f562e20196df5bb2f from compute/rh-compact-run132-same-q-span-transport-20261129/outputs/run92/URTSameQRankFamilyJunction.log: SAME_Q_FAMILY_GUARDS_OK and all three reports exactly propext, Classical.choice, Quot.sound. New persisted status compute/rh-compact-run132-rank-interface-20261129/status.json blob 025024a5c3a6bd39f0055fc94f488ddc5a389043, 2026-11-29 16:19:11 UTC, actual run 46281867550, error/rc1, 878.65s, first failed phase run92. All three wrapper jobs report success but status records error. Artifact listing independently retrieved id 15318609156, digest sha256:621a526219988f1cbdfc80418ae79178c849428504117335264184164cd1c6e3; bytes not downloaded/rehased by this lane. Direct rank/same-q log paths in this new run returned 404, wrapper job log reports only run92 failure. Exact new first failing declaration NOT established here; do not infer same error as prior run. Formal audit and integration own ZIP diagnostics and repair. No terminal masks verified by this lane. Preserve RUN109 46167991747 and RUN119 46232195227 unchanged; no dependency retirement or O(N) general proof discovery claim. Human A1–C3 remain OPEN.

RESUME HERE / HANDOFF editor, manager, integration: merge the first paragraph into existing §3 range factorization (not another rank proof); inspect the authenticated rank-interface artifact 15318609156 for first actual diagnostic and, if it concerns rangeY/Z, use the exact existing witness above, without changing c, s, v or D. Otherwise leave this range block untouched. No duplicate dispatch or protected workflow edit.
