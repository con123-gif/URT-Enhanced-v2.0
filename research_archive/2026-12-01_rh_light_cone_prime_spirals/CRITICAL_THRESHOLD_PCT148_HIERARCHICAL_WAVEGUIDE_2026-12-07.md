# PCT148 — hierarchical causal waveguide: geometry versus material loading
2026-12-07. OPEN: physical identification pending. Manager handoff: audit scope and compare other wave/spiral lanes. PCT147 (9c93f4641ace685c1df4d7279044cbfd66735478) showed conventional nonlinear instability; no arithmetic-specific threshold. Read AGENTS, leading state/log/protocol/continuity and board; latest unrelated CI 47940248101 passed. Historical archive not exhaustively inspected; no native Cathedral certificate or changes to its gates, schedules or registry. Independent RH-as-physics lane.

Hypothesis: a hierarchy of lengths can create distinctive logarithmic radiation/transport structure without inserting arithmetic amplitudes; test whether golden spacing is unique or a generic geometric scale. Model: lossless uniform tension string, common wave speed c and backbone characteristic impedance Z; N=12 free-ended side stubs, same wave speed, relative characteristic impedance z (change tension and line density together to hold c fixed). Lengths in units of shortest stub; k=omega/c in reciprocal length units. Stub wave equation gives outward derivative k tan(k L) times junction displacement; force continuity gives derivative jump -z k tan(k L). Transmission amplitude t=2i cos(k L)/(z sin(k L)+2i cos(k L)), r=t-1. Exact propagation phase exp(ikd). Cascaded reciprocal scattering matrices conserve energy flux. No dissipation, no imposed arithmetic amplitudes, no zeta modes. Transmission reduction is reflection, not energy loss. All lengths positive. Uniform string with artificial segmentation is an exact no-go for geometry-as-label: transfer phases multiply to exp(ik total length), independent of partition. For one loaded stub, T=4/(4+z² tan²(kL)), first half-transmission occurs at kL=atan(2/z); notch at pi/2. Half is merely a chosen diagnostic of power splitting, not an input in dynamics. This cutoff varies continuously with physical impedance, whereas the notch is set by branch travel time. Physical prediction: keep wave speed and lengths fixed, alter impedance and observe unchanged notch centers but shifting half-power crossings. No universal critical energy in this linear model (amplitude scales out).

Test 1.4, golden and 2 scale ratios, power-law length interpolation and random log-uniform length samples with identical endpoints within each ratio, plus shuffled exact length multisets. Equal branch count, uniform backbone gaps, same physical law. Ratios have different endpoint spans, not matched across ratio. For each case sample log k from first longest-stub fundamental to first shortest-stub fundamental, compute Pearson correlation of -log T at the chosen scale lag; scan ±30% in increments of 1% of lag (descriptive only, not inferential). Also measure mean flux transmission and fraction below half, repeat golden with varying impedance and backbone spacing and double resolution. Random controls use three deterministic LCG seeds. No fitting. Independent energy-flux and reversed-order reciprocal checks. Results below are actual JS execution. Correlation can be influenced by harmonic overtones, finite window, broad spectral trend and numerical clipping; no significance claims or prime-statistics identification.

For nonzero z the isolated fundamental notch frequencies are reciprocal to L by construction of the geometry, so a log comb is not emergent evidence of arithmetic. In coupled cascade a zero of a single stub generically blocks transmission, but resonant cancellation can require limiting analysis in coincident exact-zero cases. No claim all global zeros are simple or exactly captured by grid. Geometry alone cannot select the golden ratio: generic geometric scaling predicts equally spaced log fundamental resonances for any r. Exact segmentation no-go is limited to homogeneous 1D propagation, not a no-go for nontrivial geometry. No claim of RH proof or substantial new physical discovery. Limitations: ideal lossless one-dimensional strings, zero-width junctions, selected scale ratios/impedances/gaps, finite sample and branch count, only three random seeds, unmatched total stub lengths for power/random, no arithmetic observable comparison or lab/CI validation. Manager should not promote this as new physics.

