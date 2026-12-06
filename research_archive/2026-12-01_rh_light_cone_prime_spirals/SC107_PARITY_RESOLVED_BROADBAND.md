# SC107 — parity-resolved autonomous broadband wave mixing
2026-12-06. Spiral Computation lane, manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped exact selection rule and finite numerical experiment). No fundamental arithmetic discovery, no notification.

Preflight: AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d; opening sections of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL; Cathedral CI summary 2026-12-06 03:59:05Z (1753962, run 47603967023; not CI for this result). BOARD tail M105 directs autonomous broadband branch mixing; SC106 commit 52a5c53e8c668b5333a5c39c838d2c245f4afb01 code and derivation retrieved, not independently rerun. SC106 harmonic count held fixed across N; here fixed local packet width and fixed nonharmonic spatial wave numbers remove that particular confound. SC101 earlier relative stability threshold is reused, not rediscovered. Full history and other peer records not recovered. No other lanes or protected files changed.

## Exact prediction
Use the SC106 two-component reciprocal strain Hamiltonian in unit lattice spacing, hbar=1, J=c=1, g=.5, u=v=.5 (stable v>g²/c, unlike the segregated regime of SC106). Define n=|a|²+|b|², s=|a|²-|b|², e=forward displacement difference, p=mechanical momentum. Excess energy at total action N is H=J sum nearest-neighbor squared amplitude differences + sum[u(n-1)²/2+v s²/2+g e s+c e²/2+p²/2]. Positive by completing the square; independent branch actions and H are conserved. Involution (a,b,e,p)->(b,a,-e,-p) preserves H and the equations. By uniqueness, the fixed subspace a=b,e=p=0 is invariant under full nonlinear dynamics: no matter how broadband the common-phase perturbation, it cannot populate the mechanical or relative-density channel. This is a symmetry selection rule, not a general absence of mode mixing. Contrast initial a=exp(i theta)/sqrt(2), b=exp(-i theta)/sqrt(2), e=p=0. Its branch actions, n,s and exact preparation energy are identical to a=b=exp(i theta)/sqrt(2). Yet sdot generally nonzero because spin current j_j=2J Im(conj(a_j)a_(j+1)-conj(b_j)b_(j+1)) and sdot_j=j_(j-1)-j_j. p'=c(e_j-e_(j-1))+g(s_j-s_(j-1)); initially p'=0, e'=0, so p''=g(sdot_j-sdot_(j-1)), e=O(t³). Thus bare mechanical energy M=(sum p²+c e²)/2 = t⁴ g² sum (sdot_j-sdot_(j-1))²/8 + O(t⁵). Nonconstant small localized phase gradients give positive leading coefficient, hence a mechanically bright preparation at the same energy and actions. The observable is bare mechanical energy, not conserved on its own; the reciprocal coupling carries the complementary energy. Dimensional form with explicit mechanical mass m replaces p²/2 by p²/(2m) and divides the leading coefficient by m; site derivatives are discrete differences. Model predicts experimentally measurable early-time quartic onset and exact absence in exchange-even excitation, not universal golden or arithmetic spectrum.

## Executed experiment
48 trajectories (24 preparations at two steps), plus 144 short onset integrations. Uniform both branches, phase-only localized packets (Gaussian envelopes in physical lattice-site coordinates, fixed 9 nonharmonic wave numbers .29+.19k+.013k², k=0..8). Golden quadratic phase, non-golden sqrt2 quadratic phase, random phase and 1/(k+1) amplitude power law control with same random phases; one seed only. Common, relative and mixed parity at E=.25, branch actions N/2; N=64,128. Common and relative exact energy match by symmetry; mixed separately matched by bisection. Fixed windows 32,64 and Hann DFT of local total and relative density (sum over nine central sites), strain and momentum at center, normalized one-sided complex cross spectral sum of relative density and strain. Fourth-order splitting dt=.04,.02, short onset t=.04,.02,.01 integrated in 20 steps. Initial code parse error on unary minus before exponentiation corrected before execution. Assertions executed in JS sandbox. Maximum absolute energy/action/mean-strain discrepancies {"maxE":0.0000011939570933594545,"maxA":1.4779288903810084e-12,"maxMean":1.9012569296705806e-15}; max absolute timestep discrepancy in peak bare mechanical energy or spectral powers 0.000011288040601489108. All assertions succeeded. Common channel stays dark to tolerances; relative/mixed obey quartic onset at t=.01 within 2%. Spectral centroids depend on observation window and preparation; finite windows and finite rings cannot identify universal logarithmic lines, no arithmetic inputs or fits. Common/relative parity is a deliberately selected symmetry, not emergent geometry; mixed relative and common pulse shapes differ; one random seed, no statistical significance or thermodynamic convergence. No lab validation or independent audit. No RH proof or decisive broad falsification.

RESUME HERE: audit quartic coefficient and dark-channel invariance. Next use controlled symmetry-breaking mass/onsite detuning with matched actions and energy; measure dark-channel leakage scaling, separating genuine resonance from exact exchange symmetry. Manager may independently audit significance. No schedules changed.

## Executed code
~~~javascript
function experiment(){
const J=1,c=1,g=.5,u=.5,v=.5,E0=.25,phi=(1+Math.sqrt(5))/2,T=64,ds=.16;
function run(N,kind,parity,dt){
let ar=new Float64Array(N),ai=ar.slice(),br=ar.slice(),bi=ar.slice(),e=ar.slice(),p=ar.slice(),f=ar.slice(),h=ar.slice(),seed=107;
let rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/2**32);
let phases=Array.from({length:9},(_,i)=>kind==="golden"?2*Math.PI*(i+1)**2/phi**2:kind==="nongolden"?2*Math.PI*(i+1)**2/Math.sqrt(2):2*Math.PI*rnd());
for(let j=0;j<N;j++){let x=j-N/2;for(let k=0;k<9;k++){let q=.29+.19*k+.013*k*k,amp=kind==="power"?1/(k+1):1;f[j]+=amp*Math.exp(-x*x/32)*Math.cos(q*x+phases[k]);h[j]+=amp*Math.exp(-((x-2)**2)/32)*Math.sin(q*(x-2)+phases[k]);}}
function set(a){for(let j=0;j<N;j++){let x=a*(f[j]+(parity==="mixed"?h[j]:0)),y=a*(parity==="relative"?-f[j]:f[j]-(parity==="mixed"?h[j]:0));ar[j]=Math.cos(x)/Math.sqrt(2);ai[j]=Math.sin(x)/Math.sqrt(2);br[j]=Math.cos(y)/Math.sqrt(2);bi[j]=Math.sin(y)/Math.sqrt(2);}}
function obs(){let E=0,M=0,R=0,sa=0,sb=0,sym=0,rel=0,mean=0;for(let j=0;j<N;j++){let k=(j+1)%N,na=ar[j]**2+ai[j]**2,nb=br[j]**2+bi[j]**2,n=na+nb,s=na-nb;
let hop=J*((ar[j]-ar[k])**2+(ai[j]-ai[k])**2+(br[j]-br[k])**2+(bi[j]-bi[k])**2),m=.5*(c*e[j]**2+p[j]**2);
E+=hop+.5*u*(n-1)**2+.5*v*s*s+g*e[j]*s+m;M+=m;R+=s*s;sa+=na;sb+=nb;mean+=e[j];
if(Math.abs(j-N/2)<=4){sym+=n-1;rel+=s;}}
return {E,M,R,sa,sb,mean,sym,rel,strain:e[N/2],mom:p[N/2]}}
let lo=0,hi=.01;set(hi);while(obs().E<E0&&hi<1){hi*=2;set(hi)}if(obs().E<E0)throw Error("match");
for(let k=0;k<60;k++){let m=(lo+hi)/2;set(m);if(obs().E>E0)hi=m;else lo=m}set((lo+hi)/2);
let jcur=f.map((_,j)=>{let k=(j+1)%N;return 2*J*(ar[j]*ai[k]-ai[j]*ar[k]-br[j]*bi[k]+bi[j]*br[k])}),sd=jcur.map((x,j)=>jcur[(j+N-1)%N]-x),lead=sd.reduce((z,x,j)=>z+(x-sd[(j+N-1)%N])**2,0)*g*g/8;
function kick(t){for(let j=0;j<N;j++){let na=ar[j]**2+ai[j]**2,nb=br[j]**2+bi[j]**2,n=na+nb,s=na-nb,V=t*(u*n+v*s+g*e[j]),W=t*(u*n-v*s-g*e[j]),x=ar[j],y=ai[j],z=br[j],w=bi[j];ar[j]=x*Math.cos(V)+y*Math.sin(V);ai[j]=y*Math.cos(V)-x*Math.sin(V);br[j]=z*Math.cos(W)+w*Math.sin(W);bi[j]=w*Math.cos(W)-z*Math.sin(W)}
for(let j=0;j<N;j++){let l=(j+N-1)%N;p[j]+=t*(c*(e[j]-e[l])+g*(ar[j]**2+ai[j]**2-br[j]**2-bi[j]**2-ar[l]**2-ai[l]**2+br[l]**2+bi[l]**2))}}
function bonds(t,par){let C=Math.cos(2*J*t),S=Math.sin(2*J*t);for(let j=par;j<N;j+=2){let k=(j+1)%N;for(let [r,i] of [[ar,ai],[br,bi]]){let x=(r[j]+r[k])/2,y=(i[j]+i[k])/2,a=(r[j]-r[k])/2,b=(i[j]-i[k])/2,z=C*a+S*b,w=C*b-S*a;r[j]=x+z;r[k]=x-z;i[j]=y+w;i[k]=y-w}}}
function s2(t){kick(t/2);for(let j=0;j<N;j++)e[j]+=t*(p[(j+1)%N]-p[j]);bonds(t/2,0);bonds(t,1);bonds(t/2,0);kick(t/2)}
let y=1/(2-Math.cbrt(2));function step(t){s2(y*t);s2((1-2*y)*t);s2(y*t)}
let initial=[ar.slice(),ai.slice(),br.slice(),bi.slice()];let onset=[];for(let t of [.04,.02,.01]){[ar,ai,br,bi]=initial.map(a=>a.slice());e.fill(0);p.fill(0);for(let k=0;k<20;k++)step(t/20);onset.push(lead>1e-20?obs().M/(lead*t**4):obs().M)}
[ar,ai,br,bi]=initial.map(a=>a.slice());e.fill(0);p.fill(0);
let maxE=0,maxA=0,maxM=0,maxR=0,maxMean=0,samples=[],stride=Math.round(ds/dt);
for(let i=0;i<=Math.round(T/dt);i++){if(i)step(dt);let z=obs();maxE=Math.max(maxE,Math.abs(z.E-E0));maxA=Math.max(maxA,Math.abs(z.sa-N/2),Math.abs(z.sb-N/2));maxM=Math.max(maxM,z.M);maxR=Math.max(maxR,z.R);maxMean=Math.max(maxMean,Math.abs(z.mean));if(i<Math.round(T/dt)&&i%stride===0)samples.push([z.sym,z.rel,z.strain,z.mom]);}
function spec(L){let ps=Array.from({length:4},()=>[]),cross=[],q=[];for(let k=0;k<=L/2;k++){let re=[0,0,0,0],im=[0,0,0,0];for(let j=0;j<L;j++){let w=Math.sin(Math.PI*j/L)**2,a=2*Math.PI*j*k/L;for(let l=0;l<4;l++){re[l]+=w*samples[j][l]*Math.cos(a)/L;im[l]-=w*samples[j][l]*Math.sin(a)/L;}}let d=k===0||k===L/2?1:2;for(let l=0;l<4;l++)ps[l].push(d*(re[l]**2+im[l]**2));cross.push(d*(re[1]*re[2]+im[1]*im[2]));q.push(d*(im[1]*re[2]-re[1]*im[2]));}
let power=ps.map(a=>a.reduce((s,x)=>s+x,0)),centroid=ps.map((a,l)=>power[l]>1e-20?a.reduce((s,x,k)=>s+x*2*Math.PI*k/(L*ds),0)/power[l]:null),bands=ps.map((a,l)=>power[l]>1e-20?a.reduce((s,x,k)=>s+(2*Math.PI*k/(L*ds)<.5?x:0),0)/power[l]:null),den=Math.sqrt(power[1]*power[2]);return {duration:L*ds,power,centroid,bands,cross:den>1e-20?[cross.reduce((a,b)=>a+b,0)/den,q.reduce((a,b)=>a+b,0)/den]:null}}
let result={N,kind,parity,dt,lead,onset,maxE,maxA,maxM,maxR,maxMean,short:spec(samples.length/2),long:spec(samples.length)};
if(maxE>2e-5||maxA>1e-8||maxMean>1e-8||(parity==="common"?(maxM>1e-20||maxR>1e-20):Math.abs(onset[2]-1)>.02))throw Error(JSON.stringify(result));
return result;
}
let rows=[],ref=0,coarse=[];for(let N of [64,128])for(let k of ["golden","nongolden","random","power"])for(let p of ["common","relative","mixed"]){let a=run(N,k,p,.04),b=run(N,k,p,.02);rows.push(b);coarse.push(a);ref=Math.max(ref,Math.abs(a.maxM-b.maxM),...a.long.power.map((x,i)=>Math.abs(x-b.long.power[i])));}
if(ref>1e-4)throw Error("ref "+ref);
return {rows,coarse,ref,worst:Object.fromEntries(["maxE","maxA","maxMean"].map(k=>[k,Math.max(...rows.concat(coarse).map(r=>r[k]))]))}
}
console.log(JSON.stringify(experiment(),null,2))
~~~

