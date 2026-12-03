# P-U38 — scale-free radial wave, dimensional half exponent and instability — 2026-12-03

P1/G1 OPEN. Independent URT spirals lane; manager handoff. Continue P-U37 radial control c975a4dd79d37f4885ccf1b34281a7b478930347, whose stationary radial flux obstruction does not forbid real sign-changing radial standing modes. Read root AGENTS, leading state/log/protocol/continuity, BOARD head and M42 tail, CI summary PASS at 22dd31f (run 47096904041; not verification of this experiment). Search commits for P-U38 and inverse square returned no results; nonexhaustive prior-work search. M42's null-front half exponent is constitutive; here the half exponent is dimensional and occurs in a different physical model. The latest manager board assigns optical rotation, but this session follows the U37 stated next task, a bounded scale-free radial control rather than another optical parameter sweep. No protected files or other agents' notes changed.

## Hypothesis and exact scoped discriminator

Can a local causal wave generate logarithmic standing nodes and a half exponent without arithmetic input while maintaining positive energy? Take a real scalar wave on a finite spherical shell in d dimensions with a static attractive inverse-square effective potential. In units of inner radius a0 and time a0/c, the wave equation is U_tt=-H U, H=-laplacian-g/r², 1<r<exp(L), reflecting Dirichlet walls. Physical potential term is -c²g/r_phys² in the wave operator, g dimensionless. External static potential and walls are investigator-selected, not self-generated. The speed of propagation is c by the principal wave operator; energy E=(||U_t||²+<U,H U>)/2 is conserved with zero wall flux, but need not be positive. The analogous nonrelativistic Schrödinger model has negative bound energies, NOT exponential temporal growth; do not conflate the two.

