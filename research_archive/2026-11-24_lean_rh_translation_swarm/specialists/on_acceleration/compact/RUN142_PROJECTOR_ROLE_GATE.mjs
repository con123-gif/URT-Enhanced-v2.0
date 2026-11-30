/* RUN142 — 30 Nov 2026. Manager 03:12 board c4ac829cb6876cac00f8050dbcb5b416dfe1bb26.
Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; pinned sprint 6369213f644dce0fd862090490e048b4723ba17e and five lightning checkpoints read. Live spine 4a6832e3f21a0e2cd5ea8744592a6688dd3aacb3; ledger 99ed136c619e8d1bc10f2943987d1d2b170717b9. Credit Levent Alpoge, Luke Sernau, Anthropic collaborators and Claude. Compact source 72fead102f663d5c7a407964a13dc0cf9d977207.
Actual projector.json at immutable 2b02cf4398021d9554f74cdee6729157fafd5162 and current branch: identical blob 4a8f354ebef20df9484a2f2d8d804ff740b180df and exact text. RUN115_SELECTED_REVERSE.json at c7e0c936c7a86d2789373f1669222575344ce121. Independent byte hash and role/mask checks on persisted projections, not fresh raw graph scan; root counts matched accepted RUN132 receipt and RUN117 projection. Actual RUN132 jobs 141439225567, 141439291679, 141446926342 completed success on fresh check. No new Lean replay or CI.
Executed:
{
  "projection_sha256": "c8c20f60f243fc9fdebd098eb6a803fad513f1e87c495d4114bf2dd0da56a4f7",
  "raw": "a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff",
  "utf8_bytes": 5742,
  "root_counts": [
    207825,
    207937,
    149913,
    152243,
    207099,
    208027
  ],
  "targets": 13,
  "source_targets": 8,
  "mathlib_targets": 5,
  "role_mask_records": 97,
  "distinct_caller_masks": 83,
  "cross_projection_target_overlap": 0,
  "external_live_value_counts": {
    "ClassMean.exists_invariant_diagonal_form": 2,
    "ClassMean.exists_mean": 1,
    "Finset.induction": 56,
    "Finset.piecewise_insert": 6,
    "Fintype.sum_eq_add_sum_compl": 2,
    "MultilinearMap.map_add_univ": 3,
    "TwistingData.degree_le_of_coeff_frobOperator": 1,
    "TwistingData.exists_projector": 1,
    "TwistingData.frobOperator_map": 1,
    "TwistingData.hasType_twisted_hecke": 1,
    "TwistingData.pow_dvd_coeff_conj_frobOperator": 1,
    "exists_tensor_dual": 1,
    "sub_eq_of_eq_add'": 8
  },
  "other_live_helper_counts": {
    "Finset.induction": 55,
    "Finset.piecewise_insert": 5,
    "Fintype.sum_eq_add_sum_compl": 1,
    "MultilinearMap.map_add_univ": 2,
    "sub_eq_of_eq_add'": 7
  },
  "helper_witnesses": {
    "Finset.induction": "Associated.prod",
    "Finset.piecewise_insert": "Finset.piecewise_singleton",
    "Fintype.sum_eq_add_sum_compl": "ArithmeticFunction.vonMangoldt.eqOn_LFunctionResidueClassAux",
    "MultilinearMap.map_add_univ": "AlternatingMap.map_add_univ",
    "sub_eq_of_eq_add'": "CMLattice.one_le_norm_coeff_translatedWp_nonsplit"
  },
  "helpers_disconnected_by_local_five_edge_cut": 0,
  "verified_net_reduction": false
}
Adaptive result: reject library-deletion route, because all five original helpers have other terminal-live VALUE consumers outside the edited theorem. This is conditional on only deleting those five edges, not changing any other body. Do not infer global source savings. ClassMean.exists_mean has a single external VALUE caller but its actual four-clause supplier is essential; diagonal form also directly feeds projector. URT RUN145 d817fc634297d638e4cab07083b0f61e7cfbe111 closes mean native API gate with exact fibre-saturation counterexample and no shorter body. Direct source ClassMeans.lean b0cc77bf52f463d3c62d755b43030f964d32f8cf lines 80–136 read; retain degree, residue, nonunit, same N and four outputs. Do not reopen projector or class mean. New class-mean/Casimir reverse projection not present in current compact kernel directory at intake. No duplicate build. 76149 original / 81138 alternate source count inherited, zero verified net subtraction; A1–C3 OPEN human, D/E conditional. No general O(N) proof search or speed claim.
RESUME HERE: on publication of kernel class-mean/Casimir reverse-role projection, authenticate and check whether the actual norm_apply_le_of_mem_filtration supplier has other terminal-live consumers before manager considers a same-generator specialization.
HANDOFF TO manager/kernel/integration. Reproduce: node RUN142_PROJECTOR_ROLE_GATE.mjs projector.json RUN115_SELECTED_REVERSE.json
*/
import fs from "node:fs";
function utf8(s){let out=[];for(const t of s){let v=t.codePointAt(0);if(v<128)out.push(v);else if(v<2048)out.push(192|(v>>6),128|(v&63));else if(v<65536)out.push(224|(v>>12),128|((v>>6)&63),128|(v&63));else out.push(240|(v>>18),128|((v>>12)&63),128|((v>>6)&63),128|(v&63));}return out;}
function sha256(s){const r=(x,n)=>(x>>>n)|(x<<(32-n)),pr=[];for(let n=2;pr.length<64;n++)if(!pr.some(p=>n%p===0))pr.push(n);const K=pr.map(p=>Math.floor((Math.cbrt(p)%1)*4294967296)|0),h=pr.slice(0,8).map(p=>Math.floor((Math.sqrt(p)%1)*4294967296)|0);const bytes=utf8(s),len=bytes.length*8;bytes.push(128);while(bytes.length%64!==56)bytes.push(0);for(let i=7;i>=0;i--)bytes.push(Math.floor(len/256**i)%256);
for(let off=0;off<bytes.length;off+=64){let w=[];for(let i=0;i<16;i++)w[i]=(bytes[off+4*i]<<24)|(bytes[off+4*i+1]<<16)|(bytes[off+4*i+2]<<8)|bytes[off+4*i+3];for(let i=16;i<64;i++){let x=w[i-15],y=w[i-2];w[i]=(w[i-16]+(r(x,7)^r(x,18)^(x>>>3))+w[i-7]+(r(y,17)^r(y,19)^(y>>>10)))|0}let [A,B,C,D,E,F,G,H]=h;for(let i=0;i<64;i++){let t=(H+(r(E,6)^r(E,11)^r(E,25))+((E&F)^(~E&G))+K[i]+w[i])|0,u=((r(A,2)^r(A,13)^r(A,22))+((A&B)^(A&C)^(B&C)))|0;[A,B,C,D,E,F,G,H]=[(t+u)|0,A,B,C,(D+t)|0,E,F,G]}[A,B,C,D,E,F,G,H].forEach((x,i)=>h[i]=(h[i]+x)|0)}return h.map(x=>(x>>>0).toString(16).padStart(8,"0")).join("");}
function check(s,t){const need=(x,m)=>{if(!x)throw Error(m)};need(sha256("abc")==="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad","hash KAT");need(utf8(s).length===5742&&sha256(s)==="c8c20f60f243fc9fdebd098eb6a803fad513f1e87c495d4114bf2dd0da56a4f7","projector bytes");need(sha256(t)==="43ad949be20a42bc2d27382b71bca764311f50a74a3e7c44c7dbf55c6dee8da6","RUN115 bytes");const a=JSON.parse(s),b=JSON.parse(t),raw="a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff";need(a.raw_sha256===raw&&b.raw_sha256===raw&&a.terminal_bit===32&&b.terminal_bit===32&&!a.verified_net_reduction&&!b.verified_net_reduction,"scope");need(JSON.stringify(a.root_order)===JSON.stringify(b.root_order),"root order");const roots=[207825,207937,149913,152243,207099,208027];need(a.root_order.length===6&&Object.keys(a.root_counts).length===6,"roots");for(let i=0;i<6;i++)need(a.root_counts[a.root_order[i].map(x=>x[1]).join(".")]===roots[i],"root count");const T=a.targets,ks=Object.keys(T),roles=["type","value","structural"],P="TwistingData.exists_projector",M="ClassMean.exists_mean",D="ClassMean.exists_invariant_diagonal_form";need(ks.length===13,"target count");let masks=new Map(),records=0,rows={},cross=0;for(const k of ks){let x=T[k];need((x.mask&32)!==0,"target not live");need(x.module.startsWith("Mathlib.")||x.module.startsWith("New.TwistedHecke."),"module");for(const r of roles)for(const [n,m] of Object.entries(x[r])){need(Number.isInteger(m)&&m>0&&m<64&&(m&x.mask)===m,"mask implication "+n+" -> "+k);if(masks.has(n))need(masks.get(n)===m,"inconsistent caller mask");masks.set(n,m);if(T[n])need(T[n].mask===m,"selected mask");records++;}rows[k]=Object.fromEntries(roles.map(r=>[r,Object.entries(x[r]).filter(([n,m])=>n!==k&&(m&32)).map(([n])=>n)]));}
for(const n of b.nodes){const k=n.id.map(x=>x[1]).join(".");if(T[k]){need(T[k].mask===n.mask,"cross mask");cross++;}}
const H=["Finset.induction","Finset.piecewise_insert","Fintype.sum_eq_add_sum_compl","MultilinearMap.map_add_univ","sub_eq_of_eq_add'"];let survivors={};for(const k of H){need(T[k].module.startsWith("Mathlib.")&&rows[k].value.includes(P),"helper premise");survivors[k]=rows[k].value.filter(n=>n!==P);need(survivors[k].length>0,"no surviving caller");need(survivors[k].every(n=>!H.includes(n)&&n!==P),"surviving witnesses outside changed set");}
need(rows[M].value.length===1&&rows[M].value[0]===P&&rows[M].type.length===0&&rows[M].structural.length===0,"mean unique caller");need(rows[D].value.length===2&&rows[D].value.includes(M)&&rows[D].value.includes(P),"diagonal shared");need(rows[P].value.join()==="TwistingData.hasType_twisted_hecke"&&rows["TwistingData.hasType_twisted_hecke"].value.join()==="Columns.hasType_markOperator","caller chain");return {projection_sha256:sha256(s),raw,utf8_bytes:utf8(s).length,root_counts:roots,targets:ks.length,source_targets:ks.filter(k=>T[k].module.startsWith("New.")).length,mathlib_targets:H.length,role_mask_records:records,distinct_caller_masks:masks.size,cross_projection_target_overlap:cross,external_live_value_counts:Object.fromEntries(ks.map(k=>[k,rows[k].value.length])),other_live_helper_counts:Object.fromEntries(H.map(k=>[k,survivors[k].length])),helper_witnesses:Object.fromEntries(H.map(k=>[k,survivors[k][0]])),helpers_disconnected_by_local_five_edge_cut:0,verified_net_reduction:false};}
if(process.argv.length!==4)throw Error("two pinned projection files required");
console.log(JSON.stringify(check(fs.readFileSync(process.argv[2],"utf8"),fs.readFileSync(process.argv[3],"utf8")),null,2));
