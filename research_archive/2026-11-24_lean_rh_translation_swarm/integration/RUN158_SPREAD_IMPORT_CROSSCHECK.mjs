/* RUN158 — original spread junction import crosscheck, 30 Nov 2026.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Source 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Manager 16:15 board; canonical ledger 16:59 (spine ee3ece0b177cb1fad360113b51cdf8763bef7f95, 9796 words).
RUN157 stage 3bee0f1199063b468e8fa4e4bf9c0b34d99ab7e3; RUN130 source-owned census, original cached export 46437806433. Direct actual job lists 46167991747 / 46232195227 / 46292558378 / 46437806433: 12/12 completed/success. No new replay.

RESULT: 10/10 pure JS checks executed in connector JS environment, same functions below:
- pinned spread reverse lower bound 9
- literal entry reverse lower bound 2
- native header positive
- native parse errors rejected
- native missing result rejected
- implicit Init deduplicated and excluded locally
- missing local import rejected
- old/new plan and off-root invalidation
- invalid order rejected
- off-root stale object rejected

Adaptive reverse import trace: GitHub code search exact import phrases, 9 queries, all complete responses for indexed branch, then every candidate header read at literal source pin, nine edges confirmed; default branch indexing is NOT a completeness guarantee at the pin. Pinned direct headers below. Local reverse propagation from Moments discovers FillingTheorem, bifurcates into SeesawTheorem and ComparisonForms, follows ShortAndEnough and LiftVolumeHeight, merges at LongForms, then New.Main and Main. Lower bound 9 invalidated modules if only Moments changes and its import edges/these downstream sources remain unchanged, vs 2 entry modules for comparator. At most 785 original modules reusable in that case; upper bound 794 invalidated. Recompute on actual complete old/new native graph, no claim that nine is exact or that modules imply proof size/time. Candidate with changed downstream imports may change the live rebuild set; old edges still invalidate. Nine modules have 1396 physical split-lines in retrieved source (including trailing newline entries), not a code cost or timing estimate. No native build, no source deletion. 

Pinned blobs:
Moments ec2cb964ede0d5eeae41a077dc6dbfface9c0444
FillingTheorem 801448ae9b895babd0d69dc4f7967d86eb006e76
SeesawTheorem 0e6f5541f15ddb75c30751d22163bfdbd4194d91
ComparisonForms 14ef893c54f5db837ea7e4f143b2b1a444b89b5a
ShortAndEnough b99eea0689be372d84362c58272b705e104b6a3a
LiftVolumeHeight 87938141d4103b485fd5a7125721798f65f973f1
LongForms 9eff36cf003ac398fbd24361e80e95a03d0b0e05
New.Main 198ed5bf26aa294898931e0649bc2b88f1389f65
Main a5d8389131c985a0b54ce5b0e778ee5c8126a997

Native interface finding: Lean v4.35.0 src/Lean/Elab/Import.lean 1335a89776762c65c6df53f3028fbae9cba85513 printImports discards parse messages, so a clean --deps exit alone is insufficient. Shell.lean 192d972d2b63f0eee8a5237fe5231fefa13d15af enables --deps-json; ParseImportsFast.lean 7ef54dfcae1459216929a50bd4317934c9e37c47 emits per-file errors and complete direct-header flags. Use both: native JSON parse, then resolved object paths. Implicit Init appears twice with different meta flags; compare unique local module IDs but preserve full raw header. --deps-json output field shape checked against source, actual CLI not run. Require existing authenticated objects BEFORE invalidation; no cold rebuild.

Run only AFTER approved positive-net patch and RUN157 stage, in each disposable compact root with original authenticated caches restored, literal pin/toolchain and normalized Lake env as RUN156:
  cd /absolute/stage/comparator/grh-compact
  lake env node /absolute/RUN158_SPREAD_IMPORT_CROSSCHECK.mjs /absolute/stage/source_stage.json comparator /absolute/new-comparator-import-receipt.json
  cd /absolute/stage/candidate/grh-compact
  lake env node /absolute/RUN158_SPREAD_IMPORT_CROSSCHECK.mjs /absolute/stage/source_stage.json candidate /absolute/new-candidate-import-receipt.json
Native paths and compiler prefix must resolve to approved private project objects / pinned Lake package directories / compiler libdir. Compare both receipts: identical external package revisions and resolved object identities for common external modules; unchanged source headers identical; recompute exact union reverse plan from both native graphs and compare to RUN157 plan (both individually compare their full local graph with staged manifests). This is preflight only; native replay, axiom, statement and full closure checks remain RUN157 gates. No registry entry now. Native Lean unavailable locally, upstream git DNS failed; no native commands executed.

Exact blocker: Fits.exists_translate_finrank_comap_le at Moments 301ff has no manager-approved shorter same-premise proof body; retain hc>0, unitary hρ, coefficient hQ, central projection hg, hb, hD, both energy and norm bounds, exact IsSpread parameter 19/2*b^-4 and FillingTheorem 25 caller. Source proof uses finrank_sub_le_re_inner_dyadSum, sum_norm_amplitudeSum_le, inner_sum_sum_eq_card_mul, sum_le_of_positive_type, mainEnergy and final central-projector defect. The proof is not replaced by the import analysis. Keep both consumers of filling. No general O(N) proof discovery, no independent RH or ten-page closure.

RESUME HERE: when manager supplies complete positive-net replacement and source mapping, execute RUN157 stage followed by the two native crosschecks above; compare exact rebuild budget before manager registers one matched native replay. Until then no dispatch.
*/
function need(ok,msg){if(!ok)throw Error(msg)}

