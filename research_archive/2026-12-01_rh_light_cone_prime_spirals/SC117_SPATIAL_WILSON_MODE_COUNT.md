# SC117 — spatial Wilson equivalence and fourth spectral moment discriminator

2026-12-06. Spiral Computation lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped theorem and local numerical certificate; P1/G1 OPEN. Preflight AGENTS, BOARD (24a0fb08), SPIRAL_COMPUTATION (b5cf0ec0), SC116 commit dc06f27e865bc5d39eab1efcab829e1b22ec1db6, continuity (61459cfd), state/log/protocol headers inspected. SC116 internal three-branch loop is distinct; M116 detector susceptibility distinct. Directory listing returned empty; auxiliary peer records and full history not exhaustively recovered, latest CI not inspected. No literature novelty asserted. No changes to historical files, gates, board, workflows or schedules.

## Exact physical discriminator
Autonomous two-component coupled-mode ring iψ'=Hψ, (Hψ)_j=V_j ψ_j-J(U_j ψ_(j+1)+U_(j-1)†ψ_(j-1)), N>=5, U_j in SU(2), V_j Hermitian. J,m are angular frequency scales, θ dimensionless; norm and Hamiltonian expectation conserved by Hermiticity. No zeta or prime frequencies input. Set D_j=I except D_(N-1)=diag(exp(iθ),exp(-iθ)), U_j=G_j† D_j G_(j+1). Ordered Wilson loop W=G_0† D_(N-1) G_0. With covariant onsite V_j=G_j† mσ_z G_j, substitution χ_j=G_j ψ_j gives homogeneous hopping and twisted boundary; exact eigenvalues λ_(k,s)=sm-2J cos((2πk+sθ)/N), s=±1. Thus arbitrarily noncommuting golden/random links with matched W and covariant axes produce exactly the same temporal spectrum. On open chain unitary links can always be gauged away for absent or appropriately covariant onsite field, and density transport is identical for correspondingly transformed initial states. This does not apply to independent onsite axes or nontrivial plaquette curvature.

Compare fixed laboratory onsite V_j=mσ_z with identical links, W and onsite eigenvalues. Let A be hopping, V onsite. N>=5 eliminates 3-step closed walks. V²=m²I, (A²)_jj=2J²I; cyclic trace gives tr H⁴=tr A⁴+tr V⁴+4tr V²A²+2tr VAVA. Each undirected edge contributes twice to tr VAVA. Covariant edge trace tr(V_j U_j V_(j+1) U_j†)=2m², fixed-axis edge trace=2m²(1-2|U_j,01|²). With normalized moments μ_l=tr H^l/(2N), EXACT
μ₂(fixed)-μ₂(covariant)=0,
μ₄(fixed)-μ₄(covariant)=-8J²m² mean_j |U_j,01|².
Units angular frequency^4. Test in coherent two-polarization coupled resonators or two atomic internal states: independently calibrate J, m and link spin-flip probabilities, measure full mode spectrum (or basis-complete trace of impulse response, fourth time derivative at zero), rotate onsite axes covariantly vs keep lab-fixed. No fit. Common carrier shift must be subtracted. Zero contrast for m=0 or commuting links with σ_z. Loss, imperfections and incomplete spectral detection need calibration. This measures physical axis mismatch, not golden specificity.

For 0<Δ<min(4J,2m), normalized count within Δ above lower band edge -2J-m tends to acos(1-Δ/(2J))/(2π) ~ sqrt(Δ/J)/(2π). Exact count error ≤1/N by uniform grid interval counting. Bounded band and square-root edge count, not logarithmic spectrum. Rules out this covariant 1D model as direct arithmetic generator, not RH-as-physics broadly.

## Executed local certificate
V8 real symmetric embedding and cyclic Jacobi diagonalization (eigenvalues duplicated), independent matrix trace H²/H⁴. N=8,12,16, J=1,m=.6,θ=.83. Uniform, golden angle, non-golden irrational angle, sqrt-index power phase and four seeded random frames, each covariant and fixed; 48 eigensystems. Also 12 exact-formula count tests (N=256,1024,4096). All assertions succeeded. Max covariant eigen mismatch 5.773159728050814e-15, moment difference error 2.864375403532904e-14, second moment error 3.552713678800501e-15, Wilson error 1.1102230246251565e-15, symmetry error 0, trace-vs-eigen fourth moment error 3.197442310920451e-14. Earlier larger attempted combined compute/write call timed out; branch read confirmed file absent; reduced sizes and random ensemble for completed bounded experiment, not relaxed tolerances. No results claimed from timeout. Model coefficients, textures, sizes and seed chosen by investigator. Same Wilson class prescribed for matched control. No independent eigensolver, laboratory validation, nonlinear dynamics, spatial plaquette or CI replay. Finite large-N counts use exact band formula rather than independent eigensolver. No arithmetic-specific discovery or general falsification.