## Reproducible execution
Save as pct148.js, run node pct148.js (no dependencies). Executed in JS sandbox; assertion failures throw.
~~~js
function run(){
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], neg=a=>[-a[0],-a[1]], sub=(a,b)=>add(a,neg(b)), mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], abs2=a=>a[0]**2+a[1]**2, div=(a,b)=>{let d=abs2(b);return [(a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d]}, ph=x=>[Math.cos(x),Math.sin(x)], one=[1,0], zero=[0,0];
 function cascade(A,B){const d=sub(one,mul(A.rr,B.rl)); return {t:div(mul(A.t,B.t),d),rl:add(A.rl,div(mul(mul(A.t,A.t),B.rl),d)),rr:add(B.rr,div(mul(mul(B.t,B.t),A.rr),d))}}
 function propagation(k,l){return {t:ph(k*l),rl:zero,rr:zero}}
 function stub(k,l,z){let x=k*l,c=Math.cos(x),s=Math.sin(x);let t=div([0,2*c],[z*s,2*c]);let r=sub(t,one);return {t,rl:r,rr:r}}
 function scatter(k,L,z,gap){let A={t:one,rl:zero,rr:zero};for(let i=0;i<L.length;i++){if(i) A=cascade(A,propagation(k,gap));A=cascade(A,stub(k,L[i],z))}return A}
 const phi=(1+Math.sqrt(5))/2,N=12, M=8192;
 function lengths(kind,r,seed){let state=seed>>>0;const rand=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296};const span=(N-1)*Math.log(r);let L=Array.from({length:N},(_,i)=>Math.exp(span*i/(N-1)));
 if(kind==="power"){L=L.map((_,i)=>1+(Math.exp(span)-1)*(i/(N-1))**3)}
 if(kind==="random"){L=[1,...Array.from({length:N-2},()=>Math.exp(span*rand())).sort((a,b)=>a-b),Math.exp(span)]}
 if(kind==="shuffle"){for(let i=N-1;i>0;i--){let j=Math.floor(rand()*(i+1));[L[i],L[j]]=[L[j],L[i]]}}
 return L}
 function corr(y,shift){let n=y.length-shift;if(n<2)return null;let sx=0,sy=0,sxx=0,syy=0,sxy=0;for(let j=0;j<n;j++){let a=y[j],b=y[j+shift];sx+=a;sy+=b;sxx+=a*a;syy+=b*b;sxy+=a*b}let d=Math.sqrt(Math.max(0,(sxx-sx*sx/n)*(syy-sy*sy/n)));return d?(sxy-sx*sy/n)/d:null}
 function measure(kind,r,z,gap,seed,m=M){let L=lengths(kind,r,seed);let span=(N-1)*Math.log(r),lo=Math.log(Math.PI/2)-span,step=span/(m-1);let arr=[],flux=0,rev=0,mean=0,below=0;
 for(let j=0;j<m;j++){let k=Math.exp(lo+j*step),A=scatter(k,L,z,gap),T=abs2(A.t);flux=Math.max(flux,Math.abs(T+abs2(A.rl)-1),Math.abs(T+abs2(A.rr)-1));if(j%97===0){let B=scatter(k,L.slice().reverse(),z,gap);rev=Math.max(rev,Math.abs(T-abs2(B.t)))}arr.push(-Math.log(Math.max(T,1e-15)));mean+=T;below+=T<.5}
 let lag=Math.round(Math.log(r)/step),peaks=[];for(let u=.7;u<=1.301;u+=.01){let shift=Math.round(u*lag);peaks.push([u,corr(arr,shift)])}let best=peaks.reduce((a,b)=>b[1]>a[1]?b:a);
 return {kind,r,z,gap,seed,m,span,logCorr:corr(arr,lag),peakLagRatio:best[0],peakCorr:best[1],meanT:mean/m,fractionBelowHalf:below/m,flux,rev}}
 let rows=[];
 for(let r of [1.4,phi,2])for(let kind of ["geometric","power","random","shuffle"])for(let seed of (["random","shuffle"].includes(kind)?[148,149,150]:[148]))rows.push(measure(kind,r,1,.35,seed));
 for(let z of [.1,.3,3])rows.push(measure("geometric",phi,z,.35,148));
 for(let gap of [.05,2])rows.push(measure("geometric",phi,1,gap,148));
 rows.push(measure("geometric",phi,1,.35,148,16384));
 let segmentationError=0,notchError=0,zeroLoadError=0,halfError=0;
 for(let r of [1.4,phi,2]){let L=lengths("geometric",r,148),total=L.reduce((a,b)=>a+b,0);
 for(let k of [.001,.03,.1,1,10]){let A={t:one,rl:zero,rr:zero};for(let l of L)A=cascade(A,propagation(k,l));segmentationError=Math.max(segmentationError,Math.sqrt(abs2(sub(A.t,ph(k*total)))));zeroLoadError=Math.max(zeroLoadError,Math.abs(abs2(scatter(k,L,0,.35).t)-1))}
 for(let z of [.1,.3,1,3]){for(let l of L){notchError=Math.max(notchError,abs2(stub(Math.PI/(2*l),l,z).t));halfError=Math.max(halfError,Math.abs(abs2(stub(Math.atan(2/z)/l,l,z).t)-.5))}}}
 const check=(p,m)=>{if(!p)throw Error(m)};
 check(Math.max(...rows.map(x=>x.flux))<1e-7,"flux");check(Math.max(...rows.map(x=>x.rev))<1e-7,"reciprocity");check(segmentationError<1e-9&&zeroLoadError<1e-10&&halfError<1e-12&&notchError<1e-25,"controls");
 return {rows,segmentationError,zeroLoadError,notchError,halfError,frequencySamples:rows.reduce((a,b)=>a+b.m,0)}
}
console.log(JSON.stringify(run(),null,2));
~~~
## Complete executed measurements
~~~json
{
  "rows": [
    {
      "kind": "geometric",
      "r": 1.4,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 3.701194602833342,
      "logCorr": 0.8702470545180845,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.8702470545180845,
      "meanT": 0.1094764202563495,
      "fractionBelowHalf": 0.9320068359375,
      "flux": 1.0735856648125264e-13,
      "rev": 5.88418203051333e-15
    },
    {
      "kind": "power",
      "r": 1.4,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 3.701194602833342,
      "logCorr": 0.5125160640576285,
      "peakLagRatio": 0.9900000000000002,
      "peakCorr": 0.5228001210244542,
      "meanT": 0.14305485263884032,
      "fractionBelowHalf": 0.904541015625,
      "flux": 6.439293542825908e-14,
      "rev": 2.6645352591003757e-15
    },
    {
      "kind": "random",
      "r": 1.4,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 3.701194602833342,
      "logCorr": 0.538549967514218,
      "peakLagRatio": 1.3000000000000005,
      "peakCorr": 0.5834464298713508,
      "meanT": 0.24616441321182111,
      "fractionBelowHalf": 0.7589111328125,
      "flux": 1.3944401189291966e-13,
      "rev": 2.3314683517128287e-15
    },
    {
      "kind": "random",
      "r": 1.4,
      "z": 1,
      "gap": 0.35,
      "seed": 149,
      "m": 8192,
      "span": 3.701194602833342,
      "logCorr": 0.42639722436805116,
      "peakLagRatio": 1.1600000000000004,
      "peakCorr": 0.5643082010431314,
      "meanT": 0.17127910029547364,
      "fractionBelowHalf": 0.8824462890625,
      "flux": 9.181544413650045e-14,
      "rev": 5.662137425588298e-15
    },
    {
      "kind": "random",
      "r": 1.4,
      "z": 1,
      "gap": 0.35,
      "seed": 150,
      "m": 8192,
      "span": 3.701194602833342,
      "logCorr": 0.2893301255220201,
      "peakLagRatio": 0.76,
      "peakCorr": 0.43265133498840164,
      "meanT": 0.15206696160500333,
      "fractionBelowHalf": 0.90087890625,
      "flux": 2.4291679778798425e-13,
      "rev": 7.355227538141662e-15
    },
    {
      "kind": "shuffle",
      "r": 1.4,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 3.701194602833342,
      "logCorr": 0.7871305661823532,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.7871305661823532,
      "meanT": 0.10392379552394217,
      "fractionBelowHalf": 0.950439453125,
      "flux": 2.1271873151818e-13,
      "rev": 2.886579864025407e-15
    },
    {
      "kind": "shuffle",
      "r": 1.4,
      "z": 1,
      "gap": 0.35,
      "seed": 149,
      "m": 8192,
      "span": 3.701194602833342,
      "logCorr": 0.7587706936454764,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.7587706936454764,
      "meanT": 0.09161636608054206,
      "fractionBelowHalf": 0.9488525390625,
      "flux": 1.9406698470447736e-13,
      "rev": 1.9984014443252818e-15
    },
    {
      "kind": "shuffle",
      "r": 1.4,
      "z": 1,
      "gap": 0.35,
      "seed": 150,
      "m": 8192,
      "span": 3.701194602833342,
      "logCorr": 0.7778749876719924,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.7778749876719924,
      "meanT": 0.12342324490693099,
      "fractionBelowHalf": 0.9195556640625,
      "flux": 6.217248937900877e-14,
      "rev": 2.986499936241671e-14
    },
    {
      "kind": "geometric",
      "r": 1.618033988749895,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.8613981024309169,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.8613981024309169,
      "meanT": 0.15204300551348607,
      "fractionBelowHalf": 0.8968505859375,
      "flux": 6.973310817670608e-13,
      "rev": 2.1094237467877974e-15
    },
    {
      "kind": "power",
      "r": 1.618033988749895,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.1907960405574836,
      "peakLagRatio": 0.77,
      "peakCorr": 0.35581312409761756,
      "meanT": 0.15116770126196746,
      "fractionBelowHalf": 0.8917236328125,
      "flux": 1.545430450278218e-13,
      "rev": 2.1094237467877974e-15
    },
    {
      "kind": "random",
      "r": 1.618033988749895,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.4119966459964283,
      "peakLagRatio": 0.7,
      "peakCorr": 0.5774379554721678,
      "meanT": 0.26086531421421505,
      "fractionBelowHalf": 0.7906494140625,
      "flux": 6.006306563222097e-14,
      "rev": 1.9984014443252818e-15
    },
    {
      "kind": "random",
      "r": 1.618033988749895,
      "z": 1,
      "gap": 0.35,
      "seed": 149,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.35135699356291605,
      "peakLagRatio": 0.7,
      "peakCorr": 0.4175152034741708,
      "meanT": 0.1985907450405944,
      "fractionBelowHalf": 0.850830078125,
      "flux": 1.1604051053382136e-12,
      "rev": 1.9984014443252818e-15
    },
    {
      "kind": "random",
      "r": 1.618033988749895,
      "z": 1,
      "gap": 0.35,
      "seed": 150,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.2473002710057197,
      "peakLagRatio": 0.76,
      "peakCorr": 0.36717982468099414,
      "meanT": 0.16904625772621198,
      "fractionBelowHalf": 0.881591796875,
      "flux": 9.681144774731365e-14,
      "rev": 1.5543122344752192e-15
    },
    {
      "kind": "shuffle",
      "r": 1.618033988749895,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.8225985478768614,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.8225985478768614,
      "meanT": 0.15161552370769532,
      "fractionBelowHalf": 0.89990234375,
      "flux": 1.9384494009955233e-13,
      "rev": 3.774758283725532e-15
    },
    {
      "kind": "shuffle",
      "r": 1.618033988749895,
      "z": 1,
      "gap": 0.35,
      "seed": 149,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.8417328919446325,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.8417328919446325,
      "meanT": 0.14726503190483833,
      "fractionBelowHalf": 0.9027099609375,
      "flux": 4.1744385725905886e-13,
      "rev": 5.329070518200751e-15
    },
    {
      "kind": "shuffle",
      "r": 1.618033988749895,
      "z": 1,
      "gap": 0.35,
      "seed": 150,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.8197847438773087,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.8197847438773087,
      "meanT": 0.15044105442203531,
      "fractionBelowHalf": 0.900390625,
      "flux": 4.3498538104813633e-13,
      "rev": 2.55351295663786e-15
    },
    {
      "kind": "geometric",
      "r": 2,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 7.6246189861593985,
      "logCorr": 0.7435560790635859,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.7435560790635859,
      "meanT": 0.1911671809979807,
      "fractionBelowHalf": 0.8519287109375,
      "flux": 9.703349235223868e-14,
      "rev": 2.398081733190338e-14
    },
    {
      "kind": "power",
      "r": 2,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 7.6246189861593985,
      "logCorr": 0.1220749054073652,
      "peakLagRatio": 1.2200000000000004,
      "peakCorr": 0.21730334214254227,
      "meanT": 0.1526129912351215,
      "fractionBelowHalf": 0.890869140625,
      "flux": 1.3322676295501878e-13,
      "rev": 1.0103029524088925e-14
    },
    {
      "kind": "random",
      "r": 2,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 7.6246189861593985,
      "logCorr": 0.23981946384299002,
      "peakLagRatio": 0.71,
      "peakCorr": 0.4965242442203135,
      "meanT": 0.2929871191603666,
      "fractionBelowHalf": 0.746826171875,
      "flux": 1.461053500406706e-13,
      "rev": 2.55351295663786e-15
    },
    {
      "kind": "random",
      "r": 2,
      "z": 1,
      "gap": 0.35,
      "seed": 149,
      "m": 8192,
      "span": 7.6246189861593985,
      "logCorr": 0.17313603470386063,
      "peakLagRatio": 1.2200000000000004,
      "peakCorr": 0.28626690293491086,
      "meanT": 0.23330467614079647,
      "fractionBelowHalf": 0.8101806640625,
      "flux": 8.348877145181177e-14,
      "rev": 4.6629367034256575e-15
    },
    {
      "kind": "random",
      "r": 2,
      "z": 1,
      "gap": 0.35,
      "seed": 150,
      "m": 8192,
      "span": 7.6246189861593985,
      "logCorr": 0.10898014659296,
      "peakLagRatio": 0.76,
      "peakCorr": 0.2901897681129463,
      "meanT": 0.19663751737065116,
      "fractionBelowHalf": 0.848876953125,
      "flux": 2.0250467969162855e-13,
      "rev": 1.4432899320127035e-15
    },
    {
      "kind": "shuffle",
      "r": 2,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 7.6246189861593985,
      "logCorr": 0.7055610779550455,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.7055610779550455,
      "meanT": 0.1825151026782121,
      "fractionBelowHalf": 0.8603515625,
      "flux": 1.0302869668521453e-13,
      "rev": 6.106226635438361e-15
    },
    {
      "kind": "shuffle",
      "r": 2,
      "z": 1,
      "gap": 0.35,
      "seed": 149,
      "m": 8192,
      "span": 7.6246189861593985,
      "logCorr": 0.718704833290585,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.718704833290585,
      "meanT": 0.18057416206688376,
      "fractionBelowHalf": 0.861083984375,
      "flux": 1.0391687510491465e-13,
      "rev": 3.774758283725532e-15
    },
    {
      "kind": "shuffle",
      "r": 2,
      "z": 1,
      "gap": 0.35,
      "seed": 150,
      "m": 8192,
      "span": 7.6246189861593985,
      "logCorr": 0.7093245872093308,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.7093245872093308,
      "meanT": 0.17835429175316359,
      "fractionBelowHalf": 0.86328125,
      "flux": 9.658940314238862e-14,
      "rev": 4.107825191113079e-15
    },
    {
      "kind": "geometric",
      "r": 1.618033988749895,
      "z": 0.1,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.8532380232279108,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.8532380232279108,
      "meanT": 0.6904141450620862,
      "fractionBelowHalf": 0.2628173828125,
      "flux": 1.0436096431476471e-14,
      "rev": 2.6645352591003757e-15
    },
    {
      "kind": "geometric",
      "r": 1.618033988749895,
      "z": 0.3,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.8647757390781271,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.8647757390781271,
      "meanT": 0.4073420355409249,
      "fractionBelowHalf": 0.6083984375,
      "flux": 3.5416114485542494e-14,
      "rev": 2.55351295663786e-15
    },
    {
      "kind": "geometric",
      "r": 1.618033988749895,
      "z": 3,
      "gap": 0.35,
      "seed": 148,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.8971985938061948,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.8971985938061948,
      "meanT": 0.04916969831536444,
      "fractionBelowHalf": 0.9737548828125,
      "flux": 3.9257486150745535e-13,
      "rev": 4.551914400963142e-15
    },
    {
      "kind": "geometric",
      "r": 1.618033988749895,
      "z": 1,
      "gap": 0.05,
      "seed": 148,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.8700402571777194,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.8700402571777194,
      "meanT": 0.18430286085811182,
      "fractionBelowHalf": 0.865478515625,
      "flux": 1.6697754290362354e-13,
      "rev": 4.551914400963142e-15
    },
    {
      "kind": "geometric",
      "r": 1.618033988749895,
      "z": 1,
      "gap": 2,
      "seed": 148,
      "m": 8192,
      "span": 5.293330075655638,
      "logCorr": 0.8537012095341605,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.8537012095341605,
      "meanT": 0.11457971198252619,
      "fractionBelowHalf": 0.934326171875,
      "flux": 8.673062268371723e-13,
      "rev": 2.3314683517128287e-15
    },
    {
      "kind": "geometric",
      "r": 1.618033988749895,
      "z": 1,
      "gap": 0.35,
      "seed": 148,
      "m": 16384,
      "span": 5.293330075655638,
      "logCorr": 0.8706275018858309,
      "peakLagRatio": 1.0000000000000002,
      "peakCorr": 0.8706275018858309,
      "meanT": 0.15216563219305013,
      "fractionBelowHalf": 0.89642333984375,
      "flux": 1.6364687382974807e-13,
      "rev": 2.4424906541753444e-15
    }
  ],
  "segmentationError": 5.543251172305712e-13,
  "zeroLoadError": 5.551115123125783e-16,
  "notchError": 3.209833100076227e-29,
  "halfError": 1.887379141862766e-15,
  "frequencySamples": 253952
}
~~~
RESUME HERE: use locally generated hierarchical branching (e.g. mechanical energy minimization with fixed total material and connectivity) rather than prescribe the geometric size ratios. Compare whether the resulting lengths, resonance statistics and stability are discriminating against non-hierarchical controls. Do not tune ratios to arithmetic data.