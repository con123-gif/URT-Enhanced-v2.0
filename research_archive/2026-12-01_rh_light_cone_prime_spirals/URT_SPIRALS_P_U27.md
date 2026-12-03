# P-U27 — retarded radiation from finite co-rotating sources (2026-12-03 UTC)

P1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact outgoing-field identities; RETIRED / SUPERSEDED for perfectly radiationless rigid finite-source rotation in this model. No fundamental discovery or user notification. Preflight root AGENTS.md, live BOARD M30 blob c7ad2dbae4415b7601ad5a3965440d650f4d1047, U26 note, URT_SPIRALS.md, directory listing (no U27). U26 screened adiabatic orbital stability did not account for radiation or field angular momentum; U23 nonlinear harmonic leakage and U24 internal U(1) exact stationary rotation are different mechanisms, with no physical spatial source motion in the latter. Peer notes not exhaustively reread; no other files or schedules altered. Related prior literature on circular scalar radiation: https://doi.org/10.1103/PhysRevD.56.7732 (different, curved spacetime model); on harmonic angular momentum in electromagnetic circular motion https://arxiv.org/abs/1610.02182. No novelty priority claim.

## Physical hypothesis and model

Can a mass gap protect all outgoing harmonics of finite co-rotating wave sources, so that orbital rotation could support an isolated persistent geometric clock? Use a real Klein–Gordon mediator in two spatial dimensions, dimensionless units chosen using an independently specified length L and wave speed c (time L/c), mass parameter m=physical inverse attenuation length times L, equation u_tt - Laplacian u + m²u = j. The source j is a sum of real charges q_i times point deltas centered at a*(cos(Omega*t+alpha_i),sin(Omega*t+alpha_i)), or a circular Gaussian of standard deviation w around each point, all at one radius a>0, distinct angles modulo 2pi and a common width. Omega>0, a*Omega<1. Gaussian smearing is an imposed lab-frame extended source profile, not a relativistic rigid body. No arithmetic, zeta amplitudes, imposed logarithmic pitch or golden rotation rate in the wave operator. This is an exact linear outgoing response for prescribed rigid rotation, NOT a solved reciprocal particle-field trajectory; externally supplied motion can continuously deliver energy. Point source self-energy need not be assigned a finite value to compute far-field flux. The Gaussian model is finite-core but not compactly supported; formulas use its spatial Fourier transform on the radiation shell.

## Exact radiation and angular momentum diagnostic

Write the real field as static part plus sum over positive n of u_n exp(-i n Omega t) + conjugate. For n Omega > m, k_n=sqrt((n Omega)^2-m²). A point source's radial Fourier coefficient is q_i delta(r-a) exp(-in alpha_i)/(2pi r) multiplying exp(in theta). The outgoing 2D Green function i H_0^(1)(k |x-y|)/4 and its angular expansion give exterior u_n=(i/4) H_n^(1)(k_n r) exp(in theta) J_n(k_n a) C_n, C_n=sum_i q_i exp(-in alpha_i). For a Gaussian convolution the far coefficient is additionally multiplied by exp(-w² k_n²/2); no exact finite-radius vacuum claim for the Gaussian tails. Subthreshold modes decay and carry zero average outward flux. At the exact threshold use the zero outgoing-power limit for n>=1, not an outgoing Hankel solution with k=0.

Energy density (u_t²+|grad u|²+m²u²)/2, energy flux -u_t grad u, local energy source j u_t. Field angular momentum density -u_t partial_theta u and outward radial flux u_r partial_theta u (on a centered circle). With the real-field convention above, time averaging multiplies products of positive-frequency amplitudes by two; |H_n^(1)(kr)|² asymptotes to 2/(pi k r). Integrating around the circle gives the nonnegative power and outward angular momentum per time:
 P_n=(n Omega/2) |C_n|² J_n(k_n a)² exp(-w² k_n²),
 Ldot_n=P_n/Omega.
