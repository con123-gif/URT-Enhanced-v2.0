# PS129 — threshold slow-mode spectral weight and crossover
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-range lattice spectral formula; physical realization and continuum convergence OPEN. Not notification-level. P1/G1 OPEN. No RH proof or literature novelty claimed.

Continuity: read AGENTS.md, opening native research state/log/protocol/continuity, opening BOARD.md and SCATTERING.md (S1/S2), PS128 file (blob 957ccce906c9ab4439e9a1d2da4af03d06d4add7; previous commit 3d7502695ecdaa2d01f12f43bdd4d464214dc647). Native CI summary at 31b2f9f reports PASS (not this experiment). Historical recovery partial; no full archived search, no full later board or registry read. Separate lane only, no edits to native gates, registry, protected workflows or peer files. One new file.

Question: PS128 establishes release into a spectral band but does not distinguish slow cutoff modes from propagating modes. Rather than infer decay from the 1/4 edge, use a controlled local velocity probe on the actual frozen PS128 cap family and derive the spectral weight that can travel slowly. This is NOT a projection of the PS128 terminal states. No prime/zeta inputs. Geometries, threshold tuning and perturbations inherited or investigator-selected; random-shaped control is fixed irregular trigonometric profile inherited from PS128, not a fresh random ensemble.

Derivation: axisymmetric wave equation in curvature-radius and wave-speed units with positive mass matrix R and stiffness K of PS128; J=R^(-1/2) K R^(-1/2). Mesh spacing d, h=1/d², essential lower edge e=2(cosh(d/2)-1)h. Last cap index j has R_j=1, exterior bonds -h and diagonal 2h+e. Let v(E) be the regular left solution of (K-E R)v=0, v_0=1, with the next exterior value w determined by the recurrence. For theta=d k in (0,pi), E=e+2h(1-cos theta). Exterior solution v_(j+m)=v cos(m theta)+[(w-v cos theta)/sin theta] sin(m theta), where v=v_j. Its standing-wave amplitude squared is C²=v²+[(w-v cos theta)/sin theta]². The physical initial condition is zero displacement and unit canonical velocity at site j in J coordinates; half the squared velocity is total wave energy. The fraction of that initial energy in the continuum interval [0,Kcut] in momentum k is

F(Kcut)=integral_0^Kcut (2d/pi) v(E)²/C(E)² dk.

Normalization can be derived without invoking asymptotic eigenfunction completeness: Schur eliminate the finite left chain, obtaining effective diagonal p(E). Recurrence gives p(E)v=h w. For Im E>0 the outgoing tail self-energy is -h exp(i theta) in the boundary limit. Thus G_jj(E+i0)=[p(E)-h exp(i theta)]^-1 for the convention (J-E-i0)^-1. Stone's formula gives spectral density (1/pi) Im G_jj times dE/dk=2h d sin theta. This equals the displayed integrand; at v=0 use continuity. Eigenvalues outside the band contribute separate point masses, not the integral. The two formulas were implemented via separate recurrence and Schur calculations.

At exact threshold resonance w(e)=v(e) != 0 (nonzero follows from unique recurrence). Then density tends to 2d/pi; hence F~(2d/pi) Kcut. Away from resonance, with v(e)!=0, define kappa=|w(e)-v(e)|/(d |v(e)|). For each fixed detuned cap, density ~ (2d/pi) k²/kappa² and F~(2d/pi) Kcut³/(3 kappa²). In a smooth family approaching a threshold with kappa->0, analytic dependence in E and continuous cap coefficients give, uniformly on compact positive k/kappa intervals, normalized density -> x²/(1+x²), x=k/kappa. Indeed (w-v cos theta)/v = signed d kappa+O(k²) uniformly as kappa->0; sin theta=d k+O(k³). The density is bounded by 2d/pi everywhere, so dominated convergence also gives the integrated double-scaling law

F(kappa y)/(2d kappa/pi) -> y-atan(y).

This is not a fitted formula; kappa is computed independently from the static threshold recurrence. kappa is a momentum scale, not a temporal damping constant. For physical wavenumber k_phys=k/R_curvature and speed c, restore omega=(c/R_curvature) sqrt(E). Group velocity in exterior is c h d sin(d k)/sqrt(E), tending to c k/sqrt(e) at low k. The spectral slow-energy fraction therefore scales as a velocity cutoff to power 1 at resonance versus power 3 off resonance. Narrow-band spectral filtering and time-of-flight measurements in a horn with adjustable cap could discriminate these laws; this is a prediction, not an executed laboratory test. Local spectral amplitude is not a measurement of irreversible outgoing flux. In particular the spectral edge alone does not select slow wave weight or a universal temporal decay. Both signs of detuning have the same leading crossover, and the cap family has no arithmetic selection.

