/* RUN141 — 30 November 2026. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 02:14 GMT, spine 71a6f04c72e1e08be84c7488af3ea4d7572af8f7, ledger 71076e8dd7ab958b38ddbda625688ec55c826c53. Five lightning checkpoints read. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Actual RUN114 detection.json at 71d73484 (blob 86e1fe8b427703781e310e0a2cfd430417a7f522) and RUN115_SELECTED_REVERSE.json at c7e0c936c7a86d2789373f1669222575344ce121 (blob 25a9789731debbcbd0795b054a980efd7379e14a) read from immutable commits AND latest branch; exact text and blob equality checked. Independently hashed ASCII bytes in the JS execution isolate using SHA256 and two known-answer controls. Reconciled complete incoming terminal-live role sets on common targets, and direct selected role sets restricted to common endpoints. No full raw graph scan: source is kernel's persisted projection, not independently re-extracted proof terms. No new synthetic cuts. No new CI dispatched. Actual RUN132 job API fresh 3/3 success (141439225567, 141439291679, 141446926342), previous endpoint retained.
Executed result:
{
  "sha256": [
    "45e1f0f710a59fffe38645a94b86aa365bc3cf12d39782101cd960a62a213245",
    "43ad949be20a42bc2d27382b71bca764311f50a74a3e7c44c7dbf55c6dee8da6"
  ],
  "bytes": [
    42442,
    15235
  ],
  "raw": "a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff",
  "terminal_bit": 32,
  "selected": [
    15,
    13
  ],
  "common": [
    "Data.eq_zero_of_integral_fNatural_tableTheta",
    "Data.conjHolWeight_kernelWeight_bounds",
    "isolation",
    "exists_near_max",
    "Data.exists_fNatural_approx",
    "reproducing_formula_modKernel"
  ],
  "common_roles": 18,
  "common_reverse_edges": 8,
  "common_direct_edges": 7,
  "internal_reciprocity": 36,
  "union_selected": 22,
  "union_observed_metadata": 51,
  "union_role_edges": {
    "type": 0,
    "value": 61,
    "structural": 0
  },
  "negative_identity_controls": 4,
  "verified_net_reduction": false
}
Manager's newer projector experiment: integration 04a6f6231b24e964a6277947608aae41e7273a0c, URT 416ab5214f42fb7606faa63a5012875b17941b46 and audit 4edd19c46fea3c943b0c6c9d29f15cb485c8af15 report NO CANDIDATE, conditional human telescope only. Kernel projector role projection not yet located (commit search returned manager announcement only). Do not prepare an alternate body, dispatch a build, or infer removable source from shared imports. K/isolation closed for compression. Original 76149 vs alternate 81138 code lines remains inherited, zero verified subtraction; all independent human suppliers remain open.
Complexity: reconciliation uses hash maps/sets and sorting per incoming list (not claimed O(N) in general); no runtime or speedup measured. SHA input ASCII only. This is reproducible bounded evidence, not independent RH proof.
RESUME HERE: obtain kernel's hash-bound actual projector projection once published, reconcile full role lists with current root masks; since native gate is closed, use only for manager's next genuinely distinct caller, not repeat synthetic cuts or reopen telescope.
HANDOFF TO manager/kernel/integration. Reproduce: node RUN141_DETECTION_RECONCILE.mjs detection.json RUN115_SELECTED_REVERSE.json
*/
import fs from "node:fs";
function sha256(s){
  const r=(x,n)=>(x>>>n)|(x<<(32-n)),pr=[];for(let n=2;pr.length<64;n++)if(!pr.some(p=>n%p===0))pr.push(n);
  const K=pr.map(p=>Math.floor((Math.cbrt(p)%1)*4294967296)|0),h=pr.slice(0,8).map(p=>Math.floor((Math.sqrt(p)%1)*4294967296)|0);
  const bytes=Array.from(s,c=>{let v=c.charCodeAt(0);if(v>127)throw Error("non-ASCII");return v}); const len=bytes.length*8;bytes.push(128);while(bytes.length%64!==56)bytes.push(0);for(let i=7;i>=0;i--)bytes.push(Math.floor(len/256**i)%256);
  for(let off=0;off<bytes.length;off+=64){let w=[];for(let i=0;i<16;i++)w[i]=(bytes[off+4*i]<<24)|(bytes[off+4*i+1]<<16)|(bytes[off+4*i+2]<<8)|bytes[off+4*i+3];for(let i=16;i<64;i++){let x=w[i-15],y=w[i-2];w[i]=(w[i-16]+(r(x,7)^r(x,18)^(x>>>3))+w[i-7]+(r(y,17)^r(y,19)^(y>>>10)))|0}let [A,B,C,D,E,F,G,H]=h;for(let i=0;i<64;i++){let t=(H+(r(E,6)^r(E,11)^r(E,25))+((E&F)^(~E&G))+K[i]+w[i])|0,u=((r(A,2)^r(A,13)^r(A,22))+((A&B)^(A&C)^(B&C)))|0;[A,B,C,D,E,F,G,H]=[(t+u)|0,A,B,C,(D+t)|0,E,F,G]}[A,B,C,D,E,F,G,H].forEach((x,i)=>h[i]=(h[i]+x)|0)}
  return h.map(x=>(x>>>0).toString(16).padStart(8,"0")).join("");
}
function reconcile(s,t){
 const need=(v,msg)=>{if(!v)throw Error(msg)}, key=x=>JSON.stringify(x),roles=["type","value","structural"],label=x=>x.map(v=>v[1]).join(".");
 need(sha256("")==="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","hash empty");need(sha256("abc")==="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad","hash abc");
 const pins=["45e1f0f710a59fffe38645a94b86aa365bc3cf12d39782101cd960a62a213245","43ad949be20a42bc2d27382b71bca764311f50a74a3e7c44c7dbf55c6dee8da6"];
 need(s.length===42442&&sha256(s)===pins[0],"RUN114 identity");need(t.length===15235&&sha256(t)===pins[1],"RUN115 identity");
 const a=JSON.parse(s),b=JSON.parse(t),raw="a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff";need(a.raw_sha256===raw&&b.raw_sha256===raw&&a.terminal_bit===32&&b.terminal_bit===32&&key(a.root_order)===key(b.root_order)&&!a.verified_net_reduction&&!b.verified_net_reduction,"same graph scope");
 const A=[a.detector,...a.suppliers], B=b.targets.map(x=>({...b.nodes[x.node],reverse:Object.fromEntries(roles.map(r=>[r,x.reverse[r].map(i=>b.nodes[i])])),direct_selected:Object.fromEntries(roles.map(r=>[r,x.direct_selected[r].map(i=>b.nodes[i])]))}));
 const meta=x=>key([x.id,x.module,x.kind,x.mask]),M=new Map(), selected=new Map(), edges=new Set(), count={type:0,value:0,structural:0};let commonRoles=0,commonEdges=0,commonDirectEdges=0;
 const rows=[A,B].map(L=>new Map(L.map(x=>[key(x.id),x])));
 for(const [j,L] of [A,B].entries()){need(rows[j].size===L.length,"duplicate target");for(const x of L){const k=key(x.id);need(x.mask&32,"target not live");for(const y of [x,...roles.flatMap(r=>[...x.reverse[r],...x.direct_selected[r]])]){let z=key(y.id);need(!M.has(z)||M.get(z)===meta(y),"inconsistent node metadata "+label(y.id));M.set(z,meta(y))}for(const r of roles){const incoming=x.reverse[r].map(y=>key(y.id));need(new Set(incoming).size===incoming.length,"duplicate reverse");for(const y of x.reverse[r])if((y.mask&32)&&key(y.id)!==k){const e=key([key(y.id),k,r]);if(!edges.has(e)){edges.add(e);count[r]++}}}if(!selected.has(k))selected.set(k,x);}}
 const common=[...rows[0].keys()].filter(k=>rows[1].has(k)),commonSet=new Set(common);
 for(const k of common){const x=rows[0].get(k),y=rows[1].get(k);for(const r of roles){const f=z=>z.reverse[r].filter(w=>w.mask&32&&key(w.id)!==k).map(meta).sort();const u=f(x),v=f(y);need(key(u)===key(v),"reverse discrepancy "+label(x.id)+" "+r);commonRoles++;commonEdges+=u.length;const g=z=>z.direct_selected[r].filter(w=>commonSet.has(key(w.id))&&key(w.id)!==k).map(meta).sort();need(key(g(x))===key(g(y)),"common direct discrepancy "+label(x.id)+" "+r);commonDirectEdges+=g(x).length}}
 // Verify all internal live edges against reverse records where the projection supplies both endpoints.
 let reciprocity=0;for(const L of rows)for(const [k,x] of L)for(const r of roles)for(const y of x.reverse[r]){const u=key(y.id);if(u===k||!L.has(u)||!(y.mask&32))continue;need(L.get(u).direct_selected[r].some(z=>key(z.id)===k),"missing reciprocal direct "+label(y.id)+"→"+label(x.id));reciprocity++}
 let negatives=0;for(const [u,v] of [[s+" ",t],[s,t+" "],[s.replace("isolation","isolationX"),t],[s,t.replace("isolation","isolationX")]]){if((u.length===42442&&sha256(u)===pins[0])&&(v.length===15235&&sha256(v)===pins[1]))throw Error("negative accepted");negatives++}
 return {sha256:pins,bytes:[s.length,t.length],raw,terminal_bit:32,selected:[A.length,B.length],common:common.map(k=>label(rows[0].get(k).id)),common_roles:commonRoles,common_reverse_edges:commonEdges,common_direct_edges:commonDirectEdges,internal_reciprocity:reciprocity,union_selected:selected.size,union_observed_metadata:M.size,union_role_edges:count,negative_identity_controls:negatives,verified_net_reduction:false};
}
if(process.argv.length!==4)throw Error("two pinned projections required");
console.log(JSON.stringify(reconcile(fs.readFileSync(process.argv[2],"utf8"),fs.readFileSync(process.argv[3],"utf8")),null,2));
