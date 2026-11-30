# RUN133 — height/comparison exclusive source gate (30 November 2026)
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read manager 18:12 board 2dd926a74030e80c29fe089c814dcde3042e3ddf, mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine bad1b726c69f0e8d392c7639b5a4e1fc12c0cb39, ledger 579684f886a93a910e144181f93cd0e64d883cbe and five URT checkpoints (99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c). Spread/denominator paused per manager, no dispatch.

## Authenticated computation
Fresh original artifact 15389471717 ZIP SHA256 981412ad1881aaf8489d6fca213de48dd6962f790710ba4b350661209234c1e5, decompressed graph SHA256 7b82f4fc8de9256f6cf6117dda55f8807f7279f35459b75dfaa9ede9dc079efb independently matched. 207754 nodes, 37561 project nodes, 427950 project edges; full project reach restored after each test. Original external-to-project absence inherited from RUN130. Actual Python/orjson scan and six counterfactual traversals 19.163 seconds. Initial parser attempt misread parent as single ID rather than list of IDs; corrected; second attempt timed out because dict intersection repeatedly materialized keys; cached key set and reran successfully. No repeated full graph scan per branch. Only value_constants edges not present in ANY other role are removed at each target; all others preserved. Every loss set below is a subset of the full height cut, checked exact (name,module,kind,heuristic) tuples.

| Target (Data namespace except comparison) | exclusive project edges | retained other-role edges | lost direct suppliers | lost nodes / apparently named | modules / zero-live |
|---|---:|---:|---:|---:|---:|
| heightLe_liftVolume_ratio |221|14|45|1357 / 296|73 / 20|
| exists_comparison_forms |86|104|29|804 / 187|40 / 10|
| norm_det_compressedGramOp_padic_le |46|88|3|3 / 0|1 / 0|
| norm_det_compressedGramOp_arch_le |48|87|6|12 / 2|3 / 0|
| det_compressedGramOp |8|2|2|2 / 0|1 / 0|
| adjoint_comp_eq_conj_smul |0|0|0|0 / 0|0 / 0|

All five subordinate declarations have one direct project caller, Data.heightLe_liftVolume_ratio (exclusive value edge); that theorem has one direct project caller Data.heightLe_volume_ratio_sq, source New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05 line 26, same O and j. Comparison branch retains 187/296 named opportunities but still needs the full common nine-field receiver. Height cut leaves 176 of 221 direct project suppliers reachable through other paths. Do not eliminate the shared suppliers. Narrow determinant-only changes can improve prose/local code but have almost no exclusive named dependency cascade. Recompute reach after each hypothetical removal and rollback, not general O(N) proof discovery.

## Exact local source ranges and gross code budgets
Direct pinned reads New/Rows/LiftVolumeHeight.lean 87938141d4103b485fd5a7125721798f65f973f1 (128 newline-split slots, 89 noncomment nonblank lines), New/Rows/ComparisonForms.lean 14ef893c54f5db837ea7e4f143b2b1a444b89b5a (228 slots,164 code lines). Lexical code count strips nested block and line comments with double-quoted string/escape state; all 21 files ended in balanced state. It is not a Lean parser.

Height theorem 103–127; 105 contains statement and proof start, 106–127 = 22 full body lines. Full body cut loses 30/31 module nodes; surviving declaration is the target. Helper code ranges: compressedGramOp 26–27 (2), adjoint_comp_eq_conj_smul 31–32 (2), det_compressedGramOp 35–37 (3), norm_det_compressedGramOp_padic_le 47–70 (24), norm_det_compressedGramOp_arch_le 76–95 (20). Total 51 declaration code lines plus include commands 43,72 = 53 local gross; keep section variables and imports until actual elaboration audit. Generated compressedGramOp.eq_1, proof/simp helpers, height match_1_* lack parser-certified source ownership.

Narrow comparison cut loses 69/80 module nodes, retains all type-level table definitions, instances and hook number. Lexical conditional helper ranges: splittingV 38–42 (5), classAut_rowFixingLevel_eq_bot 46–49 (4), glueLattice 53–54 (2), lineScale 59 (1), comparisonForm 70–75 (6), inner_adjoint_comparisonForm 81–111 (31), comparisonForm_mem_integralForms 116–126 (11), normSqAt_comparisonForm_le 131–163 (33), tableTheta_adjoint_eq_zero 170–192 (23). 116 declaration lines plus local set_option lines 64,165 =118. Preserve seal 13, attributes 61–62, section variables and type context. Generated comparisonForm_apply is tied to simps but no independently certified range; DividedSplitting.loss.eq_1 and levelOf_le_Kf._simp_1 are attributed here yet lexical owner unresolved. Statement 200–206; 206 contains statement and proof start, 207–227 =21 full body lines. Do not count the statement as deletable.

