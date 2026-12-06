# SC109 — autonomous avoided crossing, phase-blind global transfer, and static leakage bound
2026-12-06. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified model and linearized calculations; no RH or fundamental arithmetic claim. Manager handoff via this owned note.

Preflight: read AGENTS.md, opening portions of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD latest M107 handoff and full relevant SC108 derivation/code (commit 3a18cc681c2228de605d3f267e11e0ab3fa4a92e). The separate Cathedral CI summary 05:55:42Z run 47613379342 is not a CI certificate for this work. User-directed separate project supersedes old queue/registry modifications. Full 23 Nov–1 Dec transcripts and all peer records were not recovered. SC108 exact constant-detuning dark channel and finite-time eps scaling are prior results, not new claims here.

## All-time bound for static spatial detuning (nonlinear)
Use SC108 H=H0+eps sum V_j s_j, where H0 is positive hopping + u(n-1)^2/2 + v s^2/2 + g e s + c e^2/2 + p^2/2. Assume J,u,c,v>0 and kappa=v-g^2/c>0, periodic ring, no drive after preparation, fixed real V. Completing the strain square gives H0>=kappa||s||^2/2. With r=|g|/sqrt(cv)<1 the bare mechanical energy M=(||p||^2+c||e||^2)/2 satisfies M<=H0/(1-r) by Young's inequality on the mixed quadratic. If conserved H=E0>=0, Cauchy-Schwarz gives H0<=E0+a sqrt(H0), a=|eps|sqrt(2/kappa)||V||. Thus for all t, M<=(a+sqrt(a^2+4E0))^2/[4(1-r)]. In particular the homogeneous unseeded initial state H=0 gives M<=2 eps^2||V||^2/[kappa(1-r)] at all times, no adiabatic or linear approximation. At fixed rms V, this is an O(eps^2) bound per site, uniform in duration and ring size. It rules out unbounded secular energy uptake from a static detuning in the stable model; it does not forbid transfer from finite initial stored wave energy, a time-dependent external drive, or near-instability amplification as kappa tends to zero. Not a claim about arbitrary physical systems.

## Independent linear normal-mode dynamics
Linearize around a=b=1/sqrt(2), e=p=0 in SC108 units J=hbar=m=lattice spacing=1. For relative phase theta=arg(a)-arg(b), density imbalance s, Fourier lattice d=4sin^2(q/2), sdot=d theta, thetadot=-(d+2v)s-2g e-2eps V_q, eddot=-d(c e+g s). Exclude q=0 (conserved mean). Set x=s/sqrt(2d), y=e/sqrt(d). Then (x,y)''=-K(x,y)+(-sqrt(2d)eps V_q,0), K=d[[d+2v,sqrt(2)g],[sqrt(2)g,c]]. These mass-normalized coordinates give the quadratic relative+mechanical energy 1/2(|velocity|^2+z^T K z) plus static potential. Common-density sector decouples at this order. For positive kappa, K is positive definite. Write A,B,C for entries and G=sqrt((A-C)^2+4B^2); omega_plus/minus=sqrt((A+C +/- G)/2). For initial x=y=ydot=0, xdot=1, eps=0, the mechanically received kinetic fraction (relative to initial energy 1/2) is exactly F_q(t)=(B/G)^2[cos(omega_plus t)-cos(omega_minus t)]^2. It is bounded by 4(B/G)^2, and its infinite-time mean is (B/G)^2 for distinct positive frequencies. The bare crossing d=c-2v, when in (0,4], becomes an avoided crossing for nonzero g; mixing envelope equals one there, mean kinetic fraction 1/4. The mean is not total mechanical energy and the envelope is not necessarily attained at any finite time. For J restored, crossing is J(Jd+2v)=c in the same unit mass convention. The location is material-dependent, not golden or prime-selected.

For stationary detuning, initial zero displacement and velocity, constant f=(-sqrt(2d)eps V_q,0), exact y(t)=(B/G) f_x[(1-cos(omega_plus t))/omega_plus^2-(1-cos(omega_minus t))/omega_minus^2]. No secular term. This is a switched static field, not resonant periodic forcing. The all-time nonlinear bound above separately applies.

Global receiver: orthogonality of distinct Fourier modes means the summed mechanical kinetic fraction is sum w_q F_q for initial relative-phase energy weights w_q summing to one. All phase-only preparations with identical weights must agree exactly, even when their real-space local kinetic responses differ. At site zero, using e_dot=(exp(iq)-1)p, the normalized real local kinetic amplitude is sum sqrt(2 w_q) ydot_q cos(phase_q-pi/2-q/2); squared amplitude is local kinetic energy relative to spatial mean initial energy density. Thus a local detector can register phase-sensitive interference while total energy is blind to phase. No prime or zeta data enter dynamics.

## Executed numerical certificate
JS sandbox velocity-Verlet, independent exact trigonometric reference; 96/192 sites, same physical wavenumbers q=2pi*m/96 for m=4,8,...,40. c=1 (SC108) and c=2 (investigator-selected material control; crossing at q=pi/3), v=g=.5; dt=.02/.01; windows 64,128,256. Each run solves ten autonomous initial-velocity modes and ten switched-static forcing modes (eps=.01, V_q=1). Golden quadratic phase, non-golden sqrt(2) quadratic phase, eight random seeds and random-phase inverse-index amplitude power law; flat phase-only spectra exactly energy matched. Power spectrum control changes weights, not total energy. Mode solutions are reused by superposition for the 11 preparations, not counted as 11 independent integrations. No stochastic confidence intervals: random seed range and numerical timestep discrepancy are descriptive only. Assertions succeeded in actual execution. Summary: {"runs":8,"modeInitialValueProblems":160,"phaseProfiles":11,"maxRef":0.00013573553245252445,"maxSize":0,"maxPhase":0,"maxAvg":0.00001530997781928889,"maxEnergy":0.000884592545077667,"maxStaticEnergy":3.731860728814864e-8,"maxStaticError":0.0001829336344882969,"maxExact":0.09334598009390038,"crossing":{"q":1.0471975511965976,"wp":1.6453287760160724,"wm":1.137054624375387,"mixing":1,"asymMean":0.25,"peak":0.999815183993874,"staticMax":0.0001196337009710846,"staticShiftEnergy":0.000057142857142857155}}.

Limitations: linearized mode mixing is not nonlinear long-time prediction; nonlinear inequality is upper bound, not actual transfer rate; selected coefficients, no physical material calibration, no logarithmic spectrum, finite observation windows, restricted modes, eight random seeds, incomplete historical recovery, independent audit outstanding. This model-specific avoided crossing and phase-blind global observable are not a substantial fundamental discovery; no notification. Prior work, gates, protected files, schedules unchanged.

RESUME HERE: quantify nonlinear redistribution between physical wavevectors at matched initial spectral energy, use local and global receiver simultaneously; distinguish phase-dependent mode redistribution from linear local interference. Do not repackage avoided crossing as arithmetic evidence. If no new discriminating hierarchy, redirect to a physically distinct mechanism with independently derived spectrum.

