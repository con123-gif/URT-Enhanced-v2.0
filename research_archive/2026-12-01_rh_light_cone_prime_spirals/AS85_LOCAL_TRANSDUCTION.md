# AS85 — local finite-width transduction of multiplicative elastic modes (2026-12-05)

Manager handoff. AS84 d2a2adb5254c8fbb890ff493e191b547d697f4e6 normalization correction and finite detuning; AS80 5135111f72e41bf0753b06eeee3f433606977ad3 product plaquette elasticity; AS81 higher-gradient splitting. Read AGENTS, state/log/protocol/continuity excerpts, CI summary PASS 47464855781 (unrelated root suite), BOARD through M80, main AS/PG/LOG_TIME records. AS31 already studied graded impedance, so no repeat. AS80 explicitly left actual port response open; AS main tail already addresses Bose-Hubbard adjacency, not this elastic spatial form factor. Auxiliary and literature review not exhaustive. Independent RH physics lane; no protected or schedule edits.

Hypothesis: the independently generated integer factor degeneracies of mixed-gradient elasticity might survive physically local excitation and measurement as a prime-specific spectral signature. Test finite-width actuator instead of unweighted trace. The result is a scoped negative observation about universality of observed residues, not a novel fundamental law.

AS80 real scalar Dirichlet square with positive energy E=rho/2 integral (u_t²+beta² u_xy²), beta dimensions length²/time. Use normalized coordinates x,y in (0,1), time beta*pi²/L² times physical time; orthonormal sine basis e_mn=2 sin(m pi x)sin(n pi y). Frequencies w=mn. Prepare u=0 and velocity b from spatial heat kernel of a point actuator, b_mn=e_mn(x0,y0)exp[-h(m²+n²)], h>0 independently specified spatial smoothing (dimensionless, heat diffusion preparation D*tprep*pi²/L²). This smooth positive profile is a preparation, not a heat term in subsequent conservative dynamics. Modal equation q''+w²q=0, q=b sin(wt)/w, q'=b cos(wt); conserved dimensionless energy sum b²/2 (physical scale depends on actuator calibration). A conjugate matched receiver projects velocity on same profile: signal sum b² cos(wt). Thus observed line weights W_k=sum_(mn=k)b², not multiplicity. Equivalent energy spectrum of launched waves is W_k/2. No prime or zeta terms used to define source, material or dynamics; integers in diagnostic only. For prime k>1, W_k<=8 exp[-2h(1+k²)] since only (1,k),(k,1). At square k=l² and centered actuator with odd l, (l,l) alone contributes 4 exp[-4hk], so square weight is at least this. For odd primes at center the bound is attained; for even modes at center the overlap vanishes. The exponent in a physical probe's prime-line envelope is an adjustable spatial width, not RH, nor a statement about zeros. A finite width detector can exponentially suppress the high-prime modes even when every arithmetic degeneracy remains exact. At off-center positions individual zeros vary; no general lower bound for all composites. The comparison k=79 vs81 and others is diagnostic; not a classification algorithm. A spatial point limit h=0 would have divergent total impulse energy and is not a finite-energy preparation. A fixed normalized total energy rescales all line weights by same factor within a run and leaves ratios unchanged.

Controls: generic product powers .8 and 1.2, membrane dispersion normalized sqrt((m²+n²)/2), deterministic coordinate-indexed pseudorandom dispersion perturbation 15% (one realization; phenomenological not a named Cathedral operator or local elastic material), three widths and 16 seeded randomized actuator positions plus center and off-center. Window ±.1 around selected integer frequency, with native unperturbed product line weights exact. These comparisons do not imply generic controls are all realizable local continua or that one random profile is a calibrated significance test. Exact autonomous mode propagation evaluated at t=.371; separate sine quadrature of heat-smoothed physical profile, 128/256 cutoffs. No spectral peak fitting, no integration timestepping. Full time signal is analytic; no experimental noise, finite detector duration, laboratory or CI replay. Finite physical lattice, tension, nonseparability, actuator bandwidth and losses may change lines; product continuum does not have universal finite speed at arbitrarily high mode. Model and preparation investigator choices. No broad RH-as-physics falsification. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped formula and executed checks.

