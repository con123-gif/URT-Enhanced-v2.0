# X59 — two-window coherent receiver for correlation-dependent chiral modes (2026-12-04)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite spectral identity and local numerical checks; no arithmetic discovery, P1/G1 OPEN. Research Synthesis lane only. Manager handoff M56, BOARD blob 7472afc10b3bd8886d84a46097fa60a5496598a6; root AGENTS 8db0201d; prior X58 commit 544938ea9785a388e4a2d7e800f9806ba6cf9a79 (phase-slip family retired). Read main EXPOSITION 920416bc and full latest M56 board section; searched board and exposition for extrapolation / two linewidths / chiral receivers, no identical entry located. Full auxiliary archive and historical literature not exhaustively searched. M56 is known chiral hopping physics, and the following is standard extrapolation applied to its observable, not a new fundamental law. No board, old records, schedules, protected workflows or Cathedral gates changed.

Physical hypothesis: the apparent invisibility of a conserved chiral resonance in a finite-duration experiment is partly a receiver bandwidth effect. Test whether coherent measurements at two linewidths distinguish protected-mode weight from background with a parametrically shorter worst-case observation bound, holding the physical chain unchanged. This is a measurement synthesis for M56, not an independent audit of its bridge distribution or an arithmetic generator.

Native model: identical local resonators, H real symmetric nearest-neighbor chain, 2N+1 sites, t_(2j-1)=exp(a s_j/2), t_(2j)=exp(-a s_j/2), common positive carrier omega_c above 2g max(t), calibrated g>0 angular frequency. tau=g t_lab. Free evolution exp(-iH tau) conserves norm and positive quadratic carrier energy. At zero frequency in rotating frame the unique mode has endpoint spectral weight W=1/sum_j exp(2a S_j), S_j=sum signs. Balanced bridge and reciprocal paired signs have exactly the same bond inventory and endpoint product; power-law control profiles have zero net log ratio but not same bond inventory. No prime or zeta inputs. Gap G denotes the least nonzero absolute eigenvalue, assumed measured independently for a laboratory implementation.

Let A(tau)=<e0,exp(-iH tau)e0>, and D_d=d integral_0^infinity exp(-d tau) Re A(tau) d tau. Then D_d=W+sum_nonzero w_j d²/(d²+lambda_j²). All w_j >=0 and sum including W equals 1. Define E_d=(4D_d-D_(2d))/3. Each nonzero mode has exact residual kernel 4x²/((1+x)(1+4x)), x=d²/lambda², monotonically increasing for x>=0. Thus 0<=E_d-W<=(1-W)*4r^4/((1+r²)(1+4r²)), r=d/G. In contrast D_d-W<=(1-W)*r²/(1+r²). These estimates are exact for this unitary model, do not use any fitted frequency, and use signed coherent amplitude, not intensity. Both windows can be computed from the same recorded time trace. Truncation at T adds at most exp(-dT) to the one-window estimator and (4 exp(-dT)+exp(-2dT))/3 <= (5/3)exp(-dT) to the two-window estimator. A uniform bounded coherent amplitude measurement error eta adds at most eta or 5eta/3 respectively; systematic phase or carrier errors must be included independently. If estimated value X has absolute error bound e (leakage + tail + detector), then W lies in [max(0,X-e), X+e]; a sufficient observable relative certificate is e<=r_target*(X-e), X>e. This avoids assuming unknown W in laboratory use. Can also use a positive lower target W_min specified in advance.

For an idealized known reference W and small target relative error, allocating half the budget to leakage and half to finite duration gives conservative observation scales T1~log(1/W)/(G sqrt(W)) and T2~log(1/W)/(G W^(1/4)) at fixed relative tolerance, up to constants. This compares sufficient worst-case bounds, not actual minimal times or fundamental lower limits. It does not remove shrinking gaps, finite coherence or absolute noise floor. If W is exponentially small in sqrt(N), two-window filtering still has a stretched-exponential time bound from the weight factor alone; it merely changes exponent coefficient. Physical time = T/g.

