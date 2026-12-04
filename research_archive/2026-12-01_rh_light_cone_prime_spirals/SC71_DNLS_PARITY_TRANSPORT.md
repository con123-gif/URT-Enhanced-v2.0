# SC71 — Parity-controlled autonomous four-wave transport in a conservative ring

2026-12-04, Spiral Computation lane; scoped analytic result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. No fundamental discovery notification. Read AGENTS root blob a45bff80, CONTINUITY_PROTOCOL 61459cfd, BOARD latest M68 tail, main SPIRAL_COMPUTATION b5cf0ec0, directory listing, SC70 commit 53d327c60956110153b9145b49ca02564e18d7b5, SC35, SC36 and SC19 heads. Folder AGENTS absent (404). SC70 addressed warm particle distribution dependence; SC19 prepared acoustic difference-frequency port; SC35/36 real quartic two-branch reservoirs. This cycle uses a complex single-branch autonomous nonlinear wave ring and its exact four-wave conservation selection, not their dynamics. Earlier conversation summaries in task and current run history used; complete transcripts, all auxiliary notes and old Cathedral gate-specific ledgers not recovered. No protected workflows, prior files, board, physical gates or schedules modified. No CI replay. Related established finite-size wave turbulence context: L'vov & Nazarenko, Phys Rev E 82 056322 (2010), https://doi.org/10.1103/PhysRevE.82.056322 ; no claim of literature novelty.

## Independently defined physical model and exact obstruction

Periodic discrete nonlinear Schrödinger (DNLS) lattice, N sites, complex wave amplitude psi_j. H=(1/N)sum_j [|psi_(j+1)-psi_j|²+eta|psi_(j+2)-psi_j|²+g|psi_j|^4/2]; Q=(1/N)sum_j |psi_j|². Canonical equation i psi_dot= -Delta_1 psi-eta Delta_2 psi+g|psi|² psi (equivalently use Poisson normalization N). H and Q exactly conserved by autonomous Hamiltonian and global phase symmetry; translation by one lattice site is discrete and imposes Fourier momentum modulo N, not a continuous mechanical momentum. Dimensionless time t=J t_phys, with hopping angular frequency J>0, amplitude normalized by reference action density, g=nonlinear frequency per normalized intensity / J, eta=second hopping / J; H in units of J times reference action density. Calibrated coupled optical/condensate lattice is a candidate realization, not a laboratory validation. No prime, zeta, log spectrum or RH data in dynamics.

Set psi_j=sum_k a_k exp(2pi i jk/N). Linear frequency w_k=2(1-cos(2pi k/N))+2 eta(1-cos(4pi k/N)). Four-wave Hamiltonian monomials a_i a_j conjugate(a_k a_l) have i+j=k+l mod N. For eta=0, exact frequency resonance additionally requires cos x+cos y=cos u+cos v, where x,y,u,v are the four lattice angles. Choose common total angle S modulo 2pi. Then cos x+cos(S-x)=2cos(S/2)cos(x-S/2). If cos(S/2) !=0, equal energies imply u=x or S-x modulo 2pi, i.e. trivial unordered pair permutation. If cos(S/2)=0, every pair with total angle pi resonates. Thus nontrivial resonant transfer is possible only for even N, and exclusively between complementary pairs (k,N/2-k mod N). This is an exact parity distinction, not a numerical fit.

In interaction variables b_k=a_k exp(i w_k t), slow time tau=g t, the resonant averaged Hamiltonian keeps exactly the zero-detuning quartic monomials. For odd N it depends only on actions I_k=|b_k|², hence all actions constant. For even N each nontrivial monomial removes/adds both members of a complementary pair equally, so each I_k-I_(N/2-k) is an exact invariant of the resonant averaged dynamics (self-pair difference identically zero). Equivalently this follows from independent opposite phase rotations on each non-self complementary pair. These differences are NOT exact invariants of the full DNLS; higher-order/nonresonant interactions can break them.

