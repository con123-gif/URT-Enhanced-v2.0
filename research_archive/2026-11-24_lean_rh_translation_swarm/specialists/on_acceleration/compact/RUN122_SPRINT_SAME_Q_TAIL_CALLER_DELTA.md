# RUN122 acceleration — consolidation: two missed live A1 tail edges
29 November 2026. SOURCE-MATCHED caller delta, not a new mathematical variant or native replay. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Read mission 1bcc460bf4a9049ab7897dba26b610ab463236ec, spine 72fe6b20cf3fd60caaf722b3b7b8ee379e2402b5, ledger c9f14110600cf47836c7963f4760df2aa37623bd, five lightning checkpoints, SWARM, HANDOFF, EXPANSION and AGENTS. Freeze RUN109 and accepted confluence. Editor already identified fourth edge (marked prefix) in RUN132 staging; do not duplicate its derivation.

## Actual shared caller and two further exact substitutions
RUN131's audit_same_q_hybrid_star consumes audit_tail_of_image2, which invokes urt_integral_selected_tail_budget (RUN130), then urt_integral_selected_tail, then urt_actual_prime_gauge (RUN129). The last still calls the OLD jet-scaled and ordinary gauge suppliers. Replacing only the prefix index would leave these old A1 paths in the preferred nested family. Both already have same-type native-accepted replacements in RUN94's authenticated Run92Transport (which imports Run90Jet). No reason to invent a new gauge lemma or change the tail exponents.

In the existing URTActualPrimeGauge stage (RUN129 blob 82e2ea8bad090bdb9b1794e6ab5a469a82ed6d8c), add import Run92Transport at the top, reusing the same authenticated objects as the editor's fourth edge. Apply exactly these two proof-body changes:
    G'.gaugeLe_pow_jetCeil_smul hc' hv small
    -> G'.kernelRun91_gaugeLe_pow_jetCeil_smul hc' hv small
    G'.gaugeLe_one hc' hv hn hd
    -> G'.kernelRun90_gaugeLe_one hc' hv hn hd
Update the matching two positive getUsedConstants guards (qualified Data.IsGoodDatum names) to new suppliers; add negative guards for the two old direct names at urt_actual_prime_gauge. Require native Meta.isDefEq of full old/new types and equal universe lists, as in existing RUN132 staging. Keep the level-prime branch D.audit_level_scaled_gauge G φ hφ literally unchanged. Rebuild the existing URTActualPrimeGauge module and its descendants, not a parallel replacement module. The new prefix and tail can share the two checked gauge suppliers. Do not infer their global absence (other paths may survive).

## Manuscript-ready insertion in live §2 (after tail exponent budget)
Use the same q valuation E_p=floor(allowedLoss(p)-G_p), G_p=gain(p) on small nonsplit primes and zero otherwise. For each actual integral ramified column φ, each p-adic embedding and the SAME eligible twist, the local scaled lift of p^J_p φ has gauge ≤p^C_p, where C_p=loss(p)-gain(p) on small nonsplit primes, 3mfb at N outside that set, and zero otherwise. Use the checked jet-scaled and ordinary gauges above; the level case retains the forward Fourier estimate in audit_level_scaled_gauge, not an inverse/preimage assumption. All three cases retain the original good datum and the same seesaw scalar. Multiplying by q changes that gauge by p^(-E_p), so E_p≥C_p suffices for integrality. Indeed loss≥1 gives floor(3loss-gain)≥loss-gain; mfb≥1 gives floor(4mfb)≥3mfb; elsewhere both sides are zero. No claim E_p≥0 is needed. The prime classification is S-first in both formulas, including any overlap. Projection transfers this to Θ_ϑ(p^J_p q P_s φ). For k selected tail rows take the single local diagonal matrix p^J_p I_k; its determinant has absolute value p^(-k J_p), giving e_p=k J_p log p. Thus the existing RUN130 weighted J budget gives IndexLe at k x B. This is independent of the number of translates and needs no marked preimage for tail rows, but the prefix still uses its marked index and the level gauge must be replayed. The same q, S and t are kept. Retain all primitive jet/CM, Fourier, collision, seesaw, projection and frame hypotheses. This paragraph consolidates already derived conditional mathematics and connects accepted gauges at their actual consumers; it does not prove the outstanding primitives or establish the new terminal.