Executed result (local JavaScript, no external dependencies):
```json
{
  "ks": [
    23,
    25,
    47,
    49,
    79,
    81,
    113,
    121
  ],
  "rows": 270,
  "center": {
    "h": 0.0025,
    "x": 0.5,
    "y": 0.5,
    "kind": "product",
    "W": [
      0.5652097044834367,
      3.4649455103076274,
      0.00012709719384710791,
      2.4505542413490153,
      2.232334168991011e-13,
      1.9792082812300187,
      1.490689929199958e-27,
      1.1927891177195495
    ],
    "C": [
      2,
      3,
      2,
      3,
      2,
      5,
      2,
      3
    ],
    "energy": 78.53981633974473,
    "drift": 0,
    "high": 0.468332574058866,
    "diff": 0
  },
  "prime79ToSquare81Range": [
    1.7547000964714348e-14,
    3.570798165499952e-12
  ],
  "quaderr": 3.3306690738754696e-15,
  "maxDrift": 4.440892098500626e-16,
  "maxDiff": 1.3499233283537618e-26,
  "centerControls": [
    {
      "kind": "product",
      "W": [
        0.5652097044834367,
        3.4649455103076274,
        0.00012709719384710791,
        2.4505542413490153,
        2.232334168991011e-13,
        1.9792082812300187,
        1.490689929199958e-27,
        1.1927891177195495
      ],
      "C": [
        2,
        3,
        2,
        3,
        2,
        5,
        2,
        3
      ],
      "high": 0.468332574058866
    },
    {
      "kind": "power08",
      "W": [
        0,
        1.0910912284594617e-30,
        0.001711203322941292,
        0,
        0,
        0.13937899711599142,
        0,
        0
      ],
      "C": [
        0,
        8,
        4,
        0,
        0,
        6,
        0,
        0
      ],
      "high": 0.20208440515038806
    },
    {
      "kind": "power12",
      "W": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "C": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "high": 0.6120480404374531
    },
    {
      "kind": "membrane",
      "W": [
        0.09767216123474737,
        0.06828524187424223,
        5.102027404708552e-9,
        1.6225379670333075e-9,
        3.9070734425734905e-26,
        1.8469891936795326e-27,
        2.891473777108157e-54,
        3.1254493394908257e-62
      ],
      "C": [
        15,
        19,
        25,
        35,
        51,
        53,
        73,
        89
      ],
      "high": 1.1859250338619536e-7
    },
    {
      "kind": "random",
      "W": [
        3.0932797156641603,
        0.059385473352347326,
        1.20962280503857e-31,
        0,
        0,
        2.3360779422498647e-44,
        0,
        0
      ],
      "C": [
        3,
        2,
        1,
        0,
        0,
        1,
        0,
        0
      ],
      "high": 0.48595345857141586
    }
  ],
  "centerWidths": [
    {
      "h": 0.00125,
      "W": [
        2.1264236727114127,
        5.2026917157246455,
        0.03188694953702632,
        3.1505492677563454,
        0.0000013363634742063286,
        3.932110411017896,
        1.0920402663638216e-13,
        2.1842977065588385
      ]
    },
    {
      "h": 0.0025,
      "W": [
        0.5652097044834367,
        3.4649455103076274,
        0.00012709719384710791,
        2.4505542413490153,
        2.232334168991011e-13,
        1.9792082812300187,
        1.490689929199958e-27,
        1.1927891177195495
      ]
    },
    {
      "h": 0.005,
      "W": [
        0.03993275125528174,
        2.4414126052235945,
        2.019212085476166e-9,
        1.501244395701629,
        6.229144802555984e-27,
        0.7965836034224542,
        2.7776955812727194e-55,
        0.35568646983754537
      ]
    }
  ],
  "bounds": [
    0.5652097044834368,
    0.3497423780220075,
    0.00012709719384710791,
    0.00004866461135145744,
    2.232334168991011e-13,
    4.507004957197771e-14,
    1.490689929199958e-27,
    1.2834855005956988e-31
  ]
}
```

