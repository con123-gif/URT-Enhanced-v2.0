# RUN132 consolidation: independent terminal guard coverage audit
29 November 2026. PARTIAL — source/receipt checks executed, proposed guard delta NOT kernel replayed.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Mission blob 1bcc460bf4a9049ab7897dba26b610ab463236ec, spine
b55b97803890ff1bc33b99f66d3b693350c1d753, ledger
82cde4e8320b751e9972b5b0bebe4fccd3b8ada9. SWARM/HANDOFF, five lightning
checkpoints, AGENTS and research protocol consulted. Prior order audit
fd68bca1014bb35c93aebeeb885518c00c36a573 retained; the live RUN132
stage now includes the fourth marked-prefix substitution. Peer 71ad8e8
owns the subsequent paired geometry caller; do not duplicate it.

## Scope and actual evidence
- Registered integration/RUN132_SHARED_REPLAY.py blob
  bd1531b5c5eb03e1de0bd75b24ff9fdbb75098f4; stage blob
  ee77e557f4894bf9188dbb429eb29e411f559882. All ten A1/EXTRA source
  pins checked against current branch; all matched, and explicit imports
  inspected. No changed Lean source proposed here.
- Actual RUN119 confluence Actions 46232195227, status blob
  9e0f7f8ddd15c7af360d72208e82dfc23bee423b, exit 0 at 06:30:56 UTC;
  comparison blob 39a271d8e5f1e7e279765c62a93b0bf7fa781c98, all 74
  guards true; union 4dbfe9c9caaf274cbb61d81136236894ce1cad35.
  Frozen RUN109 root 207825 nodes, RUN119 207937, verified in union;
  RUN119 audit-8 blob ed10e9e3e7eecc6688f223d1c909aa00b08c97b2,
  8760375 edges, no missing/bodyMissing/collectorUnresolved, standard
  three axioms, no sorry or unsafe/partial nodes. RUN109 jobs confirmed
  success. Preserve both exact root controls and all prior receipts.
- RUN132 compute/rh-compact-run132-same-q-terminal-20261129/status.json
  on cathedral-research-state still returned 404 when checked. This is
  no published receipt found, not proof of a compilation failure or success.

## Actual gap in acceptance criteria (V1/V2)
The new six-root runner requires 14 names and bans four at the terminal
bit 32. Its proof-body transports check direct source edges, but its
recursive acceptance tests no longer explicitly ban the earlier
riemannZeta_eq_zero_re or run91_original_star_control, nor do they
test the old native and RUN119 transport names as forbidden at bit 32.
Old roots MUST remain at bits 1 and 2; absence at all roots would be wrong.
A correct theorem can still fail a stricter route-identity check. A
failed route check calls for inspecting the first surviving path, not
claiming a contradiction or deleting a declaration.

The existing actual tail budget declaration calls the weighted budget,
margin and selected-tail suppliers; the selected-tail declaration calls
the actual three-branch gauge. The same-q caller calls the nested
family/star and tail-from-image2; nested family calls basis extension and
block index join; rank selection calls the accepted B4 spread supplier.
The current recursive REQUIRED list does not independently attest these
lower interfaces. Local direct guards remain important; the new check
makes their intended transitive path explicit in the terminal receipt.

Source anchors (16 checks, all executed and matched):
- integration/2026-11-29_RUN130_ACTUAL_TAIL_BUDGET.lean
  8d7c6fb0d1e938626e8ea90cc4d1d73179aeb56a
- integration/2026-11-29_RUN129_ACTUAL_PRIME_GAUGE_JUNCTION.lean
  82e2ea8bad090bdb9b1794e6ab5a469a82ed6d8c
- audit/2026-11-29_SAME_Q_RANK_FAMILY_JUNCTION.lean
  f548f859c87069975ad2a2aeb07da7ecdfe00782
- integration/2026-11-28_URT_NESTED_HYBRID_FAMILY.lean
  d0efb13078a11f5c35c8b628ef73f6fbde023416
- integration/2026-11-29_RUN131_DIRECT_FULL_RANK_STAR.lean
  f212a090edb0aef061f68467c6d680295f4ea5e5
Original ShortAndEnough b99eea0689be372d84362c58272b705e104b6a3a,
FillingTheorem 801448ae9b895babd0d69dc4f7967d86eb006e76 reread.
No independent proof of their deep suppliers claimed.

