/* RUN157 — matched source stage and reverse-import invalidation plan, 30 Nov 2026.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; manager board e081fcbf0d50f5b0a399609004b66676ce8c8398; spine 57d58fcc2978d3bcdafbc3d1bf45d3cd15f86880; latest ledger 8903ae6b274df21d8624ed93ae88a19b71158463; five linked lightning checkpoints and root AGENTS read. RUN156 literal cache wrapper 1936d2bb4c9330295f8edaf1fe56fdf86c3d050e, accepted baseline receipt 7d3d0757663ddd51e923696f5448aff3a193925a, independent kernel RUN129 6996e6f7b915c8fcadd330b6806846d933b7b949, cost gate 3e2f3e6768f591916e8d101cf2d5b415424fd331. Previous stage d345c03dacc9d90596d8d1cc42fa4ea342340602.

RESULT: 14/14 executed JS source/fixture checks (same pure functions as below):
- pinned Main import
- pinned New.Main imports
- scope projection exact
- nested comment ignored
- ambiguous header rejected
- late import rejected
- reverse transitive and off-root invalidation
- old and new edge union
- removed caller excluded but invalidated
- cycle rejected
- roster drift rejected
- positive cost
- zero cost rejected
- threshold rejected
Directly fetched literal upstream Main a5d8389131c985a0b54ce5b0e778ee5c8126a997 and New/Main 198ed5bf26aa294898931e0649bc2b88f1389f65 at compact pin. No full 794-module checkout, native import scan, staging command, cache restoration, or Lean replay executed this cycle. Latest peer commits include RUN160 common-receiver audit (5ee31f37) and RUN163 signed Gram (0b0f819a); editor/audit own those interfaces. No manager-approved positive-net patch supplied on current board; no dispatch. Existing 93 vs 137 line transplant rejected. Preserve original cached run 46437806433 and RUN109/119/132; no verified native reduction.

Adaptive choice: after original baseline acceptance, reject reusing only entry objects (unsafe for changed deep source), reject reverse reachability on only the new graph (can miss old callers), merge old/new module contexts, invalidate all reverse users; then recompute candidate-root reachability and rebuild only surviving invalidated modules in dependency-first order. Do not confuse import graph with proof-term graph. The fixture shows off-root U is invalidated but not rebuilt and unchanged S/T reusable. A source-only import scanner is NOT sufficient native evidence; restrict syntax, require independent native cross-check below. No general O(N) proof-discovery claim.

EXECUTABLE STAGING (once manager selects actual candidate):
  node THIS.mjs /path/to/upstream-grh-lean approved_patch.json /new/stage
Patch schema: pin exact compact SHA, approval immutable manager checkpoint URL/SHA, minimum_net_code_lines positive reviewed threshold, changes array of {path:"grh-compact/src/...", old_sha256:"...", new_sha256:"...", new_text:"complete replacement UTF-8 file"}. No invented patch. The full baseline census, exact Main projection, immutable source archive, equal module roster, positive net cost and both old/new source hashes are gates. A text field is not a signature; manager actually verifies patch and approval before use. The script writes only two fresh source workspaces and a plan, no runner registry.

NATIVE REPLAY PLAN (not executed; separate approved runner):
1. Two DISPOSABLE workspaces, each with its own authenticated original extended cache restored by exact RUN156 hash/toolchain/Mathlib procedures; no shared writable lib directory. Verify archived source manifest before and after, no untracked Lean source, no overlay or candidate objects. Use actual pinned Lean 4.35.0 and normalized Lake environment.
2. Before any invalidation, run pinned lean --deps on EVERY old and new source file under its own normalized LEAN_PATH/LEAN_SRC_PATH and -R source root; resolve local .olean paths to module IDs (reject ambiguous paths, unknown local imports, parse failures). Compare native local edges to manifest old_imports/new_imports. If native output includes transitive dependencies or modifiers the restricted parser did not account for, stop and regenerate plan from authenticated native direct imports; do not silently accept a mismatch. Verify external dependency paths are identical pinned package roots. No native crosscheck flag until actual receipt.
3. For each workspace, record all original object hashes and invalidate EVERY module listed in its plan, including excluded_invalidated, within ONLY its own .lake/build/lib/lean and .lake/build/ir. Remove .olean and all same-module companions (e.g. .olean.private, .olean.server, .ilean, .ir and traces), check absence before building. Verify no reuse module transitively imports an invalidated module. Do NOT run Lake build using stale trace; direct mode after explicit manager approval, same pinned options as accepted driver including debug.skipKernelTC=false. For each module in rebuild order, invoke lean -R src -o .lake/build/lib/lean/<module>.olean src/<module>.lean, plus pinned opts. Require exit 0, output exists, log/object hashes; no changed module may have a retained cache artifact. An invalidated but nonreachable module remains absent. Record first failure and stop. Recheck all reuse-object hashes unchanged; preserve both clean source manifests. Recompute graph if source changes; do not reuse this plan across patches.
4. Compile the exact original Main statement/edge/universe guard from 2026-11-30_LITERAL_MAIN_CACHE_EXPORT.py in BOTH workspaces. Both require literal riemannHypothesis and exact standard three axioms for it and New.grh; keep original two Main proof edges in this scope. Use authenticated exporter with original two root names; independent constructor-inclusive verifiers must pass, no missing body/edge, sorryAx, unsafe/partial, unapproved axiom, or alternate terminal import. Compare source line counts and structured name sets, not mere cardinality difference. Check actual persisted runner receipts; only then label candidate verified. Cached transitive reuse is not clean full rebuild.
5. Native prune/scan not executed; unresolved human A1-C3, D/E conditional, ten-page independent assembly OPEN. No protected workflow edit.

RESUME HERE: wait for manager-reviewed complete positive-net patch from original graph census; execute the source-only command above, review native import crosscheck and reverse rebuild budget, then register at most one matched replay if justified. If none, continue precise candidate selection rather than dispatch tiny scope cleanup.
*/
function need(ok,msg){if(!ok)throw Error(msg)}

