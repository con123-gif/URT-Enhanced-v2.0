# PCT128 — autonomous polytropic expansion: causal reach versus an endless logarithmic clock
2026-12-07 | Critical Threshold lane, manager handoff | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped smooth background and linear modes. P1/G1 OPEN.

Preflight: AGENTS, state 91e1c96f, research log 4fccb595, protocol ca67d897, continuity 61459cfd, board 84860041 through M128, prior PCT127 c655ce90 read. Root CI summary 1e872e20 PASS run 47732895571 at cd8d7ed, unrelated to this test. Prior AS87 6ae481f1 (reduced reciprocal expansion, constant-speed stiffness hypothesis), C107 bee08c19b (scale-free elastic membrane), I113 14dbdb6d (stationary acoustic inventory), PCT126 vortices and PCT127 nonlinear wave virial distinct. Here pressure and sound speed both arise from ordinary local fluid constitutive law, not imposed scaling stiffness; this tests a physical obstruction to the scale-free mechanism. Board currently maintains moving-contact lane but prior PCT122–125 ruled out arithmetic selection in tested contact/geometry variants, PCT127 next asks independent scale hierarchy. No overlap with M128 port density experiment. Directory names and board keywords inspected, not exhaustive historical archive review. Established background literature: De Rosi and Stringari, Phys Rev A 92 053617 (2015), https://doi.org/10.1103/PhysRevA.92.053617 (polytropic trapped modes); no priority claim. Separate physics-first research note; no Cathedral gates, queue, protected workflows or schedules edited.

Hypothesis: independently evolving fluid geometry can produce an enduring logarithmic acoustic phase only if its sound propagation remains strong enough during expansion. Test ordinary compressible pressure rather than a shape-only stiffness. Start a 1D barotropic Euler gas P=K rho^gamma in hydrostatic equilibrium in a harmonic trap of frequency omega0; remove trap at t=0, zero velocity, autonomous thereafter. Units: t=omega0*t_phys, material coordinate y=x_initial/R0; R0 is initial half-width for gamma>1 and Gaussian scale for gamma=1. c0 in units omega0 R0. Hydrostatic equation P0'=-rho0*y; for gamma>1 compact profile c0²=gamma K rho0^(gamma-1) in consistent units=(gamma-1)(1-y²)/2, |y|<1. For gamma=1 choose c0=1, Gaussian density on whole line. K is independently calibrated, not an arithmetic fit. No primes, zeta, golden ratio or target critical exponent introduced.

Exact smooth scaling flow x=b(t)y, rho=rho0(y)/b, u=b' y solves mass and momentum equations if b''=b^-gamma, b(0)=1,b'(0)=0. For gamma>1, b'^2/2+b^(1-gamma)/(gamma-1)=1/(gamma-1). This is full background energy divided by initial mass second moment in dimensionless units: integrate y P0'=-rho0*y² and use vanishing boundary term. Finite energy, momentum zero by symmetry, no driving after release. Thus b/t tends sqrt(2/(gamma-1)). For gamma=1, mathematical barotropic energy b'^2/2-ln b=0, b' tends infinity, b/t tends infinity; internal energy density K rho ln rho is not bounded below under expansion. Do not treat this isothermal constitutive control as a finite-positive-energy isolated adiabatic ideal gas; maintaining actual temperature normally requires heat.

Exact linear characteristic in material coordinate dy/dt=±c0(y)b^(-(gamma+1)/2). Define sound-time S=integral from 0 to t of b^(-(gamma+1)/2)dt. For gamma>1 S=sqrt(2/(gamma-1))*acos(b^(-(gamma-1)/2)), by differentiating and using background energy. Finite limit S_inf=pi/sqrt(2(gamma-1)). A center-outward ray has arcsin y=sqrt((gamma-1)/2) S, hence y(t)=sqrt(1-b^(1-gamma))=b'/v_inf. No finite-time signal launched at center after release reaches the moving zero-density edge; the sound horizon equals precisely the initial center-to-edge travel time in the material metric, while total edge-to-edge time is twice as large. This ratio is a derived geometric result for this particular release protocol, not RH or a universal threshold. For gamma=1, S=b'=sqrt(2 ln b) diverges sublogarithmically as sqrt(2 ln t) rather than linearly in ln t. Finite or infinite material sound horizon is not sufficient for a sustained observable modal oscillation.

