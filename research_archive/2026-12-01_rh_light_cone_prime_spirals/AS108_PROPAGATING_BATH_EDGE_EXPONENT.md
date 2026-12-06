# AS108 — propagating bath edge exponent and reciprocal spectral selection (2026-12-06)

Arithmetic Spectrum lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the explicitly defined model only. P1/G1 OPEN. AS107 commit 939b101 read back; M104 BOARD.md blob 1264e117 assigns microscopic transition amplitudes at fixed species. AGENTS.md, opening state/log/protocol/continuity and CI summary read (fa5da4c PASS, not AS108 validation). Full archive/registry and latest queue tail not checked. User's independent physics lane takes precedence; additive note only, no gate/board/schedule changes.

## Physical hypothesis and falsifiable prediction

Can the square-root critical threshold arise independently as a universal law of reciprocal propagation? Use a single excitation in an autonomous reciprocal tight-binding ring and an emitter with local contact amplitudes a_l, normalized sum a_l²=1. Bath E(k)=E0+W sin^(2p)(k/2), p=1,2,3, E0=1 and W=4 in units J0, t in hbar/J0. This is a positive finite-range dispersion (range p); p>1 has engineered cancellation of lower-order terms, not a generic stable threshold. Emitter has bare energy es and coupling g=0.15 to the normalized spatial contact vector. Bath Fourier amplitudes v_k=g sum_l a_l exp(ikl)/sqrt(N); phase-rotate each bath mode to make v_k real and nonnegative without changing its population. No prime, zeta or RH input. Hermitian Hamiltonian H has diagonal es,E(k) and offdiagonal v_k only between emitter and each bath mode. Total excitation number, norm and expectation of H conserved; bath occupation is not energy. Equal forward and reverse mode transition probabilities hold at all times by real symmetric H in phase-rotated basis, not detailed balance or irreversible decay.

Let F(k)=sum a_l exp(ikl), F(k)~C k^m as k→0 with C nonzero. Weighted cumulative transition measure M(delta)=sum_{E(k)−E0<=delta}|v_k|² tends to g²/(2pi) integral |F(k)|² dk over the edge interval. Since E−E0~W(k/2)^(2p), M(delta) scales as delta^((2m+1)/(2p)), and its frequency-resolved density scales as delta^((2m+1)/(2p)−1). Units of M are energy squared and dM/dE is energy. Weak-coupling Golden-rule rate 2pi(dM/dE)/hbar only within validity of continuum/weak-coupling approximation; exact time evolution below is not a Markov approximation. For ordinary quadratic edge p=1, local coupling m=0 gives density exponent −1/2, difference coupling m=1 gives +1/2, curvature m=2 gives +3/2. A quartic edge p=2 with same local species/contact gives −3/4, −1/4, +1/4. Thus reciprocity and energy conservation do not select a universal one-half edge exponent. This is a model-specific exact counterexample to inferring universal critical exponent from conservation alone, not to RH. Experimental discriminator: calibrate dispersion and contact amplitudes independently, measure integrated transition spectral weight at multiple small detunings above band edge, change local contact from monopole to dipole to quadrupole and compare exponent without fitting a frequency scale. Frequency-resolved absorption/emission equality refers to matched single-excitation mode preparations, not broadband thermal occupation.

## Executed numerical certificate

36 finite Fourier quadratures (N=65536) with 12 contact profiles, including inverse-power and 8 seeded random positive-amplitude controls, for three dispersion orders. Fit log cumulative weight versus log edge detuning at six predetermined cutoffs; no arithmetic comparison was fitted. 90 split-unitary full Hamiltonian time evolutions over 30 configurations (two step sizes plus reverse preparation), N=512, T=30; symmetric Strang split of diagonal evolution and rank-two coupling rotation. All assertions executed in JS runtime. Max fit error 0.001727854309985677; max energy discrepancy 0.00002663671837943582 J0; max probability refinement difference 0.000023972710567088384; max reciprocity discrepancy 3.608224830031759e-16; max norm discrepancy 2.6756374893466273e-13. Exact sum rule sum_k |v_k|²=g². Finite-time emitted population and mode-specific reciprocal transfer reported below; mean bath energy is conditional on emitted population, not the conserved total. No independent CI/laboratory verification or thermodynamic-limit time-dynamics check. Chosen dispersion/contact coefficients, emitter frequencies, coupling, windows and seeds are investigator choices; p>1 requires tuning. Random control is contact amplitude disorder, not bath disorder. No prime/logarithmic spectrum or novel fundamental physical discovery. Band-edge exponents are conventional physics. No notification.

