# P-U54 — Causal local wave mediator, bright/dark bound-state threshold
2026-12-04. Manager handoff. P1/G1 OPEN. Resume U53 fedc62c50755dcc5a10f0f0c877054b13b732f0f: electrostatic instantaneous charge correlations had no unique energy-minimizing geometry. New premise: reciprocal *dynamical* field and independently prepared resonators, no imposed primes/zeta/golden pitch. This is a simplified screened scalar mediator, not the full moving optical beam assignment M61. Read root AGENTS, leading RESEARCH_STATE, RESEARCH_LOG, protocol and continuity, CI PASS 47283099797 (unrelated), BOARD 4aa689d6 through M61, leading URT_SPIRALS, SPIRAL_INTERACTIONS, SPIRAL_COMPUTATION. Auxiliary files not exhaustively retrieved. Preserve prior files and schedules. User's independent physics mission supersedes Cathedral task queue. One additive note with embedded reproducible certificate, not Cathedral gate/registry changes.

## Physical hypothesis
A local massive wave field coupled to two resonators might independently produce a logarithmic spectral singularity, an exponential energy hierarchy, and a symmetry-selective stability threshold. Determine whether these are geometry-independent or ordinary material/geometry response. No arithmetic frequencies input. In dimensionless lattice units a=1, wave speed scale c=1, equal mass-normalized coordinates, frequencies in c/a; H = 1/2 sum_x [pi_x² + u_x² + sum_{j=1,2}(u_{x+e_j}-u_x)²] + 1/2 sum_{i=1,2} [p_i²+Omega² q_i²]+g sum_i q_i u_{x_i}. Omega²=1.5, field gap squared=1. Reciprocal Hamilton equations, local finite-range interactions; this is a lattice approximation to massive scalar-wave dynamics, not a strict relativistic causal cone (small tails possible on continuous-time lattice). Conserves combined field/resonator energy exactly in continuous time. Does not model charged particles or EM gauge fields. Positions fixed; oscillator coordinates dynamical. Chosen units, gap, coupling and geometry not predictions of nature.

For a mode below the gap, lambda=omega²=1-delta, delta>0, eliminate field via (L+delta)^(-1). With positions separated R lattice cells along x, even/odd channel satisfies D+delta=g² G_±(delta), D=Omega²-1=1/2, G_±=integral_{[-pi,pi]²}(1±cos(R kx))/(delta+4-2cos kx-2cos ky) d²k/(2pi)². Single resonator uses numerator 1. Integrating ky gives the positive 1D integral in the code. Strictly decreasing in delta, so each channel has at most one subgap bound mode. Stability of full quadratic H follows Schur complement D+1>g²G_+(1) and D+1>g²G_-(1); both checked in tested configurations. For finite R, G_+ diverges logarithmically, G_- is finite at zero because 1-cos(R kx)=O(kx²). Therefore even channel has exactly one subgap mode for every nonzero stable g; odd channel only when g>sqrt(D/G_-(0)). Equality at edge is not asserted to be a localized mode. Infinite lattice conclusion (finite periodic box has discrete spectrum). Single-channel asymptotic G0(delta)=(1/4pi)log(32/delta)+o(1), from square lattice elliptic integral G0=2K((4/(4+delta))²)/(pi(4+delta)), K parameter convention. Thus weak coupling delta~32 exp(-4pi D/g²); even pair also exponential with leading exponent -2pi D/g² at fixed R. This is logarithmic self-energy generating an essential singularity, not a sequence of prime-log frequencies. One-dimensional control G0=1/sqrt(delta(delta+4)), weak delta~g^4/(4D²). Three-dimensional control G0(0) finite, so a nonzero single-channel threshold. Neither dimensionality nor parameters selected independently. At most two subgap modes here, not an infinite hierarchy. Z=[1+g² integral (1±cos)/(...²)]^-1 is normalized resonator weight, from eliminating field and normalizing eigenvector; physical visibility of shallow modes can vanish. Time-domain test prepares only local oscillator displacement, measures late weighted frequency and amplitude, and checks energy and parity; no eigenmode initialization. Finite torus bound prediction computed separately. Peak frequency search limited to .65–1.25, not a full spectral census. Late amplitude is finite-window lock-in, not exact asymptotic bound weight.

