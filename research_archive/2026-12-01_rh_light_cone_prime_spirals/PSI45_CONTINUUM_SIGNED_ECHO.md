# PSI45 — 2026-12-04 — signed path permutations in a continuum acoustic star

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped exact echo cancellation and finite energy ledger; P1/G1 OPEN. No notification: conventional linear wave interference, not an independently generated arithmetic law.

Preflight: root AGENTS (read), continuity protocol (read), research state d5399d3e and Cathedral log 65e391bc (head sections), research protocol ca67d897 (head), manager BOARD f81f1154 (M55 latest: continuum branching joint flux), owned SPIRAL_INTERACTIONS (main file ends PSI21), latest PSI44 full commit 2d9375b514720e207614024fc0a88b550e8b9397 and conversation. Dedicated AGENTS absent (404); older archives and full conversations not exhaustively recovered; CI not independently retrieved this session. Prior PSI35 addressed branching probabilities, PSI43/44 discrete dark eigenmodes. Here analyze actual continuum travel-time path permutations with simultaneous escape and return fluence, not another imposed log-time or dark-eigenmode sweep. Known graph scattering context: https://link.springer.com/article/10.1007/s13324-020-00455-3 and https://arxiv.org/abs/nlin/0207049 (search excerpts checked; no priority claim). User overrides Cathedral queue for this separate lane; no old gates/registry/workflows edits.

## Physical construction and exact prediction

A lossless acoustic junction joins one semi-infinite measurement lead (0) and three rigidly terminated, otherwise homogeneous arms (1,2,3). All are one-dimensional nondispersive lines. Independently measured characteristic volume-flow admittances Y_j>0, speeds c_j and lengths L_j give w_j=Y_j/sum(Y), v_j=sqrt(w_j), and round-trip times d_j=2L_j/c_j (seconds). Pressure is continuous at the junction, net volume flux zero. Normalize incoming/outgoing pressure waves by sqrt(Y_j), so squared amplitude integrated over time is energy (with common convention factor). Then b=S a with S=2vv^T-I: solve common pressure from sum of inward flow, and subtract incoming pressure from total. v^T v=1, S^T S=I, reciprocal and lossless. At the rigid terminal pressure reflection is +1. Each outgoing arm waveform returns unchanged after d_j. There is no external actuation after the incident pulse; no arithmetic frequencies in the dynamics. Uniform, power, random, and explicitly golden geometry controls chosen independently of target zeta frequencies. The golden control is intentionally supplied, never emergent.

For incident waveform f of unit integrated energy, output is sum over finite paths at any bounded observation time; each path is a shifted copy of f with signed coefficient product of S entries. A path with arm sequence i1,...,im arrives at time sum_r d_ir and has coefficient S_(0,im) S_(im,im-1)...S_(i1,0). Thus permutations with the same multiset ALWAYS arrive together even for rationally independent delays. Travel-time degeneracy is not prime factorization of independent eigenfrequencies. Fourier transform has phases exp(i omega sum d_ir); logarithms enter only if separately specified d_i proportional to log(scale_i).

Fix distinct i,j and assume at t=2d_i+d_j there are no other count vectors with that total delay. Exactly three ordered paths contribute: iji (all off-diagonal) with amplitude A=16 w_0 w_i^2 w_j, and iij,jii each amplitude A(2w_i-1)/(2w_i). Their total is

B = A(3-1/w_i) = 16 w_0 w_i w_j(3w_i-1).

Hence at w_i=1/3 the complete echo vanishes although all three paths are nonzero. The sign reverses across w_i=1/3. In an intensity-only control with independent phase randomization of path contributions, mean echo energy = A^2[1+2((2w_i-1)/(2w_i))^2], strictly positive there. The exact two-return echo at d_i+d_j, if isolated, instead doubles the incoherent energy (two equal positive terms). These contrasts come from signed reflection, not any statistical prime assumption. The intensity-only recursion is a classical stochastic null; it is not an alternative deterministic Hamiltonian trajectory, and no physical phase-randomization mechanism is presumed.

Equal d arms give independent check: the internal matrix C=2v_int v_int^T-I has bright eigenvalue 1-2w_0 and dark eigenvalue -1. Lead input launches only bright vector; nth return n>=1 has amplitude 4w_0(1-w_0)(1-2w_0)^(n-1). Total echo energy plus prompt energy sums to one (for 0<w_0<1). This is ordinary geometric decay in return number with calibrated ratio, not autonomous log spacing. A single canceled echo is not confinement and does not imply asymptotic tail properties.

