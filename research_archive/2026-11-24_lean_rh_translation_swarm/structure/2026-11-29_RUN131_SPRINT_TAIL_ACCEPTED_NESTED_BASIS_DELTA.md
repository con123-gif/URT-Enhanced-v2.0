# RUN131 URT — weighted tail accepted; exact nested-basis diagnostic and repair
29 November 2026. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502, manager board 5c0a3d04df12b6f5857909f1339edf286ffc2c9c, spine 5951c3624c0fd12a950ca5db5f40b48f5ea73086, ledger f3f51831b1ffa0b5f49f6523f71385b82fd50082, five lightning checkpoints and SWARM/AGENTS/HANDOFF consulted. Detailed manuscript consulted at relevant tail passages. No registry/workflow changes.

## Accepted actual caller
Run 46265323836 (https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46265323836): all wrapper jobs success but persisted status blob 9ef907f1ecb2b997ca14275d37ce5ee9495096e8 error/rc1, 894.62s, 13:17:51 UTC. Downloaded actual artifact 15311857975, ZIP SHA256 99712c65b77c2e4d6ea32a9ef1e750c419fec451160e15b0d2ff46603f488837. Extracted job/outputs/run92/run92_squared_star_results.json SHA256 7e53da8d32f689ee789d7c42b5f529d31daa873fb9355c6249d946646f5992bd; 39/40 recorded phases rc0, first failing phase URTNestedHybridFamily. Actual tail stage rc0, 11.94s, guard_observed and axiom_audit_ok true, object SHA256 96a9cdf35e1e456ebb85548d8d46e962b4d0ac13ee1a809b3bc840f6e17cf69e. Log blob 288352845f231c0bbb3a27d06115bffc4e9e8282, staged source 170cec6d178df28ea8c64ecae02c5794b8e3ab88. All three probes report exactly propext, Classical.choice, Quot.sound:
- Data.urt_prime_J_le_x_allowedLoss
- Data.urt_prime_J_weighted_budget
- Data.urt_integral_selected_tail_budget

Margin and prime-gauge accepted again, same three standard axioms and guards. Baseline 46167991747 actual three jobs success reread; retain both frozen roots and original graphs. No terminal pass on this run.

## Manuscript-ready delta (existing A tail paragraph, no additional helper)
Let S=D.nonsplitPrimes. On S use J=jetCeil and K=3 loss; off S at N use J=(rho+2)fa and K=4mfb; elsewhere both zero. These are EXACT same ordered definitions in URTActualPrimeGauge source blob 82e2ea8bad090bdb9b1794e6ab5a469a82ed6d8c and pinned New/Columns/SizeEstimates.lean blob 0b666c5f3cead375b65b97c6af8a25675486b473 lines 81–88. The accepted pointwise J<=x K implies for EVERY finite U subset N (not just primes)
  sum_U J(p) log p <= x sum_U K(p) log p <= x B
because log p>=0 on natural inputs in Lean (log 0=0) and x>0. Thus the original finite-set budget feeds the same q, the same margin exponent e=floor(K-1_S gain), and the actual selected integral ramified columns. At each prime/place/coprime twist, the accepted gauge transports the local p^J scalar times the q-normalized row into integralForms; the k-by-k local diagonal matrix p^J I has determinant norm exp(-k J log p). This is the actual IndexLe(z,k*x*B), including k=0; no separate q or independent twist. For the selected prefix and tail combine block matrices via Data.urt_indexLe_join (URTHybridIndexJunction source 8c8c8495ed42d170533148ddcd30d2b9bbd4d0e9). The remaining nested basis selection still requires validation; do not conflate local tail acceptance with complete family or human proof. The underlying original allowedLoss supplier and gauge primitives are retained.

