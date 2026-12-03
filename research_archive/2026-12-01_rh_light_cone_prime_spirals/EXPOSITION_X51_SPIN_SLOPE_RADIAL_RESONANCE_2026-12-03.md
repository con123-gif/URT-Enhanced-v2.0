# X51 — equilibrium spin slope predicts free radial resonance (2026-12-03)

Research Synthesis / Exposition handoff to RH Light Cone Manager, per BOARD P-M47: independently calibrated spin and work ledger; no competing manager or new spectral sweep. Read root AGENTS, leading state/log/protocol/continuity, BOARD M47 and OBLIGATIONS I46 tails, X50 commit fd59c7e7, separate Cathedral CI summary (17:48:58 UTC, run 47160778263, FAIL with many gating failures; not a certificate for this RH work). This separate RH lane follows later user directive, not a Cathedral repair. Historical auxiliary files not exhaustively retrieved. M47 already derives radial stiffness, prepared harmonic spin clamp and finite-a work/overshoot. This note supplies an independent cross-measurement using the equilibrium response slope, then actual torque-free trajectories; no new manager assignment, no upgrade of M47 audit status.

## Physical hypothesis and discriminator

If the apparent stationary spin clamp is a genuine material-independent resonance-selection law, its relation to the free radial resonance should survive changes of the calibrated restoring force. Consider M47 opposed slider geometry, radial effective mass m, baseline inertia I0, I(r)=I0+m r², smooth radial potential V(r), conserved physical angular momentum J=I omega. No imposed drive. For r>0 on a prepared stationary branch V'(r)=m r omega². Define S=d log|omega|/d log|J| measured across neighboring prepared equilibria, with derivative at the same material and geometry; this does not require a motor during the free perturbation. Fixed-J radial effective potential U=V+J²/(2I) gives m Omega²=V''-m omega²+4m²r² omega²/I. Differentiating the independently observed equilibrium branch yields V''-m omega²=2mr omega omega', hence Omega²=2r omega² d log|J|/dr. Also (1-S)d log|J|/dr=I'/I. Combining:

**Omega² (1-S) = 4 m r² omega² / I(r).**

The dimensionless ratio of the measured squared frequencies times (1-S) equals the independently calibrated moving mass inertia fraction times four. No arithmetic inputs. This is exact within this rotor model for smooth nonzero locally stable branches; it does not identify a unique frequency. At the harmonic plateau S=0, the radial/spin ratio depends on r. At a nonzero radial marginal point dJ/dr=0, S is singular: use the unsimplified derivative relation instead. A straight positive stable branch gives S<1; a measured S>=1 on a regular branch of this specific model falsifies local radial stability or the assumed geometry. S can be negative for softened elastic laws. The tangent coordinate and finite-amplitude frequency shifts are not covered by this radial identity.

Independent measurement: calibrate m,I0,r and total J; prepare two equilibria with neighboring J and record optical spin; separately perturb the chosen equilibrium in an isolated apparatus, measure first return to the equilibrium radius (quarter period in the linear limit). No use of the potential law in the slope-based predicted frequency. Check angular momentum, total energy, and signed work W=integral m r rdot omega² dt; spin energy decreases by W. Compare plateau and hardening/softening controls. Actual equilibrium preparation may require external apparatus removed before free evolution; no claim of spontaneous selection. Independently vary spring law; it changes S and the frequency ratio. Not an arithmetic generator.

## Executed local JavaScript certificate