Executed JS binary64 certificate twice in tool sandbox (not CI): 30 configurations, three profiles x two meshes x five detunings, 90 cumulative slow-energy measurements at each of two quadrature resolutions. Recurrence/Green formula maximum relative discrepancy 2.4714886872052345e-8; quadrature maximum relative difference 1.7707119955577e-7; crossover prediction maximum relative discrepancy 0.002631545766479393. Exact resonance exponents near zero and detuned density exponents near 2 as shown below; all assertions passed. Threshold tuning uses root bisection, not interval certification. The physical delta probe changes spatial support under mesh refinement, so compare normalized spectral shape, not absolute continuum energy of a fixed continuum pulse. Need a fixed-width smooth probe and late-time band-filtered exterior flux before extrapolating to continuum physics. No independent audit or proof of continuum error. Manager audit request: check Schur normalization, spectral measure interpretation, double-scaling limit and distinction from PS128 terminal spectrum. RESUME HERE: test smooth fixed-width probe and group-velocity-filtered exterior time-domain response, or redirect away from generic threshold models toward arithmetic topology.

## Executable reproduction (Node JS)
~~~javascript
function experiment(){
const A=(b,m)=>{if(!b)throw Error(m)};
const smooth=s=>s<=0?0:s>=1?1:1/(1+Math.exp(1/s-1/(1-s)));
const bump=(x,c,w)=>{let z=(x-c)/w;return Math.abs(z)<1?Math.exp(1-1/(1-z*z)):0};
function base(x,l,k){let s=x-1.5-l,h=smooth(s),v=-s*h;if(x<1.5)return Math.exp((1-smooth((x-.8)/.7))*Math.log(Math.sin(x)));if(k==='power')v-=2*(1-h)*Math.log1p(Math.max(s,0))*h;if(k==='random')v+=bump(s,.5,.49)*(.23*Math.sin(Math.PI*s)-.31*Math.sin(2*Math.PI*s)+.17*Math.sin(3*Math.PI*s));return Math.exp(v)}
const g=x=>bump(x,2.2,.3)-bump(x,4.2,.3);
function setup(dx,l,k,q){let n=Math.round(8/dx),m=new Float64Array(n),r=m.slice(),d=m.slice(),e=m.slice(),h=1/dx**2;for(let i=0;i<n;i++){let x=(i+.5)*dx;m[i]=base(x,l,k)*dx;r[i]=1+q*g(x)*dx/m[i];A(r[i]>0,'mass')}for(let i=0;i<n-1;i++){let w=(base((i+1)*dx,l,k)+q*g((i+1)*dx))/dx;A(w>0,'bond');d[i]+=w/m[i];d[i+1]+=w/m[i+1];e[i]=-w/Math.sqrt(m[i]*m[i+1])}d[n-1]+=Math.exp(-dx/2)*h;return {n,r,d,e,h,edge:2*(Math.cosh(dx/2)-1)*h}}
function reg(c,E){let {n,r,d,e,h}=c,prev=0,v=1;for(let i=0;i<n-1;i++){let w=-((d[i]-E*r[i])*v+(i?e[i-1]*prev:0))/e[i];prev=v;v=w}let w=((d[n-1]-E*r[n-1])*v+e[n-2]*prev)/h;return [v,w]}
function root(f,a,b){let fa=f(a);A(fa*f(b)<0,'bracket');for(let i=0;i<53;i++){let c=(a+b)/2,fc=f(c);if(fa*fc>0){a=c;fa=fc}else b=c}return (a+b)/2}
function density(c,dx,k){let th=k*dx,E=c.edge+4*c.h*Math.sin(th/2)**2,[v,w]=reg(c,E),s=Math.sin(th),a=w-v*Math.cos(th),norm=v*v+(a/s)**2;
let p=c.d[0]-E*c.r[0];for(let i=1;i<c.n;i++)p=c.d[i]-E*c.r[i]-c.e[i-1]**2/p;
let real=p-c.h*Math.cos(th),imag=c.h*s;
let direct=2*dx/Math.PI*v*v/norm,green=2*c.h*s*dx/Math.PI*imag/(real*real+imag*imag);
return [direct,green]}
function integ(f,K,N=1024){let s=0;for(let j=0;j<N;j++)s+=f(K*(j+.5)/N);return s*K/N}
let rows=[],maxGreen=0,maxQuad=0,maxCross=0;
for(let shape of ['exp','power','random'])for(let dx of [.08,.04]){
let l=root(l=>{let c=setup(dx,l,shape,0),[v,w]=reg(c,c.edge);return w-v},3.5,4);
for(let q of [0,-.0001,.0001,-.001,.001]){
let c=setup(dx,l,shape,q),[v,w]=reg(c,c.edge),kap=Math.abs((w-v)/(v*dx));
let Ks=q===0?[.0001,.001,.01]:[.1*kap,kap,10*kap],ratios=[];
for(let K of Ks){let f=k=>{let [a,b]=density(c,dx,k);maxGreen=Math.max(maxGreen,Math.abs(a-b)/Math.max(a,1e-100));return a};let I=integ(f,K),I2=integ(f,K,2048);maxQuad=Math.max(maxQuad,Math.abs(I-I2)/I2);
let pred=2*dx/Math.PI*(q===0?K:K-kap*Math.atan(K/kap)),err=Math.abs(I2/pred-1);maxCross=Math.max(maxCross,err);ratios.push([K,I2,pred,err])}
let k0=q===0?1e-5:kap/100, exponent=Math.log(density(c,dx,2*k0)[0]/density(c,dx,k0)[0])/Math.log(2);A(Math.abs(exponent-(q===0?0:2))<.01,'exponent '+exponent);rows.push({shape,dx,l,q,kap,exponent,ratios});
}}
A(maxGreen<.001,'green '+maxGreen);A(maxQuad<1e-5,'quad '+maxQuad);A(maxCross<.12,'crossover '+maxCross);
return {maxGreen,maxQuad,maxCross,rows}
}
console.log(JSON.stringify(experiment(),null,2))
~~~

