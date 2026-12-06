# AS115 — Exchange, self-repulsion and the robustness of arithmetic-like counting (2026-12-06)

Manager handoff, arithmetic spectrum lane. Status: scoped exact model statements + executed numerical checks; physical identification pending. No RH proof or gate closure. Prior AS114 0dc5d419d4e141a8dee64b6ffb2393730fee73d5 tested cross-Kerr local absorption with individually conserved occupations. This run breaks individual conservation by reciprocal tunneling, and tests whether independent onsite repulsion destroys the E log E law. Preflight AGENTS, openings of state/log/protocol/continuity, BOARD opening, prior exact commit and file; CI de70729 PASS predates this work. Full archive/board not exhaustively scanned. No shared board edit; this note is the handoff.

Physical hypothesis: arithmetic-like state counting might survive reciprocal particle exchange but not generic stable local interactions. Autonomous extended bosonic dimer H/(hbar Omega)=N+g n m+U/2[n(n-1)+m(m-1)]-J(a†b+b†a), N=n+m. Here g,U,J dimensionless, Omega independently calibrated frequency, 0<=J<1, g,U>=0. Energy and total occupation exactly conserved; individual occupations are not if J!=0. Standard onsite/tunneling dimer form is established, e.g. https://doi.org/10.1088/1367-2630/15/11/113012; cross-density term is prescribed, not microscopically derived. No primes or zeta input; synthetic controls replace n*m by n^p*m^p or f(n)f(m), f monotone random from a single seed. Zero-interaction exchange and onsite-only controls.

Exact scoped statement: exchange restricted to N sector has norm JN (diagonalize in symmetric/antisymmetric single-particle modes). For g>0,U=0, min-max bounds H by diagonal (1±J)N+g nm. Each bounding count is E log E/g+O(E) by summing over n (harmonic sum with slope a+gn, a=1±J>0). Thus E log E coefficient survives all fixed J<1 even though individual occupation is not conserved; it is not evidence of an arithmetic dynamical law. With any fixed U>0 the leading count instead is C E+o(E): the homogeneous quadratic form Q=U(n²+m²)/2+g nm dominates all linear terms (including exchange); positive on first quadrant, and rescaled lattice Riemann sums converge to area of Q<=1. C=integral_0^(pi/2) dtheta/(U+g sin(2theta)). The U->0 and E->infinity limits are singular. This is a model-specific robustness obstruction to inferring a universal E log E law from a product-like interaction; not a claim that all physical systems lack it. In the vacuum, local creation a† has exactly the two frequencies Omega(1±J), with equal oscillator strengths for J!=0, independent of g or U; if J=0 the two energies coincide and only one line occurs. This is a direct physical prediction distinct from state counting. Thermal weak local X=a+a† response includes all transitions between adjacent total N sectors. For negative energy differences use absolute frequency and absolute population difference; signed oriented weight sum tends to 1 by [a,a†]=1, whereas positive-frequency total need not be 1. Fourier revival is of the absorption distribution, not a measured time-domain field. No zeta spectral fit or independent arithmetic modes established.

Executed 610 finite-sector eigenvector diagonalizations using cyclic Jacobi, 60 aggregate state counts using tridiagonal Sturm inertia (independent low-sector count checks), 30 thermal response calculations, vacuum line checks and cutoff refinement. The count energy cutoffs intentionally noninteger to avoid trivial integer boundary ties. Model choices: g=1, J=.3/.6, U=.02/.2, power .8/1.2 and one random seed chosen for sensitivity, not fitted. No laboratory data, detector backreaction, spatial continuum, full microscopic derivation, or independent CI replay. Numerical cutoff refinement is a check, not a rigorous global error bound; random control is illustrative. No new fundamental discovery or broad hypothesis falsification. Next: look for independently derived geometries with noncompact or scale-dependent phase-space volume, and test whether a physical readout actually retains its logarithmic growth without a tuned cross-density interaction; avoid repeating Kerr sweeps.

