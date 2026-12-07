# AS139 — finite-width and full-rank threshold scattering
2026-12-07 | Arithmetic Spectrum | model-specific numerical certificate and exact contact limit; physical identification pending. Manager handoff. No RH proof.

## Hypothesis and independent physical model
Continue AS138 (688de46c): test whether threshold transparency is an intrinsic channel-opening law or an artifact of rank-one point coupling. Use a translation-invariant tight-binding lead with internal energies 0 and gap, hopping J=1, finite region of real symmetric local channel potentials V_x. No primes, zeta frequencies, or fitted quantities. The model is Hermitian and time-independent, so energy and flux are conserved. Length measured in lattice spacings and energy in J. Lattice is a chosen regulator/model, not a continuum limit. The gap is imposed and varied, not dynamically generated.

Dispersion E=e_j+2-2 cos k_j. Outgoing boundary condition uses z_j=exp(i k_j) or the decaying real root in the closed channel. The finite linear system (E-H+z_left+z_right) psi=2i sin(k_0) e_in yields reflected amplitude psi_0-1 and transmitted amplitude psi_last, with velocity proportional to sin k_j. Directly verify R+T+P=1. At a single site and at E=gap, elimination of the new channel (c nonzero) gives w=a-b²/c for V=[[a,b],[b,c]], so R=w²/(4 sin² k_0+w²). Rank-one gives w=0, but full rank does not. Finite width can retain reflection even if each site is rank-one: propagation between sites destroys the single-contact cancellation. This is a falsification of general threshold transparency, not of the broader RH-as-physics hypothesis. The new channel has vanishing flux near threshold in tested coupled cases, generically proportional to sqrt(E-gap) when its amplitude stays finite. Distinguishing physical observable: measure elastic reflection at the channel onset while varying width or the internal matrix determinant, not just inelastic onset exponent.

