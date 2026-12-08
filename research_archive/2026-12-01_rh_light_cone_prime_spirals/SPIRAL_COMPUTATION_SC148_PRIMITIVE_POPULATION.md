# SC148 — Primitive symbolic path populations: coherent stability-weighted signal is not summable
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped positive-path population bound and executed finite receiver experiment; P1/G1 OPEN. No literature-novelty claim, no RH proof or empirical physical discovery.

## Continuity
Root AGENTS read; native state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 60453fca through M147 (targeted text search and latest excerpt), SC147 commit b16592479d48ee0b9d117153161bb91c1bd2ada3 read, main computation b5cf0ec0, arithmetic e3034a7c and URT bf50a2e6 searched for overlaps. SC146/147 used selected individual integer-trace pairs, not populations. M6 mentions cat-map controls; this is not that model. Native CI 16668b00 reports unrelated PASS at 8ee20b4 (run 47946411852), not a test of this note. Full prior conversation transcripts, auxiliary specialist records and all board text not exhaustively checked. This independent lane does not edit native logs/registry/queue, peer files, gates, workflows, or schedules. Manager handoff is this separate file.

## Geometry, exact statement, and physical scope
Investigator-selected symbolic hyperbolic return model, not a full wave equation: L=[[1,1],[0,1]], R=[[1,0],[1,1]], all primitive binary cyclic words of symbolic length n>=2, one representative per rotation. All mixed words have positive integral entries and determinant one. Define trace t>=3 and dimensionless geometric length ell=2 acosh(t/2). Physical length is curvature radius times ell, delay is length divided by wave speed. Primitive refers to the word in this symbolic system; no claim that these enumerate distinct primitive physical geodesics exactly once in an arbitrary receiver or all modular geodesics. Same-trace multiplicities retained. No prime-labelled paths or zeta amplitudes in generating dynamics.

Give each tagged path conditional isolated hyperbolic stability amplitude w=(2 sinh(ell/2))^-1=(t^2-4)^-1/2. This is a model weighting, not a calibrated transfer or a physical conservation law. Golden here is only the Euclidean operator norm of each shear, phi; the trace-3 length is 4 log phi. The non-golden control uses R=[[1,0],[2,1]], retaining L and the symbolic generation rule; not a proof of identical physical apparatus. All path phases initially equal for the coherent control. Generic weights 1 and w^2, and three per-word independent pseudo-random static phase seeds, are additional controls.

Let P_n count primitive binary linear words. Every length-n word is repetition of a unique primitive word of length dividing n, hence P_n=2^n-sum_(d|n,d<n)P_d. Primitive rotations have exactly n distinct representatives; count C_n=P_n/n. Since the number of imprimitive words is bounded by sum_(d<=floor(n/2))2^d<2^(floor(n/2)+1), C_n~2^n/n. For golden shears each Euclidean operator norm is phi, by direct eigenanalysis of M^T M. Thus any product of n has norm <=phi^n, trace t<=2phi^n and ell<=2 log t<=2 log 2+2n log phi. Each w>1/t>=1/(2phi^n). Therefore S_n=sum_(primitive necklaces at n)w>=C_n/(2phi^n), which grows at least exponentially up to the factor 1/n since 2/phi>1. In particular the conditional all-positive orbit amplitude sum is not absolutely summable over symbolic n. More generally w^q has the analogous lower bound and diverges for positive q<log(2)/log(phi). No conclusion at equality or q=2 from this lower bound. This does not assert divergence of a correctly phased physical trace formula.