function lex(s) {
  let depth=0, str=false, out=[];
  for (const line of s.replace(/\r\n/g,"\n").split("\n")) {
    let r="";
    for(let i=0;i<line.length;) {
      const q=line.slice(i,i+2), c=line[i];
      if(depth){if(q==="/-"){depth++;i+=2}else if(q==="-/"){depth--;i+=2}else i++}
      else if(str){r+=c;i++;if(c==="\\"){r+=line[i]??"";i++}else if(c==='"')str=false}
      else if(q==="--")break;
      else if(q==="/-"){depth=1;r+=" ";i+=2}
      else {r+=c;i++;if(c==='"')str=true}
    }
    out.push(r)
  }
  need(!depth&&!str,"unclosed lexical state");return out
}

function imports(s) {
  const out=[];let header=true;
  for(const raw of lex(s)){
    const l=raw.trim();if(!l)continue;
    if(header&&(l==="prelude"||l==="module"))continue;
    const match=l.match(/^(?:(?:public|private|meta)\s+)*import\s+(.+)$/u);
    if(match){
      need(header,"late/import-like line; inspect native parser");
      const xs=match[1].trim().split(/\s+/u);
      if(xs[0]==="all")xs.shift();
      need(xs.length&&xs.every(x=>/^[\p{L}_][\p{L}\p{N}_']*(?:\.[\p{L}_][\p{L}\p{N}_']*)*$/u.test(x)),"unsupported import syntax");
      out.push(...xs);
    } else {
      need(!/^(?:(?:public|private|meta)\s+)*import(?:\s|$)/u.test(l),"ambiguous import");
      header=false;
    }
  }
  return [...new Set(out)]
}

function project(s){
  const marker="\ntheorem riemannZeta_eq_zero_re";
  const exact="import New.Main\n-- The proof is Levent Alpöge's, with Claude.\n\ntheorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh\n";
  need(s.split(marker).length===2 && s.slice(0,s.indexOf(marker))===exact,"original Main scope mismatch");return exact
}

function graph(files){
  const keys=Object.keys(files), names=new Set(keys), g={}, external=new Set;
  for(const k of keys){g[k]=[];for(const dep of imports(files[k])){
    if(names.has(dep))g[k].push(dep);else external.add(dep)
  }}
  return {g,external:[...external].sort()}
}

function closure(g,seeds){
  const seen=new Set, todo=[...seeds];
  while(todo.length){const x=todo.pop();need(Object.hasOwn(g,x),"unknown local module "+x);if(seen.has(x))continue;seen.add(x);todo.push(...g[x])}
  return seen
}

function topo(g){
  const seen=new Set, active=new Set, sorted=[];
  function visit(x){if(seen.has(x))return;need(!active.has(x),"import cycle "+x);active.add(x);for(const y of g[x])visit(y);active.delete(x);seen.add(x);sorted.push(x)}
  for(const x of Object.keys(g).sort())visit(x);return sorted
}

function makePlan(oldG,newG,changed){
  const keys=Object.keys(oldG).sort();need(JSON.stringify(keys)===JSON.stringify(Object.keys(newG).sort()),"module roster changed");
  topo(oldG);const order=topo(newG),rev=Object.fromEntries(keys.map(k=>[k,[]]));
  for(const k of keys)for(const d of new Set([...oldG[k],...newG[k]]))rev[d].push(k);
  const invalid=closure(rev,new Set([...changed,"Main","New.Main"])), live=closure(newG,["Main"]);
  const build=order.filter(k=>invalid.has(k)&&live.has(k));
  need(build.at(-1)==="Main"&&build.includes("New.Main"),"literal entry build missing");
  for(const k of live)if(!invalid.has(k))need(newG[k].every(d=>!invalid.has(d)),"reused module has invalidated import "+k);
  return {invalidate:[...invalid].sort(),rebuild:build,excluded_invalidated:[...invalid].filter(k=>!live.has(k)).sort(),reuse:[...live].filter(k=>!invalid.has(k)).sort(),root_closure:live.size}
}

