# AS105 — can autonomous scattering or equilibrium select a protected pair? (2026-12-05)
 
Manager handoff, arithmetic spectrum. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped two-particle model; P1/G1 OPEN. AS104 (1ff66aa4053276d490c137f642c34a42501d2c8e) derived a protected staggered doublon and its broad one-particle removal spectrum. BOARD.md M101 (blob 07282d4107477a173224b7e65762002d57805e43) requests microscopic transition amplitudes at fixed species. Read root AGENTS, opening RESEARCH_STATE, research log and protocol, continuity and Cathedral CI summary a829672c (not a validation of this experiment); auxiliary history not exhaustive. No changes to other lanes or gates.

## Hypothesis, independent prediction and controls

Can collision-induced pair formation dynamically select the interference-protected state? Can ordinary thermal contact do so even if coherent collisions cannot? Consider the AS104 two-boson Hamiltonian, number conserved, real zero-diagonal hopping h on a connected bipartite graph, uniform on-site pair energy U. Units: energies J0, times hbar/J0, inverse temperature 1/J0. Pair subspace D has basis |ii>, complement S consists of |ij>, i<j. Protected P is the normalized alternating sign sum of |ii>. The block H-U I = [[0,B^T],[B,C]], with (Bx)_ij=sqrt(2)h_ij(x_i+x_j). The connected bipartite graph implies kernel B=span(P), rank r=N-1. Therefore (1) coherent collisions starting from any separated-particle state have exactly zero amplitude into P, even for arbitrary time-dependent bond strengths, arbitrary real odd-distance hopping and time-dependent uniform U, so long as the fixed bipartition is preserved. Indeed H(t)P=U(t)P and the exact Schrödinger equation gives d<P|psi>/dt=-iU(t)<P|psi>. Generic doublon occupation is not protected pair occupation.

(2) There are at least N-1 energies strictly below U and N-1 strictly above U, counting multiplicity. Proof: take x in (ker B)^perp, y= +/- epsilon Bx. On the two resulting r-dimensional subspaces the quadratic form is +/- 2 epsilon ||Bx||² + epsilon² <Bx,C Bx>. Choosing epsilon>0 with epsilon||C||<2 makes it strictly positive/negative respectively. The inertia characterization proves both counts. Thus at any real inverse temperature beta, canonical fixed-two-particle equilibrium has <P|rho_beta|P> <= 1/N, strictly <1/N for finite beta (at beta=0 exactly 2/[N(N+1)]); for beta positive compare the r lower eigenvalues and for negative compare the r upper eigenvalues. Even population inversion cannot select P as the unique extremal level. This is not a bound for arbitrary nonequilibrium reservoirs or measurements. Thermal contact must actually converge to the Gibbs state for the prediction to apply; no microscopic bath is simulated.

Discriminator: independently calibrate hopping and U in a resonator or cold-atom array, collide separated particles, measure total double occupancy and coherent staggered pair projection separately (interferometric pair tomography). Vary uniform U and bipartite bond disorder; the former occupation can increase, but the latter remains zero until a symmetry-breaking channel is applied. Compare equilibrium pair projection to 1/N after verified thermalization. Controls: two independently seeded disordered bipartite rings, odd-only inverse-square hopping, all-distance inverse-square and random even-hop symmetry breaking, with one-particle second moment fixed to 2. No arithmetic inputs or frequency target. These are physical model-specific selection constraints, not proof of RH or a claimed novel fundamental law.

## Executed local certificate

72 real symmetric Hamiltonians, 216 initially separated preparations, 121 time samples per preparation, 1080 Gibbs expectations at independently chosen inverse temperatures spanning negative and positive. Eigenpair/orthogonality, Hamiltonian symmetry, norm and energy expectation, inertia counts and thermal population bound checked; all programmed assertions passed in the local JS runtime. Numerical evolution uses exact spectral expansion, not independent ODE integration. Static Hamiltonians only; time-dependent selection rule is analytic.

~~~json
{
  "Hamiltonians": 72,
  "preparations": 216,
  "thermalReadouts": 1080,
  "maxResidual": 1.1958489753993717e-13,
  "maxNormError": 3.1530333899354446e-14,
  "maxEnergyError": 6.035796862313703e-14,
  "protectedMaxP": 1.1113141906881286e-26,
  "protectedMaxDouble": 0.6558229049913746,
  "brokenMaxP": 0.0747857472982905,
  "protectedThermalMax": 0.12353816129658673,
  "brokenThermalMax": 0.12908635345086647,
  "minLowerCountMargin": 0,
  "minUpperCountMargin": 0,
  "byN": [
    {
      "N": 6,
      "maxThermal": 0.12353816129658673,
      "bound": 0.16666666666666666,
      "uniform": 0.047619047619047616
    },
    {
      "N": 8,
      "maxThermal": 0.09068371288719936,
      "bound": 0.125,
      "uniform": 0.027777777777777776
    },
    {
      "N": 12,
      "maxThermal": 0.05798578552980564,
      "bound": 0.08333333333333333,
      "uniform": 0.01282051282051282
    }
  ]
}
~~~

Limitations: finite two-boson graphs, prescribed interactions, prepared localized collision states, fixed particle species and bipartition, two disorder seeds, no bath kinetics, detector backreaction, continuum or laboratory validation; independent CI not run. The Gibbs cap excludes equilibrium selection of this particular dark state, not all dissipative selection or arithmetic physics. The symmetry-breaking controls can populate P but it is then not an exact eigenstate. No prime/zeta/log spectrum emerged or was tested as an output in this step. Next: test independently motivated reciprocal environment coupling that breaks P conservation without prescribing its phase; distinguish thermal detailed balance from driven or conditional preparation. Manager should independently audit rank/inertia and selection proof. No schedule changes.

## Replay
Save as as105.js and run node as105.js.

~~~javascript

const sum=a=>a.reduce((s,x)=>s+x,0);
function run(){
let rows=[];
for(const N of [6,8,12])for(const type of ["nearest","randomOdd1","randomOdd2","oddPower","allPower","randomEven"]){
 let seed=1051205+N+(type==="randomOdd2"?97:0);
 const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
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
 let h2=sum(h.map(r=>sum(r.map(x=>x*x))))/N;h=h.map(r=>r.map(x=>x*Math.sqrt(2/h2)));
 let pairs=[],idx=new Map();
 for(let i=0;i<N;i++)for(let j=i;j<N;j++){idx.set(i*N+j,pairs.length);pairs.push([i,j]);}
 const M=pairs.length,ind=(i,j)=>idx.get(Math.min(i,j)*N+Math.max(i,j));
 const p=pairs.map(([i,j])=>i===j?(i%2?-1:1)/Math.sqrt(N):0);
 const protectedModel=!["allPower","randomEven"].includes(type);
 for(const U of [-8,-2,2,8]){
 let H=Array.from({length:M},()=>Array(M).fill(0));
 for(let k=0;k<M;k++){
  let [i,j]=pairs[k],occ=Array(N).fill(0);occ[i]++;occ[j]++;H[k][k]=i===j?U:0;
  for(let b=0;b<N;b++)if(occ[b])for(let a=0;a<N;a++)if(a!==b&&h[a][b]){
   let n=occ.slice(),v=h[a][b]*Math.sqrt(n[b]*(n[a]+1));n[b]--;n[a]++;
   let out=[];for(let z=0;z<N;z++)for(let l=0;l<n[z];l++)out.push(z);H[ind(...out)][k]+=v;
  }
 }
 let sym=Math.max(...H.map((r,i)=>Math.max(...r.map((v,j)=>Math.abs(v-H[j][i])))));if(sym>1e-12)throw Error("symmetry");
 const {E,V,res,orth}=diag(H);
 const proj=E.map((_,j)=>sum(p.map((v,i)=>v*V[i][j])));
 const varP=sum(proj.map((v,j)=>v*v*(E[j]-U)**2));
 const below=E.filter(e=>e<U-1e-9).length,above=E.filter(e=>e>U+1e-9).length;
 const betas=[-16,-8,-4,-2,-1,-.5,-.1,0,.1,.5,1,2,4,8,16];
 const thermal=betas.map(beta=>{let z=E.map(e=>-beta*e),m=Math.max(...z),w=z.map(x=>Math.exp(x-m));return sum(w.map((x,j)=>x*proj[j]**2))/sum(w)});
 if(protectedModel&&(below<N-1||above<N-1||varP>1e-15||Math.max(...thermal)>1/N+1e-10))throw Error("bound");
 if(Math.abs(thermal[7]-1/M)>1e-10)throw Error("infinite temperature");
 let preps=[];
 for(const d of [1,2,N/2]){
  const k=ind(0,d),coef=V[k],energy0=H[k][k];let maxP=0,maxDouble=0,maxNormErr=0,maxEnergyErr=0;
  for(let t=0;t<=30;t+=.25){
   let a=E.map((e,j)=>coef[j]*Math.cos(e*t)),b=E.map((e,j)=>-coef[j]*Math.sin(e*t));
   let re=sum(a.map((x,j)=>x*proj[j])),im=sum(b.map((x,j)=>x*proj[j]));maxP=Math.max(maxP,re*re+im*im);
   let norm=0,doublon=0;
   for(let i=0;i<M;i++){let r=sum(a.map((x,j)=>x*V[i][j])),s=sum(b.map((x,j)=>x*V[i][j])),q=r*r+s*s;norm+=q;if(pairs[i][0]===pairs[i][1])doublon+=q;}
   maxDouble=Math.max(maxDouble,doublon);maxNormErr=Math.max(maxNormErr,Math.abs(norm-1));
   // Energy is evaluated in the exact spectral representation; not independent time integration.
   maxEnergyErr=Math.max(maxEnergyErr,Math.abs(sum(E.map((e,j)=>e*(a[j]*a[j]+b[j]*b[j])))-energy0));
  }
  if(maxNormErr>1e-9||maxEnergyErr>1e-8||protectedModel&&maxP>1e-18)throw Error("dynamics");
  preps.push({d,maxP,maxDouble,maxNormErr,maxEnergyErr});
 }
 rows.push({N,type,U,below,above,varP,res,orth,thermal,preps});
 }
}
const prot=rows.filter(r=>!["allPower","randomEven"].includes(r.type)),ctrl=rows.filter(r=>["allPower","randomEven"].includes(r.type));
const allPreps=rows.flatMap(r=>r.preps),range=(a,f)=>[Math.min(...a.map(f)),Math.max(...a.map(f))];
const summary={Hamiltonians:rows.length,preparations:allPreps.length,thermalReadouts:rows.length*15,maxResidual:Math.max(...rows.map(r=>r.res)),maxNormError:Math.max(...allPreps.map(r=>r.maxNormErr)),maxEnergyError:Math.max(...allPreps.map(r=>r.maxEnergyErr)),protectedMaxP:Math.max(...prot.flatMap(r=>r.preps.map(p=>p.maxP))),protectedMaxDouble:Math.max(...prot.flatMap(r=>r.preps.map(p=>p.maxDouble))),brokenMaxP:Math.max(...ctrl.flatMap(r=>r.preps.map(p=>p.maxP))),protectedThermalMax:Math.max(...prot.flatMap(r=>r.thermal)),brokenThermalMax:Math.max(...ctrl.flatMap(r=>r.thermal)),minLowerCountMargin:Math.min(...prot.map(r=>r.below-r.N+1)),minUpperCountMargin:Math.min(...prot.map(r=>r.above-r.N+1)),byN:[6,8,12].map(N=>({N,maxThermal:Math.max(...prot.filter(r=>r.N===N).flatMap(r=>r.thermal)),bound:1/N,uniform:2/(N*(N+1))}))};
return {summary,rows};
}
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

console.log(JSON.stringify(run(),null,2));
~~~

Full measured rows:

