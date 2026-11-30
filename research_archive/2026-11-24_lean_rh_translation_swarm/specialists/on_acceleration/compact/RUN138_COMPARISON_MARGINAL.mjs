/* RUN138 — marginal comparison-form supplier budget, 30 Nov 2026.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Manager board bfae45a4a063c949c8454adab05087e54297be9c; mission d659bda372380d2f4ce11ced0abb469a0bff9e64.
Spine f2fa3af709df705073878b3cf42c5c445fbade04; ledger 0997b65cdfc2bbcefebb50d46e7852433350029e.
Source pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Actual JS execution on the two freshly fetched pinned source files: [{"label":"detection","name":"Data.eq_zero_of_integral_fNatural_tableTheta","lines":38,"range":[199,236],"callerMentions":[212,218]},{"label":"norm","name":"normSqAt_comparisonForm_le","lines":33,"range":[131,163],"callerMentions":[219]},{"label":"testedness","name":"tableTheta_adjoint_eq_zero","lines":23,"range":[170,192],"callerMentions":[227]},{"label":"integrality","name":"comparisonForm_mem_integralForms","lines":11,"range":[116,126],"callerMentions":[219]},{"label":"pairing","name":"inner_adjoint_comparisonForm","lines":31,"range":[81,111],"callerMentions":[213]}].
Six projected propagation controls passed (synthetic, NOT kernel replay).
RUN113 kernel checkpoint 0acc57d1c3d6090670510f2896c2361d22b440a2 states that the
five supplier declarations have only exists_comparison_forms as nonself direct
consumer, mask 51. These are inherited audited edges, not a fresh graph scan.
Detection has TWO source uses (kappa nonzero and surjectivity), ONE value edge;
changing either alone does not remove the edge. Shared pairing and all six
caller clauses (H,ad,sur,tst,int,S) retained at LiftVolumeHeight:108–127.
The source-local comparison is detection 38, norm 33, testedness 23 code lines.
This is existing local code, NOT estimated transitive exclusive code.
Detector requires same D,j,F, all i and zeta, original quotient measure,
holomorphic/rapid conditions, near-max, isolation and reproduction; retain
all primitive suppliers until a complete replacement passes. Norm and testedness
need their original conjugate/Hecke and twist premises; do not weaken them.
If ONLY the complete detector declaration's 38-line span is replaced by c
code lines with identical other source and unchanged imports, original code
count is 76149-38+c; accepted alternate 81138-38+c. No detached source modules
under unchanged headers. No candidate c is known; actual matched-original
saving zero. The three cached JSON projections were not persisted in the
available repository (RUN137 and RUN113 commits contain scripts only);
this run does NOT reconstruct the full graph or make up exclusive counts.
Optional cached reverse.json consumer below calculates conservative marginal
dead declarations within the selected projection using complete incoming
type/value/structural records, conditional on cutting the specified value edge
with no new incoming edges. It leaves external live callers and cycles alive.
It does NOT claim a full transitive cut, source deletion or original Main
kernel reachability (that root is not in the accepted alternate projection).
No full scan, duplicate build, Lean replay or verified net compression.
RESUME HERE: kernel lane provide RUN113 reverse.json (or new targeted projection)
and joined.json as actual cached files; run this projection-only certificate,
then review the near-max/isolation/reproduction replacement at Separation
199–236, not the short comparison assembly. Keep frozen RUN109/119/132.
HANDOFF TO manager, kernel, URT and integration.
Reproduce: node RUN138_COMPARISON_MARGINAL.mjs /path/to/grh-compact/src [reverse.json]
*/
import fs from "node:fs";
import crypto from "node:crypto";
function scan(s){let depth=0,str=false;const out=s.replace(/\n$/,"").split(/\r?\n/).map(l=>{let b="";for(let i=0;i<l.length;){if(depth){if(l.startsWith("/-",i)){depth++;i+=2}else if(l.startsWith("-/",i)){depth--;i+=2}else i++}else if(str){b+=l[i];if(l[i]==="\\"&&i+1<l.length){b+=l[i+1];i+=2}else{if(l[i]==='"')str=false;i++}}else if(l.startsWith("--",i))break;else if(l.startsWith("/-",i)){depth=1;b+=" ";i+=2}else{b+=l[i];str=l[i]==='"';i++}}return b;});if(depth||str)throw Error("unclosed comment/string");return out;}

function requireOK(b,m){if(!b)throw Error(m);}