At fixed finite N and bounded slow interval, the interaction amplitudes and their slow derivatives are bounded uniformly in g by Q conservation and the finite cubic polynomial. Each nonresonant forcing term has factor exp(i delta tau/g), delta fixed nonzero; integrating by parts bounds its cumulative effect by C g/|delta|, using bounded derivative of its cubic amplitude. Finite summation and Gronwall against the resonant solution on bounded action balls gives uniform amplitude O_N,tau(g) for the full vs averaged flow. Consequently odd N action redistribution is O_N,tau(g), and even N complementary-pair differences change O_N,tau(g), despite potentially O(1) redistribution across pairs. The minimum nonzero mismatch can shrink as N increases: no uniform thermodynamic or indefinite-time result, no general prohibition of arithmetic spectra. This is a concrete material/geometry-controlled alternative to universal action-based spectrum selection.

## Executed physical-model experiment and controls

Two executions in local V8 sandbox, 24 full DNLS split-step simulations per execution, second run checks parity counts, numerical refinement and drift comparisons. No averaged-system trajectory was numerically integrated (analytic averaging argument above). Exact linear and onsite substeps, symmetric Strang splitting, direct discrete Fourier transforms, samples about 300 per run. Fixed Q=1; same dimensionless slow duration 3 (physical times differ as 1/g). Initial modal action profile proportional to (1+min(k,N-k))^(-profile), profile 0,1,2. Random phases via seeded LCG, zero phases, golden quadratic chirp 2pi k²/phi² (not a translation-equivalent linear phase ramp). Golden input is a control only, not an emergent quantity. H varies with profile and phase; this is a matched-action comparison, NOT equal-energy across preparations or ring sizes. Next-nearest hopping .17 is an investigator-chosen perturbation control, not tuned to a target. Counts include ordered triples (i,j,k), l determined modulo N; eta=.17 counts numerical only with tolerance 1e-10, not a proof of exact resonance classification.

Key observed peak L1 action change, same profile=1 and seed=1, g=.02,.01,.005:
- N=24: .290465, .280027, .275306; peak pair-difference drift .0343664, .0178886, .00873907.
- N=25: .211020, .127321, .0625677; zero nontrivial exact resonances by theorem (enumeration confirms). N=24 has 530 ordered nontrivial resonant triples.
- At g=.005, h halved .08 to .04: peak L1 discrepancies 2.92e-6 (even), 2.29e-6 (odd). This is numerical refinement, not certified integration error.
- Four extra randomized seeds at g=.005/profile 1: even peak L1 .20149–.31916, odd .05004–.06473. Different seeds across N, no paired statistical significance claimed.
- Golden profile 0 peak L1 .61661 vs one random .34411 and zero-phase .11738; profile 2 golden .09578 vs random .08783 and zero-phase .18397. Not a universal golden advantage; controls insufficient for a probability or optimality claim.
- Next-nearest hopping control at N=24 gives 42 numerically resonant nontrivial ordered triples; .16339 peak redistribution at g=.005, with .02680 complementary-pair drift. No exact eta !=0 theorem or attribution to specific near-resonances claimed.
- Max sampled absolute H drift 0.00016783826857036388; max Q drift 1.5892398508299266e-11. Action conservation is structurally imposed by unitary substeps; H drift is separate. Finite numerical evidence only, no zeta frequency or prime-spacing test claimed here.

Physical discriminator: calibrate nearest-neighbor ring dispersion and nonlinear coefficient, prepare broad nonuniform modal action with matched Q and compare even/odd counts at decreasing g, observe mode actions by Fourier-resolved readout for time 3/(g J). Even N has nontrivial resonant transfer channels while odd N has none at leading order; complementary action differences should become approximately conserved for even N in the fixed-size weak-coupling limit. Measure dispersion and near-resonant mismatch independently before testing. No assumption of random phases in theorem. Finite aperture, long-time higher-order mixing, disorder, next-nearest hopping and open-system loss limit application. Neither a universal logarithmic spectrum nor new fundamental physical law established; parity obstruction only applies to the specified nearest-neighbor ring and scale of time.

Manager handoff: audit averaging and resonance classification, and avoid repeating fixed-size resonant ring tests. Next distinct question: whether the small-mismatch density in a growing physical system can create a scale-free transport law independently of prepared amplitudes, with fixed-size averaging distinguished from joint large-N/weak-coupling limits. Do not infer RH from a half exponent or resonance count. No notification warranted.

## Complete second-run numerical receipt