function same(a,b){return JSON.stringify([...new Set(a)].sort())===JSON.stringify([...new Set(b)].sort())}

function reverse(g,seeds){const rev=new Map(Object.keys(g).map(k=>[k,[]]));for(const [m,ds] of Object.entries(g))for(const d of ds)if(rev.has(d))rev.get(d).push(m);const seen=new Set(),q=[...seeds];while(q.length){const m=q.pop();need(rev.has(m),"unknown seed "+m);if(seen.has(m))continue;seen.add(m);q.push(...rev.get(m))}return [...seen].sort()}

function parseNative(x,n){need(Array.isArray(x.imports)&&x.imports.length===n,"native result count");return x.imports.map(r=>{need(Array.isArray(r.errors)&&!r.errors.length,"native import parse error: "+JSON.stringify(r.errors));const keys=["result","result?"].filter(k=>Object.hasOwn(r,k));need(keys.length===1,"native header result field");const h=r[keys[0]];need(h&&typeof h.isModule==="boolean"&&Array.isArray(h.imports),"missing native header");for(const d of h.imports)need(typeof d.module==="string"&&d.module.length>0&&typeof d.isMeta==="boolean"&&typeof d.importAll==="boolean"&&typeof d.isExported==="boolean","unknown native import shape");return h})}

function checkLocal(header,expected,local){const got=header.imports.map(d=>d.module).filter(d=>local.has(d));need(same(got,expected),"native local edge mismatch");return got}

function checkPlan(oldG,newG,changed,plan){const union=Object.fromEntries(Object.keys(oldG).map(k=>[k,[...new Set([...oldG[k],...newG[k]])]]));need(same(Object.keys(oldG),Object.keys(newG)),"roster drift");need(same(reverse(union,[...changed,"Main","New.Main"]),plan.invalidate),"invalidation plan drift");const seen=new Set(),q=["Main"];while(q.length){const x=q.pop();need(Object.hasOwn(newG,x),"unknown live module");if(seen.has(x))continue;seen.add(x);q.push(...newG[x])}const inv=new Set(plan.invalidate);need(same([...seen].filter(x=>inv.has(x)),plan.rebuild),"rebuild set mismatch");need(same([...seen].filter(x=>!inv.has(x)),plan.reuse),"reuse set mismatch");need(same([...inv].filter(x=>!seen.has(x)),plan.excluded_invalidated),"excluded set mismatch");const ix=new Map(plan.rebuild.map((m,i)=>[m,i]));need(ix.size===plan.rebuild.length,"duplicate build module");for(const m of plan.rebuild)for(const d of newG[m])if(ix.has(d))need(ix.get(d)<ix.get(m),"build order invalid");for(const m of plan.reuse)for(const d of newG[m])need(!inv.has(d),"stale cache path");}

