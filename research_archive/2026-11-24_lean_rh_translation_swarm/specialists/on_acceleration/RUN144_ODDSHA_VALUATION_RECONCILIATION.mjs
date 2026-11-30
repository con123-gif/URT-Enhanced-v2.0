/*
RUN144 O(N) acceleration — 30 November 2026.
Manager 05:12 assignment; latest editor 05:56 ledger requires odd-only hPhi correction.
Independent exact BigInt valuation/product/kernel regression plus selected-edge projection reconciliation.
Source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.
Pinned source blob reads: OddShaBound 71e1148ba135da7530abe211af57ba8a0d63f195;
ComponentBound 61d0f229eda03e81c8d89372f05f7444ca45b09b; FittingDuality 50c522f409cc0214163df1d26b77aede4aa8100a;
Avatars dd2be51ae27b881c0f436d4aa3cb1f777c96f0aa; GaussSums b242e0965fdabcf6a8dcc3da33511507bf8bd4bf;
Components fbd540929083786c70247cfeace76a5ae9454547.
Read RUN149 Python verifier blob 3b4c26c3a40e6c9f826a1a704fe50486d522abfb and RUN150 correction 229fe0229cc6f0b536b34e1a546f9bbb23254f00.
This independently tests the scalar portion, not a rerun of that Python verifier.
Projection oddsha.json GitHub blob d65d579337a1d7960ac1615e68c0152bb5052970 checked via connector; raw ZIP/hash authentication is kernel lane's evidence, not independently streamed here.
Actual run output {"roles":20,"negatives":9,"choices":6,"comparisons":64,"histogram":{"0":8,"1":24,"2":16,"3":8,"4":8},"fullRemoval":["exists_detecting_points_component","length_le_of_detecting_points","nsmul_component_eq_zero","sum_floorDiff_dvd"],"size":192,"valuation":83160,"guards":17580,"kernels":200,"zeroBranch":6336,"smallPrime":13116,"arithmeticControls":5}
Reproduce: node RUN144_ODDSHA_VALUATION_RECONCILIATION.mjs ../kernel_extractor/compact/oddsha.json
Direct fresh job lists for 46167991747,46232195227,46292558378: all 9 jobs completed/success.
Exact conditional argument: for positive e<t let A=product Y_j, Y_j=16 phi(N) X_j^2>0 and W=A^(y^20) h_E, y=N+t+3. If c<=y^20 detector coordinates, Y_e^c divides W, hence length<=v_O(Y_e^c)<=v_O(W). For e=0 product d_i divides h_E and h_E divides W; empty A=1 allowed. v_l only counts detectors; v_O need not equal it. For large l>y², v_l(X_e)<=y^6; c<=phi(N)^2(y^6+1)<=y^9 for y>=4, since y^2(y^6+1)<=y^9. This sharper conditional large-prime guard does not shrink W because small-prime branch still pays y^20. No patch. Preserve arbitrary O, n, positive integer X uniform before local choices, both conjugation contexts, odd hc before reduction, even detector slots arbitrary, no cancellation of 2 or phi(N), small-prime supplier. The older RUN149 prose overstates all-character component annihilation; RUN150 correction accepted by editor. Do not repeat Fourier audit.
Dynamic selected graph: evaluate all subsets of actual terminal-live edges from global assembly using reference-count invalidation, compare to fresh independent mark traversal; shared Artin law, Jacobi, small-prime detector and character orthogonality survive even if all assembly edges removed. Selected direct graph only, hypothetical cuts not proven replacements, no full closure or source reduction. No native Lean replay, no new CI. Credit Alpoge, Sernau, Anthropic collaborators and Claude.
RESUME HERE: integration/URT only if literal positive-net same-caller patch appears; re-evaluate this slice with exact changed edges. Otherwise report no native compression and retain translator/finite-prime separate Jacobi and detector obligations.
*/
import {readFileSync} from "node:fs";
function verify(P){
 const req=(v,m)=>{if(!v)throw Error(m)}, name=id=>id.map(x=>x[1]).join("."), gcd=(a,b)=>b?gcd(b,a%b):a, phi=N=>Array.from({length:N},(_,i)=>i+1).filter(i=>gcd(i,N)===1).length;
 const v=(x,l)=>{req(x>0n,"positive integer");let s=0n;while(x%l===0n){s++;x/=l}return s};
 const bit=x=>BigInt(x.toString(2).length), primes=[2,3,5,7,11,17,31,101,257,1009,10007];
 const ids=["DirichletCharacter.sum_characters_eq","artin_law_component","exists_detecting_points_cocycles","exists_detecting_points_component","exists_detecting_points_hom","exists_jacobi_family","exists_length_shaOdd_le","length_le_of_detecting_points","nsmul_component_eq_zero","sum_floorDiff_dvd"];
 const callerCounts=[3,2,2,1,2,2,4,1,1,2];
 function check(Q){
  req(Q.artifact_id===15323328748&&Q.raw_sha256==="a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff"&&Q.zip_sha256==="b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68","artifact identity");
  req(Q.nodes===208113&&JSON.stringify(Q.root_counts)===JSON.stringify([207825,207937,149913,152243,207099,208027])&&Q.roots[5]==="run132_same_q_zeta_line","roots");
  req(Q.checkpoint.source_pin==="72fead102f663d5c7a407964a13dc0cf9d977207"&&Q.checkpoint.oddsha_blob==="71e1148ba135da7530abe211af57ba8a0d63f195"&&Q.checkpoint.component_blob==="61d0f229eda03e81c8d89372f05f7444ca45b09b","source pins");
  req(Q.targets.length===10,"target count");
  let roles=0;const seen=new Set();
  for(const t of Q.targets){const k=name(t.id),i=ids.indexOf(k);req(i>=0&&!seen.has(k)&&t.mask===51&&t.kind==="theorem"&&t.callers.length===callerCounts[i],"target identity/count");seen.add(k);const cSeen=new Set();let u=0;for(const c of t.callers){const ck=name(c.id)+"|"+c.role;req(!cSeen.has(ck)&&name(c.id)!==k&&c.role==="value_constants"&&c.mask>0&&(c.mask&~t.mask)===0,"caller identity/mask");cSeen.add(ck);u|=c.mask;roles++}req(u===t.mask,"caller mask union")}
  return roles;
 }
 const roles=check(P);let negatives=0;for(const mutate of [q=>q.raw_sha256="bad",q=>q.root_counts[5]--,q=>q.targets[0].mask=32,q=>q.targets[0].callers.pop(),q=>q.targets[0].callers[0].mask=4,q=>q.targets[0].callers[0].role="type_constants",q=>q.targets[0].callers[1]=q.targets[0].callers[0],q=>q.checkpoint.source_pin="old",q=>q.targets[1].id=q.targets[0].id]){const q=JSON.parse(JSON.stringify(P));mutate(q);let rejected=false;try{check(q)}catch(e){rejected=true}req(rejected,"corrupt projection accepted");negatives++}
 const root="exists_length_shaOdd_le", K=new Set(ids), key=(a,b)=>a+"|"+b;
 const edges=P.targets.flatMap(t=>t.callers.filter(c=>c.mask&32).map(c=>[name(c.id),name(t.id)])), choices=edges.filter(([a])=>a===root);
 let comparisons=0;const histogram={};let fullRemoval=[];
 // Independent fresh mark traversal versus decrementing incoming reference counts on this named-edge DAG.
 function bfs(E){const live=new Set(),todo=E.filter(([a])=>!K.has(a)).map(([,b])=>b);while(todo.length){const a=todo.pop();if(live.has(a))continue;live.add(a);for(const [c,b] of E)if(c===a)todo.push(b)}return live}
 for(let mask=0;mask<2**choices.length;mask++){
  const cut=new Set(choices.filter((_,i)=>mask&(1<<i)).map(([a,b])=>key(a,b)));
  const live=new Set(ids),counts=new Map(ids.map(t=>[t,edges.filter(([,b])=>b===t).length])),removed=new Set();const todo=[];
  const drop=(a,b)=>{const k=key(a,b);if(removed.has(k))return;removed.add(k);counts.set(b,counts.get(b)-1);if(counts.get(b)===0)todo.push(b)};
  for(const [a,b] of choices)if(cut.has(key(a,b)))drop(a,b);
  while(todo.length){const a=todo.pop();if(!live.delete(a))continue;for(const [c,b] of edges)if(c===a)drop(c,b)}
  const marked=bfs(edges.filter(([a,b])=>!cut.has(key(a,b))));req(ids.every(t=>live.has(t)===marked.has(t)),"propagation mismatch");comparisons++;const n=ids.length-live.size;histogram[n]=(histogram[n]||0)+1;if(mask===2**choices.length-1)fullRemoval=ids.filter(t=>!live.has(t))
 }
 let size=0,valuation=0,guards=0,kernels=0,zeroBranch=0,smallPrime=0;
 for(let N=1;N<=24;N++)for(let t=0;t<=7;t++){
  const y=BigInt(N+t+3), ph=BigInt(phi(N)), cap=y**20n;
  const X=Array.from({length:Math.max(0,t-1)},(_,i)=>BigInt(1+(N*17+(i+1)*13)%97));
  const Y=X.map(x=>16n*ph*x*x), A=Y.reduce((a,b)=>a*b,1n), h=BigInt(1+(N*11+t*7)%113);
  // Exact product, independently of symbolic RUN149 per-factor valuations.
  req(bit(A)<=4n*y**6n*BigInt(Y.length)+1n&&BigInt(Y.length)<=y,"size");req(4n*y**6n*BigInt(Y.length)*cap<=4n*y**27n,"size cap");size++;
  for(const l0 of primes){const l=BigInt(l0), va=v(A,l),vh=v(h,l);
   req(va===Y.reduce((s,x)=>s+v(x,l),0n),"product valuation");
   for(const ram of [1n,2n,7n]){
    const W=ram*(cap*va+vh);req(ram*vh<=W,"zero twist");zeroBranch++;
    for(let i=0;i<Y.length;i++){
     const vy=v(Y[i],l);req(vy===v(16n*ph,l)+2n*v(X[i],l),"factor 16");
     for(const c of [0n,1n,3n,cap-1n,cap]){req(c*ram*vy<=W,"detector valuation");valuation++}
     if(l<=y*y){smallPrime++;continue}
     req(l>BigInt(N+i+1+3)&&l>2n&&gcd(l,4n*ph)===1n,"large prime");
     const count=ph*ph*(v(X[i],l)+1n);req(count<=y**9n&&count<=cap,"count");
     for(let n=0n;n<=4n;n++){req(gcd(l**n,4n*ph)===1n,"Bezout guard");guards++}
    }
   }
  }
 }
 // Direct finite kernel count over Z/l^n. This is a model only, not a DVR theorem replay.
 for(const l of [2n,3n,5n,7n])for(let n=0n;n<=4n;n++)for(const a of [1n,2n,4n,8n,9n,16n,25n,49n,64n,81n]){
  const q=l**n;let k=0n;for(let x=0n;x<q;x++)if(a*x%q===0n)k++;
  const w=v(a,l), m=w<n?w:n;req(k===l**m,"kernel size");kernels++;
 }
 // Distinct necessary guards: dropping factor 4, detector count, or confusing v_l and v_O.
 req(v(16n,2n)===4n&&v(4n,2n)===2n,"factor negative");
 req(2n*v(2n,2n)>v(2n,2n),"one scalar cannot pay two independent coordinates");
 req(7n*v(2n,2n)>v(2n,2n),"ramification normalization");
 req(gcd(2n**3n,4n)===4n,"small-prime Bezout invalid");
 req(v(1n,2n)===0n,"empty product");
 return {roles,negatives,choices:choices.length,comparisons,histogram,fullRemoval,size,valuation,guards,kernels,zeroBranch,smallPrime,arithmeticControls:5};
}
console.log(JSON.stringify(verify(JSON.parse(readFileSync(process.argv[2],"utf8")))));
