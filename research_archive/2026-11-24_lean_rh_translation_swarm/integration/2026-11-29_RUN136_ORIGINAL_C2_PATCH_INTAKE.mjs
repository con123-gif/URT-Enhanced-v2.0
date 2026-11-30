/*
RUN136 integration — original-source patch intake, 29 November 2026 23:59 GMT.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. Manager 23:12 board; peer RUN141
cdd0455370dd0419b012041daa4b2f05a6be2604; editor head 618a14ab912b5a71d4a40e04507d91c82208a6d3.
Read current mission, ledger, spine, manager, AGENTS/SWARM, five lightning checkpoints.
RUN132 jobs pick/run/record freshly read all success; no new native build. All accepted evidence frozen.

Exact six-clause map: ComparisonForms.lean 200–206 -> LiftVolumeHeight.lean 108–127.
H: gamma nonzero and squared Hecke ratio -> 114–115 nonzero, 124–125 cancellation.
ad: same u_t*gl_t=gamma_t A -> 111 testedness and 113 determinant relation.
sur: A onto -> 115 range_eq_top, nonzero determinant. Detection used twice at ComparisonForms
212 and 218 (kappa nonzero and surjectivity). Preserve both.
tst: all original tested subspaces -> 120 arch and 127 p-adic norm bounds.
int: same coprime twist, conjugate embedding gauge -> 127.
S: all untwisted embeddings and table vectors -> 120 arch norm.
Same D,j,theta,beta from O.denominator_le j. Detector Separation 199–201 retains all i,zeta,
actual quotient measure and all near-max/approximation/isolation/reproduction premises.

Adaptive route: no saving by editing 28-line wrapper; 38-line detector retains deep suppliers.
Peer RUN141 gives signed-pivot human argument at Lib/DiscreteSeries/Holomorphic/NearMaximum.lean
80–118 (39 lines). Select original-source intake at this exact body, not a wrapper. Outer theorem
27–31, local K 32–35 and all surrounding code byte-identical. Missing reviewed Lean construction:
ordered signed Gram factorization with nonzero leading minors and exact diagonal pivots,
IsBorelMatrix and reindexing. No positive candidate supplied. Native original stays selected.
First trial of partial header graph expected direct NearMaximum->NaturalFormNear reverse edge:
failed, since intermediary modules are absent. Corrected: verified two actually present edges
and explicitly reject treating partial graph as full closure. Full authenticated manifest required.
Second trial H anchor was off by one line; corrected to check actual caller text.

Executed connector JS 21 checks: reversible; short invalid fixture never authorized; no-op; placeholder; changed signature; out-of-scope edit; import; metaprogram; RH shortcut; empty; nested comment count; actual NaturalFormNear reverse edge; actual ComparisonForms reverse edge; partial graph cannot certify NearMaximum importer; H; ad; sur; tst; int; S; two detector branches.
Actual directly fetched source counts (physical/nonblank/code): [["Lib/DiscreteSeries/Holomorphic/NearMaximum.lean",[118,113,101]],["New/Rows/Separation.lean",[236,208,167]],["New/Rows/ComparisonForms.lean",[227,204,164]],["New/Rows/LiftVolumeHeight.lean",[127,114,89]],["New/Rows/NaturalFormNear.lean",[146,134,120]]].
Intentionally INVALID short rfl fixture: {"original":[118,113,101],"candidate":[80,75,63],"delta":-38,"reversible":true,"sourcePreflightOnly":true,"nativeVerified":false,"approvedForReplay":false}. Not a saving or a proposed proof.
No full graph artifact downloaded, no Lean execution, no general O(N) discovery claim.

Usage: node THIS.mjs pinned/NearMaximum.lean candidate/NearMaximum.lean authenticated/scope.json
The CLI checks original blob and full RUN136 manifest digest/794 modules/76149 code lines and
computes reverse import invalidation. CLI itself not executed here; only pure functions tested.
Predicted whole-scope count assumes every other original byte and non-Mathlib source is unchanged;
must verify full candidate manifest before replay. Lexical checks not a substitute for kernel.
No overlay imports, copying proof bodies from original precompiled objects, new helpers or hidden
metaprograms; build separately with fresh object root, invalidate all reverse importers including
Main, reject shadow modules, changed toolchain/Mathlib/LEAN_PATH or stale objects.
Require explicit manager approval and independent signed-pivot review before CI. Run original
literal RH gate (audit/2026-11-29_RUN137_LITERAL_RH_ROOT_GATE.mjs plus import provenance audit
a2d029282a91c748b808d2e2e8a886a4065599a6); exact type/universe guard, native controls, standard
axioms, clean native exits, constructor-inclusive root audit. Bind all hashes and receipts to
same candidate. Compare full source count after equivalent replay. Never delete original evidence.
RESUME HERE: obtain a peer-reviewed shorter Lean proof of exact K in-place; run preflight on
authenticated original workspace, submit for manager approval. If no smaller proof, keep original
and use human signed-pivot paragraph only. HANDOFF manager/editor/kernel/URT.
A1–C3 human OPEN, D/E conditional, original Main replay unaccepted. No source retired.
*/
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
function need(x,m){if(!x)throw Error(m)}
function scan(s){let depth=0,str=false;let ls=s.split("\n");if(ls.at(-1)==="")ls.pop();let clean=ls.map(l=>{let o="";for(let i=0;i<l.length;){let t=l.slice(i,i+2);if(depth){if(t==="/-"){depth++;i+=2}else if(t==="-/"){depth--;i+=2}else i++}else if(str){let c=l[i++];o+=c;if(c==="\\"&&i<l.length)o+=l[i++];else if(c==='"')str=false}else if(t==="--")break;else if(t==="/-"){depth++;o+=" ";i+=2}else{let c=l[i++];o+=c;str=c==='"'}}return o});need(!depth&&!str,"unclosed comment/string");let imports=[],header=true;for(const l of clean){if(!l.trim())continue;let m=l.match(/^\s*import\s+([\p{L}\p{N}_.]+(?:\s+[\p{L}\p{N}_.]+)*)\s*$/u);if(m){need(header,"late import");imports.push(...m[1].split(/\s+/))}else if(!(header&&["prelude","module"].includes(l.trim())))header=false}return {imports,counts:[ls.length,ls.filter(l=>l.trim()).length,clean.filter(l=>l.trim()).length]}}
function preflight(old,cand){const a=old.split("\n");need(a[79].startsWith("  clear! F; obtain")&&a[117]==="  grind [BlockTriangular, of_apply]","range anchors");const pre=a.slice(0,79).join("\n")+"\n",post="\n"+a.slice(118).join("\n");need(cand.startsWith(pre)&&cand.endsWith(post),"outside allowed body changed");const block=cand.slice(pre.length,cand.length-post.length);need(block.trim()&&block.split("\n").every(l=>!l.trim()||/^\s{2,}\S/.test(l)),"invalid body");need(!/\b(sorry|admit|sorryAx|axiom|unsafe|partial|run_cmd|set_option|import|elab|macro|native_decide|implemented_by|riemannHypothesis)\b/.test(block),"forbidden token");const x=scan(old),y=scan(cand);need(JSON.stringify(x.imports)===JSON.stringify(y.imports),"header changed");need(y.counts[2]<x.counts[2],"not subtractive");return {original:x.counts,candidate:y.counts,delta:y.counts[2]-x.counts[2],reversible:pre+a.slice(79,118).join("\n")+post===old,sourcePreflightOnly:true,nativeVerified:false,approvedForReplay:false}}
function invalidate(g,changed){need(Object.hasOwn(g,changed),"unknown module");const rev={};for(const [u,ds] of Object.entries(g))for(const d of ds)if(Object.hasOwn(g,d))(rev[d]??=[]).push(u);const seen=new Set([changed]),q=[changed];for(let i=0;i<q.length;i++)for(const u of rev[q[i]]??[])if(!seen.has(u)){seen.add(u);q.push(u)}return [...seen].sort()}
const args=process.argv.slice(2);need(args.length===3,"original candidate manifest required");const [o,c,m]=args.map(p=>readFileSync(p));const blob=createHash("sha1").update("blob "+o.length+"\0").update(o).digest("hex");need(blob==="dbbca26cdd462dedf352f136a493f43596ba68f1","wrong source");need(createHash("sha256").update(m).digest("hex")==="638289e4462a3b03a02d0960bd7413e1b6925d9de13d859c29e94c2fb4c3df1d","wrong manifest");const base=Object.fromEntries(Object.entries(JSON.parse(m)).filter(([k,v])=>v.original));need(Object.keys(base).length===794&&Object.values(base).reduce((s,v)=>s+v.counts[2],0)===76149,"wrong original scope");const target="Lib.DiscreteSeries.Holomorphic.NearMaximum";need(base[target].blob===blob,"manifest source mismatch");need(JSON.stringify(scan(o.toString("utf8")).imports)===JSON.stringify(base[target].imports),"manifest imports mismatch");const r=preflight(o.toString("utf8"),c.toString("utf8")),invalidated=invalidate(Object.fromEntries(Object.entries(base).map(([k,v])=>[k,v.imports])),target);need(invalidated.includes("Main"),"Main not invalidated");console.log(JSON.stringify({...r,predictedWholeScopeCode:76149+r.delta,invalidated,fullCandidateManifestVerified:false},null,2));
