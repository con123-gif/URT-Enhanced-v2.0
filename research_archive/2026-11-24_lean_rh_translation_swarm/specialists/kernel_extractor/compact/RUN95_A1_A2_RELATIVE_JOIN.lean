import Run94Family
import Run116A2RelativeJoin
import Lean

/-!
RUN95, 29 November 2026. SOURCE-MATCHED joint A1/A2/relative C; PREPARED,
not compiled. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Latest mission, live spine, ledger and all five URT checkpoints read.
Native baseline run 46167991747 preserved.

RUN94 actual PASS 46224208133, 2026-11-29T04:37:40Z, 565.08s.
Two exact statement/direct/axiom guards; six complete root audits.
Union 198625 nodes, 7997739 edges. New family 198573 nodes,
7989472 edges, zero missing, unresolved, nonstandard axioms, sorry or unsafe.
Independent JS summary reconciliation executed: six root sizes, 19 named
guards and three pair deltas; five corrupted controls rejected.
Index: 131712 shared, 41 removed, 50 added.
Short forms: 152680 shared, 49 removed, 58 added.
Family: 198512 shared, 52 removed, 61 added. Each net +9.
Union blob a46dffd1e8600eb7faba5fefbbf0c951de1f1c84,
mask blob 701365989750765263f537b41c350638be73be5f.
Root audit blobs in order:
2edf54553c30180ef46bfcfce1fb395094cfaeff
4b3647511a43dc3eff6579c999764d7358cccd42
8e0eab59b7ae139f0455d480732cf0a53e41a552
963790d0a89ca226abcd15b858700e930a0e3400
646486548eb42b209a664cc984c1b343b119bfc6
cc816cda2bbe489e0ae3d6c403fa934d8a9be566.
Reproduce by summing each histogram multiplicity into each set root bit,
then computing intersections and differences for bit pairs (0,1),(2,3),(4,5);
compare per_root and audit files, test every named mask against bit 32
(or its named root). Negative controls: change histogram 63 multiplicity,
erase new short_forms mask, insert bodyMissing, insert nonstandard axiom,
change last audit node count. All rejected. Summary reconciliation only,
not an independent raw graph traversal or fresh native execution.

Dynamic least-resistance decision:
A1-only family would undo A2. Directly swapping at the star with RUN94
family would lose peer zero-power span reduction. Backtrack.
Actual accepted A2/relative terminal run 46219789188 uses run111_short_forms.
A1 source blob cd408c661dba7812a2eac1cb7e049d978e7bb6bd,
A2 source blob 28f3085c45a2ee19d020566572093cafc94ddcd7.
Executed exact text comparison: extract each lemma from its declaration
through the next newline-end (excluding end), trim, replace each lemma
name with Data.joint_short_forms. In A1 replace its single
D.span_short_ramifiedColumns with D.run111_span_short_ramifiedColumns;
in A2 replace its single parenthesized exists_indexDvd_Bmu_divisible call
with kernelRun91_exists_indexDvd_Bmu_divisible. The two resulting complete
2351-character declarations are byte-identical as JS strings.
Thus both local supplier edits commute at the same original proof body,
not merely at existential conclusions with separately selected witnesses.
Native exact-type and direct-value guards remain necessary; text matching
does not prove elaborated dependency equality.

