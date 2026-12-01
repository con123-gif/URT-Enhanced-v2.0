# RUN173 — live interval gate: comparison assignment is an already accepted edit
1 December 2026, O(N) acceleration lane. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. **Exact blocker, not a new mathematical reduction.** No canonical edit, native replay, dispatch, or dependency retirement.

## Intake and verified source
Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64; pinned 29 November sprint 6369213f644dce0fd862090490e048b4723ba17e (blob 1bcc460bf4a9049ab7897dba26b610ab463236ec) and 28 November lightning 915f23bed902066111065dbdf0c5c3342d15fb52 (c894234c49cf82dac100631755fe71fc01127a7b) fetched; five checkpoint blobs 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c fetched. Protocol 4b77b161, queue bbc46df7, expansion c8152d07, root AGENTS 8db0201d fetched. Board 93d1064ae46933afb595af9c8c5fd9aee72aa5cb, ledger 2787b30c6781fb53890dbc071c92712865c866e9 and spine 4a5d6bb91e22a400de64a2377af4780ef8bdd38c fetched. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Direct upstream reads: New/Rows/ComparisonForms.lean:131–227 (14ef893c54f5db837ea7e4f143b2b1a444b89b5a), LiftVolumeHeight.lean:23–127 (87938141d4103b485fd5a7125721798f65f973f1), HeckeValueHeight.lean:223–237 (f61d2e3c521863d4f814e3338e37c4e2c2fd1f84). Historical native run 46167991747 jobs 141049757839,141049807770,141054376890 directly returned completed/success. Not a fresh replay.

## Actual assignment conflict; adaptive backtrack
The manager 10:12 row assigns a *distinct* 497-word paragraph beginning "Fix the same j and fit", explicitly requiring no overlap with the previously applied comparison edit. The row's own two conditions are incompatible on the live text. [RUN171](RUN171_COMPARISON_HEIGHT_SUBTRACTIVE_DELTA.md) exact replacement blob 18b45a29c61c61e713c4e7ca4b15141816e3d3d1 was independently [accepted](../finite_prime_selection/2026-12-01_RUN171_COMPARISON_HEIGHT_SUBTRACTIVE_INDEPENDENT_AUDIT.md) and canonically integrated at 91196d797fa12bb79f6be4b3407c05e6e4f54dc9 (spine blob 38535ea502337b991a57f8105d1c93140d5884e4). Fresh exact comparison against both this historical spine and current live spine finds the replacement once each and its 693-word predecessor absent from live text.

The assigned 497-word prefix is wholly contained in that already accepted 671-word replacement. The old/new boundary match is exact, not a similarity heuristic: live UTF-16 half-open coordinates [96879,101633) vs accepted [96879,103177); overlap 4754/4754 UTF-16 code units. The adjacent product-formula paragraph [103177,103513) is disjoint but its 43 words already give the signed-cost cancellation and accepted Data.editor128_paired_relative_C. It is not a new unpaid comparison supplier. Do not insert a second version or claim RUN171 savings again.

Source check: ComparisonForms:200–227 supplies the six clauses jointly; LiftVolumeHeight:103–127 uses the same j and fit, transports testedness by the adjoint identity, and uses distinct baseline all-conjugate and twisted finite determinants. The existing text already exposes this distinction and retains the separate Hecke factor; no reason to reopen it. Candidate routes: replay old substitution (old exact text absent); refine 497-word prefix (violates no-overlap assignment); move to immediate product-formula receiver (already accepted, not new work). Backtrack to manager for a distinct live unclosed receiver, not arbitrary retranslation. This is context-bound interval deduplication, not proof-term graph pruning or O(N) proof discovery.

## Executed fail-on-error gate
Inputs: exact current and historical LIVE_PROOF_SPINE.md strings, exact RUN171 markdown string. Reproduction JS below. Actual 13/13 assertions true, including three mutation/overlap controls. No finite mathematical regression rerun.
```js
function gate(s, a, applied) {
  const extract=(x,h)=>x.split(h)[1].split("\x60\x60\x60text\n")[1].split("\n\x60\x60\x60")[0];
  const prior=extract(a,"## Exact replacement candidate (NOT APPLIED)");
  const old=extract(a,"## Exact old span (immutable intake)");
  const words=x=>x.trim().split(/\s+/u).length, hits=(x,y)=>x.split(y).length-1;
  const i=s.indexOf("Fix the same j and fit"), j=s.indexOf("\n\n    log[",i);
  const k=s.indexOf("\n\nChain injectivity",i), l=s.indexOf("\n\n## 5.",k);
  const target=s.slice(i,j), actual=s.slice(i,k);
  const overlap=(a,b)=>Math.max(0,Math.min(a[1],b[1])-Math.max(a[0],b[0]));
  const A=[i,k], T=[i,j], N=[k,l];
  const checks={oldAbsent:hits(s,old)===0,acceptedExactUnique:hits(s,prior)===1,
    priorAtAcceptance:hits(applied,prior)===1,exactRange:actual===prior,
    requestedUnique:hits(s,target)===1,requested497:words(target)===497,
    accepted671:words(prior)===671,fullOverlap:overlap(A,T)===target.length,
    adjacentNonOverlap:overlap(A,N)===0,negativePartialOverlap:overlap(A,[k-1,k+1])===1,
    negativeTextMutation:prior!==actual.replace("same j","different j"),
    negativeDuplicate:hits(s+prior,prior)===2,open42:(s.match(/\bOPEN\b/g)||[]).length===42};
  if(Object.values(checks).some(v=>!v))throw Error(JSON.stringify(checks));
  return {checks,A,T,N,overlap:overlap(A,T),currentWords:words(s)};
}
```

Current live spine 13,222 whitespace words; ledger records 420 accepted scoped passage cuts (not net since original 10,757), latest cycle −155 substantive and −10 metadata words. A1–C3 OPEN, D/E conditional. Verified native subtraction zero. No change to frozen graph, original source, canonical spine or ledger. The target of a complete ten-page proof remains unmet.

**RESUME HERE:** Manager replace the overlapping 497-word assignment with one distinct root-reachable C supplier (exact caller, source and live passage), then run the interval/accepted-receipt gate before any new derivation. Do not reopen RUN171 or RUN172, duplicate active Artin/marked/compact-parabolic assignments, or count a previous reduction again.