## Replay (Node)
~~~javascript
function run(){
let seed=115;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
const f=[0];for(let i=1;i<=1700;i++)f.push(f[i-1]+.75+.5*rng());
const cases=[{label:"cross only",g:1,u:0,j:0},{label:"cross exchange",g:1,u:0,j:.3},{label:"cross stronger exchange",g:1,u:0,j:.6},{label:"small self repulsion",g:1,u:.02,j:.3},{label:"self repulsion",g:1,u:.2,j:.3},{label:"onsite only",g:0,u:1,j:.3},{label:"power .8",g:1,u:0,j:.3,p:.8},{label:"power 1.2",g:1,u:0,j:.3,p:1.2},{label:"random monotone",g:1,u:0,j:.3,rand:true},{label:"linear exchange",g:0,u:0,j:.3}];
function v(z,n){return z.rand?f[n]:n**(z.p||1)}
function diag(z,N,n){let m=N-n;return N+z.g*v(z,n)*v(z,m)+z.u*(n*(n-1)+m*(m-1))/2}
function off(z,N,n){return -z.j*Math.sqrt((n+1)*(N-n))}
function count(z,K){let total=0;for(let N=0;N<=Math.floor(K/(1-z.j));N++){let q=diag(z,N,0)-K;if(Math.abs(q)<1e-12)q=-1e-12;total+=q<0;for(let n=1;n<=N;n++){q=diag(z,N,n)-K-off(z,N,n-1)**2/q;if(Math.abs(q)<1e-12)q=-1e-12;total+=q<0}}return total}
function eig(z,N){let d=N+1,A=Array.from({length:d},()=>new Float64Array(d)),V=Array.from({length:d},(_,i)=>Float64Array.from({length:d},(_,k)=>+(i===k)));for(let i=0;i<d;i++){A[i][i]=diag(z,N,i);if(i<N)A[i][i+1]=A[i+1][i]=off(z,N,i)}let residual=0;
for(let sweep=0;sweep<80;sweep++){let max=0;for(let p=0;p<d;p++)for(let q=p+1;q<d;q++){let apq=A[p][q];max=Math.max(max,Math.abs(apq));if(Math.abs(apq)<1e-12)continue;let tau=(A[q][q]-A[p][p])/(2*apq),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;A[p][p]-=t*apq;A[q][q]+=t*apq;A[p][q]=A[q][p]=0;for(let k=0;k<d;k++){if(k!==p&&k!==q){let x=A[k][p],y=A[k][q];A[k][p]=A[p][k]=c*x-s*y;A[k][q]=A[q][k]=s*x+c*y}let x=V[k][p],y=V[k][q];V[k][p]=c*x-s*y;V[k][q]=s*x+c*y}}if(max<2e-12)break;if(sweep===79)throw Error("Jacobi nonconvergence")}
let E=A.map((r,i)=>r[i]);for(let i=0;i<d;i++)for(let k=0;k<d;k++){let r=(diag(z,N,k)-E[i])*V[k][i];if(k)r+=off(z,N,k-1)*V[k-1][i];if(k<N)r+=off(z,N,k)*V[k+1][i];residual=Math.max(residual,Math.abs(r))}return {E,V,residual}}
function spec(z,b,M,blocks){let Z=0;for(let N=0;N<=M;N++)for(let e of blocks[N].E)Z+=Math.exp(-b*e);let bins=new Map(),signed=0,total=0,cr=0,ci=0,negative=0;for(let N=0;N<M;N++){let a=blocks[N],c=blocks[N+1];for(let i=0;i<a.E.length;i++)for(let j=0;j<c.E.length;j++){let amp=0;for(let n=0;n<=N;n++)amp+=c.V[n+1][j]*Math.sqrt(n+1)*a.V[n][i];let delta=c.E[j]-a.E[i],w=(Math.exp(-b*a.E[i])-Math.exp(-b*c.E[j]))*amp**2/Z;signed+=w;if(w<0)negative-=w;let W=Math.abs(w),freq=Math.abs(delta);total+=W;let k=Math.round(freq/.05);bins.set(k,(bins.get(k)||0)+W);cr+=W*Math.cos(2*Math.PI*freq);ci+=W*Math.sin(2*Math.PI*freq)}}let vals=[...bins.values()];return {signed,total,negative,active:vals.filter(x=>x/total>1e-5).length,participation:total**2/vals.reduce((s,x)=>s+x*x,0),revival:Math.hypot(cr,ci)/total}}
const K=[32.37,64.37,128.37,256.37,512.37,1024.37];let rows=[];
for(let z of cases){let counts=K.map(k=>count(z,k)),B=Array.from({length:61},(_,N)=>eig(z,N)),a=spec(z,.7,44,B),b=spec(z,.7,60,B),cold=spec(z,8,44,B),vac=B[1].E.slice().sort((a,b)=>a-b),vacerr=Math.max(Math.abs(vac[0]-(1-z.j)),Math.abs(vac[1]-(1+z.j))),vacweights=B[1].V[1].map(x=>x*x),residual=Math.max(...B.map(x=>x.residual)),ref=Math.abs(a.participation/b.participation-1);let check=0;for(let N=0;N<=20;N++)for(let cut of [2.37,13.37,30.37]){let q=diag(z,N,0)-cut;if(Math.abs(q)<1e-12)q=-1e-12;let s=+(q<0);for(let n=1;n<=N;n++){q=diag(z,N,n)-cut-off(z,N,n-1)**2/q;if(Math.abs(q)<1e-12)q=-1e-12;s+=q<0}check=Math.max(check,Math.abs(s-B[N].E.filter(e=>e<=cut).length))}
let area=null;if(z.u>0){area=0;for(let i=0;i<100000;i++){let th=(i+.5)*Math.PI/200000;area+=Math.PI/200000/(z.u+z.g*Math.sin(2*th))}}
rows.push({label:z.label,g:z.g,u:z.u,j:z.j,counts,countPerEnergy:counts.map((c,i)=>c/K[i]),effectiveExponent:Math.log(counts[5]/counts[4])/Math.log(K[5]/K[4]),area,a,b,cold,vac,vacweights,residual,ref,vacerr,check})}
let maxResidual=Math.max(...rows.map(r=>r.residual)),maxRef=Math.max(...rows.map(r=>r.ref)),maxSigned=Math.max(...rows.map(r=>Math.abs(r.b.signed-1))),maxVac=Math.max(...rows.map(r=>r.vacerr)),maxCheck=Math.max(...rows.map(r=>r.check));
if(maxResidual>1e-8||maxRef>1e-2||maxSigned>1e-5||maxVac>1e-12||maxCheck)throw Error(JSON.stringify({maxResidual,maxRef,maxSigned,maxVac,maxCheck}));
return {K,rows,maxResidual,maxRef,maxSigned,maxVac,maxCheck}
}
console.log(JSON.stringify(run(),null,2))
~~~

