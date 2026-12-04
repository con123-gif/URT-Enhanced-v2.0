# SC59 — Recoil-generated logarithmic return comb and half-weighted threshold

2026-12-04. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped classical collision model and its weighted Mellin asymptotic; P1/G1 OPEN. Independent audit pending. No novelty-in-literature, RH proof, or universal physical law claim. Preflight: root AGENTS, continuity 61459cfd, state d5399d3e, log 65e391bc, protocol ca67d897, manager BOARD 7472afc1 (M56), SC58 commit f188282a39d1eb9b606d71106d15ea296bc2cb50 full diff; SCATTERING 9a87e999, SPIRAL_INTERACTIONS 63cdcb79 and main SPIRAL_COMPUTATION b5cf0ec0 checked for recoil/return overlap. M16–29 geodesic recurrence and interaction lane saddle residence differ from this free moving-boundary radiation/work problem. Latest separate Cathedral CI summary 141e3ec492c873bf33d3074e4733676d63ba9ebd FAIL run 47253257858, q175_p8_beta_minus_09_strip; not this project's certificate, not modified. Full earlier transcripts and auxiliary archive not exhaustively recovered. No old records, workflow, schedule or gate changes. This note is manager handoff; board is manager-owned.

## Autonomous physical mechanism (not a prescribed expansion)

One collinear massless ray/particle carrying positive energy e, two massive freely translating perfectly reflecting mirrors of rest energies mL,mR, initially at rest, positions -L/2,+L/2, photon initially in their interior moving right. Units c=1, energies in same arbitrary unit, t/L dimensionless (restore c t/L). Instantaneous elastic reflection is an idealized point collision, no external forces, absorption, springs, drive, assumed geometry dilation, prime input or field phase. For incident direction d=+/-1 and mirror signed momentum p, write a=sqrt(m^2+p^2)+d p. Local light-cone energy-momentum conservation gives

a'=a+2e, e'=e m^2/[a(a+2e)], p'=p+d(e+e').

Indeed the mirror's other null momentum goes from m²/a to m²/a', with difference 2e'; incoming and outgoing photon directions opposite. Thus total E and P conserved exactly. Between impacts all three move inertially. Each mirror moves outward after its first collision; outward momenta monotonically increase in magnitude, bounded by conserved energy. After both have been hit once, each has strictly positive outward rapidity magnitude, so e'/e <= exp(-2|y|)<1 uniformly from then on. Therefore e tends exponentially to zero in bounce count; momenta converge and the tail momentum error is bounded by the remaining geometric impulse sum. Mirrors remain strictly subluminal with a uniform speed bound, recede and are caught by the photon each time; impacts have no finite-time accumulation since separation is nondecreasing and initial L>0.

Let yL,yR be limiting signed mirror rapidities, and S²=E_total²-P_total². Since limiting photon energy is zero,
cosh(yR-yL)=(S²-mL²-mR²)/(2mLmR).
Define G=2(yR-yL)>0 and r=exp(G). This is derived from independent initial masses/energy/momentum; no frequency is prescribed. The limiting energy ratio per right-to-right round trip is r^-1, by the two Doppler factors exp(-2yR) and exp(2yL).

Let D be mirror separation at a right collision. With vR its post-impact velocity and vL the left velocity, time to left impact is D/(1+vL) and new separation D(1+vR)/(1+vL). The subsequent left-to-right separation factor is (1-vL_new)/(1-vR). Thus round-trip separation multiplier tends to [(1+vR)/(1-vR)] [(1-vL)/(1+vL)] = r. Finite velocities and event times are causal, even as t increases exponentially with event index.

## Exact asymptotic and receiver prediction

Index right collisions k=0,1,..., incident energies e_k and times t_k>0. Initial coarse geometric decay O(q^k) for some q<1 yields summable velocity corrections and therefore summable relative errors in e_{k+1}/e_k and D_{k+1}/D_k compared with r^-1 and r respectively. Convergent positive infinite products give constants B,D0>0 with e_k~B r^-k, D_k~D0 r^k. This sharpens the momentum errors to O(r^-k), so product-tail errors are O(r^-k). Inter-event time per cycle is D_k times a positive smooth function of the involved velocities, hence t_{k+1}-t_k=C0 r^k+O(1); summing yields t_k=C r^k+O(k+1), C>0. Thus e_k t_k -> BC, e_{k+1}/e_k -> exp(-G) and log(t_{k+1}/t_k) -> G. Exact asymptotic energy/return relation is not due to externally imposed r, but r varies continuously with the independently calibrated initial energies and rest masses.