Independent small-displacement mode derivation: write particle position x=b y+q(t)f(y), use Lagrangian pressure acceleration -(1/rho0) d_y[P0/(x_y)^gamma]. Linearizing gives q'' f=b^(-gamma-1)[c0² f''-gamma y f']q. For compact equilibrium, the polynomial space is invariant; on degree m=n-1 the diagonal coefficient is -k_n, k_n=gamma*m+(gamma-1)m(m-1)/2=n[1+(gamma-1)(n-1)/2]-1. Lower-degree coefficients give polynomial eigenvectors since eigenvalues are distinct. For gamma=1 the corresponding Hermite polynomials are weighted by the Gaussian. In the compact case natural pressure boundary term vanishes; these are particular regular polynomial modes, no completeness claim needed. Each physical displacement q obeys q''+k_n b^(-gamma-1)q=0; n=1 translation k=0. The relative displacement xi=q/b obeys xi''+2(b'/b)xi'+(k_n+1)b^(-gamma-1)xi=0. Its physical-space linearization is valid only for sufficiently small initial perturbations; test finite linear equations, not nonlinear perturbation feedback. The positive quadratic mode ledger E_q=(q'^2+k_n b^(-gamma-1)q²)/2 has derivative -(gamma+1)k_n b^(-gamma-2)b' q²/2<=0 for k_n>0. This is a changing-background perturbation energy, not total energy dissipation; background energy exactly conserved, second-order reciprocal perturbation work not included. No external imposed b after initial release.

Exact obstruction: put tau=ln t for t>0 and q=sqrt(t) z(tau). Then z''+[t² k_n b^(-gamma-1)-1/4]z=0. For every fixed mode and gamma>1, t² k_n b^(-gamma-1) tends zero; for gamma=1 this also holds since b/t tends infinity. For sufficiently late t the bracket is strictly negative; a nonzero real z cannot have two zeros there because integrating z z'' between zeros gives -int z'^2 while RHS=int positive*z². Hence no fixed nonzero polynomial mode has infinitely many late oscillations, even for the isothermal divergent sound horizon. This is an exact scoped physical obstruction, not a broad RH-as-physics falsification. The 1/4 arises from removing a first derivative in logarithmic time, not a target parameter. Null control: artificially impose b=1+t and constant sound speed gamma=1. Then q''+k_n/(1+t)^2 q=0 has unlimited log oscillation when k_n>1/4, with log frequency sqrt(k_n-1/4). But b''=0 contradicts this pressure-driven release b''=1/b. For gamma=3, exact b=sqrt(1+t²), S=atan t, and xi_SS+n² xi=0, so independent exact trajectory control. Generic power-law material gamma=1.2,5/3,2,4 and one seeded random gamma plus random initial displacements/velocities; no arithmetic-spectrum fit. No zeta modes measured.

Physical discriminator: independently measure trap frequency, cloud density profile and compressibility, track center-launched small acoustic pulse and few polynomial-mode zero crossings after trap release. In the ideal compact gas, ray's comoving coordinate is the expansion speed divided by its terminal value, independent of pulse amplitude in linear limit. For gamma=3, relative displacement oscillates exactly in bounded arctan time rather than logarithmic time. Distinguish front propagation from standing-mode phase. Finite edge density, viscosity, dispersion, quantum pressure, breakdown of collisional hydrodynamics, trap imperfections and nonlinear waves may invalidate model; no laboratory claim, relativistic causal cone or continuum nonlinear perturbation validation. The singular isothermal control has no compact edge. Investigate finite-density or finite-size regularization and pressure law with finite available energy before proposing a sustained logarithmic clock.

## Executed certificate (JS numeric sandbox)
14 RK4 integrations (seven equations of state including one seeded random profile, two timestep refinements) of exact background plus three linear modes n=2,4,7, in s=ln(1+t) to s=12, not assuming logarithmic phase. Independent exact horizon and gamma=3 solution checks; all assertions in final run passed. Initial exploratory 14 runs used fixed irregular rather than randomized control; final run replaced this with genuine seeded parameters. No independent time-domain integrator, spatial discretization, continuum numerical proof or CI replay. No broad hypothesis discovery or notification. Full receipt below.

