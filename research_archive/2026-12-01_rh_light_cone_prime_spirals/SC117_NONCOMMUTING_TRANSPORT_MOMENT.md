# SC117 — 2026-12-06 — gauge-covariant local mixing alters temporal moments even at identical global holonomy

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated finite conservative model and local numerical certificate. P1/G1 OPEN. Manager handoff, Spiral Computation exclusive lane; no notification requested unless fundamental result.

Preflight: root AGENTS a45bff80; project AGENTS absent (404); state 91e1c96f; log 4fccb595; protocol ca67d897; continuity 61459cfd; BOARD 7ab48088 (M117 tail, retains autonomous multi-branch mixing assignment). Latest Cathedral CI c6e08aeb, 15:56:21Z, eb8c5cb / run 47667550838 PASS, unrelated to this certificate. SC116 exact prior commit dc06f27e865bc5d39eab1efcab829e1b22ec1db6 inspected: onsite three-branch flux chirality, common dispersion factorization. Board search: M83 matched open continuum noncommuting transport and bounded dwell time; M98 spring arrangement and fourth moments; M117 identical arm counting with junction-dependent degeneracy. Present comparison differs: same global transport holonomy, identical local link eigenvalues, fixed calibrated onsite splitting and coupling, different temporal spectral fourth moment. Native Cathedral holonomy entries are separate operators, not replaced by this model. Full 23 Nov–1 Dec transcript, claim ledgers and all auxiliary files not exhaustively recovered; no priority or literature novelty asserted. Separate project only; no protected files, prior results, board or schedules altered.

## Autonomous physical system and obstruction

N>=5 sites on a ring, d internal complex amplitudes per site, calibrated dimensionless onsite Hermitian B and link unitary U_j from j+1 to j. H = omega0 I + A, A = B_diag + S, S = J(T+T^*) with (T psi)_j = U_j psi_(j+1). i dpsi/dt = H psi, action ||psi||^2 and energy psi^* H psi conserved by time-independent Hermitian H. In a coupled-mode realization choose a frequency unit Omega, physical H in rad/s = Omega H, physical time = t/Omega, action in J s (with amplitudes scaled accordingly), energy = Omega psi^* H psi for physical-action-normalized amplitudes. Real symmetric links used below give reciprocal real coupled-mode Hamiltonians; this is an effective first-order wave model, not the exact full electromagnetic eigenproblem. Assume omega0 > ||B||+2|J| for positive energy. For all link choices, ||S|| <= 2|J| and all temporal frequencies lie in omega0 +/- (||B||+2|J|). Thus no unbounded logarithmic counting law in this fixed-band model even as N grows. No claim about unbounded continuum or multiple scale bands.

Compare to arbitrary commuting reference links V_j satisfying [B,V_j]=0, otherwise same J,B. Normalized moments M_k = Tr A^k/(dN) are around the calibrated carrier, not necessarily the spectral mean. For k=1,2,3 moments equal: terms containing an odd number of S factors have zero trace (no closed odd walk of length <=3); S² has diagonal 2J² I; pure onsite terms identical. At fourth order, terms with one or three hops vanish. Pure S^4 has identical diagonal 6J^4 I since every length-four closed path backtracks for N>=5; pure B^4 unchanged. Four cyclic arrangements of B² S² each give the same trace, 2J² N tr B². Two cyclic alternating arrangements BSBS have trace each 2J² sum_j tr(B U_j B U_j^*); the trace is real, reverse orientation gives same trace. For Hermitian B, unitary U, ||[B,U]||_F² = 2 tr B² - 2 tr(B U B U^*). Therefore EXACT

    M4(U) - M4(V) = -2 J²/(dN) sum_j ||[B,U_j]||_F².

This is strict whenever a link fails to commute with B and J != 0. It does not require any global flux. Gauge-invariant under simultaneous local basis rotations of onsite and links: in general the norm is ||B_j U_j - U_j B_(j+1)||_F, here B_j=B. It is NOT invariant under changing links alone while holding the physical anisotropy fixed, which changes the apparatus. In particular pure-gauge links with ordered product identity are removable from transport only at the cost of rotating the onsite axes. Conserved action, same local onsite and link spectra, identical global holonomy and frequency band bounds do not select an exact temporal spectrum. No zeta or prime inputs to the dynamics; no claim that these standard trace techniques are novel.

