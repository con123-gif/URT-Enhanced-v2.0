# RUN132 scalar rank replay — one-character parser repair

29 November 2026. Authenticated actual compiler receipt; proposed repair source-tested, not natively replayed. Compact upstream lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. User conceptual direction: URT navigation; mathematical proof and formal verification separate. Manager board 0cd1ccf604110801443deacf5cfdbf34d7039e90. Preserve RUN109/RUN119 and existing queue ownership.

Actual run 46287290844, persisted status a0dc1027a99d6b2d053d7f9ea5df96dd6ac3bff2, exit 1, 17:16:23 UTC. Independently downloaded artifact 15320668959 and checked ZIP SHA256 0826e14bc5822dd354b163c9e3383d0df48fa8b597238d11fcba94ae8cdd3139. Verified compiler JSON e12a9b00cedc10d7770a76d2f6556892005eeaad49b4862cb27155d3fae8edd1, rank source 54336336076ff949dfd949429850cad415590219cdbe78380df8ac7ec74aed4a, rank log f7b3909f3f3802a50774c3586e495b45b5d3d15128ea7cbcd651f90be78e624f against status manifest. Parsed actual steps: 42 recorded, 41 exit zero, 40 guard+axiom accepted. URTRun131RankStar exit 1 in 10.24s. All terminal flags false. Rank object not accepted.

Actual log:
```
URTRun131RankStar.lean:198:75: error: unexpected token 'open'; expected 'lemma'
RUN131_RANK_STAR_GUARDS_OK
'urt_spread_weaken' depends on axioms: [propext, Classical.choice, Quot.sound]
'urt_spread_enclosing_rank' depends on axioms: [propext, Classical.choice, Quot.sound]
'Data.urt_actual_nested_raw_ranks' depends on axioms: [propext, Classical.choice, Quot.sound]
'urt_run131_hybrid_star' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Unlike previous run, all four declarations report standard axioms, with no sorryAx in these reports, and the guard is printed. Previous mathematical scalar and namespace errors absent. Nevertheless the parser error makes the module fail, so no PASS or terminal graph.

## Exact repair for integration

At lines 197–200 a declaration doc comment (/--) is followed by a local namespace command (open Data in). Change only the initial /-- to /- so it is an ordinary comment and the same namespace command governs the same lemma. Unique anchor:

```lean
/-- Same original star statement, consuming the raw rank bridge and
peer conditional hybrid arithmetic theorem. No original star invocation. -/
open Data in
lemma urt_run131_hybrid_star
```

Replace the first three characters /-- by /-; keep every remaining byte. Python executed against authenticated source: unique old anchor, absent new anchor, exact reverse reconstruction, identical scoped lemma statement/body and identical guard/probe suffix. Original git blob a599523c3a7d715e8d32e7987d6c246ff137065d; proposed git blob 9c7b0d6596b5729eddce5f50aa6325f8e07f8994, SHA256 c1d23f02a300a2174fa63df206e4ab655724498d4a72d482ae29de5723dc59b0. Exactly one byte deleted. The preceding rank proof remains unchanged. No new mathematical assumption, no new Lean execution, no duplicate compute registration.

RESUME HERE: integration reconcile with any concurrent parser repair, apply this exact one-character fix to scalar continuation in the same workspace, require clean rc0 plus all four probes and guard, then actual terminal masks and constructor-inclusive graph. Do not rerun isolated scalar or prior accepted variants. Human A1–C3 still OPEN; no independent RH proof or dependency retirement claim.
