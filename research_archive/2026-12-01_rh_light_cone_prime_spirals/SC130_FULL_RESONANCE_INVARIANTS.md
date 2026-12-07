# SC130 — full bound-receiver resonances remove modular protection; finite-energy logarithmic-shell obstruction

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact diagonal-invariant classification and tail bound in the averaged model; P1/G1 OPEN. Manager handoff: SC125 modular invariants are not generic to reciprocal resonant mixing, and their loss still cannot generate a flat action distribution per logarithmic momentum interval at fixed finite energy. No notification; not a fundamental discovery.

## Continuity
Read AGENTS.md, opening portions of research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI 0e40637b (unrelated PASS), SPIRAL_COMPUTATION b5cf0ec0, BOARD 17477847 (M130 tail) and SC129 commit e7384f2ca28f40c3bedbf8d3be9f8d767b0447cf diff including full model and local theorem. SC125 summary and commit 23fb8ea0ed8c10ccdf740cc3f26f618dc0bbd7ca identify four-direction modular invariants; its full raw code was not reread here. Earlier complete transcripts unavailable. User's separate-project override applies; no old project changes. No literature novelty claimed.

## Exact classification
Use SC129 atomic dispersion w=1+|k|² and bound molecular dispersion O=1+|q|²/2 in selected dimensionless units, with a positive binding detuning d=1. Slow time tau=g²t. For unordered pairs i<=j in K_N=[-N,N]² integer grid, group by (q,e)=(i+j,|i|²+|j|²). Put S_G=sum_{pairs in G} v_ij A_i A_j, v=1 for distinct pairs and 1/2 for identical pairs, D_G=1+|i-j|²/2 (constant within group). H_eff=sum_G |S_G|²/D_G, i dA/dtau=partial H_eff/partial conj(A). No zeta data used. This is SC129's leading virtual dynamics, not the full molecular system.

For real f on K_N, I_f=sum f(k)|A_k|² is conserved for every initial state iff f(i)+f(j)=f(u)+f(v) for every two pairs in the same group. Sufficiency follows from continuous weighted phase symmetry. Necessity follows by expanding the infinitesimal phase derivative of H_eff in distinct complex monomials; each distinct pair-product cross term has a nonzero positive coefficient, its conjugate has opposite charge, and no other distinct group produces the same monomial. Vanishing for all complex A forces each charge to vanish.

Every axis-aligned rectangle in K_N is an allowed pair replacement because opposite corners have equal vector sum and equal sum of squared lengths. Hence f(x,y)=a(x)+b(y) by applying the rectangle relation with fixed reference row and column (degenerate cases tautological). For every interior center (x,y), pairs (x-1,y),(x+1,y) and (x,y-1),(x,y+1) are also in one group. Thus a(x-1)-2a(x)+a(x+1)=b(y-1)-2b(y)+b(y+1) for all interior x,y. Each side is a single constant. Solving the finite second-difference recurrence shows f=c0+c1 x+c2 y+c3(x²+y²). Conversely these four functions satisfy every group relation. They are independent for all N>=1. This classification also holds on the whole integer lattice as a statement of formal collision invariants (not an infinite-flow existence proof). No additional diagonal quadratic population invariants, periodic or otherwise; non-diagonal invariants and nonlinear restrictions are not excluded. In particular the period-two observable J=sum(-1)^x |A_k|² is not invariant.

Concrete parity transfer: initial real equal amplitudes 1/sqrt(3) at (0,0),(2,0),(1,1), no other modes. The opposite pair (0,0),(2,0) and (1,1),(1,-1) share q=(2,0), e=4, D=3. For initially empty target (1,-1), the only initially occupied matching pair yields A_target'=-i/(3*3^(3/2)); hence target population tau²/243+O(tau³). In this triangle, the four corners form a closed rectangle under resonant pair replacements: any distinct non-collinear triple of these corners is a right triangle and completes the same rectangle; collinear triples cannot form a nondegenerate rectangle. The four-corner subset is invariant. The only population-changing term transfers equal action between the two pairs, hence J(tau)=J(0)-4|A_target(tau)|². Diagonal control deleting cross-pair products has no activation. Physical prediction: prepare three calibrated atomic momentum modes, measure the fourth and alternating-column imbalance; at fixed sufficiently small tau the full weak-conversion limit should reproduce this coefficient and relation with SC129's O(g²) error in amplitude and O(g²) receiver-population bound. Binding energy, mass and box length need independent calibration. No lab result. Numerical tau=2 below is NOT covered by the conservative local full-to-effective theorem of SC129.

