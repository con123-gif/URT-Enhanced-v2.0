# AS95 — lossless branching wavefront: conservation versus half-exponent — 2026-12-05

Manager handoff, arithmetic spectrum lane; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite graph calculation. AS94 (c8c39a14aeb6b898dbd8ea3190b1c583b43b1619) found no robust wavelength in reciprocal scalar fields. New physical hypothesis: local reciprocal wave scattering and exponentially growing accessible channels generate a universal half exponent relative to the logarithm of channel count, independently of impedance and initial preparation. No primes, golden angle, zeta frequencies or RH in dynamics. Distinguish log channel count from logarithmic physical time. Model is an ideal passive transmission-line tree with identical wave speed, junctions obey voltage continuity and current conservation, matched open leads at source and leaves. This is not an autonomous evolving geometry. Wave amplitudes are power-normalized (sqrt watts for continuous wave, or normalized sqrt pulse energy for equal-duration bins); characteristic admittance Y in siemens, here relative to root Y. Delays in units of a positive time step; angular frequency times time step dimensionless.

At a junction with incident a_j and outgoing b_j, physical voltage is (a_j+b_j)/sqrt(Y_j); total current into junction is sum sqrt(Y_j)(a_j-b_j)=0. Thus b=S a with S=2uu^T/(u^T u)-I, u_j=sqrt(Y_j). S real symmetric orthogonal, so local power conserved and reciprocity exact. Each link delays by a positive integer; in-flight energy plus outgoing source and leaf energies conserved. Excite unit impulse at source. First arrival at a leaf follows its unique shortest path; longer paths have positive additional delay. For a regular b-ary depth d tree with equal admittance at every port, first arrival amplitude is (2/(b+1))^d, N=b^d and direct energy D=(4b/(b+1)^2)^d. Therefore the amplitude exponent relative to log N is log((b+1)/2)/log b > 1/2 for b>1 although scattering is lossless. Missing direct energy is returned or delayed, not necessarily dissipated. For parent Y=sum child Y, reflection from parent vanishes; first-arrival leaf powers multiply local ratios Ychild/Yparent. With identical leaf admittances the powers are exactly 1/N, independent of tree shape or delays. For unequal matched splits, sum powers is still one, RMS amplitude is N^(-1/2), but unweighted geometric-mean amplitude exponent is >=1/2 by Jensen, strict unless leaf weights uniform. More generally D<=1 gives RMS <=N^(-1/2), equality only if all energy exits in first arrivals. This is an exact scoped obstruction to conservation alone selecting a per-path half exponent, not RH or a new law. Half exponent is a normalization bound and impedance matching is an additional physical condition. Comb geometry N=d+1 is polynomial channel-growth control, matched result survives. Random positive impedance and delay controls distinguish geometry-specific phase interference from normalization. No arithmetic statistics tested since no arithmetic spectral generator was produced.

Method: finite graph discrete characteristic propagation, exact per-junction scattering each step, 512 time bins. 129 frequency samples of truncated source reflection impulse transform; these are not exact resonances, especially if tail large. Matched network has no source reflection, not a zeta spectrum. Input is root-only single pulse; all junction coefficients fixed from admittances. In the comb, equal leaf weight matching derives from subtree counts; randomMatched draws local positive weights and explicitly matches impedance, not a spontaneous mechanism. RandomMismatch uses independent child admittances and retains each edge's admittance at both ends. Tests check direct-path formula, conservation, exact matched predictions and regular mismatch formula. Random generator and chosen b,d, impedance ranges, time horizon and delay distributions are investigator-selected, no empirical calibration. No losses/dispersion, finite tree, time-bin quantization, no physical backreaction, no laboratory or independent CI confirmation. Preflight: root AGENTS, leading docs/RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, CI summary, arithmetic spectrum and manager board read; auxiliary archive/registry not comprehensively reviewed. Dedicated user directive supersedes Cathedral queue. One append-only checkpoint; previous evidence, protected files and schedules unchanged. Source context for standard lossless reciprocal transmission-line scattering: https://qucs.github.io/tech/node61.html ; derivation above is independent.

## Executed summary (JavaScript sandbox)
```json
{
  "runs": 66,
  "maxClosure": 8.235634396669311e-13,
  "maxVertex": 3.3306690738754696e-16,
  "maxDirectErr": 2.7755575615628914e-16,
  "maxTail": 0.000034501326442559765,
  "matched": [
    {
      "b": 2,
      "d": 4,
      "comb": false,
      "N": 16,
      "D": 1.0000000000000002,
      "alphaTypical": 0.5
    },
    {
      "b": 2,
      "d": 7,
      "comb": false,
      "N": 128,
      "D": 1.0000000000000002,
      "alphaTypical": 0.5
    },
    {
      "b": 2,
      "d": 10,
      "comb": false,
      "N": 1024,
      "D": 1.0000000000000002,
      "alphaTypical": 0.4999999999999943
    },
    {
      "b": 3,
      "d": 3,
      "comb": false,
      "N": 27,
      "D": 1.0000000000000007,
      "alphaTypical": 0.4999999999999997
    },
    {
      "b": 3,
      "d": 5,
      "comb": false,
      "N": 243,
      "D": 0.9999999999999968,
      "alphaTypical": 0.5000000000000022
    },
    {
      "b": 3,
      "d": 7,
      "comb": false,
      "N": 2187,
      "D": 1.000000000000035,
      "alphaTypical": 0.5000000000000134
    },
    {
      "b": 2,
      "d": 7,
      "comb": true,
      "N": 8,
      "D": 0.9999999999999998,
      "alphaTypical": 0.5000000000000001
    },
    {
      "b": 2,
      "d": 31,
      "comb": true,
      "N": 32,
      "D": 1.0000000000000002,
      "alphaTypical": 0.49999999999999967
    },
    {
      "b": 2,
      "d": 127,
      "comb": true,
      "N": 128,
      "D": 1,
      "alphaTypical": 0.5
    }
  ],
  "equal": [
    {
      "b": 2,
      "d": 4,
      "D": 0.6242950769699738,
      "alphaRMS": 0.5849625007211563,
      "rootEnergy": 0.2941176470588237,
      "leafEnergy": 0.7058823529411742,
      "maxReflect": 0.7785467128027679,
      "minReflect": 9.89508728371812e-33
    },
    {
      "b": 2,
      "d": 7,
      "D": 0.43846238602006354,
      "alphaRMS": 0.5849625007211564,
      "rootEnergy": 0.3281653746770024,
      "leafEnergy": 0.671834625323058,
      "maxReflect": 0.9692326182320784,
      "minReflect": 0.0006637432713936949
    },
    {
      "b": 2,
      "d": 10,
      "D": 0.30794614765744216,
      "alphaRMS": 0.5849625007211553,
      "rootEnergy": 0.33268292682926853,
      "leafEnergy": 0.6673170731707811,
      "maxReflect": 0.9961013682310176,
      "minReflect": 1.2470617837686369e-24
    },
    {
      "b": 3,
      "d": 3,
      "D": 0.421875,
      "alphaRMS": 0.6309297535714574,
      "rootEnergy": 0.46428571428571425,
      "leafEnergy": 0.5357142857142838,
      "maxReflect": 0.8622448979591837,
      "minReflect": 0.00020910302205014083
    },
    {
      "b": 3,
      "d": 5,
      "D": 0.2373046875,
      "alphaRMS": 0.6309297535714574,
      "rootEnergy": 0.49590163934426246,
      "leafEnergy": 0.5040983606557298,
      "maxReflect": 0.9836737436173065,
      "minReflect": 0.000011081880791254391
    },
    {
      "b": 3,
      "d": 7,
      "D": 0.13348388671875,
      "alphaRMS": 0.6309297535714574,
      "rootEnergy": 0.49954296160877515,
      "leafEnergy": 0.5004570383904012,
      "maxReflect": 0.99817268197154,
      "minReflect": 0.0001369516849981886
    }
  ],
  "randomMatchedTypicalRange": [
    0.5172274430195553,
    0.5412781898200054
  ],
  "randomMismatchRMSRange": [
    0.5926550515781961,
    0.6414551650099521
  ]
}
```

