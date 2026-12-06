# SC124 — 2026-12-06 — Four-direction resonant support expansion versus exact energy confinement

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for support-closure theorem and energy inequality. Numerical test of averaged dynamics only. P1/G1 OPEN. Manager handoff: SC123 confinement is geometry-specific, not a general prohibition on autonomous mixing; support accessibility is not proof of actual infinite cascade or arithmetic spectrum. No fundamental discovery notification.

Preflight: root AGENTS read; project AGENTS absent (404); state 91e1c96f, log 4fccb595 (first 45 lines), protocol ca67d897, continuity 61459cfd, prior CI summary 92b07939 (47710191232; predates this work), BOARD e2842edc (M124 tail), SPIRAL_COMPUTATION b5cf0ec0, SC123 abce15b0 and its exact commit 9fe3534319ac3533689e2eb42f545c6a1236595a. Full 23 Nov–1 Dec transcripts and complete older archive not recovered. Current user correction supersedes Cathedral queue/registry work; no old gate, workflow, board or schedule edits.

## Independent physical mechanism

Continue SC123's square periodic reciprocal two-branch Hamiltonian with dimensionless source dispersion w_k=|k|² and receiver W_q=|q|²/2+2d, k,q integer wavevectors in inverse length units. Time t=omega0*t_phys; slow time tau=g*t, with g the dimensionless quadratic interaction strength in common normalized action units. Material gap d is investigator-selected, not inferred from arithmetic. In the finite weak-coupling averaged model, only triads (k,l,q=k+l) with |k-l|²=4d occur. Hamiltonian V=sum_{unordered resonant pairs} (a_k a_l conj(b_q)+c.c.). Canonical i a'=partial V/partial conj(a), i b'=partial V/partial conj(b). Q=sum |a|²+2sum |b|², P=sum k|a|²+sum q|b|², E=sum |k|² |a|²+sum W_q |b|², and V are all conserved: each monomial balances the respective weights by its resonance and momentum identities; V by autonomous Hamiltonian flow. Fixed finite cutoff permits ordinary O(g) averaging on fixed slow-time intervals as in SC123; not a uniform-in-band estimate.

For d=1 each center m=q/2 admits two unoriented offsets (1,0),(0,1); SC123's rotated-coordinate marginals give finite support confinement. For d=5, each center has four unoriented offsets (2,1),(2,-1),(1,2),(1,-2). All endpoints lie on the same radius sqrt(5). Define structural support closure: mark receiver if both endpoints marked; mark either source if other source and its receiver marked. Equivalently, any three endpoints of two distinct opposite pairs at one center permit the fourth. This closure is an invariant coordinate subspace of the averaged ODE, but membership need NOT imply nonzero actual amplitude (cancellation possible).

THEOREM: for d=5, source seed square [-3,3]^2 of integer modes with empty receivers has structural source closure all of Z². Proof by induction: suppose square [-L,L]^2 marked, L>=3. Fill right outer strip x=L+1 and 0<=y<=L-1 using center m=(L-1,y-1), pair offsets (2,1) (target and known partner) and (1,2) (both known). Coordinates of known endpoints are (L-3,y-2), (L,y+1), (L-2,y-3), all in old square. Reflect in y for negative y and apply square symmetries for the other strips. Fill endpoint (L+1,L) using center (L-1,L-1), target offset (2,1), other pair (2,-1) with already marked endpoints (L+1,L-2),(L-3,L) and known partner (L-3,L-2); reflect/rotate. All outer strips except corners now marked. Fill corner (L+1,L+1) at center (L-1,L), offset (2,1), known partner (L-3,L-1) and alternate pair (2,-1) with endpoints (L+1,L-1),(L-3,L+1) in the strips. Rotate/reflect to obtain every corner. Therefore each enlarged square is marked after finitely many steps. The proof also works with finite square truncations K>=3 up to the last layer. In contrast SC123's d=1 bound keeps |k_x +/- k_y|<=6 for this seed. This removes the previous structural obstruction without presupposing any logarithmic frequencies.

