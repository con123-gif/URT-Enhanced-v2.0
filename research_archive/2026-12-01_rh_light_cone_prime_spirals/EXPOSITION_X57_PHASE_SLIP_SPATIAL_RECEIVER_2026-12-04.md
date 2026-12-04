# X57 — spatial phase-slip receiver and hidden winding control (2026-12-04)

Handoff to RH Light Cone Manager Bot, exposition lane only. Read AGENTS 8db0201d, leading state d5399d3e, log 84ce8d89, protocol ca67d897, leading continuity protocol, M54 commit 91f42df8 and X56 commit 6f4f907d. Latest separate Cathedral CI e8d045d3 reports PASS, run 47233781108; not certification of this RH lane. M54 owns nonlinear phase-slip dynamics and next constrained-charge bound; X57 owns finite detector readout, not independent numerical certification of M54. Other auxiliary archives not exhaustively searched. No board, gates, protected workflows or schedules changed.

## Hypothesis / physical discriminator

Finite spatial sampling of a two-component elastic ring can incorrectly report phase degree; even exact samples can conceal a zero or entire winding. Can independently bounded strain energy and calibrated displacement error certify instantaneous phase circulation? Use M54 dimensionless circumference L=2pi, z complex, positive gradient energy (1/2) integral |z_x|^2 dx. Restore physical units with length ell, amplitude z0, energy scale mu c^2 z0^2/ell. The probe does not assume prime or zeta frequencies or RH.

On a cell of dimensionless length h, let measured endpoints A,B differ from true endpoints by at most eps each. Let I be an independently validated upper bound on integral_cell |z_x|^2 dx. Every point on the true cell curve satisfies |z-A|+|z-B| <= sqrt(h I)+2 eps by arc length and Cauchy-Schwarz. If |A|+|B| > sqrt(h I)+2 eps, this closed convex ellipse excludes the origin and contains both the true curve and measured chord (triangle inequality guarantees the focal separation is at most the budget). Straight interpolation between the true field and piecewise linear measured polygon stays in the ellipse on every cell; the interpolations agree at shared endpoints. Thus if every cell passes, the true field is nowhere zero and its exact winding equals the measured polygon winding. This is a sufficient spatial certificate, not necessary. A global conservative total energy upper bound E supplies I<=2E for a nonnegative potential/kinetic model. If only the strain energy is measured, use its upper bound directly. No temporal interpolation or guaranteed detection of intermediate slips follows. A pair of certified snapshots of different winding forces at least one intervening zero for continuous time evolution; equal winding cannot rule out a pair of slips.

Sharp obstruction with endpoints both 1: a path going to zero and back with constant speed requires I=4/h and is indistinguishable from the constant path by endpoint samples alone. For r>0 a path from 1 to r on the real axis, one positively oriented circle of radius r, then back to 1, has winding 1 and constant-speed gradient integral (2(1-r)+2pi r)^2/h. It approaches 4/h as r tends to zero, so even exact endpoint measurements cannot improve the general zero-exclusion threshold 4/h; both are admissible H1 configurations (corners can be rounded with arbitrarily small energy change away from the zero). Other cells constant. This is a finite sampling limitation, not a dynamical claim of capture. Winding and Noether charge are distinct.

## Executed model and controls

Free autonomous wave equation z_tt=z_xx, modes k nonzero integers fixed by the ring boundary, with z=1+sum a exp(i(k x-|k|t+p)). This is an exact evolving physical model, energy conserved by Fourier orthogonality; integral |z_x|^2=L sum k^2 a^2 is independently time-invariant in these traveling mode preparations (one mode per signed k). Five ellipse configurations including reversed, subcritical and near-touch controls; three generic power-law initial mode amplitude profiles and four seeded random profiles. These power laws are spectral preparation controls, NOT nonlinear constitutive laws. Exact ellipse winding from origin containment; general wave controls reference winding certified on 2048 samples using the same rigorous bound (not independent of the bound, but independent resolution). A convenient local analytic upper bound on sqrt(h I) is h(|z_x(mid)|+h/2 sum k^2 |a|), from a global second derivative bound, not a fitted strain measurement. Compare local noiseless, global noiseless (using exact total gradient, more optimistic than total energy) and local with bounded 0.005 absolute displacement noise. Random directions uniform, radii sqrt-uniform. 160 times per group, offset from symmetric endpoints. Numerical certification uses a 1e-12 margin, not outward-rounded interval arithmetic. Exact theorem above independent of finite test.