## Whole-module gross ceiling (not actual source deletion)
Full height cut: all 20 zero-live modules directly fetched at pin. Columns are module, newline-split slots, noncomment nonblank code; asterisk denotes also zero-live under comparison-only cut.
|Module|slots|code|
|---|---:|---:|
|Lib.Adelic.Hecke.ClassSumBounds *|30|19|
|Lib.CM.LocalHeight.EulerAdditionFormula|51|34|
|Lib.DiscreteSeries.Holomorphic.HolomorphicChamber *|40|26|
|Lib.DiscreteSeries.Holomorphic.NearMaximum *|119|101|
|Lib.Shimura.ComplexTheta.PeriodVanishing|107|87|
|Lib.Weil.DualPair.DescentsVanishDef|14|5|
|Lib.Weil.Fock.ReproducingFormula *|130|91|
|New.Curve.KatzDivisibility|43|31|
|New.Exchange.AlgebraicPartConjugates|82|67|
|New.Rows.CartanIntegrality *|70|49|
|New.Rows.ComparisonForms|228|164|
|New.Rows.GluedFormTheta|379|298|
|New.Rows.HeckeValueHeight|238|192|
|New.Rows.MemberOrthogonality|139|104|
|New.Rows.NaturalFormNear *|147|120|
|New.Rows.PartnerCut *|44|22|
|New.Rows.SemiInvariantNorm *|21|11|
|New.Rows.SparseThetaSum *|172|134|
|New.Selmer.RankOneDenominator|67|43|
|New.Weil.FockCoeffDecay *|36|25|
|Total|2157|1623|

Whole-module gross noncomment ceiling 1623, plus 53 mapped local helper code lines =1676 mapped gross scope (does not include 52 other mixed modules, replacement body or import edits). Narrow comparison ten zero-live modules 598 code lines +118 mapped local =716 gross scope. Both are CONDITIONAL ceilings for this explicitly mapped territory, not total upper bounds across all mixed modules or actual deletion. Do not sum these nested options. Zero kernel reach does not imply zero elaboration/instance/tactic/import use. Exact generated source ranges and reverse-import cone remain unpaid.

## Exact mathematical guard and next action
Keep common j and O, nonzero gamma for all twists, surjectivity of the same A, ad relation, testedness transferred via conjugate scalar (not just at trivial twist), all-coprime p-adic integral gauge and all-conjugate norm bound, nonzero determinant and both arch/p-adic factors with opposite orientation. In particular retain norm_det_compressedGramOp_padic_le and arch_le when merely rewriting ratio algebra; they consume different bounds. Original body 108–127 uses V and T to establish separation before the height estimates; cancelling nonzero gamma alone does not establish the p-adic or archimedean bounds. Actual ratio uses u(theta^j)/u(1) times inverse Hecke ratio to power d. No same-premise shorter body established here. Manager/URT/integration own proposed replacement and cost/replay; no duplicate dispatch.

Reproduce: decode gzip member job/outputs/literal/literal_main_union.jsonl.gz streaming, hash each raw line. Structured ID tuple(map(tuple,id)); for each project node union type_constants,value_constants,type_projections,value_projections,type_literals,value_literals,constructors,group,parent,mutual_block,quotient_package plus rule constructor/constants/projections/literals. Parent is list of IDs. Exclude self and empty IDs; intersect with cached project key set. For each exact target replace adjacency by union of all non-value roles, DFS from literal riemannHypothesis, compute complement, restore and assert original 37561 reachable and 427950 edges. Filter generated-likely as RUN130. Count code lines by nested /- -/ comments, -- to end, string escapes, nonwhitespace outside comments. Direct jobs API confirmed 46167991747,46292558378,46437806433 each 3/3 completed successful; historical receipts only, no fresh Lean or theorem replacement. No verified net source subtraction, A1–C3 OPEN, D/E conditional, ten-page proof incomplete.

RESUME HERE: manager/URT/integration should compare a complete same-premise ratio proof body with the 22 full body-line budget (account for mixed statement line and all added code), then only if actually positive-net, map its real retained suppliers against the authenticated graph and authorize one matched replay; otherwise preserve all original imports and record first unpaid identity. Kernel lane must not promote these conditional ranges to deletion.
