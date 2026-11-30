/* RUN140 — 30 November 2026. Executed against immutable RUN115 indexed projection, NOT the absent RUN114 42442-byte file. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Projection commit c7e0c936c7a86d2789373f1669222575344ce121, blob 25a9789731debbcbd0795b054a980efd7379e14a, bytes 15235, SHA256 43ad949be20a42bc2d27382b71bca764311f50a74a3e7c44c7dbf55c6dee8da6; exact latest/pinned connector readback matched, SHA256 computed in execution with two known-answer controls. Actual GitHub RUN132 jobs 3/3 success; artifact metadata confirms ZIP digest, 72837999 bytes, not expired. No ZIP download or independent raw graph replay in this cycle; trust kernel's published indexed reverse roles/masks under that provenance. No new Lean build. Mission d659bda3, board 355f82df, editor 5b25a207 and ledger f6742271 reviewed; integration 7a6ca45e rejects isolation rewrite (no shorter literal proof).
Algorithm: role-counted propagation on selected targets; pin all external callers as live; only VALUE edges hypothetically cut; reverse/direct reciprocity checked. Independent projected reachability oracle checks each state. Dead means only under simulated edge cuts and this projection, not proved deletion. Cycles would fail oracle comparison rather than falsely report a cut; finite tests not general proof-search complexity. O(Vs+Es) initialization and monotone processing for this fixed graph; reset and oracle comparisons are test overhead; current cut lookup uses linear search per explicit cut.
Executed report: {
  "projection_sha256": "43ad949be20a42bc2d27382b71bca764311f50a74a3e7c44c7dbf55c6dee8da6",
  "projection_bytes": 15235,
  "negative_controls": 8,
  "nodes": 23,
  "targets": 13,
  "external_protected": 10,
  "role_edges": {
    "type": 0,
    "value": 29,
    "structural": 0
  },
  "incoming": [
    {
      "name": "Data.conjHolWeight_kernelWeight_bounds",
      "type": 0,
      "value": 1,
      "structural": 0
    },
    {
      "name": "Data.eq_zero_of_integral_fNatural_tableTheta",
      "type": 0,
      "value": 1,
      "structural": 0
    },
    {
      "name": "Data.exists_fNatural_approx",
      "type": 0,
      "value": 1,
      "structural": 0
    },
    {
      "name": "IsHolOfWeight.circle_mean_holMinorsPi",
      "type": 0,
      "value": 3,
      "structural": 0
    },
    {
      "name": "IsHolOfWeight.integral_mul_conj_holMinorsPi",
      "type": 0,
      "value": 2,
      "structural": 0
    },
    {
      "name": "isolation",
      "type": 0,
      "value": 1,
      "structural": 0
    },
    {
      "name": "dsCoeff_eq_holMinors",
      "type": 0,
      "value": 1,
      "structural": 0
    },
    {
      "name": "integral_mul_holMinorsPi_le",
      "type": 0,
      "value": 2,
      "structural": 0
    },
    {
      "name": "exists_near_max",
      "type": 0,
      "value": 2,
      "structural": 0
    },
    {
      "name": "integral_tail_le",
      "type": 0,
      "value": 3,
      "structural": 0
    },
    {
      "name": "norm_dsCoeff_le_pow",
      "type": 0,
      "value": 9,
      "structural": 0
    },
    {
      "name": "norm_modKernel_sub_realInner_le",
      "type": 0,
      "value": 1,
      "structural": 0
    },
    {
      "name": "reproducing_formula_modKernel",
      "type": 0,
      "value": 2,
      "structural": 0
    }
  ],
  "scenarios": [
    {
      "name": "detector isolation then shared majorant",
      "steps": [
        {
          "cut": "1:7:value",
          "conditional_dead": [
            "isolation"
          ],
          "processed": 4
        },
        {
          "cut": "3:9:value",
          "conditional_dead": [
            "isolation",
            "dsCoeff_eq_holMinors",
            "integral_mul_holMinorsPi_le"
          ],
          "processed": 8
        }
      ]
    },
    {
      "name": "detector near-max then reproducer",
      "steps": [
        {
          "cut": "1:10:value",
          "conditional_dead": [],
          "processed": 1
        },
        {
          "cut": "1:22:value",
          "conditional_dead": [],
          "processed": 2
        }
      ]
    },
    {
      "name": "majorant isolation then approximation",
      "steps": [
        {
          "cut": "7:9:value",
          "conditional_dead": [],
          "processed": 1
        },
        {
          "cut": "3:9:value",
          "conditional_dead": [
            "dsCoeff_eq_holMinors",
            "integral_mul_holMinorsPi_le"
          ],
          "processed": 5
        }
      ]
    },
    {
      "name": "detector approximation then isolation",
      "steps": [
        {
          "cut": "1:3:value",
          "conditional_dead": [
            "Data.exists_fNatural_approx",
            "norm_modKernel_sub_realInner_le"
          ],
          "processed": 6
        },
        {
          "cut": "1:7:value",
          "conditional_dead": [
            "Data.exists_fNatural_approx",
            "IsHolOfWeight.integral_mul_conj_holMinorsPi",
            "isolation",
            "dsCoeff_eq_holMinors",
            "integral_mul_holMinorsPi_le",
            "norm_modKernel_sub_realInner_le"
          ],
          "processed": 14
        }
      ]
    },
    {
      "name": "detector isolation then approximation",
      "steps": [
        {
          "cut": "1:7:value",
          "conditional_dead": [
            "isolation"
          ],
          "processed": 4
        },
        {
          "cut": "1:3:value",
          "conditional_dead": [
            "Data.exists_fNatural_approx",
            "IsHolOfWeight.integral_mul_conj_holMinorsPi",
            "isolation",
            "dsCoeff_eq_holMinors",
            "integral_mul_holMinorsPi_le",
            "norm_modKernel_sub_realInner_le"
          ],
          "processed": 14
        }
      ]
    }
  ],
  "singles": 29,
  "ordered_pairs": 812,
  "oracle_checks": 1663,
  "verified_net_reduction": false
}
Decision: isolation-only removes only isolation within the selected projection; shared majorant survives. Joint majorant caller cut would conditionally disconnect the coefficient identity but not tail or decay, which have other callers. Since integration found no shorter isolation body, retain all native suppliers; next investigate in-place approximation or weighted majorant with both contexts, only if manager selects and actual shorter body exists. Do not reopen K/isolation; no actual subtraction. No duplicate full extraction.
RESUME HERE: manager coordinate with positivity/editor on primitive sparse approximation; use this exact projection to evaluate any literal in-place candidate before native intake, no new overlays. Original 76149 vs alternate 81138 lines unchanged; human A1–C3 OPEN.
Run: node RUN140_INDEXED_PROJECTION_PROPAGATION.mjs RUN115_SELECTED_REVERSE.json
*/
import fs from "node:fs";
import crypto from "node:crypto";
function analyze(p){
 const need=(b,m)=>{if(!b)throw Error(m)}, roles=["type","value","structural"];
 need(p.schema==="selected-reverse-index-v1"&&p.source_pin==="72fead102f663d5c7a407964a13dc0cf9d977207"&&p.raw_sha256==="a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff"&&p.zip_sha256==="b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68"&&p.artifact_id===15323328748&&p.run===46292558378&&p.terminal_bit===32&&p.verified_net_reduction===false,"scope");
 const N=p.nodes.length,T=new Set(p.targets.map(x=>x.node)), label=i=>p.nodes[i].id.map(x=>x[1]).join("."), ids=p.nodes.map(n=>JSON.stringify(n.id)), idx=n=>{const a=p.nodes.map((x,i)=>[x.id.at(-1)[1],i]).filter(x=>x[0]===n);need(a.length===1,"name "+n);return a[0][1]};
 need(N===23&&T.size===13&&T.size===p.targets.length&&new Set(ids).size===N&&p.nodes.every(n=>n.mask&32),"roster");
 const E=[], key=(s,t,r)=>`${s}:${t}:${r}`, external=new Set(p.nodes.map((_,i)=>i).filter(i=>!T.has(i))), seen=new Set(), declared=new Set();
 for(const t of p.targets){need(Number.isInteger(t.node)&&t.node>=0&&t.node<N,"target index");for(const r of roles){for(const [kind,list] of [["reverse",t.reverse[r]],["direct",t.direct_selected[r]]]){need(Array.isArray(list)&&new Set(list).size===list.length,"role list");for(const v of list){need(Number.isInteger(v)&&v>=0&&v<N&&v!==t.node,"edge endpoint");if(kind==="reverse"){const k=key(v,t.node,r);need(!seen.has(k),"duplicate edge");seen.add(k);E.push({s:v,t:t.node,r,k})}else{need(T.has(v),"outgoing target");declared.add(key(t.node,v,r))}}}}}
 need(E.every(e=>!T.has(e.s)||declared.has(e.k))&&[...declared].every(k=>seen.has(k)),"target reciprocity");
 const out=Array.from({length:N},()=>[]);for(const e of E)out[e.s].push(e);
 const d=idx("eq_zero_of_integral_fNatural_tableTheta"),a=idx("exists_fNatural_approx"),i=idx("isolation"),m=idx("integral_mul_holMinorsPi_le"),n=idx("exists_near_max"),r=idx("reproducing_formula_modKernel");
 const edge=(s,t)=>key(s,t,"value");
 let dead,cut,count,processed,checks=0;
 const reset=()=>{dead=new Set();cut=new Set();count=Array(N).fill(0);processed=0;for(const e of E)count[e.t]++};
 const oracle=()=>{let live=new Set(external),q=[...external];for(let j=0;j<q.length;j++)for(const e of out[q[j]])if(!cut.has(e.k)&&!live.has(e.t)){live.add(e.t);q.push(e.t)}return [...T].filter(t=>!live.has(t)).sort((a,b)=>a-b)};
 function apply(k){need(seen.has(k)&&k.endsWith(":value")&&!cut.has(k),"invalid cut");cut.add(k);let e=E.find(e=>e.k===k),q=[];const dec=t=>{processed++;need(--count[t]>=0,"count underflow");if(count[t]===0&&!dead.has(t)){dead.add(t);q.push(t)}};if(!dead.has(e.s))dec(e.t);for(let j=0;j<q.length;j++)for(const f of out[q[j]])if(!cut.has(f.k))dec(f.t);const actual=[...dead].sort((a,b)=>a-b);need(JSON.stringify(actual)===JSON.stringify(oracle()),"oracle mismatch");checks++;return actual.map(label)}
 function scenario(name,ks){reset();let steps=ks.map(k=>({cut:k,conditional_dead:apply(k),processed}));return {name,steps}}
 reset();need(oracle().length===0,"baseline");
 const scenarios=[scenario("detector isolation then shared majorant", [edge(d,i),edge(a,m)]),scenario("detector near-max then reproducer",[edge(d,n),edge(d,r)]),scenario("majorant isolation then approximation",[edge(i,m),edge(a,m)]),scenario("detector approximation then isolation",[edge(d,a),edge(d,i)]),scenario("detector isolation then approximation",[edge(d,i),edge(d,a)])];
 reset();need(oracle().length===0&&dead.size===0&&cut.size===0,"rollback");
 // All single and two-edge sequences on the actual supplied projection, in both orders.
 const value=E.filter(e=>e.r==="value");let singles=0,pairs=0;for(const e of value){reset();apply(e.k);singles++;for(const f of value)if(f.k!==e.k){reset();apply(e.k);apply(f.k);pairs++}}
 return {nodes:N,targets:T.size,external_protected:external.size,role_edges:Object.fromEntries(roles.map(r=>[r,E.filter(e=>e.r===r).length])),incoming:p.targets.map(t=>({name:label(t.node),...Object.fromEntries(roles.map(r=>[r,t.reverse[r].length]))})),scenarios,singles,ordered_pairs:pairs,oracle_checks:checks,verified_net_reduction:false};
}
const b=fs.readFileSync(process.argv[2]);if(b.length!==15235||crypto.createHash("sha256").update(b).digest("hex")!=="43ad949be20a42bc2d27382b71bca764311f50a74a3e7c44c7dbf55c6dee8da6")throw Error("projection identity");const p=JSON.parse(b);const res=analyze(p);console.log(JSON.stringify(res,null,2));