## Log-shell diagnostic
K=sum|k|² |A_k|² is exactly conserved by all pair replacements. With Q=1, for any R>0 and all slow times of finite-grid dynamics, sum_{|k|>=R} |A_k|² <= K/R². With dimensionless log-radius T=log R this is <=K exp(-2T). For equal logarithmic shells at expansion lambda>1, the tail mass at lambda R is <=K lambda^-2 R^-2, not a bound on its ratio to the actual mass at R (which may be arbitrarily small). Thus no nonzero flat population density per log-momentum shell extending to arbitrarily large radius can occur at fixed finite K. In physical units kinetic energy is (hbar² k0²/(2m)) K. The bound is cutoff uniform for fixed initial K; it holds in any finite-energy limit that exists. It does not exclude log-periodic modulation of decaying populations, non-polynomial frequency corrections, or arithmetic mode counts. Log-radius is not log time; free frequencies are integer multiples of the box kinetic unit plus a common offset and cannot equal a scaled, shifted infinite log-prime spectrum: if all log p lay in an affine integer grid, log(3/2)/log(5/2) would be rational, contradicting unique factorization. Nonlinear and other-geometry spectra are not covered. No RH assertion or critical-line derivation.

## Executed certificate
JS sandbox, two identical batches (first produced receipt, second reproduced for code checkpoint). Each batch 72 integrations: eight preparations at N=2,3,4, full coherent averaged flow at two RK4 steps and diagonal control. No full detuned integrations this run. Modular integer rank (prime 101) of pair-difference rows for N=1..5 equals n-4 exactly; modular rank gives rational lower bound, four exact invariants give upper bound. Sampled action, kinetic energy, momentum and full effective H checked for coherent runs; diagonal H differs and only first four quantities checked for those runs. 20 samples each; shell tail bound checked at integer radii 1,2,3, not a measured log spectral exponent. Random phases from four fixed LCG preparations; reused at each N, not independent across N. Power-law population control matches Q but not K; phase controls match Q,K,P but not necessarily H_eff. Refinement measures numerical sensitivity, not rigorous integration error. Golden and non-golden outputs lie near random-control spread; no statistical selection claim (golden 0.02243 new action versus random 0.00814–0.02081 at N=2, only four draws). Equal triangle new action 0.0161693 and parity change 0.0646773 at each bandwidth; diagonal exactly zero. Selected material parameters and fixed slow-time horizon, no independent integrator or laboratory validation. No failed assertions this batch. No evidence of universal arithmetic spectral generation.