Finite-band energy consequence: model a coherent tagged-path signal F_n(x)=sum_j w_j exp(i x ell_j), dimensionless angular frequency x=omega R/v. Average |F_n|^2 against the centered Gaussian of standard deviation B>0. The result Q_n(B)=sum_(j,k)w_j w_k exp(-B^2(ell_j-ell_k)^2/2) is nonnegative termwise. Partition ell in bins of width 1/B, at most K_n=floor(B(2 log 2+2n log phi))+1 bins. Pairs in the same bin contribute >=exp(-1/2) times their product. Cauchy on bin masses gives Q_n(B)>=exp(-1/2) S_n^2/K_n. Thus for every fixed B>0, even finite nonzero bandwidth centered at zero cannot regularize this all-positive coherent population: Q_n diverges at least as (2/phi)^(2n)/O(n^3). For cumulative cutoffs the same lower bound holds since every kernel term is nonnegative. This is a falsification of using unnormalized isolated orbit weights as literal bounded same-phase transfer across all symbolic horizons, not an assertion of nonunitarity of real hyperbolic scattering. Actual receiver may have relative/Maslov phases, attenuation, causal observation cutoff, escape and a different amplitude normalization; zero-centered Gaussian also includes arbitrarily low frequencies where a geometric ray approximation may fail. A finite-energy pulse sent through a passive apparatus cannot create unbounded integrated output energy. Experimental discrimination: measure independently calibrated single-path amplitudes and phases, integrate the quadratic response versus increasing return cutoff at fixed bandwidth, and compare coherent preparation versus random phase or passive normalization. Physical dimensional frequency width is (v/R)B. No fitted constants.

Further exact control: for a=b=1 each shear modulo 2 acts as a transposition in SL(2,F2) acting on the three nonzero vectors. Odd word lengths therefore act as transpositions, which have trace 0 modulo 2 (verify the three matrices). Hence every odd symbolic length has even trace; a nearest-integer rounding of exp(ell) to t^2-2 for t>=3 (difference is 2/(t^2-2+sqrt((t^2-2)^2-4))<1/2) is then always composite. This is a symbolic parity restriction, not a law of physical time, and not a restriction on mixed differences. The population receiver test below uses all lengths and never selects on parity or primality.

## Receiver experiment
Compute the normalized Gaussian Fourier coefficient of the quadratic signal at external diagnostic delay d:
C_B(d)=sum_(j,k) w_j w_k exp(i(theta_j-theta_k)) exp(-B^2(ell_j-ell_k-d)^2/2)/(sum w)^2.
Aggregate paths of identical trace first; same-trace phases summed independently per word, not per trace. Compute absolute value for static randomized phases, positive value for coherent weights. This is a finite, independently generated path population with diagnostic references log m for m=2..32 (labels used only after population generation). At each m compare the symmetric displaced references d±0.25 min(log(m/(m-1)),log((m+1)/m)), define bounded local contrast (target-average control)/(target+average control). Report mean prime minus mean composite contrast, descriptively, not a statistical p-value or a test of RH. Gaussian pair truncation |ell_j-ell_k-d|<=6/B produces absolute normalized truncation error <=exp(-18)≈1.523e-8 by triangle inequality; contrast error can be larger when denominator small. Three seeds do not constitute independent physical realizations or uncertainty calibration. Cross-frequency responses are not independent samples. The zero-delay power uses the same truncation, and tested bin lower bound is from pairs within one bin (not truncated).

Executed first JavaScript sandbox batch for L,R n<=20 and cutoffs 12,16,20; then second batch with identical population and an additional non-golden L,R^2 control at n<=16 and cutoffs 12,16, plus zero-delay power bound and independent Gaussian quadrature check. Exact count/determinant/trace/parity checks and all receiver assertions passed. Integer products safe within tested range, doubles for lengths/weights. Independent trapezoid check of Gaussian kernel error 6.938893903907228e-16. In first batch n<=20 gives 111011 primitive cyclic symbolic paths, 6364 distinct traces; weighted normalized phase-scrambled mean magnitudes at B=128 are 0.176–0.219% of coherent mean, despite no arithmetic selection. Physical-weight prime-minus-composite contrast for cutoffs 12,16,20 at B=2048 is +0.31698,-0.03682,-0.05234. At B=128 and largest cutoff +0.000733; B=512 -0.01345. Inverse-square control has sizeable positive contrast in some bands and does not reproduce a robust physical-weight advantage. This is no evidence of robust prime preference: finite-window, label and weighting dependent; no asymptotic sign inferred. Full second-run summary follows, with per-label values reconstructible by running code. The raw coherent signal can be dominated by path populations even while normalized receiver phase matches are generic. The rigorous divergence concerns equal-phase isolated-orbit weights, not the full physical hypothesis or generic signed receiver.

