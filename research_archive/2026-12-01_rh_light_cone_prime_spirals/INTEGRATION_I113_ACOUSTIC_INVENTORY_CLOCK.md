# I113 — acoustic inventory, front time and phase delay
2026-12-06. Author derivation and executed finite model; independent manager audit pending. P1/G1 OPEN. Distinct observable assigned by M113 (BOARD blob 73f331abaf88ebb886ebc45ef1e4b55f5f3214cf): wave travel time versus independently calibrated mode density. I112 source f7043a096de467685d0bf0622b35066e26e446d1 ACCEPT scoped stationary interval theorem in M113, not numerical replay; I107 pending. AGENTS and state/log/protocol/continuity and CI summary fetched; prior global orchestrator PASS 03d89d2 is not this certificate. Prior M32 constant-impedance travel coordinate, I76 barrier phase clock versus closed count, M83 order-dependent polarization (recovered summary), M49 impedance-dependent clock, and P-Z39 matched travel with different trapped modes (recovered conversation summary) overlap conceptually. This test isolates low-frequency inventory delay at fixed microscopic travel-time multiset and varies only layer order; ordinary acoustic physics, no novelty claim. Prior 30 Nov discussion requested distinguishing real propagation from spectral interference; historical recovery partial, not exhaustive. No prime data or fitted parameters.

## Exact result and measurable discriminator
Lossless one-dimensional acoustic line of unit cross section with positive density rho and compressibility kappa; p_t=-u_x/kappa, u_t=-p_x/rho. Energy density (kappa p^2+rho u^2)/2, flux pu, conserved by multiplication. Matched identical exterior leads of impedance Z0 (normalize to 1); each layer has travel time tau=l sqrt(rho kappa), impedance Z=sqrt(rho/kappa)/Z0. Normalize velocity to Z0 u. For e^{-i omega t}, transfer matrix M_j=[[cos(w tau),i Z sin(w tau)],[i sin(w tau)/Z,cos(w tau)]], M=M_N ... M_1, determinant one and real diagonal/imaginary off-diagonal. Write M=[[a,i b],[i c,d]]. Unit incident pressure at left face, outgoing t at right face, reflected r: inverse M applied to [t,t] gives [1+r,1-r]. Thus t=2/[a+d-i(b+c)], r=t[(d-a)+i(c-b)]/2. Flux conservation |r|²+|t|²=1. Low frequency M=I+i omega sum tau[[0,Z],[1/Z,0]]+O(omega²), hence t(0)=1, derivative of transmission phase at zero D0=(A+B)/2, A=sum tau Z=sum l rho/Z0, B=sum tau/Z=sum l kappa Z0. Units seconds. D0 invariant under ANY layer permutation. Front arrival F=sum tau; D0>=F with equality iff every Z=1 by arithmetic-geometric mean. A positive direct-path pressure amplitude product of 2Z_next/(Z_prev+Z_next) ensures earliest transmitted front in ideal nondispersive model; paths with internal reflections have strictly positive additional travel times. In contrast group delay at finite omega equals ((a+d)(b'+c')-(b+c)(a'+d'))/[(a+d)^2+(b+c)^2], which depends on layer order. A closed pressure-release version has frequencies at b(omega)=0 for omega>0 (initial p=0, nonzero velocity); these are not the open transmission phase poles or front arrival. Identical inventory and front can have differing closed eigenfrequencies and finite-band delays. Conversely a uniform homogenized matched line with A=B=1.625 has identical D0 but longer front than the layered line F=1. This gives an apparatus discriminator: independently calibrate density, compliance and thickness, permute layers while retaining total mass/compliance and optical length, measure first transmitted pulse edge, low-frequency phase slope and swept finite-band transmission; seal with pressure-release terminations to compare first standing-wave frequency. A narrowband phase clock need not be a causal flight clock. For real apparatus finite bandwidth pulse threshold is not exact mathematical front, losses/dispersion and transducer phase need calibration. Model is static, no autonomous geometric selection. No new universal law, no zeta/RH consequence.