import fs from "node:fs";
import path from "node:path";
import cp from "node:child_process";
import crypto from "node:crypto";
const digest=b=>crypto.createHash("sha256").update(b).digest("hex");
const real=p=>fs.realpathSync(p);
const under=(p,r)=>p===r||p.startsWith(r+path.sep);
function walk(dir){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(dir,e.name)):e.name.endsWith(".lean")?[path.join(dir,e.name)]:[])}
function cli(){
 const [manifestFile,tag,output]=process.argv.slice(2);
 need(manifestFile&&["comparator","candidate"].includes(tag)&&output,"usage: manifest tag new-output");
 need(!fs.existsSync(output),"receipt exists");
 const s=JSON.parse(fs.readFileSync(manifestFile,"utf8")),cwd=real(process.cwd()),src=path.join(cwd,"src");
 need(s.pin==="72fead102f663d5c7a407964a13dc0cf9d977207"&&s.source_only===true&&s.counts.delta>0,"not approved source-only stage");
 need(cwd===real(path.join(path.dirname(path.resolve(manifestFile)),tag,"grh-compact")),"wrong staged root");
 const expected=tag==="comparator"?s.old_imports:s.new_imports,keys=Object.keys(expected).sort(),local=new Set(keys);
 need(keys.length===794&&same(Object.keys(s.source_sha256[tag]),keys),"source roster mismatch");
 const files=keys.map(m=>path.join(src,m.replaceAll(".","/")+".lean"));
 need(same(files,walk(src)),"unexpected source roster");
 for(let i=0;i<keys.length;i++)need(digest(fs.readFileSync(files[i]))===s.source_sha256[tag][keys[i]],"source hash mismatch "+keys[i]);
 const call=(args)=>{const r=cp.spawnSync("lean",args,{cwd,encoding:"utf8",timeout:60000,maxBuffer:16*1024*1024});need(!r.error&&r.status===0&&!r.stderr.trim(),"native CLI failure "+args[0]+" "+String(r.stderr).slice(0,1000));return r.stdout};
 const version=call(["--version"]).trim();need(/version 4\.35\.0\b/.test(version),"wrong lean version");
 const libdir=real(call(["--print-libdir"]).trim()),project=real(path.join(cwd,".lake/build/lib/lean")),packages=real(path.join(cwd,".lake/packages"));
 need(process.env.LEAN_PATH,"lake env LEAN_PATH required");
 const roots=[...new Set([...process.env.LEAN_PATH.split(path.delimiter).filter(Boolean).map(p=>real(path.resolve(cwd,p))),libdir])];
 need(roots.includes(project)&&roots.every(r=>r===project||under(r,packages)||r===libdir),"unapproved search root");
 const packageManifest=JSON.parse(fs.readFileSync(path.join(cwd,"lake-manifest.json"),"utf8")).packages;
 const revisions={};
 for(const pkg of packageManifest){
  need(typeof pkg.name==="string"&&typeof pkg.rev==="string","unpinned package");
  const head=cp.execFileSync("git",["-C",path.join(packages,pkg.name),"rev-parse","HEAD"],{encoding:"utf8"}).trim();
  need(head===pkg.rev,"package pin mismatch "+pkg.name);revisions[pkg.name]=head;
 }
 need(revisions.mathlib==="56a005855ea17e0b0958f73ec801ae140b0a1679","Mathlib mismatch");
 const externalAllowed=new Set([...(tag==="comparator"?s.old_external:s.new_external),"Init"]);
 const headers={},nativeGraph={},external={};
 const location=(module)=>{
  need(/^[\p{L}_][\p{L}\p{N}_']*(?:\.[\p{L}_][\p{L}\p{N}_']*)*$/u.test(module),"unsupported name "+module);
  const relative=module.replaceAll(".","/")+".olean";
  const choices=[...new Set(roots.map(r=>path.join(r,relative)).filter(p=>fs.existsSync(p)).map(real))];
  need(choices.length===1,"missing/ambiguous object "+module);
  const object=choices[0];
  if(local.has(module))need(object===path.join(project,relative),"shadowed local module "+module);
  else {
   need(externalAllowed.has(module)&&!under(object,project),"unexpected external/local object "+module);
   need(under(object,libdir)||under(object,packages),"external outside pinned roots");
   const identity=under(object,libdir)?"compiler/"+path.relative(libdir,object):"package/"+path.relative(packages,object);
   if(!external[module])external[module]={identity,sha256:digest(fs.readFileSync(object))};
   else need(external[module].identity===identity,"external resolution drift");
  }
  return object
 };
 for(let i=0;i<keys.length;i+=40){
  const batch=files.slice(i,i+40), parsed=parseNative(JSON.parse(call(["--deps-json",...batch])),batch.length);
  for(let j=0;j<batch.length;j++){
   const m=keys[i+j],h=parsed[j];headers[m]=h;
   nativeGraph[m]=[...new Set(checkLocal(h,expected[m],local))].sort();
   const wanted=h.imports.map(d=>location(d.module));
   const got=call(["--deps","-R",src,batch[j]]).split(/\r?\n/).filter(x=>x.trim()).map(x=>real(path.resolve(cwd,x.trim())));
   need(same(wanted,got),"native resolved paths mismatch "+m);
  }
 }
 // This workspace's complete native local graph equals its source manifest.
 // The second graph must be independently crosschecked by its own receipt.
 if(tag==="comparator")checkPlan(nativeGraph,nativeGraph,[],s.comparator);
 else checkPlan(s.old_imports,nativeGraph,s.changed,s.candidate);
 fs.writeFileSync(output,JSON.stringify({pin:s.pin,tag,version,revisions,manifest_sha256:digest(fs.readFileSync(manifestFile)),source_sha256:s.source_sha256[tag],headers,nativeGraph,external,checked_modules:keys.length,native_import_crosscheck:true,cache_authenticated_by_this_script:false,native_proof_replayed:false,plan:s[tag]},null,2)+"\n",{flag:"wx"});
 console.log("NATIVE_IMPORT_PREFLIGHT_ONLY",tag,keys.length,s[tag].rebuild.length);
}
cli();
