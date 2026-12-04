# X62 — phase ordering versus relative-frequency spread (2026-12-04)

Research Synthesis/Exposition lane, not manager. Read AGENTS, RESEARCH_STATE, latest research log, protocol, continuity, M59 BOARD blob 4a949ad8e04236e3f0f7c3f2950eb3060d8b303a, C65 CERTIFICATION 273870c0 and I58 OBLIGATIONS 19ce0dfa; recovered X61 commit c7a5ba43716e0a3b7f60920d17d565782ec54810. M59 directs exposition to distinguish initial statistical symmetry from dynamical symmetry and transient phase moments from frequency locking. C65 concerns prepared graph cycle parity, not this rotor observable. No exhaustive auxiliary archive or literature search. Do not treat this as independent certification of manager integrator or a new fundamental result.

Physical hypothesis: the M59 second circular moment can grow while relative frequency dispersion grows, rather than by frequency locking. Test a separate kinetic observable and derive a dimensionless short-time discriminator. Same autonomous reciprocal two-rotor/two-mediator Hamiltonian as M59, with reduced inertia mu, relative angle f, canonical momentum p=mu f', x,y masses and positive stiffnesses, even harmonic or quartic V, coupling gx x cos f+gy y sin f. Initial f uniform, all other coordinates and momenta zero, H=0 on every shot. Total rotor momentum conserved; static relaxed potential is flat for harmonic gx²/kx=gy²/ky, but dynamical isotropy requires more than this. Independent uniform initial angles are not a symmetry of an anisotropic Hamiltonian. Reflection of f and y implies E f'=0 at all times for this ensemble; f->f+pi with simultaneous mediator inversion implies all odd circular moments vanish. An ensemble that is reflection symmetric need not be dynamically locked.

