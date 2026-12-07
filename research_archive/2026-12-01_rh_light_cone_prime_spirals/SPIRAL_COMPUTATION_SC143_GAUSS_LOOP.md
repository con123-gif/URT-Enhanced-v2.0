# SC143 — autonomous compact gauge loop: constrained wave dynamics and phase-slip barrier
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped classical lattice model; P1/G1 OPEN. Manager handoff: distinguish bounded Wilson-loop phase motion from unbounded gauge-invariant bond winding; finite total energy gives an exact local barrier, not a critical arithmetic spectral law.

## Continuity and scope
Root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd inspected; unrelated native CI 113a0dc PASS run 47889018509 does not certify this note. BOARD 5ac9045e through M144, computation b5cf0ec0, SC142 commit c51342459f65e73d54caba3917f79537ef42be4f read, including its finite storage no-go. Prior board M28 concerns harmonic quantized flux, M126 spin trimer, I109 pendulum energy distribution; none of these inspected entries has the present charged phase lattice Gauss-constrained energy barrier. Manager's M144 next moving boundary is distinct. Historical auxiliary files and full transcripts not exhaustively recovered. No claim of literature novelty. Chose compact dynamical gauge links rather than externally modulated geometry; material profiles and preparations chosen as tests, not derived constants or fit targets. No old gate, queue, workflow or schedule touched.

## Autonomous dynamics
Take N periodic sites carrying compact matter phases q_i with conjugate charges p_i; oriented gauge link phases a_i with conjugate electric momenta e_i. Dimensionless Hamiltonian H=sum_i [p_i^2/2+e_i^2/2+J_i(1-cos d_i)], d_i=q_(i+1)-q_i-a_i, J_i>0. Physical units are fixed by equal chosen matter and electric inertia coefficients and an independent energy/time unit; this is an ideal rotor lattice, not Maxwell continuum. Gauge shift q_i->q_i+lambda_i, a_i->a_i+lambda_(i+1)-lambda_i. Canonical equations qdot=p, adot=e, pdot_i=f_i-f_(i-1), edot_i=f_i=J_i sin d_i. Hence G_i=p_i-e_i+e_(i-1) conserved exactly, choose neutral Gauss sector G=0. Total H conserved by Hamiltonian dynamics. No external drive. On this sector d_dot_i=e_(i+1)+e_(i-1)-3e_i and e_dot_i=J_i sin d_i, with positive circulant M=3I-adjacency. Energy becomes H=e^T M e/2+sum J_i(1-cos d_i). The Wilson-loop phase is sum a_i=-sum d_i modulo 2pi (unwrapped representatives satisfy the equality). Its derivative is sum e_i. The link slips are crossings of d_i through odd pi, not simply instantaneous Wilson-loop phase wraps. In particular a wrapped total phase can traverse 2pi without any local link slip.

Exact exclusion: if initially all |d_i|<pi and H<2 min J_i, no link can ever cross odd pi because its nonnegative potential alone would be 2J_i. Then each lifted d_i remains bounded and the long-time average unwrapped flux angular velocity tends to zero. More locally links with 2J_i>H cannot slip at any time. This is a sufficient global energy barrier, not a claim that energy above it guarantees winding, and not a thermodynamic transition. A finite number of links can undergo bounded oscillations with no local slips but nonzero transient total flux. Linear neutral-sector frequencies for uniform J are sqrt(J(3-2cos(2pi k/N))); a gap and bounded band, no logarithmic ladder. Under uniform initial d,e and uniform J the invariant manifold obeys d_dot=-e, e_dot=J sin d, energy per link E=e^2/2+J(1-cos d). For E>2J and e>0, one full link rotation period P(E)=integral_0^(2pi) [2(E-J+J cos d)]^(-1/2) dd. Strict derivative negative for E>2J and P~2pi/sqrt(2E) at large E, P diverges at threshold by the ordinary saddle slowdown. Uniform branch is an exact prepared invariant manifold, not spontaneous formation or proof of its stability. Consequently its recurrence can be continuously tuned by energy, and cannot select a universal prime-log hierarchy without extra structure.