## Full reproducible code (Node.js)
```js
function experiment(){
  function rng(seed){return ()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296}}
  function run({b,d,kind,seed=1,jitter=false,comb=false}){
    const rand=rng(seed), nodes=[], ports=[], leaves=[];
    function port(y,link=-1,delay=1){let i=ports.length;ports.push({y,link,delay});return i}
    const src=port(1); 
    function build(level,inPort,Y,arrival,amp){
      const children=Array.from({length:b},(_,j)=>comb?(level<d-1&&j===b-1):level<d-1);
      // Root admittance for uniform-leaf matched comb is subtree count; elsewhere use recursive fractions.
      const counts=children.map(x=>x?(comb?(d-level):b**(d-level-1)):1);
      const w=counts.map(x=>kind==="randomMatched"?(.2+rand()):x);
      let ys;
      if(kind==="matched"||kind==="randomMatched"){const s=w.reduce((a,v)=>a+v,0);ys=w.map(v=>Y*v/s)}
      else if(kind==="equal")ys=w.map(()=>1);
      else ys=w.map(()=>Math.exp(1.4*(rand()-.5)));
      const outgoing=ys.map(y=>port(y)), ids=[inPort,...outgoing], u=ids.map(i=>Math.sqrt(ports[i].y)), sum=u.reduce((a,v)=>a+v*v,0);
      nodes.push({ids,u,sum});
      for(let j=0;j<b;j++){
        const a=amp*2*Math.sqrt(Y*ys[j])/sum, p=outgoing[j];
        if(children[j]){
          const delay=jitter?1+Math.floor(3*rand()):1, q=port(ys[j],p,delay);ports[p].link=q;ports[p].delay=delay;
          build(level+1,q,ys[j],arrival+delay,a);
        }else leaves.push({p,arrival,amp:a});
      }
    }
    build(0,src,1,0,1);
    const n=ports.length, steps=512, ring=Array.from({length:4},()=>new Float64Array(n)), leafIdx=new Int32Array(n).fill(-1);
    leaves.forEach((v,i)=>leafIdx[v.p]=i);
    const direct=new Float64Array(leaves.length), cumulative=new Float64Array(leaves.length), echo=new Float64Array(steps);
    ring[0][src]=1;
    let maxClosure=0, rootEnergy=0, leafEnergy=0, maxVertex=0;
    for(let t=0;t<steps;t++){
      const a=ring[t%4];
      for(const {ids,u,sum} of nodes){
        let dot=0,ei=0,eo=0;for(let j=0;j<ids.length;j++){const v=a[ids[j]];dot+=u[j]*v;ei+=v*v}
        for(let j=0;j<ids.length;j++){
          const i=ids[j],v=2*u[j]*dot/sum-a[i],p=ports[i];eo+=v*v;
          if(p.link>=0)ring[(t+p.delay)%4][p.link]+=v;
          else if(i===src){echo[t]=v;rootEnergy+=v*v}
          else {const k=leafIdx[i];if(k<0)throw Error("unmapped port");cumulative[k]+=v*v;leafEnergy+=v*v;if(t===leaves[k].arrival)direct[k]=v;}
        }
        maxVertex=Math.max(maxVertex,Math.abs(ei-eo));
      }
      a.fill(0);
      let inFlight=0;for(const rr of ring)for(const v of rr)inFlight+=v*v;
      maxClosure=Math.max(maxClosure,Math.abs(1-rootEnergy-leafEnergy-inFlight));
    }
    const N=leaves.length, D=direct.reduce((a,v)=>a+v*v,0), expected=leaves.reduce((a,v)=>a+v.amp*v.amp,0);
    const alphaRMS=-Math.log(Math.sqrt(D/N))/Math.log(N),alphaTypical=-direct.reduce((a,v)=>a+Math.log(Math.abs(v)),0)/N/Math.log(N);
    const maxDirectErr=Math.max(...leaves.map((v,i)=>Math.abs(v.amp-direct[i])));
    let minReflect=Infinity,maxReflect=0;
    for(let k=0;k<=128;k++){const f=Math.PI*k/128;let x=0,y=0;for(let t=0;t<steps;t++){x+=echo[t]*Math.cos(f*t);y+=echo[t]*Math.sin(f*t)}const R=x*x+y*y;minReflect=Math.min(minReflect,R);maxReflect=Math.max(maxReflect,R)}
    const result={b,d,kind,seed,jitter,comb,N,D,expected,alphaRMS,alphaTypical,rootEnergy,leafEnergy,tail:1-rootEnergy-leafEnergy,maxClosure,maxVertex,maxDirectErr,minReflect,maxReflect,arrivalRange:[Math.min(...leaves.map(x=>x.arrival)),Math.max(...leaves.map(x=>x.arrival))]};
    if(maxClosure>1e-10||maxVertex>1e-12||maxDirectErr>1e-12||Math.abs(D-expected)>1e-12)throw Error(JSON.stringify(result));
    if(kind==="matched"&&(Math.abs(D-1)>1e-12||Math.abs(alphaTypical-.5)>1e-12||rootEnergy>1e-20))throw Error("matched");
    if(kind==="randomMatched"&&(Math.abs(D-1)>1e-12||alphaTypical<.5-1e-12||rootEnergy>1e-20))throw Error("random matched");
    if(kind==="equal"&&!comb&&Math.abs(D-(4*b/(1+b)**2)**d)>1e-12)throw Error("uniform mismatch");
    return result;
  }
  const runs=[];
  for(const [b,depths] of [[2,[4,7,10]],[3,[3,5,7]]])for(const d of depths){
    for(const kind of ["matched","equal","randomMatched","randomMismatch"])runs.push(run({b,d,kind}));
    runs.push(run({b,d,kind:"equal",jitter:true,seed:31}));
    for(const kind of ["randomMatched","randomMismatch"])for(const seed of [2,3])runs.push(run({b,d,kind,seed,jitter:true}));
  }
  for(const d of [7,31,127])for(const kind of ["matched","equal","randomMatched","randomMismatch"])runs.push(run({b:2,d,kind,comb:true,seed:9}));
  return runs;
}
console.log(JSON.stringify(experiment(),null,2));
```