For eta_k=log(t_k/L), log-time return-event comb has fundamental angular frequency 2pi/G with all integer harmonics. This is coherence of event times, NOT measured electromagnetic carrier phase or a bound wave eigenmode. Normalized equal-count receiver at its own predicted frequency has modulus tending to 1 for late blocks (even while each measured pulse becomes exponentially weak). Energy is transferred to mechanical motion; there is no perpetual finite-power source.

Define *mathematical* energy-normalized packet coefficient a_k=(e_k/e0)^(1/2), not an assertion of fixed laboratory field amplitude. Its weighted return transform F(z)=sum a_k exp(z eta_k) converges absolutely for Re z<1/2. By the estimates above,

F(z)= (B/e0)^(1/2) (C/L)^z / [1-exp((z-1/2)G)] + R(z),

with R analytic for Re z<3/2: on each compact in that half-plane, the residual terms are O_K((k+1) r^{(Re z-3/2)k}). Therefore the idealized return transform has actual simple poles exactly at z=1/2+2pi i j/G in the strip of continuation, including j=0. Numerator nonzero, analytic remainder cannot cancel them. If energy rather than square-root energy weights are used, the same argument gives absolute abscissa 1 and poles at 1+2pi i j/G, remainder analytic for Re z<2. A critical half-weighted line plus a log-time recurrence is consequently NOT sufficient evidence of RH physics: here the line is the ordinary square-root energy convention plus geometric return density, the spacing is preparation dependent and uniform, not the zeta spectrum. For a synthetic power-law time sequence t_k~k^b, e_k~t_k^-1, comparison test gives absolute abscissa 1/2-1/b, explicitly isolating return density. The synthetic comparison is not an autonomous mechanical trajectory. No claim that all RH-inspired physical mechanisms are excluded.

## Actual execution and controls

JavaScript numerical event model ran twice in tool runtime, 39 trajectories x 128 collisions = 4992 exact-formula collision updates per execution, no fixed time step, double precision. Seven named preparations and 32 seeded random positive masses/energies/initial positions; none of the frequencies fitted. 512 phase-scrambled statistical controls and 512 independent exponential log-wait controls, 32 samples each, at the golden-mass preparation's predicted G; four power-law schedules. All assertions succeeded both executions. Randomized *positions* are physical preparations, phase-scrambled and random delay samples are explicitly surrogate receiver controls, not additional physical trajectories. The source output key randomOmegaRange is actually min/max across all 39 trajectories, including named cases; do not interpret as random-only range.

Maximum relative total energy error 4.24309008073632e-16, normalized momentum 1.719469686020623e-16, work residual relative to initial ray energy 2.0643209364124004e-14. Maximum final log-gap and log-energy decrement errors 2.3092638912203256e-14 and 1.865174681370263e-14; max spread in eta+log(e/e0) over late 32 returns 4.3174655317557153e-7. Min predicted-frequency event coherence 0.9999999999994439. Golden mass ratio phi gives G=1.1229212541081244, omega=5.595392628105504; non-golden mass 1.5 gives G=1.1392362000733862, omega=5.515261283634458; equally strong comb. Neither has strong response at separately nominated 2pi/log(phi). All-case omega range 2.473642329301213,11.144023696963302. Random-phase RMS 0.1701382588424649 vs independent phase theoretical 1/sqrt(32)=0.17677669529663687; exponential log-delay RMS 0.1800543917897644. Power-law finite short-window coherence can be large (especially b=.5); not a line in the infinite log-time limit by this statistic alone. No statistical confidence interval or interval-arithmetic certificate. Numerical conservation cannot resolve individual late recoil below floating-point mirror-energy resolution; the analytic collision identity, not the float residual, supports the limiting assertion. Some tail coherences print slightly above 1 from rounding, not physical amplification. Late packet energies are extremely small: ideal reflection is not an experimentally certified limit.