function auditSources(src,branches){let c=scan(src["New/Rows/ComparisonForms.lean"]);let s=scan(src["New/Rows/Separation.lean"]);requireOK(c.filter(x=>x.trim()).length===164&&s.filter(x=>x.trim()).length===167,"module code count");let result=branches.map(([label,name,file,a,b,n])=>{let rows=scan(src[file]).slice(a-1,b);requireOK(rows[0].startsWith("lemma "+name+" "),name+" anchor");requireOK(rows.filter(x=>x.trim()).length===n,name+" count");return {label,name,lines:n,range:[a,b],callerMentions:c.slice(199,227).map((x,i)=>x.includes(name.split(".").at(-1))?i+200:null).filter(x=>x!==null)};});requireOK(JSON.stringify(result.map(x=>x.callerMentions))===JSON.stringify([[212,218],[219],[227],[219],[213]]),"caller positions");requireOK(s[215].includes("exists_near_max")&&s[219].includes("isolation")&&s[221].includes("reproducing_formula_modKernel"),"detector three seams");return result;}

function cascade(records,parent,child,bit=32){const key=r=>JSON.stringify(r.id),roles=["type","value","structural"],p=key(parent),t=key(child);requireOK(parent.mask&bit,"parent not live");const selected=new Map(records.filter(r=>r.mask&bit).map(r=>[key(r),r]));requireOK(selected.has(t),"child absent");let counts=new Map(),out=new Map(),found=false;for(const [k,r] of selected){let n=0;for(const role of roles){requireOK(Array.isArray(r.reverse[role]),"missing reverse role");for(const q of r.reverse[role]){const j=key(q);if(!(q.mask&bit)||j===k)continue;if(k===t&&j===p&&role==="value"){requireOK(!found,"duplicate cut");found=true;continue;}n++;if(selected.has(j)){if(!out.has(j))out.set(j,[]);out.get(j).push(k);}}}counts.set(k,n);}requireOK(found,"no actual value edge");let q=counts.get(t)===0?[t]:[],dead=new Set(q);for(const x of q)for(const y of out.get(x)||[]){let n=counts.get(y)-1;counts.set(y,n);requireOK(n>=0,"count underflow");if(n===0&&!dead.has(y)){dead.add(y);q.push(y);}}return [...dead].map(x=>selected.get(x).id);}

function testCascade(){const r=(s,mask=32)=>({id:[["s",s]],mask});const d=(s,value=[],type=[],structural=[])=>({...r(s),reverse:{value,type,structural}});const p=r("p"),a=r("a"),b=r("b"),u=r("u"),old=r("old",1);let A=d("a",[p]),B=d("b",[a,old]);requireOK(cascade([A,B],p,A).length===2,"cascade");requireOK(cascade([A,d("b",[a,u])],p,A).length===1,"shared");requireOK(cascade([d("a",[p],[p]),B],p,A).length===0,"type retained");requireOK(cascade([d("a",[p],[],[u]),B],p,A).length===0,"structural retained");requireOK(cascade([d("a",[p,b]),B],p,A).length===0,"cycle conservative");let failed=false;try{cascade([d("a",[])],p,A)}catch(e){failed=true}requireOK(failed,"absent edge must reject");return 6;}
const branches=[["detection","Data.eq_zero_of_integral_fNatural_tableTheta","New/Rows/Separation.lean",199,236,38],["norm","normSqAt_comparisonForm_le","New/Rows/ComparisonForms.lean",131,163,33],["testedness","tableTheta_adjoint_eq_zero","New/Rows/ComparisonForms.lean",170,192,23],["integrality","comparisonForm_mem_integralForms","New/Rows/ComparisonForms.lean",116,126,11],["pairing","inner_adjoint_comparisonForm","New/Rows/ComparisonForms.lean",81,111,31]];
const expected={"New/Rows/ComparisonForms.lean":"14ef893c54f5db837ea7e4f143b2b1a444b89b5a","New/Rows/Separation.lean":"cbd60ebb20b771dc6107f3d54df0397ee7707e4d"};
const source={};for(const [n,h] of Object.entries(expected)){const b=fs.readFileSync(process.argv[2]+"/"+n);requireOK(crypto.createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex")===h,"blob "+n);source[n]=b.toString("utf8");}
const result={source:auditSources(source,branches),controls:testCascade(),verified_net_reduction:false,projected_cuts:null};
if(process.argv[3]){const p=JSON.parse(fs.readFileSync(process.argv[3],"utf8"));requireOK(p.raw_sha256==="a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff"&&p.terminal_bit===32,"projection pin");requireOK(JSON.stringify(p.target.id)==='[["s","exists_comparison_forms"]]','target');const records=p.suppliers;result.projected_cuts=branches.map(([label,name])=>{const matches=records.filter(r=>r.id.map(x=>x[1]).join(".")===name||r.id.at(-1)[1]===name.split(".").at(-1));requireOK(matches.length===1,"ambiguous "+name);return {label,conditional_selected_dead:cascade(records,p.target,matches[0],32)};});}
console.log(JSON.stringify(result,null,2));