## Numerical certificate: exact finite delay-line recurrence

Integer delay ticks specify rational physical round trips. Base=100003 ticks; time unit for comparisons one base round trip. Choose incident waveform with support narrower than one tick; all distinct event pulses then disjoint, so a finite exact pulse-energy ledger (integrate each pulse) applies without sampling a PDE. Different count vectors can collide in rational controls; explicitly enumerate at the predicted echo and only assert isolated formula where unique. The golden control enforces d3=d1+d2 while approximating the golden ratio using integer ticks; its extra path family d1+d3=2d1+d2 spoils the isolated cancellation. This tests the additive relation, not exact irrational phi or an emergent scale. No fitted material constants. Generic delays have no imposed hierarchy and randomized positive admittances are controls, not Cathedral operators. Finite pulse width and nondispersive approximation are explicit idealizations; lab bandwidth and near-collision resolution may limit this test.

The event recurrence aggregates coherent amplitudes per port and arrival tick, then applies S. Separately applies |S|^2 to incoming intensities. Measure escaped energy E and incoherent F, remaining in-flight I,J, integrated returned fluences R,Q (can exceed 1 because repeated passages), and verify independently against pending pulse inventory. Each outgoing pulse in a given arm at a given time has exactly one next arrival, so there is no unaccounted overlap along that arm. Oppositely directed waves have additive acoustic energy density in this 1D model. All measurements are at complete pulse boundaries. Event counts are distinct return times including injection, not number of ordered paths. No asymptotic extrapolation or prime-statistics claim.

Executed twice in JavaScript sandbox. 14 configurations per execution: isolated cancellation, two admittance detunings, equal delays, golden/additive relation, generic power-law delays, eight seeded random controls. Each ends at 16 base round trips. Maximum energy/inventory residual 1.5543122344752192e-15, max junction discrepancy 1.1102230246251565e-16; all assertions passed. At the isolated null echo measured amplitude -2.0816681711721685e-17, incoherent energy 0.011851851851851846; total escape 0.9468034192169449, retained 0.0531965807830554. Detuned amplitudes -0.03583999999999998 and 0.04255999999999999. Golden control amplitude 0.23111111111111113 despite same admittance, because two different count vectors collide; generic power control has isolated cancellation. Maximum event count 291. No lab, CI or independent audit executed.

Executed reproduction (JavaScript, e.g. node; entire recurrence):
~~~javascript
function run(w,d,H){
 const n=w.length, S=w.map((x,i)=>w.map((y,j)=>2*Math.sqrt(x*y)-(i===j?1:0)));
 const times=new Map(); function add(t,j,a,p){if(!times.has(t))times.set(t,{a:Array(n).fill(0),p:Array(n).fill(0)});let z=times.get(t);z.a[j]+=a;z.p[j]+=p;}
 add(0,0,1,1);let E=0,F=0,I=1,J=1,err=0,local=0,R=0,Q=0;const echos={};let count=0;
 while(times.size){let t=Math.min(...times.keys());if(t>H)break;let z=times.get(t);times.delete(t);let b=S.map(row=>row.reduce((s,x,j)=>s+x*z.a[j],0)),q=S.map(row=>row.reduce((s,x,j)=>s+x*x*z.p[j],0));let a2=z.a.reduce((s,x)=>s+x*x,0), b2=b.reduce((s,x)=>s+x*x,0),p2=z.p.reduce((s,x)=>s+x,0),q2=q.reduce((s,x)=>s+x,0);local=Math.max(local,Math.abs(a2-b2),Math.abs(p2-q2));E+=b[0]**2;F+=q[0];I-=a2;J-=p2;I+=b2-b[0]**2;J+=q2-q[0];if(t>0){R+=a2;Q+=p2;}echos[t]=[b[0],q[0]];count++;for(let j=1;j<n;j++)add(t+d[j-1],j,b[j],q[j]);err=Math.max(err,Math.abs(E+I-1),Math.abs(F+J-1));}
 let pending=0,pendp=0;for(let z of times.values()){pending+=z.a.reduce((s,x)=>s+x*x,0);pendp+=z.p.reduce((s,x)=>s+x,0)}
 err=Math.max(err,Math.abs(pending-I),Math.abs(pendp-J));if(err>1e-10||local>1e-12)throw Error("energy");return {E,F,I,J,R,Q,err,local,count,echos};
}
function test(){
 const phi=(1+Math.sqrt(5))/2, base=100003, d0=[base,141421,314159], w0=[.2,1/3,.25,1-.2-1/3-.25], sets=[["null",w0,d0],["detune-low",[.2,.28,.25,.27],d0],["detune-high",[.2,.38,.25,.17],d0],["uniform",[.25,.25,.25,.25],[base,base,base]],["golden",w0,[base,Math.round(base*phi),base+Math.round(base*phi)]],["power",w0,[base,Math.round(base*2**1.37),Math.round(base*3**1.37)]]];let seed=71204;function rng(){seed=(1664525*seed+1013904223)>>>0;return seed/2**32;}for(let i=0;i<8;i++){let w=Array.from({length:4},()=>.2+rng());let a=w.reduce((s,x)=>s+x,0);w=w.map(x=>x/a);sets.push(["random"+i,w,[base,Math.round(base*(1.2+rng())),Math.round(base*(2.3+rng()))]])}
 const out=[];for(let [name,w,d] of sets){let r=run(w,d,16*base);let t=2*d[0]+d[1],observed=r.echos[t];let matches=[];for(let i=0;i<=Math.floor(t/d[0]);i++)for(let j=0;j<=Math.floor(t/d[1]);j++)for(let k=0;k<=Math.floor(t/d[2]);k++)if(i*d[0]+j*d[1]+k*d[2]===t)matches.push([i,j,k]);let alt=16*w[0]*w[1]**2*w[2],pred=alt*(3-1/w[1]);let predP=alt**2*(1+2*((2*w[1]-1)/(2*w[1]))**2);if(matches.length===1){if(Math.abs(observed[0]-pred)>1e-12||Math.abs(observed[1]-predP)>1e-12)throw Error("echo");}out.push({name,w,d,matches,observed,pred,predP,...Object.fromEntries(Object.entries(r).filter(([k])=>k!=="echos"))})}return out;
}
console.log(JSON.stringify(test(),null,2));
~~~

