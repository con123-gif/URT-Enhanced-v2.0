import Dep96RelativeTerminalTransport
import EditorPairedFitLongFormsCaller
import Lean

/-!
# RUN128 — pair the first signed height without undoing the accepted relative second height
29 November 2026. Local RUN127 ACCEPTED; this new transport PREPARED, not compiled.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Read mission c894234c49cf82dac100631755fe71fc01127a7b, live spine
7cf933971cff3eb7d48a6923e7741ccce16db415, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e,
five lightning checkpoints and swarm entry protocols. Baseline actual terminal audit
d37774def985d483a16867f2a034044b61da829c: 207825 nodes, 8747620 edges, no missing,
three standard axioms, no sorryAx. Preserve this and all later verified roots.

Actual RUN127 run 46218537698, status blob 5908535141d544b80f4dd33f986433cb24271737:
PASS, exit 0, 502.85 s, 2026-11-29T03:11:43Z.
State branch compute/rh-compact-editor-paired-c-alias-20261129/outputs/run92:
caller log ae63d2cb1185a6fcb229c1d89c90f75862fd40e9: EDITOR_PAIRED_CALLER_GUARDS_OK,
bridge has only propext, Classical.choice, Quot.sound.
audit-3 29609f604b622a16caf8d47f4528021e4ceb1684: 204108 nodes, 8420099 edges,
zero missing/bodyMissing/collectorUnresolved, no unexpected axiom/sorryAx/unsafe.
Four-root union 36d282ad48936227631f3df6dbb13298bb22ed33: 204118 nodes,
8422441 edges, zero missing. Comparison fe78f9f0321b16b0d1bcaa1990a02b9352036fc9:
first signed height 144329 shared, 18 old-only, 17 new-only (net -1);
full original C 204065 shared, 10 old-only, 43 new-only (net +33).
This is local C acceptance, not terminal removal. Old second height and
volume factorisation remain in this local bridge, mask 10.

Dynamic search:
1. Replacing entire C by accepted RUN127 bridge is tempting but WRONG for
   the compression objective: that bridge calls original exists_isFitFamily,
   heightLe_volume_ratio_sq. It would undo finite-fit and relative-height
   reductions in the already accepted dep96_relative_C. Backtrack.
2. Same-context merge at first signed height only. Native LongForms.lean
   blob 9eff36cf003ac398fbd24361e80e95a03d0b0e05:
   heightLe_volume_rows i hn I hV o has fixed SAME fit theta, SAME y and I.
   RUN127 proves paired height from a weaker eventual signed determinant premise.
   The verified three conversion lemmas produce that premise from original I
   at this exact o, with no existential choice of fit family.
   Thus wrapper below has the COMPLETE original height type. Apply it to
   the existing dep96 relative C proof term, not the full original C bridge.
   Preserve the relative second height, direct nonzero, finite-fit supplier,
   and all A/B premises; propagate exactly one proof-only edge through
   the four already checked downstream theorem bodies.
3. Recompute: only first height adapter and five transports require new
   kernel checks. No new quantitative arithmetic premise is needed for
   this exact original-type bridge; genuinely improved signed paired budget
   on native rows is still OPEN. Do not equate smaller interface with
   a smaller terminal closure. Latest peer 04579a62 B4/A2 relative join
   proceeds separately; coordinate via common C type after acceptance.
   Reject a second independently selected fit family and reject treating
   union-mask presence as terminal reachability.

Exact accepted source references:
   RUN127 paired caller fd3d545283ab85e01f9e74dbb7d5473808f87b1e;
   Dep96RelativeTerminalTransport 7317f31443d85b24124bd29b2d4f0b6aa034789d;
   accepted relative terminal run 46206535867.
No new native execution of rh_scan/prune/reduce/auto/frontier or general O(N)
proof-discovery theorem. All human A1-C3 obligations remain open.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset LinearMap Real Submodule LevelPlaces.LevelForm

lemma Data.editor_paired_first_height_bridge {P} {D : Data P} {n}
    {y : Fin n → D.rows} {δ V}
    (i : LinearIndependent ℂ y)
    (hn : (1 - 4 / D.b ^ 2) * D.rowDim ≤ n)
    (I : D.IndexLe y δ)
    (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V)
    {θ} (o : D.IsFitFamily θ) :
    HeightLe (V + 2 * δ + D.rowDim * D.b) fun ι ↦
      D.𝔷 (θ ι) / D.𝔷 (1 : D.MFoldTwist) := by
  exact Data.editor_paired_fit_heightLe_volume_rows i hn hV o
    (Data.editor_pairedFitDetIndex_of_fit
      (Data.editor_fitDetIndex_of_eventual o (Data.editor_eventual_detIndex_of_index I)))

