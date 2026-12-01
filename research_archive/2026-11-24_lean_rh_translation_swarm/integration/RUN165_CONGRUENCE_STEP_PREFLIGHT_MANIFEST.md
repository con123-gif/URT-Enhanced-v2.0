# RUN165 — common-parameter / congruence-step source-only preflight manifest
1 December 2026, integration. Assigned by manager 30 November 23:14 board. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. No mathematical replacement, no native run, no dispatch. Read current mission, pinned 6369213f and 915f23be directives, five URT checkpoints, root AGENTS, SWARM_PROTOCOL, HANDOFF_QUEUE, latest ledger and spine; manager's distinct common-parameter assignments take precedence. The editor's 23:52 update has 11395 whitespace words; A1–C3 OPEN, D/E conditional. Preserve baseline 46167991747 and accepted descendants including literal original 46437806433. The old Hecke candidate stays cancelled.

## Exact old-source manifest (not a patch)
The SHA256 fields are hashes of complete UTF-8 connector-fetched texts at the pinned commit, not blob IDs or invented candidate hashes. On a native checkout independently recompute with sha256sum over exact bytes; reject any discrepancy including final LF or Unicode. Slice hashes include the terminating LF. This is a machine-readable intake block; the existing RUN157 patch schema is distinct. Null candidate and approvals deliberately fail its positive-net gate.

```json
{
  "schema": "RUN165-source-only-preflight-intake-v1",
  "pin": "72fead102f663d5c7a407964a13dc0cf9d977207",
  "lean": "4.35.0",
  "mathlib": "56a005855ea17e0b0958f73ec801ae140b0a1679",
  "manager_board_blob": "1a6680476104f81921610e3d82e2b0d95d7b80bd",
  "live_spine_blob": "78427280827195544489da47c1206885bcaf668d",
  "live_ledger_blob": "2ca9a5515fe896ceff4996ec9a446d24305a5853",
  "source_files": [
    {
      "path": "grh-compact/src/Lib/Shimura/CongruenceRelation/CongruenceStep.lean",
      "git_blob": "fa7480e3eec58abe19bbdf61dfa5598e6b722159",
      "old_sha256": "49ad1495ab8ab55f728356b9ebdad2d27663688839dbd554043079ab61254f60"
    },
    {
      "path": "grh-compact/src/Lib/Shimura/CongruenceRelation/KernelReduction.lean",
      "git_blob": "f0243554a3555783bb3baf60ff804311727942d9",
      "old_sha256": "cddc779ce751d2be2eed0a1dcdb45f6c8bff34a2187025672ba9b73842e048e8"
    },
    {
      "path": "grh-compact/src/Lib/Shimura/IntegralModel/UniversalPoints.lean",
      "git_blob": "351bd08e69b067f029357acbe4de7f8d7e87d6ac",
      "old_sha256": "08bbeabc1c77982fd6cdd227db6d6d23b9195afe3d9cf532413c45c5d2205737"
    },
    {
      "path": "grh-compact/src/Main.lean",
      "git_blob": "a5d8389131c985a0b54ce5b0e778ee5c8126a997",
      "old_sha256": "e831c518e29e2f1bc06965cda6fed7a8ea77740915c64fdbb96639126ff1c013"
    },
    {
      "path": "grh-compact/src/New/Main.lean",
      "git_blob": "198ed5bf26aa294898931e0649bc2b88f1389f65",
      "old_sha256": "b6b285737cc0c306f380442eae279fd3127693c1074e7978d80f8ffd14f4078e"
    },
    {
      "path": "grh-compact/lakefile.toml",
      "git_blob": "171c6a3a8cf59aaf629a4a2c8b5533ae1e80c611",
      "old_sha256": "f36c58efd8ff5e936868990c4ce23598d84dd3c2acf0cd1c64423fcd888c6010"
    }
  ],
  "caller": {
    "file": "grh-compact/src/Lib/Shimura/CongruenceRelation/CongruenceStep.lean",
    "lines": [
      84,
      112
    ],
    "sha256": "84a91e262ca493933031b14d1311fa255e987a9d7727d8ffaef8a310c3d7d4dd",
    "physical_lines": 29,
    "blocks": [
      {
        "label": "M fibre",
        "start": 84,
        "end": 89,
        "physical_lines": 6,
        "sha256": "f8506bc3d4d923ccb17a363a2f4e6331e272d446969c49e904aa38c039f733c6"
      },
      {
        "label": "Y annihilation",
        "start": 90,
        "end": 92,
        "physical_lines": 3,
        "sha256": "a7c9e4b57997c7f64a6443b8b0fbb0250443db5f2b88308ba5fa6d15149f3941"
      },
      {
        "label": "scaled factorization",
        "start": 93,
        "end": 101,
        "physical_lines": 9,
        "sha256": "d683739a48c9caed8542baca5cd5d230b5fa2b9a29d387d2d338754b890c64c6"
      },
      {
        "label": "P pairing",
        "start": 102,
        "end": 103,
        "physical_lines": 2,
        "sha256": "59d05fb76884f31d4975a63d0f184fed4bb420a6ac256f92f02c751c1bb2aa86"
      },
      {
        "label": "W and equal image",
        "start": 104,
        "end": 107,
        "physical_lines": 4,
        "sha256": "75833e1a663a1f3c854910bdb0c279a45c7a8266c62fc8fdde84af8a7a51381a"
      },
      {
        "label": "unscaled j",
        "start": 108,
        "end": 112,
        "physical_lines": 5,
        "sha256": "a9837801dc83c7306d15037d39a0aedec9423e65942966c02d8f95d740cf4f4a"
      }
    ]
  },
  "parameter": {
    "file": "grh-compact/src/Lib/Shimura/CongruenceRelation/KernelReduction.lean",
    "lines": [
      147,
      200
    ],
    "sha256": "95dde767efe1a5013dc49850b06466c595ce9f05bfebf229aef77547ced69e17",
    "physical_lines": 54
  },
  "candidate": null,
  "manager_preflight_approval": null,
  "manager_replay_approval": null,
  "original_code_lines": 76149,
  "matched_comparator_code_lines": 76144,
  "native_import_crosscheck": false,
  "cache_authenticated_this_run": false,
  "native_replayed": false,
  "verified_net_reduction": 0
}
```

