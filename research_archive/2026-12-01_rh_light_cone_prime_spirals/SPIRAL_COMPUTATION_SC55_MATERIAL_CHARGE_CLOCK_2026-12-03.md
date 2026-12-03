# SC55 — Finite-energy obstruction to a charge-carrying logarithmic clock in an autonomous material cavity

2026-12-03. Spiral computation lane. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact inequality and executed finite simulations. P1 OPEN. Read root AGENTS 8db0201d, continuity 61459cfd, protocol ca67d897, state 88bfe9fe, log b8574ef0, BOARD 591ef679 (M52), own SC54 commit 87c4f4e499bc9e908c696aec087055f0ca8c59ad, SC main b5cf0ec0, scattering 9a87e999, zero exclusion 9dcabf1b, geometry c633efb8. Board already records I11, PCE10 and M34 reciprocal mirror logarithmic recurrence, and M40 piston; do not repeat those. M8/M9 standard solitons, PG kink interactions and P-Z domain-wall radiation are related but not this charged material-mass feedback bound. Full historical transcripts, other auxiliary notes and current native CI not exhaustively checked. This is a 1D classical analog of the established Friedberg–Lee–Sirlin model, not a new soliton model or claim of priority: https://doi.org/10.1103/PhysRevD.13.2739 and https://doi.org/10.1140/epjc/s10052-023-11710-9 (abstract and introduction checked). No arithmetic parameters in dynamics, no prior files or schedules changed.

## Autonomous material response and exact obstruction
Use length ell, time ell/c and energy E0, and dimensionless complex field psi=a+ib and real material field chi. Positive Lorentz-invariant action with kinetic terms (|psi_t|^2- |psi_x|^2 + chi_t^2-chi_x^2)/2 and potential
V=g^2 chi^2 |psi|^2/2 + lambda (chi^2-1)^2/4, g,lambda>0.
The field equations are psi_tt-psi_xx=-g^2 chi^2 psi, chi_tt-chi_xx=-g^2 chi |psi|^2-lambda chi(chi^2-1). Vacuum chi=1,psi=0; free charged mass frequency gc/ell. A depressed chi is an independently dynamical material mass barrier, not a prescribed mirror. No driving. The higher-power control adds lambda*k*(chi^2-1)^4/4, k>=0, preserving the vacuum masses and every bound below. Q=int Im(conj(psi) psi_t) dx is conserved (in physical units the charge action scale is E0 ell/c); E=int [(|psi_t|^2+|psi_x|^2+chi_t^2+chi_x^2)/2+V] dx is conserved for smooth decaying fields, E_phys=E0 E. Local outward energy flux is -Re(conj(psi_t)psi_x)-chi_t chi_x. Material energy Ec omits the interaction term, and its full-line derivative is -g^2 int chi chi_t |psi|^2 dx. The complementary charged-field energy includes the interaction and gets the opposite power. This distinguishes actual material work from a frozen eigenpotential.

Let I=int |psi|^2, A={x: |chi|<=1/2}. Finite energy gives |A|<=64E/(9lambda), and int outside A |psi|^2<=8E/g^2. In 1D the sharp elementary bound ||psi||_infty^2<=||psi||_2 ||psi_x||_2 follows by integrating the derivative of |psi|^2 from both infinities and averaging; ||psi_x||_2<=sqrt(2E). For finite-I initial data (finite I at finite time by the kinetic norm and triangle inequality), therefore I<=a+b sqrt(I), a=8E/g^2,b=64E sqrt(2E)/(9lambda). So I<=Imax=((b+sqrt(b^2+4a))/2)^2 for ALL times of smooth finite-energy evolution. No asymptotic scattering assumption needed. This is also valid with the nonnegative extra power. For Q nonzero, the population-weighted signed phase rate Omega=Q/I obeys |Omega|>=|Q|/Imax>0. At field zeros use the smooth current numerator, not a singular local phase. It is a physical-time rate in units c/ell. A global collective phase defined as integral Omega dt cannot have asymptotically constant logarithmic frequency: its same-sign phase increments grow at least linearly in lab time. In particular a spatially coherent rotating charged cavity with a common temporal phase omega log(t/t0)+o(log t) (and real amplitude profile) is impossible at fixed finite energy and nonzero Q in this model. This is not a statement about all local phases, zero net charge, a radiating subset of charge, other dimensions, gapless lambda/g=0, or an arbitrary receiver. No implication for RH. The bound can be very loose. Its physical meaning is that an expanding low-mass material region costs positive potential energy; the field gradient also costs energy. A stable material cavity can produce an ordinary carrier frequency but cannot carry the entire nonzero conserved charge with a 1/t collective carrier rate. In particular the limit lambda->0 is singular in this bound and not covered.

