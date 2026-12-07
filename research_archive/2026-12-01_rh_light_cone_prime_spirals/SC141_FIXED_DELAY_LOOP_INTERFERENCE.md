# SC141 — fixed-delay conservative loop interference: two independent density obstructions
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated ideal model; P1/G1 OPEN. Manager handoff: do not confuse exponentially many ordered histories with distinct physical arrival times. Static arm phases cannot affect interference between paths with equal traversal counts, although genuine coherent cancellation is large.

## Continuity
Read root AGENTS, native state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, native summary bd2478e2 (run 47865719259 PASS for native checks, not SC141), current BOARD through M142, SPIRAL_COMPUTATION b5cf0ec0, and SC140 exact commit ba1e2c240fe69cabe7efd02779e1be989739e48c. SC140 concluded conventional threshold conversion not an arithmetic spectrum and recommended closed-loop interference. M142 concerns magnetic section returns, not this transport junction. Full historic discussions and all ancillary graph records not recovered; no literature novelty claim. Native gates, registry, protected workflows, prior archive, schedule and other lanes untouched.

## Physical model and exact restrictions
Two directed, dispersionless lossless waveguide loops of fixed lengths ell_j=v tau_j and common speed v meet at a point junction. Complex envelopes satisfy (partial_t+v partial_x)u_j=0 on each oriented guide, with u(0,t)=S u(ell,t), where S is frequency-independent unitary, optionally with fixed phase shifters along each guide. Normalize time by tau_1, frequency by 1/tau_1; energy in this ideal envelope model is proportional to sum integral |u_j|^2 dx. Integrating the transport equation gives energy derivative v(sum |u_j(0)|^2 - sum |u_j(ell)|^2)=0 by unitarity. No arithmetic input. For finite pulse width, every path translates the pulse by its traversal time; delta arrivals below refer to ideal impulse response support (not a finite-energy delta pulse).

For m finite fixed delays, all ordered paths with total time <=T have delays in the set sum_j k_j tau_j, k_j nonnegative integers. Number of distinct positive times <= product_j(1+floor(T/tau_j))-1 = O(T^m), independent of the scattering amplitudes, interference and static phases. Cancellations only reduce support. If delays are rationally independent, distinct count vectors have different times, but different orderings with the same count vector coincide exactly. In contrast the count of distinct prime-log arrivals <=T is pi(exp T) ~ exp(T)/T by the prime number theorem, which is unconditional. Adding prime powers cannot decrease the count. No constant rescaling of time changes polynomial versus exponential growth. Thus **no finite network of constant positive propagation delays with instantaneous static junctions can realize all prime-log arrivals as separate orbit lengths**, even though its ordered path count can be exponential. This says nothing about networks with infinitely many lengths, dispersive storage, evolving geometry, nonlinear propagation, or orbit weights not identifiable with separate arrival times.

A second obstruction concerns the stationary eigenfrequencies, not arrival times. For the two-arm junction take R(alpha)=[[cos alpha,-sin alpha],[sin alpha,cos alpha]], 0<alpha<pi/2, and D=diag(exp(i(omega+h1)),exp(i(L omega+h2))). The transfer U=DR is unitary and stationary resonances satisfy det(I-U)=0. Define m=((1+L)omega+h1+h2)/2, d=((1-L)omega+h1-h2)/2. The exact unwrapped eigenphases are theta_±=m±acos(cos(alpha)cos(d)); direct characteristic polynomial verifies this. Since |d/d d acos(cos(alpha)cos(d))|<=1, both theta derivatives >=min(1,L)>0. Counting 2pi multiples in (a,b] gives a sum of two floor differences. Therefore
N(a,b]=(1+L)(b-a)/(2pi)+error, |error|<2.
This is valid for any static phases and positive L, irrespective of golden ratio. In physical units the slope is (tau_1+tau_2)/(2pi). It rules out both an exponentially growing prime-log eigenfrequency count and a Riemann-zero ordinate count growing as Omega log Omega (Riemann–von Mangoldt), under any fixed linear frequency rescaling. The proof concerns this two-arm model; do not extrapolate to arbitrary wave Hamiltonians or a nonlinear frequency coordinate. Mode counts are with multiplicity.

