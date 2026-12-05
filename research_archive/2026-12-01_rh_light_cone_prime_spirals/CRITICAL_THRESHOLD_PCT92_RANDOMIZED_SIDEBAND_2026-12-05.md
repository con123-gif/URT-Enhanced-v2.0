# PCT92 — randomized dressed-mode recoil discriminator
2026-12-05. REVIEW / finite model only, physical identification pending. P1/G1 open. Manager handoff: audit and retire this particular mechanism as a candidate unique arithmetic spectrum if generic sideband predictions account for measurements. No universal RH claim.

Preflight: AGENTS.md, RESEARCH_STATE (91e1c96f), RESEARCH_LOG (4fccb595), RESEARCH_PROTOCOL (ca67d897), CONTINUITY_PROTOCOL (61459cfd), BOARD (0c85c53e, first 100 lines), PCT91 commit af0712664091f8ff7a0344c039b3ffe1b06de3be (actual code and result). PCT91 verified dressed bound modes and one recoil sideband; PCT90 identified coupling transients; prior results remain intact. Latest CI summary 5993f604 run 47528385918 PASS predates this note. Full auxiliary archive, registry and later board entries not exhaustively inspected. No Cathedral or shared board edits.

Hypothesis: if the recoil mechanism selects a fundamental spectrum, varying generic material frequencies should not simply move the emitted frequency with the ordinary mixing combination. Use the PCT91 reciprocal ring/contact/lead model, fixed lead edge 1.6, fixed initial amplitude .08, 16 randomly perturbed sorted material spectra (seed 921205), 5 generic power-law spectra, three locked controls and three timestep refinements. No arithmetic frequency or RH in dynamics. In dimensionless units, leading torque is proportional to the product of bright and dark oscillations; angle O(A²) and cubic source contains |2 omega_dark - omega_bright|. Other cubic lines (omega_dark, omega_bright, 2 omega_bright ± omega_dark, 2 omega_dark + omega_bright) are above band when both prepared modes exceed band edge and bright is highest. Finite-time transients and secular angle terms can contribute. Predict eligible cases away from band edge and zero by 3 Fourier bins, before scoring; compare measured positive signed late bond-current cross-spectrum peak within 2 bins and all mismatched eligible predictions. This cross-spectrum is the real part of force times conjugate velocity with a shared Hann window; not a full asymptotic scattering measure. Integrate time-domain flux and compare to stored energy beyond cut. Conservation thresholds are explicit in code. No fit. Random and power-law profiles are investigator-selected null controls, not Cathedral operators. Only finite numerical test, no laboratory validation, no independent CI replay; near-edge, small difference, finite preparation and finite duration limitations. The mismatched predictions are correlated descriptive controls, not a calibrated p-value. Initial JS syntax failure corrected before execution.