Receipt (one batch):
```json
{
  "ranks": [
    [
      1,
      9,
      5
    ],
    [
      2,
      25,
      21
    ],
    [
      3,
      49,
      45
    ],
    [
      4,
      81,
      77
    ],
    [
      5,
      121,
      117
    ]
  ],
  "count": 72,
  "max": {
    "drift": 7.971956428320937e-13,
    "refine": 1.3498979711812353e-11,
    "tailExcess": 0
  },
  "rows": [
    {
      "N": 2,
      "name": "triangle",
      "initialK": 2,
      "newAction": 0.01616933443236738,
      "target": 0.01616933443236738,
      "parityChange": 0.06467733772946288,
      "diagAction": 0,
      "refine": 2.2514767827885862e-12
    },
    {
      "N": 2,
      "name": "golden",
      "initialK": 1.6,
      "newAction": 0.02242767333791279,
      "target": 0.0033813321490477337,
      "parityChange": 0.01433150190381291,
      "diagAction": 0,
      "refine": 9.032136150111114e-12
    },
    {
      "N": 2,
      "name": "non-golden",
      "initialK": 1.5999999999999999,
      "newAction": 0.017496812500620972,
      "target": 0.0023176705783365895,
      "parityChange": 0.010008671568613459,
      "diagAction": 0,
      "refine": 1.3498979711812353e-11
    },
    {
      "N": 2,
      "name": "power",
      "initialK": 0.9736842105263159,
      "newAction": 0.009418493831560406,
      "target": 0.0016117236182201487,
      "parityChange": 0.00684723471856441,
      "diagAction": 0,
      "refine": 4.055714097894736e-12
    },
    {
      "N": 2,
      "name": "random0",
      "initialK": 1.5999999999999999,
      "newAction": 0.00814295713285646,
      "target": 0.004373713302475166,
      "parityChange": 0.017761251198354117,
      "diagAction": 0,
      "refine": 6.893763337956216e-12
    },
    {
      "N": 2,
      "name": "random1",
      "initialK": 1.5999999999999996,
      "newAction": 0.020805240459140055,
      "target": 0.004210724111885043,
      "parityChange": 0.017534055247536817,
      "diagAction": 0,
      "refine": 1.0294293195656223e-11
    },
    {
      "N": 2,
      "name": "random2",
      "initialK": 1.6,
      "newAction": 0.020646401121704596,
      "target": 0.0026785243074993427,
      "parityChange": 0.011529046163325896,
      "diagAction": 0,
      "refine": 1.0362988245304905e-11
    },
    {
      "N": 2,
      "name": "random3",
      "initialK": 1.5999999999999996,
      "newAction": 0.011127618700986852,
      "target": 0.002173958848924979,
      "parityChange": 0.009191793219124028,
      "diagAction": 0,
      "refine": 1.3291090450451293e-11
    },
    {
      "N": 3,
      "name": "triangle",
      "initialK": 2,
      "newAction": 0.01616933443236738,
      "target": 0.01616933443236738,
      "parityChange": 0.06467733772946288,
      "diagAction": 0,
      "refine": 2.2514767827885862e-12
    },
    {
      "N": 3,
      "name": "golden",
      "initialK": 1.6,
      "newAction": 0.022427669462494085,
      "target": 0.00338133347695429,
      "parityChange": 0.01433151767783794,
      "diagAction": 0,
      "refine": 9.032774528350274e-12
    },
    {
      "N": 3,
      "name": "non-golden",
      "initialK": 1.5999999999999999,
      "newAction": 0.017496808805666134,
      "target": 0.0023176717608448826,
      "parityChange": 0.010008685898464542,
      "diagAction": 0,
      "refine": 1.349836908914881e-11
    },
    {
      "N": 3,
      "name": "power",
      "initialK": 0.9736842105263159,
      "newAction": 0.009418493517528643,
      "target": 0.0016117237195994185,
      "parityChange": 0.006847235943431174,
      "diagAction": 0,
      "refine": 4.0557418534703515e-12
    },
    {
      "N": 3,
      "name": "random0",
      "initialK": 1.5999999999999999,
      "newAction": 0.008142956475084897,
      "target": 0.004373713543252379,
      "parityChange": 0.017761253913225583,
      "diagAction": 0,
      "refine": 6.8934025154732126e-12
    },
    {
      "N": 3,
      "name": "random1",
      "initialK": 1.5999999999999996,
      "newAction": 0.02080523758950108,
      "target": 0.004210725145462384,
      "parityChange": 0.01753406727378337,
      "diagAction": 0,
      "refine": 1.0294542995836764e-11
    },
    {
      "N": 3,
      "name": "random2",
      "initialK": 1.6,
      "newAction": 0.020646396994277647,
      "target": 0.0026785256622274185,
      "parityChange": 0.011529062467405926,
      "diagAction": 0,
      "refine": 1.0362988245304905e-11
    },
    {
      "N": 3,
      "name": "random3",
      "initialK": 1.5999999999999996,
      "newAction": 0.011127616442746189,
      "target": 0.002173959565545466,
      "parityChange": 0.009191801881264589,
      "diagAction": 0,
      "refine": 1.3290313294334055e-11
    },
    {
      "N": 4,
      "name": "triangle",
      "initialK": 2,
      "newAction": 0.01616933443236738,
      "target": 0.01616933443236738,
      "parityChange": 0.06467733772946288,
      "diagAction": 0,
      "refine": 2.2514767827885862e-12
    },
    {
      "N": 4,
      "name": "golden",
      "initialK": 1.6,
      "newAction": 0.022427669462494085,
      "target": 0.00338133347695429,
      "parityChange": 0.01433151767783794,
      "diagAction": 0,
      "refine": 9.032774528350274e-12
    },
    {
      "N": 4,
      "name": "non-golden",
      "initialK": 1.5999999999999999,
      "newAction": 0.017496808805666134,
      "target": 0.0023176717608448826,
      "parityChange": 0.010008685898464542,
      "diagAction": 0,
      "refine": 1.349836908914881e-11
    },
    {
      "N": 4,
      "name": "power",
      "initialK": 0.9736842105263159,
      "newAction": 0.009418493517528643,
      "target": 0.0016117237195994185,
      "parityChange": 0.006847235943431174,
      "diagAction": 0,
      "refine": 4.0557418534703515e-12
    },
    {
      "N": 4,
      "name": "random0",
      "initialK": 1.5999999999999999,
      "newAction": 0.008142956475084897,
      "target": 0.004373713543252379,
      "parityChange": 0.017761253913225583,
      "diagAction": 0,
      "refine": 6.8934025154732126e-12
    },
    {
      "N": 4,
      "name": "random1",
      "initialK": 1.5999999999999996,
      "newAction": 0.02080523758950108,
      "target": 0.004210725145462384,
      "parityChange": 0.01753406727378337,
      "diagAction": 0,
      "refine": 1.0294542995836764e-11
    },
    {
      "N": 4,
      "name": "random2",
      "initialK": 1.6,
      "newAction": 0.020646396994277647,
      "target": 0.0026785256622274185,
      "parityChange": 0.011529062467405926,
      "diagAction": 0,
      "refine": 1.0362988245304905e-11
    },
    {
      "N": 4,
      "name": "random3",
      "initialK": 1.5999999999999996,
      "newAction": 0.011127616442746189,
      "target": 0.002173959565545466,
      "parityChange": 0.009191801881264589,
      "diagAction": 0,
      "refine": 1.3290313294334055e-11
    }
  ]
}
```

