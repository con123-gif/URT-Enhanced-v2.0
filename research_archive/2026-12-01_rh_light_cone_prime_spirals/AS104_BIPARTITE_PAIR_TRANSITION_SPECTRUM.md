# AS104 — protected pair dynamics versus measurable removal spectrum (2026-12-05)

Manager handoff, arithmetic spectrum. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite two-boson model; P1/G1 OPEN. Prior AS103 receiver bound modes 091ae22 and AS103 reciprocal transition readout (blob 2569dcd0) distinguish detector lines from source. BOARD.md M100 (blob 864e0123) requests microscopic transition amplitudes at fixed species. Root AGENTS, RESEARCH_STATE, log, protocol, continuity and latest Cathedral CI summary ffd9d311 (unrelated PASS) inspected; auxiliary archives not exhaustive. Independent physics lane, no native Cathedral claim or prior file edits.

## Physical hypothesis and discriminator
Can interaction-generated protected collective modes also fix microscopic transition frequencies? Consider number-conserving two-boson hopping Hamiltonian H=sum_ij h_ij a_i^dagger a_j + U/2 sum_i n_i(n_i-1), h real symmetric with zero diagonal, units J0, time hbar/J0. Use normalized local pair states |ii>=(a_i^dagger)^2|0>/sqrt(2). Prepare |P>=sum_i c_i |ii>, c_i=+/-1/sqrt(N), total two particles, mean energy U in all cases at fixed U. Exact action:
(H-U)|P>=sqrt(2) sum_(i<j) h_ij (c_i+c_j)|ij>.
Thus energy variance equals 2 sum_(i<j) h_ij^2 (c_i+c_j)^2. For staggered c_i on a bipartite graph, every bond connects opposite signs: variance exactly zero, even for bond disorder and arbitrary real odd-distance hopping. This is destructive interference in the two-particle transition, not an assumed universal energy exponent. A same-sublattice hop breaks protection. On connected bipartite graphs this pair-only cancellation requires alternating sign on every nonzero bond. It is a prepared eigenstate, not dynamical attraction or spontaneous selection.

Independent removal spectroscopy: a_j|P>=sqrt(2)c_j|j>. For a protected eigenstate, final one-particle mode |v_m> with energy e_m has emitted transition energy U-e_m (relative reference; carrier offset can make absolute frequencies positive). Incoherently summing over equally calibrated local removal channels yields weight sum_j |<v_m|a_j|P>|^2=2/N for every orthonormal mode, including degeneracy counted by multiplicity. Thus normalized removal spectrum is reflected one-particle density of states, not a sharp line at U. Mean U and variance tr(h^2)/N for zero diagonal. The stationary pair autocorrelation has a single energy but local removal probes a broad material-dependent spectrum. A coherent momentum-selective probe would differ, not equivalent to local removal. For weak external spectroscopy this is a transition matrix element, not simulated irreversible photon emission; full isolated initial dynamics remains number conserving. Physical prediction: in a bosonic resonator array prepare alternating doublon phase and vary same-sublattice coupling, maintaining rms hopping; pair return loses protection but on bipartite controls remains exactly one, even while local transition lines move with calibrated one-body spectrum. No zeta, primes, log clock or target frequency in dynamics. Conventional bipartite destructive interference / pair-state mechanism; no claim of new fundamental law.

## Local executed test
Three even ring sizes, six hopping profiles including two independent seeded random odd-bond preparations, inverse-square odd-only and all-distance controls, and random even-bond control; every h normalized to tr(h^2)/N=2. U=2,6, uniform and staggered pair preparations. 72 preparations, 36 two-body and 18 one-body diagonalizations via cyclic Jacobi; evaluate autocorrelation at 201 samples t=0..50. Check matrix symmetry, eigenpair and orthogonality, norm, energy expectation, variance identity, protected state return and removal moments. All coded assertions executed successfully in local JS. The energy moments are spectral identities, not a separate time integration. Random controls explicitly distinguish symmetry-preserving and symmetry-breaking disorder. Summary:
~~~json
{
  "rows": 72,
  "diagonalizations": 54,
  "maxRes": 1.1142475830894227e-13,
  "maxOrth": 4.39648317751562e-14,
  "maxMomentError": 5.400124791776761e-13,
  "byType": [
    {
      "type": "nearest",
      "staggerVar": [
        1.4047884362428402e-27,
        5.828499579964526e-26
      ],
      "staggerReturn": [
        1,
        1
      ],
      "staggerWeight": [
        1.0000000000000009,
        1.0000000000000298
      ],
      "uniformVar": [
        7.999999999999997,
        8.000000000000346
      ],
      "uniformReturn": [
        0.0012942456426088009,
        0.498946685790585
      ],
      "removalMin": 6.661338147750939e-16,
      "removalMax": 3.9999999999999996
    },
    {
      "type": "randomOdd1",
      "staggerVar": [
        6.38914214556549e-29,
        5.710359118402208e-26
      ],
      "staggerReturn": [
        1,
        1
      ],
      "staggerWeight": [
        1.0000000000000044,
        1.0000000000000253
      ],
      "uniformVar": [
        8.00000000000001,
        8.000000000000233
      ],
      "uniformReturn": [
        0.00045176298725223117,
        0.09803620959490075
      ],
      "removalMin": -0.06554971415457533,
      "removalMax": 4.0655497141545744
    },
    {
      "type": "randomOdd2",
      "staggerVar": [
        7.7911451971394e-30,
        4.3688199170703527e-26
      ],
      "staggerReturn": [
        1,
        1
      ],
      "staggerWeight": [
        1.0000000000000053,
        1.0000000000000258
      ],
      "uniformVar": [
        8.00000000000005,
        8.000000000000348
      ],
      "uniformReturn": [
        0.00018996918700087158,
        0.03828412321449395
      ],
      "removalMin": 0.003925162770531232,
      "removalMax": 3.9960748372294694
    },
    {
      "type": "oddPower",
      "staggerVar": [
        4.347441716020141e-27,
        4.999069164053649e-26
      ],
      "staggerReturn": [
        1,
        1
      ],
      "staggerWeight": [
        1.0000000000000044,
        1.0000000000000218
      ],
      "uniformVar": [
        8.00000000000001,
        8.000000000000279
      ],
      "uniformReturn": [
        0.000008330574305862257,
        0.41068752877969017
      ],
      "removalMin": -0.20863052149693262,
      "removalMax": 4.20863052149693
    },
    {
      "type": "allPower",
      "staggerVar": [
        0.47884990035156594,
        0.4977519350126353
      ],
      "staggerReturn": [
        0.685304750510592,
        0.9541367348640394
      ],
      "staggerWeight": [
        0,
        0
      ],
      "uniformVar": [
        8.000000000000053,
        8.000000000000544
      ],
      "uniformReturn": [
        0.04500731186593748,
        0.6508006154810979
      ],
      "removalMin": null,
      "removalMax": null
    },
    {
      "type": "randomEven",
      "staggerVar": [
        0.3502967056487212,
        0.5692012209918391
      ],
      "staggerReturn": [
        0.023530865918040232,
        0.9237915537651973
      ],
      "staggerWeight": [
        0,
        0
      ],
      "uniformVar": [
        7.999999999999985,
        8.000000000000284
      ],
      "uniformReturn": [
        0.00020557653389713073,
        0.017097497022740465
      ],
      "removalMin": null,
      "removalMax": null
    }
  ]
}
~~~
Limitations: investigator-selected ring, interaction strengths, pair preparation and hopping; odd-power hops nonlocal; finite sizes, two random bipartite seeds, one random broken control per size; no continuum, laboratory, independent CI or actual detector backreaction; no evidence for an arithmetic spectrum or universal threshold. The exact cancellation is restricted to this two-particle sector and prescribed initial state. No claim of nonlinear spontaneous selection or RH proof. Next: test whether autonomous scattering of initially separated particles preferentially prepares the protected sector without an imposed phase, measuring projection weights and distinguishing conservation from preparation. Manager should audit pair action and removal identity. No schedule changes.

