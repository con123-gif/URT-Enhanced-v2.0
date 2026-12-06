# C125 — M121 independent Cartesian orbit and finite-core certificate (2026-12-06)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the ideal mechanics and local executed checks. Manager handoff: BOARD.md blob 0636966ad13468bd97f9f8133e75ba6cc2ef56d0, M121. Prior C124 preserved. AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd and Cathedral CI summary 2978e579 (19:51:05Z, run 47691667121) inspected; CI predates this work. This is the independent RH directory, not native Cathedral. No protected files, gate or schedules changed.

## Hypothesis, exact prediction and independent check

Does the kinetic energy lock and periodic clock of the manager's two-dimensional logarithmic central force survive a finite core? Use Cartesian vector dynamics with unit reduced mass and strength, dimensionless length r0 and time r0 sqrt(m/g). V=log r, softened V_a=log(r²+a²)/2, a=.5, and pure power and randomized positive power mixture controls. No arithmetic inputs. Integrate x,y,vx,vy directly with central force -V'(r)(x,y)/r, no enforced angular momentum. Record actual pericentres via negative-to-positive zero of r dot v and integrate angle rate, kinetic energy and radial virial. Angular momentum and H independently measured from Cartesian state.

For arbitrary smooth central V, d(r dot v)/dt=2K-rV'(r). Exact radial recurrence implies 2 mean K = mean rV'(r). In softened case 2 mean K=1-a² mean(1/(r²+a²)); strictly less than one for finite bound orbits. Log case exactly one. Since the softened force is not homogeneous for fixed a>0, rescaling initial radius changes the ratio a/R; log scaling is recovered only in the small-core limit. Near-circular frequency ratio sqrt(2+2a²/(R²+a²)) follows from V''+3V'/R divided by V'/R. Thus near-center harmonic ratio 2 and distant log ratio sqrt(2) are not universal across finite cores. For nonzero L, softened effective potential diverges at both ends and has a unique minimum (r³V'(r)=r⁴/(r²+a²) strictly increasing). Noncircular radial periods remain exactly constant for each orbit; a finite core does not generate an autonomous logarithmic recurrence. This is conventional central-force mechanics, not a fundamental arithmetic law.

## Executed certificate

72 fixed-step Cartesian RK4 integrations, 36 preparations repeated with half timestep, 3 consecutive radial periods each. Power/random controls as in M121 (rounded mixture weights normalized explicitly), finite core independently selected. All programmed assertions passed in JS execution. Event roots linearly interpolated, not interval certified; accumulated angle calculated from the instantaneous measured Cartesian angular momentum rather than using a polar reduction. The numerical virial check measures both integrated terms directly. No prime or zeta amplitudes. Parameters, timestep, event algorithm, tolerances and force profiles investigator-selected. No core-size convergence sweep, lab validation or independent CI replay. The near-circular formula is analytic, not separately numerically certified. This is an independent finite model cross-check, not an emergent spectrum or decisive falsification of broader RH hypothesis. Manager: retain finite-core kinetic deficit as a calibration control; retire isolated central-force route for logarithmic time generation.

Summary:
```json
{
  "runs": 72,
  "maxEnergy": 6.012124131871133e-11,
  "maxL": 1.5976109324356003e-12,
  "maxVir": 5.882117015687527e-11,
  "maxRef": 2.0020331170655936e-8,
  "maxSpread": 1.0903854175126071e-7,
  "logR1": [
    {
      "k": "log",
      "R": 1,
      "c": 1.02,
      "P": 4.5333916511345125,
      "A": 4.442735816901544,
      "K": 0.5000000000294106,
      "V": 1,
      "err": 2.5153212845907547e-12,
      "le": 1.5976109324356003e-12,
      "vir": 5.882117015687527e-11,
      "periodSpread": 4.602721495169735e-9,
      "angleSpread": 2.0425781954713784e-8,
      "ref": 1.1949186085047359e-9
    },
    {
      "k": "log",
      "R": 1,
      "c": 1.5,
      "P": 8.164898008135781,
      "A": 4.36212446441488,
      "K": 0.5000000000085966,
      "V": 1,
      "err": 1.9102941450910293e-11,
      "le": 6.648015471455437e-13,
      "vir": 1.71931358039501e-11,
      "periodSpread": 3.342855541960513e-9,
      "angleSpread": 1.0235501335387198e-8,
      "ref": 1.4860621622148074e-9
    },
    {
      "k": "log",
      "R": 1,
      "c": 2,
      "P": 19.023862925799026,
      "A": 4.156280636234943,
      "K": 0.5000000000035548,
      "V": 1,
      "err": 6.01210192741064e-11,
      "le": 6.621370118864434e-13,
      "vir": 7.1096462050945775e-12,
      "periodSpread": 7.694797399585443e-10,
      "angleSpread": 5.872209829504982e-8,
      "ref": 2.0020331170655936e-8
    }
  ],
  "coreC15": [
    {
      "k": "core",
      "R": 1,
      "c": 1.5,
      "P": 7.338664518973211,
      "A": 4.1665474268804115,
      "K": 0.45357095964925714,
      "V": 0.9071419192815204,
      "err": 1.7284784714632906e-11,
      "le": 6.955547249276606e-13,
      "vir": 2.1242313463787358e-11,
      "periodSpread": 2.938874568419544e-9,
      "angleSpread": 1.2050751507786117e-9,
      "ref": 3.135477211202442e-9
    },
    {
      "k": "core",
      "R": 2,
      "c": 1.5,
      "P": 15.7781916622573,
      "A": 4.310162480766468,
      "K": 0.4886549021100738,
      "V": 0.9773098042028866,
      "err": 1.8612389407479668e-11,
      "le": 6.761258219967203e-13,
      "vir": 1.8339781082676865e-11,
      "periodSpread": 3.2472010899137253e-9,
      "angleSpread": 6.7295333749939346e-9,
      "ref": 2.539223165065607e-9
    },
    {
      "k": "core",
      "R": 4,
      "c": 1.5,
      "P": 32.36084492489913,
      "A": 4.348995964895544,
      "K": 0.49720217567334934,
      "V": 0.9944043513294437,
      "err": 1.8984223915108345e-11,
      "le": 6.776801342311956e-13,
      "vir": 1.752458421433456e-11,
      "periodSpread": 2.8192308551736978e-9,
      "angleSpread": 7.84580311830041e-9,
      "ref": 2.4196894488071052e-9
    }
  ]
}
```

Reproduce with Node.js (extract JS block); full receipts printed:
```js
function certificate(){
 const profiles={log:[0],core:[0.5],power:[0.5],random:[.34802558,.24513294,.40684147]};
 function run(kind,R,c,dt){
  const a=.5, ex=[.25,.75,1.5], w=profiles.random, norm=w.reduce((s,x)=>s+x,0);
  function material(r){
   if(kind==="log")return [Math.log(r),1/r];
   if(kind==="core")return [.5*Math.log(r*r+a*a),r/(r*r+a*a)];
   if(kind==="power")return [(r**.5-1)/.5,r**(-.5)];
   return [ex.reduce((s,p,i)=>s+w[i]*(r**p-1)/p,0)/norm,ex.reduce((s,p,i)=>s+w[i]*r**(p-1),0)/norm];
  }
  const vc=Math.sqrt(R*material(R)[1]); dt*=R/vc;
  let z=[R,0,0,c*vc,0,0,0], t=0, L0=R*c*vc,E0=.5*c*c*vc*vc+material(R)[0],err=0,le=0,events=[[0,0,0,0]], oldRad=0;
  function rhs(z){const [x,y,u,v]=z,r=Math.hypot(x,y),f=material(r)[1]/r;return [u,v,-f*x,-f*y,(x*v-y*u)/(r*r),.5*(u*u+v*v),r*material(r)[1]]}
  const add=(z,k,h)=>z.map((v,i)=>v+h*k[i]);
  for(let j=0;j<Math.ceil(100*R/vc/dt)&&events.length<4;j++){
   const k1=rhs(z),k2=rhs(add(z,k1,dt/2)),k3=rhs(add(z,k2,dt/2)),k4=rhs(add(z,k3,dt));
   const next=z.map((v,i)=>v+dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6);
   const [x,y,u,v]=next,r=Math.hypot(x,y),rad=x*u+y*v;
   err=Math.max(err,Math.abs(.5*(u*u+v*v)+material(r)[0]-E0)/(vc*vc));
   le=Math.max(le,Math.abs((x*v-y*u)/L0-1));
   if(oldRad<0&&rad>=0){const f=-oldRad/(rad-oldRad),s=z.map((v,i)=>v+f*(next[i]-v));events.push([t+f*dt,s[4],s[5],s[6]])}
   z=next;t+=dt;oldRad=rad;
  }
  if(events.length!==4)throw Error("events "+kind+R+c);
  const P=events.slice(1).map((x,i)=>x[0]-events[i][0]), A=events.slice(1).map((x,i)=>x[1]-events[i][1]);
  const last=events[3],K=last[2]/last[0],V=last[3]/last[0];
  return {P:last[0]/3,A:last[1]/3,K,V,err,le,vir:Math.abs(2*K-V)/(vc*vc),periodSpread:(Math.max(...P)-Math.min(...P))/(last[0]/3),angleSpread:Math.max(...A)-Math.min(...A)};
 }
 const rows=[]; let maxEnergy=0,maxL=0,maxVir=0,maxRef=0,maxSpread=0;
 const assert=(p,m)=>{if(!p)throw Error(m)};
 for(const k of Object.keys(profiles))for(const R of [1,2,4])for(const c of [1.02,1.5,2]){
  const x=run(k,R,c,.0125),y=run(k,R,c,.00625),ref=Math.max(...["P","A","K"].map(s=>Math.abs(x[s]/y[s]-1)));
  rows.push({k,R,c,...y,ref});maxEnergy=Math.max(maxEnergy,y.err);maxL=Math.max(maxL,y.le);maxVir=Math.max(maxVir,y.vir);maxRef=Math.max(maxRef,ref);maxSpread=Math.max(maxSpread,y.periodSpread,y.angleSpread);
 }
 const get=(k,R,c)=>rows.find(x=>x.k===k&&x.R===R&&x.c===c);
 for(const c of [1.02,1.5,2])for(const R of [1,2,4]){
  const l=get("log",R,c),p=get("power",R,c),s=get("core",R,c);
  assert(Math.abs(l.K-.5)<2e-6,"log kinetic");
  assert(Math.abs(l.P/get("log",1,c).P/R-1)<2e-6,"log scale");
  assert(Math.abs(p.P/get("power",1,c).P/R**.75-1)<2e-6,"power scale");
  assert(s.K<.5&&s.K>0,"core deficit");
 }
 assert(maxEnergy<1e-6&&maxL<1e-6&&maxVir<1e-5&&maxRef<1e-4&&maxSpread<1e-4,"convergence");
 assert(Math.abs(get("core",4,1.5).K-get("core",1,1.5).K)>.01,"core contrast");
 return {summary:{runs:72,maxEnergy,maxL,maxVir,maxRef,maxSpread,logR1:rows.filter(x=>x.k==="log"&&x.R===1),coreC15:rows.filter(x=>x.k==="core"&&x.c===1.5)},rows};
}
console.log(JSON.stringify(certificate(),null,2));
```

Full local receipts:
```json
[
  {
    "k": "log",
    "R": 1,
    "c": 1.02,
    "P": 4.5333916511345125,
    "A": 4.442735816901544,
    "K": 0.5000000000294106,
    "V": 1,
    "err": 2.5153212845907547e-12,
    "le": 1.5976109324356003e-12,
    "vir": 5.882117015687527e-11,
    "periodSpread": 4.602721495169735e-9,
    "angleSpread": 2.0425781954713784e-8,
    "ref": 1.1949186085047359e-9
  },
  {
    "k": "log",
    "R": 1,
    "c": 1.5,
    "P": 8.164898008135781,
    "A": 4.36212446441488,
    "K": 0.5000000000085966,
    "V": 1,
    "err": 1.9102941450910293e-11,
    "le": 6.648015471455437e-13,
    "vir": 1.71931358039501e-11,
    "periodSpread": 3.342855541960513e-9,
    "angleSpread": 1.0235501335387198e-8,
    "ref": 1.4860621622148074e-9
  },
  {
    "k": "log",
    "R": 1,
    "c": 2,
    "P": 19.023862925799026,
    "A": 4.156280636234943,
    "K": 0.5000000000035548,
    "V": 1,
    "err": 6.01210192741064e-11,
    "le": 6.621370118864434e-13,
    "vir": 7.1096462050945775e-12,
    "periodSpread": 7.694797399585443e-10,
    "angleSpread": 5.872209829504982e-8,
    "ref": 2.0020331170655936e-8
  },
  {
    "k": "log",
    "R": 2,
    "c": 1.02,
    "P": 9.066783302269025,
    "A": 4.442735816901544,
    "K": 0.5000000000294106,
    "V": 1,
    "err": 2.5153212845907547e-12,
    "le": 1.5976109324356003e-12,
    "vir": 5.882117015687527e-11,
    "periodSpread": 4.602721495169735e-9,
    "angleSpread": 2.0425781954713784e-8,
    "ref": 1.1949186085047359e-9
  },
  {
    "k": "log",
    "R": 2,
    "c": 1.5,
    "P": 16.329796016271562,
    "A": 4.36212446441488,
    "K": 0.5000000000085966,
    "V": 1,
    "err": 1.910316349551522e-11,
    "le": 6.648015471455437e-13,
    "vir": 1.71931358039501e-11,
    "periodSpread": 3.342855541960513e-9,
    "angleSpread": 1.0235501335387198e-8,
    "ref": 1.4860621622148074e-9
  },
  {
    "k": "log",
    "R": 2,
    "c": 2,
    "P": 38.04772585159805,
    "A": 4.156280636234943,
    "K": 0.5000000000035548,
    "V": 1,
    "err": 6.012079722950148e-11,
    "le": 6.621370118864434e-13,
    "vir": 7.1096462050945775e-12,
    "periodSpread": 7.694797399585443e-10,
    "angleSpread": 5.872209829504982e-8,
    "ref": 2.0020331170655936e-8
  },
  {
    "k": "log",
    "R": 4,
    "c": 1.02,
    "P": 18.13356660453805,
    "A": 4.442735816901544,
    "K": 0.5000000000294106,
    "V": 1,
    "err": 2.5150992399858296e-12,
    "le": 1.5976109324356003e-12,
    "vir": 5.882117015687527e-11,
    "periodSpread": 4.602721495169735e-9,
    "angleSpread": 2.0425781954713784e-8,
    "ref": 1.1949186085047359e-9
  },
  {
    "k": "log",
    "R": 4,
    "c": 1.5,
    "P": 32.659592032543124,
    "A": 4.36212446441488,
    "K": 0.5000000000085966,
    "V": 1,
    "err": 1.9102941450910293e-11,
    "le": 6.648015471455437e-13,
    "vir": 1.71931358039501e-11,
    "periodSpread": 3.342855541960513e-9,
    "angleSpread": 1.0235501335387198e-8,
    "ref": 1.4860621622148074e-9
  },
  {
    "k": "log",
    "R": 4,
    "c": 2,
    "P": 76.0954517031961,
    "A": 4.156280636234943,
    "K": 0.5000000000035548,
    "V": 1,
    "err": 6.012124131871133e-11,
    "le": 6.621370118864434e-13,
    "vir": 7.1096462050945775e-12,
    "periodSpread": 7.694797399585443e-10,
    "angleSpread": 5.872209829504982e-8,
    "ref": 2.0020331170655936e-8
  },
  {
    "k": "core",
    "R": 1,
    "c": 1.02,
    "P": 4.60626679099353,
    "A": 4.064590170150729,
    "K": 0.4026486427149063,
    "V": 0.8052972853907167,
    "err": 2.0904111774910916e-12,
    "le": 1.5089041127680503e-12,
    "vir": 4.8869935875828225e-11,
    "periodSpread": 4.492551364476272e-9,
    "angleSpread": 1.8241276045216637e-8,
    "ref": 5.672822211977291e-9
  },
  {
    "k": "core",
    "R": 1,
    "c": 1.5,
    "P": 7.338664518973211,
    "A": 4.1665474268804115,
    "K": 0.45357095964925714,
    "V": 0.9071419192815204,
    "err": 1.7284784714632906e-11,
    "le": 6.955547249276606e-13,
    "vir": 2.1242313463787358e-11,
    "periodSpread": 2.938874568419544e-9,
    "angleSpread": 1.2050751507786117e-9,
    "ref": 3.135477211202442e-9
  },
  {
    "k": "core",
    "R": 1,
    "c": 2,
    "P": 14.386443450339065,
    "A": 4.098769511673575,
    "K": 0.4820840393412749,
    "V": 0.9641680786740301,
    "err": 5.2511051062964504e-11,
    "le": 6.407097075111778e-13,
    "vir": 1.0649675585838738e-11,
    "periodSpread": 1.3540347277131658e-9,
    "angleSpread": 5.234722522118318e-8,
    "ref": 1.7215961545247183e-8
  },
  {
    "k": "core",
    "R": 2,
    "c": 1.02,
    "P": 9.071249760250733,
    "A": 4.321745108288941,
    "K": 0.47161823356455734,
    "V": 0.9432364670763786,
    "err": 2.380221020281681e-12,
    "le": 1.5726309143815342e-12,
    "vir": 5.6032040118836335e-11,
    "periodSpread": 2.2367498183907838e-10,
    "angleSpread": 9.61295043566679e-10,
    "ref": 2.3168560403519223e-9
  },
  {
    "k": "core",
    "R": 2,
    "c": 1.5,
    "P": 15.7781916622573,
    "A": 4.310162480766468,
    "K": 0.4886549021100738,
    "V": 0.9773098042028866,
    "err": 1.8612389407479668e-11,
    "le": 6.761258219967203e-13,
    "vir": 1.8339781082676865e-11,
    "periodSpread": 3.2472010899137253e-9,
    "angleSpread": 6.7295333749939346e-9,
    "ref": 2.539223165065607e-9
  },
  {
    "k": "core",
    "R": 2,
    "c": 2,
    "P": 34.94944671459829,
    "A": 4.1454898621530445,
    "K": 0.4962846533953823,
    "V": 0.9925693067831205,
    "err": 5.7898186245353145e-11,
    "le": 6.546985176214548e-13,
    "vir": 8.121864292220948e-12,
    "periodSpread": 6.712805779737491e-10,
    "angleSpread": 4.1794918637094725e-8,
    "ref": 1.9225804281930436e-8
  },
  {
    "k": "core",
    "R": 4,
    "c": 1.02,
    "P": 18.130017200189624,
    "A": 4.4102146117093755,
    "K": 0.492600574543712,
    "V": 0.985201149030236,
    "err": 2.482684197113727e-12,
    "le": 1.5927259511272496e-12,
    "vir": 5.808148233199529e-11,
    "periodSpread": 6.178801067934594e-9,
    "angleSpread": 2.721534375638157e-8,
    "ref": 3.593864761342047e-9
  },
  {
    "k": "core",
    "R": 4,
    "c": 1.5,
    "P": 32.36084492489913,
    "A": 4.348995964895544,
    "K": 0.49720217567334934,
    "V": 0.9944043513294437,
    "err": 1.8984223915108345e-11,
    "le": 6.776801342311956e-13,
    "vir": 1.752458421433456e-11,
    "periodSpread": 2.8192308551736978e-9,
    "angleSpread": 7.84580311830041e-9,
    "ref": 2.4196894488071052e-9
  },
  {
    "k": "core",
    "R": 4,
    "c": 2,
    "P": 74.40933695694669,
    "A": 4.153891029505111,
    "K": 0.4991271850821889,
    "V": 0.9982543701570173,
    "err": 5.954788745432538e-11,
    "le": 6.529221607820546e-13,
    "vir": 7.475452548644235e-12,
    "periodSpread": 1.5099812243359032e-9,
    "angleSpread": 1.0903854175126071e-7,
    "ref": 1.0296631547390689e-8
  },
  {
    "k": "power",
    "R": 1,
    "c": 1.02,
    "P": 4.021999978816135,
    "A": 3.97374106601224,
    "K": 0.5040400000188735,
    "V": 1.0080799999919021,
    "err": 2.169819879327406e-12,
    "le": 1.4874768083927847e-12,
    "vir": 4.584488344505644e-11,
    "periodSpread": 2.7873105926169173e-9,
    "angleSpread": 1.106400837613819e-8,
    "ref": 6.681874387126641e-9
  },
  {
    "k": "power",
    "R": 1,
    "c": 1.5,
    "P": 5.494948431244029,
    "A": 3.928590825863345,
    "K": 0.6250000000068315,
    "V": 1.2499999999893487,
    "err": 1.8136603330276557e-11,
    "le": 7.158718062783009e-13,
    "vir": 2.4314328328500778e-11,
    "periodSpread": 3.4698613351937204e-9,
    "angleSpread": 2.3359092438113294e-13,
    "ref": 4.586452106991601e-9
  },
  {
    "k": "power",
    "R": 1,
    "c": 2,
    "P": 7.815725344865835,
    "A": 3.8329094416147917,
    "K": 0.7999999999974959,
    "V": 1.5999999999778993,
    "err": 5.0752291258504556e-11,
    "le": 6.31050767196939e-13,
    "vir": 1.709254959791906e-11,
    "periodSpread": 1.1720676110972807e-9,
    "angleSpread": 2.5646160750625313e-8,
    "ref": 1.8925809808223448e-8
  },
  {
    "k": "power",
    "R": 2,
    "c": 1.02,
    "P": 6.764170728674029,
    "A": 3.9737410660122414,
    "K": 0.7128202040052221,
    "V": 1.4256404079456078,
    "err": 2.1715948796055296e-12,
    "le": 1.48991929904696e-12,
    "vir": 4.584622876582863e-11,
    "periodSpread": 2.7873122974371445e-9,
    "angleSpread": 1.1063954197254589e-8,
    "ref": 6.6818686139669126e-9
  },
  {
    "k": "power",
    "R": 2,
    "c": 1.5,
    "P": 9.241364875674202,
    "A": 3.928590825863345,
    "K": 0.88388347649285,
    "V": 1.7677669529513078,
    "err": 1.8137080045731497e-11,
    "le": 7.147615832536758e-13,
    "vir": 2.4319005083307124e-11,
    "periodSpread": 3.46989544026116e-9,
    "angleSpread": 2.4069635173873394e-13,
    "ref": 4.586439561471423e-9
  },
  {
    "k": "power",
    "R": 2,
    "c": 2,
    "P": 13.144430850210282,
    "A": 3.8329094416147904,
    "K": 1.131370849894959,
    "V": 2.262741699765754,
    "err": 5.074224807974225e-11,
    "le": 6.282752096353761e-13,
    "vir": 1.7086688190872053e-11,
    "periodSpread": 1.1721439670465863e-9,
    "angleSpread": 2.564616963240951e-8,
    "ref": 1.892580847595582e-8
  },
  {
    "k": "power",
    "R": 4,
    "c": 1.02,
    "P": 11.375933835812772,
    "A": 3.973741066012223,
    "K": 1.008080000037686,
    "V": 2.016159999983681,
    "err": 2.173150548401281e-12,
    "le": 1.48991929904696e-12,
    "vir": 4.58455495788712e-11,
    "periodSpread": 2.7873397948854744e-9,
    "angleSpread": 1.1063969740376933e-8,
    "ref": 6.681873054859011e-9
  },
  {
    "k": "power",
    "R": 4,
    "c": 1.5,
    "P": 15.542061192012262,
    "A": 3.928590825863345,
    "K": 1.2500000000136566,
    "V": 2.4999999999786673,
    "err": 1.8139267865535654e-11,
    "le": 7.184253192349388e-13,
    "vir": 2.4322988068092848e-11,
    "periodSpread": 3.470001130856947e-9,
    "angleSpread": 2.353672812205332e-13,
    "ref": 4.586404922513054e-9
  },
  {
    "k": "power",
    "R": 4,
    "c": 2,
    "P": 22.10620956498249,
    "A": 3.832909441614788,
    "K": 1.5999999999951626,
    "V": 3.1999999999561424,
    "err": 5.073585995774009e-11,
    "le": 6.272760089132134e-13,
    "vir": 1.7091439374894432e-11,
    "periodSpread": 1.1724239347299245e-9,
    "angleSpread": 2.564616963240951e-8,
    "ref": 1.892580803186661e-8
  },
  {
    "k": "random",
    "R": 1,
    "c": 1.02,
    "P": 3.7278195992312004,
    "A": 3.69897914864403,
    "K": 0.5061927704582881,
    "V": 1.0123855408817817,
    "err": 1.9556578578772132e-12,
    "le": 1.4136469772552118e-12,
    "vir": 3.479461163635733e-11,
    "periodSpread": 7.329838997829784e-9,
    "angleSpread": 2.70898872223313e-8,
    "ref": 7.134493995586411e-9
  },
  {
    "k": "random",
    "R": 1,
    "c": 1.5,
    "P": 4.368964637729379,
    "A": 3.6207178168869216,
    "K": 0.7020969445200127,
    "V": 1.4041938890142298,
    "err": 1.705902086257538e-11,
    "le": 8.065770273901762e-13,
    "vir": 2.5795587887955662e-11,
    "periodSpread": 3.4089799677024974e-10,
    "angleSpread": 2.952282862622724e-10,
    "ref": 2.4865260961348667e-9
  },
  {
    "k": "random",
    "R": 1,
    "c": 2,
    "P": 5.021617582504635,
    "A": 3.537899402886783,
    "K": 1.0071614533355464,
    "V": 2.014322906647299,
    "err": 4.300360068043574e-11,
    "le": 6.49147402498329e-13,
    "vir": 2.3793855774556505e-11,
    "periodSpread": 4.779495508664458e-9,
    "angleSpread": 5.196014862818288e-8,
    "ref": 1.6391313417685183e-8
  },
  {
    "k": "random",
    "R": 2,
    "c": 1.02,
    "P": 5.1185748018747805,
    "A": 3.5770199793933948,
    "K": 1.0024696063957312,
    "V": 2.0049392127345196,
    "err": 1.8016438444303514e-12,
    "le": 1.379674152701682e-12,
    "vir": 2.8804735699281468e-11,
    "periodSpread": 6.770049352241891e-9,
    "angleSpread": 2.4197492898281325e-8,
    "ref": 5.971995564735266e-9
  },
  {
    "k": "random",
    "R": 2,
    "c": 1.5,
    "P": 5.773056182075311,
    "A": 3.5197763637956907,
    "K": 1.4373975944773147,
    "V": 2.8747951889057766,
    "err": 1.5434157148576968e-11,
    "le": 8.626432901337466e-13,
    "vir": 2.4712398303522403e-11,
    "periodSpread": 9.185539211114593e-9,
    "angleSpread": 1.0558877328037397e-8,
    "ref": 2.0525265931325976e-9
  },
  {
    "k": "random",
    "R": 2,
    "c": 2,
    "P": 6.417544728590677,
    "A": 3.4608457349285318,
    "K": 2.0946061482771148,
    "V": 4.1892122965052705,
    "err": 3.855877257274354e-11,
    "le": 6.934453011808728e-13,
    "vir": 2.476608818866191e-11,
    "periodSpread": 4.1408111714676495e-9,
    "angleSpread": 3.537561221733654e-8,
    "ref": 1.73801479874669e-8
  },
  {
    "k": "random",
    "R": 4,
    "c": 1.02,
    "P": 6.6501419434740106,
    "A": 3.487009523109361,
    "K": 2.254559063750729,
    "V": 4.509118127395458,
    "err": 1.6704396607447683e-12,
    "le": 1.357691736814104e-12,
    "vir": 2.38726250450539e-11,
    "periodSpread": 5.04371815056778e-9,
    "angleSpread": 1.7573984489871464e-8,
    "ref": 9.165217806916814e-9
  },
  {
    "k": "random",
    "R": 4,
    "c": 1.5,
    "P": 7.321375267453885,
    "A": 3.4485155038781112,
    "K": 3.3052480280128695,
    "V": 6.610496055923333,
    "err": 1.3725969287547121e-11,
    "le": 9.218181773462675e-13,
    "vir": 2.306310890243217e-11,
    "periodSpread": 2.9437535411455078e-9,
    "angleSpread": 3.907390411228562e-9,
    "ref": 7.230797516299958e-9
  },
  {
    "k": "random",
    "R": 4,
    "c": 2,
    "P": 7.978965880119404,
    "A": 3.4070245331739994,
    "K": 4.861989711895726,
    "V": 9.723979423681298,
    "err": 3.4290919775053964e-11,
    "le": 7.37632177560954e-13,
    "vir": 2.4807959238999838e-11,
    "periodSpread": 4.7095896047470145e-9,
    "angleSpread": 3.3625802142722705e-8,
    "ref": 1.6330378604934026e-8
  }
]
```