Crucial distinction: even in the unbounded closure, conserved positive E implies for any R>0 that sum_{|k|>=R}|a_k|² <= E(0)/R². Receiver action has the analogous bound using W_q>=|q|²/2. In any finite truncation the bounds are uniform in time and bandwidth for fixed initial E. For this square seed with equal magnitudes, Q=1 and E=8. Hence arbitrarily high frequencies are structurally possible but cannot carry a finite nonvanishing action fraction at arbitrarily large radius. No proof of actual infinite-dimensional existence or populated unbounded support. No prime or zeta data used.

Laboratory prediction: calibrate the quadratic dispersions and gap independently, prepare equal-energy square broadband initial support, and observe action outside the rotated-coordinate diamond. At d=1, absent modes there are protected in averaged dynamics; at d=5 the symmetry no longer protects them and the simulated preparations excite those modes. At fixed slow time and small g, finite-band full dynamics approach these averaged results; observe the contrast while independently measuring detuning, conserved action, energy and phase. The two material gaps are positive/negative resonance-geometry controls, not measured material identifications. No actual laboratory experiment.

## Executed certificate

JavaScript tool sandbox, classical RK4 tau in [0,4], steps .01 and .005, K=5,7, d=1,5, 5 profiles (bright, quadratic golden phase, quadratic sqrt(2) phase, one seeded uniform phase sequence, inverse quadratic radial magnitude). 40 integrations per batch, repeated in full twice with this same code. Equal magnitude profiles match Q,P,E and initial V; power profile matches Q,P,V but not E. Exact integer closure counts for d=1: 81 and 85; d=5: 121 and 225 (entire source box). All programmed assertions passed both batches. Max sampled invariant discrepancy 1.4148682225822995e-11; max final-state component refinement discrepancy 4.202208025994025e-12. At K=7 d=5, peak forbidden-to-d=1 diamond action from 1.39819e-6 (power) to 1.26755e-5 (non-golden); exactly zero at d=1. Peak beyond seed square for non-golden 0.022596, golden 0.014795, bright 0.019558, random 0.008154, power 0.003545. No statistical golden preference claim (one random draw; profiles are not exhaustive; lexicographic phase labels selected). Sizes show similar peaks, but no uniform continuum convergence. Energy bound tested for |k|>=4 subset outside seed square. Numerical results concern the averaged model, not full detuned dynamics; time sampling is finite, refinement only final state; no independent integrator, no CI or physical validation. Selected dispersions, material gaps, phases, seeds, times, cutoff and tolerances are not parameter-free nature laws. No zeta mode, prime statistics or RH-related fundamental law emerged.

