# AS113 — Finite-range two-centre scattering and autonomous energy ladders (2026-12-06)

Manager handoff, arithmetic spectrum lane. MODEL-SPECIFIC NUMERICAL EVIDENCE, no RH or physical gate closure. Prior AS112 a8881b3923b3c73a49d4f21f646b2f72cad74d70 used a zero-range angular channel with prescribed hard wall. Reviewed AGENTS, opening portions of continuity, state, protocol, log and BOARD; CI summary a8ab8f1 PASS predates this work; no full archive or board tail review. Keep prior results and schedules. This is the independent RH physical discovery lane, not the Cathedral gate queue.

Hypothesis: finite-range two-centre microscopic attraction may generate scale spacing without an imposed inverse-square potential or inner three-body wall. Use fixed heavy centres with a light particle of mass m, each coupled via a rank-one separable attractive Yamaguchi form factor g(p)=1/(p²+beta²). This is an established Born-Oppenheimer model, not a new mechanism: Fonseca, Redish, Shanley, Nuclear Physics A 320 (1979), 273–288, https://doi.org/10.1016/0375-9474(79)90189-1. For limitations of separability see https://doi.org/10.1103/PhysRevA.99.012702. No prime or zeta data used. Define R=beta times physical centre separation and k=kappa/beta. Light energy = -hbar² beta² k²/(2m), use heavy radial energy unit hbar² beta²/M. Freeze centre positions for the light calculation (BO); no exact finite-mass three-body claim. Set inverse interaction strength to (1+epsilon) times the isolated zero-energy threshold. The normalized diagonal resolvent integral is (1+k)^(-2); the cross integral is C=2(exp(-kR)-exp(-R))/(R(1-k²)^2)-exp(-R)/(1-k²). This follows by partial fraction expansion of 1/((p²+k²)(p²+1)^2) and Fourier transforming its three terms. Symmetric two-centre mode solves (1+k)^(-2)+C=1+epsilon. The antisymmetric mode cannot bind for epsilon>=0 because the cross integral is positive (convolution of positive Yukawa kernels); diagonal term <=1. At epsilon=0, k(0)=sqrt(2)-1, and expansion at large R gives kR -> omega, where omega=exp(-omega). At epsilon>0 the attractive branch ends at finite R solving 2(1-exp(-R))/R-exp(-R)=epsilon, hence Rcut~2/epsilon. Beyond cutoff use the continuum threshold zero, not an isolated BO eigenstate: this continuation is an approximation, no nonadiabatic couplings.

Heavy radial s-wave equation [-d²/dR² - (M/2m)k(R)^2]u=E u. Finite potential at origin permits regular u(0)=0, no physical imposed inner wall. Numerical Dirichlet walls at exp(xmin), exp(xmax) with log coordinate x and u=sqrt(R)y. Equation [-d²/dx²+1/4-(M/2m)(Rk)^2]y=E exp(2x)y. Sturm inertia bisection for negative eigenvalues, finite grid. Unitariy tail predicts log binding energy gap 2pi/sqrt((M/2m)omega²-1/4). Detuned tail is cut off, not an infinite ladder. Four correlated random and two power-law synthetic potential perturbations are controls, not microscopic separable scattering systems. Compare two resolutions; vary inner numerical boundary. Energy conservation holds analytically for autonomous self-adjoint approximate heavy channel, no dynamical test. Actual adjacent transition angular frequency is (B_j-B_(j+1)) hbar beta²/M, not log(B). The microscopic range sets absolute energy units, mass ratio sets gap, and tuning to two-body threshold is an independent physical condition. No universal arithmetic spectrum or RH critical-line law emerges; established Efimov physics. Detuning beyond threshold removes the infinite ladder in this model, not a falsification of broad RH-as-physics.

Limitations: fixed centres and BO approximation, rank-one nonlocal finite-range interactions with exponentially decaying tails rather than strict compact support, tuned unitarity, investigator-selected mass ratios/range/control profiles, no exact three-body continuum dynamics or detector, finite radial grid and box, four random seeds drawn from one PRNG stream, empirical numerical accuracy not interval proof, no independent CI or lab validation. Board handoff via this note, no shared board edit or registry edit because this is separate lane and one append-only checkpoint. Next: leave known Efimov mechanisms; test a different independently generated physical spectral counting law, e.g. spatial wave cavities with dynamically generated hierarchy and no arithmetic tuning, against Weyl and random controls.

