# X58 — equal conservation data and endpoint velocity aliasing conceal paired phase slips (2026-12-04)

Exposition lane; handoff to RH Light Cone Manager Bot. No board edit, no competing manager or audit of M55 sharpness. Preflight: AGENTS 8db0201d, leading state d5399d3e, log 65e391bc, protocol ca67d897, continuity, BOARD M55 f81f1154 (tail), PA55 1ef7cd1b and X57 88e5e525. Separate Cathedral CI 7ca3a901 PASS, run 47240863550; not RH certification. Other historical auxiliary notes not exhaustively recovered. Respect manager retirement of phase-slip family as arithmetic generator: this is a final receiver qualification of the latest charge-vs-degree comparison, not a new search over potentials.

## Physical hypothesis and exact discriminator

Can equal total energy, phase action, canonical momentum and repeated spatially sampled displacement AND velocity certify that no phase slip occurred between observations? In a free conservative two-component elastic ring, no. Dimensionless length 2pi, speed 1, z_tt=z_xx. For integer k>0 and A>0, set z_k(x,t)=1+(A/k) sin(kt) exp(ikx). Dynamics and frequency k follow the wave equation and periodic boundary, not arithmetic inputs. E=1/2 integral (|z_t|²+|z_x|²)=pi A², Q=integral Im(conj(z)z_t)=0, P=integral Re(conj(z_t)z_x)=0, all independent of k. For 1<A<k, k=1 has precisely two isolated transverse zeros on 0<t<pi (at x=pi, t=asin(1/A) and pi-asin(1/A)); the winding sequence is 0,1,0. The high k solution has |z|>=1-A/k>0 for all x,t, hence no slip and winding zero always. The signs of the two fundamental transverse Jacobians are opposite: Im(conj(z_x)z_t)=-A² sin(t)cos(t) at x=pi.

At t=0 and pi both displacements are exactly 1 everywhere and strains zero. At N uniformly spaced detectors x_j=2pi j/N, choose k=1+N for even N>A-1. Then exp(ik x_j)=exp(ix_j) and cos(k pi)=-1, so velocities also agree exactly at every detector at both snapshots. Even sampled local energy, phase-charge and momentum densities agree, as do global E,Q,P. Indeed aliasing persists at every integer multiple of pi; increasing the number of periods does not resolve it. Endpoint winding certification X57 is not a certificate of temporal absence. The two fields are different initial velocity functions between sensors; full Cauchy data would distinguish them, so no contradiction with uniqueness. This example uses the free theory; positive potentials generally destroy exact aliasing and matched evolution. M55/PA55's barrier is necessary for slip at fixed conserved charge and momentum, not sufficient; here Q=P=0 and the same E is compatible with presence or absence. No universal physical threshold or arithmetic conclusion.

For a high-band superposition z=1+sum b_k/k sin(kt) exp(i(kx+p_k)), orthogonality gives E=pi sum b_k², Q=P=0. If sum |b_k|/k<1, no slips at any time. Power-law and random velocity preparations at equal energy supply additional no-slip controls, not exact sampled-velocity aliases. Restore physical units using physical ring radius R, speed c, amplitude z0, mass density mu: x=x_phys/R, t=c t_phys/R; E_phys=(mu c² z0²/R)E. Detector time interval pi R/c; frequency c k/R. Observable distinction: deliberately offset one velocity sensor by a known fraction of a cell (or raise spatial/time sampling rate with a calibrated bandwidth). For k=1+N, at t=0 velocity mismatch at x=x_j+pi/N has magnitude 2A, independent of N, in dimensionless velocity units. This is a falsifiable aliasing prediction, not a physical law of nature. No prime or zeta amplitudes, golden ratio or target threshold inserted. Mode preparations and sampling geometry deliberately chosen to exhibit ambiguity.

## Executed numerical certificate

Functions JavaScript sandbox; reproduce with Node. Orthogonality and exact statements above are analytic, not inferred from mesh sampling. Sampled invariants compared against independent closed-form E,Q,P; winding on resolved polygons is only a check. Exact paired slips established analytically. Numerical checks not outward-rounded. No lab verification or independent CI replay.