Full receipt:
~~~json
{
  "rows": [
    {
      "K": 5,
      "d": 1,
      "name": "bright",
      "closure": 81,
      "rounds": 6,
      "tri": 198,
      "E": 7.999999999999997,
      "peak": 0.004211158476032322,
      "outside": 0,
      "tail": 3.2001095386008377e-9,
      "drift": 2.2115642650533118e-13,
      "ref": 1.9837603781880375e-13
    },
    {
      "K": 5,
      "d": 1,
      "name": "golden",
      "closure": 81,
      "rounds": 6,
      "tri": 198,
      "E": 7.999999999999998,
      "peak": 0.007035809392775584,
      "outside": 0,
      "tail": 7.252432819362558e-9,
      "drift": 8.881784197001252e-14,
      "ref": 6.420211584590163e-14
    },
    {
      "K": 5,
      "d": 1,
      "name": "non-golden",
      "closure": 81,
      "rounds": 6,
      "tri": 198,
      "E": 7.999999999999997,
      "peak": 0.00458505767350656,
      "outside": 0,
      "tail": 3.637902847774101e-9,
      "drift": 2.042810365310288e-13,
      "ref": 1.660616089083078e-13
    },
    {
      "K": 5,
      "d": 1,
      "name": "random",
      "closure": 81,
      "rounds": 6,
      "tri": 198,
      "E": 7.999999999999998,
      "peak": 0.006198359534734342,
      "outside": 0,
      "tail": 6.087988990134772e-9,
      "drift": 1.2168044349891716e-13,
      "ref": 1.616033695750474e-13
    },
    {
      "K": 5,
      "d": 1,
      "name": "power",
      "closure": 81,
      "rounds": 6,
      "tri": 198,
      "E": 1.9071058763550963,
      "peak": 0.000012897424527501101,
      "outside": 0,
      "tail": 3.631718539072207e-15,
      "drift": 2.517985819849855e-13,
      "ref": 4.202208025994025e-12
    },
    {
      "K": 5,
      "d": 5,
      "name": "bright",
      "closure": 121,
      "rounds": 7,
      "tri": 252,
      "E": 7.999999999999997,
      "peak": 0.019557977449183476,
      "outside": 0.000007839999284678782,
      "tail": 0.0000028541899424407136,
      "drift": 8.917311333789257e-13,
      "ref": 6.338063754385281e-13
    },
    {
      "K": 5,
      "d": 5,
      "name": "golden",
      "closure": 121,
      "rounds": 7,
      "tri": 252,
      "E": 7.999999999999998,
      "peak": 0.01479507785259687,
      "outside": 0.000007349296352296718,
      "tail": 0.000007008127881534431,
      "drift": 3.090860900556436e-13,
      "ref": 3.236716450416566e-13
    },
    {
      "K": 5,
      "d": 5,
      "name": "non-golden",
      "closure": 121,
      "rounds": 7,
      "tri": 252,
      "E": 7.999999999999997,
      "peak": 0.022595947226410937,
      "outside": 0.00001267097014122142,
      "tail": 0.000023378919494691483,
      "drift": 1.9895196601282805e-13,
      "ref": 3.1089020247065946e-13
    },
    {
      "K": 5,
      "d": 5,
      "name": "random",
      "closure": 121,
      "rounds": 7,
      "tri": 252,
      "E": 7.999999999999998,
      "peak": 0.008154013696532195,
      "outside": 0.000003337377285721967,
      "tail": 0.000006903043586428663,
      "drift": 2.220446049250313e-13,
      "ref": 3.2344266154282764e-13
    },
    {
      "K": 5,
      "d": 5,
      "name": "power",
      "closure": 121,
      "rounds": 7,
      "tri": 252,
      "E": 1.9071058763550963,
      "peak": 0.0035452717563141138,
      "outside": 0.0000013981847269007872,
      "tail": 0.0000028613294576121537,
      "drift": 5.617728504603292e-14,
      "ref": 5.030593996924182e-13
    },
    {
      "K": 7,
      "d": 1,
      "name": "bright",
      "closure": 85,
      "rounds": 7,
      "tri": 390,
      "E": 7.999999999999997,
      "peak": 0.004211158476032322,
      "outside": 0,
      "tail": 3.2001095386008406e-9,
      "drift": 2.2115642650533118e-13,
      "ref": 1.9837603781880375e-13
    },
    {
      "K": 7,
      "d": 1,
      "name": "golden",
      "closure": 85,
      "rounds": 7,
      "tri": 390,
      "E": 7.999999999999998,
      "peak": 0.007035809392775584,
      "outside": 0,
      "tail": 7.25243281936257e-9,
      "drift": 8.881784197001252e-14,
      "ref": 6.420211584590163e-14
    },
    {
      "K": 7,
      "d": 1,
      "name": "non-golden",
      "closure": 85,
      "rounds": 7,
      "tri": 390,
      "E": 7.999999999999997,
      "peak": 0.00458505767350656,
      "outside": 0,
      "tail": 3.6379028477741034e-9,
      "drift": 2.042810365310288e-13,
      "ref": 1.660616089083078e-13
    },
    {
      "K": 7,
      "d": 1,
      "name": "random",
      "closure": 85,
      "rounds": 7,
      "tri": 390,
      "E": 7.999999999999998,
      "peak": 0.006198359534734342,
      "outside": 0,
      "tail": 6.087988990134779e-9,
      "drift": 1.2168044349891716e-13,
      "ref": 1.616033695750474e-13
    },
    {
      "K": 7,
      "d": 1,
      "name": "power",
      "closure": 85,
      "rounds": 7,
      "tri": 390,
      "E": 1.9071058763550963,
      "peak": 0.000012897424527501101,
      "outside": 0,
      "tail": 3.631718539072207e-15,
      "drift": 2.517985819849855e-13,
      "ref": 4.202208025994025e-12
    },
    {
      "K": 7,
      "d": 5,
      "name": "bright",
      "closure": 225,
      "rounds": 11,
      "tri": 572,
      "E": 7.999999999999997,
      "peak": 0.019557978377432745,
      "outside": 0.000007840384651617306,
      "tail": 0.0000028551281969882276,
      "drift": 8.828493491819245e-13,
      "ref": 6.340887016842434e-13
    },
    {
      "K": 7,
      "d": 5,
      "name": "golden",
      "closure": 225,
      "rounds": 11,
      "tri": 572,
      "E": 7.999999999999998,
      "peak": 0.014795080939216958,
      "outside": 0.000007350466358499568,
      "tail": 0.0000070110735949607414,
      "drift": 3.135269821541442e-13,
      "ref": 3.2344960043673154e-13
    },
    {
      "K": 7,
      "d": 5,
      "name": "non-golden",
      "closure": 225,
      "rounds": 11,
      "tri": 572,
      "E": 7.999999999999997,
      "peak": 0.022595956840838538,
      "outside": 0.000012675496088143263,
      "tail": 0.000023387748257310037,
      "drift": 2.0250467969162855e-13,
      "ref": 3.101685575046531e-13
    },
    {
      "K": 7,
      "d": 5,
      "name": "random",
      "closure": 225,
      "rounds": 11,
      "tri": 572,
      "E": 7.999999999999998,
      "peak": 0.008154016264282549,
      "outside": 0.0000033382017357720287,
      "tail": 0.000006905450925254098,
      "drift": 2.220446049250313e-13,
      "ref": 3.234287837550198e-13
    },
    {
      "K": 7,
      "d": 5,
      "name": "power",
      "closure": 225,
      "rounds": 11,
      "tri": 572,
      "E": 1.9071058763550963,
      "peak": 0.003545271773475563,
      "outside": 0.0000013981916458194022,
      "tail": 0.0000028613461277381936,
      "drift": 5.728750807065808e-14,
      "ref": 5.03073711161095e-13
    }
  ],
  "maxDrift": 1.4148682225822995e-11,
  "maxRef": 4.202208025994025e-12
}
~~~

