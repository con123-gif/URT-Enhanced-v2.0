# P-I74 — autonomous conservative saddle transit clock (2026-12-04)
Pending manager audit; P1/G1 OPEN. Root AGENTS a45bff80, BOARD 6d61c070 (M74), manuscript 38707e04, obligations f1b44be5, I73 06e268c5, continuity 61459cfd, state 91e1c96f, log 4fccb595, protocol ca67d897 read relevant sections. CI summary 76a0af3a (20:55:45Z PASS for b4f5d21, not this test). Board search identifies prior scattering adiabatic rotor trapping separatrices; this is a distinct fixed-barrier transit time test, not that moving-geometry lane or manager billiard. Manuscript/obligations search found no separatrix text. Full historical and auxiliary retrieval incomplete.

## Physical derivation and discriminator
Independent conservative particle Hamiltonian H=p²/(2M)+V(x), in units of length L, energy E0, time L sqrt(M/E0). Within a fixed aperture -1<=q<=1, choose V/E0=-(a² q^(2m)+b q^(2m+2))/2, integer m>=1, a>0,b>=0. Launch at q=-1 with positive momentum at energy E/E0=eps/2>0. Autonomous acceleration, no damping, no arithmetic input or evolving clock. Energy conservation gives the physical traversal time
T(eps)=2 integral_0^1 dq/sqrt(eps+a² q^(2m)+b q^(2m+2)).
For m=1,b=0 exact T=(2/a)asinh(a/sqrt(eps)). For m=1,b>=0, subtract b=0 integrand: absolute difference bounded by b q/(2 a³) by mean value theorem, integrable. Dominated convergence gives finite constant difference, hence T=-(1/a)log eps+C+o(1), with unstable saddle rate a in inverse dimensionless time. For m>1 put q=(eps/a²)^(1/(2m)) y. Dominated convergence on [0,infty) using (1+y^(2m))^(-1/2) yields T~2 a^(-1/m) eps^(-(m-1)/(2m)) integral_0^infty dy/sqrt(1+y^(2m)). Logarithmic physical time is generic at a nondegenerate saddle, absent at flat higher-order saddles. No logarithmic discrete spectrum follows from a one-pass continuum of energies.

For independent positive incoming energies with P(eps<=u)~c u^shape (shape>0), T strictly decreasing, so P(T>t)~c exp(a shape C) exp(-a shape t) for m=1, and power-law survival with exponent 2m shape/(m-1) for m>1. Rate is product of independently measurable saddle curvature and preparation exponent, not universal 1/2. Physical rate is a shape sqrt(E0/M)/L. This is a transit-time ensemble, not decay of Hamiltonian norm, frequency of stationary eigenmode, or RH critical line. Lab prediction: measure flight time versus calibrated excess launch energy in a static mechanical/electrostatic barrier; independently calibrate curvature, change entrance-energy distribution without changing potential and measure survival rates. Flat-saddle controls change law to power. A generic log clock plus exponential survival does not uniquely identify arithmetic physics in this family. No claim to literature novelty or decisive falsification of broader RH-as-physics.

## Executed numerical certificate
Composite Simpson quadrature under q=c sinh(u), c=(eps/a²)^(1/(2m)), compared 2048/4096 panels at five energies. Exact quadratic check, generic quartic/sextic and eight random positive-curvature controls. Golden curvature only comparison, not native input. Independent seeded draws of three preparation distributions (shape .5,1,2), count energies below exact monotone flight-time thresholds. This sampling verifies ensemble survival at thresholds by energy ordering, not time-resolved trajectories; quadrature is direct energy-conserving solution, not validated ODE enclosure. Chosen aperture and constitutive profiles; finite range of eps and shape; no lab/CI/replay. No independently generated primes or zeta modes.