Full second execution receipts:
~~~json
[
  {
    "name": "null",
    "w": [
      0.2,
      0.3333333333333333,
      0.25,
      0.21666666666666673
    ],
    "d": [
      100003,
      141421,
      314159
    ],
    "matches": [
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      -2.0816681711721685e-17,
      0.011851851851851846
    ],
    "pred": 0,
    "predP": 0.011851851851851855,
    "E": 0.9468034192169449,
    "F": 0.9033154368958431,
    "I": 0.0531965807830554,
    "J": 0.0966845631041563,
    "R": 2.032305859331152,
    "Q": 2.535265146128777,
    "err": 1.1102230246251565e-15,
    "local": 2.7755575615628914e-17,
    "count": 247
  },
  {
    "name": "detune-low",
    "w": [
      0.2,
      0.28,
      0.25,
      0.27
    ],
    "d": [
      100003,
      141421,
      314159
    ],
    "matches": [
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      -0.03583999999999998,
      0.0087908352
    ],
    "pred": -0.03583999999999999,
    "predP": 0.008790835200000003,
    "E": 0.9465946092999212,
    "F": 0.9072248654555062,
    "I": 0.053405390700079665,
    "J": 0.09277513454449522,
    "R": 2.046610907982834,
    "Q": 2.564935483592005,
    "err": 1.5543122344752192e-15,
    "local": 5.551115123125783e-17,
    "count": 247
  },
  {
    "name": "detune-high",
    "w": [
      0.2,
      0.38,
      0.25,
      0.17
    ],
    "d": [
      100003,
      141421,
      314159
    ],
    "matches": [
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      0.04255999999999999,
      0.0160064512
    ],
    "pred": 0.04255999999999998,
    "predP": 0.0160064512,
    "E": 0.9475607980161459,
    "F": 0.8986382104245216,
    "I": 0.05243920198385371,
    "J": 0.101361789575478,
    "R": 2.0150353717331475,
    "Q": 2.492556344848849,
    "err": 6.661338147750939e-16,
    "local": 1.1102230246251565e-16,
    "count": 247
  },
  {
    "name": "uniform",
    "w": [
      0.25,
      0.25,
      0.25,
      0.25
    ],
    "d": [
      100003,
      100003,
      100003
    ],
    "matches": [
      [
        0,
        0,
        3
      ],
      [
        0,
        1,
        2
      ],
      [
        0,
        2,
        1
      ],
      [
        0,
        3,
        0
      ],
      [
        1,
        0,
        2
      ],
      [
        1,
        1,
        1
      ],
      [
        1,
        2,
        0
      ],
      [
        2,
        0,
        1
      ],
      [
        2,
        1,
        0
      ],
      [
        3,
        0,
        0
      ]
    ],
    "observed": [
      0.1875,
      0.10546875
    ],
    "pred": -0.0625,
    "predP": 0.01171875,
    "E": 0.999999999825377,
    "F": 0.9924830531817861,
    "I": 1.7462298274040222e-10,
    "J": 0.00751694681821391,
    "R": 0.9999999997671694,
    "Q": 2.9699322127271444,
    "err": 0,
    "local": 0,
    "count": 17
  },
  {
    "name": "golden",
    "w": [
      0.2,
      0.3333333333333333,
      0.25,
      0.21666666666666673
    ],
    "d": [
      100003,
      161808,
      261811
    ],
    "matches": [
      [
        1,
        0,
        1
      ],
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      0.23111111111111113,
      0.03855802469135804
    ],
    "pred": 0,
    "predP": 0.011851851851851855,
    "E": 0.9440806756604923,
    "F": 0.9150071492421629,
    "I": 0.055919324339508004,
    "J": 0.08499285075783751,
    "R": 1.9334370635081326,
    "Q": 2.5930088059404555,
    "err": 4.440892098500626e-16,
    "local": 5.551115123125783e-17,
    "count": 93
  },
  {
    "name": "power",
    "w": [
      0.2,
      0.3333333333333333,
      0.25,
      0.21666666666666673
    ],
    "d": [
      100003,
      258478,
      450473
    ],
    "matches": [
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      -2.0816681711721685e-17,
      0.011851851851851846
    ],
    "pred": 0,
    "predP": 0.011851851851851855,
    "E": 0.9080502258239692,
    "F": 0.8193671083973803,
    "I": 0.09194977417603116,
    "J": 0.18063289160261956,
    "R": 1.8163048384337188,
    "Q": 2.129435600959613,
    "err": 4.440892098500626e-16,
    "local": 2.7755575615628914e-17,
    "count": 113
  },
  {
    "name": "random0",
    "w": [
      0.2905741869901106,
      0.26750255816444624,
      0.27817938553387855,
      0.16374386931156462
    ],
    "d": [
      100003,
      164754,
      292648
    ],
    "matches": [
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      -0.06832507558671018,
      0.02150452717230656
    ],
    "pred": -0.06832507558671018,
    "predP": 0.021504527172306557,
    "E": 0.9527172033041873,
    "F": 0.9227730941780898,
    "I": 0.04728279669581288,
    "J": 0.07722690582191005,
    "R": 2.213734581982603,
    "Q": 2.6998873517952724,
    "err": 6.661338147750939e-16,
    "local": 5.551115123125783e-17,
    "count": 228
  },
  {
    "name": "random1",
    "w": [
      0.47929670286396087,
      0.2584112578906334,
      0.11287916931478527,
      0.14941286993062047
    ],
    "d": [
      100003,
      207785,
      240337
    ],
    "matches": [
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      -0.05027831483270108,
      0.00918229098215877
    ],
    "pred": -0.05027831483270106,
    "predP": 0.00918229098215877,
    "E": 0.9612921836750098,
    "F": 0.943839668138066,
    "I": 0.03870781632498963,
    "J": 0.05616033186193432,
    "R": 2.4268701513317836,
    "Q": 2.8077025659733024,
    "err": 8.881784197001252e-16,
    "local": 5.551115123125783e-17,
    "count": 217
  },
  {
    "name": "random2",
    "w": [
      0.11565627106191406,
      0.14714006302451513,
      0.4693403184535001,
      0.26786334746007073
    ],
    "d": [
      100003,
      210033,
      293475
    ],
    "matches": [
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      -0.07138273842865026,
      0.004420351592920984
    ],
    "pred": -0.07138273842865027,
    "predP": 0.004420351592920984,
    "E": 0.9200678542683566,
    "F": 0.8608996977410027,
    "I": 0.07993214573164314,
    "J": 0.13910030225899742,
    "R": 1.6188612886605995,
    "Q": 1.9674635904258928,
    "err": 4.440892098500626e-16,
    "local": 5.551115123125783e-17,
    "count": 184
  },
  {
    "name": "random3",
    "w": [
      0.2830095854532666,
      0.3426499605510072,
      0.25634181389679345,
      0.11799864009893275
    ],
    "d": [
      100003,
      184897,
      254458
    ],
    "matches": [
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      0.011116581093096989,
      0.026406405765062774
    ],
    "pred": 0.01111658109309698,
    "predP": 0.02640640576506277,
    "E": 0.9542679413320689,
    "F": 0.9217611681904637,
    "I": 0.04573205866793125,
    "J": 0.0782388318095363,
    "R": 2.1832598611188145,
    "Q": 2.6620412771336954,
    "err": 8.881784197001252e-16,
    "local": 5.551115123125783e-17,
    "count": 230
  },
  {
    "name": "random4",
    "w": [
      0.1389031943802656,
      0.41073262586857906,
      0.23035349659415577,
      0.22001068315699962
    ],
    "d": [
      100003,
      142840,
      253147
    ],
    "matches": [
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      0.04882524963279362,
      0.008163849584412524
    ],
    "pred": 0.048825249632793645,
    "predP": 0.00816384958441253,
    "E": 0.9465024696904367,
    "F": 0.9002857851507787,
    "I": 0.05349753030956354,
    "J": 0.09971421484922116,
    "R": 1.8708330906911093,
    "Q": 2.3585486386971595,
    "err": 6.661338147750939e-16,
    "local": 2.7755575615628914e-17,
    "count": 290
  },
  {
    "name": "random5",
    "w": [
      0.12532989241213086,
      0.2453701082014178,
      0.11950232290603992,
      0.5097976764804115
    ],
    "d": [
      100003,
      180808,
      234847
    ],
    "matches": [
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      -0.015516545887175236,
      0.0006564819932166047
    ],
    "pred": -0.015516545887175241,
    "predP": 0.0006564819932166048,
    "E": 0.9399970999699541,
    "F": 0.8892889155064895,
    "I": 0.06000290003004647,
    "J": 0.11071108449351044,
    "R": 1.7556651409497235,
    "Q": 2.199557281727382,
    "err": 8.881784197001252e-16,
    "local": 1.1102230246251565e-16,
    "count": 249
  },
  {
    "name": "random6",
    "w": [
      0.10030966965650316,
      0.38303827265567586,
      0.3900279198170107,
      0.12662413787081037
    ],
    "d": [
      100003,
      145482,
      247949
    ],
    "matches": [
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      0.03575373793018446,
      0.010007974958683838
    ],
    "pred": 0.03575373793018445,
    "predP": 0.010007974958683838,
    "E": 0.9435825458240983,
    "F": 0.8892629694158704,
    "I": 0.05641745417590192,
    "J": 0.11073703058413006,
    "R": 1.6683123533798125,
    "Q": 2.016929879739887,
    "err": 4.440892098500626e-16,
    "local": 1.1102230246251565e-16,
    "count": 291
  },
  {
    "name": "random7",
    "w": [
      0.15477033050770106,
      0.31723274117792,
      0.22342599618973277,
      0.3045709321246462
    ],
    "d": [
      100003,
      152682,
      232482
    ],
    "matches": [
      [
        2,
        1,
        0
      ]
    ],
    "observed": [
      -0.00847778704672663,
      0.005158332195275403
    ],
    "pred": -0.008477787046726632,
    "predP": 0.005158332195275405,
    "E": 0.9504160521600898,
    "F": 0.9122750440131063,
    "I": 0.04958394783990872,
    "J": 0.0877249559868925,
    "R": 1.9577439758544224,
    "Q": 2.494952174204463,
    "err": 1.4432899320127035e-15,
    "local": 2.7755575615628914e-17,
    "count": 291
  }
]
~~~

## Manager handoff / resume here

A signed cancellation arises without prime-log frequencies from ordinary reciprocal path permutations, and survives all isolated-delay geometry changes. Additive golden delay coincidence can remove it, rather than protect it. This is a falsifiable acoustic network prediction: calibrate Y and d independently; inject short phase-resolved pulse; measure signed echo at 2d_i+d_j while sweeping Y_i through one third of total. Record other path coincidences and transmitted/returned fluence; independently control pulse width and terminal losses. No claim of novelty, universal half exponent, fundamental law or independent arithmetic selection. The remaining issue is to produce travel-time or action distributions dynamically rather than specifying fixed lengths. Next distinct attempt: investigate continuum branching with reciprocal moving boundaries and explicitly measured mechanical work, without reusing the PSI44 instantaneous dark-state argument; if overlapping with scattering specialist, choose a different continuum return observable. No schedule or shared-board edits. 