## Executed results
Three independently chosen gaps, single-site rank-one/full-rank, finite-width rank-one, power-law envelope, zero interaction, three seeded random full-rank spatial profiles. Ten energies including exact onset and two below. JS sandbox execution; all corrected assertions passed. Initial certificate erroneously accepted NaN: the decoupled zero-interaction control has an undetermined zero-velocity threshold-channel amplitude at exact onset. Replaced that control with its exact free elastic solution, equivalently the limiting scattering probabilities from either side, and required finite outputs before every comparison. No tolerance relaxed. This correction required a second commit; earlier commit preserved in history. 30 zero-interaction cases are now analytical controls, 210 are dense solves. Results:
```json
{
  "cases": 240,
  "maxFlux": 1.2212453270876722e-15,
  "maxResidual": 9.155133597044475e-16,
  "maxContact": 2.7755575615628914e-17,
  "rows": [
    {
      "gap": 0.6,
      "name": "contact rank1",
      "Rthreshold": 1.509929076399593e-31,
      "Rabove": 8.166065847403839e-10,
      "Rbelow": 8.165865974345646e-10,
      "PoverSqrt": 5.71510249363379,
      "exponent": 0.4988810377413339
    },
    {
      "gap": 0.6,
      "name": "contact full",
      "Rthreshold": 0.11308203991130823,
      "Rabove": 0.11308066371263482,
      "Rbelow": 0.1130858943234201,
      "PoverSqrt": 1.2170801211882252,
      "exponent": 0.4997610235931947
    },
    {
      "gap": 0.6,
      "name": "two sites rank1",
      "Rthreshold": 0.014281518239640923,
      "Rabove": 0.014280822623698394,
      "Rbelow": 0.014275774502472098,
      "PoverSqrt": 4.874537210049988,
      "exponent": 0.4990548314879597
    },
    {
      "gap": 0.6,
      "name": "three sites power",
      "Rthreshold": 0.0984946229772809,
      "Rabove": 0.09849496414325096,
      "Rbelow": 0.09849788287836712,
      "PoverSqrt": 1.0821100318042585,
      "exponent": 0.499765880525164
    },
    {
      "gap": 0.6,
      "name": "zero",
      "Rthreshold": 0,
      "Rabove": 0,
      "Rbelow": 0,
      "PoverSqrt": 0,
      "exponent": null
    },
    {
      "gap": 0.6,
      "name": "random 17",
      "Rthreshold": 0.7795133951091675,
      "Rabove": 0.7795062849629981,
      "Rbelow": 0.7795148030762198,
      "PoverSqrt": 0.8368168974260736,
      "exponent": 0.4999028649456436
    },
    {
      "gap": 0.6,
      "name": "random 41",
      "Rthreshold": 0.5550627067948803,
      "Rabove": 0.5550572535336284,
      "Rbelow": 0.5550638663618206,
      "PoverSqrt": 0.7625817966772814,
      "exponent": 0.4999109929968134
    },
    {
      "gap": 0.6,
      "name": "random 83",
      "Rthreshold": 0.701739668338894,
      "Rabove": 0.7017365864150125,
      "Rbelow": 0.7017409130214028,
      "PoverSqrt": 0.4253031884730875,
      "exponent": 0.4999417031509699
    },
    {
      "gap": 1,
      "name": "contact rank1",
      "Rthreshold": 1.1093356479670479e-31,
      "Rabove": 5.552980436147271e-10,
      "Rbelow": 5.552788863662934e-10,
      "PoverSqrt": 4.71284148709326,
      "exponent": 0.4990764439569221
    },
    {
      "gap": 1,
      "name": "contact full",
      "Rthreshold": 0.07978282874758445,
      "Rabove": 0.07978199803729556,
      "Rbelow": 0.07978565025103095,
      "PoverSqrt": 1.0413129569094401,
      "exponent": 0.4997954673698682
    },
    {
      "gap": 1,
      "name": "two sites rank1",
      "Rthreshold": 0.026638039653385664,
      "Rabove": 0.026637092329328614,
      "Rbelow": 0.02663238453279293,
      "PoverSqrt": 3.5572805983150872,
      "exponent": 0.4993140510634502
    },
    {
      "gap": 1,
      "name": "three sites power",
      "Rthreshold": 0.05471384323147979,
      "Rabove": 0.054714706431385665,
      "Rbelow": 0.05471510672920948,
      "PoverSqrt": 0.702633249320222,
      "exponent": 0.49984640002488506
    },
    {
      "gap": 1,
      "name": "zero",
      "Rthreshold": 0,
      "Rabove": 0,
      "Rbelow": 0,
      "PoverSqrt": 0,
      "exponent": null
    },
    {
      "gap": 1,
      "name": "random 17",
      "Rthreshold": 0.3137487599584975,
      "Rabove": 0.31374483385315044,
      "Rbelow": 0.3137497584144063,
      "PoverSqrt": 0.8020119539150138,
      "exponent": 0.499904570203136
    },
    {
      "gap": 1,
      "name": "random 41",
      "Rthreshold": 0.19840942417402083,
      "Rabove": 0.1984086659588281,
      "Rbelow": 0.1984090044924728,
      "PoverSqrt": 0.2512964532689892,
      "exponent": 0.49996857859210686
    },
    {
      "gap": 1,
      "name": "random 83",
      "Rthreshold": 0.11133612176678191,
      "Rabove": 0.1113358008385559,
      "Rbelow": 0.11133682124302367,
      "PoverSqrt": 0.3827947882398425,
      "exponent": 0.4999494347438412
    },
    {
      "gap": 1.5,
      "name": "contact rank1",
      "Rthreshold": 7.703719777548943e-32,
      "Rabove": 4.4424064526526637e-10,
      "Rbelow": 4.442231091258336e-10,
      "PoverSqrt": 4.215314546690748,
      "exponent": 0.4991734883289455
    },
    {
      "gap": 1.5,
      "name": "contact full",
      "Rthreshold": 0.06486122540585024,
      "Rabove": 0.06486061157335384,
      "Rbelow": 0.0648635564034866,
      "PoverSqrt": 0.9464821102985762,
      "exponent": 0.49981405212807956
    },
    {
      "gap": 1.5,
      "name": "two sites rank1",
      "Rthreshold": 0.046947989452351645,
      "Rabove": 0.04694673874090823,
      "Rbelow": 0.046942479373369025,
      "PoverSqrt": 2.664311936490509,
      "exponent": 0.4994910065165597
    },
    {
      "gap": 1.5,
      "name": "three sites power",
      "Rthreshold": 0.0561755499753535,
      "Rabove": 0.05617625065389348,
      "Rbelow": 0.05617618645471422,
      "PoverSqrt": 0.4485157047428487,
      "exponent": 0.4999021125435263
    },
    {
      "gap": 1.5,
      "name": "zero",
      "Rthreshold": 0,
      "Rabove": 0,
      "Rbelow": 0,
      "PoverSqrt": 0,
      "exponent": null
    },
    {
      "gap": 1.5,
      "name": "random 17",
      "Rthreshold": 0.1526811691337153,
      "Rabove": 0.15268083628033782,
      "Rbelow": 0.15268119126854773,
      "PoverSqrt": 0.23569933055498946,
      "exponent": 0.49997654630886174
    },
    {
      "gap": 1.5,
      "name": "random 41",
      "Rthreshold": 0.33891439153748865,
      "Rabove": 0.3389140756976004,
      "Rbelow": 0.33891478092614064,
      "PoverSqrt": 0.09699953499905184,
      "exponent": 0.49998403908337047
    },
    {
      "gap": 1.5,
      "name": "random 83",
      "Rthreshold": 0.09941804326473751,
      "Rabove": 0.0994177589543316,
      "Rbelow": 0.09941825047835964,
      "PoverSqrt": 0.18741846996168465,
      "exponent": 0.4999785892503945
    }
  ]
}
```

