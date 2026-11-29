#!/usr/bin/env node
// 29 Nov 2026 — formal audit lane, manager handoff, PARTIAL.
// Credit Alpoge, Sernau, Anthropic collaborators and Claude.
// Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
// Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board f961c9112856aa449d9b06f9565d72a6efcf800d,
// spine 735a7b1dcbbdb86653fb6aa1f884aa6af60e8d12, ledger 104c4414488b6ca3df7ecf8303aae5866bc3dbf7.
// Actual RUN133 result 2ef020bd216757b5a82652a2c6602e1b82a32cc2, run 46298252918:
// fresh_pruned_build rc1, 2853.41s; 76149 -> 76135 candidate code lines only,
// seven invalid deletions, no graph or verified reduction. Wrapper green is not native success.
// Preserve RUN109/RUN119/RUN132, no dispatch or source deletion.
// Executed: exact pinned JS validator function and built-in selfTest in JS;
// independent five-root model of header and projection, not actual Python adapter CLI.
// Local git checkout attempt failed DNS; full Python adapter remains unexecuted.
// Adaptive path: failed actual build -> skip impossible artifact audit -> reuse shared pinned verifier
// -> detect independent statement evidence gap and stale transform pin; do not weaken trust gates.
// Both adapters agree on uncompressed JSONL SHA256, shared union_summary.json, per-root audit files.
// For compressed input kernel supplied_input.json SHA is gzip-member SHA, not raw or outer ZIP SHA.
// Compare kernel graph_gate.json.raw_sha256 with formal independent_post_audit.json.raw_graph_sha256;
// require same roots and per-root counts. Old formal adapter pins failed queue and old prune transform;
// it must NOT accept the corrected candidate by merely substituting a digest. Bind new queue and
// exact corrected transform revision in a separate audit invocation; preserve failed evidence.
// A graph checks constant references, not the full theorem expression. Example: 
// forall x y : Nat, x=x and forall x y : Nat, y=y are distinct types with identical type constant sets
// and reflexivity proof dependencies. Neither graph annotation nor frozen source text is an independent
// elaborated statement-equivalence certificate. No evidence that actual root statements changed.
// RESUME HERE: before accepting a positive corrected candidate, run both Python adapters against
// the authenticated fresh graph, compare raw hashes and per-root audits, and require separate native
// full original statement checks (universe parameters + type expression/definitional equality against
// independently pinned original signatures, same meaning of imported definitions). No new cold build
// for the invalid candidate. Human A1-C3 OPEN. No claim of general O(N) proof discovery.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';
const paths=["specialists/kernel_extractor/verify_graph_v2.mjs","audit/2026-11-29_RUN133_FIVE_ROOT_POST_AUDIT.py","specialists/kernel_extractor/compact/RUN110_SUBTRACTIVE_GATE.py","integration/RUN133_SUBTRACTIVE_SOURCE.py","specialists/kernel_extractor/KernelGraphExport_v3.lean"];
const pins=["2e431301970196a6b786d004fb16a4320a25fe8e","c76ba48632f3673b3a9395fd2c9a803b61898078","198c24e53906a5208adfe5e377153861ceb2c8b5","1823f39ccfdea4041bc9cca288c91b785e773d13","ee4efebb066f6775fa551ae9104cfa973e585071"];
const dir=dirname(dirname(fileURLToPath(import.meta.url)));
const files=paths.map((p,i)=>{const b=readFileSync(join(dir,p));const sha=createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');if(sha!==pins[i])throw Error('pin drift '+p);return b.toString('utf8')});
function run(files){
 const [src,formal,kernel,driver,exporter]=files;
 const need=(x,m)=>{if(!x)throw Error(m)};
 const {validate,selfTest}=new Function(src.slice(src.indexOf("function validate"),src.indexOf("if(process.argv"))+"\nreturn {validate,selfTest};")();
 const n=s=>s.split(".").map(x=>["s",x]);
 const key=x=>JSON.stringify(x), clone=x=>JSON.parse(key(x));
 const roots=["riemannHypothesis","riemannZeta_eq_zero_re","LFunction_ne_zero_of_half_lt_re","LFunction_eq_zero_re","LFunction_eq_zero_re_of_isPrimitive"];
 function node(s,kind,values=[]){const o={record:"node",id:n(s),display:s,module:n("Fixture"),kind,has_value:kind==="theorem"||kind==="definition",unsafe:false,partial:false,rules:[]};for(const x of ["type_constants","value_constants","type_projections","value_projections","type_literals","value_literals","constructors","group","parent","mutual_block","quotient_package"])o[x]=[];for(const x of ["type_nat_literal","type_str_literal","value_nat_literal","value_str_literal"])o[x]=false;o.value_constants=values.map(n);return o}
 const base=[{record:"header",schema:"compact-kernel-union-v1",roots:roots.map(n),root_axioms:roots.map(s=>({root:n(s),lean_collect_axioms:[n("propext")]}))},...roots.map(s=>node(s,"theorem",["propext"])),node("propext","axiom"),{record:"footer",nodes:6,missing:0}];
 // Independent model of the adapter header and projection checks on these
 // fixtures only (no recursors in fixtures). Pinned validate is executed verbatim.
 function check(rows){
  const h=rows[0];need(h.record==="header"&&h.schema==="compact-kernel-union-v1","schema");
  need(key(h.roots)===key(roots.map(n))&&h.root_axioms.length===roots.length,"roster");
  const byRoot=new Map();
  for(const row of h.root_axioms){const id=key(row.root),xs=row.lean_collect_axioms.map(key);need(!byRoot.has(id)&&new Set(xs).size===xs.length,"duplicate axiom roster/ID");byRoot.set(id,xs)}
  for(const s of roots)need(key(byRoot.get(key(n(s))))===key([key(n("propext"))]),"independent axiom log disagreement");
  const nodes=new Map(rows.slice(1,-1).map(x=>[key(x.id),x]));
  const fields=["type_constants","value_constants","type_projections","value_projections","type_literals","value_literals","constructors","group","parent","mutual_block","quotient_package"];
  for(const s of roots){
   const root=n(s),seen=new Set(),q=[root];
   for(let i=0;i<q.length;i++){const id=key(q[i]);if(seen.has(id))continue;seen.add(id);const x=nodes.get(id);need(x,"omitted endpoint");for(const field of fields)q.push(...x[field])}
   const projection=[{record:"header",schema:"cathedral-kernel-v2",root,lean_collect_axioms:h.root_axioms.find(x=>key(x.root)===key(root)).lean_collect_axioms},...[...seen].map(id=>nodes.get(id)),{record:"footer",nodes:seen.size,missing:0}];
   const z=validate(projection);
   need(z.status==="REFERENCE_CLOSURE_AND_AXIOM_AGREEMENT"&&z.missing===0&&z.bodyMissing===0&&z.collectorUnresolved===0&&!z.absent.length&&!z.unexpected.length&&!z.structuralOnlyAxioms.length&&!z.nonstandardAxioms.length&&!z.sorryAxInBuiltin&&!z.sorryAxInStructuralClosure&&!z.unsafeOrPartialNodes.length,"root trust");
  }
 }
 const controls=[
  ["valid",true,x=>{}],
  ["wrong_schema",false,x=>{x[0].schema="bad"}],
  ["duplicate_axiom_id",false,x=>{x[0].root_axioms[0].lean_collect_axioms.push(n("propext"))}],
  ["duplicate_axiom_root",false,x=>{x[0].root_axioms[1]=clone(x[0].root_axioms[0])}],
  ["native_log_disagreement",false,x=>{x[0].root_axioms[0].lean_collect_axioms=[]}],
  ["collector_mismatch",false,x=>{x[1].value_constants=[];x[1].type_projections=[n("propext")]}],
  ["non_theorem_root",false,x=>{x[1].kind="definition"}],
  ["hidden_body",false,x=>{x[1].has_value=false;x[1].type_constants=x[1].value_constants;x[1].value_constants=[]}],
  ["unsafe",false,x=>{x[1].unsafe=true}],
  ["omitted_endpoint",false,x=>{x[1].value_constants.push(n("missing"))}],
  ["untrusted_statement_annotation_ignored",true,x=>{x[1].statement="wrong statement"}],
  ["untrusted_display_annotation_ignored",true,x=>{x[1].display="not the root name"}]
 ];
 const results=[];
 for(const [label,want,mutate] of controls){const x=clone(base);mutate(x);let accept=true,reason="";try{check(x)}catch(e){accept=false;reason=e.message}need(accept===want,"unexpected fixture result "+label);results.push({label,accept,reason})}
 const contracts={
  oldQueuePinned:formal.includes('QUEUE = "c8c56fb8fbf7413cacc69dc09dd8337254cd1044"'),
  oldDriverTransform:formal.includes("expected,removed=driver.prune(original)"),
  formalRawDigest:formal.includes('report["raw_graph_sha256"]=digest(raw)'),
  kernelRawDigest:kernel.includes('"raw_sha256": digest'),
  kernelSuppliedDigest:kernel.includes('a.out/"supplied_input.json"'),
  sharedUnionSummary:formal.includes('out / "union_summary.json"')&&kernel.includes("graph.audit_union(raw, out, Path(work))"),
  graphExportsReferenceSets:exporter.includes('("type_constants", jnames tr.constants)')&&exporter.includes('("value_constants", jnames vr.constants)'),
  noRootTypeSerialization:!exporter.includes('"levelParams"')&&!exporter.includes('"statement"'),
  driverAxiomProbeOnly:driver.includes('join("#print axioms "+n for n in ROOTS)'),
 };
 need(Object.values(contracts).every(Boolean),"interface drift");
 return {pinnedValidatorSelfTest:selfTest(),fixtures:results,contracts};
}
console.log(JSON.stringify(run(files),null,2));
// Actual executed result (JS tool):
// {"pinnedValidatorSelfTest":{"passed":13,"tests":["cyclic closure and axiom equality","projection and group edges retained","unusual axiom exposed","missing boundary","axiom disagreement","hidden theorem body","omitted endpoint","missing footer","sorryAx exposure","literal implicit references retained","literal omitted despite flag","quotient package retained","quotient member omitted"]},"fixtures":[{"label":"valid","accept":true,"reason":""},{"label":"wrong_schema","accept":false,"reason":"schema"},{"label":"duplicate_axiom_id","accept":false,"reason":"duplicate axiom roster/ID"},{"label":"duplicate_axiom_root","accept":false,"reason":"duplicate axiom roster/ID"},{"label":"native_log_disagreement","accept":false,"reason":"independent axiom log disagreement"},{"label":"collector_mismatch","accept":false,"reason":"root trust"},{"label":"non_theorem_root","accept":false,"reason":"root theorem absent"},{"label":"hidden_body","accept":false,"reason":"root trust"},{"label":"unsafe","accept":false,"reason":"root trust"},{"label":"omitted_endpoint","accept":false,"reason":"omitted endpoint"},{"label":"untrusted_statement_annotation_ignored","accept":true,"reason":""},{"label":"untrusted_display_annotation_ignored","accept":true,"reason":""}],"contracts":{"oldQueuePinned":true,"oldDriverTransform":true,"formalRawDigest":true,"kernelRawDigest":true,"kernelSuppliedDigest":true,"sharedUnionSummary":true,"graphExportsReferenceSets":true,"noRootTypeSerialization":true,"driverAxiomProbeOnly":true}}
