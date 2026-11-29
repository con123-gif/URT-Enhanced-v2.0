// RUN98 sprint: fourth proof-only A1 edge in the existing RUN132 stage.
// 29 Nov 2026; source-stage checks executed in connector JS, NOT Lean replay.
// Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
// Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
// Credit Alpöge, Sernau, Anthropic collaborators and Claude.
// No separate theorem variant or separate CI job. Run AFTER existing RUN132
// stage generator, BEFORE compilation, only with authenticated RUN94 objects.
// Usage: node RUN98_RUN132_A1_PREFIX_STAGE.mjs <stage-dir> <RUN94-run92-dir>
// Second arg is the extracted verified RUN94 run92 directory. This checks
// exact bytes; runner must also authenticate the outer artifact and original
// upstream environment, expose the two module directories on LEAN_PATH,
// and reject any conflicting duplicate module. Do not copy whole A1 cache
// over confluence; only these two additional accepted modules are needed.
// Actual parent receipts: RUN94 46224208133 status 5bfbc087ec61e344ba29dffee519a19737e9bc02,
// RUN119 46232195227 status 9e0f7f8ddd15c7af360d72208e82dfc23bee423b; both returncode 0.
// RUN94 artifact 15295802512, outer digest
// b888e790f689e8291cacebd4b677ab4a56656ad55f9516b5a7ef32f108be39f8.
// RUN119 artifact 15298799303, digest
// 439a0926350c72f0e007437c2d5e89da84f1753f13221c5c75025c11779d6eab.
// Shared C2SquaredStarMinimal.olean SHA256 43b73705c4daa31ccad233793dcd94a0df73ba09ad8f36633f325ea7e6d9bc93.
// The parent RUN119 receipt does NOT list either A1 object. Importing
// Run92Transport without separate authenticated intake is not justified.
// Run90Jet imports New.Columns.LocalStatement; Run92Transport imports Run90Jet.
// The four file hashes below are from the actual RUN94 receipt. 19/19
// published local guards checked; 5/5 malformed-stage controls rejected;
// original prefix statement unchanged; only the one proof call changes;
// short-only old-index negative guard and accepted A2 substitution remain.
// This checks source transformation, not new kernel or dependency closure.
// No rh_scan/prune/reduce/auto/frontier invocation or O(N) proof discovery.
// Adaptive decision: common A1 module intake is the remaining low-cost
// junction; keep 3-edge RUN132 as fallback if intake is unavailable.
// Do not delay preferred replay for optional local A1 compression.
// RESUME HERE / HANDOFF integration: verify artifacts and shared environment,
// run existing RUN132 stage plus this overlay, rebuild actual descendants;
// check terminal masks for old/new A1 alongside RUN109/RUN119 and retained
// marked/Fourier/approximation suppliers. If intake fails, use 3-edge stage.
// Human A1–C3 remain OPEN. No baseline, registry or workflow changes.
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
const edits=[
  [
    "import Run119ConfluentA2B4PairedC\n",
    "import Run119ConfluentA2B4PairedC\nimport Run92Transport\n"
  ],
  [
    "(exists_indexDvd_Bmu_divisible (Int.ceil_lt_add_one _))",
    "(kernelRun91_exists_indexDvd_Bmu_divisible (Int.ceil_lt_add_one _))"
  ],
  [
    "    pv.getUsedConstants.contains ``Data.exists_indexDvd_Bmu_divisible &&\n",
    "    !sv.getUsedConstants.contains ``Data.kernelRun91_exists_indexDvd_Bmu_divisible &&\n    !pv.getUsedConstants.contains ``Data.exists_indexDvd_Bmu_divisible &&\n    pv.getUsedConstants.contains ``Data.kernelRun91_exists_indexDvd_Bmu_divisible &&\n"
  ]
];
const guard="\nopen Lean in\nrun_cmd do\n  let a ← getConstInfo ``Data.exists_indexDvd_Bmu_divisible\n  let b ← getConstInfo ``Data.kernelRun91_exists_indexDvd_Bmu_divisible\n  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type\n  unless same && a.levelParams == b.levelParams do\n    throwError \"RUN132 A1 complete supplier statement mismatch\"\n  logInfo \"RUN132_A1_PREFIX_SUPPLIER_TYPES_OK\"\n";
function patch(s,edits,guard){
 const count=(s,x)=>s.split(x).length-1;
 let t=s;
 for(const [old,fresh] of edits){if(count(t,old)!==1||count(t,fresh)!==0)throw Error("missing, duplicate or already changed A1 anchor: "+old);t=t.replace(old,fresh);}
 if(t.includes("RUN132_A1_PREFIX_SUPPLIER_TYPES_OK"))throw Error("duplicate A1 type guard");
 let undo=t;
 for(const [old,fresh] of [...edits].reverse()){if(count(undo,fresh)!==1)throw Error("ambiguous reversal");undo=undo.replace(fresh,old);}
 if(undo!==s)throw Error("nonreversible A1 edit");
 return t+guard;
}
const intake=[
  {
    "path": "Run90Jet/Run90Jet.lean",
    "bytes": 14023,
    "sha256": "cc221056f88d1954dcdf0f9988f939fb029584a2218393474eb1011e1e4f977e"
  },
  {
    "path": "Run90Jet/Run90Jet.olean",
    "bytes": 3337184,
    "sha256": "56b14e1398fb85f5cde20423a792f53d1197ba5d40d13ba043fb38e9182166dc"
  },
  {
    "path": "Run92Transport/Run92Transport.lean",
    "bytes": 14047,
    "sha256": "5cfaa57c996d228b57fa28642c52f98606ae6b40ef090650ac8ddaf8ec6fd54d"
  },
  {
    "path": "Run92Transport/Run92Transport.olean",
    "bytes": 4919048,
    "sha256": "40c12425a31d536e02e74dfa602d99ec9e2bb4af355764f1dbc4ca493dff8dec"
  }
];
const hash=(b)=>crypto.createHash("sha256").update(b).digest("hex");
const blob=(b)=>crypto.createHash("sha1").update(Buffer.from("blob "+b.length+"\0")).update(b).digest("hex");
const [dir,root]=process.argv.slice(2);
if(!dir||!root)throw Error("usage: node script.mjs <stage-dir> <RUN94-run92-dir>");
for(const f of intake){
 const b=fs.readFileSync(path.join(root,f.path));
 if(b.length!==f.bytes||hash(b)!==f.sha256)throw Error("A1 intake byte mismatch: "+f.path);
}
const manifestPath=path.join(dir,"manifest.json");
const m=JSON.parse(fs.readFileSync(manifestPath,"utf8"));
if(m.status!=="PREPARED_NOT_COMPILED"||m.parent_run!==46232195227||m.baseline_run!==46167991747||m.a1_intake)throw Error("wrong or already changed stage manifest");
const name="URTCommonQSplit.lean", file=path.join(dir,name);
const old=fs.readFileSync(file);
if(blob(old)!==m.files[name])throw Error("staged source hash mismatch");
const revised=Buffer.from(patch(old.toString("utf8"),edits,guard));
m.files[name]=blob(revised);
m.a1_intake={status:"BYTE_MATCHED_NOT_NATIVE_REPLAYED",run:46224208133,artifact:15295802512,files:intake,require_unique_module_resolution:["Run90Jet","Run92Transport"],required_terminal_masks:["Data.exists_indexDvd_Bmu_divisible","Data.kernelRun91_exists_indexDvd_Bmu_divisible","Data.exists_indexDvd_fourierOp_pow","Data.IsMarked.hasType_prod_markOperator_pow","exists_mul_mem_integralAbove"]};
const i=m.rebuild_order.indexOf("URTCommonQSplit (replacement)");
if(i<0)throw Error("missing rebuild stage");
m.rebuild_order.splice(i,0,"authenticated Run90Jet and Run92Transport module visibility");
fs.writeFileSync(file,revised);
fs.writeFileSync(manifestPath,JSON.stringify(m,null,2)+"\n");
console.log("RUN98 A1 overlay staged; native replay pending",m.files[name]);