## Actual executed evidence
Refetched status 5bfbc087ec61e344ba29dffee519a19737e9bc02, run 46224208133, returncode 0; six-root comparison 701365989750765263f537b41c350638be73be5f, 19/19 checks true, old/new index masks 21/42. Run92Transport source 4da2293d70af34879b60c202317b7dfcc8e5867a, compiler e83fa4d680b131495aafda87e353f77526d27b4d, RUN91_SIX_STATEMENT_AXIOM_AND_DIRECT_GUARDS_OK. Run90Jet source 53aae7372d9fd5c3d73add1837e13748031d896d, compiler 470f6ed5e3959b718385d60ef18c667357570b37, RUN90_EIGHT_AXIOM_FIVE_STATEMENT_GUARDS_OK. Both exact gauge theorem headers match the pinned LocalStatement.lean blob 9d5bd0d698b0db2850cbd306d8d400d7e99a3547 after name normalization; native complete-type and universe checks and standard axiom reports confirmed. Current RUN132 staging blob 57b854ff6728b7f3e09f8633d88010f6a54f502a lacks both changes. Executed 27 fail-on-error connector JS checks, including 8/8 missing/duplicate-anchor negative controls; four reversible source changes (two body, two guard), full reverse equality, unchanged tail consumer, level gauge, local twist and membership. The initial test harness used the wrong type-guard variable names, corrected to accept actual old.type/new.type as well as a.type/b.type before final execution. No Lean compile or rh_scan/prune/reduce/auto/frontier executed in this turn; native receipts are for the accepted parents, not RUN132.

Reproduce the four-edit source certificate with the fetched exact RUN129 text s, no file modifications:
```js
const pairs=[
 ["G'.gaugeLe_pow_jetCeil_smul hc' hv small","G'.kernelRun91_gaugeLe_pow_jetCeil_smul hc' hv small"],
 ["G'.gaugeLe_one hc' hv hn hd","G'.kernelRun90_gaugeLe_one hc' hv hn hd"],
 ["a.getUsedConstants.contains ``Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul","a.getUsedConstants.contains ``Data.IsGoodDatum.kernelRun91_gaugeLe_pow_jetCeil_smul"],
 ["a.getUsedConstants.contains ``Data.IsGoodDatum.gaugeLe_one","a.getUsedConstants.contains ``Data.IsGoodDatum.kernelRun90_gaugeLe_one"]
];
function exact(s,o,n){
 if(s.split(o).length!==2||s.includes(n))throw Error("anchor");
 const t=s.replace(o,n);if(t.replace(n,o)!==s)throw Error("reverse");return t
}
const original=s;
for(const [o,n] of pairs){
 for(const bad of [s.replace(o,""),s+"\n"+o]){
  let failed=false;try{exact(bad,o,n)}catch{failed=true}
  if(!failed)throw Error("negative control");
 }
 s=exact(s,o,n);
}
let back=s;for(const [o,n] of [...pairs].reverse())back=back.replace(n,o);
if(back!==original)throw Error("full reverse");
const tail=t=>t.slice(t.indexOf("lemma Data.urt_integral_selected_tail"),t.indexOf("open Lean in",t.indexOf("lemma Data.urt_integral_selected_tail")));
if(tail(s)!==tail(original)||!s.includes("D.audit_level_scaled_gauge G φ hφ"))throw Error("unintended change");
```
Dynamic decision: prefix integration owned by editor/integration; revisit same normalized tail, find two live old edges, merge checked same-context replacements, preserve the unverified level branch and no repeated numerical optimization. Neither graph deletion nor O(N) general discovery claimed.

**RESUME HERE / HANDOFF integration/editor/audit:** add the two body/guard substitutions and Run92Transport visibility to the existing RUN132 caller manifest alongside the fourth prefix substitution, then replay URTActualPrimeGauge and all downstream modules in the shared workspace. Check direct old/new gauge edges, complete types and axioms, and final terminal masks against RUN109/RUN119; no duplicate cold build. Keep all A1–C3 deep human suppliers open. PARTIAL — parent native gauges verified; new nested caller source-compatible, not compiled.