Executed JavaScript certificate (functions sandbox, not CI), reproduce with Node:
```javascript
function experiment(){
 const pi=Math.PI,L=2*pi;let seed=571204;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const abs=z=>Math.hypot(...z),add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
 function field(modes,x,t,order=0){let z=order?[0,0]:[1,0];for(const [k,a,p] of modes){let th=k*x-Math.abs(k)*t+p+order*pi/2;let amp=a*k**order;z=add(z,[amp*Math.cos(th),amp*Math.sin(th)])}return z}
 function winding(z){let sum=0;for(let j=0;j<z.length;j++){let a=z[j],b=z[(j+1)%z.length];sum+=Math.atan2(a[0]*b[1]-a[1]*b[0],a[0]*b[0]+a[1]*b[1])}return Math.round(sum/L)}
 function receive(modes,t,N,eps,noise,local){let h=L/N;let M2=modes.reduce((s,[k,a])=>s+k*k*Math.abs(a),0),I=L*modes.reduce((s,[k,a])=>s+k*k*a*a,0);
 let z=Array.from({length:N},(_,j)=>{let v=field(modes,j*h,t);if(noise){let r=eps*Math.sqrt(rand()),p=L*rand();v=add(v,[r*Math.cos(p),r*Math.sin(p)])}return v});
 let margin=Infinity;
 for(let j=0;j<N;j++){let budget=local?h*(abs(field(modes,(j+.5)*h,t,1))+h*M2/2):Math.sqrt(h*I);margin=Math.min(margin,abs(z[j])+abs(z[(j+1)%N])-budget-2*eps)}
 return {cert:margin>1e-12,w:winding(z),margin}
 }
 let cases=[{name:"ellipse",a:.8,b:.5},{name:"reversed",a:.5,b:.8},{name:"subcritical",a:.4,b:.3},{name:"narrow",a:.53,b:.49},{name:"near_touch",a:.5005,b:.4999}];
 let groups=cases.map(c=>({name:c.name,modes:[[1,c.a,pi/2],[-1,c.b,pi/2]],exact:t=>{let alpha=pi/2-t;return Math.cos(alpha)**2/(c.a+c.b)**2+Math.sin(alpha)**2/(c.a-c.b)**2<1?Math.sign(c.a-c.b):0}}));
 for(let q of [1.2,2,3]){let modes=[];for(let k=1;k<=7;k++)for(let sign of [-1,1])modes.push([sign*k,.55/k**q,L*rand()]);groups.push({name:"power_spectrum_"+q,modes})}
 for(let j=0;j<4;j++){let modes=[];for(let k=1;k<=5;k++)for(let sign of [-1,1])modes.push([sign*k,.35*rand(),L*rand()]);groups.push({name:"random_"+j,modes})}
 let rows=[],truthUnavailable=0,totalFalse=0,rawWrong=0;
 for(let g of groups){let stats={};for(let N of [8,16,32,64])stats[N]={samples:0,global:0,local:0,noisy:0,rawWrong:0};
 for(let j=0;j<160;j++){let t=L*(j+.371)/160;let ref=g.exact?{cert:true,w:g.exact(t)}:receive(g.modes,t,2048,0,false,true);if(!ref.cert){truthUnavailable++;continue}
 for(let N of [8,16,32,64]){let a=receive(g.modes,t,N,0,false,false),b=receive(g.modes,t,N,0,false,true),c=receive(g.modes,t,N,.005,true,true),s=stats[N];s.samples++;s.global+=a.cert;s.local+=b.cert;s.noisy+=c.cert;s.rawWrong+=c.w!==ref.w;for(let v of [a,b,c])if(v.cert&&v.w!==ref.w)totalFalse++;}}
 for(let [N,s] of Object.entries(stats)){rawWrong+=s.rawWrong;rows.push({name:g.name,N:+N,...s})}}
 if(totalFalse)throw Error("false certificate");
 let hidden=[0,.001,.01,.1,1].map(r=>({r,w:r>0?1:null,relativeGradientEnergy:(2*(1-r)+L*r)**2/4,certificate:false}));
 let aggregate=[8,16,32,64].map(N=>{let a={N,samples:0,global:0,local:0,noisy:0,rawWrong:0};for(let r of rows.filter(x=>x.N===N))for(let k of Object.keys(a).filter(x=>x!=="N"))a[k]+=r[k];return a});
 return {groups:groups.length,truthUnavailable,totalFalse,rawWrong,aggregate,rows,hidden};
}
console.log(JSON.stringify(experiment(),null,2));
```
Results:
```json
{
  "groups": 12,
  "truthUnavailable": 0,
  "totalFalse": 0,
  "rawWrong": 138,
  "aggregate": [
    {
      "N": 8,
      "samples": 1920,
      "global": 338,
      "local": 650,
      "noisy": 648,
      "rawWrong": 75
    },
    {
      "N": 16,
      "samples": 1920,
      "global": 510,
      "local": 964,
      "noisy": 961,
      "rawWrong": 42
    },
    {
      "N": 32,
      "samples": 1920,
      "global": 732,
      "local": 1500,
      "noisy": 1478,
      "rawWrong": 16
    },
    {
      "N": 64,
      "samples": 1920,
      "global": 828,
      "local": 1784,
      "noisy": 1766,
      "rawWrong": 5
    }
  ],
  "rows": [
    {
      "name": "ellipse",
      "N": 8,
      "samples": 160,
      "global": 0,
      "local": 80,
      "noisy": 80,
      "rawWrong": 2
    },
    {
      "name": "ellipse",
      "N": 16,
      "samples": 160,
      "global": 18,
      "local": 132,
      "noisy": 132,
      "rawWrong": 0
    },
    {
      "name": "ellipse",
      "N": 32,
      "samples": 160,
      "global": 70,
      "local": 152,
      "noisy": 148,
      "rawWrong": 0
    },
    {
      "name": "ellipse",
      "N": 64,
      "samples": 160,
      "global": 94,
      "local": 158,
      "noisy": 154,
      "rawWrong": 0
    },
    {
      "name": "reversed",
      "N": 8,
      "samples": 160,
      "global": 0,
      "local": 80,
      "noisy": 80,
      "rawWrong": 2
    },
    {
      "name": "reversed",
      "N": 16,
      "samples": 160,
      "global": 18,
      "local": 132,
      "noisy": 132,
      "rawWrong": 0
    },
    {
      "name": "reversed",
      "N": 32,
      "samples": 160,
      "global": 70,
      "local": 152,
      "noisy": 147,
      "rawWrong": 0
    },
    {
      "name": "reversed",
      "N": 64,
      "samples": 160,
      "global": 94,
      "local": 158,
      "noisy": 154,
      "rawWrong": 0
    },
    {
      "name": "subcritical",
      "N": 8,
      "samples": 160,
      "global": 104,
      "local": 160,
      "noisy": 160,
      "rawWrong": 0
    },
    {
      "name": "subcritical",
      "N": 16,
      "samples": 160,
      "global": 130,
      "local": 160,
      "noisy": 160,
      "rawWrong": 0
    },
    {
      "name": "subcritical",
      "N": 32,
      "samples": 160,
      "global": 160,
      "local": 160,
      "noisy": 160,
      "rawWrong": 0
    },
    {
      "name": "subcritical",
      "N": 64,
      "samples": 160,
      "global": 160,
      "local": 160,
      "noisy": 160,
      "rawWrong": 0
    },
    {
      "name": "narrow",
      "N": 8,
      "samples": 160,
      "global": 72,
      "local": 132,
      "noisy": 132,
      "rawWrong": 0
    },
    {
      "name": "narrow",
      "N": 16,
      "samples": 160,
      "global": 96,
      "local": 152,
      "noisy": 152,
      "rawWrong": 0
    },
    {
      "name": "narrow",
      "N": 32,
      "samples": 160,
      "global": 116,
      "local": 156,
      "noisy": 156,
      "rawWrong": 0
    },
    {
      "name": "narrow",
      "N": 64,
      "samples": 160,
      "global": 128,
      "local": 160,
      "noisy": 158,
      "rawWrong": 0
    },
    {
      "name": "near_touch",
      "N": 8,
      "samples": 160,
      "global": 74,
      "local": 136,
      "noisy": 134,
      "rawWrong": 0
    },
    {
      "name": "near_touch",
      "N": 16,
      "samples": 160,
      "global": 100,
      "local": 154,
      "noisy": 152,
      "rawWrong": 0
    },
    {
      "name": "near_touch",
      "N": 32,
      "samples": 160,
      "global": 120,
      "local": 158,
      "noisy": 158,
      "rawWrong": 0
    },
    {
      "name": "near_touch",
      "N": 64,
      "samples": 160,
      "global": 132,
      "local": 160,
      "noisy": 160,
      "rawWrong": 0
    },
    {
      "name": "power_spectrum_1.2",
      "N": 8,
      "samples": 160,
      "global": 0,
      "local": 0,
      "noisy": 0,
      "rawWrong": 11
    },
    {
      "name": "power_spectrum_1.2",
      "N": 16,
      "samples": 160,
      "global": 0,
      "local": 0,
      "noisy": 0,
      "rawWrong": 2
    },
    {
      "name": "power_spectrum_1.2",
      "N": 32,
      "samples": 160,
      "global": 0,
      "local": 118,
      "noisy": 116,
      "rawWrong": 2
    },
    {
      "name": "power_spectrum_1.2",
      "N": 64,
      "samples": 160,
      "global": 0,
      "local": 144,
      "noisy": 144,
      "rawWrong": 2
    },
    {
      "name": "power_spectrum_2",
      "N": 8,
      "samples": 160,
      "global": 34,
      "local": 0,
      "noisy": 0,
      "rawWrong": 2
    },
    {
      "name": "power_spectrum_2",
      "N": 16,
      "samples": 160,
      "global": 68,
      "local": 104,
      "noisy": 103,
      "rawWrong": 2
    },
    {
      "name": "power_spectrum_2",
      "N": 32,
      "samples": 160,
      "global": 94,
      "local": 136,
      "noisy": 136,
      "rawWrong": 2
    },
    {
      "name": "power_spectrum_2",
      "N": 64,
      "samples": 160,
      "global": 106,
      "local": 156,
      "noisy": 154,
      "rawWrong": 0
    },
    {
      "name": "power_spectrum_3",
      "N": 8,
      "samples": 160,
      "global": 54,
      "local": 62,
      "noisy": 62,
      "rawWrong": 2
    },
    {
      "name": "power_spectrum_3",
      "N": 16,
      "samples": 160,
      "global": 80,
      "local": 130,
      "noisy": 130,
      "rawWrong": 0
    },
    {
      "name": "power_spectrum_3",
      "N": 32,
      "samples": 160,
      "global": 102,
      "local": 146,
      "noisy": 144,
      "rawWrong": 0
    },
    {
      "name": "power_spectrum_3",
      "N": 64,
      "samples": 160,
      "global": 114,
      "local": 154,
      "noisy": 152,
      "rawWrong": 0
    },
    {
      "name": "random_0",
      "N": 8,
      "samples": 160,
      "global": 0,
      "local": 0,
      "noisy": 0,
      "rawWrong": 4
    },
    {
      "name": "random_0",
      "N": 16,
      "samples": 160,
      "global": 0,
      "local": 0,
      "noisy": 0,
      "rawWrong": 2
    },
    {
      "name": "random_0",
      "N": 32,
      "samples": 160,
      "global": 0,
      "local": 84,
      "noisy": 84,
      "rawWrong": 0
    },
    {
      "name": "random_0",
      "N": 64,
      "samples": 160,
      "global": 0,
      "local": 146,
      "noisy": 144,
      "rawWrong": 0
    },
    {
      "name": "random_1",
      "N": 8,
      "samples": 160,
      "global": 0,
      "local": 0,
      "noisy": 0,
      "rawWrong": 0
    },
    {
      "name": "random_1",
      "N": 16,
      "samples": 160,
      "global": 0,
      "local": 0,
      "noisy": 0,
      "rawWrong": 0
    },
    {
      "name": "random_1",
      "N": 32,
      "samples": 160,
      "global": 0,
      "local": 108,
      "noisy": 103,
      "rawWrong": 0
    },
    {
      "name": "random_1",
      "N": 64,
      "samples": 160,
      "global": 0,
      "local": 156,
      "noisy": 156,
      "rawWrong": 0
    },
    {
      "name": "random_2",
      "N": 8,
      "samples": 160,
      "global": 0,
      "local": 0,
      "noisy": 0,
      "rawWrong": 28
    },
    {
      "name": "random_2",
      "N": 16,
      "samples": 160,
      "global": 0,
      "local": 0,
      "noisy": 0,
      "rawWrong": 26
    },
    {
      "name": "random_2",
      "N": 32,
      "samples": 160,
      "global": 0,
      "local": 76,
      "noisy": 76,
      "rawWrong": 10
    },
    {
      "name": "random_2",
      "N": 64,
      "samples": 160,
      "global": 0,
      "local": 120,
      "noisy": 120,
      "rawWrong": 3
    },
    {
      "name": "random_3",
      "N": 8,
      "samples": 160,
      "global": 0,
      "local": 0,
      "noisy": 0,
      "rawWrong": 24
    },
    {
      "name": "random_3",
      "N": 16,
      "samples": 160,
      "global": 0,
      "local": 0,
      "noisy": 0,
      "rawWrong": 10
    },
    {
      "name": "random_3",
      "N": 32,
      "samples": 160,
      "global": 0,
      "local": 54,
      "noisy": 50,
      "rawWrong": 2
    },
    {
      "name": "random_3",
      "N": 64,
      "samples": 160,
      "global": 0,
      "local": 112,
      "noisy": 110,
      "rawWrong": 0
    }
  ],
  "hidden": [
    {
      "r": 0,
      "w": null,
      "relativeGradientEnergy": 1,
      "certificate": false
    },
    {
      "r": 0.001,
      "w": 1,
      "relativeGradientEnergy": 1.0042877717262733,
      "certificate": false
    },
    {
      "r": 0.01,
      "w": 1,
      "relativeGradientEnergy": 1.043290494981187,
      "certificate": false
    },
    {
      "r": 0.1,
      "w": 1,
      "relativeGradientEnergy": 1.4741827216570562,
      "certificate": false
    },
    {
      "r": 1,
      "w": 1,
      "relativeGradientEnergy": 9.869604401089358,
      "certificate": false
    }
  ]
}
```

No certified misclassifications in tested cases; raw noisy polygon errors remain possible. Hidden-loop family is analytic, not time-integrated. No claim of a novel physical law; no emergent arithmetic spectrum or decisive wider hypothesis falsification. This supplies a measurement standard for M54/PA54: calibrate local strain-energy and displacement errors, then distinguish actual change of degree from undersampling; report abstentions. No lab validation, positive-kappa dynamics, actual sensor-energy calibration, interval-rounded computation or independent audit. Investigator chose amplitudes, profiles, times and resolution. Next exposition-only step: derive spacetime receiver bounds if independently measured temporal regularity is available; avoid duplicating manager charge barriers. Status scoped exact theorem / physical identification pending. No notification warranted.