## Executable source (JavaScript, no dependencies)
~~~javascript
function experiment(a,b,N,cuts){
  const norms=[(a+Math.sqrt(a*a+4))/2,(b+Math.sqrt(b*b+4))/2], bands=[128,512,2048], P=[0,2], data=new Map(), totals=[], rows=[];
  let seeds=[148,149,150], count=0;
  function rng(k){seeds[k]=(Math.imul(seeds[k],1664525)+1013904223)>>>0;return seeds[k]/4294967296}
  function necklaces(n,cb){const z=new Int8Array(n+1);function gen(t,p){if(t>n){if(p===n)cb(z);return;}z[t]=z[t-p];gen(t+1,p);for(let j=z[t-p]+1;j<2;j++){z[t]=j;gen(t+1,t)}}gen(1,1)}
  function prime(m){for(let i=2;i*i<=m;i++)if(m%i===0)return false;return true}
  function lower(x,v){let l=0,r=x.length;while(l<r){let q=(l+r)>>1;if(x[q]<v)l=q+1;else r=q}return l}
  function snapshot(){
    let ts=[...data.keys()].sort((a,b)=>a-b), L=ts.map(t=>2*Math.acosh(t/2)), v=ts.map(t=>data.get(t)), w=v.map(x=>[x[0],x[0]/Math.sqrt(x[9]),x[0]/x[9]]), W=[0,0,0];
    for(let x of w)for(let k=0;k<3;k++)W[k]+=x[k];
    let y=v.map(x=>x.slice(1,7).map(q=>q/Math.sqrt(x[9])));
    function response(B,d){let sums=Array(9).fill(0);for(let i=0;i<L.length;i++){
      let start=lower(L,L[i]+d-6/B),end=lower(L,L[i]+d+6/B);
      for(let j=start;j<end;j++){let h=Math.exp(-.5*(B*(L[j]-L[i]-d))**2);for(let k=0;k<3;k++)sums[k]+=h*w[j][k]*w[i][k];
      for(let k=0;k<3;k++){let u=2*k,v=u+1;sums[3+u]+=h*(y[j][u]*y[i][u]+y[j][v]*y[i][v]);sums[3+v]+=h*(y[j][v]*y[i][u]-y[j][u]*y[i][v]);}}
    }
    return [sums[0]/W[0]**2,sums[1]/W[1]**2,sums[2]/W[2]**2,...[0,1,2].map(k=>Math.hypot(sums[3+2*k],sums[4+2*k])/W[1]**2)]}
    let summaries=[];
    for(let B of bands){let measurements=[];for(let m=2;m<=32;m++){let d=Math.log(m),q=.25*Math.min(Math.log(m/(m-1)),Math.log((m+1)/m));let x=response(B,d),u=response(B,d-q),v=response(B,d+q);let contrast=x.map((z,k)=>{let bg=(u[k]+v[k])/2;return z+bg?(z-bg)/(z+bg):0});measurements.push({m,prime:prime(m),x,u,v,contrast});}
      let mean=(group,k)=>{let x=measurements.filter(z=>z.prime===group);return x.reduce((s,z)=>s+z.contrast[k],0)/x.length};
      let diffs=[0,1,2,3,4,5].map(k=>mean(true,k)-mean(false,k));
      let coh=measurements.reduce((s,z)=>s+z.x[1],0)/measurements.length;
      let scrambled=[3,4,5].map(k=>measurements.reduce((s,z)=>s+z.x[k],0)/measurements.length/coh);
      for(let m of measurements)for(let arr of [m.x,m.u,m.v]){if(arr.some(x=>!Number.isFinite(x)||x<0||x>1+1e-10))throw Error("response");for(let k=3;k<6;k++)if(arr[k]>arr[1]+1e-11)throw Error("triangle")}
      let dc=response(B,0), absolute=dc.slice(3).map(x=>x*W[1]**2), dcPower=dc[1]*W[1]**2, binLower=Math.exp(-.5)*W[1]**2/(Math.floor(B*L[L.length-1])+1);
      if(dcPower+1e-10<binLower)throw Error("bin power");
      summaries.push({B,diffs,coh,scrambled,dcPower,dcScrambled:absolute,binLower,measurements});
    }
    return {unique:ts.length,paths:count,W,summaries}
  }
  for(let n=2;n<=N;n++){
    let pn=2**n;for(let d=1;d<n;d++)if(n%d===0)pn-=P[d];P[n]=pn;
    let num=0,S=0,I=0,even=0,maxT=0;
    necklaces(n,z=>{let A=1,B=0,C=0,D=1,n0=0;for(let i=1;i<=n;i++){if(z[i]===0){B+=a*A;D+=a*C;n0++}else{A+=b*B;C+=b*D}}if(A*D-B*C!==1||!Number.isSafeInteger(A*D)||!Number.isSafeInteger(B*C))throw Error("det");let t=A+D;if(t<3||t>2*norms[0]**n0*norms[1]**(n-n0)+1e-7)throw Error("trace");if(a===1&&b===1&&n%2&&t%2)throw Error("parity");if(t%2===0)even++;num++;count++;maxT=Math.max(maxT,t);
      let x=data.get(t);if(!x){x=Array(10).fill(0);x[9]=t*t-4;data.set(t,x)}x[0]++;
      for(let k=0;k<3;k++){let q=2*Math.PI*rng(k);x[1+2*k]+=Math.cos(q);x[2+2*k]+=Math.sin(q)}
      let w=1/Math.sqrt(t*t-4);S+=w;I+=w*w;
    });
    if(num*n!==pn||S+1e-12<num/(2*Math.max(...norms)**n))throw Error("count or lower bound");
    totals.push({n,num,maxT,even,S,I,lower:num/(2*Math.max(...norms)**n)});
    if(cuts.includes(n))rows.push({cut:n,...snapshot()});
  }
  let B=7,d=.4,delta=2*Math.acosh(4/2)-2*Math.acosh(3/2)-d,exact=Math.exp(-.5*(B*delta)**2),integral=0;for(let j=-8000;j<=8000;j++){let u=j/1000;integral+=Math.exp(-u*u/2)*Math.cos(u*B*delta)/Math.sqrt(2*Math.PI)/1000}if(Math.abs(integral-exact)>1e-12)throw Error("receiver transform");
  return {a,b,totals,rows,receiverCheck:Math.abs(integral-exact)}
}
const golden=experiment(1,1,20,[12,16,20]),control=experiment(1,2,16,[12,16]);
const summarize=o=>({...o,rows:o.rows.map(x=>({...x,summaries:x.summaries.map(({measurements,...rest})=>rest)}))});
console.log(JSON.stringify([summarize(golden),summarize(control)],null,2));
~~~