Recompute: choose six proof-only substitutions, retaining accepted A2
and relative C. B4 peer RUN127 graph visibility failure is being repaired
by the acceleration lane; do not duplicate its replay or assume it passed.
After B4 audit, the same joint short_forms can replace the A2-only short
in the B4 family. Editor paired first-height work also remains independent.
Retain all original branches. No global dependency retirement or claim
of O(N) general proof discovery. No new rh_scan/prune/reduce/auto/frontier
run. Human A1-C3 remain OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
run_cmd do
  let stages : List (Name × Name × Name × Name) := [
    (`Data.run111_short_forms, `Data.kernelRun95_joint_short_forms,
      `Data.exists_indexDvd_Bmu_divisible, `Data.kernelRun91_exists_indexDvd_Bmu_divisible),
    (`Data.run114_a2_family, `Data.kernelRun95_joint_family,
      `Data.run111_short_forms, `Data.kernelRun95_joint_short_forms),
    (`run116_a2_relative_star, `kernelRun95_joint_star,
      `Data.run114_a2_family, `Data.kernelRun95_joint_family),
    (`run116_a2_relative_primeError, `kernelRun95_joint_primeError,
      `run116_a2_relative_star, `kernelRun95_joint_star),
    (`run116_a2_relative_right_half, `kernelRun95_joint_right_half,
      `run116_a2_relative_primeError, `kernelRun95_joint_primeError),
    (`run116_a2_relative_zeta_line, `kernelRun95_joint_zeta_line,
      `run116_a2_relative_right_half, `kernelRun95_joint_right_half)]
  for (old, fresh, a, b) in stages do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    let .thmInfo orig ← getConstInfo old | throwError "RUN95 expected theorem {old}"
    let before := orig.value.getUsedConstants
    unless same && ai.levelParams == bi.levelParams && before.contains a &&
        !before.contains b && !orig.type.getUsedConstants.contains a do
      throwError "RUN95 expected proof-only edge {old} {a}"
    let revised := orig.value.replace fun e =>
      match e with
      | .const n us => if n == a then some (.const b us) else none
      | _ => none
    Elab.Command.liftCoreM <| addDecl (.thmDecl {
      name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
    let .thmInfo checked ← getConstInfo fresh | throwError "RUN95 missing theorem {fresh}"
    let got := checked.value.getUsedConstants
    let expected := before.map fun n => if n == a then b else n
    unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
        expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
        got.contains b && !got.contains a do
      throwError "RUN95 unexpected dependency or type delta {fresh}"
    let oa ← collectAxioms old
    let na ← collectAxioms fresh
    unless na.all (fun n => oa.contains n &&
        #[``propext,``Classical.choice,``Quot.sound].contains n) do
      throwError "RUN95 unexpected axiom {fresh}"
    logInfo m!"RUN95_EDGE|{fresh}"
  for (n,required,forbidden) in #[
    (`Data.kernelRun95_joint_short_forms,
      #[``Data.kernelRun91_exists_indexDvd_Bmu_divisible,``Data.run111_span_short_ramifiedColumns],
      #[``Data.exists_indexDvd_Bmu_divisible,``Data.span_short_ramifiedColumns]),
    (`Data.kernelRun95_joint_family, #[`Data.kernelRun95_joint_short_forms,``Data.enough_forms],
      #[``Data.run111_short_forms,``Data.short_forms]),
    (`kernelRun95_joint_star, #[`Data.kernelRun95_joint_family,``Data.dep96_relative_C,``Data.finrank_rows_ne_zero],
      #[``Data.run114_a2_family,``Data.exists_family_covolumeSq_le])] do
    let .thmInfo info ← getConstInfo n | throwError "RUN95 missing shared declaration {n}"
    let deps := info.value.getUsedConstants
    unless required.all deps.contains && forbidden.all (fun x => !deps.contains x) do
      throwError "RUN95 shared supplier guard failed {n}"
  logInfo "RUN95_A1_A2_RELATIVE_GUARDS_OK"

#print axioms Data.kernelRun95_joint_short_forms
#print axioms Data.kernelRun95_joint_family
#print axioms kernelRun95_joint_star
#print axioms kernelRun95_joint_primeError
#print axioms kernelRun95_joint_right_half
#print axioms kernelRun95_joint_zeta_line

/- RESUME HERE: add Run90Jet, authenticated Run92Transport and Run94Family
   stages from RUN94_A1_FAMILY_REPLAY.py, then this module to shared
   RUN117_A2_RELATIVE_REPLAY.py or its accepted B4 successor. Do not drop
   comparison roots. Export baseline, accepted A2/relative terminal,
   RUN94 family and joint terminal in a single import umbrella; compare
   exact original root statements, closure, axiom and named masks.
   Preserve Fourier, marked type, simultaneous approximation and
   both signed heights; observe old index reachability, do not assume
   absent globally. Do not start a competing cold build.
   HANDOFF integration, acceleration, positivity, dependency/audit. -/