## Reproduction
Save the following as JS and run in Node. No dependencies.
```js
function experiment(){
const C=(r=0,i=0)=>[r,i], add=(a,b)=>C(a[0]+b[0],a[1]+b[1]), sub=(a,b)=>C(a[0]-b[0],a[1]-b[1]), mul=(a,b)=>C(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]), abs2=a=>a[0]**2+a[1]**2, div=(a,b)=>mul(a,C(b[0]/abs2(b),-b[1]/abs2(b)));
function solve(A,b){let n=b.length;for(let i=0;i<n;i++){let p=i;for(let j=i+1;j<n;j++)if(abs2(A[j][i])>abs2(A[p][i]))p=j;[A[i],A[p]]=[A[p],A[i]];[b[i],b[p]]=[b[p],b[i]];for(let j=i+1;j<n;j++){let q=div(A[j][i],A[i][i]);for(let k=i;k<n;k++)A[j][k]=sub(A[j][k],mul(q,A[i][k]));b[j]=sub(b[j],mul(q,b[i]));}}let x=Array(n);for(let i=n-1;i>=0;i--){let v=b[i];for(let j=i+1;j<n;j++)v=sub(v,mul(A[i][j],x[j]));x[i]=div(v,A[i][i]);}return x;}
function scatter(V,E,gap=1){if(V.every(v=>v.every(x=>x===0)))return {R:0,T:1,P:0,flux:0,residual:0};let L=V.length,n=2*L;const lead=[0,gap].map(e=>{let c=1-(E-e)/2; if(c>1)return {z:C(1/(c+Math.sqrt(c*c-1))),s:0};if(c< -1)throw Error('outside upper band');let s=Math.sqrt(Math.max(0,1-c*c));return {z:C(c,s),s};});let A=Array.from({length:n},()=>Array.from({length:n},()=>C())),b=Array.from({length:n},()=>C());for(let x=0;x<L;x++)for(let j=0;j<2;j++){let a=2*x+j;A[a][a]=C(E-2-j*gap-V[x][j===0?0:2]);A[a][2*x+1-j]=C(-V[x][1]);if(x>0)A[a][a-2]=C(1);else A[a][a]=add(A[a][a],lead[j].z);if(x<L-1)A[a][a+2]=C(1);else A[a][a]=add(A[a][a],lead[j].z);}b[0]=C(0,2*lead[0].s);let Ac=A.map(r=>r.map(v=>v.slice())),bc=b.map(v=>v.slice()),x=solve(A,b);let residual=Math.max(...Ac.map((r,i)=>Math.sqrt(abs2(sub(r.reduce((s,v,j)=>add(s,mul(v,x[j])),C()),bc[i])))));let R=abs2(sub(x[0],C(1))),T=abs2(x[n-2]),P=(abs2(x[1])+abs2(x[n-1]))*lead[1].s/lead[0].s;return {R,T,P,flux:Math.abs(R+T+P-1),residual};}
let profiles=[['contact rank1',[[1,.7,.49]]],['contact full',[[1,.7,1]]],['two sites rank1',[[1,.7,.49],[1,.7,.49]]],['three sites power',Array.from({length:3},(_,i)=>[1,.7,1].map(v=>v/(i+1)**2))],['zero',[[0,0,0]]]];
for(let seed of [17,41,83]){let s=seed;const rnd=()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return s/2**32;};profiles.push(['random '+seed,Array.from({length:4},()=>[.4+rnd(),.2+.4*rnd(),.6+rnd()])]);}
let rows=[],maxFlux=0,maxResidual=0,maxContact=0,cases=0;for(let gap of [.6,1,1.5])for(let [name,V] of profiles){let vals=[];for(let d of [1e-2,1e-3,1e-4,1e-5,1e-6,1e-8,1e-10,0,-1e-10,-1e-6]){let q=scatter(V,gap+d,gap);if(!Object.values(q).every(Number.isFinite))throw Error('nonfinite result');cases++;maxFlux=Math.max(maxFlux,q.flux);maxResidual=Math.max(maxResidual,q.residual);vals.push(q);if(d===0&&V.length===1&&V[0][2]>0){let [a,b,c]=V[0],w=a-b*b/c,expected=w*w/(4*(1-(1-gap/2)**2)+w*w);maxContact=Math.max(maxContact,Math.abs(expected-q.R));}}
let [q1,q2,q3,q4,q5,q6,q7,q0,qm]=vals;rows.push({gap,name,Rthreshold:q0.R,Rabove:q7.R,Rbelow:qm.R,PoverSqrt:q7.P/1e-5,exponent:q6.P>0&&q5.P>0?Math.log(q6.P/q5.P)/Math.log(1e-8/1e-6):null});}
if(![maxFlux,maxResidual,maxContact].every(Number.isFinite)||maxFlux>1e-9||maxResidual>1e-9||maxContact>1e-10)throw Error('certificate failed');let main=rows.filter(r=>r.gap===1);if(main[0].Rthreshold>1e-12||main[1].Rthreshold<.01||main[2].Rthreshold<.001)throw Error('discrimination failed');return {cases,maxFlux,maxResidual,maxContact,rows};}
console.log(JSON.stringify(experiment(),null,2));
```

## Limitations / manager handoff
Chosen two-channel lattice Hamiltonian, static local scattering region in relative coordinate, imposed internal gap and interactions, no continuum-limit or laboratory validation; finite width only up to four sites, three random seeds. Numerical rather than exhaustive finite-width classification. Exact single-contact formula and flux check are independent of the fitted threshold exponent; no arithmetic emergent spectrum. Read leading AGENTS, state, log, protocol, continuity, CI summary (PASS at 3485910 unrelated to this work), leading BOARD and AS138. Historical archive and board tail not exhaustively reviewed. No Cathedral gate changes, no changes to peer files or schedules. Next: test if a dynamically generated internal excitation spectrum (rather than imposed gap) creates parameter-stable resonant spacings, with clean and randomized controls; prioritize independent high-frequency counting, not repeated threshold analogies. No substantial new fundamental physical discovery.