## Exact executed reproduction (Node.js-compatible)
~~~js
function experiment(){
 const phi=(1+Math.sqrt(5))/2, rows=[];
 function check(x,m){if(!x)throw Error(m)}
 function setup(K,d){
  const k=[], idx=new Map(), q=[], qi=new Map(), tri=[];
  for(let x=-K;x<=K;x++)for(let y=-K;y<=K;y++){idx.set(`${x},${y}`,k.length);k.push([x,y]);}
  for(let i=0;i<k.length;i++)for(let j=i+1;j<k.length;j++){
   const [x,y]=k[i],[u,v]=k[j];if((x-u)**2+(y-v)**2!==4*d)continue;
   const key=`${x+u},${y+v}`;if(!qi.has(key)){qi.set(key,q.length);q.push([x+u,y+v]);}
   tri.push([i,j,k.length+qi.get(key)]);
  }
  const N=k.length,M=N+q.length, coords=k.concat(q), freq=k.map(([x,y])=>x*x+y*y).concat(q.map(([x,y])=>(x*x+y*y)/2+2*d));
  const seed=k.map(([x,y],i)=>Math.max(Math.abs(x),Math.abs(y))<=3?i:-1).filter(i=>i>=0);
  const support=new Uint8Array(M);for(const i of seed)support[i]=1;
  let rounds=0,changed=true;
  while(changed){changed=false;const next=support.slice();for(const [i,j,l] of tri){if(support[i]&&support[j])next[l]=1;if(support[i]&&support[l])next[j]=1;if(support[j]&&support[l])next[i]=1;}for(let i=0;i<M;i++)if(next[i]!==support[i])changed=true;support.set(next);rounds++;}
  const count=support.slice(0,N).reduce((a,b)=>a+b,0);
  const oldOutside=k.map(([x,y],i)=>Math.abs(x+y)>6||Math.abs(x-y)>6?i:-1).filter(i=>i>=0);
  if(d===5)check(count===N,"closure full"); else check(oldOutside.every(i=>!support[i]),"old confinement");
  const layers=k.map(([x,y])=>Math.max(Math.abs(x),Math.abs(y)));
  function init(name){
   let z=new Float64Array(2*M), norm=0, state=124;
   for(let l=0;l<seed.length;l++){const i=seed[l], [x,y]=k[i];let p=0,m=1;if(name==="golden")p=2*Math.PI*l*l/(phi*phi);if(name==="non-golden")p=2*Math.PI*l*l/Math.sqrt(2);if(name.startsWith("random")){state=(Math.imul(1664525,state)+1013904223)>>>0;p=2*Math.PI*state/4294967296;}if(name==="power")m=1/(1+x*x+y*y);z[2*i]=m*Math.cos(p);z[2*i+1]=m*Math.sin(p);norm+=m*m;}
   for(let i=0;i<z.length;i++)z[i]/=Math.sqrt(norm);return z;
  }
  function deriv(z){
   const a=new Float64Array(z.length);
   for(const [i,j,l] of tri){const u=2*i,v=2*j,w=2*l,ar=z[u],ai=z[u+1],br=z[v],bi=z[v+1],cr=z[w],ci=z[w+1];a[u]+=ci*br-cr*bi;a[u+1]-=cr*br+ci*bi;a[v]+=ci*ar-cr*ai;a[v+1]-=cr*ar+ci*ai;a[w]+=ar*bi+ai*br;a[w+1]-=ar*br-ai*bi;}
   return a;
  }
  function invariants(z){let Q=0,E=0,Px=0,Py=0,H=0;for(let i=0;i<M;i++){const a=z[2*i]**2+z[2*i+1]**2;Q+=(i<N?1:2)*a;E+=freq[i]*a;Px+=coords[i][0]*a;Py+=coords[i][1]*a;}for(const [i,j,l] of tri){const ar=z[2*i],ai=z[2*i+1],br=z[2*j],bi=z[2*j+1];H+=2*((ar*br-ai*bi)*z[2*l]+(ar*bi+ai*br)*z[2*l+1]);}return [Q,E,Px,Py,H];}
  function run(name,dt){
   let z=init(name), inv=invariants(z), drift=0, peak=0, outside=0, tail=0, maxBound=0;const n=Math.round(4/dt);
   function add(z,a,h){return z.map((x,i)=>x+h*a[i]);}
   for(let step=0;step<=n;step++){
    if(step%10===0||step===n){const v=invariants(z);drift=Math.max(drift,...v.map((x,i)=>Math.abs(x-inv[i])));let a=0,b=0,c=0;for(let i=0;i<N;i++){let p=z[2*i]**2+z[2*i+1]**2;if(layers[i]>3)a+=p;if(layers[i]>4)c+=p;}for(const i of oldOutside)b+=z[2*i]**2+z[2*i+1]**2;peak=Math.max(peak,a);outside=Math.max(outside,b);tail=Math.max(tail,c);maxBound=Math.max(maxBound,16*a-inv[1]);}
    if(step===n)break;const a=deriv(z),b=deriv(add(z,a,dt/2)),c=deriv(add(z,b,dt/2)),e=deriv(add(z,c,dt));z=z.map((x,i)=>x+dt*(a[i]+2*b[i]+2*c[i]+e[i])/6);
   }
   check(drift<1e-6,"invariant drift "+drift);check(maxBound<1e-7,"energy bound");if(d===1)check(outside<1e-25,"marginal leakage");
   return {z,drift,peak,outside,tail,E:inv[1]};
  }
  return {run,count,rounds,tri:tri.length,N};
 }
 let maxDrift=0,maxRef=0;
 for(const K of [5,7])for(const d of [1,5]){
  const s=setup(K,d);for(const name of ["bright","golden","non-golden","random","power"]){
   const a=s.run(name,.01),b=s.run(name,.005);
   let ref=0;for(let i=0;i<a.z.length;i++)ref=Math.max(ref,Math.abs(a.z[i]-b.z[i]));check(ref<1e-6,"refinement "+ref);
   maxDrift=Math.max(maxDrift,a.drift,b.drift);maxRef=Math.max(maxRef,ref);
   rows.push({K,d,name,closure:s.count,rounds:s.rounds,tri:s.tri,E:b.E,peak:b.peak,outside:b.outside,tail:b.tail,drift:b.drift,ref});
  }
 }
 return {rows,maxDrift,maxRef};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

RESUME HERE: audit square induction and distinction between structural accessibility and nonzero dynamics; next test whether local repeated transfers generate a stable non-polynomial spectral density after controlling for E, or whether ordinary dispersion and energy constraints explain measured tails. Do not infer arithmetic law from accessibility. Preserve previous research.