## Replay (executed JavaScript; Node or compatible JS runtime)

~~~js
function experiment(){
 const pi=Math.PI, g=.15, norm=a=>Math.sqrt(a.reduce((s,x)=>s+x*x,0)), assert=(b,m)=>{if(!b)throw Error(m)};
 let seed=108; function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 const profiles=[["local",[1],0],["difference",[1,-1],1],["curvature",[1,-2,1],2],["power",[1,.5,1/3],0]];
 for(let j=0;j<8;j++)profiles.push(["random"+j,Array.from({length:3},()=>.5+rand()),0]);
 function modes(N,p,raw){const a=raw.map(x=>x/norm(raw)), e=[], v=[];for(let j=0;j<N;j++){let k=2*pi*(j<=N/2?j:j-N)/N, x=0,y=0;for(let l=0;l<a.length;l++){x+=a[l]*Math.cos(l*k);y+=a[l]*Math.sin(l*k)}e.push(1+4*Math.pow(Math.sin(k/2),2*p));v.push(g*Math.hypot(x,y)/Math.sqrt(N))}return {e,v}}
 function slope(x,y){let a=x.reduce((s,v)=>s+v,0)/x.length,b=y.reduce((s,v)=>s+v,0)/y.length;return x.reduce((s,v,i)=>s+(v-a)*(y[i]-b),0)/x.reduce((s,v)=>s+(v-a)**2,0)}
 let rows=[];for(let p=1;p<=3;p++)for(const [name,a,m] of profiles){let N=65536,{e,v}=modes(N,p,a),x=[],y=[];for(const j of [256,384,512,768,1024,1536]){let w=v[0]**2;for(let i=1;i<=j;i++)w+=v[i]**2+v[N-i]**2;x.push(Math.log(e[j]-1));y.push(Math.log(w))}let fit=slope(x,y),exact=(2*m+1)/(2*p),sum=v.reduce((s,z)=>s+z*z,0);assert(Math.abs(sum-g*g)<1e-12,"sum rule");assert(Math.abs(fit-exact)<.012,"edge exponent");rows.push({p,name,fit,exact,sum})}
 function evolve(N,p,a,es,dt,T,initial,target){
  const {e,v}=modes(N,p,a),r=new Float64Array(N+1),im=new Float64Array(N+1);r[initial]=1;const G=norm(v),c=Math.cos(G*dt),s=Math.sin(G*dt),ee=[es,...e],co=ee.map(x=>Math.cos(x*dt/2)),si=ee.map(x=>Math.sin(x*dt/2));
  let maxNorm=0,maxEnergy=0,peak=0;
  function diag(){for(let j=0;j<=N;j++){let z=r[j];r[j]=co[j]*z+si[j]*im[j];im[j]=co[j]*im[j]-si[j]*z}}
  function obs(){let en=0,n=0;for(let j=0;j<=N;j++){let w=r[j]**2+im[j]**2;n+=w;en+=ee[j]*w;if(j)en+=2*v[j-1]*(r[0]*r[j]+im[0]*im[j])}maxNorm=Math.max(maxNorm,Math.abs(n-1));maxEnergy=Math.max(maxEnergy,Math.abs(en-ee[initial]));peak=Math.max(peak,1-r[0]**2-im[0]**2)}
  for(let step=0;step<Math.round(T/dt);step++){diag();let br=0,bi=0;for(let j=0;j<N;j++){br+=v[j]*r[j+1]/G;bi+=v[j]*im[j+1]/G}let rr=r[0],ii=im[0],dr=(c-1)*br+s*ii,di=(c-1)*bi-s*rr;r[0]=c*rr+s*bi;im[0]=c*ii-s*br;for(let j=0;j<N;j++){r[j+1]+=v[j]*dr/G;im[j+1]+=v[j]*di/G}diag();if(step%10===0||step===Math.round(T/dt)-1)obs()}
  let probabilities=Array.from(r,(x,j)=>x*x+im[j]**2);return {p0:probabilities[0],target:probabilities[target],peak,maxNorm,maxEnergy,probabilities};
 }
 let dynamics=[];for(let p=1;p<=3;p++)for(const [name,a] of profiles.filter((_,i)=>i<5))for(let es of [1.05,2]){
   let N=512,{e,v}=modes(N,p,a);let j=1;for(let i=2;i<N/2;i++)if(Math.abs(e[i]-es)<Math.abs(e[j]-es))j=i;let A=evolve(N,p,a,es,.05,30,0,j+1),B=evolve(N,p,a,es,.025,30,0,j+1),R=evolve(N,p,a,es,.025,30,j+1,0);let ref=Math.max(...A.probabilities.map((q,i)=>Math.abs(q-B.probabilities[i]))),rec=Math.abs(B.target-R.target);
   assert(ref<.001,"refine");assert(rec<1e-11,"reciprocity");assert(Math.max(A.maxNorm,B.maxNorm,R.maxNorm)<1e-10,"norm");assert(Math.max(A.maxEnergy,B.maxEnergy,R.maxEnergy)<.001,"energy");
   let emitted=1-B.p0,weighted=0;for(let i=0;i<N;i++)weighted+=B.probabilities[i+1]*e[i];dynamics.push({p,name,es,emitted,meanBathEnergy:weighted/emitted,modeE:e[j],modeEmission:B.target,modeAbsorption:R.target,rec,ref,energy:Math.max(A.maxEnergy,B.maxEnergy,R.maxEnergy),norm:Math.max(A.maxNorm,B.maxNorm,R.maxNorm)})
 }
 return {rows,dynamics}
}
console.log(JSON.stringify(experiment(),null,2))
~~~