## Executed receipt
~~~json
{
  "maxGreen": 2.4714886872052345e-8,
  "maxQuad": 1.7707119955577e-7,
  "maxCross": 0.002631545766479393,
  "rows": [
    {
      "shape": "exp",
      "dx": 0.08,
      "l": 3.7434528031596894,
      "q": 0,
      "kap": 1.2269388778752829e-14,
      "exponent": -2.2338976050180602e-8,
      "ratios": [
        [
          0.0001,
          0.000005092957302494839,
          0.000005092958178940652,
          1.720897330192983e-7
        ],
        [
          0.001,
          0.00005092870534655382,
          0.00005092958178940651,
          0.000017208915170763284
        ],
        [
          0.01,
          0.0005084210401105537,
          0.0005092958178940652,
          0.0017176221613770526
        ]
      ]
    },
    {
      "shape": "exp",
      "dx": 0.08,
      "l": 3.7434528031596894,
      "q": -0.0001,
      "kap": 0.00001619326155753714,
      "exponent": 1.9995673742710727,
      "ratios": [
        [
          0.000001619326155753714,
          2.732679615912026e-10,
          2.7326760499877806e-10,
          0.0000013049202247650271
        ],
        [
          0.00001619326155753714,
          1.7699936943748997e-7,
          1.7698557663035442e-7,
          0.0000779318145476271
        ],
        [
          0.0001619326155753714,
          0.000007035399681397844,
          0.000007033897801003616,
          0.00021352036050537038
        ]
      ]
    },
    {
      "shape": "exp",
      "dx": 0.08,
      "l": 3.7434528031596894,
      "q": 0.0001,
      "kap": 0.000016198830456535875,
      "exponent": 1.9995672260063908,
      "ratios": [
        [
          0.0000016198830456535875,
          2.733611932249472e-10,
          2.7336158234154326e-10,
          0.0000014234501890530993
        ],
        [
          0.000016198830456535875,
          1.7703263222064704e-7,
          1.770464423674381e-7,
          0.00007800296129312212
        ],
        [
          0.00016198830456535875,
          0.000007034807325691175,
          0.000007036316774246407,
          0.00021452254121878678
        ]
      ]
    },
    {
      "shape": "exp",
      "dx": 0.08,
      "l": 3.7434528031596894,
      "q": -0.001,
      "kap": 0.00016168215286006127,
      "exponent": 1.9995682974781077,
      "ratios": [
        [
          0.000016168215286006126,
          2.728486939569165e-9,
          2.7284493939734634e-9,
          0.000013760781411020773
        ],
        [
          0.00016168215286006127,
          0.000001768494147191426,
          0.0000017671183135713655,
          0.0007785747052102554
        ],
        [
          0.0016168215286006126,
          0.00007037697527048104,
          0.00007023018404433667,
          0.0020901444036043326
        ]
      ]
    },
    {
      "shape": "exp",
      "dx": 0.08,
      "l": 3.7434528031596894,
      "q": 0.001,
      "kap": 0.00016223904797180578,
      "exponent": 1.9995662897436095,
      "ratios": [
        [
          0.00001622390479718058,
          2.73780906265962e-9,
          2.737847216202232e-9,
          0.000013935599614822713
        ],
        [
          0.00016223904797180578,
          0.0000017718199691453121,
          0.000001773204944243298,
          0.0007810575435638345
        ],
        [
          0.0016223904797180578,
          0.00007031772756948975,
          0.00007047208363250618,
          0.0021903150163880003
        ]
      ]
    },
    {
      "shape": "exp",
      "dx": 0.04,
      "l": 3.74411497667867,
      "q": 0,
      "kap": 1.4874141242092725e-14,
      "exponent": -2.248230199915612e-8,
      "ratios": [
        [
          0.0001,
          0.0000025464786489311058,
          0.000002546479089470326,
          1.7299934718106869e-7
        ],
        [
          0.001,
          0.000025464350382601445,
          0.000025464790894703257,
          0.000017298869785853377
        ],
        [
          0.01,
          0.0002542082351813534,
          0.0002546479089470326,
          0.0017265948402923614
        ]
      ]
    },
    {
      "shape": "exp",
      "dx": 0.04,
      "l": 3.74411497667867,
      "q": -0.0001,
      "kap": 0.000016198846172560053,
      "exponent": 1.9995675706697942,
      "ratios": [
        [
          0.0000016198846172560055,
          1.3668111330628097e-10,
          1.3668092377779417e-10,
          0.0000013866491501701717
        ],
        [
          0.000016198846172560053,
          8.853023069188555e-8,
          8.852330706850487e-8,
          0.0000782124347808999
        ],
        [
          0.00016198846172560052,
          0.000003518915236792824,
          0.00000351816180042285,
          0.00021415625906806568
        ]
      ]
    },
    {
      "shape": "exp",
      "dx": 0.04,
      "l": 3.74411497667867,
      "q": 0.0001,
      "kap": 0.000016204410752170906,
      "exponent": 1.9995670349070462,
      "ratios": [
        [
          0.0000016204410752170907,
          1.367276704776803e-10,
          1.367278760034984e-10,
          0.0000015031742179871799
        ],
        [
          0.000016204410752170906,
          8.854678407691512e-8,
          8.855371633249508e-8,
          0.00007828305651147449
        ],
        [
          0.00016204410752170906,
          0.000003518613106627982,
          0.000003519370348933884,
          0.00021516414324829203
        ]
      ]
    },
    {
      "shape": "exp",
      "dx": 0.04,
      "l": 3.74411497667867,
      "q": -0.001,
      "kap": 0.00016173820385571383,
      "exponent": 1.9995682945210103,
      "ratios": [
        [
          0.000016173820385571385,
          1.3647164841264867e-9,
          1.364697638193934e-9,
          0.000013809602966485812
        ],
        [
          0.00016173820385571383,
          8.845556562414481e-7,
          8.83865463756364e-7,
          0.0007808795720456452
        ],
        [
          0.0016173820385571383,
          0.000035200898548575594,
          0.00003512726551092672,
          0.002096179038643564
        ]
      ]
    },
    {
      "shape": "exp",
      "dx": 0.04,
      "l": 3.74411497667867,
      "q": 0.001,
      "kap": 0.00016229464956273013,
      "exponent": 1.9995662828764065,
      "ratios": [
        [
          0.000016229464956273014,
          1.3693736061850459e-9,
          1.369392757368269e-9,
          0.000013985164679874984
        ],
        [
          0.00016229464956273013,
          8.86211544610499e-7,
          8.869063231894635e-7,
          0.0007833731261108756
        ],
        [
          0.0016229464956273012,
          0.00003517067996447272,
          0.00003524811770061849,
          0.002196932522851136
        ]
      ]
    },
    {
      "shape": "power",
      "dx": 0.08,
      "l": 3.752244657981562,
      "q": 0,
      "kap": 1.3523574275526426e-14,
      "exponent": -1.9756955627730792e-8,
      "ratios": [
        [
          0.0001,
          0.000005092957403802217,
          0.000005092958178940652,
          1.52198075809018e-7
        ],
        [
          0.001,
          0.00005092880665137079,
          0.00005092958178940651,
          0.000015219799740839868
        ],
        [
          0.01,
          0.0005085219405376384,
          0.0005092958178940652,
          0.0015195046360811926
        ]
      ]
    },
    {
      "shape": "power",
      "dx": 0.08,
      "l": 3.752244657981562,
      "q": -0.0001,
      "kap": 0.000015062192656331817,
      "exponent": 1.999567374756082,
      "ratios": [
        [
          0.0000015062192656331817,
          2.541806631650206e-10,
          2.54180376115164e-10,
          0.0000011293155708358427
        ],
        [
          0.000015062192656331817,
          1.6463468807862205e-7,
          1.6462346656517673e-7,
          0.0000681647257190221
        ],
        [
          0.00015062192656331816,
          0.000006543815578260675,
          0.000006542593252583678,
          0.00018682587008056473
        ]
      ]
    },
    {
      "shape": "power",
      "dx": 0.08,
      "l": 3.752244657981562,
      "q": 0.0001,
      "kap": 0.000015067328387441958,
      "exponent": 1.9995672213501334,
      "ratios": [
        [
          0.0000015067328387441958,
          2.5426672555066637e-10,
          2.5426704358085013e-10,
          0.0000012507723348154087
        ],
        [
          0.000015067328387441958,
          1.6466836112508328e-7,
          1.646795979583934e-7,
          0.00006823451993720475
        ],
        [
          0.00015067328387441956,
          0.000006543596253570742,
          0.000006544824069867387,
          0.00018760111555904402
        ]
      ]
    },
    {
      "shape": "power",
      "dx": 0.08,
      "l": 3.752244657981562,
      "q": -0.001,
      "kap": 0.0001503909393017419,
      "exponent": 1.9995681825742468,
      "ratios": [
        [
          0.000015039093930174192,
          2.537936291161818e-9,
          2.5379057610154404e-9,
          0.000012029661166534922
        ],
        [
          0.0001503909393017419,
          0.0000016448294998303706,
          0.0000016437100714840582,
          0.000681037590346989
        ],
        [
          0.001503909393017419,
          0.00006544536898521297,
          0.00006532559814999235,
          0.0018334441415388536
        ]
      ]
    },
    {
      "shape": "power",
      "dx": 0.08,
      "l": 3.752244657981562,
      "q": 0.001,
      "kap": 0.0001509045174933208,
      "exponent": 1.9995664181316446,
      "ratios": [
        [
          0.000015090451749332081,
          2.5465415342477914e-9,
          2.5465725933205524e-9,
          0.00001219642151273348
        ],
        [
          0.0001509045174933208,
          0.0000016481963846548197,
          0.0000016493232663341752,
          0.000683238818221521
        ],
        [
          0.0015090451749332082,
          0.00006542342574531316,
          0.00006554868208521779,
          0.0019108902867305266
        ]
      ]
    },
    {
      "shape": "power",
      "dx": 0.04,
      "l": 3.752906727246141,
      "q": 0,
      "kap": 4.781790473605058e-15,
      "exponent": -1.9891148126847485e-8,
      "ratios": [
        [
          0.0001,
          0.000002546478699707712,
          0.000002546479089470326,
          1.5305942058230215e-7
        ],
        [
          0.001,
          0.000025464401155658912,
          0.000025464790894703257,
          0.000015305016481614864
        ],
        [
          0.01,
          0.00025425880509474255,
          0.0002546479089470326,
          0.0015280072547974033
        ]
      ]
    },
    {
      "shape": "power",
      "dx": 0.04,
      "l": 3.752906727246141,
      "q": -0.0001,
      "kap": 0.000015067615164543132,
      "exponent": 1.9995675705911007,
      "ratios": [
        [
          0.0000015067615164543132,
          1.271360958697718e-10,
          1.271359415281426e-10,
          0.0000012139889580264906
        ],
        [
          0.000015067615164543132,
          8.234700114461459e-8,
          8.234136615608799e-8,
          0.00006843447940751979
        ],
        [
          0.00015067615164543133,
          0.000003273087647759451,
          0.000003272474318890948,
          0.00018742052915809992
        ]
      ]
    },
    {
      "shape": "power",
      "dx": 0.04,
      "l": 3.752906727246141,
      "q": 0.0001,
      "kap": 0.000015072746243551054,
      "exponent": 1.9995670224036652,
      "ratios": [
        [
          0.0000015072746243551054,
          1.271790661094383e-10,
          1.2717923600797e-10,
          0.0000013358983512734568
        ],
        [
          0.000015072746243551054,
          8.236376381081487e-8,
          8.23694064299305e-8,
          0.00006850382150602741
        ],
        [
          0.00015072746243551053,
          0.000003272972624426559,
          0.000003273588717161561,
          0.00018820101980798754
        ]
      ]
    },
    {
      "shape": "power",
      "dx": 0.04,
      "l": 3.752906727246141,
      "q": -0.001,
      "kap": 0.00015044538208571964,
      "exponent": 1.999568186324267,
      "ratios": [
        [
          0.000015044538208571965,
          1.2694275812730763e-9,
          1.2694122521152935e-9,
          0.000012075791577803585
        ],
        [
          0.00015044538208571964,
          8.227142416808357e-7,
          8.221525541721929e-7,
          0.0006831913442248982
        ],
        [
          0.0015044538208571964,
          0.00003273471567066006,
          0.00003267462328277362,
          0.0018391149414758168
        ]
      ]
    },
    {
      "shape": "power",
      "dx": 0.04,
      "l": 3.752906727246141,
      "q": 0.001,
      "kap": 0.00015095848150515622,
      "exponent": 1.999566418014212,
      "ratios": [
        [
          0.000015095848150515624,
          1.273726033363567e-9,
          1.2737416285345592e-9,
          0.000012243590570393259
        ],
        [
          0.00015095848150515622,
          8.243911082134016e-7,
          8.249565352076074e-7,
          0.000685402163719373
        ],
        [
          0.0015095848150515623,
          0.00003272320912729906,
          0.00003278606126780361,
          0.0019170384631187476
        ]
      ]
    },
    {
      "shape": "random",
      "dx": 0.08,
      "l": 3.719130225654113,
      "q": 0,
      "kap": 1.2851242287600253e-14,
      "exponent": -2.6422513462205072e-8,
      "ratios": [
        [
          0.0001,
          0.000005092957142312872,
          0.000005092958178940652,
          2.0354138863254434e-7
        ],
        [
          0.001,
          0.000050928545170029974,
          0.00005092958178940651,
          0.000020353973861908514
        ],
        [
          0.01,
          0.0005082616324772902,
          0.0005092958178940652,
          0.0020306183173686154
        ]
      ]
    },
    {
      "shape": "random",
      "dx": 0.08,
      "l": 3.719130225654113,
      "q": -0.0001,
      "kap": 0.0000177655171864224,
      "exponent": 1.9995674445107912,
      "ratios": [
        [
          0.0000017765517186422403,
          2.9980050378246424e-10,
          2.998000319978016e-10,
          0.000001573664483833781
        ],
        [
          0.0000177655171864224,
          1.9418772945931522e-7,
          1.941696731201107e-7,
          0.00009299258176809211
        ],
        [
          0.000177655171864224,
          0.00000771880659391701,
          0.000007716841466881978,
          0.000254654322427772
        ]
      ]
    },
    {
      "shape": "random",
      "dx": 0.08,
      "l": 3.719130225654113,
      "q": 0.0001,
      "kap": 0.000017771695720085332,
      "exponent": 1.9995671512758755,
      "ratios": [
        [
          0.0000017771695720085333,
          2.999037887766292e-10,
          2.999042971633089e-10,
          0.0000016951630387174177
        ],
        [
          0.000017771695720085332,
          1.9421912428198865e-7,
          1.9423720190911827e-7,
          0.00009306984940038454
        ],
        [
          0.00017771695720085332,
          0.00000771754855617923,
          0.00000771952524829258,
          0.0002560639482056537
        ]
      ]
    },
    {
      "shape": "random",
      "dx": 0.08,
      "l": 3.719130225654113,
      "q": -0.001,
      "kap": 0.00017737729895591947,
      "exponent": 1.9995684984718887,
      "ratios": [
        [
          0.000017737729895591947,
          2.9933602847414143e-9,
          2.993311106265412e-9,
          0.000016429456964672795
        ],
        [
          0.00017737729895591947,
          0.000001940460693633295,
          0.000001938659696522732,
          0.000928990845476152
        ],
        [
          0.0017737729895591949,
          0.0000772390330578484,
          0.00007704771448549125,
          0.0024831180734525837
        ]
      ]
    },
    {
      "shape": "random",
      "dx": 0.08,
      "l": 3.719130225654113,
      "q": 0.001,
      "kap": 0.00017799516195008102,
      "exponent": 1.9995660972356215,
      "ratios": [
        [
          0.000017799516195008104,
          3.0036878715906905e-9,
          3.003737785290726e-9,
          0.000016617196174739668
        ],
        [
          0.00017799516195008102,
          0.000001943599795661242,
          0.0000019454126806520687,
          0.0009318768243142816
        ],
        [
          0.0017799516195008101,
          0.00007711322007442826,
          0.00007731609680862685,
          0.0026239908967564674
        ]
      ]
    },
    {
      "shape": "random",
      "dx": 0.04,
      "l": 3.7198449414828065,
      "q": 0,
      "kap": 5.193278637355224e-14,
      "exponent": -2.6581212175147262e-8,
      "ratios": [
        [
          0.0001,
          0.0000025464785686108707,
          0.000002546479089470326,
          2.0454102978018085e-7
        ],
        [
          0.001,
          0.00002546427007443558,
          0.000025464790894703257,
          0.000020452564084671998
        ],
        [
          0.01,
          0.0002541283133764396,
          0.0002546479089470326,
          0.0020404470342658687
        ]
      ]
    },
    {
      "shape": "random",
      "dx": 0.04,
      "l": 3.7198449414828065,
      "q": -0.0001,
      "kap": 0.000017772363143604734,
      "exponent": 1.999567571878084,
      "ratios": [
        [
          0.0000017772363143604734,
          1.4995802793754284e-10,
          1.4995778009776257e-10,
          0.0000016527303892122092
        ],
        [
          0.000017772363143604734,
          9.713131003360361e-8,
          9.712224828453087e-8,
          0.00009330250517036731
        ],
        [
          0.00017772363143604735,
          0.000003860893294662464,
          0.000003859907579157632,
          0.0002553728255449972
        ]
      ]
    },
    {
      "shape": "random",
      "dx": 0.04,
      "l": 3.7198449414828065,
      "q": 0.0001,
      "kap": 0.000017778538615306583,
      "exponent": 1.9995670367881293,
      "ratios": [
        [
          0.0000017778538615306583,
          1.5000962165782765e-10,
          1.5000988684462438e-10,
          0.0000017677954587957956
        ],
        [
          0.000017778538615306583,
          9.71469237652463e-8,
          9.715599594605763e-8,
          0.00009337746706195027
        ],
        [
          0.00017778538615306581,
          0.000003860257276287729,
          0.000003861248804848004,
          0.00025678960626140945
        ]
      ]
    },
    {
      "shape": "random",
      "dx": 0.04,
      "l": 3.7198449414828065,
      "q": -0.001,
      "kap": 0.00017744592263741174,
      "exponent": 1.9995685128775547,
      "ratios": [
        [
          0.000017744592263741175,
          1.4972592582889294e-9,
          1.4972345788287335e-9,
          0.00001648336242365822
        ],
        [
          0.00017744592263741174,
          9.706082382748238e-7,
          9.697048623311463e-7,
          0.0009315988593743274
        ],
        [
          0.0017744592263741173,
          0.00003863471855516437,
          0.00003853876134222645,
          0.002489888351257852
        ]
      ]
    },
    {
      "shape": "random",
      "dx": 0.04,
      "l": 3.7198449414828065,
      "q": 0.001,
      "kap": 0.00017806343052203657,
      "exponent": 1.9995660890381906,
      "ratios": [
        [
          0.000017806343052203657,
          1.5024198738049523e-9,
          1.5024449220353342e-9,
          0.000016671646337562684
        ],
        [
          0.00017806343052203657,
          9.721700725366024e-7,
          9.73079413796451e-7,
          0.000934498507476067
        ],
        [
          0.0017806343052203656,
          0.00003857110593751087,
          0.00003867287537899204,
          0.002631545766479393
        ]
      ]
    }
  ]
}
~~~