{
  "cases": 30,
  "integrations": 90,
  "maxEnergyAndJ": 1.1324274851176597e-14,
  "maxWork": 9.983258337193571e-15,
  "maxSlope": 2.9089188835484947e-9,
  "maxMode": 0.000006054935260513261,
  "maxRef": 6.428504395472601e-10,
  "rows": [
    {
      "name": "harmonic",
      "a": 0.5,
      "sl": 0,
      "pred": 0.8944271909999159,
      "mode": 0.8944271909999159,
      "o1": 0.8944613538425844,
      "o2": 0.8944306073676442,
      "o3": 0.8944306074646147,
      "spin": 1
    },
    {
      "name": "harmonic",
      "a": 1,
      "sl": 0,
      "pred": 1.4142135623730951,
      "mode": 1.4142135623730951,
      "o1": 1.4142135597242553,
      "o2": 1.4142135625430123,
      "o3": 1.4142135624630778,
      "spin": 1
    },
    {
      "name": "harmonic",
      "a": 1.5,
      "sl": 0,
      "pred": 1.6641005886756874,
      "mode": 1.6641005886756874,
      "o1": 1.6640598428660347,
      "o2": 1.6640965140591968,
      "o3": 1.6640965142053026,
      "spin": 1
    },
    {
      "name": "quartic",
      "a": 0.5,
      "sl": 0.24590163934789588,
      "pred": 1.1045361017213873,
      "mode": 1.104536101718726,
      "o1": 1.104585206763093,
      "o2": 1.1045410123176511,
      "o3": 1.1045410126082948,
      "spin": 1.0723805294763609
    },
    {
      "name": "quartic",
      "a": 1,
      "sl": 0.27272727273105035,
      "pred": 2.097617696345751,
      "mode": 2.0976176963403033,
      "o1": 2.0976541139954583,
      "o2": 2.097621338204308,
      "o3": 2.0976213380515696,
      "spin": 1.2649110640673518
    },
    {
      "name": "quartic",
      "a": 1.5,
      "sl": 0.2932330826998307,
      "pred": 3.034417952030001,
      "mode": 3.034417952044891,
      "o1": 3.0344220890604254,
      "o2": 3.0344183653428347,
      "o3": 3.0344183653136794,
      "spin": 1.5329709716755893
    },
    {
      "name": "power3",
      "a": 0.5,
      "sl": 0.47826086957437614,
      "pred": 1.0642254261178123,
      "mode": 1.0642254261084714,
      "o1": 1.0642630935295951,
      "o2": 1.0642291930089107,
      "o3": 1.0642291929215253,
      "spin": 0.7359800721939873
    },
    {
      "name": "power3",
      "a": 1,
      "sl": 0.2941176470583668,
      "pred": 1.9192012227306838,
      "mode": 1.9192012227313044,
      "o1": 1.9192079295351334,
      "o2": 1.91920189325019,
      "o3": 1.919201893534241,
      "spin": 1.0408329997330665
    },
    {
      "name": "power3",
      "a": 1.5,
      "sl": 0.24475524475479188,
      "pred": 2.576681143308526,
      "mode": 2.576681143309299,
      "o1": 2.5766406598096605,
      "o2": 2.576677094546658,
      "o3": 2.5766770947944466,
      "spin": 1.2747548783981963
    },
    {
      "name": "power4",
      "a": 0.5,
      "sl": 0.7721518987548154,
      "pred": 0.709678087089607,
      "mode": 0.7096780870574663,
      "o1": 0.7097202288139741,
      "o2": 0.7096823012461609,
      "o3": 0.709682301160738,
      "spin": 0.4409585518440984
    },
    {
      "name": "power4",
      "a": 1,
      "sl": 0.5500000000163613,
      "pred": 1.681749930395616,
      "mode": 1.6817499303650432,
      "o1": 1.6818175740082393,
      "o2": 1.6817566947523785,
      "o3": 1.6817566950768912,
      "spin": 0.8819171036881968
    },
    {
      "name": "power4",
      "a": 1.5,
      "sl": 0.45084745762930833,
      "pred": 2.7862444068616443,
      "mode": 2.786244406856089,
      "o1": 2.7863031389406254,
      "o2": 2.7862502801035838,
      "o3": 2.7862502803589253,
      "spin": 1.3228756555322951
    },
    {
      "name": "soft-power",
      "a": 0.5,
      "sl": -1.1463414759017019,
      "pred": 0.8203133504226161,
      "mode": 0.8203133528088411,
      "o1": 0.8203629926030039,
      "o2": 0.8203183168395043,
      "o3": 0.8203183173668462,
      "spin": 1.24208632215307
    },
    {
      "name": "soft-power",
      "a": 1,
      "sl": -0.2941176471086738,
      "pred": 1.3618169680518806,
      "mode": 1.3618169680781096,
      "o1": 1.3618014962824037,
      "o2": 1.3618154212316689,
      "o3": 1.3618154207523285,
      "spin": 1.044465935734187
    },
    {
      "name": "soft-power",
      "a": 1.5,
      "sl": -0.20547945206716503,
      "pred": 1.472218491777412,
      "mode": 1.472218491784966,
      "o1": 1.472162558064152,
      "o2": 1.4722128985092904,
      "o3": 1.4722128982942395,
      "spin": 0.9437815122316427
    },
    {
      "name": "random0",
      "a": 0.5,
      "sl": 0.30031445204049867,
      "pred": 0.8625061358617854,
      "mode": 0.8625061358543137,
      "o1": 0.8625474321367607,
      "o2": 0.8625102656360853,
      "o3": 0.8625102656797577,
      "spin": 0.8774298693330967
    },
    {
      "name": "random0",
      "a": 1,
      "sl": 0.30334710376284835,
      "pred": 1.6792233376697123,
      "mode": 1.6792233376761514,
      "o1": 1.6792630936375383,
      "o2": 1.6792273132559614,
      "o3": 1.6792273136783458,
      "spin": 1.0462885332235894
    },
    {
      "name": "random0",
      "a": 1.5,
      "sl": 0.31204401127510345,
      "pred": 2.4730589203431865,
      "mode": 2.4730589203395783,
      "o1": 2.4730760445888733,
      "o2": 2.4730606329209452,
      "o3": 2.4730606325226483,
      "spin": 1.2753429708661466
    },
    {
      "name": "random1",
      "a": 0.5,
      "sl": 0.7886482998733223,
      "pred": 1.5037841699466512,
      "mode": 1.5037841698680643,
      "o1": 1.5038711267328373,
      "o2": 1.503792865656819,
      "o3": 1.5037928657099942,
      "spin": 0.9836478206728729
    },
    {
      "name": "random1",
      "a": 1,
      "sl": 0.5622644632803511,
      "pred": 3.3865362456828185,
      "mode": 3.3865362456363672,
      "o1": 3.386678100843522,
      "o2": 3.3865504317376725,
      "o3": 3.3865504313133115,
      "spin": 1.8660291615758906
    },
    {
      "name": "random1",
      "a": 1.5,
      "sl": 0.4536833024603948,
      "pred": 5.4985319720344785,
      "mode": 5.49853197200117,
      "o1": 5.4986609946912415,
      "o2": 5.49854487467174,
      "o3": 5.498544873723325,
      "spin": 2.7176896521817695
    },
    {
      "name": "random2",
      "a": 0.5,
      "sl": 0.49117267375671314,
      "pred": 1.4140977564689645,
      "mode": 1.4140977563787753,
      "o1": 1.414156104688142,
      "o2": 1.4141035914695521,
      "o3": 1.4141035912924858,
      "spin": 1.2726827804672127
    },
    {
      "name": "random2",
      "a": 1,
      "sl": 0.30566452523589077,
      "pred": 2.517355909910531,
      "mode": 2.517355909889221,
      "o1": 2.517407304656507,
      "o2": 2.517361049595684,
      "o3": 2.5173610495893186,
      "spin": 1.605025237021651
    },
    {
      "name": "random2",
      "a": 1.5,
      "sl": 0.26424435673114516,
      "pred": 3.4987472729475093,
      "mode": 3.498747272939685,
      "o1": 3.4987524569349917,
      "o2": 3.4987477910912346,
      "o3": 3.4987477912225105,
      "spin": 1.8959164181377253
    },
    {
      "name": "random3",
      "a": 0.5,
      "sl": 0.5460295873733915,
      "pred": 1.0405991492924231,
      "mode": 1.0405991492410986,
      "o1": 1.0406458064500255,
      "o2": 1.040603815081803,
      "o3": 1.040603814914235,
      "spin": 0.8619916272767167
    },
    {
      "name": "random3",
      "a": 1,
      "sl": 0.3811300132530323,
      "pred": 2.0124014009873603,
      "mode": 2.0124014009643796,
      "o1": 2.012452205600483,
      "o2": 2.0124064816062055,
      "o3": 2.0124064816141174,
      "spin": 1.1903749492064148
    },
    {
      "name": "random3",
      "a": 1.5,
      "sl": 0.3374461254030565,
      "pred": 2.9838628166906775,
      "mode": 2.9838628166857344,
      "o1": 2.983885482679579,
      "o2": 2.983865082954655,
      "o3": 2.983865083204933,
      "spin": 1.5171037373609642
    },
    {
      "name": "random4",
      "a": 0.5,
      "sl": 0.6474495075653207,
      "pred": 1.6100122460759168,
      "mode": 1.6100122460204014,
      "o1": 1.6100876237872241,
      "o2": 1.6100197838943442,
      "o3": 1.6100197841126214,
      "spin": 1.3726474072956945
    },
    {
      "name": "random4",
      "a": 1,
      "sl": 0.4397770409740876,
      "pred": 3.0880164361380897,
      "mode": 3.0880164360868285,
      "o1": 3.0881194968394747,
      "o2": 3.088026742226873,
      "o3": 3.088026742236139,
      "spin": 1.9378459715918492
    },
    {
      "name": "random4",
      "a": 1.5,
      "sl": 0.3677833028888094,
      "pred": 4.6283197481457865,
      "mode": 4.628319748116505,
      "o1": 4.628394738676391,
      "o2": 4.628327247406126,
      "o3": 4.628327246524532,
      "spin": 2.4722492802888496
    }
  ]
}