```javascript
function experiment(){
let seed=128; const rng=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
const randomGamma=1.1+2.8*rng(), randomInit=Array.from({length:6},()=>2*rng()-1);
const gammas=[1,1.2,5/3,2,3,4,randomGamma];
const modes=[2,4,7]; const rows=[];
for (const gamma of gammas) for(const step of [.002,.001]){
 const n=Math.round(12/step), h=12/n, ks=modes.map(j=>j*(1+(gamma-1)*(j-1)/2)-1);
 const init=gamma===randomGamma?randomInit:[1,0,1,0,1,0];
 let y=[1,0,0,...init], zero=[0,0,0], last=zero.slice(), enErr=0, horErr=0, eRise=0, g3=0, samples=[];
 const deriv=(s,z)=>{const [b,v]=z, f=Math.exp(s), w=b**(-(gamma+1));return [f*v,f*b**(-gamma),f*Math.sqrt(w),...ks.flatMap((k,j)=>[f*z[4+2*j],-f*k*w*z[3+2*j]])]};
 const add=(a,b,k)=>a.map((x,i)=>x+k*b[i]);
 const energies=z=>ks.map((k,j)=>(z[4+2*j]**2+k*z[0]**(-gamma-1)*z[3+2*j]**2)/2);
 let oldE=energies(y);
 for(let i=0;i<n;i++){
   const s=i*h,a=deriv(s,y),b=deriv(s+h/2,add(y,a,h/2)),c=deriv(s+h/2,add(y,b,h/2)),d=deriv(s+h,add(y,c,h));
   const z=y.map((x,j)=>x+h*(a[j]+2*b[j]+2*c[j]+d[j])/6);
   const [B,V,S]=z, t=Math.expm1(s+h);
   const eb=gamma===1?V*V/2-Math.log(B):V*V/2+(B**(1-gamma)-1)/(gamma-1);
   const exactS=gamma===1?V:Math.sqrt(2/(gamma-1))*Math.acos(B**(-(gamma-1)/2));
   enErr=Math.max(enErr,Math.abs(eb)); horErr=Math.max(horErr,Math.abs(S-exactS));
   const ne=energies(z);
   for(let j=0;j<ks.length;j++){
    if(y[3+2*j]*z[3+2*j]<0){zero[j]++;last[j]=t}
    eRise=Math.max(eRise,ne[j]-oldE[j]);
    if(gamma===3){const w=Math.sqrt(ks[j]+1), exact=init[2*j]*Math.cos(w*S)+init[2*j+1]/w*Math.sin(w*S);g3=Math.max(g3,Math.abs(z[3+2*j]/B-exact))}
   }
   oldE=ne;y=z;
   if((i+1)===n/3||(i+1)===2*n/3||(i+1)===n) samples.push({s:s+h,b:B,v:V,S,logCoeff:ks.map(k=>t*t*k*B**(-gamma-1)),relative:ks.map((_,j)=>z[3+2*j]/B),zero:zero.slice()});
 }
 if(enErr>2e-7||horErr>2e-6||eRise>1e-7||g3>2e-7)throw Error(JSON.stringify({gamma,step,enErr,horErr,eRise,g3}));
 rows.push({gamma,step,init,ks,zero,last,enErr,horErr,eRise,g3,samples});
}
const maxRefinement=Math.max(...rows.filter(r=>r.step===.001).map(r=>Math.max(...r.samples.at(-1).relative.map((x,i)=>Math.abs(x-rows.find(k=>k.gamma===r.gamma&&k.step===.002).samples.at(-1).relative[i])))));
if(maxRefinement>1e-6)throw Error("refinement");
return {rows,randomGamma,randomInit,maxRefinement,maxEnergy:Math.max(...rows.map(r=>r.enErr)),maxHorizon:Math.max(...rows.map(r=>r.horErr)),maxRise:Math.max(...rows.map(r=>r.eRise)),maxGamma3:Math.max(...rows.map(r=>r.g3))};
}
console.log(JSON.stringify(experiment(),null,2));
```