Complete executed output:
~~~json
{
  "rows": [
    {
      "name": "equal-low",
      "mL": 1,
      "mR": 1,
      "e0": 0.02,
      "L": 1,
      "xFrac": 0.5,
      "gap": 0.5638165781082938,
      "omega": 11.144023696963302,
      "measuredGap": 0.5638165781082733,
      "red": -0.5638165781082947,
      "invSpread": 4.3174655317557153e-7,
      "line": 0.9999999999994439,
      "common": 0.06083999883013131,
      "errE": 2.1984614349013e-16,
      "errP": 2.404567194423297e-17,
      "errW": 2.0643209364124004e-14,
      "initialPhoton": 0.02,
      "lastPhoton": 3.057434431041061e-17,
      "finalEta": 35.5295016856784
    },
    {
      "name": "equal-mid",
      "mL": 1,
      "mR": 1,
      "e0": 0.1,
      "L": 1,
      "xFrac": 0.5,
      "gap": 1.244725007429558,
      "omega": 5.047850143345952,
      "measuredGap": 1.244725007429551,
      "red": -1.2447250074295653,
      "invSpread": 1.4210854715202004e-14,
      "line": 0.9999999999999998,
      "common": 0.021249103080393145,
      "errE": 2.1147105230955362e-16,
      "errP": 9.912705577010326e-17,
      "errW": 4.579669976578771e-15,
      "initialPhoton": 0.1,
      "lastPhoton": 3.864461073454213e-35,
      "finalEta": 77.76844329672105
    },
    {
      "name": "equal-high",
      "mL": 1,
      "mR": 1,
      "e0": 0.4,
      "L": 1,
      "xFrac": 0.5,
      "gap": 2.3858214619860973,
      "omega": 2.6335521778520237,
      "measuredGap": 2.3858214619860973,
      "red": -2.3858214619860973,
      "invSpread": 2.842170943040401e-14,
      "line": 1.0000000000000002,
      "common": 0.2099129355963537,
      "errE": 1.8503717077085943e-16,
      "errP": 4.625929269271486e-17,
      "errW": 1.2490009027033011e-15,
      "initialPhoton": 0.4,
      "lastPhoton": 1.1826465964827922e-65,
      "finalEta": 149.213100419659
    },
    {
      "name": "golden-mass",
      "mL": 1,
      "mR": 1.618033988749895,
      "e0": 0.1,
      "L": 1,
      "xFrac": 0.5,
      "gap": 1.1229212541081244,
      "omega": 5.595392628105504,
      "measuredGap": 1.122921254108121,
      "red": -1.122921254108121,
      "invSpread": 2.1316282072803006e-14,
      "line": 1,
      "common": 0.030880109297317358,
      "errE": 1.6338618710736302e-16,
      "errP": 4.0846546776840756e-17,
      "errW": 4.440892098500626e-15,
      "initialPhoton": 0.1,
      "lastPhoton": 8.167712115279914e-32,
      "finalEta": 70.08966405015931
    },
    {
      "name": "non-golden-mass",
      "mL": 1,
      "mR": 1.5,
      "e0": 0.1,
      "L": 1,
      "xFrac": 0.5,
      "gap": 1.1392362000733862,
      "omega": 5.515261283634458,
      "measuredGap": 1.1392362000733982,
      "red": -1.139236200073384,
      "invSpread": 2.1316282072803006e-14,
      "line": 1,
      "common": 0.023561713055365613,
      "errE": 1.7080354225002407e-16,
      "errP": 3.202566417187951e-17,
      "errW": 4.579669976578771e-15,
      "initialPhoton": 0.1,
      "lastPhoton": 2.92880458112031e-32,
      "finalEta": 71.11801891895038
    },
    {
      "name": "phase-shift",
      "mL": 1,
      "mR": 1.618033988749895,
      "e0": 0.1,
      "L": 1,
      "xFrac": 0.18,
      "gap": 1.1229212541081244,
      "omega": 5.595392628105504,
      "measuredGap": 1.122921254108121,
      "red": -1.122921254108121,
      "invSpread": 2.1316282072803006e-14,
      "line": 1,
      "common": 0.030880109297317358,
      "errE": 1.6338618710736302e-16,
      "errP": 4.0846546776840756e-17,
      "errW": 4.440892098500626e-15,
      "initialPhoton": 0.1,
      "lastPhoton": 8.167712115279914e-32,
      "finalEta": 70.08966405015931
    },
    {
      "name": "scale-shift",
      "mL": 1,
      "mR": 1.618033988749895,
      "e0": 0.1,
      "L": 3,
      "xFrac": 0.5,
      "gap": 1.1229212541081244,
      "omega": 5.595392628105504,
      "measuredGap": 1.122921254108121,
      "red": -1.122921254108121,
      "invSpread": 2.1316282072803006e-14,
      "line": 1,
      "common": 0.03088010929731736,
      "errE": 1.6338618710736302e-16,
      "errP": 4.0846546776840756e-17,
      "errW": 4.440892098500626e-15,
      "initialPhoton": 0.1,
      "lastPhoton": 8.167712115279914e-32,
      "finalEta": 70.08966405015931
    }
  ],
  "randomCount": 32,
  "randomOmegaRange": [
    2.473642329301213,
    11.144023696963302
  ],
  "maxGapError": 2.3092638912203256e-14,
  "maxRedError": 1.865174681370263e-14,
  "maxInvSpread": 4.3174655317557153e-7,
  "minCoherence": 0.9999999999994439,
  "maxEnergyError": 4.24309008073632e-16,
  "maxMomentumError": 1.719469686020623e-16,
  "maxWorkError": 2.0643209364124004e-14,
  "randomPhase": {
    "mean": 0.15071439272181142,
    "rms": 0.1701382588424649
  },
  "randomDelay": {
    "mean": 0.1586288160609505,
    "rms": 0.1800543917897644
  },
  "power": [
    {
      "b": 0.5,
      "coherence": 0.8573277043575454,
      "criticalExponent": -1.5
    },
    {
      "b": 1,
      "coherence": 0.5053834806815155,
      "criticalExponent": -0.5
    },
    {
      "b": 2,
      "coherence": 0.18593516121965958,
      "criticalExponent": 0
    },
    {
      "b": 4,
      "coherence": 0.13461476341976217,
      "criticalExponent": 0.25
    }
  ]
}
~~~

