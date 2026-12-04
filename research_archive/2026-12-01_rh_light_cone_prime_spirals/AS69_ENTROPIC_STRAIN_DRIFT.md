# AS69 — entropy-induced strain drift versus autonomous criticality (2026-12-04)

Manager handoff; follow AS68 a3e8297ac757b0a71b514cbc60ead825e1798024. Root AGENTS, excerpts of actual docs/RESEARCH_STATE, Cathedral log/protocol, continuity protocol, CI summary (PASS for other checks, not this result), and manager BOARD read. Full archive and latest manager board tail not inspected. Separate physics-first directive governs. No protected files modified.

Hypothesis: independent local strain variables, allowed to exchange energy with propagating mechanical modes, may spontaneously settle at zero average logarithmic gain (the critical random-link regime in AS67), without externally imposing the sum. Test a minimal reciprocal Hamiltonian instead of fitting desired spectral values.

Model: N independent strain coordinates x_i with momenta p_i and potential U=sum x_i²/2. Each wave channel c has coordinates q_ci, momenta v_ci and elastic extensions e_ci=exp(s_c*x_i/2)q_ci-exp(-s_c*x_i/2)q_c,i-1, q_c,-1=0, s_c=+1 or -1. H=U+sum p²/2+sum(v²+e²)/2. All dimensionless using arbitrary energy E0, time sqrt(m/k), displacement sqrt(E0/k), strain dimensionless with inertia E0*m/k. Full reciprocal Hamilton equations, no imposed mean, no zeta/primes. Compare single channel, reverse orientation, two opposing channels, uncoupled bare random x, four generic power profiles. Sample at temperature T=k_B T_physical/E0; canonical preparation is not proof of dynamical equilibration.

Exact result: for fixed x the map q_c -> e_c is triangular, determinant exp(s_c sum x/2). Integrating Gaussian q and momenta gives x marginal proportional to exp(-U/T - (sum_c s_c)*sum_i x_i/2). Thus mean x_i= -T*(sum_c s_c)/2 for quadratic U and variance T. The sign reverses when the lever orientation is reversed; two opposed channels cancel the determinant bias. A single channel cannot have zero mean at positive T in this ensemble even though the bare strain energy is even. The physical source is available wave phase-space volume, not a force inserted to force balance. With any even confining local U for which the integral converges, the mean has strictly opposite sign to sum_c s_c by pairing x and -x; the numeric quadrature includes quartic controls. Even in a microcanonical shell at energy E>0, integrating the 2(C+1)N - N = (2C+1)N momenta and elastic coordinates gives x marginal proportional to exp(-sum_c s_c sum_i x_i/2) (E-U)_+^(((2C+1)N)/2-1) (there are (C+1)N momenta and CN extensions). Pairing global x -> -x proves total mean strain has opposite sign for the single channel in this even U, with zero for opposed channels. Does not prove a typical trajectory samples the shell.

Interpretation: thermodynamic equilibrium generically biases the logarithmic gain rather than pins it to zero in this directed architecture. Symmetry can restore the balance but does not uniquely determine spectra (AS67); the paired system has zero marginal drift because equal opposite elastic channels were chosen, not because dynamics discovered arithmetic. The negative and positive drift at the chosen anchored end produce different lowest-frequency scaling; the low mode for negative drift is edge-sensitive, not evidence for bulk criticality. The reported minimum frequency uses frozen x and the + orientation as a common diagnostic, even for reverse and paired samples. The two-channel actual system has both signs. The independent samples use the derived exact canonical marginal; quadrature tests sign and quadratic result, not an independent many-body simulation of thermalization. Full Hamiltonian trajectories from canonical states test reciprocal forces and energy accounting and finite-time consistency only. No inferred long-time equilibration or real apparatus. N finite and selected T/material laws. No proof or claim of new physical law; no arithmetic inputs or outputs. Scope status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; G1/P1 remain open. Next: use a closed loop or two fixed boundaries where the elastic map is not a square triangular anchor, derive its actual partition measure and check whether the extensive entropy drift survives boundary changes; compare independent geometry and bulk localization rather than edge minimum.

Physical test: build adjustable reciprocal lever chain with a thermalized strain degree of freedom on each link, measure mean log ratio vs temperature and reverse lever orientation; compare one and two channels with matched bare strain stiffness. Verify thermalization, harmonic validity, finite displacement and stability before comparing. Independent CI and laboratory tests outstanding.