```json
{
  "rows": [
    {
      "gamma": 1,
      "step": 0.002,
      "init": [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      "ks": [
        1,
        3,
        6
      ],
      "zero": [
        1,
        2,
        3
      ],
      "last": [
        1.801065834699079,
        20.157617370242413,
        86.00799404429738
      ],
      "enErr": 4.40003589119442e-12,
      "horErr": 2.220446049250313e-16,
      "eRise": 0,
      "g3": 0,
      "samples": [
        {
          "s": 4,
          "b": 146.18549665758894,
          "v": 3.157491517115813,
          "S": 3.157491517115813,
          "logCoeff": [
            0.13442839857338038,
            0.40328519572014115,
            0.8065703914402823
          ],
          "relative": [
            -0.157677799318138,
            0.049487632237229726,
            0.030257189240898454
          ],
          "zero": [
            1,
            2,
            2
          ]
        },
        {
          "s": 8,
          "b": 12125.681010022463,
          "v": 4.336607171512567,
          "S": 4.336607171512567,
          "logCoeff": [
            0.06039597605762744,
            0.1811879281728823,
            0.3623758563457646
          ],
          "relative": [
            -0.06574691901686884,
            0.01960321860052397,
            -0.011971336176258875
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 12.000000000000002,
          "b": 815062.8093082124,
          "v": 5.21747457222242,
          "S": 5.21747457222242,
          "logCoeff": [
            0.03987310668568333,
            0.11961932005704999,
            0.23923864011409998
          ],
          "relative": [
            -0.04183844307930035,
            0.0067062399750779725,
            -0.000839772260547946
          ],
          "zero": [
            1,
            2,
            3
          ]
        }
      ]
    },
    {
      "gamma": 1,
      "step": 0.001,
      "init": [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      "ks": [
        1,
        3,
        6
      ],
      "zero": [
        1,
        2,
        3
      ],
      "last": [
        1.7982661689305695,
        20.13647032815547,
        85.92102953975245
      ],
      "enErr": 4.1389114358025836e-13,
      "horErr": 0,
      "eRise": 0,
      "g3": 0,
      "samples": [
        {
          "s": 4,
          "b": 146.1854966575496,
          "v": 3.1574915171148934,
          "S": 3.1574915171148934,
          "logCoeff": [
            0.13442839857345273,
            0.4032851957203582,
            0.8065703914407164
          ],
          "relative": [
            -0.15767779931790268,
            0.04948763223756019,
            0.03025718923636263
          ],
          "zero": [
            1,
            2,
            2
          ]
        },
        {
          "s": 8,
          "b": 12125.681010020067,
          "v": 4.336607171511746,
          "S": 4.336607171511746,
          "logCoeff": [
            0.060395976057651304,
            0.1811879281729539,
            0.3623758563459078
          ],
          "relative": [
            -0.06574691901676169,
            0.019603218600438455,
            -0.011971336176006162
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 12,
          "b": 815062.8093080875,
          "v": 5.217474572221625,
          "S": 5.217474572221625,
          "logCoeff": [
            0.0398731066856954,
            0.11961932005708621,
            0.23923864011417242
          ],
          "relative": [
            -0.04183844307922866,
            0.006706239975041134,
            -0.0008397722604496738
          ],
          "zero": [
            1,
            2,
            3
          ]
        }
      ]
    },
    {
      "gamma": 1.2,
      "step": 0.002,
      "init": [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      "ks": [
        1.2000000000000002,
        4.199999999999999,
        10.2
      ],
      "zero": [
        1,
        2,
        3
      ],
      "last": [
        1.627413756962452,
        10.156251350130432,
        16.218768831241338
      ],
      "enErr": 2.3776536295372352e-12,
      "horErr": 9.399148126476575e-13,
      "eRise": 0,
      "g3": 0,
      "samples": [
        {
          "s": 4,
          "b": 120.0230143650944,
          "v": 2.4822626214481507,
          "S": 2.8543734759338197,
          "logCoeff": [
            0.09185417070660427,
            0.32148959747311484,
            0.7807604510061361
          ],
          "relative": [
            -0.21934242045873079,
            0.11666746676190208,
            -0.11313235495041107
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 8,
          "b": 8382.612951688394,
          "v": 2.891052643156691,
          "S": 3.648023344337707,
          "logCoeff": [
            0.0248981350099482,
            0.08714347253481868,
            0.21163414758455967
          ],
          "relative": [
            -0.13052302558230883,
            0.049285294903539736,
            -0.009545878008183968
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 12.000000000000002,
          "b": 490573.0055204014,
          "v": 3.045070768966468,
          "S": 4.103635389688714,
          "logCoeff": [
            0.00960938186014397,
            0.03363283651050388,
            0.08167974581122373
          ],
          "relative": [
            -0.11126476168235808,
            0.03244906690946287,
            -0.0002631354722600562
          ],
          "zero": [
            1,
            2,
            3
          ]
        }
      ]
    },
    {
      "gamma": 1.2,
      "step": 0.001,
      "init": [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      "ks": [
        1.2000000000000002,
        4.199999999999999,
        10.2
      ],
      "zero": [
        1,
        2,
        3
      ],
      "last": [
        1.627413756962452,
        10.145100675047066,
        16.201558668925436
      ],
      "enErr": 1.936228954946273e-13,
      "horErr": 3.3218480050001276e-13,
      "eRise": 0,
      "g3": 0,
      "samples": [
        {
          "s": 4,
          "b": 120.0230143650571,
          "v": 2.482262621447322,
          "S": 2.8543734759330746,
          "logCoeff": [
            0.09185417070666708,
            0.32148959747333467,
            0.78076045100667
          ],
          "relative": [
            -0.21934242045839966,
            0.1166674667624346,
            -0.11313235495779102
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 8,
          "b": 8382.612951686107,
          "v": 2.8910526431559354,
          "S": 3.6480233443370844,
          "logCoeff": [
            0.024898135009963143,
            0.08714347253487097,
            0.21163414758468665
          ],
          "relative": [
            -0.13052302558209042,
            0.04928529490321859,
            -0.009545878004112917
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 12,
          "b": 490573.0055202813,
          "v": 3.045070768965746,
          "S": 4.103635389688163,
          "logCoeff": [
            0.009609381860149112,
            0.033632836510521874,
            0.08167974581126743
          ],
          "relative": [
            -0.11126476168216545,
            0.03244906690922542,
            -0.0002631354705990004
          ],
          "zero": [
            1,
            2,
            3
          ]
        }
      ]
    },
    {
      "gamma": 1.6666666666666667,
      "step": 0.002,
      "init": [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      "ks": [
        1.666666666666667,
        7,
        20
      ],
      "zero": [
        1,
        2,
        3
      ],
      "last": [
        1.363160693705795,
        4.9536233464319634,
        5.013458255819809
      ],
      "enErr": 1.3000711618360583e-12,
      "horErr": 9.319212068703564e-13,
      "eRise": 0,
      "g3": 0,
      "samples": [
        {
          "s": 4,
          "b": 86.4600586532125,
          "v": 1.6871780526284281,
          "S": 2.3255792583584483,
          "logCoeff": [
            0.03275721321808915,
            0.13758029551597445,
            0.3930865586170698
          ],
          "relative": [
            -0.39454948031982395,
            0.28679114005199857,
            -0.17471568300461854
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 8,
          "b": 5135.624417172729,
          "v": 1.729138970936197,
          "S": 2.6202514206118006,
          "logCoeff": [
            0.0018851837402244947,
            0.007917771708942877,
            0.022622204882693935
          ],
          "relative": [
            -0.33778253459466545,
            0.20790070141744751,
            -0.004007135009352145
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 12.000000000000002,
          "b": 281799.51125667774,
          "v": 1.7318493134374224,
          "S": 2.6942791734806817,
          "logCoeff": [
            0.00012934123904370846,
            0.0005432332039835754,
            0.0015520948685245012
          ],
          "relative": [
            -0.333643391461738,
            0.200557585175544,
            -0.00007441716479668093
          ],
          "zero": [
            1,
            2,
            3
          ]
        }
      ]
    },
    {
      "gamma": 1.6666666666666667,
      "step": 0.001,
      "init": [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      "ks": [
        1.666666666666667,
        7,
        20
      ],
      "zero": [
        1,
        2,
        3
      ],
      "last": [
        1.363160693705795,
        4.947672698905182,
        5.007447803291123
      ],
      "enErr": 9.681144774731365e-14,
      "horErr": 1.406303459100533e-13,
      "eRise": 0,
      "g3": 0,
      "samples": [
        {
          "s": 4,
          "b": 86.46005865317844,
          "v": 1.687178052627712,
          "S": 2.3255792583579136,
          "logCoeff": [
            0.03275721321812357,
            0.13758029551611897,
            0.39308655861748276
          ],
          "relative": [
            -0.3945494803192375,
            0.28679114005231565,
            -0.17471568288461098
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 8,
          "b": 5135.624417170606,
          "v": 1.7291389709354945,
          "S": 2.6202514206113574,
          "logCoeff": [
            0.0018851837402265735,
            0.007917771708951608,
            0.02262220488271888
          ],
          "relative": [
            -0.3377825345941268,
            0.2079007014152464,
            -0.0040071349252527345
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 12,
          "b": 281799.5112565631,
          "v": 1.7318493134367268,
          "S": 2.694279173480265,
          "logCoeff": [
            0.0001293412390438483,
            0.0005432332039841626,
            0.001552094868526179
          ],
          "relative": [
            -0.3336433914612034,
            0.20055758517335523,
            -0.00007441708790838026
          ],
          "zero": [
            1,
            2,
            3
          ]
        }
      ]
    },
    {
      "gamma": 2,
      "step": 0.002,
      "init": [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      "ks": [
        2,
        9,
        27
      ],
      "zero": [
        1,
        2,
        3
      ],
      "last": [
        1.2389343140399325,
        3.7874600029659438,
        3.5176863801545877
      ],
      "enErr": 1.0176304243714185e-12,
      "horErr": 9.674483436583614e-13,
      "eRise": 0,
      "g3": 0,
      "samples": [
        {
          "s": 4,
          "b": 73.46282755599098,
          "v": 1.4045552131714114,
          "S": 2.0560658717624114,
          "logCoeff": [
            0.014491944939402474,
            0.06521375222731113,
            0.1956412566819334
          ],
          "relative": [
            -0.5371357913236334,
            0.43585093164790506,
            -0.15862484177977462
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 8,
          "b": 4209.931341672864,
          "v": 1.4140455908039276,
          "S": 2.1996445713745443,
          "logCoeff": [
            0.0002380264605448541,
            0.0010711190724518435,
            0.0032133572173555303
          ],
          "relative": [
            -0.5013771402808224,
            0.3779218148948159,
            -0.0030355572177266916
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 12.000000000000002,
          "b": 230162.2527370708,
          "v": 1.414210490160445,
          "S": 2.218493667396339,
          "logCoeff": [
            0.000004345001449975895,
            0.000019552506524891528,
            0.00005865751957467459
          ],
          "relative": [
            -0.5000382321674778,
            0.3750860755303932,
            -0.000055611645608058625
          ],
          "zero": [
            1,
            2,
            3
          ]
        }
      ]
    },
    {
      "gamma": 2,
      "step": 0.001,
      "init": [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      "ks": [
        2,
        9,
        27
      ],
      "zero": [
        1,
        2,
        3
      ],
      "last": [
        1.2389343140399325,
        3.782674935895268,
        3.5176863801545877
      ],
      "enErr": 7.538414337204813e-14,
      "horErr": 1.230085911602119e-13,
      "eRise": 0,
      "g3": 0,
      "samples": [
        {
          "s": 4,
          "b": 73.46282755595855,
          "v": 1.404555213170734,
          "S": 2.0560658717619282,
          "logCoeff": [
            0.014491944939421665,
            0.06521375222739749,
            0.19564125668219248
          ],
          "relative": [
            -0.5371357913228597,
            0.4358509316472441,
            -0.1586248413882497
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 8,
          "b": 4209.931341670853,
          "v": 1.41404559080326,
          "S": 2.199644571374131,
          "logCoeff": [
            0.00023802646054519517,
            0.0010711190724533783,
            0.0032133572173601347
          ],
          "relative": [
            -0.5013771402800558,
            0.3779218148898647,
            -0.0030355568983461306
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 12,
          "b": 230162.25273696132,
          "v": 1.4142104901597816,
          "S": 2.218493667395928,
          "logCoeff": [
            0.00000434500144998208,
            0.00001955250652491936,
            0.000058657519574758086
          ],
          "relative": [
            -0.5000382321667111,
            0.3750860755253881,
            -0.00005561133191004126
          ],
          "zero": [
            1,
            2,
            3
          ]
        }
      ]
    },
    {
      "gamma": 3,
      "step": 0.002,
      "init": [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      "ks": [
        3,
        15,
        48
      ],
      "zero": [
        1,
        2,
        3
      ],
      "last": [
        1.0017063663879031,
        2.4143939151168072,
        2.0771381716642967
      ],
      "enErr": 7.978062654956375e-13,
      "horErr": 1.159405904616051e-12,
      "eRise": 0,
      "g3": 3.2576731191086283e-9,
      "samples": [
        {
          "s": 4,
          "b": 53.607477901675765,
          "v": 0.99982599687892,
          "S": 1.5521411308372728,
          "logCoeff": [
            0.0010435646371396408,
            0.005217823185698204,
            0.016697034194234253
          ],
          "relative": [
            -0.999304048068694,
            0.9972171609761445,
            -0.13021554737052785
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 8,
          "b": 2979.958154831193,
          "v": 0.9999999436952718,
          "S": 1.5704607516071687,
          "logCoeff": [
            3.378320701710516e-7,
            0.000001689160350855258,
            0.000005405313122736826
          ],
          "relative": [
            -0.9999997747800272,
            0.9999990991358635,
            -0.002349027411394568
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 12.000000000000002,
          "b": 162753.7914221792,
          "v": 0.9999999999817512,
          "S": 1.5707901825453092,
          "logCoeff": [
            1.1325542804605973e-10,
            5.662771402302986e-10,
            1.8120868487369557e-9
          ],
          "relative": [
            -0.9999999999259206,
            0.9999999997195944,
            -0.000043013004634593405
          ],
          "zero": [
            1,
            2,
            3
          ]
        }
      ]
    },
    {
      "gamma": 3,
      "step": 0.001,
      "init": [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      "ks": [
        3,
        15,
        48
      ],
      "zero": [
        1,
        2,
        3
      ],
      "last": [
        1.0017063663879031,
        2.4143939151168072,
        2.0771381716642963
      ],
      "enErr": 5.1236792586450974e-14,
      "horErr": 1.3713205918031157e-13,
      "eRise": 0,
      "g3": 2.0369345099524594e-10,
      "samples": [
        {
          "s": 4,
          "b": 53.60747790164775,
          "v": 0.9998259968783371,
          "S": 1.5521411308367765,
          "logCoeff": [
            0.0010435646371418222,
            0.005217823185709112,
            0.016697034194269156
          ],
          "relative": [
            -0.9993040480674403,
            0.997217160968195,
            -0.1302155443425781
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 8,
          "b": 2979.958154829444,
          "v": 0.9999999436946877,
          "S": 1.570460751606692,
          "logCoeff": [
            3.3783207017184466e-7,
            0.0000016891603508592235,
            0.0000054053131227495146
          ],
          "relative": [
            -0.9999997747786814,
            0.9999990991158595,
            -0.0023490243608047805
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 12,
          "b": 162753.7914220832,
          "v": 0.9999999999811662,
          "S": 1.5707901825448356,
          "logCoeff": [
            1.1325542804632656e-10,
            5.662771402316328e-10,
            1.812086848741225e-9
          ],
          "relative": [
            -0.9999999999245794,
            0.9999999996993761,
            -0.000043009954096215805
          ],
          "zero": [
            1,
            2,
            3
          ]
        }
      ]
    },
    {
      "gamma": 4,
      "step": 0.002,
      "init": [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      "ks": [
        4,
        21,
        69
      ],
      "zero": [
        1,
        2,
        3
      ],
      "last": [
        0.8626496182659289,
        1.8863709892679583,
        1.5857096593158464
      ],
      "enErr": 7.620570841027074e-13,
      "horErr": 1.4013235016818726e-12,
      "eRise": 0,
      "g3": 0,
      "samples": [
        {
          "s": 4,
          "b": 44.19401917401826,
          "v": 0.8164918512115118,
          "S": 1.2797706931422643,
          "logCoeff": [
            0.0000681619635335889,
            0.0003578503085513417,
            0.0011757938709544085
          ],
          "relative": [
            -1.4755868305267974,
            1.6426759225888434,
            -0.12513711433184677
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 8,
          "b": 2433.5566926982233,
          "v": 0.8164965808999423,
          "S": 1.2825430288588207,
          "logCoeff": [
            4.161720724165125e-10,
            2.1849033801866905e-9,
            7.178968249184841e-9
          ],
          "relative": [
            -1.4995570423192852,
            1.6866879105573496,
            -0.0022727606560048745
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 12.000000000000002,
          "b": 132888.34541165613,
          "v": 0.8164965809282627,
          "S": 1.2825498133077102,
          "logCoeff": [
            2.5567469694388893e-15,
            1.3422921589554166e-14,
            4.410388522282084e-14
          ],
          "relative": [
            -1.4999918882121,
            1.6874851284332975,
            -0.000041631780728882234
          ],
          "zero": [
            1,
            2,
            3
          ]
        }
      ]
    },
    {
      "gamma": 4,
      "step": 0.001,
      "init": [
        1,
        0,
        1,
        0,
        1,
        0
      ],
      "ks": [
        4,
        21,
        69
      ],
      "zero": [
        1,
        2,
        3
      ],
      "last": [
        0.8626496182659289,
        1.8863709892679577,
        1.5857096593158464
      ],
      "enErr": 4.8905324234738146e-14,
      "horErr": 8.970602038971265e-14,
      "eRise": 0,
      "g3": 0,
      "samples": [
        {
          "s": 4,
          "b": 44.19401917399428,
          "v": 0.8164918512110076,
          "S": 1.279770693141636,
          "logCoeff": [
            0.00006816196353377383,
            0.0003578503085523126,
            0.0011757938709575984
          ],
          "relative": [
            -1.4755868305252773,
            1.6426759225679683,
            -0.1251371040670768
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 8,
          "b": 2433.5566926966976,
          "v": 0.8164965808994334,
          "S": 1.2825430288581947,
          "logCoeff": [
            4.16172072417817e-10,
            2.1849033801935395e-9,
            7.178968249207344e-9
          ],
          "relative": [
            -1.4995570423175768,
            1.6866879105130996,
            -0.0022727499807066727
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 12,
          "b": 132888.3454115718,
          "v": 0.8164965809277476,
          "S": 1.282549813307094,
          "logCoeff": [
            2.5567469694469937e-15,
            1.3422921589596716e-14,
            4.410388522296064e-14
          ],
          "relative": [
            -1.4999918882104146,
            1.687485128388635,
            -0.00004162109801491287
          ],
          "zero": [
            1,
            2,
            3
          ]
        }
      ]
    },
    {
      "gamma": 1.8998891138471663,
      "step": 0.002,
      "init": [
        0.777297698892653,
        -0.07561476109549403,
        -0.1880765315145254,
        0.3835167302750051,
        -0.342403051443398,
        0.03293212363496423
      ],
      "ks": [
        1.8998891138471663,
        8.399334683082998,
        24.897671390790492
      ],
      "zero": [
        1,
        2,
        4
      ],
      "last": [
        1.194600444242912,
        2.5751244974458816,
        2070.441457093849
      ],
      "enErr": 1.0875744749228033e-12,
      "horErr": 9.580114479490476e-13,
      "eRise": 0,
      "g3": 0,
      "samples": [
        {
          "s": 4,
          "b": 76.8015843681423,
          "v": 1.4757389252984197,
          "S": 2.1296325097722315,
          "logCoeff": [
            0.018606444667490767,
            0.08225835649326835,
            0.24383378045892481
          ],
          "relative": [
            -0.3848764747307576,
            -0.08308827694321981,
            0.05406016303957156
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 8,
          "b": 4435.552339117158,
          "v": 1.4904142445952528,
          "S": 2.3076664691341664,
          "logCoeff": [
            0.000448130577984613,
            0.0019811675738245107,
            0.005872662667261037
          ],
          "relative": [
            -0.3512449633545371,
            -0.06104081979742304,
            -0.0004712054526358119
          ],
          "zero": [
            1,
            2,
            4
          ]
        },
        {
          "s": 12.000000000000002,
          "b": 242621.28943072836,
          "v": 1.4907931959544491,
          "S": 2.336119256405036,
          "logCoeff": [
            0.00001219252819000487,
            0.00005390268524324689,
            0.00015978067250619065
          ],
          "relative": [
            -0.34979222415772443,
            -0.060153767506696834,
            -0.0015151892760861304
          ],
          "zero": [
            1,
            2,
            4
          ]
        }
      ]
    },
    {
      "gamma": 1.8998891138471663,
      "step": 0.001,
      "init": [
        0.777297698892653,
        -0.07561476109549403,
        -0.1880765315145254,
        0.3835167302750051,
        -0.342403051443398,
        0.03293212363496423
      ],
      "ks": [
        1.8998891138471663,
        8.399334683082998,
        24.897671390790492
      ],
      "zero": [
        1,
        2,
        4
      ],
      "last": [
        1.194600444242912,
        2.5751244974458816,
        2070.441457093849
      ],
      "enErr": 6.861178292183467e-14,
      "horErr": 6.939934737992814e-14,
      "eRise": 0,
      "g3": 0,
      "samples": [
        {
          "s": 4,
          "b": 76.80158436810905,
          "v": 1.475738925297725,
          "S": 2.129632509771744,
          "logCoeff": [
            0.01860644466751413,
            0.08225835649337163,
            0.24383378045923096
          ],
          "relative": [
            -0.3848764747302376,
            -0.08308827693987988,
            0.05406016293968911
          ],
          "zero": [
            1,
            2,
            3
          ]
        },
        {
          "s": 8,
          "b": 4435.552339115091,
          "v": 1.490414244594564,
          "S": 2.3076664691337463,
          "logCoeff": [
            0.00044813057798521864,
            0.0019811675738271883,
            0.005872662667268974
          ],
          "relative": [
            -0.35124496335403294,
            -0.06104081979404265,
            -0.000471205529606587
          ],
          "zero": [
            1,
            2,
            4
          ]
        },
        {
          "s": 12,
          "b": 242621.28943061634,
          "v": 1.4907931959537697,
          "S": 2.336119256404623,
          "logCoeff": [
            0.000012192528190021151,
            0.00005390268524331887,
            0.000159780672506404
          ],
          "relative": [
            -0.3497922241572223,
            -0.06015376750334208,
            -0.0015151893508747237
          ],
          "zero": [
            1,
            2,
            4
          ]
        }
      ]
    }
  ],
  "randomGamma": 1.8998891138471663,
  "randomInit": [
    0.777297698892653,
    -0.07561476109549403,
    -0.1880765315145254,
    0.3835167302750051,
    -0.342403051443398,
    0.03293212363496423
  ],
  "maxRefinement": 1.0682713969364021e-8,
  "maxEnergy": 4.40003589119442e-12,
  "maxHorizon": 1.4013235016818726e-12,
  "maxRise": 0,
  "maxGamma3": 3.2576731191086283e-9
}
```

Manager: independently audit characteristic center-edge equality and the fixed-mode nonoscillation proof; compare with AS87/C107 constant-speed assumptions. This is finite-energy pressure-driven expansion, not a second port-density or contact sweep. Do not repeat generic wave tests; next test a finite-energy mechanism where the physical propagation speed is maintained by independent reversible energy redistribution, and measure actual phase coherence. Board read, not edited to avoid concurrent overwrite.
