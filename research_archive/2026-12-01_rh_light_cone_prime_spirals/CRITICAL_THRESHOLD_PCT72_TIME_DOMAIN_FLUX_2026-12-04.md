# PCT72 — independent initial-value test of semi-infinite dark-pair flux
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact local energy identity; numerical evidence for linearized initial-value problem. P1/G1 OPEN. Manager handoff: this note. No routine notification.

Preflight: AGENTS.md, RESEARCH_STATE and RESEARCH_LOG heads, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL heads, BOARD M72 tail (critical threshold: semi-infinite dark-pair harmonic convergence and flux), PCT71 commit 7d6adfc774d7c53b7a2bd935ebd417c446b2049a full patch and receipt. No Cathedral modifications. Complete other-lane outgoing Floquet archives not independently reviewed. Distinct discriminant here is real-space time-domain flux through internal bonds following a localized perturbation, not harmonic contact work.

Hypothesis: PCT71 growing Floquet mode might fail to arise from a localized perturbation, or its contact power may not propagate into the lattice. Independently integrate tangent equations from B=1, Bdot=0, every receiver site at rest, and dark orbit D=A, Ddot=0. Infinitesimal-perturbation normalization, not a finite-amplitude autonomous energy claim. PCT71 Hamiltonian and units unchanged. Source acceleration = -c(t)B-k(B-u1), c=1+(p-1)b|D|^(p-2), b=g*2^(1-p/2), D''=-(1+2j)D-b|D|^(p-2)D. Chain obeys nearest-neighbor spring law, terminal free end distant from source. Velocity-Verlet independent of PCT71 harmonic matrix. Measure local flux across bond i,i+1: J=-K(v_i+v_(i+1))(u_(i+1)-u_i)/2. Assign half bond energy to each adjacent site. Then E_tail'=J exactly for finite free-ended chain, and total tangent energy derivative is c' B^2/2. Differentiate kinetic and spring terms; internal bond contributions cancel pairwise leaving interface term. For growing antiperiodic mode cycle-mean demodulated flux equals 2 lambda times demodulated tail energy. In uniform tail dominant harmonic gives ratio of averaged tail energies exp(-2 delta_x/ell), with ell from PCT71 not fitted here; other harmonics and transients cause deviations. Near onset dispersion omega=2 sqrt(K) sin(q/2) gives lambda*ell -> group velocity by analytic continuation of q in z=lambda+i omega. Physical test: excite a localized small perturbation in calibrated oscillator-chain, measure cumulative energy crossing multiple internal bonds and log envelope rate, vary receiver size and material. No prime frequencies, zeta amplitudes or half threshold inserted.

Pilot used trapezoidal c' quadrature and failed p=3 energy ledger (0.03095554) at cusp; corrected using midpoint B^2 times exact step change in c, which converges to same work integral and avoids cusp sampling. Second pilot failed 0.002 ledger threshold at A=1.4 dt=.04 (0.00231870752); refined that pair to .02 and .01 without relaxing tolerance. Final run includes linear, disconnected, random-prefix and generic p=3,6 controls, step halving and chain size refinement. Edge energy diagnostic checks outermost local energy at strobe and final cycles, not rigorous finite propagation bound; harmonic lattice has exponentially small outside-cone tails. Rate fitted to late stroboscopic log norm, not zeta modes. Cumulative energy is dimensionless tangent energy and can grow beyond dark orbit energy because linearization neglects backreaction; actual perturbation must remain small. Average over last three complete dark half-periods using measured rate to demodulate, so balance is not a fully independent rate estimate. Linear control negative fitted late rate is not an exponential decay theorem. No asymptotic stability or nonlinear saturation classification, no lab validation. Investigator-selected physical model, prepared dark orbit, finite durations, approximate work integration, one initial tangent direction and no independent manager audit. No new fundamental physical law, no arithmetic spectrum, no universal threshold.

