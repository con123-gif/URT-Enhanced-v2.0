# AS103 — reciprocal microscopic emission and absorption, 2026-12-05

Manager handoff / arithmetic spectrum. Scoped finite model: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. P1/G1 remain OPEN. No RH proof, no novelty claim, no notification. Preflight: AS102 2ebdaf79 (weak detector, ordinary Doppler); root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 5f40bad6 (unrelated Cathedral PASS at 262a6e9), shared BOARD.md 38b9a9bd M98 (asks microscopic transition amplitudes at fixed conserved species, not spring traces). Auxiliary archives not exhaustively searched. This independent quantum single-excitation experiment is not a Cathedral native operator or a repeat of the manager harmonic chain trace.

## Physical hypothesis and prediction

Can autonomous reciprocal emission and absorption distinguish intrinsic source frequencies from measured spectral peaks, without prescribed logarithmic or arithmetic frequencies? Use a finite open tight-binding waveguide with two local two-level systems, in its conserved single-excitation sector. H = sum_j epsilon_j |j><j| + sum_(i<j) J_ij (|i><j|+|j><i|), plus source and receiver onsite energies and local real reciprocal couplings. Physical energy unit J0, time unit hbar/J0, dimensionless amplitudes. Emitter energy .35 J0, source coupling .35 J0; receiver energies -.7, .35, 1.1 J0 and couplings .1 or .35 J0. Initial |source>, exactly one excitation; no imposed time-dependent clock or driving. H Hermitian, norm and mean energy conserved. Negative onsite energies are relative to a common carrier energy, which can be shifted by the identity without changing probabilities. Controls: N=32,64; nearest-neighbor uniform, seeded randomized bond strengths with mean one, long-range inverse-square and inverse-cube couplings normalized by the finite sum of d^-p. No prime or zeta input.

For eigenmode n, (E_n-e_d)V_dn = g V_bn follows from the receiver row of H. Thus receiver spectral line amplitudes for source initialization are V_dn V_sn, rather than source autocorrelation line amplitudes |V_sn|^2. Except at exact resonance, the receiver multiplies the local field amplitude by g/(E_n-e_d). This is a calibrated, measurable response identity of the *coupled* system, not a claim of one-way detection or of stationary irreversible emission. The excitation transfer probability is |sum_n V_dn V_sn exp(-iE_n t/hbar)|^2. Independently vary receiver transition energy (e.g. local gate tuning in an engineered resonator array) while holding source/guide fixed. Compare source autocorrelation and receiver transition spectrum; a shift in receiver peaks need not imply shifted microscopic source transitions. Near degeneracies use the unsolved row identity rather than divide by zero.

## Executed experiment

48 coupled configurations plus 8 uncoupled receiver calibrations. Local JS cyclic Jacobi diagonalization with explicit eigenpair and orthogonality residual, 401 time samples per configuration (0..100, step .25), independently evaluate real-space mean H and norm. Smoothed spectral line weights on -3..3 step .02, Gaussian width .075; source measure uses |V_sn|^2, receiver measure uses |V_dn V_sn|^2 (resolved complex transition amplitude power, not population FFT); normalized separately. Source TV compares to no-receiver calibration, receiver TV compares to coupled source. Both controls and time traces use identical initial source preparation and energy .35 J0. Full results below.

~~~json
{
  "cases": 48,
  "maxNorm": 2.708944180085382e-14,
  "maxEnergy": 1.8762769116165146e-14,
  "maxResidual": 1.184382453223165e-14,
  "maxOrth": 2.19824158875781e-14,
  "maxPortResidual": 1.1844691893969639e-14,
  "byCoupling": [
    {
      "g": 0.1,
      "sourceTV": [
        2.3757945751934412e-7,
        0.001140248920754006
      ],
      "receiverTV": [
        0.1992618105076404,
        0.9377797476835706
      ],
      "transfer": [
        0.0003267188292626422,
        0.388618888370947
      ],
      "maxSourceChange": [
        0.0012341912174599276,
        0.17949757356705426
      ],
      "receiverPeakError": [
        2.220446049250313e-16,
        1.0599999999999998
      ]
    },
    {
      "g": 0.35,
      "sourceTV": [
        0.0000029507185345792745,
        0.011316178866302611
      ],
      "receiverTV": [
        0.18837146540512442,
        0.7499944217870949
      ],
      "transfer": [
        0.0018953743462789122,
        0.2212000608290412
      ],
      "maxSourceChange": [
        0.011366521427762288,
        0.43023366492902243
      ],
      "receiverPeakError": [
        2.220446049250313e-16,
        1.1199999999999999
      ]
    }
  ],
  "byDetuning": [
    {
      "ed": -0.7,
      "sourcePeak": [
        0.30000000000000027,
        0.56
      ],
      "receiverPeak": [
        -0.7199999999999998,
        0.41999999999999993
      ],
      "maxTransfer": [
        0.0003267188292626422,
        0.015142506848498868
      ]
    },
    {
      "ed": 0.35,
      "sourcePeak": [
        0.30000000000000027,
        0.56
      ],
      "receiverPeak": [
        0.26000000000000023,
        0.48
      ],
      "maxTransfer": [
        0.013659720644285174,
        0.388618888370947
      ]
    },
    {
      "ed": 1.1,
      "sourcePeak": [
        0.30000000000000027,
        0.56
      ],
      "receiverPeak": [
        0.20000000000000018,
        1.3399999999999999
      ],
      "maxTransfer": [
        0.0003786898933347356,
        0.034570452681002506
      ]
    }
  ]
}
~~~

Interpretation: receiver-dependent line weighting and reciprocal backreaction must be separated. No unique arithmetic signature follows from excitation and energy conservation or a reciprocal measurement. No spectral fitting to zeta zeros performed. Neither a logarithmic time law nor universal critical threshold was discovered. These are conventional unitary transition dynamics, not evidence of a new fundamental law.