Receipts:
~~~json
{
  "J": 1,
  "m": 0.6,
  "theta": 0.83,
  "eigensystems": 48,
  "maxGauge": 5.773159728050814e-15,
  "maxMoment": 2.864375403532904e-14,
  "maxM2": 3.552713678800501e-15,
  "maxHol": 1.1102230246251565e-15,
  "maxSym": 0,
  "maxTrace": 3.197442310920451e-14,
  "rows": [
    {
      "N": 8,
      "kind": "uniform",
      "seed": 1,
      "gaugeError": 2.220446049250313e-15,
      "fixedAxisSpectralShift": 2.220446049250313e-15,
      "meanSpinFlip": 0,
      "meanAdjacentCommutatorNormSquared": 0,
      "fourthMomentDifference": 0,
      "pred": 0,
      "error": 0
    },
    {
      "N": 8,
      "kind": "golden",
      "seed": 1,
      "gaugeError": 1.7763568394002505e-15,
      "fixedAxisSpectralShift": 0.34494683793404624,
      "meanSpinFlip": 0.43039566101852655,
      "meanAdjacentCommutatorNormSquared": 4.672442436941265,
      "fourthMomentDifference": -1.239539503733372,
      "pred": -1.2395395037333565,
      "error": 1.554312234475219e-14
    },
    {
      "N": 8,
      "kind": "nongolden",
      "seed": 1,
      "gaugeError": 2.220446049250313e-15,
      "fixedAxisSpectralShift": 0.31783044425300505,
      "meanSpinFlip": 0.3478003363203875,
      "meanAdjacentCommutatorNormSquared": 4.937832067995289,
      "fourthMomentDifference": -1.0016649686027215,
      "pred": -1.001664968602716,
      "error": 5.551115123125783e-15
    },
    {
      "N": 8,
      "kind": "power",
      "seed": 1,
      "gaugeError": 3.1086244689504383e-15,
      "fixedAxisSpectralShift": 0.2384377216006769,
      "meanSpinFlip": 0.2618476177371944,
      "meanAdjacentCommutatorNormSquared": 2.3844260365982564,
      "fourthMomentDifference": -0.7541211390831215,
      "pred": -0.7541211390831198,
      "error": 1.6653345369377348e-15
    },
    {
      "N": 8,
      "kind": "random",
      "seed": 117,
      "gaugeError": 2.6645352591003757e-15,
      "fixedAxisSpectralShift": 0.3095977471117336,
      "meanSpinFlip": 0.39056524547681704,
      "meanAdjacentCommutatorNormSquared": 2.949680994196125,
      "fourthMomentDifference": -1.1248279069732323,
      "pred": -1.124827906973233,
      "error": 6.661338147750939e-16
    },
    {
      "N": 8,
      "kind": "random",
      "seed": 118,
      "gaugeError": 2.6645352591003757e-15,
      "fixedAxisSpectralShift": 0.2930495818228033,
      "meanSpinFlip": 0.39974434711352663,
      "meanAdjacentCommutatorNormSquared": 2.5455749639211867,
      "fourthMomentDifference": -1.1512637196869644,
      "pred": -1.1512637196869566,
      "error": 7.771561172376096e-15
    },
    {
      "N": 8,
      "kind": "random",
      "seed": 119,
      "gaugeError": 3.1086244689504383e-15,
      "fixedAxisSpectralShift": 0.2549503359794928,
      "meanSpinFlip": 0.22051876254147332,
      "meanAdjacentCommutatorNormSquared": 0.8932482608732658,
      "fourthMomentDifference": -0.6350940361194386,
      "pred": -0.6350940361194432,
      "error": 4.551914400963142e-15
    },
    {
      "N": 8,
      "kind": "random",
      "seed": 120,
      "gaugeError": 3.552713678800501e-15,
      "fixedAxisSpectralShift": 0.2781054323420909,
      "meanSpinFlip": 0.3288150095396854,
      "meanAdjacentCommutatorNormSquared": 1.8114914922712733,
      "fourthMomentDifference": -0.946987227474283,
      "pred": -0.9469872274742939,
      "error": 1.0880185641326534e-14
    },
    {
      "N": 12,
      "kind": "uniform",
      "seed": 1,
      "gaugeError": 1.9984014443252818e-15,
      "fixedAxisSpectralShift": 1.9984014443252818e-15,
      "meanSpinFlip": 0,
      "meanAdjacentCommutatorNormSquared": 0,
      "fourthMomentDifference": 0,
      "pred": 0,
      "error": 0
    },
    {
      "N": 12,
      "kind": "golden",
      "seed": 1,
      "gaugeError": 2.6645352591003757e-15,
      "fixedAxisSpectralShift": 0.2252749679444992,
      "meanSpinFlip": 0.491718513704033,
      "meanAdjacentCommutatorNormSquared": 4.4234813929294265,
      "fourthMomentDifference": -1.4161493194676211,
      "pred": -1.4161493194676151,
      "error": 5.995204332975845e-15
    },
    {
      "N": 12,
      "kind": "nongolden",
      "seed": 1,
      "gaugeError": 2.220446049250313e-15,
      "fixedAxisSpectralShift": 0.15207198923658383,
      "meanSpinFlip": 0.29992673621499294,
      "meanAdjacentCommutatorNormSquared": 4.151300231186298,
      "fourthMomentDifference": -0.8637890002991817,
      "pred": -0.8637890002991796,
      "error": 2.1094237467877974e-15
    },
    {
      "N": 12,
      "kind": "power",
      "seed": 1,
      "gaugeError": 4.884981308350689e-15,
      "fixedAxisSpectralShift": 0.17613840823718863,
      "meanSpinFlip": 0.35914636058724253,
      "meanAdjacentCommutatorNormSquared": 2.819244565830684,
      "fourthMomentDifference": -1.03434151849123,
      "pred": -1.0343415184912585,
      "error": 2.864375403532904e-14
    },
    {
      "N": 12,
      "kind": "random",
      "seed": 117,
      "gaugeError": 3.9968028886505635e-15,
      "fixedAxisSpectralShift": 0.23107557227537678,
      "meanSpinFlip": 0.3950651721450394,
      "meanAdjacentCommutatorNormSquared": 2.0705998856788144,
      "fourthMomentDifference": -1.1377876957777158,
      "pred": -1.1377876957777133,
      "error": 2.4424906541753444e-15
    },
    {
      "N": 12,
      "kind": "random",
      "seed": 118,
      "gaugeError": 3.1086244689504383e-15,
      "fixedAxisSpectralShift": 0.2681687728011193,
      "meanSpinFlip": 0.4948827856079105,
      "meanAdjacentCommutatorNormSquared": 3.0280207129496235,
      "fourthMomentDifference": -1.4252624225507695,
      "pred": -1.4252624225507822,
      "error": 1.2656542480726785e-14
    },
    {
      "N": 12,
      "kind": "random",
      "seed": 119,
      "gaugeError": 3.552713678800501e-15,
      "fixedAxisSpectralShift": 0.13926677322219017,
      "meanSpinFlip": 0.21928709436394986,
      "meanAdjacentCommutatorNormSquared": 1.1259501085886117,
      "fourthMomentDifference": -0.6315468317681745,
      "pred": -0.6315468317681756,
      "error": 1.1102230246251565e-15
    },
    {
      "N": 12,
      "kind": "random",
      "seed": 120,
      "gaugeError": 3.9968028886505635e-15,
      "fixedAxisSpectralShift": 0.2567615589205945,
      "meanSpinFlip": 0.33754707159305125,
      "meanAdjacentCommutatorNormSquared": 2.465826148790464,
      "fourthMomentDifference": -0.9721355661879922,
      "pred": -0.9721355661879876,
      "error": 4.6629367034256575e-15
    },
    {
      "N": 16,
      "kind": "uniform",
      "seed": 1,
      "gaugeError": 2.6645352591003757e-15,
      "fixedAxisSpectralShift": 2.6645352591003757e-15,
      "meanSpinFlip": 0,
      "meanAdjacentCommutatorNormSquared": 0,
      "fourthMomentDifference": 0,
      "pred": 0,
      "error": 0
    },
    {
      "N": 16,
      "kind": "golden",
      "seed": 1,
      "gaugeError": 3.3306690738754696e-15,
      "fixedAxisSpectralShift": 0.34455829631291524,
      "meanSpinFlip": 0.3946057778843851,
      "meanAdjacentCommutatorNormSquared": 4.0683533044618425,
      "fourthMomentDifference": -1.1364646403070413,
      "pred": -1.136464640307029,
      "error": 1.2212453270876722e-14
    },
    {
      "N": 16,
      "kind": "nongolden",
      "seed": 1,
      "gaugeError": 3.552713678800501e-15,
      "fixedAxisSpectralShift": 0.2731244440990743,
      "meanSpinFlip": 0.3434685175772153,
      "meanAdjacentCommutatorNormSquared": 4.51901008678107,
      "fourthMomentDifference": -0.9891893306224073,
      "pred": -0.98918933062238,
      "error": 2.731148640577885e-14
    },
    {
      "N": 16,
      "kind": "power",
      "seed": 1,
      "gaugeError": 5.773159728050814e-15,
      "fixedAxisSpectralShift": 0.2763583384649011,
      "meanSpinFlip": 0.3746929529855773,
      "meanAdjacentCommutatorNormSquared": 2.373634467363659,
      "fourthMomentDifference": -1.0791157045984718,
      "pred": -1.0791157045984625,
      "error": 9.325873406851315e-15
    },
    {
      "N": 16,
      "kind": "random",
      "seed": 117,
      "gaugeError": 4.440892098500626e-15,
      "fixedAxisSpectralShift": 0.32015493173600773,
      "meanSpinFlip": 0.4602389872475106,
      "meanAdjacentCommutatorNormSquared": 2.6648519712530496,
      "fourthMomentDifference": -1.3254882832728256,
      "pred": -1.3254882832728305,
      "error": 4.884981308350689e-15
    },
    {
      "N": 16,
      "kind": "random",
      "seed": 118,
      "gaugeError": 3.9968028886505635e-15,
      "fixedAxisSpectralShift": 0.34769498002368104,
      "meanSpinFlip": 0.49087165307348013,
      "meanAdjacentCommutatorNormSquared": 3.2076710519657987,
      "fourthMomentDifference": -1.4137103608516242,
      "pred": -1.4137103608516228,
      "error": 1.3322676295501878e-15
    },
    {
      "N": 16,
      "kind": "random",
      "seed": 119,
      "gaugeError": 3.9968028886505635e-15,
      "fixedAxisSpectralShift": 0.36473873358267395,
      "meanSpinFlip": 0.293065405132963,
      "meanAdjacentCommutatorNormSquared": 1.1621705640650195,
      "fourthMomentDifference": -0.8440283667829416,
      "pred": -0.8440283667829334,
      "error": 8.215650382226158e-15
    },
    {
      "N": 16,
      "kind": "random",
      "seed": 120,
      "gaugeError": 4.440892098500626e-15,
      "fixedAxisSpectralShift": 0.291738717927138,
      "meanSpinFlip": 0.3413624340973422,
      "meanAdjacentCommutatorNormSquared": 3.078687849269957,
      "fourthMomentDifference": -0.9831238102003432,
      "pred": -0.9831238102003454,
      "error": 2.220446049250313e-15
    }
  ],
  "counts": [
    {
      "N": 256,
      "delta": 0.01,
      "count": 8,
      "f": 0.015625,
      "lim": 0.015922133236660353,
      "err": 0.00029713323666035255
    },
    {
      "N": 256,
      "delta": 0.04,
      "count": 17,
      "f": 0.033203125,
      "lim": 0.03188428042925994,
      "err": 0.001318844570740059
    },
    {
      "N": 256,
      "delta": 0.16,
      "count": 33,
      "f": 0.064453125,
      "lim": 0.06409421684897491,
      "err": 0.00035890815102508633
    },
    {
      "N": 256,
      "delta": 0.64,
      "count": 67,
      "f": 0.130859375,
      "lim": 0.13098988043445464,
      "err": 0.0001305054344546419
    },
    {
      "N": 1024,
      "delta": 0.01,
      "count": 33,
      "f": 0.01611328125,
      "lim": 0.015922133236660353,
      "err": 0.00019114801333964745
    },
    {
      "N": 1024,
      "delta": 0.04,
      "count": 65,
      "f": 0.03173828125,
      "lim": 0.03188428042925994,
      "err": 0.00014599917925994105
    },
    {
      "N": 1024,
      "delta": 0.16,
      "count": 131,
      "f": 0.06396484375,
      "lim": 0.06409421684897491,
      "err": 0.00012937309897491367
    },
    {
      "N": 1024,
      "delta": 0.64,
      "count": 269,
      "f": 0.13134765625,
      "lim": 0.13098988043445464,
      "err": 0.0003577758155453581
    },
    {
      "N": 4096,
      "delta": 0.01,
      "count": 131,
      "f": 0.0159912109375,
      "lim": 0.015922133236660353,
      "err": 0.00006907770083964745
    },
    {
      "N": 4096,
      "delta": 0.04,
      "count": 261,
      "f": 0.0318603515625,
      "lim": 0.03188428042925994,
      "err": 0.000023928866759941048
    },
    {
      "N": 4096,
      "delta": 0.16,
      "count": 525,
      "f": 0.0640869140625,
      "lim": 0.06409421684897491,
      "err": 0.0000073027864749136695
    },
    {
      "N": 4096,
      "delta": 0.64,
      "count": 1073,
      "f": 0.1309814453125,
      "lim": 0.13098988043445464,
      "err": 0.000008435121954641911
    }
  ]
}
~~~
Exact executed replay:
~~~javascript
function experiment(){
 const J=1,m=.6,theta=.83,phi=(1+Math.sqrt(5))/2;
 const C=(r=0,i=0)=>[r,i],add=(a,b)=>C(a[0]+b[0],a[1]+b[1]),mul=(a,b)=>C(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),cj=a=>C(a[0],-a[1]),sc=(a,s)=>C(a[0]*s,a[1]*s);
 const M=(a,b)=>Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>add(mul(a[i][0],b[0][j]),mul(a[i][1],b[1][j])))),adj=a=>a.map((r,i)=>r.map((_,j)=>cj(a[j][i])));
 const diag=(a,b)=>[[a,C()],[C(),b]],Z=diag(C(1),C(-1)),I=diag(C(1),C(1)),rz=t=>diag(C(Math.cos(t),Math.sin(t)),C(Math.cos(t),-Math.sin(t))),rx=t=>[[C(Math.cos(t)),C(0,Math.sin(t))],[C(0,Math.sin(t)),C(Math.cos(t))]],ry=t=>[[C(Math.cos(t)),C(Math.sin(t))],[C(-Math.sin(t)),C(Math.cos(t))]];
 const mag=a=>a[0]**2+a[1]**2,md=(a,b)=>Math.max(...a.map((x,i)=>Math.abs(x-b[i])));
 function eigen(A){
  let B=A.map(r=>Float64Array.from(r)),n=B.length;
  for(let s=0;s<40;s++){let mx=0;
   for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){
    let a=B[p][q];mx=Math.max(mx,Math.abs(a));if(Math.abs(a)<1e-13)continue;
    let t0=(B[q][q]-B[p][p])/(2*a),t=(t0>=0?1:-1)/(Math.abs(t0)+Math.hypot(1,t0)),c=1/Math.hypot(1,t),z=t*c;
    B[p][p]-=t*a;B[q][q]+=t*a;B[p][q]=B[q][p]=0;
    for(let k=0;k<n;k++)if(k!==p&&k!==q){let x=B[k][p],y=B[k][q];B[k][p]=B[p][k]=c*x-z*y;B[k][q]=B[q][k]=z*x+c*y;}
   }
   if(mx<1e-12)return Array.from({length:n},(_,i)=>B[i][i]).sort((a,b)=>a-b);
  }throw Error("Jacobi");
 }
 function make(N,kind,seed,cov){
  let state=seed>>>0;const rnd=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296};
  const G=Array.from({length:N},(_,j)=>{if(kind==="uniform")return I;
   let u=kind==="golden"?2*Math.PI*j/phi**2:kind==="nongolden"?2*Math.PI*j/Math.sqrt(2):kind==="power"?2*Math.PI*Math.sqrt(j+1):2*Math.PI*rnd(),v=kind==="random"?Math.PI*rnd():.8*Math.sin(u);
   return M(M(rz(u),rx(v)),ry(.35*Math.cos(2*u)));});
  const n=2*N,A=Array.from({length:2*n},()=>new Float64Array(2*n));
  function put(j,k,B,s){for(let a=0;a<2;a++)for(let b=0;b<2;b++){let x=2*j+a,y=2*k+b,[r,i]=sc(B[a][b],s);A[x][y]+=r;A[x+n][y+n]+=r;A[x+n][y]+=i;A[x][y+n]-=i;}}
  let flip=0,hol=I,comm=0,prev=null;
  for(let j=0;j<N;j++){let k=(j+1)%N,U=M(M(adj(G[j]),j===N-1?rz(theta):I),G[k]);hol=M(hol,U);flip+=mag(U[0][1]);
   if(prev){let a=M(prev,U),b=M(U,prev);for(let x=0;x<2;x++)for(let y=0;y<2;y++)comm+=mag(add(a[x][y],sc(b[x][y],-1)));}prev=U;
   put(j,k,U,-J);put(k,j,adj(U),-J);put(j,j,cov?M(M(adj(G[j]),Z),G[j]):Z,m);}
  let target=M(M(adj(G[0]),rz(theta)),G[0]),holerr=0;for(let a=0;a<2;a++)for(let b=0;b<2;b++)holerr=Math.max(holerr,Math.sqrt(mag(add(hol[a][b],sc(target[a][b],-1)))));
  let sym=0,m2=0,m4=0;for(let a=0;a<2*n;a++)for(let b=0;b<2*n;b++){sym=Math.max(sym,Math.abs(A[a][b]-A[b][a]));m2+=A[a][b]**2;let v=0;for(let c=0;c<2*n;c++)v+=A[a][c]*A[c][b];m4+=v*v;}
  return {eig:eigen(A),m2:m2/(2*n),m4:m4/(2*n),flip:flip/N,holerr,sym,comm:comm/(N-1)};
 }
 let rows=[],maxGauge=0,maxMoment=0,maxM2=0,maxHol=0,maxSym=0,maxTrace=0;
 for(let N of [8,12,16]){
  let ref=[];for(let k=0;k<N;k++)for(let s of [-1,1]){let v=s*m-2*J*Math.cos((2*Math.PI*k+s*theta)/N);ref.push(v,v);}ref.sort((a,b)=>a-b);
  for(let [kind,seed] of [["uniform",1],["golden",1],["nongolden",1],["power",1],...Array.from({length:4},(_,i)=>["random",117+i])]){
   let a=make(N,kind,seed,true),b=make(N,kind,seed,false),g=md(a.eig,ref),d=md(b.eig,ref),pred=-8*J*J*m*m*b.flip,err=Math.abs(b.m4-a.m4-pred);
   let trace=Math.max(...[a,b].map(x=>Math.abs(x.eig.reduce((s,v)=>s+v**4,0)/x.eig.length-x.m4)));
   maxGauge=Math.max(maxGauge,g);maxMoment=Math.max(maxMoment,err);maxM2=Math.max(maxM2,Math.abs(a.m2-b.m2));maxHol=Math.max(maxHol,a.holerr,b.holerr);maxSym=Math.max(maxSym,a.sym,b.sym);maxTrace=Math.max(maxTrace,trace);
   if(g>1e-10||err>1e-10||Math.abs(a.m2-b.m2)>1e-10||a.holerr>1e-10||b.holerr>1e-10||a.sym>1e-10||b.sym>1e-10||trace>1e-9||Math.max(...b.eig.map(Math.abs))>2*J+m+1e-10)throw Error("certificate");
   if(kind==="uniform"&&d>1e-10)throw Error("uniform");
   if(kind!=="uniform"&&b.flip>1e-5&&d<1e-5)throw Error("no contrast");
   rows.push({N,kind,seed,gaugeError:g,fixedAxisSpectralShift:d,meanSpinFlip:b.flip,meanAdjacentCommutatorNormSquared:b.comm,fourthMomentDifference:b.m4-a.m4,pred,error:err});
  }
 }
 let counts=[];for(let N of [256,1024,4096])for(let delta of [.01,.04,.16,.64]){let count=0;for(let k=0;k<N;k++)for(let s of [-1,1])if(s*m-2*J*Math.cos((2*Math.PI*k+s*theta)/N)<=-2*J-m+delta)count++;
  let f=count/(2*N),lim=Math.acos(1-delta/(2*J))/(2*Math.PI),err=Math.abs(f-lim);if(err>1/N)throw Error("count");counts.push({N,delta,count,f,lim,err});}
 return {J,m,theta,eigensystems:2*rows.length,maxGauge,maxMoment,maxM2,maxHol,maxSym,maxTrace,rows,counts};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

RESUME HERE: manager audit fourth moment coefficient, twist sign and edge counting. Retire pure gauge 1D link textures as direct arithmetic generator. Next test a 2D strip with independently specified nontrivial plaquette curvature and flux-free control, count actual modes before arithmetic comparisons. Check other lanes for overlap first. No user notification warranted.