## Replay
Save as as104.js and run node as104.js.
~~~javascript
function experiment(){
const sum=a=>a.reduce((s,x)=>s+x,0), norm=a=>Math.sqrt(sum(a.map(x=>x*x)));
function diag(H){
 let n=H.length,A=H.map(r=>r.slice()),V=H.map((r,i)=>r.map((_,j)=>+(i===j)));
 let sweep=0;
 for(;sweep<65;sweep++){
 let off=0;
 for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){
 let b=A[p][q];off=Math.max(off,Math.abs(b));if(Math.abs(b)<1e-13)continue;
 let z=(A[q][q]-A[p][p])/(2*b),t=(z>=0?1:-1)/(Math.abs(z)+Math.hypot(1,z)),c=1/Math.hypot(1,t),s=t*c;
 A[p][p]-=t*b;A[q][q]+=t*b;A[p][q]=A[q][p]=0;
 for(let k=0;k<n;k++){
 if(k!==p&&k!==q){let x=A[k][p],y=A[k][q];A[k][p]=A[p][k]=c*x-s*y;A[k][q]=A[q][k]=s*x+c*y;}
 let x=V[k][p],y=V[k][q];V[k][p]=c*x-s*y;V[k][q]=s*x+c*y;
 }
 }
 if(off<1e-11)break;
 }
 let E=A.map((r,i)=>r[i]),res=0,orth=0;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){
 let h=0,v=0;for(let k=0;k<n;k++){h+=H[i][k]*V[k][j];v+=V[k][i]*V[k][j];}
 res=Math.max(res,Math.abs(h-V[i][j]*E[j]));orth=Math.max(orth,Math.abs(v-(i===j?1:0)));
 }
 if(sweep>=65||res>1e-9||orth>1e-9)throw Error("diag");
 return {E,V,res,orth};
}
let rows=[];
for(let N of [8,12,16])for(let type of ["nearest","randomOdd1","randomOdd2","oddPower","allPower","randomEven"]){
 let seed=1041205+N+(type==="randomOdd2"?97:0);
 let rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 let h=Array.from({length:N},()=>Array(N).fill(0));
 for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){
 let d=Math.min(j-i,N-j+i),v=0;
 if(type==="nearest")v=d===1?1:0;
 if(type.startsWith("randomOdd"))v=d===1?.5+rand():0;
 if(type==="oddPower")v=d%2?1/d**2:0;
 if(type==="allPower")v=1/d**2;
 if(type==="randomEven")v=d===1?.5+rand():d===2?.25*(.5+rand()):0;
 h[i][j]=h[j][i]=-v;
 }
 // Match one-particle second moment across all controls.
 let h2=sum(h.map(r=>sum(r.map(x=>x*x))))/N;
 h=h.map(r=>r.map(x=>x*Math.sqrt(2/h2)));
 const one=diag(h),pairs=[],index=new Map();
 for(let i=0;i<N;i++)for(let j=i;j<N;j++){index.set(i*N+j,pairs.length);pairs.push([i,j]);}
 const M=pairs.length;
 const idx=(i,j)=>index.get(Math.min(i,j)*N+Math.max(i,j));
 for(let U of [2,6]){
 let H=Array.from({length:M},()=>Array(M).fill(0));
 for(let k=0;k<M;k++){
 let [i,j]=pairs[k],occ=Array(N).fill(0);occ[i]++;occ[j]++;
 H[k][k]=i===j?U:0;
 for(let b=0;b<N;b++)if(occ[b])for(let a=0;a<N;a++)if(a!==b&&h[a][b]){
 let n=occ.slice(),v=h[a][b]*Math.sqrt(n[b]*(n[a]+1));n[b]--;n[a]++;
 let out=[];for(let z=0;z<N;z++)for(let l=0;l<n[z];l++)out.push(z);
 H[idx(...out)][k]+=v;
 }
 }
 let sym=0;for(let i=0;i<M;i++)for(let j=0;j<M;j++)sym=Math.max(sym,Math.abs(H[i][j]-H[j][i]));
 if(sym>1e-12)throw Error("hermiticity");
 let two=diag(H);
 for(let stagger of [false,true]){
 let c=Array.from({length:N},(_,i)=>(stagger&&i%2?-1:1)/Math.sqrt(N));
 let psi=pairs.map(([i,j])=>i===j?c[i]:0);
 let w=two.E.map((e,j)=>sum(psi.map((v,i)=>v*two.V[i][j]))**2);
 let mean=sum(w.map((v,i)=>v*two.E[i])),varE=sum(w.map((v,i)=>v*(two.E[i]-U)**2));
 let exact=0;for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)exact+=2*h[i][j]**2*(c[i]+c[j])**2;
 let weight=sum(w.filter((_,i)=>Math.abs(two.E[i]-U)<1e-8));
 let minReturn=1;
 for(let t=0;t<=50;t+=.25){
 let re=sum(w.map((v,i)=>v*Math.cos((two.E[i]-U)*t))),im=sum(w.map((v,i)=>v*Math.sin((two.E[i]-U)*t)));
 minReturn=Math.min(minReturn,re*re+im*im);
 }
 if(Math.abs(sum(w)-1)>1e-9||Math.abs(mean-U)>1e-9||Math.abs(varE-exact)>1e-8)throw Error("moment");
 let removal=null;
 if(exact<1e-12){
 let all=one.E.map((e,j)=>sum(c.map((v,i)=>2*v*v*one.V[i][j]**2))/2);
 let mu=sum(all.map((v,j)=>v*(U-one.E[j]))),variance=sum(all.map((v,j)=>v*(U-one.E[j]-mu)**2));
 let maxFlat=Math.max(...all.map(v=>Math.abs(v-1/N)));
 if(Math.abs(mu-U)>1e-9||Math.abs(variance-2)>1e-9||maxFlat>1e-9||weight<1-1e-9||minReturn<1-1e-9)throw Error("protected");
 removal={mean:mu,sd:Math.sqrt(variance),min:Math.min(...one.E.map(e=>U-e)),max:Math.max(...one.E.map(e=>U-e)),maxFlat};
 }
 rows.push({N,type,U,stagger,mean,varE,exact,weight,minReturn,removal,res:Math.max(one.res,two.res),orth:Math.max(one.orth,two.orth)});
 }
 }
}
let summary={rows:rows.length,diagonalizations:54,maxRes:Math.max(...rows.map(r=>r.res)),maxOrth:Math.max(...rows.map(r=>r.orth)),maxMomentError:Math.max(...rows.map(r=>Math.abs(r.varE-r.exact))),byType:[]};
for(let type of [...new Set(rows.map(r=>r.type))]){
 let a=rows.filter(r=>r.type===type&&r.stagger),b=rows.filter(r=>r.type===type&&!r.stagger);
 let range=(a,k)=>[Math.min(...a.map(r=>r[k])),Math.max(...a.map(r=>r[k]))];
 summary.byType.push({type,staggerVar:range(a,"varE"),staggerReturn:range(a,"minReturn"),staggerWeight:range(a,"weight"),uniformVar:range(b,"varE"),uniformReturn:range(b,"minReturn"),removalMin:a[0].removal?.min??null,removalMax:a[0].removal?.max??null});
}
return {summary,rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Full executed rows:
~~~json
[
  {
    "N": 8,
    "type": "nearest",
    "U": 2,
    "stagger": false,
    "mean": 1.9999999999999234,
    "varE": 8.000000000000346,
    "exact": 7.999999999999999,
    "weight": 5.8259380817713885e-31,
    "minReturn": 0.0012942456426088009,
    "removal": null,
    "res": 8.694434061595757e-14,
    "orth": 1.021405182655144e-14
  },
  {
    "N": 8,
    "type": "nearest",
    "U": 2,
    "stagger": true,
    "mean": 2.0000000000000053,
    "varE": 2.3990353588037953e-27,
    "exact": 0,
    "weight": 1.0000000000000009,
    "minReturn": 1,
    "removal": {
      "mean": 2,
      "sd": 1.414213562373095,
      "min": 6.661338147750939e-16,
      "max": 3.9999999999999996,
      "maxFlat": 1.249000902703301e-16
    },
    "res": 8.694434061595757e-14,
    "orth": 1.021405182655144e-14
  },
  {
    "N": 8,
    "type": "nearest",
    "U": 6,
    "stagger": false,
    "mean": 6.000000000000055,
    "varE": 7.999999999999997,
    "exact": 7.999999999999999,
    "weight": 3.774822690998982e-32,
    "minReturn": 0.4560761788488207,
    "removal": null,
    "res": 6.872367258603518e-14,
    "orth": 1.1324274851176597e-14
  },
  {
    "N": 8,
    "type": "nearest",
    "U": 6,
    "stagger": true,
    "mean": 6.00000000000005,
    "varE": 1.4047884362428402e-27,
    "exact": 0,
    "weight": 1.0000000000000093,
    "minReturn": 1,
    "removal": {
      "mean": 6,
      "sd": 1.414213562373095,
      "min": 4.000000000000001,
      "max": 8,
      "maxFlat": 1.249000902703301e-16
    },
    "res": 6.872367258603518e-14,
    "orth": 1.1324274851176597e-14
  },
  {
    "N": 8,
    "type": "randomOdd1",
    "U": 2,
    "stagger": false,
    "mean": 2.0000000000000235,
    "varE": 8.000000000000021,
    "exact": 8,
    "weight": 2.1233377636869275e-30,
    "minReturn": 0.004577623588509892,
    "removal": null,
    "res": 7.740336149808513e-14,
    "orth": 9.769962616701378e-15
  },
  {
    "N": 8,
    "type": "randomOdd1",
    "U": 2,
    "stagger": true,
    "mean": 2.0000000000000098,
    "varE": 6.38914214556549e-29,
    "exact": 0,
    "weight": 1.0000000000000044,
    "minReturn": 1,
    "removal": {
      "mean": 2.0000000000000004,
      "sd": 1.4142135623730954,
      "min": -0.06554971415457533,
      "max": 4.0655497141545744,
      "maxFlat": 1.942890293094024e-16
    },
    "res": 7.740336149808513e-14,
    "orth": 9.769962616701378e-15
  },
  {
    "N": 8,
    "type": "randomOdd1",
    "U": 6,
    "stagger": false,
    "mean": 6.0000000000000515,
    "varE": 8.00000000000001,
    "exact": 8,
    "weight": 2.4960052079258577e-31,
    "minReturn": 0.09803620959490075,
    "removal": null,
    "res": 7.352885661449093e-14,
    "orth": 9.103828801926284e-15
  },
  {
    "N": 8,
    "type": "randomOdd1",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000047,
    "varE": 2.5480801927294e-26,
    "exact": 0,
    "weight": 1.0000000000000075,
    "minReturn": 1,
    "removal": {
      "mean": 6.000000000000003,
      "sd": 1.4142135623730954,
      "min": 3.9344502858454247,
      "max": 8.065549714154574,
      "maxFlat": 1.942890293094024e-16
    },
    "res": 7.352885661449093e-14,
    "orth": 9.103828801926284e-15
  },
  {
    "N": 8,
    "type": "randomOdd2",
    "U": 2,
    "stagger": false,
    "mean": 2.0000000000000027,
    "varE": 8.00000000000005,
    "exact": 7.999999999999995,
    "weight": 1.3019286424057714e-31,
    "minReturn": 0.00023442629795825495,
    "removal": null,
    "res": 6.611378111642807e-14,
    "orth": 9.325873406851315e-15
  },
  {
    "N": 8,
    "type": "randomOdd2",
    "U": 2,
    "stagger": true,
    "mean": 2.000000000000013,
    "varE": 7.7911451971394e-30,
    "exact": 0,
    "weight": 1.0000000000000067,
    "minReturn": 1,
    "removal": {
      "mean": 2,
      "sd": 1.4142135623730945,
      "min": 0.003925162770531232,
      "max": 3.9960748372294694,
      "maxFlat": 1.1102230246251565e-16
    },
    "res": 6.611378111642807e-14,
    "orth": 9.325873406851315e-15
  },
  {
    "N": 8,
    "type": "randomOdd2",
    "U": 6,
    "stagger": false,
    "mean": 6.000000000000002,
    "varE": 8.000000000000073,
    "exact": 7.999999999999995,
    "weight": 2.246404687133272e-30,
    "minReturn": 0.0013513196976812864,
    "removal": null,
    "res": 1.0379197501464432e-13,
    "orth": 9.103828801926284e-15
  },
  {
    "N": 8,
    "type": "randomOdd2",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000031,
    "varE": 1.4880167174890907e-29,
    "exact": 0,
    "weight": 1.0000000000000053,
    "minReturn": 1,
    "removal": {
      "mean": 6,
      "sd": 1.4142135623730945,
      "min": 4.003925162770531,
      "max": 7.99607483722947,
      "maxFlat": 1.1102230246251565e-16
    },
    "res": 1.0379197501464432e-13,
    "orth": 9.103828801926284e-15
  },
  {
    "N": 8,
    "type": "oddPower",
    "U": 2,
    "stagger": false,
    "mean": 2.000000000000007,
    "varE": 8.00000000000001,
    "exact": 7.999999999999996,
    "weight": 4.333342374871281e-30,
    "minReturn": 0.003014333917237544,
    "removal": null,
    "res": 5.937438041225818e-14,
    "orth": 7.993605777301127e-15
  },
  {
    "N": 8,
    "type": "oddPower",
    "U": 2,
    "stagger": true,
    "mean": 2.0000000000000084,
    "varE": 7.33136197528422e-27,
    "exact": 0,
    "weight": 1.0000000000000044,
    "minReturn": 1,
    "removal": {
      "mean": 2.000000000000001,
      "sd": 1.4142135623730956,
      "min": -0.20863052149693262,
      "max": 4.20863052149693,
      "maxFlat": 1.942890293094024e-16
    },
    "res": 5.937438041225818e-14,
    "orth": 7.993605777301127e-15
  },
  {
    "N": 8,
    "type": "oddPower",
    "U": 6,
    "stagger": false,
    "mean": 6.000000000000033,
    "varE": 8.000000000000117,
    "exact": 7.999999999999996,
    "weight": 1.232595164407831e-32,
    "minReturn": 0.38841653048635316,
    "removal": null,
    "res": 5.86475312758239e-14,
    "orth": 7.771561172376096e-15
  },
  {
    "N": 8,
    "type": "oddPower",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000043,
    "varE": 4.347441716020141e-27,
    "exact": 0,
    "weight": 1.0000000000000067,
    "minReturn": 1,
    "removal": {
      "mean": 6.000000000000002,
      "sd": 1.4142135623730956,
      "min": 3.7913694785030674,
      "max": 8.20863052149693,
      "maxFlat": 1.942890293094024e-16
    },
    "res": 5.86475312758239e-14,
    "orth": 7.771561172376096e-15
  },
  {
    "N": 8,
    "type": "allPower",
    "U": 2,
    "stagger": false,
    "mean": 2.000000000000014,
    "varE": 8.000000000000053,
    "exact": 7.9999999999999964,
    "weight": 0,
    "minReturn": 0.04500731186593748,
    "removal": null,
    "res": 8.413219517571024e-14,
    "orth": 8.43769498715119e-15
  },
  {
    "N": 8,
    "type": "allPower",
    "U": 2,
    "stagger": true,
    "mean": 2.0000000000000093,
    "varE": 0.4788499003515698,
    "exact": 0.47884990035156844,
    "weight": 0,
    "minReturn": 0.685304750510592,
    "removal": null,
    "res": 8.413219517571024e-14,
    "orth": 8.43769498715119e-15
  },
  {
    "N": 8,
    "type": "allPower",
    "U": 6,
    "stagger": false,
    "mean": 6.000000000000049,
    "varE": 8.00000000000008,
    "exact": 7.9999999999999964,
    "weight": 0,
    "minReturn": 0.591416894331149,
    "removal": null,
    "res": 6.628031457012185e-14,
    "orth": 9.103828801926284e-15
  },
  {
    "N": 8,
    "type": "allPower",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000048,
    "varE": 0.47884990035156594,
    "exact": 0.47884990035156844,
    "weight": 0,
    "minReturn": 0.953565683134769,
    "removal": null,
    "res": 6.628031457012185e-14,
    "orth": 9.103828801926284e-15
  },
  {
    "N": 8,
    "type": "randomEven",
    "U": 2,
    "stagger": false,
    "mean": 2.0000000000000373,
    "varE": 7.999999999999985,
    "exact": 7.999999999999998,
    "weight": 0,
    "minReturn": 0.0006881854530695084,
    "removal": null,
    "res": 9.006684287271582e-14,
    "orth": 1.0880185641326534e-14
  },
  {
    "N": 8,
    "type": "randomEven",
    "U": 2,
    "stagger": true,
    "mean": 2.0000000000000155,
    "varE": 0.49982492586614796,
    "exact": 0.4998249258661516,
    "weight": 0,
    "minReturn": 0.04812257551957361,
    "removal": null,
    "res": 9.006684287271582e-14,
    "orth": 1.0880185641326534e-14
  },
  {
    "N": 8,
    "type": "randomEven",
    "U": 6,
    "stagger": false,
    "mean": 6.0000000000000195,
    "varE": 8.000000000000096,
    "exact": 7.999999999999998,
    "weight": 0,
    "minReturn": 0.017097497022740465,
    "removal": null,
    "res": 9.284240043427872e-14,
    "orth": 1.021405182655144e-14
  },
  {
    "N": 8,
    "type": "randomEven",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000022,
    "varE": 0.4998249258662186,
    "exact": 0.4998249258661516,
    "weight": 0,
    "minReturn": 0.9237915537651973,
    "removal": null,
    "res": 9.284240043427872e-14,
    "orth": 1.021405182655144e-14
  },
  {
    "N": 12,
    "type": "nearest",
    "U": 2,
    "stagger": false,
    "mean": 2.0000000000000107,
    "varE": 8.00000000000016,
    "exact": 8.000000000000002,
    "weight": 2.0432190780004185e-30,
    "minReturn": 0.002689024599039476,
    "removal": null,
    "res": 7.482903185973555e-14,
    "orth": 1.8207657603852567e-14
  },
  {
    "N": 12,
    "type": "nearest",
    "U": 2,
    "stagger": true,
    "mean": 2.000000000000021,
    "varE": 1.2810259185721738e-26,
    "exact": 0,
    "weight": 1.000000000000012,
    "minReturn": 1,
    "removal": {
      "mean": 2.0000000000000036,
      "sd": 1.4142135623730963,
      "min": 0,
      "max": 4,
      "maxFlat": 2.220446049250313e-16
    },
    "res": 7.482903185973555e-14,
    "orth": 1.8207657603852567e-14
  },
  {
    "N": 12,
    "type": "nearest",
    "U": 6,
    "stagger": false,
    "mean": 6.000000000000074,
    "varE": 8.000000000000092,
    "exact": 8.000000000000002,
    "weight": 6.879614354345645e-30,
    "minReturn": 0.47518871615153213,
    "removal": null,
    "res": 8.096631956978007e-14,
    "orth": 1.887379141862766e-14
  },
  {
    "N": 12,
    "type": "nearest",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000081,
    "varE": 2.496484709220609e-26,
    "exact": 0,
    "weight": 1.0000000000000138,
    "minReturn": 1,
    "removal": {
      "mean": 6.000000000000009,
      "sd": 1.4142135623730963,
      "min": 4,
      "max": 8,
      "maxFlat": 2.220446049250313e-16
    },
    "res": 8.096631956978007e-14,
    "orth": 1.887379141862766e-14
  },
  {
    "N": 12,
    "type": "randomOdd1",
    "U": 2,
    "stagger": false,
    "mean": 2.0000000000000275,
    "varE": 8.000000000000155,
    "exact": 8.000000000000004,
    "weight": 7.248429938695801e-30,
    "minReturn": 0.0005906156563169815,
    "removal": null,
    "res": 7.385758671318854e-14,
    "orth": 1.687538997430238e-14
  },
  {
    "N": 12,
    "type": "randomOdd1",
    "U": 2,
    "stagger": true,
    "mean": 2.0000000000000235,
    "varE": 2.0064379654623222e-26,
    "exact": 0,
    "weight": 1.0000000000000115,
    "minReturn": 1,
    "removal": {
      "mean": 2.0000000000000036,
      "sd": 1.4142135623730958,
      "min": -0.008819456123998926,
      "max": 4.008819456124,
      "maxFlat": 3.0531133177191805e-16
    },
    "res": 7.385758671318854e-14,
    "orth": 1.687538997430238e-14
  },
  {
    "N": 12,
    "type": "randomOdd1",
    "U": 6,
    "stagger": false,
    "mean": 6.000000000000102,
    "varE": 8.000000000000048,
    "exact": 8.000000000000004,
    "weight": 1.9721522630525295e-29,
    "minReturn": 0.04279646907633336,
    "removal": null,
    "res": 8.132383655379272e-14,
    "orth": 1.865174681370263e-14
  },
  {
    "N": 12,
    "type": "randomOdd1",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000079,
    "varE": 9.886824553385713e-27,
    "exact": 0,
    "weight": 1.0000000000000133,
    "minReturn": 1,
    "removal": {
      "mean": 6.000000000000011,
      "sd": 1.4142135623730958,
      "min": 3.991180543876001,
      "max": 8.008819456124,
      "maxFlat": 3.0531133177191805e-16
    },
    "res": 8.132383655379272e-14,
    "orth": 1.865174681370263e-14
  },
  {
    "N": 12,
    "type": "randomOdd2",
    "U": 2,
    "stagger": false,
    "mean": 2.0000000000000258,
    "varE": 8.00000000000009,
    "exact": 8.000000000000005,
    "weight": 1.1094916482925432e-28,
    "minReturn": 0.00018996918700087158,
    "removal": null,
    "res": 7.089988318664808e-14,
    "orth": 1.9317880628477724e-14
  },
  {
    "N": 12,
    "type": "randomOdd2",
    "U": 2,
    "stagger": true,
    "mean": 2.000000000000033,
    "varE": 9.62000673175044e-27,
    "exact": 0,
    "weight": 1.0000000000000173,
    "minReturn": 1,
    "removal": {
      "mean": 2.000000000000003,
      "sd": 1.4142135623730967,
      "min": -0.11468584348571964,
      "max": 4.11468584348572,
      "maxFlat": 2.3592239273284576e-16
    },
    "res": 7.089988318664808e-14,
    "orth": 1.9317880628477724e-14
  },
  {
    "N": 12,
    "type": "randomOdd2",
    "U": 6,
    "stagger": false,
    "mean": 6.000000000000071,
    "varE": 8.000000000000082,
    "exact": 8.000000000000005,
    "weight": 2.5545850634863176e-27,
    "minReturn": 0.0019282509780552256,
    "removal": null,
    "res": 8.627455696108937e-14,
    "orth": 2.19824158875781e-14
  },
  {
    "N": 12,
    "type": "randomOdd2",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000089,
    "varE": 4.3688199170703527e-26,
    "exact": 0,
    "weight": 1.0000000000000147,
    "minReturn": 1,
    "removal": {
      "mean": 6.000000000000009,
      "sd": 1.4142135623730967,
      "min": 3.8853141565142804,
      "max": 8.11468584348572,
      "maxFlat": 2.3592239273284576e-16
    },
    "res": 8.627455696108937e-14,
    "orth": 2.19824158875781e-14
  },
  {
    "N": 12,
    "type": "oddPower",
    "U": 2,
    "stagger": false,
    "mean": 2.0000000000000506,
    "varE": 8.000000000000105,
    "exact": 8.000000000000004,
    "weight": 2.0217642184199447e-29,
    "minReturn": 0.000008330574305862257,
    "removal": null,
    "res": 9.078848783872218e-14,
    "orth": 1.9539925233402755e-14
  },
  {
    "N": 12,
    "type": "oddPower",
    "U": 2,
    "stagger": true,
    "mean": 2.00000000000003,
    "varE": 4.2929820049644855e-26,
    "exact": 0,
    "weight": 1.0000000000000155,
    "minReturn": 1,
    "removal": {
      "mean": 2.000000000000004,
      "sd": 1.4142135623730967,
      "min": -0.2863351711707751,
      "max": 4.286335171170776,
      "maxFlat": 3.0531133177191805e-16
    },
    "res": 9.078848783872218e-14,
    "orth": 1.9539925233402755e-14
  },
  {
    "N": 12,
    "type": "oddPower",
    "U": 6,
    "stagger": false,
    "mean": 6.000000000000085,
    "varE": 8.000000000000158,
    "exact": 8.000000000000004,
    "weight": 5.4099372137837455e-31,
    "minReturn": 0.40461925265151427,
    "removal": null,
    "res": 8.165690346118026e-14,
    "orth": 1.9317880628477724e-14
  },
  {
    "N": 12,
    "type": "oddPower",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000071,
    "varE": 2.4554488727906876e-26,
    "exact": 0,
    "weight": 1.0000000000000129,
    "minReturn": 1,
    "removal": {
      "mean": 6.00000000000001,
      "sd": 1.414213562373097,
      "min": 3.713664828829225,
      "max": 8.286335171170776,
      "maxFlat": 3.0531133177191805e-16
    },
    "res": 8.165690346118026e-14,
    "orth": 1.9317880628477724e-14
  },
  {
    "N": 12,
    "type": "allPower",
    "U": 2,
    "stagger": false,
    "mean": 2.000000000000007,
    "varE": 8.000000000000053,
    "exact": 8,
    "weight": 0,
    "minReturn": 0.09551350714617544,
    "removal": null,
    "res": 8.537615059367454e-14,
    "orth": 1.8207657603852567e-14
  },
  {
    "N": 12,
    "type": "allPower",
    "U": 2,
    "stagger": true,
    "mean": 2.000000000000008,
    "varE": 0.4944182146954865,
    "exact": 0.49441821469545166,
    "weight": 0,
    "minReturn": 0.7246395549511966,
    "removal": null,
    "res": 8.537615059367454e-14,
    "orth": 1.8207657603852567e-14
  },
  {
    "N": 12,
    "type": "allPower",
    "U": 6,
    "stagger": false,
    "mean": 6.000000000000101,
    "varE": 8.000000000000059,
    "exact": 8,
    "weight": 0,
    "minReturn": 0.6193080515839043,
    "removal": null,
    "res": 8.47585890362268e-14,
    "orth": 1.9761969838327786e-14
  },
  {
    "N": 12,
    "type": "allPower",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000118,
    "varE": 0.4944182146954566,
    "exact": 0.49441821469545166,
    "weight": 0,
    "minReturn": 0.9539783888568742,
    "removal": null,
    "res": 8.47585890362268e-14,
    "orth": 1.9761969838327786e-14
  },
  {
    "N": 12,
    "type": "randomEven",
    "U": 2,
    "stagger": false,
    "mean": 2.0000000000000253,
    "varE": 7.999999999999988,
    "exact": 8.000000000000002,
    "weight": 0,
    "minReturn": 0.00020557653389713073,
    "removal": null,
    "res": 8.065770273901762e-14,
    "orth": 2.220446049250313e-14
  },
  {
    "N": 12,
    "type": "randomEven",
    "U": 2,
    "stagger": true,
    "mean": 1.9999999999999567,
    "varE": 0.3502967056487212,
    "exact": 0.35029670564872956,
    "weight": 0,
    "minReturn": 0.2528128311888667,
    "removal": null,
    "res": 8.065770273901762e-14,
    "orth": 2.220446049250313e-14
  },
  {
    "N": 12,
    "type": "randomEven",
    "U": 6,
    "stagger": false,
    "mean": 6.000000000000111,
    "varE": 8.000000000000197,
    "exact": 8.000000000000002,
    "weight": 0,
    "minReturn": 0.005771399474857233,
    "removal": null,
    "res": 7.695059867085519e-14,
    "orth": 2.0872192862952943e-14
  },
  {
    "N": 12,
    "type": "randomEven",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000072,
    "varE": 0.35029670564872684,
    "exact": 0.35029670564872956,
    "weight": 0,
    "minReturn": 0.7857441922660723,
    "removal": null,
    "res": 7.695059867085519e-14,
    "orth": 2.0872192862952943e-14
  },
  {
    "N": 16,
    "type": "nearest",
    "U": 2,
    "stagger": false,
    "mean": 2.000000000000088,
    "varE": 8.000000000000155,
    "exact": 8,
    "weight": 9.036944781551007e-31,
    "minReturn": 0.00403178746386031,
    "removal": null,
    "res": 8.358938541341843e-14,
    "orth": 3.530509218307998e-14
  },
  {
    "N": 16,
    "type": "nearest",
    "U": 2,
    "stagger": true,
    "mean": 2.000000000000046,
    "varE": 5.828499579964526e-26,
    "exact": 0,
    "weight": 1.000000000000023,
    "minReturn": 1,
    "removal": {
      "mean": 2.000000000000004,
      "sd": 1.4142135623730967,
      "min": -4.440892098500626e-16,
      "max": 4,
      "maxFlat": 2.3592239273284576e-16
    },
    "res": 8.358938541341843e-14,
    "orth": 3.530509218307998e-14
  },
  {
    "N": 16,
    "type": "nearest",
    "U": 6,
    "stagger": false,
    "mean": 6.0000000000001465,
    "varE": 8.000000000000309,
    "exact": 8,
    "weight": 6.240013019814644e-32,
    "minReturn": 0.498946685790585,
    "removal": null,
    "res": 8.798517470154366e-14,
    "orth": 3.597122599785507e-14
  },
  {
    "N": 16,
    "type": "nearest",
    "U": 6,
    "stagger": true,
    "mean": 6.00000000000018,
    "varE": 1.729760151262105e-26,
    "exact": 0,
    "weight": 1.0000000000000298,
    "minReturn": 1,
    "removal": {
      "mean": 6.0000000000000115,
      "sd": 1.4142135623730967,
      "min": 3.9999999999999996,
      "max": 8,
      "maxFlat": 2.3592239273284576e-16
    },
    "res": 8.798517470154366e-14,
    "orth": 3.597122599785507e-14
  },
  {
    "N": 16,
    "type": "randomOdd1",
    "U": 2,
    "stagger": false,
    "mean": 2.0000000000000546,
    "varE": 8.000000000000233,
    "exact": 8.000000000000002,
    "weight": 1.945237392079718e-28,
    "minReturn": 0.00045176298725223117,
    "removal": null,
    "res": 9.094114350460814e-14,
    "orth": 4.1300296516055823e-14
  },
  {
    "N": 16,
    "type": "randomOdd1",
    "U": 2,
    "stagger": true,
    "mean": 2.000000000000051,
    "varE": 2.143247003891575e-26,
    "exact": 0,
    "weight": 1.0000000000000253,
    "minReturn": 1,
    "removal": {
      "mean": 2.000000000000002,
      "sd": 1.4142135623730958,
      "min": -0.2658068135296725,
      "max": 4.265806813529673,
      "maxFlat": 1.942890293094024e-16
    },
    "res": 9.094114350460814e-14,
    "orth": 4.1300296516055823e-14
  },
  {
    "N": 16,
    "type": "randomOdd1",
    "U": 6,
    "stagger": false,
    "mean": 6.0000000000001315,
    "varE": 8.000000000000131,
    "exact": 8.000000000000002,
    "weight": 5.562061797859027e-27,
    "minReturn": 0.00389740211257164,
    "removal": null,
    "res": 9.04613840432833e-14,
    "orth": 3.574918139293004e-14
  },
  {
    "N": 16,
    "type": "randomOdd1",
    "U": 6,
    "stagger": true,
    "mean": 6.0000000000001315,
    "varE": 5.710359118402208e-26,
    "exact": 0,
    "weight": 1.000000000000023,
    "minReturn": 1,
    "removal": {
      "mean": 6.000000000000005,
      "sd": 1.4142135623730956,
      "min": 3.7341931864703275,
      "max": 8.265806813529673,
      "maxFlat": 1.942890293094024e-16
    },
    "res": 9.04613840432833e-14,
    "orth": 3.574918139293004e-14
  },
  {
    "N": 16,
    "type": "randomOdd2",
    "U": 2,
    "stagger": false,
    "mean": 2.000000000000061,
    "varE": 8.000000000000348,
    "exact": 7.999999999999999,
    "weight": 8.137054015036071e-31,
    "minReturn": 0.0017682827823714,
    "removal": null,
    "res": 9.067746553625966e-14,
    "orth": 3.708144902248023e-14
  },
  {
    "N": 16,
    "type": "randomOdd2",
    "U": 2,
    "stagger": true,
    "mean": 2.0000000000000377,
    "varE": 2.3498908533126076e-26,
    "exact": 0,
    "weight": 1.000000000000019,
    "minReturn": 1,
    "removal": {
      "mean": 2.0000000000000027,
      "sd": 1.4142135623730951,
      "min": -0.0473422697590844,
      "max": 4.047342269759084,
      "maxFlat": 1.8041124150158794e-16
    },
    "res": 9.067746553625966e-14,
    "orth": 3.708144902248023e-14
  },
  {
    "N": 16,
    "type": "randomOdd2",
    "U": 6,
    "stagger": false,
    "mean": 6.000000000000171,
    "varE": 8.000000000000057,
    "exact": 7.999999999999999,
    "weight": 4.236294764973608e-29,
    "minReturn": 0.03828412321449395,
    "removal": null,
    "res": 1.011829509067752e-13,
    "orth": 3.708144902248023e-14
  },
  {
    "N": 16,
    "type": "randomOdd2",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000157,
    "varE": 1.5257028508449923e-26,
    "exact": 0,
    "weight": 1.0000000000000258,
    "minReturn": 1,
    "removal": {
      "mean": 6.000000000000007,
      "sd": 1.4142135623730951,
      "min": 3.9526577302409156,
      "max": 8.047342269759085,
      "maxFlat": 1.8041124150158794e-16
    },
    "res": 1.011829509067752e-13,
    "orth": 3.708144902248023e-14
  },
  {
    "N": 16,
    "type": "oddPower",
    "U": 2,
    "stagger": false,
    "mean": 2.0000000000000626,
    "varE": 8.000000000000279,
    "exact": 7.999999999999995,
    "weight": 1.925929944387236e-34,
    "minReturn": 0.0009731416463873263,
    "removal": null,
    "res": 9.375833442959447e-14,
    "orth": 3.863576125695545e-14
  },
  {
    "N": 16,
    "type": "oddPower",
    "U": 2,
    "stagger": true,
    "mean": 2.0000000000000417,
    "varE": 4.999069164053649e-26,
    "exact": 0,
    "weight": 1.0000000000000218,
    "minReturn": 1,
    "removal": {
      "mean": 2.0000000000000027,
      "sd": 1.4142135623730967,
      "min": -0.3263920837369261,
      "max": 4.326392083736925,
      "maxFlat": 1.942890293094024e-16
    },
    "res": 9.375833442959447e-14,
    "orth": 3.863576125695545e-14
  },
  {
    "N": 16,
    "type": "oddPower",
    "U": 6,
    "stagger": false,
    "mean": 6.00000000000014,
    "varE": 8.000000000000227,
    "exact": 7.999999999999995,
    "weight": 7.403274706224535e-31,
    "minReturn": 0.41068752877969017,
    "removal": null,
    "res": 8.741618540142326e-14,
    "orth": 3.6415315207705135e-14
  },
  {
    "N": 16,
    "type": "oddPower",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000131,
    "varE": 4.3532974019691234e-26,
    "exact": 0,
    "weight": 1.0000000000000218,
    "minReturn": 1,
    "removal": {
      "mean": 6.000000000000009,
      "sd": 1.4142135623730963,
      "min": 3.673607916263074,
      "max": 8.326392083736925,
      "maxFlat": 1.942890293094024e-16
    },
    "res": 8.741618540142326e-14,
    "orth": 3.6415315207705135e-14
  },
  {
    "N": 16,
    "type": "allPower",
    "U": 2,
    "stagger": false,
    "mean": 2.000000000000073,
    "varE": 8.000000000000218,
    "exact": 8.000000000000004,
    "weight": 0,
    "minReturn": 0.10347779661331699,
    "removal": null,
    "res": 9.367678328048326e-14,
    "orth": 3.752553823233029e-14
  },
  {
    "N": 16,
    "type": "allPower",
    "U": 2,
    "stagger": true,
    "mean": 2.000000000000042,
    "varE": 0.4977519350126348,
    "exact": 0.4977519350126231,
    "weight": 0,
    "minReturn": 0.726046161980952,
    "removal": null,
    "res": 9.367678328048326e-14,
    "orth": 3.752553823233029e-14
  },
  {
    "N": 16,
    "type": "allPower",
    "U": 6,
    "stagger": false,
    "mean": 6.00000000000009,
    "varE": 8.000000000000544,
    "exact": 8.000000000000004,
    "weight": 0,
    "minReturn": 0.6508006154810979,
    "removal": null,
    "res": 8.093525849517391e-14,
    "orth": 3.552713678800501e-14
  },
  {
    "N": 16,
    "type": "allPower",
    "U": 6,
    "stagger": true,
    "mean": 6.000000000000138,
    "varE": 0.4977519350126353,
    "exact": 0.4977519350126231,
    "weight": 0,
    "minReturn": 0.9541367348640394,
    "removal": null,
    "res": 8.093525849517391e-14,
    "orth": 3.552713678800501e-14
  },
  {
    "N": 16,
    "type": "randomEven",
    "U": 2,
    "stagger": false,
    "mean": 2.0000000000000453,
    "varE": 8.000000000000272,
    "exact": 8,
    "weight": 0,
    "minReturn": 0.0004114438319828888,
    "removal": null,
    "res": 9.117012700343707e-14,
    "orth": 3.730349362740526e-14
  },
  {
    "N": 16,
    "type": "randomEven",
    "U": 2,
    "stagger": true,
    "mean": 2.0000000000000293,
    "varE": 0.5692012209918383,
    "exact": 0.5692012209918464,
    "weight": 0,
    "minReturn": 0.023530865918040232,
    "removal": null,
    "res": 9.117012700343707e-14,
    "orth": 3.730349362740526e-14
  },
  {
    "N": 16,
    "type": "randomEven",
    "U": 6,
    "stagger": false,
    "mean": 6.000000000000156,
    "varE": 8.000000000000284,
    "exact": 8,
    "weight": 0,
    "minReturn": 0.00021972123411954724,
    "removal": null,
    "res": 1.1142475830894227e-13,
    "orth": 4.39648317751562e-14
  },
  {
    "N": 16,
    "type": "randomEven",
    "U": 6,
    "stagger": true,
    "mean": 6.0000000000001545,
    "varE": 0.5692012209918391,
    "exact": 0.5692012209918464,
    "weight": 0,
    "minReturn": 0.474392674079682,
    "removal": null,
    "res": 1.1142475830894227e-13,
    "orth": 4.39648317751562e-14
  }
]
~~~
