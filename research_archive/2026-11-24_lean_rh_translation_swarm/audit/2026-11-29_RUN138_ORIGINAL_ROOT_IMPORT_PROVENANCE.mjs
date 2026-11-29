#!/usr/bin/env node
// RH formal audit: original Main import provenance, 29 Nov 2026. PARTIAL.
// Credit Alpöge, Sernau, Anthropic collaborators and Claude.
// Manager board bfae45a4a063c949c8454adab05087e54297be9c; mission d659bda372380d2f4ce11ced0abb469a0bff9e64;
// spine cb0ac00cf5e862c0e3a61821d2b2bed5c31fdab1; ledger 4945b9182833599bd3a13e3690ca48954be2ae3e.
// Prior literal gate b51bf93e83377ca4d543381d55888e76f2408b44; exact source review, not native execution.
// Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207: grh-compact/src/Main.lean a5d8389131c985a0b54ce5b0e778ee5c8126a997
// lines 1-10: import New.Main; root riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh.
// Statements.lean 1cd1bce93344065936b2b392b23306254e0785ef lines 1-4; New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65 lines 1-3
// imports Statements, New.Data.DataExist, New.Endgame.LongForms. Statements imports Mathlib.
// Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679 Mathlib/NumberTheory/LSeries/RiemannZeta.lean e95eeb3463f021e719c6318dc346dca28d9522b9:
// literal RH definition agrees with prior gate, including trivial-zero exclusion, pole guard and critical line.
// Lean v4.35.0 src/Lean/Util/Path.lean 09c0253b7066a88d65ab556dcc224463479090ea:58-65,98-110,116-125:
// FIRST prefix directory or root .olean wins, even if desired nested file missing. LEAN_PATH precedes builtin.
// Environment.lean ee36b8e4fc921db8f1b3e4cfb5045f49fb008c07:2077-2106,2231-2246: old-style root loads
// split .olean/.server/.private and optional .ir.sig/.ir; explicit ImportArtifacts can bypass path lookup.
// CollectAxioms.lean dc9897059a4463dfd143a2b3f8fbb4f4a3c3f154: collectAxioms is MonadEnv-compatible;
// imported results use cached exported axiom data. Print.lean 70faa957b6ee67297e670474a31ec553578c7786:294 uses same API.
// Command.lean d1bb776105eda72d35b591e5fa781eedc8939224:980 confirms liftTermElabM.
// Therefore r.type == mkConst RiemannHypothesis and exact bridges are sensible only with authenticated
// imported definitions. A same-name shadow can make both bridge and head checks vacuous. A .olean-only
// manifest misses split private data/IR. Merely importing the trusted module first does not fix resolution.
// Adaptive search: exact root-head check retained; alias-only rejected; strengthen actual import boundary
// rather than duplicate mathematical wrapper or graph scan. No scope deletion or new assumptions.
// Original-scope route CAN be staged with a separate project lib root containing only Main/Statements/Lib/New,
// and immutable shared pinned dependency trees, but is NOT yet executed. Exact original Main replay open.
// Lake pin lakefile.toml 171c6a3a8cf59aaf629a4a2c8b5533ae1e80c611 defaults Lib/New/Main;
// building all globs is not an RH-only reachable-source count. Require fresh candidate Main object and actual
// candidate root graph, not importing the frozen alternate or the old Main from a dependency path.
// Integration contract: independently authenticate source checkout, toolchain executable, dependency source pins,
// lake manifest 4fb97032cff9044f1ad40f17668f4fcb8ec6d2c7, generated trusted Lean sources and actual trusted
// objects; use clean read-only dependency roots and distinct candidate build. Run prior native controls and
// trusted bridges before candidate import. Universe control in prior gate checks roster length only;
// do not label it a native negative candidate run until actual comparator run. No native controls run here.
// Run explicit pinned lean executable in a clean environment, only recorded LEAN_PATH, no --setup,
// extra initial search path, --plugin, --load-dynlib or altered toolchain. Last trusted root MUST match
// actual pinned Lean builtin lib/lean from lean --print-prefix. Reject unapproved dynamic library/env overrides.
// Candidate must be compiled with kernel checks enabled; do not infer this from guard file's set_option alone.
// Snapshot before candidate build, verify after build and immediately before/after direct guard execution;
// freeze trusted trees between snapshot and use (manifest alone cannot prevent time-of-check/use race).
// Capture command, source/object hashes, rc, markers, actual graph and independent axiom audit. This script
// is a conservative file inventory preflight, NOT a kernel certificate or a security sandbox.
// Usage: node THIS --self-test
//        node THIS snapshot /abs/audit-out /abs/mathlib-lib ... /abs/pinned-lean/lib/lean > trusted.json
//        node THIS verify trusted.json /abs/candidate-lib
// The snapshot includes every file (also split artifacts, IR, dynlibs and metadata), all dirs and ordered roots.
// Use output candidateLeanPath for direct candidate guard; builtin root appended by Lean, not LEAN_PATH.
// No filesystem CLI or native run performed in this scheduled session; pure JS checks executed: 17/17, one positive.
// RUN109 46167991747 / RUN132 46292558378 / selection 46310078274 job lists 3/3 success each reread.
// RUN132 persisted 0113addfc38a85722c7e958cffa2fbde04e62dbb rc0; selection a9b6d389526af4d8659f2767578c148bc246e948
// confirms 76149 -> 76149, zero cuts, no graph authenticated or cold replay eligible. No new job dispatched.
// RESUME HERE: run this preflight with prior literal root controls in next manager-approved original-scope
// positive candidate; require fresh native receipt and complete graph/axiom/type/source-count audit.
// HANDOFF manager/integration. No actual accepted source compression or human A1-C3 closure.