## Interference diagnostic
For a pulse prepared in input channel 1, after n traversals store two amplitudes a_n(k),b_n(k) with k traversals of arm 1. Update from k by a_{n+1}(k+1)=c a_n(k)-s b_n(k), b_{n+1}(k)=s a_n(k)+c b_n(k), c=cos alpha,s=sin alpha, with zero extension. This recurrence conserves sum_k(|a|²+|b|²) exactly by rotation and shifts. It is a traversal-count-resolved walk, not a common physical time snapshot. Adding static phases h_j after each exit multiplies both amplitudes at label (n,k) by exp(i[k h1+(n-k)h2]); induction shows intensity is invariant even though amplitudes and frequency resonances change. This cancellation applies to phases depending only on arms, not general path-order-sensitive scattering, additional internal degrees or time-dependent fields. For commensurate arms, different n can also arrive simultaneously; traversal-resolved intensity is not their fully coherent time-domain sum.

Control: replace each update by squared matrix elements (Markov update), equivalent to averaging independent uniform relative arm phases at each traversal step, not a static random medium. Compare total variation of coherent intensity and phase-scrambled ensemble on (k,arm). For balanced mixing the TV increases from 0.375 at n=4 to 0.8214236578 at n=80, despite exact energy conservation. Golden and sqrt(2) have identical traversal-resolved TV. Static phases likewise cannot alter this observable. A physical prediction is that phase shifters on arms move resonance roots while leaving count-resolved impulse intensity unchanged when resolved by distinct traversal counts; changing the mixing angle changes the coherent/dephased contrast but cannot change the asymptotic counting slope.

## Executed numerical receipts
Two identical local JavaScript batches (second execution below is the archived replay), ten configurations, 80 coherent, complex phased and Markov steps each per configuration, four cutoff counts per configuration and 55 bisection iterations per spectral crossing. No fitting. The prime benchmark uses a sieve up to floor(exp(16)) solely AFTER the wave-model definition. Length controls 1:L with L=phi,sqrt(2),2,4 and five seeded pseudorandom L, mixing and phase combinations. The binary rational random samples need not be irrational; only the finite distinct-time count at 1e-10 tolerance is reported. Balanced golden has 8,26,54,92 distinct arrival candidates at T=4,8,12,16 versus 16,429,14912,595341 prime-log arrivals; rational power-law choices have 4,8,12,16 distinct arrivals. These count all candidate paths, not just nonzero observed peaks. Across all setups maximum norm error 4.663e-15, maximum fixed-phase intensity difference 1.804e-15, maximum determinant residual 1.653e-12 and maximum spectral count discrepancy from linear slope 1.437 modes; assertions passed. Root locations checked by determinant evaluation but enumeration uses analytic eigenphases, not independent eigensolver. Physical unit scale and mixing angle investigator-selected, no calibration, ideal chiral transport, finite data, no lab validation or independent audit. No broad decisive falsification of RH-as-physics, nor new fundamental physical discovery. The fixed-delay model is decisively excluded as a direct spectrum generator by the two exact restrictions, not by a finite fit.

