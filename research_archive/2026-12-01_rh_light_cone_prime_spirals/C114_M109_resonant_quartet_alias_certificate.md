# C114 — M109 exact resonance and grid alias certificate
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite arithmetic check; P1/G1 OPEN. Manager handoff; no routine notification.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (opening sections), BOARD blob 8bf31af4e97447ec54ede4dc72a15c7a670ebec2, M109 explicit handoff; C113 at c6a39d8489429ca17771b1a9a624ea207b24b4b4 preserved. No protected files changed. Unrelated CI not independently checked this run. Prior M109 already derives physical resonance and reports trajectory results; this is independent exact integer enumeration of phase-matching possibilities, not another trajectory sweep or claim of new physics.

Hypothesis: apparent autonomous mode multiplication measured in a Fourier collocation simulation might be enhanced by modulo-grid momentum conservation rather than actual translation-invariant continuum wave mixing. Test exactly at M109 rational shear and other dispersions; this is a falsifiable numerical-artifact prediction with a physically distinct low-band control.

For integer wavevectors a,b,d,k, the cubic term transfers to k=a-b+d, with resonance E(a)+E(d)=E(b)+E(k). For eta=p/q in M109, E(k)=q(kx²+ky²)+2p kx ky is proportional to physical omega(k), so equality is exact integer arithmetic (no tolerance). For physical momentum use a+d=b+k; on an N by N collocation grid it is instead congruence modulo N. Group ordered pairs (a,d) by their sum and summed energy. Sum squared group sizes to obtain all ordered resonant quartets; subtract 2M²-M trivial permutation quartets for M available modes. For wrapped groups the difference of squared group sums counts false alias quartets, all nontrivial. Each physical quartet is also modulo-grid. Counts are ordered, not independent interactions, do not weight amplitudes and do not predict actual transfer probabilities.

Independent exact result: for N divisible by 4, a=d=(N/4,0) and b=k=(-N/4,0) satisfy discrete energy equality for every eta, yet a+d-b-k=(N,0). Thus even nonzero rational shear cannot prevent all exact spurious grid resonances. This counterexample transfers to a mode already in the initial support if both +/-N/4 are populated; it demonstrates a false interaction, not automatic creation of a previously absent mode. For retained modes with |kx|,|ky|<=K and 4K<N, the coordinate mismatch is strictly less than N so congruence forces equality: all false cubic quartets are excluded in the projected cubic product. This is a sufficient bound for a *cubic convolution* with input and output restricted to that band; not a guarantee for an unfiltered exponential nonlinear split step, which contains higher powers. Padding or exact Galerkin projection is the independent control.

M109 three-carrier support O=(0,0), X=(1,0), Y=(0,1) closes resonantly to 4 modes in rectangular metric, stays at 3 for eta=1/4 and -2/5 in both exact and wrapped N=8 enumeration. A separable quartic power-law dispersion also closes to 4, showing the four-corner phenomenon is not specific to quadratic energy. Additional linear-absolute power and deterministic pseudorandom sign-even dispersion controls are numerical comparison dispersions, not claims of local material laws. Full grid counts include Nyquist convention [-N/2,N/2-1]. Low-band cutoff floor((N-1)/4) is investigator-selected by the proven sufficient inequality. Hash controls are not fitted; all integer arithmetic exactly representable as JS numbers for these grids (largest hashed pair sum <2^33; quartets bounded by 256^3 per grid). Closure is combinatorial possible support in resonant averaged dynamics, not a proof every allowed mode attains nonzero amplitude for arbitrary phases. No arithmetic or zeta input.

Executed V8: 18 full-grid pair-group enumerations, 18 low-band controls, 12 closure calculations, 9 explicit alias witnesses and six independent N=4 brute-force enumerations of 4096 ordered triples each. All assertions passed. No trajectory integration, no actual alias amplitude or continuum convergence test, no lab validation, no claim that M109 low-carrier results are contaminated by these high-mode interactions. No independent CI replay. No substantial new fundamental law or broad falsification. Manager: require dealiased or projected product when testing broad-support mode multiplication; compare identical initial physical band with padding and independent time refinement. Do not conflate resonance counts with temporal spectral density.