function check(before,after,candidate){
  const need=(b,m)=>{if(!b)throw Error(m)};
  const allowed=new Set(["Main","Statements","Lib","New"]);
  const prefix=p=>p.split("/")[0].split(".")[0];
  const overlap=(a,b)=>a===b||a.startsWith(b+"/")||b.startsWith(a+"/");
  need(Array.isArray(before)&&before.length>=2,"missing trusted path roster");
  need(JSON.stringify(before)===JSON.stringify(after),"trusted artifact tree/order changed");
  const roots=before.map(x=>x.root);
  need(new Set(roots).size===roots.length,"duplicate trusted root");
  for(let i=0;i<roots.length;i++){
    need(!overlap(roots[i],candidate.root),"candidate/trusted paths overlap");
    for(let j=0;j<i;j++)need(!overlap(roots[i],roots[j]),"nested trusted roots");
  }
  for(const row of candidate.entries){
    need(row[1]!=="link","candidate symlink");
    need(allowed.has(prefix(row[0])),"foreign prefix in candidate: "+row[0]);
  }
  need(candidate.entries.some(x=>x[0]==="Main.olean"&&x[1]==="file"),"candidate Main.olean absent");
  for(const r of before) for(const row of r.entries){
    need(row[1]!=="link","trusted symlink");
    need(!allowed.has(prefix(row[0])),"trusted tree contains candidate prefix: "+row[0]);
  }
  // Lean findWithExt chooses FIRST root containing top-level prefix directory or prefix.olean.
  const resolve=(rs,name)=>{
    const p=name.split(".")[0];
    const r=rs.find(r=>r.entries.some(x=>(x[0]===p&&x[1]==="dir")||(x[0]===p+".olean"&&x[1]==="file")));
    if(!r)return null;
    const rel=name.replaceAll(".","/")+".olean";
    return r.entries.some(x=>x[0]===rel&&x[1]==="file")?r.root+"/"+rel:null;
  };
  for(const name of ["Mathlib","Mathlib.NumberTheory.LSeries.RiemannZeta","RHAuditOriginalRH","Lean","Init"]){
    const p=resolve(before,name);
    need(p!==null,"trusted module absent: "+name);
    need(resolve([candidate,...after],name)===p,"trusted resolution changed: "+name);
  }
  need(resolve([candidate,...after],"Main")===candidate.root+"/Main.olean","Main not candidate");
  return {candidateMain:candidate.root+"/Main.olean",trustedRH:resolve(before,"RHAuditOriginalRH"),trustedZeta:resolve(before,"Mathlib.NumberTheory.LSeries.RiemannZeta"),trustedLeanPath:roots.slice(0,-1).join(":"),candidateLeanPath:[candidate.root,...roots.slice(0,-1)].join(":"),builtinRoot:roots.at(-1)};
}
function selfTest(){
  const f=(p,d="h")=>[p,"file",d], d=p=>[p,"dir"];
  const a=[{root:"/trusted/audit",entries:[f("RHAuditOriginalRH.olean")]},{root:"/trusted/mathlib",entries:[d("Mathlib"),f("Mathlib.olean"),f("Mathlib/NumberTheory/LSeries/RiemannZeta.olean"),f("Mathlib/NumberTheory/LSeries/RiemannZeta.olean.private"),f("Mathlib/NumberTheory/LSeries/RiemannZeta.olean.server"),f("Mathlib/NumberTheory/LSeries/RiemannZeta.ir")]},{root:"/trusted/lean/lib/lean",entries:[f("Lean.olean"),f("Init.olean")]}];
  const c={root:"/candidate/lib",entries:[f("Main.olean"),f("Statements.olean"),d("New"),f("New/Main.olean"),d("Lib")]};
  const copy=x=>JSON.parse(JSON.stringify(x));
  let n=0;
  if(check(a,copy(a),c).candidateMain!=="/candidate/lib/Main.olean")throw Error("positive");
  n++;
  const reject=(x,y,z)=>{let ok=false;try{check(x,y,z)}catch{ok=true}if(!ok)throw Error("negative accepted "+n);n++};
  for(const entry of [d("Mathlib"),f("Mathlib.olean"),f("RHAuditOriginalRH.olean"),d("Lean"),f("Init.olean"),["New/Shadow.olean","link"]]){
    const z=copy(c);z.entries.push(entry);reject(a,copy(a),z);
  }
  for(const ext of [".olean",".olean.private",".olean.server",".ir"]){
    const b=copy(a);const row=b[1].entries.find(x=>x[0].endsWith("RiemannZeta"+ext));row[2]="changed";reject(a,b,c);
  }
  reject(a,[a[1],a[0],a[2]],c);
  const b=copy(a);b[0].entries.push(f("Main.olean"));reject(b,copy(b),c);
  const z=copy(c);z.root="/trusted/audit/sub";reject(a,copy(a),z);
  const missing=copy(c);missing.entries=missing.entries.filter(x=>x[0]!=="Main.olean");reject(a,copy(a),missing);
  const noZeta=copy(a);noZeta[1].entries=noZeta[1].entries.filter(x=>!x[0].includes("RiemannZeta"));reject(noZeta,copy(noZeta),c);
  const emptyShadow=copy(a);emptyShadow[0].entries.push(d("Mathlib"));reject(emptyShadow,copy(emptyShadow),c);
  return n;
}