Limitations: finite 1D effective single-band/one-excitation Hamiltonian, investigator-selected couplings and energies, one random bond preparation per size, long-range power controls not strictly finite-speed local, no continuum radiation or thermal detector, finite time and smoothing resolution, no independent CI or laboratory validation. Exact dynamics evaluated by diagonalization rather than an independent integrator; residual/norm/energy are checks, not experimental verification. Smoothed source and detector measures intentionally differ in physical meaning. Finite guide reflections and recurrences matter; no claim of asymptotic transfer efficiency. No fitted values. Next: derive selection rules for actual multi-excitation interacting transitions at fixed charge, rather than repeated passive detector spectra; compare interaction-generated line shifts against independent single-particle calibration.

## Replay
Save as as103.js, run node as103.js. All assertions were executed locally in the JS tool. Output includes full rows.

~~~javascript
function experiment(){
  let state=1031205;const rand=()=>((state=(Math.imul(state,1664525)+1013904223)>>>0)/4294967296);
  const max=a=>Math.max(...a), sum=a=>a.reduce((s,x)=>s+x,0);
  function diag(H){
    const n=H.length,A=H.map(a=>a.slice()),V=H.map((a,i)=>a.map((_,j)=>+(i===j)));
    let sweep=0;
    for(;sweep<60;sweep++){
      let off=0;
      for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){
        let b=A[p][q];off=Math.max(off,Math.abs(b));if(Math.abs(b)<1e-14)continue;
        let tau=(A[q][q]-A[p][p])/(2*b),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;
        let x=A[p][p],y=A[q][q];A[p][p]=x-t*b;A[q][q]=y+t*b;A[p][q]=A[q][p]=0;
        for(let k=0;k<n;k++){
          if(k!==p&&k!==q){let u=A[k][p],v=A[k][q];A[k][p]=A[p][k]=c*u-s*v;A[k][q]=A[q][k]=s*u+c*v;}
          let u=V[k][p],v=V[k][q];V[k][p]=c*u-s*v;V[k][q]=s*u+c*v;
        }
      }
      if(off<1e-12)break;
    }
    const E=A.map((a,i)=>a[i]);let residual=0,orth=0;
    for(let i=0;i<n;i++)for(let j=0;j<n;j++){
      let r=0,o=0;for(let k=0;k<n;k++){r+=H[i][k]*V[k][j];o+=V[k][i]*V[k][j];}
      residual=Math.max(residual,Math.abs(r-V[i][j]*E[j]));orth=Math.max(orth,Math.abs(o-(i===j?1:0)));
    }
    if(residual>1e-10||orth>1e-10||sweep>=60)throw Error("diagonalization");
    return {E,V,residual,orth};
  }
  const grid=Array.from({length:301},(_,i)=>-3+i*.02);
  function smooth(E,w){let y=grid.map(x=>sum(E.map((e,j)=>w[j]*Math.exp(-.5*((x-e)/.075)**2))));let z=sum(y);return z?y.map(a=>a/z):y;}
  const peak=y=>grid[y.indexOf(max(y))];
  const tv=(a,b)=>sum(a.map((x,i)=>Math.abs(x-b[i])))/2;
  const rows=[];
  for(const N of [32,64])for(const name of ["nearest","power2","power3","random"]){
    let H=Array.from({length:N+2},()=>Array(N+2).fill(0)),src=N,det=N+1,a=Math.floor(N/4),b=Math.floor(3*N/4);
    let random=Array.from({length:N-1},()=>.5+rand()),mean=sum(random)/random.length;
    let p=name==="power2"?2:name==="power3"?3:0, norm=p?sum(Array.from({length:N-1},(_,i)=>1/(i+1)**p)):1;
    for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){let d=j-i,h=p?-1/(norm*d**p):d===1?-(name==="random"?random[i]/mean:1):0;H[i][j]=H[j][i]=h;}
    H[src][src]=.35;H[src][a]=H[a][src]=.35;
    let base=diag(H),baseS=smooth(base.E,base.V[src].map(x=>x*x));
    for(const g of [.1,.35])for(const ed of [-.7,.35,1.1]){
      H[det][det]=ed;H[det][b]=H[b][det]=g;
      let {E,V,residual,orth}=diag(H),ws=V[src].map(x=>x*x),wd=V[src].map((x,i)=>(x*V[det][i])**2),ss=smooth(E,ws),ds=smooth(E,wd);
      let relation=max(E.map((e,i)=>Math.abs((e-ed)*V[det][i]-g*V[b][i])));
      let maxNorm=0,maxEnergy=0,maxTransfer=0,maxSourceChange=0,early=0,late=0;
      for(let k=0;k<=400;k++){
        let t=k*.25,c=E.map((e,i)=>Math.cos(e*t)*V[src][i]),s=E.map((e,i)=>-Math.sin(e*t)*V[src][i]);
        let r=V.map(v=>sum(v.map((x,i)=>x*c[i]))),im=V.map(v=>sum(v.map((x,i)=>x*s[i])));
        let P=r.map((x,i)=>x*x+im[i]*im[i]);maxNorm=Math.max(maxNorm,Math.abs(sum(P)-1));
        let en=0;for(let i=0;i<H.length;i++)for(let j=0;j<H.length;j++)en+=H[i][j]*(r[i]*r[j]+im[i]*im[j]);
        maxEnergy=Math.max(maxEnergy,Math.abs(en-.35));maxTransfer=Math.max(maxTransfer,P[det]);
        if(t<=(b-a)/4)early=Math.max(early,P[det]);if(t>=50)late=Math.max(late,P[det]);
        let br=sum(base.E.map((e,i)=>base.V[src][i]**2*Math.cos(e*t))),bi=sum(base.E.map((e,i)=>base.V[src][i]**2*Math.sin(e*t)));
        maxSourceChange=Math.max(maxSourceChange,Math.abs(P[src]-br*br-bi*bi));
      }
      if(maxNorm>1e-10||maxEnergy>1e-10||relation>1e-10)throw Error("conservation or calibrated port");
      rows.push({N,name,g,ed,sourcePeak:peak(ss),receiverPeak:peak(ds),sourceTV:tv(ss,baseS),receiverTV:tv(ss,ds),maxTransfer,early,late,maxSourceChange,maxNorm,maxEnergy,relation,residual,orth});
    }
  }
  const range=(rs,key)=>[Math.min(...rs.map(r=>r[key])),max(rs.map(r=>r[key]))];
  return {rows,summary:{cases:rows.length,maxNorm:max(rows.map(r=>r.maxNorm)),maxEnergy:max(rows.map(r=>r.maxEnergy)),maxResidual:max(rows.map(r=>r.residual)),maxOrth:max(rows.map(r=>r.orth)),maxPortResidual:max(rows.map(r=>r.relation)),byCoupling:[.1,.35].map(g=>{let rs=rows.filter(r=>r.g===g);return {g,sourceTV:range(rs,"sourceTV"),receiverTV:range(rs,"receiverTV"),transfer:range(rs,"maxTransfer"),maxSourceChange:range(rs,"maxSourceChange"),receiverPeakError:range(rs.map(r=>({...r,err:Math.abs(r.receiverPeak-r.ed)})),"err")}}),byDetuning:[-.7,.35,1.1].map(ed=>{let rs=rows.filter(r=>r.ed===ed);return {ed,sourcePeak:range(rs,"sourcePeak"),receiverPeak:range(rs,"receiverPeak"),maxTransfer:range(rs,"maxTransfer")}})}};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Full measurements