## Physical test
A reciprocal charged phase/inductive rotor ring with independently calibrated J_i and inertias should obey the above Gauss ledger in the neutral sector. Measure both local unwrapped phase differences and loop phase, local electric momenta, matter charges, and total energy. Compare zero-slip subbarrier preparations to above-barrier preparations at equal initial energy within each material; measure rotation period for uniform coherent states and compare with independently integrated energy formula. Initial d profile is three Fourier components, same magnitudes and randomized phases in control; e profile linked to d then scaled to match energy while Gauss charge is computed from e. This matches H but not each component energy nor all local phase correlations. Materials have mean J=1; low energy scaled by weakest J to compare barrier margin, high energy identical. No prime data in model. Real implementation could have dissipation, quantization, inductive nonlocality, unequal inertia or noise; none included. No evidence that this model is the fundamental physical origin of RH.

## Executed receipt
Local JS, velocity Verlet in full canonical variables, 40 nonuniform integrations (5 materials x 2 energies x 2 phase preparations x 2 steps) plus 6 uniform rotation integrations, t in [0,120], steps .02/.01. Uniform period independently Simpson-integrated on 20000 panels; no exact recurrence claim for nonuniform runs. All programmed assertions passed. Phase-scrambled controls are initial conditions, not ongoing stochastic dephasing. Uniform positive control uses exact symmetry; no independent solver for nonuniform dynamics. Full receipt below; coarse/fine differences in final unwrapped phases are diagnostics, not asserted convergence, especially at high energies. No lab validation or independent audit. No substantial new fundamental physical discovery; no routine notification. Next: investigate whether local link slips generate persistent independently resolvable recurrence spectra under a genuine local Gauss constraint, with matched energy and systematic timestep/size controls only if distinct from prior work.