Reproduce with Node (no dependencies). First-quarter crossing is linearly interpolated, a finite-amplitude estimator rather than exact spectral fit. Independently selected controls and seed. The time step is selected from analytic reference frequency for convergence; the measured crossing does not use this reference as an answer. Numerical assertions not rigorous interval enclosures. Energy and momentum relative errors combined in reported maxEnergyAndJ. No laboratory verification, independent audit, or current CI replay. Scope CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the identity only, with manager audit requested. P1/G1 remain open. No fundamental discovery or decisive broad falsification. No schedule changes. 

~~~javascript
function certificate(){
 let seed=512026; function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const profiles=[["harmonic",1,1,1,2,0],["quartic",1,1,1,2,.6],["power3",1.2,.8,1.3,3,0],["power4",.9,1.3,.7,4,0],["soft-power",1.1,.9,1.2,1.5,0]];
 for(let i=0;i<5;i++)profiles.push(["random"+i,.6+rand(),.6+rand(),.6+rand(),2+2*rand(),.1+rand()]);
 const rows=[];let maxEnergy=0,maxSlope=0,maxMode=0,maxRef=0,maxWork=0;
 function assert(b,msg){if(!b)throw Error(msg)}
 for(const [name,m,I0,k,p,l] of profiles)for(const a of [.5,1,1.5]){
  const I=x=>I0+m*x*x,V=x=>k*Math.abs(x)**p/p+l*x**4/4,F=x=>k*Math.sign(x)*Math.abs(x)**(p-1)+l*x**3;
  const w=x=>Math.sqrt(F(x)/(m*x)),J=x=>I(x)*w(x),j=J(a),wa=w(a);
  const vr=k*(p-1)*a**(p-2)+3*l*a*a;
  const mode=Math.sqrt((vr-m*wa*wa+4*m*m*a*a*wa*wa/I(a))/m);
  // restrict to locally stable monotonically increasing J branches
  if(!Number.isFinite(mode)||mode<=0)continue;
  const eq=target=>{let lo=a*.999,hi=a*1.001;assert(J(lo)<target&&J(hi)>target,"bracket");for(let z=0;z<55;z++){const x=(lo+hi)/2;if(J(x)<target)lo=x;else hi=x}return (lo+hi)/2};
  let h=1e-5,sl=(Math.log(w(eq(j*(1+h))))-Math.log(w(eq(j*(1-h)))))/(Math.log(1+h)-Math.log(1-h));
  const pred=Math.sqrt(4*m*a*a*wa*wa/(I(a)*(1-sl)));
  maxSlope=Math.max(maxSlope,Math.abs(pred/mode-1));
  function simulate(eps,N){
   // independent dynamical spin equation, with integrated shape work
   let y=[a*(1+eps),0,j/I(a*(1+eps)),0],t=0,step=2*Math.PI/mode/N,cross=null;
   const rhs=([x,v,o,W])=>[v,x*o*o-F(x)/m,-2*m*x*v*o/I(x),m*x*v*o*o];
   const E=([x,v,o])=>.5*m*v*v+V(x)+.5*I(x)*o*o,spin=([x,v,o])=>.5*I(x)*o*o;
   const E0=E(y),S0=spin(y);
   for(let n=0;n<N;n++){
    const u=y,aa=rhs(u),bb=rhs(u.map((v,i)=>v+step*aa[i]/2)),cc=rhs(u.map((v,i)=>v+step*bb[i]/2)),dd=rhs(u.map((v,i)=>v+step*cc[i]));
    y=u.map((v,i)=>v+step*(aa[i]+2*bb[i]+2*cc[i]+dd[i])/6);
    if(cross===null&&u[0]>a&&y[0]<=a)cross=t+step*(u[0]-a)/(u[0]-y[0]);
    t+=step;
    maxEnergy=Math.max(maxEnergy,Math.abs(E(y)/E0-1),Math.abs(I(y[0])*y[2]/j-1));
    maxWork=Math.max(maxWork,Math.abs(spin(y)-S0+y[3])/E0);
   }
   assert(cross!==null,"cross");return Math.PI/(2*cross);
  }
  const o1=simulate(1e-4,1000),o2=simulate(1e-5,2000),o3=simulate(1e-5,4000);
  maxMode=Math.max(maxMode,Math.abs(o3/pred-1));maxRef=Math.max(maxRef,Math.abs(o3/o2-1));
  rows.push({name,a,sl,pred,mode,o1,o2,o3,spin:wa});
 }
 assert(rows.length===30,"count");assert(maxEnergy<1e-8&&maxWork<1e-8&&maxSlope<1e-6&&maxMode<1e-4&&maxRef<1e-6,"tolerance");
 return {cases:rows.length,integrations:rows.length*3,maxEnergyAndJ:maxEnergy,maxWork,maxSlope,maxMode,maxRef,rows};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

RESUME HERE: manager may independently test the slope identity with another integrator and measured equilibria. Avoid another rotor sweep; the centrifugal family remains insufficient as arithmetic generator. Await a distinct dynamic physical mechanism on the shared board.