## Numerical receipt
```json
{
  "rows": [
    {
      "name": "rect",
      "N": 8,
      "K": 4,
      "M": 64,
      "physical": 9536,
      "wrapped": 17470,
      "falseAlias": 7934,
      "lowPhysical": 80,
      "lowFalse": 0
    },
    {
      "name": "shear1/4",
      "N": 8,
      "K": 4,
      "M": 64,
      "physical": 3296,
      "wrapped": 5694,
      "falseAlias": 2398,
      "lowPhysical": 8,
      "lowFalse": 0
    },
    {
      "name": "shear-2/5",
      "N": 8,
      "K": 4,
      "M": 64,
      "physical": 2512,
      "wrapped": 4562,
      "falseAlias": 2050,
      "lowPhysical": 8,
      "lowFalse": 0
    },
    {
      "name": "power1",
      "N": 8,
      "K": 4,
      "M": 64,
      "physical": 29904,
      "wrapped": 60142,
      "falseAlias": 30238,
      "lowPhysical": 80,
      "lowFalse": 0
    },
    {
      "name": "power4",
      "N": 8,
      "K": 4,
      "M": 64,
      "physical": 7696,
      "wrapped": 12894,
      "falseAlias": 5198,
      "lowPhysical": 80,
      "lowFalse": 0
    },
    {
      "name": "random-even",
      "N": 8,
      "K": 4,
      "M": 64,
      "physical": 1272,
      "wrapped": 2940,
      "falseAlias": 1668,
      "lowPhysical": 40,
      "lowFalse": 0
    },
    {
      "name": "rect",
      "N": 12,
      "K": 6,
      "M": 144,
      "physical": 60192,
      "wrapped": 117782,
      "falseAlias": 57590,
      "lowPhysical": 1040,
      "lowFalse": 0
    },
    {
      "name": "shear1/4",
      "N": 12,
      "K": 6,
      "M": 144,
      "physical": 24592,
      "wrapped": 45410,
      "falseAlias": 20818,
      "lowPhysical": 272,
      "lowFalse": 0
    },
    {
      "name": "shear-2/5",
      "N": 12,
      "K": 6,
      "M": 144,
      "physical": 18992,
      "wrapped": 35442,
      "falseAlias": 16450,
      "lowPhysical": 160,
      "lowFalse": 0
    },
    {
      "name": "power1",
      "N": 12,
      "K": 6,
      "M": 144,
      "physical": 275176,
      "wrapped": 526150,
      "falseAlias": 250974,
      "lowPhysical": 1984,
      "lowFalse": 0
    },
    {
      "name": "power4",
      "N": 12,
      "K": 6,
      "M": 144,
      "physical": 41328,
      "wrapped": 62518,
      "falseAlias": 21190,
      "lowPhysical": 1008,
      "lowFalse": 0
    },
    {
      "name": "random-even",
      "N": 12,
      "K": 6,
      "M": 144,
      "physical": 5128,
      "wrapped": 11404,
      "falseAlias": 6276,
      "lowPhysical": 288,
      "lowFalse": 0
    },
    {
      "name": "rect",
      "N": 16,
      "K": 8,
      "M": 256,
      "physical": 217024,
      "wrapped": 382670,
      "falseAlias": 165646,
      "lowPhysical": 5120,
      "lowFalse": 0
    },
    {
      "name": "shear1/4",
      "N": 16,
      "K": 8,
      "M": 256,
      "physical": 94656,
      "wrapped": 141262,
      "falseAlias": 46606,
      "lowPhysical": 1736,
      "lowFalse": 0
    },
    {
      "name": "shear-2/5",
      "N": 16,
      "K": 8,
      "M": 256,
      "physical": 74496,
      "wrapped": 109834,
      "falseAlias": 35338,
      "lowPhysical": 1224,
      "lowFalse": 0
    },
    {
      "name": "power1",
      "N": 16,
      "K": 8,
      "M": 256,
      "physical": 1320992,
      "wrapped": 2418398,
      "falseAlias": 1097406,
      "lowPhysical": 13664,
      "lowFalse": 0
    },
    {
      "name": "power4",
      "N": 16,
      "K": 8,
      "M": 256,
      "physical": 134960,
      "wrapped": 191118,
      "falseAlias": 56158,
      "lowPhysical": 4512,
      "lowFalse": 0
    },
    {
      "name": "random-even",
      "N": 16,
      "K": 8,
      "M": 256,
      "physical": 13192,
      "wrapped": 28732,
      "falseAlias": 15540,
      "lowPhysical": 936,
      "lowFalse": 0
    }
  ],
  "initial": [
    {
      "name": "rect",
      "physical": {
        "size": 4,
        "steps": [
          [
            "1,1"
          ]
        ]
      },
      "wrapped": {
        "size": 4,
        "steps": [
          [
            "1,1"
          ]
        ]
      }
    },
    {
      "name": "shear1/4",
      "physical": {
        "size": 3,
        "steps": []
      },
      "wrapped": {
        "size": 3,
        "steps": []
      }
    },
    {
      "name": "shear-2/5",
      "physical": {
        "size": 3,
        "steps": []
      },
      "wrapped": {
        "size": 3,
        "steps": []
      }
    },
    {
      "name": "power1",
      "physical": {
        "size": 16,
        "steps": [
          [
            "0,2",
            "1,1",
            "2,0"
          ],
          [
            "0,3",
            "1,2",
            "1,3",
            "2,1",
            "2,2",
            "3,0",
            "3,1"
          ],
          [
            "2,3",
            "3,2",
            "3,3"
          ]
        ]
      },
      "wrapped": {
        "size": 28,
        "steps": [
          [
            "0,2",
            "1,1",
            "2,0"
          ],
          [
            "-4,0",
            "0,-4",
            "0,3",
            "1,2",
            "1,3",
            "2,1",
            "2,2",
            "3,0",
            "3,1"
          ],
          [
            "-1,-3",
            "-2,-2",
            "-3,-1",
            "-4,-4",
            "-4,1",
            "-4,2",
            "-4,3",
            "1,-4",
            "2,-4",
            "2,3",
            "3,-4",
            "3,2",
            "3,3"
          ]
        ]
      }
    },
    {
      "name": "power4",
      "physical": {
        "size": 4,
        "steps": [
          [
            "1,1"
          ]
        ]
      },
      "wrapped": {
        "size": 4,
        "steps": [
          [
            "1,1"
          ]
        ]
      }
    },
    {
      "name": "random-even",
      "physical": {
        "size": 3,
        "steps": []
      },
      "wrapped": {
        "size": 3,
        "steps": []
      }
    }
  ],
  "witness": [
    {
      "N": 8,
      "name": "rect",
      "a": [
        2,
        0
      ],
      "b": [
        -2,
        0
      ],
      "d": [
        2,
        0
      ],
      "k": [
        -2,
        0
      ]
    },
    {
      "N": 8,
      "name": "shear1/4",
      "a": [
        2,
        0
      ],
      "b": [
        -2,
        0
      ],
      "d": [
        2,
        0
      ],
      "k": [
        -2,
        0
      ]
    },
    {
      "N": 8,
      "name": "shear-2/5",
      "a": [
        2,
        0
      ],
      "b": [
        -2,
        0
      ],
      "d": [
        2,
        0
      ],
      "k": [
        -2,
        0
      ]
    },
    {
      "N": 12,
      "name": "rect",
      "a": [
        3,
        0
      ],
      "b": [
        -3,
        0
      ],
      "d": [
        3,
        0
      ],
      "k": [
        -3,
        0
      ]
    },
    {
      "N": 12,
      "name": "shear1/4",
      "a": [
        3,
        0
      ],
      "b": [
        -3,
        0
      ],
      "d": [
        3,
        0
      ],
      "k": [
        -3,
        0
      ]
    },
    {
      "N": 12,
      "name": "shear-2/5",
      "a": [
        3,
        0
      ],
      "b": [
        -3,
        0
      ],
      "d": [
        3,
        0
      ],
      "k": [
        -3,
        0
      ]
    },
    {
      "N": 16,
      "name": "rect",
      "a": [
        4,
        0
      ],
      "b": [
        -4,
        0
      ],
      "d": [
        4,
        0
      ],
      "k": [
        -4,
        0
      ]
    },
    {
      "N": 16,
      "name": "shear1/4",
      "a": [
        4,
        0
      ],
      "b": [
        -4,
        0
      ],
      "d": [
        4,
        0
      ],
      "k": [
        -4,
        0
      ]
    },
    {
      "N": 16,
      "name": "shear-2/5",
      "a": [
        4,
        0
      ],
      "b": [
        -4,
        0
      ],
      "d": [
        4,
        0
      ],
      "k": [
        -4,
        0
      ]
    }
  ],
  "brute": [
    {
      "name": "rect",
      "phys": 848,
      "alias": 1110
    },
    {
      "name": "shear1/4",
      "phys": 544,
      "alias": 650
    },
    {
      "name": "shear-2/5",
      "phys": 544,
      "alias": 666
    },
    {
      "name": "power1",
      "phys": 1096,
      "alias": 1734
    },
    {
      "name": "power4",
      "phys": 832,
      "alias": 1078
    },
    {
      "name": "random-even",
      "phys": 584,
      "alias": 700
    }
  ]
}
```