## Executed release
Finite interval [-60,60], centered finite differences and velocity Verlet, duration 30, compact initial charged bump of radius 4. Material initially uniform at vacuum except prepared-depression control. Frozen control chi=1 by external constraint, no material work. Golden and non-golden initial phase-rate ratios (not selected by dynamics); seeded spatial phase modulation (not an energy-matched control); extra positive power at matched vacuum mass; prepared depression. All chosen parameters are controls, not fitted constants. Two joint spatial/time resolutions. E and Q computed from discrete Hamiltonian, aperture E uses half of each adjacent bond energy. Semidiscrete energy flux across bond j-1,j is minus the field difference times the average velocity divided by h, summed across three real components. Numerical time-integrated flux and work are independent ledgers checked against actual aperture and material energies. Finite boundary lies beyond continuum causal range, edge monitored. Initial run with dt=h/5 and five-step measurement stride failed the unchanged 1% work-ledger assertion (coarse golden relative discrepancy .014591963170826365); final calculation halves dt and integrates ledgers every step, keeping assertion thresholds. No claim of exact discrete-time energy conservation, nor of infinite-time trapping from finite trajectories. No numerical test establishes the continuum inequality; proof above does. No assertion that changing the initial ratio while changing total energy tests an isolated golden effect. No arithmetic frequency selection, laboratory validation or independent audit. Manager handoff: the model has actual material backreaction but no global logarithmic carrier with nonzero conserved charge. Do not claim that this disproves all local logarithmic phases. Next test if useful: gapless material lambda=0 with a separately conserved boundary/topological cost, check whether the missing uniform I bound can be replaced by a time-growth bound and whether charge genuinely stays in the aperture, not another static cavity fit. No user notification warranted: model-specific obstruction in known class, no fundamental discovery.