## Executed results (JavaScript sandbox)
~~~json
{
  "K": [
    32.37,
    64.37,
    128.37,
    256.37,
    512.37,
    1024.37
  ],
  "rows": [
    {
      "label": "cross only",
      "g": 1,
      "u": 0,
      "j": 0,
      "counts": [
        123,
        284,
        649,
        1468,
        3288,
        7268
      ],
      "countPerEnergy": [
        3.7998146431881374,
        4.411993164517632,
        5.055698371893745,
        5.726098997542614,
        6.4172375431816855,
        7.095092593496491
      ],
      "effectiveExponent": 1.1449446411983168,
      "area": null,
      "a": {
        "signed": 0.9999999999993902,
        "total": 0.9999999999993902,
        "negative": 0,
        "active": 15,
        "participation": 2.2568270940579738,
        "revival": 1
      },
      "b": {
        "signed": 0.9999999999999984,
        "total": 0.9999999999999984,
        "negative": 0,
        "active": 15,
        "participation": 2.2568270940569675,
        "revival": 1
      },
      "cold": {
        "signed": 1.0000000000000002,
        "total": 1.0000000000000002,
        "negative": 0,
        "active": 2,
        "participation": 1.0006709253313077,
        "revival": 1
      },
      "vac": [
        1,
        1
      ],
      "vacweights": {
        "0": 0,
        "1": 1
      },
      "residual": 0,
      "ref": 4.4586556668946287e-13,
      "vacerr": 0,
      "check": 0
    },
    {
      "label": "cross exchange",
      "g": 1,
      "u": 0,
      "j": 0.3,
      "counts": [
        123,
        284,
        650,
        1466,
        3287,
        7267
      ],
      "countPerEnergy": [
        3.7998146431881374,
        4.411993164517632,
        5.063488353976786,
        5.718297772750322,
        6.4152858286004255,
        7.094116383728537
      ],
      "effectiveExponent": 1.1451850958276604,
      "area": null,
      "a": {
        "signed": 0.9999999999993717,
        "total": 1.0016696102377436,
        "negative": 0.0008348051191869405,
        "active": 78,
        "participation": 9.749060709882801,
        "revival": 0.32825662841067355
      },
      "b": {
        "signed": 1.0000000000000004,
        "total": 1.0016696102383724,
        "negative": 0.0008348051191869186,
        "active": 78,
        "participation": 9.749060709868376,
        "revival": 0.3282566284111039
      },
      "cold": {
        "signed": 0.9999999999999991,
        "total": 1.0000000000085365,
        "negative": 4.268816190377281e-12,
        "active": 5,
        "participation": 2.0148752802950947,
        "revival": 0.30500527409501976
      },
      "vac": [
        0.7,
        1.3
      ],
      "vacweights": {
        "0": 0.4999999999999999,
        "1": 0.4999999999999999
      },
      "residual": 1.4696157200998474e-12,
      "ref": 1.4797052472204086e-12,
      "vacerr": 0,
      "check": 0
    },
    {
      "label": "cross stronger exchange",
      "g": 1,
      "u": 0,
      "j": 0.6,
      "counts": [
        122,
        284,
        649,
        1467,
        3285,
        7271
      ],
      "countPerEnergy": [
        3.768921841210998,
        4.411993164517632,
        5.055698371893745,
        5.722198385146468,
        6.411382399437906,
        7.098021222800356
      ],
      "effectiveExponent": 1.1468579424186163,
      "area": null,
      "a": {
        "signed": 0.9999999999993038,
        "total": 1.007016441820706,
        "negative": 0.0035082209107026663,
        "active": 95,
        "participation": 14.000564886484664,
        "revival": 0.02465732949015842
      },
      "b": {
        "signed": 0.9999999999999988,
        "total": 1.0070164418214007,
        "negative": 0.0035082209107025666,
        "active": 95,
        "participation": 14.00056488648333,
        "revival": 0.024657329490845793
      },
      "cold": {
        "signed": 0.9999999999999999,
        "total": 1.0000048016430847,
        "negative": 0.0000024008215427078442,
        "active": 7,
        "participation": 2.1564800102338406,
        "revival": 0.7690205182947898
      },
      "vac": [
        0.4,
        1.6
      ],
      "vacweights": {
        "0": 0.4999999999999999,
        "1": 0.4999999999999999
      },
      "residual": 1.3571366253017914e-12,
      "ref": 9.525713551283843e-14,
      "vacerr": 0,
      "check": 0
    },
    {
      "label": "small self repulsion",
      "g": 1,
      "u": 0.02,
      "j": 0.3,
      "counts": [
        105,
        229,
        495,
        1045,
        2159,
        4426
      ],
      "countPerEnergy": [
        3.2437442075996294,
        3.557557868572316,
        3.8560411311053984,
        4.076139953972774,
        4.213751780939555,
        4.320704432968557
      ],
      "effectiveExponent": 1.036180061652124,
      "area": 4.6059913586069445,
      "a": {
        "signed": 0.9999999999999998,
        "total": 1.0014520333040504,
        "negative": 0.0007260166520257904,
        "active": 81,
        "participation": 11.238390768631474,
        "revival": 0.3170314624298227
      },
      "b": {
        "signed": 0.9999999999999998,
        "total": 1.0014520333040504,
        "negative": 0.0007260166520257904,
        "active": 81,
        "participation": 11.238390768631474,
        "revival": 0.3170314624298227
      },
      "cold": {
        "signed": 0.9999999999999999,
        "total": 1.0000000000053062,
        "negative": 2.6530120323762347e-12,
        "active": 5,
        "participation": 2.0148743497296846,
        "revival": 0.3052524553672299
      },
      "vac": [
        0.7,
        1.3
      ],
      "vacweights": {
        "0": 0.4999999999999999,
        "1": 0.4999999999999999
      },
      "residual": 1.2961610036416483e-12,
      "ref": 0,
      "vacerr": 0,
      "check": 0
    },
    {
      "label": "self repulsion",
      "g": 1,
      "u": 0.2,
      "j": 0.3,
      "counts": [
        70,
        140,
        283,
        575,
        1163,
        2345
      ],
      "countPerEnergy": [
        2.162496138399753,
        2.1749262078608047,
        2.204564929500662,
        2.242852127784062,
        2.2698440580049573,
        2.28921190585433
      ],
      "effectiveExponent": 1.0122642195556633,
      "area": 2.3397032742308608,
      "a": {
        "signed": 1.0000000000000002,
        "total": 1.0000704144159154,
        "negative": 0.00003520720796027915,
        "active": 66,
        "participation": 11.198309852393217,
        "revival": 0.14286425389521398
      },
      "b": {
        "signed": 1.0000000000000002,
        "total": 1.0000704144159154,
        "negative": 0.00003520720796027915,
        "active": 66,
        "participation": 11.198309852393217,
        "revival": 0.14286425389521398
      },
      "cold": {
        "signed": 0.9999999999999999,
        "total": 0.9999999999999999,
        "negative": 1.0673894521789843e-20,
        "active": 7,
        "participation": 2.0224078608858633,
        "revival": 0.3078998029579914
      },
      "vac": [
        0.7,
        1.3
      ],
      "vacweights": {
        "0": 0.4999999999999999,
        "1": 0.4999999999999999
      },
      "residual": 1.3831939608445476e-12,
      "ref": 0,
      "vacerr": 0,
      "check": 0
    },
    {
      "label": "onsite only",
      "g": 0,
      "u": 1,
      "j": 0.3,
      "counts": [
        52,
        100,
        204,
        405,
        806,
        1609
      ],
      "countPerEnergy": [
        1.6064257028112452,
        1.5535187199005747,
        1.5891563449404065,
        1.579748020439209,
        1.573081952495267,
        1.5707215166394957
      ],
      "effectiveExponent": 0.9978324568166669,
      "area": 1.5707963267939657,
      "a": {
        "signed": 0.9999999999999984,
        "total": 1.0001154514327264,
        "negative": 0.000057725716364669834,
        "active": 63,
        "participation": 12.76730397588537,
        "revival": 0.06982919578778779
      },
      "b": {
        "signed": 0.9999999999999984,
        "total": 1.0001154514327264,
        "negative": 0.000057725716364669834,
        "active": 63,
        "participation": 12.76730397588537,
        "revival": 0.06982919578778779
      },
      "cold": {
        "signed": 0.9999999999999997,
        "total": 0.9999999999999997,
        "negative": 4.34271420806279e-21,
        "active": 7,
        "participation": 2.022413811501374,
        "revival": 0.3050081880766784
      },
      "vac": [
        0.7,
        1.3
      ],
      "vacweights": {
        "0": 0.4999999999999999,
        "1": 0.4999999999999999
      },
      "residual": 1.4696157200998452e-12,
      "ref": 0,
      "vacerr": 0,
      "check": 0
    },
    {
      "label": "power .8",
      "g": 1,
      "u": 0,
      "j": 0.3,
      "counts": [
        168,
        454,
        1234,
        3341,
        8994,
        24008
      ],
      "countPerEnergy": [
        5.189990732159408,
        7.052974988348609,
        9.612837890472852,
        13.031946015524436,
        17.55372094384917,
        23.436844109062157
      ],
      "effectiveExponent": 1.417218811485104,
      "area": null,
      "a": {
        "signed": 0.999999999999327,
        "total": 1.0011802665451575,
        "negative": 0.0005901332729196233,
        "active": 93,
        "participation": 11.004543597710798,
        "revival": 0.353764010763372
      },
      "b": {
        "signed": 0.9999999999999949,
        "total": 1.0011802665458247,
        "negative": 0.0005901332729196087,
        "active": 93,
        "participation": 11.004543597693127,
        "revival": 0.35376401076374103
      },
      "cold": {
        "signed": 0.9999999999999999,
        "total": 1.000000000005956,
        "negative": 2.9782283164341697e-12,
        "active": 5,
        "participation": 2.01487527943156,
        "revival": 0.3050055473488947
      },
      "vac": [
        0.7,
        1.3
      ],
      "vacweights": {
        "0": 0.4999999999999999,
        "1": 0.4999999999999999
      },
      "residual": 1.3638748192469765e-12,
      "ref": 1.6058265828178264e-12,
      "vacerr": 0,
      "check": 0
    },
    {
      "label": "power 1.2",
      "g": 1,
      "u": 0,
      "j": 0.3,
      "counts": [
        98,
        212,
        442,
        908,
        1846,
        3730
      ],
      "countPerEnergy": [
        3.0274945937596542,
        3.2934596861892182,
        3.443172080704214,
        3.541756055700745,
        3.602865117005289,
        3.6412624344719196
      ],
      "effectiveExponent": 1.0153020538465416,
      "area": null,
      "a": {
        "signed": 0.9999999999993864,
        "total": 1.0020996008648362,
        "negative": 0.0010498004327251249,
        "active": 67,
        "participation": 9.353155771788611,
        "revival": 0.39679953640208643
      },
      "b": {
        "signed": 0.9999999999999999,
        "total": 1.00209960086545,
        "negative": 0.0010498004327250978,
        "active": 67,
        "participation": 9.353155771774423,
        "revival": 0.3967995364024349
      },
      "cold": {
        "signed": 0.9999999999999997,
        "total": 1.0000000000106974,
        "negative": 5.348874440804754e-12,
        "active": 5,
        "participation": 2.0148752801773284,
        "revival": 0.30500531498648586
      },
      "vac": [
        0.7,
        1.3
      ],
      "vacweights": {
        "0": 0.4999999999999999,
        "1": 0.4999999999999999
      },
      "residual": 1.6635581800983346e-12,
      "ref": 1.5167866962428889e-12,
      "vacerr": 0,
      "check": 0
    },
    {
      "label": "random monotone",
      "g": 1,
      "u": 0,
      "j": 0.3,
      "counts": [
        125,
        282,
        647,
        1460,
        3270,
        7241
      ],
      "countPerEnergy": [
        3.861600247142416,
        4.38092279011962,
        5.040118407727662,
        5.694894098373444,
        6.382106680719011,
        7.068734929761708
      ],
      "effectiveExponent": 1.1474961650955147,
      "area": null,
      "a": {
        "signed": 0.9999999999993718,
        "total": 1.0017201435599237,
        "negative": 0.0008600717802772615,
        "active": 76,
        "participation": 9.930914406701506,
        "revival": 0.22653993240534392
      },
      "b": {
        "signed": 0.9999999999999981,
        "total": 1.00172014356055,
        "negative": 0.0008600717802772395,
        "active": 76,
        "participation": 9.930914406686476,
        "revival": 0.22653993240576129
      },
      "cold": {
        "signed": 0.9999999999999996,
        "total": 1.0000000000125506,
        "negative": 6.2756128070935105e-12,
        "active": 5,
        "participation": 2.014874066485735,
        "revival": 0.3047938049089609
      },
      "vac": [
        0.7,
        1.3
      ],
      "vacweights": {
        "0": 0.4999999999999999,
        "1": 0.4999999999999999
      },
      "residual": 1.292577549443126e-12,
      "ref": 1.5134560271690134e-12,
      "vacerr": 0,
      "check": 0
    },
    {
      "label": "linear exchange",
      "g": 0,
      "u": 0,
      "j": 0.3,
      "counts": [
        611,
        2346,
        9193,
        36390,
        144796,
        577660
      ],
      "countPerEnergy": [
        18.87550200803213,
        36.44554916886748,
        71.61330528939783,
        141.94328509576002,
        282.60046450807033,
        563.9173345568496
      ],
      "effectiveExponent": 1.9972394200350154,
      "area": null,
      "a": {
        "signed": 0.9999999932771313,
        "total": 0.9999999932771313,
        "negative": 5.137681714997371e-27,
        "active": 2,
        "participation": 1.9999999999999951,
        "revival": 0.30901699437494784
      },
      "b": {
        "signed": 0.9999999999964251,
        "total": 0.9999999999964251,
        "negative": 5.1376822957689665e-27,
        "active": 2,
        "participation": 1.9999999999999771,
        "revival": 0.3090169943749476
      },
      "cold": {
        "signed": 0.9999999999999998,
        "total": 0.9999999999999998,
        "negative": 8.181779519687747e-34,
        "active": 2,
        "participation": 1.9999999999999993,
        "revival": 0.3090169943749473
      },
      "vac": [
        0.7,
        1.3
      ],
      "vacweights": {
        "0": 0.4999999999999999,
        "1": 0.4999999999999999
      },
      "residual": 9.761358388260533e-13,
      "ref": 9.103828801926284e-15,
      "vacerr": 0,
      "check": 0
    }
  ],
  "maxResidual": 1.6635581800983346e-12,
  "maxRef": 1.6058265828178264e-12,
  "maxSigned": 3.574918139293004e-12,
  "maxVac": 0,
  "maxCheck": 0
}
~~~
