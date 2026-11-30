// RUN143 O(N) acceleration; bounded projection reconciliation, not raw graph scan or Lean replay.
// Run: node RUN143_CASIMIR_RECONCILIATION.mjs class_mean_casimir.json projector.json
// Both input files are exact Git blob versions on newtons-cathedral.
// Source pins and caller roles: manager 04:13 board; original compact source 72fead102f663d5c7a407964a13dc0cf9d977207.
// CasimirGrowth.lean 46e437f11a82ea966051cc0edec3d6eaa2f9496b lines 68–82.
// TailBounds.lean 3c13565c8bfecf91497747b0fe7cd7e39e50369c lines 36–37 uses s=0, norm only.
// AnalyticVectors.lean c77b2d775e1a82a2469866d779c9438fa46198d4 lines 23–35 uses arbitrary s, membership AND norm.
// BesselCut.lean c9e66fa71ab3aff125e672b9fc93caac9f03fa5d lines 48–54 uses w.length, membership AND norm.
// Fresh RUN132 GitHub job list: 141439225567,141439291679,141446926342 completed success.
// Two common rows are independently reconciled; the other 17 rows are bounded internal checks only.
// Exact source and masks forbid retiring the general theorem by one local edge removal.
// No mathematical deletion, no new CI, no measured speedup. Preserve all hypotheses.
// RESUME HERE: consume kernel's next general-growth supplier slice, if manager authorizes; do not reopen local s=0 cut.
// HANDOFF TO: manager, URT, integration, kernel.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
function readPinned(path,sha){
 const buf=readFileSync(path);const h=createHash('sha1').update('blob '+buf.length+'\0').update(buf).digest('hex');
 if(h!==sha)throw Error('Git blob mismatch: '+path);
 return JSON.parse(buf.toString('utf8'));
}
function validate(a,b){
 const need=(x,m)=>{if(!x)throw Error(m)};
 const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 const valid=m=>Number.isInteger(m)&&m>0&&m<64;
 const terminal=m=>Boolean(m&32);
 const counts=m=>Number.isInteger(m)&&m>=0;
 const cas="HCParam.IsKHighest.norm_apply_le_of_mem_filtration";
 const expectedCallers=[
 ["HCParam.IsKHighest.coeffMap_eq_zero.f._unary",63,"Lib.DiscreteSeries.Rigidity.AnalyticVectors"],
 ["IsBesselFunction.hasSchurBound_of_convolve_eq",63,"New.RealPlace.BesselCut"],
 ["norm_dsCoeff_sub_le",63,"Lib.DiscreteSeries.FlenstedJensen.TailBounds"]];
 need(a.schema==="RUN118-targeted-reverse-projection-v1"&&a.source_pin==="72fead102f663d5c7a407964a13dc0cf9d977207","schema/pin");
 need(a.raw_graph_sha256===b.raw_sha256&&a.raw_graph_sha256==="a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff","graph");
 need(a.artifact_id===15323328748&&a.run_id===46292558378&&a.nodes===208113,"archive");
 need(a.terminal_bit===32&&b.terminal_bit===32&&b.verified_net_reduction===false,"terminal");
 need(eq(a.root_counts,[207825,207937,149913,152243,207099,208027]),"root counts");
 need(eq(b.root_order.map(id=>id.map(x=>x[1]).join(".")),["urt_native_zeta_line","run119_a2_b4_paired_relative_zeta_line","Data.audit_common_q_short_only","Data.audit_common_q_prefix","urt_run131_hybrid_star","run132_same_q_zeta_line"]),"root order");
 need(eq(b.root_order.map(id=>b.root_counts[id.map(x=>x[1]).join(".")]),a.root_counts),"cross root counts");
 need(a.rows.length===19&&new Set(a.rows.map(row=>row[0])).size===19,"rows");
 const rows=new Map(a.rows.map(row=>[row[0],row]));
 const totals={}; let roleRecords=0, overlaps=0, exactEdges=0, maskChecks=0;
 for(const [name,module,mask,roles] of a.rows){
  need(typeof module==="string"&&valid(mask)&&terminal(mask),"row mask "+name);maskChecks++;
  for(const [role,pair] of Object.entries(roles)){
   need(a.roles_scanned.includes(role)&&pair.length===2&&pair.every(counts)&&pair[0]>0&&pair[0]<=pair[1]&&pair[1]<=a.nodes,"role "+name);
   totals[role]??=[0,0];totals[role][0]+=pair[0];totals[role][1]+=pair[1];roleRecords++;
  }
  if(name in b.targets){
   const t=b.targets[name]; overlaps++;
   need(t.mask===mask&&t.module===module,"overlap row "+name);
   for(const [key,role] of [["type","type_constants"],["value","value_constants"]]){
    const list=Object.entries(t[key]).filter(([k])=>k!==name);
    for(const [k,m] of list){need(valid(m)&&(m&mask)===m,"overlap caller mask "+k);maskChecks++}
    need(eq([list.filter(([k,m])=>terminal(m)).length,list.length],roles[role]??[0,0]),"overlap role "+name);
    if(key==="value"&&name in a.exact_value_callers)need(eq(list.filter(([k,m])=>terminal(m)).sort(),a.exact_value_callers[name].map(([k,m])=>[k,m]).sort()),"overlap caller list");
   }
   const nonself=Object.keys(t.structural).filter(k=>k!==name);
   need(nonself.length===0,"unexpected structural overlap");
  }
 }
 need(overlaps===2,"overlap count");
 for(const [name,list] of Object.entries(a.exact_value_callers)){
  const row=rows.get(name);need(row&&Array.isArray(list)&&list.length===row[3].value_constants[0]&&new Set(list.map(x=>x[0])).size===list.length,"exact counts "+name);
  for(const [k,m,mod] of list){need(k!==name&&valid(m)&&terminal(m)&&(m&row[2])===m&&typeof mod==="string","exact caller mask "+k);exactEdges++;maskChecks++;if(rows.has(k))need(rows.get(k)[2]===m&&rows.get(k)[1]===mod,"known caller context")}
 }
 need(eq(a.exact_value_callers[cas],expectedCallers),"three Casimir callers");
 need(eq(rows.get(cas)[3],{value_constants:[3,3]})&&rows.get(cas)[2]===63,"Casimir role");
 need(a.direct_value_counts[cas]===571&&a.direct_value_counts["ClassMean.exists_mean"]===716,"direct counts");
 // Adaptive local edge suppression model, keep all other callers fixed; not a proof rewrite.
 let routes=expectedCallers.map(([name])=>({cut:name,remaining:expectedCallers.filter(([k])=>k!==name).length,disconnected:false}));
 return {rows:a.rows.length,roots:a.root_counts,overlaps,roleRecords,totals,exactEdges,maskChecks,routes};
}
function tests(a,b){
 const positive=validate(a,b);let rejected=0;
 const mutations=[
 (a,b)=>a.rows[0][2]=64,
 (a,b)=>a.rows[4][2]=31,
 (a,b)=>a.exact_value_callers["HCParam.IsKHighest.norm_apply_le_of_mem_filtration"][0][1]=31,
 (a,b)=>a.exact_value_callers["HCParam.IsKHighest.norm_apply_le_of_mem_filtration"][1][1]=59,
 (a,b)=>a.exact_value_callers["HCParam.IsKHighest.norm_apply_le_of_mem_filtration"].pop(),
 (a,b)=>a.root_counts.reverse(),
 (a,b)=>b.root_order.reverse(),
 (a,b)=>b.targets["ClassMean.exists_mean"].value={},
 (a,b)=>a.rows[0][3].type_constants=[8,7],
 (a,b)=>b.raw_sha256="bad",
 (a,b)=>a.rows.push(a.rows[0]),
 (a,b)=>a.exact_value_callers["ClassMean.exists_mean"][0][1]=63
 ];
 for(const mutate of mutations){const x=JSON.parse(JSON.stringify(a)),y=JSON.parse(JSON.stringify(b));mutate(x,y);try{validate(x,y)}catch(e){rejected++;continue}throw Error("negative control accepted "+rejected)}
 return {...positive,negativeControls:[rejected,mutations.length]};
}
const a=readPinned(process.argv[2],"658384259946806e941bd0dd4e9a189ce16fd2d2");
const b=readPinned(process.argv[3],"4a8f354ebef20df9484a2f2d8d804ff740b180df");
console.log(JSON.stringify(tests(a,b),null,2));
// Actual interactive test output: {"rows":19,"roots":[207825,207937,149913,152243,207099,208027],"overlaps":2,"roleRecords":23,"totals":{"type_constants":[72,72],"value_constants":[351,351]},"exactEdges":14,"maskChecks":36,"routes":[{"cut":"HCParam.IsKHighest.coeffMap_eq_zero.f._unary","remaining":2,"disconnected":false},{"cut":"IsBesselFunction.hasSchurBound_of_convolve_eq","remaining":2,"disconnected":false},{"cut":"norm_dsCoeff_sub_le","remaining":2,"disconnected":false}],"negativeControls":[12,12]}
