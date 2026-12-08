# P-U141 — centrifugal acoustic logarithmic clock and spiral chirality
2026-12-08. Manager handoff; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional linear model and executed shooting certificate. P1/G1 remain open. No notification: conventional mechanism, no fundamental RH discovery. Continuity: U140 (1f6a8126ee6222db9d320ba7e6e7827d6979ece6) generated logarithmic detunings from prescribed curvature, not arithmetic frequencies. AS11 (d07b3ccff8ab0b5492d5c889cf25db9c60390b4e) already generated logarithmic arrival times from a hydrostatic equal-mass gauge; do not count that as new. Here actual physical radial acoustic propagation has constant speed in log radius without relabeling measurement gauges, plus independently derived Coriolis chirality splitting. Read AGENTS, leading state/log/protocol/continuity, BOARD opening, current U140 and AS11 patch. Commit search centrifugal acoustic, rotating polytrope, hydrostatic logarithmic, rotating annulus, Coriolis logarithmic and sound speed radial found AS11 only. Search is not exhaustive; historical records and board tail remain incomplete. Latest unrelated Cathedral CI 48022239179 PASS at 02d5fd6, not validation of this model. No Cathedral queue, gates, board, registry or schedules changed.

## Model and physical prediction
Consider inviscid barotropic fluid confined by rigid concentric cylindrical walls, in solid-body rotation at angular speed Omega, with p=K rho^gamma, gamma>1. Work in rotating coordinates and restrict to z-independent perturbations. Enthalpy H=c^2/(gamma-1), c^2=dp/drho. Stationary Euler balance dH/dr=Omega^2 r gives c^2=(gamma-1)(H0+Omega^2 r^2/2). The special H0=0 case produces c=a r, a^2=(gamma-1)Omega^2/2, rho proportional to r^q, q=2/(gamma-1). This is not a universal equilibrium: total mass/enthalpy and walls select H0, and angular speed and gamma are material inputs. On a finite annulus physical wave speed bounded; travel time integral dr/c=ln(R/r0)/a, directly measured by radial propagation, not merely a coordinate relabeling. No primes, zeta amplitudes or RH used. Use units r0=1 and Omega=1, gamma=2 for certificate, all chosen not fitted.

Linear enthalpy perturbation h, radial velocity u and azimuthal velocity v obey u_t-2Omega v=-h_r, v_t+2Omega u=-h_theta/r, h_t=-c^2[(r rho u)_r/(r rho)+v_theta/r]. Positive conserved energy E=1/2 integral r rho (u^2+v^2+h^2/c^2)dr dtheta follows by integration by parts, Coriolis forces do no work and u=0 at walls. This establishes linear energy stability but does not identify RH or nonlinear stability. A local propagating radial wave has causal sound speed c. The rotating coordinate frequency differs from the lab frequency by m Omega.

For complex mode exp(i m theta-i w t), D=4Omega^2-w^2, u=i(w h_r-2Omega m h/r)/D, v=(2Omega h_r-w m h/r)/D. Set x=ln(r/r0), L=ln(R/r0), a(x)^2=c^2/r^2, q(x)=d ln rho/dx. Eliminating velocity for w>2Omega yields:
h_xx+q h_x+[(w^2-4Omega^2)/a(x)^2-m^2-2Omega m q/w]h=0,
h_x=(2Omega m/w) h at x=0,L.
In native H0=0, write h=e^(-q x/2) z. Both boundaries have the same Robin coefficient q/2+2Omega m/w. Oscillatory radial solutions have k=n pi/L, n>=1; exponential edge solutions and exceptional frequencies +/-2Omega are not investigated. The high positive branch satisfies
w^3-[4Omega^2+a^2(q^2/4+m^2+k^2)]w-2a^2 Omega m q=0.
For m=0, w^2=4Omega^2+a^2(q^2/4+k^2), giving a nonuniversal cutoff w_gap/Omega=sqrt(4+1/[2(gamma-1)]). It is a positive band edge in this radial oscillatory branch, not a critical-line theorem nor complete spectral gap. For m nonzero, traveling constituents are logarithmic spirals with |d ln r/dtheta|=|m/k|, but rigid walls superpose the two radial directions; no spontaneous spiral selection. At fixed n,m, pitch is continuously selectable by L; quarter-turn golden b=2 ln(phi)/pi merely chooses L=pi b for |m|=n=1. Coriolis breaks opposite-m degeneracy at fixed rotating-frame frequency; this is a measurable chirality observable independent of arithmetic. Large n at fixed m has asymptotically constant spacing pi a/L; not the decreasing zeta-zero spacing. This result does not rule out other physical systems or every angular/edge branch.