## Reproduction
~~~javascript
function experiment(){
 const N=12,pi=Math.PI,phi=(1+Math.sqrt(5))/2,seed0=143;let seed=seed0;
 const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const arr=f=>Array.from({length:N},(_,i)=>f(i)),mean=x=>x.reduce((a,b)=>a+b,0)/N;
 const norm=x=>{let m=mean(x);return x.map(v=>v/m)};
 const mats=[["uniform",arr(i=>1)],["golden",norm(arr(i=>1+.35*Math.cos(2*pi*i/phi)))],["non-golden",norm(arr(i=>1+.35*Math.cos(2*pi*i/Math.sqrt(2))))],["power",norm(arr(i=>.8+1/(i+1)**2))],["random",norm(arr(i=>.8+.4*rand()))]];
 const phases=[0,0,0],scr=phases.map(()=>2*pi*rand());
 const profile=(i,ph)=>.14*Math.cos(2*pi*i/N+ph[0])+.08*Math.cos(4*pi*i/N+ph[1])+.04*Math.cos(6*pi*i/N+ph[2]);
 function initial(J,H,ph,uniform){
  let d=arr(i=>uniform?0:profile(i,ph)),e=arr(i=>uniform?1:1+2*profile(i,ph));
  let V=d.reduce((s,v,i)=>s+J[i]*(1-Math.cos(v)),0),K=e.reduce((s,v,i)=>s+.5*(v*v+(v-e[(i+N-1)%N])**2),0);
  if(V>=H)throw Error("bad preparation");e=e.map(v=>v*Math.sqrt((H-V)/K));return {d,e};
 }
 function run(J,H,ph,uniform,h){
  let init=initial(J,H,ph,uniform),q=arr(()=>0),a=init.d.map(x=>-x),e=init.e.slice(),p=arr(i=>e[i]-e[(i+N-1)%N]),d=init.d.slice(),f=arr(()=>0);
  let drift=0,gauss=0,slip=0,maxD=0,maxFlux=0,prev=0,cross=[],crossCorr=0,nn=0;
  function forces(){for(let i=0;i<N;i++){d[i]=q[(i+1)%N]-q[i]-a[i];f[i]=J[i]*Math.sin(d[i]);}}
  function kicks(dt){for(let i=0;i<N;i++){p[i]+=dt*(f[i]-f[(i+N-1)%N]);e[i]+=dt*f[i];}}
  function energy(){return p.reduce((s,v,i)=>s+.5*(v*v+e[i]*e[i])+J[i]*(1-Math.cos(d[i])),0)}
  forces();if(Math.abs(energy()-H)>1e-10)throw Error("initial energy");let lastFlux=-d.reduce((s,x)=>s+x,0)/N;
  const steps=Math.round(120/h);
  for(let n=1;n<=steps;n++){
   kicks(h/2);for(let i=0;i<N;i++){q[i]+=h*p[i];a[i]+=h*e[i];}forces();kicks(h/2);
   for(let i=0;i<N;i++){gauss=Math.max(gauss,Math.abs(p[i]-e[i]+e[(i+N-1)%N]));maxD=Math.max(maxD,Math.abs(d[i]));slip=Math.max(slip,Math.abs(Math.floor((d[i]+pi)/(2*pi))));}
   let flux=-d.reduce((s,x)=>s+x,0)/N;maxFlux=Math.max(maxFlux,Math.abs(flux));
   if(uniform){while(flux>=2*pi*(cross.length+1)&&lastFlux<2*pi*(cross.length+1)){let target=2*pi*(cross.length+1);cross.push((n-1)*h+h*(target-lastFlux)/(flux-lastFlux));}}
   lastFlux=flux;
   if(n%10===0||n===steps){drift=Math.max(drift,Math.abs(energy()/H-1));crossCorr+=mean(e)*mean(e);nn++;}
  }
  if(H<2*Math.min(...J)&&slip!==0)throw Error("barrier violated");
  if(gauss>1e-10||drift>0.003)throw Error(JSON.stringify({gauss,drift,H,h}));
  return {drift,gauss,slip,maxD,maxFlux,finalFlux:lastFlux,meanFluxVelocitySquared:crossCorr/nn,cross};
 }
 function period(E){let n=20000,h=2*pi/n,s=0;for(let i=0;i<=n;i++){let d=i*h;s+=(i===0||i===n?1:i%2?4:2)/Math.sqrt(2*(E-1+Math.cos(d)));}return s*h/3;}
 let rows=[];
 for(const [name,J] of mats){for(const regime of ["low","high"])for(const [phase,ph] of [["coherent",phases],["scrambled",scr]]){
  const H=regime==="low"?1.6*Math.min(...J):3*N;
  const coarse=run(J,H,ph,false,.02),fine=run(J,H,ph,false,.01);rows.push({name,regime,phase,H,minJ:Math.min(...J),coarse,fine});
 }}
 let uniform=[];for(let E of [2.1,3,5]){
  let theory=period(E),coarse=run(mats[0][1],E*N,phases,true,.02),fine=run(mats[0][1],E*N,phases,true,.01);
  let obs=fine.cross.slice(1).map((t,i)=>t-fine.cross[i]),err=Math.max(...obs.map(t=>Math.abs(t/theory-1)));
  if(obs.length<5||err>0.001)throw Error(JSON.stringify({E,theory,err,obs}));
  uniform.push({E,theory,observed:obs.reduce((s,x)=>s+x,0)/obs.length,maxRelativePeriodError:err,coarseDrift:coarse.drift,fineDrift:fine.drift});
 }
 return {N,seed0,scr,rows:rows.map(({name,regime,phase,H,minJ,coarse,fine})=>({name,regime,phase,H,minJ,coarse:{...coarse,cross:undefined},fine:{...fine,cross:undefined}})),uniform};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Actual output
~~~json
{
  "N": 12,
  "seed0": 143,
  "scr": [
    1.9162833174862397,
    6.251996041484336,
    4.13097065765779
  ],
  "rows": [
    {
      "name": "uniform",
      "regime": "low",
      "phase": "coherent",
      "H": 1.6,
      "minJ": 1,
      "coarse": {
        "drift": 0.0000931884984236575,
        "gauss": 7.882583474838611e-15,
        "slip": 0,
        "maxD": 0.9319596882211468,
        "maxFlux": 0.4940098102605737,
        "finalFlux": -0.4837596355572717,
        "meanFluxVelocitySquared": 0.11584595530179724
      },
      "fine": {
        "drift": 0.00002329533658174121,
        "gauss": 1.0436096431476471e-14,
        "slip": 0,
        "maxD": 0.9319719269955737,
        "maxFlux": 0.4939914393207439,
        "finalFlux": -0.48364640775108025,
        "meanFluxVelocitySquared": 0.115943211576094
      }
    },
    {
      "name": "uniform",
      "regime": "low",
      "phase": "scrambled",
      "H": 1.6,
      "minJ": 1,
      "coarse": {
        "drift": 0.00009354235646386044,
        "gauss": 5.051514762044462e-15,
        "slip": 0,
        "maxD": 0.9559452230470336,
        "maxFlux": 0.4939804174947226,
        "finalFlux": -0.4850193148483684,
        "meanFluxVelocitySquared": 0.1158776682531859
      },
      "fine": {
        "drift": 0.000023409397795104425,
        "gauss": 9.048317650695026e-15,
        "slip": 0,
        "maxD": 0.9559181231968904,
        "maxFlux": 0.49396188631871407,
        "finalFlux": -0.4849060912853525,
        "meanFluxVelocitySquared": 0.1159748411847965
      }
    },
    {
      "name": "uniform",
      "regime": "high",
      "phase": "coherent",
      "H": 36,
      "minJ": 1,
      "coarse": {
        "drift": 0.0001536586803743134,
        "gauss": 6.084022174945858e-14,
        "slip": 95,
        "maxD": 599.8820794029932,
        "maxFlux": 114.37052372447674,
        "finalFlux": 114.37052372447674,
        "meanFluxVelocitySquared": 1.0319637332629341
      },
      "fine": {
        "drift": 0.000036999541852988926,
        "gauss": 5.861977570020827e-14,
        "slip": 85,
        "maxD": 534.2570646851678,
        "maxFlux": 94.17052056201611,
        "finalFlux": 94.17052056201611,
        "meanFluxVelocitySquared": 0.7093948440516576
      }
    },
    {
      "name": "uniform",
      "regime": "high",
      "phase": "scrambled",
      "H": 36,
      "minJ": 1,
      "coarse": {
        "drift": 0.0001337717639788849,
        "gauss": 5.184741524999481e-14,
        "slip": 73,
        "maxD": 457.4251676325528,
        "maxFlux": 170.19696086482168,
        "finalFlux": 170.19696086482168,
        "meanFluxVelocitySquared": 2.0582532440038523
      },
      "fine": {
        "drift": 0.000033089844416744896,
        "gauss": 9.681144774731365e-14,
        "slip": 72,
        "maxD": 450.84372575490806,
        "maxFlux": 155.6116824659559,
        "finalFlux": 155.6116824659559,
        "meanFluxVelocitySquared": 1.7481213923715757
      }
    },
    {
      "name": "golden",
      "regime": "low",
      "phase": "coherent",
      "H": 1.0236269326903862,
      "minJ": 0.6397668329314914,
      "coarse": {
        "drift": 0.00008781843263672151,
        "gauss": 6.38378239159465e-15,
        "slip": 0,
        "maxD": 1.192091682944918,
        "maxFlux": 0.3878602124450696,
        "finalFlux": -0.2894466727713824,
        "meanFluxVelocitySquared": 0.05729768306581672
      },
      "fine": {
        "drift": 0.000022071196924322578,
        "gauss": 9.159339953157541e-15,
        "slip": 0,
        "maxD": 1.1921313878168194,
        "maxFlux": 0.38784740281733804,
        "finalFlux": -0.28966674964951944,
        "meanFluxVelocitySquared": 0.05733977805362179
      }
    },
    {
      "name": "golden",
      "regime": "low",
      "phase": "scrambled",
      "H": 1.0236269326903862,
      "minJ": 0.6397668329314914,
      "coarse": {
        "drift": 0.00008919530113016272,
        "gauss": 6.938893903907228e-15,
        "slip": 0,
        "maxD": 1.5046352959556812,
        "maxFlux": 0.392184342242695,
        "finalFlux": -0.35055842961369277,
        "meanFluxVelocitySquared": 0.058550739817738784
      },
      "fine": {
        "drift": 0.00002229830793343268,
        "gauss": 8.1601392309949e-15,
        "slip": 0,
        "maxD": 1.5045080153206833,
        "maxFlux": 0.3921947228808884,
        "finalFlux": -0.35047556882129755,
        "meanFluxVelocitySquared": 0.05860981412263997
      }
    },
    {
      "name": "golden",
      "regime": "high",
      "phase": "coherent",
      "H": 36,
      "minJ": 0.6397668329314914,
      "coarse": {
        "drift": 0.0001497900146290032,
        "gauss": 3.064215547965432e-14,
        "slip": 107,
        "maxD": 669.1928607164452,
        "maxFlux": 146.84139997398378,
        "finalFlux": 146.84139997398378,
        "meanFluxVelocitySquared": 1.5434616119269728
      },
      "fine": {
        "drift": 0.00003977799815424454,
        "gauss": 7.860379014346108e-14,
        "slip": 109,
        "maxD": 681.7307426064517,
        "maxFlux": 113.0918563788025,
        "finalFlux": 113.0918563788025,
        "meanFluxVelocitySquared": 1.0042854690331562
      }
    },
    {
      "name": "golden",
      "regime": "high",
      "phase": "scrambled",
      "H": 36,
      "minJ": 0.6397668329314914,
      "coarse": {
        "drift": 0.00013736052308455093,
        "gauss": 4.796163466380676e-14,
        "slip": 93,
        "maxD": 587.2853879120315,
        "maxFlux": 157.5024752622529,
        "finalFlux": 157.5024752622529,
        "meanFluxVelocitySquared": 1.7679121806681046
      },
      "fine": {
        "drift": 0.000034980473369250475,
        "gauss": 5.639932965095795e-14,
        "slip": 102,
        "maxD": 643.6603314254669,
        "maxFlux": 131.6865305612718,
        "finalFlux": 131.6865305612718,
        "meanFluxVelocitySquared": 1.2535796126130605
      }
    },
    {
      "name": "non-golden",
      "regime": "low",
      "phase": "coherent",
      "H": 1.025115101155378,
      "minJ": 0.6406969382221113,
      "coarse": {
        "drift": 0.00008508127437711899,
        "gauss": 6.356026815979021e-15,
        "slip": 0,
        "maxD": 1.5084032579171218,
        "maxFlux": 0.38685293264139364,
        "finalFlux": -0.23311512660348568,
        "meanFluxVelocitySquared": 0.04903774352702633
      },
      "fine": {
        "drift": 0.00002125877655978492,
        "gauss": 7.854827899222983e-15,
        "slip": 0,
        "maxD": 1.5081986532075764,
        "maxFlux": 0.38684609003642395,
        "finalFlux": -0.23289086967142267,
        "meanFluxVelocitySquared": 0.04907335289439063
      }
    },
    {
      "name": "non-golden",
      "regime": "low",
      "phase": "scrambled",
      "H": 1.025115101155378,
      "minJ": 0.6406969382221113,
      "coarse": {
        "drift": 0.0000824023502474791,
        "gauss": 4.773959005888173e-15,
        "slip": 0,
        "maxD": 1.2610891625967755,
        "maxFlux": 0.3962965739329309,
        "finalFlux": -0.33219654871832555,
        "meanFluxVelocitySquared": 0.05734221664584473
      },
      "fine": {
        "drift": 0.000020645176980416124,
        "gauss": 6.161737786669619e-15,
        "slip": 0,
        "maxD": 1.260983566102499,
        "maxFlux": 0.39629929060890595,
        "finalFlux": -0.3320833839912188,
        "meanFluxVelocitySquared": 0.05739596919962678
      }
    },
    {
      "name": "non-golden",
      "regime": "high",
      "phase": "coherent",
      "H": 36,
      "minJ": 0.6406969382221113,
      "coarse": {
        "drift": 0.00013874020078219473,
        "gauss": 4.973799150320701e-14,
        "slip": 106,
        "maxD": 666.676605231584,
        "maxFlux": 143.40873081775007,
        "finalFlux": 143.40873081775007,
        "meanFluxVelocitySquared": 1.4900633838608126
      },
      "fine": {
        "drift": 0.00003420997190128894,
        "gauss": 1.0114131754335176e-13,
        "slip": 94,
        "maxD": 590.8054000115378,
        "maxFlux": 154.73790217752335,
        "finalFlux": 154.73790217752335,
        "meanFluxVelocitySquared": 1.7278885181338395
      }
    },
    {
      "name": "non-golden",
      "regime": "high",
      "phase": "scrambled",
      "H": 36,
      "minJ": 0.6406969382221113,
      "coarse": {
        "drift": 0.00014890437477443896,
        "gauss": 7.771561172376096e-14,
        "slip": 96,
        "maxD": 605.1716372988226,
        "maxFlux": 172.5271981400858,
        "finalFlux": 172.5271981400858,
        "meanFluxVelocitySquared": 2.109435964890055
      },
      "fine": {
        "drift": 0.00003638345575307511,
        "gauss": 7.638334409421077e-14,
        "slip": 98,
        "maxD": 616.5313727496032,
        "maxFlux": 147.91047407308034,
        "finalFlux": 147.91047407308034,
        "meanFluxVelocitySquared": 1.609863924272262
      }
    },
    {
      "name": "power",
      "regime": "low",
      "phase": "coherent",
      "H": 1.3876727050209576,
      "minJ": 0.8672954406380985,
      "coarse": {
        "drift": 0.00010032008435101325,
        "gauss": 6.2727600891321345e-15,
        "slip": 0,
        "maxD": 1.1605736711601855,
        "maxFlux": 0.4529584542560317,
        "finalFlux": -0.34000086987146855,
        "meanFluxVelocitySquared": 0.06766984189698161
      },
      "fine": {
        "drift": 0.00002512949129251929,
        "gauss": 8.493206138382448e-15,
        "slip": 0,
        "maxD": 1.1607388894335366,
        "maxFlux": 0.4529312187049303,
        "finalFlux": -0.3402325638993677,
        "meanFluxVelocitySquared": 0.06771949596372756
      }
    },
    {
      "name": "power",
      "regime": "low",
      "phase": "scrambled",
      "H": 1.3876727050209576,
      "minJ": 0.8672954406380985,
      "coarse": {
        "drift": 0.00009047454670096933,
        "gauss": 6.5503158452884236e-15,
        "slip": 0,
        "maxD": 1.1509610439804812,
        "maxFlux": 0.47397274042360404,
        "finalFlux": -0.3590822470876967,
        "meanFluxVelocitySquared": 0.08599249165265356
      },
      "fine": {
        "drift": 0.00002260636317275022,
        "gauss": 1.482147737874584e-14,
        "slip": 0,
        "maxD": 1.150945435888637,
        "maxFlux": 0.4739503468225568,
        "finalFlux": -0.3594267096391071,
        "meanFluxVelocitySquared": 0.08603548205469476
      }
    },
    {
      "name": "power",
      "regime": "high",
      "phase": "coherent",
      "H": 36,
      "minJ": 0.8672954406380985,
      "coarse": {
        "drift": 0.00020336771766960027,
        "gauss": 3.6415315207705135e-14,
        "slip": 118,
        "maxD": 738.7753788174234,
        "maxFlux": 137.43732825909217,
        "finalFlux": 137.43732825909217,
        "meanFluxVelocitySquared": 1.345055470250869
      },
      "fine": {
        "drift": 0.00005376382727395601,
        "gauss": 5.995204332975845e-14,
        "slip": 127,
        "maxD": 797.5810498621977,
        "maxFlux": 127.761735463727,
        "finalFlux": 127.761735463727,
        "meanFluxVelocitySquared": 1.2030386787165952
      }
    },
    {
      "name": "power",
      "regime": "high",
      "phase": "scrambled",
      "H": 36,
      "minJ": 0.8672954406380985,
      "coarse": {
        "drift": 0.00013729541891827068,
        "gauss": 4.796163466380676e-14,
        "slip": 94,
        "maxD": 591.8041552754523,
        "maxFlux": 158.23978231130505,
        "finalFlux": 158.23978231130505,
        "meanFluxVelocitySquared": 1.7774764837500323
      },
      "fine": {
        "drift": 0.000031875956248761383,
        "gauss": 9.08162434143378e-14,
        "slip": 89,
        "maxD": 560.8654517500449,
        "maxFlux": 171.0810578269056,
        "finalFlux": 171.0810578269056,
        "meanFluxVelocitySquared": 2.0667201709997696
      }
    },
    {
      "name": "random",
      "regime": "low",
      "phase": "coherent",
      "H": 1.371116785375093,
      "minJ": 0.8569479908594331,
      "coarse": {
        "drift": 0.00008879903128944377,
        "gauss": 7.549516567451064e-15,
        "slip": 0,
        "maxD": 1.097326036414236,
        "maxFlux": 0.4765502544016627,
        "finalFlux": 0.010981465445924647,
        "meanFluxVelocitySquared": 0.09687400596174817
      },
      "fine": {
        "drift": 0.000022198856674204848,
        "gauss": 1.0158540675320182e-14,
        "slip": 0,
        "maxD": 1.0972389809782597,
        "maxFlux": 0.4765365108875093,
        "finalFlux": 0.011538025907305923,
        "meanFluxVelocitySquared": 0.09686449028021031
      }
    },
    {
      "name": "random",
      "regime": "low",
      "phase": "scrambled",
      "H": 1.371116785375093,
      "minJ": 0.8569479908594331,
      "coarse": {
        "drift": 0.00009023933075180679,
        "gauss": 1.1435297153639112e-14,
        "slip": 0,
        "maxD": 1.2028972704681704,
        "maxFlux": 0.4613690098232364,
        "finalFlux": 0.07126977574707546,
        "meanFluxVelocitySquared": 0.08725255021608316
      },
      "fine": {
        "drift": 0.00002255804902562275,
        "gauss": 9.547918011776346e-15,
        "slip": 0,
        "maxD": 1.2023946628496662,
        "maxFlux": 0.46135981820074123,
        "finalFlux": 0.0717288719263491,
        "meanFluxVelocitySquared": 0.08726558919717135
      }
    },
    {
      "name": "random",
      "regime": "high",
      "phase": "coherent",
      "H": 36,
      "minJ": 0.8569479908594331,
      "coarse": {
        "drift": 0.00011072167704018199,
        "gauss": 3.086420008457935e-14,
        "slip": 76,
        "maxD": 480.4068324674247,
        "maxFlux": 140.80409623772823,
        "finalFlux": 140.80409623772823,
        "meanFluxVelocitySquared": 1.4155665314776007
      },
      "fine": {
        "drift": 0.00003204804863421451,
        "gauss": 4.1300296516055823e-14,
        "slip": 86,
        "maxD": 542.8367619023319,
        "maxFlux": 125.46120794564247,
        "finalFlux": 125.46120794564247,
        "meanFluxVelocitySquared": 1.1377985122881504
      }
    },
    {
      "name": "random",
      "regime": "high",
      "phase": "scrambled",
      "H": 36,
      "minJ": 0.8569479908594331,
      "coarse": {
        "drift": 0.00015074991700170237,
        "gauss": 5.81756864903582e-14,
        "slip": 83,
        "maxD": 522.2213215919447,
        "maxFlux": 172.5758919634737,
        "finalFlux": 172.5758919634737,
        "meanFluxVelocitySquared": 2.114372252307707
      },
      "fine": {
        "drift": 0.00003322987249054776,
        "gauss": 7.638334409421077e-14,
        "slip": 81,
        "maxD": 507.0164946954187,
        "maxFlux": 189.26221726058546,
        "finalFlux": 189.26221726058546,
        "meanFluxVelocitySquared": 2.528415493353911
      }
    }
  ],
  "uniform": [
    {
      "E": 2.1,
      "theory": 5.722385744397784,
      "observed": 5.722032526043797,
      "maxRelativePeriodError": 0.00006172848459873315,
      "coarseDrift": 0.00008229560805039782,
      "fineDrift": 0.00002057204463468132
    },
    {
      "E": 3,
      "theory": 3.3132763404732004,
      "observed": 3.313226718633486,
      "maxRelativePeriodError": 0.000014983731796425204,
      "coarseDrift": 0.00009001206392755812,
      "fineDrift": 0.000022500753383170036
    },
    {
      "E": 5,
      "theory": 2.2484039195933323,
      "observed": 2.248379930857263,
      "maxRelativePeriodError": 0.000010678665165464452,
      "coarseDrift": 0.00010668194611151982,
      "fineDrift": 0.00002666759760217019
    }
  ]
}
~~~
