# X60 — local fourth inverse moment and finite coherent observation (2026-12-04)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite model; P1/G1 OPEN. Research Synthesis/Exposition lane, manager M57 BOARD blob 10d97b0bc8d3cd06e3f4f5b107fcdc3f530f1f14. Read root AGENTS, continuity and protocol, board M57, main EXPOSITION 920416bc and CERTIFICATION C63, X59 complete commit dd6ba05f11f77b00a16ccd31433157e912fab067. C63 independently established the local second inverse moment; X59 established the two-window quartic leakage and conservative finite-duration bound. This combines their observables without repeating the manager's force simulations or claiming independent fundamental arithmetic. No identical local fourth-moment recurrence found in the main board/exposition term scan; auxiliary and historical literature not exhaustively searched. Separate RH project, not Cathedral gates.

Physical hypothesis: a protected chiral mode's observable duration is governed by the spectral participation near the particular detector rather than necessarily by a global minimum gap. This is a quantitative audit of X59 using finite observation windows and C63 local calibration; no prime or zeta inputs, no golden constants. It does not generate a physical log-frequency hierarchy. A moving C-real wave can have nonzero probability current J=2t Im(conj(psi_a) psi_b) (orientation convention) while the bond force is -2t' Re(conj(psi_a) psi_b)=0. These are distinct quadratures; normalized transport or visible resonance is not evidence of self-generated mechanical geometry. M57 already proves the force exclusion, no re-run.

Use the M56 real symmetric bipartite path H with positive links tL_j,tR_j, j=1..N and even-site zero vector v_0=1, v_j=-tL_j v_(j-1)/tR_j. W=1/(v^T v). Time tau=g t_lab, common carrier > g times max row sum; positive physical energy and norm conserved by autonomous Hermitian evolution. Let Cmat be the even-to-odd rectangular block mapping odd coordinates to even coordinates. C63 gives x_j = W sum_(l>=j) v_l^2/(v_(j-1)tL_j), unique solution Cmat x=e0-Wv. Define r_0=0, r_j=r_(j-1)+x_j/(tR_j v_j), and y_j=v_j(r_j-W sum_l v_l^2 r_l). Then Cmat^T y=x by the zero-vector recurrence, and v^T y=0. Thus x=H^+e0 and y=(H^+)^2 e0 in their respective sublattices, B=||x||² and C4=||y||²=sum_nonzero w_k/lambda_k^4. This is O(N) arithmetic on calibrated bonds, without a global eigensolver or measured spectral gap; finite floating-point conditioning can be poor for exponentially small couplings or large envelopes. The local recurrence is exact, the numerical implementation is not interval-certified.

X59 signed two-window E_d=(4D_d-D_2d)/3, D_d=d int_0^infty exp(-d tau) Re A(tau) d tau. Exact nonzero leakage kernel 4d^4/[(lambda²+d²)(lambda²+4d²)] gives 0<=E_d-W<=4d^4 C4 <=4(d/G)^4(1-W). Finite T truncation <=(5/3)exp(-dT); a uniform amplitude error eta adds <=5eta/3. Local sufficient d=(b/(4 C4))^(1/4) for absolute leakage b; T=log((5/3)/b)/d for equal tail budget. The one-window local comparison uses d=sqrt(b/B), T=log(1/b)/d. For retrospective 1% relative total ideal budget use b=.005 W; actual instrument must use independently specified W_min or observed interval criterion X59, not unknown W. Global quartic comparison uses d=G(b/(4(1-W)))^(1/4). This is a comparison of sufficient bounds, not measured speedup or fundamental minimum. Does not remove finite coherence, calibration errors or weak visibility.

