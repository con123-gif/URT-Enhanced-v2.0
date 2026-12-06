# AS114 — Product-energy state count versus physical local spectroscopy (2026-12-06)

Manager handoff, arithmetic spectrum lane. Scoped model derivation and executed numerical evidence; no RH proof, fundamental physical discovery or gate closure. Prior AS113 ee681d084daa78a7546b981f2d96b2ea4868bf63 abandoned tuned Efimov ladders. Preflight AGENTS, state/log topic scans, protocol/continuity opening and board topic search; CI summary d4a0a63 PASS predates this work. Board already credits SC8 shrinking binary trees (k log k but degeneracy and infinite material) and PG mixed-derivative product spectrum (ordered factor-pair degeneracy); do not duplicate. Here independently test a different physically measured observable: local absorption from a reciprocal stable two-mode quantum oscillator. No full archive audit. No shared board edit; handoff by this note.

Hypothesis: a Hamiltonian with product-like energy spectrum might naturally produce an arithmetic temporal signal. Use positive cross-Kerr H/(hbar Omega)=n+m+g nm, g>0, dimensionless number operators n,m, physical frequency unit Omega; autonomous H conserves energy and both occupations. Cross-Kerr number-resolved spectroscopy is known physics (Holland et al PRL 115 180501, https://doi.org/10.1103/PhysRevLett.115.180501; their effective coupling sign and other terms differ). Positive sign and equal bare frequencies are model choices, not claimed laboratory calibration. Power and monotone random nonlinear couplings H=n+m+g f(n)f(m) are synthetic controls with f(0)=0. No prime/zeta input; compare arithmetic only after computing physical energies.

At g=1, E+1=(n+1)(m+1), so counting ordered states below integer K gives sum_{j<=K+1}d(j)=(K+1)log(K+1)+(2 EulerGamma-1)(K+1)+O(sqrt(K+1)) by elementary hyperbola counting. Generic g still has leading E log E /g (sum over n of floor((E-n)/(1+gn))+1; harmonic sum), but special integer degeneracies split when g changes; swap degeneracy persists. The Riemann-von Mangoldt leading count T log T/(2pi) is unconditional and neither identifies RH nor fixes this model's independent scale (https://mathworld.wolfram.com/Riemann-vonMangoldtFormula.html). This is not a new divisor count, already represented by PG. Key different observable: a weak local drive X=a+a^dagger connects (n,m) to (n+1,m) only. Its physical transition frequency is Omega(1+gm), independent of n; at zero temperature only Omega is visible. The thermal net absorption line strength divided by the probe calibration is sum_n (p_nm-p_(n+1,m))(n+1)=P(m), by telescoping, where P(m)=exp(-b m)/(Z(1-exp(-b(1+gm)))), b=hbar Omega/(kB T). Sum of strengths exactly 1. Number of distinct frequencies <=1+floor((W/Omega-1)/g) for W>=Omega, not W log W; thermal weights decay exponentially. Normalized analytic correlation envelope A(t)=sum_m P(m)exp(-i Omega(1+gm)t), absolute exact revivals at t=2pi/(g Omega). A two-mode simultaneous creation component of a bilinear drive connects (n,m) to (n+1,m+1), giving Omega[2+g(n+m+1)] (not the complete bilinear response, which also includes exchange). At g=1 all integer line frequencies, no prime selectivity in either observable. More generally a finite set of fixed occupation increments has frequency differences affine in n,m. At irrational g the two-mode sum component still has linear distinct count; for mixed-sign increments some frequencies have infinite formal support with exponentially small weights, so no claim of universal finite line count. Discriminator: vary independently calibrated g and bath temperature, measure spectral positions, strengths, recurrence, and compare against state counting. Distinguish state density, degeneracy, detectable transitions and arithmetic zero statistics. This is a model-specific obstruction to inferring an arithmetic temporal law from a product state count, not a new fundamental physical discovery or broad falsification.

Executed exact-energy enumeration, thermal spectral sums (including bins of width 0.05 Omega only for controls/participation measures), independent oscillator cutoff 256 vs 512 at b=.05, lower temperatures and four randomized monotone coupling sequences. Net positive-frequency weights use detailed balance differences; recurrence amplitude is Fourier transform of net absorption, not time-integrated field or energy-transfer simulation. Truncation checks against infinite local sum and telescoping; random controls use one seeded stream. No detector backreaction, line broadening model, laboratory calibration, autonomous geometry formation, actual energy exchange under H, or independent CI validation. The interaction is prescribed and number conserving, no real-space causal propagation. Next: investigate a microscopic exchange coupling which breaks individual number conservation and compare physical response vs state count without assuming product H; avoid generic repeated Kerr parameter sweeps.

## Replay (Node)
~~~javascript
function run(){
const gset=[1,Math.SQRT2,.7], maxE=2048;
let seed=114;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function seq(kind,N){let f=[0];for(let i=1;i<=N;i++)f.push(kind==="linear"?i:kind==="p08"?i**.8:kind==="p12"?i**1.2:f[i-1]+.75+.5*rng());return f}
let cases=gset.map(g=>({kind:"linear",g,f:seq("linear",maxE)}));
for(let kind of ["p08","p12","random","random","random","random"])cases.push({kind,g:1,f:seq(kind,maxE)});
function e(z,n,m){return n+m+z.g*z.f[n]*z.f[m]}
function count(z,K){let sum=0;for(let n=0;n<=K;n++){let lo=0,hi=K-n+1;while(hi-lo>1){let m=(hi+lo)>>1;if(e(z,n,m)<=K)lo=m;else hi=m}sum+=lo+1}return sum}
function spec(z,b,N){
let Z=0, p=new Float64Array((N+1)**2),bins=new Map(), marginal=new Float64Array(N+1), sum=0,tail=0,cr=0,ci=0,mean=0, pairSum=0, pairBins=new Map();
const idx=(n,m)=>n*(N+1)+m;
for(let n=0;n<=N;n++)for(let m=0;m<=N;m++){let v=Math.exp(-b*e(z,n,m));p[idx(n,m)]=v;Z+=v;marginal[m]+=v;if(n===N||m===N)tail+=v}
for(let n=0;n<N;n++)for(let m=0;m<=N;m++){
let w=(p[idx(n,m)]-p[idx(n+1,m)])*(n+1)/Z;
let freq=e(z,n+1,m)-e(z,n,m);sum+=w;mean+=w*freq;let t=2*Math.PI/z.g;
cr+=w*Math.cos(freq*t);ci+=w*Math.sin(freq*t);
let bin=Math.round(freq/.05);bins.set(bin,(bins.get(bin)||0)+w);
if(m<N){let w2=(p[idx(n,m)]-p[idx(n+1,m+1)])*(n+1)*(m+1)/Z;let f2=e(z,n+1,m+1)-e(z,n,m);pairSum+=w2;let k=Math.round(f2/.05);pairBins.set(k,(pairBins.get(k)||0)+w2)}
}
let vals=[...bins.values()], pv=[...pairBins.values()], ipr=sum**2/vals.reduce((a,v)=>a+v*v,0);
let exact=0;if(z.kind==="linear"){for(let m=0;m<=N;m++)exact=Math.max(exact,Math.abs((marginal[m]-(N+1)*p[idx(N,m)])/Z-Array.from({length:N},(_,n)=>(p[idx(n,m)]-p[idx(n+1,m)])*(n+1)/Z).reduce((a,v)=>a+v,0)))}
return {N,b,Z,tail:tail/Z,sum,ipr,mean:mean/sum,revival:Math.hypot(cr,ci)/sum,activeBins:vals.filter(v=>v/sum>1e-5).length,pairActiveBins:pv.filter(v=>v/pairSum>1e-5).length,exact}
}
const Ks=[32,64,128,256,512,1024,2048];
let rows=cases.map(z=>{let counts=Ks.map(K=>count(z,K));let a=spec(z,.05,256),b=spec(z,.05,512);let cold=spec(z,1,64),warm=spec(z,.2,128);return {kind:z.kind,g:z.g,counts,slopes:counts.slice(1).map((v,i)=>(v/Ks[i+1]-counts[i]/Ks[i])/Math.log(2)),cold,warm,a,b,ref:Math.abs(a.ipr/b.ipr-1)}});
function d(n){let c=0;for(let j=1;j<=n;j++)if(n%j===0)c++;return c}
let divisorErr=0;for(let K=1;K<=80;K++)divisorErr=Math.max(divisorErr,Math.abs(count(cases[0],K)-Array.from({length:K+1},(_,i)=>d(i+1)).reduce((a,v)=>a+v,0)));
let split=[];for(let k of [6,12,24,60,120]){let pairs=[];for(let a=1;a<=k;a++)if(k%a===0)pairs.push([a-1,k/a-1]);split.push({k,deg:pairs.length,span:pairs.map(([n,m])=>e({g:1.01,f:cases[0].f},n,m)),slopeSpan:Math.max(...pairs.map(([n,m])=>n*m))})}
let maxref=Math.max(...rows.map(r=>r.ref)),maxsum=Math.max(...rows.map(r=>Math.abs(r.b.sum-1))),maxExact=Math.max(...rows.map(r=>r.b.exact));
if(divisorErr||maxref>1e-3||maxsum>1e-8||maxExact>1e-12||rows.slice(0,3).some(r=>Math.abs(r.b.revival-1)>1e-10))throw Error(JSON.stringify({divisorErr,maxref,maxsum,maxExact}));
return {Ks,rows,split,divisorErr,maxref,maxsum,maxExact}
}
console.log(JSON.stringify(run(),null,2))
~~~

## Executed results (Code Mode JavaScript)
~~~json
{
  "Ks": [
    32,
    64,
    128,
    256,
    512,
    1024,
    2048
  ],
  "rows": [
    {
      "kind": "linear",
      "g": 1,
      "counts": [
        123,
        284,
        649,
        1468,
        3288,
        7268,
        15941
      ],
      "slopes": [
        0.856600180527822,
        0.9129554555625472,
        0.9580396755903273,
        0.9918528406111624,
        0.9749462581007449,
        0.9897395177973601
      ],
      "cold": {
        "N": 64,
        "b": 1,
        "Z": 2.229696524846445,
        "tail": 1.4385911918296498e-28,
        "sum": 0.9999999999999993,
        "ipr": 1.8366092209146876,
        "mean": 1.4466162437831513,
        "revival": 1,
        "activeBins": 11,
        "pairActiveBins": 14,
        "exact": 2.220446049250313e-16
      },
      "warm": {
        "N": 128,
        "b": 0.2,
        "Z": 13.657577736100004,
        "tail": 1.116137186525276e-12,
        "sum": 0.9999999999280107,
        "ipr": 4.5494953795442585,
        "mean": 3.4578283903971085,
        "revival": 1,
        "activeBins": 45,
        "pairActiveBins": 60,
        "exact": 1.6653345369377348e-16
      },
      "a": {
        "N": 256,
        "b": 0.05,
        "Z": 75.38508298570493,
        "tail": 7.324472462866958e-8,
        "sum": 0.9999905880528818,
        "ipr": 8.922794724516681,
        "mean": 9.03667445411086,
        "revival": 1,
        "activeBins": 144,
        "pairActiveBins": 208,
        "exact": 8.326672684688674e-17
      },
      "b": {
        "N": 512,
        "b": 0.05,
        "Z": 75.38519067868121,
        "tail": 2.0221120689487356e-13,
        "sum": 0.9999999999481304,
        "ipr": 8.922549629208195,
        "mean": 9.036784835140391,
        "revival": 1,
        "activeBins": 144,
        "pairActiveBins": 208,
        "exact": 1.1102230246251565e-16
      },
      "ref": 0.00002746920092033811
    },
    {
      "kind": "linear",
      "g": 1.4142135623730951,
      "counts": [
        105,
        243,
        537,
        1199,
        2643,
        5789,
        12576
      ],
      "slopes": [
        0.7438896304583718,
        0.5748238053541964,
        0.7044409379340641,
        0.6903521191753829,
        0.7086675835616686,
        0.7030320560581961
      ],
      "cold": {
        "N": 64,
        "b": 1,
        "Z": 2.2033860055483903,
        "tail": 1.4557693354773514e-28,
        "sum": 1.0000000000000009,
        "ipr": 1.8062024825057852,
        "mean": 1.6185530180757983,
        "revival": 0.9999999999999998,
        "activeBins": 11,
        "pairActiveBins": 14,
        "exact": 1.1102230246251565e-16
      },
      "warm": {
        "N": 128,
        "b": 0.2,
        "Z": 12.616303873747583,
        "tail": 1.2082564387772423e-12,
        "sum": 0.9999999999220668,
        "ipr": 4.165307748125756,
        "mean": 4.406367052211473,
        "revival": 1.0000000000000009,
        "activeBins": 45,
        "pairActiveBins": 61,
        "exact": 6.938893903907228e-17
      },
      "a": {
        "N": 256,
        "b": 0.05,
        "Z": 65.56436898034123,
        "tail": 8.42156388017658e-8,
        "sum": 0.9999891782904098,
        "ipr": 7.6231330581711925,
        "mean": 12.398741374749983,
        "revival": 0.9999999999999986,
        "activeBins": 147,
        "pairActiveBins": 211,
        "exact": 1.3877787807814457e-16
      },
      "b": {
        "N": 512,
        "b": 0.05,
        "Z": 65.56447667318021,
        "tail": 2.3249984080573586e-13,
        "sum": 0.9999999999403589,
        "ipr": 7.622899917596471,
        "mean": 12.398920445724979,
        "revival": 1.0000000000000013,
        "activeBins": 147,
        "pairActiveBins": 211,
        "exact": 2.220446049250313e-16
      },
      "ref": 0.000030584236608399706
    },
    {
      "kind": "linear",
      "g": 0.7,
      "counts": [
        144,
        339,
        795,
        1830,
        4156,
        9309,
        20633
      ],
      "slopes": [
        1.1496476107083928,
        1.318713435812568,
        1.3525266008334031,
        1.3976108208611833,
        1.404655230240524,
        1.4194484899371393
      ],
      "cold": {
        "N": 64,
        "b": 1,
        "Z": 2.2625429776435064,
        "tail": 1.4177064536639619e-28,
        "sum": 0.9999999999999977,
        "ipr": 1.8747703543883418,
        "mean": 1.3214866944759174,
        "revival": 1.000000000000001,
        "activeBins": 11,
        "pairActiveBins": 14,
        "exact": 1.1102230246251565e-16
      },
      "warm": {
        "N": 128,
        "b": 0.2,
        "Z": 14.93874893826215,
        "tail": 1.0204154750798076e-12,
        "sum": 0.9999999999341834,
        "ipr": 4.99847935979424,
        "mean": 2.7827583062382937,
        "revival": 0.9999999999999993,
        "activeBins": 45,
        "pairActiveBins": 59,
        "exact": 3.885780586188048e-16
      },
      "a": {
        "N": 256,
        "b": 0.05,
        "Z": 88.07607484452105,
        "tail": 6.269829654528087e-8,
        "sum": 0.9999919432688904,
        "ipr": 10.46522838162315,
        "mean": 6.7296055712697305,
        "revival": 1.000000000000004,
        "activeBins": 141,
        "pairActiveBins": 204,
        "exact": 2.7755575615628914e-16
      },
      "b": {
        "N": 512,
        "b": 0.05,
        "Z": 88.07618254496431,
        "tail": 1.7307437933604466e-13,
        "sum": 0.9999999999556026,
        "ipr": 10.464980629282776,
        "mean": 6.729670742866078,
        "revival": 1.0000000000000024,
        "activeBins": 141,
        "pairActiveBins": 204,
        "exact": 4.3021142204224816e-16
      },
      "ref": 0.000023674419394659196
    },
    {
      "kind": "p08",
      "g": 1,
      "counts": [
        163,
        451,
        1226,
        3334,
        8980,
        23986,
        63514
      ],
      "slopes": [
        2.8177637517362566,
        3.651821822250189,
        4.970535258062757,
        6.5146697940142255,
        8.489922183981342,
        10.948421057371226
      ],
      "cold": {
        "N": 64,
        "b": 1,
        "Z": 2.236437065280882,
        "tail": 1.4342553300042719e-28,
        "sum": 1.0000000000000013,
        "ipr": 1.901724618398236,
        "mean": 1.3852098241532813,
        "revival": 0.8288991328220495,
        "activeBins": 26,
        "pairActiveBins": 26,
        "exact": 0
      },
      "warm": {
        "N": 128,
        "b": 0.2,
        "Z": 15.193027415242634,
        "tail": 1.0033875965972706e-12,
        "sum": 0.9999999999352828,
        "ipr": 6.982682167021174,
        "mean": 2.471952454925114,
        "revival": 0.2973655175171895,
        "activeBins": 151,
        "pairActiveBins": 159,
        "exact": 0
      },
      "a": {
        "N": 256,
        "b": 0.05,
        "Z": 106.98349066373758,
        "tail": 5.236284670293457e-8,
        "sum": 0.9999932713742078,
        "ipr": 22.896346945948316,
        "mean": 4.355106453392928,
        "revival": 0.1207275631791374,
        "activeBins": 483,
        "pairActiveBins": 602,
        "exact": 0
      },
      "b": {
        "N": 512,
        "b": 0.05,
        "Z": 106.98359958487363,
        "tail": 1.4257391813795105e-13,
        "sum": 0.9999999999634402,
        "ipr": 22.89526780255965,
        "mean": 4.355125924611831,
        "revival": 0.12073376093826585,
        "activeBins": 483,
        "pairActiveBins": 602,
        "exact": 0
      },
      "ref": 0.00004713390548527485
    },
    {
      "kind": "p12",
      "g": 1,
      "counts": [
        98,
        210,
        440,
        908,
        1846,
        3730,
        7454
      ],
      "slopes": [
        0.3155895401944608,
        0.22542110013890054,
        0.1577947700972304,
        0.0845329125520877,
        0.05353751128298888,
        -0.004226645627604385
      ],
      "cold": {
        "N": 64,
        "b": 1,
        "Z": 2.224792409710131,
        "tail": 1.4417622817740547e-28,
        "sum": 0.9999999999999982,
        "ipr": 1.880620637603433,
        "mean": 1.5197230647692102,
        "revival": 0.8252420451750178,
        "activeBins": 19,
        "pairActiveBins": 20,
        "exact": 0
      },
      "warm": {
        "N": 128,
        "b": 0.2,
        "Z": 12.721771976180719,
        "tail": 1.1982395548015626e-12,
        "sum": 0.9999999999227167,
        "ipr": 5.033811134295044,
        "mean": 4.84592886436896,
        "revival": 0.43209589932105763,
        "activeBins": 106,
        "pairActiveBins": 98,
        "exact": 0
      },
      "a": {
        "N": 256,
        "b": 0.05,
        "Z": 60.878866659054495,
        "tail": 9.069723940488599e-8,
        "sum": 0.9999883454047368,
        "ipr": 8.567194391714057,
        "mean": 17.893460048470164,
        "revival": 0.39163176600830396,
        "activeBins": 373,
        "pairActiveBins": 361,
        "exact": 0
      },
      "b": {
        "N": 512,
        "b": 0.05,
        "Z": 60.87897435189294,
        "tail": 2.503940079692193e-13,
        "sum": 0.9999999999357743,
        "ipr": 8.566804489589272,
        "mean": 17.893986623602206,
        "revival": 0.3916389724791895,
        "activeBins": 373,
        "pairActiveBins": 361,
        "exact": 0
      },
      "ref": 0.00004551313447853644
    },
    {
      "kind": "random",
      "g": 1,
      "counts": [
        123,
        283,
        645,
        1459,
        3254,
        7208,
        15777
      ],
      "slopes": [
        0.834058070513932,
        0.8904133455486571,
        0.9524041480868548,
        0.9467686205833823,
        0.9862173131076899,
        0.9587441165282614
      ],
      "cold": {
        "N": 64,
        "b": 1,
        "Z": 2.245813342155622,
        "tail": 1.4282673100599142e-28,
        "sum": 0.999999999999999,
        "ipr": 1.9196001968155378,
        "mean": 1.400329706571437,
        "revival": 0.836805049329551,
        "activeBins": 21,
        "pairActiveBins": 22,
        "exact": 0
      },
      "warm": {
        "N": 128,
        "b": 0.2,
        "Z": 13.768440030253812,
        "tail": 1.1071501460352523e-12,
        "sum": 0.9999999999285903,
        "ipr": 5.725745480920378,
        "mean": 3.445262812641211,
        "revival": 0.5502007305346313,
        "activeBins": 128,
        "pairActiveBins": 122,
        "exact": 0
      },
      "a": {
        "N": 256,
        "b": 0.05,
        "Z": 75.1664069199274,
        "tail": 7.345824320538089e-8,
        "sum": 0.9999905606157442,
        "ipr": 12.634004144924322,
        "mean": 9.08666696435578,
        "revival": 0.3961155612215254,
        "activeBins": 478,
        "pairActiveBins": 499,
        "exact": 0
      },
      "b": {
        "N": 512,
        "b": 0.05,
        "Z": 75.16651461325027,
        "tail": 2.0279948416672407e-13,
        "sum": 0.9999999999479802,
        "ipr": 12.633394531179015,
        "mean": 9.08675837220065,
        "revival": 0.3961212027278192,
        "activeBins": 478,
        "pairActiveBins": 499,
        "exact": 0
      },
      "ref": 0.00004825415242137865
    },
    {
      "kind": "random",
      "g": 1,
      "counts": [
        127,
        294,
        669,
        1512,
        3358,
        7415,
        16235
      ],
      "slopes": [
        0.9016844005556022,
        0.9129554555625472,
        0.9805817856042174,
        0.9411330930799098,
        0.9848084312318217,
        0.9897395177973601
      ],
      "cold": {
        "N": 64,
        "b": 1,
        "Z": 2.2639402129819715,
        "tail": 1.4168314881744712e-28,
        "sum": 0.9999999999999981,
        "ipr": 1.952528051845782,
        "mean": 1.342803606362811,
        "revival": 0.6185893088745895,
        "activeBins": 22,
        "pairActiveBins": 22,
        "exact": 0
      },
      "warm": {
        "N": 128,
        "b": 0.2,
        "Z": 14.316258841664139,
        "tail": 1.064784492546756e-12,
        "sum": 0.9999999999313207,
        "ipr": 6.1794781654636095,
        "mean": 3.181444064194731,
        "revival": 0.4714409067018989,
        "activeBins": 130,
        "pairActiveBins": 127,
        "exact": 0
      },
      "a": {
        "N": 256,
        "b": 0.05,
        "Z": 79.05791923009033,
        "tail": 6.984425547816173e-8,
        "sum": 0.999991025013176,
        "ipr": 13.686630700755439,
        "mean": 8.487819616833546,
        "revival": 0.32926712497792615,
        "activeBins": 481,
        "pairActiveBins": 536,
        "exact": 0
      },
      "b": {
        "N": 512,
        "b": 0.05,
        "Z": 79.05802692507025,
        "tail": 1.9281698524396298e-13,
        "sum": 0.9999999999505471,
        "ipr": 13.685975490656721,
        "mean": 8.487891773939499,
        "revival": 0.32927273503618054,
        "activeBins": 481,
        "pairActiveBins": 536,
        "exact": 0
      },
      "ref": 0.00004787456320998196
    },
    {
      "kind": "random",
      "g": 1,
      "counts": [
        121,
        277,
        635,
        1442,
        3226,
        7138,
        15668
      ],
      "slopes": [
        0.7889738504861519,
        0.9129554555625472,
        0.9693107305972724,
        0.9636752030937998,
        0.9664929668455361,
        0.9805817856042174
      ],
      "cold": {
        "N": 64,
        "b": 1,
        "Z": 2.2371589044714795,
        "tail": 1.4337925547828104e-28,
        "sum": 1,
        "ipr": 1.9036546355612354,
        "mean": 1.440299203648041,
        "revival": 0.9188938439754806,
        "activeBins": 20,
        "pairActiveBins": 22,
        "exact": 0
      },
      "warm": {
        "N": 128,
        "b": 0.2,
        "Z": 13.524674944488524,
        "tail": 1.1271051209901017e-12,
        "sum": 0.9999999999273037,
        "ipr": 5.643767808359751,
        "mean": 3.5723333452096737,
        "revival": 0.6032333846808219,
        "activeBins": 125,
        "pairActiveBins": 123,
        "exact": 0
      },
      "a": {
        "N": 256,
        "b": 0.05,
        "Z": 73.97586384076934,
        "tail": 7.464028920673611e-8,
        "sum": 0.9999904087228362,
        "ipr": 12.305383463655112,
        "mean": 9.406884852477816,
        "revival": 0.2941770989021818,
        "activeBins": 460,
        "pairActiveBins": 505,
        "exact": 0
      },
      "b": {
        "N": 512,
        "b": 0.05,
        "Z": 73.97597153394715,
        "tail": 2.060632672151742e-13,
        "sum": 0.9999999999471446,
        "ipr": 12.304789195948972,
        "mean": 9.40697963362749,
        "revival": 0.29418406773713535,
        "activeBins": 460,
        "pairActiveBins": 505,
        "exact": 0
      },
      "ref": 0.00004829564299524414
    },
    {
      "kind": "random",
      "g": 1,
      "counts": [
        131,
        302,
        685,
        1536,
        3414,
        7512,
        16404
      ],
      "slopes": [
        0.9016844005556022,
        0.9129554555625472,
        0.9354975655764373,
        0.9636752030937998,
        0.9636752030937998,
        0.9721284943490086
      ],
      "cold": {
        "N": 64,
        "b": 1,
        "Z": 2.2676599939429565,
        "tail": 1.414507373091649e-28,
        "sum": 0.9999999999999997,
        "ipr": 1.9464646874533198,
        "mean": 1.3193856789001137,
        "revival": 0.6000916960763701,
        "activeBins": 19,
        "pairActiveBins": 23,
        "exact": 0
      },
      "warm": {
        "N": 128,
        "b": 0.2,
        "Z": 14.573667264765325,
        "tail": 1.0459776612328084e-12,
        "sum": 0.9999999999325369,
        "ipr": 6.236839975357962,
        "mean": 3.0619020619218205,
        "revival": 0.4477408792735874,
        "activeBins": 134,
        "pairActiveBins": 128,
        "exact": 0
      },
      "a": {
        "N": 256,
        "b": 0.05,
        "Z": 80.74393798887236,
        "tail": 6.838541869230223e-8,
        "sum": 0.9999912124737014,
        "ipr": 14.357044654285762,
        "mean": 8.184031634578083,
        "revival": 0.2942097903338189,
        "activeBins": 477,
        "pairActiveBins": 540,
        "exact": 0
      },
      "b": {
        "N": 512,
        "b": 0.05,
        "Z": 80.74404568344075,
        "tail": 1.887907680947443e-13,
        "sum": 0.9999999999515798,
        "ipr": 14.356345608466354,
        "mean": 8.184108215426518,
        "revival": 0.29421605226645725,
        "activeBins": 477,
        "pairActiveBins": 540,
        "exact": 0
      },
      "ref": 0.000048692462446320306
    }
  ],
  "split": [
    {
      "k": 6,
      "deg": 4,
      "span": [
        5,
        5.02,
        5.02,
        5
      ],
      "slopeSpan": 2
    },
    {
      "k": 12,
      "deg": 6,
      "span": [
        11,
        11.05,
        11.06,
        11.06,
        11.05,
        11
      ],
      "slopeSpan": 6
    },
    {
      "k": 24,
      "deg": 8,
      "span": [
        23,
        23.11,
        23.14,
        23.150000000000002,
        23.15,
        23.14,
        23.11,
        23
      ],
      "slopeSpan": 15
    },
    {
      "k": 60,
      "deg": 12,
      "span": [
        59,
        59.29,
        59.38,
        59.42,
        59.44,
        59.449999999999996,
        59.45,
        59.44,
        59.42,
        59.38,
        59.29,
        59
      ],
      "slopeSpan": 45
    },
    {
      "k": 120,
      "deg": 16,
      "span": [
        119,
        119.59,
        119.78,
        119.87,
        119.92,
        119.95,
        119.98,
        119.99,
        119.99,
        119.98,
        119.95,
        119.92,
        119.87,
        119.78,
        119.59,
        119
      ],
      "slopeSpan": 99
    }
  ],
  "divisorErr": 0,
  "maxref": 0.000048692462446320306,
  "maxsum": 6.422573584075053e-11,
  "maxExact": 4.3021142204224816e-16
}
~~~