## Replay
Save JS block as c114.js and run node c114.js.
```javascript
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const mode=(N)=>Array.from({length:N*N},(_,i)=>[Math.floor(i/N)-N/2,i%N-N/2]);
 const wrap=(x,N)=>((x+N/2)%N+N)%N-N/2;
 const models=[
 ['rect',([x,y])=>x*x+y*y],
 ['shear1/4',([x,y])=>4*(x*x+y*y)+2*x*y],
 ['shear-2/5',([x,y])=>5*(x*x+y*y)-4*x*y],
 ['power1',([x,y])=>Math.abs(x)+Math.abs(y)],
 ['power4',([x,y])=>x**4+y**4],
 ['random-even',([x,y])=>{x=Math.abs(x);y=Math.abs(y);return (Math.imul(x+391,1597334677)^Math.imul(y+417,3812015801))>>>0}]
 ];
 function count(N,K,energy){
  const m=mode(N).filter(([x,y])=>Math.abs(x)<=K&&Math.abs(y)<=K), phys=new Map(),alias=new Map();
  for(const a of m)for(const d of m){
   let x=a[0]+d[0],y=a[1]+d[1],e=energy(a)+energy(d);
   const p=x+','+y+','+e,q=wrap(x,N)+','+wrap(y,N)+','+e;
   phys.set(p,(phys.get(p)||0)+1);alias.set(q,(alias.get(q)||0)+1);
  }
  const sq=m=>[...m.values()].reduce((s,v)=>s+v*v,0);
  const P=sq(phys),A=sq(alias),trivial=2*m.length**2-m.length;
  assert(P>=trivial&&A>=P,'counts');
  return {N,K,M:m.length,physical:P-trivial,wrapped:A-trivial,falseAlias:A-P};
 }
 function closure(initial,N,e,mod){
  let s=new Map(initial.map(a=>[a.join(','),a])),steps=[];
  for(let j=0;j<N*N;j++){
   let m=[...s.values()],add=new Map();
   for(let a of m)for(let b of m)for(let d of m){
    let k=[a[0]-b[0]+d[0],a[1]-b[1]+d[1]];
    if(mod)k=k.map(x=>wrap(x,N));
    if(k.some(x=>x< -N/2||x>=N/2))continue;
    if(e(k)+e(b)===e(a)+e(d)&&!s.has(k.join(',')))add.set(k.join(','),k);
   }
   if(!add.size)break;
   steps.push([...add.keys()].sort());for(const [k,v] of add)s.set(k,v);
  }
  return {size:s.size,steps};
 }
 let rows=[],initial=[],witness=[];
 for(const N of [8,12,16]){
  for(const [name,e] of models){
   let full=count(N,N/2,e),low=count(N,Math.floor((N-1)/4),e);
   assert(low.falseAlias===0,'quarter-band guard');
   rows.push({name,...full,lowPhysical:low.physical,lowFalse:low.falseAlias});
   if(N===8){
    let a=closure([[0,0],[1,0],[0,1]],N,e,false),b=closure([[0,0],[1,0],[0,1]],N,e,true);
    initial.push({name,physical:a,wrapped:b});
    if(name==='rect'||name==='power4')assert(a.size===4&&b.size===4,'rectangle closure');
    if(name.startsWith('shear'))assert(a.size===3&&b.size===3,'shear closure');
   }
   if(name==='rect'||name.startsWith('shear')){
    let a=[N/4,0],b=[-N/4,0],d=a,k=b;
    assert(wrap(a[0]-b[0]+d[0],N)===k[0]&&a[0]-b[0]+d[0]!==k[0]&&e(a)+e(d)===e(b)+e(k),'exact alias witness');
    witness.push({N,name,a,b,d,k});
   }
  }
 }
 let brute=[];
 for(const [name,e] of models){
  const N=4,m=mode(N);let phys=0,alias=0;
  for(const a of m)for(const b of m)for(const d of m){
   let k=[a[0]-b[0]+d[0],a[1]-b[1]+d[1]],w=k.map(x=>wrap(x,N));
   if(k.every(x=>x>=-N/2&&x<N/2)&&e(k)+e(b)===e(a)+e(d))phys++;
   if(e(w)+e(b)===e(a)+e(d))alias++;
  }
  let p=count(N,N/2,e),t=2*m.length**2-m.length;
  assert(phys-t===p.physical&&alias-t===p.wrapped,'independent triple count');
  brute.push({name,phys,alias});
 }
 return {rows,initial,witness,brute};
}
console.log(JSON.stringify(run(),null,2));
```