## Full measurements

~~~json
{
  "rows": [
    {
      "p": 1,
      "name": "local",
      "fit": 0.4997832703780006,
      "exact": 0.5,
      "sum": 0.022500000000020646
    },
    {
      "p": 1,
      "name": "difference",
      "fit": 1.4990788634860153,
      "exact": 1.5,
      "sum": 0.022500000000000065
    },
    {
      "p": 1,
      "name": "curvature",
      "fit": 2.4982721456900143,
      "exact": 2.5,
      "sum": 0.02249999999999977
    },
    {
      "p": 1,
      "name": "power",
      "fit": 0.4987057804113028,
      "exact": 0.5,
      "sum": 0.022500000000000023
    },
    {
      "p": 1,
      "name": "random0",
      "fit": 0.49843260013141905,
      "exact": 0.5,
      "sum": 0.022500000000000138
    },
    {
      "p": 1,
      "name": "random1",
      "fit": 0.4985284248289346,
      "exact": 0.5,
      "sum": 0.022499999999999878
    },
    {
      "p": 1,
      "name": "random2",
      "fit": 0.49857564097038326,
      "exact": 0.5,
      "sum": 0.02250000000000009
    },
    {
      "p": 1,
      "name": "random3",
      "fit": 0.49859510452463673,
      "exact": 0.5,
      "sum": 0.022500000000000003
    },
    {
      "p": 1,
      "name": "random4",
      "fit": 0.4987571752493596,
      "exact": 0.5,
      "sum": 0.02250000000000026
    },
    {
      "p": 1,
      "name": "random5",
      "fit": 0.4983547634135037,
      "exact": 0.5,
      "sum": 0.022500000000000117
    },
    {
      "p": 1,
      "name": "random6",
      "fit": 0.49863910727590366,
      "exact": 0.5,
      "sum": 0.02249999999999996
    },
    {
      "p": 1,
      "name": "random7",
      "fit": 0.4986796211791794,
      "exact": 0.5,
      "sum": 0.022499999999999853
    },
    {
      "p": 2,
      "name": "local",
      "fit": 0.24989163520642577,
      "exact": 0.25,
      "sum": 0.022500000000020646
    },
    {
      "p": 2,
      "name": "difference",
      "fit": 0.7495394317952716,
      "exact": 0.75,
      "sum": 0.022500000000000065
    },
    {
      "p": 2,
      "name": "curvature",
      "fit": 1.2491360729321046,
      "exact": 1.25,
      "sum": 0.02249999999999977
    },
    {
      "p": 2,
      "name": "power",
      "fit": 0.24935289022302798,
      "exact": 0.25,
      "sum": 0.022500000000000023
    },
    {
      "p": 2,
      "name": "random0",
      "fit": 0.2492163000830736,
      "exact": 0.25,
      "sum": 0.022500000000000138
    },
    {
      "p": 2,
      "name": "random1",
      "fit": 0.24926421243183577,
      "exact": 0.25,
      "sum": 0.022499999999999878
    },
    {
      "p": 2,
      "name": "random2",
      "fit": 0.24928782050256215,
      "exact": 0.25,
      "sum": 0.02250000000000009
    },
    {
      "p": 2,
      "name": "random3",
      "fit": 0.2492975522796899,
      "exact": 0.25,
      "sum": 0.022500000000000003
    },
    {
      "p": 2,
      "name": "random4",
      "fit": 0.2493785876420586,
      "exact": 0.25,
      "sum": 0.02250000000000026
    },
    {
      "p": 2,
      "name": "random5",
      "fit": 0.2491773817241124,
      "exact": 0.25,
      "sum": 0.022500000000000117
    },
    {
      "p": 2,
      "name": "random6",
      "fit": 0.24931955365532535,
      "exact": 0.25,
      "sum": 0.02249999999999996
    },
    {
      "p": 2,
      "name": "random7",
      "fit": 0.24933981060696503,
      "exact": 0.25,
      "sum": 0.022499999999999853
    },
    {
      "p": 3,
      "name": "local",
      "fit": 0.1665944878681372,
      "exact": 0.16666666666666666,
      "sum": 0.022500000000020646
    },
    {
      "p": 3,
      "name": "difference",
      "fit": 0.4996931476738557,
      "exact": 0.5,
      "sum": 0.022500000000000065
    },
    {
      "p": 3,
      "name": "curvature",
      "fit": 0.8327577038267088,
      "exact": 0.8333333333333334,
      "sum": 0.02249999999999977
    },
    {
      "p": 3,
      "name": "power",
      "fit": 0.16623532435591218,
      "exact": 0.16666666666666666,
      "sum": 0.022500000000000023
    },
    {
      "p": 3,
      "name": "random0",
      "fit": 0.16614426421444375,
      "exact": 0.16666666666666666,
      "sum": 0.022500000000000138
    },
    {
      "p": 3,
      "name": "random1",
      "fit": 0.1661762057971784,
      "exact": 0.16666666666666666,
      "sum": 0.022499999999999878
    },
    {
      "p": 3,
      "name": "random2",
      "fit": 0.16619194451932068,
      "exact": 0.16666666666666666,
      "sum": 0.02250000000000009
    },
    {
      "p": 3,
      "name": "random3",
      "fit": 0.16619843237417017,
      "exact": 0.16666666666666666,
      "sum": 0.022500000000000003
    },
    {
      "p": 3,
      "name": "random4",
      "fit": 0.16625245597765714,
      "exact": 0.16666666666666666,
      "sum": 0.02250000000000026
    },
    {
      "p": 3,
      "name": "random5",
      "fit": 0.16611831862807813,
      "exact": 0.16666666666666666,
      "sum": 0.022500000000000117
    },
    {
      "p": 3,
      "name": "random6",
      "fit": 0.16621309996568587,
      "exact": 0.16666666666666666,
      "sum": 0.02249999999999996
    },
    {
      "p": 3,
      "name": "random7",
      "fit": 0.1662266046072551,
      "exact": 0.16666666666666666,
      "sum": 0.022499999999999853
    }
  ],
  "dynamics": [
    {
      "p": 1,
      "name": "local",
      "es": 1.05,
      "emitted": 0.9492003258897225,
      "meanBathEnergy": 1.0626605847069264,
      "modeE": 1.0485957399229429,
      "modeEmission": 0.015248533072809642,
      "modeAbsorption": 0.015248533072809592,
      "rec": 5.0306980803327406e-17,
      "ref": 0.000015283701587064102,
      "energy": 0.00001792738821015938,
      "norm": 2.3026025530725747e-13
    },
    {
      "p": 1,
      "name": "local",
      "es": 2,
      "emitted": 0.542293943939723,
      "meanBathEnergy": 1.9978972473308665,
      "modeE": 1.992923232548565,
      "modeEmission": 0.02702557315049572,
      "modeAbsorption": 0.02702557315049587,
      "rec": 1.491862189340054e-16,
      "ref": 0.000003964054366201175,
      "energy": 0.000009072669252319088,
      "norm": 1.5276668818842154e-13
    },
    {
      "p": 1,
      "name": "difference",
      "es": 1.05,
      "emitted": 0.06772509227184453,
      "meanBathEnergy": 1.3545431022384364,
      "modeE": 1.0485957399229429,
      "modeEmission": 0.0009162880943462522,
      "modeAbsorption": 0.0009162880943462539,
      "rec": 1.734723475976807e-18,
      "ref": 0.00001234102575076168,
      "energy": 0.000023656082855039173,
      "norm": 2.2604140781368187e-13
    },
    {
      "p": 1,
      "name": "difference",
      "es": 2,
      "emitted": 0.32080792880833453,
      "meanBathEnergy": 2.047989714817811,
      "modeE": 1.992923232548565,
      "modeEmission": 0.01621162622389146,
      "modeAbsorption": 0.016211626223891322,
      "rec": 1.3877787807814457e-16,
      "ref": 0.000006841932544854323,
      "energy": 0.000016749483592981562,
      "norm": 1.5543122344752192e-13
    },
    {
      "p": 1,
      "name": "curvature",
      "es": 1.05,
      "emitted": 0.008382691339774206,
      "meanBathEnergy": 2.8260776596434174,
      "modeE": 1.0485957399229429,
      "modeEmission": 0.000015401694912323692,
      "modeAbsorption": 0.000015401694912323716,
      "rec": 2.371692252312041e-20,
      "ref": 0.000007432827372144679,
      "energy": 0.00002663671837943582,
      "norm": 2.347011474057581e-13
    },
    {
      "p": 1,
      "name": "curvature",
      "es": 2,
      "emitted": 0.12591944475629058,
      "meanBathEnergy": 2.1570636000503725,
      "modeE": 1.992923232548565,
      "modeEmission": 0.006048231922000867,
      "modeAbsorption": 0.0060482319220008405,
      "rec": 2.688821387764051e-17,
      "ref": 0.000007924956895943858,
      "energy": 0.000020142124763200542,
      "norm": 1.5298873279334657e-13
    },
    {
      "p": 1,
      "name": "power",
      "es": 1.05,
      "emitted": 0.8265656631349257,
      "meanBathEnergy": 1.0877751361348629,
      "modeE": 1.0485957399229429,
      "modeEmission": 0.00848594220876695,
      "modeAbsorption": 0.00848594220876697,
      "rec": 2.0816681711721685e-17,
      "ref": 0.000008613915534000371,
      "energy": 0.000008984786204369044,
      "norm": 2.2715163083830703e-13
    },
    {
      "p": 1,
      "name": "power",
      "es": 2,
      "emitted": 0.6165412102310726,
      "meanBathEnergy": 1.979139813230887,
      "modeE": 1.992923232548565,
      "modeEmission": 0.02978107943570303,
      "modeAbsorption": 0.029781079435703076,
      "rec": 4.5102810375396984e-17,
      "ref": 0.0000038915419591223355,
      "energy": 0.0000027672943692103047,
      "norm": 1.4788170688007085e-13
    },
    {
      "p": 1,
      "name": "random0",
      "es": 1.05,
      "emitted": 0.8002010817940601,
      "meanBathEnergy": 1.0931241091999166,
      "modeE": 1.0485957399229429,
      "modeEmission": 0.0072638353194628925,
      "modeAbsorption": 0.007263835319462904,
      "rec": 1.1275702593849246e-17,
      "ref": 0.00000923708083219732,
      "energy": 0.000009613539944108851,
      "norm": 2.204902926905561e-13
    },
    {
      "p": 1,
      "name": "random0",
      "es": 2,
      "emitted": 0.561118042364547,
      "meanBathEnergy": 1.9704412242500142,
      "modeE": 1.992923232548565,
      "modeEmission": 0.027064522732180206,
      "modeAbsorption": 0.027064522732180456,
      "rec": 2.498001805406602e-16,
      "ref": 0.000003979667777709306,
      "energy": 0.000003906119991015089,
      "norm": 1.5210055437364645e-13
    },
    {
      "p": 2,
      "name": "local",
      "es": 1.05,
      "emitted": 0.7941996495483689,
      "meanBathEnergy": 1.0749943310268752,
      "modeE": 1.0515242542825902,
      "modeEmission": 0.004003311142043997,
      "modeAbsorption": 0.004003311142043942,
      "rec": 5.4643789493269423e-17,
      "ref": 0.00000370096397406261,
      "energy": 0.00001357222374087641,
      "norm": 2.6756374893466273e-13
    },
    {
      "p": 2,
      "name": "local",
      "es": 2,
      "emitted": 0.4926416182165959,
      "meanBathEnergy": 1.9876911991193593,
      "modeE": 1.9999999999999996,
      "modeEmission": 0.0281697607788889,
      "modeAbsorption": 0.028169760778888674,
      "rec": 2.255140518769849e-16,
      "ref": 0.00000410707753528694,
      "energy": 0.000005962722810615162,
      "norm": 1.8607337892717624e-13
    },
    {
      "p": 2,
      "name": "difference",
      "es": 1.05,
      "emitted": 0.5194076577104247,
      "meanBathEnergy": 1.0963150879281396,
      "modeE": 1.0515242542825902,
      "modeEmission": 0.006425866193209187,
      "modeAbsorption": 0.00642586619320926,
      "rec": 7.28583859910259e-17,
      "ref": 0.000023972710567088384,
      "energy": 0.00001912014508809179,
      "norm": 2.611244553918368e-13
    },
    {
      "p": 2,
      "name": "difference",
      "es": 2,
      "emitted": 0.48972612218900424,
      "meanBathEnergy": 2.012691855364638,
      "modeE": 1.9999999999999996,
      "modeEmission": 0.02850621677918793,
      "modeAbsorption": 0.028506216779188107,
      "rec": 1.7694179454963432e-16,
      "ref": 0.000004748159053713508,
      "energy": 0.000012632290060210494,
      "norm": 1.8451906669270102e-13
    },
    {
      "p": 2,
      "name": "curvature",
      "es": 1.05,
      "emitted": 0.116555039423338,
      "meanBathEnergy": 1.2425239239280126,
      "modeE": 1.0515242542825902,
      "modeEmission": 0.0012548834814237683,
      "modeAbsorption": 0.0012548834814237666,
      "rec": 1.734723475976807e-18,
      "ref": 0.000015121299350995265,
      "energy": 0.000022888901551221252,
      "norm": 2.660094367001875e-13
    },
    {
      "p": 2,
      "name": "curvature",
      "es": 2,
      "emitted": 0.3601639908897679,
      "meanBathEnergy": 2.0381007395538844,
      "modeE": 1.9999999999999996,
      "modeEmission": 0.021014423118713182,
      "modeAbsorption": 0.02101442311871333,
      "rec": 1.491862189340054e-16,
      "ref": 0.00000639065505547709,
      "energy": 0.000016012872005255474,
      "norm": 1.965094753586527e-13
    },
    {
      "p": 2,
      "name": "power",
      "es": 1.05,
      "emitted": 0.6270630010030893,
      "meanBathEnergy": 1.1380605994429573,
      "modeE": 1.0515242542825902,
      "modeEmission": 0.0011056646937435365,
      "modeAbsorption": 0.0011056646937435517,
      "rec": 1.5178830414797062e-17,
      "ref": 0.000007065915607118445,
      "energy": 0.0000054343016853142245,
      "norm": 2.62456723021387e-13
    },
    {
      "p": 2,
      "name": "power",
      "es": 2,
      "emitted": 0.2940480629350103,
      "meanBathEnergy": 1.9490291895989147,
      "modeE": 1.9999999999999996,
      "modeEmission": 0.016093845634373143,
      "modeAbsorption": 0.016093845634373233,
      "rec": 9.020562075079397e-17,
      "ref": 0.0000055055413571425404,
      "energy": 0.000005137811759148292,
      "norm": 1.9895196601282805e-13
    },
    {
      "p": 2,
      "name": "random0",
      "es": 1.05,
      "emitted": 0.6440921508863959,
      "meanBathEnergy": 1.1301533535327521,
      "modeE": 1.0515242542825902,
      "modeEmission": 0.0013731194855816713,
      "modeAbsorption": 0.0013731194855816713,
      "rec": 0,
      "ref": 0.000008301811390998282,
      "energy": 0.000006639696654264782,
      "norm": 2.582378755278114e-13
    },
    {
      "p": 2,
      "name": "random0",
      "es": 2,
      "emitted": 0.15322283172794826,
      "meanBathEnergy": 1.8886555806054321,
      "modeE": 1.9999999999999996,
      "modeEmission": 0.007725693537298367,
      "modeAbsorption": 0.007725693537298381,
      "rec": 1.3877787807814457e-17,
      "ref": 0.000005612008595168305,
      "energy": 0.00000505451464061224,
      "norm": 1.942890293094024e-13
    },
    {
      "p": 3,
      "name": "local",
      "es": 1.05,
      "emitted": 0.5724126842253217,
      "meanBathEnergy": 1.112267421851026,
      "modeE": 1.05027308446382,
      "modeEmission": 0.0017717690958378462,
      "modeAbsorption": 0.0017717690958378106,
      "rec": 3.5561831257524545e-17,
      "ref": 0.00000591585104381398,
      "energy": 0.000011150761522138453,
      "norm": 3.7636560534792807e-14
    },
    {
      "p": 3,
      "name": "local",
      "es": 2,
      "emitted": 0.4449614832715576,
      "meanBathEnergy": 1.9848934816876753,
      "modeE": 1.98801083725081,
      "modeEmission": 0.02832579147700119,
      "modeAbsorption": 0.028325791477000935,
      "rec": 2.5673907444456745e-16,
      "ref": 0.000004310352388126049,
      "energy": 0.000004469666753159629,
      "norm": 2.4447111002245947e-13
    },
    {
      "p": 3,
      "name": "difference",
      "es": 1.05,
      "emitted": 0.8710500025754172,
      "meanBathEnergy": 1.0657196835270955,
      "modeE": 1.05027308446382,
      "modeEmission": 0.008947293773816176,
      "modeAbsorption": 0.008947293773816046,
      "rec": 1.3010426069826053e-16,
      "ref": 0.00001765554093549615,
      "energy": 0.000019057559070390084,
      "norm": 5.140332604014475e-14
    },
    {
      "p": 3,
      "name": "difference",
      "es": 2,
      "emitted": 0.5232727229358063,
      "meanBathEnergy": 2.0026444326779322,
      "modeE": 1.98801083725081,
      "modeEmission": 0.03448579122280127,
      "modeAbsorption": 0.03448579122280163,
      "rec": 3.608224830031759e-16,
      "ref": 0.000004188552037265314,
      "energy": 0.000010406702863008377,
      "norm": 2.5357493882438575e-13
    },
    {
      "p": 3,
      "name": "curvature",
      "es": 1.05,
      "emitted": 0.3799478265261882,
      "meanBathEnergy": 1.1163168054271655,
      "modeE": 1.05027308446382,
      "modeEmission": 0.004524279479930313,
      "modeAbsorption": 0.004524279479930326,
      "rec": 1.3010426069826053e-17,
      "ref": 0.00002281001234871738,
      "energy": 0.000020236773197845892,
      "norm": 6.683542608243442e-14
    },
    {
      "p": 3,
      "name": "curvature",
      "es": 2,
      "emitted": 0.46111941948893365,
      "meanBathEnergy": 2.0180557396454915,
      "modeE": 1.98801083725081,
      "modeEmission": 0.030761378391326605,
      "modeAbsorption": 0.030761378391326488,
      "rec": 1.1796119636642288e-16,
      "ref": 0.0000051331450480196494,
      "energy": 0.000013596891875522488,
      "norm": 2.604583215770617e-13
    },
    {
      "p": 3,
      "name": "power",
      "es": 1.05,
      "emitted": 0.6951930403109997,
      "meanBathEnergy": 1.101793537366746,
      "modeE": 1.05027308446382,
      "modeEmission": 0.0020544727529176244,
      "modeAbsorption": 0.0020544727529175867,
      "rec": 3.7730235602495554e-17,
      "ref": 0.0000054043450173901775,
      "energy": 0.000004127093195860354,
      "norm": 4.1744385725905886e-14
    },
    {
      "p": 3,
      "name": "power",
      "es": 2,
      "emitted": 0.17624927882909824,
      "meanBathEnergy": 1.94809125455016,
      "modeE": 1.98801083725081,
      "modeEmission": 0.010502841492809329,
      "modeAbsorption": 0.01050284149280936,
      "rec": 3.122502256758253e-17,
      "ref": 0.0000049519924424368256,
      "energy": 0.000006226577510926035,
      "norm": 2.531308496145357e-13
    },
    {
      "p": 3,
      "name": "random0",
      "es": 1.05,
      "emitted": 0.6868232345583488,
      "meanBathEnergy": 1.0829769684108101,
      "modeE": 1.05027308446382,
      "modeEmission": 0.0022066600107003764,
      "modeAbsorption": 0.0022066600107003773,
      "rec": 8.673617379884035e-19,
      "ref": 0.000006485480638640517,
      "energy": 0.000005619774211762518,
      "norm": 4.75175454539567e-14
    },
    {
      "p": 3,
      "name": "random0",
      "es": 2,
      "emitted": 0.0635258180250251,
      "meanBathEnergy": 1.8759449862890467,
      "modeE": 1.98801083725081,
      "modeEmission": 0.003112464648207151,
      "modeAbsorption": 0.003112464648207168,
      "rec": 1.734723475976807e-17,
      "ref": 0.0000048486615784604226,
      "energy": 0.000005813750816319185,
      "norm": 2.5224267119483557e-13
    }
  ]
}
~~~

RESUME HERE: edge exponent is set by dispersion order and spatial contact multipole, not conservation. Do not repeat bath threshold sweeps. Next: independently motivated nonlinear mobile geometry and fixed species contacts, test whether feedback selects a dispersion order/contact multipole robustly against detuning, or whether measured spectral behavior remains contingent on preparation; seek actual dimensionful invariant before arithmetic comparison. Manager independent audit outstanding.
