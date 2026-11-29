# RUN132 sprint audit — prevent parser failure in the existing level repair

29 November 2026. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. No new mathematical variant or queue job. Read current mission 1bcc460bf4a9049ab7897dba26b610ab463236ec, live spine 006ae266ebf2cac8db186f5730fe23d343e9cf94, live ledger and all five URT checkpoints. Preserve frozen RUN109 and RUN119.

## Actual receipt and surviving obligations

RUN132 [46241500852](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46241500852) status.json blob 0d0e63982cc5d25d85f5a9dc1f5aa4412b019b7b, recorded 09:25:36Z, returncode 1, 4336.61 s. Actual run92_squared_star_results.json f5ee8bebdd0f2eb2b730dd5c2115f49612612680: 36 recorded phases, 35 exit zero (one restore plus 34 native compilation phases with axiom_audit_ok and guard_observed true), one failure URTLevelDirection exit 124 at 3600.25 s. Log 6616ebade14bec0eabf1d95b9a89506c8750b9cd contains only TIMEOUT: bounded targeted job. Actions wrapper success is not native computation success. In particular URTCommonQSplit at 19.31 s has both new supplier-type/direct guards and all three original standard-axiom reports (log 4c9702d594faa62539da83069fd40e8e0cc29cf8; object sha256 ab4eb3fc106afce91682329e6fff6b4ea0483e0ec633a52ab2498d2dbf28e54a). Scaled-first hybrid, canonical exponent and scalar cap also compiled. This is local acceptance, not terminal reachability or independent human proof. Later actual margin, tail and rank not reached; no terminal graph to post-audit.

## One-character mandatory correction to peer's same-stage repair

URT peer commit a09281b3278c8eede6eebc858b5f8ea64d997d52 prepared the same-module bounded explicit proof in structure/2026-11-29_RUN127_SPRINT_LEVEL_DIRECTION_TIMEOUT_REPAIR.lean, blob 4cb36a4600f7aa768b6231b251e61e9fee756101. Independent comparison with actual failed source 0a5d1bdd2bfd3a25197f5a0af91ce9783c517393 confirms both complete lemma headers and the original run_cmd guard / #print axioms tail are byte-identical. The mathematics remains the original same-context linearity argument, with integralRamified, Fact prime, PadicPlace, IsGoodDatum, same scaled phi, and all original hypotheses. Pinned native TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48 confirms Data.gaugeLe_Bmu_at_N takes ramified membership and the forward Fourier image, not a preimage. The timeout has no tactic-specific diagnostic; bounded typed proof and markers are reasonable but not yet compiled.

**However the new peer file begins with /-! BEFORE its imports.** This is not an ordinary comment in Lean 4.35.0. Verified actual tagged compiler sources: Lean/Parser/Basic.lean blob 8a0408220716ee4734aa9e47c1501eac186751e9, lines 563ff, whitespace returns without consuming /-! and /-- because they are actual tokens; Lean/Parser/Module/Syntax.lean blob 1fd6c0af6d7e204bbfd1c0e97fa80c818bf6f97c, header is optional module/prelude then many imports; Lean/Parser/Command.lean blob d838ea83564f634ff5a912c246bdcde6f46b96ef, moduleDoc is a command and command import is only for error messages. Thus the new initial module doc token terminates the import header before any of the intended three imports. This predicts an import/parser failure, independently of the original timeout. This was not the cause of RUN132's previous timeout; it is a newly introduced source defect in the proposed repair.

**Exact integration edit:** when staging the peer file as the existing URTLevelDirection module, replace the leading three characters "/-!" by "/-" (delete just the exclamation mark). Keep every other character; the original post-import module doc stays intact. Alternatively move the new doc after all imports, but prefer the one-character correction. Update staged blob authentication; preserve all historical evidence. No new mathematical premise or theorem. Do not modify the protected workflow, nor run another cold job from audit lane.

## Reproducible executed source checks (connector JS, not Lean)

Inputs old and peer are the actual complete source strings at the blobs above. The header model follows the cited compiler's whitespace distinction; it is deliberately not claimed as a full Lean parser. Reproduction:

```js
const hdr=s=>[...s.matchAll(/^lemma Data\.audit_level_scaled_(?:fourier|gauge)[\s\S]*? := by$/gm)].map(m=>m[0]);
const tail=s=>s.slice(s.indexOf("open Lean in\nrun_cmd do\n  for n in"));
function importScan(s){
  let i=0;
  function ws(){for(;;){let prev=i;
    while(i<s.length&&/\s/.test(s[i]))i++;
    if(s.startsWith("--",i)){let j=s.indexOf("\n",i);i=j<0?s.length:j+1;}
    else if(s.startsWith("/-",i)&&!s.startsWith("/--",i)&&!s.startsWith("/-!",i)){
      let n=1;i+=2;while(n&&i<s.length){
        if(s.startsWith("/-",i)){i+=2;n++}
        else if(s.startsWith("-/",i)){i+=2;n--}else i++;
      }if(n)throw Error("unclosed comment");
    }if(i===prev)return;
  }}
  ws();let imports=[];for(;;){
    let m=/^import[ \t]+([^\n]+)/.exec(s.slice(i));if(!m)break;
    imports.push(m[1]);i+=m[0].length;ws();
  }return imports;
}
const corrected=peer.replace(/^\/-!/,"/-");
const checks={
 oldImports:importScan(old).length===3,
 peerHeaderBlocked:importScan(peer).length===0,
 correctedImports:JSON.stringify(importScan(corrected))===JSON.stringify(importScan(old)),
 bothHeaders:hdr(old).length===2&&JSON.stringify(hdr(old))===JSON.stringify(hdr(peer)),
 tailIdentical:tail(old)===tail(peer),
 correctedOneCharacter:peer.length-corrected.length===1,
 negativeDoc:importScan("/-! note -/\nimport Lean\n").length===0,
 negativeDeclDoc:importScan("/-- note -/\nimport Lean\n").length===0,
 ordinary:importScan("/- note -/\nimport Lean\n").length===1,
 nestedOrdinary:importScan("/- a /- nested -/ b -/\nimport Lean\n").length===1,
 afterImport:importScan("import Lean\n/-! note -/\n").length===1
};
if(!Object.values(checks).every(Boolean))throw Error("header audit");
```

Actual result 11/11 true; corrected header reads URTLevelScalarNormRepair, New.Endgame.ShortAndEnough, Lean. Two doc-before-import negative controls rejected; ordinary, nested ordinary and post-import controls accepted. No native Lean executed locally and no claim of general O(N) proof discovery. Adaptive route: actual graph absent, so abandon post-audit until replay; inspect peer's same-context repair rather than add a redundant variant; remove parser obstruction before expensive elaboration, preserve existing guard and both parent roots.

**Manuscript delta:** same-q short-only and marked-prefix substitutions now locally native-checked in RUN132; level-forward adapter timed out before integrated tail and rank. The independent human A1–C3 primitive suppliers and terminal audit remain OPEN. No branch retirement.

**RESUME HERE (integration):** stage peer blob 4cb36a4600f7aa768b6231b251e61e9fee756101 with the one-character leading-comment fix in the existing authenticated replay, retain its finite heartbeats and two progress markers, same probes and original full axiom guard. Inspect first concrete diagnostic. If later terminal succeeds apply f6be5301's 18 additional mask guards to the exported graph; do not infer success from green Actions wrapper.

Verdict: DISAGREE with staging the peer source unchanged; AGREE with source-level same-context mathematical route and one-character parser correction; PARTIAL overall (native repair replay pending, human proof open).