Reproduce (save as sc59.js, run node sc59.js; executed here in JS runtime rather than Node or CI):
~~~javascript
function sc59(){
 const phi=(1+Math.sqrt(5))/2;
 let state=591204;
 const rng=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296};
 const assert=(x,msg)=>{if(!x)throw Error(msg)};
 function run(name,mL,mR,e0,L,xFrac,K=64){
  let m=[mL,mR],p=[0,0],x=[-L/2,L/2],xp=L*(xFrac-.5),t=0,e=e0,d=1;
  const Et=mL+mR+e0,Pt=e0,S2=Et*Et-Pt*Pt;
  const gap=2*Math.acosh((S2-mL*mL-mR*mR)/(2*mL*mR));
  let errE=0,errP=0,errW=0,work=0,right=[],lastE=e;
  for(let n=0;n<2*K;n++){
   const i=d===1?1:0;
   const em=m.map((v,j)=>Math.hypot(v,p[j])),v=p.map((v,j)=>v/em[j]);
   const dt=(x[i]-xp)/(d-v[i]);assert(dt>0&&Number.isFinite(dt),"collision order");
   t+=dt; x=x.map((v0,j)=>v0+v[j]*dt);xp=x[i];
   if(i===1)right.push({eta:Math.log(t/L),logE:Math.log(e/e0),t,e});
   const a=em[i]+d*p[i],ep=e*m[i]*m[i]/(a*(a+2*e));
   p[i]+=d*(e+ep);
   const em2=m.map((v,j)=>Math.hypot(v,p[j]));
   work+=e-ep;
   errW=Math.max(errW,Math.abs((em2[0]+em2[1]-mL-mR)-work)/e0);
   errE=Math.max(errE,Math.abs(em2[0]+em2[1]+ep-Et)/Et);
   errP=Math.max(errP,Math.abs(p[0]+p[1]-d*ep-Pt)/Et);
   assert(ep<=lastE*(1+1e-14)&&ep>0,"outward redshift");
   lastE=ep;e=ep;d=-d;
  }
  const end=right.at(-1),before=right.at(-2),tail=right.slice(-32),omega=2*Math.PI/gap;
  const measuredGap=end.eta-before.eta,red=end.logE-before.logE;
  const invariant=tail.map(r=>r.eta+r.logE);
  const invSpread=Math.max(...invariant)-Math.min(...invariant);
  const coh=(phases)=>Math.hypot(phases.reduce((s,x)=>s+Math.cos(x),0),phases.reduce((s,x)=>s+Math.sin(x),0))/phases.length;
  const line=coh(tail.map(r=>omega*r.eta)),common=coh(tail.map(r=>2*Math.PI/Math.log(phi)*r.eta));
  assert(errE<2e-14&&errP<2e-14&&errW<1e-11,"conservation");
  assert(Math.abs(measuredGap-gap)<1e-8&&Math.abs(red+gap)<1e-8,"asymptotic spacing");
  assert(line>.99999999&&invSpread<.0001,"coherent asymptotic comb");
  return {name,mL,mR,e0,L,xFrac,gap,omega,measuredGap,red,invSpread,line,common,errE,errP,errW,initialPhoton:e0,lastPhoton:end.e,finalEta:end.eta};
 }
 const cases=[["equal-low",1,1,.02,1,.5],["equal-mid",1,1,.1,1,.5],["equal-high",1,1,.4,1,.5],["golden-mass",1,phi,.1,1,.5],["non-golden-mass",1,1.5,.1,1,.5],["phase-shift",1,phi,.1,1,.18],["scale-shift",1,phi,.1,3,.5]];
 const rows=cases.map(c=>run(...c));
 for(let j=0;j<32;j++)rows.push(run("random-"+j,.7+1.5*rng(),.7+1.5*rng(),.04+.46*rng(),.5+2*rng(),.1+.8*rng()));
 const max=k=>Math.max(...rows.map(r=>r[k]));
 const min=k=>Math.min(...rows.map(r=>r[k]));
 const coh=p=>Math.hypot(p.reduce((s,x)=>s+Math.cos(x),0),p.reduce((s,x)=>s+Math.sin(x),0))/p.length;
 let phase=[],jitter=[],power=[];const N=32,G=rows[3].gap;
 for(let j=0;j<512;j++){
  phase.push(coh(Array.from({length:N},()=>2*Math.PI*rng())));
  let eta=0,ps=[];for(let n=0;n<N;n++){eta+=-G*Math.log(Math.max(1e-12,1-rng()));ps.push(2*Math.PI*eta/G)}
  jitter.push(coh(ps));
 }
 for(const b of [.5,1,2,4]){let eta=Array.from({length:N},(_,i)=>b*Math.log(1+i+N));power.push({b,coherence:coh(eta.map(v=>2*Math.PI*v/G)),criticalExponent:.5-1/b})}
 const mean=a=>a.reduce((s,v)=>s+v,0)/a.length;
 const rms=a=>Math.sqrt(mean(a.map(x=>x*x)));
 assert(Math.abs(rms(phase)-1/Math.sqrt(N))<.025,"random control");
 return {rows:rows.slice(0,7),randomCount:32,randomOmegaRange:[min("omega"),max("omega")],maxGapError:Math.max(...rows.map(r=>Math.abs(r.gap-r.measuredGap))),maxRedError:Math.max(...rows.map(r=>Math.abs(r.red+r.gap))),maxInvSpread:max("invSpread"),minCoherence:min("line"),maxEnergyError:max("errE"),maxMomentumError:max("errP"),maxWorkError:max("errW"),randomPhase:{mean:mean(phase),rms:rms(phase)},randomDelay:{mean:mean(jitter),rms:rms(jitter)},power};
}
console.log(JSON.stringify(sc59(),null,2));
~~~

