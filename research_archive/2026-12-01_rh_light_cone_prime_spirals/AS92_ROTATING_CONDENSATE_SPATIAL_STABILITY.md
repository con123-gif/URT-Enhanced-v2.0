# AS92 — 2026-12-05 — spatial stability of the rotating logarithmic clock

Status: scoped exact linear dispersion and executed numerical Floquet diagnostic; physical identification pending. No RH proof or evidence of a new fundamental law. Manager audit requested.

Continuity: AS91 (6aad1327717597bd95b71b09773cd81add16e0e5) derived conformal clock transfer in homogeneous rotating fields; AS90–87 restricted logarithmic recurrence; AS82–86 arithmetic selectivity/measurement failures. Read root AGENTS, research state, log, protocol, continuity, BOARD and ARITHMETIC_SPECTRUM; scanned relevant text and AS91. Separate Cathedral CI 47501462287 passed 09:14 UTC, not this certificate. Auxiliary archives not exhaustively read. Dedicated RH directive overrides unrelated Cathedral queue. Known self-resonance and Goldstone physics: Hertzberg et al., Phys Rev D 90 123528 (2014), https://doi.org/10.1103/PhysRevD.90.123528 (abstract and bibliographic record checked). No novelty claim.

## Hypothesis
Conserved internal angular momentum may fix a preparation-independent spectral edge and protect the log clock against local spatial disturbances. Test the same quartic field on a prescribed coasting scale, without zeta or primes. R(t)=1+Vt, comoving coordinates, ds=dt/R, q=R phi, units c=1 and independently calibrated field amplitude/time units. Local wave Lagrangian density in physical time R^3[|phi_dot|²/2-|grad phi|²/(2R²)-L |phi|^4/4]. Then q_ss-laplacian q + (L |q|² - V²)q=0. This is autonomous in s, not a reciprocal scale simulation; use AS91 only as motivation. For static controls V=0 also use U=L|q|^p/p, p=3,5,6. For coasting p=4 only. Comoving continuum wavenumbers are independently variable; in finite torus k values sample its ordinary spatial modes. No fitted arithmetic frequency.

Exact conserved conformal Hamiltonian integral [|q_s|²/2+|grad q|²/2+L|q|^p/p-V²|q|²/2] and O(2) charge. Homogeneous q=r(cos theta,sin theta), J=r² theta_s fixed. E=r_s²/2+J²/(2r²)+L r^p/p-V²r²/2; r_ss=J²/r³+V²r-L r^(p-1). Circular r=A, omega=J/A², L A^(p-2)=omega²+V². In rotating coordinates (x,y) with canonical perturbation momentum (u,v) = rotated lab-frame derivative, the exact linear Fourier-mode generator is x_s=u+omega*y, y_s=v-omega*x, u_s=-(k²+(p-1)L r^(p-2)-V²)x+omega*v, v_s=-(k²+L r^(p-2)-V²)y-omega*u. For eccentric orbit omega=J/r² periodic over the radial period; this canonical generator is Hamiltonian and monodromy symplectic. The frame at the end is rotated relative to the initial frame; growth in Euclidean norms is invariant under that rotation. Linear fluctuation energy alone need not be conserved for an eccentric background; the background supplies the growing mode and the calculation ceases to apply at finite perturbation.

## Exact circular prediction
Eliminate momenta for constant radius: x_ss-2 omega y_s+(k²+m²)x=0; y_ss+2 omega x_s+k² y=0, m²=(p-2)L A^(p-2)>0. Hence Omega_±²=k²+D/2 ± sqrt(D²/4+4 omega² k²), D=m²+4 omega². Product k²(k²+m²) guarantees nonnegative squared frequencies; the k=0 Goldstone zero is not a universal nonzero spectral edge. Gap sqrt(D), small-k sound speed sqrt(m²/D) and high-k front speed 1. Fixed J does not fix gap or sound speed; vary V or L at fixed J. For p=4,V=0 sound speed 1/sqrt(3) (known); for nonzero V, sound speed varies between that and 1. Dimensionless log-time frequencies Omega/V when V>0, not zeta spectrum. Physical amplitude dilution q/R and wavenumber k/R; no RH line is implied. Circular stability does not prove eccentric stability.

