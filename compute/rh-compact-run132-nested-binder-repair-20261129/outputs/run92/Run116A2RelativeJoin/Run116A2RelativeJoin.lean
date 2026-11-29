import Run114A2JoinedTerminal
import Dep96RelativeTerminalTransport
import Lean

/-!
RUN116 acceleration, 29 November 2026. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Read current mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 7cf933971cff3eb7d48a6923e7741ccce16db415, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e,
all five URT checkpoints, swarm protocols and latest peer frontier.
Actual RUN115 native run 46209853417 PASS, status f3fda59a323bf5b0934497d3e210f73e0a9df942.
Correct previous abbreviated/incorrect checkpoint citation: actual compute SHA c517ff49c5facd991fbd77c34739afba82d8dea7.
Independent connector JS executed histogram reconciliation, 7 roots, 53 named guards, 4 pair differences, all 5 corrupted controls rejected.
Input blobs in order union, masks, delta, audits 0..6:
67d886dcf51245a9fdac5bfae7db7b8a2a69355b
d3809692fff2282a4369885d7a847178faa50a0f
4ef97480e6a3c47d4fcb10acd71ca4669f61f9d1
d37774def985d483a16867f2a034044b61da829c
1babe966adfe0fce3dc87decdc1efd9cb7db0999
8e0eab59b7ae139f0455d480732cf0a53e41a552
50bce56c36416f178475abe87a216e835a2f7280
646486548eb42b209a664cc984c1b343b119bfc6
16f2e1ea27ffc7a3afdb4526e3e579c98bff790a
777498a2a74652d746b62c08efde7d28c62dc1f3
Algorithm: for each histogram mask m and multiplicity n, sum n for every selected bit;
for each pair sum n into intersection/old-only/new-only; compare root audits, delta and union.
For each named guard compare its mask against terminal bit 64 or named root bit.
Controls: change mask count, reinsert old short_forms into terminal mask, corrupt removal count,
insert nonstandard axiom, change bodyMissing. All rejected. Summary-level independent reconciliation,
not a new raw graph traversal or native execution.
Terminal 207845 nodes, 8750169 edges, no missing/unsafe/sorry, three standard axioms.
Against baseline 34 removed 54 added; against RUN111 16 removed 26 added.
Old short_forms and old family absent; new exact callers present. No graph compression claim.
Both signed height and quantitative factorization suppliers still reachable in A2-only endpoint.

Dynamic search: merge verified A2 and peer relative C at common star. Peer run 46206535867
PASS uses dep96_relative_star; independent A2 run uses run114_a2_star. Both modify distinct
proof-only constants in the same urt_finite_nonzero_star. Recompute after native success:
choose relative star plus accepted A2 family (4 transports); alternative A2 star plus relative C
would also require 4 transports, same replacement body if constants distinct and unchanged
universe instances. Do not redo A2 interpolation or peer same-q/marked work; no new arithmetic
assumptions. Backtrack if actual type/edge guards fail. Retain both audited parents.
Exact template source A2 290245342d3525061a31c27c17f536f709be5a4a, relative 7317f31443d85b24124bd29b2d4f0b6aa034789d. Two common-star source anchors checked.
Candidate below PREPARED ONLY, not compiled. No new rh_scan/prune/reduce/auto/frontier run.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
run_cmd do
  let stages : List (Name × Name × Name × Name) := [
    (`dep96_relative_star, `run116_a2_relative_star,
      `Data.exists_family_covolumeSq_le, `Data.run114_a2_family),
    (`dep96_relative_primeError, `run116_a2_relative_primeError,
      `dep96_relative_star, `run116_a2_relative_star),
    (`dep96_relative_right_half, `run116_a2_relative_right_half,
      `dep96_relative_primeError, `run116_a2_relative_primeError),
    (`dep96_relative_zeta_line, `run116_a2_relative_zeta_line,
      `dep96_relative_right_half, `run116_a2_relative_right_half)]
  for (old, fresh, a, b) in stages do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    let .thmInfo orig ← getConstInfo old | throwError "URT_JOIN expected theorem {old}"
    let before := orig.value.getUsedConstants
    unless same && ai.levelParams == bi.levelParams && before.contains a &&
        !before.contains b && !orig.type.getUsedConstants.contains a do
      throwError "URT_JOIN expected proof-only edge {old} {a}"
    let revised := orig.value.replace fun e =>
      match e with
      | .const n us => if n == a then some (.const b us) else none
      | _ => none
    Elab.Command.liftCoreM <| addDecl (.thmDecl {
      name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
    let .thmInfo checked ← getConstInfo fresh | throwError "URT_JOIN missing theorem {fresh}"
    let got := checked.value.getUsedConstants
    let expected := before.map fun n => if n == a then b else n
    unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
        expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
        got.contains b && !got.contains a do
      throwError "URT_JOIN unexpected dependency or type delta {fresh}"
    let oa ← collectAxioms old
    let na ← collectAxioms fresh
    unless na.all (fun n => oa.contains n &&
        #[``propext,``Classical.choice,``Quot.sound].contains n) do
      throwError "URT_JOIN unexpected axiom {fresh}"
    logInfo m!"URT_JOIN_EDGE|{fresh}"
  let .thmInfo s ← getConstInfo `run116_a2_relative_star |
    throwError "RUN116 missing star"
  let ds := s.value.getUsedConstants
  unless ds.contains ``Data.run114_a2_family &&
    ds.contains ``Data.dep96_relative_C &&
    ds.contains ``Data.finrank_rows_ne_zero &&
    !ds.contains ``Data.exists_family_covolumeSq_le &&
    !ds.contains ``Data.urt_finite_nonzero_C do
    throwError "RUN116 common star supplier mismatch"
  logInfo "RUN116_A2_RELATIVE_JOIN_OK"

#print axioms run116_a2_relative_star
#print axioms run116_a2_relative_primeError
#print axioms run116_a2_relative_right_half
#print axioms run116_a2_relative_zeta_line

/- RESUME HERE: register this exact file for shared authenticated replay using both accepted
parents; audit baseline, A2, relative and joint terminal roots. Observe old short_forms,
old signed reciprocal-height and old volume-factorization membership, not assume absence;
require both new suppliers, retained signed row height and quantitative split, standard axioms.
No protected workflow edits or duplicate cold build. HANDOFF integration/dependency/kernel.
Independent human RH reconstruction remains OPEN. -/