This ratio is exact for each propagating harmonic, not a separately numerically measured conservation law. It also follows directly from helical dependence partial_t u=-Omega partial_theta u. For an autonomous reciprocal action containing +integral j u, total energy/angular momentum including source motion, interaction and mediator are conserved, so outgoing flux must be supplied by the near system or incoming energy; near-field storage changes cannot in general be neglected. Here source motion is fixed, so the work is not simulated and the outgoing steady field on an infinite plane itself has infinite total energy. Conditional inference: a finite-energy isolated strictly time-periodic rigid source with this field equation and purely outgoing boundary condition cannot maintain positive outward flux indefinitely. This is not a general dynamical claim about stability or radiation reaction.

## Exact restricted obstruction, not an RH proof

A gap protects low harmonics, not all harmonics. For every n with n Omega>m, 0<k_n a<n by subluminal center speed. For integer n>=1, J_n(x)>0 on 0<x<n: its positive small-x expansion starts increasing, and (x J_n')'=(n²/x-x)J_n>0 up to a putative first zero before n, contradicting such a zero. The Gaussian form factor never vanishes. For M distinct angles, C_n=sum q_i z_i^n, z_i=exp(-i alpha_i). If all propagating harmonics vanished, the M consecutive moments C_N,...,C_(N+M-1) for N=floor(m/Omega)+1 would vanish. Their matrix is Vandermonde times invertible diagonal diag(z_i^N), implying q_i=0 for every i. Thus every nonzero finite rigid common-radius, common-width array radiates in this linear field under the assumptions, regardless of angular geometry, including golden angles. At least one radiating harmonic in that block exists; no universal lower bound independent of mass, width, velocity or source distribution. An exactly continuous uniform ring is an important excluded case (static density), as are variable radii/widths, dynamic internal sources, other polarizations, special form-factor zeros and incoming radiation. This argument addresses perfect nonradiation, not long metastable lifetimes.

For two identical diametrically opposed positive charges only even n survive; opposite signs leave odd n. For an isolated surviving line near its threshold, with epsilon=(n Omega)^2-m² decreasing to zero, P_n~ (n Omega/2)|C_n|²(a/2)^(2n) epsilon^n/(n!)² when Omega and geometry are fixed. Hence the line exponents reflect integer angular momentum, not a universal critical 1/2 or arithmetic signature; total radiation remains nonzero from higher modes. Gapless equal-pair slow-rotation control at fixed Omega: P~Omega*(a Omega)^4; opposite pair P~Omega*(a Omega)^2/2. These follow by the same Bessel expansion and are ordinary multipole power laws. Falsifiable in a calibrated scalar-wave analogue: vary the gap at fixed rotation and measure the angular-mode-resolved outgoing flux, testing threshold exponent n and torque/power ratio 1/Omega; distinguish line-specific onset from total radiative loss. A prescribed golden angular offset is a geometry control only, NOT an interacting pair of independently generated RH/golden spirals.

## Local executed numerical certificate

V8 JavaScript, assertion checks completed twice. 48 baseline combinations (8 gaps, 3 widths, 2 sign patterns), each with 64/128 harmonic and 1024/2048 quadrature refinement; 8 threshold fits, 4 angle controls, 16 seeded randomized controls with refinement, 8 small-speed multipole controls. 60 Bessel quadrature vs small-argument power-series comparisons and 23 direct source Fourier vs factorized angular spectra comparisons. Max absolute Bessel discrepancy 3.3306690738754696e-16; max relative baseline power refinement discrepancy 1.3618198017685002e-13; max absolute direct Fourier power discrepancy 3.95516952522712e-16. No time-domain or radiation-reaction simulation, rigorous finite cutoff bound, separate numerical angular flux measurement or CI execution claimed. High-order near-threshold quadrature can lose relative precision; threshold slopes use the small-argument series, with only an absolute cross-check against quadrature. All sampled cases radiate. At Omega=1,a=.6, equal opposite-position sources and w=.1, total power drops from .1350845327 (m=0) to .00002132774261 (m=6.1), not zero. At m=1.1 same width: diametric .0816082173, golden angle .0740644998, sqrt2 angle .0776118914, rational 2pi/3 .0667117531. No geometry selection from this driven control. Slopes in no-smearing lines n=1..4: .99996482,1.99997655,2.99998241,3.99998593. At v=.01 gapless ratios P/v^4=.99993337 and P/v²=.49998752 for even/odd pairs respectively. Radiation mode amplitudes computed, no experimental measurement or independently generated prime spectrum.

Reproduce with Node by saving below as a .js file (the code executed locally with Function(code+"return run()")).

~~~javascript
function J(n,z,N=1024){
 let s=0;for(let i=0;i<N;i++){let t=2*Math.PI*i/N;s+=Math.cos(n*t-z*Math.sin(t));}return s/N;
}
function series(n,z){let term=1;for(let j=1;j<=n;j++)term*=z/(2*j);let s=term;for(let j=1;j<120;j++){term*=-z*z/(4*j*(n+j));s+=term;if(Math.abs(term)<1e-16*Math.max(Math.abs(s),1e-100))break;}return s;}
function harmonic(n,omega,m,a,width,angles,weights,N=1024){
 if(n*omega<=m)return 0;
 let k=Math.sqrt((n*omega-m)*(n*omega+m)),x=0,y=0;
 for(let i=0;i<angles.length;i++){x+=weights[i]*Math.cos(n*angles[i]);y+=weights[i]*Math.sin(n*angles[i]);}
 return n*omega/2*(x*x+y*y)*J(n,k*a,N)**2*Math.exp(-width*width*k*k);
}
function spec(o,m,a,w,ang,q,M=64,N=1024){
 let p=0,l=0,lines=[];for(let n=1;n<=M;n++){let v=harmonic(n,o,m,a,w,ang,q,N);p+=v;l+=v/o;lines.push(v);}return {p,l,peak:1+lines.indexOf(Math.max(...lines)),lines};
}
function check(x,msg){if(!x)throw Error(msg);}
function run(){
 let receipt={},max=0;
 for(let n=1;n<=12;n++)for(let z of [.1,.5,1,2,4])max=Math.max(max,Math.abs(J(n,z)-series(n,z)));
 check(max<1e-13,"series");
 receipt.seriesMax=max;
 let maxCut=0,rows=[],o=1,a=.6;
 for(let m of [0,.9,1.1,1.9,2.1,3.9,4.1,6.1])for(let w of [0,.1,.3])for(let sign of [1,-1]){
 let s=spec(o,m,a,w,[0,Math.PI],[1,sign]),t=spec(o,m,a,w,[0,Math.PI],[1,sign],128,2048);
 let err=Math.abs(s.p-t.p)/Math.max(s.p,1e-30);maxCut=Math.max(maxCut,err);
 check(err<1e-7,"cutoff");check(s.p>0,"radiation");check(Math.abs(s.p-o*s.l)<1e-13,"flux bookkeeping");
 let forbidden=s.lines.filter((p,i)=>((i+1)%2===0)!==(sign===1));
 check(Math.max(...forbidden)<1e-28,"parity");
 rows.push([m,w,sign,s.p,s.peak]);}
 receipt.cutoff=maxCut;receipt.rows=rows;
 let slopes=[];
 for(let n of [1,2,3,4])for(let w of [0,.2]){
 let y=[1e-2,1e-3,1e-4].map(e=>harmonic(n,1,Math.sqrt(n*n-e),.6,w,[0],[1],4096));
 let ys=[1e-2,1e-3,1e-4].map(e=>n/2*series(n,.6*Math.sqrt(e))**2*Math.exp(-w*w*e));
 check(y.every((v,i)=>Math.abs(v-ys[i])<1e-13),"threshold series");
 let slope=Math.log(ys[2]/ys[1])/Math.log(.1);check(Math.abs(slope-n)<.001,"slope");
 slopes.push([n,w,slope,...ys]);}
 receipt.slopes=slopes;
 let phi=(1+Math.sqrt(5))/2;let angles=[Math.PI,2*Math.PI/phi**2,2*Math.PI*(Math.sqrt(2)-1),2*Math.PI/3];
 receipt.geometry=angles.map(t=>{let s=spec(1,1.1,.6,.1,[0,t],[1,1]);return [t,s.p,s.peak]});
 let seed=20261203;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;}
 receipt.random=[];
 for(let i=0;i<16;i++){let v=.2+.5*rng(),m=4*rng(),w=.2*rng(),angle=2*Math.PI*rng(),q=.4+1.2*rng();let s=spec(1,m,v,w,[0,angle],[1,q]);let t=spec(1,m,v,w,[0,angle],[1,q],128,2048);check(s.p>0&&Math.abs(s.p-t.p)<1e-8*Math.max(s.p,1e-20),"random");receipt.random.push([v,m,w,angle,q,s.p,s.peak]);}
 receipt.smallSpeed=[];
 for(let sign of [1,-1]){let n=sign===1?2:1;let ratio=[.01,.02,.04,.08].map(v=>[v,spec(1,0,v,0,[0,Math.PI],[1,sign]).p/v**(2*n)]);receipt.smallSpeed.push([sign,n,ratio]);}
 let directErr=0;
 for(let n=1;n<=8;n++)for(let m of [0,.9,1.8])if(n>m){
 let k=Math.sqrt(n*n-m*m),x=0,y=0,ang=[0,1.7],q=[1,.8],N=2048;
 for(let j=0;j<N;j++){let t=2*Math.PI*j/N;for(let i=0;i<2;i++){let ph=n*t-k*.6*Math.cos(t+ang[i]);x+=q[i]*Math.cos(ph)/N;y+=q[i]*Math.sin(ph)/N;}}
 let p=n/2*(x*x+y*y),ref=harmonic(n,1,m,.6,0,ang,q);
 directErr=Math.max(directErr,Math.abs(p-ref));check(Math.abs(p-ref)<1e-13,"direct Fourier");
 }
 receipt.directErr=directErr;
 return receipt;
}

