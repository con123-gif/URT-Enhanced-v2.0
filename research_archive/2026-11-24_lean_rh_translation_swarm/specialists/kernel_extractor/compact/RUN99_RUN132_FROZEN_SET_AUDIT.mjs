// RUN99: independent exact frozen-root membership comparison, no new Lean build.
// 29 Nov 2026; compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
// Usage: node RUN99_RUN132_FROZEN_SET_AUDIT.mjs <RUN119 membership.jsonl> <RUN132 membership.jsonl> <RUN132 status.json>
// The parent membership SHA256 is pinned to the accepted run 46232195227.
// RUN132 status must be the actual run 46241500852 and list the membership hash.
// Do not infer mathematical failure from a route-identity failure. No deletion
// until actual terminal graph, exact theorem and axiom audits pass.
// Credit Alpöge, Sernau, Anthropic collaborators and Claude.
// Actual connector-JS tests (not a native run): real RUN119 union histogram
// projected to bits 1/256 gives [55,167,207770] [old-only,new-only,shared].
// Real named mask checks, RUN94 A1 bit check, three set controls and 37
// route mutations rejected. CLI file intake has not yet executed on actual RUN132.
import {createReadStream, readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {createInterface} from 'node:readline';
const roots=["urt_native_zeta_line","run119_a2_b4_paired_relative_zeta_line","Data.audit_common_q_short_only","Data.audit_common_q_prefix","urt_run131_hybrid_star","run132_same_q_zeta_line"];
const required=["Data.run111_span_short_ramifiedColumns","Data.kernelRun91_exists_indexDvd_Bmu_divisible","Data.audit_common_q_short_only","Data.audit_common_q_prefix","Data.urt_integral_selected_tail_budget","Data.audit_same_q_hybrid_star","Data.urt_actual_nested_raw_ranks","Data.urt_star_from_index_budget","Data.editor128_paired_relative_C","Data.finrank_rows_ne_zero_run122","urt_run131_hybrid_star","run132_same_q_primeError","run132_same_q_right_half","run132_same_q_zeta_line","Data.urt_integral_selected_tail","Data.urt_actual_prime_gauge","Data.audit_actual_prime_margin_from_source","Data.urt_prime_J_weighted_budget","Data.urt_prime_J_le_x_allowedLoss","Data.audit_tail_of_image2","Data.urt_hybrid_star_of_sets","Data.urt_hybrid_family_of_sets","urt_nested_short_basis","Data.urt_indexLe_join","Data.ramifiedColumns_fill_rows_run122"];
const banned=["New.grh","New.zeta_zeros_on_line","riemannHypothesis","star_inequality","riemannZeta_eq_zero_re","run91_original_star_control","urt_native_zeta_line","run119_a2_b4_paired_relative_star","run119_a2_b4_paired_relative_primeError","run119_a2_b4_paired_relative_right_half","run119_a2_b4_paired_relative_zeta_line"];
const observed=["Data.exists_indexDvd_Bmu_divisible","Data.span_short_ramifiedColumns","Data.short_forms","Data.exists_family_covolumeSq_le","Data.enough_forms","Data.finrank_rows_ne_zero","Data.heightLe_volume_rows","Data.heightLe_volume_ratio_sq","Data.volume_iota_eq_prod_liftVolume","Data.crude_rows","Data.exists_indexDvd_fourierOp_pow","Data.IsMarked.hasType_prod_markOperator_pow","exists_mul_mem_integralAbove","Filling.sieve","Data.finrank_rows_le_mass","Data.dep95_heightLe_volume_ratio_sq","Data.CostsSquares.mul","Filling.Fits.exists_translate_finrank_comap_le","Data.ramifiedColumns_fill_rows"];
function project(mask, right){return (mask&1)|((mask&right)?2:0)}
function projectionHistogram(h,right){let result=[0,0,0,0];for(const [k,n] of Object.entries(h)){if(!Number.isSafeInteger(n)||n<=0)throw Error("invalid histogram");result[project(Number(k),right)]+=n}return result.slice(1)}
function compareSets(parent,current){let mismatch=[];for(const [id,v] of parent){if(current.get(id)!==v)mismatch.push([id,v,current.get(id)||0])}for(const [id,v] of current){if(!parent.has(id))mismatch.push([id,0,v])}return mismatch}
function routeChecks(m){const checks={};for(const n of required)checks[n+":terminal"]=!!(m[n]&32);for(const n of banned)checks[n+":terminal-absent"]=!(m[n]&32);roots.forEach((n,i)=>checks[n+":own-root"]=!!(m[n]&(1<<i)));checks["new-index:prefix"]=!!(m["Data.kernelRun91_exists_indexDvd_Bmu_divisible"]&8);checks["old-index:prefix-absent"]=!(m["Data.exists_indexDvd_Bmu_divisible"]&8);return checks}
const want=new Set([...roots,...required,...banned,...observed]);
const fail=m=>{throw new Error(m)};
async function intake(path,right,limit,expectedHash,expectedBytes) {
  const projected=new Map(), named=Object.fromEntries([...want].map(n=>[n,0]));
  const ids=new Set(); const hist={}; let bytes=0;
  const sha=createHash('sha256'); const stream=createReadStream(path);
  stream.on('data',b=>{sha.update(b);bytes+=b.length});
  for await(const line of createInterface({input:stream,crlfDelay:Infinity})){
    const row=JSON.parse(line), m=row.root_mask, id=JSON.stringify(row.id);
    if(!Array.isArray(row.id)||!row.id.length||!Number.isInteger(m)||m<=0||m>=limit||ids.has(id))fail('invalid or duplicate membership row');
    ids.add(id);hist[m]=(hist[m]||0)+1;
    const z=project(m,right); if(z)projected.set(id,z);
    if(row.id.every(x=>Array.isArray(x)&&x[0]==='s')){
      const n=row.id.map(x=>x[1]).join('.');
      if(want.has(n)&&JSON.stringify(row.id)===JSON.stringify(n.split('.').map(s=>['s',s]))) named[n]=m;
    }
  }
  if(sha.digest('hex')!==expectedHash||bytes!==expectedBytes)fail('membership hash/size mismatch');
  return {projected,named,hist};
}
async function main(){
  const [oldPath,newPath,statusPath]=process.argv.slice(2);
  if(!oldPath||!newPath||!statusPath)fail('three paths required');
  const status=JSON.parse(readFileSync(statusPath,'utf8'));
  if(status.id!=='rh-compact-run132-same-q-terminal-20261129'||status.status!=='pass'||status.returncode!==0||!String(status.run_url).endsWith('/46241500852'))fail('not accepted actual RUN132 receipt');
  const rows=[...(status.outputs_committed||[]),...(status.outputs_artifact_only||[])].filter(x=>x.path==='run92/root_membership.jsonl');
  if(rows.length!==1||!/^[0-9a-f]{64}$/.test(rows[0].sha256)||!Number.isSafeInteger(rows[0].bytes))fail('membership receipt missing');
  const old=await intake(oldPath,256,512,'5d31a1cbadde7cb0ba5f4e741e8cf30b4f098235bcb1fa0875483b9b9b5d8d17',20712979);
  const next=await intake(newPath,2,64,rows[0].sha256,rows[0].bytes);
  const prevHist=projectionHistogram(old.hist,256), nextHist=projectionHistogram(next.hist,2);
  if(JSON.stringify(prevHist)!==JSON.stringify([55,167,207770]))fail('parent histogram changed');
  const diff=compareSets(old.projected,next.projected), checks=routeChecks(next.named);
  const ok=diff.length===0&&Object.values(checks).every(Boolean);
  console.log(JSON.stringify({ok,prevHist,nextHist,frozenMembershipMismatches:diff.length,firstMismatches:diff.slice(0,20),checks,observedMasks:next.named,human_assembly_verified:false},null,2));
  if(!ok)process.exitCode=1;
}
main().catch(e=>{console.error(e);process.exitCode=1});
// RESUME HERE: use actual RUN132 artifact and receipt; if route check fails,
// inspect the exact surviving dependency path; no duplicate build or theorem.