~~~json
[
  {
    "N": 32,
    "name": "nearest",
    "g": 0.1,
    "ed": -0.7,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": -0.6800000000000002,
    "sourceTV": 0.00031138865611479456,
    "receiverTV": 0.8506106156894893,
    "maxTransfer": 0.002447075545572072,
    "early": 2.9139724121674286e-14,
    "late": 0.002447075545572072,
    "maxSourceChange": 0.006920856182834778,
    "maxNorm": 8.215650382226158e-15,
    "maxEnergy": 3.552713678800501e-15,
    "relation": 7.002211310780382e-15,
    "residual": 7.001777629911388e-15,
    "orth": 8.43769498715119e-15
  },
  {
    "N": 32,
    "name": "nearest",
    "g": 0.1,
    "ed": 0.35,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 0.33999999999999986,
    "sourceTV": 0.001140248920754006,
    "receiverTV": 0.1992618105076404,
    "maxTransfer": 0.04333318110402966,
    "early": 2.969268113367754e-14,
    "late": 0.02322699214257771,
    "maxSourceChange": 0.08884427090115443,
    "maxNorm": 7.327471962526033e-15,
    "maxEnergy": 3.219646771412954e-15,
    "relation": 2.8687989483966447e-15,
    "residual": 8.201772594418344e-15,
    "orth": 9.103828801926284e-15
  },
  {
    "N": 32,
    "name": "nearest",
    "g": 0.1,
    "ed": 1.1,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 1.1399999999999997,
    "sourceTV": 0.000433216027930436,
    "receiverTV": 0.8094524943604756,
    "maxTransfer": 0.0033410950053949767,
    "early": 2.833064841410182e-14,
    "late": 0.0033410950053949767,
    "maxSourceChange": 0.012227352478771214,
    "maxNorm": 6.439293542825908e-15,
    "maxEnergy": 3.497202527569243e-15,
    "relation": 5.054984208996416e-15,
    "residual": 7.716050021144838e-15,
    "orth": 8.43769498715119e-15
  },
  {
    "N": 32,
    "name": "nearest",
    "g": 0.35,
    "ed": -0.7,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": -0.6600000000000001,
    "sourceTV": 0.0036458440829165223,
    "receiverTV": 0.6047565846913197,
    "maxTransfer": 0.012746652429770978,
    "early": 3.534126913406609e-13,
    "late": 0.007352308313382076,
    "maxSourceChange": 0.06715358025339284,
    "maxNorm": 4.6629367034256575e-15,
    "maxEnergy": 2.942091015256665e-15,
    "relation": 6.675215935558754e-15,
    "residual": 7.105427357601002e-15,
    "orth": 1.021405182655144e-14
  },
  {
    "N": 32,
    "name": "nearest",
    "g": 0.35,
    "ed": 0.35,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 0.3599999999999999,
    "sourceTV": 0.011316178866302611,
    "receiverTV": 0.18837146540512442,
    "maxTransfer": 0.16491066175776403,
    "early": 3.600747141475979e-13,
    "late": 0.16491066175776403,
    "maxSourceChange": 0.25646910674379664,
    "maxNorm": 1.2878587085651816e-14,
    "maxEnergy": 7.105427357601002e-15,
    "relation": 3.74873743158588e-15,
    "residual": 7.230327447871332e-15,
    "orth": 7.993605777301127e-15
  },
  {
    "N": 32,
    "name": "nearest",
    "g": 0.35,
    "ed": 1.1,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 1.2199999999999998,
    "sourceTV": 0.00494179032452332,
    "receiverTV": 0.5729160726830677,
    "maxTransfer": 0.01945122989249535,
    "early": 3.4365620683089683e-13,
    "late": 0.018027135546268898,
    "maxSourceChange": 0.12664485775044215,
    "maxNorm": 9.103828801926284e-15,
    "maxEnergy": 4.274358644806853e-15,
    "relation": 4.433953204596719e-15,
    "residual": 7.827072323607354e-15,
    "orth": 7.327471962526033e-15
  },
  {
    "N": 32,
    "name": "power2",
    "g": 0.1,
    "ed": -0.7,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": -0.6400000000000001,
    "sourceTV": 0.0001141341494663924,
    "receiverTV": 0.6732838413166036,
    "maxTransfer": 0.002436051683492438,
    "early": 3.2490320284050306e-8,
    "late": 0.0015696804950222946,
    "maxSourceChange": 0.005507030424384593,
    "maxNorm": 9.547918011776346e-15,
    "maxEnergy": 7.66053886991358e-15,
    "relation": 8.44289915757912e-15,
    "residual": 8.443766519317109e-15,
    "orth": 9.769962616701378e-15
  },
  {
    "N": 32,
    "name": "power2",
    "g": 0.1,
    "ed": 0.35,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 0.3599999999999999,
    "sourceTV": 0.0001368476478124691,
    "receiverTV": 0.4619762326097042,
    "maxTransfer": 0.18357593988409326,
    "early": 6.363952040741889e-9,
    "late": 0.18357593988409326,
    "maxSourceChange": 0.07933450369759132,
    "maxNorm": 1.1102230246251565e-14,
    "maxEnergy": 3.941291737419306e-15,
    "relation": 5.114832168917616e-15,
    "residual": 6.175615574477433e-15,
    "orth": 9.103828801926284e-15
  },
  {
    "N": 32,
    "name": "power2",
    "g": 0.1,
    "ed": 1.1,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 0.94,
    "sourceTV": 0.00005136704558909434,
    "receiverTV": 0.376161134352806,
    "maxTransfer": 0.00400990625913007,
    "early": 5.6570972212627655e-9,
    "late": 0.00400990625913007,
    "maxSourceChange": 0.00781495129062966,
    "maxNorm": 9.325873406851315e-15,
    "maxEnergy": 4.9960036108132044e-15,
    "relation": 6.852157730108388e-15,
    "residual": 6.850423006632411e-15,
    "orth": 8.659739592076221e-15
  },
  {
    "N": 32,
    "name": "power2",
    "g": 0.35,
    "ed": -0.7,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 0.3599999999999999,
    "sourceTV": 0.0012066372800230507,
    "receiverTV": 0.38250814709659214,
    "maxTransfer": 0.015142506848498868,
    "early": 3.934482574661404e-7,
    "late": 0.013106196894341133,
    "maxSourceChange": 0.05424891898960975,
    "maxNorm": 1.021405182655144e-14,
    "maxEnergy": 6.772360450213455e-15,
    "relation": 3.344546861683284e-15,
    "residual": 5.6066262743570405e-15,
    "orth": 7.993605777301127e-15
  },
  {
    "N": 32,
    "name": "power2",
    "g": 0.35,
    "ed": 0.35,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 0.28000000000000025,
    "sourceTV": 0.0014287289996455096,
    "receiverTV": 0.2709853624949102,
    "maxTransfer": 0.14998113702330246,
    "early": 7.393611408713917e-8,
    "late": 0.13028587339646167,
    "maxSourceChange": 0.18518898560444702,
    "maxNorm": 1.021405182655144e-14,
    "maxEnergy": 6.6058269965196814e-15,
    "relation": 2.9559688030644793e-15,
    "residual": 5.502542865798432e-15,
    "orth": 7.993605777301127e-15
  },
  {
    "N": 32,
    "name": "power2",
    "g": 0.35,
    "ed": 1.1,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 0.3599999999999999,
    "sourceTV": 0.0006248204411514778,
    "receiverTV": 0.24585153156730788,
    "maxTransfer": 0.020325277106900696,
    "early": 6.271052004877593e-8,
    "late": 0.020325277106900696,
    "maxSourceChange": 0.08593445591060314,
    "maxNorm": 1.0436096431476471e-14,
    "maxEnergy": 8.326672684688674e-15,
    "relation": 8.430756093247282e-15,
    "residual": 8.427286646295329e-15,
    "orth": 8.659739592076221e-15
  },
  {
    "N": 32,
    "name": "power3",
    "g": 0.1,
    "ed": -0.7,
    "sourcePeak": 0.3599999999999999,
    "receiverPeak": 0.3599999999999999,
    "sourceTV": 0.00023725553761704487,
    "receiverTV": 0.4197698103099507,
    "maxTransfer": 0.0015259494480516487,
    "early": 1.2903036975791154e-10,
    "late": 0.0015259494480516487,
    "maxSourceChange": 0.007529389006010923,
    "maxNorm": 1.3988810110276972e-14,
    "maxEnergy": 1.504352198367087e-14,
    "relation": 8.815864704914134e-15,
    "residual": 9.658940314238862e-15,
    "orth": 7.549516567451064e-15
  },
  {
    "N": 32,
    "name": "power3",
    "g": 0.1,
    "ed": 0.35,
    "sourcePeak": 0.3599999999999999,
    "receiverPeak": 0.3599999999999999,
    "sourceTV": 0.0006612990993821813,
    "receiverTV": 0.33300259117001624,
    "maxTransfer": 0.388618888370947,
    "early": 3.3492052597671365e-11,
    "late": 0.388618888370947,
    "maxSourceChange": 0.17949757356705426,
    "maxNorm": 1.4210854715202004e-14,
    "maxEnergy": 7.549516567451064e-15,
    "relation": 3.4208746946262636e-15,
    "residual": 7.624109676918067e-15,
    "orth": 1.021405182655144e-14
  },
  {
    "N": 32,
    "name": "power3",
    "g": 0.1,
    "ed": 1.1,
    "sourcePeak": 0.3599999999999999,
    "receiverPeak": 1.08,
    "sourceTV": 0.0002434890557074534,
    "receiverTV": 0.864617549890844,
    "maxTransfer": 0.018257875173062686,
    "early": 2.4333057500106864e-11,
    "late": 0.018257875173062686,
    "maxSourceChange": 0.015854378976102413,
    "maxNorm": 1.5987211554602254e-14,
    "maxEnergy": 1.3156142841808105e-14,
    "relation": 7.577272143066693e-15,
    "residual": 8.566064524373473e-15,
    "orth": 9.103828801926284e-15
  },
  {
    "N": 32,
    "name": "power3",
    "g": 0.35,
    "ed": -0.7,
    "sourcePeak": 0.3599999999999999,
    "receiverPeak": 0.3799999999999999,
    "sourceTV": 0.0026932070364379464,
    "receiverTV": 0.3599782513935086,
    "maxTransfer": 0.013648764119828963,
    "early": 1.4502065374584017e-9,
    "late": 0.013181784088093538,
    "maxSourceChange": 0.08863009951501835,
    "maxNorm": 1.3322676295501878e-14,
    "maxEnergy": 4.829470157119431e-15,
    "relation": 4.343747583845925e-15,
    "residual": 5.9674487573602164e-15,
    "orth": 9.103828801926284e-15
  },
  {
    "N": 32,
    "name": "power3",
    "g": 0.35,
    "ed": 0.35,
    "sourcePeak": 0.3599999999999999,
    "receiverPeak": 0.30000000000000027,
    "sourceTV": 0.006524670494161173,
    "receiverTV": 0.24783069376423733,
    "maxTransfer": 0.2212000608290412,
    "early": 3.8892604470383675e-10,
    "late": 0.15804179006775554,
    "maxSourceChange": 0.43023366492902243,
    "maxNorm": 1.3766765505351941e-14,
    "maxEnergy": 6.494804694057166e-15,
    "relation": 5.8494875609937935e-15,
    "residual": 6.0750016128707784e-15,
    "orth": 8.215650382226158e-15
  },
  {
    "N": 32,
    "name": "power3",
    "g": 0.35,
    "ed": 1.1,
    "sourcePeak": 0.3599999999999999,
    "receiverPeak": 0.3599999999999999,
    "sourceTV": 0.0028501732388376685,
    "receiverTV": 0.33680578887499485,
    "maxTransfer": 0.034570452681002506,
    "early": 2.656810677616428e-10,
    "late": 0.034570452681002506,
    "maxSourceChange": 0.1450987483240835,
    "maxNorm": 1.6431300764452317e-14,
    "maxEnergy": 8.271161533457416e-15,
    "relation": 3.3514857555871913e-15,
    "residual": 8.35095881335235e-15,
    "orth": 8.659739592076221e-15
  },
  {
    "N": 32,
    "name": "random",
    "g": 0.1,
    "ed": -0.7,
    "sourcePeak": 0.3599999999999999,
    "receiverPeak": -0.6400000000000001,
    "sourceTV": 0.0000762089943833408,
    "receiverTV": 0.678652244847117,
    "maxTransfer": 0.0003536789080841262,
    "early": 1.0538921353869998e-15,
    "late": 0.0002886566902078111,
    "maxSourceChange": 0.001437001515112557,
    "maxNorm": 8.659739592076221e-15,
    "maxEnergy": 5.162537064506978e-15,
    "relation": 4.100886297209172e-15,
    "residual": 8.604228440844963e-15,
    "orth": 8.659739592076221e-15
  },
  {
    "N": 32,
    "name": "random",
    "g": 0.1,
    "ed": 0.35,
    "sourcePeak": 0.3599999999999999,
    "receiverPeak": 0.3599999999999999,
    "sourceTV": 0.0002510679372662693,
    "receiverTV": 0.27635498323338287,
    "maxTransfer": 0.0260469790894858,
    "early": 1.0737294055960975e-15,
    "late": 0.0260469790894858,
    "maxSourceChange": 0.03727462065266812,
    "maxNorm": 7.105427357601002e-15,
    "maxEnergy": 4.773959005888173e-15,
    "relation": 7.282260731933388e-15,
    "residual": 7.282206521824763e-15,
    "orth": 9.547918011776346e-15
  },
  {
    "N": 32,
    "name": "random",
    "g": 0.1,
    "ed": 1.1,
    "sourcePeak": 0.3599999999999999,
    "receiverPeak": 1.12,
    "sourceTV": 0.00009702372812613817,
    "receiverTV": 0.9377797476835706,
    "maxTransfer": 0.009461056038969112,
    "early": 1.024766218593878e-15,
    "late": 0.009461056038969112,
    "maxSourceChange": 0.007552117495437672,
    "maxNorm": 4.884981308350689e-15,
    "maxEnergy": 3.83026943495679e-15,
    "relation": 7.240735788727193e-15,
    "residual": 7.24247051220317e-15,
    "orth": 7.771561172376096e-15
  },
  {
    "N": 32,
    "name": "random",
    "g": 0.35,
    "ed": -0.7,
    "sourcePeak": 0.3599999999999999,
    "receiverPeak": -0.6400000000000001,
    "sourceTV": 0.0008826577582019216,
    "receiverTV": 0.6973551801406896,
    "maxTransfer": 0.00677402926424305,
    "early": 1.277916847226722e-14,
    "late": 0.0059436611807372995,
    "maxSourceChange": 0.02220411095810032,
    "maxNorm": 6.217248937900877e-15,
    "maxEnergy": 4.9960036108132044e-15,
    "relation": 7.226858000919378e-15,
    "residual": 7.216449660063518e-15,
    "orth": 8.659739592076221e-15
  },
  {
    "N": 32,
    "name": "random",
    "g": 0.35,
    "ed": 0.35,
    "sourcePeak": 0.3599999999999999,
    "receiverPeak": 0.41999999999999993,
    "sourceTV": 0.002407454982291603,
    "receiverTV": 0.3691981387387422,
    "maxTransfer": 0.21994277951874155,
    "early": 1.3018092393463762e-14,
    "late": 0.21994277951874155,
    "maxSourceChange": 0.3292875121141116,
    "maxNorm": 9.547918011776346e-15,
    "maxEnergy": 3.497202527569243e-15,
    "relation": 4.701100619897147e-15,
    "residual": 8.214891440705419e-15,
    "orth": 9.103828801926284e-15
  },
  {
    "N": 32,
    "name": "random",
    "g": 0.35,
    "ed": 1.1,
    "sourcePeak": 0.3599999999999999,
    "receiverPeak": 1.12,
    "sourceTV": 0.001060915627937253,
    "receiverTV": 0.7499944217870949,
    "maxTransfer": 0.010205934148352445,
    "early": 1.2428039126384646e-14,
    "late": 0.010205934148352445,
    "maxSourceChange": 0.033426699185791754,
    "maxNorm": 6.439293542825908e-15,
    "maxEnergy": 4.218847493575595e-15,
    "relation": 4.75249180287296e-15,
    "residual": 7.494005416219807e-15,
    "orth": 7.105427357601002e-15
  },
  {
    "N": 64,
    "name": "nearest",
    "g": 0.1,
    "ed": -0.7,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": -0.6999999999999997,
    "sourceTV": 0.000019035206535114308,
    "receiverTV": 0.9267267725830973,
    "maxTransfer": 0.0021875061732354165,
    "early": 1.0089774490894235e-20,
    "late": 0.0021875061732354165,
    "maxSourceChange": 0.0039269667893134935,
    "maxNorm": 2.708944180085382e-14,
    "maxEnergy": 1.0325074129013956e-14,
    "relation": 5.495603971894525e-15,
    "residual": 8.659739592076221e-15,
    "orth": 1.509903313490213e-14
  },
  {
    "N": 64,
    "name": "nearest",
    "g": 0.1,
    "ed": 0.35,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 0.3200000000000003,
    "sourceTV": 0.0000495885165986795,
    "receiverTV": 0.24836145403029306,
    "maxTransfer": 0.04632497665710115,
    "early": 1.0326492373815293e-20,
    "late": 0.04632497665710115,
    "maxSourceChange": 0.06805200531650168,
    "maxNorm": 1.9761969838327786e-14,
    "maxEnergy": 9.603429163007604e-15,
    "relation": 2.1354445989274495e-15,
    "residual": 7.903400156550333e-15,
    "orth": 1.7985612998927536e-14
  },
  {
    "N": 64,
    "name": "nearest",
    "g": 0.1,
    "ed": 1.1,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 1.0600000000000005,
    "sourceTV": 0.000021674598457107874,
    "receiverTV": 0.7049281768732635,
    "maxTransfer": 0.00337258879855863,
    "early": 9.70919734955418e-21,
    "late": 0.00337258879855863,
    "maxSourceChange": 0.004259762921099454,
    "maxNorm": 2.2870594307278225e-14,
    "maxEnergy": 8.93729534823251e-15,
    "relation": 7.626061240828541e-15,
    "residual": 7.625844400394044e-15,
    "orth": 1.709743457922741e-14
  },
  {
    "N": 64,
    "name": "nearest",
    "g": 0.35,
    "ed": -0.7,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": -0.6999999999999997,
    "sourceTV": 0.00022354533657770447,
    "receiverTV": 0.5187956142559975,
    "maxTransfer": 0.010091516320516402,
    "early": 1.2209918503282196e-19,
    "late": 0.010076796156810982,
    "maxSourceChange": 0.042633110701962476,
    "maxNorm": 1.6209256159527285e-14,
    "maxEnergy": 8.493206138382448e-15,
    "relation": 7.653599976009673e-15,
    "residual": 7.66053886991358e-15,
    "orth": 1.6209256159527285e-14
  },
  {
    "N": 64,
    "name": "nearest",
    "g": 0.35,
    "ed": 0.35,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 0.3599999999999999,
    "sourceTV": 0.0005241913148264716,
    "receiverTV": 0.19786690719915428,
    "maxTransfer": 0.14557948304556492,
    "early": 1.2493451978900088e-19,
    "late": 0.14310022894948624,
    "maxSourceChange": 0.28334366402829675,
    "maxNorm": 2.4424906541753444e-14,
    "maxEnergy": 9.547918011776346e-15,
    "relation": 3.462508058049707e-15,
    "residual": 6.3976601794024646e-15,
    "orth": 1.4654943925052066e-14
  },
  {
    "N": 64,
    "name": "nearest",
    "g": 0.35,
    "ed": 1.1,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 1.04,
    "sourceTV": 0.00025416864055206157,
    "receiverTV": 0.47971828120781446,
    "maxTransfer": 0.019409113705012755,
    "early": 1.175382285588381e-19,
    "late": 0.019409113705012755,
    "maxSourceChange": 0.03796563117498698,
    "maxNorm": 2.0650148258027912e-14,
    "maxEnergy": 9.71445146547012e-15,
    "relation": 3.4208746946262636e-15,
    "residual": 7.799316747991725e-15,
    "orth": 1.5987211554602254e-14
  },
  {
    "N": 64,
    "name": "power2",
    "g": 0.1,
    "ed": -0.7,
    "sourcePeak": 0.30000000000000027,
    "receiverPeak": -0.6600000000000001,
    "sourceTV": 9.491595480096003e-7,
    "receiverTV": 0.7354476128620387,
    "maxTransfer": 0.0017813256140063972,
    "early": 7.407138229505661e-9,
    "late": 0.001561273267473701,
    "maxSourceChange": 0.002066368091029434,
    "maxNorm": 2.4424906541753444e-14,
    "maxEnergy": 1.0880185641326534e-14,
    "relation": 9.360784716805348e-15,
    "residual": 9.360893137022597e-15,
    "orth": 1.865174681370263e-14
  },
  {
    "N": 64,
    "name": "power2",
    "g": 0.1,
    "ed": 0.35,
    "sourcePeak": 0.30000000000000027,
    "receiverPeak": 0.33999999999999986,
    "sourceTV": 3.8274764509111427e-7,
    "receiverTV": 0.4271660212036569,
    "maxTransfer": 0.0975067511818218,
    "early": 3.5870902171873866e-9,
    "late": 0.0975067511818218,
    "maxSourceChange": 0.01884772326462157,
    "maxNorm": 2.19824158875781e-14,
    "maxEnergy": 9.325873406851315e-15,
    "relation": 3.9968028886505635e-15,
    "residual": 6.925016116099414e-15,
    "orth": 1.9095836023552692e-14
  },
  {
    "N": 64,
    "name": "power2",
    "g": 0.1,
    "ed": 1.1,
    "sourcePeak": 0.30000000000000027,
    "receiverPeak": 0.94,
    "sourceTV": 2.3757945751934412e-7,
    "receiverTV": 0.40629178835710206,
    "maxTransfer": 0.0008729080469842537,
    "early": 1.1200778703634122e-9,
    "late": 0.0008729080469842537,
    "maxSourceChange": 0.002592280303455395,
    "maxNorm": 2.375877272697835e-14,
    "maxEnergy": 1.404432126150823e-14,
    "relation": 8.20285679659083e-15,
    "residual": 8.659739592076221e-15,
    "orth": 2.1094237467877974e-14
  },
  {
    "N": 64,
    "name": "power2",
    "g": 0.35,
    "ed": -0.7,
    "sourcePeak": 0.30000000000000027,
    "receiverPeak": 0.28000000000000025,
    "sourceTV": 0.00001076725772998777,
    "receiverTV": 0.4695492547963214,
    "maxTransfer": 0.00775339190650027,
    "early": 8.679246169708403e-8,
    "late": 0.00535928537413108,
    "maxSourceChange": 0.020667231261494057,
    "maxNorm": 2.531308496145357e-14,
    "maxEnergy": 1.2323475573339238e-14,
    "relation": 6.807054919732991e-15,
    "residual": 9.18709552877317e-15,
    "orth": 1.9095836023552692e-14
  },
  {
    "N": 64,
    "name": "power2",
    "g": 0.35,
    "ed": 0.35,
    "sourcePeak": 0.30000000000000027,
    "receiverPeak": 0.26000000000000023,
    "sourceTV": 0.000004674088463808673,
    "receiverTV": 0.22737205768818128,
    "maxTransfer": 0.13355620925713774,
    "early": 3.5924609637894865e-8,
    "late": 0.11127801583443579,
    "maxSourceChange": 0.1905982232712567,
    "maxNorm": 2.55351295663786e-14,
    "maxEnergy": 1.5765166949677223e-14,
    "relation": 5.800915303666443e-15,
    "residual": 8.125444761475364e-15,
    "orth": 1.7319479184152442e-14
  },
  {
    "N": 64,
    "name": "power2",
    "g": 0.35,
    "ed": 1.1,
    "sourcePeak": 0.30000000000000027,
    "receiverPeak": 0.33999999999999986,
    "sourceTV": 0.0000029507185345792745,
    "receiverTV": 0.20892868826421993,
    "maxTransfer": 0.009486528600487475,
    "early": 1.495195892717011e-8,
    "late": 0.007938944150423375,
    "maxSourceChange": 0.02794874758452106,
    "maxNorm": 2.398081733190338e-14,
    "maxEnergy": 1.1823875212257917e-14,
    "relation": 8.125444761475364e-15,
    "residual": 8.749945212827015e-15,
    "orth": 2.19824158875781e-14
  },
  {
    "N": 64,
    "name": "power3",
    "g": 0.1,
    "ed": -0.7,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": -0.6999999999999997,
    "sourceTV": 0.000004359821418669876,
    "receiverTV": 0.9105276886455466,
    "maxTransfer": 0.003179640010555781,
    "early": 7.616442980343827e-12,
    "late": 0.003179640010555781,
    "maxSourceChange": 0.0057698225232605815,
    "maxNorm": 2.708944180085382e-14,
    "maxEnergy": 1.4155343563970746e-14,
    "relation": 7.346553920761778e-15,
    "residual": 7.34568655902379e-15,
    "orth": 1.8207657603852567e-14
  },
  {
    "N": 64,
    "name": "power3",
    "g": 0.1,
    "ed": 0.35,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 0.3599999999999999,
    "sourceTV": 0.000005932224403007035,
    "receiverTV": 0.3365235310488702,
    "maxTransfer": 0.10106299951327664,
    "early": 4.564552958625581e-12,
    "late": 0.10106299951327664,
    "maxSourceChange": 0.03017540827717853,
    "maxNorm": 2.4424906541753444e-14,
    "maxEnergy": 1.404432126150823e-14,
    "relation": 7.192163531399842e-15,
    "residual": 7.195632978351796e-15,
    "orth": 1.7541523789077473e-14
  },
  {
    "N": 64,
    "name": "power3",
    "g": 0.1,
    "ed": 1.1,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 1.0999999999999996,
    "sourceTV": 0.0000024466216515583797,
    "receiverTV": 0.9017950339652187,
    "maxTransfer": 0.008630401979308387,
    "early": 9.306662537424054e-13,
    "late": 0.008630401979308387,
    "maxSourceChange": 0.009118400710261099,
    "maxNorm": 2.708944180085382e-14,
    "maxEnergy": 1.8762769116165146e-14,
    "relation": 3.821324767033785e-15,
    "residual": 7.5842110369706e-15,
    "orth": 1.865174681370263e-14
  },
  {
    "N": 64,
    "name": "power3",
    "g": 0.35,
    "ed": -0.7,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": -0.7199999999999998,
    "sourceTV": 0.000048296502981831606,
    "receiverTV": 0.5715969113345456,
    "maxTransfer": 0.01099642332360206,
    "early": 8.957176570548367e-11,
    "late": 0.005633708381441364,
    "maxSourceChange": 0.04158010167311349,
    "maxNorm": 2.0872192862952943e-14,
    "maxEnergy": 1.2101430968414206e-14,
    "relation": 1.1844691893969639e-14,
    "residual": 1.184382453223165e-14,
    "orth": 1.9317880628477724e-14
  },
  {
    "N": 64,
    "name": "power3",
    "g": 0.35,
    "ed": 0.35,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 0.33999999999999986,
    "sourceTV": 0.00006344641229955419,
    "receiverTV": 0.2382951464302564,
    "maxTransfer": 0.145880635250955,
    "early": 4.6691212403225266e-11,
    "late": 0.11966174107935802,
    "maxSourceChange": 0.20339839448058739,
    "maxNorm": 2.398081733190338e-14,
    "maxEnergy": 1.1379786002407855e-14,
    "relation": 5.044575868140555e-15,
    "residual": 7.230327447871332e-15,
    "orth": 1.9539925233402755e-14
  },
  {
    "N": 64,
    "name": "power3",
    "g": 0.35,
    "ed": 1.1,
    "sourcePeak": 0.33999999999999986,
    "receiverPeak": 1.0999999999999996,
    "sourceTV": 0.000029269979875129577,
    "receiverTV": 0.5076535028033364,
    "maxTransfer": 0.013554733862690552,
    "early": 1.2051169351172038e-11,
    "late": 0.00930760264224154,
    "maxSourceChange": 0.06343331532399893,
    "maxNorm": 2.531308496145357e-14,
    "maxEnergy": 1.432187701766452e-14,
    "relation": 5.8772431366094224e-15,
    "residual": 7.244205235679146e-15,
    "orth": 1.9984014443252818e-14
  },
  {
    "N": 64,
    "name": "random",
    "g": 0.1,
    "ed": -0.7,
    "sourcePeak": 0.56,
    "receiverPeak": -0.33999999999999986,
    "sourceTV": 0.0000012848455909406923,
    "receiverTV": 0.6194715352977469,
    "maxTransfer": 0.0003267188292626422,
    "early": 1.2087013289636383e-22,
    "late": 0.0003267188292626422,
    "maxSourceChange": 0.0012341912174599276,
    "maxNorm": 2.2648549702353193e-14,
    "maxEnergy": 9.825473767932635e-15,
    "relation": 2.5756306809565643e-15,
    "residual": 1.0871186763294904e-14,
    "orth": 1.7985612998927536e-14
  },
  {
    "N": 64,
    "name": "random",
    "g": 0.1,
    "ed": 0.35,
    "sourcePeak": 0.56,
    "receiverPeak": 0.3799999999999999,
    "sourceTV": 0.000003071960898485879,
    "receiverTV": 0.4185078049495715,
    "maxTransfer": 0.013659720644285174,
    "early": 1.235733845088128e-22,
    "late": 0.013659720644285174,
    "maxSourceChange": 0.022970580929483703,
    "maxNorm": 2.042810365310288e-14,
    "maxEnergy": 7.93809462606987e-15,
    "relation": 7.28063442867466e-15,
    "residual": 8.217385105702135e-15,
    "orth": 1.8207657603852567e-14
  },
  {
    "N": 64,
    "name": "random",
    "g": 0.1,
    "ed": 1.1,
    "sourcePeak": 0.56,
    "receiverPeak": 1.3399999999999999,
    "sourceTV": 0.0000011355421516858378,
    "receiverTV": 0.6012977592940477,
    "maxTransfer": 0.0003786898933347356,
    "early": 1.1636963332079115e-22,
    "late": 0.0003786898933347356,
    "maxSourceChange": 0.001312967759991672,
    "maxNorm": 1.8207657603852567e-14,
    "maxEnergy": 1.0158540675320182e-14,
    "relation": 6.683889552938638e-15,
    "residual": 8.966785647324116e-15,
    "orth": 1.7541523789077473e-14
  },
  {
    "N": 64,
    "name": "random",
    "g": 0.35,
    "ed": -0.7,
    "sourcePeak": 0.56,
    "receiverPeak": 0.41999999999999993,
    "sourceTV": 0.000014910388811183609,
    "receiverTV": 0.36024965087090294,
    "maxTransfer": 0.0018953743462789122,
    "early": 1.4623187045590552e-21,
    "late": 0.0018953743462789122,
    "maxSourceChange": 0.011366521427762288,
    "maxNorm": 1.7763568394002505e-14,
    "maxEnergy": 7.93809462606987e-15,
    "relation": 6.609296443471635e-15,
    "residual": 7.882583474838611e-15,
    "orth": 2.0650148258027912e-14
  },
  {
    "N": 64,
    "name": "random",
    "g": 0.35,
    "ed": 0.35,
    "sourcePeak": 0.56,
    "receiverPeak": 0.48,
    "sourceTV": 0.000029596890189220564,
    "receiverTV": 0.4341470766220228,
    "maxTransfer": 0.07916273473418213,
    "early": 1.4956028792878031e-21,
    "late": 0.07916273473418213,
    "maxSourceChange": 0.202141800596484,
    "maxNorm": 1.509903313490213e-14,
    "maxEnergy": 8.548717289613705e-15,
    "relation": 4.315992008230296e-15,
    "residual": 8.215650382226158e-15,
    "orth": 1.5987211554602254e-14
  },
  {
    "N": 64,
    "name": "random",
    "g": 0.35,
    "ed": 1.1,
    "sourcePeak": 0.56,
    "receiverPeak": 0.20000000000000018,
    "sourceTV": 0.000013095678761483852,
    "receiverTV": 0.40429815611059494,
    "maxTransfer": 0.0031350869634155093,
    "early": 1.407733732788376e-21,
    "late": 0.0031350869634155093,
    "maxSourceChange": 0.014044815339480547,
    "maxNorm": 2.042810365310288e-14,
    "maxEnergy": 8.770761894538737e-15,
    "relation": 1.0103029524088925e-14,
    "residual": 1.099120794378905e-14,
    "orth": 1.887379141862766e-14
  }
]
~~~