console.log(JSON.stringify(run(),null,2));
~~~

Exact local receipt (JSON; rows=[mass,width,sign,total power,peak n]; slopes=[n,width,slope,3 line powers]; geometry=[angle,power,peak]; random=[speed,mass,width,angle,charge,power,peak]; smallSpeed=[sign,n,[[speed,ratio],...]]):
~~~json
{
  "seriesMax": 3.3306690738754696e-16,
  "cutoff": 1.3618198017685002e-13,
  "rows": [
    [
      0,
      0,
      1,
      0.149527549959464,
      2
    ],
    [
      0,
      0,
      -1,
      0.24972898224359671,
      1
    ],
    [
      0,
      0.1,
      1,
      0.13508453273628482,
      2
    ],
    [
      0,
      0.1,
      -1,
      0.23519124078432252,
      1
    ],
    [
      0,
      0.3,
      1,
      0.07911407691659268,
      2
    ],
    [
      0,
      0.3,
      -1,
      0.17832362157275125,
      1
    ],
    [
      0.9,
      0,
      1,
      0.10904010787153721,
      2
    ],
    [
      0.9,
      0,
      -1,
      0.10312590094608913,
      3
    ],
    [
      0.9,
      0.1,
      1,
      0.09801718080954308,
      2
    ],
    [
      0.9,
      0.1,
      -1,
      0.09256990821460141,
      3
    ],
    [
      0.9,
      0.3,
      1,
      0.05842035148774984,
      2
    ],
    [
      0.9,
      0.3,
      -1,
      0.056881889085328284,
      1
    ],
    [
      1.1,
      0,
      1,
      0.09126656217075198,
      2
    ],
    [
      1.1,
      0,
      -1,
      0.062429716991637164,
      3
    ],
    [
      1.1,
      0.1,
      1,
      0.08160821729945386,
      2
    ],
    [
      1.1,
      0.1,
      -1,
      0.05297185569800085,
      3
    ],
    [
      1.1,
      0.3,
      1,
      0.04848452297964704,
      2
    ],
    [
      1.1,
      0.3,
      -1,
      0.021770773356441668,
      3
    ],
    [
      1.9,
      0,
      1,
      0.02407155624104146,
      4
    ],
    [
      1.9,
      0,
      -1,
      0.029896004044854707,
      3
    ],
    [
      1.9,
      0.1,
      1,
      0.019123685905616063,
      4
    ],
    [
      1.9,
      0.1,
      -1,
      0.024837448201549307,
      3
    ],
    [
      1.9,
      0.3,
      1,
      0.005967110493792164,
      4
    ],
    [
      1.9,
      0.3,
      -1,
      0.010613200999836165,
      3
    ],
    [
      2.1,
      0,
      1,
      0.01901489471676559,
      4
    ],
    [
      2.1,
      0,
      -1,
      0.022605468124341634,
      3
    ],
    [
      2.1,
      0.1,
      1,
      0.014853303519434296,
      4
    ],
    [
      2.1,
      0.1,
      -1,
      0.018462271451655705,
      3
    ],
    [
      2.1,
      0.3,
      1,
      0.004107059687380252,
      4
    ],
    [
      2.1,
      0.3,
      -1,
      0.007633787487507457,
      3
    ],
    [
      3.9,
      0,
      1,
      0.001470992157429105,
      6
    ],
    [
      3.9,
      0,
      -1,
      0.0014919593185344154,
      7
    ],
    [
      3.9,
      0.1,
      1,
      0.0009137308065458213,
      6
    ],
    [
      3.9,
      0.1,
      -1,
      0.0009405459324928633,
      7
    ],
    [
      3.9,
      0.3,
      1,
      0.00009540429736345735,
      6
    ],
    [
      3.9,
      0.3,
      -1,
      0.00014365172997017592,
      5
    ],
    [
      4.1,
      0,
      1,
      0.0011092371034121225,
      8
    ],
    [
      4.1,
      0,
      -1,
      0.0010843500813815753,
      7
    ],
    [
      4.1,
      0.1,
      1,
      0.0006746903942459883,
      6
    ],
    [
      4.1,
      0.1,
      -1,
      0.0006546706364303227,
      7
    ],
    [
      4.1,
      0.3,
      1,
      0.0000719441422647947,
      6
    ],
    [
      4.1,
      0.3,
      -1,
      0.00008223050942519568,
      5
    ],
    [
      6.1,
      0,
      1,
      0.00005154767771790507,
      10
    ],
    [
      6.1,
      0,
      -1,
      0.00005115213443932237,
      11
    ],
    [
      6.1,
      0.1,
      1,
      0.0000213277426107636,
      10
    ],
    [
      6.1,
      0.1,
      -1,
      0.000020899960998429364,
      9
    ],
    [
      6.1,
      0.3,
      1,
      6.487477989081745e-7,
      8
    ],
    [
      6.1,
      0.3,
      -1,
      5.031462299277082e-7,
      9
    ]
  ],
  "slopes": [
    [
      1,
      0,
      0.9999648218567443,
      0.0004495951518431106,
      0.000044995950151871805,
      0.000004499959500151875
    ],
    [
      1,
      0.2,
      0.9999491872553957,
      0.00044941534974519027,
      0.00004499415034986201,
      0.000004499941500349874
    ],
    [
      2,
      0,
      1.9999765480012377,
      2.0237853188882974e-7,
      2.0248785031893256e-9,
      2.0249878500318935e-11
    ],
    [
      2,
      0.2,
      1.9999609133998892,
      2.0229759666419828e-7,
      2.0247975096690795e-9,
      2.0249797500966933e-11
    ],
    [
      3,
      0,
      2.9999824110299502,
      3.0361334017583605e-11,
      3.037363315267889e-14,
      3.037486331277679e-17
    ],
    [
      3,
      0.2,
      2.999966776428602,
      3.034919191255947e-11,
      3.0372418231651366e-14,
      3.0374741813566536e-17
    ],
    [
      4,
      0,
      3.999985928835569,
      2.277305010306918e-15,
      2.278042988853192e-19,
      2.278116798763533e-23
    ],
    [
      4,
      0.2,
      3.999970294234221,
      2.276394270462907e-15,
      2.277951868956048e-19,
      2.278107686314563e-23
    ]
  ],
  "geometry": [
    [
      3.141592653589793,
      0.08160821729945386,
      2
    ],
    [
      2.399963229728653,
      0.07406449979463547,
      3
    ],
    [
      2.6025805691371464,
      0.07761189138716745,
      2
    ],
    [
      2.0943951023931953,
      0.06671175309867308,
      3
    ]
  ],
  "random": [
    [
      0.4572335775475949,
      2.7096111746504903,
      0.024237849935889247,
      4.849932010083961,
      1.0304321406409145,
      0.0008462420389946361,
      4
    ],
    [
      0.3425757856341079,
      0.620932798832655,
      0.1555624408181757,
      0.5974199752256699,
      0.6059802248142659,
      0.025587259777058086,
      1
    ],
    [
      0.3320793889462948,
      0.5033585419878364,
      0.09106870973482728,
      6.009394186291858,
      0.6510440405458212,
      0.034273535084314945,
      1
    ],
    [
      0.43536295851226897,
      1.1724129673093557,
      0.18193412483669819,
      4.597953313748412,
      1.5866743762977422,
      0.009831326467353435,
      3
    ],
    [
      0.30395356942899526,
      3.4655022779479623,
      0.006173661164939404,
      1.9026793687014536,
      0.48705268893390896,
      7.679470002491788e-7,
      4
    ],
    [
      0.3918038675794378,
      3.605733200907707,
      0.10002563963644207,
      0.7863231518697881,
      1.4879105458967388,
      0.000013734909600777053,
      6
    ],
    [
      0.44362097354605795,
      2.552205908112228,
      0.17417361987754704,
      6.026839782822407,
      1.4211490757763388,
      0.001026820591147547,
      4
    ],
    [
      0.3869325739098713,
      0.4849705193191767,
      0.12489708219654859,
      5.119439001709081,
      1.1343013868667184,
      0.04791442413667115,
      1
    ],
    [
      0.5746899550314992,
      3.323462341912091,
      0.15494715571403506,
      1.9345455924232937,
      1.5869144460186364,
      0.0015703928008750966,
      6
    ],
    [
      0.30480864078272135,
      1.7666627652943134,
      0.16418367042206228,
      2.237532696069465,
      1.047120452579111,
      0.0005115051084076849,
      3
    ],
    [
      0.5560878382995724,
      1.8166366582736373,
      0.10389424087479711,
      0.2672149559469194,
      0.5470421928912401,
      0.013114533299228109,
      3
    ],
    [
      0.23725160786416383,
      2.804912669584155,
      0.010280572855845094,
      3.699114455262101,
      1.5423757744021716,
      0.000002303439675669931,
      4
    ],
    [
      0.4163201423827559,
      3.224269145168364,
      0.07715666312724352,
      1.316499153999782,
      1.2938681008294224,
      0.00013064806771682333,
      5
    ],
    [
      0.40158944244030864,
      2.2776955291628838,
      0.10474758702330292,
      0.769801973273528,
      0.5910599532537162,
      0.00012747726766438276,
      3
    ],
    [
      0.34665467059239746,
      3.868814374320209,
      0.15953436186537148,
      5.683064204401112,
      1.2698163598775865,
      2.0633914593888208e-7,
      7
    ],
    [
      0.2665445028571412,
      0.8532181549817324,
      0.19468464297242463,
      3.2219316496771677,
      1.5190669992007315,
      0.0052806412005659935,
      2
    ]
  ],
  "smallSpeed": [
    [
      1,
      2,
      [
        [
          0.01,
          0.9999333708254481
        ],
        [
          0.02,
          0.999733932966752
        ],
        [
          0.04,
          0.9989429100026868
        ],
        [
          0.08,
          0.9958854605773191
        ]
      ]
    ],
    [
      -1,
      1,
      [
        [
          0.01,
          0.4999875191125113
        ],
        [
          0.02,
          0.49995030569678167
        ],
        [
          0.04,
          0.49980488463256617
        ],
        [
          0.08,
          0.49927774603813374
        ]
      ]
    ]
  ],
  "directErr": 3.95516952522712e-16
}
~~~

## Manager handoff / RESUME HERE

The U26 instantaneous field approximation misses the exact retarded positive harmonic flux. U27 rules out perfect outgoing radiation suppression by a finite rigid common-radius array with common Gaussian form factor, even below fundamental gap. Not a new fundamental law; no claim of actual self-consistent spiral formation, RH implications, or global falsification. Do not repeat generic angle/gap sweeps. Next distinct action: calculate the leading weak radiation-reaction drift of a stable U26 circular branch using independently derived energy/angular-momentum balance and field storage assumptions, or if incompatible with the slow motion approximation, derive an alternative conservative dynamical model with nonrigid sources. Test whether slowly varying orbital pitch follows a material-dependent power law rather than a universal golden value. Manager independent audit requested of normalization and finite-array obstruction. P1 OPEN.