## Reproduction (JavaScript)
~~~javascript
function experiment(){
 const phi=(1+Math.sqrt(5))/2, pi=Math.PI, tau=2*pi, N=80;
 let seed=20261207;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const setups=[['golden',phi,pi/4,0,0],['sqrt2',Math.sqrt(2),pi/4,0,0],['power-linear',2,pi/4,0,0],['power-square',4,pi/4,0,0],['golden-flux',phi,pi/4,0.37,1.19],...Array.from({length:5},(_,i)=>['random'+i,1+rnd()*2,.2+1.1*rnd(),tau*rnd(),tau*rnd()])];
 let maxNorm=0,maxResidual=0,maxCountError=0,maxFlux=0;
 function bounce(angle){
  let c=Math.cos(angle),s=Math.sin(angle),a=[1],b=[0],p=[1],q=[0],tv=0,mid=[];
  for(let n=1;n<=N;n++){
   let A=Array(n+1).fill(0),B=A.slice(),P=A.slice(),Q=A.slice();
   for(let k=0;k<n;k++){A[k+1]+=c*a[k]-s*b[k];B[k]+=s*a[k]+c*b[k];P[k+1]+=c*c*p[k]+s*s*q[k];Q[k]+=s*s*p[k]+c*c*q[k]}
   a=A;b=B;p=P;q=Q;
   let norm=0,dist=0;for(let k=0;k<=n;k++){norm+=a[k]**2+b[k]**2;dist+=Math.abs(a[k]**2-p[k])+Math.abs(b[k]**2-q[k])}
   maxNorm=Math.max(maxNorm,Math.abs(norm-1));tv=dist/2;if([4,20,40,80].includes(n))mid.push([n,tv]);
  }return {tv:mid};
 }
 function fluxCheck(angle,h1,h2){
  const c=Math.cos(angle),s=Math.sin(angle);
  let ar=[1],ai=[0],br=[0],bi=[0],a=[1],b=[0];
  for(let n=1;n<=N;n++){
   let A=Array(n+1).fill(0),B=A.slice(),C=A.slice(),D=A.slice(),E=A.slice(),F=A.slice();
   for(let k=0;k<n;k++){
    const x=c*ar[k]-s*br[k],y=c*ai[k]-s*bi[k],u=s*ar[k]+c*br[k],v=s*ai[k]+c*bi[k];
    A[k+1]+=x*Math.cos(h1)-y*Math.sin(h1);B[k+1]+=x*Math.sin(h1)+y*Math.cos(h1);
    C[k]+=u*Math.cos(h2)-v*Math.sin(h2);D[k]+=u*Math.sin(h2)+v*Math.cos(h2);
    E[k+1]+=c*a[k]-s*b[k];F[k]+=s*a[k]+c*b[k];
   }
   ar=A;ai=B;br=C;bi=D;a=E;b=F;
   for(let k=0;k<=n;k++)maxFlux=Math.max(maxFlux,Math.abs(ar[k]**2+ai[k]**2-a[k]**2),Math.abs(br[k]**2+bi[k]**2-b[k]**2));
  }
 }
 const Ts=[4,8,12,16], lim=Math.floor(Math.exp(16)), sieve=new Uint8Array(lim+1);sieve[0]=sieve[1]=1;
 for(let i=2;i*i<=lim;i++)if(!sieve[i])for(let j=i*i;j<=lim;j+=i)sieve[j]=1;
 const pc=Ts.map(t=>{let count=0;for(let i=2;i<=Math.floor(Math.exp(t));i++)if(!sieve[i])count++;return count});
 const rows=[];
 for(const [name,L,a,h1,h2] of setups){
  const c=Math.cos(a), e=(w,sign)=>{let m=((1+L)*w+h1+h2)/2,d=((1-L)*w+h1-h2)/2;return m+sign*Math.acos(c*Math.cos(d))};
  const low=.1234567,high=1000.1234567, roots=[];
  for(const sign of [-1,1]){
   for(let k=Math.floor(e(low,sign)/tau)+1;k<=Math.floor(e(high,sign)/tau);k++){
    let l=low,r=high;for(let j=0;j<55;j++){let m=(l+r)/2;if(e(m,sign)<tau*k)l=m;else r=m;}
    const w=(l+r)/2, x=w+h1,y=L*w+h2;
    const dr=1-c*(Math.cos(x)+Math.cos(y))+Math.cos(x+y),di=-c*(Math.sin(x)+Math.sin(y))+Math.sin(x+y);
    maxResidual=Math.max(maxResidual,Math.hypot(dr,di));roots.push(w);
   }
  }
  const expected=(high-low)*(1+L)/tau,err=Math.abs(roots.length-expected);maxCountError=Math.max(maxCountError,err);if(err>=2)throw Error('count bound');
  const arrivals=Ts.map(T=>{let times=[];for(let j=0;j*L<=T;j++)for(let i=0;i+j*L<=T;i++)if(i+j>0)times.push(i+j*L);times.sort((a,b)=>a-b);return [times.length,times.filter((v,i)=>i===0||v-times[i-1]>1e-10).length]});
  fluxCheck(a,h1,h2);rows.push({name,L,angle:a,phases:[h1,h2],arrivals,modes:roots.length,expected,countError:err,...bounce(a)});
 }
 if(maxNorm>2e-12||maxFlux>2e-12||maxResidual>1e-10)throw Error(JSON.stringify({maxNorm,maxFlux,maxResidual}));
 return {Ts,primeCounts:pc,rows,maxNorm,maxFlux,maxResidual,maxCountError};
}
console.log(JSON.stringify(experiment(),null,2))
~~~