## Full executed results
```json
[
  {
    "b": 2,
    "d": 4,
    "kind": "matched",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 16,
    "D": 1.0000000000000002,
    "expected": 1.0000000000000002,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5,
    "rootEnergy": 2.4651903288156624e-32,
    "leafEnergy": 1.0000000000000002,
    "tail": -2.220446049250313e-16,
    "maxClosure": 4.440892098500626e-16,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 0,
    "minReflect": 2.4651903288156616e-32,
    "maxReflect": 2.465190328815663e-32,
    "arrivalRange": [
      3,
      3
    ]
  },
  {
    "b": 2,
    "d": 4,
    "kind": "equal",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 16,
    "D": 0.6242950769699738,
    "expected": 0.6242950769699738,
    "alphaRMS": 0.5849625007211563,
    "alphaTypical": 0.5849625007211564,
    "rootEnergy": 0.2941176470588237,
    "leafEnergy": 0.7058823529411742,
    "tail": 2.1094237467877974e-15,
    "maxClosure": 2.917007989082857e-15,
    "maxVertex": 1.3877787807814457e-17,
    "maxDirectErr": 0,
    "minReflect": 9.89508728371812e-33,
    "maxReflect": 0.7785467128027679,
    "arrivalRange": [
      3,
      3
    ]
  },
  {
    "b": 2,
    "d": 4,
    "kind": "randomMatched",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 16,
    "D": 1,
    "expected": 0.9999999999999998,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5287658971229714,
    "rootEnergy": 5.862569221462996e-35,
    "leafEnergy": 1,
    "tail": 0,
    "maxClosure": 2.220446049250313e-16,
    "maxVertex": 1.1102230246251565e-16,
    "maxDirectErr": 1.1102230246251565e-16,
    "minReflect": 2.935077152103177e-35,
    "maxReflect": 8.790061290822826e-35,
    "arrivalRange": [
      3,
      3
    ]
  },
  {
    "b": 2,
    "d": 4,
    "kind": "randomMismatch",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 16,
    "D": 0.5714619622617082,
    "expected": 0.5714619622617083,
    "alphaRMS": 0.6009088277673947,
    "alphaTypical": 0.6373620826947738,
    "rootEnergy": 0.3263069700165802,
    "leafEnergy": 0.6736930299834175,
    "tail": 2.3314683517128287e-15,
    "maxClosure": 2.3314683517128264e-15,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 1.1102230246251565e-16,
    "minReflect": 0.04678892993479769,
    "maxReflect": 0.7826228918541271,
    "arrivalRange": [
      3,
      3
    ]
  },
  {
    "b": 2,
    "d": 4,
    "kind": "equal",
    "seed": 31,
    "jitter": true,
    "comb": false,
    "N": 16,
    "D": 0.6242950769699738,
    "expected": 0.6242950769699738,
    "alphaRMS": 0.5849625007211563,
    "alphaTypical": 0.5849625007211564,
    "rootEnergy": 0.24613774092059104,
    "leafEnergy": 0.7538622590794029,
    "tail": 6.106226635438361e-15,
    "maxClosure": 6.106226635436819e-15,
    "maxVertex": 1.3877787807814457e-17,
    "maxDirectErr": 0,
    "minReflect": 0.009406170521157917,
    "maxReflect": 0.7785467128027573,
    "arrivalRange": [
      3,
      7
    ]
  },
  {
    "b": 2,
    "d": 4,
    "kind": "randomMatched",
    "seed": 2,
    "jitter": true,
    "comb": false,
    "N": 16,
    "D": 1.0000000000000002,
    "expected": 1.0000000000000002,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5172274430195553,
    "rootEnergy": 3.49850812002866e-32,
    "leafEnergy": 1.0000000000000002,
    "tail": -2.220446049250313e-16,
    "maxClosure": 2.2204460492503136e-16,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 8.326672684688674e-17,
    "minReflect": 3.312136785382274e-33,
    "maxReflect": 5.875351446969554e-32,
    "arrivalRange": [
      3,
      7
    ]
  },
  {
    "b": 2,
    "d": 4,
    "kind": "randomMatched",
    "seed": 3,
    "jitter": true,
    "comb": false,
    "N": 16,
    "D": 1.0000000000000002,
    "expected": 0.9999999999999996,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5301487705709467,
    "rootEnergy": 1.7725188991041084e-32,
    "leafEnergy": 1,
    "tail": 0,
    "maxClosure": 1.1102230246251565e-16,
    "maxVertex": 1.1102230246251565e-16,
    "maxDirectErr": 2.7755575615628914e-16,
    "minReflect": 1.0195263346484307e-33,
    "maxReflect": 4.563809343226293e-32,
    "arrivalRange": [
      6,
      9
    ]
  },
  {
    "b": 2,
    "d": 4,
    "kind": "randomMismatch",
    "seed": 2,
    "jitter": true,
    "comb": false,
    "N": 16,
    "D": 0.4862286926833513,
    "expected": 0.4862286926833512,
    "alphaRMS": 0.6300366330750682,
    "alphaTypical": 0.653366464943184,
    "rootEnergy": 0.23177721459598016,
    "leafEnergy": 0.7682227854040129,
    "tail": 6.8833827526759706e-15,
    "maxClosure": 6.234018296190661e-15,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 5.551115123125783e-17,
    "minReflect": 0.0004755821176725228,
    "maxReflect": 0.8289281495524939,
    "arrivalRange": [
      3,
      7
    ]
  },
  {
    "b": 2,
    "d": 4,
    "kind": "randomMismatch",
    "seed": 3,
    "jitter": true,
    "comb": false,
    "N": 16,
    "D": 0.5982247843328995,
    "expected": 0.5982247843328995,
    "alphaRMS": 0.5926550515781961,
    "alphaTypical": 0.6299165163350429,
    "rootEnergy": 0.1939718951804288,
    "leafEnergy": 0.8060281048195695,
    "tail": 1.6653345369377348e-15,
    "maxClosure": 3.943240623003547e-15,
    "maxVertex": 1.1102230246251565e-16,
    "maxDirectErr": 1.1102230246251565e-16,
    "minReflect": 0.0009714365560648384,
    "maxReflect": 0.7437390107336714,
    "arrivalRange": [
      6,
      9
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "matched",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 128,
    "D": 1.0000000000000002,
    "expected": 1.0000000000000002,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5,
    "rootEnergy": 2.4651903288156624e-32,
    "leafEnergy": 1.0000000000000002,
    "tail": -2.220446049250313e-16,
    "maxClosure": 4.440892098500626e-16,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 0,
    "minReflect": 2.4651903288156616e-32,
    "maxReflect": 2.465190328815663e-32,
    "arrivalRange": [
      6,
      6
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "equal",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 128,
    "D": 0.43846238602006354,
    "expected": 0.43846238602006354,
    "alphaRMS": 0.5849625007211564,
    "alphaTypical": 0.5849625007211577,
    "rootEnergy": 0.3281653746770024,
    "leafEnergy": 0.671834625323058,
    "tail": -6.039613253960852e-14,
    "maxClosure": 6.93442114834915e-14,
    "maxVertex": 1.3877787807814457e-17,
    "maxDirectErr": 0,
    "minReflect": 0.0006637432713936949,
    "maxReflect": 0.9692326182320784,
    "arrivalRange": [
      6,
      6
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "randomMatched",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 128,
    "D": 0.9999999999999994,
    "expected": 0.9999999999999997,
    "alphaRMS": 0.5000000000000001,
    "alphaTypical": 0.5266499895388002,
    "rootEnergy": 5.888360810437982e-32,
    "leafEnergy": 0.9999999999999994,
    "tail": 5.551115123125783e-16,
    "maxClosure": 5.551115123125783e-16,
    "maxVertex": 1.1102230246251565e-16,
    "maxDirectErr": 5.551115123125783e-17,
    "minReflect": 5.024940459783694e-33,
    "maxReflect": 1.0761481329298563e-31,
    "arrivalRange": [
      6,
      6
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "randomMismatch",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 128,
    "D": 0.3423150065096783,
    "expected": 0.3423150065096781,
    "alphaRMS": 0.6104716825605709,
    "alphaTypical": 0.6466014835157636,
    "rootEnergy": 0.34589409226560847,
    "leafEnergy": 0.6541059070121285,
    "tail": 7.22263138186463e-10,
    "maxClosure": 5.12352119119224e-15,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 5.551115123125783e-17,
    "minReflect": 0.016441892118566764,
    "maxReflect": 0.9707183564542932,
    "arrivalRange": [
      6,
      6
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "equal",
    "seed": 31,
    "jitter": true,
    "comb": false,
    "N": 128,
    "D": 0.43846238602006354,
    "expected": 0.43846238602006354,
    "alphaRMS": 0.5849625007211564,
    "alphaTypical": 0.5849625007211577,
    "rootEnergy": 0.24694016913320552,
    "leafEnergy": 0.7530598228110629,
    "tail": 8.055731637313102e-9,
    "maxClosure": 1.458171915098924e-14,
    "maxVertex": 1.3877787807814457e-17,
    "maxDirectErr": 0,
    "minReflect": 0.001846777310935228,
    "maxReflect": 0.9692061595196471,
    "arrivalRange": [
      6,
      15
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "randomMatched",
    "seed": 2,
    "jitter": true,
    "comb": false,
    "N": 128,
    "D": 1.0000000000000002,
    "expected": 1,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5322486952029031,
    "rootEnergy": 5.161176721007194e-33,
    "leafEnergy": 1.0000000000000002,
    "tail": -2.220446049250313e-16,
    "maxClosure": 2.2204460492503136e-16,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 9.71445146547012e-17,
    "minReflect": 3.0154289883938717e-35,
    "maxReflect": 1.3366259783833026e-32,
    "arrivalRange": [
      8,
      14
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "randomMatched",
    "seed": 3,
    "jitter": true,
    "comb": false,
    "N": 128,
    "D": 0.9999999999999999,
    "expected": 1.0000000000000002,
    "alphaRMS": 0.5000000000000001,
    "alphaTypical": 0.5259585312559987,
    "rootEnergy": 1.1288697455043014e-32,
    "leafEnergy": 0.9999999999999998,
    "tail": 2.220446049250313e-16,
    "maxClosure": 3.3306690738754696e-16,
    "maxVertex": 5.551115123125783e-17,
    "maxDirectErr": 8.326672684688674e-17,
    "minReflect": 5.634288639752964e-34,
    "maxReflect": 2.881445279741439e-32,
    "arrivalRange": [
      8,
      17
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "randomMismatch",
    "seed": 2,
    "jitter": true,
    "comb": false,
    "N": 128,
    "D": 0.3642318685286897,
    "expected": 0.3642318685286897,
    "alphaRMS": 0.6040764955860333,
    "alphaTypical": 0.6446431576990562,
    "rootEnergy": 0.3732797960069037,
    "leafEnergy": 0.6267201912443487,
    "tail": 1.2748747613144928e-8,
    "maxClosure": 8.124804933962832e-15,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 5.551115123125783e-17,
    "minReflect": 0.03511439572695961,
    "maxReflect": 0.9723451260075974,
    "arrivalRange": [
      8,
      14
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "randomMismatch",
    "seed": 3,
    "jitter": true,
    "comb": false,
    "N": 128,
    "D": 0.37307251386171225,
    "expected": 0.37307251386171236,
    "alphaRMS": 0.6016051443896473,
    "alphaTypical": 0.6378317104382172,
    "rootEnergy": 0.23580545387145466,
    "leafEnergy": 0.7641943375031687,
    "tail": 2.0862537664090297e-7,
    "maxClosure": 3.861810824330172e-15,
    "maxVertex": 8.326672684688674e-17,
    "maxDirectErr": 6.938893903907228e-17,
    "minReflect": 0.0020039799138132103,
    "maxReflect": 0.9711219471968923,
    "arrivalRange": [
      8,
      17
    ]
  },
  {
    "b": 2,
    "d": 10,
    "kind": "matched",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 1024,
    "D": 1.0000000000000002,
    "expected": 1.0000000000000002,
    "alphaRMS": 0.5,
    "alphaTypical": 0.4999999999999943,
    "rootEnergy": 2.4651903288156624e-32,
    "leafEnergy": 1.0000000000000002,
    "tail": -2.220446049250313e-16,
    "maxClosure": 4.440892098500626e-16,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 0,
    "minReflect": 2.4651903288156616e-32,
    "maxReflect": 2.465190328815663e-32,
    "arrivalRange": [
      9,
      9
    ]
  },
  {
    "b": 2,
    "d": 10,
    "kind": "equal",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 1024,
    "D": 0.30794614765744216,
    "expected": 0.30794614765744216,
    "alphaRMS": 0.5849625007211553,
    "alphaTypical": 0.5849625007211675,
    "rootEnergy": 0.33268292682926853,
    "leafEnergy": 0.6673170731707811,
    "tail": -4.973799150320701e-14,
    "maxClosure": 5.15683761565064e-13,
    "maxVertex": 1.3877787807814457e-17,
    "maxDirectErr": 0,
    "minReflect": 1.2470617837686369e-24,
    "maxReflect": 0.9961013682310176,
    "arrivalRange": [
      9,
      9
    ]
  },
  {
    "b": 2,
    "d": 10,
    "kind": "randomMatched",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 1024,
    "D": 1.0000000000000002,
    "expected": 1,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5320254575564324,
    "rootEnergy": 3.348840852694356e-33,
    "leafEnergy": 1.0000000000000002,
    "tail": -2.220446049250313e-16,
    "maxClosure": 3.3306690738754696e-16,
    "maxVertex": 1.1102230246251565e-16,
    "maxDirectErr": 6.938893903907228e-17,
    "minReflect": 4.0162785855004556e-35,
    "maxReflect": 9.756297372664767e-33,
    "arrivalRange": [
      9,
      9
    ]
  },
  {
    "b": 2,
    "d": 10,
    "kind": "randomMismatch",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 1024,
    "D": 0.212195466585159,
    "expected": 0.212195466585159,
    "alphaRMS": 0.6118267130262144,
    "alphaTypical": 0.6520914591915619,
    "rootEnergy": 0.3691542874830434,
    "leafEnergy": 0.630845693765378,
    "tail": 1.8751578623188436e-8,
    "maxClosure": 3.707114081349188e-14,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 2.7755575615628914e-17,
    "minReflect": 0.000004121821158025733,
    "maxReflect": 0.996343813990033,
    "arrivalRange": [
      9,
      9
    ]
  },
  {
    "b": 2,
    "d": 10,
    "kind": "equal",
    "seed": 31,
    "jitter": true,
    "comb": false,
    "N": 1024,
    "D": 0.30794614765744216,
    "expected": 0.30794614765744216,
    "alphaRMS": 0.5849625007211553,
    "alphaTypical": 0.5849625007211675,
    "rootEnergy": 0.22867896111229757,
    "leafEnergy": 0.7713209070224201,
    "tail": 1.3186528236008854e-7,
    "maxClosure": 5.806966199992184e-14,
    "maxVertex": 4.163336342344337e-17,
    "maxDirectErr": 0,
    "minReflect": 0.009405224093968285,
    "maxReflect": 0.9958346557115364,
    "arrivalRange": [
      11,
      24
    ]
  },
  {
    "b": 2,
    "d": 10,
    "kind": "randomMatched",
    "seed": 2,
    "jitter": true,
    "comb": false,
    "N": 1024,
    "D": 1.0000000000000002,
    "expected": 0.9999999999999999,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5355262978370949,
    "rootEnergy": 3.98403853838622e-32,
    "leafEnergy": 0.9999999999999998,
    "tail": 2.220446049250313e-16,
    "maxClosure": 4.996003610813204e-16,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 6.938893903907228e-17,
    "minReflect": 6.6103404015091844e-34,
    "maxReflect": 8.792437619213856e-32,
    "arrivalRange": [
      11,
      23
    ]
  },
  {
    "b": 2,
    "d": 10,
    "kind": "randomMatched",
    "seed": 3,
    "jitter": true,
    "comb": false,
    "N": 1024,
    "D": 0.9999999999999994,
    "expected": 0.9999999999999998,
    "alphaRMS": 0.5000000000000001,
    "alphaTypical": 0.5412781898200054,
    "rootEnergy": 3.3337655866887145e-32,
    "leafEnergy": 1.0000000000000022,
    "tail": -2.220446049250313e-15,
    "maxClosure": 2.22218077272629e-15,
    "maxVertex": 1.1102230246251565e-16,
    "maxDirectErr": 8.326672684688674e-17,
    "minReflect": 1.4882210252048894e-32,
    "maxReflect": 5.564139341811894e-32,
    "arrivalRange": [
      12,
      25
    ]
  },
  {
    "b": 2,
    "d": 10,
    "kind": "randomMismatch",
    "seed": 2,
    "jitter": true,
    "comb": false,
    "N": 1024,
    "D": 0.21817788197860566,
    "expected": 0.21817788197860563,
    "alphaRMS": 0.6098211620300269,
    "alphaTypical": 0.6527793912331409,
    "rootEnergy": 0.2786461389966524,
    "leafEnergy": 0.7213537893474001,
    "tail": 7.165594750890847e-8,
    "maxClosure": 1.4589891794702936e-14,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 2.7755575615628914e-17,
    "minReflect": 0.006530893051626287,
    "maxReflect": 0.996318415416364,
    "arrivalRange": [
      11,
      23
    ]
  },
  {
    "b": 2,
    "d": 10,
    "kind": "randomMismatch",
    "seed": 3,
    "jitter": true,
    "comb": false,
    "N": 1024,
    "D": 0.22947420759435058,
    "expected": 0.22947420759435067,
    "alphaRMS": 0.6061798043972373,
    "alphaTypical": 0.659278237021105,
    "rootEnergy": 0.28980302138690517,
    "leafEnergy": 0.7101966481416565,
    "tail": 3.304714383256524e-7,
    "maxClosure": 1.8171708837356825e-14,
    "maxVertex": 5.551115123125783e-17,
    "maxDirectErr": 4.163336342344337e-17,
    "minReflect": 0.0010097325278128535,
    "maxReflect": 0.9955941352373466,
    "arrivalRange": [
      12,
      25
    ]
  },
  {
    "b": 3,
    "d": 3,
    "kind": "matched",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 27,
    "D": 1.0000000000000007,
    "expected": 1.0000000000000007,
    "alphaRMS": 0.4999999999999999,
    "alphaTypical": 0.4999999999999997,
    "rootEnergy": 8.628166150854817e-32,
    "leafEnergy": 1.0000000000000007,
    "tail": -6.661338147750939e-16,
    "maxClosure": 6.661338147750939e-16,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 0,
    "minReflect": 8.849635118250986e-34,
    "maxReflect": 1.7167835950527127e-31,
    "arrivalRange": [
      2,
      2
    ]
  },
  {
    "b": 3,
    "d": 3,
    "kind": "equal",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 27,
    "D": 0.421875,
    "expected": 0.421875,
    "alphaRMS": 0.6309297535714574,
    "alphaTypical": 0.6309297535714571,
    "rootEnergy": 0.46428571428571425,
    "leafEnergy": 0.5357142857142838,
    "tail": 1.9984014443252818e-15,
    "maxClosure": 1.9984014443252818e-15,
    "maxVertex": 0,
    "maxDirectErr": 0,
    "minReflect": 0.00020910302205014083,
    "maxReflect": 0.8622448979591837,
    "arrivalRange": [
      2,
      2
    ]
  },
  {
    "b": 3,
    "d": 3,
    "kind": "randomMatched",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 27,
    "D": 1.0000000000000002,
    "expected": 1.0000000000000002,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5253511117953541,
    "rootEnergy": 3.626307232145609e-33,
    "leafEnergy": 1.0000000000000002,
    "tail": -2.220446049250313e-16,
    "maxClosure": 2.220446049250313e-16,
    "maxVertex": 5.551115123125783e-17,
    "maxDirectErr": 1.1102230246251565e-16,
    "minReflect": 1.1680297195944831e-33,
    "maxReflect": 6.084584744696734e-33,
    "arrivalRange": [
      2,
      2
    ]
  },
  {
    "b": 3,
    "d": 3,
    "kind": "randomMismatch",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 27,
    "D": 0.39359756691046877,
    "expected": 0.39359756691046877,
    "alphaRMS": 0.6414551650099521,
    "alphaTypical": 0.6716257013526697,
    "rootEnergy": 0.4671781322443227,
    "leafEnergy": 0.5328218677556721,
    "tail": 5.218048215738236e-15,
    "maxClosure": 5.218048215738236e-15,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 5.551115123125783e-17,
    "minReflect": 0.005889631702639179,
    "maxReflect": 0.8713526939029461,
    "arrivalRange": [
      2,
      2
    ]
  },
  {
    "b": 3,
    "d": 3,
    "kind": "equal",
    "seed": 31,
    "jitter": true,
    "comb": false,
    "N": 27,
    "D": 0.421875,
    "expected": 0.421875,
    "alphaRMS": 0.6309297535714574,
    "alphaTypical": 0.6309297535714571,
    "rootEnergy": 0.4346409281890909,
    "leafEnergy": 0.565359071810901,
    "tail": 8.215650382226158e-15,
    "maxClosure": 8.215650382226158e-15,
    "maxVertex": 2.6469779601696886e-23,
    "maxDirectErr": 0,
    "minReflect": 0.00047047350759772926,
    "maxReflect": 0.8622448979591829,
    "arrivalRange": [
      2,
      4
    ]
  },
  {
    "b": 3,
    "d": 3,
    "kind": "randomMatched",
    "seed": 2,
    "jitter": true,
    "comb": false,
    "N": 27,
    "D": 1.0000000000000002,
    "expected": 1.0000000000000002,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5212426854173559,
    "rootEnergy": 7.35452263951935e-33,
    "leafEnergy": 1.0000000000000002,
    "tail": -2.220446049250313e-16,
    "maxClosure": 2.2204460492503136e-16,
    "maxVertex": 5.551115123125783e-17,
    "maxDirectErr": 1.1102230246251565e-16,
    "minReflect": 4.5098756817881857e-35,
    "maxReflect": 2.0490292984089956e-32,
    "arrivalRange": [
      3,
      5
    ]
  },
  {
    "b": 3,
    "d": 3,
    "kind": "randomMatched",
    "seed": 3,
    "jitter": true,
    "comb": false,
    "N": 27,
    "D": 0.9999999999999997,
    "expected": 0.9999999999999994,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5265118818788461,
    "rootEnergy": 5.03580841409028e-32,
    "leafEnergy": 0.9999999999999996,
    "tail": 4.440892098500626e-16,
    "maxClosure": 4.440892098500626e-16,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 1.1102230246251565e-16,
    "minReflect": 3.2630466922633795e-32,
    "maxReflect": 7.172707307658896e-32,
    "arrivalRange": [
      3,
      6
    ]
  },
  {
    "b": 3,
    "d": 3,
    "kind": "randomMismatch",
    "seed": 2,
    "jitter": true,
    "comb": false,
    "N": 27,
    "D": 0.39365605519921876,
    "expected": 0.39365605519921876,
    "alphaRMS": 0.6414326232126112,
    "alphaTypical": 0.6717894134239174,
    "rootEnergy": 0.36844248524542,
    "leafEnergy": 0.6315575147545562,
    "tail": 2.375877272697835e-14,
    "maxClosure": 5.5852462988420836e-15,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 5.551115123125783e-17,
    "minReflect": 0.03228762788862687,
    "maxReflect": 0.8715124895376613,
    "arrivalRange": [
      3,
      5
    ]
  },
  {
    "b": 3,
    "d": 3,
    "kind": "randomMismatch",
    "seed": 3,
    "jitter": true,
    "comb": false,
    "N": 27,
    "D": 0.4255943312134812,
    "expected": 0.4255943312134812,
    "alphaRMS": 0.6295981408200382,
    "alphaTypical": 0.6708729347125351,
    "rootEnergy": 0.39892860791721974,
    "leafEnergy": 0.6010713920827774,
    "tail": 2.886579864025407e-15,
    "maxClosure": 7.338724582974936e-15,
    "maxVertex": 5.551115123125783e-17,
    "maxDirectErr": 2.7755575615628914e-17,
    "minReflect": 0.03613650108649075,
    "maxReflect": 0.8646023769428016,
    "arrivalRange": [
      3,
      6
    ]
  },
  {
    "b": 3,
    "d": 5,
    "kind": "matched",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 243,
    "D": 0.9999999999999968,
    "expected": 0.9999999999999968,
    "alphaRMS": 0.5000000000000003,
    "alphaTypical": 0.5000000000000022,
    "rootEnergy": 1.2268173745746692e-31,
    "leafEnergy": 0.9999999999999968,
    "tail": 3.219646771412954e-15,
    "maxClosure": 3.219646771412954e-15,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 0,
    "minReflect": 1.4904631808591756e-32,
    "maxReflect": 2.37814472737418e-31,
    "arrivalRange": [
      4,
      4
    ]
  },
  {
    "b": 3,
    "d": 5,
    "kind": "equal",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 243,
    "D": 0.2373046875,
    "expected": 0.2373046875,
    "alphaRMS": 0.6309297535714574,
    "alphaTypical": 0.6309297535714548,
    "rootEnergy": 0.49590163934426246,
    "leafEnergy": 0.5040983606557298,
    "tail": 7.771561172376096e-15,
    "maxClosure": 4.617143553919059e-14,
    "maxVertex": 1.6940658945086007e-21,
    "maxDirectErr": 0,
    "minReflect": 0.000011081880791254391,
    "maxReflect": 0.9836737436173065,
    "arrivalRange": [
      4,
      4
    ]
  },
  {
    "b": 3,
    "d": 5,
    "kind": "randomMatched",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 243,
    "D": 1.0000000000000004,
    "expected": 1.0000000000000004,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5299228215180838,
    "rootEnergy": 1.8874939050415714e-32,
    "leafEnergy": 1.0000000000000004,
    "tail": -4.440892098500626e-16,
    "maxClosure": 4.440892098500626e-16,
    "maxVertex": 8.326672684688674e-17,
    "maxDirectErr": 6.938893903907228e-17,
    "minReflect": 5.760665869903955e-33,
    "maxReflect": 2.9360203927222614e-32,
    "arrivalRange": [
      4,
      4
    ]
  },
  {
    "b": 3,
    "d": 5,
    "kind": "randomMismatch",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 243,
    "D": 0.23066243065231515,
    "expected": 0.23066243065231506,
    "alphaRMS": 0.6335138876157601,
    "alphaTypical": 0.672305475484019,
    "rootEnergy": 0.48287985192956584,
    "leafEnergy": 0.5171201447389184,
    "tail": 3.3315157299540488e-9,
    "maxClosure": 1.2923597767959309e-14,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 2.7755575615628914e-17,
    "minReflect": 0.009773088845149732,
    "maxReflect": 0.984854940972313,
    "arrivalRange": [
      4,
      4
    ]
  },
  {
    "b": 3,
    "d": 5,
    "kind": "equal",
    "seed": 31,
    "jitter": true,
    "comb": false,
    "N": 243,
    "D": 0.2373046875,
    "expected": 0.2373046875,
    "alphaRMS": 0.6309297535714574,
    "alphaTypical": 0.6309297535714548,
    "rootEnergy": 0.3811123611343853,
    "leafEnergy": 0.6188875582346851,
    "tail": 8.063092959975648e-8,
    "maxClosure": 2.7083512292290354e-14,
    "maxVertex": 2.168404344971009e-19,
    "maxDirectErr": 0,
    "minReflect": 0.0014711918069510903,
    "maxReflect": 0.9834863641291147,
    "arrivalRange": [
      4,
      11
    ]
  },
  {
    "b": 3,
    "d": 5,
    "kind": "randomMatched",
    "seed": 2,
    "jitter": true,
    "comb": false,
    "N": 243,
    "D": 1.0000000000000002,
    "expected": 1.0000000000000004,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5255969854008657,
    "rootEnergy": 6.442801134921581e-33,
    "leafEnergy": 1.0000000000000007,
    "tail": -6.661338147750939e-16,
    "maxClosure": 6.661338147750939e-16,
    "maxVertex": 5.551115123125783e-17,
    "maxDirectErr": 8.326672684688674e-17,
    "minReflect": 3.2617822114765496e-35,
    "maxReflect": 2.1744231438186057e-32,
    "arrivalRange": [
      6,
      12
    ]
  },
  {
    "b": 3,
    "d": 5,
    "kind": "randomMatched",
    "seed": 3,
    "jitter": true,
    "comb": false,
    "N": 243,
    "D": 0.9999999999999999,
    "expected": 0.9999999999999998,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5283994269541238,
    "rootEnergy": 5.898357683702864e-32,
    "leafEnergy": 0.9999999999999996,
    "tail": 4.440892098500626e-16,
    "maxClosure": 4.440892098500626e-16,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 5.551115123125783e-17,
    "minReflect": 1.8649455950178815e-32,
    "maxReflect": 1.124929015632478e-31,
    "arrivalRange": [
      6,
      12
    ]
  },
  {
    "b": 3,
    "d": 5,
    "kind": "randomMismatch",
    "seed": 2,
    "jitter": true,
    "comb": false,
    "N": 243,
    "D": 0.2178949666645025,
    "expected": 0.21789496666450256,
    "alphaRMS": 0.6386969863987771,
    "alphaTypical": 0.6755590633407207,
    "rootEnergy": 0.39607728050656194,
    "leafEnergy": 0.6039222878489905,
    "tail": 4.31644447518309e-7,
    "maxClosure": 1.5312172458936202e-14,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 4.85722573273506e-17,
    "minReflect": 0.0048050173918806815,
    "maxReflect": 0.9849910916034857,
    "arrivalRange": [
      6,
      12
    ]
  },
  {
    "b": 3,
    "d": 5,
    "kind": "randomMismatch",
    "seed": 3,
    "jitter": true,
    "comb": false,
    "N": 243,
    "D": 0.24383035223036376,
    "expected": 0.24383035223036384,
    "alphaRMS": 0.6284604758027933,
    "alphaTypical": 0.6777640331698629,
    "rootEnergy": 0.46775267217337463,
    "leafEnergy": 0.5322472082074489,
    "tail": 1.196191764529786e-7,
    "maxClosure": 7.737560316961243e-15,
    "maxVertex": 5.551115123125783e-17,
    "maxDirectErr": 9.71445146547012e-17,
    "minReflect": 0.027072009315496803,
    "maxReflect": 0.9841760372642905,
    "arrivalRange": [
      6,
      12
    ]
  },
  {
    "b": 3,
    "d": 7,
    "kind": "matched",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 2187,
    "D": 1.000000000000035,
    "expected": 1.000000000000035,
    "alphaRMS": 0.49999999999999767,
    "alphaTypical": 0.5000000000000134,
    "rootEnergy": 1.2268173745746692e-31,
    "leafEnergy": 1.000000000000035,
    "tail": -3.5083047578154947e-14,
    "maxClosure": 3.5083047578154947e-14,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 0,
    "minReflect": 1.4904631808591756e-32,
    "maxReflect": 2.37814472737418e-31,
    "arrivalRange": [
      6,
      6
    ]
  },
  {
    "b": 3,
    "d": 7,
    "kind": "equal",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 2187,
    "D": 0.13348388671875,
    "expected": 0.13348388671875,
    "alphaRMS": 0.6309297535714574,
    "alphaTypical": 0.6309297535714509,
    "rootEnergy": 0.49954296160877515,
    "leafEnergy": 0.5004570383904012,
    "tail": 8.235634396669411e-13,
    "maxClosure": 8.235634396669311e-13,
    "maxVertex": 5.421010862427522e-20,
    "maxDirectErr": 0,
    "minReflect": 0.0001369516849981886,
    "maxReflect": 0.99817268197154,
    "arrivalRange": [
      6,
      6
    ]
  },
  {
    "b": 3,
    "d": 7,
    "kind": "randomMatched",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 2187,
    "D": 0.9999999999999983,
    "expected": 0.9999999999999984,
    "alphaRMS": 0.5000000000000001,
    "alphaTypical": 0.5314929610105834,
    "rootEnergy": 1.6538791235537065e-32,
    "leafEnergy": 0.9999999999999983,
    "tail": 1.6653345369377348e-15,
    "maxClosure": 1.6653345369377348e-15,
    "maxVertex": 1.1102230246251565e-16,
    "maxDirectErr": 4.163336342344337e-17,
    "minReflect": 2.9884661761266983e-33,
    "maxReflect": 3.3975158165480093e-32,
    "arrivalRange": [
      6,
      6
    ]
  },
  {
    "b": 3,
    "d": 7,
    "kind": "randomMismatch",
    "seed": 1,
    "jitter": false,
    "comb": false,
    "N": 2187,
    "D": 0.1281870995597779,
    "expected": 0.12818709955977786,
    "alphaRMS": 0.6335622863372316,
    "alphaTypical": 0.6828457049588493,
    "rootEnergy": 0.4972413510737106,
    "leafEnergy": 0.5027586185456171,
    "tail": 3.038067231120323e-8,
    "maxClosure": 3.038883900065181e-14,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 1.734723475976807e-17,
    "minReflect": 0.031177877422844672,
    "maxReflect": 0.9982564536885086,
    "arrivalRange": [
      6,
      6
    ]
  },
  {
    "b": 3,
    "d": 7,
    "kind": "equal",
    "seed": 31,
    "jitter": true,
    "comb": false,
    "N": 2187,
    "D": 0.13348388671875,
    "expected": 0.13348388671875,
    "alphaRMS": 0.6309297535714574,
    "alphaTypical": 0.6309297535714509,
    "rootEnergy": 0.37709319152711174,
    "leafEnergy": 0.6229067243331499,
    "tail": 8.413973839882516e-8,
    "maxClosure": 8.41518728886357e-14,
    "maxVertex": 2.168404344971009e-19,
    "maxDirectErr": 0,
    "minReflect": 0.05982827028718776,
    "maxReflect": 0.9979855418352245,
    "arrivalRange": [
      6,
      17
    ]
  },
  {
    "b": 3,
    "d": 7,
    "kind": "randomMatched",
    "seed": 2,
    "jitter": true,
    "comb": false,
    "N": 2187,
    "D": 1.0000000000000009,
    "expected": 1.0000000000000007,
    "alphaRMS": 0.4999999999999999,
    "alphaTypical": 0.5311833744919603,
    "rootEnergy": 9.033449839273005e-33,
    "leafEnergy": 1,
    "tail": 0,
    "maxClosure": 6.661338147750939e-16,
    "maxVertex": 5.551115123125783e-17,
    "maxDirectErr": 5.551115123125783e-17,
    "minReflect": 1.6407373217350873e-33,
    "maxReflect": 1.6928751430952494e-32,
    "arrivalRange": [
      6,
      17
    ]
  },
  {
    "b": 3,
    "d": 7,
    "kind": "randomMatched",
    "seed": 3,
    "jitter": true,
    "comb": false,
    "N": 2187,
    "D": 0.9999999999999987,
    "expected": 0.9999999999999987,
    "alphaRMS": 0.5000000000000001,
    "alphaTypical": 0.5297118337950325,
    "rootEnergy": 6.093555787685229e-32,
    "leafEnergy": 0.9999999999999997,
    "tail": 3.3306690738754696e-16,
    "maxClosure": 7.771561172376096e-16,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 3.469446951953614e-17,
    "minReflect": 4.701422899269815e-33,
    "maxReflect": 1.23932883768489e-31,
    "arrivalRange": [
      7,
      18
    ]
  },
  {
    "b": 3,
    "d": 7,
    "kind": "randomMismatch",
    "seed": 2,
    "jitter": true,
    "comb": false,
    "N": 2187,
    "D": 0.12601670425678294,
    "expected": 0.12601670425678294,
    "alphaRMS": 0.6346725467545699,
    "alphaTypical": 0.6817284162735254,
    "rootEnergy": 0.3510735927239523,
    "leafEnergy": 0.6489262937776755,
    "tail": 1.134983721451377e-7,
    "maxClosure": 3.6568508342465906e-14,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 1.5612511283791264e-17,
    "minReflect": 0.0005941345018394095,
    "maxReflect": 0.9980260441211483,
    "arrivalRange": [
      6,
      17
    ]
  },
  {
    "b": 3,
    "d": 7,
    "kind": "randomMismatch",
    "seed": 3,
    "jitter": true,
    "comb": false,
    "N": 2187,
    "D": 0.13430189800376097,
    "expected": 0.13430189800376097,
    "alphaRMS": 0.6305325340037894,
    "alphaTypical": 0.6775156762099397,
    "rootEnergy": 0.4105194360265093,
    "leafEnergy": 0.5894803929822182,
    "tail": 1.7099127247455215e-7,
    "maxClosure": 3.6780362717518994e-14,
    "maxVertex": 2.7755575615628914e-17,
    "maxDirectErr": 1.3877787807814457e-17,
    "minReflect": 0.05062480643406551,
    "maxReflect": 0.9979181617688395,
    "arrivalRange": [
      7,
      18
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "matched",
    "seed": 9,
    "jitter": false,
    "comb": true,
    "N": 8,
    "D": 0.9999999999999998,
    "expected": 1,
    "alphaRMS": 0.5000000000000001,
    "alphaTypical": 0.5000000000000001,
    "rootEnergy": 2.3111159332646822e-32,
    "leafEnergy": 0.9999999999999998,
    "tail": 2.220446049250313e-16,
    "maxClosure": 3.885780586188048e-16,
    "maxVertex": 1.1102230246251565e-16,
    "maxDirectErr": 5.551115123125783e-17,
    "minReflect": 4.9178417578594425e-33,
    "maxReflect": 3.828658432744128e-32,
    "arrivalRange": [
      0,
      6
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "equal",
    "seed": 9,
    "jitter": false,
    "comb": true,
    "N": 8,
    "D": 0.8006850974781563,
    "expected": 0.8006850974781563,
    "alphaRMS": 0.5534488566973857,
    "alphaTypical": 0.8530703135516863,
    "rootEnergy": 0.14607045015288625,
    "leafEnergy": 0.8539295498471134,
    "tail": 3.3306690738754696e-16,
    "maxClosure": 7.788302778578577e-16,
    "maxVertex": 1.3877787807814457e-17,
    "maxDirectErr": 0,
    "minReflect": 0.055867768595041424,
    "maxReflect": 0.6049382716049376,
    "arrivalRange": [
      0,
      6
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "randomMatched",
    "seed": 9,
    "jitter": false,
    "comb": true,
    "N": 8,
    "D": 1.0000000000000002,
    "expected": 1.0000000000000002,
    "alphaRMS": 0.5,
    "alphaTypical": 0.9520635032847204,
    "rootEnergy": 3.0229608545090434e-36,
    "leafEnergy": 1.0000000000000002,
    "tail": -2.220446049250313e-16,
    "maxClosure": 2.220446049250313e-16,
    "maxVertex": 6.938893903907228e-18,
    "maxDirectErr": 5.551115123125783e-17,
    "minReflect": 1.6844130606934693e-37,
    "maxReflect": 5.8774804029487416e-36,
    "arrivalRange": [
      0,
      6
    ]
  },
  {
    "b": 2,
    "d": 7,
    "kind": "randomMismatch",
    "seed": 9,
    "jitter": false,
    "comb": true,
    "N": 8,
    "D": 0.7897092261267125,
    "expected": 0.7897092261267125,
    "alphaRMS": 0.5567677582506376,
    "alphaTypical": 1.1551454930195242,
    "rootEnergy": 0.1122513228466271,
    "leafEnergy": 0.8877486771533721,
    "tail": 7.771561172376096e-16,
    "maxClosure": 7.771561172376096e-16,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 1.1102230246251565e-16,
    "minReflect": 0.007607222651493972,
    "maxReflect": 0.6146184460561397,
    "arrivalRange": [
      0,
      6
    ]
  },
  {
    "b": 2,
    "d": 31,
    "kind": "matched",
    "seed": 9,
    "jitter": false,
    "comb": true,
    "N": 32,
    "D": 1.0000000000000002,
    "expected": 0.9999999999999998,
    "alphaRMS": 0.5,
    "alphaTypical": 0.49999999999999967,
    "rootEnergy": 1.336595381404742e-31,
    "leafEnergy": 1.0000000000000002,
    "tail": -2.220446049250313e-16,
    "maxClosure": 7.216449660063518e-16,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 2.7755575615628914e-16,
    "minReflect": 1.0355991537187631e-33,
    "maxReflect": 4.252820829338383e-31,
    "arrivalRange": [
      0,
      30
    ]
  },
  {
    "b": 2,
    "d": 31,
    "kind": "equal",
    "seed": 9,
    "jitter": false,
    "comb": true,
    "N": 32,
    "D": 0.8000000000024173,
    "expected": 0.8000000000024173,
    "alphaRMS": 0.5321928094883003,
    "alphaTypical": 1.9267202367503082,
    "rootEnergy": 0.14684091449523162,
    "leafEnergy": 0.8531588891965491,
    "tail": 1.9630821923577457e-7,
    "maxClosure": 1.5345684258703134e-15,
    "maxVertex": 1.3877787807814457e-17,
    "maxDirectErr": 0,
    "minReflect": 0.05572319437970378,
    "maxReflect": 0.8803294213808092,
    "arrivalRange": [
      0,
      30
    ]
  },
  {
    "b": 2,
    "d": 31,
    "kind": "randomMatched",
    "seed": 9,
    "jitter": false,
    "comb": true,
    "N": 32,
    "D": 0.9999999999999999,
    "expected": 0.9999999999999999,
    "alphaRMS": 0.5,
    "alphaTypical": 1.657755832640464,
    "rootEnergy": 3.327774610141795e-36,
    "leafEnergy": 0.9999999999999999,
    "tail": 1.1102230246251565e-16,
    "maxClosure": 1.6202762388054605e-16,
    "maxVertex": 6.938893903907228e-18,
    "maxDirectErr": 5.551115123125783e-17,
    "minReflect": 3.2026028198276643e-37,
    "maxReflect": 5.1825947773632616e-36,
    "arrivalRange": [
      0,
      30
    ]
  },
  {
    "b": 2,
    "d": 31,
    "kind": "randomMismatch",
    "seed": 9,
    "jitter": false,
    "comb": true,
    "N": 32,
    "D": 0.7895770585662428,
    "expected": 0.7895770585662428,
    "alphaRMS": 0.5340848022486083,
    "alphaTypical": 2.0762140696105074,
    "rootEnergy": 0.11291395913314975,
    "leafEnergy": 0.887085593919803,
    "tail": 4.469470472612258e-7,
    "maxClosure": 2.2254784837481877e-15,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 1.1102230246251565e-16,
    "minReflect": 0.0076146042459677935,
    "maxReflect": 0.8857370712737821,
    "arrivalRange": [
      0,
      30
    ]
  },
  {
    "b": 2,
    "d": 127,
    "kind": "matched",
    "seed": 9,
    "jitter": false,
    "comb": true,
    "N": 128,
    "D": 1,
    "expected": 0.9999999999999999,
    "alphaRMS": 0.5,
    "alphaTypical": 0.5,
    "rootEnergy": 5.238649819354805e-31,
    "leafEnergy": 1,
    "tail": 0,
    "maxClosure": 7.771561172376096e-16,
    "maxVertex": 3.3306690738754696e-16,
    "maxDirectErr": 1.249000902703301e-16,
    "minReflect": 3.438076542573465e-33,
    "maxReflect": 2.211762438995316e-30,
    "arrivalRange": [
      0,
      126
    ]
  },
  {
    "b": 2,
    "d": 127,
    "kind": "equal",
    "seed": 9,
    "jitter": false,
    "comb": true,
    "N": 128,
    "D": 0.7999999999999997,
    "expected": 0.7999999999999997,
    "alphaRMS": 0.522994863920526,
    "alphaTypical": 5.389358753853955,
    "rootEnergy": 0.14684470593677224,
    "leafEnergy": 0.8531207927367852,
    "tail": 0.000034501326442559765,
    "maxClosure": 1.923926241844537e-14,
    "maxVertex": 1.3877787807814457e-17,
    "maxDirectErr": 0,
    "minReflect": 0.05570514202993842,
    "maxReflect": 0.9028090727237805,
    "arrivalRange": [
      0,
      126
    ]
  },
  {
    "b": 2,
    "d": 127,
    "kind": "randomMatched",
    "seed": 9,
    "jitter": false,
    "comb": true,
    "N": 128,
    "D": 0.9999999999999997,
    "expected": 0.9999999999999997,
    "alphaRMS": 0.5000000000000001,
    "alphaTypical": 5.114470337479751,
    "rootEnergy": 3.3277746101417996e-36,
    "leafEnergy": 0.9999999999999997,
    "tail": 3.3306690738754696e-16,
    "maxClosure": 3.589909835831803e-16,
    "maxVertex": 6.938893903907228e-18,
    "maxDirectErr": 5.551115123125783e-17,
    "minReflect": 3.2026036825868984e-37,
    "maxReflect": 5.182594743525849e-36,
    "arrivalRange": [
      0,
      126
    ]
  },
  {
    "b": 2,
    "d": 127,
    "kind": "randomMismatch",
    "seed": 9,
    "jitter": false,
    "comb": true,
    "N": 128,
    "D": 0.7895770585660005,
    "expected": 0.7895770585660005,
    "alphaRMS": 0.5243462873204662,
    "alphaTypical": 6.286361059793961,
    "rootEnergy": 0.11291714333893627,
    "leafEnergy": 0.8870499930163726,
    "tail": 0.000032863644691238925,
    "maxClosure": 1.5670800703089516e-14,
    "maxVertex": 2.220446049250313e-16,
    "maxDirectErr": 1.1102230246251565e-16,
    "minReflect": 0.007620588495450197,
    "maxReflect": 0.9035545673984134,
    "arrivalRange": [
      0,
      126
    ]
  }
]
```

Manager next: discriminate physical impedance matching via an autonomous junction/geometry relaxation (including energy cost and a measurable local matching condition), rather than treating matching as an arithmetic theorem. If matched amplitude persists, test whether actual propagation delays or resonant poles independently generate logarithmic frequency structure; do not select delays from primes. No substantial fundamental physical discovery or decisive falsification of broader hypothesis. No user notification requested for this scoped result.