## Numerical method
Integrate the radial background and four independent canonical perturbations with RK4, using two steps; for circular orbits use T=.7/Omega_plus to avoid aliasing, extract numerical frequencies from monodromy traces (analytic frequencies only set observation duration). For eccentric orbit start outer turning radius 1.5 A, locate next outer turning point by bisection. From symplectic characteristic polynomial, y=lambda+1/lambda solves y²-tr(M)y+c2-2=0, c2=((tr M)^2-tr(M²))/2. Growth rate = acosh((|y+2|+|y-2|)/4)/T, valid for complex y too. Test symplectic defect, energy and return radius, refinement and circular frequencies. Each orbit has same conserved J=1; eccentric orbit has different conformal energy; random controls vary L at fixed J and V; static power controls deliberately not coasting. Finite sampled k cannot establish absence of narrow bands. No nonlinear saturation or dynamical geometry validated. No independent CI for this note.

## Executed result
```json
{
  "ok": true,
  "maxima": {
    "energy": 1.8374269624870176e-10,
    "symp": 1.336816435326682e-9,
    "return": 6.155520537731718e-12,
    "freq": 1.1728619186968103e-9,
    "refine": 2.4255487020286015e-7
  },
  "trajectories": 990,
  "summary": [
    {
      "c": {
        "V": 0,
        "p": 4,
        "L": 1,
        "J": 1,
        "kind": "fixed-charge"
      },
      "f": 1,
      "cs": 0.5773502691896257,
      "gap": 2.449489742783178,
      "A": 1,
      "peak": {
        "k": 4,
        "growth": 0
      },
      "unstable": [],
      "maxEnergy": 0,
      "maxSymp": 1.8543111490743058e-11,
      "maxReturn": 0,
      "maxFreq": 4.6119552621348703e-10,
      "maxGrowthRefine": 0
    },
    {
      "c": {
        "V": 0,
        "p": 4,
        "L": 1,
        "J": 1,
        "kind": "fixed-charge"
      },
      "f": 1.5,
      "cs": 0.5773502691896257,
      "gap": 2.449489742783178,
      "A": 1,
      "peak": {
        "k": 0.6000000000000001,
        "growth": 0.13673085712482835
      },
      "unstable": [
        0.1,
        0.2,
        0.30000000000000004,
        0.4,
        0.5,
        0.6000000000000001,
        0.7000000000000001,
        0.8,
        2
      ],
      "maxEnergy": 5.590532004656866e-11,
      "maxSymp": 5.258623536619211e-10,
      "maxReturn": 1.443400954315166e-12,
      "maxFreq": 0,
      "maxGrowthRefine": 2.771012982266674e-8
    },
    {
      "c": {
        "V": 0.4,
        "p": 4,
        "L": 1,
        "J": 1,
        "kind": "fixed-charge"
      },
      "f": 1,
      "cs": 0.6089133997601728,
      "gap": 2.3869796079030943,
      "A": 1.0277541574184306,
      "peak": {
        "k": 4,
        "growth": 0
      },
      "unstable": [],
      "maxEnergy": 0,
      "maxSymp": 1.7425672016457838e-11,
      "maxReturn": 0,
      "maxFreq": 4.4297965295925223e-10,
      "maxGrowthRefine": 0
    },
    {
      "c": {
        "V": 0.4,
        "p": 4,
        "L": 1,
        "J": 1,
        "kind": "fixed-charge"
      },
      "f": 1.5,
      "cs": 0.6089133997601728,
      "gap": 2.3869796079030943,
      "A": 1.0277541574184306,
      "peak": {
        "k": 0.6000000000000001,
        "growth": 0.1475183055634463
      },
      "unstable": [
        0.1,
        0.2,
        0.30000000000000004,
        0.4,
        0.5,
        0.6000000000000001,
        0.7000000000000001,
        0.8,
        0.9,
        2
      ],
      "maxEnergy": 5.1926694554546917e-11,
      "maxSymp": 5.006853265321354e-10,
      "maxReturn": 1.2533307724993392e-12,
      "maxFreq": 0,
      "maxGrowthRefine": 1.9597406607230194e-8
    },
    {
      "c": {
        "V": 1,
        "p": 4,
        "L": 1,
        "J": 1,
        "kind": "fixed-charge"
      },
      "f": 1,
      "cs": 0.7819795342275988,
      "gap": 2.1893897303268344,
      "A": 1.2106077944060858,
      "peak": {
        "k": 4,
        "growth": 0
      },
      "unstable": [],
      "maxEnergy": 0,
      "maxSymp": 1.2236545110511088e-11,
      "maxReturn": 0,
      "maxFreq": 3.539504245253511e-10,
      "maxGrowthRefine": 0
    },
    {
      "c": {
        "V": 1,
        "p": 4,
        "L": 1,
        "J": 1,
        "kind": "fixed-charge"
      },
      "f": 1.5,
      "cs": 0.7819795342275988,
      "gap": 2.1893897303268344,
      "A": 1.2106077944060858,
      "peak": {
        "k": 0.8,
        "growth": 0.2316745300564979
      },
      "unstable": [
        0.1,
        0.2,
        0.30000000000000004,
        0.4,
        0.5,
        0.6000000000000001,
        0.7000000000000001,
        0.8,
        0.9,
        1,
        1.1,
        1.6,
        1.7000000000000002,
        1.8
      ],
      "maxEnergy": 3.723828885347481e-11,
      "maxSymp": 3.977806972699227e-10,
      "maxReturn": 7.700506898800086e-13,
      "maxFreq": 0,
      "maxGrowthRefine": 4.687755870980137e-9
    },
    {
      "c": {
        "V": 1.5,
        "p": 4,
        "L": 1,
        "J": 1,
        "kind": "fixed-charge"
      },
      "f": 1,
      "cs": 0.9361740494043638,
      "gap": 2.3503109128022555,
      "A": 1.5558471104641232,
      "peak": {
        "k": 4,
        "growth": 0
      },
      "unstable": [],
      "maxEnergy": 0,
      "maxSymp": 8.028147591154777e-12,
      "maxReturn": 0,
      "maxFreq": 3.020987904278627e-10,
      "maxGrowthRefine": 0
    },
    {
      "c": {
        "V": 1.5,
        "p": 4,
        "L": 1,
        "J": 1,
        "kind": "fixed-charge"
      },
      "f": 1.5,
      "cs": 0.9361740494043638,
      "gap": 2.3503109128022555,
      "A": 1.5558471104641232,
      "peak": {
        "k": 1,
        "growth": 0.4211534096471869
      },
      "unstable": [
        0.1,
        0.2,
        0.30000000000000004,
        0.4,
        0.5,
        0.6000000000000001,
        0.7000000000000001,
        0.8,
        0.9,
        1,
        1.1,
        1.2000000000000002,
        1.3,
        1.4000000000000001,
        1.5,
        1.6,
        1.7000000000000002,
        1.8,
        1.9000000000000001,
        2
      ],
      "maxEnergy": 1.8374269624870176e-10,
      "maxSymp": 3.1303404313121064e-10,
      "maxReturn": 1.305178187749334e-12,
      "maxFreq": 0,
      "maxGrowthRefine": 3.217264968324862e-9
    },
    {
      "c": {
        "V": 0,
        "p": 3,
        "L": 1,
        "J": 1,
        "kind": "static-power"
      },
      "f": 1,
      "cs": 0.4472135954999579,
      "gap": 2.23606797749979,
      "A": 1,
      "peak": {
        "k": 4,
        "growth": 0
      },
      "unstable": [],
      "maxEnergy": 0,
      "maxSymp": 1.7492951531750123e-11,
      "maxReturn": 0,
      "maxFreq": 4.443724277436445e-10,
      "maxGrowthRefine": 0
    },
    {
      "c": {
        "V": 0,
        "p": 3,
        "L": 1,
        "J": 1,
        "kind": "static-power"
      },
      "f": 1.5,
      "cs": 0.4472135954999579,
      "gap": 2.23606797749979,
      "A": 1,
      "peak": {
        "k": 0.4,
        "growth": 0.05305462476134965
      },
      "unstable": [
        0.1,
        0.2,
        0.30000000000000004,
        0.4,
        0.5,
        1.9000000000000001
      ],
      "maxEnergy": 3.190025563292027e-11,
      "maxSymp": 4.998688130086748e-10,
      "maxReturn": 9.25592935629993e-13,
      "maxFreq": 0,
      "maxGrowthRefine": 2.554425257081383e-8
    },
    {
      "c": {
        "V": 0,
        "p": 5,
        "L": 1,
        "J": 1,
        "kind": "static-power"
      },
      "f": 1,
      "cs": 0.6546536707079771,
      "gap": 2.6457513110645907,
      "A": 1,
      "peak": {
        "k": 4,
        "growth": 0
      },
      "unstable": [],
      "maxEnergy": 0,
      "maxSymp": 1.9869883516321352e-11,
      "maxReturn": 0,
      "maxFreq": 4.880528203798917e-10,
      "maxGrowthRefine": 0
    },
    {
      "c": {
        "V": 0,
        "p": 5,
        "L": 1,
        "J": 1,
        "kind": "static-power"
      },
      "f": 1.5,
      "cs": 0.6546536707079771,
      "gap": 2.6457513110645907,
      "A": 1,
      "peak": {
        "k": 0.9,
        "growth": 0.23285991149877197
      },
      "unstable": [
        0.1,
        0.2,
        0.30000000000000004,
        0.4,
        0.5,
        0.6000000000000001,
        0.7000000000000001,
        0.8,
        0.9,
        1,
        1.1,
        1.2000000000000002,
        2.2
      ],
      "maxEnergy": 9.516338255902701e-11,
      "maxSymp": 6.460322277135333e-10,
      "maxReturn": 2.6685320619890263e-12,
      "maxFreq": 0,
      "maxGrowthRefine": 6.280493123483888e-8
    },
    {
      "c": {
        "V": 0,
        "p": 6,
        "L": 1,
        "J": 1,
        "kind": "static-power"
      },
      "f": 1,
      "cs": 0.7071067811865476,
      "gap": 2.8284271247461903,
      "A": 1,
      "peak": {
        "k": 4,
        "growth": 0
      },
      "unstable": [],
      "maxEnergy": 0,
      "maxSymp": 2.117730990569555e-11,
      "maxReturn": 0,
      "maxFreq": 6.640388239276263e-10,
      "maxGrowthRefine": 0
    },
    {
      "c": {
        "V": 0,
        "p": 6,
        "L": 1,
        "J": 1,
        "kind": "static-power"
      },
      "f": 1.5,
      "cs": 0.7071067811865476,
      "gap": 2.8284271247461903,
      "A": 1,
      "peak": {
        "k": 1.1,
        "growth": 0.33246347446719915
      },
      "unstable": [
        0.1,
        0.2,
        0.30000000000000004,
        0.4,
        0.5,
        0.6000000000000001,
        0.7000000000000001,
        0.8,
        0.9,
        1,
        1.1,
        1.2000000000000002,
        1.3,
        1.4000000000000001,
        1.5,
        2.4000000000000004,
        2.5,
        3.4000000000000004
      ],
      "maxEnergy": 1.7541008841916743e-10,
      "maxSymp": 1.336816435326682e-9,
      "maxReturn": 6.155520537731718e-12,
      "maxFreq": 0,
      "maxGrowthRefine": 2.4255487020286015e-7
    },
    {
      "c": {
        "V": 0.4,
        "p": 4,
        "L": 1.7956237673643045,
        "J": 1,
        "kind": "random-coupling"
      },
      "f": 1,
      "cs": 0.5985546704100599,
      "gap": 2.9250294679350746,
      "A": 0.9238711365049899,
      "peak": {
        "k": 4,
        "growth": 0
      },
      "unstable": [],
      "maxEnergy": 0,
      "maxSymp": 2.523681263966182e-11,
      "maxReturn": 0,
      "maxFreq": 1.1728619186968103e-9,
      "maxGrowthRefine": 0
    },
    {
      "c": {
        "V": 0.4,
        "p": 4,
        "L": 1.7956237673643045,
        "J": 1,
        "kind": "random-coupling"
      },
      "f": 1.5,
      "cs": 0.5985546704100599,
      "gap": 2.9250294679350746,
      "A": 0.9238711365049899,
      "peak": {
        "k": 0.8,
        "growth": 0.17510114496933657
      },
      "unstable": [
        0.1,
        0.2,
        0.30000000000000004,
        0.4,
        0.5,
        0.6000000000000001,
        0.7000000000000001,
        0.8,
        0.9,
        1,
        1.1,
        2.4000000000000004
      ],
      "maxEnergy": 1.1583335911277148e-10,
      "maxSymp": 7.054677952922361e-10,
      "maxReturn": 3.4748870447742775e-12,
      "maxFreq": 0,
      "maxGrowthRefine": 1.262819698880091e-7
    },
    {
      "c": {
        "V": 0.4,
        "p": 4,
        "L": 1.005183364090044,
        "J": 1,
        "kind": "random-coupling"
      },
      "f": 1,
      "cs": 0.6088023484015529,
      "gap": 2.3913018148752574,
      "A": 1.0267697574981782,
      "peak": {
        "k": 4,
        "growth": 0
      },
      "unstable": [],
      "maxEnergy": 0,
      "maxSymp": 1.7448098521555266e-11,
      "maxReturn": 0,
      "maxFreq": 4.4325065839956324e-10,
      "maxGrowthRefine": 0
    },
    {
      "c": {
        "V": 0.4,
        "p": 4,
        "L": 1.005183364090044,
        "J": 1,
        "kind": "random-coupling"
      },
      "f": 1.5,
      "cs": 0.6088023484015529,
      "gap": 2.3913018148752574,
      "A": 1.0267697574981782,
      "peak": {
        "k": 0.6000000000000001,
        "growth": 0.14768619025816407
      },
      "unstable": [
        0.1,
        0.2,
        0.30000000000000004,
        0.4,
        0.5,
        0.6000000000000001,
        0.7000000000000001,
        0.8,
        0.9,
        2
      ],
      "maxEnergy": 5.2307608431573924e-11,
      "maxSymp": 5.01521546514283e-10,
      "maxReturn": 1.2628786905111156e-12,
      "maxFreq": 0,
      "maxGrowthRefine": 1.994120738674221e-8
    },
    {
      "c": {
        "V": 0.4,
        "p": 4,
        "L": 1.692923275695648,
        "J": 1,
        "kind": "random-coupling"
      },
      "f": 1,
      "cs": 0.5994181424838073,
      "gap": 2.8661810333191386,
      "A": 0.9336838899548143,
      "peak": {
        "k": 4,
        "growth": 0
      },
      "unstable": [],
      "maxEnergy": 0,
      "maxSymp": 2.409689114912794e-11,
      "maxReturn": 0,
      "maxFreq": 1.0166750774587285e-9,
      "maxGrowthRefine": 0
    },
    {
      "c": {
        "V": 0.4,
        "p": 4,
        "L": 1.692923275695648,
        "J": 1,
        "kind": "random-coupling"
      },
      "f": 1.5,
      "cs": 0.5994181424838073,
      "gap": 2.8661810333191386,
      "A": 0.9336838899548143,
      "peak": {
        "k": 0.8,
        "growth": 0.17138114125314358
      },
      "unstable": [
        0.1,
        0.2,
        0.30000000000000004,
        0.4,
        0.5,
        0.6000000000000001,
        0.7000000000000001,
        0.8,
        0.9,
        1,
        2.3000000000000003,
        2.4000000000000004
      ],
      "maxEnergy": 1.0688190657175519e-10,
      "maxSymp": 6.713605227304242e-10,
      "maxReturn": 3.13915560212763e-12,
      "maxFreq": 0,
      "maxGrowthRefine": 1.048723982169375e-7
    },
    {
      "c": {
        "V": 0.4,
        "p": 4,
        "L": 0.9692885936819948,
        "J": 1,
        "kind": "random-coupling"
      },
      "f": 1,
      "cs": 0.6095919414748686,
      "gap": 2.36105330732613,
      "A": 1.033721290061064,
      "peak": {
        "k": 4,
        "growth": 0
      },
      "unstable": [],
      "maxEnergy": 0,
      "maxSymp": 1.7148005237999087e-11,
      "maxReturn": 0,
      "maxFreq": 4.380377172097383e-10,
      "maxGrowthRefine": 0
    },
    {
      "c": {
        "V": 0.4,
        "p": 4,
        "L": 0.9692885936819948,
        "J": 1,
        "kind": "random-coupling"
      },
      "f": 1.5,
      "cs": 0.6095919414748686,
      "gap": 2.36105330732613,
      "A": 1.033721290061064,
      "peak": {
        "k": 0.6000000000000001,
        "growth": 0.1464906484264604
      },
      "unstable": [
        0.1,
        0.2,
        0.30000000000000004,
        0.4,
        0.5,
        0.6000000000000001,
        0.7000000000000001,
        0.8,
        0.9,
        1.9000000000000001,
        2
      ],
      "maxEnergy": 4.974909145612917e-11,
      "maxSymp": 4.966244082638127e-10,
      "maxReturn": 1.1858292126021297e-12,
      "maxFreq": 0,
      "maxGrowthRefine": 1.7734147386705423e-8
    }
  ]
}
```