## Executed JS (V8)
```javascript
function experiment(){
 const L=320,K=.7,n=4,T=240,edge=1.6,cut=32,k=.25*edge/2,mu=.25/(edge/2);
 let seed=921205;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const profiles=[];
 for(let i=0;i<16;i++){let w=[.8,1.7,2.9,4.5].map(v=>v*(.75+.5*rand())).sort((a,b)=>a-b);profiles.push({name:"random"+i,w})}
 for(let a of [1.1,1.25,1.5,1.7,1.9])profiles.push({name:"power"+a,w:[1,2,3,4].map(j=>.8*j**a)});
 function run(w,mobile=true,dt=.02,A=.08){
  let q=new Float64Array(8),p=new Float64Array(8),x=new Float64Array(L),v=new Float64Array(L),aq=new Float64Array(8),ax=new Float64Array(L),b=new Float64Array(8),theta=0,om=0,y=0,z=0,at=0,ay=0;
  const rOf=l=>{let h=2-l*mu/k;return 2/(h-Math.sqrt(h*h-4))};
  const root=l=>(l-.8-k*(1-rOf(l)))*(1/K+w.reduce((a,wi)=>a+2/(wi*wi-l),0))-1;
  let lo=Math.max(...w.map(w=>w*w),edge*edge)+1e-8,hi=lo+40;
  if(!(root(lo)<0&&root(hi)>0))throw Error("bracket");
  for(let j=0;j<80;j++){let m=(lo+hi)/2;if(root(m)>0)hi=m;else lo=m}
  let l=(lo+hi)/2,wb=Math.sqrt(l),r=rOf(l),F=l-.8-k*(1-r),norm=1+mu*r*r/(1-r*r);
  for(let j=0;j<n;j++){q[j]=F*Math.SQRT2/(w[j]*w[j]-l);norm+=q[j]*q[j]}
  let a=A/(wb*Math.sqrt(norm));y=a;for(let j=0;j<n;j++)q[j]*=a;for(let j=0;j<L;j++)x[j]=a*r**(j+1);
  q[6]=A/w[2];
  function accel(){let U=0,d=0;for(let j=0;j<n;j++){let t=(j+1)*theta;b[j]=Math.SQRT2*Math.cos(t);b[j+n]=Math.SQRT2*Math.sin(t);U+=q[j]*b[j]+q[j+n]*b[j+n];d+=(j+1)*(-q[j]*b[j+n]+q[j+n]*b[j]);}let f=K*(y-U);for(let i=0;i<8;i++)aq[i]=-(w[i%4]**2)*q[i]+f*b[i];at=mobile?f*d:0;ay=-.8*y-f+k*(x[0]-y);ax[0]=k*(y-2*x[0]+x[1])/mu;for(let i=1;i<L-1;i++)ax[i]=k*(x[i-1]-2*x[i]+x[i+1])/mu;ax[L-1]=k*(x[L-2]-x[L-1])/mu;}
  function ledger(){let E=(om*om+z*z+.8*y*y)/2,U=0,J=om,far=0;for(let j=0;j<n;j++)J+=(j+1)*(q[j]*p[j+n]-q[j+n]*p[j]);for(let i=0;i<8;i++){E+=(p[i]**2+w[i%4]**2*q[i]**2)/2;U+=q[i]*b[i]}E+=K*(y-U)**2/2+k*(x[0]-y)**2/2;for(let j=0;j<L;j++){let ek=mu*v[j]**2/2,h=j?k*(x[j]-x[j-1])**2/2:0;E+=ek+h;if(j>=cut)far+=ek;if(j>cut)far+=h;if(j===cut)far+=h/2}return{E,J,far}}
  accel();let res=Math.abs(ay+l*y);for(let j=0;j<n;j++)res=Math.max(res,Math.abs(aq[j]+l*q[j]));for(let j=0;j<L;j++)res=Math.max(res,Math.abs(ax[j]+l*x[j]));
  let init=ledger(),err=0,je=0,flux=0,tail=0,sf=[],sv=[],sampleEvery=Math.round(.08/dt);
  for(let t=0;t<Math.round(T/dt);t++){let old=x[cut-1]-x[cut];for(let i=0;i<8;i++){p[i]+=.5*dt*aq[i];q[i]+=dt*p[i]}for(let i=0;i<L;i++){v[i]+=.5*dt*ax[i];x[i]+=dt*v[i]}let force=k*(old+x[cut-1]-x[cut])/2,vel=(v[cut-1]+v[cut])/2;flux+=dt*force*vel/init.E;if(t%sampleEvery===0&&t*dt>=T/2){sf.push(force);sv.push(vel)}
   om+=.5*dt*at;theta+=dt*om;z+=.5*dt*ay;y+=dt*z;accel();for(let i=0;i<8;i++)p[i]+=.5*dt*aq[i];for(let i=0;i<L;i++)v[i]+=.5*dt*ax[i];om+=.5*dt*at;z+=.5*dt*ay;
   if(t%64===0||t===Math.round(T/dt)-1){let h=ledger();err=Math.max(err,Math.abs(h.E/init.E-1));je=Math.max(je,Math.abs(h.J));tail=Math.max(tail,(mu*v[L-1]**2+k*(x[L-1]-x[L-2])**2)/(2*init.E))}
  }
  let continuity=Math.abs(flux-(ledger().far-init.far)/init.E),span=sf.length*.08,df=2*Math.PI/span,peak={f:0,power:-Infinity};
  for(let j=1;j<=Math.floor(edge/df);j++){let f=j*df,fr=0,fi=0,vr=0,vi=0;for(let i=0;i<sf.length;i++){let h=.5-.5*Math.cos(2*Math.PI*i/(sf.length-1)),c=Math.cos(f*i*.08),s=Math.sin(f*i*.08);fr+=sf[i]*h*c;fi+=sf[i]*h*s;vr+=sv[i]*h*c;vi+=sv[i]*h*s}let power=(fr*vr+fi*vi)/sf.length**2;if(power>peak.power)peak={f,power}}
  if(res>1e-10||err>.01||(mobile&&je>1e-9)||tail>1e-8||continuity>1e-5||(!mobile&&Math.abs(flux)>1e-12))throw Error(JSON.stringify({res,err,je,tail,continuity,flux,w}));
  return {w,wb,pred:Math.abs(2*w[2]-wb),dark:w[2],edge,df,peak,flux,res,err,je,tail,continuity,dt,mobile,A};
 }
 const rows=profiles.map(p=>({name:p.name,...run(p.w)}));
 const locked=[profiles[0],profiles[16],profiles[20]].map(p=>({name:p.name,...run(p.w,false)}));
 const refined=[profiles[0],profiles[16],profiles[20]].map(p=>({name:p.name,...run(p.w,true,.01)}));
 const eligible=rows.filter(r=>r.dark>edge&&r.pred>3*r.df&&r.pred<edge-3*r.df);
 const blocked=rows.filter(r=>r.dark>edge&&r.pred>edge+3*r.df);
 const hits=eligible.filter(r=>Math.abs(r.peak.f-r.pred)<=2*r.df).length;
 let shuffleHits=0,shuffleN=0;for(const a of eligible)for(const b of eligible)if(a!==b){shuffleN++;if(Math.abs(a.peak.f-b.pred)<=2*a.df)shuffleHits++}
 return {seed:921205,rows,locked,refined,summary:{eligible:eligible.length,blocked:blocked.length,hits,shuffleHits,shuffleN,maxEnergy:Math.max(...[...rows,...locked,...refined].map(r=>r.err)),maxJ:Math.max(...[...rows,...refined].map(r=>r.je)),maxContinuity:Math.max(...[...rows,...locked,...refined].map(r=>r.continuity)),inBandFlux:eligible.map(r=>r.flux),blockedFlux:blocked.map(r=>r.flux)}};
}
console.log(JSON.stringify(experiment(),null,2));
```
## Numerical receipt
```json
{
  "seed": 921205,
  "rows": [
    {
      "name": "random0",
      "w": [
        0.7005206421017647,
        1.3094709616038016,
        2.9051540590124203,
        4.115756187646184
      ],
      "wb": 4.361371243529428,
      "pred": 1.4489368744954128,
      "dark": 2.9051540590124203,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.4660765716752366,
        "power": 6.803880130658834e-13
      },
      "flux": 1.4714641205689488e-7,
      "res": 5.551115123125783e-17,
      "err": 0.0013601479472652445,
      "je": 5.124549330888517e-18,
      "tail": 1.100878261509606e-179,
      "continuity": 1.5452257912098237e-11,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random1",
      "w": [
        0.7732257250696422,
        1.7944535620859823,
        3.3539164386456832,
        4.11569265491562
      ],
      "wb": 4.3805227556272595,
      "pred": 2.327310121664107,
      "dark": 3.3539164386456832,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.308996938995747,
        "power": 1.0169203295402253e-16
      },
      "flux": 1.8801169394810227e-9,
      "res": 5.551115123125783e-17,
      "err": 0.0015037137917411902,
      "je": 1.2265037076242269e-17,
      "tail": 5.2496331334928235e-180,
      "continuity": 1.6420922543889537e-13,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random2",
      "w": [
        0.7729024641215801,
        1.6331032198737374,
        2.367283834540285,
        3.672910441237036
      ],
      "wb": 3.9704606549696506,
      "pred": 0.7641070141109192,
      "dark": 2.367283834540285,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 0.7853981633974483,
        "power": 9.232702636832586e-15
      },
      "flux": 2.0848336918678002e-7,
      "res": 2.0816681711721685e-17,
      "err": 0.0010672896483040484,
      "je": 1.833995737395011e-17,
      "tail": 2.8218373394839134e-179,
      "continuity": 1.3533285576062337e-11,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random3",
      "w": [
        0.628151647374034,
        1.3074539625435135,
        3.1689502970082684,
        5.098075213667471
      ],
      "wb": 5.269027322323041,
      "pred": 1.068873271693496,
      "dark": 3.1689502970082684,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.0471975511965976,
        "power": 2.69990839978529e-12
      },
      "flux": 7.01335394181132e-7,
      "res": 2.7755575615628914e-17,
      "err": 0.0018810652097889236,
      "je": 4.5955772553282065e-18,
      "tail": 3.20867452212411e-180,
      "continuity": 4.033414906296203e-11,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random4",
      "w": [
        0.6535436064004898,
        2.0524757994222456,
        3.122943624225445,
        4.466502030438278
      ],
      "wb": 4.682803426594975,
      "pred": 1.5630838218559147,
      "dark": 3.122943624225445,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.5707963267948966,
        "power": 7.703544250574623e-13
      },
      "flux": 2.7609414266575865e-7,
      "res": 6.938893903907228e-18,
      "err": 0.0015101985356268388,
      "je": 1.0911478426529897e-17,
      "tail": 6.261945392648748e-180,
      "continuity": 3.258897790509499e-11,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random5",
      "w": [
        0.7241543490439654,
        1.5135728905326686,
        2.3306987264892087,
        4.0965641544316895
      ],
      "wb": 4.335635896284666,
      "pred": 0.3257615566937515,
      "dark": 2.3306987264892087,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 0.3141592653589793,
        "power": 4.1843061535628855e-14
      },
      "flux": 3.4620544731953016e-8,
      "res": 5.551115123125783e-17,
      "err": 0.0012043458170633015,
      "je": 1.0696332057927305e-17,
      "tail": 1.1094434800405614e-179,
      "continuity": 1.5708515308551854e-12,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random6",
      "w": [
        0.7520548172295094,
        1.9955367936636321,
        2.1871641936013475,
        3.60256475728238
      ],
      "wb": 3.9132188264208057,
      "pred": 0.46110956078188936,
      "dark": 2.1871641936013475,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 0.47123889803846897,
        "power": 3.2477424986791537e-13
      },
      "flux": 3.2834120701996597e-7,
      "res": 6.938893903907228e-18,
      "err": 0.001000321332202403,
      "je": 1.6285055443911178e-17,
      "tail": 2.436390415639311e-179,
      "continuity": 2.101096321906088e-11,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random7",
      "w": [
        0.646003269776702,
        1.4599860395654105,
        3.434223315375857,
        4.432227764104027
      ],
      "wb": 4.656408848139608,
      "pred": 2.2120377826121054,
      "dark": 3.434223315375857,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.5707963267948966,
        "power": 6.605512486349916e-18
      },
      "flux": 2.9003304746356787e-10,
      "res": 5.551115123125783e-17,
      "err": 0.0016218478233125388,
      "je": 1.2305694657710475e-17,
      "tail": 3.295379893189915e-180,
      "continuity": 1.9122747817971453e-14,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random8",
      "w": [
        0.8355907902121544,
        1.3908232852700166,
        3.462210805271752,
        4.861464088840876
      ],
      "wb": 5.049333569370798,
      "pred": 1.875088041172706,
      "dark": 3.462210805271752,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.5707963267948966,
        "power": 4.1539574731024737e-17
      },
      "flux": 2.522696631030509e-10,
      "res": 3.8163916471489756e-17,
      "err": 0.001807712640486625,
      "je": 8.105681788750027e-18,
      "tail": 2.3798542541220653e-180,
      "continuity": 1.7359761585187622e-14,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random9",
      "w": [
        0.9410899195820094,
        2.1097412955365145,
        3.12280647715088,
        3.4815695102442987
      ],
      "wb": 3.892359110405948,
      "pred": 2.353253843895812,
      "dark": 3.12280647715088,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.413716694115407,
        "power": 1.5863991862108214e-14
      },
      "flux": 1.888822667183112e-8,
      "res": 2.0816681711721685e-17,
      "err": 0.0012432222342058097,
      "je": 2.7484525072507537e-17,
      "tail": 1.5453338321803783e-179,
      "continuity": 1.946923847058116e-12,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random10",
      "w": [
        0.6702564142644406,
        1.3863090024213307,
        3.2290871251607314,
        5.026510438474361
      ],
      "wb": 5.201843731693519,
      "pred": 1.2563305186279434,
      "dark": 3.2290871251607314,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.2566370614359172,
        "power": 5.291630798412354e-13
      },
      "flux": 1.2687002904003117e-7,
      "res": 5.551115123125783e-17,
      "err": 0.0018728522835577133,
      "je": 6.927458959119295e-18,
      "tail": 3.1775354038779904e-180,
      "continuity": 9.825183181686316e-12,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random11",
      "w": [
        0.7233341287821532,
        1.3496688929735683,
        3.181017856742255,
        4.950453822326381
      ],
      "wb": 5.129785967940459,
      "pred": 1.2322497455440509,
      "dark": 3.181017856742255,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.2566370614359172,
        "power": 4.3411721009918216e-13
      },
      "flux": 1.4443153907124685e-7,
      "res": 4.85722573273506e-17,
      "err": 0.0018197366459992148,
      "je": 6.2655027108400596e-18,
      "tail": 3.611621742918133e-180,
      "continuity": 1.0740974117557732e-11,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random12",
      "w": [
        0.7875130236148835,
        1.7213769750553183,
        2.91716412876267,
        3.9781974470824935
      ],
      "wb": 4.2449672133659515,
      "pred": 1.5893610441593884,
      "dark": 2.91716412876267,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.5707963267948966,
        "power": 6.784180207996086e-14
      },
      "flux": 8.061026575232663e-8,
      "res": 5.551115123125783e-17,
      "err": 0.0013198035030552724,
      "je": 2.9867228753133884e-17,
      "tail": 1.314165312575342e-179,
      "continuity": 7.344334646781134e-12,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random13",
      "w": [
        0.6020902980118991,
        1.8014165712869725,
        2.5059057367732747,
        5.413656872988213
      ],
      "wb": 5.5683786643835536,
      "pred": 0.5565671908370042,
      "dark": 2.5059057367732747,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 0.5759586531581287,
        "power": 4.69941648218163e-16
      },
      "flux": 4.098871623596324e-9,
      "res": 3.8163916471489756e-17,
      "err": 0.0018594439881224334,
      "je": 7.861312783467161e-18,
      "tail": 2.866401718104647e-181,
      "continuity": 2.712594826889672e-13,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random14",
      "w": [
        0.9755846478044987,
        1.5519171911175362,
        2.751934007392265,
        4.804065264353994
      ],
      "wb": 4.9899036035055815,
      "pred": 0.5139644112789483,
      "dark": 2.751934007392265,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 0.5235987755982988,
        "power": 4.716129753824687e-14
      },
      "flux": 1.5631688292060908e-8,
      "res": 5.551115123125783e-17,
      "err": 0.0016102590017126328,
      "je": 8.192502665843593e-18,
      "tail": 5.7439354470814084e-180,
      "continuity": 4.3241478688464115e-13,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "random15",
      "w": [
        0.9360536482185126,
        1.6856097310199403,
        3.3063134438125417,
        4.620042359281797
      ],
      "wb": 4.824729955143993,
      "pred": 1.7878969324810905,
      "dark": 3.3063134438125417,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.308996938995747,
        "power": 1.1248203215240968e-15
      },
      "flux": 3.915314415849681e-9,
      "res": 5.551115123125783e-17,
      "err": 0.0017025652664620639,
      "je": 1.3564385617330366e-17,
      "tail": 3.944459611589615e-180,
      "continuity": 3.492851216955597e-13,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "power1.1",
      "w": [
        0.8,
        1.714837540058069,
        2.678695617681371,
        3.6758347359905126
      ],
      "wb": 3.9845868927655768,
      "pred": 1.3728043425971657,
      "dark": 2.678695617681371,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.361356816555577,
        "power": 9.757292605765692e-11
      },
      "flux": 0.00002210383064711482,
      "res": 2.7755575615628914e-17,
      "err": 0.001149354306752115,
      "je": 1.383713022634625e-17,
      "tail": 2.5209305221960643e-179,
      "continuity": 2.0398586837983674e-9,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "power1.25",
      "w": [
        0.8,
        1.9027313840043538,
        3.1585776310859823,
        4.525483399593905
      ],
      "wb": 4.73650434944403,
      "pred": 1.5806509127279345,
      "dark": 3.1585776310859823,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.5707963267948966,
        "power": 1.5001627185104351e-13
      },
      "flux": 8.450272574498446e-8,
      "res": 5.551115123125783e-17,
      "err": 0.001528668978868275,
      "je": 6.4678377061154306e-18,
      "tail": 5.598384030375088e-180,
      "continuity": 8.628775243540814e-12,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "power1.5",
      "w": [
        0.8,
        2.2627416997969525,
        4.156921938165306,
        6.4
      ],
      "wb": 6.52635839231209,
      "pred": 1.7874854840185224,
      "dark": 4.156921938165306,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.4660765716752366,
        "power": 1.6299819787114611e-15
      },
      "flux": 1.030309880430825e-9,
      "res": 1.734723475976807e-17,
      "err": 0.0029765159599195457,
      "je": 3.1598564097321674e-18,
      "tail": 3.3858660537565696e-181,
      "continuity": 1.1101918593424e-13,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "power1.7",
      "w": [
        0.8,
        2.599207668339954,
        5.178406271939024,
        8.444850628946524
      ],
      "wb": 8.534545539532438,
      "pred": 1.8222670043456102,
      "dark": 5.178406271939024,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.5184364492350666,
        "power": 5.232849370096954e-16
      },
      "flux": 9.23444575605397e-11,
      "res": 3.8163916471489756e-17,
      "err": 0.0049276507602861175,
      "je": 2.510711534780153e-18,
      "tail": 3.3357644721902495e-182,
      "continuity": 1.0429448144345577e-14,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "power1.9",
      "w": [
        0.8,
        2.9857055729177837,
        6.450900910853488,
        11.143047210190389
      ],
      "wb": 11.208666202469285,
      "pred": 1.6931356192376903,
      "dark": 6.450900910853488,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.5707963267948966,
        "power": 5.682402369178184e-17
      },
      "flux": 1.0784857619158537e-11,
      "res": 2.0816681711721685e-17,
      "err": 0.008326071482799291,
      "je": 3.688332176924946e-19,
      "tail": 3.3990007007793725e-183,
      "continuity": 1.29944347885105e-15,
      "dt": 0.02,
      "mobile": true,
      "A": 0.08
    }
  ],
  "locked": [
    {
      "name": "random0",
      "w": [
        0.7005206421017647,
        1.3094709616038016,
        2.9051540590124203,
        4.115756187646184
      ],
      "wb": 4.361371243529428,
      "pred": 1.4489368744954128,
      "dark": 2.9051540590124203,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 0.8377580409572781,
        "power": 1.3324762150350132e-36
      },
      "flux": 4.822906415883664e-31,
      "res": 5.551115123125783e-17,
      "err": 0.0013548424868254916,
      "je": 0.0012488324561697216,
      "tail": 1.6802996095290535e-203,
      "continuity": 2.223355908424128e-35,
      "dt": 0.02,
      "mobile": false,
      "A": 0.08
    },
    {
      "name": "power1.1",
      "w": [
        0.8,
        1.714837540058069,
        2.678695617681371,
        3.6758347359905126
      ],
      "wb": 3.9845868927655768,
      "pred": 1.3728043425971657,
      "dark": 2.678695617681371,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.308996938995747,
        "power": 1.7261875273547767e-36
      },
      "flux": 6.6981133775919845e-31,
      "res": 2.7755575615628914e-17,
      "err": 0.0011417121971281086,
      "je": 0.0018083110447347575,
      "tail": 1.313831077950633e-203,
      "continuity": 4.4688342638130413e-35,
      "dt": 0.02,
      "mobile": false,
      "A": 0.08
    },
    {
      "name": "power1.9",
      "w": [
        0.8,
        2.9857055729177837,
        6.450900910853488,
        11.143047210190389
      ],
      "wb": 11.208666202469285,
      "pred": 1.6931356192376903,
      "dark": 6.450900910853488,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.4660765716752366,
        "power": 2.5639425231727524e-39
      },
      "flux": 1.4104227815116453e-33,
      "res": 2.0816681711721685e-17,
      "err": 0.008326028954038556,
      "je": 0.0000514888970704749,
      "tail": 9.567631686978723e-207,
      "continuity": 8.691779795504851e-38,
      "dt": 0.02,
      "mobile": false,
      "A": 0.08
    }
  ],
  "refined": [
    {
      "name": "random0",
      "w": [
        0.7005206421017647,
        1.3094709616038016,
        2.9051540590124203,
        4.115756187646184
      ],
      "wb": 4.361371243529428,
      "pred": 1.4489368744954128,
      "dark": 2.9051540590124203,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.4660765716752366,
        "power": 6.90376812990029e-13
      },
      "flux": 1.47869799592164e-7,
      "res": 5.551115123125783e-17,
      "err": 0.0003431328011048729,
      "je": 1.3296723205998007e-17,
      "tail": 1.167569906771715e-179,
      "continuity": 3.883627717909637e-12,
      "dt": 0.01,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "power1.1",
      "w": [
        0.8,
        1.714837540058069,
        2.678695617681371,
        3.6758347359905126
      ],
      "wb": 3.9845868927655768,
      "pred": 1.3728043425971657,
      "dark": 2.678695617681371,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.361356816555577,
        "power": 9.65845446339008e-11
      },
      "flux": 0.000021947820474852252,
      "res": 2.7755575615628914e-17,
      "err": 0.00028776239698047323,
      "je": 2.5207700510287978e-17,
      "tail": 2.6740091310748174e-179,
      "continuity": 5.063269776832359e-10,
      "dt": 0.01,
      "mobile": true,
      "A": 0.08
    },
    {
      "name": "power1.9",
      "w": [
        0.8,
        2.9857055729177837,
        6.450900910853488,
        11.143047210190389
      ],
      "wb": 11.208666202469285,
      "pred": 1.6931356192376903,
      "dark": 6.450900910853488,
      "edge": 1.6,
      "df": 0.05235987755982988,
      "peak": {
        "f": 1.5707963267948966,
        "power": 4.777596233305189e-17
      },
      "flux": 9.128664807442325e-12,
      "res": 2.0816681711721685e-17,
      "err": 0.0020830186634889225,
      "je": 3.5826846690896735e-19,
      "tail": 3.590823543947616e-183,
      "continuity": 2.7470004662124514e-16,
      "dt": 0.01,
      "mobile": true,
      "A": 0.08
    }
  ],
  "summary": {
    "eligible": 9,
    "blocked": 7,
    "hits": 9,
    "shuffleHits": 7,
    "shuffleN": 72,
    "maxEnergy": 0.008326071482799291,
    "maxJ": 2.9867228753133884e-17,
    "maxContinuity": 2.0398586837983674e-9,
    "inBandFlux": [
      2.0848336918678002e-7,
      7.01335394181132e-7,
      3.4620544731953016e-8,
      3.2834120701996597e-7,
      1.2687002904003117e-7,
      1.4443153907124685e-7,
      4.098871623596324e-9,
      1.5631688292060908e-8,
      0.00002210383064711482
    ],
    "blockedFlux": [
      1.8801169394810227e-9,
      2.9003304746356787e-10,
      2.522696631030509e-10,
      1.888822667183112e-8,
      3.915314415849681e-9,
      1.030309880430825e-9,
      9.23444575605397e-11
    ]
  }
}
```
## Decision
9 of 9 eligible matched ordinary material mixing prediction; mismatched 7/72. 7 far-above-band cases. Compare flux distributions and refined cases above. This is a finite test of conventional frequency conversion, not a discovery of a fundamental law; retire this specific recoil-sideband mechanism from arithmetic-spectrum search if manager audit agrees, preserve physical mechanism and countercontrols. Next distinct threshold hypothesis: independently generated wave branching with flux conservation and scale-dependent return probability; inspect prior AS95 and related archives before execution to avoid duplication. No routine notification. Manager review requested via this note.