## Executed JavaScript source
~~~javascript
function certificate(){
 const phi=(1+Math.sqrt(5))/2;let seed=551203;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const randomPhase=2*Math.PI*rng();
 const cases=[
 {name:"uniform material golden",ratio:phi,k:0,phase:0,bag:0,freeze:false},
 {name:"uniform material non-golden",ratio:1.4,k:0,phase:0,bag:0,freeze:false},
 {name:"spatial phase scramble",ratio:phi,k:0,phase:randomPhase,bag:0,freeze:false},
 {name:"matched vacuum mass power control",ratio:phi,k:.5,phase:0,bag:0,freeze:false},
 {name:"prepared depression",ratio:phi,k:0,phase:0,bag:.8,freeze:false},
 {name:"frozen uniform material",ratio:phi,k:0,phase:0,bag:0,freeze:true}
 ];
 function run(c,h){
  const n=Math.round(120/h),center=n/2,dt=h/10,steps=Math.round(30/dt),g=1.5,lam=1,ap=Math.round(8/h),lo=center-ap,hi=center+ap;
  const u=new Float64Array(3*(n+1)),v=new Float64Array(u.length),a=new Float64Array(u.length);
  const bump=(x,w)=>Math.abs(x)<w?Math.exp(1-1/(1-(x/w)**2)):0;
  for(let i=0;i<=n;i++){let x=(i-center)*h,j=i*3,f=2*bump(x,4),p=c.phase*Math.sin(1.3*x),w=.8*c.ratio;
   u[j]=f*Math.cos(p);u[j+1]=f*Math.sin(p);u[j+2]=1-c.bag*bump(x,4);
   v[j]=-w*u[j+1];v[j+1]=w*u[j];
  }
  function accel(){
   for(let i=1;i<n;i++){let j=3*i,x=u[j],y=u[j+1],z=u[j+2],d=z*z-1;
    for(let k=0;k<2;k++)a[j+k]=(u[j+k+3]-2*u[j+k]+u[j+k-3])/h**2-g*g*z*z*u[j+k];
    a[j+2]=c.freeze?0:(u[j+5]-2*z+u[j-1])/h**2-g*g*z*(x*x+y*y)-lam*z*d-2*lam*c.k*z*d**3;
   }
  }
  function measure(){
   let E=0,Ec=0,Q=0,I=0,EA=0,QA=0,work=0,minChi=1,edge=0,F=0;
   for(let i=0;i<=n;i++){let j=3*i,x=u[j],y=u[j+1],z=u[j+2],d=z*z-1,s=x*x+y*y,weight=(i===0||i===n)?.5:1;
    let ec=h*weight*(v[j+2]**2/2+lam/4*(d*d+c.k*d**4));
    let en=ec+h*weight*(v[j]**2+v[j+1]**2+g*g*z*z*s)/2;
    let q=h*weight*(x*v[j+1]-y*v[j]);Q+=q;I+=h*weight*s;
    work-=h*weight*g*g*z*v[j+2]*s;
    E+=en;Ec+=ec;
    if(i>=lo&&i<=hi){EA+=en;QA+=q}
    if(i>0){let e=0;for(let k=0;k<3;k++)e+=(u[j+k]-u[j+k-3])**2/(2*h);
      E+=e;Ec+=(z-u[j-1])**2/(2*h);
      EA+=e*((i>=lo&&i<=hi? .5:0)+(i-1>=lo&&i-1<=hi?.5:0));
      if(i===lo||i===hi+1){let flux=0;for(let k=0;k<3;k++)flux-=(u[j+k]-u[j+k-3])*(v[j+k]+v[j+k-3])/(2*h);F+=(i===lo?-1:1)*flux}
    }
    minChi=Math.min(minChi,Math.abs(z));if(i<5||i>n-5)edge=Math.max(edge,Math.hypot(x,y,z-1));
   }
   return {E,Ec,Q,I,EA,QA,work,F,minChi,edge};
  }
  accel();const init=measure();let old=init,maxE=0,maxQ=0,maxWork=0,maxFlux=0,W=0,R=0,minChi=init.minChi,maxI=init.I,edge=0,minRate=Infinity,tail=[];
  const AA=8*init.E/g**2,BB=64*init.E*Math.sqrt(2*init.E)/(9*lam),Ibound=((BB+Math.sqrt(BB*BB+4*AA))/2)**2;
  for(let s=1;s<=steps;s++){
   for(let j=3;j<3*n;j++){v[j]+=dt*a[j]/2;u[j]+=dt*v[j]}
   accel();for(let j=3;j<3*n;j++)v[j]+=dt*a[j]/2;
   let m=measure();W+=dt*(old.work+m.work)/2;R+=dt*(old.F+m.F)/2;
   maxE=Math.max(maxE,Math.abs(m.E/init.E-1));maxQ=Math.max(maxQ,Math.abs(m.Q/init.Q-1));
   maxWork=Math.max(maxWork,Math.abs(m.Ec-init.Ec-W)/init.E);
   maxFlux=Math.max(maxFlux,Math.abs(m.EA-init.EA+R)/init.E);
   minChi=Math.min(minChi,m.minChi);maxI=Math.max(maxI,m.I);minRate=Math.min(minRate,m.Q/m.I);edge=Math.max(edge,m.edge);old=m;
   if(Math.abs(s*dt-Math.round(s*dt))<1e-8&&s*dt>=20)tail.push([s*dt,m.QA/init.Q,m.Q/m.I]);
  }
  if(!(maxE<.002&&maxQ<1e-9&&maxWork<.01&&maxFlux<.01&&edge<1e-8&&maxI<Ibound&&minRate>init.Q/Ibound*.999))throw Error(JSON.stringify({case:c.name,h,maxE,maxQ,maxWork,maxFlux,edge,maxI,Ibound,minRate}));
  return {name:c.name,h,E:init.E,Q:init.Q,EoverQ:init.E/init.Q,maxE,maxQ,maxWork,maxFlux,minChi,maxI,Ibound,minRate,finalChargeFraction:old.QA/init.Q,finalEnergyFraction:old.EA/init.E,netMaterialWork:W/init.E,edge,tail};
 }
 let rows=[];for(let c of cases)for(let h of [.1,.05])rows.push(run(c,h));
 let ref=[];for(let i=0;i<rows.length;i+=2)ref.push({name:rows[i].name,chargeDifference:Math.abs(rows[i].finalChargeFraction-rows[i+1].finalChargeFraction),energyDifference:Math.abs(rows[i].finalEnergyFraction-rows[i+1].finalEnergyFraction)});
 return {rows,ref,randomPhase};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

## Actual receipt
~~~json
{
  "rows": [
    {
      "name": "uniform material golden",
      "h": 0.1,
      "E": 32.393578387951294,
      "Q": 20.366637813530044,
      "EoverQ": 1.5905216503841133,
      "maxE": 0.0001204729822039674,
      "maxQ": 3.1086244689504383e-15,
      "maxWork": 0.00025583176258644666,
      "maxFlux": 0.00023426325549616398,
      "minChi": 4.324086448712766e-8,
      "maxI": 217.74979830210603,
      "Ibound": 3438039.008538383,
      "minRate": 0.09353229243993783,
      "finalChargeFraction": 0.9793851332943302,
      "finalEnergyFraction": 0.2231197270805386,
      "netMaterialWork": 0.7218234257186852,
      "edge": 2.651996352229801e-196,
      "tail": [
        [
          20,
          0.6986870673366964,
          0.16388267789982464
        ],
        [
          21,
          0.6987296227054194,
          0.14361740850868876
        ],
        [
          22,
          0.7072399552973295,
          0.12757100577290556
        ],
        [
          23,
          0.723477111365008,
          0.11580608743636508
        ],
        [
          24,
          0.7450971531225029,
          0.10644295547024409
        ],
        [
          25,
          0.7696943062272671,
          0.09976528881915803
        ],
        [
          26,
          0.7964897514310787,
          0.09540252429678288
        ],
        [
          27,
          0.8282073296478457,
          0.09358892781188473
        ],
        [
          28,
          0.8698964978979026,
          0.09423027522816411
        ],
        [
          29,
          0.9222684004903622,
          0.097569431474523
        ],
        [
          30,
          0.9793851332943302,
          0.10383202142122899
        ]
      ]
    },
    {
      "name": "uniform material golden",
      "h": 0.05,
      "E": 32.39513001229519,
      "Q": 20.36663781346936,
      "EoverQ": 1.5905978349981191,
      "maxE": 0.000030127981763272693,
      "maxQ": 3.552713678800501e-15,
      "maxWork": 0.00006218222311169142,
      "maxFlux": 0.000058851753744545094,
      "minChi": 1.6239027931380656e-8,
      "maxI": 213.47158445553572,
      "Ibound": 3438533.047405265,
      "minRate": 0.09540678617912986,
      "finalChargeFraction": 0.9385593552677448,
      "finalEnergyFraction": 0.2102066580602724,
      "netMaterialWork": 0.720419754339574,
      "edge": 0,
      "tail": [
        [
          20,
          0.6781286255583056,
          0.16654857165371323
        ],
        [
          21,
          0.6746234955058183,
          0.14690033345442108
        ],
        [
          22,
          0.6792430074592075,
          0.1306994752016071
        ],
        [
          23,
          0.6915475681389499,
          0.11870332917199138
        ],
        [
          24,
          0.7094155969377707,
          0.10932030181242429
        ],
        [
          25,
          0.7304843129169868,
          0.1023624744346908
        ],
        [
          26,
          0.7535790211118036,
          0.097767846061187
        ],
        [
          27,
          0.7805705411272085,
          0.09555297238622132
        ],
        [
          28,
          0.8175017173643077,
          0.09586675749335051
        ],
        [
          29,
          0.8707189481551807,
          0.09868864172311435
        ],
        [
          30,
          0.9385593552677448,
          0.10444394238023806
        ]
      ]
    },
    {
      "name": "uniform material non-golden",
      "h": 0.1,
      "E": 29.080436634182306,
      "Q": 17.622184167448566,
      "EoverQ": 1.6502174961886535,
      "maxE": 0.00010078875411034804,
      "maxQ": 3.1086244689504383e-15,
      "maxWork": 0.0002303327098408156,
      "maxFlux": 0.00019607452390907673,
      "minChi": 5.019060726188171e-8,
      "maxI": 160.10836350435824,
      "Ibound": 2487389.5221686293,
      "minRate": 0.11006410771895053,
      "finalChargeFraction": 1.0068263355833775,
      "finalEnergyFraction": 0.2751443589689755,
      "netMaterialWork": 0.682306599479594,
      "edge": 2.651464805190826e-196,
      "tail": [
        [
          20,
          0.69452516245225,
          0.14729454330388433
        ],
        [
          21,
          0.6787709130702209,
          0.13441071548571432
        ],
        [
          22,
          0.6676108869251186,
          0.12429695721427143
        ],
        [
          23,
          0.6657633870239601,
          0.11732471951489992
        ],
        [
          24,
          0.679369848279959,
          0.11266095386797242
        ],
        [
          25,
          0.7136147354017158,
          0.11032320410798616
        ],
        [
          26,
          0.769338423477549,
          0.11049390222073194
        ],
        [
          27,
          0.8414759138725846,
          0.11399315238154412
        ],
        [
          28,
          0.9191100501314642,
          0.12167714436698453
        ],
        [
          29,
          0.981464049568757,
          0.13394839230272765
        ],
        [
          30,
          1.0068263355833775,
          0.1508065630398848
        ]
      ]
    },
    {
      "name": "uniform material non-golden",
      "h": 0.05,
      "E": 29.08198825853608,
      "Q": 17.622184167396064,
      "EoverQ": 1.650305545684997,
      "maxE": 0.000025201112189954245,
      "maxQ": 5.218048215738236e-15,
      "maxWork": 0.000055564804527714074,
      "maxFlux": 0.00004919363191729595,
      "minChi": 1.4054842428475392e-7,
      "maxI": 156.25914966773033,
      "Ibound": 2487787.6750114746,
      "minRate": 0.11277537478520716,
      "finalChargeFraction": 1.003812011147724,
      "finalEnergyFraction": 0.2671717668493764,
      "netMaterialWork": 0.6844649121432415,
      "edge": 0,
      "tail": [
        [
          20,
          0.6757683180369507,
          0.14837604950947592
        ],
        [
          21,
          0.6572048781777335,
          0.13606436053675738
        ],
        [
          22,
          0.6433131250314876,
          0.1264118755404913
        ],
        [
          23,
          0.6389853094800253,
          0.11967793911482687
        ],
        [
          24,
          0.6502487511508394,
          0.11525841312632601
        ],
        [
          25,
          0.6819515373267455,
          0.1130067116712352
        ],
        [
          26,
          0.7346924038734712,
          0.11326239966411218
        ],
        [
          27,
          0.8039809256022374,
          0.11686122438326478
        ],
        [
          28,
          0.8825369175881391,
          0.12481487024150066
        ],
        [
          29,
          0.9573244342160003,
          0.13768311618318418
        ],
        [
          30,
          1.003812011147724,
          0.1554758994761665
        ]
      ]
    },
    {
      "name": "spatial phase scramble",
      "h": 0.1,
      "E": 218.49477343230117,
      "Q": 20.366637813530044,
      "EoverQ": 10.72807281362611,
      "maxE": 0.0007914629503411597,
      "maxQ": 2.9976021664879227e-15,
      "maxWork": 0.0000828269996770158,
      "maxFlux": 0.0008536803012962977,
      "minChi": 0.00000128772191282725,
      "maxI": 17.441265147615177,
      "Ibound": 1054942339.1234882,
      "minRate": 1.1677270909624835,
      "finalChargeFraction": -0.0019183234323422221,
      "finalEnergyFraction": 0.0008292931248838105,
      "netMaterialWork": 0.1489550629945065,
      "edge": 2.6479728951746135e-196,
      "tail": [
        [
          20,
          -0.0047835366800830495,
          1.1831861578481617
        ],
        [
          21,
          -0.003953314210588671,
          1.2228084528488525
        ],
        [
          22,
          -0.0035277886281891466,
          1.2637929839263946
        ],
        [
          23,
          -0.0031059112024975797,
          1.2933761829853474
        ],
        [
          24,
          -0.0028097472918354317,
          1.3211219462614665
        ],
        [
          25,
          -0.002615633025358533,
          1.3717890060063136
        ],
        [
          26,
          -0.002431085641590811,
          1.4388392863527377
        ],
        [
          27,
          -0.0022895427006406938,
          1.4978201599056957
        ],
        [
          28,
          -0.002144515886217258,
          1.5513843120160562
        ],
        [
          29,
          -0.002052862094466508,
          1.6088600834321145
        ],
        [
          30,
          -0.0019183234323422221,
          1.6804933954649892
        ]
      ]
    },
    {
      "name": "spatial phase scramble",
      "h": 0.05,
      "E": 223.17576968623868,
      "Q": 20.36663781346936,
      "EoverQ": 10.957909289212314,
      "maxE": 0.00020414917537825428,
      "maxQ": 3.774758283725532e-15,
      "maxWork": 0.000035442846318338825,
      "maxFlux": 0.00022241992245082388,
      "minChi": 4.5858564369667936e-8,
      "maxI": 22.769969041054104,
      "Ibound": 1124207974.3641393,
      "minRate": 0.89445171298865,
      "finalChargeFraction": -0.0018918658368470317,
      "finalEnergyFraction": 0.0005972838172451728,
      "netMaterialWork": 0.15757933859296933,
      "edge": 0,
      "tail": [
        [
          20,
          -0.004863212939661016,
          1.18006393960729
        ],
        [
          21,
          -0.004819109261353512,
          1.1208008069826547
        ],
        [
          22,
          -0.004899374028042291,
          1.0527334093071086
        ],
        [
          23,
          -0.005054635380819515,
          1.009318966039683
        ],
        [
          24,
          -0.003748550892146322,
          0.9895729521526312
        ],
        [
          25,
          -0.003060998023158229,
          0.9652979863289737
        ],
        [
          26,
          -0.00219561611213163,
          0.9345089445749567
        ],
        [
          27,
          -0.0019467685977620072,
          0.9098715441350321
        ],
        [
          28,
          -0.0019194763449945503,
          0.900555773957694
        ],
        [
          29,
          -0.0018823883103028687,
          0.8967261286464395
        ],
        [
          30,
          -0.0018918658368470317,
          0.894841024331802
        ]
      ]
    },
    {
      "name": "matched vacuum mass power control",
      "h": 0.1,
      "E": 32.393578387951294,
      "Q": 20.366637813530044,
      "EoverQ": 1.5905216503841133,
      "maxE": 0.00011503656234912452,
      "maxQ": 3.1086244689504383e-15,
      "maxWork": 0.00024120937789263018,
      "maxFlux": 0.00022291233116609994,
      "minChi": 2.97790028046252e-7,
      "maxI": 163.75394067355728,
      "Ibound": 3438039.008538383,
      "minRate": 0.1243734210594103,
      "finalChargeFraction": 1.0193740047125366,
      "finalEnergyFraction": 0.40591927881164336,
      "netMaterialWork": 0.5802451771750594,
      "edge": 2.651996352229795e-196,
      "tail": [
        [
          20,
          0.891137008479533,
          0.17071661911616456
        ],
        [
          21,
          0.9195471460970176,
          0.15070930028471477
        ],
        [
          22,
          0.9578855611299517,
          0.13637766439196627
        ],
        [
          23,
          1.0012921935666859,
          0.12716692077398095
        ],
        [
          24,
          1.0244306589636405,
          0.12438619307931754
        ],
        [
          25,
          1.021147950910094,
          0.12790999958423005
        ],
        [
          26,
          1.0195732806755773,
          0.13879951788901468
        ],
        [
          27,
          1.0195687484768994,
          0.156936060072708
        ],
        [
          28,
          1.0194635231278268,
          0.18368404903656183
        ],
        [
          29,
          1.0194168777223358,
          0.2226516875933521
        ],
        [
          30,
          1.0193740047125366,
          0.2897785080610559
        ]
      ]
    },
    {
      "name": "matched vacuum mass power control",
      "h": 0.05,
      "E": 32.39513001229519,
      "Q": 20.36663781346936,
      "EoverQ": 1.5905978349981191,
      "maxE": 0.000028767542545327096,
      "maxQ": 5.10702591327572e-15,
      "maxWork": 0.000060146554234273394,
      "maxFlux": 0.00005645258876059829,
      "minChi": 3.7619522871672195e-7,
      "maxI": 159.41044636908947,
      "Ibound": 3438533.047405265,
      "minRate": 0.12776225321089477,
      "finalChargeFraction": 1.0187635178459549,
      "finalEnergyFraction": 0.4081437707355477,
      "netMaterialWork": 0.5779149589521021,
      "edge": 0,
      "tail": [
        [
          20,
          0.8697268058507363,
          0.17546289425729
        ],
        [
          21,
          0.8961462543782199,
          0.15532779617177742
        ],
        [
          22,
          0.9368150561761679,
          0.1406471258878943
        ],
        [
          23,
          0.9892051777389063,
          0.13097876434039307
        ],
        [
          24,
          1.0236167876660742,
          0.12776231366601115
        ],
        [
          25,
          1.0215474272242075,
          0.1309264005731181
        ],
        [
          26,
          1.01888146035479,
          0.1413656123670307
        ],
        [
          27,
          1.0189235430666648,
          0.1588861576065692
        ],
        [
          28,
          1.0188375486687662,
          0.18414460976454194
        ],
        [
          29,
          1.0187809182076948,
          0.2193430057748502
        ],
        [
          30,
          1.0187635178459549,
          0.27732036678853417
        ]
      ]
    },
    {
      "name": "prepared depression",
      "h": 0.1,
      "E": 17.939440123129092,
      "Q": 20.366637813530044,
      "EoverQ": 0.8808248218177422,
      "maxE": 0.00006602357708307416,
      "maxQ": 3.6637359812630166e-15,
      "maxWork": 0.0001985057746076122,
      "maxFlux": 0.00020573666705131296,
      "minChi": 2.9032263554741415e-7,
      "maxI": 291.6097281617129,
      "Ibound": 584018.2912199384,
      "minRate": 0.06984210692119185,
      "finalChargeFraction": 0.32875886533632565,
      "finalEnergyFraction": 0.2546551647480543,
      "netMaterialWork": 0.7415085100748521,
      "edge": 2.652115880239144e-196,
      "tail": [
        [
          20,
          0.3722605025387644,
          0.1504071927867086
        ],
        [
          21,
          0.365429749824161,
          0.16605575115100796
        ],
        [
          22,
          0.35903721826409096,
          0.18016678716082946
        ],
        [
          23,
          0.3528309355595842,
          0.19043219313931625
        ],
        [
          24,
          0.3468150699834806,
          0.19435227960057594
        ],
        [
          25,
          0.3411743372233122,
          0.19010564925241005
        ],
        [
          26,
          0.3362120714411765,
          0.17774526471106936
        ],
        [
          27,
          0.3322602497783349,
          0.15966881545637351
        ],
        [
          28,
          0.3295951975634067,
          0.1394614368841155
        ],
        [
          29,
          0.3284008534443949,
          0.1200725457035204
        ],
        [
          30,
          0.32875886533632565,
          0.10304797447286188
        ]
      ]
    },
    {
      "name": "prepared depression",
      "h": 0.05,
      "E": 17.941240007335054,
      "Q": 20.36663781346936,
      "EoverQ": 0.8809131959654979,
      "maxE": 0.00001692669230213273,
      "maxQ": 4.6629367034256575e-15,
      "maxWork": 0.00005488879501233074,
      "maxFlux": 0.000051699351928381295,
      "minChi": 1.567761769060219e-8,
      "maxI": 293.32381640538966,
      "Ibound": 584194.0688940864,
      "minRate": 0.06943397253948706,
      "finalChargeFraction": 0.32029107982026395,
      "finalEnergyFraction": 0.25233901363814837,
      "netMaterialWork": 0.745127190433589,
      "edge": 0,
      "tail": [
        [
          20,
          0.3663536564001676,
          0.1424744282398535
        ],
        [
          21,
          0.359198620491932,
          0.15683089203687983
        ],
        [
          22,
          0.352519749909949,
          0.17024436075992708
        ],
        [
          23,
          0.3460837571101673,
          0.1808684962962727
        ],
        [
          24,
          0.3398726184395733,
          0.18650337032612954
        ],
        [
          25,
          0.3340558917087025,
          0.18519736589491803
        ],
        [
          26,
          0.32891317835061473,
          0.17631707250489104
        ],
        [
          27,
          0.3247505423663335,
          0.16132147372566039
        ],
        [
          28,
          0.32182733804256614,
          0.14318878909689564
        ],
        [
          29,
          0.3203163294519871,
          0.12482371933029815
        ],
        [
          30,
          0.32029107982026395,
          0.10805109769871277
        ]
      ]
    },
    {
      "name": "frozen uniform material",
      "h": 0.1,
      "E": 32.393578387951294,
      "Q": 20.366637813530044,
      "EoverQ": 1.5905216503841133,
      "maxE": 0.000011762645940049943,
      "maxQ": 2.6645352591003757e-15,
      "maxWork": 0,
      "maxFlux": 0.000020409463183929332,
      "minChi": 1,
      "maxI": 15.734093006650507,
      "Ibound": 3438039.008538383,
      "minRate": 1.2945264021500453,
      "finalChargeFraction": 0.6833691680648434,
      "finalEnergyFraction": 0.6603607214083014,
      "netMaterialWork": 0,
      "edge": 2.6519962768375165e-196,
      "tail": [
        [
          20,
          0.8886638806037542,
          1.5801141767241946
        ],
        [
          21,
          0.8672647310737375,
          1.465458062802374
        ],
        [
          22,
          0.8456925381009314,
          1.6015258799780898
        ],
        [
          23,
          0.8236439730221129,
          1.4505544643569528
        ],
        [
          24,
          0.8021558654362106,
          1.6157642563530155
        ],
        [
          25,
          0.780669063171588,
          1.4422725672044503
        ],
        [
          26,
          0.7600627386719605,
          1.6220656945007126
        ],
        [
          27,
          0.739712464410538,
          1.4404778355853105
        ],
        [
          28,
          0.7203498940497353,
          1.6203874530058764
        ],
        [
          29,
          0.7013667177614161,
          1.4448054207981602
        ],
        [
          30,
          0.6833691680648434,
          1.6114144427524162
        ]
      ]
    },
    {
      "name": "frozen uniform material",
      "h": 0.05,
      "E": 32.39513001229519,
      "Q": 20.36663781346936,
      "EoverQ": 1.5905978349981191,
      "maxE": 0.000002946436635342664,
      "maxQ": 3.9968028886505635e-15,
      "maxWork": 0,
      "maxFlux": 0.000005128840957690806,
      "minChi": 1,
      "maxI": 15.734093006603638,
      "Ibound": 3438533.047405265,
      "minRate": 1.2944520025267436,
      "finalChargeFraction": 0.6815861804316765,
      "finalEnergyFraction": 0.6585781496062028,
      "netMaterialWork": 0,
      "edge": 0,
      "tail": [
        [
          20,
          0.8870862698085723,
          1.5802087231284931
        ],
        [
          21,
          0.8655819466976261,
          1.4654505480050102
        ],
        [
          22,
          0.843948742471014,
          1.6016178246342279
        ],
        [
          23,
          0.8218492439594237,
          1.4505532880373724
        ],
        [
          24,
          0.8003385922252386,
          1.6158478655986401
        ],
        [
          25,
          0.7788349329769526,
          1.4422810590168287
        ],
        [
          26,
          0.758228207912853,
          1.6221358030775945
        ],
        [
          27,
          0.7378825974704164,
          1.4404987879964763
        ],
        [
          28,
          0.7185312043374324,
          1.620440262213761
        ],
        [
          29,
          0.6995645564656897,
          1.4448409397630169
        ],
        [
          30,
          0.6815861804316765,
          1.611448082548651
        ]
      ]
    }
  ],
  "ref": [
    {
      "name": "uniform material golden",
      "chargeDifference": 0.04082577802658538,
      "energyDifference": 0.012913069020266205
    },
    {
      "name": "uniform material non-golden",
      "chargeDifference": 0.003014324435653526,
      "energyDifference": 0.007972592119599109
    },
    {
      "name": "spatial phase scramble",
      "chargeDifference": 0.000026457595495190398,
      "energyDifference": 0.0002320093076386377
    },
    {
      "name": "matched vacuum mass power control",
      "chargeDifference": 0.0006104868665817165,
      "energyDifference": 0.002224491923904337
    },
    {
      "name": "prepared depression",
      "chargeDifference": 0.008467785516061699,
      "energyDifference": 0.0023161511099059062
    },
    {
      "name": "frozen uniform material",
      "chargeDifference": 0.001782987633166866,
      "energyDifference": 0.0017825718020986203
    }
  ],
  "randomPhase": 5.379213780131314
}
~~~
All embedded assertions completed in local JavaScript execution; no CI or independent replay claimed. Refinement differences are reported, not a continuum convergence certificate.