## Compact delta for integration (existing replay only)
Append the following names to q.REQUIRED and q.BANNED before constructing
TAIL/wanted. All use existing mask logic; no new theorem, queue, cold
build, changed hypothesis, or protected workflow edit.

    q.REQUIRED += [
        "Data.urt_integral_selected_tail",
        "Data.urt_actual_prime_gauge",
        "Data.audit_actual_prime_margin_from_source",
        "Data.urt_prime_J_weighted_budget",
        "Data.urt_prime_J_le_x_allowedLoss",
        "Data.audit_tail_of_image2",
        "Data.urt_hybrid_star_of_sets",
        "Data.urt_hybrid_family_of_sets",
        "urt_nested_short_basis",
        "Data.urt_indexLe_join",
        "Data.ramifiedColumns_fill_rows_run122"]
    q.BANNED += [
        "riemannZeta_eq_zero_re",
        "run91_original_star_control",
        "urt_native_zeta_line",
        "run119_a2_b4_paired_relative_star",
        "run119_a2_b4_paired_relative_primeError",
        "run119_a2_b4_paired_relative_right_half",
        "run119_a2_b4_paired_relative_zeta_line"]

Observe (do not require absence of) old A2 span, old marked index,
old family, original deep spread, crude rows, CostsSquares, lift-height.
Add Data.span_short_ramifiedColumns, Data.run90_squared_witness_integral_forms_long,
Data.ramifiedColumns_fill_rows and Filling.Fits.exists_translate_finrank_comap_le
to OBSERVED if not already recorded. The old A1 index absence from the
local prefix must be separately checked by its bit 8, not inferred from
the positive new A1 guard. Any observed old transitive dependency may
survive another valid path and is not a theorem failure by itself.

## Executed regression (connector JS, NOT actual kernel graph mutations)
For reproducibility, extract REQUIRED/BANNED lists from the pinned
runner using the q.NAME=[...] anchors; let R,B be those lists and
R2,B2 the additional lists above. The actual execution used these
operations (equivalent minimal script):
    const bit=32;
    const check=(m,r,b)=>r.every(n=>Boolean(m[n]&bit)) &&
                           b.every(n=>!(m[n]&bit));
    const clean=Object.fromEntries([...R,...R2].map(n=>[n,bit]));
    for (const n of B2) clean[n]=n==="urt_native_zeta_line"?1:
                                n.startsWith("run119")?2:0;
    const assert=(x)=>{if(!x)throw Error("guard regression")};
    assert(check(clean,R,B)&&check(clean,[...R,...R2],[...B,...B2]));
    for (const n of R2) {
      const m={...clean,[n]:0};
      assert(check(m,R,B)&&!check(m,[...R,...R2],[...B,...B2]));
    }
    for (const n of B2) {
      const m={...clean,[n]:clean[n]|bit};
      assert(check(m,R,B)&&!check(m,[...R,...R2],[...B,...B2]));
    }
All 11 missing-supplier and seven reintroduced-route mask controls
were accepted by the current guard subset and rejected by the amended
guard subset; clean control accepted by both. These are artificial
mask controls demonstrating a gap in the acceptance predicate, NOT
actual counterexamples to the compiled mathematical theorem or a claim
that any forbidden path really survives. Existing native graph checks
and local direct guards are not replaced. Earlier native evidence is
untouched. No new Lean/rh_scan/prune/reduce/auto/frontier execution.

Adaptive selection: RUN132 is already queued; reject duplicate cold
build; reject reopening numeric budget or alternate C theorem.
Recompute resistance after matching ten pins and parent receipt: the
unattested shared tail/rank and earlier terminal shortcut masks are a
low-cost, actual caller verification junction. One mask extraction
can serve all these checks; no general O(N) proof discovery claim.

Manuscript-ready status delta: sections 2–5 retain one q, one nested
family and one paired relative C. Native RUN132 is still pending;
report exact masks for the complete tail/rank interface and prior
transport exclusions before marking any new route accepted. Keep all
deep A1–C3 hypotheses and frozen RUN109/RUN119 evidence.

RESUME HERE (integration/editor): read actual RUN132 receipt/first
diagnostic, then apply the guard delta to its exported membership
without rebuilding if the raw graph is available; otherwise carry
the exact delta into the next existing shared replay. Inspect any
failed mask before proceeding to peer geometry. No new variant or
duplicate queue registration. Human proof remains OPEN.
Verdict PARTIAL.