function cost(a,b,min){
  const count=f=>Object.values(f).reduce((z,s)=>z+lex(s).filter(x=>x.trim()).length,0);
  const before=count(a), after=count(b);
  need(Number.isInteger(min)&&min>0&&before-after>=min,"nonpositive or below reviewed savings gate");
  return {before,after,delta:before-after}
}

import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import cp from "node:child_process";
const PIN = "72fead102f663d5c7a407964a13dc0cf9d977207";
const PREFIX="grh-compact/src/";
const hash=s=>crypto.createHash("sha256").update(s).digest("hex");
const git=(repo,...args)=>cp.execFileSync("git",["-C",repo,...args],{maxBuffer:64*1024*1024});
const toModule=f=>f.slice(PREFIX.length,-5).replaceAll("/",".");
function main(){
  const [repoArg,patchArg,outArg]=process.argv.slice(2);
  need(repoArg&&patchArg&&outArg,"usage: node THIS.mjs UPSTREAM_GIT_CHECKOUT APPROVED_PATCH.json NEW_STAGE_DIR");
  const repo=path.resolve(repoArg),out=path.resolve(outArg);
  need(!fs.existsSync(out),"stage directory must not exist");
  need(git(repo,"rev-parse",PIN).toString().trim()===PIN,"source pin mismatch");
  const patch=JSON.parse(fs.readFileSync(patchArg,"utf8"));
  need(patch.pin===PIN&&typeof patch.approval==="string"&&patch.approval.trim().length>0,"manager approval and source pin required");
  need(Array.isArray(patch.changes)&&patch.changes.length>0,"no candidate supplied");
  const paths=git(repo,"ls-tree","-r","--name-only","-z",PIN,PREFIX).toString().split("\0").filter(x=>x.endsWith(".lean"));
  need(paths.length===794,"unexpected source roster");
  const original={}, pathByName={};
  for(const f of paths){const n=toModule(f);need(!Object.hasOwn(original,n),"module name collision");original[n]=git(repo,"show",PIN+":"+f).toString("utf8");pathByName[n]=f}
  const comparator={...original,Main:project(original.Main)},candidate={...comparator};
  const baselineCount=Object.values(original).reduce((a,s)=>a+lex(s).filter(x=>x.trim()).length,0);
  const cmpCount=Object.values(comparator).reduce((a,s)=>a+lex(s).filter(x=>x.trim()).length,0);
  need(baselineCount===76149&&cmpCount===76144,"baseline census mismatch");
  const changed=[];
  for(const c of patch.changes){
    need(typeof c.path==="string"&&paths.includes(c.path),"unknown source path");
    const n=toModule(c.path);
    need(n!=="Main"&&n!=="Statements"&&!changed.includes(n),"root/statement mutation or duplicate patch");
    need(hash(comparator[n])===c.old_sha256&&typeof c.new_text==="string","old source hash / replacement mismatch");
    need(hash(c.new_text)===c.new_sha256&&c.new_text!==comparator[n],"replacement hash or no-op");
    candidate[n]=c.new_text;changed.push(n);
  }
  const counts=cost(comparator,candidate,patch.minimum_net_code_lines);
  const a=graph(comparator),b=graph(candidate);
  need(b.external.every(x=>a.external.includes(x)),"new external import; review separately");
  need(closure(a.g,["Main"]).size===794,"baseline import closure mismatch");
  const cmpPlan=makePlan(a.g,a.g,[]), candPlan=makePlan(a.g,b.g,changed);
  const manifest={pin:PIN,approval:patch.approval,scope:"RH-only matched literal Main",counts,
    changed,paths:pathByName,old_imports:a.g,new_imports:b.g,old_external:a.external,new_external:b.external,
    comparator:cmpPlan,candidate:candPlan,
    source_sha256:{comparator:Object.fromEntries(Object.entries(comparator).map(([k,v])=>[k,hash(v)])),candidate:Object.fromEntries(Object.entries(candidate).map(([k,v])=>[k,hash(v)]))},
    source_only:true,native_import_crosscheck:false,cache_authenticated:false,native_replayed:false,verified_net_reduction:false};
  fs.mkdirSync(out,{recursive:true});
  for(const [tag,files] of [["comparator",comparator],["candidate",candidate]]){
    const dest=path.join(out,tag);fs.mkdirSync(dest);
    const archive=path.join(dest,"source.tar");
    cp.execFileSync("git",["-C",repo,"archive","--format=tar","--output="+archive,PIN,"grh-compact"]);
    cp.execFileSync("tar",["-xf",archive,"-C",dest]);fs.unlinkSync(archive);
    for(const [n,s] of Object.entries(files)){const f=path.join(dest,pathByName[n]);need(hash(fs.readFileSync(f))===hash(original[n]),"archive source mismatch "+n);if(s!==original[n])fs.writeFileSync(f,s)}
  }
  fs.writeFileSync(path.join(out,"source_stage.json"),JSON.stringify(manifest,null,2)+"\n");
  console.log("SOURCE_STAGE_ONLY",counts,"candidate rebuild modules",candPlan.rebuild.length);
}
main();