Random controls vary integer separation uniformly using a fixed seed (not a random medium); dimensional control gives power-law and threshold instead of exponential. Numerical quadrature is floating point not rigorous enclosure; weak single mode refined; random draws are descriptive. Time integrator velocity Verlet with timestep refinement and cavity expansion. A direct RH/golden spiral interaction test not performed because the objective is independent spectral emergence; this model's geometry is a pair of point receivers, no spiral. No experimental validation. The threshold is a standard wave/impurity mechanism, not evidence of RH as a fundamental law. Status: scoped exact spectral-count obstruction plus executed physical-model calculation, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit pending. No substantial new fundamental discovery. No notification.

## Executed numerical receipt
```json
{
  "singles": [
    {
      "g": 0.65,
      "R": 0,
      "sign": 0,
      "threshold": 0,
      "delta": 0.000011127857808101993,
      "omega": 0.9999944360556172,
      "Z": 0.00033085921007122205,
      "stableMargin": 1.3926639425897478,
      "approx": 0.000011131756245997611,
      "ratio": 0.9996497912989228,
      "oneD": 0.11478021212008604,
      "oneDweak": 0.17850625000000003
    },
    {
      "g": 0.7,
      "R": 0,
      "sign": 0,
      "threshold": 0,
      "delta": 0.00008614936626338832,
      "omega": 0.9999569243891142,
      "Z": 0.0022042299900882217,
      "stableMargin": 1.37551557838811,
      "approx": 0.0000863509065642183,
      "ratio": 0.9976660314425292,
      "oneD": 0.1410774950094953,
      "oneDweak": 0.24009999999999995
    },
    {
      "g": 0.8,
      "R": 0,
      "sign": 0,
      "threshold": 0,
      "delta": 0.0016838600662576475,
      "omega": 0.999157715245067,
      "Z": 0.03195327540689545,
      "stableMargin": 1.33740810238447,
      "approx": 0.0017437084516863444,
      "ratio": 0.965677527472659,
      "oneD": 0.19939894819849657,
      "oneDweak": 0.4096000000000001
    },
    {
      "g": 1,
      "R": 0,
      "sign": 0,
      "threshold": 0,
      "delta": 0.03670026199133636,
      "omega": 0.9814783431174952,
      "Z": 0.3110214154543071,
      "stableMargin": 1.2459501599757346,
      "approx": 0.05975816741465566,
      "ratio": 0.6141463766229156,
      "oneD": 0.3327863601483627,
      "oneDweak": 1
    },
    {
      "g": 1.2,
      "R": 0,
      "sign": 0,
      "threshold": 0,
      "delta": 0.12624146842360018,
      "omega": 0.9347505183611292,
      "Z": 0.5111514275484975,
      "stableMargin": 1.1341682303650575,
      "approx": 0.4075518043320029,
      "ratio": 0.30975563617124957,
      "oneD": 0.4809294283038743,
      "oneDweak": 2.0736
    },
    {
      "g": 1.5,
      "R": 0,
      "sign": 0,
      "threshold": 0,
      "delta": 0.30757529255204696,
      "omega": 0.8321206087148383,
      "Z": 0.6113012333069728,
      "stableMargin": 0.9283878599454025,
      "approx": 1.9605187363107175,
      "ratio": 0.15688464836140192,
      "oneD": 0.7202636024203204,
      "oneDweak": 5.0625
    }
  ],
  "pairs": [
    {
      "g": 0.8,
      "R": 1,
      "sign": 1,
      "threshold": 0,
      "delta": 0.03498405135664173,
      "omega": 0.9823522528316196,
      "Z": 0.25649145680528196,
      "stableMargin": 1.2941682303650577
    },
    {
      "g": 0.8,
      "R": 1,
      "sign": -1,
      "threshold": 1.4142135623515453,
      "delta": null,
      "omega": null,
      "Z": null,
      "stableMargin": 1.3806479744038829
    },
    {
      "g": 1.2,
      "R": 1,
      "sign": 1,
      "threshold": 0,
      "delta": 0.254929155075724,
      "omega": 0.8631748634687388,
      "Z": 0.5348037337763494,
      "stableMargin": 1.0368785183213798
    },
    {
      "g": 1.2,
      "R": 1,
      "sign": -1,
      "threshold": 1.4142135623515453,
      "delta": null,
      "omega": null,
      "Z": null,
      "stableMargin": 1.2314579424087366
    },
    {
      "g": 1.5,
      "R": 1,
      "sign": 1,
      "threshold": 0,
      "delta": 0.4701726478399215,
      "omega": 0.7278924042467255,
      "Z": 0.5826604839854437,
      "stableMargin": 0.7763726848771558
    },
    {
      "g": 1.5,
      "R": 1,
      "sign": -1,
      "threshold": 1.4142135623515453,
      "delta": 0.04848228703911728,
      "omega": 0.9754576940907702,
      "Z": 0.8043963278195876,
      "stableMargin": 1.0804030350136509
    },
    {
      "g": 0.8,
      "R": 2,
      "sign": 1,
      "threshold": 0,
      "delta": 0.02045082374742302,
      "omega": 0.9897217670904167,
      "Z": 0.17144609985641693,
      "stableMargin": 1.3247765165431777
    },
    {
      "g": 0.8,
      "R": 2,
      "sign": -1,
      "threshold": 1.1730171340720656,
      "delta": null,
      "omega": null,
      "Z": null,
      "stableMargin": 1.350039688225761
    },
    {
      "g": 1.2,
      "R": 2,
      "sign": 1,
      "threshold": 0,
      "delta": 0.19316151576409046,
      "omega": 0.8982418851489333,
      "Z": 0.49308159809599655,
      "stableMargin": 1.10574716222215
    },
    {
      "g": 1.2,
      "R": 2,
      "sign": -1,
      "threshold": 1.1730171340720656,
      "delta": 0.014184691604099076,
      "omega": 0.9928823235388476,
      "Z": 0.6550637368730716,
      "stableMargin": 1.1625892985079624
    },
    {
      "g": 1.5,
      "R": 2,
      "sign": 1,
      "threshold": 0,
      "delta": 0.3798842418442061,
      "omega": 0.7874742904728979,
      "Z": 0.5672204888742971,
      "stableMargin": 0.8839799409721094
    },
    {
      "g": 1.5,
      "R": 2,
      "sign": -1,
      "threshold": 1.1730171340720656,
      "delta": 0.20703438853993772,
      "omega": 0.8904861657881398,
      "Z": 0.7312115333792683,
      "stableMargin": 0.9727957789186914
    },
    {
      "g": 0.8,
      "R": 4,
      "sign": 1,
      "threshold": 0,
      "delta": 0.011475054075277047,
      "omega": 0.9942459182338759,
      "Z": 0.10748303291009835,
      "stableMargin": 1.336106110848486
    },
    {
      "g": 0.8,
      "R": 4,
      "sign": -1,
      "threshold": 1.0238320122264444,
      "delta": null,
      "omega": null,
      "Z": null,
      "stableMargin": 1.3387100939204546
    },
    {
      "g": 1.2,
      "R": 4,
      "sign": 1,
      "threshold": 0,
      "delta": 0.15094185860051335,
      "omega": 0.9214435096084224,
      "Z": 0.4742411416763335,
      "stableMargin": 1.1312387494090936
    },
    {
      "g": 1.2,
      "R": 4,
      "sign": -1,
      "threshold": 1.0238320122264444,
      "delta": 0.09190584154116666,
      "omega": 0.9529397454502742,
      "Z": 0.6043846922949736,
      "stableMargin": 1.137097711321023
    },
    {
      "g": 1.5,
      "R": 4,
      "sign": 1,
      "threshold": 0,
      "delta": 0.3259908512251557,
      "omega": 0.8209806019479658,
      "Z": 0.5801888363561317,
      "stableMargin": 0.9238105459517089
    },
    {
      "g": 1.5,
      "R": 4,
      "sign": -1,
      "threshold": 1.0238320122264444,
      "delta": 0.28628707014270427,
      "omega": 0.8448153229299855,
      "Z": 0.6559475112739371,
      "stableMargin": 0.9329651739390984
    },
    {
      "g": 0.8,
      "R": 8,
      "sign": 1,
      "threshold": 0,
      "delta": 0.006485334018424549,
      "omega": 0.996752058428562,
      "Z": 0.06722914353696224,
      "stableMargin": 1.3373887390578818
    },
    {
      "g": 0.8,
      "R": 8,
      "sign": -1,
      "threshold": 0.9220746868600063,
      "delta": null,
      "omega": null,
      "Z": null,
      "stableMargin": 1.3374274657110585
    },
    {
      "g": 1.2,
      "R": 8,
      "sign": 1,
      "threshold": 0,
      "delta": 0.13093541950912924,
      "omega": 0.9322363329600873,
      "Z": 0.4904581249975431,
      "stableMargin": 1.134124662880234
    },
    {
      "g": 1.2,
      "R": 8,
      "sign": -1,
      "threshold": 0.9220746868600063,
      "delta": 0.12099920189865676,
      "omega": 0.9375504242979912,
      "Z": 0.5380341767900286,
      "stableMargin": 1.134211797849882
    },
    {
      "g": 1.5,
      "R": 8,
      "sign": 1,
      "threshold": 0,
      "delta": 0.3091278337049892,
      "omega": 0.8311872029182179,
      "Z": 0.6051585349446976,
      "stableMargin": 0.9283197857503654
    },
    {
      "g": 1.5,
      "R": 8,
      "sign": -1,
      "threshold": 0.9220746868600063,
      "delta": 0.30598741704393406,
      "omega": 0.8330741761428366,
      "Z": 0.6177620997780559,
      "stableMargin": 0.9284559341404406
    },
    {
      "g": 0.8,
      "R": 16,
      "sign": 1,
      "threshold": 0,
      "delta": 0.003803682113557638,
      "omega": 0.998096346995841,
      "Z": 0.044307632272078006,
      "stableMargin": 1.3374080961925436
    },
    {
      "g": 0.8,
      "R": 16,
      "sign": -1,
      "threshold": 0.8460234610256069,
      "delta": null,
      "omega": null,
      "Z": null,
      "stableMargin": 1.3374081085763994
    },
    {
      "g": 1.2,
      "R": 16,
      "sign": 1,
      "threshold": 0,
      "delta": 0.1264503911903403,
      "omega": 0.9346387584567952,
      "Z": 0.5089860994339821,
      "stableMargin": 1.1341682164332232
    },
    {
      "g": 1.2,
      "R": 16,
      "sign": -1,
      "threshold": 0.8460234610256069,
      "delta": 0.12603058437762238,
      "omega": 0.9348633138712726,
      "Z": 0.5133613731599388,
      "stableMargin": 1.1341682442968986
    },
    {
      "g": 1.5,
      "R": 16,
      "sign": 1,
      "threshold": 0,
      "delta": 0.3075892813838217,
      "omega": 0.8321122031410056,
      "Z": 0.6111854983414923,
      "stableMargin": 0.9283878381769114
    },
    {
      "g": 1.5,
      "R": 16,
      "sign": -1,
      "threshold": 0.8460234610256069,
      "delta": 0.30756129818369304,
      "omega": 0.832129017530519,
      "Z": 0.6114170655655556,
      "stableMargin": 0.928387881713904
    }
  ],
  "controls": {
    "threeDthreshold": 1.4069096996641386,
    "threeDthresholdRef": 1.4067307236499713,
    "weakRef": {
      "g": 0.65,
      "R": 0,
      "sign": 0,
      "threshold": 0,
      "delta": 0.000011127857808101993,
      "omega": 0.9999944360556172,
      "Z": 0.0003308592100712183,
      "stableMargin": 1.3926639425897491
    }
  },
  "random": [
    {
      "R": 9,
      "even": 0.12939803990730292,
      "odd": 0.12281383274933555
    },
    {
      "R": 13,
      "even": 0.12690336398759827,
      "odd": 0.1255633366364628
    },
    {
      "R": 13,
      "even": 0.12690336398759827,
      "odd": 0.1255633366364628
    },
    {
      "R": 13,
      "even": 0.12690336398759827,
      "odd": 0.1255633366364628
    },
    {
      "R": 4,
      "even": 0.15094185860051335,
      "odd": 0.09190584154116666
    },
    {
      "R": 1,
      "even": 0.254929155075724,
      "odd": null
    },
    {
      "R": 10,
      "even": 0.1283705824657324,
      "odd": 0.12397825332246226
    },
    {
      "R": 12,
      "even": 0.12721670374540084,
      "odd": 0.12523340652844572
    },
    {
      "R": 10,
      "even": 0.1283705824657324,
      "odd": 0.12397825332246226
    },
    {
      "R": 4,
      "even": 0.15094185860051335,
      "odd": 0.09190584154116666
    },
    {
      "R": 12,
      "even": 0.12721670374540084,
      "odd": 0.12523340652844572
    },
    {
      "R": 13,
      "even": 0.12690336398759827,
      "odd": 0.1255633366364628
    }
  ],
  "runs": [
    {
      "N": 48,
      "dt": 0.08,
      "g": 1.2,
      "R": 2,
      "sign": 1,
      "T": 240,
      "delta": 0.19316151598150055,
      "omega": 0.8982418850279136,
      "discreteOm": 0.8984352603508452,
      "Z": 0.4930815925944124,
      "lateAmplitude": 0.4932204239160584,
      "peak": 0.899,
      "lateRMS": 0.3495063817780099,
      "maxE": 0.003076289317379466,
      "maxParity": 0
    },
    {
      "N": 48,
      "dt": 0.04,
      "g": 1.2,
      "R": 2,
      "sign": 1,
      "T": 240,
      "delta": 0.19316151598150055,
      "omega": 0.8982418850279136,
      "discreteOm": 0.8982902077875884,
      "Z": 0.4930815925944124,
      "lateAmplitude": 0.49321802082554644,
      "peak": 0.899,
      "lateRMS": 0.34950796298924425,
      "maxE": 0.0007698478142880161,
      "maxParity": 0
    },
    {
      "N": 64,
      "dt": 0.04,
      "g": 1.2,
      "R": 2,
      "sign": 1,
      "T": 240,
      "delta": 0.1931615157642681,
      "omega": 0.8982418851488344,
      "discreteOm": 0.8982902079085286,
      "Z": 0.4930815980900051,
      "lateAmplitude": 0.4931435740674857,
      "peak": 0.899,
      "lateRMS": 0.34781390911876736,
      "maxE": 0.0007698478142880161,
      "maxParity": 0
    },
    {
      "N": 48,
      "dt": 0.08,
      "g": 1.2,
      "R": 2,
      "sign": -1,
      "T": 240,
      "delta": 0.014168941812680469,
      "omega": 0.992890254855651,
      "discreteOm": 0.993151459514292,
      "Z": 0.656605189262738,
      "lateAmplitude": 0.6295568613836399,
      "peak": 0.992,
      "lateRMS": 0.45635161665595647,
      "maxE": 0.0031223099870225646,
      "maxParity": 0
    },
    {
      "N": 48,
      "dt": 0.08,
      "g": 1.5,
      "R": 4,
      "sign": 1,
      "T": 240,
      "delta": 0.32599085122654126,
      "omega": 0.820980601947122,
      "discreteOm": 0.8211282331849229,
      "Z": 0.580188836325882,
      "lateAmplitude": 0.5802001993825823,
      "peak": 0.8210000000000001,
      "lateRMS": 0.40907407392110307,
      "maxE": 0.0038553119527068302,
      "maxParity": 0
    },
    {
      "N": 48,
      "dt": 0.08,
      "g": 1.5,
      "R": 4,
      "sign": -1,
      "T": 240,
      "delta": 0.28628707013916577,
      "omega": 0.8448153229320797,
      "discreteOm": 0.8449761937781846,
      "Z": 0.6559475113640832,
      "lateAmplitude": 0.6559257410339155,
      "peak": 0.845,
      "lateRMS": 0.46269142465141844,
      "maxE": 0.0038564017302465947,
      "maxParity": 0
    },
    {
      "N": 48,
      "dt": 0.08,
      "g": 0,
      "R": 2,
      "sign": 1,
      "T": 240,
      "delta": null,
      "omega": null,
      "discreteOm": null,
      "Z": null,
      "lateAmplitude": null,
      "peak": 1.2245,
      "lateRMS": 0.7068098394568149,
      "maxE": 0.002399776843439949,
      "maxParity": 0
    }
  ]
}
```