Executed deterministic JavaScript finite resolvent experiment in local tool runtime: 160 autonomous chain generators, N=16,32,64,128, a=.2,.4, eight randomized balanced bridges and eight paired realizations per N,a, and four power controls per N,a. The exact resolvent identity D_d=d Re[(d I+i H)^(-1)]_00 was evaluated by Schur-complement continued fractions, not time stepping; it equals the infinite-time Laplace receiver by the spectral theorem. Gap estimated from positive squared spectrum B^T B using Sturm bisection with a small downward margin (not a rigorous roundoff enclosure). Independent exact uniform-chain gap checked. First development run caught a zero-pivot counting defect at the uniform control; corrected by clamping before counting and reran all checks. Used W from exact normalization only for retrospective observation-budget comparison, not as an input to D_d or E_d. No laboratory data, detector noise simulation, finite-time trace integration or independent replay; all finite-time budgets calculated from proven truncation bounds. Parameters, seed and 1% target chosen by investigator; no arithmetic fit.

Exact code (save as x59.js, node x59.js):
~~~javascript
function run(){
 let seed=591204;function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 function perm(a){for(let i=a.length-1;i>0;i--){let j=Math.floor(rand()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
 function gap(t){let n=t.length/2,d=[],e=[];for(let j=0;j<n;j++){d.push(t[2*j]**2+t[2*j+1]**2);if(j<n-1)e.push(t[2*j+1]*t[2*j+2])}
 function count(x){let p=d[0]-x,k=0;for(let j=0;j<n;j++){if(j>0)p=d[j]-x-e[j-1]**2/p;if(Math.abs(p)<1e-25)p=-1e-25;if(p<0)k++}return k}
 let lo=0,hi=Math.min(...d);for(let j=0;j<65;j++){let mid=(lo+hi)/2;if(count(mid)>0)hi=mid;else lo=mid}if(lo<1e-12)throw Error("gap below reliable bisection range");return Math.sqrt(lo)*.99999}
 function response(t,d){let R=1/d;for(let j=t.length-1;j>=0;j--)R=1/(d+t[j]**2*R);return d*R}
 function b1(x){return x*x/(1+x*x)}
 function b2(x){return 4*x**4/((1+x*x)*(1+4*x*x))}
 let rows=[],checks=0,maxViolation=0,maxZeroError=0;
 for(let n of [16,32,64,128])for(let a of [.2,.4])for(let kind of ["bridge","paired","power-.75","power0","power.5","power1"])for(let k=0;k<(kind==="bridge"||kind==="paired"?8:1);k++){
 let s;if(kind==="bridge")s=perm(Array.from({length:n},(_,j)=>j<n/2?1:-1));else if(kind==="paired"){s=[];for(let j=0;j<n/2;j++){let q=rand()<.5?-1:1;s.push(q,-q)}}else{let b=Number(kind.slice(5));let S=Array.from({length:n+1},(_,j)=>b*Math.log1p(Math.min(j,n-j)));s=S.slice(1).map((v,j)=>(v-S[j])/a)}
 let t=[],z=[1],S=0;for(let q of s){t.push(Math.exp(a*q/2),Math.exp(-a*q/2));S+=a*q;z.push(Math.exp(S))}
 let W=1/z.reduce((v,q)=>v+q*q,0),G=gap(t);
 if(kind==="power0"&&Math.abs(G/(2*Math.sin(Math.PI/(2*n+2)))-.99999)>1e-8)throw Error("uniform gap");
 maxZeroError=Math.max(maxZeroError,Math.abs(response(t,G*1e-5)-W));
 for(let x of [.003,.01,.03,.1,.3,1]){let u=response(t,x*G),v=response(t,2*x*G),y=(4*u-v)/3;maxViolation=Math.max(maxViolation,W-u,u-W-b1(x),W-y,y-W-b2(x));checks++}
 let budget=.005*W, ds=[];for(let b of [b1,b2]){let x=1;while(b(x)>budget)x/=1.03;ds.push(x*G)}
 let T1=Math.log(1/budget)/ds[0],T2=Math.log((5/3)/budget)/ds[1];
 let err1=response(t,ds[0])-W,err2=(4*response(t,ds[1])-response(t,2*ds[1]))/3-W;
 if(err1>budget+1e-10||err2>budget+1e-10||err1< -1e-10||err2< -1e-10)throw Error("receiver bound");
 rows.push({n,a,kind,W,G,T1,T2,ratio:T1/T2,err1:err1/W,err2:err2/W});
 }
 if(maxViolation>1e-10||maxZeroError>1e-8)throw Error("check failed "+maxViolation+" "+maxZeroError);
 function med(x){let a=x.slice().sort((a,b)=>a-b);return (a[Math.floor((a.length-1)/2)]+a[Math.floor(a.length/2)])/2}
 let summary=[];for(let n of [16,32,64,128])for(let kind of ["bridge","paired","power-.75","power0","power.5","power1"]){let v=rows.filter(r=>r.n===n&&r.kind===kind);summary.push({n,kind,medianW:med(v.map(r=>r.W)),medianRatio:med(v.map(r=>r.ratio)),maxRatio:Math.max(...v.map(r=>r.ratio)),medianT1:med(v.map(r=>r.T1)),medianT2:med(v.map(r=>r.T2))})}
 return {cases:rows.length,checks,maxViolation,maxZeroError,minimumGap:Math.min(...rows.map(r=>r.G)),minW:Math.min(...rows.map(r=>r.W)),maxRelativeBias1:Math.max(...rows.map(r=>r.err1)),maxRelativeBias2:Math.max(...rows.map(r=>r.err2)),minRatio:Math.min(...rows.map(r=>r.ratio)),maxRatio:Math.max(...rows.map(r=>r.ratio)),summary}
}
console.log(JSON.stringify(run(),null,2));
~~~

Executed receipt:
~~~json
{
  "cases": 160,
  "checks": 960,
  "maxViolation": 0,
  "maxZeroError": 5.103246297766262e-11,
  "minimumGap": 0.0013581676773698767,
  "minW": 0.000002180891898524478,
  "maxRelativeBias1": 0.0024409720340568433,
  "maxRelativeBias2": 0.0020541833569320033,
  "minRatio": 3.5120883489077874,
  "maxRatio": 68.64762582192765,
  "summary": [
    {
      "n": 16,
      "kind": "bridge",
      "medianW": 0.05226658005155886,
      "medianRatio": 5.308130381986146,
      "maxRatio": 6.87231384004806,
      "medianT1": 3087.224796991449,
      "medianT2": 583.4203983871657
    },
    {
      "n": 16,
      "kind": "paired",
      "medianW": 0.05129941305858234,
      "medianRatio": 5.308733501456384,
      "maxRatio": 5.555544620182675,
      "medianT1": 2870.7297248951486,
      "medianT2": 534.8860739968907
    },
    {
      "n": 16,
      "kind": "power-.75",
      "medianW": 0.25704361210440463,
      "medianRatio": 3.5120883489077874,
      "maxRatio": 3.5120883489077874,
      "medianT1": 2410.9681053554486,
      "medianT2": 686.4770660183499
    },
    {
      "n": 16,
      "kind": "power0",
      "medianW": 0.058823529411764705,
      "medianRatio": 5.072965933848896,
      "maxRatio": 5.072965933848896,
      "medianT1": 2603.939348103815,
      "medianT2": 513.2972273141577
    },
    {
      "n": 16,
      "kind": "power.5",
      "medianW": 0.012345679012345678,
      "medianRatio": 7.521429518182822,
      "maxRatio": 7.521429518182822,
      "medianT1": 4622.520767570247,
      "medianT2": 614.5800816713693
    },
    {
      "n": 16,
      "kind": "power1",
      "medianW": 0.002044989775051125,
      "medianRatio": 12.164977828652884,
      "maxRatio": 12.164977828652884,
      "medianT1": 10541.65162204581,
      "medianT2": 866.557405243801
    },
    {
      "n": 32,
      "kind": "bridge",
      "medianW": 0.021537900059021866,
      "medianRatio": 6.665610093031221,
      "maxRatio": 11.809063257996774,
      "medianT1": 10107.190140104223,
      "medianT2": 1670.7684136247178
    },
    {
      "n": 32,
      "kind": "paired",
      "medianW": 0.027824021879779077,
      "medianRatio": 6.270353573594785,
      "maxRatio": 6.464483414437374,
      "medianT1": 8435.393149460204,
      "medianT2": 1345.012302034992
    },
    {
      "n": 32,
      "kind": "power-.75",
      "medianW": 0.23505085400684092,
      "medianRatio": 3.6208723358831203,
      "maxRatio": 3.6208723358831203,
      "medianT1": 6147.877123990295,
      "medianT2": 1697.899443475089
    },
    {
      "n": 32,
      "kind": "power0",
      "medianW": 0.030303030303030304,
      "medianRatio": 6.084510086245269,
      "maxRatio": 6.084510086245269,
      "medianT1": 7559.726832241995,
      "medianT2": 1242.454482790919
    },
    {
      "n": 32,
      "kind": "power.5",
      "medianW": 0.0034602076124567475,
      "medianRatio": 10.472236592731559,
      "maxRatio": 10.472236592731559,
      "medianT1": 18926.781215910014,
      "medianT2": 1807.329413188247
    },
    {
      "n": 32,
      "kind": "power1",
      "medianW": 0.00030478512648582747,
      "medianRatio": 19.640020229420877,
      "maxRatio": 19.640020229420877,
      "medianT1": 59550.9938145661,
      "medianT2": 3032.1248715089573
    },
    {
      "n": 64,
      "kind": "bridge",
      "medianW": 0.0033469898441280625,
      "medianRatio": 10.631010733656016,
      "maxRatio": 15.460531419147445,
      "medianT1": 74273.30189467297,
      "medianT2": 8029.951123432187
    },
    {
      "n": 64,
      "kind": "paired",
      "medianW": 0.013894168648645743,
      "medianRatio": 7.4073199617374215,
      "maxRatio": 7.748842040641985,
      "medianT1": 25044.85230038823,
      "medianT2": 3381.7472603595807
    },
    {
      "n": 64,
      "kind": "power-.75",
      "medianW": 0.2208285430499159,
      "medianRatio": 3.7319065719980067,
      "maxRatio": 3.7319065719980067,
      "medianT1": 15336.285303685858,
      "medianT2": 4109.504085327367
    },
    {
      "n": 64,
      "kind": "power0",
      "medianW": 0.015384615384615385,
      "medianRatio": 7.2938757689852975,
      "maxRatio": 7.2938757689852975,
      "medianT1": 22860.05508806752,
      "medianT2": 3134.1437408725897
    },
    {
      "n": 64,
      "kind": "power.5",
      "medianW": 0.0009182736455463728,
      "medianRatio": 14.566004944298795,
      "maxRatio": 14.566004944298795,
      "medianT1": 78917.24604343105,
      "medianT2": 5417.906031558752
    },
    {
      "n": 64,
      "kind": "power1",
      "medianW": 0.00004172055571780216,
      "medianRatio": 32.61686269346598,
      "maxRatio": 32.61686269346598,
      "medianT1": 362313.42272557574,
      "medianT2": 11108.162858292213
    },
    {
      "n": 128,
      "kind": "bridge",
      "medianW": 0.0016346721955096174,
      "medianRatio": 12.729485065759054,
      "maxRatio": 68.64762582192765,
      "medianT1": 291949.1282491941,
      "medianT2": 25574.35005605404
    },
    {
      "n": 128,
      "kind": "paired",
      "medianW": 0.007165566828172382,
      "medianRatio": 8.742670871559863,
      "maxRatio": 9.009527697341131,
      "medianT1": 74111.55725431026,
      "medianT2": 8477.456638476877
    },
    {
      "n": 128,
      "kind": "power-.75",
      "medianW": 0.21147888704421391,
      "medianRatio": 3.733551698747076,
      "maxRatio": 3.733551698747076,
      "medianT1": 37159.314032963906,
      "medianT2": 9952.805540481471
    },
    {
      "n": 128,
      "kind": "power0",
      "medianW": 0.007751937984496124,
      "medianRatio": 8.484895256390578,
      "maxRatio": 8.484895256390578,
      "medianT1": 67339.72196194352,
      "medianT2": 7936.423482803184
    },
    {
      "n": 128,
      "kind": "power.5",
      "medianW": 0.00023668639053254438,
      "medianRatio": 20.24300035447549,
      "maxRatio": 20.24300035447549,
      "medianT1": 340621.4161425807,
      "medianT2": 16826.626990957557
    },
    {
      "n": 128,
      "kind": "power1",
      "medianW": 0.000005461347314382458,
      "medianRatio": 52.53762680632904,
      "maxRatio": 52.53762680632904,
      "medianT1": 2206699.0337050445,
      "medianT2": 42002.25948232612
    }
  ]
}
~~~

Manager handoff: identical carrier frequency and boundary log ratio do not guarantee equal visible signal; correlation order can suppress W even if protected. In a calibrated coherent readout record one trace, calculate both D windows and their signed combination, verify the relative certificate above with independently bounded gap and noise. The two-window receiver suppresses background leakage from quadratic to quartic in linewidth/gap but increases worst-case bounded detector error by 5/3; cannot generate missing arithmetic, erase shrinking gaps or infer RH. No substantial new physical discovery or decisive falsification; no notification. Resume on a distinct manager-assigned observable rather than repeat phase-slip or random-hopping sweeps.