## Actual caller boundary and adaptive decision
At CongruenceStep:84–112 there are 29 physical nonblank source lines. M at 84–89 is fibre count, Y at 90–92 is scalar annihilation, 93–101 uses the common parameter to obtain scaled factorization, P at 102–103 is the pairing receiver, 104–107 chooses W and proves equal image, 108–112 unscales j. The unchanged receiver at 113–122 explicitly uses P 1 at 118, and the original unscaled j and hj. **A patch that erases P along with the scaled argument breaks a live consumer outside its advertised interval.** Keep P or provide its exact replacement in the same cost and changed-file manifest. Preserve full universal signature 23–31, including common W before pair selection, K at 74–81, both scaled inclusions, finite-local Noetherian tests, theta rigidity and pairings. KernelReduction:147–200 has 54 physical lines including the quantifier order (one tau before all isogenies and maps) and tangent colon argument. A field-point substitute cannot pay the nonreduced test. No new mathematical result or claim that all 54 lines can be retired.

Reject a local M simplification as a reason to drop shared parameter/pairing machinery. Recompute: if P retained, a patch to the remaining caller has at most 27 original physical lines; a whole interval patch has at most 29. Only the full same-scope code count is decisive; physical bounds are planning hints, not savings. A change to KernelReduction triggers a separate changed-module seed; no presumed reverse cone size. Do not turn a candidate human derivation into a compiled proof assertion. Character-boxes and translator's shared conditional receiver awaits formal audit, while the common parameter remains unpaid. This source-only manifest pins the exact old bytes and identifies the cross-boundary P guard; no graph rescan or native rh_scan/prune/reduce/auto/frontier executed.