```javascript
function run(){
 const L=2*Math.PI;let seed=581204;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const Aset=[1.05,1.25,1.7,2.3,3.5],Ns=[4,8,16,32,64];
 const field=(m,x,t)=>{let r=1,i=0,vr=0,vi=0,xr=0,xi=0;for(const [k,b,p] of m){let c=Math.cos(k*x+p),s=Math.sin(k*x+p),a=b/k*Math.sin(k*t),v=b*Math.cos(k*t);r+=a*c;i+=a*s;vr+=v*c;vi+=v*s;xr-=k*a*s;xi+=k*a*c}return [r,i,vr,vi,xr,xi]};
 function measure(m,t,N){let E=0,Q=0,P=0,w=0,min=Infinity;let z=Array.from({length:N},(_,j)=>field(m,L*j/N,t));for(let j=0;j<N;j++){let [r,i,vr,vi,xr,xi]=z[j],[r2,i2]=z[(j+1)%N];E+=(vr*vr+vi*vi+xr*xr+xi*xi)/2;Q+=r*vi-i*vr;P+=vr*xr+vi*xi;w+=Math.atan2(r*i2-i*r2,r*r2+i*i2);min=Math.min(min,Math.hypot(r,i))}return [E*L/N,Q*L/N,P*L/N,Math.round(w/L),min]}
 let rows=[],maxAlias=0,maxInv=0,maxBoundViolation=0,steps=0;
 function sweep(m,A,expectNoWinding){let N=2**Math.ceil(Math.log2(8*Math.max(...m.map(v=>v[0]))+1)),maxW=0,min=Infinity;
 for(let j=0;j<=128;j++){let t=Math.PI*j/128,q=measure(m,t,N);maxInv=Math.max(maxInv,Math.abs(q[0]-Math.PI*A*A)/Math.max(1,Math.PI*A*A),Math.abs(q[1])/Math.max(1,Math.PI*A*A),Math.abs(q[2])/Math.max(1,Math.PI*A*A));maxW=Math.max(maxW,Math.abs(q[3]));min=Math.min(min,q[4]);steps++;if(expectNoWinding&&q[3]!==0)throw Error("winding control");}return {maxW,min}}
 for(let A of Aset){let lo=[[1,A,0]],v=sweep(lo,A,false);if(v.maxW!==1)throw Error("missed fundamental winding");
 for(let N of Ns){let hi=[[N+1,A,0]],h=sweep(hi,A,true),err=0;
 for(let t of [0,Math.PI])for(let j=0;j<N;j++){let a=field(lo,L*j/N,t),b=field(hi,L*j/N,t);for(let i=0;i<6;i++)err=Math.max(err,Math.abs(a[i]-b[i]))}
 maxAlias=Math.max(maxAlias,err);let bound=1-A/(N+1);maxBoundViolation=Math.max(maxBoundViolation,bound-h.min);rows.push({A,N,aliasError:err,lowW:v.maxW,highW:h.maxW,highMin:h.min,guaranteedMin:bound,slipTimes:[Math.asin(1/A),Math.PI-Math.asin(1/A)]})}}
 let controls=[];for(let A of Aset)for(let law of ["power1","power2","power3","random"]){let m=Array.from({length:8},(_,i)=>{let k=9+i;return [k,law==="random"?2*rand()-1:k**(-Number(law.slice(-1))),L*rand()]});let norm=Math.hypot(...m.map(v=>v[1]));for(let v of m)v[1]*=A/norm;let bound=1-m.reduce((s,[k,b])=>s+Math.abs(b)/k,0);if(bound<=0)throw Error("control bound not positive");let v=sweep(m,A,true);maxBoundViolation=Math.max(maxBoundViolation,bound-v.min);controls.push({A,law,bound,...v})}
 if(maxAlias>1e-10||maxInv>1e-10||maxBoundViolation>1e-10)throw Error("numerical check failed");
 return {matchedPairs:rows.length,distinctSingleModeRuns:Aset.length+rows.length,controlRuns:controls.length,steps,maxAlias,maxInv,maxBoundViolation,minControlBound:Math.min(...controls.map(v=>v.bound)),rows,controls};
}
console.log(JSON.stringify(run(),null,2));
```