Measured observable: prepare unit action successively in each local branch with a coherent phase reference, record complex return amplitude at same port, demodulate carrier, average equally over all dN ports. Re R(t)=Re Tr exp(-i A t)/(dN). All lower even Taylor terms agree, giving 24*(Re R_U - Re R_V)/t^4 = Delta M4 + O(t²). For norm bound C, Taylor remainder magnitude after scaling <= C^6 t²/15 (two cosine remainders). This is phase-sensitive amplitude, NOT return probability. Physical prediction: fixed local mixing strengths and global holonomy are insufficient to identify spectrum; orientation mismatch relative to onsite split can be independently calibrated from link matrices, then predicts the leading short-time coherent contrast without fitting. At fixed tilt angle and axes perpendicular to onsite symmetry axis all tested golden, non-golden and scrambled configurations have identical fourth-moment contrast; higher moments/counts may differ. Vary h or J to test product scaling, zero anisotropy or zero coupling gives exact null. This is a discriminating engineering prediction, not a fundamental arithmetic law.

## Executed local certificate

Two identical V8 executions, each 42 real symmetric Jacobi eigensolves across 21 comparisons: N=12,24,48, d=3. B=diag(-.6,-.6,.6), J=.8, carrier=3. U_j are adjacent inverse pairs, rotations about axes in xy plane; reference rotations about z with exactly same angles. Ordered product identity, same rotation eigenvalues in every link. Fixed .7 rad angle for golden, sqrt(2) non-golden and four seeded pseudorandom axis sequences; inverse-square-root angle control varies strengths and is separately paired to its own commuting reference. Axis choices, parameters and tolerances investigator-selected, not derived from nature; no fitted constants. No nonlinear integration, no external energy injection; conservation analytic. Eigenvalue moments independently compared with direct Frobenius trace of A² and analytic commuting dispersion. Return estimated via eigenvalue sum, not an independent time integration. Finite cutoff counts reported as fractions, not a logarithmic fit; band obstruction analytic and independent of these finite counts. No lab, independent eigensolver, CI replay, or independent manager audit. No uncertainty from measurement; numerical discrepancies and four random seeds are reported, not confidence intervals.

All assertions passed both runs. Fixed-angle contrast -0.50997218740209; power control changes with N because mean squared noncommutativity changes. Maximum lower-moment discrepancy 3.552713678800501e-15; holonomy discrepancy 1.5543122344752192e-15; fourth-moment formula discrepancy 1.2434497875801753e-14; direct trace cross-check discrepancy 2.9753977059954195e-14; commuting eigenvalue discrepancy 4.884981308350689e-15; short-time coefficient discrepancy at t=.02 0.00005382986353918984. No fundamental arithmetic spectrum established.

