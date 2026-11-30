#!/usr/bin/env node
// 30 Nov 2026 00:45 GMT, formal audit: manager 00:12 assignment. PARTIAL.
// Credit Alpöge, Sernau, Anthropic collaborators and Claude.
// Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
// Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; board 12e57bc31aafe8913aa26b79869991c9a122b0b6;
// spine 9d3c69c4fc777b2a6b65b10c6a81c94fbc4527a5; ledger 2635c05c0fd858cf70883b5d58b955c432e1c986.
// Exact original K source dbbca26cdd462dedf352f136a493f43596ba68f1, NearMaximum.lean 32–35,80–118.
// Manager permits no new build without real positive candidate. No such candidate supplied at intake.
// Adaptive choice: signed pivot is human alternative; no shorter Lean proof supplied, so do NOT
// authorize that substitution. Reuse intake and literal-root controls, add SAME-CANDIDATE binding,
// not a new mathematical variant. Whole-scope candidate roster must match original 794 modules,
// with exactly the approved NearMaximum body changed. Reuse prior provenance audit before and after
// guard; compare full source and object digests with independently authenticated build receipt.
// This is an audit driver, not a build system or acceptance certificate. Approval references are
// external evidence, not automatically authenticated by this driver. Independent graph/axiom audit,
// actual cold candidate compile, exact toolchain/dependency provenance and reviewer approval remain required.
// No native controls or CLI executed in this run (lean/lake absent); pure binding checks executed: 15/15,
// 13 rejected negatives. RUN109 46167991747, RUN132 46292558378, selection 46310078274 jobs 3/3 success
// each reread. Selection still 76149 -> 76149, zero accepted deletion; no new native job dispatched.
// Usage: node THIS config.json. All config paths absolute canonical. Required config fields:
// originalSrc, candidateSrc, candidateLib, scopeManifest, mathlibZeta, lean, trustedRoots (last =
// pinned builtin lib/lean, do NOT include new audit output), out (new dir), approval {patchSHA256,
// sourceTreeSHA256, objectTreeSHA256, leanSHA256, trustedTreesSHA256, buildReceipt, managerApproval}.
// sourceTreeSHA256 hashes sorted JSON [module,Git blob] rows; objectTreeSHA256 hashes sorted
// JSON [relative path,sha256] regular-file rows; trustedTreesSHA256 hashes ordered JSON
// [{root,files: objectRows(root)}] of pre-existing trusted roots. Include all split artifacts.
// Use independent build evidence to populate approval; do not self-approve from candidate alone.
// Output includes exact command argv, rc, logs, hashes, preflight, literal controls and guard.
// No successful result should be called full acceptance before independent terminal graph audit.
// RESUME HERE: once a positive exact K candidate is authorized, run this driver in isolated native
// workspace; if no smaller K body, leave source unchanged and retain signed-pivot human paragraph.
// HANDOFF manager/integration. A1-C3 OPEN; D/E conditional. No general O(N) proof-discovery claim.
import {readFileSync,writeFileSync,readdirSync,lstatSync,realpathSync,mkdirSync,copyFileSync} from "node:fs";
import {join,dirname,resolve,isAbsolute} from "node:path";
import {fileURLToPath} from "node:url";
import {createHash} from "node:crypto";
import {spawnSync} from "node:child_process";
function bindSource(base, rows, target, patchBlob){
  const need=(x,m)=>{if(!x)throw Error(m)};
  const expected=Object.keys(base).sort(), actual=rows.map(x=>x[0]).sort();
  need(JSON.stringify(expected)===JSON.stringify(actual),"candidate source roster changed");
  const changed=rows.filter(([k,h])=>base[k].blob!==h);
  need(changed.length===1&&changed[0][0]===target&&changed[0][1]===patchBlob,"only approved K source may differ");
  return true;
}
function bindReceipt(approval, actual){
  const keys=["patchSHA256","sourceTreeSHA256","objectTreeSHA256","leanSHA256","trustedTreesSHA256"];
  for(const k of keys)if(!/^[a-f0-9]{64}$/.test(approval[k]||"")||approval[k]!==actual[k])throw Error("approval binding mismatch: "+k);
  if(!approval.buildReceipt||!approval.managerApproval)throw Error("missing independent build/approval references");
  return true;
}
const need=(x,m)=>{if(!x)throw Error(m)};
const hash=(x,alg="sha256")=>createHash(alg).update(x).digest("hex");
const digest=x=>hash(JSON.stringify(x));
const blob=b=>hash(Buffer.concat([Buffer.from("blob "+b.length+"\0"),b]),"sha1");
function objectRows(root){
  need(isAbsolute(root)&&realpathSync(root)===root&&lstatSync(root).isDirectory(),"noncanonical root");
  const rows=[];
  function walk(rel){for(const n of readdirSync(join(root,rel)).sort()){
    const p=rel?rel+"/"+n:n,abs=join(root,p),st=lstatSync(abs);
    need(!st.isSymbolicLink(),"symlink: "+abs);
    if(st.isDirectory())walk(p);else{need(st.isFile(),"nonregular file: "+abs);rows.push([p,hash(readFileSync(abs))])}
  }}
  walk("");return rows.sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
}
function sourceRows(root){
  return objectRows(root).filter(([p])=>p.endsWith(".lean")).map(([p])=>[p.slice(0,-5).replaceAll("/","."),blob(readFileSync(join(root,p)))]).sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
}
const C=JSON.parse(readFileSync(process.argv[2],"utf8"));
const out=C.out;need(isAbsolute(out),"absolute output required");mkdirSync(out);
const here=dirname(fileURLToPath(import.meta.url));
const intake=resolve(here,"../integration/2026-11-29_RUN136_ORIGINAL_C2_PATCH_INTAKE.mjs");
const gate=join(here,"2026-11-29_RUN137_LITERAL_RH_ROOT_GATE.mjs");
const provenance=join(here,"2026-11-29_RUN138_ORIGINAL_ROOT_IMPORT_PROVENANCE.mjs");
const target="Lib.DiscreteSeries.Holomorphic.NearMaximum";
const rel=target.replaceAll(".","/")+".lean",old=join(C.originalSrc,rel),cand=join(C.candidateSrc,rel);
const manifestBytes=readFileSync(C.scopeManifest);
need(hash(manifestBytes)==="638289e4462a3b03a02d0960bd7413e1b6925d9de13d859c29e94c2fb4c3df1d","original manifest mismatch");
const base=Object.fromEntries(Object.entries(JSON.parse(manifestBytes)).filter(([k,v])=>v.original));
need(Object.keys(base).length===794&&Object.values(base).reduce((s,v)=>s+v.counts[2],0)===76149,"wrong original scope");
const rows=sourceRows(C.candidateSrc);
bindSource(base,rows,target,blob(readFileSync(cand)));
const roots=C.trustedRoots;need(Array.isArray(roots)&&roots.length>=1,"trusted roots required");
need(isAbsolute(C.lean)&&realpathSync(C.lean)===C.lean,"canonical pinned executable required");
const getTrusted=()=>roots.map(root=>({root,files:objectRows(root)}));
const getActual=()=>({patchSHA256:hash(readFileSync(cand)),sourceTreeSHA256:digest(sourceRows(C.candidateSrc)),objectTreeSHA256:digest(objectRows(C.candidateLib)),leanSHA256:hash(readFileSync(C.lean)),trustedTreesSHA256:digest(getTrusted())});
const actual=getActual();bindReceipt(C.approval,actual);
writeFileSync(join(out,"bound-inputs.json"),JSON.stringify({actual,approval:C.approval,rows,scriptHashes:[intake,gate,provenance].map(p=>[p,hash(readFileSync(p))])},null,2));
const env0={PATH:"/usr/bin:/bin",LANG:"C.UTF-8",HOME:out};
let seq=0;
function run(label,cmd,args,env=env0,expect="success",marker=""){
  const a=spawnSync(cmd,args,{cwd:out,env,encoding:"utf8",maxBuffer:32*1024*1024});
  const rec={cmd,args,env,rc:a.status,signal:a.signal,error:a.error?.message,stdout:a.stdout,stderr:a.stderr};
  writeFileSync(join(out,String(++seq).padStart(2,"0")+"-"+label+".json"),JSON.stringify(rec,null,2));
  need(!a.error&&!a.signal&&typeof a.status==="number","execution failed: "+label);
  need(expect==="success"?a.status===0:a.status!==0,"wrong exit: "+label);
  need(!marker||(a.stdout+a.stderr).includes(marker),"missing expected marker: "+label);
  return a.stdout;
}
const pre=JSON.parse(run("intake",process.execPath,[intake,old,cand,C.scopeManifest]));
need(pre.reversible&&pre.delta<0&&pre.invalidated.includes("Main")&&pre.predictedWholeScopeCode===76149+pre.delta,"no valid positive intake");
const prefix=run("lean-prefix",C.lean,["--print-prefix"]).trim();
need(join(prefix,"lib/lean")===roots.at(-1),"builtin root mismatch");
need(run("lean-version",C.lean,["--version"]).includes("4.35.0"),"toolchain version mismatch");
const gen=join(out,"generated");
run("generate",process.execPath,[gate,join(C.originalSrc,"Main.lean"),join(C.originalSrc,"Statements.lean"),C.mathlibZeta,gen]);
const trustedAudit=join(out,"trusted-audit");mkdirSync(trustedAudit);
const basePath=roots.slice(0,-1).join(":");
const leanEnv=path=>({...env0,LEAN_PATH:path});
const pathWith=(r,p)=>p?r+":"+p:r;
const trustPath=pathWith(trustedAudit,basePath);
const leanArgs=(...args)=>["-Ddebug.skipKernelTC=false",...args];
run("trusted-literal-build",C.lean,leanArgs("-o",join(trustedAudit,"RHAuditOriginalRH.olean"),join(gen,"RHAuditOriginalRH.lean")),leanEnv(basePath));
run("trusted-native-controls",C.lean,leanArgs(join(gen,"RHAuditLiteralControls.lean")),leanEnv(trustPath),"success","RH_LITERAL_ROOT_CONTROLS_OK");
// Wrong-binder and wrong-universe roots are synthetic negative controls ONLY; neither enters candidate path.
// Verify the fixture actually elaborates and the universe roster is observed before expecting a rejection.
for(const kind of ["binder","universe"]){
  const dir=join(out,"bad-"+kind);mkdirSync(dir);
  const src=join(dir,"Main.lean");
  const body=kind==="binder"?
    "import Mathlib\naxiom auditOnlyRH : RiemannHypothesis\ntheorem riemannHypothesis (_ : Nat) : RiemannHypothesis := auditOnlyRH\n":
    "import Mathlib\nuniverse u\naxiom auditOnlyRH (a : Type u) : RiemannHypothesis\ntheorem riemannHypothesis.{u} : RiemannHypothesis := auditOnlyRH (ULift.{u} Unit)\n";
  const tick=String.fromCharCode(96,96);
  writeFileSync(src,body+"open Lean Elab Command\nrun_cmd do\n  let .thmInfo r ← getConstInfo "+tick+"riemannHypothesis | throwError \"fixture theorem missing\"\n  unless "+(kind==="binder"?"r.levelParams.isEmpty && r.type.isForall":"r.levelParams.length == 1 && r.type == mkConst "+tick+"RiemannHypothesis")+" do throwError \"fixture shape incorrect\"\n  logInfo \"RH_NEGATIVE_FIXTURE_SHAPE_OK\"\n");
  run("negative-"+kind+"-build",C.lean,leanArgs("-o",join(dir,"Main.olean"),src),leanEnv(basePath),"success","RH_NEGATIVE_FIXTURE_SHAPE_OK");
  // Native guard rejects the binder at bridge elaboration, universe at exact level-roster check.
  run("negative-"+kind+"-guard",C.lean,leanArgs(join(gen,"RHAuditLiteralRoot.lean")),leanEnv(pathWith(dir,trustPath)),"failure",kind==="universe"?"original RH type head or universe roster changed":"type mismatch");
}
// Exact native first-prefix shadow control. Only a split-private artifact is placed in the shadow
// prefix, so this exercises resolution rather than corrupting the real trusted object.
// Native clean import must pass and shadow import fail. Inventory gate independently rejects prefix.
const shadow=join(out,"split-shadow");mkdirSync(shadow);
const shadowDir=join(shadow,"Mathlib/NumberTheory/LSeries");mkdirSync(shadowDir,{recursive:true});
writeFileSync(join(shadowDir,"RiemannZeta.olean.private"),"audit-only shadow");
const probe=join(out,"ImportProbe.lean");writeFileSync(probe,"import Mathlib.NumberTheory.LSeries.RiemannZeta\n#check RiemannHypothesis\n");
run("clean-import",C.lean,leanArgs(probe),leanEnv(trustPath),"success","RiemannHypothesis");
run("split-shadow-native",C.lean,leanArgs(probe),leanEnv(pathWith(shadow,trustPath)),"failure","RiemannZeta");
const trustJson=join(out,"trusted.json");
writeFileSync(trustJson,run("trusted-snapshot",process.execPath,[provenance,"snapshot",trustedAudit,...roots]));
copyFileSync(join(C.candidateLib,"Main.olean"),join(shadow,"Main.olean"));
run("split-shadow-provenance",process.execPath,[provenance,"verify",trustJson,shadow],env0,"failure","foreign prefix in candidate");
const res=JSON.parse(run("candidate-provenance-before",process.execPath,[provenance,"verify",trustJson,C.candidateLib]));
bindReceipt(C.approval,getActual());
run("candidate-literal-guard",C.lean,leanArgs(join(gen,"RHAuditLiteralRoot.lean")),leanEnv(res.candidateLeanPath),"success","RH_LITERAL_SINGLE_ROOT_SIGNATURE_OK");
run("candidate-provenance-after",process.execPath,[provenance,"verify",trustJson,C.candidateLib]);
bindReceipt(C.approval,getActual());
writeFileSync(join(out,"guard-evidence.json"),JSON.stringify({actual,pre,guardExecuted:true,independentTerminalGraphAuditRequired:true,sourceReductionAccepted:false},null,2));
console.log("Native guard evidence recorded; independent acceptance still required.");