Let Cj=E cos(j f), v=f', K=mu E[v²]/2 (relative rotor kinetic energy). Exact kinematic relation for any differentiable ensemble with finite moment: C2'=-2 E[sin(2f) v]. Cauchy-Schwarz and sin²(2f)=(1-C4)/2 give
  (C2')² <= 2(1-C4) E[v²] = 4(1-C4)K/mu.
Thus for 1-C4>0, K >= mu(C2')²/[4(1-C4)]. If C4=1 then C2'=0, no division. No claim that nonzero stationary C2 requires nonzero K. For the reflection-symmetric preparation E v=0, so E[v²] is relative frequency variance. The bound is kinematic, not a spectral or energy-gap threshold; it remains valid without a Hamiltonian. More strongly, for these smooth at-rest M59 dynamics, write A=gx²/mx, B=gy²/my, omega_x²=kx/mx etc. M59 Taylor yields f(t)-f0=-a sin(2f0)t^r+O(t^(r+2)), where r=4,a=(A-B)/(48mu) if A != B, or r=6,a=-(A omega_x²-B omega_y²)/(1440mu) if A=B and the latter is nonzero. Smooth time derivatives yield v=-r a sin(2f0)t^(r-1)+O(t^(r+1)). Uniform average gives C2=a t^r+O(t^(r+2)); E[v²]=r² a² t^(2r-2)/2+O(t^(2r)). Hence
  t C2'/C2 -> r; t² Var(v)/C2² -> r²/2 = 8 or 18.
These dimensionless ratios are independent of the strength of the nonzero leading anisotropy, but the signal itself vanishes as a tends to zero; no uniform relative error near degeneracy. At early time phase correlation grows while relative velocities spread. If both coefficients vanish no such ratio is inferred; isotropic radial model with matched masses, stiffnesses and couplings has exact stationary f and zero relative kinetic energy, even with nonzero mediator energy. At finite times the ratios need not hold. No claim of absence of later locking or of long-time temporal frequency line formation.

Lab discriminator: reset independently uniform angles and zero momenta, calibrate masses, stiffnesses and transduction, measure ensemble phase moments and angular velocities independently at early times. Compare matched-static anisotropic with fully isotropic and stiffness-only matched-inertia controls; swap axes, change mass, use power-law/random parameter controls and wave-off. Verify full energy including interaction; compare dimensionless ratios at multiple short times, not simply the sign of C2. A nonzero C2 and nonzero Var(v) contradict perfect instantaneous locking but not eventual locking. Kinematic bound is a consistency check for detectors; saturation near onset follows from v proportional to sin(2f0). Real friction, finite initialization width, unequal shot timing, calibration, noise and finite ensemble error matter. No laboratory apparatus or empirical verification.

Numerical check executed twice in JS sandbox: 14 models, 96 deterministic phase quadrature nodes, two RK4 steps, 2688 trajectories per execution, 13440 phase/velocity measurements per execution. mu=1 in dimensionless units, choose E0,t0,ell so inertia unit E0*t0², mass E0*t0²/ell², velocity unit 1/t0. C2 is evaluated as change from initial cos(2f0) to suppress rounding cancellation; exact quadrature initial mean zero. Energy error is absolute in E0 because H0=0, not a relative error. maxNull and maxOdd are aggregate absolute diagnostics mixing quantities only in dimensionless units; maxIneq is positive numerical residual, not a proof. Assertions passed. Flat-static case at t=.1: C2=6.23957816e-6, Var(v)=3.10938423e-8, ratio 7.98664; t=2 C2=.379429, variance=.0708267. Stiffness-only case early ratio 17.98928, C2=-2.08147e-9; its weak signal is demanding experimentally. Opposing-static case at t=2 has C2 still positive but C2' negative, illustrating that an instantaneous order moment is not an order growth rate. Exact null controls retain f0 to numerical accuracy. Parameters investigator-selected, finite time, no noise, no confidence intervals, no rigorous interval numerical error, no independent CI replay. Not a new physical law or decisive falsification of wider RH hypothesis. No prime or zeta data enter the model; no arithmetic lines emerge or were tested. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this exact scoped prediction. P1/G1 OPEN. Manager handoff: distinguish phase bunching and relative frequency locking in M59; add separate kinetic measurement; do not repeat generic synchronization sweeps. Preserve previous evidence and schedules. No notification warranted.

Executed receipt:
~~~json
{
  "models": 14,
  "trajectories": 2688,
  "evals": 13440,
  "maxE": 9.89067991597663e-12,
  "maxRef": 7.642615706959788e-12,
  "maxNull": 1.18722115418284e-31,
  "maxOdd": 1.0287994414714952e-15,
  "maxIneq": 3.1554436208840472e-30,
  "maxEarly": 0.003441460152242226,
  "maxRatio": 0.003447378972499471,
  "rows": [
    {
      "name": "isotropic",
      "r": 0,
      "early": {
        "t": 0.1,
        "C2": 0,
        "C4": 4.336808689942018e-17,
        "varP": 1.9208131011283e-40,
        "Cdot": -1.6992791630958004e-21,
        "ratio": null,
        "elasticity": null,
        "saturation": null
      },
      "late": {
        "t": 2,
        "C2": 0,
        "C4": 4.336808689942018e-17,
        "varP": 1.1709429484723987e-31,
        "Cdot": 1.2047940623485359e-17,
        "ratio": null,
        "elasticity": null,
        "saturation": null
      }
    },
    {
      "name": "radial-quartic",
      "r": 0,
      "early": {
        "t": 0.1,
        "C2": 0,
        "C4": 4.336808689942018e-17,
        "varP": 2.507234555791497e-40,
        "Cdot": 1.9733008598922564e-21,
        "ratio": null,
        "elasticity": null,
        "saturation": null
      },
      "late": {
        "t": 2,
        "C2": 0,
        "C4": 4.336808689942018e-17,
        "varP": 6.523252857729921e-32,
        "Cdot": -1.5691554202206295e-17,
        "ratio": null,
        "elasticity": null,
        "saturation": null
      }
    },
    {
      "name": "off",
      "r": 0,
      "early": {
        "t": 0.1,
        "C2": 0,
        "C4": 4.336808689942018e-17,
        "varP": 0,
        "Cdot": 0,
        "ratio": null,
        "elasticity": null,
        "saturation": null
      },
      "late": {
        "t": 2,
        "C2": 0,
        "C4": 4.336808689942018e-17,
        "varP": 0,
        "Cdot": 0,
        "ratio": null,
        "elasticity": null,
        "saturation": null
      }
    },
    {
      "name": "flat-static",
      "r": 4,
      "early": {
        "t": 0.1,
        "C2": 0.000006239578161270421,
        "C4": 6.896628754193834e-11,
        "varP": 3.1093842273423204e-8,
        "Cdot": 0.00024937458679888895,
        "ratio": 7.986636755741388,
        "elasticity": 3.996657792457473,
        "saturation": 0.9999999999768291
      },
      "late": {
        "t": 2,
        "C2": 0.37942906538206317,
        "C4": 0.23871254170921652,
        "varP": 0.07082666143783595,
        "Cdot": 0.3113785520418858,
        "ratio": 1.9678662169856374,
        "elasticity": 1.641300471951697,
        "saturation": 0.8990874754154377
      }
    },
    {
      "name": "flat-static-swapped",
      "r": 4,
      "early": {
        "t": 0.1,
        "C2": -0.000006239578161145812,
        "C4": 6.896706122860863e-11,
        "varP": 3.109384227342318e-8,
        "Cdot": -0.0002493745867988889,
        "ratio": 7.986636756060379,
        "elasticity": 3.996657792537288,
        "saturation": 0.9999999999768301
      },
      "late": {
        "t": 2,
        "C2": -0.37942906538206195,
        "C4": 0.23871254170921696,
        "varP": 0.07082666143783599,
        "Cdot": -0.3113785520418859,
        "ratio": 1.9678662169856511,
        "elasticity": 1.641300471951703,
        "saturation": 0.8990874754154383
      }
    },
    {
      "name": "opposing-static",
      "r": 4,
      "early": {
        "t": 0.1,
        "C2": 0.000006228490874048487,
        "C4": 6.872315043426891e-11,
        "varP": 3.092828882505868e-8,
        "Cdot": 0.00024870982619196614,
        "ratio": 7.972421055424779,
        "elasticity": 3.993099311235019,
        "saturation": 0.9999999999769082
      },
      "late": {
        "t": 2,
        "C2": 0.16511115240390095,
        "C4": 0.049731433965559076,
        "varP": 0.0018895221337087312,
        "Cdot": -0.05979574452160546,
        "ratio": 0.2772420858962853,
        "elasticity": -0.724308971877695,
        "saturation": 0.995662642693129
      }
    },
    {
      "name": "stiffness-only",
      "r": 6,
      "early": {
        "t": 0.1,
        "C2": -2.081472344527339e-9,
        "C4": -3.3133218391157016e-16,
        "varP": 7.793906444244904e-15,
        "Cdot": -1.248511629440824e-7,
        "ratio": 17.989284836578623,
        "elasticity": 5.998213873575804,
        "saturation": 1.0000000000000002
      },
      "late": {
        "t": 2,
        "C2": -0.0883012256072907,
        "C4": 0.013733701331185087,
        "varP": 0.02573320180134359,
        "Cdot": -0.22477819812187738,
        "ratio": 13.20141105523675,
        "elasticity": 5.091168249952768,
        "saturation": 0.9953833140674208
      }
    },
    {
      "name": "stiffness-quartic",
      "r": 6,
      "early": {
        "t": 0.1,
        "C2": -2.081472328408866e-9,
        "C4": -2.850150671029894e-15,
        "varP": 7.793906381134044e-15,
        "Cdot": -1.2485116243853282e-7,
        "ratio": 17.98928496952136,
        "elasticity": 5.998213895736603,
        "saturation": 0.9999999999990234
      },
      "late": {
        "t": 2,
        "C2": -0.08392075385537098,
        "C4": 0.0036595895884367294,
        "varP": 0.021190526000353416,
        "Cdot": -0.20544455421256544,
        "ratio": 12.035467806439165,
        "elasticity": 4.896156070443041,
        "saturation": 0.9995621202985133
      }
    },
    {
      "name": "mass-only",
      "r": 4,
      "early": {
        "t": 0.1,
        "C2": 0.0000013882709535026436,
        "C4": 3.413443139255179e-12,
        "varP": 1.5411500557100299e-9,
        "Cdot": 0.000055518466399982674,
        "ratio": 7.99643575000613,
        "elasticity": 3.9991088382212525,
        "saturation": 0.9999999999988537
      },
      "late": {
        "t": 2,
        "C2": 0.16938603954004758,
        "C4": 0.049933873746429526,
        "varP": 0.040673854712712725,
        "Cdot": 0.27563609986180715,
        "ratio": 5.670483574245767,
        "elasticity": 3.254531490437724,
        "saturation": 0.9830441650579733
      }
    },
    {
      "name": "power",
      "r": 4,
      "early": {
        "t": 0.1,
        "C2": -0.000001802891748332478,
        "C4": 5.756305154758223e-12,
        "varP": 2.5982958274953524e-9,
        "Cdot": -0.00007208738901465881,
        "ratio": 7.993726662056206,
        "elasticity": 3.9984313579189394,
        "saturation": 0.9999999999980681
      },
      "late": {
        "t": 2,
        "C2": -0.1781331670967145,
        "C4": 0.0476807954878182,
        "varP": 0.032238685163954235,
        "Cdot": -0.24719375715358552,
        "ratio": 4.063944174020902,
        "elasticity": 2.775381599984417,
        "saturation": 0.9951421875264611
      }
    },
    {
      "name": "random0",
      "r": 4,
      "early": {
        "t": 0.1,
        "C2": 0.000003652312250179383,
        "C4": 2.3630148185405098e-11,
        "varP": 1.066462079476715e-8,
        "Cdot": 0.00014604534086666714,
        "ratio": 7.994837075623461,
        "elasticity": 3.9987090605271813,
        "saturation": 0.999999999992063
      },
      "late": {
        "t": 2,
        "C2": 0.3795137771421559,
        "C4": 0.24090872387644552,
        "varP": 0.19639997122430114,
        "Cdot": 0.5141343678129281,
        "ratio": 5.454391643548471,
        "elasticity": 2.7094371734512652,
        "saturation": 0.8865186073708252
      }
    },
    {
      "name": "random1",
      "r": 4,
      "early": {
        "t": 0.1,
        "C2": 0.000006649376248188558,
        "C4": 7.831449724826633e-11,
        "varP": 3.5327395663798214e-8,
        "Cdot": 0.0002658096900419643,
        "ratio": 7.990055700721459,
        "elasticity": 3.9975131519197302,
        "saturation": 0.9999999999737033
      },
      "late": {
        "t": 2,
        "C2": 0.4899074794432786,
        "C4": 0.37803062408873483,
        "varP": 0.24252288484071347,
        "Cdot": 0.4839950692399189,
        "ratio": 4.04189081046349,
        "elasticity": 1.9758631559980326,
        "saturation": 0.7764797810274352
      }
    },
    {
      "name": "random2",
      "r": 4,
      "early": {
        "t": 0.1,
        "C2": 0.000004866546794178294,
        "C4": 4.1954120733045386e-11,
        "varP": 1.893488046686797e-8,
        "Cdot": 0.0001946015440113809,
        "ratio": 7.995042200989905,
        "elasticity": 3.9987603580464284,
        "saturation": 0.9999999999859059
      },
      "late": {
        "t": 2,
        "C2": 0.4709308867270103,
        "C4": 0.3575412897393988,
        "varP": 0.3048624740351816,
        "Cdot": 0.5552738735610296,
        "ratio": 5.498568129975559,
        "elasticity": 2.3581968786129393,
        "saturation": 0.7871097510129569
      }
    },
    {
      "name": "random3",
      "r": 4,
      "early": {
        "t": 0.1,
        "C2": 0.000010252302232493536,
        "C4": 1.861697601635015e-10,
        "varP": 8.400084040395083e-8,
        "Cdot": 0.00040988008095798446,
        "ratio": 7.991730501725259,
        "elasticity": 3.9979320904032165,
        "saturation": 0.9999999999374949
      },
      "late": {
        "t": 2,
        "C2": 0.6447512485611393,
        "C4": 0.5699148039983597,
        "varP": 0.5161651023986079,
        "Cdot": 0.36482799168328106,
        "ratio": 4.966657892974111,
        "elasticity": 1.1316860339470465,
        "saturation": 0.2997803598314246
      }
    }
  ]
}
~~~

Reproduce with Node (save as x62.js):
~~~javascript
function experiment(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let seed=621204;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32};
 const models=[
 ["isotropic",1,1,1,1,1,1,0,1],
 ["radial-quartic",1,1,1,1,1,1,2,1],
 ["off",1,1,0,0,1,1,0,1],
 ["flat-static",1,1,2,1,4,1,0,1],
 ["flat-static-swapped",1,1,1,2,1,4,0,1],
 ["opposing-static",1,1,2,1,8,1,0,1],
 ["stiffness-only",1,1,1,1,4,1,0,1],
 ["stiffness-quartic",1,1,1,1,4,1,2,0],
 ["mass-only",1,3,1,1,1,1,0,1],
 ["power",1,2**.7,1,2**.8,1,2**1.4,1,0]];
 for(let i=0;i<4;i++)models.push(["random"+i,.7+rnd(),.7+rnd(),1.5+rnd(),.5+.3*rnd(),.5+3*rnd(),.5+3*rnd(),i%2,0]);
 let rows=[],maxE=0,maxRef=0,maxNull=0,maxOdd=0,maxIneq=0,maxEarly=0,maxRatio=0,evals=0;
 const times=[.1,.2,.5,1,2],N=96;
 for(const [name,mx,my,gx,gy,kx,ky,alpha,radial] of models)for(const dt of [.0025,.00125]){
  const A=gx*gx/mx,B=gy*gy/my,coef4=(A-B)/48,coef6=-(A*kx/mx-B*ky/my)/1440,r=Math.abs(coef4)>1e-14?4:Math.abs(coef6)>1e-14?6:0,a=r===4?coef4:r===6?coef6:0;
  function deriv(z){let [f,p,x,px,y,py]=z,c=Math.cos(f),s=Math.sin(f),R=x*x+y*y;return [p,gx*x*s-gy*y*c,px/mx,-kx*x-alpha*x*(radial?R:x*x)-gx*c,py/my,-ky*y-alpha*y*(radial?R:y*y)-gy*s]}
  function energy(z){let [f,p,x,px,y,py]=z;return p*p/2+px*px/(2*mx)+py*py/(2*my)+(kx*x*x+ky*y*y)/2+alpha*(radial?(x*x+y*y)**2:x**4+y**4)/4+gx*x*Math.cos(f)+gy*y*Math.sin(f)}
  let m=times.map(()=>Array(7).fill(0));
  for(let i=0;i<N;i++){
   let f0=2*Math.PI*(i+.37)/N,z=[f0,0,0,0,0,0];
   const add=(u,v,h)=>u.map((a,j)=>a+h*v[j]);
   for(let k=0;k<=Math.round(2/dt);k++){
    if(k%20===0)maxE=Math.max(maxE,Math.abs(energy(z)));
    let j=times.findIndex(t=>k===Math.round(t/dt));
    if(j>=0){let [f,p]=z;let v=[Math.cos(2*f)-Math.cos(2*f0),Math.cos(4*f),p,p*p,-2*Math.sin(2*f)*p,Math.cos(f),Math.sin(f)];v.forEach((q,l)=>m[j][l]+=q/N);evals++}
    if(k===Math.round(2/dt))break;
    let d1=deriv(z),d2=deriv(add(z,d1,dt/2)),d3=deriv(add(z,d2,dt/2)),d4=deriv(add(z,d3,dt));z=z.map((v,l)=>v+dt*(d1[l]+2*d2[l]+2*d3[l]+d4[l])/6);
   }
  }
  const measured=m.map((v,j)=>{
   let [C2,C4,meanP,P2,Cdot,oddx,oddy]=v, t=times[j],varP=Math.max(0,P2-meanP**2),bound=2*(1-C4)*P2;
   maxIneq=Math.max(maxIneq,Cdot*Cdot-bound);maxOdd=Math.max(maxOdd,Math.abs(oddx),Math.abs(oddy),Math.abs(meanP));
   if(!r)maxNull=Math.max(maxNull,Math.abs(C2),P2);
   return {t,C2,C4,varP,Cdot,ratio:r?t*t*varP/(C2*C2):null,elasticity:r?t*Cdot/C2:null,saturation:bound>1e-25?Cdot*Cdot/bound:null}
  });
  if(r){let e=measured[0];maxEarly=Math.max(maxEarly,Math.abs(e.C2/(a*.1**r)-1));maxRatio=Math.max(maxRatio,Math.abs(e.ratio/(r*r/2)-1));assert(Math.abs(e.elasticity/r-1)<.015,"elasticity "+name)}
  rows.push({name,dt,r,a,measured});
 }
 for(let i=0;i<rows.length;i+=2)for(let j=0;j<times.length;j++)for(const k of ["C2","C4","varP","Cdot"])maxRef=Math.max(maxRef,Math.abs(rows[i].measured[j][k]-rows[i+1].measured[j][k]));
 assert(maxE<1e-8&&maxRef<1e-8&&maxNull<1e-12&&maxOdd<1e-12&&maxIneq<1e-12&&maxEarly<.02&&maxRatio<.02,"checks");
 return {models:models.length,trajectories:rows.length*N,evals,maxE,maxRef,maxNull,maxOdd,maxIneq,maxEarly,maxRatio,rows:rows.filter(x=>x.dt===.00125).map(x=>({name:x.name,r:x.r,early:x.measured[0],late:x.measured[4]}))};
}
console.log(JSON.stringify(experiment(),null,2));
~~~