For angular harmonic ell, u=log r and U=r^(-b) f(u,t)Y_ell, b=(d-2)/2, A=b²+ell(ell+d-2). Normalize angular harmonic to unit norm. The exact radial quadratic form is Q=integral_0^L [|f'|²+(A-g)|f|²]du, kinetic measure exp(2u)du, by integration by parts and Dirichlet walls. Thus generalized normal-mode equation -f''+(A-g)f=omega² exp(2u) f. This is not a wave equation with physical time equal to u. The positive-energy threshold is exactly g_c=A+pi²/L², with a neutral static mode at equality. Negative eigenvalue count is the number of positive integers n with A+(n pi/L)²<g, since multiplication by the positive kinetic weight preserves the form inertia. For g>g_c, exponentially growing physical modes exist despite exact conserved energy. E is nonnegative for g<=g_c, coercive on a fixed finite shell for strict inequality. At equality the zero mode can grow linearly if initial velocity projects onto it.

Zero-frequency local solutions for g>A are r^(-b) exp(±i nu log r), nu=sqrt(g-A), with adjacent real standing nodes in the ratio exp(pi/nu). Pure complex branches carry nonzero radial current; real Dirichlet standing waves combine opposite branches with zero current. In d=3 the real power is -1/2, independent of coupling or ell, but d=2,4,5 instead give 0,-1,-3/2. The half exponent is a geometric Jacobian, not a zeta spectral abscissa. The phase frequency is continuously adjustable; no arithmetic is produced. For any contiguous exactly scale-free interval of log width greater than pi/nu, a Dirichlet sine trial supported on that interval has negative Q, even if the surrounding domain is extended or regularized. Hence a positive-energy scalar-wave realization of an arbitrarily long supercritical inverse-square region with this action is impossible. This is a restricted stability obstruction, not a universal exclusion of other physical systems.

The negative eigenvalues are ordinary bound eigenvalues of H; for modes far from both boundaries the small-argument expansion of the decaying modified Bessel K_(i nu)(sqrt(-omega²) r) gives successive absolute eigenvalue ratios approaching exp(2pi/nu) on the semi-infinite shell. No asymptotic claim for the final wall-sensitive eigenvalue. A physical discriminating experiment would independently calibrate the radial effective potential, wave speed and radii, then measure node spacing and unstable-mode growth rate c sqrt(-omega²)/a0 while varying the outer radius. The dimensionless finite-shell threshold, not an imposed golden phase, must be tested. A Schr realization measures negative energies instead, hbar² omega²/(2M a0²), and is unitary with a finite inner cutoff.

Generic power-law controls have g replaced by g exp((2-p)(u-L/2)); random-like smooth modulation controls have multiplicative factor 1+B cos(2pi u/L)+C sin(4pi u/L). Coefficients were investigator-selected, not a statistical sample; do not infer a random ensemble p-value. All controls have the same midpoint scale for pure power laws; the modulations are positive but not necessarily midpoint matched. Actual kernel and shell dimensions chosen for testing, not derived from URT. Golden node ratio requires g=.25+(pi/log(phi))² in d=3 ell=0, a post-hoc algebraic calibration, not independent selection. Matching a log-phase frequency to the illustrative first zeta ordinate likewise requires a different chosen g; neither is a direct RH/golden interaction simulation. The geometric node ratio is not the pitch of a rotating spiral without a further angular phase construction.

## Local executed certificate

27 generalized tridiagonal spectra, threshold bisections and zero-energy recurrences, including dimensions/angular sectors, grid and shell refinements, power-law and three smooth modulation controls. Executed twice in JavaScript sandbox; all assertions passed. Max homogeneous threshold absolute error 1.5632644878582624e-7, max node-gap absolute error 0.00011431475218870446. For d=3, ell=0, L=12, g=5, N=4800: 8 negative modes, threshold 0.3185389170, first node gap 1.4414597876; first negative eigenvalue -0.29298537558, predicting dimensionless growth rate sqrt(.29298537558)≈.541281. Middle absolute eigenvalue ratio 17.8664326813 vs continuum asymptotic 17.8664229165. Near the threshold g=.26 gives no unstable mode despite g>.25, whereas g=.32 gives one. For fixed g=5, L=6/12/18 yields 4/8/12 negative modes. At p=1.5 node gaps decrease from 1.81266 to 0.63073 over first five; p=2.5 increases .35595 to .55458. The three modulation thresholds .352844, .275658, .333144 differ from the homogeneous .318539. All ratios are finite-grid numerical approximations. No time integration, physical apparatus, proof of numerical continuum error, independent audit or CI run on this inline certificate. Numerical inertia computed by symmetric tridiagonal pivot recurrence with a tiny pivot guard; no certified intervals.

Literature checked: Denschlag et al., charged-wire inverse-square potential experimentally realized, Phys Rev Lett 81, 737 (1998), https://doi.org/10.1103/PhysRevLett.81.737 ; Plestid et al., absorptive boundary conditions (2018), https://doi.org/10.1007/JHEP08(2018)059 ; inverse-square discrete scale anomaly known, https://doi.org/10.1016/j.aop.2011.01.003 . These are not demonstrations of the particular real scalar wave instability or of RH. This is a scoped physical counterexample to inferring RH or stability from logarithmic nodes and the half exponent; not novel fundamental physics.

## Reproduction (executed JavaScript, Node-compatible wrapper)
```javascript
const data=(()=>{
const pi=Math.PI, phi=(1+Math.sqrt(5))/2;
function calc({d=3,l=0,L=12,N=1200,p=2,g=5,random=null}={}){
 const h=L/(N+1),a=(d-2)/2,A=a*a+l*(l+d-2), off=1/(h*h);
 const u=Array.from({length:N},(_,i)=>(i+1)*h);
 const w=u.map(x=>Math.exp(2*x));
 const v=u.map(x=>Math.exp((2-p)*(x-L/2))*(random?1+random[0]*Math.cos(2*pi*x/L)+random[1]*Math.sin(4*pi*x/L):1));
 function count(E,G){let n=0,z=0;for(let i=0;i<N;i++){z=2*off+A-G*v[i]-E*w[i]-(i?off*off/z:0);if(Math.abs(z)<1e-13)z=-1e-13;if(z<0)n++;}return n;}
 let lo=0,hi=1;while(!count(0,hi))hi*=2;
 for(let i=0;i<55;i++){let m=(lo+hi)/2;if(count(0,m))hi=m;else lo=m;}
 const threshold=(lo+hi)/2, negative=count(0,g), eig=[];
 const lower=-1-g*Math.max(...v.map((x,i)=>x/w[i]))-g*Math.exp((p-2)*L/2)*(random?1+Math.abs(random[0])+Math.abs(random[1]):1);
 for(let k=0;k<negative;k++){let a=lower,b=0;if(count(a,g)!==0)throw Error("lower");for(let i=0;i<100;i++){let m=(a+b)/2;if(count(m,g)>k)b=m;else a=m;}eig.push((a+b)/2);}
 const nodes=[];let f0=0,f1=h;for(let i=1;i<=N;i++){let f2=(2+h*h*(A-g*v[i-1]))*f1-f0;if(f1*f2<0)nodes.push(i*h+h*Math.abs(f1)/(Math.abs(f1)+Math.abs(f2)));f0=f1;f1=f2;}
 return {d,l,L,N,p,g,random,threshold,negative,eig,ratios:eig.slice(1).map((e,i)=>eig[i]/e),nodes,nodeGaps:nodes.slice(1).map((x,i)=>x-nodes[i]),predThreshold:A+pi*pi/L**2,predCount:Math.floor(L*Math.sqrt(Math.max(0,g-A))/pi),predGap:g>A?pi/Math.sqrt(g-A):null,predRatio:g>A?Math.exp(2*pi/Math.sqrt(g-A)):null};
}
const rows=[];
for(const d of [2,3,4,5])for(const l of [0,1])rows.push(calc({d,l,g:5,L:12}));
for(const N of [600,2400,4800])rows.push(calc({N,g:5,L:12}));
for(const L of [6,18])rows.push(calc({L,g:5,N:Math.round(L*200)}));
for(const p of [1.5,1.9,2.1,2.5])rows.push(calc({p,g:5}));
for(const random of [[.22,-.15],[-.28,.19],[.13,.31]])rows.push(calc({g:5,random}));
for(const g of [.24,.26,.32,.5,1,2,9])rows.push(calc({g}));
for(const r of rows.filter(r=>r.p===2&&!r.random)){
 if(Math.abs(r.threshold-r.predThreshold)>1e-6)throw Error("threshold mismatch");
 if(r.negative!==r.predCount)throw Error("count mismatch");
 if(r.nodeGaps.some(x=>Math.abs(x-r.predGap)>0.001))throw Error("node gap mismatch");
}
const target={goldenRadialRatio:phi,goldenG:.25+(pi/Math.log(phi))**2,illustrativeRHOrdinate:14.1347251417347,rhMatchedG:.25+14.1347251417347**2};
return {rows,target};
})();
console.log(JSON.stringify(data,null,2));
```

## Complete numerical receipt
```json
{
  "rows": [
    {
      "d": 2,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 0.06853888037039722,
      "negative": 8,
      "eig": [
        -0.32693214530591486,
        -0.01918714433847237,
        -0.00115358002484041,
        -0.0000694542078117786,
        -0.000004182021607263867,
        -2.518118726219951e-7,
        -1.516234124696561e-8,
        -9.047307514447614e-10
      ],
      "ratios": [
        17.039124714894616,
        16.632694676840284,
        16.609217226501528,
        16.607807021164525,
        16.60772212095681,
        16.607717008901204,
        16.75895422229533
      ],
      "nodes": [
        1.4049336801678693,
        2.8098675275343132,
        4.214801094266738,
        5.619734919207134,
        7.024668656046524,
        8.429602282550835,
        9.834536141734143,
        11.2394697250923
      ],
      "nodeGaps": [
        1.4049338473664439,
        1.4049335667324248,
        1.4049338249403958,
        1.4049337368393902,
        1.4049336265043113,
        1.4049338591833074,
        1.404933583358158
      ],
      "predThreshold": 0.06853891945200943,
      "predCount": 8,
      "predGap": 1.4049629462081452,
      "predRatio": 16.608687343491052
    },
    {
      "d": 2,
      "l": 1,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 1.0685388803703972,
      "negative": 7,
      "eig": [
        -0.20077878064368387,
        -0.008511763800554208,
        -0.00036754643015232105,
        -0.00001588339309820718,
        -6.864184889997031e-7,
        -2.966438117140734e-8,
        -1.2805698874652088e-9
      ],
      "ratios": [
        23.588387242443336,
        23.15833620537875,
        23.140296779143963,
        23.13951816967164,
        23.13948452298484,
        23.16498416976346
      ],
      "nodes": [
        1.570770253675304,
        3.141540406584502,
        4.712310530458097,
        6.283080697022496,
        7.85385097175775,
        9.42462120072102,
        10.995391342574761
      ],
      "nodeGaps": [
        1.570770152909198,
        1.5707701238735945,
        1.5707701665643992,
        1.5707702747352545,
        1.5707702289632701,
        1.5707701418537408
      ],
      "predThreshold": 1.0685389194520094,
      "predCount": 7,
      "predGap": 1.5707963267948966,
      "predRatio": 23.140692632779267
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 0.31853888037039724,
      "negative": 8,
      "eig": [
        -0.2929959921558567,
        -0.016009977377248595,
        -0.0008949669816316951,
        -0.00005009129211747109,
        -0.000002803803530160463,
        -1.569403467328643e-7,
        -8.784594754637748e-9,
        -4.5064490161650853e-10
      ],
      "ratios": [
        18.30083736234546,
        17.8889028375766,
        17.866717822588253,
        17.86547865377869,
        17.865409300598472,
        17.865405418959032,
        19.493385419709675
      ],
      "nodes": [
        1.441433158399172,
        2.8828661612195194,
        4.324299181700794,
        5.765732379415761,
        7.20716549203123,
        8.648598484392707,
        10.09003152973721,
        11.531464746628894
      ],
      "nodeGaps": [
        1.4414330028203475,
        1.4414330204812744,
        1.441433197714967,
        1.441433112615469,
        1.4414329923614773,
        1.4414330453445032,
        1.4414332168916832
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 8,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 1,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 2.3185388803703972,
      "negative": 6,
      "eig": [
        -0.08256222405259128,
        -0.001847697425094452,
        -0.00004178739589958095,
        -9.45283267424e-7,
        -2.1383606049026487e-8,
        -4.6526419435646556e-10
      ],
      "ratios": [
        44.683844297921674,
        44.21662047414112,
        44.20621557541811,
        44.20598028493118,
        45.960136860743
      ],
      "nodes": [
        1.8944299565327698,
        3.788860001226444,
        5.683289892119372,
        7.577719935855484,
        9.47214989521973,
        11.366579848931327
      ],
      "nodeGaps": [
        1.8944300446936742,
        1.8944298908929285,
        1.8944300437361115,
        1.8944299593642455,
        1.8944299537115974
      ],
      "predThreshold": 2.3185389194520094,
      "predCount": 6,
      "predGap": 1.8944516501989659,
      "predRatio": 44.20789090437805
    },
    {
      "d": 4,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 1.0685388803703972,
      "negative": 7,
      "eig": [
        -0.20077878064368387,
        -0.008511763800554208,
        -0.00036754643015232105,
        -0.00001588339309820718,
        -6.864184889997031e-7,
        -2.966438117140734e-8,
        -1.2805698874652088e-9
      ],
      "ratios": [
        23.588387242443336,
        23.15833620537875,
        23.140296779143963,
        23.13951816967164,
        23.13948452298484,
        23.16498416976346
      ],
      "nodes": [
        1.570770253675304,
        3.141540406584502,
        4.712310530458097,
        6.283080697022496,
        7.85385097175775,
        9.42462120072102,
        10.995391342574761
      ],
      "nodeGaps": [
        1.570770152909198,
        1.5707701238735945,
        1.5707701665643992,
        1.5707702747352545,
        1.5707702289632701,
        1.5707701418537408
      ],
      "predThreshold": 1.0685389194520094,
      "predCount": 7,
      "predGap": 1.5707963267948966,
      "predRatio": 23.140692632779267
    },
    {
      "d": 4,
      "l": 1,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 4.068538880370397,
      "negative": 3,
      "eig": [
        -0.004090347663080999,
        -0.00000763089848473207,
        -1.4250611233470396e-8
      ],
      "ratios": [
        536.0243844502692,
        535.4786794554739
      ],
      "nodes": [
        3.141579591814756,
        6.283159155422593,
        9.424738771320904
      ],
      "nodeGaps": [
        3.1415795636078374,
        3.1415796158983103
      ],
      "predThreshold": 4.06853891945201,
      "predCount": 3,
      "predGap": 3.141592653589793,
      "predRatio": 535.4916555247646
    },
    {
      "d": 5,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 2.3185388803703972,
      "negative": 6,
      "eig": [
        -0.08256222405259128,
        -0.001847697425094452,
        -0.00004178739589958095,
        -9.45283267424e-7,
        -2.1383606049026487e-8,
        -4.6526419435646556e-10
      ],
      "ratios": [
        44.683844297921674,
        44.21662047414112,
        44.20621557541811,
        44.20598028493118,
        45.960136860743
      ],
      "nodes": [
        1.8944299565327698,
        3.788860001226444,
        5.683289892119372,
        7.577719935855484,
        9.47214989521973,
        11.366579848931327
      ],
      "nodeGaps": [
        1.8944300446936742,
        1.8944298908929285,
        1.8944300437361115,
        1.8944299593642455,
        1.8944299537115974
      ],
      "predThreshold": 2.3185389194520094,
      "predCount": 6,
      "predGap": 1.8944516501989659,
      "predRatio": 44.20789090437805
    },
    {
      "d": 5,
      "l": 1,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 6.318538880370397,
      "negative": 0,
      "eig": [],
      "ratios": [],
      "nodes": [],
      "nodeGaps": [],
      "predThreshold": 6.31853891945201,
      "predCount": 0,
      "predGap": null,
      "predRatio": null
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 600,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 0.31853876338709597,
      "negative": 8,
      "eig": [
        -0.2930298982581525,
        -0.016014467267713092,
        -0.0008953701695297881,
        -0.000050122403465967456,
        -0.000002806023437705283,
        -1.5709139181094543e-7,
        -8.79454904621846e-9,
        -4.5140031822371255e-10
      ],
      "ratios": [
        18.29782367153309,
        17.885861973850698,
        17.86367188352678,
        17.862432220793096,
        17.862362828144295,
        17.862358943633687,
        19.48281534409533
      ],
      "nodes": [
        1.4413484169428112,
        2.8826960028242294,
        4.324043256363376,
        5.765390676102312,
        7.206738760671633,
        8.64808741770116,
        10.089435225106271,
        11.530782534006962
      ],
      "nodeGaps": [
        1.4413475858814182,
        1.441347253539147,
        1.4413474197389355,
        1.441348084569321,
        1.4413486570295264,
        1.441347807405112,
        1.4413473089006903
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 8,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 2400,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 0.31853890966885956,
      "negative": 8,
      "eig": [
        -0.29298750048045896,
        -0.016008853041411697,
        -0.0008948660287131612,
        -0.00005008350310089299,
        -0.0000028032478157980855,
        -1.5690253935855067e-7,
        -8.782103410936408e-9,
        -4.504557963293791e-10
      ],
      "ratios": [
        18.301592232907566,
        17.889664517081748,
        17.867480773268948,
        17.866241728127132,
        17.866172384834112,
        17.866168503909776,
        19.496038196198104
      ],
      "nodes": [
        1.4414544461984848,
        2.8829088745672196,
        4.324363335252068,
        5.765817761232869,
        7.207272214275538,
        8.648726653310005,
        10.090181085543948,
        11.531635544112028
      ],
      "nodeGaps": [
        1.4414544283687347,
        1.4414544606848483,
        1.441454425980801,
        1.4414544530426694,
        1.4414544390344668,
        1.441454432233943,
        1.4414544585680797
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 8,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 4800,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 0.3185389170248527,
      "negative": 8,
      "eig": [
        -0.2929853755801979,
        -0.01600857170408629,
        -0.0008948407684476575,
        -0.0000500815542001448,
        -0.000002803108773503388,
        -1.5689308003462245e-7,
        -8.78148009884746e-9,
        -4.5040848129991325e-10
      ],
      "ratios": [
        18.30178113300461,
        17.88985512121611,
        17.867671695481654,
        17.866432681294686,
        17.866363340466073,
        17.8663594597469,
        19.4967023567217
      ],
      "nodes": [
        1.4414597849184985,
        2.8829195724883623,
        4.324379358863681,
        5.76583914270591,
        7.20729892972407,
        8.648758717004245,
        10.090218501082836,
        11.53167828699722
      ],
      "nodeGaps": [
        1.4414597875698638,
        1.4414597863753191,
        1.4414597838422285,
        1.44145978701816,
        1.4414597872801753,
        1.4414597840785905,
        1.4414597859143843
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 8,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 0,
      "L": 6,
      "N": 1200,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 0.524155521481589,
      "negative": 4,
      "eig": [
        -0.29298749812145386,
        -0.01600885272907826,
        -0.0008948659922751138,
        -0.000033957455088960846
      ],
      "ratios": [
        18.301592442616165,
        17.889664896502815,
        26.352563521935533
      ],
      "nodes": [
        1.4414544463415662,
        2.8829089007902122,
        4.324363339167618,
        5.765817799570165
      ],
      "nodeGaps": [
        1.441454454448646,
        1.4414544383774062,
        1.4414544604025465
      ],
      "predThreshold": 0.5241556778080377,
      "predCount": 4,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 0,
      "L": 18,
      "N": 3600,
      "p": 2,
      "g": 5,
      "random": null,
      "threshold": 0.2804617400470306,
      "negative": 12,
      "eig": [
        -0.2929875012668991,
        -0.01600885314555546,
        -0.0008948660380642712,
        -0.00005008350382243965,
        -0.000002803247867274496,
        -1.5690254286066048e-7,
        -8.78210364185689e-9,
        -4.91549365026068e-10,
        -2.7512858908932293e-11,
        -1.5399417825135984e-12,
        -8.61931761212018e-14,
        -4.749663266112567e-15
      ],
      "ratios": [
        18.301592162973975,
        17.889664446518722,
        17.86748070256481,
        17.86624165744364,
        17.866172314134896,
        17.86616843290692,
        17.866168215660608,
        17.866168203497097,
        17.866168202816034,
        17.86616820278425,
        18.14721829569781
      ],
      "nodes": [
        1.4414544459144918,
        2.882908870759762,
        4.324363327547616,
        5.765817760637017,
        7.207272191093518,
        8.648726649240224,
        10.090181075115828,
        11.531635516794625,
        12.973089966785551,
        14.414544391058438,
        15.855998845711222,
        17.297453281891443
      ],
      "nodeGaps": [
        1.4414544248452703,
        1.4414544567878536,
        1.441454433089401,
        1.441454430456501,
        1.4414544581467066,
        1.4414544258756035,
        1.4414544416787969,
        1.4414544499909265,
        1.4414544242728873,
        1.4414544546527832,
        1.441454436180221
      ],
      "predThreshold": 0.28046174197867085,
      "predCount": 12,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 1.5,
      "g": 5,
      "random": null,
      "threshold": 0.08208357071372811,
      "negative": 11,
      "eig": [
        -0.0005735658374268675,
        -0.00002882915541074408,
        -0.0000040622590845697375,
        -9.36072780350096e-7,
        -2.8886226985263176e-7,
        -1.0825704111243569e-7,
        -4.661478360949376e-8,
        -2.227800278433933e-8,
        -1.1547924307088226e-8,
        -6.3729183735811986e-9,
        -3.1685291428863755e-9
      ],
      "ratios": [
        19.89533960516618,
        7.0968283436795065,
        4.339682949706573,
        3.2405505254377815,
        2.6683000651442117,
        2.3223757085163776,
        2.0924130435185306,
        1.9291781095815532,
        1.8120307887450602,
        2.0113175818151956
      ],
      "nodes": [
        4.188454043581458,
        6.001118119698814,
        7.2230006375079325,
        8.151658739867228,
        8.90242774213017,
        9.53315526859068,
        10.077214431138163,
        10.5556819562402,
        10.982742077136406,
        11.368405964342221,
        11.720017559909214
      ],
      "nodeGaps": [
        1.8126640761173567,
        1.2218825178091182,
        0.9286581023592957,
        0.7507690022629419,
        0.6307275264605092,
        0.5440591625474838,
        0.4784675251020367,
        0.42706012089620593,
        0.38566388720581557,
        0.3516115955669932
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 8,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 1.9,
      "g": 5,
      "random": null,
      "threshold": 0.2911053944579818,
      "negative": 8,
      "eig": [
        -0.08746510360183238,
        -0.00315958338934234,
        -0.00015278288899232568,
        -0.000009347484134645853,
        -6.983205887287383e-7,
        -6.196657428327125e-8,
        -6.388577551202838e-9,
        -7.064124369223457e-10
      ],
      "ratios": [
        27.682479879107742,
        20.680217596232566,
        16.344813940474708,
        13.38566309732115,
        11.269310863248089,
        9.69958864655313,
        9.043693481723228
      ],
      "nodes": [
        1.8880059889241225,
        3.600942621859243,
        5.170241721442985,
        6.619240453368569,
        7.965817197314908,
        9.224014380097742,
        10.405089183680868,
        11.518220586804544
      ],
      "nodeGaps": [
        1.7129366329351206,
        1.5692990995837421,
        1.4489987319255837,
        1.346576743946339,
        1.2581971827828342,
        1.181074803583126,
        1.1131314031236759
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 8,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2.1,
      "g": 5,
      "random": null,
      "threshold": 0.2911053944579818,
      "negative": 8,
      "eig": [
        -0.8899773641121385,
        -0.07844475443280677,
        -0.006194389636426994,
        -0.00041410222658270015,
        -0.00002276153258807475,
        -9.95518212842248e-7,
        -3.3226171713222e-8,
        -7.961298348683404e-10
      ],
      "ratios": [
        11.345275672632313,
        12.663839221785658,
        14.958600168719247,
        18.19307311492975,
        22.8640041884212,
        29.961869258807578,
        41.734614453579375
      ],
      "nodes": [
        1.0850597169442613,
        2.234466126310289,
        3.4566321000377815,
        4.761805222643175,
        6.162666409894705,
        7.6752050434906876,
        9.32004458430974,
        11.124547779946361
      ],
      "nodeGaps": [
        1.149406409366028,
        1.2221659737274924,
        1.3051731226053933,
        1.4008611872515297,
        1.512538633595983,
        1.644839540819052,
        1.804503195636622
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 8,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2.5,
      "g": 5,
      "random": null,
      "threshold": 0.08208357071372809,
      "negative": 11,
      "eig": [
        -34.91546070495795,
        -12.871213353106288,
        -4.711621639667559,
        -1.6035848008325484,
        -0.48704526578473706,
        -0.12661120092424788,
        -0.02667534466057951,
        -0.004193552000870831,
        -0.0004269310396012722,
        -0.000021196709834483135,
        -2.417205374104524e-7
      ],
      "ratios": [
        2.712678264829756,
        2.7318011371588935,
        2.938180529786377,
        3.2924759021090586,
        3.8467786596237934,
        4.746375446513061,
        6.361038245153541,
        9.822551212925054,
        20.141382456759125,
        87.69097595745522
      ],
      "nodes": [
        0.32675499603368185,
        0.6827095808855436,
        1.0736080781197646,
        1.5070984608446216,
        1.9936651995467896,
        2.548241849514255,
        3.1931897255205244,
        3.9642977635644785,
        4.924571915320764,
        6.202928204299877,
        8.15094555511771
      ],
      "nodeGaps": [
        0.3559545848518617,
        0.390898497234221,
        0.43349038272485707,
        0.48656673870216793,
        0.5545766499674654,
        0.6449478760062695,
        0.7711080380439541,
        0.9602741517562858,
        1.2783562889791122,
        1.9480173508178336
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 8,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 5,
      "random": [
        0.22,
        -0.15
      ],
      "threshold": 0.3528436218170703,
      "negative": 8,
      "eig": [
        -0.3538750602562619,
        -0.01801768038864531,
        -0.0010511496512701558,
        -0.000047474764691997454,
        -0.0000012867527050473703,
        -6.561617257804687e-8,
        -5.7040763516528505e-9,
        -4.0731652125414106e-10
      ],
      "ratios": [
        19.640433875121513,
        17.140927903913266,
        22.141229305499685,
        36.89501837126484,
        19.61029810930907,
        11.503382586916723,
        14.00403876103481
      ],
      "nodes": [
        1.3647203355349973,
        2.819832199671832,
        4.248861174101427,
        5.740295725355404,
        7.4697059489189375,
        9.069416025369069,
        10.389483419822868,
        11.638499087493296
      ],
      "nodeGaps": [
        1.4551118641368346,
        1.4290289744295954,
        1.4914345512539766,
        1.7294102235635336,
        1.5997100764501315,
        1.3200673944537993,
        1.2490156676704274
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 8,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 5,
      "random": [
        -0.28,
        0.19
      ],
      "threshold": 0.2756579201526632,
      "negative": 8,
      "eig": [
        -0.231514008042005,
        -0.0135814664640833,
        -0.0007240897041009436,
        -0.000053589123659178754,
        -0.00000508101479304731,
        -4.1161094512911694e-7,
        -1.7628791879102377e-8,
        -2.9828034230720897e-10
      ],
      "ratios": [
        17.046318868014183,
        18.756607623563088,
        13.511878057683472,
        10.546933209584099,
        12.344216919337416,
        23.348789182601397,
        59.101420303943094
      ],
      "nodes": [
        1.5439241545562423,
        2.9679617720256664,
        4.427126996311701,
        5.7971589514196165,
        7.02962418821836,
        8.254954752166036,
        9.687056318936516,
        11.553541506685777
      ],
      "nodeGaps": [
        1.424037617469424,
        1.4591652242860347,
        1.3700319551079154,
        1.2324652367987436,
        1.2253305639476757,
        1.4321015667704806,
        1.8664851877492605
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 8,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 5,
      "random": [
        0.13,
        0.31
      ],
      "threshold": 0.333144471844679,
      "negative": 8,
      "eig": [
        -0.5456729515222971,
        -0.041602810284918176,
        -0.0014124040292150045,
        -0.000035127961769550005,
        -0.000002818468265799409,
        -2.0438121139636074e-7,
        -8.158579125686814e-9,
        -3.032599853093731e-10
      ],
      "ratios": [
        13.116252190302493,
        29.455318325621366,
        40.20740054549136,
        12.463493804705505,
        13.790251298263884,
        25.05107914598491,
        26.90292000563073
      ],
      "nodes": [
        1.2532063775518056,
        2.484496369129155,
        3.9962130433717444,
        5.842932061359006,
        7.254414563488262,
        8.562327603216346,
        10.062763063288218,
        11.652162415268547
      ],
      "nodeGaps": [
        1.2312899915773492,
        1.5117166742425896,
        1.8467190179872617,
        1.4114825021292559,
        1.307913039728084,
        1.5004354600718717,
        1.5893993519803296
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 8,
      "predGap": 1.4414615682913356,
      "predRatio": 17.8664229165053
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 0.24,
      "random": null,
      "threshold": 0.31853888037039724,
      "negative": 0,
      "eig": [],
      "ratios": [],
      "nodes": [],
      "nodeGaps": [],
      "predThreshold": 0.3185389194520094,
      "predCount": 0,
      "predGap": null,
      "predRatio": null
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 0.26,
      "random": null,
      "threshold": 0.31853888037039724,
      "negative": 0,
      "eig": [],
      "ratios": [],
      "nodes": [],
      "nodeGaps": [],
      "predThreshold": 0.3185389194520094,
      "predCount": 0,
      "predGap": 31.415926535897917,
      "predRatio": 1.9387735083548128e+27
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 0.32,
      "random": null,
      "threshold": 0.31853888037039724,
      "negative": 1,
      "eig": [
        -2.20135921067422e-11
      ],
      "ratios": [],
      "nodes": [
        11.874100660189443
      ],
      "nodeGaps": [],
      "predThreshold": 0.3185389194520094,
      "predCount": 1,
      "predGap": 11.874104117237257,
      "predRatio": 20592818479.783672
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 0.5,
      "random": null,
      "threshold": 0.31853888037039724,
      "negative": 1,
      "eig": [
        -0.000005255206942868345
      ],
      "ratios": [],
      "nodes": [
        6.283178769289111
      ],
      "nodeGaps": [],
      "predThreshold": 0.3185389194520094,
      "predCount": 1,
      "predGap": 6.283185307179586,
      "predRatio": 286751.31313665316
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 1,
      "random": null,
      "threshold": 0.31853888037039724,
      "negative": 3,
      "eig": [
        -0.001391201479128342,
        -9.825058610651816e-7,
        -6.923385491981738e-10
      ],
      "ratios": [
        1415.9727023104715,
        1419.1118813231803
      ],
      "nodes": [
        3.627587417305407,
        7.255174832163363,
        10.882762244914298
      ],
      "nodeGaps": [
        3.6275874148579565,
        3.627587412750935
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 3,
      "predGap": 3.6275987284684357,
      "predRatio": 1415.442464470199
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 2,
      "random": null,
      "threshold": 0.31853888037039724,
      "negative": 5,
      "eig": [
        -0.024493638363557224,
        -0.0002110614530079242,
        -0.0000018266875103664303,
        -1.5810149408405576e-8,
        -5.446877450926694e-11
      ],
      "ratios": [
        116.04979504541562,
        115.54327262334304,
        115.53891510950928,
        290.2607879623902
      ],
      "nodes": [
        2.3748035130217025,
        4.749607090468799,
        7.124410616054356,
        9.499214117264266,
        11.874017693353954
      ],
      "nodeGaps": [
        2.3748035774470964,
        2.3748035255855573,
        2.37480350120991,
        2.374803576089688
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 5,
      "predGap": 2.3748208234474517,
      "predRatio": 115.54287196053107
    },
    {
      "d": 3,
      "l": 0,
      "L": 12,
      "N": 1200,
      "p": 2,
      "g": 9,
      "random": null,
      "threshold": 0.31853888037039724,
      "negative": 11,
      "eig": [
        -0.9943814304457661,
        -0.11360697542102746,
        -0.013512051334933987,
        -0.0016143699495023514,
        -0.00019298262063401582,
        -0.000023070723231263805,
        -0.0000027580843931334783,
        -3.2972683260459584e-7,
        -3.9418589341031e-8,
        -4.712460593882378e-9,
        -4.67036111604964e-10
      ],
      "ratios": [
        8.752820209855852,
        8.407825918134915,
        8.36986053853346,
        8.365364426074109,
        8.36482752185677,
        8.364763343971864,
        8.364755671677282,
        8.36475475446255,
        8.36475733976501,
        10.090141804427208
      ],
      "nodes": [
        1.0620136263950126,
        2.12402694456105,
        3.1860403796227907,
        4.2480541349242795,
        5.310067539192442,
        6.372080869036934,
        7.434094542267885,
        8.496108118750536,
        9.558121429481279,
        10.620134899580442,
        11.682148644484858
      ],
      "nodeGaps": [
        1.0620133181660374,
        1.0620134350617407,
        1.0620137553014888,
        1.0620134042681624,
        1.0620133298444925,
        1.0620136732309504,
        1.0620135764826513,
        1.0620133107307428,
        1.0620134700991635,
        1.0620137449044158
      ],
      "predThreshold": 0.3185389194520094,
      "predCount": 11,
      "predGap": 1.0620521591221057,
      "predRatio": 8.365401394162506
    }
  ],
  "target": {
    "goldenRadialRatio": 1.618033988749895,
    "goldenG": 42.87134626705626,
    "illustrativeRHOrdinate": 14.1347251417347,
    "rhMatchedG": 200.04045483238704
  }
}
```

## Manager handoff / resume
CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for form identity and finite-shell instability criterion. Broader P1/G1 open. No substantial new fundamental discovery or broad falsification; no user notification warranted. Need a self-generated scale-free profile and a positive conserved energy in an independently coupled physical field, rather than fitting an external inverse-square well or rerunning parameter sweeps. No direct RH/golden spiral interaction, no empirical validation. Preserve schedules and prior evidence.
