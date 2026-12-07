# X127 — Three different frequency measures for a conservative spin trimer
2026-12-07; Research Synthesis / Exposition; M126 handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this scoped result; P1/G1 OPEN. Not a new fundamental discovery. No change to schedules or manager ownership.

Continuity: BOARD bc5aad6b (M126 spin trimer, including exact rotations and 24 author-reported trajectory integrations); X126 f6a5dcb1 (magnetic pair, distinct model); I124 dd541288 (distinct two-dimer marked crossing statistics, manager-audited, not rerun); AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, Cathedral summary d02398d8 PASS for earlier 590e576 only. Read board latest handoffs and scanned prior event-weighted/recurrence-period wording. Auxiliary archive and historical retrieval incomplete. No new trajectory sweep, detector threshold analysis (Certification's lane), or manager board edit.

Hypothesis: a heavy-tailed distribution of individual periods might imply a universal heavy-tailed event clock or divergent low-frequency work spectrum. This is false in M126's exact trimer, without primes or zeta inputs. Let J>0, |K|<J, d=|K-J|, x=b/2. On h=-K the independently prepared invariant orientation shell gives x uniform on (0,1), with exchange angular frequency w=2dx. The central bond is h1=Jbc/2+A(x)cos(w tau+phase), c=-Kx/J and A(x)=J sqrt((1-x²)(1-(K/J)² x²)). The other bond has opposite varying component. The exact Hamiltonian motion from M126 is the source of this waveform; the experiment samples that solution rather than introducing a driving signal. Time tau=E0 t/S, physical bond energy E0 h1, physical power (E0²/S)h1'. 

Four measures of the same system are distinct:
1. One trajectory chosen uniformly from the shell: frequency CDF x. Period P=Pmin/x, Pmin=pi/d; survival Pmin/p for p>=Pmin, infinite ensemble mean.
2. Pool successive same-direction centered crossings over independent stationary preparations and equal observation durations (not intervals between crossings from different systems). The crossing rate per trajectory is 1/P=x/Pmin. Uniform phase gives expected event count exactly duration/P. Thus event-marked frequency density 2x, CDF x². Period survival (Pmin/p)², finite mean 2Pmin. The event-weighted second moment still diverges. An observer selecting events rather than systems loses the original infinite mean. Random phase is justified by azimuthal rotational invariance of the shell; phases in the experiment are seeded.
3. Positive-frequency power spectrum of each centered bond, averaged over the ensemble, weights x by A²/2. Centering here removes each trajectory's own mean; otherwise an additional zero-frequency atom is present. Let r=K/J, F(x)=x-(1+r²)x³/3+r²x⁵/5. Normalized cumulative spectral power F(x)/F(1).
4. The bond work-rate spectrum multiplies the preceding weight by w². Its normalized CDF G(x)/G(1), G(x)=x³/3-(1+r²)x⁵/5+r²x⁷/7. The net signed work on a bond over its complete cycle vanishes, despite nonzero RMS work rate; both bond variations cancel. In the low-frequency limit the four cumulative measures scale as x,x²,x,x³ respectively. No universal logarithmic hierarchy, arithmetic frequencies, or RH-specific critical energy follows. In particular, event sampling and work measurement are not interchangeable. K=J has no exchange events or work and normalized exchange spectra are undefined, not zero-valued probability measures.

Physical discriminator: calibrate the three exchange constants separately, select a narrow total-energy window near -K, record centered bond signals and same-direction crossing counts from independent preparations for a common duration. Count systems equally for the first measure, crossings equally for the second, and integrate the centered bond and derivative power for the remaining two. Compare CDFs at the same physical frequencies. The exact ideal predictions above require perfect detection and a sufficiently narrow window; finite-duration censoring of intervals, anisotropy, damping, noise, and missing crossings must be modeled before laboratory application. No assumed ergodicity or mixing of the conserved b across a single trajectory. Do not infer a temporal renewal law from the pooled period marks. 

Executed numerical certificate in JS isolate: 20,000 midpoint b values per profile, 64 waveform samples per nondegenerate trajectory, 3 nondegenerate profiles and equal control. Uses M126 half-coupling, inverse-power coefficient and one seeded random coefficient, no fitted arithmetic data. Equal-duration event window H=1000 maximum-frequency cycles per profile. Uses exact orbit formulas, not independent ODE solver or lab measurements; Fourier and mean-square checks are independent sums on those sampled waveforms. Stratified b quadrature, finite resolution, ideal phase sampling, selected cutoff fractions and profiles are investigator choices. The power-law control varies the coupling coefficient rather than prescribing a power-law spectrum. Equal control handled analytically (no false normalized spectra). All assertions executed locally; no CI or independent laboratory validation. No claim of literature novelty.

Reproduce (save as x127.js and run node x127.js):
~~~js

// Node.js, no dependencies. M126 fixed-energy trimer, J=1, E0/S=1.
// Random initial phase, stratified invariant b; exact orbit, no RH inputs.
let seed=20261207;
function random(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;}
const N=20000, L=64, H=1000, cuts=[.1,.25,.5], out=[];
for(const [name,K] of [['half',.5],['power',2**(-1.5)],['random',.15432325317806153],['equal',1]]){
 const d=Math.abs(K-1), wmax=2*d, sums=[0,0], low=cuts.map(()=>[0,0,0,0]);
 let events=0,maxDFT=0,maxWork=0,meanRate=0,meanPeriodNumer=0,ensemblePeriod=0,expectedCount=0;
 for(let i=0;i<N;i++){
  const x=(i+.5)/N,b=2*x,w=d*b,phase=random(),c=-K*x;
  const amp=Math.sqrt((1-x*x)*(1-c*c)),offset=b*c/2;
  if(d===0)continue;
  // Sample actual h1 on its own cycle, Fourier fundamental from exact trajectory.
  let re=0,im=0,power=0,work=0;
  for(let j=0;j<L;j++){
   const a=2*Math.PI*j/L,theta=a+2*Math.PI*phase,h=offset+amp*Math.cos(theta),v=-w*amp*Math.sin(theta);
   re+=(h-offset)*Math.cos(a)/L;im-=(h-offset)*Math.sin(a)/L;
   power+=(h-offset)**2/L;work+=v*v/L;
  }
  maxDFT=Math.max(maxDFT,Math.abs(power-2*(re*re+im*im)),Math.abs(power-amp*amp/2));
  maxWork=Math.max(maxWork,Math.abs(work-w*w*amp*amp/2));
  const n=Math.floor(H*x+phase),period=2*Math.PI/w;
  events+=n;expectedCount+=H*x;meanRate+=w/(2*Math.PI)/N;meanPeriodNumer+=n*period;ensemblePeriod+=period/N;
  sums[0]+=power;sums[1]+=work;
  for(let k=0;k<cuts.length;k++)if(x<=cuts[k]){low[k][0]++;low[k][1]+=n;low[k][2]+=power;low[k][3]+=work;}
 }
 if(d===0){out.push({name,K,events,exchangePower:0,workPower:0});continue;}
 const F=(x)=>x-(1+K*K)*x**3/3+K*K*x**5/5;
 const G=(x)=>x**3/3-(1+K*K)*x**5/5+K*K*x**7/7;
 const rows=cuts.map((x,k)=>({x,measured:[low[k][0]/N,low[k][1]/events,low[k][2]/sums[0],low[k][3]/sums[1]],predicted:[x,x*x,F(x)/F(1),G(x)/G(1)]}));
 const error=Math.max(...rows.flatMap(r=>r.measured.map((v,i)=>Math.abs(v-r.predicted[i]))));
 if(!(maxDFT<1e-12&&maxWork<1e-12&&error<.0001&&Math.abs(events-expectedCount)<N))throw Error('certificate failed');
 out.push({name,K,events,expectedCount,rows,error,maxDFT,maxWork,meanRate,meanEventPeriod:meanPeriodNumer/events,predEventPeriod:2*Math.PI/d,finiteGridMeanTrajectoryPeriod:ensemblePeriod,exchangePower:sums[0]/N,workPower:sums[1]/N});
}
console.log(JSON.stringify(out,null,2));

~~~
Exact execution output:
~~~json
[
  {
    "name": "half",
    "K": 0.5,
    "events": 10000055,
    "expectedCount": 10000000,
    "rows": [
      {
        "x": 0.1,
        "measured": [
          0.1,
          0.010000444997552514,
          0.15723763158110898,
          0.0027790298257143967
        ],
        "predicted": [
          0.1,
          0.010000000000000002,
          0.15723763157894738,
          0.0027790300000000013
        ]
      },
      {
        "x": 0.25,
        "measured": [
          0.25,
          0.06250355623044074,
          0.3845343338869364,
          0.04171752887169836
        ],
        "predicted": [
          0.25,
          0.0625,
          0.384534333881579,
          0.04171752929687501
        ]
      },
      {
        "x": 0.5,
        "measured": [
          0.5,
          0.2500066249635627,
          0.7097039473783616,
          0.28671874925454116
        ],
        "predicted": [
          0.5,
          0.25,
          0.7097039473684211,
          0.28671875
        ]
      }
    ],
    "error": 0.000006624963562684716,
    "maxDFT": 7.216449660063518e-16,
    "maxWork": 9.71445146547012e-17,
    "meanRate": 0.07957747154594766,
    "meanEventPeriod": 12.564925304790302,
    "predEventPeriod": 12.566370614359172,
    "finiteGridMeanTrajectoryPeriod": 74.56254482658291,
    "exchangePower": 0.31666666674479216,
    "workPower": 0.05952380960193452
  },
  {
    "name": "power",
    "K": 0.3535533905932738,
    "events": 9999994,
    "expectedCount": 10000000,
    "rows": [
      {
        "x": 0.1,
        "measured": [
          0.1,
          0.0099983059989836,
          0.1532696153776088,
          0.002623693231050375
        ],
        "predicted": [
          0.1,
          0.010000000000000002,
          0.15326961538461537,
          0.002623693396226416
        ]
      },
      {
        "x": 0.25,
        "measured": [
          0.25,
          0.0624975374985225,
          0.37563852161816014,
          0.039540992180446134
        ],
        "predicted": [
          0.25,
          0.0625,
          0.37563852163461536,
          0.03954099259286557
        ]
      },
      {
        "x": 0.5,
        "measured": [
          0.5,
          0.25000065000039,
          0.6983173076667399,
          0.27557488129689167
        ],
        "predicted": [
          0.5,
          0.25,
          0.6983173076923077,
          0.27557488207547176
        ]
      }
    ],
    "error": 0.000002462501477500101,
    "maxDFT": 8.326672684688674e-16,
    "maxWork": 1.942890293094024e-16,
    "meanRate": 0.10288517333207621,
    "meanEventPeriod": 9.718319682871215,
    "predEventPeriod": 9.71957345858145,
    "finiteGridMeanTrajectoryPeriod": 57.67107734930569,
    "exchangePower": 0.32500000009114577,
    "workPower": 0.10546828871003806
  },
  {
    "name": "random",
    "K": 0.15432325317806153,
    "events": 9999983,
    "expectedCount": 10000000,
    "rows": [
      {
        "x": 0.1,
        "measured": [
          0.1,
          0.009995816992888889,
          0.1502036033841235,
          0.002510266734935322
        ],
        "predicted": [
          0.1,
          0.010000000000000002,
          0.1502036033980315,
          0.002510266893433636
        ]
      },
      {
        "x": 0.25,
        "measured": [
          0.25,
          0.06249700624491061,
          0.36876489366175197,
          0.03795168908616496
        ],
        "predicted": [
          0.25,
          0.0625,
          0.36876489369465126,
          0.03795168948890588
        ]
      },
      {
        "x": 0.5,
        "measured": [
          0.5,
          0.24999572499273248,
          0.6895190638766701,
          0.26743764938229403
        ],
        "predicted": [
          0.5,
          0.25,
          0.6895190639291536,
          0.2674376501831981
        ]
      }
    ],
    "error": 0.0000042750072675179496,
    "maxDFT": 6.661338147750939e-16,
    "maxWork": 4.440892098500626e-16,
    "meanRate": 0.1345936345145848,
    "meanEventPeriod": 7.427734852928983,
    "predEventPeriod": 7.42977187299031,
    "finiteGridMeanTrajectoryPeriod": 44.08454241339276,
    "exchangePower": 0.331745622336922,
    "workPower": 0.18876523572873452
  },
  {
    "name": "equal",
    "K": 1,
    "events": 0,
    "exchangePower": 0,
    "workPower": 0
  }
]
~~~
Manager handoff: M126's heavy tail in the invariant ensemble is neither a heavy mean event interval nor infrared-divergent work. The same dynamics generate distinct measure exponents depending on observation. Keep this as a scoped physical discriminator, not a new arithmetic model; do not reopen the symmetric trimer family unless an independent arithmetic-specific observable emerges. Existing specialist lanes, physical gates, prior work, and schedules untouched.