Executed deterministic JS eigensolver and exact finite-time spectral propagation in tool runtime, 18 matched illustrative chains with N=8,16,24, uniform, reciprocal paired, balanced bridge, smooth generic power envelopes and seeded random zero-net-log-ratio controls. No fitted constants, no time step integration: finite-time receiver is analytically integrated over the actual computed spectral trace, including tail, and wave conservation checked at five times per chain. All programmed assertions passed. The recurrence was compared against an independently implemented full real symmetric Jacobi eigensystem; this is a distinct implementation, not independent agent review. Zero eigenvalue set to exact zero after checking residual. No detector noise or laboratory data, no rigorous rounding enclosure or CI replay. Small finite sizes and selected control laws cannot support ensemble asymptotics. The relative target and physical scales are demonstration choices. No new fundamental law or decisive falsification; no notification.

Exact executable code (save as x60.js, node x60.js):
~~~javascript
function experiment(){
 let seed=601204; const rand=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
 const sum=a=>a.reduce((x,y)=>x+y,0),dot=(a,b)=>sum(a.map((v,i)=>v*b[i])),norm=a=>Math.sqrt(dot(a,a));
 function eig(t){
  let n=t.length+1,A=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>Math.abs(i-j)===1?t[Math.min(i,j)]:0)),V=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
  for(let sw=0;sw<100;sw++){
   let mx=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){
    let h=A[p][q];mx=Math.max(mx,Math.abs(h));if(Math.abs(h)<2e-15)continue;
    let theta=.5*Math.atan2(2*h,A[q][q]-A[p][p]),c=Math.cos(theta),s=Math.sin(theta),ap=A[p][p],aq=A[q][q];
    for(let k=0;k<n;k++)if(k!==p&&k!==q){let x=A[k][p],y=A[k][q];A[k][p]=A[p][k]=c*x-s*y;A[k][q]=A[q][k]=s*x+c*y}
    A[p][p]=c*c*ap+s*s*aq-2*c*s*h;A[q][q]=s*s*ap+c*c*aq+2*c*s*h;A[p][q]=A[q][p]=0;
    for(let k=0;k<n;k++){let x=V[k][p],y=V[k][q];V[k][p]=c*x-s*y;V[k][q]=s*x+c*y}
   }if(mx<1e-13)break;if(sw===99)throw Error("Jacobi convergence")
  }
  let l=A.map((r,i)=>r[i]),w=V[0].map(x=>x*x),z=l.reduce((a,b,i)=>Math.abs(b)<Math.abs(l[a])?i:a,0);
  let residual=0;
  for(let j=0;j<n;j++)for(let i=0;i<n;i++)residual=Math.max(residual,Math.abs((i?t[i-1]*V[i-1][j]:0)+(i<n-1?t[i]*V[i+1][j]:0)-l[j]*V[i][j]));
  if(residual>1e-11||Math.abs(sum(w)-1)>1e-12||Math.abs(l[z])>1e-11)throw Error("eigensystem");
  l[z]=0;return {l,w,z,V,residual}
 }
 function local(t){
  let N=t.length/2,v=[1];for(let j=0;j<N;j++)v.push(-v[j]*t[2*j]/t[2*j+1]);let W=1/dot(v,v);
  let tail=0,x=Array(N);for(let j=N;j>=1;j--){tail+=v[j]**2;x[j-1]=W*tail/(v[j-1]*t[2*j-2])}
  let r=[0];for(let j=1;j<=N;j++)r.push(r[j-1]+x[j-1]/(t[2*j-1]*v[j]));let mean=W*sum(r.map((a,j)=>a*v[j]**2)),y=r.map((a,j)=>v[j]*(a-mean));
  let e1=0,e2=0;for(let j=0;j<=N;j++)e1=Math.max(e1,Math.abs((j?x[j-1]*t[2*j-1]:0)+(j<N?x[j]*t[2*j]:0)-((j===0?1:0)-W*v[j])));
  for(let j=0;j<N;j++)e2=Math.max(e2,Math.abs(t[2*j]*y[j]+t[2*j+1]*y[j+1]-x[j]));
  if(Math.max(e1,e2,Math.abs(dot(v,y)))>1e-8)throw Error("local recurrence");
  return {W,B:dot(x,x),C:dot(y,y)}
 }
 const rows=[];let checks=0,conservation=0,maxMoment=0,maxTail=0,maxBias=0,maxEig=0;
 for(let N of [8,16,24])for(let kind of ["uniform","paired","bridge","power-.75","power.75","random"]){
  let a=.4,S=[0],steps=[];
  if(kind==="paired"){for(let j=0;j<N/2;j++){let b=rand()<.5?-1:1;steps.push(b,-b)}}
  else if(kind==="bridge"){steps=Array.from({length:N},(_,j)=>j<N/2?1:-1);for(let j=N-1;j>0;j--){let k=Math.floor(rand()*(j+1));[steps[j],steps[k]]=[steps[k],steps[j]]}}
  else if(kind==="random"){steps=Array.from({length:N},()=>2*rand()-1);let avg=sum(steps)/N;steps=steps.map(s=>s-avg)}
  else {let b=kind==="uniform"?0:Number(kind.slice(5));S=Array.from({length:N+1},(_,j)=>b*Math.log1p(Math.min(j,N-j)));steps=S.slice(1).map((v,j)=>(v-S[j])/a)}
  let t=steps.flatMap(s=>[Math.exp(a*s/2),Math.exp(-a*s/2)]),{W,B,C}=local(t),{l,w,z,V,residual}=eig(t);maxEig=Math.max(maxEig,residual);
  let G=Math.min(...l.filter((_,i)=>i!==z).map(Math.abs)),Bs=sum(w.map((p,i)=>i===z?0:p/l[i]**2)),Cs=sum(w.map((p,i)=>i===z?0:p/l[i]**4));
  let err=Math.max(Math.abs(w[z]-W),Math.abs(Bs/B-1),Math.abs(Cs/C-1));maxMoment=Math.max(maxMoment,err);if(err>1e-8)throw Error("moments "+err);
  const D=(d,T=Infinity)=>sum(w.map((p,i)=>{let h=l[i],f=d*d/(d*d+h*h);return p*(T===Infinity?f:f+d*Math.exp(-d*T)*(-d*Math.cos(h*T)+h*Math.sin(h*T))/(d*d+h*h))}));
  const E=(d,T=Infinity)=>(4*D(d,T)-D(2*d,T))/3;
  let budget=.005*W,dGlobal=G*(budget/(4*(1-W)))**.25,dLocal=(budget/(4*C))**.25,dOne=Math.sqrt(budget/B);
  let TGlobal=Math.log((5/3)/budget)/dGlobal,TLocal=Math.log((5/3)/budget)/dLocal,TOne=Math.log(1/budget)/dOne;
  for(let [d,T] of [[dGlobal,TGlobal],[dLocal,TLocal]]){
   let inf=E(d),fin=E(d,T),leak=4*d**4*C,tail=(5/3)*Math.exp(-d*T);
   maxTail=Math.max(maxTail,Math.abs(fin-inf)-tail);maxBias=Math.max(maxBias,inf-W-leak,W-inf);
   if(Math.abs(fin-W)>.01*W+1e-12||Math.abs(fin-inf)>tail+1e-12||inf<W-1e-12||inf-W>leak+1e-12)throw Error("window");checks++;
  }
  if(Math.abs(D(dOne,TOne)-W)>.01*W+1e-12)throw Error("one window");checks++;
  for(let tau of [0,.5,2,10,TLocal]){
   let re=V.map(v=>sum(v.map((x,j)=>x*V[0][j]*Math.cos(l[j]*tau)))),im=V.map(v=>-sum(v.map((x,j)=>x*V[0][j]*Math.sin(l[j]*tau))));
   let energy=2*sum(t.map((b,j)=>b*(re[j]*re[j+1]+im[j]*im[j+1])));conservation=Math.max(conservation,Math.abs(dot(re,re)+dot(im,im)-1),Math.abs(energy));if(conservation>1e-10)throw Error("conservation");
  }
  rows.push({N,kind,W,B,C,G,localOverGlobal:dLocal/dGlobal,localTwoOverOne:TOne/TLocal,relativeFiniteError:Math.abs(E(dLocal,TLocal)-W)/W});
 }
 return {cases:rows.length,checks,maxEig,maxMoment,maxTail,maxBias,conservation,localGain:[Math.min(...rows.map(x=>x.localOverGlobal)),Math.max(...rows.map(x=>x.localOverGlobal))],twoOverOne:[Math.min(...rows.map(x=>x.localTwoOverOne)),Math.max(...rows.map(x=>x.localTwoOverOne))],maxRelativeError:Math.max(...rows.map(x=>x.relativeFiniteError)),rows}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Executed receipt:
~~~json
{
  "cases": 18,
  "checks": 54,
  "maxEig": 4.3298697960381105e-15,
  "maxMoment": 1.7319479184152442e-14,
  "maxTail": 0,
  "maxBias": 0,
  "conservation": 3.3175385090877444e-15,
  "localGain": [
    1.199060009809357,
    2.744892178927769
  ],
  "twoOverOne": [
    2.5500518380029518,
    8.151338059574792
  ],
  "maxRelativeError": 0.00478982935700433,
  "rows": [
    {
      "N": 8,
      "kind": "uniform",
      "W": 0.1111111111111111,
      "B": 2.518518518518518,
      "C": 15.950617283950617,
      "G": 0.34729635533386044,
      "localOverGlobal": 1.3989985682081287,
      "localTwoOverOne": 3.424118951383922,
      "relativeFiniteError": 0.004157558381219242
    },
    {
      "N": 8,
      "kind": "paired",
      "W": 0.11663810054581968,
      "B": 3.0300406767670967,
      "C": 16.443274960678785,
      "G": 0.34459929034775255,
      "localOverGlobal": 1.3970862146853855,
      "localTwoOverOne": 3.680835967310339,
      "relativeFiniteError": 0.003864227490379846
    },
    {
      "N": 8,
      "kind": "bridge",
      "W": 0.0966207866818174,
      "B": 2.4599110523532532,
      "C": 29.502851195359526,
      "G": 0.26000206132102066,
      "localOverGlobal": 1.6088840083700504,
      "localTwoOverOne": 3.008454794873305,
      "relativeFiniteError": 0.0040260188900859304
    },
    {
      "N": 8,
      "kind": "power-.75",
      "W": 0.2914220208159766,
      "B": 10.976645126840664,
      "C": 328.69935669685805,
      "G": 0.1797033943389945,
      "localOverGlobal": 1.199060009809357,
      "localTwoOverOne": 2.6118177760462227,
      "relativeFiniteError": 0.003339907387602598
    },
    {
      "N": 8,
      "kind": "power.75",
      "W": 0.022109464453475933,
      "B": 0.9509741402959175,
      "C": 1.6784925548015237,
      "G": 0.549659056805121,
      "localOverGlobal": 1.5894589554370948,
      "localTwoOverOne": 5.594466109247348,
      "relativeFiniteError": 0.004726062291153261
    },
    {
      "N": 8,
      "kind": "random",
      "W": 0.11653256629973088,
      "B": 3.58570686157477,
      "C": 31.7617844359423,
      "G": 0.31293679928864077,
      "localOverGlobal": 1.3050128154167622,
      "localTwoOverOne": 3.3972863353457265,
      "relativeFiniteError": 0.004057591875571489
    },
    {
      "N": 16,
      "kind": "uniform",
      "W": 0.058823529411764705,
      "B": 5.176470588235294,
      "C": 108.70588235294117,
      "G": 0.18453671892660406,
      "localOverGlobal": 1.6529956450142431,
      "localTwoOverOne": 3.5797152607684106,
      "relativeFiniteError": 0.004144717331909402
    },
    {
      "N": 16,
      "kind": "paired",
      "W": 0.04300723164599699,
      "B": 4.615698613759661,
      "C": 155.29800833704977,
      "G": 0.1519040300877389,
      "localOverGlobal": 1.8444479177544388,
      "localTwoOverOne": 3.35102399018204,
      "relativeFiniteError": 0.0042272187475291085
    },
    {
      "N": 16,
      "kind": "bridge",
      "W": 0.1052413349228626,
      "B": 11.058095081821438,
      "C": 598.3862477602001,
      "G": 0.09781413242024482,
      "localOverGlobal": 2.010386086922927,
      "localTwoOverOne": 2.9400683665194713,
      "relativeFiniteError": 0.0037095891057408368
    },
    {
      "N": 16,
      "kind": "power-.75",
      "W": 0.2570436121044045,
      "B": 48.6675698019262,
      "C": 7848.8705037846885,
      "G": 0.07792674426728986,
      "localOverGlobal": 1.2657633228140601,
      "localTwoOverOne": 2.5706867380621246,
      "relativeFiniteError": 0.003444124148248153
    },
    {
      "N": 16,
      "kind": "power.75",
      "W": 0.005125601109034649,
      "B": 1.216585010726226,
      "C": 4.661649666604748,
      "G": 0.3078091424765756,
      "localOverGlobal": 2.2081350975985568,
      "localTwoOverOne": 7.116213104114777,
      "relativeFiniteError": 0.004746244714382688
    },
    {
      "N": 16,
      "kind": "random",
      "W": 0.0868796437501408,
      "B": 18.060431881371937,
      "C": 790.4210632163347,
      "G": 0.14403831391112107,
      "localOverGlobal": 1.2799392319119332,
      "localTwoOverOne": 3.6826577932956055,
      "relativeFiniteError": 0.004057324387900462
    },
    {
      "N": 24,
      "kind": "uniform",
      "W": 0.04,
      "B": 7.840000000000002,
      "C": 346.5279999999997,
      "G": 0.12558103905862608,
      "localOverGlobal": 1.8268763480117054,
      "localTwoOverOne": 3.6404493607553654,
      "relativeFiniteError": 0.004354463079510838
    },
    {
      "N": 24,
      "kind": "paired",
      "W": 0.02765940534723647,
      "B": 5.668341406186749,
      "C": 328.3436348209122,
      "G": 0.10825992158184644,
      "localOverGlobal": 2.154788980154231,
      "localTwoOverOne": 3.448681330126047,
      "relativeFiniteError": 0.004298760017840391
    },
    {
      "N": 24,
      "kind": "bridge",
      "W": 0.02258247056576895,
      "B": 3.237612404104838,
      "C": 112.4188257210839,
      "G": 0.13295594398599994,
      "localOverGlobal": 2.2966907004958284,
      "localTwoOverOne": 3.5888458593744064,
      "relativeFiniteError": 0.004391795545794013
    },
    {
      "N": 24,
      "kind": "power-.75",
      "W": 0.24301688688007259,
      "B": 122.32213039002731,
      "C": 54293.03181225899,
      "G": 0.047121280664985984,
      "localOverGlobal": 1.2967863757440883,
      "localTwoOverOne": 2.5500518380029518,
      "relativeFiniteError": 0.0034835116405259386
    },
    {
      "N": 24,
      "kind": "power.75",
      "W": 0.0020478334071167615,
      "B": 1.3491526920891692,
      "C": 8.458882946310714,
      "G": 0.2135127861649228,
      "localOverGlobal": 2.744892178927769,
      "localTwoOverOne": 8.151338059574792,
      "relativeFiniteError": 0.00478982935700433
    },
    {
      "N": 24,
      "kind": "random",
      "W": 0.014514223646581358,
      "B": 3.7553994938059065,
      "C": 111.614667728355,
      "G": 0.1573500547737389,
      "localOverGlobal": 1.948118515354339,
      "localTwoOverOne": 4.335283127217569,
      "relativeFiniteError": 0.004585362797403799
    }
  ]
}
~~~

Manager handoff: X59 finite-window calculation independently cross-checked in a separate numerical implementation and sharpened by detector-local fourth inverse moment, extending C63. Actual observable is coherent signed endpoint overlap, not intensity or mechanical force. Distinguish conservation, transport, spatial mode weight and temporal spectrum. No new arithmetic evidence; no repeat of fixed disorder sweeps, phase-slip or M57 mechanics. No board, old records, schedules, gates or protected workflows changed. Resume only on next distinct manager-assigned physical observable.