## Replay (Node)
~~~javascript
function experiment(){
const omega=.5671432904097838;
let seed=113; function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function cross(k,R){let d=1-k*k;return 2*Math.exp(-k*R)*(-Math.expm1(-(1-k)*R))/(R*d*d)-Math.exp(-R)/d}
function f(k,R,e){return 1/(1+k)**2+cross(k,R)-1-e}
function root(R,e){if(f(0,R,e)<=0)return 0;let a=0,b=.5;for(let j=0;j<48;j++){let m=(a+b)/2;if(f(m,R,e)>0)a=m;else b=m}return (a+b)/2}
function cutoff(e){if(!e)return null;let a=0,b=3/e;for(let j=0;j<60;j++){let m=(a+b)/2;if(f(0,m,e)>0)a=m;else b=m}return (a+b)/2}
let cases=[];for(let mass of [40,80])for(let e of [0,.005,.02,.05])cases.push({kind:"finite-range",mass,e});
for(let p of [1.8,2.2])cases.push({kind:"power",mass:80,e:0,p});
for(let j=0;j<4;j++)cases.push({kind:"random",mass:80,e:0,noise:Array.from({length:50},()=>2*rng()-1)});
function solve(z,h0,xmin=-9,xmax=15){
let n=Math.round((xmax-xmin)/h0)-1,h=(xmax-xmin)/(n+1),q=1/h**2,D=new Float64Array(n),w=D.slice(),maxres=0;
for(let i=0;i<n;i++){let x=xmin+(i+1)*h,R=Math.exp(x),k=root(R,z.e);if(k)maxres=Math.max(maxres,Math.abs(f(k,R,z.e)));
let factor=1;if(z.p)factor=((1+R)/11)**(2-z.p);if(z.noise){let t=2*(x+9),j=Math.floor(t);factor=1+.3*((1-t+j)*z.noise[j]+(t-j)*z.noise[j+1])}
w[i]=R*R;D[i]=2*q+.25-z.mass/2*k*k*w[i]*factor;}
function count(B){let a=0,c=0;for(let i=0;i<n;i++){a=D[i]+B*w[i]-(i?q*q/a:0);if(Math.abs(a)<1e-100)a=-1e-100;if(a<0)c++}return c}
let N=count(0),B=[];for(let j=1;j<=N;j++){let a=-2*xmax-25,b=Math.log(z.mass+100);if(count(Math.exp(a))<j||count(Math.exp(b))>=j)throw Error("bracket");for(let k=0;k<60;k++){let m=(a+b)/2;if(count(Math.exp(m))>=j)a=m;else b=m}B.push(Math.exp((a+b)/2))}
let gaps=B.slice(1).map((b,i)=>Math.log(B[i]/b));return {N,B,gaps,maxres}}
let rows=cases.map(z=>{let a=solve(z,.012),b=solve(z,.006);if(a.N!==b.N)throw Error("grid count "+JSON.stringify(z));return {...z,noise:undefined,...b,ref:Math.max(0,...b.B.map((v,i)=>Math.abs(a.B[i]/v-1))),pred:z.mass/2*omega**2>.25?2*Math.PI/Math.sqrt(z.mass/2*omega**2-.25):null,cutoff:cutoff(z.e)}});
let boundaries=[-7,-9,-11].map(x=>({x,...solve({kind:"finite-range",mass:80,e:0},.006,x,15)}));
let mid=rows.filter(z=>z.kind==="finite-range"&&z.e===0).map(z=>({mass:z.mass,pred:z.pred,meas:z.gaps.slice(4,-3).reduce((a,b)=>a+b,0)/z.gaps.slice(4,-3).length}));
let maxref=Math.max(...rows.map(z=>z.ref)),maxres=Math.max(...rows.map(z=>z.maxres));
if(maxres>1e-12||maxref>.04||mid.some(z=>Math.abs(z.meas/z.pred-1)>.015))throw Error(JSON.stringify({maxref,maxres,mid}));
for(let m of [40,80]){let rr=rows.filter(z=>z.kind==="finite-range"&&z.mass===m);for(let i=1;i<rr.length;i++)if(rr[i].N>rr[i-1].N)throw Error("detuning count");}
return {rows,mid,maxref,maxres,boundaries,light:[.001,1,10,100,1000,10000].map(R=>({R,k:root(R,0),Rk:R*root(R,0)}))}}

console.log(JSON.stringify(experiment(),null,2))
~~~