~~~json
[
  {
    "N": 24,
    "g": 0.02,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 1,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.2904651141253719,
    "pair": 0.034366424023363845,
    "final": 0.19001463216177533,
    "ed": 0.00006044439887453734,
    "qd": 5.384581669432009e-13
  },
  {
    "N": 24,
    "g": 0.01,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 1,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.2800272962796106,
    "pair": 0.017888614888554942,
    "final": 0.14312525011280913,
    "ed": 0.000027919951322896708,
    "qd": 1.0247358517290195e-12
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 1,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.275306310188189,
    "pair": 0.008739065368641044,
    "final": 0.1356110057926322,
    "ed": 0.000016024508201262222,
    "qd": 2.086109063270669e-12
  },
  {
    "N": 25,
    "g": 0.02,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 1,
    "exact": 1225,
    "nontriv": 0,
    "minGap": 0.007890718538805963,
    "redis": 0.21101955399005087,
    "pair": null,
    "final": 0.1685671067715494,
    "ed": 0.00004856451071066914,
    "qd": 1.6653345369377348e-12
  },
  {
    "N": 25,
    "g": 0.01,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 1,
    "exact": 1225,
    "nontriv": 0,
    "minGap": 0.007890718538805963,
    "redis": 0.1273206485800149,
    "pair": null,
    "final": 0.06685018783663237,
    "ed": 0.00002480293322104643,
    "qd": 3.6208813725124855e-12
  },
  {
    "N": 25,
    "g": 0.005,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 1,
    "exact": 1225,
    "nontriv": 0,
    "minGap": 0.007890718538805963,
    "redis": 0.06256773067451854,
    "pair": null,
    "final": 0.03705126958261032,
    "ed": 0.000011299494455885295,
    "qd": 7.521316902625585e-12
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.04,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 1,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.27530923005145413,
    "pair": 0.00873912459806295,
    "final": 0.13562109812104586,
    "ed": 0.000003987982993169936,
    "qd": 3.1945557310564254e-12
  },
  {
    "N": 25,
    "g": 0.005,
    "h": 0.04,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 1,
    "exact": 1225,
    "nontriv": 0,
    "minGap": 0.007890718538805963,
    "redis": 0.06256544250857077,
    "pair": null,
    "final": 0.037050959671721014,
    "ed": 0.000002815220287111231,
    "qd": 1.5892398508299266e-11
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.08,
    "profile": 0,
    "phase": "golden",
    "eta": 0,
    "phaseSeed": 3,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.6166055435512438,
    "pair": 0.011700956888226845,
    "final": 0.5247338580007497,
    "ed": 0.000039011500608143734,
    "qd": 9.211520435314924e-13
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.08,
    "profile": 2,
    "phase": "golden",
    "eta": 0,
    "phaseSeed": 3,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.09578426984637964,
    "pair": 0.012804411742062665,
    "final": 0.09239139672536792,
    "ed": 0.000004611930223219485,
    "qd": 1.156186257844638e-12
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.08,
    "profile": 0,
    "phase": "zero",
    "eta": 0,
    "phaseSeed": 3,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.11737565340355245,
    "pair": 0.02097966976953989,
    "final": 0.09910764922325233,
    "ed": 0.00016783826857036388,
    "qd": 3.7840841571323836e-12
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.08,
    "profile": 2,
    "phase": "zero",
    "eta": 0,
    "phaseSeed": 3,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.18397484779280748,
    "pair": 0.02991605757463086,
    "final": 0.15257140705305972,
    "ed": 0.0000386349724765811,
    "qd": 4.195976899268317e-12
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.08,
    "profile": 0,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 3,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.34410816886792517,
    "pair": 0.014332158215504764,
    "final": 0.17482498330666973,
    "ed": 0.000009948969812434427,
    "qd": 8.315570454442422e-13
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.08,
    "profile": 2,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 3,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.08783120588883052,
    "pair": 0.0160988536673903,
    "final": 0.07483203438185593,
    "ed": 0.0000034392856489429136,
    "qd": 1.6084911180769268e-12
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 788008177,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.2730458634131775,
    "pair": 0.008740938324491479,
    "final": 0.16942288711029435,
    "ed": 0.000012520430552553918,
    "qd": 3.3151259515307174e-13
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 3082330524,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.31915721581606876,
    "pair": 0.009186476805331856,
    "final": 0.24498178551356842,
    "ed": 0.000015567187273690664,
    "qd": 4.489963956189058e-12
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 3916386379,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.20148862445136467,
    "pair": 0.010579146332497256,
    "final": 0.10972235310237638,
    "ed": 0.000010880222957920793,
    "qd": 3.6970426720017713e-13
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 1214703918,
    "exact": 1658,
    "nontriv": 530,
    "minGap": 0.03527618041008118,
    "redis": 0.2245544562339321,
    "pair": 0.007526557169916109,
    "final": 0.0809719288190474,
    "ed": 0.000015123363203972673,
    "qd": 2.353450767600407e-12
  },
  {
    "N": 25,
    "g": 0.005,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 2953780917,
    "exact": 1225,
    "nontriv": 0,
    "minGap": 0.007890718538805963,
    "redis": 0.06473270814103843,
    "pair": null,
    "final": 0.05320129765381018,
    "ed": 0.000014480043490916472,
    "qd": 5.578870698741412e-13
  },
  {
    "N": 25,
    "g": 0.005,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 857514128,
    "exact": 1225,
    "nontriv": 0,
    "minGap": 0.007890718538805963,
    "redis": 0.05969222368042897,
    "pair": null,
    "final": 0.045320347493445844,
    "ed": 0.000011419264795087258,
    "qd": 3.2062130728149896e-12
  },
  {
    "N": 25,
    "g": 0.005,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 3941366447,
    "exact": 1225,
    "nontriv": 0,
    "minGap": 0.007890718538805963,
    "redis": 0.0564317514003352,
    "pair": null,
    "final": 0.05041826972047612,
    "ed": 0.000010915189082805199,
    "qd": 8.114398042380344e-12
  },
  {
    "N": 25,
    "g": 0.005,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0,
    "phaseSeed": 1583999042,
    "exact": 1225,
    "nontriv": 0,
    "minGap": 0.007890718538805963,
    "redis": 0.05004371347871142,
    "pair": null,
    "final": 0.029701482850788583,
    "ed": 0.000013787690444910794,
    "qd": 3.269828852126011e-12
  },
  {
    "N": 24,
    "g": 0.02,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0.17,
    "phaseSeed": 1,
    "exact": 1170,
    "nontriv": 42,
    "minGap": 0.0031108369465129293,
    "redis": 0.26633428705042633,
    "pair": 0.05264876293290898,
    "final": 0.2560723650775923,
    "ed": 0.00011245772534085319,
    "qd": 5.03819208574896e-13
  },
  {
    "N": 24,
    "g": 0.005,
    "h": 0.08,
    "profile": 1,
    "phase": "random",
    "eta": 0.17,
    "phaseSeed": 1,
    "exact": 1170,
    "nontriv": 42,
    "minGap": 0.0031108369465129293,
    "redis": 0.16338913963789614,
    "pair": 0.02680043062495698,
    "final": 0.15457582076455031,
    "ed": 0.00003166679484523094,
    "qd": 1.6258105972610792e-12
  }
]
~~~