Replay with Node or any JavaScript engine supporting Math.imul:
```javascript
function experiment(){
 const pi=Math.PI, a=.0025, ks=[23,25,47,49,79,81,113,121];
 const rng=(()=>{let s=851;return ()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return s/4294967296}})();
 const positions=[[.5,.5],[.31,.43],...Array.from({length:16},()=>[.2+.6*rng(),.2+.6*rng()])];
 const kinds=["product","power08","power12","membrane","random"];
 const rows=[];
 function calc(N,x,y,h,kind){
  let W=Array(122).fill(0), C=Array(122).fill(0), E=0, energyAt=0, high=0, low=0;
  for(let m=1;m<=N;m++)for(let n=1;n<=N;n++){
   const b=2*Math.sin(pi*m*x)*Math.sin(pi*n*y)*Math.exp(-h*(m*m+n*n)), w=b*b;
   let f=m*n;
   if(kind==="power08")f=f**.8; if(kind==="power12")f=f**1.2;
   if(kind==="membrane")f=Math.sqrt((m*m+n*n)/2);
   if(kind==="random")f*=1+.15*Math.sin(m*12.9898+n*78.233+85);
   const k=Math.round(f);
   if(k>=1&&k<=121&&Math.abs(f-k)<.1){W[k]+=w;C[k]++}
   E+=w/2; const u=b*Math.sin(f*.371)/f,v=b*Math.cos(f*.371);energyAt+=(v*v+f*f*u*u)/2;
   if(f>40)high+=w; else low+=w;
  }
  return {W:ks.map(k=>W[k]),C:ks.map(k=>C[k]),energy:E,drift:Math.abs(energyAt/E-1),high:high/(high+low)};
 }
 for(const h of [.00125,a,.005])for(const [x,y] of positions)for(const kind of kinds){
  const r=calc(128,x,y,h,kind),s=calc(256,x,y,h,kind);
  const diff=Math.max(...r.W.map((w,i)=>Math.abs(w-s.W[i])),Math.abs(r.energy-s.energy));
  if(diff>1e-9||s.drift>1e-12)throw Error("refinement/conservation");
  rows.push({h,x,y,kind,...s,diff});
 }
 // Independent physical-space trapezoid integration of two heat-smoothed point kernels.
 let quaderr=0;
 for(const [x,y] of positions.slice(0,2))for(const h of [.00125,a,.005]){
  const Q=512;
  function coefficients(x){
   let vals=[];
   for(let j=1;j<Q;j++){
    let v=0;for(let m=1;m<=128;m++)v+=2*Math.sin(pi*m*x)*Math.exp(-h*m*m)*Math.sin(pi*m*j/Q);
    vals.push(v);
   }
   return [1,5,23,49,79,113].map(m=>vals.reduce((s,v,j)=>s+v*Math.SQRT2*Math.sin(pi*m*(j+1)/Q)/Q,0));
  }
  const A=coefficients(x),B=coefficients(y);
  for(const [i,m] of [1,5,23,49,79,113].entries())for(const [j,n] of [1,5,23,49,79,113].entries()){
   const exact=2*Math.sin(pi*m*x)*Math.sin(pi*n*y)*Math.exp(-h*(m*m+n*n));
   quaderr=Math.max(quaderr,Math.abs(A[i]*B[j]-exact));
  }
 }
 if(quaderr>1e-11)throw Error("quadrature");
 const center=rows.find(r=>r.h===a&&r.x===.5&&r.kind==="product");
 const q=rows.filter(r=>r.h===a&&r.kind==="product");
 const ratios=q.map(r=>r.W[4]/r.W[5]);
 const bounds=ks.map(k=>8*Math.exp(-2*a*(1+k*k)));
 for(const r of q)for(const j of [0,2,4,6])if(r.W[j]>bounds[j]*(1+1e-12))throw Error("prime bound");
 return {ks,rows:rows.length,center,prime79ToSquare81Range:[Math.min(...ratios),Math.max(...ratios)],quaderr,maxDrift:Math.max(...rows.map(r=>r.drift)),maxDiff:Math.max(...rows.map(r=>r.diff)),centerControls:rows.filter(r=>r.h===a&&r.x===.5).map(r=>({kind:r.kind,W:r.W,C:r.C,high:r.high})),centerWidths:rows.filter(r=>r.x===.5&&r.kind==="product").map(r=>({h:r.h,W:r.W})),bounds};
}
console.log(JSON.stringify(experiment(),null,2));
```

Physical discriminator: calibrate plate/lattice stiffness and actuator spatial width independently; excite velocity with smooth spatial impulse, measure matched projected velocity or energy-resolved mode images. Compare prime 79 and square 81 at controlled equal actuator width and shift position, then narrow actuator without changing plate. Check predicted residue suppression vs width, not mere eigenvalue counting. Compare ordinary membrane and power dispersion. Finite linewidth must be much smaller than mode spacing, and actuator bandwidth high enough; calibrate temporal impulse separately. No logarithmic eigenfrequencies or critical-line behavior emerge.

RESUME HERE: arithmetic degeneracy is not a detector-independent resonance intensity. Retire unweighted integer inventory as observational evidence; next investigate a genuinely distinct microscopic mechanism with an independently calibrated collective receiver or a symmetry making residue weights insensitive to finite local preparation, only if not already covered by peer work. Do not repeat local-source sweeps without new premise. P1/G1 OPEN; no substantial discovery, no notification. Prior records and schedules unchanged.