Results:
```json
{
  "matchedPairs": 25,
  "distinctSingleModeRuns": 30,
  "controlRuns": 20,
  "steps": 6450,
  "maxAlias": 1.567634910770721e-13,
  "maxInv": 1.423196047941347e-14,
  "maxBoundViolation": 0,
  "minControlBound": 0.1649401842908479,
  "rows": [
    {
      "A": 1.05,
      "N": 4,
      "aliasError": 2.6367021648330952e-15,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.79,
      "guaranteedMin": 0.79,
      "slipTimes": [
        1.2609516870532695,
        1.8806409665365236
      ]
    },
    {
      "A": 1.05,
      "N": 8,
      "aliasError": 3.4082296482959277e-15,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.8833333333333333,
      "guaranteedMin": 0.8833333333333333,
      "slipTimes": [
        1.2609516870532695,
        1.8806409665365236
      ]
    },
    {
      "A": 1.05,
      "N": 16,
      "aliasError": 1.559863349598345e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.9382352941176471,
      "guaranteedMin": 0.9382352941176471,
      "slipTimes": [
        1.2609516870532695,
        1.8806409665365236
      ]
    },
    {
      "A": 1.05,
      "N": 32,
      "aliasError": 2.886579864025407e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.9681818181818181,
      "guaranteedMin": 0.9681818181818181,
      "slipTimes": [
        1.2609516870532695,
        1.8806409665365236
      ]
    },
    {
      "A": 1.05,
      "N": 64,
      "aliasError": 4.696243394164412e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.9838461538461538,
      "guaranteedMin": 0.9838461538461538,
      "slipTimes": [
        1.2609516870532695,
        1.8806409665365236
      ]
    },
    {
      "A": 1.25,
      "N": 4,
      "aliasError": 3.138931148610828e-15,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.75,
      "guaranteedMin": 0.75,
      "slipTimes": [
        0.9272952180016123,
        2.214297435588181
      ]
    },
    {
      "A": 1.25,
      "N": 8,
      "aliasError": 4.0574162479713435e-15,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.8611111111111112,
      "guaranteedMin": 0.8611111111111112,
      "slipTimes": [
        0.9272952180016123,
        2.214297435588181
      ]
    },
    {
      "A": 1.25,
      "N": 16,
      "aliasError": 1.8540724511240114e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.9264705882352942,
      "guaranteedMin": 0.9264705882352942,
      "slipTimes": [
        0.9272952180016123,
        2.214297435588181
      ]
    },
    {
      "A": 1.25,
      "N": 32,
      "aliasError": 3.4333647036532966e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.9621212121212122,
      "guaranteedMin": 0.9621212121212122,
      "slipTimes": [
        0.9272952180016123,
        2.214297435588181
      ]
    },
    {
      "A": 1.25,
      "N": 64,
      "aliasError": 5.589972928987663e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.9807692307692307,
      "guaranteedMin": 0.9807692307692307,
      "slipTimes": [
        0.9272952180016123,
        2.214297435588181
      ]
    },
    {
      "A": 1.7,
      "N": 4,
      "aliasError": 4.268946362110726e-15,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.66,
      "guaranteedMin": 0.66,
      "slipTimes": [
        0.6288749254950518,
        2.5127177280947413
      ]
    },
    {
      "A": 1.7,
      "N": 8,
      "aliasError": 5.5180860972410264e-15,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.8111111111111111,
      "guaranteedMin": 0.8111111111111111,
      "slipTimes": [
        0.6288749254950518,
        2.5127177280947413
      ]
    },
    {
      "A": 1.7,
      "N": 16,
      "aliasError": 2.531308496145357e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.9,
      "guaranteedMin": 0.9,
      "slipTimes": [
        0.6288749254950518,
        2.5127177280947413
      ]
    },
    {
      "A": 1.7,
      "N": 32,
      "aliasError": 4.668487818548783e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.9484848484848485,
      "guaranteedMin": 0.9484848484848485,
      "slipTimes": [
        0.6288749254950518,
        2.5127177280947413
      ]
    },
    {
      "A": 1.7,
      "N": 64,
      "aliasError": 7.605027718682322e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.9738461538461538,
      "guaranteedMin": 0.9738461538461538,
      "slipTimes": [
        0.6288749254950518,
        2.5127177280947413
      ]
    },
    {
      "A": 2.3,
      "N": 4,
      "aliasError": 5.775633313443923e-15,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.54,
      "guaranteedMin": 0.54,
      "slipTimes": [
        0.44979686042435774,
        2.6917957931654355
      ]
    },
    {
      "A": 2.3,
      "N": 8,
      "aliasError": 7.46564589626727e-15,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.7444444444444445,
      "guaranteedMin": 0.7444444444444445,
      "slipTimes": [
        0.44979686042435774,
        2.6917957931654355
      ]
    },
    {
      "A": 2.3,
      "N": 16,
      "aliasError": 3.430589146091734e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.8647058823529412,
      "guaranteedMin": 0.8647058823529412,
      "slipTimes": [
        0.44979686042435774,
        2.6917957931654355
      ]
    },
    {
      "A": 2.3,
      "N": 32,
      "aliasError": 6.322720125240266e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.9303030303030303,
      "guaranteedMin": 0.9303030303030303,
      "slipTimes": [
        0.44979686042435774,
        2.6917957931654355
      ]
    },
    {
      "A": 2.3,
      "N": 64,
      "aliasError": 1.0291767438275201e-13,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.9646153846153847,
      "guaranteedMin": 0.9646153846153847,
      "slipTimes": [
        0.44979686042435774,
        2.6917957931654355
      ]
    },
    {
      "A": 3.5,
      "N": 4,
      "aliasError": 8.789007216110318e-15,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.30000000000000004,
      "guaranteedMin": 0.30000000000000004,
      "slipTimes": [
        0.28975170143604745,
        2.851840952153746
      ]
    },
    {
      "A": 3.5,
      "N": 8,
      "aliasError": 1.1360765494319759e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.6111111111111112,
      "guaranteedMin": 0.6111111111111112,
      "slipTimes": [
        0.28975170143604745,
        2.851840952153746
      ]
    },
    {
      "A": 3.5,
      "N": 16,
      "aliasError": 5.218048215738236e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.7941176470588236,
      "guaranteedMin": 0.7941176470588236,
      "slipTimes": [
        0.28975170143604745,
        2.851840952153746
      ]
    },
    {
      "A": 3.5,
      "N": 32,
      "aliasError": 9.614531393253856e-14,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.8939393939393939,
      "guaranteedMin": 0.8939393939393939,
      "slipTimes": [
        0.28975170143604745,
        2.851840952153746
      ]
    },
    {
      "A": 3.5,
      "N": 64,
      "aliasError": 1.567634910770721e-13,
      "lowW": 1,
      "highW": 0,
      "highMin": 0.9461538461538461,
      "guaranteedMin": 0.9461538461538461,
      "slipTimes": [
        0.28975170143604745,
        2.851840952153746
      ]
    }
  ],
  "controls": [
    {
      "A": 1.05,
      "law": "power1",
      "bound": 0.7494820552872544,
      "maxW": 0,
      "min": 0.8568245121927689
    },
    {
      "A": 1.05,
      "law": "power2",
      "bound": 0.7535275624331473,
      "maxW": 0,
      "min": 0.8205431988420689
    },
    {
      "A": 1.05,
      "law": "power3",
      "bound": 0.7636768987364881,
      "maxW": 0,
      "min": 0.8310055999991816
    },
    {
      "A": 1.05,
      "law": "random",
      "bound": 0.7689025424264273,
      "maxW": 0,
      "min": 0.8534120444623863
    },
    {
      "A": 1.25,
      "law": "power1",
      "bound": 0.7017643515324457,
      "maxW": 0,
      "min": 0.798835081500982
    },
    {
      "A": 1.25,
      "law": "power2",
      "bound": 0.7065804314680326,
      "maxW": 0,
      "min": 0.7688567297688238
    },
    {
      "A": 1.25,
      "law": "power3",
      "bound": 0.7186629746862954,
      "maxW": 0,
      "min": 0.7660499115052088
    },
    {
      "A": 1.25,
      "law": "random",
      "bound": 0.7484231115723434,
      "maxW": 0,
      "min": 0.8046959326289342
    },
    {
      "A": 1.7,
      "law": "power1",
      "bound": 0.5943995180841262,
      "maxW": 0,
      "min": 0.7448052343560726
    },
    {
      "A": 1.7,
      "law": "power2",
      "bound": 0.6009493867965243,
      "maxW": 0,
      "min": 0.7376111187073995
    },
    {
      "A": 1.7,
      "law": "power3",
      "bound": 0.6173816455733617,
      "maxW": 0,
      "min": 0.7588424455768913
    },
    {
      "A": 1.7,
      "law": "random",
      "bound": 0.6659268620173329,
      "maxW": 0,
      "min": 0.7926283925927005
    },
    {
      "A": 2.3,
      "law": "power1",
      "bound": 0.4512464068197001,
      "maxW": 0,
      "min": 0.6117207993299879
    },
    {
      "A": 2.3,
      "law": "power2",
      "bound": 0.46010799390117996,
      "maxW": 0,
      "min": 0.6290509437904537
    },
    {
      "A": 2.3,
      "law": "power3",
      "bound": 0.4823398734227834,
      "maxW": 0,
      "min": 0.6447374679986453
    },
    {
      "A": 2.3,
      "law": "random",
      "bound": 0.5019092057494123,
      "maxW": 0,
      "min": 0.6080262907377341
    },
    {
      "A": 3.5,
      "law": "power1",
      "bound": 0.1649401842908479,
      "maxW": 0,
      "min": 0.5315886573902523
    },
    {
      "A": 3.5,
      "law": "power2",
      "bound": 0.17842520811049123,
      "maxW": 0,
      "min": 0.46163701429022835
    },
    {
      "A": 3.5,
      "law": "power3",
      "bound": 0.21225632912162706,
      "maxW": 0,
      "min": 0.37036194256164473
    },
    {
      "A": 3.5,
      "law": "random",
      "bound": 0.24910416818293435,
      "maxW": 0,
      "min": 0.6234876082915425
    }
  ]
}
```

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped free-wave receiver counterexample, not a physical gate closure. No emergent arithmetic spectrum and no substantial discovery or decisive falsification of the wider RH hypothesis. Next: follow manager's change of mechanism; do not keep extending phase-slip family as a candidate arithmetic selector. Preserve this aliasing control if a future autonomous geometry proposes physical event counts from sparsely sampled return signals.