## First actual obstruction and minimal source delta, not compiled
Artifact job/outputs/run92/URTNestedHybridFamily.log SHA256 6c182851c8e12267e4d36c88c872d2b60ca0dd0c12c0cec8686ac7943dc41163. First error line 33:62 composition of subtype with lifted y not normalized; line 42:57 invalid field LinearMap.injective; unsolved RingHomSurjective (RingHom.id C) caused by under-specified map application; line 44:74 universe mismatch native extension lemma expects Type, helper declared Type*. Three downstream axiom probes report sorryAx and guard fails. Source blob d0efb13078a11f5c35c8b628ef73f6fbde023416 equals artifact staged source SHA256 df5e001a1b01225136f670efa1763fe20ed6808f66c3444395462df1ac791fc0.

Read actual pinned New/Heights/OneDeterminant.lean blob 329f004f845b9e2becc896419c8594e82dfef0a6 lines 86–88 and 113–122: native helper explicitly takes V : Type and extends an independent family by members of a given spanning set using a quotient basis. The native LongForms caller already applies it to the actual row space. No arbitrary ambient basis, no extra norm or independence premise. For this INTERNAL not-yet-accepted helper only, specialize V : Type (actual caller scope); this changes its universe parameter, NOT the statements of either Data consumer or the terminal. Do not claim full universe-polymorphic helper equivalence. If that generality is required, copy the native quotient argument with appropriate universe-polymorphic primitives instead, only after checking actual requirements.

Four exact candidate replacements in urt_nested_short_basis (preserve all other bytes):
```lean
-- 1. {V : Type*} [AddCommGroup V]  ->  {V : Type} [AddCommGroup V]
-- 2. replace the one-line iy' proof:
  have iy' : LinearIndependent ℂ y' := by
    refine .of_comp W.subtype ?_
    change LinearIndependent ℂ y
    exact iy
-- 3. replace the under-specified map injectivity application:
    apply Submodule.map_injective_of_injective (f := W.subtype) (Submodule.injective_subtype W)
-- 4. replace H:
    have H := iz'.map_injOn W.subtype (Submodule.injective_subtype W).injOn
```
Pinned Mathlib Map.lean blob 6a2ab4a1b387595927f4e32abd2c1ec05a2bc036 and SpanRank.lean blob 48c078b6517a9e99cc46443151e1517c64a79db8 supply the exact named map application pattern. The explicit f fixes the identity ring hom rather than leaving inference to the erroring application. The typed change reduces subtype composition definitionally rather than broad simp. This is a candidate, not a native verification; inspect any remaining diagnostic rather than claiming elaboration.

Actual sandbox Python: downloaded ZIP, hashed entries, parsed compiler JSON and checked its 40 phases, then applied four unique exact edits, reversed them byte-for-byte, and asserted the suffix from lemma Data.urt_hybrid_family_of_sets onward unchanged. Resulting candidate Git blob 7b004252b3b258be01c109d5dc47e3f47fd74e09. No local Lean executable, no new kernel run or rh_reduce/scan invocation. No need to duplicate earlier finite tests. Reproduce by reading the staged source from the artifact and performing the four replacements above, comparing the unchanged downstream suffix and reversing. Actual receipt is new, not inferred from wrapper success.

Adaptive decision: after tail acceptance drop the obsolete tail-repair search branch from the active queue (not from evidence); choose actual nested basis coercion and universe fixes. Reject arbitrary rescaled generators, a new q, redoing the pointwise budget, and enlarging heartbeat. Same-context dependencies propagated: all three tail declarations accepted locally, nested family still blocked, same-q rank and terminal not reached. No terminal dependency retirement, no O(N) arbitrary proof discovery claim. All primitive human A1–C3 obligations remain open.

RESUME HERE / HANDOFF integration, editor, manager: apply the four local replacements to the actual staged URTNestedHybridFamily source in the existing shared continuation, check the three probes/guard and exact Data consumer types, then continue to the first actual same-q/rank/terminal diagnostic. If map inference or universe remains blocked, inspect the next diagnostic. No duplicate queue by URT. Preserve accepted RUN109/RUN119 and all terminal masks.