## Actual second batch
~~~json
{
  "Ts": [
    4,
    8,
    12,
    16
  ],
  "primeCounts": [
    16,
    429,
    14912,
    595341
  ],
  "rows": [
    {
      "name": "golden",
      "L": 1.618033988749895,
      "angle": 0.7853981633974483,
      "phases": [
        0,
        0
      ],
      "arrivals": [
        [
          8,
          8
        ],
        [
          26,
          26
        ],
        [
          54,
          54
        ],
        [
          92,
          92
        ]
      ],
      "modes": 417,
      "expected": 416.6730504921373,
      "countError": 0.3269495078627074,
      "tv": [
        [
          4,
          0.375
        ],
        [
          20,
          0.6701354980468748
        ],
        [
          40,
          0.7588661038571445
        ],
        [
          80,
          0.8214236577899786
        ]
      ]
    },
    {
      "name": "sqrt2",
      "L": 1.4142135623730951,
      "angle": 0.7853981633974483,
      "phases": [
        0,
        0
      ],
      "arrivals": [
        [
          9,
          9
        ],
        [
          29,
          29
        ],
        [
          61,
          61
        ],
        [
          104,
          104
        ]
      ],
      "modes": 385,
      "expected": 384.23402213117186,
      "countError": 0.7659778688281449,
      "tv": [
        [
          4,
          0.375
        ],
        [
          20,
          0.6701354980468748
        ],
        [
          40,
          0.7588661038571445
        ],
        [
          80,
          0.8214236577899786
        ]
      ]
    },
    {
      "name": "power-linear",
      "L": 2,
      "angle": 0.7853981633974483,
      "phases": [
        0,
        0
      ],
      "arrivals": [
        [
          8,
          4
        ],
        [
          24,
          8
        ],
        [
          48,
          12
        ],
        [
          80,
          16
        ]
      ],
      "modes": 478,
      "expected": 477.46482927568604,
      "countError": 0.5351707243139572,
      "tv": [
        [
          4,
          0.375
        ],
        [
          20,
          0.6701354980468748
        ],
        [
          40,
          0.7588661038571445
        ],
        [
          80,
          0.8214236577899786
        ]
      ]
    },
    {
      "name": "power-square",
      "L": 4,
      "angle": 0.7853981633974483,
      "phases": [
        0,
        0
      ],
      "arrivals": [
        [
          5,
          4
        ],
        [
          14,
          8
        ],
        [
          27,
          12
        ],
        [
          44,
          16
        ]
      ],
      "modes": 796,
      "expected": 795.7747154594767,
      "countError": 0.22528454052326197,
      "tv": [
        [
          4,
          0.375
        ],
        [
          20,
          0.6701354980468748
        ],
        [
          40,
          0.7588661038571445
        ],
        [
          80,
          0.8214236577899786
        ]
      ]
    },
    {
      "name": "golden-flux",
      "L": 1.618033988749895,
      "angle": 0.7853981633974483,
      "phases": [
        0.37,
        1.19
      ],
      "arrivals": [
        [
          8,
          8
        ],
        [
          26,
          26
        ],
        [
          54,
          54
        ],
        [
          92,
          92
        ]
      ],
      "modes": 416,
      "expected": 416.6730504921373,
      "countError": 0.6730504921372926,
      "tv": [
        [
          4,
          0.375
        ],
        [
          20,
          0.6701354980468748
        ],
        [
          40,
          0.7588661038571445
        ],
        [
          80,
          0.8214236577899786
        ]
      ]
    },
    {
      "name": "random0",
      "L": 2.0320347296074033,
      "angle": 0.24423963974695653,
      "phases": [
        5.4036797244932435,
        5.78025475572626
      ],
      "arrivals": [
        [
          6,
          6
        ],
        [
          20,
          20
        ],
        [
          42,
          42
        ],
        [
          72,
          72
        ]
      ],
      "modes": 484,
      "expected": 482.56331484331656,
      "countError": 1.4366851566834384,
      "tv": [
        [
          4,
          0.02349691963003077
        ],
        [
          20,
          0.4572951367386985
        ],
        [
          40,
          0.6347977410795209
        ],
        [
          80,
          0.7740830972510778
        ]
      ]
    },
    {
      "name": "random1",
      "L": 1.3824502965435386,
      "angle": 0.5035945435753093,
      "phases": [
        5.525315844657313,
        2.7798322982360637
      ],
      "arrivals": [
        [
          9,
          9
        ],
        [
          30,
          30
        ],
        [
          62,
          62
        ],
        [
          106,
          106
        ]
      ],
      "modes": 380,
      "expected": 379.17874136565604,
      "countError": 0.8212586343439625,
      "tv": [
        [
          4,
          0.21656398292078177
        ],
        [
          20,
          0.6529843503352879
        ],
        [
          40,
          0.745678525092593
        ],
        [
          80,
          0.8163865610408139
        ]
      ]
    },
    {
      "name": "random2",
      "L": 1.2598857516422868,
      "angle": 0.6415885776979849,
      "phases": [
        0.49675724635610463,
        5.435510187182636
      ],
      "arrivals": [
        [
          10,
          10
        ],
        [
          32,
          32
        ],
        [
          67,
          67
        ],
        [
          115,
          115
        ]
      ],
      "modes": 360,
      "expected": 359.6719881968133,
      "countError": 0.32801180318671186,
      "tv": [
        [
          4,
          0.3170766998900919
        ],
        [
          20,
          0.6560886200790519
        ],
        [
          40,
          0.7517231655536688
        ],
        [
          80,
          0.8172997427920865
        ]
      ]
    },
    {
      "name": "random3",
      "L": 1.7255769995972514,
      "angle": 1.0400648083304986,
      "phases": [
        0.7697535653142851,
        2.1055382103578935
      ],
      "arrivals": [
        [
          8,
          8
        ],
        [
          25,
          25
        ],
        [
          51,
          51
        ],
        [
          87,
          87
        ]
      ],
      "modes": 433,
      "expected": 433.7890522634794,
      "countError": 0.7890522634793911,
      "tv": [
        [
          4,
          0.3490754957697487
        ],
        [
          20,
          0.6855221342976656
        ],
        [
          40,
          0.7692742226277601
        ],
        [
          80,
          0.817888331805579
        ]
      ]
    },
    {
      "name": "random4",
      "L": 2.8114401819184422,
      "angle": 1.2675190574256703,
      "phases": [
        5.819007761395925,
        3.367901836527075
      ],
      "arrivals": [
        [
          6,
          6
        ],
        [
          17,
          17
        ],
        [
          34,
          34
        ],
        [
          56,
          56
        ]
      ],
      "modes": 607,
      "expected": 606.6095452513929,
      "countError": 0.3904547486071124,
      "tv": [
        [
          4,
          0.25636708988005596
        ],
        [
          20,
          0.6770149252123804
        ],
        [
          40,
          0.7591327636521288
        ],
        [
          80,
          0.8143513693283859
        ]
      ]
    }
  ],
  "maxNorm": 4.6629367034256575e-15,
  "maxFlux": 1.8041124150158794e-15,
  "maxResidual": 1.6528483833910327e-12,
  "maxCountError": 1.4366851566834384
}
~~~

RESUME HERE: P1/G1 remain OPEN. Distinct next question: can a conservative continuously evolving geometric delay, rather than a fixed finite alphabet, generate many distinct primitive return lengths with a measurable independent density? Require genuine phase-space returns rather than counting ordered paths or fitting lengths. Avoid duplicating M142 magnetic section-return work. Audit the two independent counting restrictions and distinction between count-resolved and physical-time intensity. No routine notification warranted.
