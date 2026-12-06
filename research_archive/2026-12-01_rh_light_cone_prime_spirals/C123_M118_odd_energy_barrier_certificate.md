# C123 — M118 independent time integration and symmetry-breaking energy barrier (2026-12-06)

Status: exact scoped physical model theorem plus independently executed numerical check; not an RH result. Manager handoff: BOARD.md blob f420bad6bf184ef8f69f683917f5f5215f910c2d, M118, Certification lane. Prior C122 finite aperture evidence preserved. No edits to board, gates, workflows or schedules.

## Hypothesis
A very energetic common-mode excitation may make an arbitrarily small asymmetry sufficient to open a reciprocal bistable waveguide contact. Test whether the controlling resource is total energy or energy in the symmetry-breaking sector. No prime or zeta input.

Model: two identical arms with real symmetric positive definite stiffness K; unit dimensionless mass, x gate coordinate, p gate velocity, U=(x²-1)²/4, k=x_+², contact energy k(u_0-v_0)²/2. Dimensionless time uses onsite oscillator frequency; physical barrier is the chosen energy unit times 1/4. Assumes exact arm exchange symmetry, no external forcing or losses, exact reciprocal coupling. The quartic and contact law are prescribed, not emergent.

## Exact independent result
Let q=(u+v)/sqrt(2), y=(u-v)/sqrt(2). Orthogonality gives H=H_even+H_active, H_even=(|q'|²+q^T K q)/2, H_active=p²/2+U(x)+(|y'|²+y^T K y)/2+x_+² y_0². Equations q''=-Kq, y''=-Ky-2x_+² y_0 e0, x''=-x(x²-1)-2x_+ y_0². Direct differentiation gives both energies separately conserved (x_+² continuously differentiable); positivity gives U(x)<=H_active. For x(0)=1,p(0)=0 and H_active=e<1/4:
sqrt(1-2 sqrt(e)) <= x(t) <= sqrt(1+2 sqrt(e)).
Thus no finite or infinite time opening, regardless of even-sector energy. At exactly e=1/4 a first hit x=0 would require p=y=y'=0 by positivity; this is an equilibrium of the autonomous active subsystem, impossible in finite time by uniqueness of the locally Lipschitz force, except for an initially identical equilibrium. Above barrier is necessary, not sufficient.

Zero displacement with velocity u'=sqrt(Ee)a+sqrt(e)a, v'=sqrt(Ee)a-sqrt(e)a, unit vector a, gives total E=Ee+e. For a fixed E, odd fraction f=e/E must strictly exceed 1/(4E) for finite-time opening. Relative amplitude error delta=(u'-v') coefficient/(u'+v') coefficient, so f=delta²/(1+delta²); for E>1/4, |delta|>1/sqrt(4E-1) necessary. This quantifies a physical discrimination: relative tolerance shrinks as inverse square root of E but absolute differential kinetic energy, not total power, pays the barrier. Independently test by varying common drive preparation at fixed differential velocity. At E=10000, necessary odd fraction >0.000025 and |delta|>~0.00500006. Exact symmetry protects even motion; no claim for asymmetric stiffness, noise, external drive, dissipative contact or arbitrary phase preparations. A perfectly even high-energy preparation and a nearly even below-barrier preparation remain closed.