Summary and full final results:
~~~json
{
  "summary": {
    "runs": 14,
    "ledgerMax": 0.0011992421339681895,
    "tailLedgerMax": 0.00035208402752836746,
    "edgeMax": 7.400619680225817e-132,
    "rateErrorMax": 0.002125209161324554,
    "ratioErrorMax": 0.001655363419577542,
    "flowErrorMax": 0.0018327384680602926,
    "sizeRateDiff": 0
  },
  "comparisons": [
    {
      "A": 0.45,
      "rateError": 0.002125209161324554,
      "refinement": 0.000020083503415042024,
      "pred": [
        1,
        0.5504049589147934,
        0.1237052647800707
      ],
      "ratioError": 0.001655363419577542,
      "vGroup": 0.7943905375886463,
      "lambdaLength": 0.7943918070844663,
      "groupError": 0.0000015980752035083897,
      "flowBalance": [
        0.0016737231654036936,
        0.0018327384680602926,
        0.0005240916299434023
      ]
    },
    {
      "A": 0.5,
      "rateError": 0.0002669946153293776,
      "refinement": 0.000028809381625858818,
      "pred": [
        1,
        0.30946680675757543,
        0.02963754463100622
      ],
      "ratioError": 0.00005110788970102691,
      "vGroup": 0.7915957286775027,
      "lambdaLength": 0.7916308622978634,
      "groupError": 0.000044383286932799676,
      "flowBalance": [
        0.0016298164154428748,
        0.0012577660645286014,
        0.0010794761311479235
      ]
    },
    {
      "A": 0.7,
      "rateError": 0.00010234789202227885,
      "refinement": 0.000005740571255470617,
      "pred": [
        1,
        0.27660310003173133,
        0.040238576444296896
      ],
      "ratioError": 0.00008121925700996094,
      "vGroup": 0.7773574865184948,
      "lambdaLength": 0.7777538017456902,
      "groupError": 0.0005098236449363385,
      "flowBalance": [
        0.00023205010480027675,
        0.0007591721688302383,
        0.0009987950659848402
      ]
    },
    {
      "A": 1.4,
      "rateError": 0.0000687817489726129,
      "refinement": 0.00006569897050157092,
      "pred": [
        1,
        0.3497148635386684,
        0.06070683289192685
      ],
      "ratioError": 0.00005189872818531614,
      "vGroup": 0.6847591121695434,
      "lambdaLength": 0.6885893060661629,
      "groupError": 0.00559349094966273,
      "flowBalance": [
        0.0004853125311951099,
        0.0005383006611127116,
        0.00012809368702862677
      ]
    }
  ],
  "rows": [
    {
      "A": 0.45,
      "p": 4,
      "g": 1,
      "k": 0.25,
      "K": 1,
      "seed": 0,
      "dt": 0.04,
      "T": 1400,
      "N": 1600,
      "H": 2.5860674205227263,
      "rate": 0.002990959651427518,
      "maxLedger": 0.0009178386137946787,
      "maxTailLedger": 0.0003001406019383307,
      "edgeMax": 6.133293388966447e-132,
      "ratios": [
        1,
        0.5503002864396688,
        0.12350111597066023
      ],
      "avgJ": [
        33.42865645203059,
        18.39179873825126,
        4.132672591930108
      ],
      "avgE": [
        5634.935614225771,
        3100.9066825775326,
        695.9208367797005
      ],
      "flowBalance": [
        0.008279218685131843,
        0.008494885407549162,
        0.007271226160750167
      ],
      "bonds": [
        20,
        100,
        300
      ],
      "flux": [
        5676.621747984659,
        3119.399311430991,
        698.8863446414595
      ]
    },
    {
      "A": 0.45,
      "p": 4,
      "g": 1,
      "k": 0.25,
      "K": 1,
      "seed": 0,
      "dt": 0.02,
      "T": 1400,
      "N": 1600,
      "H": 2.5860674205227263,
      "rate": 0.002970876148012476,
      "maxLedger": 0.00022948108702323112,
      "maxTailLedger": 0.00007501163897632373,
      "edgeMax": 7.400619680225817e-132,
      "ratios": [
        1,
        0.5502998684352755,
        0.12350048760994461
      ],
      "avgJ": [
        33.36785966078063,
        18.359403994742674,
        4.125692451838618
      ],
      "avgE": [
        5625.243225736146,
        3095.5706070390256,
        694.7202813029518
      ],
      "flowBalance": [
        0.0016737231654036936,
        0.0018327384680602926,
        0.0005240916299434023
      ],
      "bonds": [
        20,
        100,
        300
      ],
      "flux": [
        5669.704950496549,
        3113.341849766963,
        697.561072083069
      ]
    },
    {
      "A": 0.5,
      "p": 4,
      "g": 1,
      "k": 0.25,
      "K": 1,
      "seed": 0,
      "dt": 0.04,
      "T": 420,
      "N": 700,
      "H": 2.5706713652799196,
      "rate": 0.015508063717313633,
      "maxLedger": 0.001012980920360071,
      "maxTailLedger": 0.0003116945484355209,
      "edgeMax": 0,
      "ratios": [
        1,
        0.3094627635161197,
        0.029636120907730344
      ],
      "avgJ": [
        3483.0468347187157,
        1075.6627934776234,
        103.02439339939954
      ],
      "avgE": [
        112429.80880121738,
        34792.839333213684,
        3331.9834072658837
      ],
      "flowBalance": [
        0.0011730087419646903,
        0.003221405812827885,
        0.003104435447594738
      ],
      "bonds": [
        10,
        40,
        100
      ],
      "flux": [
        116099.7368499556,
        35620.135147369125,
        3392.3717827166847
      ]
    },
    {
      "A": 0.5,
      "p": 4,
      "g": 1,
      "k": 0.25,
      "K": 1,
      "seed": 0,
      "dt": 0.02,
      "T": 420,
      "N": 700,
      "H": 2.5706713652799196,
      "rate": 0.015479254335687774,
      "maxLedger": 0.00025327829772416456,
      "maxTailLedger": 0.00007789312546295016,
      "edgeMax": 0,
      "ratios": [
        1,
        0.3094694195652101,
        0.02963602991864421
      ],
      "avgJ": [
        3465.1082062123187,
        1075.4482662877451,
        102.97084745863752
      ],
      "avgE": [
        112110.21023940347,
        34694.68169012187,
        3322.501544840454
      ],
      "flowBalance": [
        0.0016298164154428748,
        0.0012577660645286014,
        0.0010794761311479235
      ],
      "bonds": [
        10,
        40,
        100
      ],
      "flux": [
        115928.9069620317,
        35504.66814067432,
        3383.086561982539
      ]
    },
    {
      "A": 0.7,
      "p": 4,
      "g": 1,
      "k": 0.25,
      "K": 1,
      "seed": 0,
      "dt": 0.04,
      "T": 180,
      "N": 350,
      "H": 2.497056878873414,
      "rate": 0.0499882125673118,
      "maxLedger": 0.0011992421339681895,
      "maxTailLedger": 0.00035208402752836746,
      "edgeMax": 8.043393941152638e-271,
      "ratios": [
        1,
        0.27662626660598727,
        0.040238544054362245
      ],
      "avgJ": [
        785384.9923281795,
        217107.67878414108,
        31647.1160222692
      ],
      "avgE": [
        7860006.571668218,
        2174284.2734191045,
        316275.22070164833
      ],
      "flowBalance": [
        0.0005476684022066856,
        0.0012397350656392463,
        0.000854741324146816
      ],
      "bonds": [
        5,
        15,
        30
      ],
      "flux": [
        8331352.973968165,
        2202697.1206131284,
        324937.94701461855
      ]
    },
    {
      "A": 0.7,
      "p": 4,
      "g": 1,
      "k": 0.25,
      "K": 1,
      "seed": 0,
      "dt": 0.02,
      "T": 180,
      "N": 350,
      "H": 2.497056878873414,
      "rate": 0.04998247199605633,
      "maxLedger": 0.0002998737886496005,
      "maxTailLedger": 0.00008787922705326901,
      "edgeMax": 1.5562733561554043e-270,
      "ratios": [
        1,
        0.2765806345334601,
        0.04023773461702396
      ],
      "avgJ": [
        782864.4846670193,
        216639.37782410745,
        31461.92819973904
      ],
      "avgE": [
        7829572.944522057,
        2165508.2531219223,
        315044.27830630937
      ],
      "flowBalance": [
        0.00023205010480027675,
        0.0007591721688302383,
        0.0009987950659848402
      ],
      "bonds": [
        5,
        15,
        30
      ],
      "flux": [
        8303039.248205225,
        2191293.498093433,
        324162.11957625253
      ]
    },
    {
      "A": 1.4,
      "p": 4,
      "g": 1,
      "k": 0.25,
      "K": 1,
      "seed": 0,
      "dt": 0.02,
      "T": 80,
      "N": 180,
      "H": 2.1554090353555213,
      "rate": 0.12050225654111481,
      "maxLedger": 0.0005799293503336096,
      "maxTailLedger": 0.00011864931215124353,
      "edgeMax": 2.1284809525821087e-185,
      "ratios": [
        1,
        0.34973097378715734,
        0.06070084910483011
      ],
      "avgJ": [
        9940680.429718476,
        3470732.098851204,
        603112.3805352683
      ],
      "avgE": [
        41183880.224493794,
        14403278.535245866,
        2499896.4990583947
      ],
      "flowBalance": [
        0.0015270010423132667,
        0.00015067498753079477,
        0.0010380188567407586
      ],
      "bonds": [
        2,
        5,
        10
      ],
      "flux": [
        42363897.108603425,
        15394999.445947288,
        2756180.8612224394
      ]
    },
    {
      "A": 1.4,
      "p": 4,
      "g": 1,
      "k": 0.25,
      "K": 1,
      "seed": 0,
      "dt": 0.01,
      "T": 80,
      "N": 180,
      "H": 2.1554090353555213,
      "rate": 0.12056795551161638,
      "maxLedger": 0.00014499326253492953,
      "maxTailLedger": 0.00002969612125074869,
      "edgeMax": 2.418491869642274e-185,
      "ratios": [
        1,
        0.3496967137820232,
        0.06070744907168215
      ],
      "avgJ": [
        9915666.466127006,
        3471028.061492385,
        602169.951015394
      ],
      "avgE": [
        41140620.48151723,
        14386739.785339974,
        2497542.122659111
      ],
      "flowBalance": [
        0.0004853125311951099,
        0.0005383006611127116,
        0.00012809368702862677
      ],
      "bonds": [
        2,
        5,
        10
      ],
      "flux": [
        42319764.86125942,
        15364454.511403264,
        2753293.234811092
      ]
    },
    {
      "A": 0.5,
      "p": 4,
      "g": 0,
      "k": 0.25,
      "K": 1,
      "seed": 0,
      "dt": 0.02,
      "T": 160,
      "N": 350,
      "H": 2.655130397805336,
      "rate": -0.023305037069287923,
      "maxLedger": 0.00008071868606034372,
      "maxTailLedger": 0.00006496518967455956,
      "edgeMax": 0,
      "ratios": [
        1,
        0.9960352954963602,
        0.805395993802057
      ],
      "avgJ": [
        0.00001861697843955808,
        0.00011464053359084305,
        0.006021123136037583
      ],
      "avgE": [
        0.5218231201806824,
        0.5197542457059987,
        0.42027425046681094
      ],
      "flowBalance": [
        1.0007654310662468,
        1.0047321702339993,
        1.3073724458209297
      ],
      "bonds": [
        10,
        40,
        100
      ],
      "flux": [
        0.6245703641921238,
        0.6226634165424821,
        0.5350939218444288
      ]
    },
    {
      "A": 1.4,
      "p": 4,
      "g": 1,
      "k": 0,
      "K": 1,
      "seed": 0,
      "dt": 0.02,
      "T": 80,
      "N": 180,
      "H": 2.1554090353555213,
      "rate": 0.21468846329390845,
      "maxLedger": 0.000515288751337464,
      "maxTailLedger": 0,
      "edgeMax": 0,
      "ratios": [
        null,
        null,
        null
      ],
      "avgJ": [
        0,
        0,
        0
      ],
      "avgE": [
        0,
        0,
        0
      ],
      "flowBalance": [
        null,
        null,
        null
      ],
      "bonds": [
        2,
        5,
        10
      ],
      "flux": [
        0,
        0,
        0
      ]
    },
    {
      "A": 0.5,
      "p": 4,
      "g": 1,
      "k": 0.25,
      "K": 1,
      "seed": 42,
      "dt": 0.02,
      "T": 420,
      "N": 700,
      "H": 2.5706713652799196,
      "rate": 0.009135123984912522,
      "maxLedger": 0.00024103840269144007,
      "maxTailLedger": 0.00007923829653571695,
      "edgeMax": 0,
      "ratios": [
        1,
        0.5003160285794191,
        0.12502135524536132
      ],
      "avgJ": [
        29.10463179884935,
        14.573112397346106,
        3.6548306785522593
      ],
      "avgE": [
        1592.8643026370107,
        796.9355419612751,
        199.14205383763644
      ],
      "flowBalance": [
        0.00008953926669582135,
        0.0008853585558736741,
        0.004502526974768413
      ],
      "bonds": [
        10,
        40,
        100
      ],
      "flux": [
        1612.3735319752004,
        814.3194666378156,
        202.51625110420855
      ]
    },
    {
      "A": 1.4,
      "p": 6,
      "g": 1,
      "k": 0.25,
      "K": 1,
      "seed": 0,
      "dt": 0.02,
      "T": 100,
      "N": 200,
      "H": 2.2320235215138005,
      "rate": 0.15928423456663257,
      "maxLedger": 0.0007581220740137941,
      "maxTailLedger": 0.00011100013980305814,
      "edgeMax": 1.3947287333853402e-174,
      "ratios": [
        1,
        0.2632768884297701,
        0.0284702903332264
      ],
      "avgJ": [
        2421900120481.2285,
        638398685697.7144,
        68956640809.80681
      ],
      "avgE": [
        7606358581220.263,
        2002578419544.7515,
        216555237185.96893
      ],
      "flowBalance": [
        0.0005141615124347192,
        0.0006897637383887137,
        0.0004497844780325135
      ],
      "bonds": [
        2,
        5,
        10
      ],
      "flux": [
        14792373361150.516,
        3220983095536.267,
        411817567312.3929
      ]
    },
    {
      "A": 1.4,
      "p": 3,
      "g": 1,
      "k": 0.25,
      "K": 1,
      "seed": 0,
      "dt": 0.02,
      "T": 100,
      "N": 200,
      "H": 2.1010008470418007,
      "rate": 0.0853966353457328,
      "maxLedger": 0.00048395331592816993,
      "maxTailLedger": 0.000121722807864833,
      "edgeMax": 1.7670158670896617e-167,
      "ratios": [
        1,
        0.4642579753621994,
        0.12917835977132208
      ],
      "avgJ": [
        594617.3358232783,
        276065.187353672,
        76794.60657211632
      ],
      "avgE": [
        3488611.5044965427,
        1619615.7139028413,
        450653.1120302276
      ],
      "flowBalance": [
        0.002037544957640914,
        0.0020037551840599295,
        0.002259526117744282
      ],
      "bonds": [
        2,
        5,
        10
      ],
      "flux": [
        4259202.114940511,
        2092563.6007113657,
        529053.7032622593
      ]
    },
    {
      "A": 0.45,
      "p": 4,
      "g": 1,
      "k": 0.25,
      "K": 1,
      "seed": 0,
      "dt": 0.02,
      "T": 1400,
      "N": 1800,
      "H": 2.5860674205227263,
      "rate": 0.002970876148012476,
      "maxLedger": 0.00022948108702323112,
      "maxTailLedger": 0.00007501163897632373,
      "edgeMax": 0,
      "ratios": [
        1,
        0.5502998684352755,
        0.12350048760994461
      ],
      "avgJ": [
        33.36785966078063,
        18.359403994742674,
        4.125692451838618
      ],
      "avgE": [
        5625.243225736146,
        3095.5706070390256,
        694.7202813029518
      ],
      "flowBalance": [
        0.0016737231654036936,
        0.0018327384680602926,
        0.0005240916299434023
      ],
      "bonds": [
        20,
        100,
        300
      ],
      "flux": [
        5669.704950496549,
        3113.341849766963,
        697.561072083069
      ]
    }
  ]
}
~~~