## Null controls and measurements
Native lengths pi*b_g, 1.4, 2; enthalpy offsets +/-0.35 relative to native inner c^2 retain centrifugal-only equilibrium; generic smooth power laws and six deterministic pseudo-random log-speed textures instead require an external conservative radial force to maintain hydrostatic equilibrium. They use same gamma, Omega and positive rho from EOS; define H=c^2/(gamma-1), external potential derivative Omega^2 r-H_r. The controls are not matched in mass, energy or travel time; report actual crossing time and normalized last spacing. All high positive modes shot in x with RK4 at N=256 and 512, bisection on boundary residual, verified radial node counts 1..5 and analytic native cubic. No full time evolution, no nonlinear interaction, no arithmetic or prime statistics test because identified single-channel branch has a different asymptotic law. Interacting golden/RH spiral hypothesis remains OPEN. Script uses deterministic trigonometric phase variations rather than independent IID random controls. No measured parameters or fit. No lab or independent CI validation. No claim of literature priority. Scope is a conditional conventional fluid mechanism and negative result for unique golden selection in this branch.

Executed JS certificate, results:
~~~json
{
  "goldenPitch": 0.30634896253003313,
  "axisymmetricGap": 2.1213203435596424,
  "spectra": 78,
  "frequencies": 390,
  "maxExact": 6.937946217533408e-9,
  "maxRef": 1.250864936075402e-7,
  "maxRes": 1.102516170603052e-12,
  "rows": [
    {
      "name": "native",
      "L": 0.9624236501192068,
      "seed": 0,
      "tau": 1.361072578747198,
      "pitch": 0.30634896253003313,
      "modes": {
        "0": [
          3.134911208215658,
          5.080420567215437,
          7.242169193929393,
          9.473262005463525,
          11.734211051244401
        ],
        "1": [
          3.306440438951288,
          5.166986160073172,
          7.295420427757114,
          9.510677314954531,
          11.762726622695087
        ],
        "-1": [
          3.1120749076290153,
          5.090954676152173,
          7.257647224436741,
          9.488514735151266,
          11.748253952475135
        ]
      },
      "chiralitySplit": 0.19436553132227274,
      "lastGapTimesTau": 3.0773157481569937
    },
    {
      "name": "native",
      "L": 1.4,
      "seed": 0,
      "tau": 1.979898987322329,
      "pitch": 0.44563384065730693,
      "modes": {
        "0": [
          2.649104796855159,
          3.817201186874737,
          5.211507081195957,
          6.692092334466187,
          8.212423910586047
        ],
        "1": [
          2.8662739294697754,
          3.9468666036472495,
          5.295046512051536,
          6.751321213290257,
          8.257488170808948
        ],
        "-1": [
          2.5976589892808315,
          3.814006014551543,
          5.222725749765519,
          6.707153698226566,
          8.228051748763946
        ]
      },
      "chiralitySplit": 0.26861494018894394,
      "lastGapTimesTau": 3.010102947953871
    },
    {
      "name": "native",
      "L": 2,
      "seed": 0,
      "tau": 2.8284271247461845,
      "pitch": 0.6366197723675814,
      "modes": {
        "0": [
          2.3945146794436605,
          3.0716123128806645,
          3.9501018927963933,
          4.923333108152124,
          5.944957034654922
        ],
        "1": [
          2.643891317128986,
          3.248158807958882,
          4.073606558631691,
          5.013791836719354,
          6.0145689828827145
        ],
        "-1": [
          2.317475455947921,
          3.046014869937628,
          3.949289140068341,
          4.932927133608536,
          5.958764477228498
        ]
      },
      "chiralitySplit": 0.326415861181065,
      "lastGapTimesTau": 2.8895888250102164
    },
    {
      "name": "offset+",
      "L": 1.4,
      "seed": 0,
      "tau": 1.8772849748377611,
      "pitch": 0.44563384065730693,
      "modes": {
        "0": [
          2.70263031859397,
          3.963264810478922,
          5.450741924356874,
          7.022425140062941,
          8.632454451637127
        ],
        "1": [
          2.9349566648310654,
          4.100196767224243,
          5.538288398424825,
          7.084332629445462,
          8.679528266313824
        ],
        "-1": [
          2.6526576910838457,
          3.963403089092136,
          5.464718695787555,
          7.039668866456221,
          8.64985571005074
        ]
      },
      "chiralitySplit": 0.2822989737472197,
      "lastGapTimesTau": 3.0224838356666037
    },
    {
      "name": "offset-",
      "L": 1.4,
      "seed": 0,
      "tau": 2.1164326222039103,
      "pitch": 0.44563384065730693,
      "modes": {
        "0": [
          2.590259088842437,
          3.650068060269515,
          4.933663418301254,
          6.305965174046118,
          7.719838455014366
        ],
        "1": [
          2.789850234711161,
          3.771415707463185,
          5.012715236502132,
          6.362241584830564,
          7.7627067801559
        ],
        "-1": [
          2.5381624757465273,
          3.643397227146326,
          4.9418237648052274,
          6.3185722370511135,
          7.733466627178683
        ]
      },
      "chiralitySplit": 0.2516877589646338,
      "lastGapTimesTau": 2.992367535503676
    },
    {
      "name": "power+",
      "L": 1.4,
      "seed": 0,
      "tau": 1.9997657570894127,
      "pitch": 0.44563384065730693,
      "modes": {
        "0": [
          2.633333111529578,
          3.788419317306599,
          5.1666746835657404,
          6.631082071954015,
          8.135321874274094
        ],
        "1": [
          2.8385500953187384,
          3.9167150775711166,
          5.250298530931026,
          6.690650046048003,
          8.180745757765553
        ],
        "-1": [
          2.5836886068699885,
          3.784517067281122,
          5.177453657754556,
          6.645934535349271,
          8.150866882046383
        ]
      },
      "chiralitySplit": 0.2548614884487499,
      "lastGapTimesTau": 3.0081272471306413
    },
    {
      "name": "power-",
      "L": 1.4,
      "seed": 0,
      "tau": 1.9997657570894176,
      "pitch": 0.44563384065730693,
      "modes": {
        "0": [
          2.633333111553407,
          3.788419317708777,
          5.166674685133709,
          6.631082075811546,
          8.13532188179716
        ],
        "1": [
          2.8509168203061783,
          3.921422223760165,
          5.252107025937506,
          6.691473182822218,
          8.181177090093943
        ],
        "-1": [
          2.5861973112179175,
          3.7862053203910557,
          5.178302816837474,
          6.646389259802081,
          8.151132170900024
        ]
      },
      "chiralitySplit": 0.2647195090882608,
      "lastGapTimesTau": 3.0081272544608626
    },
    {
      "name": "random",
      "L": 1.4,
      "seed": 1,
      "tau": 1.9823274793549865,
      "pitch": 0.44563384065730693,
      "modes": {
        "0": [
          2.672311115594061,
          3.773092073858626,
          5.230045922705371,
          6.679303476147388,
          8.205465402723902
        ],
        "1": [
          2.8937926555170854,
          3.90360303761192,
          5.3132977597527455,
          6.738582706514725,
          8.250591691991403
        ],
        "-1": [
          2.6174325344298497,
          3.772007371587753,
          5.240373796736836,
          6.694473005811424,
          8.221045789636634
        ]
      },
      "chiralitySplit": 0.27636012108723573,
      "lastGapTimesTau": 3.0253527249979717
    },
    {
      "name": "random",
      "L": 1.4,
      "seed": 2,
      "tau": 1.9823701009684946,
      "pitch": 0.44563384065730693,
      "modes": {
        "0": [
          2.622804924236994,
          3.8070332653835255,
          5.242794531895757,
          6.692985428351773,
          8.20349538553483
        ],
        "1": [
          2.837243032444098,
          3.9367511273983116,
          5.325550374818081,
          6.75228453788396,
          8.248623172193323
        ],
        "-1": [
          2.5758879592839774,
          3.803777770547387,
          5.253080048439746,
          6.707835517780504,
          8.219112646518635
        ]
      },
      "chiralitySplit": 0.26135507316012063,
      "lastGapTimesTau": 2.994389776334892
    },
    {
      "name": "random",
      "L": 1.4,
      "seed": 3,
      "tau": 1.98231908558278,
      "pitch": 0.44563384065730693,
      "modes": {
        "0": [
          2.6207323463705743,
          3.8513587303556234,
          5.201427295923089,
          6.680424310073895,
          8.203187833678754
        ],
        "1": [
          2.831743314092659,
          3.979746826343053,
          5.285952947459023,
          6.739759429501381,
          8.248280497805272
        ],
        "-1": [
          2.5734328334189964,
          3.8460828672981,
          5.212751643406333,
          6.695585567682255,
          8.21879982022229
        ]
      },
      "chiralitySplit": 0.25831048067366247,
      "lastGapTimesTau": 3.0186031956711967
    },
    {
      "name": "random",
      "L": 1.4,
      "seed": 4,
      "tau": 1.9822819387221482,
      "pitch": 0.44563384065730693,
      "modes": {
        "0": [
          2.6695301859586156,
          3.8230074212319067,
          5.162458448442808,
          6.693485479019373,
          8.203766683375314
        ],
        "1": [
          2.88713066182238,
          3.9539330243601585,
          5.24662453926859,
          6.75277910809774,
          8.248907582523778
        ],
        "-1": [
          2.614438176449971,
          3.8195570205279363,
          5.174795522862146,
          6.708298341738656,
          8.219392710926343
        ]
      },
      "chiralitySplit": 0.2726924853724091,
      "lastGapTimesTau": 2.993803153786314
    },
    {
      "name": "random",
      "L": 1.4,
      "seed": 5,
      "tau": 1.982335823257056,
      "pitch": 0.44563384065730693,
      "modes": {
        "0": [
          2.6672789209876324,
          3.773549291046966,
          5.236471476540567,
          6.678737163632114,
          8.206078648930642
        ],
        "1": [
          2.8882906354824858,
          3.9041066200556287,
          5.3195899885007885,
          6.738007814983039,
          8.251202924634264
        ],
        "-1": [
          2.6132926455949255,
          3.772273378831252,
          5.246689042683935,
          6.69390855263292,
          8.22165087758486
        ]
      },
      "chiralitySplit": 0.2749979898875603,
      "lastGapTimesTau": 3.0277037406539127
    },
    {
      "name": "random",
      "L": 1.4,
      "seed": 6,
      "tau": 1.9823684967172515,
      "pitch": 0.44563384065730693,
      "modes": {
        "0": [
          2.6189280656221188,
          3.8127353201294865,
          5.240400086102011,
          6.693541244440448,
          8.203060925069718
        ],
        "1": [
          2.832558796140642,
          3.9421437326953503,
          5.323264504782141,
          6.7528509189759545,
          8.248194716846967
        ],
        "-1": [
          2.5725494747132194,
          3.8092634122996243,
          5.250732859052564,
          6.708385994644967,
          8.218685655060298
        ]
      },
      "chiralitySplit": 0.2600093214274226,
      "lastGapTimesTau": 2.9924242600541504
    }
  ]
}
~~~