Replay exact executed code with node:
```js
function experiment(){
 const phi=(1+Math.sqrt(5))/2, rng0=130;let seed=rng0;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 function model(N){
  const k=[];for(let x=-N;x<=N;x++)for(let y=-N;y<=N;y++)k.push([x,y]);const n=k.length,idx=(x,y)=>(x+N)*(2*N+1)+y+N,groups=new Map(),E=k.map(([x,y])=>x*x+y*y);
  for(let i=0;i<n;i++)for(let j=i;j<n;j++){let key=[k[i][0]+k[j][0],k[i][1]+k[j][1],E[i]+E[j]].join(","),D=1+((k[i][0]-k[j][0])**2+(k[i][1]-k[j][1])**2)/2;if(!groups.has(key))groups.set(key,{D,p:[]});groups.get(key).p.push([2*i,2*j,i===j?.5:1]);}
  const G=[...groups.values()],par=k.map(([x])=>x%2===0?1:-1);
  function rank(){const basis=new Map(),p=101;for(const {p:ps} of G)for(let l=1;l<ps.length;l++){let a=new Int32Array(n);for(const i of ps[l].slice(0,2))a[i/2]++;for(const i of ps[0].slice(0,2))a[i/2]--;for(let c=0;c<n;c++){let v=(a[c]%p+p)%p;if(!v)continue; if(basis.has(c)){const b=basis.get(c);for(let j=c;j<n;j++)a[j]=(a[j]-v*b[j])%p;}else{let inv=1;while(inv*v%p!==1)inv++;for(let j=c;j<n;j++)a[j]=(a[j]*inv%p+p)%p;basis.set(c,a);break;}}}return basis.size;}
  function rhs(z,out,diag=false){out.fill(0);for(const {D,p} of G){let sr=0,si=0;for(const [i,j,v] of p){sr+=v*(z[i]*z[j]-z[i+1]*z[j+1]);si+=v*(z[i]*z[j+1]+z[i+1]*z[j]);}for(const [i,j,v] of p){const r=(diag?v*(z[i]*z[j]-z[i+1]*z[j+1]):sr)/D, s=(diag?v*(z[i]*z[j+1]+z[i+1]*z[j]):si)/D;out[i]+=v*(s*z[j]-r*z[j+1]);out[i+1]-=v*(r*z[j]+s*z[j+1]);out[j]+=v*(s*z[i]-r*z[i+1]);out[j+1]-=v*(r*z[i]+s*z[i+1]);}}}
  function stats(z){let Q=0,K=0,Px=0,Py=0,J=0,H=0;const pop=k.map((_,i)=>z[2*i]**2+z[2*i+1]**2);for(let i=0;i<n;i++){Q+=pop[i];K+=pop[i]*E[i];Px+=pop[i]*k[i][0];Py+=pop[i]*k[i][1];J+=pop[i]*par[i];}for(const {D,p} of G){let r=0,s=0;for(const [i,j,v] of p){r+=v*(z[i]*z[j]-z[i+1]*z[j+1]);s+=v*(z[i]*z[j+1]+z[i+1]*z[j]);}H+=(r*r+s*s)/D;}return {inv:[Q,K,Px,Py,H],J,pop};}
  function run(z,T,dt,diag=false){let a=z.slice(),b=z.slice(),ks=Array.from({length:4},()=>new Float64Array(2*n)),s0=stats(z),drift=0,tailExcess=0,Jspan=0,steps=Math.ceil(T/dt/20)*20,h=T/steps;for(let t=0;t<steps;t++){rhs(a,ks[0],diag);for(let j=0;j<a.length;j++)b[j]=a[j]+h*ks[0][j]/2;rhs(b,ks[1],diag);for(let j=0;j<a.length;j++)b[j]=a[j]+h*ks[1][j]/2;rhs(b,ks[2],diag);for(let j=0;j<a.length;j++)b[j]=a[j]+h*ks[2][j];rhs(b,ks[3],diag);for(let j=0;j<a.length;j++)a[j]+=h*(ks[0][j]+2*ks[1][j]+2*ks[2][j]+ks[3][j])/6;if((t+1)%(steps/20)===0){let st=stats(a);for(let j=0;j<4+(diag?0:1);j++)drift=Math.max(drift,Math.abs(st.inv[j]-s0.inv[j]));Jspan=Math.max(Jspan,Math.abs(st.J-s0.J));for(const R of [1,2,3])tailExcess=Math.max(tailExcess,R*R*st.pop.reduce((s,v,i)=>s+(E[i]>=R*R?v:0),0)-s0.inv[1]);}}
   return {a,st:stats(a),drift,tailExcess,Jspan};}
  return {k,n,idx,rank,rhs,stats,run};
 }
 const rows=[],ranks=[],max={drift:0,refine:0,tailExcess:0};let count=0;const sites=[[0,0],[2,0],[1,1],[1,0],[0,1]],tri=sites.slice(0,3);
 const cases=[["triangle",tri,[0,0,0],[1,1,1]],["golden",sites,sites.map((_,i)=>2*Math.PI*i*i/phi**2),sites.map(()=>1)],["non-golden",sites,sites.map((_,i)=>2*Math.PI*i*i/Math.sqrt(2)),sites.map(()=>1)],["power",sites,sites.map(()=>0),sites.map(([x,y])=>1/(1+x*x+y*y))]];for(let j=0;j<4;j++)cases.push(["random"+j,sites,sites.map(()=>2*Math.PI*rnd()),sites.map(()=>1)]);
 for(let N=1;N<=5;N++){const M=model(N),r=M.rank();if(r!==M.n-4)throw Error("rank "+N+" "+r);ranks.push([N,M.n,r]);if(N<2||N>4)continue;
 for(const [name,pts,ph,w] of cases){let z=new Float64Array(2*M.n),ids=pts.map(([x,y])=>M.idx(x,y)),sum=w.reduce((a,b)=>a+b,0),target=M.idx(1,-1);ids.forEach((i,j)=>{z[2*i]=Math.sqrt(w[j]/sum)*Math.cos(ph[j]);z[2*i+1]=Math.sqrt(w[j]/sum)*Math.sin(ph[j]);});
 if(name==="triangle"){const out=new Float64Array(z.length);M.rhs(z,out);if(Math.abs(out[2*target+1]+1/(3*3**1.5))>1e-12)throw Error("coefficient "+out[2*target+1]);}
 const v=M.run(z,2,.01),fine=M.run(z,2,.005),d=M.run(z,2,.01,true);count+=3;const refine=Math.max(...v.st.pop.map((p,i)=>Math.abs(p-fine.st.pop[i]))),newAction=fine.st.pop.reduce((s,p,i)=>s+(ids.includes(i)?0:p),0),diagAction=d.st.pop.reduce((s,p,i)=>s+(ids.includes(i)?0:p),0);if(diagAction!==0||v.drift>1e-7||fine.drift>1e-7||d.drift>1e-7||refine>1e-7||fine.tailExcess>1e-7)throw Error("numeric "+JSON.stringify({N,name,refine,drift:v.drift,diagAction}));
 if(name==="triangle"&&fine.st.pop[target]<1e-4)throw Error("no transfer");
 max.drift=Math.max(max.drift,v.drift,fine.drift,d.drift);max.refine=Math.max(max.refine,refine);max.tailExcess=Math.max(max.tailExcess,v.tailExcess,fine.tailExcess,d.tailExcess);
 rows.push({N,name,initialK:M.stats(z).inv[1],newAction,target:fine.st.pop[target],parityChange:fine.Jspan,diagAction,refine});
 }}
 return {ranks,count,max,rows};
}
console.log(JSON.stringify(experiment(),null,2));
```

## Resume
Do not repeat phase sweeps. Seek an independently derived frequency-generating geometry in which integer momentum free dispersion is not the temporal spectrum, e.g. a nonuniform physical medium with independently constrained local wave travel times, and check whether logarithmic frequency differences are robust to material perturbation rather than chosen by boundary preparation. Keep physical observable and arithmetic comparison separate. Manager audit requested; no board edits or schedule changes. 
