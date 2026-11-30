/*
RUN149 O(N) acceleration — independent A1 determinant-count audit, 30 Nov 2026.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Conditional human mathematics; no new native replay or RH closure.
Mission current d659bda372380d2f4ce11ced0abb469a0bff9e64, sprint 6369213f, lightning 915f23be and five linked checkpoints read. Manager 10:12 board, current spine 2e3627c872fe50ac37ea8313a06c429fee58f027 (8623 words), ledger bf0a5659a74f052a8c578a5166a5c2f51aae356a. Peer RUN148 273d8152 and RUN149 605411cc read.
Source: lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src/New/TwistedHecke/ElementaryDivisors.lean blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, 34–40, 77–109, 229–245; TwistingData.lean 75–99 (deepForms uses strict depth < d).
Scope: the determinant conjunct at actual exists_depth_factorization, both hasType_twisted_hecke callers. Preserve valuation ring domain O, CharZero, w nonzero, all original T, a<r, finite X,E, all depths <=x, same surjection and all-frame transport hf, Hermite/Smith existence and exact orientation D=K diag(t_i) P, v_i=P^{-1}e_i. Do not identify the two caller witnesses.

Symbolic proof: h0 from hf supplies t_i | w^{d_beta}(rho(gamma)v_{i,y})_beta for every y,gamma,beta. Identity gamma plus d_beta<=x yields t_i | every coordinate of w^x v_i. Apply row i of P to get t_i|w^x. No division or assumption t_i is a power of w, no discrete valuation needed.
Set m_i=min{j in [0,x]:t_i|w^j}, S_q={i:m_i>q}. Divisibility is monotone along powers, and the cap makes the minimum exist. The failed exponents are exactly [0,m_i), including x=0 or empty I; w unit forces all m_i=0. Thus det D|w^{sum_i m_i}, and the single bipartite incidence identity sum_i m_i=sum_{q=0}^{x-1}|S_q|.
If i in S_q and d_beta<=q, a unit coefficient in h0 would force t_i|w^{d_beta}|w^q, contradiction. Therefore after residue reduction ALL translates have zero coefficients at d_beta<=q. In particular reduced v_i lies in X→V_{q+1}, where V_j=deepForms at j (strict d_beta<j). P remains an integral left inverse after reduction, so selected reduced columns are independent and |S_q|<=dim(X→V_{q+1}). This is stronger than the native V_q count. V_{q+1} subset V_q, so the original conclusion follows verbatim. No need to change either caller or any later bound. In notation d_j=dim(X→V_j), the optional strengthened exponent sum_{j=1}^x d_j is <= original sum_{j=0}^{x-1} d_j, difference d_0-d_x>=0 (x=0 both empty). This is not a verified source change. The original already uses a double count; editor can state one incidence identity, not repeat the full derivation. Preserve the stronger guard only as an observation; no new overlay.
Adaptive route: first test direct valuation formula, reject because no discrete group or equality t_i=w^m_i. Reuse h0 and cap, merge same Smith columns across two orientations only within each caller. After threshold monotonicity succeeds, recompute: dense incidence matrix unnecessary; count from m_i alone, use strict depth shift to pay rank using existing left inverse. Backtrack from dropping cap, equality case, nonunit left inverse, and identity-only frame. Both callers still need the same theorem; no body edges cut. Kernel lane owns authenticated graph scan; no duplicated scan.
Work comparison: explicit threshold oracle with e=v(w), a_i=v(t_i) in finite integer valuation models; cap guaranteed. Dense enumerates n*x predicates, binary adaptive threshold search needs <=n*ceil(log2(x+1)) predicates, and summing thresholds O(n); storing only n thresholds vs n*x cells for an explicitly materialized incidence array (streamed dense baseline also can use O(1) extra count). These are query/slot counts, not runtime or bit-complexity or a speed claim versus native Lean; with m_i already provided, aggregate sum O(n). No claim for arbitrary proof search. Residue tests use triangular invertible integer-lift models with valuation guard, identity-frame filtration dimension oracle only, not a simulation of full GL representations. The 4 negative controls are explicit boundary countermodels, not discovery of new errors in native proof. Finite tests don't prove universal statement; above derivation does under stated suppliers.
Executed result: {"cases":800,"columns":48475,"denseQueries":25213296,"binaryQueries":234990,"denseIncidences":9439551,"thresholdChecks":48475,"unitCases":200,"rankChecks":13104,"residueChecks":21032,"strictGainCases":1557,"negativeControls":4,"maxDenseCells":389120,"maxThresholdSlots":95}
Actual RUN132 jobs pick/run/record all completed/success rechecked directly (46292558378); no new Lean/scanner/pruner execution or candidate replay. Frozen RUN109/RUN119 receipts preserved. No native patch, no source retirement, zero verified net compression. A1–C3 OPEN, D/E conditional; ten-page independent proof OPEN. Source accounting inherited 76149 vs 81138.
RESUME HERE: send this scoped determinant audit to manager/editor and check kernel lane's exact two-caller projection before accepting any literal excessCond patch; retain original until terminal replay. Do not repeat determinant finite regression. HANDOFF manager, URT compression, formal audit, editor.
*/
function run(){
  let seed=1492026; const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
  const out={cases:0,columns:0,denseQueries:0,binaryQueries:0,denseIncidences:0,thresholdChecks:0,unitCases:0,rankChecks:0,residueChecks:0,strictGainCases:0,negativeControls:0,maxDenseCells:0,maxThresholdSlots:0};
  const ok=(b,m)=>{if(!b)throw Error(m)};
  for(const x of [0,1,2,3,7,16,63,256,1024,4096])for(const e of [0,1,2,5])for(let trial=0;trial<20;trial++){
    const n=trial===0?0:1+rnd(96),a=Array.from({length:n},()=>rnd(e*x+1)),ms=[];
    out.cases++;out.columns+=n;if(e===0)out.unitCases++;
    out.maxDenseCells=Math.max(out.maxDenseCells,n*x);out.maxThresholdSlots=Math.max(out.maxThresholdSlots,n);
    let dense=0;
    for(const v of a){let m=0;for(let q=0;q<x;q++){out.denseQueries++;if(v>e*q){m++;dense++;}}
      let l=0,h=x;while(l<h){let j=l+Math.floor((h-l)/2);out.binaryQueries++;if(v<=e*j)h=j;else l=j+1;}
      ok(l===m && v<=e*l && (l===0||v>e*(l-1)),"threshold");out.thresholdChecks++;ms.push(l);
    }
    ok(ms.reduce((s,m)=>s+m,0)===dense,"incidence sum");out.denseIncidences+=dense;
  }
  const rank=(A,p)=>{if(!A.length||!A[0].length)return 0;A=A.map(r=>r.map(v=>(v%p+p)%p));let k=0;for(let j=0;j<A[0].length && k<A.length;j++){let i=k;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[k],A[i]]=[A[i],A[k]];let z=1;while(z*A[k][j]%p!==1)z++;for(let u=j;u<A[k].length;u++)A[k][u]=A[k][u]*z%p;for(let h=0;h<A.length;h++)if(h!==k){let b=A[h][j];for(let u=j;u<A[h].length;u++)A[h][u]=(A[h][u]-b*A[k][u]%p+p)%p;}k++;}return k;};
  for(const p of [2,3,5,7])for(const e of [1,2,5])for(let x=0;x<=12;x++)for(let trial=0;trial<12;trial++){
    const n=1+rnd(9),a=Array.from({length:n},()=>rnd(e*x+1)).sort((u,v)=>u-v),m=a.map(v=>Math.ceil(v/e)),d=m.map(v=>v+rnd(x-v+1));
    const A=Array.from({length:n},(_,j)=>Array.from({length:n},(_,i)=>{if(j>i)return 0;if(j===i)return 1;let v=Math.max(0,a[i]-e*d[j]);let u=rnd(p);if(v>0||!u)return 0;return u;}));
    ok(rank(A,p)===n,"integral left inverse model");out.rankChecks++;
    let s=0,b0=0,b1=0;for(let q=0;q<x;q++){
      const I=m.map((v,i)=>v>q?i:-1).filter(i=>i>=0),C=A.map(r=>I.map(i=>r[i]));
      for(let j=0;j<n;j++)if(d[j]<=q)for(const i of I){ok(A[j][i]===0,"strict depth shift");out.residueChecks++;}
      ok(rank(C,p)===I.length,"restricted columns independent");out.rankChecks++;
      const f0=d.filter(v=>v>=q).length,f1=d.filter(v=>v>=q+1).length;
      ok(I.length<=f1&&f1<=f0,"filtration dimension");s+=I.length;b0+=f0;b1+=f1;
    }
    ok(s===m.reduce((z,v)=>z+v,0)&&s<=b1&&b1<=b0&&b0-b1===n-d.filter(v=>v>=x).length,"shifted aggregate");
    if(b1<b0)out.strictGainCases++;
  }
  // No cap: t's exponent 7 exceeds e*x=6; m=x gives no divisor.
  ok(7>2*3,"cap control");out.negativeControls++;
  // Equality at q: t=w^q, coefficient 1 at depth q, no vanishing.
  ok(4===2*2,"strict failure control");out.negativeControls++;
  // Same threshold but zero columns after reduction if inverse not integral.
  ok(rank([[0,0],[0,0]],3)===0,"left inverse control");out.negativeControls++;
  // Identity frame alone allows e_2, a swapping translate moves it to depth 0.
  ok(rank([[0],[1]],3)===1&&[[0,1],[1,0]][0][1]===1,"all-frame control");out.negativeControls++;
  return out;
}
console.log(JSON.stringify(run()));