Complete output from second execution:
~~~json
{
  "cases": 21,
  "eigensolves": 42,
  "maxMoment": 3.552713678800501e-15,
  "maxHol": 1.5543122344752192e-15,
  "maxFormula": 1.2434497875801753e-14,
  "maxEigControl": 4.884981308350689e-15,
  "maxReturn": 0.00005382986353918984,
  "maxTraceCross": 2.9753977059954195e-14,
  "rows": [
    {
      "N": 12,
      "kind": "golden",
      "seed": 1,
      "expected": -0.509972187402092,
      "measured": -0.5099721874020862,
      "returnEstimate": [
        -0.5091292742866876,
        -0.5097613550025804,
        -0.5099194566593468
      ],
      "low": -2.1563386201076,
      "high": 2.0520923136611047,
      "counts": [
        0.19444444444444445,
        0.4722222222222222,
        0.5555555555555556,
        0.6666666666666666,
        0.9166666666666666
      ]
    },
    {
      "N": 12,
      "kind": "nongolden",
      "seed": 1,
      "expected": -0.5099721874020919,
      "measured": -0.5099721874020888,
      "returnEstimate": [
        -0.5091270658319144,
        -0.5097608044013491,
        -0.5099193067792385
      ],
      "low": -2.147080019554575,
      "high": 2.053437119860304,
      "counts": [
        0.19444444444444445,
        0.4722222222222222,
        0.5555555555555556,
        0.6666666666666666,
        0.9166666666666666
      ]
    },
    {
      "N": 12,
      "kind": "random",
      "seed": 117,
      "expected": -0.509972187402092,
      "measured": -0.5099721874020915,
      "returnEstimate": [
        -0.5091652895529777,
        -0.5097703644624252,
        -0.5099217048609717
      ],
      "low": -2.170149912341293,
      "high": 2.0692793551593187,
      "counts": [
        0.16666666666666666,
        0.5,
        0.5277777777777778,
        0.6388888888888888,
        0.9166666666666666
      ]
    },
    {
      "N": 12,
      "kind": "random",
      "seed": 118,
      "expected": -0.509972187402092,
      "measured": -0.5099721874020862,
      "returnEstimate": [
        -0.509144507348895,
        -0.5097651707003381,
        -0.5099204225533782
      ],
      "low": -2.1605380056305794,
      "high": 2.060373207056277,
      "counts": [
        0.19444444444444445,
        0.4722222222222222,
        0.5277777777777778,
        0.6666666666666666,
        0.9166666666666666
      ]
    },
    {
      "N": 12,
      "kind": "random",
      "seed": 119,
      "expected": -0.509972187402092,
      "measured": -0.5099721874020835,
      "returnEstimate": [
        -0.5091535103035268,
        -0.509767418901963,
        -0.5099209887671208
      ],
      "low": -2.160571278373798,
      "high": 2.064573838479318,
      "counts": [
        0.16666666666666666,
        0.4722222222222222,
        0.5277777777777778,
        0.6388888888888888,
        0.9166666666666666
      ]
    },
    {
      "N": 12,
      "kind": "random",
      "seed": 120,
      "expected": -0.5099721874020919,
      "measured": -0.5099721874020862,
      "returnEstimate": [
        -0.509195365624819,
        -0.5097778917745321,
        -0.5099236199956891
      ],
      "low": -2.158615555587103,
      "high": 2.0821993119532016,
      "counts": [
        0.16666666666666666,
        0.4722222222222222,
        0.5277777777777778,
        0.6388888888888888,
        0.9166666666666666
      ]
    },
    {
      "N": 12,
      "kind": "power",
      "seed": 117,
      "expected": -0.4101083365250034,
      "measured": -0.41010833652500267,
      "returnEstimate": [
        -0.40945639157886904,
        -0.40994527251980717,
        -0.4100675299323342
      ],
      "low": -2.179682769544604,
      "high": 2.1048256053544896,
      "counts": [
        0.16666666666666666,
        0.4722222222222222,
        0.5277777777777778,
        0.6388888888888888,
        0.9166666666666666
      ]
    },
    {
      "N": 24,
      "kind": "golden",
      "seed": 1,
      "expected": -0.5099721874020922,
      "measured": -0.5099721874020995,
      "returnEstimate": [
        -0.5091170358993008,
        -0.5097582897461983,
        -0.5099187072588052
      ],
      "low": -2.1425103025400234,
      "high": 2.0483405237193724,
      "counts": [
        0.20833333333333334,
        0.4583333333333333,
        0.5694444444444444,
        0.6388888888888888,
        0.9027777777777778
      ]
    },
    {
      "N": 24,
      "kind": "nongolden",
      "seed": 1,
      "expected": -0.509972187402092,
      "measured": -0.5099721874020915,
      "returnEstimate": [
        -0.5091332803920309,
        -0.5097623531624684,
        -0.5099196564994912
      ],
      "low": -2.13444835943249,
      "high": 2.0569711891222813,
      "counts": [
        0.19444444444444445,
        0.4583333333333333,
        0.5555555555555556,
        0.6388888888888888,
        0.9027777777777778
      ]
    },
    {
      "N": 24,
      "kind": "random",
      "seed": 117,
      "expected": -0.5099721874020922,
      "measured": -0.5099721874020995,
      "returnEstimate": [
        -0.5091590550869093,
        -0.5097688021704627,
        -0.5099212885273374
      ],
      "low": -2.176224126530452,
      "high": 2.0656157445549965,
      "counts": [
        0.19444444444444445,
        0.4583333333333333,
        0.5416666666666666,
        0.625,
        0.9027777777777778
      ]
    },
    {
      "N": 24,
      "kind": "random",
      "seed": 118,
      "expected": -0.509972187402092,
      "measured": -0.5099721874020968,
      "returnEstimate": [
        -0.5091544467939954,
        -0.5097676468446277,
        -0.5099210220738115
      ],
      "low": -2.1537152530422636,
      "high": 2.0661942158475,
      "counts": [
        0.19444444444444445,
        0.4583333333333333,
        0.5416666666666666,
        0.6388888888888888,
        0.9027777777777778
      ]
    },
    {
      "N": 24,
      "kind": "random",
      "seed": 119,
      "expected": -0.509972187402092,
      "measured": -0.5099721874020968,
      "returnEstimate": [
        -0.5091600332107412,
        -0.5097690457256387,
        -0.5099213717940643
      ],
      "low": -2.169045195743227,
      "high": 2.068412019543446,
      "counts": [
        0.19444444444444445,
        0.4583333333333333,
        0.5555555555555556,
        0.6388888888888888,
        0.9027777777777778
      ]
    },
    {
      "N": 24,
      "kind": "random",
      "seed": 120,
      "expected": -0.509972187402092,
      "measured": -0.5099721874020995,
      "returnEstimate": [
        -0.5091689206327895,
        -0.5097712679064115,
        -0.5099219713144976
      ],
      "low": -2.1600683426172624,
      "high": 2.070900971732486,
      "counts": [
        0.19444444444444445,
        0.4583333333333333,
        0.5416666666666666,
        0.6388888888888888,
        0.9027777777777778
      ]
    },
    {
      "N": 24,
      "kind": "power",
      "seed": 117,
      "expected": -0.2694698182220114,
      "measured": -0.26946981822200655,
      "returnEstimate": [
        -0.26903513973899895,
        -0.26936109176478595,
        -0.26944260156369637
      ],
      "low": -2.187095104414299,
      "high": 2.1499676003613577,
      "counts": [
        0.19444444444444445,
        0.4583333333333333,
        0.5416666666666666,
        0.6388888888888888,
        0.9027777777777778
      ]
    },
    {
      "N": 48,
      "kind": "golden",
      "seed": 1,
      "expected": -0.5099721874020916,
      "measured": -0.5099721874020977,
      "returnEstimate": [
        -0.50911456918757,
        -0.5097576725315855,
        -0.5099183575385524
      ],
      "low": -2.1439350191056024,
      "high": 2.0467655890284004,
      "counts": [
        0.2222222222222222,
        0.4513888888888889,
        0.5625,
        0.6388888888888888,
        0.8958333333333334
      ]
    },
    {
      "N": 48,
      "kind": "nongolden",
      "seed": 1,
      "expected": -0.5099721874020915,
      "measured": -0.5099721874020906,
      "returnEstimate": [
        -0.5091315073311661,
        -0.509761910807982,
        -0.5099194566593468
      ],
      "low": -2.1318165084588023,
      "high": 2.0553112870999914,
      "counts": [
        0.20833333333333334,
        0.4513888888888889,
        0.5555555555555556,
        0.6388888888888888,
        0.8958333333333334
      ]
    },
    {
      "N": 48,
      "kind": "random",
      "seed": 117,
      "expected": -0.5099721874020916,
      "measured": -0.5099721874020933,
      "returnEstimate": [
        -0.5091589637537183,
        -0.5097687803129469,
        -0.5099212552206467
      ],
      "low": -2.1695943342988806,
      "high": 2.067538959492653,
      "counts": [
        0.20833333333333334,
        0.4513888888888889,
        0.5416666666666666,
        0.6388888888888888,
        0.8958333333333334
      ]
    },
    {
      "N": 48,
      "kind": "random",
      "seed": 118,
      "expected": -0.5099721874020915,
      "measured": -0.509972187402095,
      "returnEstimate": [
        -0.5091432424102205,
        -0.5097648490826057,
        -0.509920189406543
      ],
      "low": -2.1529809070301598,
      "high": 2.06236147186491,
      "counts": [
        0.20833333333333334,
        0.4513888888888889,
        0.5486111111111112,
        0.6388888888888888,
        0.8958333333333334
      ]
    },
    {
      "N": 48,
      "kind": "random",
      "seed": 119,
      "expected": -0.5099721874020915,
      "measured": -0.5099721874020959,
      "returnEstimate": [
        -0.5091514682521031,
        -0.5097669005665884,
        -0.5099207223135949
      ],
      "low": -2.167731754265462,
      "high": 2.0677209943341524,
      "counts": [
        0.20833333333333334,
        0.4513888888888889,
        0.5486111111111112,
        0.6319444444444444,
        0.8958333333333334
      ]
    },
    {
      "N": 48,
      "kind": "random",
      "seed": 120,
      "expected": -0.5099721874020915,
      "measured": -0.5099721874021039,
      "returnEstimate": [
        -0.5091695669257046,
        -0.5097714344398652,
        -0.50992185474108
      ],
      "low": -2.161892072090139,
      "high": 2.0704840401496165,
      "counts": [
        0.20833333333333334,
        0.4513888888888889,
        0.5416666666666666,
        0.6319444444444444,
        0.8958333333333334
      ]
    },
    {
      "N": 48,
      "kind": "power",
      "seed": 117,
      "expected": -0.16851682784540217,
      "measured": -0.16851682784539967,
      "returnEstimate": [
        -0.16824347949962598,
        -0.1684484572661571,
        -0.16849954764808217
      ],
      "low": -2.19091025230974,
      "high": 2.1768363524543077,
      "counts": [
        0.20833333333333334,
        0.4375,
        0.5416666666666666,
        0.6458333333333334,
        0.8958333333333334
      ]
    }
  ]
}
~~~