## Executed results (Code Mode JavaScript)
~~~json
{
  "rows": [
    {
      "kind": "finite-range",
      "mass": 40,
      "e": 0,
      "N": 12,
      "B": [
        1.1703895545492529,
        0.17029186915577707,
        0.014728758264891482,
        0.0011833215285004177,
        0.00009459620677195444,
        0.000007559584674617586,
        6.041050493128542e-7,
        4.82754552731352e-8,
        3.857804826063547e-9,
        3.082862273969307e-10,
        2.4635875119861432e-11,
        1.9199448075110903e-12
      ],
      "gaps": [
        1.9275780826936184,
        2.44771191510266,
        2.521476588330989,
        2.5264632401305978,
        2.526801126243413,
        2.5268234249291623,
        2.5268248464190997,
        2.526824935300567,
        2.5268249416149686,
        2.5268249423613014,
        2.5519072792630766
      ],
      "maxres": 3.1086244689504383e-15,
      "ref": 0.0008625823097589969,
      "pred": 2.526848378326772,
      "cutoff": null
    },
    {
      "kind": "finite-range",
      "mass": 40,
      "e": 0.005,
      "N": 4,
      "B": [
        1.1352955343398368,
        0.1571914733546112,
        0.01159009257317206,
        0.0004793570611099099
      ],
      "gaps": [
        1.9771836409228116,
        2.607313993126016,
        3.185460173625561
      ],
      "maxres": 3.4460281850279273e-15,
      "ref": 0.0003227290573843966,
      "pred": 2.526848378326772,
      "cutoff": 399.99999999999966
    },
    {
      "kind": "finite-range",
      "mass": 40,
      "e": 0.02,
      "N": 3,
      "B": [
        1.034378527725494,
        0.12124142944867426,
        0.004337765981711862
      ],
      "gaps": [
        2.14377222668961,
        3.3304243775348805
      ],
      "maxres": 3.535366444040733e-15,
      "ref": 0.000226647805804836,
      "pred": 2.526848378326772,
      "cutoff": 100.00000000000048
    },
    {
      "kind": "finite-range",
      "mass": 40,
      "e": 0.05,
      "N": 2,
      "B": [
        0.8510662784568619,
        0.06368288309757998
      ],
      "gaps": [
        2.5925741932838773
      ],
      "maxres": 3.372302437298913e-15,
      "ref": 0.00008261422954736197,
      "pred": 2.526848378326772,
      "cutoff": 40.00000000000004
    },
    {
      "kind": "finite-range",
      "mass": 80,
      "e": 0,
      "N": 17,
      "B": [
        3.2595058648961435,
        0.9971917530321877,
        0.2185184409898841,
        0.0389833262768911,
        0.006692611395336738,
        0.0011423784753472111,
        0.00019482417758425616,
        0.00003322140365423542,
        0.000005664798746776958,
        9.659390473370683e-7,
        1.6470803030927386e-7,
        2.8085347186950125e-8,
        4.788999762840477e-9,
        8.166008602693927e-10,
        1.3924347412017896e-10,
        2.3743233711702925e-11,
        4.028267552567791e-12
      ],
      "gaps": [
        1.1843878061957969,
        1.5180726723936822,
        1.7237363857470729,
        1.7621298822745395,
        1.7678916702579064,
        1.768770251384252,
        1.7689031418349825,
        1.768922988455227,
        1.768925912880654,
        1.7689263410415101,
        1.7689264052710918,
        1.768926416075651,
        1.768926418458875,
        1.768926419139838,
        1.7689264196815486,
        1.7739611977105412
      ],
      "maxres": 3.1086244689504383e-15,
      "ref": 0.0016432122339933297,
      "pred": 1.7689598966545765,
      "cutoff": null
    },
    {
      "kind": "finite-range",
      "mass": 80,
      "e": 0.005,
      "N": 6,
      "B": [
        3.177329648357632,
        0.9510247055661029,
        0.1982672791154893,
        0.03164309834088553,
        0.004082542315280005,
        0.0002666861187363379
      ],
      "gaps": [
        1.2062563490587,
        1.5679240257925058,
        1.83509595201682,
        2.0478001520620843,
        2.728402808231225
      ],
      "maxres": 3.4460281850279273e-15,
      "ref": 0.0009485412129708326,
      "pred": 1.7689598966545765,
      "cutoff": 399.99999999999966
    },
    {
      "kind": "finite-range",
      "mass": 80,
      "e": 0.02,
      "N": 5,
      "B": [
        2.9400772370043,
        0.8202233517668611,
        0.14371959732584152,
        0.014089014231912476,
        0.000010179530226125572
      ],
      "gaps": [
        1.2766144477045112,
        1.741712522927902,
        2.3224687992309536,
        7.232771776884748
      ],
      "maxres": 3.535366444040733e-15,
      "ref": 0.009579238483814034,
      "pred": 1.7689598966545765,
      "cutoff": 100.00000000000048
    },
    {
      "kind": "finite-range",
      "mass": 80,
      "e": 0.05,
      "N": 3,
      "B": [
        2.5049192086785292,
        0.5913934110866358,
        0.061135628828932545
      ],
      "gaps": [
        1.4435302948309985,
        2.2693866466929338
      ],
      "maxres": 3.372302437298913e-15,
      "ref": 0.00023501236855794083,
      "pred": 1.7689598966545765,
      "cutoff": 40.00000000000004
    },
    {
      "kind": "power",
      "mass": 80,
      "e": 0,
      "p": 1.8,
      "N": 31,
      "B": [
        2.054101677324148,
        0.56080943993162,
        0.11773489057042845,
        0.024820368791704652,
        0.005829017560513982,
        0.0015223923718738449,
        0.000436619833411208,
        0.00013587702788006714,
        0.00004542573840102395,
        0.000016179165320314586,
        0.000006096591353851429,
        0.0000024162782506344367,
        0.0000010022301594376576,
        4.331997414717334e-7,
        1.9440195138934224e-7,
        9.02827055092909e-8,
        4.326866827998985e-8,
        2.134651768304481e-8,
        1.081703607503642e-8,
        5.6190884585470734e-9,
        2.9870251536087622e-9,
        1.6223495249821076e-9,
        8.990158011005383e-10,
        5.076348318057262e-10,
        2.9173747494020853e-10,
        1.7046323780041132e-10,
        1.0116914886591e-10,
        6.093419028988112e-11,
        3.72147304659455e-11,
        2.2933666927933365e-11,
        1.2346592667092665e-11
      ],
      "gaps": [
        1.2982127228161953,
        1.560945761762487,
        1.5567707684733234,
        1.4488161666459014,
        1.3425654452759783,
        1.2489754353316478,
        1.1673126001148386,
        1.0956714003916659,
        1.0323545463641428,
        0.9759945026296286,
        0.9255013771392733,
        0.880000767082361,
        0.8387840369660396,
        0.8012709883523604,
        0.7669820105060482,
        0.7355171426997344,
        0.7065401565903924,
        0.6797663145166482,
        0.6549528509118119,
        0.6318914945364539,
        0.6104025376227256,
        0.5903300909605348,
        0.5715382565601601,
        0.5539080146156934,
        0.5373346800472306,
        0.5217258021291258,
        0.5069994231811988,
        0.4930897709243993,
        0.484098660725401,
        0.6192258748356637
      ],
      "maxres": 3.1086244689504383e-15,
      "ref": 0.00716701776591866,
      "pred": 1.7689598966545765,
      "cutoff": null
    },
    {
      "kind": "power",
      "mass": 80,
      "e": 0,
      "p": 2.2,
      "N": 11,
      "B": [
        5.25402145698776,
        1.81606090177054,
        0.45609946884030184,
        0.079250306569072,
        0.01076828556594001,
        0.0011753129473218975,
        0.00009897305668594157,
        0.000005995500900912991,
        2.3462328114692325e-7,
        4.973044832776212e-9,
        4.115803647876492e-11
      ],
      "gaps": [
        1.0623239593546951,
        1.381714175667705,
        1.7500996380190996,
        1.99600598871051,
        2.215070842138145,
        2.474442070856524,
        2.80383832030412,
        3.240783448163274,
        3.853948873991577,
        4.794368368681226
      ],
      "maxres": 3.1086244689504383e-15,
      "ref": 0.002238138592349559,
      "pred": 1.7689598966545765,
      "cutoff": null
    },
    {
      "kind": "random",
      "mass": 80,
      "e": 0,
      "N": 17,
      "B": [
        2.9390910121952145,
        0.7978595728897591,
        0.12927302955227502,
        0.021144299193077986,
        0.0036869197293916203,
        0.0006506939273451549,
        0.0001395218359981786,
        0.000023655237723672822,
        0.00000397534252962373,
        8.631654429253723e-7,
        1.369034747082653e-7,
        1.866837940816048e-8,
        3.3853259763501667e-9,
        6.259951311113215e-10,
        1.1716502922463634e-10,
        1.4710065322614403e-11,
        3.1482048379484424e-12
      ],
      "gaps": [
        1.3039230248592046,
        1.8200059322714222,
        1.8105563484098655,
        1.7465789796985556,
        1.7345072527826808,
        1.5398182544971541,
        1.7746365608158179,
        1.7834736432805691,
        1.5272598148902714,
        1.841330266127283,
        1.9924449614664006,
        1.7073809498876713,
        1.687862887668551,
        1.6757591461306165,
        2.0750514718639224,
        1.5416995776256854
      ],
      "maxres": 3.1086244689504383e-15,
      "ref": 0.0023524770905474224,
      "pred": 1.7689598966545765,
      "cutoff": null
    },
    {
      "kind": "random",
      "mass": 80,
      "e": 0,
      "N": 17,
      "B": [
        3.7593936723850376,
        0.8158447356999524,
        0.15182098227934335,
        0.02984542664583239,
        0.0064939436478847305,
        0.0012951334070031234,
        0.00022512517525135613,
        0.000047504756293646556,
        0.000007519486136272771,
        0.0000010452998551081483,
        2.2712038501418646e-7,
        4.458092087727819e-8,
        8.866490118561478e-9,
        1.2841693535049333e-9,
        2.3059658720854832e-10,
        3.492927385072683e-11,
        4.366511471177998e-12
      ],
      "gaps": [
        1.5277889040541353,
        1.681521983388371,
        1.6266704616879832,
        1.5251616208289347,
        1.6122562892403032,
        1.7497124038603271,
        1.5558267434327604,
        1.843332035840998,
        1.9731940157406778,
        1.5265788585610807,
        1.628174222884784,
        1.6150269689992172,
        1.932166923657455,
        1.7171975626961213,
        1.8873445382062712,
        2.079360869947365
      ],
      "maxres": 3.1086244689504383e-15,
      "ref": 0.0014638125350410203,
      "pred": 1.7689598966545765,
      "cutoff": null
    },
    {
      "kind": "random",
      "mass": 80,
      "e": 0,
      "N": 17,
      "B": [
        2.921297961008045,
        1.0042536378703906,
        0.24753136168578208,
        0.04886499588102642,
        0.006756803467069146,
        0.0012221997031179488,
        0.00016989030237098073,
        0.0000367649180968509,
        0.0000041665483159933535,
        8.549543360240129e-7,
        1.0583606678903694e-7,
        2.190847264425063e-8,
        4.00597657563812e-9,
        7.189954882972004e-10,
        1.283366139889484e-10,
        2.309633471297404e-11,
        4.68230107681479e-12
      ],
      "gaps": [
        1.067783407985104,
        1.4004626078445357,
        1.6224759783652922,
        1.9785113911775147,
        1.7098976477496244,
        1.9732546009561673,
        1.530608870698835,
        2.177456126822726,
        1.5837951707058373,
        2.089156702092435,
        1.5750179165219294,
        1.6990860508300398,
        1.7176875861569414,
        1.723198473889056,
        1.7149826743389411,
        1.5958842623311182
      ],
      "maxres": 3.1086244689504383e-15,
      "ref": 0.0014597650773624515,
      "pred": 1.7689598966545765,
      "cutoff": null
    },
    {
      "kind": "random",
      "mass": 80,
      "e": 0,
      "N": 17,
      "B": [
        2.717466518429254,
        0.6671190235501161,
        0.17627128150138732,
        0.031910591376014055,
        0.005873336679542326,
        0.0009759636564570173,
        0.00017559599076756035,
        0.00003735347510980074,
        0.000006253408331361967,
        8.967799361192328e-7,
        1.8993731928418065e-7,
        3.181331811115511e-8,
        4.453688883047083e-9,
        7.024673077710981e-10,
        1.27960071670912e-10,
        3.0333549116042506e-11,
        4.40316771209848e-12
      ],
      "gaps": [
        1.4044868220961233,
        1.3309442955878192,
        1.7090862077684479,
        1.692515071172993,
        1.7947528320679051,
        1.7152394991625515,
        1.5477599003081117,
        1.7872993008862323,
        1.9420714283490739,
        1.5521163795315829,
        1.7868091085904823,
        1.9661522953762045,
        1.8468891310987627,
        1.702880587959186,
        1.439463943646068,
        1.9299301150756494
      ],
      "maxres": 3.1086244689504383e-15,
      "ref": 0.001783129414568263,
      "pred": 1.7689598966545765,
      "cutoff": null
    }
  ],
  "mid": [
    {
      "mass": 40,
      "pred": 2.526848378326772,
      "meas": 2.5268185832230605
    },
    {
      "mass": 80,
      "pred": 1.7689598966545765,
      "meas": 1.7687910606289057
    }
  ],
  "maxref": 0.009579238483814034,
  "maxres": 3.535366444040733e-15,
  "boundaries": [
    {
      "x": -7,
      "N": 17,
      "B": [
        3.2577925356514372,
        0.9963586059242809,
        0.21827894824768193,
        0.038937772386185204,
        0.00668471592726876,
        0.0011410287614915969,
        0.00019459393896142645,
        0.00003318214175071254,
        0.000005658103870632444,
        9.647974566986497e-7,
        1.645133698497309e-7,
        2.8052154301029238e-8,
        4.783339817072391e-9,
        8.156357442671126e-10,
        1.3907890559316957e-10,
        2.3715172005940654e-11,
        4.023373270265646e-12
      ],
      "gaps": [
        1.1846978698049144,
        1.518333414949039,
        1.7238090319481736,
        1.7621410763950918,
        1.7678934377707662,
        1.7687705336830903,
        1.76890319100033,
        1.7689230012282096,
        1.7689259200041751,
        1.7689263472926735,
        1.7689264113896923,
        1.7689264221731804,
        1.768926424532161,
        1.768926425264965,
        1.7689264258597959,
        1.77399433962578
      ],
      "maxres": 3.1086244689504383e-15
    },
    {
      "x": -9,
      "N": 17,
      "B": [
        3.2595058648961435,
        0.9971917530321877,
        0.2185184409898841,
        0.0389833262768911,
        0.006692611395336738,
        0.0011423784753472111,
        0.00019482417758425616,
        0.00003322140365423542,
        0.000005664798746776958,
        9.659390473370683e-7,
        1.6470803030927386e-7,
        2.8085347186950125e-8,
        4.788999762840477e-9,
        8.166008602693927e-10,
        1.3924347412017896e-10,
        2.3743233711702925e-11,
        4.028267552567791e-12
      ],
      "gaps": [
        1.1843878061957969,
        1.5180726723936822,
        1.7237363857470729,
        1.7621298822745395,
        1.7678916702579064,
        1.768770251384252,
        1.7689031418349825,
        1.768922988455227,
        1.768925912880654,
        1.7689263410415101,
        1.7689264052710918,
        1.768926416075651,
        1.768926418458875,
        1.768926419139838,
        1.7689264196815486,
        1.7739611977105412
      ],
      "maxres": 3.1086244689504383e-15
    },
    {
      "x": -11,
      "N": 17,
      "B": [
        3.259737749020178,
        0.9973045452862741,
        0.21855087269420065,
        0.038989495890364864,
        0.006693680768662961,
        0.0011425612880428583,
        0.00019485536324249158,
        0.0000332267217963184,
        0.0000056657056123426564,
        9.660936875793598e-7,
        1.6473439979261893e-7,
        2.808984374927136e-8,
        4.789766523150491e-9,
        8.167316093272637e-10,
        1.3926576964254222e-10,
        2.3747035578813675e-11,
        4.028930609599355e-12
      ],
      "gaps": [
        1.1843458410498306,
        1.5180373705778107,
        1.7237265407037352,
        1.7621283612306309,
        1.7678914263283971,
        1.7687702087441473,
        1.7689031308179786,
        1.7689229823857602,
        1.7689259075834516,
        1.7689263358637248,
        1.7689264001208542,
        1.7689264109194338,
        1.768926413325488,
        1.7689264139546241,
        1.7689264144234755,
        1.7739567216305405
      ],
      "maxres": 2.886579864025407e-15
    }
  ],
  "light": [
    {
      "R": 0.001,
      "k": 0.4142134546909082,
      "Rk": 0.0004142134546909082
    },
    {
      "R": 1,
      "k": 0.35271498565345194,
      "Rk": 0.35271498565345194
    },
    {
      "R": 10,
      "k": 0.060180876726721344,
      "Rk": 0.6018087672672134
    },
    {
      "R": 100,
      "k": 0.00570257620143888,
      "Rk": 0.570257620143888
    },
    {
      "R": 1000,
      "k": 0.0005674515128406554,
      "Rk": 0.5674515128406554
    },
    {
      "R": 10000,
      "k": 0.0000567174080972066,
      "Rk": 0.567174080972066
    }
  ]
}
~~~