## Full receipt
~~~json
{
  "rows": [
    {
      "N": 64,
      "kind": "golden",
      "parity": "common",
      "dt": 0.02,
      "lead": 1.481129218974943e-34,
      "onset": [
        1.6020784280710524e-36,
        7.648591690267886e-37,
        9.733871107153755e-38
      ],
      "maxE": 5.246134898717614e-8,
      "maxA": 1.5987211554602254e-13,
      "maxM": 1.3052420629098325e-27,
      "maxR": 7.397521568294661e-27,
      "maxMean": 5.218807926102756e-29,
      "short": {
        "duration": 32,
        "power": [
          0.0005119881938559509,
          6.893556250116666e-30,
          3.910842216071306e-32,
          1.188168782560875e-31
        ],
        "centroid": [
          1.2687196585808944,
          null,
          null,
          null
        ],
        "bands": [
          0.556621900290615,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.001661068445506611,
          1.3212566448869009e-28,
          9.059314529003379e-31,
          2.083059164517818e-30
        ],
        "centroid": [
          0.8952285577314067,
          null,
          null,
          null
        ],
        "bands": [
          0.440609305216223,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 64,
      "kind": "golden",
      "parity": "relative",
      "dt": 0.02,
      "lead": 0.19894830806202807,
      "onset": [
        0.9964708748678481,
        0.9991164972512027,
        0.999779047886517
      ],
      "maxE": 4.5718270891281776e-8,
      "maxA": 1.9895196601282805e-13,
      "maxM": 0.055202283174165326,
      "maxR": 0.2342713687482443,
      "maxMean": 1.7104373473131318e-15,
      "short": {
        "duration": 32,
        "power": [
          0.00003198574232103563,
          0.0018756247715103732,
          0.0001421474906668393,
          0.00013004929376786824
        ],
        "centroid": [
          0.9779516359546014,
          0.3742276226931457,
          1.6167764061432275,
          1.8664005733388358
        ],
        "bands": [
          0.7611244618911985,
          0.9339626362899327,
          0.08722677421480128,
          0.012764941604628866
        ],
        "cross": [
          -0.1422659767049635,
          0.21052497545835597
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0004226425185169322,
          0.0008073307476526446,
          0.00006620350579349674,
          0.00009538861702764289
        ],
        "centroid": [
          0.4490439382306591,
          1.201345749209637,
          1.63184635690595,
          1.9413360946649985
        ],
        "bands": [
          0.8516647661269007,
          0.3544972824676306,
          0.04514653375621399,
          0.009511077533506381
        ],
        "cross": [
          0.2593152432409807,
          0.21128411230659333
        ]
      }
    },
    {
      "N": 64,
      "kind": "golden",
      "parity": "mixed",
      "dt": 0.02,
      "lead": 0.09901497182077128,
      "onset": [
        0.9957838295064835,
        0.9987580818483098,
        0.9995963030794403
      ],
      "maxE": 4.235115863560068e-8,
      "maxA": 1.7408297026122455e-13,
      "maxM": 0.028916239357817966,
      "maxR": 0.11810216755052126,
      "maxMean": 4.657732532997727e-16,
      "short": {
        "duration": 32,
        "power": [
          0.0002636462314411485,
          0.000646871014783837,
          0.000058924423440746564,
          0.000044752529827845986
        ],
        "centroid": [
          1.077091776629347,
          0.34674281667834783,
          1.3018332265207102,
          1.5278927884709725
        ],
        "bands": [
          0.6163292978625812,
          0.9073040441480384,
          0.1296477866925084,
          0.06548318995853769
        ],
        "cross": [
          -0.1437754845553978,
          0.25941162735478857
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0009943415343620621,
          0.0008054453308908162,
          0.00004111166418813516,
          0.00010233179196538457
        ],
        "centroid": [
          0.7233406199553677,
          1.6567058315106578,
          1.7446596087454795,
          2.2332853646055586
        ],
        "bands": [
          0.5189821936273943,
          0.21276976876451248,
          0.07379946719571488,
          0.05281855247534347
        ],
        "cross": [
          0.5183217179620572,
          0.09798092160673981
        ]
      }
    },
    {
      "N": 64,
      "kind": "nongolden",
      "parity": "common",
      "dt": 0.02,
      "lead": 8.509645672677664e-35,
      "onset": [
        3.1238854355365156e-36,
        4.9515631458894575e-37,
        2.10598319363767e-37
      ],
      "maxE": 7.088689762957401e-8,
      "maxA": 1.7408297026122455e-13,
      "maxM": 1.631730121354403e-27,
      "maxR": 7.562550653369315e-27,
      "maxMean": 7.967495142732219e-29,
      "short": {
        "duration": 32,
        "power": [
          0.00004967005593312703,
          2.621115658423254e-31,
          1.1779905413906356e-33,
          6.90784998197923e-34
        ],
        "centroid": [
          0.8337309336704587,
          null,
          null,
          null
        ],
        "bands": [
          0.698210506357861,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.001650067069705431,
          1.881524337315151e-28,
          2.247828012553454e-30,
          2.1268939800747586e-30
        ],
        "centroid": [
          1.7027929555760064,
          null,
          null,
          null
        ],
        "bands": [
          0.194964850992349,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 64,
      "kind": "nongolden",
      "parity": "relative",
      "dt": 0.02,
      "lead": 0.2689733592442163,
      "onset": [
        0.9957925782839546,
        0.9989465147651159,
        0.9997365267083703
      ],
      "maxE": 7.481690983413003e-8,
      "maxA": 2.2026824808563106e-13,
      "maxM": 0.0396185870710893,
      "maxR": 0.21949895681288745,
      "maxMean": 4.371503159461554e-16,
      "short": {
        "duration": 32,
        "power": [
          0.000024138797466533372,
          0.00003527674036111712,
          0.000004183816322672933,
          0.00002615700505735006
        ],
        "centroid": [
          0.6625009660945901,
          1.2049464177235547,
          1.3704098441362862,
          1.135314734695661
        ],
        "bands": [
          0.8523068665986121,
          0.32081538388450626,
          0.12421978447849573,
          0.29572677908268596
        ],
        "cross": [
          -0.055068994569743034,
          0.3544187078526735
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.00026155836922524034,
          0.0008780854153897036,
          0.000048264307331429874,
          0.00007834065516747989
        ],
        "centroid": [
          0.28263934892321735,
          2.3293401960900635,
          2.1915805975335405,
          2.159203221189853
        ],
        "bands": [
          0.8854497278589075,
          0.002444181134964648,
          0.000907413982282648,
          0.03749828518069753
        ],
        "cross": [
          0.08043345716723455,
          -0.014871617751195143
        ]
      }
    },
    {
      "N": 64,
      "kind": "nongolden",
      "parity": "mixed",
      "dt": 0.02,
      "lead": 0.1344878879963571,
      "onset": [
        0.9957650465178389,
        0.9989318855681023,
        0.9997290488592194
      ],
      "maxE": 6.995436169221492e-8,
      "maxA": 2.7355895326763857e-13,
      "maxM": 0.022854568776626172,
      "maxR": 0.10970929806085034,
      "maxMean": 8.439429710627167e-16,
      "short": {
        "duration": 32,
        "power": [
          0.00004369660984871318,
          0.000849691477012667,
          0.00004574772939409101,
          0.00004562489043813218
        ],
        "centroid": [
          0.44525192909158934,
          0.28566362780069576,
          1.4505687218833878,
          1.6935008491032875
        ],
        "bands": [
          0.8612166869912877,
          0.957250461080875,
          0.1998769143887734,
          0.09494054671621163
        ],
        "cross": [
          -0.3462509570056394,
          0.1568442506284602
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.000944571581431942,
          0.00033265877678618035,
          0.000025131739481135343,
          0.0000996789052668109
        ],
        "centroid": [
          1.4758871671387417,
          1.2081643932222312,
          1.8682430697231664,
          2.0704632035326225
        ],
        "bands": [
          0.2955692149733632,
          0.41588670794581867,
          0.03969271170464146,
          0.039765328947917615
        ],
        "cross": [
          -0.27405102023917927,
          -0.06351022810582299
        ]
      }
    },
    {
      "N": 64,
      "kind": "random",
      "parity": "common",
      "dt": 0.02,
      "lead": 2.257459939736271e-34,
      "onset": [
        1.9572234105459272e-36,
        7.86449020718947e-37,
        1.7603258872104414e-37
      ],
      "maxE": 5.610468917227607e-8,
      "maxA": 1.6697754290362354e-13,
      "maxM": 1.1124074713816465e-27,
      "maxR": 6.324778589270971e-27,
      "maxMean": 1.1832913578315177e-28,
      "short": {
        "duration": 32,
        "power": [
          0.00018728323986222728,
          9.378611404575321e-39,
          4.2951053547862616e-35,
          3.5854603129131123e-35
        ],
        "centroid": [
          1.8953986226502528,
          null,
          null,
          null
        ],
        "bands": [
          0.4162748355177186,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.0016818086928985785,
          4.360091949803492e-29,
          5.589662174300775e-31,
          3.9350080270153953e-31
        ],
        "centroid": [
          1.4053999079063642,
          null,
          null,
          null
        ],
        "bands": [
          0.43635332420160233,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 64,
      "kind": "random",
      "parity": "relative",
      "dt": 0.02,
      "lead": 0.21550633899909438,
      "onset": [
        0.9962988060701836,
        0.9990733813936425,
        0.9997682627482884
      ],
      "maxE": 4.923678542656518e-8,
      "maxA": 1.7763568394002505e-13,
      "maxM": 0.047269000597620466,
      "maxR": 0.2371447620373889,
      "maxMean": 3.7860339863193815e-16,
      "short": {
        "duration": 32,
        "power": [
          0.000024995833836165537,
          0.00034868230166978616,
          0.00009475826855003155,
          0.00008368239793930769
        ],
        "centroid": [
          0.4647629112584707,
          1.143716255410827,
          1.6800576792798994,
          1.8669397775371392
        ],
        "bands": [
          0.911626094379136,
          0.6647382455272364,
          0.06081961490679764,
          0.02033267925467832
        ],
        "cross": [
          0.041216615747692566,
          0.2702096468639888
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.00040285459435394515,
          0.0007640670656326036,
          0.000053574567073609016,
          0.00006314640832255395
        ],
        "centroid": [
          0.2676265971274071,
          2.4983721540323605,
          2.2012356136251747,
          2.2328643075023256
        ],
        "bands": [
          0.9090142736722755,
          0.05551977053372784,
          0.011853532785135738,
          0.00958450388908263
        ],
        "cross": [
          0.4781835461189058,
          0.1309573011580912
        ]
      }
    },
    {
      "N": 64,
      "kind": "random",
      "parity": "mixed",
      "dt": 0.02,
      "lead": 0.10662772969329393,
      "onset": [
        0.9998945863556676,
        1.0008620827520665,
        1.000659425960138
      ],
      "maxE": 5.193926400082205e-8,
      "maxA": 1.2789769243681803e-13,
      "maxM": 0.022356590139104238,
      "maxR": 0.12084525090714249,
      "maxMean": 7.667477763817487e-16,
      "short": {
        "duration": 32,
        "power": [
          0.00011176108344559001,
          0.00038199338695254896,
          0.00002469130074590199,
          0.000016806633891721223
        ],
        "centroid": [
          1.7240572259579292,
          0.33616941883799406,
          0.9052777136470392,
          1.1932631330152654
        ],
        "bands": [
          0.4882965002730232,
          0.833238067861708,
          0.319081683240439,
          0.22318238231689028
        ],
        "cross": [
          -0.3530571632252527,
          0.07025522381924555
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0009339525457830377,
          0.00031250126895600343,
          0.000019931708624605466,
          0.000045492607468952884
        ],
        "centroid": [
          1.2960374392688374,
          1.5960653158874643,
          1.8688054326100119,
          2.218298015056406
        ],
        "bands": [
          0.5044258112905166,
          0.18435453826295345,
          0.0280564869658454,
          0.08863845726987461
        ],
        "cross": [
          -0.23501046983947904,
          0.16516374735123526
        ]
      }
    },
    {
      "N": 64,
      "kind": "power",
      "parity": "common",
      "dt": 0.02,
      "lead": 1.6569895210503773e-35,
      "onset": [
        2.8251794397823515e-36,
        1.2002267707217645e-36,
        2.531880548193553e-37
      ],
      "maxE": 2.9777970811384336e-8,
      "maxA": 2.2026824808563106e-13,
      "maxM": 1.1541017853901215e-27,
      "maxR": 4.7842842342819746e-27,
      "maxMean": 5.99534287967969e-29,
      "short": {
        "duration": 32,
        "power": [
          0.0007161607840172335,
          0,
          5.653798965926606e-35,
          1.479218120102271e-34
        ],
        "centroid": [
          0.5192149728399343,
          null,
          null,
          null
        ],
        "bands": [
          0.7004935610201396,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.0038061600546931145,
          3.2498838351989104e-29,
          4.176732811156518e-31,
          7.041388305714842e-31
        ],
        "centroid": [
          0.698086732797297,
          null,
          null,
          null
        ],
        "bands": [
          0.6514811800397254,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 64,
      "kind": "power",
      "parity": "relative",
      "dt": 0.02,
      "lead": 0.12289999517388672,
      "onset": [
        0.9968009414427959,
        0.9991991913245467,
        0.9997997325102222
      ],
      "maxE": 2.434208634660706e-8,
      "maxA": 1.4566126083082054e-13,
      "maxM": 0.09302204711631146,
      "maxR": 0.2544631308197943,
      "maxMean": 1.2320873488125272e-15,
      "short": {
        "duration": 32,
        "power": [
          0.000056246606722251714,
          0.0012416276246145254,
          0.00008000361174302981,
          0.00008294306955323727
        ],
        "centroid": [
          0.7204173275032774,
          0.4185739239009172,
          1.0138510278759447,
          0.9114456479772657
        ],
        "bands": [
          0.7933744387352002,
          0.858085155291023,
          0.3752925004775412,
          0.5311812496159551
        ],
        "cross": [
          -0.12321625468758259,
          0.5527428795281262
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0005305997153984013,
          0.0009492927755976484,
          0.000059955824368221436,
          0.0000903929868295963
        ],
        "centroid": [
          0.3306329608459292,
          1.4624759380194075,
          1.4779363137885861,
          1.3455792307267187
        ],
        "bands": [
          0.867704984665182,
          0.2030239885147836,
          0.05525711323104686,
          0.2382093284483589
        ],
        "cross": [
          0.38036408078317024,
          0.21495294574802362
        ]
      }
    },
    {
      "N": 64,
      "kind": "power",
      "parity": "mixed",
      "dt": 0.02,
      "lead": 0.060300219145043896,
      "onset": [
        0.9969890587229029,
        0.9992787734707654,
        0.9998354466351379
      ],
      "maxE": 2.2974259272778852e-8,
      "maxA": 3.339550858072471e-13,
      "maxM": 0.048041185211917,
      "maxR": 0.13454481183831338,
      "maxMean": 5.828670879282072e-16,
      "short": {
        "duration": 32,
        "power": [
          0.00044905814932626024,
          0.009730942835964422,
          0.00015561497936219962,
          0.00006799628638790087
        ],
        "centroid": [
          0.4552863352209212,
          0.12378206672815316,
          0.3354794822117019,
          0.4619565678116072
        ],
        "bands": [
          0.7313650910459721,
          0.984210537013112,
          0.7906053530533991,
          0.6526644144010314
        ],
        "cross": [
          -0.7692768388772709,
          0.13759087536897785
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0018812367471337155,
          0.0015995454586575748,
          0.00005135509228125219,
          0.00010288036172908976
        ],
        "centroid": [
          0.700300337322514,
          0.5577954626267474,
          1.2208984866991923,
          1.2792667679686776
        ],
        "bands": [
          0.6737847299266246,
          0.7417218206764369,
          0.20436092696637193,
          0.2335499949536931
        ],
        "cross": [
          -0.25660956966977727,
          0.17348952545085353
        ]
      }
    },
    {
      "N": 128,
      "kind": "golden",
      "parity": "common",
      "dt": 0.02,
      "lead": 1.481129218974943e-34,
      "onset": [
        2.70703804961197e-36,
        2.0789325151899385e-36,
        1.3463511790909514e-37
      ],
      "maxE": 5.2461349264731894e-8,
      "maxA": 6.536993168992922e-13,
      "maxM": 2.221625545441314e-27,
      "maxR": 1.1934695124016154e-26,
      "maxMean": 1.2976761890885644e-28,
      "short": {
        "duration": 32,
        "power": [
          0.0005103814480872174,
          7.210950526181255e-34,
          9.968620279603757e-35,
          8.476328529812031e-35
        ],
        "centroid": [
          1.2659805609271286,
          null,
          null,
          null
        ],
        "bands": [
          0.5544503829789875,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.000052102652535955504,
          1.6973730180411157e-29,
          6.352985852859273e-31,
          9.221473709105087e-31
        ],
        "centroid": [
          3.3250232887684676,
          null,
          null,
          null
        ],
        "bands": [
          0.21281618543275768,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 128,
      "kind": "golden",
      "parity": "relative",
      "dt": 0.02,
      "lead": 0.19894830806202807,
      "onset": [
        0.9964708748678471,
        0.9991164972512041,
        0.999779047886517
      ],
      "maxE": 4.57182718904825e-8,
      "maxA": 9.237055564881302e-13,
      "maxM": 0.05306139327068095,
      "maxR": 0.2342713687482443,
      "maxMean": 1.609443914946107e-15,
      "short": {
        "duration": 32,
        "power": [
          0.00003190072382070061,
          0.0018752072528058943,
          0.00014220232038510315,
          0.00013010627910452002
        ],
        "centroid": [
          0.9736523391173239,
          0.3737454718079945,
          1.6167243451552644,
          1.8663267167764848
        ],
        "bands": [
          0.7552508859227745,
          0.9340316027143903,
          0.08720294533721737,
          0.012746240273463038
        ],
        "cross": [
          -0.14334835817707023,
          0.21011200710118513
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.00000435212274797095,
          0.00011215420290644894,
          0.00003405115054682182,
          0.00003409551746014418
        ],
        "centroid": [
          2.6248372528537596,
          1.078791295685651,
          1.818817039625223,
          1.9381067498815954
        ],
        "bands": [
          0.416493461086894,
          0.7742490744011542,
          0.016719469584269973,
          0.0026717514036813834
        ],
        "cross": [
          0.010722486851348053,
          0.02928152877296586
        ]
      }
    },
    {
      "N": 128,
      "kind": "golden",
      "parity": "mixed",
      "dt": 0.02,
      "lead": 0.09901497182077128,
      "onset": [
        0.9957838295064891,
        0.9987580818483042,
        0.9995963030794607
      ],
      "maxE": 4.235115863560068e-8,
      "maxA": 8.455458555545192e-13,
      "maxM": 0.02696744446460526,
      "maxR": 0.1181021675505209,
      "maxMean": 1.5352302762394743e-15,
      "short": {
        "duration": 32,
        "power": [
          0.00026298560553392983,
          0.0006451892371688847,
          0.00005890886052550736,
          0.00004471697660449843
        ],
        "centroid": [
          1.0739770784462308,
          0.3406457271695637,
          1.3015769662510424,
          1.5273785396351178
        ],
        "bands": [
          0.6134716442077124,
          0.9098833631986223,
          0.12971081287917446,
          0.06561456322876177
        ],
        "cross": [
          -0.14410838093802517,
          0.2606545157025705
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.000020267858795669616,
          0.00003920370253380211,
          0.000005017623850868364,
          0.000005596441716240902
        ],
        "centroid": [
          2.8425953161640787,
          0.36635877140327,
          1.5017453081378456,
          1.6644017015538257
        ],
        "bands": [
          0.31567444155441454,
          0.9099858030464862,
          0.08573951897566545,
          0.0365709387436558
        ],
        "cross": [
          -0.027692722749659563,
          0.25152751471828827
        ]
      }
    },
    {
      "N": 128,
      "kind": "nongolden",
      "parity": "common",
      "dt": 0.02,
      "lead": 8.509645672677664e-35,
      "onset": [
        3.732850645409512e-36,
        1.6544174074224296e-36,
        2.083658656307042e-37
      ],
      "maxE": 7.088689724099595e-8,
      "maxA": 7.247535904753022e-13,
      "maxM": 2.0787700474887065e-27,
      "maxR": 1.3340010767324543e-26,
      "maxMean": 1.7197167733818057e-28,
      "short": {
        "duration": 32,
        "power": [
          0.00004517665005965441,
          5.504954683502136e-31,
          6.5548482411307224e-34,
          1.3560972357915224e-33
        ],
        "centroid": [
          0.6702838382747331,
          null,
          null,
          null
        ],
        "bands": [
          0.765134731474079,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.0000035587584508496303,
          4.513297361953927e-29,
          9.674740871190842e-31,
          1.607805152660333e-30
        ],
        "centroid": [
          2.1924967668556024,
          null,
          null,
          null
        ],
        "bands": [
          0.444899900872426,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 128,
      "kind": "nongolden",
      "parity": "relative",
      "dt": 0.02,
      "lead": 0.2689733592442163,
      "onset": [
        0.9957925782839558,
        0.9989465147651145,
        0.9997365267083692
      ],
      "maxE": 7.481691299826565e-8,
      "maxA": 9.308109838457312e-13,
      "maxM": 0.039199608985136844,
      "maxR": 0.21949895681288767,
      "maxMean": 1.3010426069826053e-15,
      "short": {
        "duration": 32,
        "power": [
          0.000024105109552185378,
          0.00003373268825792605,
          0.000004180816004355166,
          0.000026165876658447263
        ],
        "centroid": [
          0.6600786324091878,
          1.1411487471341217,
          1.3695615181658014,
          1.1355086841294704
        ],
        "bands": [
          0.8495474479171274,
          0.33427602051160454,
          0.12464650395163804,
          0.2956248787604483
        ],
        "cross": [
          -0.05863544058780002,
          0.3663395587842102
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0000019585924353205172,
          0.0000029075362996973527,
          7.178924504723081e-7,
          0.000002752245377356579
        ],
        "centroid": [
          2.2814112622075724,
          1.6294844482727098,
          1.7402296100713854,
          1.530596344933128
        ],
        "bands": [
          0.5005137217203383,
          0.4643851826197208,
          0.04578377157100066,
          0.18066584744515654
        ],
        "cross": [
          -0.04654766726119258,
          0.08362924875628251
        ]
      }
    },
    {
      "N": 128,
      "kind": "nongolden",
      "parity": "mixed",
      "dt": 0.02,
      "lead": 0.1344878879963571,
      "onset": [
        0.9957650465178406,
        0.9989318855681032,
        0.9997290488592192
      ],
      "maxE": 6.995436324652715e-8,
      "maxA": 8.313350008393172e-13,
      "maxM": 0.02133629155303907,
      "maxR": 0.10970929806085049,
      "maxMean": 6.696032617270475e-16,
      "short": {
        "duration": 32,
        "power": [
          0.000041005399229413015,
          0.000849275683066367,
          0.00004572186844959294,
          0.000045660652254664945
        ],
        "centroid": [
          0.31042401308696554,
          0.28456601341643584,
          1.4505740914408494,
          1.6940274778275513
        ],
        "bands": [
          0.914928397495824,
          0.9577649030883834,
          0.20001711762093163,
          0.0949074310915254
        ],
        "cross": [
          -0.3450397043537647,
          0.15726087200362016
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0000021524505219447184,
          0.00006638353248824751,
          0.000009034475227981535,
          0.000009507115846203375
        ],
        "centroid": [
          0.5315590679827705,
          0.8149443221918771,
          1.7893372607741151,
          1.9766739040577952
        ],
        "bands": [
          0.8494695442068756,
          0.8345415247137873,
          0.05147626415713485,
          0.02621901728257907
        ],
        "cross": [
          -0.10219578953248581,
          0.05714200278505226
        ]
      }
    },
    {
      "N": 128,
      "kind": "random",
      "parity": "common",
      "dt": 0.02,
      "lead": 2.257459939736271e-34,
      "onset": [
        2.219360981681224e-36,
        2.4611964065323365e-36,
        2.1544608550682456e-37
      ],
      "maxE": 5.6104689005742614e-8,
      "maxA": 7.602807272633072e-13,
      "maxM": 2.2689034219076504e-27,
      "maxR": 1.3343005973574054e-26,
      "maxMean": 1.7867699503255917e-28,
      "short": {
        "duration": 32,
        "power": [
          0.00018411381818449034,
          8.272890637799341e-32,
          3.0362891047173755e-34,
          1.1353259475234653e-33
        ],
        "centroid": [
          1.8856219384313813,
          null,
          null,
          null
        ],
        "bands": [
          0.4215783953568834,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.000022491166068827135,
          4.4824438861871166e-29,
          1.1576772095072014e-30,
          1.634416012254731e-30
        ],
        "centroid": [
          3.4400643371949893,
          null,
          null,
          null
        ],
        "bands": [
          0.18678415349024985,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 128,
      "kind": "random",
      "parity": "relative",
      "dt": 0.02,
      "lead": 0.21550633899909438,
      "onset": [
        0.9962988060701847,
        0.9990733813936378,
        0.9997682627482894
      ],
      "maxE": 4.923678409429755e-8,
      "maxA": 7.673861546209082e-13,
      "maxM": 0.045725035647312326,
      "maxR": 0.23714476203738852,
      "maxMean": 8.856592327306172e-16,
      "short": {
        "duration": 32,
        "power": [
          0.000024973569271717967,
          0.0003477432281656169,
          0.00009474605268521641,
          0.00008362325893816606
        ],
        "centroid": [
          0.4617458940494399,
          1.1395188262992935,
          1.6799848772125976,
          1.8668504564102224
        ],
        "bands": [
          0.9090038727099559,
          0.666674517140412,
          0.060817958054272474,
          0.020372645123535312
        ],
        "cross": [
          0.040621674690708,
          0.27077365128178865
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.000002127573424046514,
          0.000038047978124423426,
          0.000020359856043519744,
          0.000018283111917630136
        ],
        "centroid": [
          1.9113808317101733,
          2.190695527843001,
          1.836435465513089,
          1.9831518916617745
        ],
        "bands": [
          0.5899692180955043,
          0.4791974456812939,
          0.0161300592078096,
          0.007078287931845647
        ],
        "cross": [
          0.07078601032134402,
          -0.014315267450949205
        ]
      }
    },
    {
      "N": 128,
      "kind": "random",
      "parity": "mixed",
      "dt": 0.02,
      "lead": 0.10662772969329393,
      "onset": [
        0.9998945863556741,
        1.0008620827520573,
        1.0006594259601338
      ],
      "maxE": 5.066500713413191e-8,
      "maxA": 8.313350008393172e-13,
      "maxM": 0.021722680091438865,
      "maxR": 0.12084525090714202,
      "maxMean": 3.920475055707584e-16,
      "short": {
        "duration": 32,
        "power": [
          0.00011041129820697261,
          0.00038042802381012264,
          0.00002467836227815566,
          0.000016746465455915664
        ],
        "centroid": [
          1.7149851538993595,
          0.3278710459679722,
          0.9043197988330804,
          1.1888371527469792
        ],
        "bands": [
          0.49236086710619514,
          0.8362134529851253,
          0.3191986555508596,
          0.22374325303932374
        ],
        "cross": [
          -0.3553521258202126,
          0.07142265425632992
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.000012796443338226521,
          0.00003817863189795097,
          0.000002049927934224915,
          0.0000019233324384531914
        ],
        "centroid": [
          3.2838221883375818,
          0.6183486625735697,
          1.3726276175095025,
          1.9733663596869042
        ],
        "bands": [
          0.23144232441566093,
          0.832306892094072,
          0.2264512447710997,
          0.11595148461993528
        ],
        "cross": [
          -0.24734635963245044,
          0.1793842692090921
        ]
      }
    },
    {
      "N": 128,
      "kind": "power",
      "parity": "common",
      "dt": 0.02,
      "lead": 1.6569895210503773e-35,
      "onset": [
        3.362737454580652e-36,
        2.3869572895531787e-36,
        2.367775178221571e-37
      ],
      "maxE": 2.9777970256272823e-8,
      "maxA": 5.897504706808832e-13,
      "maxM": 2.434221447431377e-27,
      "maxR": 1.165935185321491e-26,
      "maxMean": 1.206957184988148e-28,
      "short": {
        "duration": 32,
        "power": [
          0.0007130596548382068,
          3.619254878934269e-33,
          9.312317815053565e-35,
          1.721885792404144e-34
        ],
        "centroid": [
          0.5117044339927403,
          null,
          null,
          null
        ],
        "bands": [
          0.7031119454116936,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.00003987444104732344,
          2.0972470941091487e-28,
          4.4096298732578495e-31,
          1.2173058629986263e-30
        ],
        "centroid": [
          1.0501303976118137,
          null,
          null,
          null
        ],
        "bands": [
          0.6761736750255122,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 128,
      "kind": "power",
      "parity": "relative",
      "dt": 0.02,
      "lead": 0.12289999517388672,
      "onset": [
        0.9968009414427985,
        0.9991991913245428,
        0.9997997325102222
      ],
      "maxE": 2.4342086402118213e-8,
      "maxA": 9.947598300641403e-13,
      "maxM": 0.09302204434837306,
      "maxR": 0.2544631308197949,
      "maxMean": 1.9012569296705806e-15,
      "short": {
        "duration": 32,
        "power": [
          0.0000561727000033871,
          0.0012410122679003023,
          0.00008000068512778502,
          0.0000829099097392874
        ],
        "centroid": [
          0.7151566335611699,
          0.41748305147516074,
          1.0138193758267846,
          0.9109924056392923
        ],
        "bands": [
          0.7926006687637266,
          0.8589609098218771,
          0.37531315226036266,
          0.5314820077220536
        ],
        "cross": [
          -0.12337294306496852,
          0.5529068197553266
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.000013434830255915703,
          0.00012261010363718352,
          0.000009283803750636194,
          0.000010111786619423756
        ],
        "centroid": [
          1.445447095066542,
          0.488256501719775,
          1.4929653528866045,
          1.335713450681783
        ],
        "bands": [
          0.6937326632391076,
          0.8921356444981653,
          0.19796874376655219,
          0.35942278956230084
        ],
        "cross": [
          -0.1183653363113604,
          0.2912610990577616
        ]
      }
    },
    {
      "N": 128,
      "kind": "power",
      "parity": "mixed",
      "dt": 0.02,
      "lead": 0.060300219145043896,
      "onset": [
        0.9969890587229047,
        0.9992787734707468,
        0.9998354466350962
      ],
      "maxE": 2.2426680290621448e-8,
      "maxA": 6.608047442568932e-13,
      "maxM": 0.048041183664602395,
      "maxR": 0.13429933520955362,
      "maxMean": 7.754213937616328e-16,
      "short": {
        "duration": 32,
        "power": [
          0.0004480316837020571,
          0.00972896900298873,
          0.00015560687395162542,
          0.00006794036341527193
        ],
        "centroid": [
          0.4515296749262729,
          0.12338359711619613,
          0.3353376438240975,
          0.46027810819361165
        ],
        "bands": [
          0.7324585962479566,
          0.9844051265542042,
          0.7906342181611491,
          0.6528979535998111
        ],
        "cross": [
          -0.7694637411748854,
          0.137710452738014
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.00002680767082708846,
          0.0007922865099880635,
          0.000008850779282293036,
          0.000004070114190538385
        ],
        "centroid": [
          1.034986144297034,
          0.130756442291142,
          0.39444537392784734,
          0.6313805610349033
        ],
        "bands": [
          0.6948824902515769,
          0.9886499784539272,
          0.8168067162565528,
          0.6739480420017854
        ],
        "cross": [
          -0.7324145602680893,
          0.2781556296891006
        ]
      }
    }
  ],
  "coarse": [
    {
      "N": 64,
      "kind": "golden",
      "parity": "common",
      "dt": 0.04,
      "lead": 1.481129218974943e-34,
      "onset": [
        1.6020784280710524e-36,
        7.648591690267886e-37,
        9.733871107153755e-38
      ],
      "maxE": 8.388674493375881e-7,
      "maxA": 9.947598300641403e-14,
      "maxM": 7.561755611635257e-28,
      "maxR": 4.360573483540961e-27,
      "maxMean": 4.259848888193464e-29,
      "short": {
        "duration": 32,
        "power": [
          0.0005119928780980792,
          8.511740642887824e-30,
          1.7523594523743871e-32,
          3.345737182374156e-32
        ],
        "centroid": [
          1.2687299716330998,
          null,
          null,
          null
        ],
        "bands": [
          0.5566204816470872,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.0016610660027091611,
          3.346626782096233e-29,
          1.4975423686476313e-30,
          1.883037602705051e-30
        ],
        "centroid": [
          0.8952357190832654,
          null,
          null,
          null
        ],
        "bands": [
          0.44060738157216783,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 64,
      "kind": "golden",
      "parity": "relative",
      "dt": 0.04,
      "lead": 0.19894830806202807,
      "onset": [
        0.9964708748678481,
        0.9991164972512027,
        0.999779047886517
      ],
      "maxE": 7.29926808606951e-7,
      "maxA": 1.0658141036401503e-13,
      "maxM": 0.0552011193599964,
      "maxR": 0.23427228614051282,
      "maxMean": 7.8236028766554e-16,
      "short": {
        "duration": 32,
        "power": [
          0.00003198510921144026,
          0.0018756405098623473,
          0.0001421461811991165,
          0.000130048184828352
        ],
        "centroid": [
          0.9778945234243607,
          0.374235156580703,
          1.6167682116604536,
          1.8663981859970784
        ],
        "bands": [
          0.7611361010003839,
          0.9339607118262626,
          0.08722794213966052,
          0.012764998895315596
        ],
        "cross": [
          -0.142268004441793,
          0.21052693124694266
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.000422645863060713,
          0.0008073275752815825,
          0.00006620538174308335,
          0.00009538897836678818
        ],
        "centroid": [
          0.4490421690798871,
          1.2013503053097443,
          1.6318381071696586,
          1.941317694232283
        ],
        "bands": [
          0.8516686859613116,
          0.35449644120008067,
          0.04514568817868672,
          0.009511252388512284
        ],
        "cross": [
          0.2593019607777676,
          0.21128783675342802
        ]
      }
    },
    {
      "N": 64,
      "kind": "golden",
      "parity": "mixed",
      "dt": 0.04,
      "lead": 0.09901497182077128,
      "onset": [
        0.9957838295064835,
        0.9987580818483098,
        0.9995963030794403
      ],
      "maxE": 6.746755872311105e-7,
      "maxA": 8.881784197001252e-14,
      "maxM": 0.028904951317216477,
      "maxR": 0.11805076690495776,
      "maxMean": 8.621575675604731e-16,
      "short": {
        "duration": 32,
        "power": [
          0.00026364938234289543,
          0.0006468728044711443,
          0.00005892465091905712,
          0.00004475250829889921
        ],
        "centroid": [
          1.0771110495811524,
          0.34674311401046803,
          1.301831567910054,
          1.527891733645813
        ],
        "bands": [
          0.6163259576447525,
          0.9073042423015995,
          0.1296473692996699,
          0.06548298408237782
        ],
        "cross": [
          -0.1437770709968173,
          0.25941057928153743
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0009943476576531377,
          0.0008054473197275456,
          0.00004111159356469303,
          0.00010233127552056705
        ],
        "centroid": [
          0.7233491993478164,
          1.6567005107914055,
          1.7446488318255318,
          2.2332811974790663
        ],
        "bands": [
          0.518980340281804,
          0.21276997181382465,
          0.07379921814613469,
          0.05281692501396448
        ],
        "cross": [
          0.5183167860271762,
          0.09798098289498584
        ]
      }
    },
    {
      "N": 64,
      "kind": "nongolden",
      "parity": "common",
      "dt": 0.04,
      "lead": 8.509645672677664e-35,
      "onset": [
        3.1238854355365156e-36,
        4.9515631458894575e-37,
        2.10598319363767e-37
      ],
      "maxE": 0.000001131292190148514,
      "maxA": 2.3447910280083306e-13,
      "maxM": 1.0194071960290113e-27,
      "maxR": 6.54256274738228e-27,
      "maxMean": 5.837570698635487e-29,
      "short": {
        "duration": 32,
        "power": [
          0.00004966970001597463,
          1.110848621753804e-29,
          1.3698653731044033e-31,
          1.2948590819031384e-31
        ],
        "centroid": [
          0.8337041035767162,
          null,
          null,
          null
        ],
        "bands": [
          0.6982180600732711,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.0016500645867543098,
          1.3890541147458516e-28,
          1.2087673535760859e-30,
          1.7673140847231177e-30
        ],
        "centroid": [
          1.702799562108046,
          null,
          null,
          null
        ],
        "bands": [
          0.1949622128899378,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 64,
      "kind": "nongolden",
      "parity": "relative",
      "dt": 0.04,
      "lead": 0.2689733592442163,
      "onset": [
        0.9957925782839546,
        0.9989465147651159,
        0.9997365267083703
      ],
      "maxE": 0.0000011939570933594545,
      "maxA": 1.2789769243681803e-13,
      "maxM": 0.03961857062840698,
      "maxR": 0.2188811670493665,
      "maxMean": 7.008282842946301e-16,
      "short": {
        "duration": 32,
        "power": [
          0.000024138783844288422,
          0.00003527679655935678,
          0.000004183754026696152,
          0.00002615712675002646
        ],
        "centroid": [
          0.6624818956602753,
          1.2049432056098,
          1.3703972751758726,
          1.1353176419990816
        ],
        "bands": [
          0.8523104728257682,
          0.32081698898467287,
          0.12422256598329778,
          0.2957241472698101
        ],
        "cross": [
          -0.05507417845171393,
          0.35442534820355764
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.00026155638959402054,
          0.0008780878119991659,
          0.00004826344277907887,
          0.00007833972152441038
        ],
        "centroid": [
          0.2826511508539965,
          2.32934055698859,
          2.1915774985079994,
          2.1591819095861604
        ],
        "bands": [
          0.885449940698687,
          0.0024442279844555967,
          0.000907449602457627,
          0.03749971706141464
        ],
        "cross": [
          0.08044194392287599,
          -0.014874132552706353
        ]
      }
    },
    {
      "N": 64,
      "kind": "nongolden",
      "parity": "mixed",
      "dt": 0.04,
      "lead": 0.1344878879963571,
      "onset": [
        0.9957650465178389,
        0.9989318855681023,
        0.9997290488592194
      ],
      "maxE": 0.0000011173327743585482,
      "maxA": 1.4210854715202004e-13,
      "maxM": 0.02284942309468382,
      "maxR": 0.10944068692261089,
      "maxMean": 4.926614671774132e-16,
      "short": {
        "duration": 32,
        "power": [
          0.00004369647526817,
          0.0008496956163769305,
          0.00004574734086494012,
          0.0000456244867430042
        ],
        "centroid": [
          0.44524958856830704,
          0.28566922285315854,
          1.4505591869625056,
          1.6934964811849471
        ],
        "bands": [
          0.8612185605115873,
          0.9572491156965461,
          0.19987908686240893,
          0.09494097015263635
        ],
        "cross": [
          -0.3462528748664385,
          0.15684640145372808
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0009445691715171443,
          0.0003326709715611461,
          0.000025130756414513306,
          0.00009967635959575668
        ],
        "centroid": [
          1.4759002778024763,
          1.2081235293104888,
          1.868225263415934,
          2.0704527477402643
        ],
        "bands": [
          0.29556515811733847,
          0.41590803489659456,
          0.039695546532301465,
          0.03976579470211404
        ],
        "cross": [
          -0.27402940073898885,
          -0.06351391831078128
        ]
      }
    },
    {
      "N": 64,
      "kind": "random",
      "parity": "common",
      "dt": 0.04,
      "lead": 2.257459939736271e-34,
      "onset": [
        1.9572234105459272e-36,
        7.86449020718947e-37,
        1.7603258872104414e-37
      ],
      "maxE": 8.96028837293894e-7,
      "maxA": 1.1368683772161603e-13,
      "maxM": 7.9427166423318215e-28,
      "maxR": 3.725528128886402e-27,
      "maxMean": 6.902532920683853e-29,
      "short": {
        "duration": 32,
        "power": [
          0.00018728543831760683,
          4.4356596381864314e-30,
          1.3543983218887555e-31,
          1.859579298723575e-31
        ],
        "centroid": [
          1.8954222287016238,
          null,
          null,
          null
        ],
        "bands": [
          0.4162711343392205,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.001681812394225161,
          9.994553938689544e-29,
          7.667610923006013e-31,
          1.526457459043947e-30
        ],
        "centroid": [
          1.4054077532258715,
          null,
          null,
          null
        ],
        "bands": [
          0.4363506130531914,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 64,
      "kind": "random",
      "parity": "relative",
      "dt": 0.04,
      "lead": 0.21550633899909438,
      "onset": [
        0.9962988060701836,
        0.9990733813936425,
        0.9997682627482884
      ],
      "maxE": 7.843756381631373e-7,
      "maxA": 1.4210854715202004e-13,
      "maxM": 0.04726063620786601,
      "maxR": 0.23714583767983816,
      "maxMean": 1.285430095698814e-15,
      "short": {
        "duration": 32,
        "power": [
          0.00002499567075606316,
          0.0003486864656925765,
          0.000094757807802209,
          0.00008368259261357832
        ],
        "centroid": [
          0.4647329045163815,
          1.143739512003312,
          1.680050416892558,
          1.8669346421251491
        ],
        "bands": [
          0.9116325074031765,
          0.6647333871226361,
          0.06081992745077077,
          0.020332541968444216
        ],
        "cross": [
          0.04121352365842379,
          0.2702125626604208
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.00040285640251917136,
          0.0007640737600594344,
          0.000053576249674591396,
          0.0000631434168588635
        ],
        "centroid": [
          0.2676245700278979,
          2.4983720443468105,
          2.2012068261163624,
          2.232861212500342
        ],
        "bands": [
          0.9090161838920638,
          0.055519238931434976,
          0.011852601929347133,
          0.009585179951790023
        ],
        "cross": [
          0.47815725255141855,
          0.13096101811445512
        ]
      }
    },
    {
      "N": 64,
      "kind": "random",
      "parity": "mixed",
      "dt": 0.04,
      "lead": 0.10662772969329393,
      "onset": [
        0.9998945863556676,
        1.0008620827520665,
        1.000659425960138
      ],
      "maxE": 8.283580870127594e-7,
      "maxA": 1.5276668818842154e-13,
      "maxM": 0.02235623953762568,
      "maxR": 0.12084581516064788,
      "maxMean": 5.759281940243e-16,
      "short": {
        "duration": 32,
        "power": [
          0.00011176219127740691,
          0.0003819940727144934,
          0.000024691460312199515,
          0.000016806629844437986
        ],
        "centroid": [
          1.724076272096764,
          0.3361622922972204,
          0.9052774272965969,
          1.1932494475945856
        ],
        "bands": [
          0.4882929317148578,
          0.8332401781987601,
          0.31908086543340175,
          0.22318208161128295
        ],
        "cross": [
          -0.3530580078930117,
          0.07025561579651518
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0009339586625362673,
          0.0003124930831751547,
          0.000019932000816730643,
          0.00004549251694411854
        ],
        "centroid": [
          1.296056248369618,
          1.5960376838622194,
          1.8687923290285937,
          2.2182688709535006
        ],
        "bands": [
          0.504418672318649,
          0.18435394488049728,
          0.028055498977023797,
          0.08863992983268892
        ],
        "cross": [
          -0.23504722597629676,
          0.16517717835564436
        ]
      }
    },
    {
      "N": 64,
      "kind": "power",
      "parity": "common",
      "dt": 0.04,
      "lead": 1.6569895210503773e-35,
      "onset": [
        2.8251794397823515e-36,
        1.2002267707217645e-36,
        2.531880548193553e-37
      ],
      "maxE": 4.760463125363934e-7,
      "maxA": 1.3500311979441904e-13,
      "maxM": 7.528655322694475e-28,
      "maxR": 3.698417198245252e-27,
      "maxMean": 7.533621644860663e-29,
      "short": {
        "duration": 32,
        "power": [
          0.0007161625337789027,
          6.400759156074009e-30,
          1.1049647382814662e-31,
          7.928592948457437e-32
        ],
        "centroid": [
          0.5192186422792664,
          null,
          null,
          null
        ],
        "bands": [
          0.7004943475337596,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.0038061100824540203,
          1.7517876153599917e-28,
          1.922978600837764e-30,
          1.4101045498794983e-30
        ],
        "centroid": [
          0.6980941486228548,
          null,
          null,
          null
        ],
        "bands": [
          0.6514772393974956,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 64,
      "kind": "power",
      "parity": "relative",
      "dt": 0.04,
      "lead": 0.12289999517388672,
      "onset": [
        0.9968009414427959,
        0.9991991913245467,
        0.9997997325102222
      ],
      "maxE": 3.8855542544569133e-7,
      "maxA": 9.947598300641403e-14,
      "maxM": 0.09302182184848191,
      "maxR": 0.25446287159398967,
      "maxMean": 1.2160411566597418e-15,
      "short": {
        "duration": 32,
        "power": [
          0.00005624634278528365,
          0.0012416325484794653,
          0.0000800029535132988,
          0.00008294266055567375
        ],
        "centroid": [
          0.720377403202081,
          0.4185776619684725,
          1.013842066377016,
          0.9114444290580849
        ],
        "bands": [
          0.7933826937526103,
          0.8580848298173543,
          0.375295625628035,
          0.5311813472345325
        ],
        "cross": [
          -0.12321708230554715,
          0.552746526621507
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0005305981403227103,
          0.0009492950027091339,
          0.00005995661542071943,
          0.00009039009924747533
        ],
        "centroid": [
          0.3306306438248952,
          1.46248916406985,
          1.4779318094441123,
          1.3455573348612957
        ],
        "bands": [
          0.8677037204329577,
          0.20302160829656138,
          0.055255657123062046,
          0.23821714804384694
        ],
        "cross": [
          0.38035100252656867,
          0.2149570121890479
        ]
      }
    },
    {
      "N": 64,
      "kind": "power",
      "parity": "mixed",
      "dt": 0.04,
      "lead": 0.060300219145043896,
      "onset": [
        0.9969890587229029,
        0.9992787734707654,
        0.9998354466351379
      ],
      "maxE": 3.653838817063715e-7,
      "maxA": 9.947598300641403e-14,
      "maxM": 0.04804108964422399,
      "maxR": 0.13453103112955947,
      "maxMean": 6.453171330633722e-16,
      "short": {
        "duration": 32,
        "power": [
          0.0004490593293264944,
          0.009730972076689987,
          0.0001556152895939192,
          0.0000679961353602466
        ],
        "centroid": [
          0.4552863098030461,
          0.12378186464631107,
          0.33547932923418566,
          0.4619561660393102
        ],
        "bands": [
          0.7313665776438263,
          0.9842106635423494,
          0.7906056143681688,
          0.6526638725343241
        ],
        "cross": [
          -0.7692771352500324,
          0.1375912611600784
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0018812161646242379,
          0.0015995305857472496,
          0.000051355117335509336,
          0.00010288001893523916
        ],
        "centroid": [
          0.7003100960052332,
          0.55779286327202,
          1.2208995481953493,
          1.2792638323245724
        ],
        "bands": [
          0.6737805074392749,
          0.7417229434789593,
          0.20436184689195147,
          0.2335519299013441
        ],
        "cross": [
          -0.2566183783207835,
          0.17349264563144598
        ]
      }
    },
    {
      "N": 128,
      "kind": "golden",
      "parity": "common",
      "dt": 0.04,
      "lead": 1.481129218974943e-34,
      "onset": [
        2.70703804961197e-36,
        2.0789325151899385e-36,
        1.3463511790909514e-37
      ],
      "maxE": 8.388674492265658e-7,
      "maxA": 1.4352963262354024e-12,
      "maxM": 1.3989629847947049e-27,
      "maxR": 9.091319946856881e-27,
      "maxMean": 8.04638123325432e-29,
      "short": {
        "duration": 32,
        "power": [
          0.0005103862043495678,
          2.4891303203833045e-30,
          4.935659102645977e-32,
          2.8888378761429065e-31
        ],
        "centroid": [
          1.2659910341847502,
          null,
          null,
          null
        ],
        "bands": [
          0.5544491604810581,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.00005210350672116495,
          5.252591513899021e-29,
          1.0566422179118798e-30,
          1.5949467666775226e-30
        ],
        "centroid": [
          3.3250256743812803,
          null,
          null,
          null
        ],
        "bands": [
          0.21281404169781312,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 128,
      "kind": "golden",
      "parity": "relative",
      "dt": 0.04,
      "lead": 0.19894830806202807,
      "onset": [
        0.9964708748678471,
        0.9991164972512041,
        0.999779047886517
      ],
      "maxE": 7.299268085514399e-7,
      "maxA": 1.4495071809506044e-12,
      "maxM": 0.05306122072255631,
      "maxR": 0.23427228614051263,
      "maxMean": 8.396061623727746e-16,
      "short": {
        "duration": 32,
        "power": [
          0.000031900107825349455,
          0.001875223052483156,
          0.0001422010165619381,
          0.00013010517055265174
        ],
        "centroid": [
          0.9735953729701748,
          0.3737530752118951,
          1.6167162002434443,
          1.8663243982887037
        ],
        "bands": [
          0.7552633060032495,
          0.9340296495062529,
          0.08720411033120791,
          0.012746297162908803
        ],
        "cross": [
          -0.14335028249920712,
          0.21011381909181367
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.000004351946445097083,
          0.000112156438539583,
          0.0000340514948114822,
          0.000034095986590079745
        ],
        "centroid": [
          2.624753747466778,
          1.0788339917899081,
          1.8188098442582006,
          1.9381016474910029
        ],
        "bands": [
          0.4165104833175369,
          0.7742386155725504,
          0.01671936080448974,
          0.0026717006867563483
        ],
        "cross": [
          0.010724550853275682,
          0.029284334849500077
        ]
      }
    },
    {
      "N": 128,
      "kind": "golden",
      "parity": "mixed",
      "dt": 0.04,
      "lead": 0.09901497182077128,
      "onset": [
        0.9957838295064891,
        0.9987580818483042,
        0.9995963030794607
      ],
      "maxE": 6.746755871755994e-7,
      "maxA": 1.1084466677857563e-12,
      "maxM": 0.026967208174062375,
      "maxR": 0.11805076690495746,
      "maxMean": 7.034303695085953e-16,
      "short": {
        "duration": 32,
        "power": [
          0.00026298880558111323,
          0.0006451913098686147,
          0.000058909090427998824,
          0.00004471695959159552
        ],
        "centroid": [
          1.0739966102832745,
          0.3406471588017991,
          1.3015753550352227,
          1.5273776420293943
        ],
        "bands": [
          0.6134686577529525,
          0.9098831786834618,
          0.12971039820226465,
          0.06561434082188178
        ],
        "cross": [
          -0.14410985681406105,
          0.26065338506308044
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.00002026858317918125,
          0.00003920383401063379,
          0.00000501769391508304,
          0.000005596549881848967
        ],
        "centroid": [
          2.8426344350953063,
          0.3663655626360641,
          1.5017450405155794,
          1.6644047995098292
        ],
        "bands": [
          0.3156653294387248,
          0.9099847137948724,
          0.0857381366199002,
          0.03657005475105413
        ],
        "cross": [
          -0.02769212280093982,
          0.251525206207179
        ]
      }
    },
    {
      "N": 128,
      "kind": "nongolden",
      "parity": "common",
      "dt": 0.04,
      "lead": 8.509645672677664e-35,
      "onset": [
        3.732850645409512e-36,
        1.6544174074224296e-36,
        2.083658656307042e-37
      ],
      "maxE": 0.000001131292190148514,
      "maxA": 1.1795009413617663e-12,
      "maxM": 1.6879870914446285e-27,
      "maxR": 1.0250446276490183e-26,
      "maxMean": 7.947773620101694e-29,
      "short": {
        "duration": 32,
        "power": [
          0.00004517662016770661,
          7.042926331736987e-30,
          2.6773088761664003e-31,
          4.568366459721029e-31
        ],
        "centroid": [
          0.670266644828983,
          null,
          null,
          null
        ],
        "bands": [
          0.7651384049037552,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.0000035586284550277425,
          8.37530146588738e-29,
          1.3797509836477086e-30,
          2.2499364362796718e-30
        ],
        "centroid": [
          2.1924147304980237,
          null,
          null,
          null
        ],
        "bands": [
          0.44491848737728124,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 128,
      "kind": "nongolden",
      "parity": "relative",
      "dt": 0.04,
      "lead": 0.2689733592442163,
      "onset": [
        0.9957925782839558,
        0.9989465147651145,
        0.9997365267083692
      ],
      "maxE": 0.0000011939570928598542,
      "maxA": 1.1795009413617663e-12,
      "maxM": 0.039190702186950664,
      "maxR": 0.2188811670493665,
      "maxMean": 4.501607420159814e-16,
      "short": {
        "duration": 32,
        "power": [
          0.00002410510243962905,
          0.0000337330156421092,
          0.000004180754384491841,
          0.000026165997221048028
        ],
        "centroid": [
          0.6600597710898457,
          1.1411580008146558,
          1.3695492598973427,
          1.135511650680892
        ],
        "bands": [
          0.8495515265970348,
          0.334274991373158,
          0.12464925497049631,
          0.2956222482133442
        ],
        "cross": [
          -0.05863916512111611,
          0.3663445163417639
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0000019585623434502337,
          0.000002907574577995474,
          7.178738462709051e-7,
          0.0000027522732994411366
        ],
        "centroid": [
          2.2813578656874185,
          1.6294785205430733,
          1.7402170293149808,
          1.5305947057727611
        ],
        "bands": [
          0.5005241138423391,
          0.46438822747639324,
          0.04578547506022305,
          0.1806631395899469
        ],
        "cross": [
          -0.046558264835753704,
          0.08363634031783948
        ]
      }
    },
    {
      "N": 128,
      "kind": "nongolden",
      "parity": "mixed",
      "dt": 0.04,
      "lead": 0.1344878879963571,
      "onset": [
        0.9957650465178406,
        0.9989318855681032,
        0.9997290488592192
      ],
      "maxE": 0.000001117332775024682,
      "maxA": 1.1368683772161603e-12,
      "maxM": 0.02133605637611673,
      "maxR": 0.10944068692261094,
      "maxMean": 5.169475958410885e-16,
      "short": {
        "duration": 32,
        "power": [
          0.000041005455292980175,
          0.0008492798520174565,
          0.00004572147656738596,
          0.00004566024181052321
        ],
        "centroid": [
          0.31043158064977905,
          0.28457169937864585,
          1.4505644769796373,
          1.694023158131395
        ],
        "bands": [
          0.914926742416947,
          0.957763517569195,
          0.20001931049183072,
          0.0949078553699196
        ],
        "cross": [
          -0.34504170635897957,
          0.1572631683700419
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0000021524604147770413,
          0.00006638420060313406,
          0.000009034510385857752,
          0.000009507172378222428
        ],
        "centroid": [
          0.5315877339496786,
          0.8149727119884483,
          1.7893286074463663,
          1.9766655904708652
        ],
        "bands": [
          0.8494667093896023,
          0.8345347083883122,
          0.05147622705098749,
          0.02621874756891313
        ],
        "cross": [
          -0.10219292917107874,
          0.057144866140311355
        ]
      }
    },
    {
      "N": 128,
      "kind": "random",
      "parity": "common",
      "dt": 0.04,
      "lead": 2.257459939736271e-34,
      "onset": [
        2.219360981681224e-36,
        2.4611964065323365e-36,
        2.1544608550682456e-37
      ],
      "maxE": 8.96028837293894e-7,
      "maxA": 1.4779288903810084e-12,
      "maxM": 1.9234137089301993e-27,
      "maxR": 1.0218401883703491e-26,
      "maxMean": 2.1693674893577825e-28,
      "short": {
        "duration": 32,
        "power": [
          0.00018411627085668177,
          7.049451309763222e-29,
          4.851810351717384e-31,
          6.377388024581787e-31
        ],
        "centroid": [
          1.885647026352022,
          null,
          null,
          null
        ],
        "bands": [
          0.4215741460130691,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.00002249186982344796,
          1.6914250449151637e-28,
          1.8360898876303877e-30,
          2.8907302579128507e-30
        ],
        "centroid": [
          3.4400836262986405,
          null,
          null,
          null
        ],
        "bands": [
          0.18677934747029792,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 128,
      "kind": "random",
      "parity": "relative",
      "dt": 0.04,
      "lead": 0.21550633899909438,
      "onset": [
        0.9962988060701847,
        0.9990733813936378,
        0.9997682627482894
      ],
      "maxE": 7.843756388292711e-7,
      "maxA": 1.2221335055073723e-12,
      "maxM": 0.04572269969510081,
      "maxR": 0.23714583767983816,
      "maxMean": 5.724587470723463e-16,
      "short": {
        "duration": 32,
        "power": [
          0.00002497341121887115,
          0.00034774759172091275,
          0.00009474559376208877,
          0.00008362345720143442
        ],
        "centroid": [
          0.46171620449851186,
          1.13954311785094,
          1.6799776293711035,
          1.8668453201419255
        ],
        "bands": [
          0.9090106621784462,
          0.6666692576436928,
          0.060818267806578084,
          0.020372507778790808
        ],
        "cross": [
          0.04061868831617197,
          0.2707763742162948
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.0000021275121511913758,
          0.000038048980673538265,
          0.00002036002782253331,
          0.000018283335556648786
        ],
        "centroid": [
          1.9112924734714936,
          2.190742432869939,
          1.8364275864737327,
          1.9831439942150795
        ],
        "bands": [
          0.5899881782844366,
          0.479186261839945,
          0.016129930627943937,
          0.007078167561885465
        ],
        "cross": [
          0.07078688724159442,
          -0.014310778396661636
        ]
      }
    },
    {
      "N": 128,
      "kind": "random",
      "parity": "mixed",
      "dt": 0.04,
      "lead": 0.10662772969329393,
      "onset": [
        0.9998945863556741,
        1.0008620827520573,
        1.0006594259601338
      ],
      "maxE": 8.062613373049921e-7,
      "maxA": 1.2221335055073723e-12,
      "maxM": 0.021722528534634918,
      "maxR": 0.12084581516064756,
      "maxMean": 3.500888814955694e-16,
      "short": {
        "duration": 32,
        "power": [
          0.000110412515255123,
          0.00038042888118718646,
          0.000024678525360486217,
          0.00001674647224901258
        ],
        "centroid": [
          1.715005369105892,
          0.3278649364889257,
          0.9043197503723797,
          1.1888242416044552
        ],
        "bands": [
          0.4923568756992998,
          0.8362151789247066,
          0.3191977735920503,
          0.22374283946244272
        ],
        "cross": [
          -0.35535263370215625,
          0.07142280252604866
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.000012796706857888656,
          0.00003817856784062515,
          0.000002049865480759913,
          0.0000019232646332113794
        ],
        "centroid": [
          3.283833249426141,
          0.6183096211719903,
          1.3725958670417449,
          1.9733188206142693
        ],
        "bands": [
          0.23143858879898482,
          0.8323152571720758,
          0.2264590730164788,
          0.11595550515465497
        ],
        "cross": [
          -0.24735595945695646,
          0.17938607488632088
        ]
      }
    },
    {
      "N": 128,
      "kind": "power",
      "parity": "common",
      "dt": 0.04,
      "lead": 1.6569895210503773e-35,
      "onset": [
        3.362737454580652e-36,
        2.3869572895531787e-36,
        2.367775178221571e-37
      ],
      "maxE": 4.760463124253711e-7,
      "maxA": 1.3926637620897964e-12,
      "maxM": 1.9007786611448037e-27,
      "maxR": 9.854311761064884e-27,
      "maxMean": 1.731549686960121e-28,
      "short": {
        "duration": 32,
        "power": [
          0.0007130615732119594,
          2.1914404489893485e-29,
          9.420873273659375e-32,
          2.4991513484076806e-31
        ],
        "centroid": [
          0.5117086377188824,
          null,
          null,
          null
        ],
        "bands": [
          0.7031126591228622,
          null,
          null,
          null
        ],
        "cross": null
      },
      "long": {
        "duration": 64,
        "power": [
          0.00003987490694999295,
          7.988052694600968e-29,
          1.3823652858069416e-30,
          2.6373207026327305e-30
        ],
        "centroid": [
          1.050156436748442,
          null,
          null,
          null
        ],
        "bands": [
          0.6761694992431281,
          null,
          null,
          null
        ],
        "cross": null
      }
    },
    {
      "N": 128,
      "kind": "power",
      "parity": "relative",
      "dt": 0.04,
      "lead": 0.12289999517388672,
      "onset": [
        0.9968009414427985,
        0.9991991913245428,
        0.9997997325102222
      ],
      "maxE": 3.8855542544569133e-7,
      "maxA": 1.2221335055073723e-12,
      "maxM": 0.09302181908099377,
      "maxR": 0.2544628715939855,
      "maxMean": 1.5681900222830336e-15,
      "short": {
        "duration": 32,
        "power": [
          0.00005617244205110171,
          0.0012410173129900424,
          0.00008000002688409252,
          0.00008290950323571056
        ],
        "centroid": [
          0.7151171530830029,
          0.4174870231012896,
          1.0138104224469096,
          0.9109912183786146
        ],
        "bands": [
          0.7926091312955214,
          0.8589604866803207,
          0.3753162736563102,
          0.5314820917721745
        ],
        "cross": [
          -0.12337370684994117,
          0.5529104068988071
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.00001343461126934038,
          0.000122610815671157,
          0.00000928370887745945,
          0.000010111734796980457
        ],
        "centroid": [
          1.4453788375817453,
          0.4882711092091703,
          1.4929559544494975,
          1.3357111408058642
        ],
        "bands": [
          0.693747320865369,
          0.8921325003743428,
          0.19797082355451806,
          0.3594233830735076
        ],
        "cross": [
          -0.11836452647653016,
          0.29126523108514063
        ]
      }
    },
    {
      "N": 128,
      "kind": "power",
      "parity": "mixed",
      "dt": 0.04,
      "lead": 0.060300219145043896,
      "onset": [
        0.9969890587229047,
        0.9992787734707468,
        0.9998354466350962
      ],
      "maxE": 3.5774331058613384e-7,
      "maxA": 1.3073986337985843e-12,
      "maxM": 0.04804108809717021,
      "maxR": 0.1342791205930329,
      "maxMean": 6.262351748276274e-16,
      "short": {
        "duration": 32,
        "power": [
          0.0004480328864093243,
          0.009728998437369324,
          0.00015560718643323153,
          0.00006794022343986287
        ],
        "centroid": [
          0.4515298127536018,
          0.12338344309534852,
          0.3353375261600155,
          0.4602780378217398
        ],
        "bands": [
          0.7324601119565884,
          0.9844052328133719,
          0.7906344592316364,
          0.6528973278679668
        ],
        "cross": [
          -0.7694640040107067,
          0.13771082721616812
        ]
      },
      "long": {
        "duration": 64,
        "power": [
          0.000026807687561303552,
          0.0007922904862627832,
          0.000008850741969882776,
          0.000004070052647612822
        ],
        "centroid": [
          1.0349698942910772,
          0.13075528576511486,
          0.3944330136685616,
          0.6313529605126033
        ],
        "bands": [
          0.6948865213139847,
          0.9886502806766384,
          0.816812787203593,
          0.6739567668037283
        ],
        "cross": [
          -0.7324175802910999,
          0.27815687950130386
        ]
      }
    }
  ],
  "ref": 0.000011288040601489108,
  "worst": {
    "maxE": 0.0000011939570933594545,
    "maxA": 1.4779288903810084e-12,
    "maxMean": 1.9012569296705806e-15
  }
}
~~~