## Reproduce
Save following JS as as69.js; node as69.js. Seed fixed. Executed in tool JS. No dependencies.
~~~js
function experiment(){
let seed=691204;const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)+.5)/4294967296;const g=()=>Math.sqrt(-2*Math.log(rand()))*Math.cos(2*Math.PI*rand());const mean=a=>a.reduce((s,v)=>s+v,0)/a.length;
function spectrum(x){let n=x.length,a=x.map(t=>Math.exp(t/2)),b=x.map(t=>Math.exp(-t/2));
function count(w){let d=-w,neg=1;for(let j=1;j<2*n;j++){let t=j%2?a[(j-1)/2]:b[j/2];if(Math.abs(d)<1e-290)d=-1e-290;d=-w-t*t/d;if(d<0)neg++}return neg-n}
let s=0,m=-Infinity,lp=-Infinity;for(let i=0;i<n;i++){s+=x[i];lp=Math.max(lp,s-x[i]/2);m=Math.max(m,lp-s)}
let lo=-m-Math.log(n)-1,hi=-m+1;if(count(Math.exp(lo))!==0||count(Math.exp(hi))<1)throw Error("bracket");for(let j=0;j<48;j++){let mid=(lo+hi)/2;if(count(Math.exp(mid))>=1)hi=mid;else lo=mid}
return {logw:(hi+lo)/2,mean:s/n,counts:[.1,.03,.01,.003,.001].map(count)}}
let stats=[];for(const n of [32,128,512])for(const T of [.25,1]){
let groups={left:[],reverse:[],paired:[],bare:[]};for(let rep=0;rep<64;rep++){let z=Array.from({length:n},()=>Math.sqrt(T)*g());for(const [kind,x] of [["left",z.map(t=>t-T/2)],["reverse",z.map(t=>t+T/2)],["paired",z],["bare",Array.from({length:n},()=>Math.sqrt(T)*g())]])groups[kind].push(spectrum(x))}
for(const [kind,r] of Object.entries(groups))stats.push({n,T,kind,mean:mean(r.map(v=>v.mean)),logw:mean(r.map(v=>v.logw)),meanCounts:r[0].counts.map((_,i)=>mean(r.map(v=>v.counts[i])))});
for(const c of [-2,-1,1,2])stats.push({n,T,kind:"power"+c,...spectrum(Array.from({length:n},(_,i)=>c*Math.log((i+2)/(i+1))))});
const clean=spectrum(Array(n).fill(0));if(Math.abs(clean.logw-Math.log(2*Math.sin(Math.PI/(4*n+2))))>1e-9)throw Error("clean")}
function trajectory(signs,T,h,init){let n=init.x.length,x=init.x.slice(),p=init.p.slice(),q=init.q.map(v=>v.slice()),v=init.v.map(a=>a.slice()),fx=[],fq=[],U=0;
function forces(){fx=x.map(t=>-t);fq=q.map(a=>a.map(()=>0));U=x.reduce((s,t)=>s+t*t/2,0);for(let c=0;c<signs.length;c++){let s=signs[c];for(let i=0;i<n;i++){let a=Math.exp(s*x[i]/2),b=Math.exp(-s*x[i]/2),l=a*q[c][i],r=i?b*q[c][i-1]:0,e=l-r;U+=e*e/2;fq[c][i]-=a*e;if(i)fq[c][i-1]+=b*e;fx[i]-=s*e*(l+r)/2}}}
function E(){return U+.5*(p.reduce((s,t)=>s+t*t,0)+v.flat().reduce((s,t)=>s+t*t,0))}
forces();let E0=E(),err=0,avg=0,steps=Math.round(2/h);for(let j=0;j<steps;j++){for(let i=0;i<n;i++){p[i]+=h*fx[i]/2;x[i]+=h*p[i];for(let c=0;c<signs.length;c++){v[c][i]+=h*fq[c][i]/2;q[c][i]+=h*v[c][i]}}forces();for(let i=0;i<n;i++){p[i]+=h*fx[i]/2;for(let c=0;c<signs.length;c++)v[c][i]+=h*fq[c][i]/2}err=Math.max(err,Math.abs(E()-E0)/E0);avg+=mean(x)/steps}return {err,avg,end:mean(x)}}
let dynamics=[];for(const T of [.15,.4])for(const signs of [[1],[-1],[1,-1]]){let runs=[];for(let r=0;r<32;r++){let n=6,x=Array.from({length:n},()=>Math.sqrt(T)*g()-T*signs.reduce((s,v)=>s+v,0)/2),p=Array.from({length:n},()=>Math.sqrt(T)*g()),q=signs.map(s=>{let a=[];for(let i=0;i<n;i++)a.push((Math.sqrt(T)*g()+(i?Math.exp(-s*x[i]/2)*a[i-1]:0))/Math.exp(s*x[i]/2));return a}),v=signs.map(()=>Array.from({length:n},()=>Math.sqrt(T)*g()));let init={x,p,q,v},a=trajectory(signs,T,.0025,init),b=trajectory(signs,T,.00125,init);runs.push({initial:mean(x),a,b});}
let maxerr=Math.max(...runs.map(r=>r.b.err)),maxdiff=Math.max(...runs.map(r=>Math.abs(r.a.end-r.b.end)));if(maxerr>1e-4||maxdiff>1e-3)throw Error("refinement "+JSON.stringify({T,signs,maxerr,maxdiff}));dynamics.push({T,signs,initial:mean(runs.map(r=>r.initial)),avg:mean(runs.map(r=>r.b.avg)),end:mean(runs.map(r=>r.b.end)),maxerr,maxdiff})}
let quad=[];for(let T of [.25,1])for(let quartic of [0,.5,2])for(let tilt of [-.5,0,.5]){let z=0,s=0;for(let i=-8000;i<=8000;i++){let x=i*.001,w=Math.exp(-(x*x/2+quartic*x**4/4)/T+tilt*x);z+=w;s+=x*w}quad.push({T,quartic,tilt,mean:s/z});if(quartic===0&&Math.abs(s/z-T*tilt)>1e-10)throw Error("quadrature")}
return {stats,dynamics,quad,spectra:6*(4*64+4+1),trajectories:384}}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Executed output
~~~json
{
  "stats": [
    {
      "n": 32,
      "T": 0.25,
      "kind": "left",
      "mean": -0.09369488530770816,
      "logw": -5.674232974434241,
      "meanCounts": [
        1.40625,
        0.9375,
        0.6875,
        0.4375,
        0.265625
      ]
    },
    {
      "n": 32,
      "T": 0.25,
      "kind": "reverse",
      "mean": 0.15630511469229183,
      "logw": -2.700469341868297,
      "meanCounts": [
        0.6875,
        0.15625,
        0,
        0,
        0
      ]
    },
    {
      "n": 32,
      "T": 0.25,
      "kind": "paired",
      "mean": 0.031305114692291844,
      "logw": -3.7739438584614664,
      "meanCounts": [
        1.328125,
        0.5,
        0.265625,
        0.03125,
        0
      ]
    },
    {
      "n": 32,
      "T": 0.25,
      "kind": "bare",
      "mean": -0.006502113413466524,
      "logw": -4.27587886657882,
      "meanCounts": [
        1.265625,
        0.671875,
        0.34375,
        0.109375,
        0.0625
      ]
    },
    {
      "n": 32,
      "T": 0.25,
      "kind": "power-2",
      "logw": -7.354554273146287,
      "mean": -0.218531722591655,
      "counts": [
        1,
        1,
        1,
        1,
        1
      ]
    },
    {
      "n": 32,
      "T": 0.25,
      "kind": "power-1",
      "logw": -4.690580493660433,
      "mean": -0.1092658612958275,
      "counts": [
        1,
        1,
        1,
        0,
        0
      ]
    },
    {
      "n": 32,
      "T": 0.25,
      "kind": "power1",
      "logw": -2.365935080411763,
      "mean": 0.1092658612958275,
      "counts": [
        1,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 32,
      "T": 0.25,
      "kind": "power2",
      "logw": -2.008096924368937,
      "mean": 0.218531722591655,
      "counts": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 32,
      "T": 1,
      "kind": "left",
      "mean": -0.4876780758832061,
      "logw": -17.04482782447501,
      "meanCounts": [
        1.578125,
        1.109375,
        1,
        1,
        0.984375
      ]
    },
    {
      "n": 32,
      "T": 1,
      "kind": "reverse",
      "mean": 0.5123219241167939,
      "logw": -2.681829450413781,
      "meanCounts": [
        0.671875,
        0.203125,
        0.046875,
        0.03125,
        0
      ]
    },
    {
      "n": 32,
      "T": 1,
      "kind": "paired",
      "mean": 0.012321924116793777,
      "logw": -6.48740971540692,
      "meanCounts": [
        1.75,
        1.09375,
        0.765625,
        0.515625,
        0.359375
      ]
    },
    {
      "n": 32,
      "T": 1,
      "kind": "bare",
      "mean": 0.026879586804293257,
      "logw": -5.953769633908042,
      "meanCounts": [
        1.734375,
        0.953125,
        0.609375,
        0.375,
        0.265625
      ]
    },
    {
      "n": 32,
      "T": 1,
      "kind": "power-2",
      "logw": -7.354554273146287,
      "mean": -0.218531722591655,
      "counts": [
        1,
        1,
        1,
        1,
        1
      ]
    },
    {
      "n": 32,
      "T": 1,
      "kind": "power-1",
      "logw": -4.690580493660433,
      "mean": -0.1092658612958275,
      "counts": [
        1,
        1,
        1,
        0,
        0
      ]
    },
    {
      "n": 32,
      "T": 1,
      "kind": "power1",
      "logw": -2.365935080411763,
      "mean": 0.1092658612958275,
      "counts": [
        1,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 32,
      "T": 1,
      "kind": "power2",
      "logw": -2.008096924368937,
      "mean": 0.218531722591655,
      "counts": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 128,
      "T": 0.25,
      "kind": "left",
      "mean": -0.12199444174342321,
      "logw": -18.293160719637672,
      "meanCounts": [
        4.421875,
        1.796875,
        1.203125,
        1.015625,
        1
      ]
    },
    {
      "n": 128,
      "T": 0.25,
      "kind": "reverse",
      "mean": 0.12800555825657683,
      "logw": -4.305047960923409,
      "meanCounts": [
        3.859375,
        1.03125,
        0.28125,
        0.09375,
        0.0625
      ]
    },
    {
      "n": 128,
      "T": 0.25,
      "kind": "paired",
      "mean": 0.0030055582565768095,
      "logw": -7.8933318186211245,
      "meanCounts": [
        5.109375,
        2.296875,
        1.203125,
        0.796875,
        0.546875
      ]
    },
    {
      "n": 128,
      "T": 0.25,
      "kind": "bare",
      "mean": -0.004486908634691586,
      "logw": -8.262993721857756,
      "meanCounts": [
        4.9375,
        2.21875,
        1.203125,
        0.890625,
        0.65625
      ]
    },
    {
      "n": 128,
      "T": 0.25,
      "kind": "power-2",
      "logw": -10.735292870021448,
      "mean": -0.07593456881815107,
      "counts": [
        4,
        1,
        1,
        1,
        1
      ]
    },
    {
      "n": 128,
      "T": 0.25,
      "kind": "power-1",
      "logw": -6.739227885522119,
      "mean": -0.037967284409075534,
      "counts": [
        4,
        1,
        1,
        1,
        0
      ]
    },
    {
      "n": 128,
      "T": 0.25,
      "kind": "power1",
      "logw": -3.7188919413321235,
      "mean": 0.037967284409075534,
      "counts": [
        4,
        1,
        0,
        0,
        0
      ]
    },
    {
      "n": 128,
      "T": 0.25,
      "kind": "power2",
      "logw": -3.3610129725071314,
      "mean": 0.07593456881815107,
      "counts": [
        3,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 128,
      "T": 1,
      "kind": "left",
      "mean": -0.5011766157642844,
      "logw": -65.50870507647956,
      "meanCounts": [
        3.78125,
        1.828125,
        1.328125,
        1.109375,
        1.015625
      ]
    },
    {
      "n": 128,
      "T": 1,
      "kind": "reverse",
      "mean": 0.49882338423571576,
      "logw": -4.276229049997032,
      "meanCounts": [
        3.125,
        1.046875,
        0.421875,
        0.109375,
        0.015625
      ]
    },
    {
      "n": 128,
      "T": 1,
      "kind": "paired",
      "mean": -0.0011766157642843478,
      "logw": -13.856099240015823,
      "meanCounts": [
        7,
        3.765625,
        2.515625,
        1.734375,
        1.375
      ]
    },
    {
      "n": 128,
      "T": 1,
      "kind": "bare",
      "mean": -0.01722796097726523,
      "logw": -14.362919933362283,
      "meanCounts": [
        6.90625,
        3.828125,
        2.40625,
        1.609375,
        1.34375
      ]
    },
    {
      "n": 128,
      "T": 1,
      "kind": "power-2",
      "logw": -10.735292870021448,
      "mean": -0.07593456881815107,
      "counts": [
        4,
        1,
        1,
        1,
        1
      ]
    },
    {
      "n": 128,
      "T": 1,
      "kind": "power-1",
      "logw": -6.739227885522119,
      "mean": -0.037967284409075534,
      "counts": [
        4,
        1,
        1,
        1,
        0
      ]
    },
    {
      "n": 128,
      "T": 1,
      "kind": "power1",
      "logw": -3.7188919413321235,
      "mean": 0.037967284409075534,
      "counts": [
        4,
        1,
        0,
        0,
        0
      ]
    },
    {
      "n": 128,
      "T": 1,
      "kind": "power2",
      "logw": -3.3610129725071314,
      "mean": 0.07593456881815107,
      "counts": [
        3,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 512,
      "T": 0.25,
      "kind": "left",
      "mean": -0.12154398469751393,
      "logw": -64.60590999860959,
      "meanCounts": [
        15.90625,
        5.515625,
        2.6875,
        1.640625,
        1.28125
      ]
    },
    {
      "n": 512,
      "T": 0.25,
      "kind": "reverse",
      "mean": 0.1284560153024861,
      "logw": -5.37704763964623,
      "meanCounts": [
        15.296875,
        4.40625,
        1.1875,
        0.328125,
        0.09375
      ]
    },
    {
      "n": 512,
      "T": 0.25,
      "kind": "paired",
      "mean": 0.003456015302486105,
      "logw": -14.462952096008234,
      "meanCounts": [
        19.203125,
        8.359375,
        4.734375,
        2.84375,
        1.90625
      ]
    },
    {
      "n": 512,
      "T": 0.25,
      "kind": "bare",
      "mean": -0.004699226298486112,
      "logw": -15.80042329607879,
      "meanCounts": [
        19.5625,
        8.46875,
        4.75,
        2.78125,
        1.921875
      ]
    },
    {
      "n": 512,
      "T": 0.25,
      "kind": "power-2",
      "logw": -14.179239936449836,
      "mean": -0.024376077520198273,
      "counts": [
        16,
        4,
        1,
        1,
        1
      ]
    },
    {
      "n": 512,
      "T": 0.25,
      "kind": "power-1",
      "logw": -8.810813844220558,
      "mean": -0.012188038760099136,
      "counts": [
        16,
        5,
        2,
        1,
        1
      ]
    },
    {
      "n": 512,
      "T": 0.25,
      "kind": "power1",
      "logw": -5.096516387076836,
      "mean": 0.012188038760099136,
      "counts": [
        16,
        4,
        1,
        0,
        0
      ]
    },
    {
      "n": 512,
      "T": 0.25,
      "kind": "power2",
      "logw": -4.738634699186083,
      "mean": 0.024376077520198273,
      "counts": [
        15,
        4,
        1,
        0,
        0
      ]
    },
    {
      "n": 512,
      "T": 1,
      "kind": "left",
      "mean": -0.502750711879163,
      "logw": -258.7836074002633,
      "meanCounts": [
        13.328125,
        4.90625,
        2.265625,
        1.453125,
        1.109375
      ]
    },
    {
      "n": 512,
      "T": 1,
      "kind": "reverse",
      "mean": 0.49724928812083696,
      "logw": -5.55672725312069,
      "meanCounts": [
        12.71875,
        4.0625,
        1.234375,
        0.4375,
        0.171875
      ]
    },
    {
      "n": 512,
      "T": 1,
      "kind": "paired",
      "mean": -0.0027507118791632182,
      "logw": -30.313713311643095,
      "meanCounts": [
        27.125,
        14.515625,
        9.171875,
        6.15625,
        4.5625
      ]
    },
    {
      "n": 512,
      "T": 1,
      "kind": "bare",
      "mean": -0.006451305248545008,
      "logw": -29.817738201475375,
      "meanCounts": [
        27.78125,
        14.96875,
        9.484375,
        6.203125,
        4.65625
      ]
    },
    {
      "n": 512,
      "T": 1,
      "kind": "power-2",
      "logw": -14.179239936449836,
      "mean": -0.024376077520198273,
      "counts": [
        16,
        4,
        1,
        1,
        1
      ]
    },
    {
      "n": 512,
      "T": 1,
      "kind": "power-1",
      "logw": -8.810813844220558,
      "mean": -0.012188038760099136,
      "counts": [
        16,
        5,
        2,
        1,
        1
      ]
    },
    {
      "n": 512,
      "T": 1,
      "kind": "power1",
      "logw": -5.096516387076836,
      "mean": 0.012188038760099136,
      "counts": [
        16,
        4,
        1,
        0,
        0
      ]
    },
    {
      "n": 512,
      "T": 1,
      "kind": "power2",
      "logw": -4.738634699186083,
      "mean": 0.024376077520198273,
      "counts": [
        15,
        4,
        1,
        0,
        0
      ]
    }
  ],
  "dynamics": [
    {
      "T": 0.15,
      "signs": [
        1
      ],
      "initial": -0.0792830989137098,
      "avg": -0.08775776120356396,
      "end": -0.069874229056256,
      "maxerr": 0.0000012718035981146675,
      "maxdiff": 8.18825963450065e-7
    },
    {
      "T": 0.15,
      "signs": [
        -1
      ],
      "initial": 0.13324083879411702,
      "avg": 0.12246944779087347,
      "end": 0.0898054533324241,
      "maxerr": 0.0000011928194808330332,
      "maxdiff": 4.804929596424756e-7
    },
    {
      "T": 0.15,
      "signs": [
        1,
        -1
      ],
      "initial": -0.014489120303703877,
      "avg": -0.011706559868332982,
      "end": -0.03359780565255542,
      "maxerr": 4.638462050286698e-7,
      "maxdiff": 4.805825451342782e-7
    },
    {
      "T": 0.4,
      "signs": [
        1
      ],
      "initial": -0.1312900758610485,
      "avg": -0.1875666172893554,
      "end": -0.23425465559990022,
      "maxerr": 0.000013177227028431208,
      "maxdiff": 0.00001105439763349203
    },
    {
      "T": 0.4,
      "signs": [
        -1
      ],
      "initial": 0.21582924463859104,
      "avg": 0.21450815546973293,
      "end": 0.22857112588254497,
      "maxerr": 0.000049632136785078336,
      "maxdiff": 0.00019066234408560145
    },
    {
      "T": 0.4,
      "signs": [
        1,
        -1
      ],
      "initial": 0.021570205111764437,
      "avg": -0.001809579981455472,
      "end": -0.019479249101073157,
      "maxerr": 0.000017029997143315044,
      "maxdiff": 0.000019577364072598247
    }
  ],
  "quad": [
    {
      "T": 0.25,
      "quartic": 0,
      "tilt": -0.5,
      "mean": -0.12500000000000136
    },
    {
      "T": 0.25,
      "quartic": 0,
      "tilt": 0,
      "mean": -4.048333593625822e-18
    },
    {
      "T": 0.25,
      "quartic": 0,
      "tilt": 0.5,
      "mean": 0.12500000000000017
    },
    {
      "T": 0.25,
      "quartic": 0.5,
      "tilt": -0.5,
      "mean": -0.09846513440586689
    },
    {
      "T": 0.25,
      "quartic": 0.5,
      "tilt": 0,
      "mean": 1.5190392010603554e-17
    },
    {
      "T": 0.25,
      "quartic": 0.5,
      "tilt": 0.5,
      "mean": 0.09846513440586589
    },
    {
      "T": 0.25,
      "quartic": 2,
      "tilt": -0.5,
      "mean": -0.07218720743397831
    },
    {
      "T": 0.25,
      "quartic": 2,
      "tilt": 0,
      "mean": -7.326632661588374e-18
    },
    {
      "T": 0.25,
      "quartic": 2,
      "tilt": 0.5,
      "mean": 0.07218720743397826
    },
    {
      "T": 1,
      "quartic": 0,
      "tilt": -0.5,
      "mean": -0.49999999999976535
    },
    {
      "T": 1,
      "quartic": 0,
      "tilt": 0,
      "mean": -8.471139474460875e-17
    },
    {
      "T": 1,
      "quartic": 0,
      "tilt": 0.5,
      "mean": 0.4999999999997617
    },
    {
      "T": 1,
      "quartic": 0.5,
      "tilt": -0.5,
      "mean": -0.2862467223292154
    },
    {
      "T": 1,
      "quartic": 0.5,
      "tilt": 0,
      "mean": 2.908461079717078e-17
    },
    {
      "T": 1,
      "quartic": 0.5,
      "tilt": 0.5,
      "mean": 0.28624672232921444
    },
    {
      "T": 1,
      "quartic": 2,
      "tilt": -0.5,
      "mean": -0.18124376473911966
    },
    {
      "T": 1,
      "quartic": 2,
      "tilt": 0,
      "mean": 3.909702205270646e-18
    },
    {
      "T": 1,
      "quartic": 2,
      "tilt": 0.5,
      "mean": 0.18124376473911932
    }
  ],
  "spectra": 1566,
  "trajectories": 384
}
~~~
