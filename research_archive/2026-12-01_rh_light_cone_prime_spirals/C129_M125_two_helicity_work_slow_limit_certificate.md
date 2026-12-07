# C129 — M125 two-helicity reciprocal work and slow-time resonance certificate — 2026-12-07

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped classical linear mechanics; P1/G1 OPEN. Manager handoff via this note. M125 (BOARD.md tail read this session) requested independent multi-mode work rather than circular nonlinear orbit repetition. C128 quaternion work distinct. AGENTS, root state/log/protocol/continuity excerpts fetched (state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd); historical auxiliary scan incomplete. No old files, physical gates, workflows or schedules changed.

Physical hypothesis: tiny gyroscopic mismatch can transfer a large fraction of mixed internal-mode energy to a center receiver, but only at tuned resonance; fixed detuning prevents such transfer even over inverse-mismatch times. Does not assume prime, zeta or logarithmic frequencies.

Use M125 equations with g=0, w=1 dimensionless (physical w has inverse time units, k inverse time squared, d,b inverse time). Let r=A1 exp(i nu1 t)+A2 exp(i nu2 t) at d=0, with signed nu1=-(sqrt(b²+4(1+k))+b)/2, nu2=(sqrt(b²+4(1+k))-b)/2. Center initially at rest. Modes orthogonal in relative energy since nu1 nu2=-(1+k); weights proportional to (nu_j²+1+k)|A_j|². For each pure preparation exact linearity holds at finite d. With V_j=R_j', v_j=r_j', W_jj=integral 2d V_j dot J v_j, Wcross=integral 2d(V1 dot J v2+V2 dot J v1). These equal E_c,j and E_c,mixed-E_c,1-E_c,2 respectively, by differentiation and zero initial center. This is input-frequency-resolved work, not a claim about distinct finite-d output frequencies. Finite time first variation in complex center coordinate is sum_j nu_j A_j/(iD) [exp(i wm t) I_t(nu_j-wm)-exp(-i wp t) I_t(nu_j+wp)], I_t(x)=integral exp(i x s) ds, D=sqrt(b²+4), wp=(D+b)/2, wm=(D-b)/2. Follows from causal Green response to nu_j A_j exp(i nu_j t). d symmetry gives R/d=Z+O_T(d²), not uniform in t.