## Existing driver and execution prerequisites
1. After manager approves a *complete* candidate, generate approved_patch.json with pin, immutable approval reference, positive minimum_net_code_lines and changes of {path,old_sha256,new_sha256,new_text}. Each file's new_sha256 must be computed from its complete new UTF-8 text. Include every changed helper; no edited Main or Statements, no unnoticed source addition. The old hash above must match the full git show bytes. Reuse immutable integration/RUN157_MATCHED_REVERSE_CACHE_STAGE.mjs (eed3a0476621f65b78029c41de7ab995d117e64e):
   node RUN157_MATCHED_REVERSE_CACHE_STAGE.mjs UPSTREAM_GIT_CHECKOUT APPROVED_PATCH.json NEW_STAGE_DIR
   Require actual counts before=76144, after<76144 and savings >= reviewed threshold, roster 794. Source-only stage is not an approval or proof.
2. RUN164 contract (560a8bc7fd46c5aa8400be30804b9c39ad8661e8) applies exactly. Existing accepted original driver command (not a new execution):
   python3 2026-11-30_LITERAL_MAIN_CACHE_EXPORT.py --compact-root PRISTINE/grh-compact --lean-bin PINNED_LEAN_BIN --cache-zip BASE.zip --extension-zip EXT.zip --out NEW_EVIDENCE --mode direct
   Driver blob 1866c8cf98f6ec47b41580565e03e613451bcbb7; wrapper RUN156_LITERAL_MAIN_CACHED_QUEUE.py 1936d2bb4c9330295f8edaf1fe56fdf86c3d050e. Wrapper uses temporary checkout and removes it on exit: its accepted receipt is not a persistent native workspace. The required missing prerequisite is two independent pristine worktrees with authenticated base/extension archives, pinned compiler and Mathlib, original 792 nonentry objects, plus manager-approved bootstrap of the two original entries. Do not run the full export solely for this preflight; factor its verified restore/entry sections in a separate approved helper or retain an authenticated workspace. Driver itself must remain immutable. No candidate/approval/native workspace available in this session.
3. Move immutable RUN157 archives aside; place worktrees at the expected stage paths. Bootstrap original New/Main then Main with original options incl -Ddebug.skipKernelTC=false -j 2 before applying changed bytes and comparator projection. Use private package/build roots (no writable aliases); preserve original source/config hashes and all companion objects in the initial inventory. Under each own normalized pinned Lake environment, run node RUN158_SPREAD_IMPORT_CROSSCHECK.mjs ABS_STAGE/source_stage.json comparator NEW_RECEIPT and candidate separately (blob cde893cf4353736a55fb9ea4d20a093802b98f0c). Require 794 modules, exact source hashes, both native header/deps interfaces, resolved external module hashes and package revisions; no diagnostics. 
4. Candidate invalidate set is reverse closure in UNION(old,new) native import graph of actual changed modules plus Main/New.Main; candidate live set is forward closure of Main in new graph. Rebuild dependency-first intersection, invalidate excluded nonlive too; reuse only live minus invalidate, no reuse import into invalidate. Comparator uses old graph and both entries. Verify equal sets/order with stage manifest, exact bound and final authorization. Remove all same-module companions from both private lib/ir, including traces; no stale or unrecognized artifacts. Then direct Lean and original exact type/universe/body-edge guards, native axiom and constructor-inclusive two-root closure audits. No cold build or alternate RH theorem shortcut. Actual persisted exit/guards and matched source comparison are required for accepted reduction; clean rebuild separate.

## Executed source checks
23/23 assertions executed in this session: SHA256 empty/abc controls, six pinned blobs, ten caller anchor checks, two parameter anchors, two count checks and live external receiver check. Hash calculations are on connector texts; no native checkout read, cache verification or compiled proof. Historical 12/12 jobs and 207754-node literal closure retained as prior receipts, not rerun. No net verified source reduction, no general O(N) discovery claim. 

**RESUME HERE / HANDOFF manager:** obtain audited literal positive-net patch for CongruenceStep and/or KernelReduction; preserve P 1 receiver or pay its replacement. Verify complete-file hashes against manifest, then run the existing RUN157 source-only command in an authenticated pinned checkout under manager approval. Return full cost and provisional cone, not a replay request until native preflight and budget gates are paid.