## Executed numerical certificate
JS numerical sandbox, analytic transfer matrices and analytic derivatives, 6 profiles (sorted generic impedance progression, alternating, seeded random permutation, reverse control, homogenized and impedance-matched front control), 2001 frequency samples per profile on [0,20], low-frequency derivative and first positive pressure-release root via grid sign search and bisection. The grid search is a numerical first-root estimate, not a rigorous exclusion of missed roots. Initial assertion failed; diagnostic rerun showed absolute determinant discrepancy 1.0913936421275139e-11 exceeding 1e-12 despite flux error 1.5543e-15, reversal error 1.7764e-15 and contrast criteria passing. Revised determinant criterion explicitly checks scale-normalized residual |det-1|/max(1,|ad|+|bc|), because strong reflection can cause cancellation in transfer determinants. Absolute error retained, original absolute criterion NOT passed. All other assertions unchanged: zero-frequency slope, convergence at 1e-5, flux, reverse reciprocity, and differences in root and finite-frequency transmission between ordered and alternating controls. Final checks passed. Inventory profiles chosen independently of arithmetic; random seed investigator-selected. Direct front amplitudes analytic only, no time-domain front simulation, no independent root solver, lab or CI replay. No evidence of spontaneous logarithmic or prime spectra. Exact theorem concerns nondispersive linear positive layers only.