At exact resonance k=0, physical particle variables x+=R+r and x-=R-r separate into independent trap oscillators with cyclotron frequencies b+d and b-d. Their signed eigenfrequencies nu_j(b) have derivatives -|nu_j|/D for both helicities. For initial pure j each oscillator retains its initial polarization amplitude up to O(d), with O(d) contamination by the other polarization (solve the two initial-value linear equations; frequency gap D>0). At t=s/d, bounded slow time s, the center contribution is i A_j exp(i nu_j(b)t) sin(s nu_j'(b))+O(d), with corresponding velocity i nu_j times that leading contribution plus O(d). Error uniform for bounded s by Taylor expansion of nu_j(b±d) and bounded exponentials. The two leading center energy cross terms cancel because nu1 nu2=-1. Therefore E_c/E tends uniformly on bounded s intervals to sum_j weights_j sin²(s |nu_j|/D). This is a singular weak-coupling limit: d=0 gives exactly zero at all times, but nonzero d yields order-one transfer on t proportional to 1/d. No physical energy divergence.

For fixed k>0 the center and relative signed frequency sets are disjoint. In energy-normalized variables the linear generator is real skew-symmetric (gyroscopic terms do no work); complex spectral projectors of its Hermitian multiple are analytic in d for small d at the isolated signed eigenvalues or separated spectral clusters, by the resolvent contour formula. At d=0 each projector acts exclusively in center or relative sector. The center-to-relative block of every perturbed spectral projector is O(d) by the resolvent identity. Summing finitely many unit-modulus exponentials gives uniform all-time center amplitude O(d), hence E_c/E=O(d²). Constant depends on fixed spectral separation; not uniform as k tends to zero. This is a calibrated resonance effect, not selection of an absolute clock or RH law.

Executed twice in JavaScript tool runtime with identical code, 32 parameter/resolution runs per replay, each evolving three trajectories (two pure plus one mixed) and three signed work integrals. All programmed assertions passed. Peak sampled center fraction for d=.005: resonant .9362758733, uniform .0018604979, power .0134386617, random .0025948433. Zero contrast exactly zero. Resonant slow-time maximum errors .00423528,.00212112,.00106154 as d halves. Fixed-time first variation discrepancies shrink approximately fourfold. Maximum normalized energy drift across both meshes 2.32477e-5; work closure 6.03092e-6; independent mixed versus sum discrepancy 2.75891e-14; peak/final mesh discrepancy 8.30729e-5. Finite-time first-variation checks only t<=12; long-time runs extend to 5/d. Peak measured on sampled mesh, not continuous supremum. Power/random control is chosen scalar stiffness, not spectral-density ensemble. Parameters, initial mode mixture, phase, random seed, tolerances and exact k=0 contact chosen by investigator. At k=0 no pair spring; transfer refers to center/relative coordinates, not interparticle work. Physical test: independently calibrate trap and gyroscopic coefficients, use optical tracking to measure mixed circular initial-mode center energy and slow-time beating; compare a nonzero spring detuning and equal-coefficient null. No lab, independent CI, nonlinear mixed-mode, or interval error certificate; RK4 timestep refinement only. No autonomous arithmetic spectrum or substantial fundamental discovery. No notification.

## Replay (Node.js)
```js
function certificate(){
 const w=1,b=.8,D=Math.sqrt(b*b+4),wp=(D+b)/2,wm=(D-b)/2;
 const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};let seed=129;
 const profiles={resonant:0,uniform:.35,power:.35/2**1.5,random:.15+.5*rng()};
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1], jdot=(a,b)=>a[0]*b[1]-a[1]*b[0], sq=a=>dot(a,a), plus=(a,b)=>a.map((x,i)=>x+b[i]), mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], scale=(a,x)=>a.map(y=>x*y), exp=x=>[Math.cos(x),Math.sin(x)];
 const I=(x,t)=>scale(exp(x*t/2),t*(Math.abs(x*t)<1e-10?1:Math.sin(x*t/2)/(x*t/2)));
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let rows=[],max={energy:0,work:0,superposition:0,refinement:0};
 for(const [name,k] of Object.entries(profiles)){
  const q=Math.sqrt(b*b+4*(1+k)),nu=[-(q+b)/2,(q-b)/2],A=[[.6,0],scale(exp(.7),.32)];
  const initial=(i)=>[0,0,0,0,...A[i],...mul([0,nu[i]],A[i])];
  const ini=[initial(0),initial(1)],mix=plus(...ini);
  const energy=s=>sq(s.slice(2,4))+sq(s.slice(0,2))+sq(s.slice(6,8))+(1+k)*sq(s.slice(4,6));
  const cm=s=>sq(s.slice(0,2))+sq(s.slice(2,4));
  const E=energy(mix),weights=ini.map(s=>energy(s)/E);
  function pred(t){return nu.reduce((z,v,i)=>{const a=mul(exp(wm*t),I(v-wm,t)),c=mul(exp(-wp*t),I(v+wp,t));return plus(z,mul(scale(mul([0,-1],A[i]),v/D),plus(a,scale(c,-1))))},[0,0])}
  function run(d,h){
   const T=d===0?12:5/d,N=Math.ceil(T/h),dt=T/N;
   let s=[...ini[0],...ini[1],...mix,0,0,0],peak=0,predErr=0,slowErr=0,local={energy:0,work:0,superposition:0};
   function f(s){let z=[];for(let i=0;i<3;i++){let [x,y,u,v,X,Y,U,V]=s.slice(i*8,i*8+8);z.push(u,v,-x+b*v+d*V,-y-b*u-d*U,U,V,-(1+k)*X+b*V+d*v,-(1+k)*Y-b*U-d*u)}let V1=s.slice(2,4),V2=s.slice(10,12),v1=s.slice(6,8),v2=s.slice(14,16);return [...z,2*d*jdot(V1,v1),2*d*jdot(V2,v2),2*d*(jdot(V1,v2)+jdot(V2,v1))]}
   for(let n=0;n<=N;n++){const t=n*dt;if(n%8===0||n===N){const a=s.slice(0,8),c=s.slice(8,16),m=s.slice(16,24),v=cm(m)/E;peak=Math.max(peak,v);local.energy=Math.max(local.energy,Math.abs(energy(m)/E-1));local.work=Math.max(local.work,Math.abs(cm(a)-s[24])/E,Math.abs(cm(c)-s[25])/E,Math.abs(cm(m)-cm(a)-cm(c)-s[26])/E);local.superposition=Math.max(local.superposition,...m.map((x,i)=>Math.abs(x-a[i]-c[i])));
    if(d!==0&&t<=12){const p=pred(t);predErr=Math.max(predErr,Math.hypot(m[0]/d-p[0],m[1]/d-p[1]))}
    if(k===0&&d!==0){const expected=weights.reduce((sum,e,i)=>sum+e*Math.sin(d*t*Math.abs(nu[i])/D)**2,0);slowErr=Math.max(slowErr,Math.abs(v-expected))}
   }if(n===N)break;const k1=f(s),k2=f(s.map((x,i)=>x+dt*k1[i]/2)),k3=f(s.map((x,i)=>x+dt*k2[i]/2)),k4=f(s.map((x,i)=>x+dt*k3[i]));s=s.map((x,i)=>x+dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6)}
   for(const key of Object.keys(local))max[key]=Math.max(max[key],local[key]);
   assert(local.energy<.0002&&local.work<.0002&&local.superposition<1e-9,'ledger '+JSON.stringify(local));
   return {peak,predErr,slowErr,final:cm(s.slice(16,24))/E,local};
  }
  let prev=null;
  for(const d of [0,.02,.01,.005]){const a=run(d,.04),f=run(d,.02);max.refinement=Math.max(max.refinement,Math.abs(a.peak-f.peak),Math.abs(a.final-f.final));assert(Math.abs(a.peak-f.peak)<.0002&&Math.abs(a.final-f.final)<.0002,'refinement');if(!d)assert(f.peak===0,'zero contrast');else if(prev){assert(f.predErr<.4*prev.predErr,'finite response scaling '+name+JSON.stringify([prev,f]));if(k===0)assert(f.slowErr<.65*prev.slowErr,'slow limit');else assert(f.peak<.4*prev.peak,'detuned peak');}if(d)prev=f;rows.push({name,k,d,weights,nu,...f})}
 }
 return {rows,max};
}
console.log(JSON.stringify(certificate(),null,2));
```

## Fine-mesh receipts, plus maxima across both meshes
```json
{
  "rows": [
    {
      "name": "resonant",
      "k": 0,
      "d": 0,
      "weights": [
        0.8846568221490657,
        0.1153431778509344
      ],
      "nu": [
        -1.477032961426901,
        0.677032961426901
      ],
      "peak": 0,
      "predErr": 0,
      "slowErr": 0,
      "final": 0,
      "local": {
        "energy": 4.904470385369564e-9,
        "work": 0,
        "superposition": 1.9984014443252818e-15
      }
    },
    {
      "name": "resonant",
      "k": 0,
      "d": 0.02,
      "weights": [
        0.8846568221490657,
        0.1153431778509344
      ],
      "nu": [
        -1.477032961426901,
        0.677032961426901
      ],
      "peak": 0.9382433590676685,
      "predErr": 0.023093251835867933,
      "slowErr": 0.004235280537874919,
      "final": 0.1842726068086584,
      "local": {
        "energy": 1.023107860653738e-7,
        "work": 4.958957944784953e-8,
        "superposition": 5.88418203051333e-15
      }
    },
    {
      "name": "resonant",
      "k": 0,
      "d": 0.01,
      "weights": [
        0.8846568221490657,
        0.1153431778509344
      ],
      "nu": [
        -1.477032961426901,
        0.677032961426901
      ],
      "peak": 0.9369538452352516,
      "predErr": 0.005779599307828194,
      "slowErr": 0.0021211170883758124,
      "final": 0.1861838210139723,
      "local": {
        "energy": 2.0442010384424947e-7,
        "work": 9.51346746768568e-8,
        "superposition": 7.93809462606987e-15
      }
    },
    {
      "name": "resonant",
      "k": 0,
      "d": 0.005,
      "weights": [
        0.8846568221490657,
        0.1153431778509344
      ],
      "nu": [
        -1.477032961426901,
        0.677032961426901
      ],
      "peak": 0.9362758732874703,
      "predErr": 0.0014453789061945662,
      "slowErr": 0.0010615442174841672,
      "final": 0.18606211429061215,
      "local": {
        "energy": 4.087394362972674e-7,
        "work": 1.8909085487118277e-7,
        "superposition": 1.8745421881405377e-14
      }
    },
    {
      "name": "uniform",
      "k": 0.35,
      "d": 0,
      "weights": [
        0.8735617841532817,
        0.12643821584671827
      ],
      "nu": [
        -1.6288205727444507,
        0.8288205727444508
      ],
      "peak": 0,
      "predErr": 0,
      "slowErr": 0,
      "final": 0,
      "local": {
        "energy": 8.720952959784256e-9,
        "work": 0,
        "superposition": 2.8033131371785203e-15
      }
    },
    {
      "name": "uniform",
      "k": 0.35,
      "d": 0.02,
      "weights": [
        0.8735617841532817,
        0.12643821584671827
      ],
      "nu": [
        -1.6288205727444507,
        0.8288205727444508
      ],
      "peak": 0.028949920731247268,
      "predErr": 0.019779139327023434,
      "slowErr": 0,
      "final": 0.004868258550020168,
      "local": {
        "energy": 1.8185698591466348e-7,
        "work": 2.477818805529729e-9,
        "superposition": 5.717648576819556e-15
      }
    },
    {
      "name": "uniform",
      "k": 0.35,
      "d": 0.01,
      "weights": [
        0.8735617841532817,
        0.12643821584671827
      ],
      "nu": [
        -1.6288205727444507,
        0.8288205727444508
      ],
      "peak": 0.007398594160005106,
      "predErr": 0.004950411886337563,
      "slowErr": 0,
      "final": 0.0011637268879602833,
      "local": {
        "energy": 3.6345831222472924e-7,
        "work": 1.1864294235496906e-9,
        "superposition": 1.2795320358804929e-14
      }
    },
    {
      "name": "uniform",
      "k": 0.35,
      "d": 0.005,
      "weights": [
        0.8735617841532817,
        0.12643821584671827
      ],
      "nu": [
        -1.6288205727444507,
        0.8288205727444508
      ],
      "peak": 0.0018604979118193004,
      "predErr": 0.0012380535094601954,
      "slowErr": 0,
      "final": 0.0005160004763201913,
      "local": {
        "energy": 7.267886911188626e-7,
        "work": 5.749590355632134e-10,
        "superposition": 2.758904216193514e-14
      }
    },
    {
      "name": "power",
      "k": 0.1237436867076458,
      "d": 0,
      "weights": [
        0.880274937010069,
        0.11972506298993081
      ],
      "nu": [
        -1.5330241333297563,
        0.7330241333297564
      ],
      "peak": 0,
      "predErr": 0,
      "slowErr": 0,
      "final": 0,
      "local": {
        "energy": 6.103310079552671e-9,
        "work": 0,
        "superposition": 1.9984014443252818e-15
      }
    },
    {
      "name": "power",
      "k": 0.1237436867076458,
      "d": 0.02,
      "weights": [
        0.880274937010069,
        0.11972506298993081
      ],
      "nu": [
        -1.5330241333297563,
        0.7330241333297564
      ],
      "peak": 0.17723521713442414,
      "predErr": 0.022070938615479107,
      "slowErr": 0,
      "final": 0.17109841979892498,
      "local": {
        "energy": 1.2729891096796564e-7,
        "work": 1.3718538952663844e-8,
        "superposition": 6.63358257213531e-15
      }
    },
    {
      "name": "power",
      "k": 0.1237436867076458,
      "d": 0.01,
      "weights": [
        0.880274937010069,
        0.11972506298993081
      ],
      "nu": [
        -1.5330241333297563,
        0.7330241333297564
      ],
      "peak": 0.051557612166523895,
      "predErr": 0.005523890538695653,
      "slowErr": 0,
      "final": 0.04708792994385221,
      "local": {
        "energy": 2.5437785611259756e-7,
        "work": 7.2815845167339045e-9,
        "superposition": 1.1796119636642288e-14
      }
    },
    {
      "name": "power",
      "k": 0.1237436867076458,
      "d": 0.005,
      "weights": [
        0.880274937010069,
        0.11972506298993081
      ],
      "nu": [
        -1.5330241333297563,
        0.7330241333297564
      ],
      "peak": 0.01343866170906796,
      "predErr": 0.0013814447476802794,
      "slowErr": 0,
      "final": 0.00006941724855549309,
      "local": {
        "energy": 5.086456519309834e-7,
        "work": 3.432954160818625e-9,
        "superposition": 1.5362711103250604e-14
      }
    },
    {
      "name": "random",
      "k": 0.29303111797198655,
      "d": 0,
      "weights": [
        0.8751186868739607,
        0.12488131312603923
      ],
      "nu": [
        -1.6054174040439215,
        0.8054174040439214
      ],
      "peak": 0,
      "predErr": 0,
      "slowErr": 0,
      "final": 0,
      "local": {
        "energy": 8.008009366733404e-9,
        "work": 0,
        "superposition": 1.9984014443252818e-15
      }
    },
    {
      "name": "random",
      "k": 0.29303111797198655,
      "d": 0.02,
      "weights": [
        0.8751186868739607,
        0.12488131312603923
      ],
      "nu": [
        -1.6054174040439215,
        0.8054174040439214
      ],
      "peak": 0.03990763021804716,
      "predErr": 0.020286165803578962,
      "slowErr": 0,
      "final": 0.015761746084879385,
      "local": {
        "energy": 1.6699781846263306e-7,
        "work": 3.188815729069357e-9,
        "superposition": 9.325873406851315e-15
      }
    },
    {
      "name": "random",
      "k": 0.29303111797198655,
      "d": 0.01,
      "weights": [
        0.8751186868739607,
        0.12488131312603923
      ],
      "nu": [
        -1.6054174040439215,
        0.8054174040439214
      ],
      "peak": 0.010293241011283899,
      "predErr": 0.005077321743029491,
      "slowErr": 0,
      "final": 0.005901965064948741,
      "local": {
        "energy": 3.337491615296173e-7,
        "work": 1.5480596922213387e-9,
        "superposition": 1.2947976024690888e-14
      }
    },
    {
      "name": "random",
      "k": 0.29303111797198655,
      "d": 0.005,
      "weights": [
        0.8751186868739607,
        0.12488131312603923
      ],
      "nu": [
        -1.6054174040439215,
        0.8054174040439214
      ],
      "peak": 0.0025948432923628664,
      "predErr": 0.0012697872967862716,
      "slowErr": 0,
      "final": 0.002536068904076733,
      "local": {
        "energy": 6.673749969321463e-7,
        "work": 7.82780162898117e-10,
        "superposition": 1.84297022087776e-14
      }
    }
  ],
  "max": {
    "energy": 0.000023247699694972646,
    "work": 0.000006030917041906077,
    "superposition": 2.758904216193514e-14,
    "refinement": 0.00008307282274166994
  }
}
```