## Manager handoff / falsifiable prediction

Separately measure initial total energy and momentum, mirror rest masses and event times in a freely expanding one-dimensional reflector pair. Predict log return spacing G and the log energy decrement -G with no calibrated frequency or fitted expansion trajectory. The golden and non-golden mass cases and arbitrary energies test universality; pulse-energy and arrival-time signals must both be measured, with detector backreaction/reflectivity accounted for. Physical readout requires finite bandpass, reflection bandwidth, mirror size and actual coherent field phases, which this one-ray model does not supply. The known relativistic radiation-pressure/Doppler mechanism (background e.g. https://arxiv.org/abs/1312.3267 and https://doi.org/10.1103/PhysRevD.82.045028) is not itself new. This is a specific counterexample to the *sufficiency* of the half-weighted pole line and log recurrence, not a fundamental discovery. Do not notify as such. Independent audit requested for the exact asymptotic and analytic residual, including energy-vs-amplitude distinction.

RESUME HERE: do not scan further single-ray mass ratios. If distinct from other lanes, test multiple coexisting rays sharing the same finite mirror masses and conserving energy/momentum, comparing whether reciprocal recoil locks or destroys their independent return offsets without assigning frequencies. Include non-reflection/escape controls and distinguish count comb from coherent field. If still just common ballistic Doppler scaling, retire as standalone arithmetic generator. P1/G1 OPEN. No schedule changes.