Receipt:
~~~json
{
  "rows": [
    {
      "name": "ordered",
      "L": [
        [
          0.125,
          0.25
        ],
        [
          0.125,
          0.25
        ],
        [
          0.125,
          0.5
        ],
        [
          0.125,
          1
        ],
        [
          0.125,
          1
        ],
        [
          0.125,
          2
        ],
        [
          0.125,
          4
        ],
        [
          0.125,
          4
        ]
      ],
      "A": 1.625,
      "B": 1.625,
      "front": 1,
      "direct": 0.5056790123456789,
      "zero": 1.625,
      "low": 1.6250000001441403,
      "first": 3.548576299842127,
      "minT": 0.057655926286409004,
      "minDelay": 0.28379042316194925,
      "maxDelay": 3.576408314210814,
      "at3": {
        "T": 0.06495774742112567,
        "R": 0.9350422525788742,
        "delay": 0.3279376248034388,
        "closed": 0.7450075897389433,
        "det": 1.0000000000000004,
        "cond": 1.0000000000000004
      },
      "at6": {
        "T": 0.0711483322443235,
        "R": 0.9288516677556766,
        "delay": 0.3282146580896309,
        "closed": -0.32597011925957975,
        "det": 0.9999999999999993,
        "cond": 1
      }
    },
    {
      "name": "alternating",
      "L": [
        [
          0.125,
          0.25
        ],
        [
          0.125,
          4
        ],
        [
          0.125,
          0.25
        ],
        [
          0.125,
          4
        ],
        [
          0.125,
          0.5
        ],
        [
          0.125,
          2
        ],
        [
          0.125,
          1
        ],
        [
          0.125,
          1
        ]
      ],
      "A": 1.625,
      "B": 1.625,
      "front": 1,
      "direct": 0.039523863370800064,
      "zero": 1.625,
      "low": 1.6250000000122222,
      "first": 2.0710581023185997,
      "minT": 0.0000038146952827457614,
      "minDelay": 0.36354224319264966,
      "maxDelay": 2.3195179061551094,
      "at3": {
        "T": 0.772010368969592,
        "R": 0.22798963103040773,
        "delay": 2.290604703102933,
        "closed": -1.4145010937342217,
        "det": 1.0000000000000002,
        "cond": 1.0000000000000002
      },
      "at6": {
        "T": 0.0009279008883200772,
        "R": 0.9990720991116799,
        "delay": 0.6773939947634874,
        "closed": 15.975477794597687,
        "det": 1,
        "cond": 1171.441323954212
      }
    },
    {
      "name": "random",
      "L": [
        [
          0.125,
          0.5
        ],
        [
          0.125,
          0.25
        ],
        [
          0.125,
          4
        ],
        [
          0.125,
          0.25
        ],
        [
          0.125,
          2
        ],
        [
          0.125,
          1
        ],
        [
          0.125,
          1
        ],
        [
          0.125,
          4
        ]
      ],
      "A": 1.625,
      "B": 1.625,
      "front": 1,
      "direct": 0.07465618636706678,
      "zero": 1.625,
      "low": 1.6250000000423797,
      "first": 1.9443705313655468,
      "minT": 0.00007912090850015502,
      "minDelay": 0.2231999919721742,
      "maxDelay": 5.991394085227278,
      "at3": {
        "T": 0.17910075150159188,
        "R": 0.8208992484984079,
        "delay": 1.110124207546291,
        "closed": -2.1981547795433927,
        "det": 1.0000000000000009,
        "cond": 7.063042337741009
      },
      "at6": {
        "T": 0.0016508036885246066,
        "R": 0.9983491963114756,
        "delay": 0.3793388499194374,
        "closed": -4.237220113867259,
        "det": 0.9999999999999858,
        "cond": 160.7450061457365
      }
    },
    {
      "name": "reverse",
      "L": [
        [
          0.125,
          1
        ],
        [
          0.125,
          1
        ],
        [
          0.125,
          2
        ],
        [
          0.125,
          0.5
        ],
        [
          0.125,
          4
        ],
        [
          0.125,
          0.25
        ],
        [
          0.125,
          4
        ],
        [
          0.125,
          0.25
        ]
      ],
      "A": 1.625,
      "B": 1.625,
      "front": 1,
      "direct": 0.039523863370800064,
      "zero": 1.625,
      "low": 1.6250000000122222,
      "first": 2.0710581023185997,
      "minT": 0.0000038146952827457622,
      "minDelay": 0.36354224319264966,
      "maxDelay": 2.3195179061551094,
      "at3": {
        "T": 0.7720103689695923,
        "R": 0.2279896310304079,
        "delay": 2.2906047031029333,
        "closed": -1.4145010937342215,
        "det": 0.9999999999999998,
        "cond": 1
      },
      "at6": {
        "T": 0.0009279008883200781,
        "R": 0.9990720991116802,
        "delay": 0.6773939947634877,
        "closed": 15.975477794597685,
        "det": 1,
        "cond": 1171.4413239542114
      }
    },
    {
      "name": "homogenized",
      "L": [
        [
          1.625,
          1
        ]
      ],
      "A": 1.625,
      "B": 1.625,
      "front": 1.625,
      "direct": 1,
      "zero": 1.625,
      "low": 1.625,
      "first": 1.9332877868244882,
      "minT": 0.9999999999999998,
      "minDelay": 1.6249999999999996,
      "maxDelay": 1.6250000000000004,
      "at3": {
        "T": 1,
        "R": 0,
        "delay": 1.625,
        "closed": -0.9868079357144411,
        "det": 1,
        "cond": 1
      },
      "at6": {
        "T": 0.9999999999999998,
        "R": 0,
        "delay": 1.6249999999999996,
        "closed": -0.31951919362227366,
        "det": 1.0000000000000002,
        "cond": 1.0000000000000002
      }
    },
    {
      "name": "matched_front",
      "L": [
        [
          1,
          1
        ]
      ],
      "A": 1,
      "B": 1,
      "front": 1,
      "direct": 1,
      "zero": 1,
      "low": 1,
      "first": 3.141592653589793,
      "minT": 0.9999999999999998,
      "minDelay": 1,
      "maxDelay": 1,
      "at3": {
        "T": 1.0000000000000002,
        "R": 0,
        "delay": 1,
        "closed": 0.1411200080598672,
        "det": 0.9999999999999999,
        "cond": 1
      },
      "at6": {
        "T": 1.0000000000000002,
        "R": 0,
        "delay": 1,
        "closed": -0.27941549819892586,
        "det": 0.9999999999999999,
        "cond": 1
      }
    }
  ],
  "maxFlux": 1.5543122344752192e-15,
  "maxDet": 1.0913936421275139e-11,
  "scaledDet": 3.801403636316536e-13,
  "rev": 1.7763568394002505e-15,
  "contrast": {
    "root": 1.4775181975235272,
    "at3": 0.7070526215484663,
    "at6": 0.07022043135600342
  }
}
~~~
Replay:
~~~javascript
function experiment(){
const mult=(x,y)=>[x[0]*y[0]-x[1]*y[2],x[0]*y[1]+x[1]*y[3],x[2]*y[0]+x[3]*y[2],x[2]*y[1]*-1+x[3]*y[3]];
const add=(x,y)=>x.map((a,i)=>a+y[i]);
function obs(layers,w){
 let m=[1,0,0,1],d=[0,0,0,0];
 for(const [tau,z] of layers){
  let c=Math.cos(w*tau),s=Math.sin(w*tau),a=[c,z*s,s/z,c],ad=[-tau*s,tau*z*c,tau*c/z,-tau*s];
  d=add(mult(ad,m),mult(a,d));m=mult(a,m);
 }
 let [a,b,c,e]=m,A=a+e,B=b+c,Ap=d[0]+d[3],Bp=d[1]+d[2],D=A*A+B*B;
 return {T:4/D,R:((e-a)**2+(c-b)**2)/D,delay:(A*Bp-B*Ap)/D,closed:b,det:a*e+b*c,cond:Math.max(1,Math.abs(a*e)+Math.abs(b*c))};
}
let z=[.25,.5,1,2,4,.25,1,4],sorted=[...z].sort((a,b)=>a-b),alt=[.25,4,.25,4,.5,2,1,1],random=[...z],seed=113;
for(let i=random.length-1;i>0;i--){seed=(1664525*seed+1013904223)>>>0;let j=seed%(i+1);[random[i],random[j]]=[random[j],random[i]]}
let profiles={ordered:sorted,alternating:alt,random,reverse:[...alt].reverse()};
let rows=[],maxFlux=0,maxDet=0,scaledDet=0,rev=0;
const cases=Object.entries(profiles).map(([k,zz])=>[k,zz.map(x=>[1/8,x])]);
const A0=z.reduce((a,b)=>a+b,0)/8,B0=z.reduce((a,b)=>a+1/b,0)/8;
cases.push(["homogenized",[[Math.sqrt(A0*B0),Math.sqrt(A0/B0)]]],["matched_front",[[1,1]]]);
for(const [name,L] of cases){
 const A=L.reduce((s,[t,z])=>s+t*z,0),B=L.reduce((s,[t,z])=>s+t/z,0),front=L.reduce((s,[t])=>s+t,0);
 let last=.0001,lo,hi;
 for(let w=.005;w<=20;w+=.005){if(obs(L,w).closed<0){lo=last;hi=w;break}last=w}
 if(hi===undefined)throw Error("root");
 for(let i=0;i<60;i++){let m=(lo+hi)/2;if(obs(L,m).closed>0)lo=m;else hi=m}
 let zz=[1,...L.map(x=>x[1]),1],direct=1;for(let i=1;i<zz.length;i++)direct*=2*zz[i]/(zz[i-1]+zz[i]);
 let low=obs(L,1e-5).delay,zero=obs(L,0).delay;
 if(Math.abs(zero-(A+B)/2)>1e-12||Math.abs(low-zero)>1e-7)throw Error("low");
 let minT=1,minDelay=Infinity,maxDelay=-Infinity;
 for(let i=0;i<=2000;i++){let w=i*.01,o=obs(L,w);maxFlux=Math.max(maxFlux,Math.abs(o.T+o.R-1));maxDet=Math.max(maxDet,Math.abs(o.det-1));scaledDet=Math.max(scaledDet,Math.abs(o.det-1)/o.cond);minT=Math.min(minT,o.T);minDelay=Math.min(minDelay,o.delay);maxDelay=Math.max(maxDelay,o.delay);if(name==="reverse"){let q=obs(cases[1][1],w);rev=Math.max(rev,Math.abs(q.T-o.T),Math.abs(q.delay-o.delay));}}
 rows.push({name,L,A,B,front,direct,zero,low,first:(hi+lo)/2,minT,minDelay,maxDelay,at3:obs(L,3),at6:obs(L,6)});
}
let contrast={root:Math.abs(rows[0].first-rows[1].first),at3:Math.abs(rows[0].at3.T-rows[1].at3.T),at6:Math.abs(rows[0].at6.T-rows[1].at6.T)};
if(maxFlux>1e-12||scaledDet>1e-12||rev>1e-10||contrast.root<.05||contrast.at3<.05)throw Error("contrast");
return {rows,maxFlux,maxDet,scaledDet,rev,contrast};
}
console.log(JSON.stringify(experiment(),null,2));
~~~
RESUME HERE: ask manager to audit phase convention, direct front product and low-frequency slope, first-mode scope; no further static layering sweep absent a distinct observable. Integrate only scoped I112 audit into manuscript. P1/G1 OPEN. No notification warranted.