~~~json
[
  {
    "N": 6,
    "type": "nearest",
    "U": -8,
    "below": 5,
    "above": 15,
    "varP": 8.928181299878714e-28,
    "res": 1.0258460747536446e-13,
    "orth": 5.551115123125783e-15,
    "thermal": [
      3.8138227722437865e-31,
      3.8138238607904066e-31,
      7.064943111344992e-21,
      7.333673087605108e-11,
      0.000004722854799796792,
      0.0007576579909090584,
      0.024818634310483274,
      0.04761904761904777,
      0.07683358596144481,
      0.12353816129658673,
      0.09758563791569042,
      0.05181275994367855,
      0.01167801354844914,
      0.00038759552074895304,
      2.511864356589899e-7
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.3658797154602519e-30,
        "maxDouble": 0.1455666354137067,
        "maxNormErr": 9.103828801926284e-15,
        "maxEnergyErr": 4.5059442288497564e-15
      },
      {
        "d": 2,
        "maxP": 1.5614775924269187e-31,
        "maxDouble": 0.04845649171680233,
        "maxNormErr": 8.43769498715119e-15,
        "maxEnergyErr": 5.926693597696486e-14
      },
      {
        "d": 3,
        "maxP": 7.05778149552335e-30,
        "maxDouble": 0.04425092695303566,
        "maxNormErr": 9.992007221626409e-15,
        "maxEnergyErr": 3.405018237853663e-15
      }
    ]
  },
  {
    "N": 6,
    "type": "nearest",
    "U": -2,
    "below": 6,
    "above": 14,
    "varP": 5.7959183514296376e-27,
    "res": 4.860001290296623e-14,
    "orth": 4.440892098500626e-15,
    "thermal": [
      1.7333370267948357e-33,
      8.1229028467418e-21,
      8.891330018431626e-11,
      0.000007820248576167684,
      0.0014600802169301905,
      0.012590488765283158,
      0.040185762743115715,
      0.04761904761904775,
      0.053480677371654343,
      0.05315020212522404,
      0.02764095063464877,
      0.0036541927090096094,
      0.000031375991564512956,
      1.2936086782651284e-9,
      1.7112646036812165e-18
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.389820009265782e-28,
        "maxDouble": 0.5087603127043373,
        "maxNormErr": 3.1086244689504383e-15,
        "maxEnergyErr": 2.2551405187698492e-14
      },
      {
        "d": 2,
        "maxP": 5.347472404558332e-29,
        "maxDouble": 0.3377281855246923,
        "maxNormErr": 3.774758283725532e-15,
        "maxEnergyErr": 2.5819624216438797e-14
      },
      {
        "d": 3,
        "maxP": 2.1874136411231005e-28,
        "maxDouble": 0.4080816058309882,
        "maxNormErr": 4.884981308350689e-15,
        "maxEnergyErr": 3.4323238695677105e-14
      }
    ]
  },
  {
    "N": 6,
    "type": "nearest",
    "U": 2,
    "below": 14,
    "above": 6,
    "varP": 5.7959183514296376e-27,
    "res": 4.860001290296623e-14,
    "orth": 4.440892098500626e-15,
    "thermal": [
      1.7112646036812165e-18,
      1.2936086782651284e-9,
      0.000031375991564512956,
      0.0036541927090096094,
      0.02764095063464877,
      0.05315020212522404,
      0.053480677371654343,
      0.04761904761904775,
      0.040185762743115715,
      0.012590488765283158,
      0.0014600802169301905,
      0.000007820248576167684,
      8.891330018431626e-11,
      8.1229028467418e-21,
      1.7333370267948357e-33
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.389820009265782e-28,
        "maxDouble": 0.5087603127043373,
        "maxNormErr": 3.1086244689504383e-15,
        "maxEnergyErr": 2.2551405187698492e-14
      },
      {
        "d": 2,
        "maxP": 5.347472404558332e-29,
        "maxDouble": 0.3377281855246923,
        "maxNormErr": 3.774758283725532e-15,
        "maxEnergyErr": 2.5819624216438797e-14
      },
      {
        "d": 3,
        "maxP": 2.1874136411231005e-28,
        "maxDouble": 0.4080816058309882,
        "maxNormErr": 4.884981308350689e-15,
        "maxEnergyErr": 3.4323238695677105e-14
      }
    ]
  },
  {
    "N": 6,
    "type": "nearest",
    "U": 8,
    "below": 15,
    "above": 5,
    "varP": 8.928181299878714e-28,
    "res": 1.0258460747536446e-13,
    "orth": 5.551115123125783e-15,
    "thermal": [
      2.511864356589899e-7,
      0.00038759552074895304,
      0.01167801354844914,
      0.05181275994367855,
      0.09758563791569042,
      0.12353816129658673,
      0.07683358596144481,
      0.04761904761904777,
      0.024818634310483274,
      0.0007576579909090584,
      0.000004722854799796792,
      7.333673087605108e-11,
      7.064943111344992e-21,
      3.8138238607904066e-31,
      3.8138227722437865e-31
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.3658797154602519e-30,
        "maxDouble": 0.1455666354137067,
        "maxNormErr": 9.103828801926284e-15,
        "maxEnergyErr": 4.5059442288497564e-15
      },
      {
        "d": 2,
        "maxP": 1.5614775924269187e-31,
        "maxDouble": 0.04845649171680233,
        "maxNormErr": 8.43769498715119e-15,
        "maxEnergyErr": 5.926693597696486e-14
      },
      {
        "d": 3,
        "maxP": 7.05778149552335e-30,
        "maxDouble": 0.04425092695303566,
        "maxNormErr": 9.992007221626409e-15,
        "maxEnergyErr": 3.405018237853663e-15
      }
    ]
  },
  {
    "N": 6,
    "type": "randomOdd1",
    "U": -8,
    "below": 5,
    "above": 15,
    "varP": 8.659599419927188e-30,
    "res": 5.6621374255882984e-14,
    "orth": 5.551115123125783e-15,
    "thermal": [
      1.9259295458729705e-34,
      1.9252054834981555e-34,
      9.576789307347194e-21,
      8.001781834624967e-11,
      0.000004764202362570814,
      0.0007577696380077815,
      0.024818545938766565,
      0.04761904761904773,
      0.07683307195096731,
      0.1231791108125787,
      0.09570060657061599,
      0.04679541033756213,
      0.00751540648119572,
      0.00009671307036014103,
      1.0158609201008655e-8
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.88745105269832e-31,
        "maxDouble": 0.1920664829460134,
        "maxNormErr": 4.884981308350689e-15,
        "maxEnergyErr": 1.1647741465633268e-14
      },
      {
        "d": 2,
        "maxP": 2.6446629483621055e-32,
        "maxDouble": 0.06844747254105023,
        "maxNormErr": 4.6629367034256575e-15,
        "maxEnergyErr": 5.503437332590733e-15
      },
      {
        "d": 3,
        "maxP": 1.724866633069976e-32,
        "maxDouble": 0.07426533737130522,
        "maxNormErr": 5.329070518200751e-15,
        "maxEnergyErr": 1.199958372683635e-14
      }
    ]
  },
  {
    "N": 6,
    "type": "randomOdd1",
    "U": -2,
    "below": 6,
    "above": 14,
    "varP": 9.474438662508498e-27,
    "res": 5.4567461660326444e-14,
    "orth": 4.218847493575595e-15,
    "thermal": [
      3.478710343813028e-33,
      9.808660040128479e-21,
      9.61732238225181e-11,
      0.000007836449795279355,
      0.0014491019681949727,
      0.012570953402926431,
      0.04018556828835195,
      0.04761904761904773,
      0.053480373987590674,
      0.05296957615060717,
      0.026647848513364016,
      0.002918952683871809,
      0.00001467849714521573,
      2.3306951802531793e-10,
      5.44109042236299e-20
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.299735984760772e-28,
        "maxDouble": 0.5276974403765747,
        "maxNormErr": 4.6629367034256575e-15,
        "maxEnergyErr": 3.058317488147111e-15
      },
      {
        "d": 2,
        "maxP": 3.8435849897668974e-27,
        "maxDouble": 0.38179126526404117,
        "maxNormErr": 3.552713678800501e-15,
        "maxEnergyErr": 1.6615181452905858e-14
      },
      {
        "d": 3,
        "maxP": 1.4687435203732751e-28,
        "maxDouble": 0.41026712369042223,
        "maxNormErr": 3.552713678800501e-15,
        "maxEnergyErr": 4.475586568020162e-16
      }
    ]
  },
  {
    "N": 6,
    "type": "randomOdd1",
    "U": 2,
    "below": 14,
    "above": 6,
    "varP": 9.474438662508498e-27,
    "res": 5.4567461660326444e-14,
    "orth": 4.218847493575595e-15,
    "thermal": [
      5.44109042236299e-20,
      2.3306951802531793e-10,
      0.00001467849714521573,
      0.002918952683871809,
      0.026647848513364016,
      0.05296957615060717,
      0.053480373987590674,
      0.04761904761904773,
      0.04018556828835195,
      0.012570953402926431,
      0.0014491019681949727,
      0.000007836449795279355,
      9.61732238225181e-11,
      9.808660040128479e-21,
      3.478710343813028e-33
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.299735984760772e-28,
        "maxDouble": 0.5276974403765747,
        "maxNormErr": 4.6629367034256575e-15,
        "maxEnergyErr": 3.058317488147111e-15
      },
      {
        "d": 2,
        "maxP": 3.8435849897668974e-27,
        "maxDouble": 0.38179126526404117,
        "maxNormErr": 3.552713678800501e-15,
        "maxEnergyErr": 1.6615181452905858e-14
      },
      {
        "d": 3,
        "maxP": 1.4687435203732751e-28,
        "maxDouble": 0.41026712369042223,
        "maxNormErr": 3.552713678800501e-15,
        "maxEnergyErr": 4.475586568020162e-16
      }
    ]
  },
  {
    "N": 6,
    "type": "randomOdd1",
    "U": 8,
    "below": 15,
    "above": 5,
    "varP": 8.659599419927188e-30,
    "res": 5.6621374255882984e-14,
    "orth": 5.551115123125783e-15,
    "thermal": [
      1.0158609201008655e-8,
      0.00009671307036014103,
      0.00751540648119572,
      0.04679541033756213,
      0.09570060657061599,
      0.1231791108125787,
      0.07683307195096731,
      0.04761904761904773,
      0.024818545938766565,
      0.0007577696380077815,
      0.000004764202362570814,
      8.001781834624967e-11,
      9.576789307347194e-21,
      1.9252054834981555e-34,
      1.9259295458729705e-34
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.88745105269832e-31,
        "maxDouble": 0.1920664829460134,
        "maxNormErr": 4.884981308350689e-15,
        "maxEnergyErr": 1.1647741465633268e-14
      },
      {
        "d": 2,
        "maxP": 2.6446629483621055e-32,
        "maxDouble": 0.06844747254105023,
        "maxNormErr": 4.6629367034256575e-15,
        "maxEnergyErr": 5.503437332590733e-15
      },
      {
        "d": 3,
        "maxP": 1.724866633069976e-32,
        "maxDouble": 0.07426533737130522,
        "maxNormErr": 5.329070518200751e-15,
        "maxEnergyErr": 1.199958372683635e-14
      }
    ]
  },
  {
    "N": 6,
    "type": "randomOdd2",
    "U": -8,
    "below": 5,
    "above": 15,
    "varP": 5.0340043652687216e-27,
    "res": 6.085409953726639e-14,
    "orth": 4.440892098500626e-15,
    "thermal": [
      2.708376868410959e-33,
      3.063347125733929e-33,
      9.458974779669377e-21,
      8.125232733037597e-11,
      0.000004801952592123444,
      0.0007585914608835715,
      0.024818594586140007,
      0.04761904761904777,
      0.07683312802857582,
      0.12312245587076005,
      0.09526047643873649,
      0.04560658612077041,
      0.006864349741425233,
      0.00007991006564671391,
      7.095219783920745e-9
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 2.211322983318968e-29,
        "maxDouble": 0.19291875471087858,
        "maxNormErr": 6.217248937900877e-15,
        "maxEnergyErr": 8.218686148309118e-15
      },
      {
        "d": 2,
        "maxP": 1.0479876760809845e-28,
        "maxDouble": 0.04160514453845306,
        "maxNormErr": 7.549516567451064e-15,
        "maxEnergyErr": 1.6040771141923038e-14
      },
      {
        "d": 3,
        "maxP": 7.348098652818473e-29,
        "maxDouble": 0.03887967958776613,
        "maxNormErr": 5.551115123125783e-15,
        "maxEnergyErr": 1.7956285330161803e-14
      }
    ]
  },
  {
    "N": 6,
    "type": "randomOdd2",
    "U": -2,
    "below": 6,
    "above": 14,
    "varP": 1.5806879766399346e-27,
    "res": 6.666889262874065e-14,
    "orth": 5.773159728050814e-15,
    "thermal": [
      1.5599996497748675e-32,
      1.6283766703807156e-20,
      1.2223814841754676e-10,
      0.000008511860835881751,
      0.0014692503632732549,
      0.012585407807620885,
      0.040185633512723605,
      0.047619047619047686,
      0.05348044383294794,
      0.05299540182918823,
      0.026783719469806924,
      0.003037604154420877,
      0.00001724704609231687,
      3.4277871935162525e-10,
      1.1857901848192783e-19
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.4970176834583717e-28,
        "maxDouble": 0.5172780014996641,
        "maxNormErr": 6.217248937900877e-15,
        "maxEnergyErr": 6.372506689000801e-15
      },
      {
        "d": 2,
        "maxP": 5.301571751613992e-29,
        "maxDouble": 0.2632498415801622,
        "maxNormErr": 7.105427357601002e-15,
        "maxEnergyErr": 1.1192869547871354e-14
      },
      {
        "d": 3,
        "maxP": 1.1616680848439896e-28,
        "maxDouble": 0.3941684245365445,
        "maxNormErr": 7.993605777301127e-15,
        "maxEnergyErr": 1.1102230246251565e-14
      }
    ]
  },
  {
    "N": 6,
    "type": "randomOdd2",
    "U": 2,
    "below": 14,
    "above": 6,
    "varP": 1.5806879766399346e-27,
    "res": 6.666889262874065e-14,
    "orth": 5.773159728050814e-15,
    "thermal": [
      1.1857901848192783e-19,
      3.4277871935162525e-10,
      0.00001724704609231687,
      0.003037604154420877,
      0.026783719469806924,
      0.05299540182918823,
      0.05348044383294794,
      0.047619047619047686,
      0.040185633512723605,
      0.012585407807620885,
      0.0014692503632732549,
      0.000008511860835881751,
      1.2223814841754676e-10,
      1.6283766703807156e-20,
      1.5599996497748675e-32
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.4970176834583717e-28,
        "maxDouble": 0.5172780014996641,
        "maxNormErr": 6.217248937900877e-15,
        "maxEnergyErr": 6.372506689000801e-15
      },
      {
        "d": 2,
        "maxP": 5.301571751613992e-29,
        "maxDouble": 0.2632498415801622,
        "maxNormErr": 7.105427357601002e-15,
        "maxEnergyErr": 1.1192869547871354e-14
      },
      {
        "d": 3,
        "maxP": 1.1616680848439896e-28,
        "maxDouble": 0.3941684245365445,
        "maxNormErr": 7.993605777301127e-15,
        "maxEnergyErr": 1.1102230246251565e-14
      }
    ]
  },
  {
    "N": 6,
    "type": "randomOdd2",
    "U": 8,
    "below": 15,
    "above": 5,
    "varP": 5.0340043652687216e-27,
    "res": 6.085409953726639e-14,
    "orth": 4.440892098500626e-15,
    "thermal": [
      7.095219783920745e-9,
      0.00007991006564671391,
      0.006864349741425233,
      0.04560658612077041,
      0.09526047643873649,
      0.12312245587076005,
      0.07683312802857582,
      0.04761904761904777,
      0.024818594586140007,
      0.0007585914608835715,
      0.000004801952592123444,
      8.125232733037597e-11,
      9.458974779669377e-21,
      3.063347125733929e-33,
      2.708376868410959e-33
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 2.211322983318968e-29,
        "maxDouble": 0.19291875471087858,
        "maxNormErr": 6.217248937900877e-15,
        "maxEnergyErr": 8.218686148309118e-15
      },
      {
        "d": 2,
        "maxP": 1.0479876760809845e-28,
        "maxDouble": 0.04160514453845306,
        "maxNormErr": 7.549516567451064e-15,
        "maxEnergyErr": 1.6040771141923038e-14
      },
      {
        "d": 3,
        "maxP": 7.348098652818473e-29,
        "maxDouble": 0.03887967958776613,
        "maxNormErr": 5.551115123125783e-15,
        "maxEnergyErr": 1.7956285330161803e-14
      }
    ]
  },
  {
    "N": 6,
    "type": "oddPower",
    "U": -8,
    "below": 5,
    "above": 15,
    "varP": 1.651615931380675e-27,
    "res": 6.340067360000035e-14,
    "orth": 5.329070518200751e-15,
    "thermal": [
      1.925929944544824e-34,
      1.926073463399744e-34,
      3.6671531624033485e-21,
      5.527783734067644e-11,
      0.000004423144728128913,
      0.0007518952584236184,
      0.024818218378689316,
      0.04761904761904777,
      0.07683257259459189,
      0.12334015635479367,
      0.09713609627992904,
      0.05113829551673231,
      0.011193388657186458,
      0.00033859802845856375,
      1.7680261324357793e-7
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 9.257990187604299e-30,
        "maxDouble": 0.14417205500948269,
        "maxNormErr": 4.6629367034256575e-15,
        "maxEnergyErr": 3.303680571296874e-14
      },
      {
        "d": 2,
        "maxP": 2.1881001169788944e-30,
        "maxDouble": 0.04957226904722447,
        "maxNormErr": 5.329070518200751e-15,
        "maxEnergyErr": 4.240227960417009e-14
      },
      {
        "d": 3,
        "maxP": 3.483878963772105e-29,
        "maxDouble": 0.05135674623605178,
        "maxNormErr": 6.217248937900877e-15,
        "maxEnergyErr": 4.227954791824473e-15
      }
    ]
  },
  {
    "N": 6,
    "type": "oddPower",
    "U": -2,
    "below": 6,
    "above": 14,
    "varP": 1.458943462887011e-27,
    "res": 5.523359547510154e-14,
    "orth": 5.329070518200751e-15,
    "thermal": [
      9.437056731200335e-33,
      1.663088736375964e-21,
      4.054707435546624e-11,
      0.000005640625733304163,
      0.0013566995425867345,
      0.012488135435197686,
      0.04018511703312762,
      0.04761904761904777,
      0.05347986560787604,
      0.0528174304211667,
      0.026326224062408664,
      0.0029369846529463304,
      0.000016600900318694485,
      3.1611878376020635e-10,
      1.0044162214550851e-19
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 6.097873872889284e-28,
        "maxDouble": 0.4761746682205432,
        "maxNormErr": 6.8833827526759706e-15,
        "maxEnergyErr": 9.457712391025552e-15
      },
      {
        "d": 2,
        "maxP": 6.69319890069912e-31,
        "maxDouble": 0.27873970120547525,
        "maxNormErr": 5.551115123125783e-15,
        "maxEnergyErr": 1.1265294252993385e-14
      },
      {
        "d": 3,
        "maxP": 1.9555918636743598e-31,
        "maxDouble": 0.31670871762258035,
        "maxNormErr": 8.215650382226158e-15,
        "maxEnergyErr": 2.8349214421547354e-15
      }
    ]
  },
  {
    "N": 6,
    "type": "oddPower",
    "U": 2,
    "below": 14,
    "above": 6,
    "varP": 1.458943462887011e-27,
    "res": 5.523359547510154e-14,
    "orth": 5.329070518200751e-15,
    "thermal": [
      1.0044162214550851e-19,
      3.1611878376020635e-10,
      0.000016600900318694485,
      0.0029369846529463304,
      0.026326224062408664,
      0.0528174304211667,
      0.05347986560787604,
      0.04761904761904777,
      0.04018511703312762,
      0.012488135435197686,
      0.0013566995425867345,
      0.000005640625733304163,
      4.054707435546624e-11,
      1.663088736375964e-21,
      9.437056731200335e-33
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 6.097873872889284e-28,
        "maxDouble": 0.4761746682205432,
        "maxNormErr": 6.8833827526759706e-15,
        "maxEnergyErr": 9.457712391025552e-15
      },
      {
        "d": 2,
        "maxP": 6.69319890069912e-31,
        "maxDouble": 0.27873970120547525,
        "maxNormErr": 5.551115123125783e-15,
        "maxEnergyErr": 1.1265294252993385e-14
      },
      {
        "d": 3,
        "maxP": 1.9555918636743598e-31,
        "maxDouble": 0.31670871762258035,
        "maxNormErr": 8.215650382226158e-15,
        "maxEnergyErr": 2.8349214421547354e-15
      }
    ]
  },
  {
    "N": 6,
    "type": "oddPower",
    "U": 8,
    "below": 15,
    "above": 5,
    "varP": 1.651615931380675e-27,
    "res": 6.340067360000035e-14,
    "orth": 5.329070518200751e-15,
    "thermal": [
      1.7680261324357793e-7,
      0.00033859802845856375,
      0.011193388657186458,
      0.05113829551673231,
      0.09713609627992904,
      0.12334015635479367,
      0.07683257259459189,
      0.04761904761904777,
      0.024818218378689316,
      0.0007518952584236184,
      0.000004423144728128913,
      5.527783734067644e-11,
      3.6671531624033485e-21,
      1.926073463399744e-34,
      1.925929944544824e-34
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 9.257990187604299e-30,
        "maxDouble": 0.14417205500948269,
        "maxNormErr": 4.6629367034256575e-15,
        "maxEnergyErr": 3.303680571296874e-14
      },
      {
        "d": 2,
        "maxP": 2.1881001169788944e-30,
        "maxDouble": 0.04957226904722447,
        "maxNormErr": 5.329070518200751e-15,
        "maxEnergyErr": 4.240227960417009e-14
      },
      {
        "d": 3,
        "maxP": 3.483878963772105e-29,
        "maxDouble": 0.05135674623605178,
        "maxNormErr": 6.217248937900877e-15,
        "maxEnergyErr": 4.227954791824473e-15
      }
    ]
  },
  {
    "N": 6,
    "type": "allPower",
    "U": -8,
    "below": 6,
    "above": 15,
    "varP": 0.46787003610108324,
    "res": 7.520026268359459e-14,
    "orth": 4.884981308350689e-15,
    "thermal": [
      8.575017674750224e-26,
      2.628116492434172e-14,
      1.3490371582131937e-8,
      0.00000677562337834608,
      0.00010626662382517633,
      0.001062780505512647,
      0.024913929583819123,
      0.04761904761904777,
      0.07691868579853663,
      0.12263183420304347,
      0.09522278076054977,
      0.047032880021658244,
      0.007895948512185405,
      0.00011400577220381474,
      1.4556788403865339e-8
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 6.771348326811387e-30,
        "maxDouble": 0.1522618676193422,
        "maxNormErr": 6.217248937900877e-15,
        "maxEnergyErr": 2.173261570703744e-14
      },
      {
        "d": 2,
        "maxP": 0.005343583462487594,
        "maxDouble": 0.07786666680001998,
        "maxNormErr": 6.217248937900877e-15,
        "maxEnergyErr": 1.0217521273503394e-15
      },
      {
        "d": 3,
        "maxP": 4.696444125084885e-30,
        "maxDouble": 0.07842480283009126,
        "maxNormErr": 7.549516567451064e-15,
        "maxEnergyErr": 4.447885202513158e-15
      }
    ]
  },
  {
    "N": 6,
    "type": "allPower",
    "U": -2,
    "below": 6,
    "above": 15,
    "varP": 0.4678700361010871,
    "res": 6.217248937900877e-14,
    "orth": 4.440892098500626e-15,
    "thermal": [
      1.0665660308164867e-23,
      1.1641674260965614e-12,
      3.363476729532147e-7,
      0.0001340220483447547,
      0.0029435797958124368,
      0.014543243042623995,
      0.040315809849134354,
      0.04761904761904777,
      0.053555863697729106,
      0.050919038350256546,
      0.020260717401903036,
      0.001175135093451771,
      0.000001942166162852357,
      4.374897327415214e-12,
      2.1968920157716802e-23
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 6.249684066952503e-27,
        "maxDouble": 0.4816511294425343,
        "maxNormErr": 3.9968028886505635e-15,
        "maxEnergyErr": 8.930356454328603e-15
      },
      {
        "d": 2,
        "maxP": 0.0747857472982905,
        "maxDouble": 0.38529663220187477,
        "maxNormErr": 5.551115123125783e-15,
        "maxEnergyErr": 4.5493123157491766e-15
      },
      {
        "d": 3,
        "maxP": 2.050940714938667e-29,
        "maxDouble": 0.3740052492204681,
        "maxNormErr": 3.774758283725532e-15,
        "maxEnergyErr": 5.412337245047638e-15
      }
    ]
  },
  {
    "N": 6,
    "type": "allPower",
    "U": 2,
    "below": 14,
    "above": 7,
    "varP": 0.4678700361010648,
    "res": 5.573319583618286e-14,
    "orth": 8.215650382226158e-15,
    "thermal": [
      1.2564193870854176e-12,
      8.755419305925859e-7,
      0.0005719293281274721,
      0.011609678971065955,
      0.040576856833341265,
      0.058752838673719526,
      0.05363606516789509,
      0.047619047619047776,
      0.04025393798286488,
      0.012390676751538302,
      0.001354460402336444,
      0.000016056729143932034,
      3.981518860052649e-9,
      2.556097227312781e-16,
      1.0639442640429998e-30
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.126272996255812e-27,
        "maxDouble": 0.4396289592804781,
        "maxNormErr": 6.217248937900877e-15,
        "maxEnergyErr": 2.4841240175987878e-14
      },
      {
        "d": 2,
        "maxP": 0.03879228924658251,
        "maxDouble": 0.3022919009077316,
        "maxNormErr": 7.549516567451064e-15,
        "maxEnergyErr": 6.050715484207103e-15
      },
      {
        "d": 3,
        "maxP": 2.133203369877544e-29,
        "maxDouble": 0.26525917637200697,
        "maxNormErr": 8.881784197001252e-15,
        "maxEnergyErr": 1.3057588864329173e-14
      }
    ]
  },
  {
    "N": 6,
    "type": "allPower",
    "U": 8,
    "below": 15,
    "above": 6,
    "varP": 0.46787003610108485,
    "res": 5.6343818499726694e-14,
    "orth": 5.773159728050814e-15,
    "thermal": [
      0.000005301068864038203,
      0.0015901499825964412,
      0.02157622598133451,
      0.06673745849673186,
      0.10844430435801213,
      0.12908635345086647,
      0.07702386126524466,
      0.04761904761904783,
      0.024875857636095646,
      0.000979909562585233,
      0.00009343301189436758,
      0.000002288030999465723,
      8.565025198307896e-10,
      1.150804534162818e-16,
      1.5021183432806425e-29
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.099058705082377e-29,
        "maxDouble": 0.15018706468787493,
        "maxNormErr": 8.43769498715119e-15,
        "maxEnergyErr": 3.941291737419306e-15
      },
      {
        "d": 2,
        "maxP": 0.004223398566252015,
        "maxDouble": 0.03471428530586495,
        "maxNormErr": 7.549516567451064e-15,
        "maxEnergyErr": 2.0357955772543068e-14
      },
      {
        "d": 3,
        "maxP": 2.2302987695405723e-29,
        "maxDouble": 0.03147676317360034,
        "maxNormErr": 5.995204332975845e-15,
        "maxEnergyErr": 2.762986237372922e-14
      }
    ]
  },
  {
    "N": 6,
    "type": "randomEven",
    "U": -8,
    "below": 6,
    "above": 15,
    "varP": 0.34137788262615887,
    "res": 9.524239036329263e-14,
    "orth": 5.995204332975845e-15,
    "thermal": [
      0.0000022524765749949228,
      0.000005002328812162588,
      0.000012737204498359825,
      0.000029368811556913974,
      0.00010221356603970085,
      0.0009893278916901904,
      0.024886687127752567,
      0.04761904761904791,
      0.07690205623829204,
      0.12320176161517987,
      0.09567103688661585,
      0.04637729097927787,
      0.0073316107634318044,
      0.0002872003213890361,
      0.00020219998804967126
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 0.0014001489757255693,
        "maxDouble": 0.19087852377345804,
        "maxNormErr": 3.3306690738754696e-15,
        "maxEnergyErr": 5.772835483838605e-14
      },
      {
        "d": 2,
        "maxP": 0.0030465574220550976,
        "maxDouble": 0.05324893127254247,
        "maxNormErr": 4.884981308350689e-15,
        "maxEnergyErr": 1.0682427165065178e-14
      },
      {
        "d": 3,
        "maxP": 0.0011371934635626127,
        "maxDouble": 0.04435191188369343,
        "maxNormErr": 5.329070518200751e-15,
        "maxEnergyErr": 2.485202121134053e-14
      }
    ]
  },
  {
    "N": 6,
    "type": "randomEven",
    "U": -2,
    "below": 7,
    "above": 14,
    "varP": 0.34137788262618274,
    "res": 6.95971058561895e-14,
    "orth": 5.329070518200751e-15,
    "thermal": [
      0.00007790661950143868,
      0.00007705232843078945,
      0.00008971207124692474,
      0.0002098379276707305,
      0.0025947204782904936,
      0.013996128868511063,
      0.040278114745280695,
      0.04761904761904783,
      0.053540480902888016,
      0.052184541122028784,
      0.02355003824870232,
      0.0020362816475227702,
      0.00013897471521045408,
      0.00012950204873731676,
      0.00012947695949923997
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 0.011413792171538765,
        "maxDouble": 0.5204197942142178,
        "maxNormErr": 5.995204332975845e-15,
        "maxEnergyErr": 3.116430724592334e-15
      },
      {
        "d": 2,
        "maxP": 0.038861472380861475,
        "maxDouble": 0.38931712774252025,
        "maxNormErr": 5.10702591327572e-15,
        "maxEnergyErr": 2.527492104498208e-14
      },
      {
        "d": 3,
        "maxP": 0.038888554312280776,
        "maxDouble": 0.3535162455771602,
        "maxNormErr": 5.995204332975845e-15,
        "maxEnergyErr": 3.70536934468646e-15
      }
    ]
  },
  {
    "N": 6,
    "type": "randomEven",
    "U": 2,
    "below": 14,
    "above": 7,
    "varP": 0.34137788262616403,
    "res": 7.127631818093505e-14,
    "orth": 3.9968028886505635e-15,
    "thermal": [
      0.00011861833790630382,
      0.00011935184656706977,
      0.00033183048492467325,
      0.008249750446805901,
      0.0363375235774319,
      0.05703695812150387,
      0.05359067136783234,
      0.04761904761904771,
      0.040239349244742435,
      0.012668662146288453,
      0.0015998602559300671,
      0.00007054572646780347,
      0.00003242100031284508,
      0.00003191121074906159,
      0.000031910335769744966
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 0.013401266472419156,
        "maxDouble": 0.5088712016717808,
        "maxNormErr": 5.10702591327572e-15,
        "maxEnergyErr": 2.423061751244404e-14
      },
      {
        "d": 2,
        "maxP": 0.026880505656772156,
        "maxDouble": 0.3175041827907359,
        "maxNormErr": 5.329070518200751e-15,
        "maxEnergyErr": 1.5654144647214707e-14
      },
      {
        "d": 3,
        "maxP": 0.03155063177525007,
        "maxDouble": 0.36094966131878103,
        "maxNormErr": 5.10702591327572e-15,
        "maxEnergyErr": 2.2370993946196904e-14
      }
    ]
  },
  {
    "N": 6,
    "type": "randomEven",
    "U": 8,
    "below": 15,
    "above": 6,
    "varP": 0.34137788262617574,
    "res": 7.836786775072824e-14,
    "orth": 5.10702591327572e-15,
    "thermal": [
      0.0000010977189669687805,
      0.0004832025162239147,
      0.014202182386557124,
      0.058572312957990647,
      0.10401574363852208,
      0.12722952720250122,
      0.07696780819715059,
      0.04761904761904764,
      0.024862764474747973,
      0.0009387363845632589,
      0.00009774410821200621,
      0.000013585366457148782,
      0.000007186909014357534,
      0.00000710967696837429,
      0.000007109605413831843
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 0.0015122332724333385,
        "maxDouble": 0.16299172674064474,
        "maxNormErr": 8.43769498715119e-15,
        "maxEnergyErr": 5.218048215738236e-15
      },
      {
        "d": 2,
        "maxP": 0.003118630975761002,
        "maxDouble": 0.03818650468472917,
        "maxNormErr": 5.551115123125783e-15,
        "maxEnergyErr": 9.537299606749566e-15
      },
      {
        "d": 3,
        "maxP": 0.0013729301924572993,
        "maxDouble": 0.03808080274456183,
        "maxNormErr": 5.329070518200751e-15,
        "maxEnergyErr": 1.0263925126485773e-14
      }
    ]
  },
  {
    "N": 8,
    "type": "nearest",
    "U": -8,
    "below": 7,
    "above": 28,
    "varP": 1.9212498256210015e-26,
    "res": 6.98885394001536e-14,
    "orth": 8.659739592076221e-15,
    "thermal": [
      4.814945231236162e-35,
      5.097906223487077e-35,
      3.527138473958261e-21,
      3.9204413597670355e-11,
      0.000002481388538554496,
      0.00040663123657442435,
      0.013910882196694183,
      0.02777777777777795,
      0.04757241020892071,
      0.09068371288719936,
      0.07312736731682051,
      0.03888669090705475,
      0.008791501952088318,
      0.0002991579387026211,
      2.204115817177256e-7
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 6.7888430146896225e-28,
        "maxDouble": 0.14555993229076908,
        "maxNormErr": 1.0658141036401503e-14,
        "maxEnergyErr": 9.072603779358701e-16
      },
      {
        "d": 2,
        "maxP": 1.4544411106391692e-28,
        "maxDouble": 0.039392557970915086,
        "maxNormErr": 1.1546319456101628e-14,
        "maxEnergyErr": 1.1384610702075415e-14
      },
      {
        "d": 4,
        "maxP": 8.578919214989233e-31,
        "maxDouble": 0.03328631216926921,
        "maxNormErr": 1.0658141036401503e-14,
        "maxEnergyErr": 6.994826663736333e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "nearest",
    "U": -2,
    "below": 10,
    "above": 25,
    "varP": 2.3990353588037953e-27,
    "res": 8.694434061595757e-14,
    "orth": 1.021405182655144e-14,
    "thermal": [
      1.417021658175639e-29,
      4.529228329645854e-21,
      6.058851717905871e-11,
      0.0000047689132202237856,
      0.0008260336181426114,
      0.0071064020104063515,
      0.02317638726703851,
      0.027777777777777804,
      0.031632605122257296,
      0.033559769856386895,
      0.018650327844581354,
      0.0027178452761240477,
      0.00002837827106328668,
      1.7244168026596116e-9,
      3.792166228563579e-18
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 8.71336244831981e-28,
        "maxDouble": 0.4758133865829078,
        "maxNormErr": 1.2878587085651816e-14,
        "maxEnergyErr": 5.4817261840867104e-15
      },
      {
        "d": 2,
        "maxP": 2.0446258685861852e-29,
        "maxDouble": 0.2999897613678443,
        "maxNormErr": 1.2434497875801753e-14,
        "maxEnergyErr": 4.064603979726713e-14
      },
      {
        "d": 4,
        "maxP": 5.150730037455495e-30,
        "maxDouble": 0.3392738884984574,
        "maxNormErr": 1.021405182655144e-14,
        "maxEnergyErr": 2.589881502964682e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "nearest",
    "U": 2,
    "below": 25,
    "above": 10,
    "varP": 2.3990353588037953e-27,
    "res": 8.694434061595757e-14,
    "orth": 1.021405182655144e-14,
    "thermal": [
      3.792166228563579e-18,
      1.7244168026596116e-9,
      0.00002837827106328668,
      0.0027178452761240477,
      0.018650327844581354,
      0.033559769856386895,
      0.031632605122257296,
      0.027777777777777804,
      0.02317638726703851,
      0.0071064020104063515,
      0.0008260336181426114,
      0.0000047689132202237856,
      6.058851717905871e-11,
      4.529228329645854e-21,
      1.417021658175639e-29
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 8.71336244831981e-28,
        "maxDouble": 0.4758133865829078,
        "maxNormErr": 1.2878587085651816e-14,
        "maxEnergyErr": 5.4817261840867104e-15
      },
      {
        "d": 2,
        "maxP": 2.0446258685861852e-29,
        "maxDouble": 0.2999897613678443,
        "maxNormErr": 1.2434497875801753e-14,
        "maxEnergyErr": 4.064603979726713e-14
      },
      {
        "d": 4,
        "maxP": 5.150730037455495e-30,
        "maxDouble": 0.3392738884984574,
        "maxNormErr": 1.021405182655144e-14,
        "maxEnergyErr": 2.589881502964682e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "nearest",
    "U": 8,
    "below": 28,
    "above": 7,
    "varP": 1.9212498256210015e-26,
    "res": 6.98885394001536e-14,
    "orth": 8.659739592076221e-15,
    "thermal": [
      2.204115817177256e-7,
      0.0002991579387026211,
      0.008791501952088318,
      0.03888669090705475,
      0.07312736731682051,
      0.09068371288719936,
      0.04757241020892071,
      0.02777777777777795,
      0.013910882196694183,
      0.00040663123657442435,
      0.000002481388538554496,
      3.9204413597670355e-11,
      3.527138473958261e-21,
      5.097906223487077e-35,
      4.814945231236162e-35
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 6.7888430146896225e-28,
        "maxDouble": 0.14555993229076908,
        "maxNormErr": 1.0658141036401503e-14,
        "maxEnergyErr": 9.072603779358701e-16
      },
      {
        "d": 2,
        "maxP": 1.4544411106391692e-28,
        "maxDouble": 0.039392557970915086,
        "maxNormErr": 1.1546319456101628e-14,
        "maxEnergyErr": 1.1384610702075415e-14
      },
      {
        "d": 4,
        "maxP": 8.578919214989233e-31,
        "maxDouble": 0.03328631216926921,
        "maxNormErr": 1.0658141036401503e-14,
        "maxEnergyErr": 6.994826663736333e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "randomOdd1",
    "U": -8,
    "below": 7,
    "above": 28,
    "varP": 4.677567501283042e-27,
    "res": 9.153788838034416e-14,
    "orth": 9.547918011776346e-15,
    "thermal": [
      3.899996880336919e-33,
      3.9059782924326614e-33,
      3.765279109366904e-21,
      3.9824614176254655e-11,
      0.000002494753828606752,
      0.0004069187371445708,
      0.013910874146960843,
      0.02777777777777795,
      0.04757222531557736,
      0.0904212071746892,
      0.07158909959082188,
      0.03485978279368416,
      0.0057077681222301785,
      0.00008636884953284054,
      1.212829858470543e-8
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 8.27582618113233e-29,
        "maxDouble": 0.23894520537523645,
        "maxNormErr": 8.659739592076221e-15,
        "maxEnergyErr": 1.740274591099933e-14
      },
      {
        "d": 2,
        "maxP": 5.589453846705197e-29,
        "maxDouble": 0.03742863805280925,
        "maxNormErr": 1.1102230246251565e-14,
        "maxEnergyErr": 1.472953703451907e-14
      },
      {
        "d": 4,
        "maxP": 3.540602335532444e-30,
        "maxDouble": 0.03395132046827672,
        "maxNormErr": 1.0880185641326534e-14,
        "maxEnergyErr": 2.015551088797768e-14
      }
    ]
  },
  {
    "N": 8,
    "type": "randomOdd1",
    "U": -2,
    "below": 10,
    "above": 25,
    "varP": 2.568013027631213e-27,
    "res": 8.54316617449058e-14,
    "orth": 8.43769498715119e-15,
    "thermal": [
      2.225581647168575e-32,
      5.8118778362151196e-21,
      6.600864594881229e-11,
      0.0000048295258456295925,
      0.0008267902751420282,
      0.007104944450327567,
      0.023176348290250517,
      0.027777777777777887,
      0.03163252471597102,
      0.033491294670608754,
      0.018191588847449137,
      0.0023296483293777977,
      0.00001711408274400173,
      5.413979835945738e-10,
      3.76201859016726e-19
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 2.2842393372637776e-28,
        "maxDouble": 0.6558229049913746,
        "maxNormErr": 1.3766765505351941e-14,
        "maxEnergyErr": 4.930084118726086e-15
      },
      {
        "d": 2,
        "maxP": 5.002777936497887e-28,
        "maxDouble": 0.2549298498054051,
        "maxNormErr": 1.2434497875801753e-14,
        "maxEnergyErr": 2.3977347884951428e-14
      },
      {
        "d": 4,
        "maxP": 6.6571656420759135e-28,
        "maxDouble": 0.2750672002100454,
        "maxNormErr": 1.2878587085651816e-14,
        "maxEnergyErr": 2.373101715136272e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "randomOdd1",
    "U": 2,
    "below": 25,
    "above": 10,
    "varP": 2.568013027631213e-27,
    "res": 8.54316617449058e-14,
    "orth": 8.43769498715119e-15,
    "thermal": [
      3.76201859016726e-19,
      5.413979835945738e-10,
      0.00001711408274400173,
      0.0023296483293777977,
      0.018191588847449137,
      0.033491294670608754,
      0.03163252471597102,
      0.027777777777777887,
      0.023176348290250517,
      0.007104944450327567,
      0.0008267902751420282,
      0.0000048295258456295925,
      6.600864594881229e-11,
      5.8118778362151196e-21,
      2.225581647168575e-32
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 2.2842393372637776e-28,
        "maxDouble": 0.6558229049913746,
        "maxNormErr": 1.3766765505351941e-14,
        "maxEnergyErr": 4.930084118726086e-15
      },
      {
        "d": 2,
        "maxP": 5.002777936497887e-28,
        "maxDouble": 0.2549298498054051,
        "maxNormErr": 1.2434497875801753e-14,
        "maxEnergyErr": 2.3977347884951428e-14
      },
      {
        "d": 4,
        "maxP": 6.6571656420759135e-28,
        "maxDouble": 0.2750672002100454,
        "maxNormErr": 1.2878587085651816e-14,
        "maxEnergyErr": 2.373101715136272e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "randomOdd1",
    "U": 8,
    "below": 28,
    "above": 7,
    "varP": 4.677567501283042e-27,
    "res": 9.153788838034416e-14,
    "orth": 9.547918011776346e-15,
    "thermal": [
      1.212829858470543e-8,
      0.00008636884953284054,
      0.0057077681222301785,
      0.03485978279368416,
      0.07158909959082188,
      0.0904212071746892,
      0.04757222531557736,
      0.02777777777777795,
      0.013910874146960843,
      0.0004069187371445708,
      0.000002494753828606752,
      3.9824614176254655e-11,
      3.765279109366904e-21,
      3.9059782924326614e-33,
      3.899996880336919e-33
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 8.27582618113233e-29,
        "maxDouble": 0.23894520537523645,
        "maxNormErr": 8.659739592076221e-15,
        "maxEnergyErr": 1.740274591099933e-14
      },
      {
        "d": 2,
        "maxP": 5.589453846705197e-29,
        "maxDouble": 0.03742863805280925,
        "maxNormErr": 1.1102230246251565e-14,
        "maxEnergyErr": 1.472953703451907e-14
      },
      {
        "d": 4,
        "maxP": 3.540602335532444e-30,
        "maxDouble": 0.03395132046827672,
        "maxNormErr": 1.0880185641326534e-14,
        "maxEnergyErr": 2.015551088797768e-14
      }
    ]
  },
  {
    "N": 8,
    "type": "randomOdd2",
    "U": -8,
    "below": 7,
    "above": 28,
    "varP": 6.675413873146289e-27,
    "res": 6.698244389702346e-14,
    "orth": 1.199040866595169e-14,
    "thermal": [
      9.750022921385973e-32,
      9.750186749247262e-32,
      3.0599381769794714e-21,
      3.749040918924649e-11,
      0.0000024648311450528132,
      0.00040622362464060654,
      0.013910800214945,
      0.0277777777777779,
      0.04757196246222277,
      0.09031816080281235,
      0.0712183434386935,
      0.033854156982695296,
      0.004827988103344179,
      0.000046398796668249957,
      2.589300920358107e-9
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 5.413021914271585e-29,
        "maxDouble": 0.21353297678144362,
        "maxNormErr": 1.5765166949677223e-14,
        "maxEnergyErr": 2.7608991481908873e-14
      },
      {
        "d": 2,
        "maxP": 1.8909250224703887e-29,
        "maxDouble": 0.07290964974306685,
        "maxNormErr": 2.042810365310288e-14,
        "maxEnergyErr": 5.7578724774187684e-15
      },
      {
        "d": 4,
        "maxP": 1.2095164446577792e-29,
        "maxDouble": 0.029314446617192208,
        "maxNormErr": 1.2212453270876722e-14,
        "maxEnergyErr": 4.9698235164794685e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "randomOdd2",
    "U": -2,
    "below": 10,
    "above": 25,
    "varP": 4.548176290004426e-27,
    "res": 7.463474283042615e-14,
    "orth": 7.993605777301127e-15,
    "thermal": [
      9.887219474744595e-34,
      4.110170628553326e-21,
      5.432756953075477e-11,
      0.0000044294177459844045,
      0.0008098504251279442,
      0.007086955560666827,
      0.02317621849320048,
      0.0277777777777779,
      0.031632345222273955,
      0.033400382606894284,
      0.017751302795623893,
      0.0020363462601026786,
      0.000010486946635714685,
      1.4848853500485357e-10,
      2.3022641801131315e-20
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.770699412416041e-28,
        "maxDouble": 0.6002321732235156,
        "maxNormErr": 1.1324274851176597e-14,
        "maxEnergyErr": 9.570903097833039e-15
      },
      {
        "d": 2,
        "maxP": 1.464928226458495e-28,
        "maxDouble": 0.3461340819280915,
        "maxNormErr": 7.993605777301127e-15,
        "maxEnergyErr": 2.3349377986647823e-14
      },
      {
        "d": 4,
        "maxP": 1.9562520477216554e-28,
        "maxDouble": 0.24422141279630596,
        "maxNormErr": 8.43769498715119e-15,
        "maxEnergyErr": 1.5362711103250604e-14
      }
    ]
  },
  {
    "N": 8,
    "type": "randomOdd2",
    "U": 2,
    "below": 25,
    "above": 10,
    "varP": 4.548176290004426e-27,
    "res": 7.463474283042615e-14,
    "orth": 7.993605777301127e-15,
    "thermal": [
      2.3022641801131315e-20,
      1.4848853500485357e-10,
      0.000010486946635714685,
      0.0020363462601026786,
      0.017751302795623893,
      0.033400382606894284,
      0.031632345222273955,
      0.0277777777777779,
      0.02317621849320048,
      0.007086955560666827,
      0.0008098504251279442,
      0.0000044294177459844045,
      5.432756953075477e-11,
      4.110170628553326e-21,
      9.887219474744595e-34
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.770699412416041e-28,
        "maxDouble": 0.6002321732235156,
        "maxNormErr": 1.1324274851176597e-14,
        "maxEnergyErr": 9.570903097833039e-15
      },
      {
        "d": 2,
        "maxP": 1.464928226458495e-28,
        "maxDouble": 0.3461340819280915,
        "maxNormErr": 7.993605777301127e-15,
        "maxEnergyErr": 2.3349377986647823e-14
      },
      {
        "d": 4,
        "maxP": 1.9562520477216554e-28,
        "maxDouble": 0.24422141279630596,
        "maxNormErr": 8.43769498715119e-15,
        "maxEnergyErr": 1.5362711103250604e-14
      }
    ]
  },
  {
    "N": 8,
    "type": "randomOdd2",
    "U": 8,
    "below": 28,
    "above": 7,
    "varP": 6.675413873146289e-27,
    "res": 6.698244389702346e-14,
    "orth": 1.199040866595169e-14,
    "thermal": [
      2.589300920358107e-9,
      0.000046398796668249957,
      0.004827988103344179,
      0.033854156982695296,
      0.0712183434386935,
      0.09031816080281235,
      0.04757196246222277,
      0.0277777777777779,
      0.013910800214945,
      0.00040622362464060654,
      0.0000024648311450528132,
      3.749040918924649e-11,
      3.0599381769794714e-21,
      9.750186749247262e-32,
      9.750022921385973e-32
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 5.413021914271585e-29,
        "maxDouble": 0.21353297678144362,
        "maxNormErr": 1.5765166949677223e-14,
        "maxEnergyErr": 2.7608991481908873e-14
      },
      {
        "d": 2,
        "maxP": 1.8909250224703887e-29,
        "maxDouble": 0.07290964974306685,
        "maxNormErr": 2.042810365310288e-14,
        "maxEnergyErr": 5.7578724774187684e-15
      },
      {
        "d": 4,
        "maxP": 1.2095164446577792e-29,
        "maxDouble": 0.029314446617192208,
        "maxNormErr": 1.2212453270876722e-14,
        "maxEnergyErr": 4.9698235164794685e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "oddPower",
    "U": -8,
    "below": 7,
    "above": 28,
    "varP": 5.298221137343148e-27,
    "res": 6.689093723366568e-14,
    "orth": 8.881784197001252e-15,
    "thermal": [
      1.2037062191723228e-33,
      1.2038223467892328e-33,
      9.40270855300056e-22,
      2.4794050701775897e-11,
      0.00000228616599936587,
      0.0004032098168312136,
      0.013910634145926165,
      0.02777777777777795,
      0.04757169371570153,
      0.0904979677102812,
      0.07271927647670733,
      0.03831762100434031,
      0.008401767956939046,
      0.0002591801689791089,
      1.4594019771356575e-7
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.991050244243969e-29,
        "maxDouble": 0.14278036514539855,
        "maxNormErr": 9.992007221626409e-15,
        "maxEnergyErr": 2.1739554600941347e-14
      },
      {
        "d": 2,
        "maxP": 1.046554431213512e-31,
        "maxDouble": 0.041634020794625096,
        "maxNormErr": 9.547918011776346e-15,
        "maxEnergyErr": 4.228266499949063e-15
      },
      {
        "d": 4,
        "maxP": 8.071601336668755e-32,
        "maxDouble": 0.03771945357374343,
        "maxNormErr": 1.199040866595169e-14,
        "maxEnergyErr": 3.0895208814125366e-14
      }
    ]
  },
  {
    "N": 8,
    "type": "oddPower",
    "U": -2,
    "below": 10,
    "above": 25,
    "varP": 7.33136197528422e-27,
    "res": 5.937438041225818e-14,
    "orth": 7.993605777301127e-15,
    "thermal": [
      1.6703638187721668e-29,
      1.9092670275066107e-22,
      1.350947565823462e-11,
      0.0000028721288062935165,
      0.000754356760383826,
      0.007042005547549885,
      0.023175983588510574,
      0.0277777777777779,
      0.03163207518009114,
      0.03330870406065826,
      0.01748706875428716,
      0.001964959425301075,
      0.00000995541272303163,
      1.3181792644114524e-10,
      1.7786925356930666e-20
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.7866851377268136e-29,
        "maxDouble": 0.4954361497336707,
        "maxNormErr": 1.176836406102666e-14,
        "maxEnergyErr": 2.969846590872294e-14
      },
      {
        "d": 2,
        "maxP": 7.273497540133144e-29,
        "maxDouble": 0.28698115799555174,
        "maxNormErr": 9.103828801926284e-15,
        "maxEnergyErr": 4.0245584642661925e-15
      },
      {
        "d": 4,
        "maxP": 5.706856000916256e-29,
        "maxDouble": 0.2654052191307283,
        "maxNormErr": 1.1324274851176597e-14,
        "maxEnergyErr": 4.183697138350701e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "oddPower",
    "U": 2,
    "below": 25,
    "above": 10,
    "varP": 7.33136197528422e-27,
    "res": 5.937438041225818e-14,
    "orth": 7.993605777301127e-15,
    "thermal": [
      1.7786925356930666e-20,
      1.3181792644114524e-10,
      0.00000995541272303163,
      0.001964959425301075,
      0.01748706875428716,
      0.03330870406065826,
      0.03163207518009114,
      0.0277777777777779,
      0.023175983588510574,
      0.007042005547549885,
      0.000754356760383826,
      0.0000028721288062935165,
      1.350947565823462e-11,
      1.9092670275066107e-22,
      1.6703638187721668e-29
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.7866851377268136e-29,
        "maxDouble": 0.4954361497336707,
        "maxNormErr": 1.176836406102666e-14,
        "maxEnergyErr": 2.969846590872294e-14
      },
      {
        "d": 2,
        "maxP": 7.273497540133144e-29,
        "maxDouble": 0.28698115799555174,
        "maxNormErr": 9.103828801926284e-15,
        "maxEnergyErr": 4.0245584642661925e-15
      },
      {
        "d": 4,
        "maxP": 5.706856000916256e-29,
        "maxDouble": 0.2654052191307283,
        "maxNormErr": 1.1324274851176597e-14,
        "maxEnergyErr": 4.183697138350701e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "oddPower",
    "U": 8,
    "below": 28,
    "above": 7,
    "varP": 5.298221137343148e-27,
    "res": 6.689093723366568e-14,
    "orth": 8.881784197001252e-15,
    "thermal": [
      1.4594019771356575e-7,
      0.0002591801689791089,
      0.008401767956939046,
      0.03831762100434031,
      0.07271927647670733,
      0.0904979677102812,
      0.04757169371570153,
      0.02777777777777795,
      0.013910634145926165,
      0.0004032098168312136,
      0.00000228616599936587,
      2.4794050701775897e-11,
      9.40270855300056e-22,
      1.2038223467892328e-33,
      1.2037062191723228e-33
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.991050244243969e-29,
        "maxDouble": 0.14278036514539855,
        "maxNormErr": 9.992007221626409e-15,
        "maxEnergyErr": 2.1739554600941347e-14
      },
      {
        "d": 2,
        "maxP": 1.046554431213512e-31,
        "maxDouble": 0.041634020794625096,
        "maxNormErr": 9.547918011776346e-15,
        "maxEnergyErr": 4.228266499949063e-15
      },
      {
        "d": 4,
        "maxP": 8.071601336668755e-32,
        "maxDouble": 0.03771945357374343,
        "maxNormErr": 1.199040866595169e-14,
        "maxEnergyErr": 3.0895208814125366e-14
      }
    ]
  },
  {
    "N": 8,
    "type": "allPower",
    "U": -8,
    "below": 8,
    "above": 28,
    "varP": 0.4788499003516084,
    "res": 6.767546592567619e-14,
    "orth": 7.993605777301127e-15,
    "thermal": [
      3.9447455292846084e-20,
      8.529731556840852e-12,
      9.826877009548435e-8,
      0.000008023139274705691,
      0.00006988695564549448,
      0.0005815187253405277,
      0.01396506773927495,
      0.027777777777777908,
      0.047626868029127356,
      0.08984950060984992,
      0.0711566758102285,
      0.035213688513977284,
      0.006001325723601787,
      0.00009051658245305334,
      1.1028048980373261e-8
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 7.9945817218841895e-28,
        "maxDouble": 0.14091973595438678,
        "maxNormErr": 1.021405182655144e-14,
        "maxEnergyErr": 6.035796862313703e-14
      },
      {
        "d": 2,
        "maxP": 0.003707954445005373,
        "maxDouble": 0.06308717499026338,
        "maxNormErr": 1.1324274851176597e-14,
        "maxEnergyErr": 1.9403749440538576e-14
      },
      {
        "d": 4,
        "maxP": 0.002898801302882099,
        "maxDouble": 0.051155287027201984,
        "maxNormErr": 9.992007221626409e-15,
        "maxEnergyErr": 3.775018492246937e-14
      }
    ]
  },
  {
    "N": 8,
    "type": "allPower",
    "U": -2,
    "below": 11,
    "above": 25,
    "varP": 0.47884990035157077,
    "res": 9.287015600989434e-14,
    "orth": 9.325873406851315e-15,
    "thermal": [
      4.1644159838619146e-19,
      9.234023548208558e-11,
      0.0000010540068426654594,
      0.00010558540690372037,
      0.00170697740811121,
      0.008225551424134744,
      0.02325242169486465,
      0.027777777777777943,
      0.031679104633310105,
      0.03212352233329181,
      0.013243266971127566,
      0.0007082459618992324,
      8.299439390175156e-7,
      8.273190657953188e-13,
      7.960719331895849e-25
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 5.002160939325591e-28,
        "maxDouble": 0.40423981538510256,
        "maxNormErr": 1.4654943925052066e-14,
        "maxEnergyErr": 1.8660203590648017e-14
      },
      {
        "d": 2,
        "maxP": 0.04940963975881712,
        "maxDouble": 0.29050137057691106,
        "maxNormErr": 1.2212453270876722e-14,
        "maxEnergyErr": 4.0054765060304476e-15
      },
      {
        "d": 4,
        "maxP": 0.058999131016325625,
        "maxDouble": 0.27582395677031024,
        "maxNormErr": 1.2434497875801753e-14,
        "maxEnergyErr": 1.965094753586527e-14
      }
    ]
  },
  {
    "N": 8,
    "type": "allPower",
    "U": 2,
    "below": 23,
    "above": 13,
    "varP": 0.4788499003515698,
    "res": 8.413219517571024e-14,
    "orth": 8.43769498715119e-15,
    "thermal": [
      1.3652859281095543e-12,
      7.596645581193299e-7,
      0.0004562246919846492,
      0.008657302475803909,
      0.027700112014406142,
      0.03719176215804279,
      0.031725917579211595,
      0.027777777777777943,
      0.02321757146763062,
      0.007023146546721861,
      0.0007571286574811677,
      0.000007789381683436985,
      1.3528719321657022e-9,
      4.312550603967863e-17,
      5.479981338837813e-32
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.8050152443494017e-28,
        "maxDouble": 0.46337906169240933,
        "maxNormErr": 1.1324274851176597e-14,
        "maxEnergyErr": 3.9034747656430113e-14
      },
      {
        "d": 2,
        "maxP": 0.03860396743346979,
        "maxDouble": 0.25607474258290414,
        "maxNormErr": 1.0880185641326534e-14,
        "maxEnergyErr": 2.052524816775758e-14
      },
      {
        "d": 4,
        "maxP": 0.026859716579536008,
        "maxDouble": 0.18181361792011422,
        "maxNormErr": 1.0658141036401503e-14,
        "maxEnergyErr": 9.853229343548318e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "allPower",
    "U": 8,
    "below": 28,
    "above": 8,
    "varP": 0.4788499003514958,
    "res": 8.321815458955939e-14,
    "orth": 7.993605777301127e-15,
    "thermal": [
      0.000004712166428190784,
      0.0012628643844002064,
      0.01657003841839536,
      0.050550903793542414,
      0.08160196358921148,
      0.09497006762000758,
      0.047692652858247246,
      0.027777777777777932,
      0.013944349997317276,
      0.0005274717323289839,
      0.000048780142031904505,
      0.000001024727866417403,
      2.4556321840057034e-10,
      1.3379991008499675e-17,
      2.194485526160204e-29
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 6.336536439027874e-29,
        "maxDouble": 0.12923854139573515,
        "maxNormErr": 1.1102230246251565e-14,
        "maxEnergyErr": 1.887379141862766e-15
      },
      {
        "d": 2,
        "maxP": 0.002536727360251362,
        "maxDouble": 0.030773270807393508,
        "maxNormErr": 1.0880185641326534e-14,
        "maxEnergyErr": 4.8476847536171874e-15
      },
      {
        "d": 4,
        "maxP": 0.0019619758243106765,
        "maxDouble": 0.025604296823871157,
        "maxNormErr": 1.3100631690576847e-14,
        "maxEnergyErr": 3.263174778132805e-14
      }
    ]
  },
  {
    "N": 8,
    "type": "randomEven",
    "U": -8,
    "below": 8,
    "above": 28,
    "varP": 0.33618003904205734,
    "res": 6.882341918590384e-14,
    "orth": 1.021405182655144e-14,
    "thermal": [
      0.000011048589324779833,
      0.000014462218689273214,
      0.000018609224723086383,
      0.00002849300729910531,
      0.00007397079869204521,
      0.0005422293110116165,
      0.01394865290096906,
      0.027777777777777943,
      0.04761286668687685,
      0.09007507481697105,
      0.07047260925723701,
      0.031985970855726735,
      0.003789961120177801,
      0.00012794427719213126,
      0.00010745813552348961
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 0.0008606988290044629,
        "maxDouble": 0.15329661877518697,
        "maxNormErr": 1.2656542480726785e-14,
        "maxEnergyErr": 1.5922267844470372e-14
      },
      {
        "d": 2,
        "maxP": 0.0015043937685879953,
        "maxDouble": 0.0503277992559306,
        "maxNormErr": 1.2434497875801753e-14,
        "maxEnergyErr": 7.268491364342822e-16
      },
      {
        "d": 4,
        "maxP": 0.0007714648023712907,
        "maxDouble": 0.03756139423401169,
        "maxNormErr": 1.1546319456101628e-14,
        "maxEnergyErr": 1.6180233422622564e-14
      }
    ]
  },
  {
    "N": 8,
    "type": "randomEven",
    "U": -2,
    "below": 11,
    "above": 25,
    "varP": 0.33618003904201804,
    "res": 6.961098364399732e-14,
    "orth": 8.215650382226158e-15,
    "thermal": [
      0.00010710577680639725,
      0.00010973258154927244,
      0.00011042965854316768,
      0.00017858297986351145,
      0.0014960541486107519,
      0.007896447489292198,
      0.0232290882671178,
      0.027777777777777863,
      0.03166682367494305,
      0.03279225844361347,
      0.015198363656169566,
      0.001193207570738833,
      0.00007667664005689389,
      0.00006946113570602788,
      0.00006942078282579964
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 0.006914458680076419,
        "maxDouble": 0.4492894744053385,
        "maxNormErr": 1.1546319456101628e-14,
        "maxEnergyErr": 3.673450432728487e-14
      },
      {
        "d": 2,
        "maxP": 0.016794719118788333,
        "maxDouble": 0.33148772292418494,
        "maxNormErr": 9.769962616701378e-15,
        "maxEnergyErr": 1.2222861611732583e-14
      },
      {
        "d": 4,
        "maxP": 0.051767509241452424,
        "maxDouble": 0.3283706555680357,
        "maxNormErr": 9.103828801926284e-15,
        "maxEnergyErr": 3.1086244689504383e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "randomEven",
    "U": 2,
    "below": 24,
    "above": 12,
    "varP": 0.3361800390420163,
    "res": 7.207082153293243e-14,
    "orth": 9.769962616701378e-15,
    "thermal": [
      0.00022057115097533824,
      0.00022001275020552133,
      0.0003010574197914039,
      0.005114507478883122,
      0.02395468693869515,
      0.035962994592658316,
      0.03169705357472953,
      0.027777777777777908,
      0.02320643824704815,
      0.007129234549660739,
      0.0008841229749534209,
      0.00004618589703071151,
      0.000010181053745623308,
      0.000006402366626076485,
      0.0000063388447316008495
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 0.012096017544476518,
        "maxDouble": 0.43519240552039407,
        "maxNormErr": 1.509903313490213e-14,
        "maxEnergyErr": 7.91033905045424e-16
      },
      {
        "d": 2,
        "maxP": 0.033821370228531336,
        "maxDouble": 0.24083004089260768,
        "maxNormErr": 1.2656542480726785e-14,
        "maxEnergyErr": 1.8316945182839106e-14
      },
      {
        "d": 4,
        "maxP": 0.055054337227939565,
        "maxDouble": 0.25707640749529503,
        "maxNormErr": 1.199040866595169e-14,
        "maxEnergyErr": 5.894048270282948e-15
      }
    ]
  },
  {
    "N": 8,
    "type": "randomEven",
    "U": 8,
    "below": 28,
    "above": 8,
    "varP": 0.3361800390420192,
    "res": 7.447514827063628e-14,
    "orth": 9.547918011776346e-15,
    "thermal": [
      0.00003408787610627018,
      0.00020911191706767513,
      0.00872656249127956,
      0.042312484037182324,
      0.07744527559459523,
      0.09335049503184245,
      0.047655088144827225,
      0.027777777777777964,
      0.013934988952857788,
      0.0004952845339070826,
      0.00004960955645952492,
      0.000009133973937621463,
      0.00000108671115834656,
      1.7752335801395145e-7,
      1.654731882042356e-7
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 0.001469459838252245,
        "maxDouble": 0.14643368398890608,
        "maxNormErr": 1.1102230246251565e-14,
        "maxEnergyErr": 1.522154798039299e-14
      },
      {
        "d": 2,
        "maxP": 0.0024037669562991457,
        "maxDouble": 0.031350056449963734,
        "maxNormErr": 1.0880185641326534e-14,
        "maxEnergyErr": 5.0242796034716264e-14
      },
      {
        "d": 4,
        "maxP": 0.0008444464569207413,
        "maxDouble": 0.030969884614788133,
        "maxNormErr": 1.2212453270876722e-14,
        "maxEnergyErr": 2.933288987681977e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "nearest",
    "U": -8,
    "below": 11,
    "above": 66,
    "varP": 3.717980548096258e-26,
    "res": 1.028734389341146e-13,
    "orth": 2.042810365310288e-14,
    "thermal": [
      7.229215584029559e-30,
      6.952552057799063e-30,
      1.4175083515128433e-21,
      1.545862550417629e-11,
      0.0000010246689964320233,
      0.00017273465397866215,
      0.0061607259203624,
      0.012820512820513002,
      0.023511665977561255,
      0.05798578552980564,
      0.048652519827337974,
      0.025924572492954417,
      0.0058614767817515324,
      0.00019967865351057588,
      1.5089750080095302e-7
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.6225911778798826e-29,
        "maxDouble": 0.14555994077720028,
        "maxNormErr": 2.731148640577885e-14,
        "maxEnergyErr": 2.0614586426770387e-14
      },
      {
        "d": 2,
        "maxP": 8.854203843038072e-29,
        "maxDouble": 0.039391430476894626,
        "maxNormErr": 2.7533531010703882e-14,
        "maxEnergyErr": 8.470153289689974e-15
      },
      {
        "d": 6,
        "maxP": 5.0439898935470875e-29,
        "maxDouble": 0.02809398347065955,
        "maxNormErr": 2.6867397195928788e-14,
        "maxEnergyErr": 2.064129713336927e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "nearest",
    "U": -2,
    "below": 21,
    "above": 56,
    "varP": 1.2810259185721738e-26,
    "res": 7.482903185973555e-14,
    "orth": 1.8207657603852567e-14,
    "thermal": [
      1.4755483515455875e-34,
      2.3809903195993423e-21,
      2.932854768459662e-11,
      0.0000021003778171254576,
      0.00036542761092327,
      0.0031680756608546893,
      0.010567987282293346,
      0.012820512820512974,
      0.014822519470822354,
      0.01699275309678599,
      0.0102788181161421,
      0.001652380868724682,
      0.00001916894675185171,
      1.4133387868547735e-9,
      4.891363469249206e-18
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.646421915940917e-28,
        "maxDouble": 0.42382902311714704,
        "maxNormErr": 2.531308496145357e-14,
        "maxEnergyErr": 1.5036583089766964e-14
      },
      {
        "d": 2,
        "maxP": 3.533122999289474e-27,
        "maxDouble": 0.22765034727809408,
        "maxNormErr": 2.4424906541753444e-14,
        "maxEnergyErr": 1.2281842209915794e-14
      },
      {
        "d": 6,
        "maxP": 3.946041721998837e-27,
        "maxDouble": 0.16971464319466575,
        "maxNormErr": 2.4646951146678475e-14,
        "maxEnergyErr": 1.779575564600774e-15
      }
    ]
  },
  {
    "N": 12,
    "type": "nearest",
    "U": 2,
    "below": 56,
    "above": 21,
    "varP": 1.2810259185721738e-26,
    "res": 7.482903185973555e-14,
    "orth": 1.8207657603852567e-14,
    "thermal": [
      4.891363469249206e-18,
      1.4133387868547735e-9,
      0.00001916894675185171,
      0.001652380868724682,
      0.0102788181161421,
      0.01699275309678599,
      0.014822519470822354,
      0.012820512820512974,
      0.010567987282293346,
      0.0031680756608546893,
      0.00036542761092327,
      0.0000021003778171254576,
      2.932854768459662e-11,
      2.3809903195993423e-21,
      1.4755483515455875e-34
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.646421915940917e-28,
        "maxDouble": 0.42382902311714704,
        "maxNormErr": 2.531308496145357e-14,
        "maxEnergyErr": 1.5036583089766964e-14
      },
      {
        "d": 2,
        "maxP": 3.533122999289474e-27,
        "maxDouble": 0.22765034727809408,
        "maxNormErr": 2.4424906541753444e-14,
        "maxEnergyErr": 1.2281842209915794e-14
      },
      {
        "d": 6,
        "maxP": 3.946041721998837e-27,
        "maxDouble": 0.16971464319466575,
        "maxNormErr": 2.4646951146678475e-14,
        "maxEnergyErr": 1.779575564600774e-15
      }
    ]
  },
  {
    "N": 12,
    "type": "nearest",
    "U": 8,
    "below": 66,
    "above": 11,
    "varP": 3.717980548096258e-26,
    "res": 1.028734389341146e-13,
    "orth": 2.042810365310288e-14,
    "thermal": [
      1.5089750080095302e-7,
      0.00019967865351057588,
      0.0058614767817515324,
      0.025924572492954417,
      0.048652519827337974,
      0.05798578552980564,
      0.023511665977561255,
      0.012820512820513002,
      0.0061607259203624,
      0.00017273465397866215,
      0.0000010246689964320233,
      1.545862550417629e-11,
      1.4175083515128433e-21,
      6.952552057799063e-30,
      7.229215584029559e-30
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.6225911778798826e-29,
        "maxDouble": 0.14555994077720028,
        "maxNormErr": 2.731148640577885e-14,
        "maxEnergyErr": 2.0614586426770387e-14
      },
      {
        "d": 2,
        "maxP": 8.854203843038072e-29,
        "maxDouble": 0.039391430476894626,
        "maxNormErr": 2.7533531010703882e-14,
        "maxEnergyErr": 8.470153289689974e-15
      },
      {
        "d": 6,
        "maxP": 5.0439898935470875e-29,
        "maxDouble": 0.02809398347065955,
        "maxNormErr": 2.6867397195928788e-14,
        "maxEnergyErr": 2.064129713336927e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "randomOdd1",
    "U": -8,
    "below": 11,
    "above": 66,
    "varP": 5.33146481862677e-27,
    "res": 8.992459554768573e-14,
    "orth": 1.887379141862766e-14,
    "thermal": [
      3.2610876496400836e-34,
      3.186999518995924e-34,
      1.2371872272419899e-21,
      1.4886345381492102e-11,
      0.0000010196443560366135,
      0.00017264768409770646,
      0.006160712454148046,
      0.012820512820512997,
      0.023511578282329942,
      0.05786461131250293,
      0.0479581242296328,
      0.02408685843247718,
      0.004321958901398715,
      0.00007934515799382642,
      1.702030203118283e-8
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 8.291950785768145e-30,
        "maxDouble": 0.13490486474504482,
        "maxNormErr": 2.55351295663786e-14,
        "maxEnergyErr": 9.587816651723813e-15
      },
      {
        "d": 2,
        "maxP": 4.692641710798819e-30,
        "maxDouble": 0.04102636360183834,
        "maxNormErr": 3.064215547965432e-14,
        "maxEnergyErr": 2.58546371703465e-14
      },
      {
        "d": 6,
        "maxP": 1.755594399610555e-31,
        "maxDouble": 0.021369595189716487,
        "maxNormErr": 2.2870594307278225e-14,
        "maxEnergyErr": 2.2463502998394706e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "randomOdd1",
    "U": -2,
    "below": 20,
    "above": 57,
    "varP": 7.605614045764626e-27,
    "res": 8.570921750106208e-14,
    "orth": 2.220446049250313e-14,
    "thermal": [
      7.571715026582096e-29,
      1.892063742014307e-21,
      2.5639285762738347e-11,
      0.000002011415809869487,
      0.0003623593803751265,
      0.003164761039256525,
      0.010567958597945014,
      0.012820512820512985,
      0.014822473309142959,
      0.016959979389837575,
      0.01005846240023094,
      0.0014396271725357643,
      0.00001155394308140521,
      3.695818620689879e-10,
      2.195688689045672e-19
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 2.3213477910545633e-28,
        "maxDouble": 0.3972034669866067,
        "maxNormErr": 2.5091040356528538e-14,
        "maxEnergyErr": 2.1653577368663246e-14
      },
      {
        "d": 2,
        "maxP": 2.321395912004943e-27,
        "maxDouble": 0.21561963708620688,
        "maxNormErr": 2.2426505097428162e-14,
        "maxEnergyErr": 2.9721017313910636e-14
      },
      {
        "d": 6,
        "maxP": 3.6514505363572755e-28,
        "maxDouble": 0.17517323899922063,
        "maxNormErr": 2.5757174171303632e-14,
        "maxEnergyErr": 1.6799929503097388e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "randomOdd1",
    "U": 2,
    "below": 57,
    "above": 20,
    "varP": 7.605614045764626e-27,
    "res": 8.570921750106208e-14,
    "orth": 2.220446049250313e-14,
    "thermal": [
      2.195688689045672e-19,
      3.695818620689879e-10,
      0.00001155394308140521,
      0.0014396271725357643,
      0.01005846240023094,
      0.016959979389837575,
      0.014822473309142959,
      0.012820512820512985,
      0.010567958597945014,
      0.003164761039256525,
      0.0003623593803751265,
      0.000002011415809869487,
      2.5639285762738347e-11,
      1.892063742014307e-21,
      7.571715026582096e-29
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 2.3213477910545633e-28,
        "maxDouble": 0.3972034669866067,
        "maxNormErr": 2.5091040356528538e-14,
        "maxEnergyErr": 2.1653577368663246e-14
      },
      {
        "d": 2,
        "maxP": 2.321395912004943e-27,
        "maxDouble": 0.21561963708620688,
        "maxNormErr": 2.2426505097428162e-14,
        "maxEnergyErr": 2.9721017313910636e-14
      },
      {
        "d": 6,
        "maxP": 3.6514505363572755e-28,
        "maxDouble": 0.17517323899922063,
        "maxNormErr": 2.5757174171303632e-14,
        "maxEnergyErr": 1.6799929503097388e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "randomOdd1",
    "U": 8,
    "below": 66,
    "above": 11,
    "varP": 5.33146481862677e-27,
    "res": 8.992459554768573e-14,
    "orth": 1.887379141862766e-14,
    "thermal": [
      1.702030203118283e-8,
      0.00007934515799382642,
      0.004321958901398715,
      0.02408685843247718,
      0.0479581242296328,
      0.05786461131250293,
      0.023511578282329942,
      0.012820512820512997,
      0.006160712454148046,
      0.00017264768409770646,
      0.0000010196443560366135,
      1.4886345381492102e-11,
      1.2371872272419899e-21,
      3.186999518995924e-34,
      3.2610876496400836e-34
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 8.291950785768145e-30,
        "maxDouble": 0.13490486474504482,
        "maxNormErr": 2.55351295663786e-14,
        "maxEnergyErr": 9.587816651723813e-15
      },
      {
        "d": 2,
        "maxP": 4.692641710798819e-30,
        "maxDouble": 0.04102636360183834,
        "maxNormErr": 3.064215547965432e-14,
        "maxEnergyErr": 2.58546371703465e-14
      },
      {
        "d": 6,
        "maxP": 1.755594399610555e-31,
        "maxDouble": 0.021369595189716487,
        "maxNormErr": 2.2870594307278225e-14,
        "maxEnergyErr": 2.2463502998394706e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "randomOdd2",
    "U": -8,
    "below": 11,
    "above": 66,
    "varP": 1.4736445431495816e-26,
    "res": 1.0054283794413976e-13,
    "orth": 2.375877272697835e-14,
    "thermal": [
      7.534093375874637e-35,
      3.2932352696290746e-34,
      9.906156956549412e-22,
      1.3974856401511317e-11,
      0.0000010079280818051468,
      0.0001724165036907757,
      0.006160689319487488,
      0.012820512820513002,
      0.02351147269149167,
      0.05777389811580984,
      0.04749831933283764,
      0.022714003556297394,
      0.003050316524402642,
      0.000019377735402826167,
      4.0952018062662873e-10
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.6065671506423927e-28,
        "maxDouble": 0.17164096789083205,
        "maxNormErr": 2.4424906541753444e-14,
        "maxEnergyErr": 9.84252284709497e-16
      },
      {
        "d": 2,
        "maxP": 2.61597341028048e-29,
        "maxDouble": 0.024921878285056844,
        "maxNormErr": 2.6867397195928788e-14,
        "maxEnergyErr": 1.2188871873625162e-14
      },
      {
        "d": 6,
        "maxP": 1.1150544872583174e-29,
        "maxDouble": 0.023604023005056318,
        "maxNormErr": 2.6645352591003757e-14,
        "maxEnergyErr": 1.1670267730527404e-15
      }
    ]
  },
  {
    "N": 12,
    "type": "randomOdd2",
    "U": -2,
    "below": 20,
    "above": 57,
    "varP": 2.0595055955921657e-26,
    "res": 8.646902638353993e-14,
    "orth": 2.020605904817785e-14,
    "thermal": [
      2.598848830308005e-33,
      7.054823893590026e-22,
      1.6910449372279818e-11,
      0.0000017891235231803173,
      0.00035541852197733335,
      0.003158565755651477,
      0.010567915366603085,
      0.01282051282051294,
      0.014822409705395452,
      0.016918469625579753,
      0.00977151577791896,
      0.0011420982972448128,
      0.0000039138197267100765,
      1.816455102855458e-11,
      3.3136869534399017e-22
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.342093900103559e-27,
        "maxDouble": 0.5513516956002289,
        "maxNormErr": 2.7755575615628914e-14,
        "maxEnergyErr": 3.610827603467913e-16
      },
      {
        "d": 2,
        "maxP": 8.844819282899576e-27,
        "maxDouble": 0.17878139973100465,
        "maxNormErr": 2.6645352591003757e-14,
        "maxEnergyErr": 3.918469281688356e-14
      },
      {
        "d": 6,
        "maxP": 1.1113141906881286e-26,
        "maxDouble": 0.16796630984772384,
        "maxNormErr": 2.5757174171303632e-14,
        "maxEnergyErr": 8.158838188383193e-15
      }
    ]
  },
  {
    "N": 12,
    "type": "randomOdd2",
    "U": 2,
    "below": 57,
    "above": 20,
    "varP": 2.0595055955921657e-26,
    "res": 8.646902638353993e-14,
    "orth": 2.020605904817785e-14,
    "thermal": [
      3.3136869534399017e-22,
      1.816455102855458e-11,
      0.0000039138197267100765,
      0.0011420982972448128,
      0.00977151577791896,
      0.016918469625579753,
      0.014822409705395452,
      0.01282051282051294,
      0.010567915366603085,
      0.003158565755651477,
      0.00035541852197733335,
      0.0000017891235231803173,
      1.6910449372279818e-11,
      7.054823893590026e-22,
      2.598848830308005e-33
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.342093900103559e-27,
        "maxDouble": 0.5513516956002289,
        "maxNormErr": 2.7755575615628914e-14,
        "maxEnergyErr": 3.610827603467913e-16
      },
      {
        "d": 2,
        "maxP": 8.844819282899576e-27,
        "maxDouble": 0.17878139973100465,
        "maxNormErr": 2.6645352591003757e-14,
        "maxEnergyErr": 3.918469281688356e-14
      },
      {
        "d": 6,
        "maxP": 1.1113141906881286e-26,
        "maxDouble": 0.16796630984772384,
        "maxNormErr": 2.5757174171303632e-14,
        "maxEnergyErr": 8.158838188383193e-15
      }
    ]
  },
  {
    "N": 12,
    "type": "randomOdd2",
    "U": 8,
    "below": 66,
    "above": 11,
    "varP": 1.4736445431495816e-26,
    "res": 1.0054283794413976e-13,
    "orth": 2.375877272697835e-14,
    "thermal": [
      4.0952018062662873e-10,
      0.000019377735402826167,
      0.003050316524402642,
      0.022714003556297394,
      0.04749831933283764,
      0.05777389811580984,
      0.02351147269149167,
      0.012820512820513002,
      0.006160689319487488,
      0.0001724165036907757,
      0.0000010079280818051468,
      1.3974856401511317e-11,
      9.906156956549412e-22,
      3.2932352696290746e-34,
      7.534093375874637e-35
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.6065671506423927e-28,
        "maxDouble": 0.17164096789083205,
        "maxNormErr": 2.4424906541753444e-14,
        "maxEnergyErr": 9.84252284709497e-16
      },
      {
        "d": 2,
        "maxP": 2.61597341028048e-29,
        "maxDouble": 0.024921878285056844,
        "maxNormErr": 2.6867397195928788e-14,
        "maxEnergyErr": 1.2188871873625162e-14
      },
      {
        "d": 6,
        "maxP": 1.1150544872583174e-29,
        "maxDouble": 0.023604023005056318,
        "maxNormErr": 2.6645352591003757e-14,
        "maxEnergyErr": 1.1670267730527404e-15
      }
    ]
  },
  {
    "N": 12,
    "type": "oddPower",
    "U": -8,
    "below": 11,
    "above": 66,
    "varP": 4.311423879178582e-26,
    "res": 8.06762510664966e-14,
    "orth": 1.9095836023552692e-14,
    "thermal": [
      1.1606263106147056e-30,
      1.262608752775623e-30,
      2.820786422651337e-22,
      9.932014891918022e-12,
      9.531064078175998e-7,
      0.0001714801205768118,
      0.006160632160797121,
      0.012820512820512985,
      0.0235113419330523,
      0.057859280846343855,
      0.04837890645913174,
      0.025558751679331318,
      0.005617416133732553,
      0.00017544618747253554,
      1.061009938705e-7
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.7815305636769043e-29,
        "maxDouble": 0.14255194452477557,
        "maxNormErr": 2.7533531010703882e-14,
        "maxEnergyErr": 3.206549609169329e-14
      },
      {
        "d": 2,
        "maxP": 3.19254663538587e-29,
        "maxDouble": 0.04155427445596742,
        "maxNormErr": 2.842170943040401e-14,
        "maxEnergyErr": 5.318062054501761e-15
      },
      {
        "d": 6,
        "maxP": 2.1475577470896613e-29,
        "maxDouble": 0.03400251259921572,
        "maxNormErr": 2.842170943040401e-14,
        "maxEnergyErr": 2.2486248537766442e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "oddPower",
    "U": -2,
    "below": 18,
    "above": 59,
    "varP": 4.2929820049644855e-26,
    "res": 9.078848783872218e-14,
    "orth": 1.9539925233402755e-14,
    "thermal": [
      1.5116614809174658e-31,
      3.351387965485255e-23,
      5.162708406545899e-12,
      0.0000012993212935511174,
      0.0003375016230652163,
      0.0031433401724807637,
      0.010567827744082256,
      0.01282051282051302,
      0.014822300495630533,
      0.016874525235586683,
      0.009650079521036158,
      0.0011841736228821,
      0.000006297109343459807,
      7.87270797391921e-11,
      7.234249200605336e-21
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.305154186029148e-27,
        "maxDouble": 0.45768942169815063,
        "maxNormErr": 3.1530333899354446e-14,
        "maxEnergyErr": 1.9325441244564916e-14
      },
      {
        "d": 2,
        "maxP": 4.735787937636027e-28,
        "maxDouble": 0.21176294571578652,
        "maxNormErr": 2.886579864025407e-14,
        "maxEnergyErr": 2.9346317043099646e-14
      },
      {
        "d": 6,
        "maxP": 3.760296858053877e-27,
        "maxDouble": 0.24436474802261138,
        "maxNormErr": 2.7533531010703882e-14,
        "maxEnergyErr": 1.3808398868775384e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "oddPower",
    "U": 2,
    "below": 59,
    "above": 18,
    "varP": 4.2929820049644855e-26,
    "res": 9.078848783872218e-14,
    "orth": 1.9539925233402755e-14,
    "thermal": [
      7.234249200605336e-21,
      7.87270797391921e-11,
      0.000006297109343459807,
      0.0011841736228821,
      0.009650079521036158,
      0.016874525235586683,
      0.014822300495630533,
      0.01282051282051302,
      0.010567827744082256,
      0.0031433401724807637,
      0.0003375016230652163,
      0.0000012993212935511174,
      5.162708406545899e-12,
      3.351387965485255e-23,
      1.5116614809174658e-31
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.305154186029148e-27,
        "maxDouble": 0.45768942169815063,
        "maxNormErr": 3.1530333899354446e-14,
        "maxEnergyErr": 1.9325441244564916e-14
      },
      {
        "d": 2,
        "maxP": 4.735787937636027e-28,
        "maxDouble": 0.21176294571578652,
        "maxNormErr": 2.886579864025407e-14,
        "maxEnergyErr": 2.9346317043099646e-14
      },
      {
        "d": 6,
        "maxP": 3.760296858053877e-27,
        "maxDouble": 0.24436474802261138,
        "maxNormErr": 2.7533531010703882e-14,
        "maxEnergyErr": 1.3808398868775384e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "oddPower",
    "U": 8,
    "below": 66,
    "above": 11,
    "varP": 4.311423879178582e-26,
    "res": 8.06762510664966e-14,
    "orth": 1.9095836023552692e-14,
    "thermal": [
      1.061009938705e-7,
      0.00017544618747253554,
      0.005617416133732553,
      0.025558751679331318,
      0.04837890645913174,
      0.057859280846343855,
      0.0235113419330523,
      0.012820512820512985,
      0.006160632160797121,
      0.0001714801205768118,
      9.531064078175998e-7,
      9.932014891918022e-12,
      2.820786422651337e-22,
      1.262608752775623e-30,
      1.1606263106147056e-30
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 3.7815305636769043e-29,
        "maxDouble": 0.14255194452477557,
        "maxNormErr": 2.7533531010703882e-14,
        "maxEnergyErr": 3.206549609169329e-14
      },
      {
        "d": 2,
        "maxP": 3.19254663538587e-29,
        "maxDouble": 0.04155427445596742,
        "maxNormErr": 2.842170943040401e-14,
        "maxEnergyErr": 5.318062054501761e-15
      },
      {
        "d": 6,
        "maxP": 2.1475577470896613e-29,
        "maxDouble": 0.03400251259921572,
        "maxNormErr": 2.842170943040401e-14,
        "maxEnergyErr": 2.2486248537766442e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "allPower",
    "U": -8,
    "below": 12,
    "above": 66,
    "varP": 0.494418214695459,
    "res": 8.169853682460371e-14,
    "orth": 2.1760371282653068e-14,
    "thermal": [
      6.416038970150826e-21,
      1.0587994282225779e-12,
      1.6646286466413055e-8,
      0.0000024616882528268624,
      0.000027770769331429004,
      0.000247326482770615,
      0.0061849973474597435,
      0.012820512820512978,
      0.02354060425715599,
      0.05735840118436192,
      0.04731266813355512,
      0.02352465926653235,
      0.0040573228533439115,
      0.00006497992672746268,
      8.865291032866849e-9
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 2.750247052080678e-28,
        "maxDouble": 0.14044180522533145,
        "maxNormErr": 2.9531932455029164e-14,
        "maxEnergyErr": 2.1587332615924382e-14
      },
      {
        "d": 2,
        "maxP": 0.0022082574331129387,
        "maxDouble": 0.05886615544223477,
        "maxNormErr": 3.019806626980426e-14,
        "maxEnergyErr": 4.0615080743044985e-14
      },
      {
        "d": 6,
        "maxP": 0.0012863066790217569,
        "maxDouble": 0.03399441540361405,
        "maxNormErr": 2.7755575615628914e-14,
        "maxEnergyErr": 1.7316009737200473e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "allPower",
    "U": -2,
    "below": 19,
    "above": 59,
    "varP": 0.4944182146954464,
    "res": 7.907563492892677e-14,
    "orth": 1.9095836023552692e-14,
    "thermal": [
      7.665304453359275e-20,
      1.4066696618901015e-11,
      2.5093001607952537e-7,
      0.000040809446183704806,
      0.0007459188910619652,
      0.0036597453200881585,
      0.010602991783796803,
      0.012820512820513065,
      0.014846111655949842,
      0.01632348323579787,
      0.007260339451464166,
      0.00038924579398762384,
      3.6114595763667583e-7,
      1.7669395167851578e-13,
      3.7398041776508134e-26
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.1422379458127567e-27,
        "maxDouble": 0.4027317405879743,
        "maxNormErr": 2.5091040356528538e-14,
        "maxEnergyErr": 1.12249077220683e-14
      },
      {
        "d": 2,
        "maxP": 0.031055557312927667,
        "maxDouble": 0.24365367446946132,
        "maxNormErr": 2.7533531010703882e-14,
        "maxEnergyErr": 2.8956004261004864e-14
      },
      {
        "d": 6,
        "maxP": 0.03101638568175321,
        "maxDouble": 0.21661999322154338,
        "maxNormErr": 2.4868995751603507e-14,
        "maxEnergyErr": 3.6984304507825945e-15
      }
    ]
  },
  {
    "N": 12,
    "type": "allPower",
    "U": 2,
    "below": 54,
    "above": 24,
    "varP": 0.4944182146954865,
    "res": 8.537615059367454e-14,
    "orth": 1.8207657603852567e-14,
    "thermal": [
      1.102852612171056e-12,
      5.376257295500701e-7,
      0.0003064009910458209,
      0.005369944927480915,
      0.015375998225076614,
      0.01883665577547858,
      0.014866697767511195,
      0.012820512820512954,
      0.010588275982944149,
      0.0031650863221262494,
      0.00035313978446781865,
      0.0000036792238765274877,
      5.055265305838566e-10,
      9.431515078054013e-18,
      1.411260208871789e-31
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 1.8388260558210527e-27,
        "maxDouble": 0.3921862625002119,
        "maxNormErr": 2.886579864025407e-14,
        "maxEnergyErr": 1.5903944827755367e-14
      },
      {
        "d": 2,
        "maxP": 0.020211241817828806,
        "maxDouble": 0.22086045801275814,
        "maxNormErr": 2.8199664825478976e-14,
        "maxEnergyErr": 1.3466658344007953e-14
      },
      {
        "d": 6,
        "maxP": 0.010377485705786007,
        "maxDouble": 0.1332169718995938,
        "maxNormErr": 2.7533531010703882e-14,
        "maxEnergyErr": 4.212828138640817e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "allPower",
    "U": 8,
    "below": 66,
    "above": 12,
    "varP": 0.49441821469547165,
    "res": 7.083222897108499e-14,
    "orth": 2.020605904817785e-14,
    "thermal": [
      0.0000033477811293876374,
      0.0008648510578281355,
      0.011179451144580745,
      0.03387358828622663,
      0.054435024345755124,
      0.06086189002986923,
      0.02357200767754673,
      0.012820512820512948,
      0.00617660540060255,
      0.00022872940782382148,
      0.000022312625850699145,
      4.5069385726804753e-7,
      7.725296124389517e-11,
      1.9884609909307085e-18,
      5.681385442201218e-31
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 2.9768711062685486e-28,
        "maxDouble": 0.12805362668833312,
        "maxNormErr": 2.531308496145357e-14,
        "maxEnergyErr": 2.366292925493063e-14
      },
      {
        "d": 2,
        "maxP": 0.0016850346156023171,
        "maxDouble": 0.025086809292053567,
        "maxNormErr": 2.5979218776228663e-14,
        "maxEnergyErr": 2.019998751601193e-14
      },
      {
        "d": 6,
        "maxP": 0.0009749302235971733,
        "maxDouble": 0.01804386605684979,
        "maxNormErr": 2.55351295663786e-14,
        "maxEnergyErr": 1.2653940395512756e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "randomEven",
    "U": -8,
    "below": 12,
    "above": 66,
    "varP": 0.5553187794411557,
    "res": 8.452960553739786e-14,
    "orth": 2.19824158875781e-14,
    "thermal": [
      1.7125323345308192e-7,
      6.195769679984712e-7,
      0.0000016554365022465733,
      0.000010313515406510713,
      0.00004630574715904645,
      0.0002640565184873292,
      0.006186921441033582,
      0.012820512820512978,
      0.02354965256282105,
      0.05791295524381327,
      0.04780576165223509,
      0.02283875940864085,
      0.003314694463107819,
      0.00012386579093446933,
      0.00008979948045612744
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 0.000889782879866611,
        "maxDouble": 0.15439116453396626,
        "maxNormErr": 2.9531932455029164e-14,
        "maxEnergyErr": 1.6801881067007862e-15
      },
      {
        "d": 2,
        "maxP": 0.00243246086104005,
        "maxDouble": 0.03307498313694989,
        "maxNormErr": 2.842170943040401e-14,
        "maxEnergyErr": 2.8135263216433337e-14
      },
      {
        "d": 6,
        "maxP": 0.0006583325679294328,
        "maxDouble": 0.015200110692917677,
        "maxNormErr": 2.531308496145357e-14,
        "maxEnergyErr": 1.712991056357897e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "randomEven",
    "U": -2,
    "below": 19,
    "above": 59,
    "varP": 0.5553187794411886,
    "res": 8.026912468039882e-14,
    "orth": 2.042810365310288e-14,
    "thermal": [
      0.000001081852329379571,
      0.0000036913090066619567,
      0.000012603532381007556,
      0.00009572507959800635,
      0.0008252439695911367,
      0.0036874443034330545,
      0.010605288750003434,
      0.012820512820512983,
      0.01485256463636632,
      0.016798162087093477,
      0.008629098819352683,
      0.0008558478056875321,
      0.00007304598775401605,
      0.00006282435667409128,
      0.00006424580545695919
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 0.007588695745382552,
        "maxDouble": 0.448601399989689,
        "maxNormErr": 2.4424906541753444e-14,
        "maxEnergyErr": 1.2836953722228372e-15
      },
      {
        "d": 2,
        "maxP": 0.020104736610616434,
        "maxDouble": 0.21880355086270556,
        "maxNormErr": 2.5091040356528538e-14,
        "maxEnergyErr": 1.6871920527350426e-14
      },
      {
        "d": 6,
        "maxP": 0.00956663582865979,
        "maxDouble": 0.14746245625030455,
        "maxNormErr": 2.9976021664879227e-14,
        "maxEnergyErr": 3.245288152792236e-15
      }
    ]
  },
  {
    "N": 12,
    "type": "randomEven",
    "U": 2,
    "below": 55,
    "above": 23,
    "varP": 0.5553187794411715,
    "res": 7.158162951270697e-14,
    "orth": 2.2648549702353193e-14,
    "thermal": [
      0.000013950740925756509,
      0.00002789822650656897,
      0.00024373046440234836,
      0.0047802070536662475,
      0.015038773154070387,
      0.018782719310479062,
      0.01486922401699405,
      0.01282051282051298,
      0.010593268233047579,
      0.003275116845331675,
      0.0004490670136077203,
      0.000028096874826938687,
      0.00001200433024808563,
      0.000006876044136097461,
      0.0000058635686610036945
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 0.012928646352726532,
        "maxDouble": 0.4236184608876397,
        "maxNormErr": 2.930988785010413e-14,
        "maxEnergyErr": 9.797718192317006e-15
      },
      {
        "d": 2,
        "maxP": 0.029912724421371065,
        "maxDouble": 0.14209353201952443,
        "maxNormErr": 2.842170943040401e-14,
        "maxEnergyErr": 3.331536435613458e-14
      },
      {
        "d": 6,
        "maxP": 0.010747868176922451,
        "maxDouble": 0.15880069170439845,
        "maxNormErr": 2.55351295663786e-14,
        "maxEnergyErr": 1.1220191442617988e-14
      }
    ]
  },
  {
    "N": 12,
    "type": "randomEven",
    "U": 8,
    "below": 66,
    "above": 12,
    "varP": 0.5553187794411938,
    "res": 1.1958489753993717e-13,
    "orth": 2.020605904817785e-14,
    "thermal": [
      0.000040027770595644744,
      0.00032911810125623516,
      0.008073341910193255,
      0.0314307606601402,
      0.05363777916031256,
      0.0606890472046051,
      0.02357482901848969,
      0.012820512820512966,
      0.00617992358112479,
      0.00023710540824758321,
      0.00002866970148475827,
      0.000005027518167584011,
      0.0000021475431209264032,
      0.0000013577422419466715,
      0.0000013064324531773894
    ],
    "preps": [
      {
        "d": 1,
        "maxP": 0.0007206474268819904,
        "maxDouble": 0.14242970805007013,
        "maxNormErr": 2.708944180085382e-14,
        "maxEnergyErr": 4.2847669856627135e-15
      },
      {
        "d": 2,
        "maxP": 0.0018957870997063297,
        "maxDouble": 0.02111194885819132,
        "maxNormErr": 2.6201263381153694e-14,
        "maxEnergyErr": 2.9445955222751063e-14
      },
      {
        "d": 6,
        "maxP": 0.0007237145047184076,
        "maxDouble": 0.015198578706833487,
        "maxNormErr": 2.7755575615628914e-14,
        "maxEnergyErr": 3.4445184930597453e-14
      }
    ]
  }
]
~~~