## Executed certificate
Independent classical RK4 on reduced active dynamics and on unreduced full arms, compared against timestep halving (not manager's Verlet). N=8,16; flat, generic inverse-power, deterministic random positive bond and initial profile controls. Onsite stiffness 1, free chain ends. Total duration 12 dimensionless units; sample every 0.1. Full-arm controls vary spectator energy from 32 to 10000 with fixed odd energy (including zero). Not asserting random or inverse-power frequency distribution; controls are physical spatial coefficients/profiles. All checks below executed in JS runtime. Parameters, barrier form, profiles, seed, timestep and tolerances selected by investigator. No independent CI replay or lab test, no asymmetric arm perturbation, no proof of emergence of arithmetic/logarithmic spectra. Finite-time above-barrier failures are not a theorem of permanent nonopening. Floating point, not interval arithmetic.

Results:
```json
{
  "runs": 132,
  "maxEnergy": 0.00000936666946338427,
  "maxRef": 0.0003793686448501643,
  "maxFull": 2.956523914576792e-13,
  "maxOddFull": 0.0000042899377162841645,
  "cases": [
    {
      "n": 8,
      "kind": "flat",
      "Eo": 0,
      "min": 1,
      "max": 1,
      "first": -1,
      "err": 0,
      "ref": 0
    },
    {
      "n": 8,
      "kind": "flat",
      "Eo": 0.0625,
      "min": 0.9934248198809327,
      "max": 1.0058287563563475,
      "first": -1,
      "err": 1.5478590631445854e-13,
      "ref": 6.811395891759275e-11
    },
    {
      "n": 8,
      "kind": "flat",
      "Eo": 0.24,
      "min": 0.9745120172372879,
      "max": 1.022042971888848,
      "first": -1,
      "err": 5.973832539751811e-13,
      "ref": 2.5815249937721774e-10
    },
    {
      "n": 8,
      "kind": "flat",
      "Eo": 0.25,
      "min": 0.9734357588470978,
      "max": 1.022941745329249,
      "first": -1,
      "err": 6.22002449546244e-13,
      "ref": 2.6870072833418135e-10
    },
    {
      "n": 8,
      "kind": "flat",
      "Eo": 0.26,
      "min": 0.9723583684171725,
      "max": 1.0238388827684086,
      "first": -1,
      "err": 6.475375791126226e-13,
      "ref": 2.7923263701268297e-10
    },
    {
      "n": 8,
      "kind": "flat",
      "Eo": 8,
      "min": -1.5873250539722659,
      "max": 1.3238254721032563,
      "first": 2.0132031388320346,
      "err": 8.542468066252695e-9,
      "ref": 0.0000030897576003413585
    },
    {
      "n": 8,
      "kind": "flat",
      "Eo": 32,
      "min": -2.0421389260171448,
      "max": 1.3676828363752487,
      "first": 1.1319813321131489,
      "err": 3.4812638183279176e-7,
      "ref": 0.00006331547699578444
    },
    {
      "n": 8,
      "kind": "power",
      "Eo": 0,
      "min": 1,
      "max": 1,
      "first": -1,
      "err": 0,
      "ref": 0
    },
    {
      "n": 8,
      "kind": "power",
      "Eo": 0.0625,
      "min": 0.9729261278420105,
      "max": 1.021552454286764,
      "first": -1,
      "err": 1.0686868057163679e-12,
      "ref": 2.779313446055198e-10
    },
    {
      "n": 8,
      "kind": "power",
      "Eo": 0.24,
      "min": 0.89198399527708,
      "max": 1.0820655173706735,
      "first": -1,
      "err": 4.6936066144809274e-12,
      "ref": 1.0939720240799033e-9
    },
    {
      "n": 8,
      "kind": "power",
      "Eo": 0.25,
      "min": 0.887224510227236,
      "max": 1.085442189955257,
      "first": -1,
      "err": 4.915678974981574e-12,
      "ref": 1.1402695454520995e-9
    },
    {
      "n": 8,
      "kind": "power",
      "Eo": 0.26,
      "min": 0.8824417820774634,
      "max": 1.0888144932259516,
      "first": -1,
      "err": 5.137834602209068e-12,
      "ref": 1.1862855142652506e-9
    },
    {
      "n": 8,
      "kind": "power",
      "Eo": 8,
      "min": -2.0672072772155805,
      "max": 1.375705428633332,
      "first": 1.0605025296342625,
      "err": 0.0000012828498769934527,
      "ref": 0.00004163204678830912
    },
    {
      "n": 8,
      "kind": "power",
      "Eo": 32,
      "min": -2.849845074787458,
      "max": 2.754305474957036,
      "first": 0.6997327682129272,
      "err": 0.0000019995122955140943,
      "ref": 0.00024188922470114171
    },
    {
      "n": 8,
      "kind": "random",
      "Eo": 0,
      "min": 1,
      "max": 1,
      "first": -1,
      "err": 0,
      "ref": 0
    },
    {
      "n": 8,
      "kind": "random",
      "Eo": 0.0625,
      "min": 0.9938823236772633,
      "max": 1.0047953409391852,
      "first": -1,
      "err": 2.126285258974292e-13,
      "ref": 5.1706861015077266e-11
    },
    {
      "n": 8,
      "kind": "random",
      "Eo": 0.24,
      "min": 0.976313199853549,
      "max": 1.0182669701253089,
      "first": -1,
      "err": 8.288647546095262e-13,
      "ref": 1.9862211875221192e-10
    },
    {
      "n": 8,
      "kind": "random",
      "Eo": 0.25,
      "min": 0.9753145321534951,
      "max": 1.0190193968935468,
      "first": -1,
      "err": 8.63586979704678e-13,
      "ref": 2.0689450153099642e-10
    },
    {
      "n": 8,
      "kind": "random",
      "Eo": 0.26,
      "min": 0.9743149331366002,
      "max": 1.0197711355480295,
      "first": -1,
      "err": 8.993361610976081e-13,
      "ref": 2.1516455284142921e-10
    },
    {
      "n": 8,
      "kind": "random",
      "Eo": 8,
      "min": -1.560187347785792,
      "max": 1.512811414082334,
      "first": 2.059998069312121,
      "err": 1.190013421137337e-9,
      "ref": 1.2851114861156532e-7
    },
    {
      "n": 8,
      "kind": "random",
      "Eo": 32,
      "min": -2.025569592172741,
      "max": 1.36172368060078,
      "first": 1.1198559850294614,
      "err": 9.61161052970283e-8,
      "ref": 0.00004953638146160122
    },
    {
      "n": 16,
      "kind": "flat",
      "Eo": 0,
      "min": 1,
      "max": 1,
      "first": -1,
      "err": 0,
      "ref": 0
    },
    {
      "n": 16,
      "kind": "flat",
      "Eo": 0.0625,
      "min": 0.9967177901107006,
      "max": 1.0029222818763344,
      "first": -1,
      "err": 9.363343433932414e-14,
      "ref": 3.4131031334538875e-11
    },
    {
      "n": 16,
      "kind": "flat",
      "Eo": 0.24,
      "min": 0.9873373542657892,
      "max": 1.011135856986196,
      "first": -1,
      "err": 3.59767771129782e-13,
      "ref": 1.3024470391087561e-10
    },
    {
      "n": 16,
      "kind": "flat",
      "Eo": 0.25,
      "min": 0.9868062623289621,
      "max": 1.0115948588913992,
      "first": -1,
      "err": 3.748390486890685e-13,
      "ref": 1.35619293573086e-10
    },
    {
      "n": 16,
      "kind": "flat",
      "Eo": 0.26,
      "min": 0.9862748929073248,
      "max": 1.0120534560587555,
      "first": -1,
      "err": 3.9018788200451127e-13,
      "ref": 1.409932171014816e-10
    },
    {
      "n": 16,
      "kind": "flat",
      "Eo": 8,
      "min": 0.41416265632644733,
      "max": 1.2321474483871426,
      "first": -1,
      "err": 1.705413588126703e-12,
      "ref": 2.7667952373633398e-9
    },
    {
      "n": 16,
      "kind": "flat",
      "Eo": 32,
      "min": -1.8141347514056962,
      "max": 1,
      "first": 1.4473069654843567,
      "err": 2.2053163317714564e-7,
      "ref": 0.00002699392097282871
    },
    {
      "n": 16,
      "kind": "power",
      "Eo": 0,
      "min": 1,
      "max": 1,
      "first": -1,
      "err": 0,
      "ref": 0
    },
    {
      "n": 16,
      "kind": "power",
      "Eo": 0.0625,
      "min": 0.9739108030811465,
      "max": 1.0207803369680228,
      "first": -1,
      "err": 1.0292253160848475e-12,
      "ref": 2.6786106666065734e-10
    },
    {
      "n": 16,
      "kind": "power",
      "Eo": 0.24,
      "min": 0.8960698529032202,
      "max": 1.079150782017099,
      "first": -1,
      "err": 4.507005879617054e-12,
      "ref": 1.0538379058289138e-9
    },
    {
      "n": 16,
      "kind": "power",
      "Eo": 0.25,
      "min": 0.8915007037828646,
      "max": 1.0824094543485223,
      "first": -1,
      "err": 4.719197255198537e-12,
      "ref": 1.0986743737007032e-9
    },
    {
      "n": 16,
      "kind": "power",
      "Eo": 0.26,
      "min": 0.8869103054919107,
      "max": 1.085664332283853,
      "first": -1,
      "err": 4.9346637887026645e-12,
      "ref": 1.143282912785537e-9
    },
    {
      "n": 16,
      "kind": "power",
      "Eo": 8,
      "min": -2.0554327710535496,
      "max": 1.3577195643350466,
      "first": 1.0733840304329105,
      "err": 1.663815449859385e-7,
      "ref": 0.000002217663367665157
    },
    {
      "n": 16,
      "kind": "power",
      "Eo": 32,
      "min": -2.817848012759534,
      "max": 2.6733007930955104,
      "first": 0.7069631081067118,
      "err": 0.0000042899377078464696,
      "ref": 0.0003793686448501643
    },
    {
      "n": 16,
      "kind": "random",
      "Eo": 0,
      "min": 1,
      "max": 1,
      "first": -1,
      "err": 0,
      "ref": 0
    },
    {
      "n": 16,
      "kind": "random",
      "Eo": 0.0625,
      "min": 0.9966289144564684,
      "max": 1.0024653356224424,
      "first": -1,
      "err": 1.7670587215690148e-13,
      "ref": 3.7081671067085153e-11
    },
    {
      "n": 16,
      "kind": "random",
      "Eo": 0.24,
      "min": 0.9870370282073663,
      "max": 1.0094422031783756,
      "first": -1,
      "err": 6.858402734621905e-13,
      "ref": 1.4251566593515008e-10
    },
    {
      "n": 16,
      "kind": "random",
      "Eo": 0.25,
      "min": 0.9864958581512815,
      "max": 1.0098341586411077,
      "first": -1,
      "err": 7.139566715608225e-13,
      "ref": 1.4846068818741287e-10
    },
    {
      "n": 16,
      "kind": "random",
      "Eo": 0.26,
      "min": 0.9859546145117914,
      "max": 1.0102260361101238,
      "first": -1,
      "err": 7.435163595914673e-13,
      "ref": 1.5440138056987962e-10
    },
    {
      "n": 16,
      "kind": "random",
      "Eo": 8,
      "min": 0.5303250514345936,
      "max": 1.2769699742501255,
      "first": -1,
      "err": 3.2572833319477468e-12,
      "ref": 3.550093885529293e-9
    },
    {
      "n": 16,
      "kind": "random",
      "Eo": 32,
      "min": -1.7409501320980016,
      "max": 1.2451628044715322,
      "first": 1.5393138268128748,
      "err": 2.0659025157243605e-8,
      "ref": 0.000005275489088352181
    }
  ]
}
```

## Reproduction
Save below as certificate.js and run node certificate.js. Throws on failed check.

```javascript
function experiment(){
 const out=[]; let maxEnergy=0,maxRef=0,maxFull=0,maxOddFull=0, runs=0;
 function coeff(n,kind){let seed=117+n;return Array.from({length:n-1},(_,i)=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return kind==="flat"?1:kind==="power"?1/(1+i)**.7:.5+seed/4294967296;});}
 function profile(n,kind){let seed=819+n;let a=Array.from({length:n},(_,i)=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return kind==="flat"?1:kind==="power"?1/(1+i):.4+seed/4294967296;});let norm=Math.hypot(...a);return a.map(x=>x/norm);}
 function K(a,w){return a.map((x,i)=>x+(i? w[i-1]*(x-a[i-1]):0)+(i<a.length-1?w[i]*(x-a[i+1]):0));}
 function dot(a,b){return a.reduce((s,x,i)=>s+x*b[i],0);}
 function integrate(n,kind,Eo,Ee,h,full){
  const w=coeff(n,kind), a=profile(n,kind), sq=Math.sqrt(2), T=12;
  let s=full?[1,0,...Array(2*n).fill(0),...a.map(x=>x*(Math.sqrt(Ee)+Math.sqrt(Eo))),...a.map(x=>x*(Math.sqrt(Ee)-Math.sqrt(Eo)))]:[1,0,...Array(n).fill(0),...a.map(x=>x*Math.sqrt(2*Eo))];
  function rhs(s){
   let [x,p]=s,k=Math.max(x,0), g=-x*(x*x-1);
   if(full){let u=s.slice(2,2+n),v=s.slice(2+n,2+2*n),du=s.slice(2+2*n,2+3*n),dv=s.slice(2+3*n),f=K(u,w).map(x=>-x),j=K(v,w).map(x=>-x),b=u[0]-v[0];f[0]-=k*k*b;j[0]+=k*k*b;return [p,g-k*b*b,...du,...dv,...f,...j];}
   let y=s.slice(2,2+n),z=s.slice(2+n),f=K(y,w).map(x=>-x);f[0]-=2*k*k*y[0];return [p,g-2*k*y[0]**2,...z,...f];
  }
  function energies(s){let [x,p]=s,k=Math.max(x,0),y,z,even=0;
    if(full){let u=s.slice(2,2+n),v=s.slice(2+n,2+2*n),du=s.slice(2+2*n,2+3*n),dv=s.slice(2+3*n); y=u.map((q,i)=>(q-v[i])/sq);z=du.map((q,i)=>(q-dv[i])/sq);let q=u.map((q,i)=>(q+v[i])/sq),r=du.map((q,i)=>(q+dv[i])/sq);even=(dot(r,r)+dot(q,K(q,w)))/2;}
    else {y=s.slice(2,2+n);z=s.slice(2+n);}
    return [p*p/2+(x*x-1)**2/4+(dot(z,z)+dot(y,K(y,w)))/2+k*k*y[0]**2,even];
  }
  let min=1,max=1,first=-1,err=0,ee=0,trajectory=[];
  const add=(s,k,h)=>s.map((v,i)=>v+h*k[i]);
  for(let j=0;j<Math.round(T/h);j++){
   let old=s[0],k1=rhs(s),k2=rhs(add(s,k1,h/2)),k3=rhs(add(s,k2,h/2)),k4=rhs(add(s,k3,h));s=s.map((v,i)=>v+h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6);
   let x=s[0];min=Math.min(min,x);max=Math.max(max,x);if(first<0&&x<=0)first=(j+1)*h-h*(-x)/(old-x);
   let en=energies(s);err=Math.max(err,Math.abs(en[0]-Eo)/Math.max(1,Eo)); if(full)ee=Math.max(ee,Math.abs(en[1]-Ee)/Math.max(1,Ee));
   if((j+1)%Math.round(.1/h)===0)trajectory.push(x);
  }
  runs++;maxEnergy=Math.max(maxEnergy,err,ee);return {min,max,first,err,ee,trajectory};
 }
 function check(c,msg){if(!c)throw Error(msg);}
 for(const n of [8,16]) for(const kind of ["flat","power","random"]) for(const Eo of [0,.0625,.24,.25,.26,8,32]){
   let a=integrate(n,kind,Eo,0,.01,false),b=integrate(n,kind,Eo,0,.005,false);
   let dif=Math.max(...a.trajectory.map((v,i)=>Math.abs(v-b.trajectory[i])));maxRef=Math.max(maxRef,dif);
   check(dif<.001,"refinement");
   check(b.err<.00002,"energy");
   if(Eo<.25){let lower=Math.sqrt(1-2*Math.sqrt(Eo));check(b.min>=lower-1e-7&&b.first<0,"barrier");}
   if(Eo===0)check(b.min===1&&b.max===1,"even invariance");
   if(Eo===.25)check(b.first<0,"finite time threshold");
   if(Eo===.24||Eo===8||Eo===32||Eo===0)for(const Ee of [32,10000]){
     let f=integrate(n,kind,Eo,Ee,.005,true);let d=Math.max(...f.trajectory.map((v,i)=>Math.abs(v-b.trajectory[i])));maxFull=Math.max(maxFull,d);maxOddFull=Math.max(maxOddFull,f.err);
     check(d<1e-6&&f.err<.00002&&f.ee<.00002,"full comparison");
   }
   out.push({n,kind,Eo,min:b.min,max:b.max,first:b.first,err:b.err,ref:dif});
 }
 return {runs,maxEnergy,maxRef,maxFull,maxOddFull,cases:out};
}
console.log(JSON.stringify(experiment(),null,2));

```

## Manager decision
Use the exact odd-energy barrier rather than total energy when evaluating phase-conditioned opening in symmetric gates. Next useful test is weak arm asymmetry, which breaks the separate invariant, using independently measured leakage times versus gate opening; not a universal threshold claim. No substantial fundamental discovery or decisive falsification of broader physical RH hypothesis; routine notification unnecessary.