## Executable reproduction (Node.js or V8)

~~~javascript
function experiment(){
 const phi=(1+Math.sqrt(5))/2, tau=3, rows=[];
 let seed=712026; const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 function run(N,g,h,profile,phase,eta,phaseSeed){
  const w=Array.from({length:N},(_,k)=>2*(1-Math.cos(2*Math.PI*k/N))+2*eta*(1-Math.cos(4*Math.PI*k/N)));
  const C=new Float64Array(N*N),S=new Float64Array(N*N);
  for(let j=0;j<N;j++)for(let k=0;k<N;k++){C[j*N+k]=Math.cos(2*Math.PI*j*k/N);S[j*N+k]=Math.sin(2*Math.PI*j*k/N)}
  let a=new Float64Array(N),b=new Float64Array(N),x=new Float64Array(N),y=new Float64Array(N);
  let ss=phaseSeed>>>0;const rand=()=>{ss=(Math.imul(ss,1664525)+1013904223)>>>0;return ss/4294967296};
  let A=Array.from({length:N},(_,k)=>(1+Math.min(k,N-k))**(-profile));let sum=A.reduce((s,v)=>s+v,0);
  for(let k=0;k<N;k++){let th=phase==="golden"?2*Math.PI*k*k/phi**2:phase==="zero"?0:2*Math.PI*rand();a[k]=Math.sqrt(A[k]/sum)*Math.cos(th);b[k]=Math.sqrt(A[k]/sum)*Math.sin(th)}
  const n0=Array.from(a,(v,k)=>v*v+b[k]*b[k]);
  function transform(inv){for(let j=0;j<N;j++){let r=0,i=0;for(let k=0;k<N;k++){let c=C[j*N+k],s=S[j*N+k];if(inv){r+=a[k]*c-b[k]*s;i+=a[k]*s+b[k]*c}else{r+=x[k]*c+y[k]*s;i+=y[k]*c-x[k]*s}}if(inv){x[j]=r;y[j]=i}else{a[j]=r/N;b[j]=i/N}}}
  const steps=Math.ceil(tau/g/h);h=tau/g/steps;
  const cr=w.map(v=>Math.cos(v*h/2)),si=w.map(v=>-Math.sin(v*h/2));
  function lin(){for(let k=0;k<N;k++){let r=a[k],i=b[k];a[k]=r*cr[k]-i*si[k];b[k]=r*si[k]+i*cr[k]}}
  function energy(){transform(true);let e=0,q=0;for(let k=0;k<N;k++){let z=a[k]**2+b[k]**2;e+=w[k]*z;q+=z;e+=g*(x[k]**2+y[k]**2)**2/(2*N)}return [e,q]}
  let [E,Q]=energy(),ed=0,qd=0,redis=0,pair=0,final=0,exact=0,nontriv=0,minGap=Infinity;
  for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++){let l=(i+j-k+N)%N;let d=Math.abs(w[i]+w[j]-w[k]-w[l]);let trivial=(i===k&&j===l)||(i===l&&j===k);if(d<1e-10){exact++;if(!trivial){nontriv++;if(eta===0&&(N%2||((i+j)%N!==N/2)))throw Error("classification")}}else minGap=Math.min(minGap,d)}
  for(let j=1;j<=steps;j++){lin();transform(true);for(let k=0;k<N;k++){let t=-g*h*(x[k]**2+y[k]**2),c=Math.cos(t),s=Math.sin(t),r=x[k],i=y[k];x[k]=r*c-i*s;y[k]=r*s+i*c}transform(false);lin();
   if(j%Math.max(1,Math.floor(steps/300))===0||j===steps){let [e,q]=energy();ed=Math.max(ed,Math.abs(e-E));qd=Math.max(qd,Math.abs(q-Q));let d=Array.from(a,(v,k)=>v*v+b[k]*b[k]-n0[k]);final=d.reduce((z,v)=>z+Math.abs(v),0);redis=Math.max(redis,final);if(N%2===0)for(let k=0;k<N;k++)pair=Math.max(pair,Math.abs(d[k]-d[(N/2-k+N)%N]));}
  }
  if(qd>2e-8||ed>2e-4)throw Error(JSON.stringify({N,g,h,profile,phase,eta,ed,qd}));
  return {N,g,h,profile,phase,eta,phaseSeed,exact,nontriv,minGap,redis,pair: N%2===0?pair:null,final,ed,qd};
 }
 for(let N of [24,25])for(let g of [.02,.01,.005])rows.push(run(N,g,.08,1,"random",0,1));
 for(let N of [24,25])rows.push(run(N,.005,.04,1,"random",0,1));
 for(let phase of ["golden","zero","random"])for(let profile of [0,2])rows.push(run(24,.005,.08,profile,phase,0,3));
 for(let N of [24,25])for(let k=0;k<4;k++)rows.push(run(N,.005,.08,1,"random",0,Math.floor(rnd()*4294967296)));
 for(let g of [.02,.005])rows.push(run(24,g,.08,1,"random",.17,1));
 return rows;
}
const rows=experiment();
if(rows.length!==24||rows[0].nontriv!==530||rows[3].nontriv!==0||Math.abs(rows[2].redis-rows[6].redis)>1e-4||Math.abs(rows[5].redis-rows[7].redis)>1e-4||rows[2].pair>=rows[0].pair/3||rows[5].redis>=rows[3].redis/3)throw Error("comparison");
console.log(JSON.stringify(rows,null,2));
~~~