Manager handoff: audit fixed-charge dispersion, Floquet canonical frame and growth calculation. Angular momentum alone does not fix the circular edge. Eccentric instability results must be read with finite grid and linearization limitations. A physical test would prepare equal-charge circular/eccentric states, calibrate stiffness and expansion independently, launch weak spatial wave packets and measure sound speed, gap, and sideband growth versus wavenumber, including fixed-size controls. Do not infer prime spectra from mode counts. Next: assess nonlinear reciprocal backreaction and whether conformal energy transfer saturates unstable modes into generic broadband waves rather than discrete scale selection. No changes to schedules or protected files.

## Reproduce using Node.js
```js
function experiment(){
 let seed=920205; const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)+.5)/4294967296;
 const cases=[];
 for(const V of [0,.4,1.0,1.5])cases.push({V,p:4,L:1,J:1,kind:"fixed-charge"});
 for(const p of [3,5,6])cases.push({V:0,p,L:1,J:1,kind:"static-power"});
 for(let i=0;i<4;i++)cases.push({V:.4,p:4,L:.5+1.5*rand(),J:1,kind:"random-coupling"});
 const I=Array.from({length:16},(_,i)=>+(i%5===0));
 const mul=(a,b)=>Array.from({length:16},(_,i)=>{let j=i>>2,k=i%4;return a[j*4]*b[k]+a[j*4+1]*b[4+k]+a[j*4+2]*b[8+k]+a[j*4+3]*b[12+k]});
 const tr=a=>a[0]+a[5]+a[10]+a[15];
 function symp(M){let e=0;for(let i=0;i<4;i++)for(let j=0;j<4;j++){let a=0;for(let k=0;k<2;k++)a+=M[k*4+i]*M[(k+2)*4+j]-M[(k+2)*4+i]*M[k*4+j];e=Math.max(e,Math.abs(a-((i<2&&j===i+2)?1:(i>=2&&j===i-2)?-1:0)));}return e}
 function run(c,f,k,hmax){
  const {V,p,L,J}=c; let lo=1e-8,hi=10;
  for(let i=0;i<100;i++){let r=(lo+hi)/2;if(L*r**(p-2)-V*V-J*J/r**4>0)hi=r;else lo=r}
  const A=(lo+hi)/2, om=J/A**2, m2=(p-2)*L*A**(p-2), D=m2+4*om*om;
  const plus=k*k+D/2+Math.sqrt(D*D/4+4*om*om*k*k);
  const minus=k*k*(k*k+m2)/plus;
  function force(s){let [r,w,...M]=s, o=J/r**2,b=L*r**(p-2),kr=k*k+(p-1)*b-V*V,kt=k*k+b-V*V;
   const n=Array(16);for(let j=0;j<4;j++){let x=M[j],y=M[4+j],u=M[8+j],v=M[12+j];n[j]=u+o*y;n[4+j]=v-o*x;n[8+j]=-kr*x+o*v;n[12+j]=-kt*y-o*u}
   return [w,J*J/r**3+V*V*r-L*r**(p-1),...n]
  }
  function rk(s,h){let a=force(s),b=force(s.map((v,i)=>v+h*a[i]/2)),c=force(s.map((v,i)=>v+h*b[i]/2)),d=force(s.map((v,i)=>v+h*c[i]));return s.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
  function E(s){let [r,w]=s;return w*w/2+J*J/(2*r*r)+L*r**p/p-V*V*r*r/2}
  let s=[A*f,0,...I], t=0,err=0,E0=E(s),stage=0,period=f===1?.7/Math.sqrt(plus):null;
  for(let i=0;i<200000;i++){
    let h=f===1?Math.min(hmax,period-t):hmax, n=rk(s,h);
    if(f!==1&&stage===1&&n[1]<=0){let a=0,b=h;for(let j=0;j<40;j++){let m=(a+b)/2;if(rk(s,m)[1]>0)a=m;else b=m}h=(a+b)/2;n=rk(s,h);period=t+h;}
    if(f!==1&&n[1]>0)stage=1;
    t+=h;s=n;err=Math.max(err,Math.abs(E(s)-E0)/Math.max(1,Math.abs(E0)));
    if(period!==null&&t>=period-1e-12)break;
    if(i===199999||s[0]<=0||!Number.isFinite(s[0]))throw Error("radial integration")
  }
  const M=s.slice(2),T=tr(M),c2=(T*T-tr(mul(M,M)))/2, disc=T*T-4*(c2-2), yr=T/2, yi=Math.sqrt(Math.max(0,-disc))/2;
  const ys=disc>=0?[yr+Math.sqrt(disc)/2,yr-Math.sqrt(disc)/2]:[yr,yr];
  function grow(y){return Math.acosh(Math.max(1,(Math.hypot(y+2,yi)+Math.hypot(y-2,yi))/4))/t}
  let growth=Math.max(...ys.map(grow)),freqErr=null;
  if(f===1){let nu=ys.map(y=>Math.acos(Math.min(1,Math.max(-1,y/2)))/t).sort((a,b)=>a-b);freqErr=Math.max(Math.abs(nu[0]/Math.sqrt(minus)-1),Math.abs(nu[1]/Math.sqrt(plus)-1))}
  return {k,growth,err,symp:symp(M),freqErr,period:t,returnErr:f===1?0:Math.abs(s[0]/(A*f)-1),cs:Math.sqrt(m2/D),gap:Math.sqrt(D),A,om};
 }
 let rows=[];
 for(const c of cases)for(const f of [1,1.5]){
  const ks=f===1?[.15,.5,1,2,4]:Array.from({length:40},(_,i)=>.1*(i+1));
  const data=ks.map(k=>({coarse:run(c,f,k,.006),fine:run(c,f,k,.003)}));
  const peak=data.reduce((a,b)=>a.fine.growth>b.fine.growth?a:b).fine;
  rows.push({c,f,cs:peak.cs,gap:peak.gap,A:peak.A,peak:{k:peak.k,growth:peak.growth},unstable:data.filter(x=>x.fine.growth>1e-4).map(x=>x.fine.k),maxEnergy:Math.max(...data.map(x=>x.fine.err)),maxSymp:Math.max(...data.map(x=>x.fine.symp)),maxReturn:Math.max(...data.map(x=>x.fine.returnErr)),maxFreq:Math.max(...data.map(x=>x.fine.freqErr??0)),maxGrowthRefine:Math.max(...data.map(x=>Math.abs(x.fine.growth-x.coarse.growth))),data});
 }
 const summary=rows.map(({data,...r})=>r);
 const maxima={energy:Math.max(...rows.map(r=>r.maxEnergy)),symp:Math.max(...rows.map(r=>r.maxSymp)),return:Math.max(...rows.map(r=>r.maxReturn)),freq:Math.max(...rows.map(r=>r.maxFreq)),refine:Math.max(...rows.map(r=>r.maxGrowthRefine))};
 const ok=maxima.energy<1e-6&&maxima.symp<1e-5&&maxima.return<1e-6&&maxima.freq<1e-5&&maxima.refine<1e-4&&rows.filter(r=>r.f===1).every(r=>r.peak.growth<1e-5);
 return {ok,maxima,summary,rows,trajectories:rows.reduce((s,r)=>s+2*r.data.length,0)};
}
const result=experiment();
if(!result.ok)throw Error(JSON.stringify(result.maxima));
console.log(JSON.stringify(result,null,2));
```