## Reproduction
Extract the following JavaScript block into p_u54.js and run node p_u54.js. Executed in tool JS sandbox; no CI replay claimed. Numerical assertions are in code.
```javascript
// Node >=18. P-U54, no dependencies. Physical units: a=m_field=c=1,
// frequencies in c/a; field and local oscillator coordinates mass normalized.
const pi=Math.PI, D=.5, gap=1;
function green(d,R,N=65536){
  let s=0, ds=0;
  for(let j=0;j<N;j++){
    let x=pi*(j+.5)/N, a=d+4*Math.sin(x/2)**2, h=Math.sqrt(a*(a+4)),w=R===0?1:Math.cos(R*x);
    s+=w/h; ds+=w*(a+2)/h**3;
  }return [s/N,ds/N];
}
function channel(d,R,sign,N=65536){
  let s=0,ds=0;
  for(let j=0;j<N;j++){
    let x=pi*(j+.5)/N,a=d+4*Math.sin(x/2)**2,h=Math.sqrt(a*(a+4));
    let w=sign===0?1:sign===1?2*Math.cos(R*x/2)**2:2*Math.sin(R*x/2)**2;
    s+=w/h;ds+=w*(a+2)/h**3;
  }return [s/N,ds/N];
}
function root(f,hi=1){if(f(1e-12)<=0)return null;if(f(hi)>=0)throw Error("instability");let lo=0;
  for(let i=0;i<50;i++){let mid=(lo+hi)/2;if(f(mid)>0)lo=mid;else hi=mid;}return (hi+lo)/2;}
function bound(g,R,sign,N=65536){let f=d=>g*g*channel(d,R,sign,N)[0]-D-d;
  let delta=root(f), threshold=sign===-1?Math.sqrt(D/channel(0,R,sign,N)[0]):0;
  return {g,R,sign,threshold,delta,omega:delta===null?null:Math.sqrt(1-delta),
    Z:delta===null?null:1/(1+g*g*channel(delta,R,sign,N)[1]),stableMargin:-f(1)};}
function oneD(g){return root(d=>g*g/Math.sqrt(d*(d+4))-D-d);}
function threeD(d,N=500){let s=0;for(let i=0;i<N;i++)for(let j=0;j<N;j++){
  let a=d+4*Math.sin(pi*(i+.5)/(2*N))**2+4*Math.sin(pi*(j+.5)/(2*N))**2;s+=1/Math.sqrt(a*(a+4));
}return s/N**2;}
function finite(d,R,sign,N){let s=0,ds=0;for(let i=0;i<N;i++)for(let j=0;j<N;j++){
  let a=d+4*Math.sin(pi*i/N)**2+4*Math.sin(pi*j/N)**2;
  let w=sign===1?2*Math.cos(pi*R*i/N)**2:2*Math.sin(pi*R*i/N)**2;
  s+=w/a;ds+=w/(a*a);
}return [s/N**2,ds/N**2];}
function dynamics(N,dt,g,R,sign,T=240){
  const n=N*N,u=new Float64Array(n),v=new Float64Array(n),f=new Float64Array(n);
  const left=new Int32Array(n),right=new Int32Array(n),up=new Int32Array(n),down=new Int32Array(n);
  for(let y=0;y<N;y++)for(let x=0;x<N;x++){let i=y*N+x;left[i]=y*N+(x+N-1)%N;right[i]=y*N+(x+1)%N;up[i]=((y+N-1)%N)*N+x;down[i]=((y+1)%N)*N+x;}
  const a=0,b=R;let q1=1/Math.sqrt(2),q2=sign*q1,p1=0,p2=0,F1,F2;
  function forces(){for(let i=0;i<n;i++)f[i]=u[left[i]]+u[right[i]]+u[up[i]]+u[down[i]]-5*u[i];
    f[a]-=g*q1;f[b]-=g*q2;F1=-1.5*q1-g*u[a];F2=-1.5*q2-g*u[b];}
  function energy(){let e=.5*(p1*p1+p2*p2+1.5*(q1*q1+q2*q2))+g*(q1*u[a]+q2*u[b]);
    for(let i=0;i<n;i++)e+=.5*(v[i]*v[i]+u[i]*u[i]+(u[i]-u[right[i]])**2+(u[i]-u[down[i]])**2);return e;}
  let delta=g===0?null:root(d=>g*g*finite(d,R,sign,N)[0]-D-d),om=delta===null?null:Math.sqrt(1-delta);
  let Z=delta===null?null:1/(1+g*g*finite(delta,R,sign,N)[1]);
  let discreteOm=om===null?null:2*Math.asin(dt*om/2)/dt;
  let E0=energy(),maxE=0,maxParity=0,C=0,S=0,W=0,lateQ2=0,lateCount=0;
  const freq=Array.from({length:401},(_,i)=>.65+i*.0015),re=new Float64Array(freq.length),im=new Float64Array(freq.length);
  forces();
  for(let k=1;k<=Math.round(T/dt);k++){
    for(let i=0;i<n;i++){v[i]+=.5*dt*f[i];u[i]+=dt*v[i];}
    p1+=.5*dt*F1;p2+=.5*dt*F2;q1+=dt*p1;q2+=dt*p2;
    forces();for(let i=0;i<n;i++)v[i]+=.5*dt*f[i];p1+=.5*dt*F1;p2+=.5*dt*F2;
    if(k%10===0){maxE=Math.max(maxE,Math.abs(energy()/E0-1));maxParity=Math.max(maxParity,Math.abs(q2-sign*q1));
      let t=k*dt,q=(q1+sign*q2)/Math.sqrt(2);
      if(t>=T/2){let w=.5-.5*Math.cos(2*pi*(t-T/2)/(T/2));lateQ2+=q*q;lateCount++;
        if(om!==null){C+=w*q*Math.cos(discreteOm*t);S+=w*q*Math.sin(discreteOm*t);W+=w;}
        for(let j=0;j<freq.length;j++){re[j]+=w*q*Math.cos(freq[j]*t);im[j]+=w*q*Math.sin(freq[j]*t);}
      }
    }
  }
  let idx=0;for(let j=1;j<freq.length;j++)if(re[j]**2+im[j]**2>re[idx]**2+im[idx]**2)idx=j;
  if(!(maxE<.02&&maxParity<1e-10))throw Error("energy or parity failure");
  return {N,dt,g,R,sign,T,delta,omega:om,discreteOm,Z,lateAmplitude:W?2*Math.hypot(C,S)/W:null,peak:freq[idx],lateRMS:Math.sqrt(lateQ2/lateCount),maxE,maxParity};
}
function main(){
 let singles=[.65,.7,.8,1,1.2,1.5].map(g=>{let row=bound(g,0,0),approx=32*Math.exp(-4*pi*D/(g*g));return {...row,approx,ratio:row.delta/approx,oneD:oneD(g),oneDweak:g**4/(4*D**2)};});
 let pairs=[];for(let R of [1,2,4,8,16])for(let g of [.8,1.2,1.5])for(let sign of [1,-1])pairs.push(bound(g,R,sign));
 let controls={threeDthreshold:Math.sqrt(D/threeD(0)),threeDthresholdRef:Math.sqrt(D/threeD(0,1000)),weakRef:bound(.65,0,0,131072)};
 // Independently random separations: geometry drawn before evaluation; no arithmetic or golden inputs.
 let seed=20261204;let rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 let random=Array.from({length:12},()=>{let R=1+Math.floor(16*rand());return {R,even:bound(1.2,R,1).delta,odd:bound(1.2,R,-1).delta};});
 let runs=[dynamics(48,.08,1.2,2,1),dynamics(48,.04,1.2,2,1),dynamics(64,.04,1.2,2,1),dynamics(48,.08,1.2,2,-1),dynamics(48,.08,1.5,4,1),dynamics(48,.08,1.5,4,-1),dynamics(48,.08,0,2,1)];
 if(!(singles[0].delta>0&&Math.abs(singles[0].ratio-1)<.01&&Math.abs(singles[0].delta/controls.weakRef.delta-1)<1e-5))throw Error("weak asymptotic/refinement");
 if(!pairs.every(r=>r.stableMargin>0&&(r.sign!==-1||((r.g>r.threshold)===(r.delta!==null)))))throw Error("threshold");
 return {singles,pairs,controls,random,runs};
}

console.log(JSON.stringify(main(),null,2));
```

## RESUME HERE / manager
Audit the positive Hamiltonian and odd-channel threshold, compare finite versus infinite box, do not confuse logarithmic self-energy with logarithmic eigenvalue counting. Next test a *mobile* or self-consistent screened wave-mediated relative coordinate with conserved field + matter energy, so separation is not chosen; avoid repeating static charge or single-defect spectral sweeps. Direct spiral interaction remains a separate open test. No changes to board or schedule.