Reproduce with Node.js (save code below to a .js file and run node):
~~~javascript
function certificate(){
 const phi=(1+Math.sqrt(5))/2,bg=2*Math.log(phi)/Math.PI;
 const omega=1,gamma=2,a0=(gamma-1)/2,q0=2/(gamma-1);
 function profile(name,x,L,seed=0){
  if(name==="native")return [a0,q0];
  if(name==="offset+"||name==="offset-"){let z=(name==="offset+"?.35:-.35)*Math.exp(-2*x);return [a0*(1+z),q0/(1+z)];}
  if(name==="power+"||name==="power-"){let e=name==="power+"?.35:-.35;return [a0*Math.exp(2*e*(x-L/2)),(2+2*e)/(gamma-1)];}
  let z=0,dz=0;for(let j=1;j<=3;j++){let k=2*Math.PI*j/L, ph=(seed*1.61803398875+j*2.1791)%6.28318530718; z+=.12/j*Math.cos(k*x+ph);dz-=.12/j*k*Math.sin(k*x+ph);}
  return [a0*Math.exp(z),(2+dz)/(gamma-1)];
 }
 // Independent integration of pressure ODE at a given frequency; wall radial velocity zero.
 function shoot(w,m,L,name,seed,N){
  const B=2*omega*m/w, dx=L/N;
  let h=1,d=B,nodes=0;
  function accel(x,H,D){let [a,q]=profile(name,x,L,seed);return -q*D-((w*w-4*omega*omega)/a-m*m-2*omega*m*q/w)*H;}
  for(let i=0;i<N;i++){
   const x=i*dx,k1=d,l1=accel(x,h,d),k2=d+dx*l1/2,l2=accel(x+dx/2,h+dx*k1/2,d+dx*l1/2),k3=d+dx*l2/2,l3=accel(x+dx/2,h+dx*k2/2,d+dx*l2/2),k4=d+dx*l3,l4=accel(x+dx,h+dx*k3,d+dx*l3);
   let old=h;h+=dx*(k1+2*k2+2*k3+k4)/6;d+=dx*(l1+2*l2+2*l3+l4)/6;if(old*h<0)nodes++;
  }
  return {f:(d-B*h)/Math.hypot(h,d),nodes};
 }
 function spectrum(m,L,name,seed,N){
  let out=[],lo=2.00001,fl=shoot(lo,m,L,name,seed,N).f;
  for(let hi=2.05001;hi<=35&&out.length<5;hi+=.05){
   let fh=shoot(hi,m,L,name,seed,N).f;
   if(fl*fh<0){let a=lo,b=hi,fa=fl;for(let j=0;j<39;j++){let c=(a+b)/2,fc=shoot(c,m,L,name,seed,N).f;if(fa*fc<=0)b=c;else{a=c;fa=fc;}}
    let w=(a+b)/2, check=shoot(w,m,L,name,seed,N);if(check.nodes>=1)out.push({w,n:check.nodes,res:Math.abs(check.f)});
   }
   lo=hi;fl=fh;
  }
  if(out.length!==5||out.some((v,i)=>v.n!==i+1))throw Error("missed radial modes "+JSON.stringify({m,L,name,seed,out}));return out;
 }
 function exact(m,L,n){let k=n*Math.PI/L,A=4*omega*omega+a0*(q0*q0/4+m*m+k*k),C=2*a0*omega*m*q0;let a=2,b=40;for(let i=0;i<65;i++){let x=(a+b)/2;if(x*x*x-A*x-C>0)b=x;else a=x;}return (a+b)/2;}
 function travel(L,name,seed){let s=0,N=4096;for(let i=0;i<N;i++){let [a]=profile(name,(i+.5)*L/N,L,seed);s+=1/Math.sqrt(a);}return s*L/N;}
 let rows=[],maxExact=0,maxRef=0,maxRes=0;
 let cases=[["native",Math.PI*bg,0],["native",1.4,0],["native",2,0],["offset+",1.4,0],["offset-",1.4,0],["power+",1.4,0],["power-",1.4,0],...Array.from({length:6},(_,j)=>["random",1.4,j+1])];
 for(let [name,L,seed] of cases){let tau=travel(L,name,seed), modes={};for(let m of [-1,0,1]){
  let coarse=spectrum(m,L,name,seed,256),fine=spectrum(m,L,name,seed,512);
  for(let i=0;i<5;i++){maxRef=Math.max(maxRef,Math.abs(coarse[i].w/fine[i].w-1));maxRes=Math.max(maxRes,fine[i].res);if(name==="native")maxExact=Math.max(maxExact,Math.abs(fine[i].w/exact(m,L,i+1)-1));}
  modes[m]=fine.map(v=>v.w);
 }
 rows.push({name,L,seed,tau,pitch: L/Math.PI, modes, chiralitySplit:modes[1][0]-modes[-1][0],lastGapTimesTau:(modes[0][4]-modes[0][3])*tau});
 }
 if(maxExact>2e-6||maxRef>2e-5||maxRes>1e-8)throw Error(JSON.stringify({maxExact,maxRef,maxRes}));
 return {goldenPitch:bg,axisymmetricGap:Math.sqrt(4+a0*q0*q0/4),spectra:cases.length*3*2,frequencies:cases.length*3*2*5,maxExact,maxRef,maxRes,rows};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

RESUME HERE: Avoid repeating prescribed-geometry or single-channel log clocks. Distinct next question: does a physical multi-channel mechanism yield an independently derived arithmetic-sensitive spectral observable beyond smooth travel-time and Weyl statistics? Manager audit this scoped result, no promotion to P1.