open Lean in
run_cmd do
  let a ← getConstInfo ``Data.heightLe_volume_rows
  let b ← getConstInfo ``Data.editor_paired_first_height_bridge
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "EDITOR128 first height type changed"
  let some bv := b.value? (allowOpaque := true) | throwError "missing first height proof"
  let bd := bv.getUsedConstants
  for n in #[``Data.editor_paired_fit_heightLe_volume_rows,
      ``Data.editor_pairedFitDetIndex_of_fit, ``Data.editor_fitDetIndex_of_eventual,
      ``Data.editor_eventual_detIndex_of_index] do
    unless bd.contains n do throwError "EDITOR128 missing bridge supplier {n}"
  for n in #[``Data.heightLe_volume_rows, ``exists_isFitFamily,
      ``Data.editor_paired_fit_integral_forms_long_original_bridge] do
    if bd.contains n then throwError "EDITOR128 unwanted bridge supplier {n}"
  let stages : List (Name × Name × Name × Name) := [
    (`Data.dep96_relative_C, `Data.editor128_paired_relative_C,
      `Data.heightLe_volume_rows, `Data.editor_paired_first_height_bridge),
    (`dep96_relative_star, `editor128_paired_relative_star,
      `Data.dep96_relative_C, `Data.editor128_paired_relative_C),
    (`dep96_relative_primeError, `editor128_paired_relative_primeError,
      `dep96_relative_star, `editor128_paired_relative_star),
    (`dep96_relative_right_half, `editor128_paired_relative_right_half,
      `dep96_relative_primeError, `editor128_paired_relative_primeError),
    (`dep96_relative_zeta_line, `editor128_paired_relative_zeta_line,
      `dep96_relative_right_half, `editor128_paired_relative_right_half)]
  for (old, fresh, a, b) in stages do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    let .thmInfo orig ← getConstInfo old | throwError "EDITOR128 expected theorem {old}"
    let before := orig.value.getUsedConstants
    unless same && ai.levelParams == bi.levelParams && before.contains a &&
        !before.contains b && !orig.type.getUsedConstants.contains a do
      throwError "EDITOR128 expected proof-only edge {old} {a}"
    let revised := orig.value.replace fun e =>
      match e with
      | .const n us => if n == a then some (.const b us) else none
      | _ => none
    Elab.Command.liftCoreM <| addDecl (.thmDecl {
      name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
    let .thmInfo checked ← getConstInfo fresh | throwError "EDITOR128 missing theorem {fresh}"
    let got := checked.value.getUsedConstants
    let expected := before.map fun n => if n == a then b else n
    unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
        expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
        got.contains b && !got.contains a do
      throwError "EDITOR128 unexpected dependency or type delta {fresh}"
    let oa ← collectAxioms old
    let na ← collectAxioms fresh
    unless na.all (fun n => oa.contains n &&
        #[``propext,``Classical.choice,``Quot.sound].contains n) do
      throwError "EDITOR128 unexpected axiom {fresh}"
    logInfo m!"EDITOR128_EDGE|{fresh}"
  let .thmInfo c ← getConstInfo `Data.editor128_paired_relative_C |
    throwError "EDITOR128 missing C"
  let deps := c.value.getUsedConstants
  unless deps.contains ``Data.urt_chain_volume_ne_zero &&
    deps.contains ``Data.dep95_heightLe_volume_ratio_sq &&
    deps.contains ``Data.editor_paired_first_height_bridge &&
    deps.contains ``exists_isFitFamily_finite_fused_run92 &&
    !deps.contains ``Data.heightLe_volume_rows &&
    !deps.contains ``Data.heightLe_volume_ratio_sq &&
    !deps.contains ``Data.volume_iota_eq_prod_liftVolume do
    throwError "EDITOR128 wrong C suppliers"
  for n in #[``Data.editor_paired_first_height_bridge,
      `editor128_paired_relative_zeta_line] do
    let ax ← collectAxioms n
    unless ax.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "EDITOR128 bad axioms {n}"
  logInfo "EDITOR128_PAIRED_RELATIVE_GUARDS_OK"

#print axioms Data.editor_paired_first_height_bridge
#print axioms Data.editor128_paired_relative_C
#print axioms editor128_paired_relative_star
#print axioms editor128_paired_relative_primeError
#print axioms editor128_paired_relative_right_half
#print axioms editor128_paired_relative_zeta_line

/- RESUME HERE: replay this exact bridge plus five transports in the shared
   relative terminal environment, with accepted paired modules. Compare
   original baseline, relative terminal and new terminal root masks; check
   all surviving finite-fit and relative-height suppliers. No old theorem
   retired until complete terminal audit. HANDOFF integration/audit. -/