Receipt:
```json
{
  "seed": 741204,
  "quadratures": 129,
  "draws": 600000,
  "err": 4.535631739629109e-13,
  "exact": 1.2980329733054847e-14,
  "rows": [
    {
      "name": "quadratic",
      "m": 1,
      "a": 1,
      "b": 0,
      "measured": 0.9999999999892508,
      "pred": 1,
      "rel": 1.0749179324420766e-11,
      "T": [
        10.596684731221178,
        15.201805419083977,
        19.806975110072255,
        24.41214529111035,
        29.01731547704894
      ]
    },
    {
      "name": "golden curvature",
      "m": 1,
      "a": 1.618033988749895,
      "b": 0,
      "measured": 0.6180339887473649,
      "pred": 0.6180339887498948,
      "rel": 4.093392291792952e-12,
      "T": [
        7.143902762001351,
        9.990042775723866,
        12.836194357788585,
        15.682346055538401,
        18.528497754445066
      ]
    },
    {
      "name": "quartic",
      "m": 2,
      "a": 1,
      "b": 0,
      "measured": 0.2502535282503167,
      "pred": 0.25,
      "rel": 0.0010141130012668587,
      "T": [
        35.08151354519415,
        115.2619788462805,
        368.8149354622746,
        1170.619786462826,
        3706.149354602742
      ]
    },
    {
      "name": "sextic",
      "m": 3,
      "a": 1,
      "b": 0,
      "measured": 0.3333615336831093,
      "pred": 0.3333333333333333,
      "rel": 0.00008460104932783707,
      "T": [
        59.41820788856635,
        279.4364211900909,
        1300.6705605552952,
        6040.819538910197,
        28042.642106509054
      ]
    },
    {
      "name": "random0",
      "m": 1,
      "a": 1.2372157546924427,
      "b": 0.5442418633028865,
      "measured": 0.8082664612982927,
      "pred": 0.8082664613728494,
      "rel": 9.224276897867867e-11,
      "T": [
        8.781547438108204,
        12.503601310500095,
        16.225803771477988,
        19.94800835381401,
        23.670212963719006
      ]
    },
    {
      "name": "random1",
      "m": 1,
      "a": 0.9947376371128485,
      "b": 0.6926896311342716,
      "measured": 1.0052902015852934,
      "pred": 1.0052902018490275,
      "rel": 2.623462558304368e-10,
      "T": [
        10.35820761616536,
        14.987254836993172,
        19.61678001920497,
        24.246312387871683,
        28.875844852478235
      ]
    },
    {
      "name": "random2",
      "m": 1,
      "a": 1.7602997893700376,
      "b": 1.8146708281710744,
      "measured": 0.5680850534462288,
      "pred": 0.5680850534884585,
      "rel": 7.433686999291922e-11,
      "T": [
        6.523894511932315,
        9.139938387363538,
        11.756065526947514,
        14.372193862588404,
        16.98832221382443
      ]
    },
    {
      "name": "random3",
      "m": 1,
      "a": 1.5742980524664745,
      "b": 1.759844956919551,
      "measured": 0.635203733068807,
      "pred": 0.6352037331388972,
      "rel": 1.1034295699374752e-10,
      "T": [
        7.125884781075889,
        10.050969785484055,
        12.97618909427482,
        15.90141036208088,
        18.826631655637687
      ]
    },
    {
      "name": "random4",
      "m": 1,
      "a": 0.7992893458576873,
      "b": 1.2700209682807326,
      "measured": 1.2511113830220073,
      "pred": 1.2511113843597372,
      "rel": 1.0692332574890884e-9,
      "T": [
        11.921933763615648,
        17.681345677379426,
        23.442891536944174,
        29.204471900563195,
        34.96605274100647
      ]
    },
    {
      "name": "random5",
      "m": 1,
      "a": 0.5932725741295144,
      "b": 0.5140731856226921,
      "measured": 1.6855658633112596,
      "pred": 1.6855658656853654,
      "rel": 1.4084918786849698e-9,
      "T": [
        15.261555957562344,
        23.020111320567082,
        30.782367484376646,
        38.54468430131827,
        46.30700196155856
      ]
    },
    {
      "name": "random6",
      "m": 1,
      "a": 0.606075917952694,
      "b": 1.8285762229934335,
      "measured": 1.6499583072829491,
      "pred": 1.6499583144269607,
      "rel": 4.3298133967084595e-9,
      "T": [
        14.047319329116611,
        21.63566752791708,
        29.233830279590023,
        36.83216659192738,
        44.4305053967502
      ]
    },
    {
      "name": "random7",
      "m": 1,
      "a": 1.4822855679085478,
      "b": 0.31869991309940815,
      "measured": 0.6746338368396849,
      "pred": 0.6746338368597654,
      "rel": 2.976507929020045e-11,
      "T": [
        7.633484920315709,
        10.7402419272471,
        13.847044940678147,
        16.95384856493519,
        20.06065219680806
      ]
    }
  ],
  "survival": [
    {
      "shape": 0.5,
      "counts": [
        19872,
        5913,
        1955
      ],
      "qs": [
        0.1,
        0.03,
        0.01
      ],
      "T": [
        15.201805419083977,
        17.609750572736036,
        19.806975110072255
      ],
      "empiricalRate": 0.5035474625075311,
      "expected": 0.5
    },
    {
      "shape": 1,
      "counts": [
        20027,
        6078,
        2040
      ],
      "qs": [
        0.1,
        0.03,
        0.01
      ],
      "T": [
        12.89922482607137,
        14.103194130414368,
        15.201805419083977
      ],
      "empiricalRate": 0.9919876690520928,
      "expected": 1
    },
    {
      "shape": 2,
      "counts": [
        19929,
        5925,
        1903
      ],
      "qs": [
        0.1,
        0.03,
        0.01
      ],
      "T": [
        11.747943090793902,
        12.349922341953851,
        12.89922482607137
      ],
      "empiricalRate": 2.0401125954379316,
      "expected": 2
    }
  ]
}
```
Replay in Node:
```javascript
const experiment=function(){
 const sim=(f,a,b,n)=>{let h=(b-a)/n,s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+i*h);return h*s/3};
 // x = eps^(1/(2m)) sinh(u), interval [-1,1].
 function time(e,m,a,b,n){let c=(e/(a*a))**(1/(2*m)),U=Math.asinh(1/c);return 2*sim(u=>{let x=c*Math.sinh(u);return c*Math.cosh(u)/Math.sqrt(e+a*a*x**(2*m)+b*x**(2*m+2))},0,U,n)}
 let seed=741204;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const cases=[{name:"quadratic",m:1,a:1,b:0},{name:"golden curvature",m:1,a:(1+Math.sqrt(5))/2,b:0},{name:"quartic",m:2,a:1,b:0},{name:"sextic",m:3,a:1,b:0},...Array.from({length:8},(_,i)=>({name:"random"+i,m:1,a:.5+rand()*1.5,b:rand()*2}))];
 let rows=[],err=0,exact=0;for(let c of cases){let es=[1e-4,1e-6,1e-8,1e-10,1e-12],T=[];for(let e of es){let t=time(e,c.m,c.a,c.b,2048),t2=time(e,c.m,c.a,c.b,4096);err=Math.max(err,Math.abs(t-t2)/t2);if(c.m===1&&c.b===0)exact=Math.max(exact,Math.abs(t2-2*Math.asinh(c.a/Math.sqrt(e))/c.a)/t2);T.push(t2)}
 let i=T.length-1,measured=c.m===1?(T[i]-T[i-1])/Math.log(100):Math.log(T[i]/T[i-1])/Math.log(100),pred=c.m===1?1/c.a:(c.m-1)/(2*c.m);rows.push({...c,measured,pred,rel:Math.abs(measured/pred-1),T})}
 // Arrival ensemble drawn independently, eps=e_max U^(1/shape), survival prob at crossing time corresponding to threshold eps.
 let survival=[];for(let shape of [.5,1,2]){let N=200000,counts=[0,0,0],qs=[.1,.03,.01],thresholds=qs.map(q=>q**(1/shape)*1e-4);for(let i=0;i<N;i++){let e=1e-4*rand()**(1/shape);for(let j=0;j<3;j++)counts[j]+=+(e<thresholds[j])}let T=thresholds.map(e=>time(e,1,1,0,4096));survival.push({shape,counts,qs,T,empiricalRate:Math.log(counts[0]/counts[2])/(T[2]-T[0]),expected:shape})}
 if(err>1e-8||exact>1e-10||rows.some(x=>x.rel>.015)||survival.some(x=>Math.abs(x.empiricalRate/x.expected-1)>.04))throw Error(JSON.stringify({err,exact,rows,survival}));
 return {seed:741204,quadratures:cases.length*5*2+9,draws:600000,err,exact,rows,survival};
};
console.log(JSON.stringify(experiment(),null,2));
```
RESUME HERE: manager audit requested for dominated-convergence bounds, survival constants, dimensionful clock and distinction between physical delay and discrete stationary spectrum. Next if nonduplicative: examine a genuinely autonomous periodic return (not imposed resets) and test whether independent preparation can preserve a logarithmic period hierarchy; do not infer arithmetic law from continuous dwell statistics. M74 manager retired restricted sequential strong-coupling captures as a supported spectral hierarchy generator. I73, PA73 and X75 accepted scoped analytical results by M74; integration pending separate manuscript update. No other lane or physical gate changed.