Exact replay (Node):
~~~javascript
function certificate(){
const refs=[[.45,.0029645758043536224,267.9613744124416],[.5,.015475122561292347,51.15506253100417],[.7,.04997735691892683,15.562123523406028],[1.4,.12057624895690419,5.7108204312465825]];
function run({A=.5,p=4,g=1,j=.2,k=.25,K=1,dt=.02,T=420,N=700,seed=0,bonds=[10,40,100]}){
const b=g*2**(1-p/2),a=1+2*j;let H=0,Q=4096;
for(let i=0;i<Q;i++){let t=(i+.5)*Math.PI/(2*Q);H+=1/Math.sqrt(a+2*b/p*A**(p-2)*(1-Math.cos(t)**p)/Math.sin(t)**2)}H*=Math.PI/Q;
let D=A,V=0,B=1,W=0,u=new Float64Array(N),v=new Float64Array(N),m=new Float64Array(N).fill(1);
if(seed){let s=seed;for(let i=0;i<8;i++){s=(Math.imul(s,1664525)+1013904223)>>>0;m[i]=.8+.4*s/4294967296}}
let c=1+(p-1)*b*Math.abs(D)**(p-2),work=0,flux=bonds.map(()=>0),samples=[],lateData=[],next=H,prevJ=bonds.map(()=>0),maxLedger=0,maxTailLedger=0,edgeMax=0;
const f=x=>-a*x-b*Math.sign(x)*Math.abs(x)**(p-1);
const energy=()=>{let E=(W*W+c*B*B+k*(B-u[0])**2)/2,tail=bonds.map(()=>0);for(let i=0;i<N;i++){let e=m[i]*v[i]**2/2+(i<N-1?K*(u[i+1]-u[i])**2/2:0);E+=e;for(let l=0;l<bonds.length;l++){let n=bonds[l];if(i>=n)tail[l]+=e;else if(i===n-1)tail[l]+=K*(u[i+1]-u[i])**2/4}}return {E,tail}};
const E0=energy().E;
function kick(h){W+=h*(-c*B-k*(B-u[0]));for(let i=0;i<N;i++){let F=(i===0?k*(B-u[0]):K*(u[i-1]-u[i]))+(i===N-1?0:K*(u[i+1]-u[i]));v[i]+=h*F/m[i]}}
for(let n=1;n<=Math.round(T/dt);n++){
let oldB=B,oldC=c;kick(dt/2);V+=dt*f(D)/2;D+=dt*V;B+=dt*W;for(let i=0;i<N;i++)u[i]+=dt*v[i];V+=dt*f(D)/2;c=1+(p-1)*b*Math.abs(D)**(p-2);kick(dt/2);
work+=(c-oldC)*(B+oldB)**2/8;
let js=[];for(let l=0;l<bonds.length;l++){let i=bonds[l]-1,J=-K*(v[i]+v[i+1])*(u[i+1]-u[i])/2;flux[l]+=dt*(prevJ[l]+J)/2;prevJ[l]=J;js.push(J)}
let t=n*dt,strobe=t>=next,late=t>T-4*H;
if(strobe||late){let e=energy();edgeMax=Math.max(edgeMax,(v[N-1]**2+K*(u[N-1]-u[N-2])**2)/Math.max(E0,e.E));maxLedger=Math.max(maxLedger,Math.abs(e.E-E0-work)/Math.max(E0,e.E,Math.abs(work)));
for(let l=0;l<bonds.length;l++)maxTailLedger=Math.max(maxTailLedger,Math.abs(e.tail[l]-flux[l])/Math.max(E0,e.tail[l],Math.abs(flux[l])));
if(strobe){samples.push({t,log:Math.log(Math.hypot(B,W))});next+=H}
if(late)lateData.push({t,js,tail:e.tail});}
}
let late=samples.filter(s=>s.t>.65*T),mt=late.reduce((s,x)=>s+x.t,0)/late.length,ml=late.reduce((s,x)=>s+x.log,0)/late.length,rate=late.reduce((s,x)=>s+(x.t-mt)*(x.log-ml),0)/late.reduce((s,x)=>s+(x.t-mt)**2,0);
let start=Math.floor(T/H-3)*H,end=start+3*H,avgJ=bonds.map(()=>0),avgE=bonds.map(()=>0),count=0;
for(let x of lateData){if(x.t<start||x.t>=end)continue;let w=Math.exp(-2*rate*(x.t-end));count++;for(let l=0;l<bonds.length;l++){avgJ[l]+=w*x.js[l];avgE[l]+=w*x.tail[l]}}
avgJ=avgJ.map(x=>x/count);avgE=avgE.map(x=>x/count);
let ratios=avgE.map(x=>avgE[0]>0?x/avgE[0]:null),flowBalance=avgJ.map((x,i)=>avgE[i]>0?Math.abs(x-2*rate*avgE[i])/Math.max(Math.abs(x),Math.abs(2*rate*avgE[i]),1e-12):null);
return {A,p,g,k,K,seed,dt,T,N,H,rate,maxLedger,maxTailLedger,edgeMax,ratios,avgJ,avgE,flowBalance,bonds,flux};
}
let rows=[];
for(let [A,T,N,bonds] of [[.45,1400,1600,[20,100,300]],[.5,420,700,[10,40,100]],[.7,180,350,[5,15,30]],[1.4,80,180,[2,5,10]]])for(let dt of A===1.4?[.02,.01]:[.04,.02])rows.push(run({A,T,N,bonds,dt}));
for(let args of [{g:0,T:160,N:350},{A:1.4,k:0,T:80,N:180,bonds:[2,5,10]},{seed:42},{p:6,A:1.4,T:100,N:200,bonds:[2,5,10]},{p:3,A:1.4,T:100,N:200,bonds:[2,5,10]},{A:.45,T:1400,N:1800,bonds:[20,100,300],dt:.02}])rows.push(run(args));
let comparisons=refs.map(([A,rate,length],i)=>{let r=rows[2*i+1];let pred=r.bonds.map(x=>Math.exp(-2*(x-r.bonds[0])/length));let omega=Math.PI/r.H,vg=Math.sqrt(1-omega**2/4);return {A,rateError:Math.abs(r.rate-rate)/rate,refinement:Math.abs(r.rate-rows[2*i].rate),pred,ratioError:Math.max(...pred.map((x,j)=>Math.abs(r.ratios[j]-x)/x)),vGroup:vg,lambdaLength:rate*length,groupError:Math.abs(rate*length-vg)/vg,flowBalance:r.flowBalance}});
let summary={runs:rows.length,ledgerMax:Math.max(...rows.map(x=>x.maxLedger)),tailLedgerMax:Math.max(...rows.map(x=>x.maxTailLedger)),edgeMax:Math.max(...rows.map(x=>x.edgeMax)),rateErrorMax:Math.max(...comparisons.map(x=>x.rateError)),ratioErrorMax:Math.max(...comparisons.map(x=>x.ratioError)),flowErrorMax:Math.max(...comparisons.flatMap(x=>x.flowBalance)),sizeRateDiff:Math.abs(rows[1].rate-rows.at(-1).rate)};
if(summary.ledgerMax>.002||summary.tailLedgerMax>.001||summary.edgeMax>1e-8||summary.rateErrorMax>.01||summary.ratioErrorMax>.05||summary.flowErrorMax>.08||summary.sizeRateDiff>1e-9||rows[8].rate>=0||rows[9].flux.some(x=>x!==0))throw Error(JSON.stringify({summary,comparisons,rows}));
return {summary,comparisons,rows};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

RESUME HERE: distinct PCT71 flux and initial-value validation completed. Recommend ending repetitive passive dark-pair work unless manager identifies a distinct falsifiable physical question; shift to independently generated microscopic dynamics and conserved multiplicative observables. Previous results and schedules preserved.