## Actual second-run numerical receipt
~~~json
[
  {
    "a": 1,
    "b": 1,
    "totals": [
      {
        "n": 2,
        "num": 1,
        "maxT": 3,
        "even": 0,
        "S": 0.4472135954999579,
        "I": 0.19999999999999998,
        "lower": 0.19098300562505258
      },
      {
        "n": 3,
        "num": 2,
        "maxT": 4,
        "even": 2,
        "S": 0.5773502691896258,
        "I": 0.1666666666666667,
        "lower": 0.2360679774997897
      },
      {
        "n": 4,
        "num": 3,
        "maxT": 6,
        "even": 1,
        "S": 0.6132124757686216,
        "I": 0.12648809523809523,
        "lower": 0.21884705062547316
      },
      {
        "n": 5,
        "num": 6,
        "maxT": 10,
        "even": 6,
        "S": 0.8158764255723664,
        "I": 0.11666666666666664,
        "lower": 0.27050983124842265
      },
      {
        "n": 6,
        "num": 9,
        "maxT": 15,
        "even": 2,
        "S": 0.8849509225676754,
        "I": 0.09499577220165455,
        "lower": 0.2507764050037854
      },
      {
        "n": 7,
        "num": 18,
        "maxT": 26,
        "even": 18,
        "S": 1.1788051954854186,
        "I": 0.08946608946608947,
        "lower": 0.30997668373769716
      },
      {
        "n": 8,
        "num": 30,
        "maxT": 39,
        "even": 10,
        "S": 1.374397347148527,
        "I": 0.07772725254665222,
        "lower": 0.31929354378312275
      },
      {
        "n": 9,
        "num": 56,
        "maxT": 68,
        "even": 56,
        "S": 1.7572649755102236,
        "I": 0.07242100434180862,
        "lower": 0.36835728989989536
      },
      {
        "n": 10,
        "num": 99,
        "maxT": 102,
        "even": 31,
        "S": 2.1386785363654743,
        "I": 0.06521859397835093,
        "lower": 0.40246562841127564
      },
      {
        "n": 11,
        "num": 186,
        "maxT": 178,
        "even": 186,
        "S": 2.7439408589194825,
        "I": 0.06125283873528478,
        "lower": 0.46732488287965845
      },
      {
        "n": 12,
        "num": 335,
        "maxT": 267,
        "even": 111,
        "S": 3.392935906887026,
        "I": 0.05608401031578167,
        "lower": 0.520191352536261
      },
      {
        "n": 13,
        "num": 630,
        "maxT": 466,
        "even": 630,
        "S": 4.361820554550382,
        "I": 0.052980499168805276,
        "lower": 0.6046042985323837
      },
      {
        "n": 14,
        "num": 1161,
        "maxT": 699,
        "even": 381,
        "S": 5.497981801366349,
        "I": 0.04926041022961009,
        "lower": 0.6886130686373124
      },
      {
        "n": 15,
        "num": 2182,
        "maxT": 1220,
        "even": 2182,
        "S": 7.067084677694968,
        "I": 0.04668363888136766,
        "lower": 0.7998529425204283
      },
      {
        "n": 16,
        "num": 4080,
        "maxT": 1830,
        "even": 1360,
        "S": 9.023215496671353,
        "I": 0.04387078284999403,
        "lower": 0.9243318617210365
      },
      {
        "n": 17,
        "num": 7710,
        "maxT": 3194,
        "even": 7710,
        "S": 11.653946559752825,
        "I": 0.04177815210887782,
        "lower": 1.0795294588898057
      },
      {
        "n": 18,
        "num": 14532,
        "maxT": 4791,
        "even": 4823,
        "S": 14.994679376892162,
        "I": 0.039536362630685606,
        "lower": 1.2575285942611303
      },
      {
        "n": 19,
        "num": 27594,
        "maxT": 8362,
        "even": 27594,
        "S": 19.451751728089576,
        "I": 0.037805804419699114,
        "lower": 1.4757727930416566
      },
      {
        "n": 20,
        "num": 52377,
        "maxT": 12543,
        "even": 17459,
        "S": 25.200808854900963,
        "I": 0.035996765100820234,
        "lower": 1.7312421573641266
      }
    ],
    "rows": [
      {
        "cut": 12,
        "unique": 163,
        "paths": 745,
        "W": [
          745,
          15.924626508914391,
          1.126986990157051
        ],
        "summaries": [
          {
            "B": 128,
            "diffs": [
              0.013439603186719204,
              0.057425428438314066,
              0.22119259728125273,
              0.00613049121928258,
              0.16924734492189197,
              -0.1496401688746736
            ],
            "coh": 0.0016952464014065517,
            "scrambled": [
              0.06467244429109993,
              0.07815151084879512,
              0.06322056721328037
            ],
            "dcPower": 3.9168066182199244,
            "dcScrambled": [
              1.1663874221112265,
              1.4096707731697362,
              1.0481644418182776
            ],
            "binLower": 0.10748593432658046
          },
          {
            "B": 512,
            "diffs": [
              0.056247976087135665,
              0.02842859245107724,
              0.018184624233079705,
              -0.16933541162884058,
              0.10731537790470029,
              -0.089058273221711
            ],
            "coh": 0.0004204945183485912,
            "scrambled": [
              0.08315037402258013,
              0.10662252470852228,
              0.08924956505675616
            ],
            "dcPower": 3.903725166595459,
            "dcScrambled": [
              1.1659059268428342,
              1.4099039283383024,
              1.0480230022122943
            ],
            "binLower": 0.02688087592124024
          },
          {
            "B": 2048,
            "diffs": [
              0.30959160004897635,
              0.31697736534807136,
              0.23591630741200267,
              0.37763581835318616,
              0.09951943363267265,
              0.199629200819373
            ],
            "coh": 0.00011117451128347314,
            "scrambled": [
              0.12599895833595634,
              0.15708542087361835,
              0.13286041308866461
            ],
            "dcPower": 3.9037251158260933,
            "dcScrambled": [
              1.1659059085072025,
              1.40990391429536,
              1.0480229956741967
            ],
            "binLower": 0.006720806258032712
          }
        ]
      },
      {
        "cut": 16,
        "unique": 1020,
        "paths": 8798,
        "W": [
          8798,
          41.87472903919741,
          1.319782321286834
        ],
        "summaries": [
          {
            "B": 128,
            "diffs": [
              0.0009759240909175839,
              0.001995809947733352,
              0.18523369418998983,
              0.12123249404465597,
              0.035937356136673274,
              -0.07506234828156151
            ],
            "coh": 0.0015225475843607633,
            "scrambled": [
              0.013221008306795014,
              0.013189049404876821,
              0.01260485822156379
            ],
            "dcPower": 8.132547247888617,
            "dcScrambled": [
              1.3001405386715088,
              1.6155255970720102,
              1.2713979345201392
            ],
            "binLower": 0.5527792229271389
          },
          {
            "B": 512,
            "diffs": [
              -0.014400624893767798,
              -0.05520187624882232,
              -0.044484155945411316,
              -0.2932810782672337,
              0.02140531015547975,
              0.08470089195283757
            ],
            "coh": 0.0004085469479715975,
            "scrambled": [
              0.01916313545419896,
              0.02412412168850453,
              0.018960931043824583
            ],
            "dcPower": 6.964916782972491,
            "dcScrambled": [
              1.3008541336156083,
              1.618926552838374,
              1.2683464595659848
            ],
            "binLower": 0.13824869685581895
          },
          {
            "B": 2048,
            "diffs": [
              -0.08232545886393565,
              -0.03681823633387786,
              0.10139329018073184,
              0.032350426482021084,
              0.022145295975920624,
              0.36133787533646833
            ],
            "coh": 0.00012118736697692222,
            "scrambled": [
              0.0292971921675331,
              0.03542817350114662,
              0.03132283591898363
            ],
            "dcPower": 6.930588241183515,
            "dcScrambled": [
              1.3011166396604692,
              1.6189721643973127,
              1.2680515422816658
            ],
            "binLower": 0.03456442069911651
          }
        ]
      },
      {
        "cut": 20,
        "unique": 6364,
        "paths": 111011,
        "W": [
          111011,
          113.17591555883305,
          1.4748994055469045
        ],
        "summaries": [
          {
            "B": 128,
            "diffs": [
              -0.00006971105155317745,
              0.0007326896149350208,
              0.18195078834562756,
              0.11737119849339842,
              0.15329558374972807,
              0.1004066268625994
            ],
            "coh": 0.0014424474961229673,
            "scrambled": [
              0.002009296888870723,
              0.002185944458569816,
              0.001763555043294378
            ],
            "dcPower": 29.52958205073848,
            "dcScrambled": [
              1.4329138713180045,
              1.78705458511408,
              1.3599498110652297
            ],
            "binLower": 3.2156136392425023
          },
          {
            "B": 512,
            "diffs": [
              0.0000648859554742654,
              -0.013448994954301534,
              -0.020556140202023176,
              -0.10913352090414694,
              -0.1751664032055053,
              -0.02902911174871098
            ],
            "coh": 0.0003682656312251563,
            "scrambled": [
              0.003145576582943357,
              0.004317416533185009,
              0.002892486407750885
            ],
            "dcPower": 14.52785651331345,
            "dcScrambled": [
              1.4254217970797347,
              1.7913369526200265,
              1.3548518266036034
            ],
            "binLower": 0.8039034098106256
          },
          {
            "B": 2048,
            "diffs": [
              -0.008488796838820862,
              -0.05234032154291023,
              0.10800835645979705,
              0.12275263214474025,
              -0.06322757056854311,
              0.0710828776090679
            ],
            "coh": 0.00010367703034022934,
            "scrambled": [
              0.005729945828938321,
              0.006634401142373747,
              0.005347552416122433
            ],
            "dcPower": 12.379102022137568,
            "dcScrambled": [
              1.4255427069073505,
              1.7914790381396843,
              1.3554878089782871
            ],
            "binLower": 0.20098625116184315
          }
        ]
      }
    ],
    "receiverCheck": 6.938893903907228e-16
  },
  {
    "a": 1,
    "b": 2,
    "totals": [
      {
        "n": 2,
        "num": 1,
        "maxT": 4,
        "even": 1,
        "S": 0.2886751345948129,
        "I": 0.08333333333333336,
        "lower": 0.08578643762690495
      },
      {
        "n": 3,
        "num": 2,
        "maxT": 6,
        "even": 2,
        "S": 0.35355339059327373,
        "I": 0.062499999999999986,
        "lower": 0.07106781186547526
      },
      {
        "n": 4,
        "num": 3,
        "maxT": 10,
        "even": 3,
        "S": 0.3602609623631269,
        "I": 0.04375,
        "lower": 0.04415587728428913
      },
      {
        "n": 5,
        "num": 6,
        "maxT": 22,
        "even": 6,
        "S": 0.4397488054468657,
        "I": 0.03541666666666667,
        "lower": 0.03657992645926925
      },
      {
        "n": 6,
        "num": 9,
        "maxT": 36,
        "even": 9,
        "S": 0.4535429394692252,
        "I": 0.026841097284208738,
        "lower": 0.022727852475059634
      },
      {
        "n": 7,
        "num": 18,
        "maxT": 82,
        "even": 18,
        "S": 0.5479652335477523,
        "I": 0.022390803640803644,
        "lower": 0.018828369477569235
      },
      {
        "n": 8,
        "num": 30,
        "maxT": 134,
        "even": 30,
        "S": 0.5948816602824063,
        "I": 0.018044953390653172,
        "lower": 0.01299827665830134
      },
      {
        "n": 9,
        "num": 56,
        "maxT": 306,
        "even": 56,
        "S": 0.6964910411216718,
        "I": 0.015288829898820678,
        "lower": 0.010050249961445955
      },
      {
        "n": 10,
        "num": 99,
        "maxT": 500,
        "even": 99,
        "S": 0.7800094965626789,
        "I": 0.012796111717237595,
        "lower": 0.007359500608710508
      },
      {
        "n": 11,
        "num": 186,
        "maxT": 1142,
        "even": 186,
        "S": 0.9138690332093862,
        "I": 0.011053544525291776,
        "lower": 0.00572730629679086
      },
      {
        "n": 12,
        "num": 335,
        "maxT": 1866,
        "even": 335,
        "S": 1.0362453216191172,
        "I": 0.009476366735665799,
        "lower": 0.004272741189454442
      },
      {
        "n": 13,
        "num": 630,
        "maxT": 4262,
        "even": 630,
        "S": 1.2154783910012708,
        "I": 0.00831409530334921,
        "lower": 0.0033283320298052935
      },
      {
        "n": 14,
        "num": 1161,
        "maxT": 6964,
        "even": 1161,
        "S": 1.3989250383312581,
        "I": 0.007265198211961366,
        "lower": 0.0025406370631510023
      },
      {
        "n": 15,
        "num": 2182,
        "maxT": 15906,
        "even": 2182,
        "S": 1.6404540048967347,
        "I": 0.006452566260949606,
        "lower": 0.001977832324771335
      },
      {
        "n": 16,
        "num": 4080,
        "maxT": 25990,
        "even": 4080,
        "S": 1.9079087223011983,
        "I": 0.005721568457289977,
        "lower": 0.0015318604445107222
      }
    ],
    "rows": [
      {
        "cut": 12,
        "unique": 197,
        "paths": 745,
        "W": [
          745,
          6.465243018810316,
          0.3408917071926814
        ],
        "summaries": [
          {
            "B": 128,
            "diffs": [
              -0.023372713037476227,
              0.020079604644919848,
              0.22975389914747857,
              0.0928439247529744,
              0.2551408173022781,
              0.04778553451944257
            ],
            "coh": 0.0015634637828674475,
            "scrambled": [
              0.14596970481614832,
              0.13942509542759263,
              0.10615415489434354
            ],
            "dcPower": 0.8901792757041818,
            "dcScrambled": [
              0.36758056116923193,
              0.48760902748326906,
              0.27947554811796704
            ],
            "binLower": 0.01314287082392667
          },
          {
            "B": 512,
            "diffs": [
              -0.10795501980066274,
              -0.16329629453567823,
              0.024018262486769096,
              -0.18155908811820692,
              -0.18679809828766822,
              -0.007366506481227608
            ],
            "coh": 0.00037767623864085395,
            "scrambled": [
              0.11061908573457065,
              0.15854977998932993,
              0.09482508125507658
            ],
            "dcPower": 0.8876176345113487,
            "dcScrambled": [
              0.3676745589515481,
              0.48756179971196717,
              0.2795559971384384
            ],
            "binLower": 0.0032869956980882335
          },
          {
            "B": 2048,
            "diffs": [
              -0.24716725225728783,
              -0.0914759294101698,
              0.01451278838381976,
              -0.05238955671012656,
              0.001507246822001979,
              -0.0697302983788024
            ],
            "coh": 0.00009313095438869111,
            "scrambled": [
              0.10043391793398024,
              0.16766881735457292,
              0.09633087719915724
            ],
            "dcPower": 0.8876031801363294,
            "dcScrambled": [
              0.36767293692757574,
              0.48756191564841944,
              0.27955674660965946
            ],
            "binLower": 0.0008218021983583321
          }
        ]
      },
      {
        "cut": 16,
        "unique": 1672,
        "paths": 8798,
        "W": [
          8798,
          12.62800917534082,
          0.36864513542623184
        ],
        "summaries": [
          {
            "B": 128,
            "diffs": [
              0.001082311597761492,
              -0.003997713577087093,
              0.1727381128765345,
              0.15367704673922714,
              0.3219137937546016,
              -0.011606538886407239
            ],
            "coh": 0.0012644030539327219,
            "scrambled": [
              0.04979175266846625,
              0.05011531060690255,
              0.040484844402025925
            ],
            "dcPower": 1.1938760349962871,
            "dcScrambled": [
              0.37847607696863883,
              0.5084802438646256,
              0.31668867175242166
            ],
            "binLower": 0.03715766102280804
          },
          {
            "B": 512,
            "diffs": [
              -0.0003708640839488848,
              -0.06539531470804545,
              0.115084562022357,
              -0.2375488570525022,
              0.07295872701197023,
              -0.13405285877841677
            ],
            "coh": 0.0003380504872559153,
            "scrambled": [
              0.03560107321461419,
              0.06618914946792757,
              0.03961888498398912
            ],
            "dcPower": 1.1380622144260186,
            "dcScrambled": [
              0.3787285101918346,
              0.5085753188354003,
              0.3166394495808888
            ],
            "binLower": 0.00929119996564547
          },
          {
            "B": 2048,
            "diffs": [
              -0.027232063772937656,
              -0.025978675587381206,
              0.11696128957056964,
              -0.04258185295607763,
              0.2992696576593714,
              -0.25525114038411356
            ],
            "coh": 0.00010028541221077068,
            "scrambled": [
              0.0323956316139108,
              0.06482512211921003,
              0.0454325854328624
            ],
            "dcPower": 1.1340203015343653,
            "dcScrambled": [
              0.37873487117222815,
              0.5085335474133963,
              0.31663467640605164
            ],
            "binLower": 0.0023229115625719135
          }
        ]
      }
    ],
    "receiverCheck": 6.938893903907228e-16
  }
]
~~~

## Limitations and resume
No ray-equation propagation, unitary scattering solution, absolute source/detector calibration, lab measurement, asymptotic signed phase control, or independent audit. The population weights and symbolic geometry are investigator-selected. The zero-centered Gaussian is a mathematical receiver and not an assertion of ray validity near DC. No evidence of a new fundamental law; no decisive broad falsification of RH-as-physics. Do not spend further cycles on equal-phase positive-weight sweeps. Next distinct question for manager audit: can a genuinely unitary return operator with independently derived escape or phase signs replace these isolated-orbit weights, and does its measured coherent spectrum differ from generic controls? Check manager's active lane first. Keep prior evidence/schedules unchanged.