import {readdirSync,lstatSync,realpathSync,readFileSync} from "node:fs";
import {isAbsolute,join} from "node:path";
import {createHash} from "node:crypto";
function snapshot(root){
  if(!isAbsolute(root)||realpathSync(root)!==root||!lstatSync(root).isDirectory())throw Error("require canonical absolute directory: "+root);
  const entries=[];
  function walk(rel){
    for(const name of readdirSync(join(root,rel)).sort()){
      const p=rel?rel+"/"+name:name, abs=join(root,p), st=lstatSync(abs);
      if(st.isSymbolicLink())throw Error("symlink: "+abs);
      if(st.isDirectory()){entries.push([p,"dir"]);walk(p);}
      else if(st.isFile())entries.push([p,"file",createHash("sha256").update(readFileSync(abs)).digest("hex")]);
      else throw Error("not regular file or dir: "+abs);
    }
  }
  walk("");return {root,entries};
}
const [mode,...args]=process.argv.slice(2);
if(mode==="--self-test"&&args.length===0)console.log(JSON.stringify({modelAssertions:selfTest(),nativeExecuted:false}));
else if(mode==="snapshot"&&args.length>=2)console.log(JSON.stringify(args.map(snapshot)));
else if(mode==="verify"&&args.length===2){
  const before=JSON.parse(readFileSync(args[0],"utf8"));
  const after=before.map(x=>snapshot(x.root));
  console.log(JSON.stringify(check(before,after,snapshot(args[1]))));
}else throw Error("invalid invocation");