## Executed code
~~~javascript
function certificate(){
const phi=(1+Math.sqrt(5))/2, ms=[4,8,12,16,20,24,28,32,36,40], T=256;
const configs=[{name:"golden",seed:0},{name:"nongolden",seed:0},...Array.from({length:8},(_,i)=>({name:"random",seed:109+i})),{name:"power",seed:109}];
const sinc=x=>Math.abs(x)<1e-12?1:Math.sin(x)/x;
function prep(cfg){let seed=cfg.seed;let rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/2**32);
let phases=ms.map((m,i)=>cfg.name==="golden"?2*Math.PI*(i+1)**2/phi**2:cfg.name==="nongolden"?2*Math.PI*(i+1)**2/Math.sqrt(2):2*Math.PI*rnd());
let weights=ms.map((m,i)=>cfg.name==="power"?1/(i+1)**2:1), sum=weights.reduce((a,b)=>a+b,0);return {phases,weights:weights.map(w=>w/sum)}}
function run(N,c,dt){
const g=.5,v=.5,J=1, M=ms.map(m=>m*N/96);
let modes=M.map(m=>{let q=2*Math.PI*m/N,d=4*Math.sin(q/2)**2,A=d*(d+2*v),B=d*Math.SQRT2*g,C=d*c,gap=Math.hypot(A-C,2*B),wp=Math.sqrt((A+C+gap)/2),wm=Math.sqrt((A+C-gap)/2);if(!(wm>0))throw Error("unstable");return {q,d,A,B,C,wp,wm,k:B/gap,x:0,y:0,u:1,w:0,sum:0,last:0,peak:0,err:0,avg:[]};});
let pp=configs.map(prep), local=pp.map(()=>({sum:0,last:0,avg:[]})), snapshots=[],maxExact=0,maxEnergy=0, maxStaticEnergy=0,maxStaticError=0;
for(let z of modes){z.fx=-Math.sqrt(2*z.d)*.01;z.sx=0;z.sy=0;z.su=0;z.sw=0;z.staticMax=0;z.staticBound=0;
let det=z.A*z.C-z.B*z.B;z.eqx=z.C*z.fx/det;z.eqy=-z.B*z.fx/det;z.staticBound=.5*z.fx*z.eqx; }
for(let i=0;i<=Math.round(T/dt);i++){
let t=i*dt;
for(let z of modes){
if(i){z.u-=dt/2*(z.A*z.x+z.B*z.y);z.w-=dt/2*(z.B*z.x+z.C*z.y);z.x+=dt*z.u;z.y+=dt*z.w;z.u-=dt/2*(z.A*z.x+z.B*z.y);z.w-=dt/2*(z.B*z.x+z.C*z.y);
z.su+=dt/2*(z.fx-z.A*z.sx-z.B*z.sy);z.sw-=dt/2*(z.B*z.sx+z.C*z.sy);z.sx+=dt*z.su;z.sy+=dt*z.sw;z.su+=dt/2*(z.fx-z.A*z.sx-z.B*z.sy);z.sw-=dt/2*(z.B*z.sx+z.C*z.sy);}
let E=.5*(z.u*z.u+z.w*z.w+z.A*z.x*z.x+2*z.B*z.x*z.y+z.C*z.y*z.y),wExact=z.k*(Math.cos(z.wp*t)-Math.cos(z.wm*t)),f=z.w*z.w;
maxEnergy=Math.max(maxEnergy,Math.abs(E-.5));maxExact=Math.max(maxExact,Math.abs(z.w-wExact));
if(i)z.sum+=dt*(z.last+f)/2;z.last=f;z.peak=Math.max(z.peak,f);
let Es=.5*(z.su*z.su+z.sw*z.sw+z.A*z.sx*z.sx+2*z.B*z.sx*z.sy+z.C*z.sy*z.sy)-z.fx*z.sx;
maxStaticEnergy=Math.max(maxStaticEnergy,Math.abs(Es));
let yExact=z.k*z.fx*((1-Math.cos(z.wp*t))/(z.wp*z.wp)-(1-Math.cos(z.wm*t))/(z.wm*z.wm));
maxStaticError=Math.max(maxStaticError,Math.abs(z.sy-yExact));
z.staticMax=Math.max(z.staticMax, .5*(z.sw*z.sw+z.C*z.sy*z.sy));}
for(let k=0;k<pp.length;k++){let p=pp[k],f=0;for(let j=0;j<modes.length;j++){let z=modes[j];f+=Math.sqrt(2*p.weights[j])*z.w*Math.cos(p.phases[j]-Math.PI/2-z.q/2);}f*=f;let l=local[k];if(i)l.sum+=dt*(l.last+f)/2;l.last=f;}
if([64,128,256].some(t0=>Math.abs(t-t0)<dt/10)){
let av=modes.map(z=>z.sum/t), exact=modes.map(z=>z.k*z.k*(1+.5*sinc(2*z.wp*t)+.5*sinc(2*z.wm*t)-sinc((z.wp-z.wm)*t)-sinc((z.wp+z.wm)*t)));
snapshots.push({t,maxAvgError:Math.max(...av.map((v,i)=>Math.abs(v-exact[i]))),profiles:pp.map((p,i)=>({name:configs[i].name,seed:configs[i].seed,global:p.weights.reduce((s,w,j)=>s+w*av[j],0),local:local[i].sum/t,exact:p.weights.reduce((s,w,j)=>s+w*exact[j],0)}))});
}
}
return {N,c,dt,maxExact,maxEnergy,maxStaticEnergy,maxStaticError,snapshots,modes:modes.map(z=>({q:z.q,wp:z.wp,wm:z.wm,mixing:4*z.k*z.k,asymMean:z.k*z.k,peak:z.peak,staticMax:z.staticMax,staticShiftEnergy:z.staticBound}))};
}
let rows=[];for(let N of [96,192])for(let c of [1,2])for(let dt of [.02,.01])rows.push(run(N,c,dt));
let maxRef=0,maxSize=0,maxPhase=0,maxAvg=0;
for(let c of [1,2])for(let N of [96,192]){let a=rows.find(r=>r.N===N&&r.c===c&&r.dt===.02),b=rows.find(r=>r.N===N&&r.c===c&&r.dt===.01);for(let i=0;i<3;i++){for(let j=0;j<configs.length;j++){maxRef=Math.max(maxRef,Math.abs(a.snapshots[i].profiles[j].global-b.snapshots[i].profiles[j].global),Math.abs(a.snapshots[i].profiles[j].local-b.snapshots[i].profiles[j].local));}let flat=b.snapshots[i].profiles.filter(p=>p.name!=="power").map(p=>p.global);maxPhase=Math.max(maxPhase,Math.max(...flat)-Math.min(...flat));maxAvg=Math.max(maxAvg,b.snapshots[i].maxAvgError);}}
for(let c of [1,2])for(let dt of [.02,.01]){let a=rows.find(r=>r.N===96&&r.c===c&&r.dt===dt),b=rows.find(r=>r.N===192&&r.c===c&&r.dt===dt);for(let i=0;i<3;i++)for(let j=0;j<configs.length;j++)maxSize=Math.max(maxSize,Math.abs(a.snapshots[i].profiles[j].global-b.snapshots[i].profiles[j].global));}
let summary={runs:rows.length,modeInitialValueProblems:rows.length*ms.length*2,phaseProfiles:configs.length,maxRef,maxSize,maxPhase,maxAvg,maxEnergy:Math.max(...rows.map(r=>r.maxEnergy)),maxStaticEnergy:Math.max(...rows.map(r=>r.maxStaticEnergy)),maxStaticError:Math.max(...rows.map(r=>r.maxStaticError)),maxExact:Math.max(...rows.map(r=>r.maxExact)),crossing:rows.find(r=>r.N===96&&r.c===2&&r.dt===.01).modes[3]};
if(maxRef>.006||maxSize>1e-10||maxPhase>1e-12||maxAvg>.002||summary.maxEnergy>.005||summary.maxStaticEnergy>1e-5||summary.maxStaticError>.003||summary.maxExact>.15||Math.abs(summary.crossing.mixing-1)>1e-12)throw Error(JSON.stringify(summary));
return {summary,rows};
}
console.log(JSON.stringify(certificate(),null,2));
~~~
## Complete executed receipt
~~~json
{
  "summary": {
    "runs": 8,
    "modeInitialValueProblems": 160,
    "phaseProfiles": 11,
    "maxRef": 0.00013573553245252445,
    "maxSize": 0,
    "maxPhase": 0,
    "maxAvg": 0.00001530997781928889,
    "maxEnergy": 0.000884592545077667,
    "maxStaticEnergy": 3.731860728814864e-8,
    "maxStaticError": 0.0001829336344882969,
    "maxExact": 0.09334598009390038,
    "crossing": {
      "q": 1.0471975511965976,
      "wp": 1.6453287760160724,
      "wm": 1.137054624375387,
      "mixing": 1,
      "asymMean": 0.25,
      "peak": 0.999815183993874,
      "staticMax": 0.0001196337009710846,
      "staticShiftEnergy": 0.000057142857142857155
    }
  },
  "rows": [
    {
      "N": 96,
      "c": 1,
      "dt": 0.02,
      "maxExact": 0.06160283892931158,
      "maxEnergy": 0.000884592545077667,
      "maxStaticEnergy": 3.73167064797263e-8,
      "maxStaticError": 0.00012282291606326655,
      "snapshots": [
        {
          "t": 64,
          "maxAvgError": 0.00001961087011706497,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.12647274247959286,
              "local": 0.07827847799354407,
              "exact": 0.12647239631185972
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.12647274247959286,
              "local": 0.13275442485102848,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.12647274247959286,
              "local": 0.10653319872656923,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.12647274247959286,
              "local": 0.13397030381810943,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.12647274247959286,
              "local": 0.15408193549350738,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.12647274247959286,
              "local": 0.11309927673218098,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.12647274247959286,
              "local": 0.12206456259118255,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.12647274247959286,
              "local": 0.20704279063106443,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.12647274247959286,
              "local": 0.18380151234842332,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.12647274247959286,
              "local": 0.2371213574909435,
              "exact": 0.12647239631185972
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.23122456682682646,
              "local": 0.2771020309351451,
              "exact": 0.23122477706432837
            }
          ]
        },
        {
          "t": 128,
          "maxAvgError": 0.00002100251295677341,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.12437101722039089,
              "local": 0.07704570608508786,
              "exact": 0.12437164619137801
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.12437101722039089,
              "local": 0.14821392298238634,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.12437101722039089,
              "local": 0.11421796687145082,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.12437101722039089,
              "local": 0.14099847826129167,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.12437101722039089,
              "local": 0.17842933870442265,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.12437101722039089,
              "local": 0.1181973496294729,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.12437101722039089,
              "local": 0.12262726553279715,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.12437101722039089,
              "local": 0.20559097947304183,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.12437101722039089,
              "local": 0.17110756480480735,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.12437101722039089,
              "local": 0.23652930796521604,
              "exact": 0.12437164619137801
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.22897140193351465,
              "local": 0.30268238157074623,
              "exact": 0.22897240931507276
            }
          ]
        },
        {
          "t": 256,
          "maxAvgError": 0.000025620948688853673,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.12442084785056019,
              "local": 0.0815774094216255,
              "exact": 0.1244236003504276
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.12442084785056019,
              "local": 0.17386083383526624,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.12442084785056019,
              "local": 0.13590061787788332,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.12442084785056019,
              "local": 0.17269326279605796,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.12442084785056019,
              "local": 0.20057883756639242,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.12442084785056019,
              "local": 0.13997454122044312,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.12442084785056019,
              "local": 0.1254697154277703,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.12442084785056019,
              "local": 0.18614013597702075,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.12442084785056019,
              "local": 0.14313788767165667,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.12442084785056019,
              "local": 0.2031131373531914,
              "exact": 0.1244236003504276
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.22871589821022012,
              "local": 0.3742729212140923,
              "exact": 0.22871719596613244
            }
          ]
        }
      ],
      "modes": [
        {
          "q": 0.2617993877991494,
          "wp": 0.34454973664935945,
          "wm": 0.14908511352551213,
          "mixing": 0.9976832810217955,
          "asymMean": 0.24942082025544887,
          "peak": 0.9881504347077579,
          "staticMax": 0.0009243438057648419,
          "staticShiftEnergy": 0.00017601036851339755
        },
        {
          "q": 0.5235987755982988,
          "wp": 0.7047603090465674,
          "wm": 0.33317872287906214,
          "mixing": 0.9653456503197281,
          "asymMean": 0.24133641257993202,
          "peak": 0.9653207861210332,
          "staticMax": 0.0005619384379486372,
          "staticShiftEnergy": 0.00013021694792519624
        },
        {
          "q": 0.7853981633974483,
          "wp": 1.0980440984080193,
          "wm": 0.5558936802237904,
          "mixing": 0.8535533905932737,
          "asymMean": 0.21338834764831843,
          "peak": 0.8533828659423083,
          "staticMax": 0.00030659992143629636,
          "staticShiftEnergy": 0.00009209914264407284
        },
        {
          "q": 1.0471975511965976,
          "wp": 1.5381890013208512,
          "wm": 0.7962252170181255,
          "mixing": 0.6666666666666669,
          "asymMean": 0.1666666666666667,
          "peak": 0.666653976320431,
          "staticMax": 0.00016583398724538082,
          "staticShiftEnergy": 0.00006666666666666668
        },
        {
          "q": 1.3089969389957472,
          "wp": 2.0247366429596334,
          "wm": 1.0308065666542046,
          "mixing": 0.4764858030429307,
          "asymMean": 0.11912145076073268,
          "peak": 0.4764776782738595,
          "staticMax": 0.0000926697633053921,
          "staticShiftEnergy": 0.00005044487563340203
        },
        {
          "q": 1.5707963267948966,
          "wp": 2.539584561061745,
          "wm": 1.2451948671661082,
          "mixing": 0.3333333333333334,
          "asymMean": 0.08333333333333336,
          "peak": 0.3332596583144523,
          "staticMax": 0.000055457903426460114,
          "staticShiftEnergy": 0.00004
        },
        {
          "q": 1.832595714594046,
          "wp": 3.0531808187257474,
          "wm": 1.432433112514001,
          "mixing": 0.239851247520626,
          "asymMean": 0.0599628118801565,
          "peak": 0.23979258757364302,
          "staticMax": 0.00003610689715487208,
          "staticShiftEnergy": 0.000033138500048958905
        },
        {
          "q": 2.0943951023931953,
          "wp": 3.5319877102749233,
          "wm": 1.5890446231830304,
          "mixing": 0.18181818181818182,
          "asymMean": 0.045454545454545456,
          "peak": 0.18174554090971423,
          "staticMax": 0.00002566303808726936,
          "staticShiftEnergy": 0.000028571428571428578
        },
        {
          "q": 2.356194490192345,
          "wp": 3.9435117277519516,
          "wm": 1.7128913063359812,
          "mixing": 0.1464466094067262,
          "asymMean": 0.03661165235168155,
          "peak": 0.14643535272873967,
          "staticMax": 0.00001982972933634783,
          "staticShiftEnergy": 0.000025547916179456588
        },
        {
          "q": 2.6179938779914944,
          "wp": 4.259517388630891,
          "wm": 1.8024473532850682,
          "mixing": 0.12556344058936308,
          "asymMean": 0.03139086014734077,
          "peak": 0.12552006652079123,
          "staticMax": 0.000016568940438351933,
          "staticShiftEnergy": 0.000023629205920957627
        }
      ]
    },
    {
      "N": 96,
      "c": 1,
      "dt": 0.01,
      "maxExact": 0.015456000163062833,
      "maxEnergy": 0.00022085127485571565,
      "maxStaticEnergy": 9.32989031219672e-9,
      "maxStaticError": 0.00003079016380488366,
      "snapshots": [
        {
          "t": 64,
          "maxAvgError": 0.000004952005101935275,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.12647250021257753,
              "local": 0.07828233163795432,
              "exact": 0.12647239631185972
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.12647250021257753,
              "local": 0.1327657575623811,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.12647250021257753,
              "local": 0.10651159887849791,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.12647250021257753,
              "local": 0.13395802777743204,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.12647250021257753,
              "local": 0.1540799988673868,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.12647250021257753,
              "local": 0.11303729288405638,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.12647250021257753,
              "local": 0.1220724312640645,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.12647250021257753,
              "local": 0.20705255526870947,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.12647250021257753,
              "local": 0.1837897775875626,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.12647250021257753,
              "local": 0.23710402396444266,
              "exact": 0.12647239631185972
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.23122472611039277,
              "local": 0.2770925838177431,
              "exact": 0.23122477706432837
            }
          ]
        },
        {
          "t": 128,
          "maxAvgError": 0.000005214804092532055,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.12437143541153553,
              "local": 0.07704829756585084,
              "exact": 0.12437164619137801
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.12437143541153553,
              "local": 0.1482184240732627,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.12437143541153553,
              "local": 0.11421616674605257,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.12437143541153553,
              "local": 0.14100676510514676,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.12437143541153553,
              "local": 0.17843939487316912,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.12437143541153553,
              "local": 0.11820825826550699,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.12437143541153553,
              "local": 0.12262756520125108,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.12437143541153553,
              "local": 0.20557945601570046,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.12437143541153553,
              "local": 0.17111051445340886,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.12437143541153553,
              "local": 0.23654689812036478,
              "exact": 0.12437164619137801
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.22897215196043832,
              "local": 0.3026853670973946,
              "exact": 0.22897240931507276
            }
          ]
        },
        {
          "t": 256,
          "maxAvgError": 0.000006403929700318778,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.12442290582356857,
              "local": 0.08157171419530145,
              "exact": 0.1244236003504276
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.12442290582356857,
              "local": 0.17386759346724517,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.12442290582356857,
              "local": 0.13588987928275081,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.12442290582356857,
              "local": 0.17266725393960553,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.12442290582356857,
              "local": 0.20059334895653602,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.12442290582356857,
              "local": 0.1399818294486864,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.12442290582356857,
              "local": 0.1254606196189413,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.12442290582356857,
              "local": 0.18613860006700883,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.12442290582356857,
              "local": 0.14314471438546622,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.12442290582356857,
              "local": 0.20311240686791468,
              "exact": 0.1244236003504276
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.22871686996775073,
              "local": 0.37427061858977806,
              "exact": 0.22871719596613244
            }
          ]
        }
      ],
      "modes": [
        {
          "q": 0.2617993877991494,
          "wp": 0.34454973664935945,
          "wm": 0.14908511352551213,
          "mixing": 0.9976832810217955,
          "asymMean": 0.24942082025544887,
          "peak": 0.9881591816854558,
          "staticMax": 0.0009243467430139694,
          "staticShiftEnergy": 0.00017601036851339755
        },
        {
          "q": 0.5235987755982988,
          "wp": 0.7047603090465674,
          "wm": 0.33317872287906214,
          "mixing": 0.9653456503197281,
          "asymMean": 0.24133641257993202,
          "peak": 0.9653370666435904,
          "staticMax": 0.0005619343782149445,
          "staticShiftEnergy": 0.00013021694792519624
        },
        {
          "q": 0.7853981633974483,
          "wp": 1.0980440984080193,
          "wm": 0.5558936802237904,
          "mixing": 0.8535533905932737,
          "asymMean": 0.21338834764831843,
          "peak": 0.8534415741243149,
          "staticMax": 0.0003066012640977393,
          "staticShiftEnergy": 0.00009209914264407284
        },
        {
          "q": 1.0471975511965976,
          "wp": 1.5381890013208512,
          "wm": 0.7962252170181255,
          "mixing": 0.6666666666666669,
          "asymMean": 0.1666666666666667,
          "peak": 0.6666550162717915,
          "staticMax": 0.00016582535776932868,
          "staticShiftEnergy": 0.00006666666666666668
        },
        {
          "q": 1.3089969389957472,
          "wp": 2.0247366429596334,
          "wm": 1.0308065666542046,
          "mixing": 0.4764858030429307,
          "asymMean": 0.11912145076073268,
          "peak": 0.47647055080099643,
          "staticMax": 0.00009266837048687352,
          "staticShiftEnergy": 0.00005044487563340203
        },
        {
          "q": 1.5707963267948966,
          "wp": 2.539584561061745,
          "wm": 1.2451948671661082,
          "mixing": 0.3333333333333334,
          "asymMean": 0.08333333333333336,
          "peak": 0.3333213157799901,
          "staticMax": 0.000055460145866859885,
          "staticShiftEnergy": 0.00004
        },
        {
          "q": 1.832595714594046,
          "wp": 3.0531808187257474,
          "wm": 1.432433112514001,
          "mixing": 0.239851247520626,
          "asymMean": 0.0599628118801565,
          "peak": 0.2398452856885488,
          "staticMax": 0.00003609964570560379,
          "staticShiftEnergy": 0.000033138500048958905
        },
        {
          "q": 2.0943951023931953,
          "wp": 3.5319877102749233,
          "wm": 1.5890446231830304,
          "mixing": 0.18181818181818182,
          "asymMean": 0.045454545454545456,
          "peak": 0.1818132451346338,
          "staticMax": 0.000025664298864561805,
          "staticShiftEnergy": 0.000028571428571428578
        },
        {
          "q": 2.356194490192345,
          "wp": 3.9435117277519516,
          "wm": 1.7128913063359812,
          "mixing": 0.1464466094067262,
          "asymMean": 0.03661165235168155,
          "peak": 0.14639782795367026,
          "staticMax": 0.000019828087698631252,
          "staticShiftEnergy": 0.000025547916179456588
        },
        {
          "q": 2.6179938779914944,
          "wp": 4.259517388630891,
          "wm": 1.8024473532850682,
          "mixing": 0.12556344058936308,
          "asymMean": 0.03139086014734077,
          "peak": 0.12554052556060902,
          "staticMax": 0.000016569275506741854,
          "staticShiftEnergy": 0.000023629205920957627
        }
      ]
    },
    {
      "N": 96,
      "c": 2,
      "dt": 0.02,
      "maxExact": 0.09334598009390038,
      "maxEnergy": 0.0008845675814440623,
      "maxStaticEnergy": 3.731860728814864e-8,
      "maxStaticError": 0.0001829336344882969,
      "snapshots": [
        {
          "t": 64,
          "maxAvgError": 0.00004065067405406575,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.15393173367983992,
              "local": 0.09972710137396415,
              "exact": 0.15393768179211767
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.15393173367983992,
              "local": 0.2420230148436326,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.15393173367983992,
              "local": 0.1549205754547208,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.15393173367983992,
              "local": 0.17801015011424406,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.15393173367983992,
              "local": 0.27529498279300807,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.15393173367983992,
              "local": 0.17600852028885625,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.15393173367983992,
              "local": 0.13007454814845343,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.15393173367983992,
              "local": 0.20331344745750932,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.15393173367983992,
              "local": 0.13793494099116185,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.15393173367983992,
              "local": 0.24119742182272377,
              "exact": 0.15393768179211767
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.18584768458541095,
              "local": 0.2991620939048579,
              "exact": 0.18584763831342327
            }
          ]
        },
        {
          "t": 128,
          "maxAvgError": 0.00006068346346897735,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.15731441531890594,
              "local": 0.09940725301807388,
              "exact": 0.15730595530639388
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.15731441531890594,
              "local": 0.21088862515404005,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.15731441531890594,
              "local": 0.15297033651175135,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.15731441531890594,
              "local": 0.20161637169755653,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.15731441531890594,
              "local": 0.25214600772308066,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.15731441531890594,
              "local": 0.17822097328358702,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.15731441531890594,
              "local": 0.14406655580982983,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.15731441531890594,
              "local": 0.23674701159343614,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.15731441531890594,
              "local": 0.15803714387005088,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.15731441531890594,
              "local": 0.23495499105914788,
              "exact": 0.15730595530639388
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.188632228202869,
              "local": 0.2937836840059051,
              "exact": 0.18863098327898173
            }
          ]
        },
        {
          "t": 256,
          "maxAvgError": 0.00003736889870323279,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.15596525058129465,
              "local": 0.1000672391316925,
              "exact": 0.15597563908657772
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.15596525058129465,
              "local": 0.19550044767423466,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.15596525058129465,
              "local": 0.15853413404869135,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.15596525058129465,
              "local": 0.22149454073639868,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.15596525058129465,
              "local": 0.23568305989868163,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.15596525058129465,
              "local": 0.17152933381270669,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.15596525058129465,
              "local": 0.14954690896882597,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.15596525058129465,
              "local": 0.24407496760783204,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.15596525058129465,
              "local": 0.1556289701760925,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.15596525058129465,
              "local": 0.2222327212370591,
              "exact": 0.15597563908657772
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.18297162215007814,
              "local": 0.2938994609987321,
              "exact": 0.18297102434926538
            }
          ]
        }
      ],
      "modes": [
        {
          "q": 0.2617993877991494,
          "wp": 0.40280678960240063,
          "wm": 0.2164161033105637,
          "mixing": 0.697265585260424,
          "asymMean": 0.174316396315106,
          "peak": 0.6922167917118636,
          "staticMax": 0.0002938655513569202,
          "staticShiftEnergy": 0.00012222722237980246
        },
        {
          "q": 0.5235987755982988,
          "wp": 0.8069510997589826,
          "wm": 0.4737871564485758,
          "mixing": 0.7886751345948129,
          "asymMean": 0.19716878364870322,
          "peak": 0.7884610806240464,
          "staticMax": 0.00022471530861285988,
          "staticShiftEnergy": 0.0000982367300289069
        },
        {
          "q": 0.7853981633974483,
          "wp": 1.2173198114473016,
          "wm": 0.7865351486400598,
          "mixing": 0.9209914264407284,
          "asymMean": 0.2302478566101821,
          "peak": 0.9209110149907517,
          "staticMax": 0.0001650807607498531,
          "staticShiftEnergy": 0.00007486226628985341
        },
        {
          "q": 1.0471975511965976,
          "wp": 1.6453287760160724,
          "wm": 1.137054624375387,
          "mixing": 1,
          "asymMean": 0.25,
          "peak": 0.9998052555759429,
          "staticMax": 0.0001196297249743081,
          "staticShiftEnergy": 0.000057142857142857155
        },
        {
          "q": 1.3089969389957472,
          "wp": 2.1046908628786354,
          "wm": 1.488206616270408,
          "mixing": 0.8957872421226509,
          "asymMean": 0.22394681053066273,
          "peak": 0.8957573642016157,
          "staticMax": 0.00008023942901146394,
          "staticShiftEnergy": 0.00004479560395705952
        },
        {
          "q": 1.5707963267948966,
          "wp": 2.5946195882188348,
          "wm": 1.8077469934786565,
          "mixing": 0.6666666666666669,
          "asymMean": 0.1666666666666667,
          "peak": 0.6665629034682828,
          "staticMax": 0.00004993703664823123,
          "staticShiftEnergy": 0.000036363636363636364
        },
        {
          "q": 1.832595714594046,
          "wp": 3.09144455723107,
          "wm": 2.08191891615231,
          "mixing": 0.4647676630237702,
          "asymMean": 0.11619191575594255,
          "peak": 0.4647415312795306,
          "staticMax": 0.000031361373358552876,
          "staticShiftEnergy": 0.000030603144301615455
        },
        {
          "q": 2.0943951023931953,
          "wp": 3.560089130088566,
          "wm": 2.307761986389678,
          "mixing": 0.33333333333333354,
          "asymMean": 0.08333333333333338,
          "peak": 0.3333209916710471,
          "staticMax": 0.000021153689712172627,
          "staticShiftEnergy": 0.000026666666666666673
        },
        {
          "q": 2.356194490192345,
          "wp": 3.965616884133147,
          "wm": 2.4846282749920103,
          "mixing": 0.25547916179456587,
          "asymMean": 0.06386979044864147,
          "peak": 0.2554416338900838,
          "staticMax": 0.000015628090404619822,
          "staticShiftEnergy": 0.00002401413820452863
        },
        {
          "q": 2.6179938779914944,
          "wp": 4.278174532562238,
          "wm": 2.611815139307915,
          "mixing": 0.2113248654051871,
          "asymMean": 0.05283121635129678,
          "peak": 0.2112291206085611,
          "staticMax": 0.000012646925496187192,
          "staticShiftEnergy": 0.000022311215176572554
        }
      ]
    },
    {
      "N": 96,
      "c": 2,
      "dt": 0.01,
      "maxExact": 0.023398101238344928,
      "maxEnergy": 0.00022085153432116478,
      "maxStaticEnergy": 9.330035534802904e-9,
      "maxStaticError": 0.00004579292958124359,
      "snapshots": [
        {
          "t": 64,
          "maxAvgError": 0.00001016755240645928,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.15393620098858096,
              "local": 0.09973986568509557,
              "exact": 0.15393768179211767
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.15393620098858096,
              "local": 0.24203871543643107,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.15393620098858096,
              "local": 0.15494273324663035,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.15393620098858096,
              "local": 0.17801047906541534,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.15393620098858096,
              "local": 0.2753155865547643,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.15393620098858096,
              "local": 0.1760228025260398,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.15393620098858096,
              "local": 0.13008888535688737,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.15393620098858096,
              "local": 0.20331405966299826,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.15393620098858096,
              "local": 0.13793619845499197,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.15393620098858096,
              "local": 0.24116869658329548,
              "exact": 0.15393768179211767
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.18584764964121314,
              "local": 0.2991639335465686,
              "exact": 0.18584763831342327
            }
          ]
        },
        {
          "t": 128,
          "maxAvgError": 0.00001530997781928889,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.1573080427906159,
              "local": 0.09937420183569973,
              "exact": 0.15730595530639388
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.1573080427906159,
              "local": 0.21087288988179412,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.1573080427906159,
              "local": 0.15299435282999407,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.1573080427906159,
              "local": 0.20162879585891783,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.1573080427906159,
              "local": 0.25219502730436516,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.1573080427906159,
              "local": 0.17824146310347233,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.1573080427906159,
              "local": 0.1440768406087518,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.1573080427906159,
              "local": 0.23661127606098362,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.1573080427906159,
              "local": 0.15805009332289516,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.1573080427906159,
              "local": 0.23484679266254155,
              "exact": 0.15730595530639388
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.18863129131785653,
              "local": 0.29379114773957304,
              "exact": 0.18863098327898173
            }
          ]
        },
        {
          "t": 256,
          "maxAvgError": 0.0000094432383471732,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.1559730724433576,
              "local": 0.10009387916650063,
              "exact": 0.15597563908657772
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.1559730724433576,
              "local": 0.19551194482168813,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.1559730724433576,
              "local": 0.15858172486558855,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.1559730724433576,
              "local": 0.2214809511551675,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.1559730724433576,
              "local": 0.23568672335680324,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.1559730724433576,
              "local": 0.1715220290588409,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.1559730724433576,
              "local": 0.14955754188890838,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.1559730724433576,
              "local": 0.24409933699905154,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.1559730724433576,
              "local": 0.15561969730864167,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.1559730724433576,
              "local": 0.22220266428731328,
              "exact": 0.15597563908657772
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.18297117319453918,
              "local": 0.29391279792894076,
              "exact": 0.18297102434926538
            }
          ]
        }
      ],
      "modes": [
        {
          "q": 0.2617993877991494,
          "wp": 0.40280678960240063,
          "wm": 0.2164161033105637,
          "mixing": 0.697265585260424,
          "asymMean": 0.174316396315106,
          "peak": 0.6922119195539848,
          "staticMax": 0.00029386416975599514,
          "staticShiftEnergy": 0.00012222722237980246
        },
        {
          "q": 0.5235987755982988,
          "wp": 0.8069510997589826,
          "wm": 0.4737871564485758,
          "mixing": 0.7886751345948129,
          "asymMean": 0.19716878364870322,
          "peak": 0.7884872505117101,
          "staticMax": 0.00022471415696781905,
          "staticShiftEnergy": 0.0000982367300289069
        },
        {
          "q": 0.7853981633974483,
          "wp": 1.2173198114473016,
          "wm": 0.7865351486400598,
          "mixing": 0.9209914264407284,
          "asymMean": 0.2302478566101821,
          "peak": 0.9209740569223008,
          "staticMax": 0.0001650786245149065,
          "staticShiftEnergy": 0.00007486226628985341
        },
        {
          "q": 1.0471975511965976,
          "wp": 1.6453287760160724,
          "wm": 1.137054624375387,
          "mixing": 1,
          "asymMean": 0.25,
          "peak": 0.999815183993874,
          "staticMax": 0.0001196337009710846,
          "staticShiftEnergy": 0.000057142857142857155
        },
        {
          "q": 1.3089969389957472,
          "wp": 2.1046908628786354,
          "wm": 1.488206616270408,
          "mixing": 0.8957872421226509,
          "asymMean": 0.22394681053066273,
          "peak": 0.8957822488572357,
          "staticMax": 0.0000802446045607476,
          "staticShiftEnergy": 0.00004479560395705952
        },
        {
          "q": 1.5707963267948966,
          "wp": 2.5946195882188348,
          "wm": 1.8077469934786565,
          "mixing": 0.6666666666666669,
          "asymMean": 0.1666666666666667,
          "peak": 0.6665866464428426,
          "staticMax": 0.00004993920402514442,
          "staticShiftEnergy": 0.000036363636363636364
        },
        {
          "q": 1.832595714594046,
          "wp": 3.09144455723107,
          "wm": 2.08191891615231,
          "mixing": 0.4647676630237702,
          "asymMean": 0.11619191575594255,
          "peak": 0.46456809369327173,
          "staticMax": 0.00003135206243885469,
          "staticShiftEnergy": 0.000030603144301615455
        },
        {
          "q": 2.0943951023931953,
          "wp": 3.560089130088566,
          "wm": 2.307761986389678,
          "mixing": 0.33333333333333354,
          "asymMean": 0.08333333333333338,
          "peak": 0.3333194266450978,
          "staticMax": 0.000021153036674632842,
          "staticShiftEnergy": 0.000026666666666666673
        },
        {
          "q": 2.356194490192345,
          "wp": 3.965616884133147,
          "wm": 2.4846282749920103,
          "mixing": 0.25547916179456587,
          "asymMean": 0.06386979044864147,
          "peak": 0.2554727591423057,
          "staticMax": 0.000015624550628594476,
          "staticShiftEnergy": 0.00002401413820452863
        },
        {
          "q": 2.6179938779914944,
          "wp": 4.278174532562238,
          "wm": 2.611815139307915,
          "mixing": 0.2113248654051871,
          "asymMean": 0.05283121635129678,
          "peak": 0.21128949122554813,
          "staticMax": 0.000012650266280479995,
          "staticShiftEnergy": 0.000022311215176572554
        }
      ]
    },
    {
      "N": 192,
      "c": 1,
      "dt": 0.02,
      "maxExact": 0.06160283892931158,
      "maxEnergy": 0.000884592545077667,
      "maxStaticEnergy": 3.73167064797263e-8,
      "maxStaticError": 0.00012282291606326655,
      "snapshots": [
        {
          "t": 64,
          "maxAvgError": 0.00001961087011706497,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.12647274247959286,
              "local": 0.07827847799354407,
              "exact": 0.12647239631185972
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.12647274247959286,
              "local": 0.13275442485102848,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.12647274247959286,
              "local": 0.10653319872656923,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.12647274247959286,
              "local": 0.13397030381810943,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.12647274247959286,
              "local": 0.15408193549350738,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.12647274247959286,
              "local": 0.11309927673218098,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.12647274247959286,
              "local": 0.12206456259118255,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.12647274247959286,
              "local": 0.20704279063106443,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.12647274247959286,
              "local": 0.18380151234842332,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.12647274247959286,
              "local": 0.2371213574909435,
              "exact": 0.12647239631185972
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.23122456682682646,
              "local": 0.2771020309351451,
              "exact": 0.23122477706432837
            }
          ]
        },
        {
          "t": 128,
          "maxAvgError": 0.00002100251295677341,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.12437101722039089,
              "local": 0.07704570608508786,
              "exact": 0.12437164619137801
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.12437101722039089,
              "local": 0.14821392298238634,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.12437101722039089,
              "local": 0.11421796687145082,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.12437101722039089,
              "local": 0.14099847826129167,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.12437101722039089,
              "local": 0.17842933870442265,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.12437101722039089,
              "local": 0.1181973496294729,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.12437101722039089,
              "local": 0.12262726553279715,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.12437101722039089,
              "local": 0.20559097947304183,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.12437101722039089,
              "local": 0.17110756480480735,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.12437101722039089,
              "local": 0.23652930796521604,
              "exact": 0.12437164619137801
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.22897140193351465,
              "local": 0.30268238157074623,
              "exact": 0.22897240931507276
            }
          ]
        },
        {
          "t": 256,
          "maxAvgError": 0.000025620948688853673,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.12442084785056019,
              "local": 0.0815774094216255,
              "exact": 0.1244236003504276
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.12442084785056019,
              "local": 0.17386083383526624,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.12442084785056019,
              "local": 0.13590061787788332,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.12442084785056019,
              "local": 0.17269326279605796,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.12442084785056019,
              "local": 0.20057883756639242,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.12442084785056019,
              "local": 0.13997454122044312,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.12442084785056019,
              "local": 0.1254697154277703,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.12442084785056019,
              "local": 0.18614013597702075,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.12442084785056019,
              "local": 0.14313788767165667,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.12442084785056019,
              "local": 0.2031131373531914,
              "exact": 0.1244236003504276
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.22871589821022012,
              "local": 0.3742729212140923,
              "exact": 0.22871719596613244
            }
          ]
        }
      ],
      "modes": [
        {
          "q": 0.2617993877991494,
          "wp": 0.34454973664935945,
          "wm": 0.14908511352551213,
          "mixing": 0.9976832810217955,
          "asymMean": 0.24942082025544887,
          "peak": 0.9881504347077579,
          "staticMax": 0.0009243438057648419,
          "staticShiftEnergy": 0.00017601036851339755
        },
        {
          "q": 0.5235987755982988,
          "wp": 0.7047603090465674,
          "wm": 0.33317872287906214,
          "mixing": 0.9653456503197281,
          "asymMean": 0.24133641257993202,
          "peak": 0.9653207861210332,
          "staticMax": 0.0005619384379486372,
          "staticShiftEnergy": 0.00013021694792519624
        },
        {
          "q": 0.7853981633974483,
          "wp": 1.0980440984080193,
          "wm": 0.5558936802237904,
          "mixing": 0.8535533905932737,
          "asymMean": 0.21338834764831843,
          "peak": 0.8533828659423083,
          "staticMax": 0.00030659992143629636,
          "staticShiftEnergy": 0.00009209914264407284
        },
        {
          "q": 1.0471975511965976,
          "wp": 1.5381890013208512,
          "wm": 0.7962252170181255,
          "mixing": 0.6666666666666669,
          "asymMean": 0.1666666666666667,
          "peak": 0.666653976320431,
          "staticMax": 0.00016583398724538082,
          "staticShiftEnergy": 0.00006666666666666668
        },
        {
          "q": 1.3089969389957472,
          "wp": 2.0247366429596334,
          "wm": 1.0308065666542046,
          "mixing": 0.4764858030429307,
          "asymMean": 0.11912145076073268,
          "peak": 0.4764776782738595,
          "staticMax": 0.0000926697633053921,
          "staticShiftEnergy": 0.00005044487563340203
        },
        {
          "q": 1.5707963267948966,
          "wp": 2.539584561061745,
          "wm": 1.2451948671661082,
          "mixing": 0.3333333333333334,
          "asymMean": 0.08333333333333336,
          "peak": 0.3332596583144523,
          "staticMax": 0.000055457903426460114,
          "staticShiftEnergy": 0.00004
        },
        {
          "q": 1.832595714594046,
          "wp": 3.0531808187257474,
          "wm": 1.432433112514001,
          "mixing": 0.239851247520626,
          "asymMean": 0.0599628118801565,
          "peak": 0.23979258757364302,
          "staticMax": 0.00003610689715487208,
          "staticShiftEnergy": 0.000033138500048958905
        },
        {
          "q": 2.0943951023931953,
          "wp": 3.5319877102749233,
          "wm": 1.5890446231830304,
          "mixing": 0.18181818181818182,
          "asymMean": 0.045454545454545456,
          "peak": 0.18174554090971423,
          "staticMax": 0.00002566303808726936,
          "staticShiftEnergy": 0.000028571428571428578
        },
        {
          "q": 2.356194490192345,
          "wp": 3.9435117277519516,
          "wm": 1.7128913063359812,
          "mixing": 0.1464466094067262,
          "asymMean": 0.03661165235168155,
          "peak": 0.14643535272873967,
          "staticMax": 0.00001982972933634783,
          "staticShiftEnergy": 0.000025547916179456588
        },
        {
          "q": 2.6179938779914944,
          "wp": 4.259517388630891,
          "wm": 1.8024473532850682,
          "mixing": 0.12556344058936308,
          "asymMean": 0.03139086014734077,
          "peak": 0.12552006652079123,
          "staticMax": 0.000016568940438351933,
          "staticShiftEnergy": 0.000023629205920957627
        }
      ]
    },
    {
      "N": 192,
      "c": 1,
      "dt": 0.01,
      "maxExact": 0.015456000163062833,
      "maxEnergy": 0.00022085127485571565,
      "maxStaticEnergy": 9.32989031219672e-9,
      "maxStaticError": 0.00003079016380488366,
      "snapshots": [
        {
          "t": 64,
          "maxAvgError": 0.000004952005101935275,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.12647250021257753,
              "local": 0.07828233163795432,
              "exact": 0.12647239631185972
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.12647250021257753,
              "local": 0.1327657575623811,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.12647250021257753,
              "local": 0.10651159887849791,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.12647250021257753,
              "local": 0.13395802777743204,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.12647250021257753,
              "local": 0.1540799988673868,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.12647250021257753,
              "local": 0.11303729288405638,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.12647250021257753,
              "local": 0.1220724312640645,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.12647250021257753,
              "local": 0.20705255526870947,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.12647250021257753,
              "local": 0.1837897775875626,
              "exact": 0.12647239631185972
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.12647250021257753,
              "local": 0.23710402396444266,
              "exact": 0.12647239631185972
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.23122472611039277,
              "local": 0.2770925838177431,
              "exact": 0.23122477706432837
            }
          ]
        },
        {
          "t": 128,
          "maxAvgError": 0.000005214804092532055,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.12437143541153553,
              "local": 0.07704829756585084,
              "exact": 0.12437164619137801
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.12437143541153553,
              "local": 0.1482184240732627,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.12437143541153553,
              "local": 0.11421616674605257,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.12437143541153553,
              "local": 0.14100676510514676,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.12437143541153553,
              "local": 0.17843939487316912,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.12437143541153553,
              "local": 0.11820825826550699,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.12437143541153553,
              "local": 0.12262756520125108,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.12437143541153553,
              "local": 0.20557945601570046,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.12437143541153553,
              "local": 0.17111051445340886,
              "exact": 0.12437164619137801
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.12437143541153553,
              "local": 0.23654689812036478,
              "exact": 0.12437164619137801
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.22897215196043832,
              "local": 0.3026853670973946,
              "exact": 0.22897240931507276
            }
          ]
        },
        {
          "t": 256,
          "maxAvgError": 0.000006403929700318778,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.12442290582356857,
              "local": 0.08157171419530145,
              "exact": 0.1244236003504276
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.12442290582356857,
              "local": 0.17386759346724517,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.12442290582356857,
              "local": 0.13588987928275081,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.12442290582356857,
              "local": 0.17266725393960553,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.12442290582356857,
              "local": 0.20059334895653602,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.12442290582356857,
              "local": 0.1399818294486864,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.12442290582356857,
              "local": 0.1254606196189413,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.12442290582356857,
              "local": 0.18613860006700883,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.12442290582356857,
              "local": 0.14314471438546622,
              "exact": 0.1244236003504276
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.12442290582356857,
              "local": 0.20311240686791468,
              "exact": 0.1244236003504276
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.22871686996775073,
              "local": 0.37427061858977806,
              "exact": 0.22871719596613244
            }
          ]
        }
      ],
      "modes": [
        {
          "q": 0.2617993877991494,
          "wp": 0.34454973664935945,
          "wm": 0.14908511352551213,
          "mixing": 0.9976832810217955,
          "asymMean": 0.24942082025544887,
          "peak": 0.9881591816854558,
          "staticMax": 0.0009243467430139694,
          "staticShiftEnergy": 0.00017601036851339755
        },
        {
          "q": 0.5235987755982988,
          "wp": 0.7047603090465674,
          "wm": 0.33317872287906214,
          "mixing": 0.9653456503197281,
          "asymMean": 0.24133641257993202,
          "peak": 0.9653370666435904,
          "staticMax": 0.0005619343782149445,
          "staticShiftEnergy": 0.00013021694792519624
        },
        {
          "q": 0.7853981633974483,
          "wp": 1.0980440984080193,
          "wm": 0.5558936802237904,
          "mixing": 0.8535533905932737,
          "asymMean": 0.21338834764831843,
          "peak": 0.8534415741243149,
          "staticMax": 0.0003066012640977393,
          "staticShiftEnergy": 0.00009209914264407284
        },
        {
          "q": 1.0471975511965976,
          "wp": 1.5381890013208512,
          "wm": 0.7962252170181255,
          "mixing": 0.6666666666666669,
          "asymMean": 0.1666666666666667,
          "peak": 0.6666550162717915,
          "staticMax": 0.00016582535776932868,
          "staticShiftEnergy": 0.00006666666666666668
        },
        {
          "q": 1.3089969389957472,
          "wp": 2.0247366429596334,
          "wm": 1.0308065666542046,
          "mixing": 0.4764858030429307,
          "asymMean": 0.11912145076073268,
          "peak": 0.47647055080099643,
          "staticMax": 0.00009266837048687352,
          "staticShiftEnergy": 0.00005044487563340203
        },
        {
          "q": 1.5707963267948966,
          "wp": 2.539584561061745,
          "wm": 1.2451948671661082,
          "mixing": 0.3333333333333334,
          "asymMean": 0.08333333333333336,
          "peak": 0.3333213157799901,
          "staticMax": 0.000055460145866859885,
          "staticShiftEnergy": 0.00004
        },
        {
          "q": 1.832595714594046,
          "wp": 3.0531808187257474,
          "wm": 1.432433112514001,
          "mixing": 0.239851247520626,
          "asymMean": 0.0599628118801565,
          "peak": 0.2398452856885488,
          "staticMax": 0.00003609964570560379,
          "staticShiftEnergy": 0.000033138500048958905
        },
        {
          "q": 2.0943951023931953,
          "wp": 3.5319877102749233,
          "wm": 1.5890446231830304,
          "mixing": 0.18181818181818182,
          "asymMean": 0.045454545454545456,
          "peak": 0.1818132451346338,
          "staticMax": 0.000025664298864561805,
          "staticShiftEnergy": 0.000028571428571428578
        },
        {
          "q": 2.356194490192345,
          "wp": 3.9435117277519516,
          "wm": 1.7128913063359812,
          "mixing": 0.1464466094067262,
          "asymMean": 0.03661165235168155,
          "peak": 0.14639782795367026,
          "staticMax": 0.000019828087698631252,
          "staticShiftEnergy": 0.000025547916179456588
        },
        {
          "q": 2.6179938779914944,
          "wp": 4.259517388630891,
          "wm": 1.8024473532850682,
          "mixing": 0.12556344058936308,
          "asymMean": 0.03139086014734077,
          "peak": 0.12554052556060902,
          "staticMax": 0.000016569275506741854,
          "staticShiftEnergy": 0.000023629205920957627
        }
      ]
    },
    {
      "N": 192,
      "c": 2,
      "dt": 0.02,
      "maxExact": 0.09334598009390038,
      "maxEnergy": 0.0008845675814440623,
      "maxStaticEnergy": 3.731860728814864e-8,
      "maxStaticError": 0.0001829336344882969,
      "snapshots": [
        {
          "t": 64,
          "maxAvgError": 0.00004065067405406575,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.15393173367983992,
              "local": 0.09972710137396415,
              "exact": 0.15393768179211767
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.15393173367983992,
              "local": 0.2420230148436326,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.15393173367983992,
              "local": 0.1549205754547208,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.15393173367983992,
              "local": 0.17801015011424406,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.15393173367983992,
              "local": 0.27529498279300807,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.15393173367983992,
              "local": 0.17600852028885625,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.15393173367983992,
              "local": 0.13007454814845343,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.15393173367983992,
              "local": 0.20331344745750932,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.15393173367983992,
              "local": 0.13793494099116185,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.15393173367983992,
              "local": 0.24119742182272377,
              "exact": 0.15393768179211767
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.18584768458541095,
              "local": 0.2991620939048579,
              "exact": 0.18584763831342327
            }
          ]
        },
        {
          "t": 128,
          "maxAvgError": 0.00006068346346897735,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.15731441531890594,
              "local": 0.09940725301807388,
              "exact": 0.15730595530639388
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.15731441531890594,
              "local": 0.21088862515404005,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.15731441531890594,
              "local": 0.15297033651175135,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.15731441531890594,
              "local": 0.20161637169755653,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.15731441531890594,
              "local": 0.25214600772308066,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.15731441531890594,
              "local": 0.17822097328358702,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.15731441531890594,
              "local": 0.14406655580982983,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.15731441531890594,
              "local": 0.23674701159343614,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.15731441531890594,
              "local": 0.15803714387005088,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.15731441531890594,
              "local": 0.23495499105914788,
              "exact": 0.15730595530639388
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.188632228202869,
              "local": 0.2937836840059051,
              "exact": 0.18863098327898173
            }
          ]
        },
        {
          "t": 256,
          "maxAvgError": 0.00003736889870323279,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.15596525058129465,
              "local": 0.1000672391316925,
              "exact": 0.15597563908657772
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.15596525058129465,
              "local": 0.19550044767423466,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.15596525058129465,
              "local": 0.15853413404869135,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.15596525058129465,
              "local": 0.22149454073639868,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.15596525058129465,
              "local": 0.23568305989868163,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.15596525058129465,
              "local": 0.17152933381270669,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.15596525058129465,
              "local": 0.14954690896882597,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.15596525058129465,
              "local": 0.24407496760783204,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.15596525058129465,
              "local": 0.1556289701760925,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.15596525058129465,
              "local": 0.2222327212370591,
              "exact": 0.15597563908657772
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.18297162215007814,
              "local": 0.2938994609987321,
              "exact": 0.18297102434926538
            }
          ]
        }
      ],
      "modes": [
        {
          "q": 0.2617993877991494,
          "wp": 0.40280678960240063,
          "wm": 0.2164161033105637,
          "mixing": 0.697265585260424,
          "asymMean": 0.174316396315106,
          "peak": 0.6922167917118636,
          "staticMax": 0.0002938655513569202,
          "staticShiftEnergy": 0.00012222722237980246
        },
        {
          "q": 0.5235987755982988,
          "wp": 0.8069510997589826,
          "wm": 0.4737871564485758,
          "mixing": 0.7886751345948129,
          "asymMean": 0.19716878364870322,
          "peak": 0.7884610806240464,
          "staticMax": 0.00022471530861285988,
          "staticShiftEnergy": 0.0000982367300289069
        },
        {
          "q": 0.7853981633974483,
          "wp": 1.2173198114473016,
          "wm": 0.7865351486400598,
          "mixing": 0.9209914264407284,
          "asymMean": 0.2302478566101821,
          "peak": 0.9209110149907517,
          "staticMax": 0.0001650807607498531,
          "staticShiftEnergy": 0.00007486226628985341
        },
        {
          "q": 1.0471975511965976,
          "wp": 1.6453287760160724,
          "wm": 1.137054624375387,
          "mixing": 1,
          "asymMean": 0.25,
          "peak": 0.9998052555759429,
          "staticMax": 0.0001196297249743081,
          "staticShiftEnergy": 0.000057142857142857155
        },
        {
          "q": 1.3089969389957472,
          "wp": 2.1046908628786354,
          "wm": 1.488206616270408,
          "mixing": 0.8957872421226509,
          "asymMean": 0.22394681053066273,
          "peak": 0.8957573642016157,
          "staticMax": 0.00008023942901146394,
          "staticShiftEnergy": 0.00004479560395705952
        },
        {
          "q": 1.5707963267948966,
          "wp": 2.5946195882188348,
          "wm": 1.8077469934786565,
          "mixing": 0.6666666666666669,
          "asymMean": 0.1666666666666667,
          "peak": 0.6665629034682828,
          "staticMax": 0.00004993703664823123,
          "staticShiftEnergy": 0.000036363636363636364
        },
        {
          "q": 1.832595714594046,
          "wp": 3.09144455723107,
          "wm": 2.08191891615231,
          "mixing": 0.4647676630237702,
          "asymMean": 0.11619191575594255,
          "peak": 0.4647415312795306,
          "staticMax": 0.000031361373358552876,
          "staticShiftEnergy": 0.000030603144301615455
        },
        {
          "q": 2.0943951023931953,
          "wp": 3.560089130088566,
          "wm": 2.307761986389678,
          "mixing": 0.33333333333333354,
          "asymMean": 0.08333333333333338,
          "peak": 0.3333209916710471,
          "staticMax": 0.000021153689712172627,
          "staticShiftEnergy": 0.000026666666666666673
        },
        {
          "q": 2.356194490192345,
          "wp": 3.965616884133147,
          "wm": 2.4846282749920103,
          "mixing": 0.25547916179456587,
          "asymMean": 0.06386979044864147,
          "peak": 0.2554416338900838,
          "staticMax": 0.000015628090404619822,
          "staticShiftEnergy": 0.00002401413820452863
        },
        {
          "q": 2.6179938779914944,
          "wp": 4.278174532562238,
          "wm": 2.611815139307915,
          "mixing": 0.2113248654051871,
          "asymMean": 0.05283121635129678,
          "peak": 0.2112291206085611,
          "staticMax": 0.000012646925496187192,
          "staticShiftEnergy": 0.000022311215176572554
        }
      ]
    },
    {
      "N": 192,
      "c": 2,
      "dt": 0.01,
      "maxExact": 0.023398101238344928,
      "maxEnergy": 0.00022085153432116478,
      "maxStaticEnergy": 9.330035534802904e-9,
      "maxStaticError": 0.00004579292958124359,
      "snapshots": [
        {
          "t": 64,
          "maxAvgError": 0.00001016755240645928,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.15393620098858096,
              "local": 0.09973986568509557,
              "exact": 0.15393768179211767
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.15393620098858096,
              "local": 0.24203871543643107,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.15393620098858096,
              "local": 0.15494273324663035,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.15393620098858096,
              "local": 0.17801047906541534,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.15393620098858096,
              "local": 0.2753155865547643,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.15393620098858096,
              "local": 0.1760228025260398,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.15393620098858096,
              "local": 0.13008888535688737,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.15393620098858096,
              "local": 0.20331405966299826,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.15393620098858096,
              "local": 0.13793619845499197,
              "exact": 0.15393768179211767
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.15393620098858096,
              "local": 0.24116869658329548,
              "exact": 0.15393768179211767
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.18584764964121314,
              "local": 0.2991639335465686,
              "exact": 0.18584763831342327
            }
          ]
        },
        {
          "t": 128,
          "maxAvgError": 0.00001530997781928889,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.1573080427906159,
              "local": 0.09937420183569973,
              "exact": 0.15730595530639388
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.1573080427906159,
              "local": 0.21087288988179412,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.1573080427906159,
              "local": 0.15299435282999407,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.1573080427906159,
              "local": 0.20162879585891783,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.1573080427906159,
              "local": 0.25219502730436516,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.1573080427906159,
              "local": 0.17824146310347233,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.1573080427906159,
              "local": 0.1440768406087518,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.1573080427906159,
              "local": 0.23661127606098362,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.1573080427906159,
              "local": 0.15805009332289516,
              "exact": 0.15730595530639388
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.1573080427906159,
              "local": 0.23484679266254155,
              "exact": 0.15730595530639388
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.18863129131785653,
              "local": 0.29379114773957304,
              "exact": 0.18863098327898173
            }
          ]
        },
        {
          "t": 256,
          "maxAvgError": 0.0000094432383471732,
          "profiles": [
            {
              "name": "golden",
              "seed": 0,
              "global": 0.1559730724433576,
              "local": 0.10009387916650063,
              "exact": 0.15597563908657772
            },
            {
              "name": "nongolden",
              "seed": 0,
              "global": 0.1559730724433576,
              "local": 0.19551194482168813,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 109,
              "global": 0.1559730724433576,
              "local": 0.15858172486558855,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 110,
              "global": 0.1559730724433576,
              "local": 0.2214809511551675,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 111,
              "global": 0.1559730724433576,
              "local": 0.23568672335680324,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 112,
              "global": 0.1559730724433576,
              "local": 0.1715220290588409,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 113,
              "global": 0.1559730724433576,
              "local": 0.14955754188890838,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 114,
              "global": 0.1559730724433576,
              "local": 0.24409933699905154,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 115,
              "global": 0.1559730724433576,
              "local": 0.15561969730864167,
              "exact": 0.15597563908657772
            },
            {
              "name": "random",
              "seed": 116,
              "global": 0.1559730724433576,
              "local": 0.22220266428731328,
              "exact": 0.15597563908657772
            },
            {
              "name": "power",
              "seed": 109,
              "global": 0.18297117319453918,
              "local": 0.29391279792894076,
              "exact": 0.18297102434926538
            }
          ]
        }
      ],
      "modes": [
        {
          "q": 0.2617993877991494,
          "wp": 0.40280678960240063,
          "wm": 0.2164161033105637,
          "mixing": 0.697265585260424,
          "asymMean": 0.174316396315106,
          "peak": 0.6922119195539848,
          "staticMax": 0.00029386416975599514,
          "staticShiftEnergy": 0.00012222722237980246
        },
        {
          "q": 0.5235987755982988,
          "wp": 0.8069510997589826,
          "wm": 0.4737871564485758,
          "mixing": 0.7886751345948129,
          "asymMean": 0.19716878364870322,
          "peak": 0.7884872505117101,
          "staticMax": 0.00022471415696781905,
          "staticShiftEnergy": 0.0000982367300289069
        },
        {
          "q": 0.7853981633974483,
          "wp": 1.2173198114473016,
          "wm": 0.7865351486400598,
          "mixing": 0.9209914264407284,
          "asymMean": 0.2302478566101821,
          "peak": 0.9209740569223008,
          "staticMax": 0.0001650786245149065,
          "staticShiftEnergy": 0.00007486226628985341
        },
        {
          "q": 1.0471975511965976,
          "wp": 1.6453287760160724,
          "wm": 1.137054624375387,
          "mixing": 1,
          "asymMean": 0.25,
          "peak": 0.999815183993874,
          "staticMax": 0.0001196337009710846,
          "staticShiftEnergy": 0.000057142857142857155
        },
        {
          "q": 1.3089969389957472,
          "wp": 2.1046908628786354,
          "wm": 1.488206616270408,
          "mixing": 0.8957872421226509,
          "asymMean": 0.22394681053066273,
          "peak": 0.8957822488572357,
          "staticMax": 0.0000802446045607476,
          "staticShiftEnergy": 0.00004479560395705952
        },
        {
          "q": 1.5707963267948966,
          "wp": 2.5946195882188348,
          "wm": 1.8077469934786565,
          "mixing": 0.6666666666666669,
          "asymMean": 0.1666666666666667,
          "peak": 0.6665866464428426,
          "staticMax": 0.00004993920402514442,
          "staticShiftEnergy": 0.000036363636363636364
        },
        {
          "q": 1.832595714594046,
          "wp": 3.09144455723107,
          "wm": 2.08191891615231,
          "mixing": 0.4647676630237702,
          "asymMean": 0.11619191575594255,
          "peak": 0.46456809369327173,
          "staticMax": 0.00003135206243885469,
          "staticShiftEnergy": 0.000030603144301615455
        },
        {
          "q": 2.0943951023931953,
          "wp": 3.560089130088566,
          "wm": 2.307761986389678,
          "mixing": 0.33333333333333354,
          "asymMean": 0.08333333333333338,
          "peak": 0.3333194266450978,
          "staticMax": 0.000021153036674632842,
          "staticShiftEnergy": 0.000026666666666666673
        },
        {
          "q": 2.356194490192345,
          "wp": 3.965616884133147,
          "wm": 2.4846282749920103,
          "mixing": 0.25547916179456587,
          "asymMean": 0.06386979044864147,
          "peak": 0.2554727591423057,
          "staticMax": 0.000015624550628594476,
          "staticShiftEnergy": 0.00002401413820452863
        },
        {
          "q": 2.6179938779914944,
          "wp": 4.278174532562238,
          "wm": 2.611815139307915,
          "mixing": 0.2113248654051871,
          "asymMean": 0.05283121635129678,
          "peak": 0.21128949122554813,
          "staticMax": 0.000012650266280479995,
          "staticShiftEnergy": 0.000022311215176572554
        }
      ]
    }
  ]
}
~~~