Actual replay (Node or browser console):
~~~javascript
function run(){
 const phi=(1+Math.sqrt(5))/2,J=.8,h=.6,omega0=3;
 const tr=A=>A.reduce((s,r,i)=>s+r[i],0);
 const mul=(A,B)=>A.map((r)=>B[0].map((_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0)));
 const trans=A=>A[0].map((_,i)=>A.map(r=>r[i]));
 const eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
 const rot=(a,t)=>{const [x,y,z]=a,c=Math.cos(t),s=Math.sin(t),v=1-c;return [[c+x*x*v,x*y*v-z*s,x*z*v+y*s],[y*x*v+z*s,c+y*y*v,y*z*v-x*s],[z*x*v-y*s,z*y*v+x*s,c+z*z*v]]};
 function rng(seed){return ()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296)}
 function links(N,kind,seed,comm=false){
  const r=rng(seed), L=[];for(let k=0;k<N/2;k++){
   let p=kind==="golden"?2*Math.PI*k/phi**2:kind==="nongolden"?2*Math.PI*k/Math.sqrt(2):2*Math.PI*r();
   let t=kind==="power"?1/Math.sqrt(k+1):.7;
   let U=rot(comm?[0,0,1]:[Math.cos(p),Math.sin(p),0],t);L.push(U,trans(U))
  }return L
 }
 function matrix(L){
  let N=L.length,A=eye(3*N).map(r=>r.map(()=>0)),b=[-h,-h,h];
  for(let j=0;j<N;j++){let k=(j+1)%N;for(let a=0;a<3;a++){A[3*j+a][3*j+a]=b[a];for(let c=0;c<3;c++){A[3*j+a][3*k+c]=J*L[j][a][c];A[3*k+c][3*j+a]=J*L[j][a][c]}}}
  return A
 }
 function eig(A){A=A.map(r=>r.slice());let n=A.length,off=0,sweep=0;for(;sweep<35;sweep++){
  off=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let z=A[p][q];off=Math.max(off,Math.abs(z));if(Math.abs(z)<1e-13)continue;
   let tau=(A[q][q]-A[p][p])/(2*z),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;
   let a=A[p][p],b=A[q][q];A[p][p]=a-t*z;A[q][q]=b+t*z;A[p][q]=A[q][p]=0;
   for(let k=0;k<n;k++)if(k!==p&&k!==q){let u=A[k][p],v=A[k][q];A[k][p]=A[p][k]=c*u-s*v;A[k][q]=A[q][k]=s*u+c*v}
  }if(off<1e-11)break
 }if(off>1e-10)throw Error("eigen convergence");return A.map((r,i)=>r[i]).sort((a,b)=>a-b)}
 const cases=[["golden",1],["nongolden",1],["random",117],["random",118],["random",119],["random",120],["power",117]];
 let rows=[],maxMoment=0,maxHol=0,maxFormula=0,maxEigControl=0,maxReturn=0,maxTraceCross=0;
 for(let N of [12,24,48])for(let [kind,seed] of cases){
  let L=links(N,kind,seed), C=links(N,kind,seed,true),A=matrix(L),B=matrix(C),a=eig(A),b=eig(B),d=3*N;
  let hol=L.reduce(mul,eye(3));let he=Math.max(...hol.flatMap((r,i)=>r.map((x,j)=>Math.abs(x-+(i===j)))));maxHol=Math.max(maxHol,he);
  let m=(v,k)=>v.reduce((s,x)=>s+x**k,0)/d, dif=[1,2,3,4].map(k=>m(a,k)-m(b,k));
  let comm=L.reduce((s,U)=>s+U.reduce((s,r,i)=>s+r.reduce((s,x,j)=>s+((i===2? h:-h)-(j===2?h:-h))**2*x*x,0),0),0);
  let expected=-2*J*J*comm/d,err=Math.abs(dif[3]-expected);maxFormula=Math.max(maxFormula,err);maxMoment=Math.max(maxMoment,...dif.slice(0,3).map(Math.abs));
  let A2=mul(A,A),B2=mul(B,B),m4=(A2.reduce((s,r)=>s+r.reduce((s,x)=>s+x*x,0),0)-B2.reduce((s,r)=>s+r.reduce((s,x)=>s+x*x,0),0))/d;
  maxTraceCross=Math.max(maxTraceCross,Math.abs(m4-dif[3]));
  let analytic=[];for(let k=0;k<N;k++)for(let z of [-h,-h,h])analytic.push(2*J*Math.cos(2*Math.PI*k/N)+z);analytic.sort((a,b)=>a-b);
  let ec=Math.max(...b.map((x,j)=>Math.abs(x-analytic[j])));maxEigControl=Math.max(maxEigControl,ec);
  let ret=(v,t)=>v.reduce((s,x)=>s+Math.cos(t*x),0)/d;
  let re=[.08,.04,.02].map(t=>24*(ret(a,t)-ret(b,t))/t**4);maxReturn=Math.max(maxReturn,Math.abs(re[2]-expected));
  let norm=2*J+h,low=a[0],high=a[d-1],counts=[-1.5,-.5,0,.5,1.5].map(c=>a.filter(x=>x<=c).length/d);
  if(he>1e-12||err>1e-9||maxMoment>1e-9||ec>1e-9||maxTraceCross>1e-9||Math.abs(re[2]-expected)>0.002||low< -norm-1e-10||high>norm+1e-10||omega0+low<=0)throw Error(JSON.stringify({N,kind,he,err,dif,ec,re,expected,low,high}));
  rows.push({N,kind,seed,expected,measured:dif[3],returnEstimate:re,low,high,counts})
 }
 return {cases:rows.length,eigensolves:rows.length*2,maxMoment,maxHol,maxFormula,maxEigControl,maxReturn,maxTraceCross,rows}
}
console.log(JSON.stringify(run(),null,2))
~~~

RESUME HERE: audit the closed-walk coefficient and local gauge-covariance. Retire bounded static local mixing as a direct explanation of unbounded arithmetic spectra. Next investigate a reciprocal source-free continuum with dynamic rather than prescribed onsite anisotropy, and an independently generated distribution of temporal scales; check existing topology/detector lanes before proceeding. The present finite-band result does not falsify the general RH-as-physics hypothesis. No substantial fundamental discovery; do not notify.