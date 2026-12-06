# PCT102 — direct microcanonical preparation and integrable contact timing null
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated equilibrium sampler and integrable timing formula; finite simulations only for coupled dynamics. No RH result; no notification recommended. Manager handoff: PCT101 (e1d668942975830cf5b4e2a1d73bbed325bc1489) verified via fetch; AGENTS, openings of state/log/protocol/continuity, BOARD and owned lane file inspected. Auxiliary archive search incomplete, no earlier notes altered, no gates/schedules changed. This is a direct continuation of PCT101, not an abstract RH reformulation.

Physical hypothesis: if the non-memoryless waiting times from PCT101 represent a distinctive autonomous interaction, they should persist after equilibrium preparation and differ from deterministic uncoupled local motion. Compare reciprocal ring model H=sum[p_i²/2+v_i²/2+B_i(x_i²−1)²+(1+a tanh x_i)(q_{i+1}−q_i)²/2] with a=.8 and a=0. All unit masses, dimensionless units, investigator-selected coefficients and e=.6,1.2, N=32. Random and shuffled quadratic-quantile barrier controls normalized to mean one; no prime, zeta or RH inputs. This is not a fundamental parameter-free model.

Exact equilibrium preparation: reduce translation and total wave momentum to zero. From PCT101 the marginal x density on V=sum B_i(x_i²−1)²<E is proportional to (E−V)^h (prod k_i)^(-1/2)(sum 1/k_i/N)^(-1/2), h=(3N−4)/2. Independently propose each x_i from exp(−β B_i(x_i²−1)²)/sqrt(k_i), truncated to |x_i|≤sqrt(1+sqrt(E/B_i)). Use uniform rejection with envelope 1/sqrt(1−a). Global rejection factor is exp[h log(E−V)+βV−M] sqrt[N/((1+a) sum 1/k_i)], where β=(2N−1)/E, M=max over 0≤V<E of h log(E−V)+βV at V=E−h/β. Both factors ≤1. β is only an importance proposal, not a physical temperature. Accepted x samples are independent in the ideal iid RNG limit. Draw projected Gaussian p with sum p=0, unconstrained v, and d from independent N(0,1/k_i) conditioned on sum d=0 via subtracting (sum d)/(k_i sum 1/k_i). Rescale p,v,d jointly by sqrt((E−V)/Q), Q their quadratic energy. This gives the uniform energy shell in whitened coordinates; reconstruct q via strains and set its mean to zero. Exact microcanonical measure conditional on the stated constraints, modulo pseudorandomness and floating arithmetic. This avoids assuming ergodicity or equilibrating from wave-only initial energy.

Integrable timing null: at a=0 each contact has conserved ε=v²/2+B(x²−1)². If ε<B it cannot cross x=0. If ε>B, write r=sqrt(ε/B), A²=1+r. Its half-period equals sqrt(2/B) times integral from 0 to π/2 of [A² sin²θ+r−1]^(-1/2) dθ, obtained by x=A sinθ in the travel-time integral. For symmetric hysteresis thresholds ±0.5, consecutive opposite entries are exactly half a period apart for an above-barrier orbit. Thus stationary nonexponential survival can arise in wholly uncoupled deterministic contacts, without collective wave effects. Each orbit has constant interval, not exponential activation; its event-weighted mixture across materials and energies is not a universal waiting-time law. The half-period diverges only logarithmically as ε↓B and scales as B^(-1/2) times a function of ε/B. This familiar separatrix physics is a null, not an arithmetic spectrum. Control survival computed from individual initial ε with no fit; compare earlier-window exposure-fitted exponential by state and barrier tertile, held-out common cohort t in [T/2,T−40] for all horizons (2,5,10,20,40), with right censor handled by complete horizon. Unknown initial hysteresis state inside thresholds is not counted as a switch; training exposure starts only after a known first entry. Event-correlated data; no independent-event p-values. A=0 numerical interval check excludes near-threshold ε−B≤.02 and tracks forbidden crossings below B−1e−5.

Executed 72 primary runs (six independent seeds per group), four timestep refinements, T=240, dt=.02/.01/.005, velocity Verlet in V8. Conservation assertions executed. No laboratory, independent CI replay or long-time trajectory convergence. Finite seeds and chosen architecture; exact ensemble formula does not guarantee every finite trajectory samples ensemble, so compare aggregate windows, not claim ergodicity. No stationary power-law tail or log-prime spectrum established; assess summary below. Exponential fit is only a deliberately simple memoryless null and its failure is not evidence of an RH law. Do not promote this to a fundamental discovery. Next: retire simple barrier-switch survival as arithmetic selector; seek genuinely discriminating autonomous spectrum in a different architecture (e.g. conserved-charge soliton scattering, after duplication check), with generic controls and direct frequency measurements.

## Summary (executed)
```json
{
  "groups": [
    {
      "kind": "uniform",
      "e": 0.6,
      "a": 0.8,
      "initial": {
        "pos": 0.359375,
        "pred": 0.34917900484298975,
        "geo": 0.4907311945646862
      },
      "windows": [
        {
          "pos": 0.3655024509803922,
          "pred": 0.34519607432852545,
          "geo": 0.5046153490383611
        },
        {
          "pos": 0.35425275482093666,
          "pred": 0.34525170343790346,
          "geo": 0.5258167193280318
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 112,
          "obs": 1,
          "exp": 0.7408114273307252,
          "exact": null
        },
        {
          "h": 5,
          "n": 112,
          "obs": 0.26785714285714285,
          "exp": 0.49124070822448335,
          "exact": null
        },
        {
          "h": 10,
          "n": 112,
          "obs": 0.1875,
          "exp": 0.26792335759116803,
          "exact": null
        },
        {
          "h": 20,
          "n": 112,
          "obs": 0.16071428571428573,
          "exp": 0.09492976400743558,
          "exact": null
        },
        {
          "h": 40,
          "n": 112,
          "obs": 0.09821428571428571,
          "exp": 0.01604771481385119,
          "exact": null
        }
      ]
    },
    {
      "kind": "uniform",
      "e": 0.6,
      "a": 0,
      "initial": {
        "pos": 0.484375,
        "pred": 0.5,
        "geo": 0.5255333319761549
      },
      "windows": [
        {
          "pos": 0.4789915966386555,
          "pred": 0.5,
          "geo": 0.5255417128630131
        },
        {
          "pos": 0.47886535812672176,
          "pred": 0.5,
          "geo": 0.5255438624386692
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 278,
          "obs": 1,
          "exp": 0.5004693641698611,
          "exact": 1
        },
        {
          "h": 5,
          "n": 278,
          "obs": 0,
          "exp": 0.1793093879640666,
          "exact": 0
        },
        {
          "h": 10,
          "n": 278,
          "obs": 0,
          "exp": 0.0336047508973496,
          "exact": 0
        },
        {
          "h": 20,
          "n": 278,
          "obs": 0,
          "exp": 0.0013826992928166447,
          "exact": 0
        },
        {
          "h": 40,
          "n": 278,
          "obs": 0,
          "exp": 0.000004166943995376438,
          "exact": 0
        }
      ]
    },
    {
      "kind": "uniform",
      "e": 1.2,
      "a": 0.8,
      "initial": {
        "pos": 0.328125,
        "pred": 0.3635622570850329,
        "geo": 0.5167696796537328
      },
      "windows": [
        {
          "pos": 0.3328081232492997,
          "pred": 0.3558908167760398,
          "geo": 0.512159828904162
        },
        {
          "pos": 0.33600206611570255,
          "pred": 0.35660116741874087,
          "geo": 0.5287196392173052
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 1070,
          "obs": 0.8411214953271028,
          "exp": 0.7200160154979307,
          "exact": null
        },
        {
          "h": 5,
          "n": 1070,
          "obs": 0.14766355140186915,
          "exp": 0.45089527107955735,
          "exact": null
        },
        {
          "h": 10,
          "n": 1070,
          "obs": 0.09158878504672897,
          "exp": 0.21969970953353046,
          "exact": null
        },
        {
          "h": 20,
          "n": 1070,
          "obs": 0.06074766355140187,
          "exp": 0.0631877580335639,
          "exact": null
        },
        {
          "h": 40,
          "n": 1070,
          "obs": 0.041121495327102804,
          "exp": 0.00876818361978526,
          "exact": null
        }
      ]
    },
    {
      "kind": "uniform",
      "e": 1.2,
      "a": 0,
      "initial": {
        "pos": 0.4895833333333333,
        "pred": 0.5,
        "geo": 0.5304034228099772
      },
      "windows": [
        {
          "pos": 0.4990808823529412,
          "pred": 0.5,
          "geo": 0.5304168895597323
        },
        {
          "pos": 0.49918216253443526,
          "pred": 0.5,
          "geo": 0.5304179404722954
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 1296,
          "obs": 0.8904320987654321,
          "exp": 0.4647872114862757,
          "exact": 0.8935185185185185
        },
        {
          "h": 5,
          "n": 1296,
          "obs": 0,
          "exp": 0.14792533351384463,
          "exact": 0
        },
        {
          "h": 10,
          "n": 1296,
          "obs": 0,
          "exp": 0.02218556608045809,
          "exact": 0
        },
        {
          "h": 20,
          "n": 1296,
          "obs": 0,
          "exp": 0.0005166517389016565,
          "exact": 0
        },
        {
          "h": 40,
          "n": 1296,
          "obs": 0,
          "exp": 3.0856930801415476e-7,
          "exact": 0
        }
      ]
    },
    {
      "kind": "random",
      "e": 0.6,
      "a": 0.8,
      "initial": {
        "pos": 0.34375,
        "pred": 0.3505454742702439,
        "geo": 0.49263025355558954
      },
      "windows": [
        {
          "pos": 0.3521971288515406,
          "pred": 0.3465189589006248,
          "geo": 0.508699366459146
        },
        {
          "pos": 0.3573088842975207,
          "pred": 0.34633854618477516,
          "geo": 0.5073108168896374
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 239,
          "obs": 1,
          "exp": 0.7575937766410106,
          "exact": null
        },
        {
          "h": 5,
          "n": 239,
          "obs": 0.2217573221757322,
          "exp": 0.511464987572345,
          "exact": null
        },
        {
          "h": 10,
          "n": 239,
          "obs": 0.14644351464435146,
          "exp": 0.2816747386248452,
          "exact": null
        },
        {
          "h": 20,
          "n": 239,
          "obs": 0.10460251046025104,
          "exp": 0.10230989274992239,
          "exact": null
        },
        {
          "h": 40,
          "n": 239,
          "obs": 0.07531380753138076,
          "exp": 0.021294970367193924,
          "exact": null
        }
      ]
    },
    {
      "kind": "random",
      "e": 0.6,
      "a": 0,
      "initial": {
        "pos": 0.4947916666666667,
        "pred": 0.5,
        "geo": 0.5248276504125732
      },
      "windows": [
        {
          "pos": 0.49715511204481794,
          "pred": 0.5,
          "geo": 0.5248088347699774
        },
        {
          "pos": 0.4976325757575757,
          "pred": 0.5,
          "geo": 0.5248088507474905
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 395,
          "obs": 1,
          "exp": 0.5203043072407911,
          "exact": 1
        },
        {
          "h": 5,
          "n": 395,
          "obs": 0,
          "exp": 0.19947405651580977,
          "exact": 0
        },
        {
          "h": 10,
          "n": 395,
          "obs": 0,
          "exp": 0.04245335275615787,
          "exact": 0
        },
        {
          "h": 20,
          "n": 395,
          "obs": 0,
          "exp": 0.0022237015894478788,
          "exact": 0
        },
        {
          "h": 40,
          "n": 395,
          "obs": 0,
          "exp": 0.00000841432111978921,
          "exact": 0
        }
      ]
    },
    {
      "kind": "random",
      "e": 1.2,
      "a": 0.8,
      "initial": {
        "pos": 0.3645833333333333,
        "pred": 0.3591667274071915,
        "geo": 0.5071498872583694
      },
      "windows": [
        {
          "pos": 0.364889705882353,
          "pred": 0.3568337251373948,
          "geo": 0.5117478147753313
        },
        {
          "pos": 0.34861398071625344,
          "pred": 0.3550483435540433,
          "geo": 0.49493699874797253
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 1050,
          "obs": 0.9114285714285715,
          "exp": 0.7193235814776778,
          "exact": null
        },
        {
          "h": 5,
          "n": 1050,
          "obs": 0.18761904761904763,
          "exp": 0.45944775849704234,
          "exact": null
        },
        {
          "h": 10,
          "n": 1050,
          "obs": 0.1219047619047619,
          "exp": 0.23859164441208522,
          "exact": null
        },
        {
          "h": 20,
          "n": 1050,
          "obs": 0.07047619047619047,
          "exp": 0.0792872408768903,
          "exact": null
        },
        {
          "h": 40,
          "n": 1050,
          "obs": 0.04285714285714286,
          "exp": 0.012731219470893677,
          "exact": null
        }
      ]
    },
    {
      "kind": "random",
      "e": 1.2,
      "a": 0,
      "initial": {
        "pos": 0.515625,
        "pred": 0.5,
        "geo": 0.4934135425613943
      },
      "windows": [
        {
          "pos": 0.5464810924369748,
          "pred": 0.5,
          "geo": 0.4934099039107142
        },
        {
          "pos": 0.5467028236914601,
          "pred": 0.5,
          "geo": 0.49341103865793867
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 1185,
          "obs": 0.8489451476793249,
          "exp": 0.4822911706598536,
          "exact": 0.8548523206751055
        },
        {
          "h": 5,
          "n": 1185,
          "obs": 0.020253164556962026,
          "exp": 0.17035319764395654,
          "exact": 0.020253164556962026
        },
        {
          "h": 10,
          "n": 1185,
          "obs": 0,
          "exp": 0.03406051600336038,
          "exact": 0
        },
        {
          "h": 20,
          "n": 1185,
          "obs": 0,
          "exp": 0.0019467475809144892,
          "exact": 0
        },
        {
          "h": 40,
          "n": 1185,
          "obs": 0,
          "exp": 0.000016180114575770842,
          "exact": 0
        }
      ]
    },
    {
      "kind": "power",
      "e": 0.6,
      "a": 0.8,
      "initial": {
        "pos": 0.2916666666666667,
        "pred": 0.34864166544979386,
        "geo": 0.5124531637411353
      },
      "windows": [
        {
          "pos": 0.30396533613445376,
          "pred": 0.34682299843281994,
          "geo": 0.49499914714147747
        },
        {
          "pos": 0.30453684573002754,
          "pred": 0.3467759904974071,
          "geo": 0.5023169180038947
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 360,
          "obs": 1,
          "exp": 0.7366091003297465,
          "exact": null
        },
        {
          "h": 5,
          "n": 360,
          "obs": 0.18333333333333332,
          "exp": 0.48552265332531663,
          "exact": null
        },
        {
          "h": 10,
          "n": 360,
          "obs": 0.11666666666666667,
          "exp": 0.26604004937945513,
          "exact": null
        },
        {
          "h": 20,
          "n": 360,
          "obs": 0.08611111111111111,
          "exp": 0.10215905967454282,
          "exact": null
        },
        {
          "h": 40,
          "n": 360,
          "obs": 0.058333333333333334,
          "exp": 0.028007550529822012,
          "exact": null
        }
      ]
    },
    {
      "kind": "power",
      "e": 0.6,
      "a": 0,
      "initial": {
        "pos": 0.421875,
        "pred": 0.5,
        "geo": 0.5141035140610076
      },
      "windows": [
        {
          "pos": 0.4162289915966387,
          "pred": 0.5,
          "geo": 0.5141126617228234
        },
        {
          "pos": 0.4162792699724518,
          "pred": 0.5,
          "geo": 0.5141122319927809
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 498,
          "obs": 1,
          "exp": 0.5376628137521225,
          "exact": 1
        },
        {
          "h": 5,
          "n": 498,
          "obs": 0.05622489959839357,
          "exp": 0.21489854884531864,
          "exact": 0.05622489959839357
        },
        {
          "h": 10,
          "n": 498,
          "obs": 0,
          "exp": 0.048080120714660224,
          "exact": 0
        },
        {
          "h": 20,
          "n": 498,
          "obs": 0,
          "exp": 0.002628312328464351,
          "exact": 0
        },
        {
          "h": 40,
          "n": 498,
          "obs": 0,
          "exp": 0.00000974496430142498,
          "exact": 0
        }
      ]
    },
    {
      "kind": "power",
      "e": 1.2,
      "a": 0.8,
      "initial": {
        "pos": 0.328125,
        "pred": 0.36261564787913136,
        "geo": 0.512049710704713
      },
      "windows": [
        {
          "pos": 0.3426120448179271,
          "pred": 0.35607775732935015,
          "geo": 0.5047963493283744
        },
        {
          "pos": 0.3378529614325069,
          "pred": 0.35528109123003665,
          "geo": 0.5007465959304209
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 1177,
          "obs": 0.8691588785046729,
          "exp": 0.7178789188394986,
          "exact": null
        },
        {
          "h": 5,
          "n": 1177,
          "obs": 0.1546304163126593,
          "exp": 0.45740575725725297,
          "exact": null
        },
        {
          "h": 10,
          "n": 1177,
          "obs": 0.0951571792693288,
          "exp": 0.23484683298375122,
          "exact": null
        },
        {
          "h": 20,
          "n": 1177,
          "obs": 0.056074766355140186,
          "exp": 0.07616183236087386,
          "exact": null
        },
        {
          "h": 40,
          "n": 1177,
          "obs": 0.03653355989804588,
          "exp": 0.0142743609463289,
          "exact": null
        }
      ]
    },
    {
      "kind": "power",
      "e": 1.2,
      "a": 0,
      "initial": {
        "pos": 0.40625,
        "pred": 0.5,
        "geo": 0.5022847776480497
      },
      "windows": [
        {
          "pos": 0.44712885154061627,
          "pred": 0.5,
          "geo": 0.5023101257300188
        },
        {
          "pos": 0.44929407713498626,
          "pred": 0.5,
          "geo": 0.5023092891866102
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 1357,
          "obs": 0.8658806190125277,
          "exp": 0.5011095380939168,
          "exact": 0.8658806190125277
        },
        {
          "h": 5,
          "n": 1357,
          "obs": 0.0655858511422255,
          "exp": 0.186069433448252,
          "exact": 0.0655858511422255
        },
        {
          "h": 10,
          "n": 1357,
          "obs": 0,
          "exp": 0.039123055140118976,
          "exact": 0
        },
        {
          "h": 20,
          "n": 1357,
          "obs": 0,
          "exp": 0.0021181343147775524,
          "exact": 0
        },
        {
          "h": 40,
          "n": 1357,
          "obs": 0,
          "exp": 0.000008826737499569574,
          "exact": 0
        }
      ]
    }
  ],
  "refinements": [
    {
      "a": 0.8,
      "dt": 0.02,
      "maxErr": 0.00018718080869691475,
      "maxIntervalErr": 0,
      "periodChecks": 0
    },
    {
      "a": 0,
      "dt": 0.02,
      "maxErr": 0.00015165934555268676,
      "maxIntervalErr": 0.01620992091505835,
      "periodChecks": 728
    },
    {
      "a": 0.8,
      "dt": 0.01,
      "maxErr": 0.00004881611154842573,
      "maxIntervalErr": 0,
      "periodChecks": 0
    },
    {
      "a": 0.8,
      "dt": 0.005,
      "maxErr": 0.000009965105555361417,
      "maxIntervalErr": 0,
      "periodChecks": 0
    },
    {
      "a": 0,
      "dt": 0.01,
      "maxErr": 0.00003992315742088841,
      "maxIntervalErr": 0.010102189374635806,
      "periodChecks": 728
    },
    {
      "a": 0,
      "dt": 0.005,
      "maxErr": 0.000010143069983370445,
      "maxIntervalErr": 0.004897810625364762,
      "periodChecks": 728
    }
  ],
  "maxErr": 0.0003263472126482,
  "maxInit": 5.551115123125783e-16,
  "maxP": 1.5970558209232877e-13,
  "maxAttempts": 9,
  "periodChecks": 15439,
  "maxIntervalErr": 0.02553706349231044
}
```
## Reproduce (JavaScript; no external dependencies)
```javascript
const experiment = function(){
  const rows=[];
  function run({N=32,e=.6,seed=1,kind="uniform",a=.8,dt=.02,T=240}){
    let z=seed>>>0; const rnd=()=>{z=(Math.imul(1664525,z)+1013904223)>>>0;return(z+.5)/4294967296};
    const norm=()=>Math.sqrt(-2*Math.log(rnd()))*Math.cos(2*Math.PI*rnd());
    const arr=()=>new Float64Array(N),q=arr(),p=arr(),x=arr(),v=arr(),B=arr(),f=arr(),g=arr(),k=arr(),d=arr();
    const E=N*e,h=(3*N-4)/2,beta=(2*N-1)/E,vm=E-h/beta;
    const logmax=h*Math.log(E-vm)+beta*vm;
    for(let i=0;i<N;i++)B[i]=kind==="uniform"?1:kind==="power"?.35+1.3*((i+.5)/N)**2:.35+1.3*rnd();
    const avg=B.reduce((s,b)=>s+b,0)/N;for(let i=0;i<N;i++)B[i]/=avg;
    if(kind==="power")for(let i=N-1;i>0;i--){let j=Math.floor(rnd()*(i+1));[B[i],B[j]]=[B[j],B[i]]}
    let attempts=0,V,S;
    while(true){
      if(++attempts>100000)throw Error("sample rejection");
      V=0;S=0;
      for(let i=0;i<N;i++){
        const R=Math.sqrt(1+Math.sqrt(E/B[i]));
        while(true){
          let xx=(2*rnd()-1)*R,bb=B[i]*(xx*xx-1)**2,kk=1+a*Math.tanh(xx);
          if(rnd()<Math.exp(-beta*bb)*Math.sqrt((1-a)/kk)){x[i]=xx;k[i]=kk;V+=bb;S+=1/kk;break;}
        }
      }
      if(V>=E)continue;
      const logacc=h*Math.log(E-V)+beta*V-logmax+.5*Math.log(N/(S*(1+a)));
      if(logacc>1e-10)throw Error("rejection envelope");
      if(Math.log(rnd())<logacc)break;
    }
    for(let i=0;i<N;i++){p[i]=norm();v[i]=norm();d[i]=norm()/Math.sqrt(k[i]);}
    let pm=p.reduce((s,b)=>s+b,0)/N,ds=d.reduce((s,b)=>s+b,0)/S,Q=0;
    for(let i=0;i<N;i++){p[i]-=pm;d[i]-=ds/k[i];Q+=(p[i]*p[i]+v[i]*v[i]+k[i]*d[i]*d[i])/2;}
    const c=Math.sqrt((E-V)/Q);
    for(let i=0;i<N;i++){p[i]*=c;v[i]*=c;d[i]*=c;if(i>0)q[i]=q[i-1]+d[i-1];}
    const qmean=q.reduce((s,b)=>s+b,0)/N;for(let i=0;i<N;i++)q[i]-=qmean;
    const eps=Array.from(x,(xx,i)=>v[i]*v[i]/2+B[i]*(xx*xx-1)**2);
    const period=eps.map((en,i)=>{
      if(a!==0||en<=B[i])return null;
      const r=Math.sqrt(en/B[i]),A2=1+r,M=4096;let s=0;
      for(let j=0;j<M;j++){let th=(j+.5)*Math.PI/(2*M);s+=1/Math.sqrt(A2*Math.sin(th)**2+r-1);}
      return Math.sqrt(2/B[i])*s*Math.PI/(2*M);
    });
    const events=Array.from({length:N},()=>[]),st=new Int8Array(N);
    for(let i=0;i<N;i++)st[i]=x[i]>.5?1:x[i]<-.5?-1:0;
    function calc(force){let w=0,geo=0;if(force){f.fill(0);g.fill(0)}
      for(let i=0;i<N;i++){let j=(i+1)%N,dd=q[j]-q[i],t=Math.tanh(x[i]),kk=1+a*t,xx=x[i]*x[i]-1;k[i]=kk;
        w+=(p[i]*p[i]+kk*dd*dd)/2;geo+=v[i]*v[i]/2+B[i]*xx*xx;
        if(force){f[i]+=kk*dd;f[j]-=kk*dd;g[i]=-4*B[i]*x[i]*xx-a*(1-t*t)*dd*dd/2;}}
      return [w,geo];}
    const W=Array.from({length:2},()=>({samples:0,pos:0,pred:0,geo:0}));
    function obs(u){const [w,geo]=calc(false),S=k.reduce((s,b)=>s+1/b,0);u.samples++;u.geo+=geo/E;
      for(let i=0;i<N;i++){const kp=1+a*Math.abs(Math.tanh(x[i])),km=2-kp,s=S-1/k[i],r=Math.sqrt((1+km*s)/(1+kp*s));u.pos+=(x[i]>0?1:0)/N;u.pred+=r/(1+r)/N;}return w+geo;}
    const first={samples:0,pos:0,pred:0,geo:0};let initErr=Math.abs(obs(first)-E)/E,maxErr=initErr,maxP=0,maxIntervalErr=0,periodChecks=0,periodViolations=0;
    if(initErr>1e-12)throw Error("initial shell");
    calc(true);
    for(let n=1;n<=Math.round(T/dt);n++){
      for(let i=0;i<N;i++){p[i]+=dt*f[i]/2;q[i]+=dt*p[i];v[i]+=dt*g[i]/2;x[i]+=dt*v[i];}
      calc(true);
      const t=n*dt;
      for(let i=0;i<N;i++){
        p[i]+=dt*f[i]/2;v[i]+=dt*g[i]/2;
        const ns=x[i]>.5?1:x[i]<-.5?-1:0;
        if(ns&&ns!==st[i]){
          if(st[i]!==0){let es=events[i];if(a===0&&period[i]===null&&eps[i]<B[i]-1e-5)periodViolations++;
            if(a===0&&es.length&&period[i]!==null&&eps[i]-B[i]>0.02){maxIntervalErr=Math.max(maxIntervalErr,Math.abs(t-es[es.length-1][0]-period[i]));periodChecks++;}
            es.push([t,ns]);}
          st[i]=ns;
        }
      }
      if(n%Math.round(1/dt)===0){const en=obs(W[t<T/2?0:1]);maxErr=Math.max(maxErr,Math.abs(en-E)/E);maxP=Math.max(maxP,Math.abs(p.reduce((s,b)=>s+b,0)));}
    }
    for(const u of W)for(const k of ["pos","pred","geo"])u[k]/=u.samples;
    const bins=kind==="uniform"?1:3,order=Array.from({length:N},(_,i)=>i).sort((i,j)=>B[i]-B[j]),groups=new Int32Array(N);
    order.forEach((i,j)=>groups[i]=Math.floor(j*bins/N));
    const rates=Array.from({length:2*bins},()=>({exposure:0,exits:0})),cut=T/2;
    for(let i=0;i<N;i++){const es=events[i];for(let j=0;j<es.length&&es[j][0]<cut;j++){
      const [t,s]=es[j],next=j+1<es.length?es[j+1][0]:T,r=rates[2*groups[i]+(s===1?1:0)];
      r.exposure+=Math.min(next,cut)-t;if(next<=cut)r.exits++;
    }}
    const global=rates.reduce((s,r)=>({exits:s.exits+r.exits,exposure:s.exposure+r.exposure}),{exits:0,exposure:0});
    const H=[2,5,10,20,40],survival=H.map(h=>({h,n:0,obs:0,exp:0,exact:0,exactN:0}));
    for(let i=0;i<N;i++){const es=events[i];for(let j=0;j<es.length;j++){const [t,s]=es[j];if(t<cut||t>T-40)continue;
      const next=j+1<es.length?es[j+1][0]:Infinity,r=rates[2*groups[i]+(s===1?1:0)],lambda=r.exposure?r.exits/r.exposure:global.exposure?global.exits/global.exposure:0;
      for(const u of survival){u.n++;u.obs+=next-t>u.h?1:0;u.exp+=Math.exp(-lambda*u.h);if(period[i]!==null){u.exactN++;u.exact+=period[i]>u.h?1:0;}}
    }}
    if(maxErr>.004||maxP>1e-9||periodViolations)throw Error("conservation/forbidden event "+JSON.stringify({maxErr,maxP,periodViolations,seed,e,kind,a,dt}));
    return {N,e,seed,kind,a,dt,T,attempts,initErr,maxErr,maxP,first,W,periodChecks,maxIntervalErr,periodViolations,survival};
  }
  for(const kind of ["uniform","random","power"])for(const e of [.6,1.2])for(const a of [.8,0])for(const seed of [101,202,303,404,505,606])rows.push(run({kind,e,a,seed}));
  for(const a of [.8,0])for(const dt of [.01,.005])rows.push(run({kind:"uniform",e:1.2,a,seed:101,dt}));
  const groups=[];
  for(const kind of ["uniform","random","power"])for(const e of [.6,1.2])for(const a of [.8,0]){
    const rr=rows.filter(r=>r.kind===kind&&r.e===e&&r.a===a&&r.dt===.02);
    const windows=[0,1].map(w=>Object.fromEntries(["pos","pred","geo"].map(k=>[k,rr.reduce((s,r)=>s+r.W[w][k],0)/rr.length])));
    const initial=Object.fromEntries(["pos","pred","geo"].map(k=>[k,rr.reduce((s,r)=>s+r.first[k],0)/rr.length]));
    const survival=rr[0].survival.map((u,i)=>{let t={h:u.h,n:0,obs:0,exp:0,exact:0,exactN:0};for(const r of rr)for(const k of ["n","obs","exp","exact","exactN"])t[k]+=r.survival[i][k];return {h:t.h,n:t.n,obs:t.n?t.obs/t.n:null,exp:t.n?t.exp/t.n:null,exact:t.exactN?t.exact/t.exactN:null};});
    groups.push({kind,e,a,initial,windows,survival});
  }
  const refinements=rows.filter(r=>r.kind==="uniform"&&r.e===1.2&&r.seed===101).map(r=>({a:r.a,dt:r.dt,maxErr:r.maxErr,maxIntervalErr:r.maxIntervalErr,periodChecks:r.periodChecks}));
  return {rows,groups,refinements,maxErr:Math.max(...rows.map(r=>r.maxErr)),maxInit:Math.max(...rows.map(r=>r.initErr)),maxP:Math.max(...rows.map(r=>r.maxP)),maxAttempts:Math.max(...rows.map(r=>r.attempts)),periodChecks:rows.reduce((s,r)=>s+r.periodChecks,0),maxIntervalErr:Math.max(...rows.map(r=>r.maxIntervalErr))};
};
console.log(JSON.stringify(experiment(),null,2));
```
## Full numerical receipt
```json
[{"N":32,"e":0.6,"seed":101,"kind":"uniform","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":0,"maxErr":0.00015105961573817311,"maxP":2.929601006229632e-14,"first":{"samples":1,"pos":0.28125,"pred":0.35133654820460114,"geo":0.4434292539838845},"W":[{"samples":119,"pos":0.241859243697479,"pred":0.34295946769698715,"geo":0.45603989930249705},{"samples":121,"pos":0.2497417355371901,"pred":0.34591829381223754,"geo":0.5598288079328787}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":16,"obs":16,"exp":12.06090911561663,"exact":0,"exactN":0},{"h":5,"n":16,"obs":6,"exp":8.08136561091537,"exact":0,"exactN":0},{"h":10,"n":16,"obs":6,"exp":4.380193287413936,"exact":0,"exactN":0},{"h":20,"n":16,"obs":5,"exp":1.4832522403641342,"exact":0,"exactN":0},{"h":40,"n":16,"obs":3,"exp":0.21255041235747535,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":202,"kind":"uniform","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":3.7007434154171886e-16,"maxErr":0.0001461413966302727,"maxP":4.18554080283684e-14,"first":{"samples":1,"pos":0.3125,"pred":0.34991412377985853,"geo":0.43403563296943615},"W":[{"samples":119,"pos":0.3279936974789916,"pred":0.34330278351308713,"geo":0.471432950978092},{"samples":121,"pos":0.30733471074380164,"pred":0.34407195088095394,"geo":0.5032679023273816}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":18,"obs":18,"exp":12.223059934391967,"exact":0,"exactN":0},{"h":5,"n":18,"obs":4,"exp":7.555796234252194,"exact":0,"exactN":0},{"h":10,"n":18,"obs":3,"exp":4.029644431747113,"exact":0,"exactN":0},{"h":20,"n":18,"obs":3,"exp":1.4385436340082811,"exact":0,"exactN":0},{"h":40,"n":18,"obs":3,"exp":0.20476172208696303,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":303,"kind":"uniform","a":0.8,"dt":0.02,"T":240,"attempts":3,"initErr":1.8503717077085943e-16,"maxErr":0.00016126158947619523,"maxP":3.966271755473372e-14,"first":{"samples":1,"pos":0.28125,"pred":0.35318956326997075,"geo":0.5885816739955617},"W":[{"samples":119,"pos":0.3169642857142857,"pred":0.34704635895863584,"geo":0.5819613788995054},{"samples":121,"pos":0.33290289256198347,"pred":0.34515371598798983,"geo":0.532752978009659}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":17,"obs":17,"exp":13.104456460392388,"exact":0,"exactN":0},{"h":5,"n":17,"obs":3,"exp":8.94551472614566,"exact":0,"exactN":0},{"h":10,"n":17,"obs":2,"exp":4.84185773960658,"exact":0,"exactN":0},{"h":20,"n":17,"obs":2,"exp":1.5311767482853222,"exact":0,"exactN":0},{"h":40,"n":17,"obs":0,"exp":0.18923017443730045,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":404,"kind":"uniform","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0001820020924816109,"maxP":4.518607710224387e-14,"first":{"samples":1,"pos":0.46875,"pred":0.34767205910390675,"geo":0.4585028934719726},"W":[{"samples":119,"pos":0.4272584033613445,"pred":0.34619595277336224,"geo":0.5003872656647301},{"samples":121,"pos":0.41296487603305787,"pred":0.34579270356451336,"geo":0.5317783157673265}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":27,"obs":27,"exp":20.428643092407512,"exact":0,"exactN":0},{"h":5,"n":27,"obs":4,"exp":14.077208452960004,"exact":0,"exactN":0},{"h":10,"n":27,"obs":2,"exp":8.380088720446864,"exact":0,"exactN":0},{"h":20,"n":27,"obs":1,"exp":3.701023119120351,"exact":0,"exactN":0},{"h":40,"n":27,"obs":0,"exp":0.9110144445019364,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":505,"kind":"uniform","a":0.8,"dt":0.02,"T":240,"attempts":4,"initErr":1.8503717077085943e-16,"maxErr":0.00012708408238174912,"maxP":4.8183679268731794e-14,"first":{"samples":1,"pos":0.3125,"pred":0.349838798019688,"geo":0.5526035930511937},"W":[{"samples":119,"pos":0.3545168067226891,"pred":0.34667745834134406,"geo":0.5565758799416042},{"samples":121,"pos":0.3734504132231405,"pred":0.3470014283051177,"geo":0.5607850938783103}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":17,"obs":17,"exp":13.609697494231456,"exact":0,"exactN":0},{"h":5,"n":17,"obs":10,"exp":9.774314047197416,"exact":0,"exactN":0},{"h":10,"n":17,"obs":6,"exp":5.669057565983339,"exact":0,"exactN":0},{"h":20,"n":17,"obs":5,"exp":1.956289138148763,"exact":0,"exactN":0},{"h":40,"n":17,"obs":3,"exp":0.2550405446346828,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":606,"kind":"uniform","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00010502756848570124,"maxP":3.326505737533125e-14,"first":{"samples":1,"pos":0.5,"pred":0.34312293667991334,"geo":0.46723411991606845},"W":[{"samples":119,"pos":0.524422268907563,"pred":0.3449944246877361,"geo":0.46129471944373807},{"samples":121,"pos":0.44912190082644626,"pred":0.3435721280766082,"geo":0.46648721805263443}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":17,"obs":17,"exp":11.544113764001267,"exact":0,"exactN":0},{"h":5,"n":17,"obs":3,"exp":6.584760249671494,"exact":0,"exactN":0},{"h":10,"n":17,"obs":2,"exp":2.7065743050129933,"exact":0,"exactN":0},{"h":20,"n":17,"obs":2,"exp":0.5218486889059321,"exact":0,"exactN":0},{"h":40,"n":17,"obs":2,"exp":0.024746761132974998,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":101,"kind":"uniform","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0001146561108533728,"maxP":3.658184866139891e-14,"first":{"samples":1,"pos":0.46875,"pred":0.5,"geo":0.47688512539524647},"W":[{"samples":119,"pos":0.4682247899159664,"pred":0.5,"geo":0.4769268520294456},{"samples":121,"pos":0.4682334710743802,"pred":0.5,"geo":0.47692892165141454}],"periodChecks":163,"maxIntervalErr":0.016900028887198992,"periodViolations":0,"survival":[{"h":2,"n":55,"obs":55,"exp":27.756352304925368,"exact":55,"exactN":55},{"h":5,"n":55,"obs":0,"exp":9.951373021857219,"exact":0,"exactN":55},{"h":10,"n":55,"obs":0,"exp":1.8008332514399839,"exact":0,"exactN":55},{"h":20,"n":55,"obs":0,"exp":0.05900172919869575,"exact":0,"exactN":55},{"h":40,"n":55,"obs":0,"exp":0.00006345778915802152,"exact":0,"exactN":55}]},{"N":32,"e":0.6,"seed":202,"kind":"uniform","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00010749638184574344,"maxP":8.845701948700935e-14,"first":{"samples":1,"pos":0.4375,"pred":0.5,"geo":0.5491385580161522},"W":[{"samples":119,"pos":0.4380252100840336,"pred":0.5,"geo":0.5491499292838458},{"samples":121,"pos":0.4375,"pred":0.5,"geo":0.5491477054938397}],"periodChecks":125,"maxIntervalErr":0.019551780166902066,"periodViolations":0,"survival":[{"h":2,"n":43,"obs":43,"exp":25.238507898241217,"exact":43,"exactN":43},{"h":5,"n":43,"obs":0,"exp":11.349202602238856,"exact":0,"exactN":43},{"h":10,"n":43,"obs":0,"exp":2.995654495735357,"exact":0,"exactN":43},{"h":20,"n":43,"obs":0,"exp":0.2087530969574228,"exact":0,"exactN":43},{"h":40,"n":43,"obs":0,"exp":0.0010145397398167839,"exact":0,"exactN":43}]},{"N":32,"e":0.6,"seed":303,"kind":"uniform","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":5.551115123125783e-16,"maxErr":0.00018208938687369614,"maxP":5.978550987606468e-14,"first":{"samples":1,"pos":0.40625,"pred":0.5,"geo":0.5063902304858829},"W":[{"samples":119,"pos":0.4051995798319328,"pred":0.5,"geo":0.5063614728359604},{"samples":121,"pos":0.4044421487603306,"pred":0.5,"geo":0.5063651759413571}],"periodChecks":181,"maxIntervalErr":0.016457566210428265,"periodViolations":0,"survival":[{"h":2,"n":61,"obs":61,"exp":28.45276008697039,"exact":61,"exactN":61},{"h":5,"n":61,"obs":0,"exp":9.06407827443707,"exact":0,"exactN":61},{"h":10,"n":61,"obs":0,"exp":1.3469209410379226,"exact":0,"exactN":61},{"h":20,"n":61,"obs":0,"exp":0.029747667137435724,"exact":0,"exactN":61},{"h":40,"n":61,"obs":0,"exp":0.000014520100985623909,"exact":0,"exactN":61}]},{"N":32,"e":0.6,"seed":404,"kind":"uniform","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":3.7007434154171886e-16,"maxErr":0.00017390899408979238,"maxP":2.045585922871851e-14,"first":{"samples":1,"pos":0.625,"pred":0.5,"geo":0.6086253066093124},"W":[{"samples":119,"pos":0.5779936974789915,"pred":0.5,"geo":0.6086731922991842},{"samples":121,"pos":0.5787706611570248,"pred":0.5,"geo":0.6086753836048759}],"periodChecks":256,"maxIntervalErr":0.01963003556546017,"periodViolations":0,"survival":[{"h":2,"n":88,"obs":88,"exp":43.126663495619674,"exact":88,"exactN":88},{"h":5,"n":88,"obs":0,"exp":14.798636654103806,"exact":0,"exactN":88},{"h":10,"n":88,"obs":0,"exp":2.4901803791594728,"exact":0,"exactN":88},{"h":20,"n":88,"obs":0,"exp":0.0706410025028303,"exact":0,"exactN":88},{"h":40,"n":88,"obs":0,"exp":0.00005726714847334372,"exact":0,"exactN":88}]},{"N":32,"e":0.6,"seed":505,"kind":"uniform","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0001425136908524601,"maxP":3.397282455352979e-14,"first":{"samples":1,"pos":0.4375,"pred":0.5,"geo":0.5338062952767307},"W":[{"samples":119,"pos":0.4375,"pred":0.5,"geo":0.5337695944105824},{"samples":121,"pos":0.4375,"pred":0.5,"geo":0.5337760556249068}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":0,"obs":0,"exp":0,"exact":0,"exactN":0},{"h":5,"n":0,"obs":0,"exp":0,"exact":0,"exactN":0},{"h":10,"n":0,"obs":0,"exp":0,"exact":0,"exactN":0},{"h":20,"n":0,"obs":0,"exp":0,"exact":0,"exactN":0},{"h":40,"n":0,"obs":0,"exp":0,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":606,"kind":"uniform","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00014155216186954406,"maxP":2.5868196473766147e-14,"first":{"samples":1,"pos":0.53125,"pred":0.5,"geo":0.4783544760736048},"W":[{"samples":119,"pos":0.5470063025210085,"pred":0.5,"geo":0.47836923631906025},{"samples":121,"pos":0.546745867768595,"pred":0.5,"geo":0.47836993231562075}],"periodChecks":90,"maxIntervalErr":0.013644401564489872,"periodViolations":0,"survival":[{"h":2,"n":31,"obs":31,"exp":14.556199453464737,"exact":31,"exactN":31},{"h":5,"n":31,"obs":0,"exp":4.684719301373564,"exact":0,"exactN":31},{"h":10,"n":31,"obs":0,"exp":0.708531682090453,"exact":0,"exactN":31},{"h":20,"n":31,"obs":0,"exp":0.01624690760664266,"exact":0,"exactN":31},{"h":40,"n":31,"obs":0,"exp":0.000008625652280876369,"exact":0,"exactN":31}]},{"N":32,"e":1.2,"seed":101,"kind":"uniform","a":0.8,"dt":0.02,"T":240,"attempts":2,"initErr":1.8503717077085943e-16,"maxErr":0.00018718080869691475,"maxP":5.280498260873401e-14,"first":{"samples":1,"pos":0.25,"pred":0.3570898182198673,"geo":0.4963680505863332},"W":[{"samples":119,"pos":0.35740546218487396,"pred":0.35498557441444367,"geo":0.49993855485930777},{"samples":121,"pos":0.35795454545454547,"pred":0.35566480019766517,"geo":0.5136559491937187}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":186,"obs":165,"exp":129.6539982207408,"exact":0,"exactN":0},{"h":5,"n":186,"obs":27,"exp":75.55697224641148,"exact":0,"exactN":0},{"h":10,"n":186,"obs":18,"exp":30.829072545321672,"exact":0,"exactN":0},{"h":20,"n":186,"obs":11,"exp":5.199941755502489,"exact":0,"exactN":0},{"h":40,"n":186,"obs":7,"exp":0.1553017194360407,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":202,"kind":"uniform","a":0.8,"dt":0.02,"T":240,"attempts":3,"initErr":1.8503717077085943e-16,"maxErr":0.0001937631334073912,"maxP":7.965850201685498e-14,"first":{"samples":1,"pos":0.40625,"pred":0.3702581404284736,"geo":0.5438477356012371},"W":[{"samples":119,"pos":0.41517857142857145,"pred":0.35512227712052846,"geo":0.50315789491093},{"samples":121,"pos":0.4044421487603306,"pred":0.3552265745181914,"geo":0.505029942402006}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":176,"obs":141,"exp":131.7410027877508,"exact":0,"exactN":0},{"h":5,"n":176,"obs":27,"exp":85.75287544222905,"exact":0,"exactN":0},{"h":10,"n":176,"obs":16,"exp":42.48708133763705,"exact":0,"exactN":0},{"h":20,"n":176,"obs":14,"exp":10.926489741981229,"exact":0,"exactN":0},{"h":40,"n":176,"obs":7,"exp":0.8345080492447068,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":303,"kind":"uniform","a":0.8,"dt":0.02,"T":240,"attempts":4,"initErr":0,"maxErr":0.00014365841076853977,"maxP":3.7136960173711486e-14,"first":{"samples":1,"pos":0.25,"pred":0.3582277722266153,"geo":0.5333626456486245},"W":[{"samples":119,"pos":0.2184873949579832,"pred":0.35698249007830135,"geo":0.5088287435392373},{"samples":121,"pos":0.21487603305785125,"pred":0.35494241066850024,"geo":0.4977643734366798}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":140,"obs":125,"exp":108.20414040367014,"exact":0,"exactN":0},{"h":5,"n":140,"obs":26,"exp":76.41326077327669,"exact":0,"exactN":0},{"h":10,"n":140,"obs":15,"exp":46.71347104468621,"exact":0,"exactN":0},{"h":20,"n":140,"obs":12,"exp":21.376568332897236,"exact":0,"exactN":0},{"h":40,"n":140,"obs":9,"exp":5.709331019420578,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":404,"kind":"uniform","a":0.8,"dt":0.02,"T":240,"attempts":3,"initErr":1.8503717077085943e-16,"maxErr":0.0001822371505449949,"maxP":5.417888360170764e-14,"first":{"samples":1,"pos":0.5,"pred":0.36133030625042195,"geo":0.46845453260876463},"W":[{"samples":119,"pos":0.4414390756302521,"pred":0.357423193610151,"geo":0.5123321758278576},{"samples":121,"pos":0.39333677685950413,"pred":0.3579749449617496,"geo":0.5509508963058787}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":191,"obs":145,"exp":136.96634883285577,"exact":0,"exactN":0},{"h":5,"n":191,"obs":25,"exp":84.5631860723388,"exact":0,"exactN":0},{"h":10,"n":191,"obs":15,"exp":39.464254496144925,"exact":0,"exactN":0},{"h":20,"n":191,"obs":8,"exp":9.74554128958219,"exact":0,"exactN":0},{"h":40,"n":191,"obs":7,"exp":0.7702819634514211,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":505,"kind":"uniform","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0002065918027936246,"maxP":2.4858587410747646e-14,"first":{"samples":1,"pos":0.25,"pred":0.3750232001435422,"geo":0.5776055642116465},"W":[{"samples":119,"pos":0.25262605042016806,"pred":0.3582486366801507,"geo":0.5826766024044462},{"samples":121,"pos":0.25490702479338845,"pred":0.35766912258666367,"geo":0.567326569405792}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":221,"obs":190,"exp":150.9839403174372,"exact":0,"exactN":0},{"h":5,"n":221,"obs":26,"exp":89.41261619453576,"exact":0,"exactN":0},{"h":10,"n":221,"obs":15,"exp":41.543866707216026,"exact":0,"exactN":0},{"h":20,"n":221,"obs":10,"exp":11.31264464213499,"exact":0,"exactN":0},{"h":40,"n":221,"obs":8,"exp":1.0712461102273252,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":606,"kind":"uniform","a":0.8,"dt":0.02,"T":240,"attempts":2,"initErr":1.8503717077085943e-16,"maxErr":0.00014047424356085822,"maxP":6.483702463810914e-14,"first":{"samples":1,"pos":0.3125,"pred":0.3594443052412772,"geo":0.4809795492657913},"W":[{"samples":119,"pos":0.3117121848739496,"pred":0.35258272875266344,"geo":0.4660250018831933},{"samples":121,"pos":0.390495867768595,"pred":0.35812915157967534,"geo":0.5375901045597563}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":156,"obs":134,"exp":112.86770602033111,"exact":0,"exactN":0},{"h":5,"n":156,"obs":27,"exp":70.75902932633461,"exact":0,"exactN":0},{"h":10,"n":156,"obs":19,"exp":34.04094306987173,"exact":0,"exactN":0},{"h":20,"n":156,"obs":10,"exp":9.049715333815238,"exact":0,"exactN":0},{"h":40,"n":156,"obs":6,"exp":0.8412876113901582,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":101,"kind":"uniform","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":0,"maxErr":0.00015165934555268676,"maxP":7.460698725481052e-14,"first":{"samples":1,"pos":0.5625,"pred":0.5,"geo":0.6101811455200664},"W":[{"samples":119,"pos":0.5144432773109243,"pred":0.5,"geo":0.6102266771675693},{"samples":121,"pos":0.5152376033057852,"pred":0.5,"geo":0.6102264240704192}],"periodChecks":728,"maxIntervalErr":0.01620992091505835,"periodViolations":0,"survival":[{"h":2,"n":266,"obs":266,"exp":127.86393087798206,"exact":266,"exactN":266},{"h":5,"n":266,"obs":0,"exp":42.61366820002781,"exact":0,"exactN":266},{"h":10,"n":266,"obs":0,"exp":6.826849927098016,"exact":0,"exactN":266},{"h":20,"n":266,"obs":0,"exp":0.17521677562894167,"exact":0,"exactN":266},{"h":40,"n":266,"obs":0,"exp":0.0001154346396848383,"exact":0,"exactN":266}]},{"N":32,"e":1.2,"seed":202,"kind":"uniform","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0001899206995868245,"maxP":9.225953334635051e-14,"first":{"samples":1,"pos":0.46875,"pred":0.5,"geo":0.5503620207634927},"W":[{"samples":119,"pos":0.5462184873949579,"pred":0.5,"geo":0.5502938036981102},{"samples":121,"pos":0.547004132231405,"pred":0.5,"geo":0.5502949763006814}],"periodChecks":689,"maxIntervalErr":0.018781980910203,"periodViolations":0,"survival":[{"h":2,"n":234,"obs":189,"exp":102.47141929415506,"exact":193,"exactN":234},{"h":5,"n":234,"obs":0,"exp":29.695178899125793,"exact":0,"exactN":234},{"h":10,"n":234,"obs":0,"exp":3.768474191880681,"exact":0,"exactN":234},{"h":20,"n":234,"obs":0,"exp":0.06069504954814916,"exact":0,"exactN":234},{"h":40,"n":234,"obs":0,"exp":0.000015748629281810616,"exact":0,"exactN":234}]},{"N":32,"e":1.2,"seed":303,"kind":"uniform","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00011924418889142085,"maxP":4.4353409833775004e-14,"first":{"samples":1,"pos":0.40625,"pred":0.5,"geo":0.5160184623771978},"W":[{"samples":119,"pos":0.4057247899159664,"pred":0.5,"geo":0.5160381823487151},{"samples":121,"pos":0.4059917355371901,"pred":0.5,"geo":0.5160410929350834}],"periodChecks":522,"maxIntervalErr":0.019190916063876795,"periodViolations":0,"survival":[{"h":2,"n":177,"obs":177,"exp":85.3469906291411,"exact":177,"exactN":177},{"h":5,"n":177,"obs":0,"exp":28.57708046259602,"exact":0,"exactN":177},{"h":10,"n":177,"obs":0,"exp":4.614095050370117,"exact":0,"exactN":177},{"h":20,"n":177,"obs":0,"exp":0.12030845451939438,"exact":0,"exactN":177},{"h":40,"n":177,"obs":0,"exp":0.00008184726248072942,"exact":0,"exactN":177}]},{"N":32,"e":1.2,"seed":404,"kind":"uniform","a":0,"dt":0.02,"T":240,"attempts":2,"initErr":1.8503717077085943e-16,"maxErr":0.00016792045722728116,"maxP":8.570921750106208e-14,"first":{"samples":1,"pos":0.5,"pred":0.5,"geo":0.5029549373202599},"W":[{"samples":119,"pos":0.48240546218487396,"pred":0.5,"geo":0.5030165844873773},{"samples":121,"pos":0.484245867768595,"pred":0.5,"geo":0.5030156700594097}],"periodChecks":600,"maxIntervalErr":0.02553706349231044,"periodViolations":0,"survival":[{"h":2,"n":203,"obs":156,"exp":98.75515628342461,"exact":156,"exactN":203},{"h":5,"n":203,"obs":0,"exp":33.50853674361086,"exact":0,"exactN":203},{"h":10,"n":203,"obs":0,"exp":5.531145945425383,"exact":0,"exactN":203},{"h":20,"n":203,"obs":0,"exp":0.1507075862824057,"exact":0,"exactN":203},{"h":40,"n":203,"obs":0,"exp":0.00011188654305865548,"exact":0,"exactN":203}]},{"N":32,"e":1.2,"seed":505,"kind":"uniform","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0001480132685965918,"maxP":3.4083846855992306e-14,"first":{"samples":1,"pos":0.4375,"pred":0.5,"geo":0.4976950050042206},"W":[{"samples":119,"pos":0.4855567226890756,"pred":0.5,"geo":0.49767067771561896},{"samples":121,"pos":0.4824380165289256,"pred":0.5,"geo":0.4976698423028884}],"periodChecks":508,"maxIntervalErr":0.018147834927185524,"periodViolations":0,"survival":[{"h":2,"n":171,"obs":121,"exp":72.71766887710464,"exact":121,"exactN":171},{"h":5,"n":171,"obs":0,"exp":20.165451942848655,"exact":0,"exactN":171},{"h":10,"n":171,"obs":0,"exp":2.3780847364341633,"exact":0,"exactN":171},{"h":20,"n":171,"obs":0,"exp":0.033074143430401604,"exact":0,"exactN":171},{"h":40,"n":171,"obs":0,"exp":0.00000639884135494649,"exact":0,"exactN":171}]},{"N":32,"e":1.2,"seed":606,"kind":"uniform","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00016125049239109254,"maxP":2.89906987305244e-14,"first":{"samples":1,"pos":0.5625,"pred":0.5,"geo":0.5052089658746258},"W":[{"samples":119,"pos":0.5601365546218487,"pred":0.5,"geo":0.505255411941003},{"samples":121,"pos":0.5601756198347108,"pred":0.5,"geo":0.505259637165291}],"periodChecks":667,"maxIntervalErr":0.01874253916310531,"periodViolations":0,"survival":[{"h":2,"n":245,"obs":245,"exp":115.20906012440581,"exact":245,"exactN":245},{"h":5,"n":245,"obs":0,"exp":37.15131598573351,"exact":0,"exactN":245},{"h":10,"n":245,"obs":0,"exp":5.633843789065326,"exact":0,"exactN":245},{"h":20,"n":245,"obs":0,"exp":0.1295786442072542,"exact":0,"exactN":245},{"h":40,"n":245,"obs":0,"exp":0.00006858990732536426,"exact":0,"exactN":245}]},{"N":32,"e":0.6,"seed":101,"kind":"random","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":0,"maxErr":0.00014383759649183592,"maxP":6.986078382453798e-14,"first":{"samples":1,"pos":0.28125,"pred":0.35153318778870113,"geo":0.44700427141938226},"W":[{"samples":119,"pos":0.2854516806722689,"pred":0.34625069865492264,"geo":0.47541622871987493},{"samples":121,"pos":0.29958677685950413,"pred":0.3468920370897018,"geo":0.508637077513686}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":49,"obs":49,"exp":36.8534767662105,"exact":0,"exactN":0},{"h":5,"n":49,"obs":9,"exp":24.890915628335435,"exact":0,"exactN":0},{"h":10,"n":49,"obs":8,"exp":14.023875521052148,"exact":0,"exactN":0},{"h":20,"n":49,"obs":7,"exp":5.488364310268656,"exact":0,"exactN":0},{"h":40,"n":49,"obs":5,"exp":1.2426932690257453,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":202,"kind":"random","a":0.8,"dt":0.02,"T":240,"attempts":2,"initErr":1.8503717077085943e-16,"maxErr":0.00013744106857264499,"maxP":3.6637359812630166e-14,"first":{"samples":1,"pos":0.40625,"pred":0.3511630896076418,"geo":0.5257180994664584},"W":[{"samples":119,"pos":0.37263655462184875,"pred":0.34730788378261634,"geo":0.4958530187391321},{"samples":121,"pos":0.36363636363636365,"pred":0.34625825440880287,"geo":0.5097687641910457}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":50,"obs":50,"exp":37.37080732986225,"exact":0,"exactN":0},{"h":5,"n":50,"obs":9,"exp":24.413732372238016,"exact":0,"exactN":0},{"h":10,"n":50,"obs":5,"exp":12.339932228177661,"exact":0,"exactN":0},{"h":20,"n":50,"obs":4,"exp":3.429421604860798,"exact":0,"exactN":0},{"h":40,"n":50,"obs":3,"exp":0.32223500629861396,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":303,"kind":"random","a":0.8,"dt":0.02,"T":240,"attempts":4,"initErr":1.8503717077085943e-16,"maxErr":0.00014150998204731646,"maxP":4.814204590530835e-14,"first":{"samples":1,"pos":0.3125,"pred":0.35334394208877146,"geo":0.5892085540189499},"W":[{"samples":119,"pos":0.30330882352941174,"pred":0.3477537215549126,"geo":0.583035303535234},{"samples":121,"pos":0.34168388429752067,"pred":0.34956902541629853,"geo":0.586878196714842}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":44,"obs":44,"exp":36.83763421095517,"exact":0,"exactN":0},{"h":5,"n":44,"obs":8,"exp":28.420803204550836,"exact":0,"exactN":0},{"h":10,"n":44,"obs":5,"exp":18.791660530735044,"exact":0,"exactN":0},{"h":20,"n":44,"obs":2,"exp":8.75987680426206,"exact":0,"exactN":0},{"h":40,"n":44,"obs":1,"exp":2.2945620965134093,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":404,"kind":"random","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00011548658193527572,"maxP":2.6367796834847468e-14,"first":{"samples":1,"pos":0.40625,"pred":0.3476433692040387,"geo":0.41918908970670327},"W":[{"samples":119,"pos":0.42463235294117646,"pred":0.34330264377218594,"geo":0.4319199117929896},{"samples":121,"pos":0.4452479338842975,"pred":0.3439342844254163,"geo":0.48582045723537687}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":34,"obs":34,"exp":23.941401282616717,"exact":0,"exactN":0},{"h":5,"n":34,"obs":7,"exp":14.423775888825471,"exact":0,"exactN":0},{"h":10,"n":34,"obs":4,"exp":6.510538281845446,"exact":0,"exactN":0},{"h":20,"n":34,"obs":2,"exp":1.5370207455623404,"exact":0,"exactN":0},{"h":40,"n":34,"obs":2,"exp":0.11452344759473633,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":505,"kind":"random","a":0.8,"dt":0.02,"T":240,"attempts":9,"initErr":1.8503717077085943e-16,"maxErr":0.00015661338946556155,"maxP":4.0245584642661925e-14,"first":{"samples":1,"pos":0.375,"pred":0.3449756566190762,"geo":0.411076338220774},"W":[{"samples":119,"pos":0.422531512605042,"pred":0.3488021357120165,"geo":0.5297837052465757},{"samples":121,"pos":0.40547520661157027,"pred":0.34668511949354913,"geo":0.4617263285638445}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":40,"obs":40,"exp":29.20117090947901,"exact":0,"exactN":0},{"h":5,"n":40,"obs":13,"exp":18.372456601833733,"exact":0,"exactN":0},{"h":10,"n":40,"obs":10,"exp":8.678902014051866,"exact":0,"exactN":0},{"h":20,"n":40,"obs":7,"exp":2.0865132516250444,"exact":0,"exactN":0},{"h":40,"n":40,"obs":5,"exp":0.14789562762324646,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":606,"kind":"random","a":0.8,"dt":0.02,"T":240,"attempts":4,"initErr":0,"maxErr":0.00016206347650038477,"maxP":1.6181500583911657e-14,"first":{"samples":1,"pos":0.28125,"pred":0.35461360031323425,"geo":0.5635851685012698},"W":[{"samples":119,"pos":0.30462184873949577,"pred":0.3456966699270945,"geo":0.5361880307210695},{"samples":121,"pos":0.2882231404958678,"pred":0.3446925562748821,"geo":0.49103407711902924}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":22,"obs":22,"exp":16.860422118077864,"exact":0,"exactN":0},{"h":5,"n":22,"obs":7,"exp":11.718448334006967,"exact":0,"exactN":0},{"h":10,"n":22,"obs":3,"exp":6.9753539554758435,"exact":0,"exactN":0},{"h":20,"n":22,"obs":3,"exp":3.1508676506525495,"exact":0,"exactN":0},{"h":40,"n":22,"obs":2,"exp":0.967588470703596,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":101,"kind":"random","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00016577705017247388,"maxP":6.578071420904053e-14,"first":{"samples":1,"pos":0.5,"pred":0.5,"geo":0.5605038277415146},"W":[{"samples":119,"pos":0.4682247899159664,"pred":0.5,"geo":0.5604913642432593},{"samples":121,"pos":0.46952479338842973,"pred":0.5,"geo":0.560491447443354}],"periodChecks":129,"maxIntervalErr":0.015400881651146836,"periodViolations":0,"survival":[{"h":2,"n":45,"obs":45,"exp":26.231488567868546,"exact":45,"exactN":45},{"h":5,"n":45,"obs":0,"exp":11.677673945808875,"exact":0,"exactN":45},{"h":10,"n":45,"obs":0,"exp":3.033141821969526,"exact":0,"exactN":45},{"h":20,"n":45,"obs":0,"exp":0.20518245531945592,"exact":0,"exactN":45},{"h":40,"n":45,"obs":0,"exp":0.0009490200766295068,"exact":0,"exactN":45}]},{"N":32,"e":0.6,"seed":202,"kind":"random","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":0,"maxErr":0.00016293026227317173,"maxP":3.391731340229853e-14,"first":{"samples":1,"pos":0.3125,"pred":0.5,"geo":0.5399132623530505},"W":[{"samples":119,"pos":0.3277310924369748,"pred":0.5,"geo":0.5398715462107708},{"samples":121,"pos":0.327995867768595,"pred":0.5,"geo":0.5398719135427522}],"periodChecks":212,"maxIntervalErr":0.016195184960669184,"periodViolations":0,"survival":[{"h":2,"n":73,"obs":73,"exp":40.02399873107061,"exact":73,"exactN":73},{"h":5,"n":73,"obs":0,"exp":16.566990518046246,"exact":0,"exactN":73},{"h":10,"n":73,"obs":0,"exp":3.984757841030893,"exact":0,"exactN":73},{"h":20,"n":73,"obs":0,"exp":0.2598759196338692,"exact":0,"exactN":73},{"h":40,"n":73,"obs":0,"exp":0.0013618893080058249,"exact":0,"exactN":73}]},{"N":32,"e":0.6,"seed":303,"kind":"random","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00012019279975868566,"maxP":2.731148640577885e-14,"first":{"samples":1,"pos":0.40625,"pred":0.5,"geo":0.5460157042941395},"W":[{"samples":119,"pos":0.40625,"pred":0.5,"geo":0.5460319288232334},{"samples":121,"pos":0.4059917355371901,"pred":0.5,"geo":0.5460242738830252}],"periodChecks":164,"maxIntervalErr":0.01991935134824807,"periodViolations":0,"survival":[{"h":2,"n":55,"obs":55,"exp":27.421180953581175,"exact":55,"exactN":55},{"h":5,"n":55,"obs":0,"exp":9.788625806085564,"exact":0,"exactN":55},{"h":10,"n":55,"obs":0,"exp":1.8239229465863875,"exact":0,"exactN":55},{"h":20,"n":55,"obs":0,"exp":0.0714530917449502,"exact":0,"exactN":55},{"h":40,"n":55,"obs":0,"exp":0.00014690674119491106,"exact":0,"exactN":55}]},{"N":32,"e":0.6,"seed":404,"kind":"random","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0001769931332405254,"maxP":3.247402347028583e-14,"first":{"samples":1,"pos":0.59375,"pred":0.5,"geo":0.4593993611423462},"W":[{"samples":119,"pos":0.5934873949579832,"pred":0.5,"geo":0.4593532296302645},{"samples":121,"pos":0.59349173553719,"pred":0.5,"geo":0.4593584447929078}],"periodChecks":134,"maxIntervalErr":0.018866569055360216,"periodViolations":0,"survival":[{"h":2,"n":46,"obs":46,"exp":26.26280320436197,"exact":46,"exactN":46},{"h":5,"n":46,"obs":0,"exp":11.329767858790946,"exact":0,"exactN":46},{"h":10,"n":46,"obs":0,"exp":2.7906222925222655,"exact":0,"exactN":46},{"h":20,"n":46,"obs":0,"exp":0.16932136047427954,"exact":0,"exactN":46},{"h":40,"n":46,"obs":0,"exp":0.0006236420214564714,"exact":0,"exactN":46}]},{"N":32,"e":0.6,"seed":505,"kind":"random","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00016284696872666723,"maxP":5.527522883852498e-14,"first":{"samples":1,"pos":0.5,"pred":0.5,"geo":0.5404805572889624},"W":[{"samples":119,"pos":0.4839810924369748,"pred":0.5,"geo":0.5404866805806509},{"samples":121,"pos":0.4847623966942149,"pred":0.5,"geo":0.5404887096978743}],"periodChecks":269,"maxIntervalErr":0.01933129855206328,"periodViolations":0,"survival":[{"h":2,"n":91,"obs":91,"exp":42.75430382036228,"exact":91,"exactN":91},{"h":5,"n":91,"obs":0,"exp":13.996874030173212,"exact":0,"exactN":91},{"h":10,"n":91,"obs":0,"exp":2.268311141308724,"exact":0,"exactN":91},{"h":20,"n":91,"obs":0,"exp":0.06771411701083603,"exact":0,"exactN":91},{"h":40,"n":91,"obs":0,"exp":0.00008189013210349014,"exact":0,"exactN":91}]},{"N":32,"e":0.6,"seed":606,"kind":"random","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":0,"maxErr":0.0001544340791531651,"maxP":3.530509218307998e-14,"first":{"samples":1,"pos":0.65625,"pred":0.5,"geo":0.5026531896554258},"W":[{"samples":119,"pos":0.7032563025210085,"pred":0.5,"geo":0.5026182591316853},{"samples":121,"pos":0.7040289256198347,"pred":0.5,"geo":0.5026183151250296}],"periodChecks":247,"maxIntervalErr":0.01859971093077606,"periodViolations":0,"survival":[{"h":2,"n":85,"obs":85,"exp":42.82642608286793,"exact":85,"exactN":85},{"h":5,"n":85,"obs":0,"exp":15.432320164840023,"exact":0,"exactN":85},{"h":10,"n":85,"obs":0,"exp":2.8683182952645647,"exact":0,"exactN":85},{"h":20,"n":85,"obs":0,"exp":0.10481518364852105,"exact":0,"exactN":85},{"h":40,"n":85,"obs":0,"exp":0.00016030856292653298,"exact":0,"exactN":85}]},{"N":32,"e":1.2,"seed":101,"kind":"random","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":0,"maxErr":0.00025809983072055953,"maxP":3.352873534367973e-14,"first":{"samples":1,"pos":0.21875,"pred":0.3493979477688285,"geo":0.5584795322102275},"W":[{"samples":119,"pos":0.2652310924369748,"pred":0.3529658958088686,"geo":0.47388532884367685},{"samples":121,"pos":0.26704545454545453,"pred":0.35385184222156413,"geo":0.46767408995251536}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":187,"obs":151,"exp":133.17251255483075,"exact":0,"exactN":0},{"h":5,"n":187,"obs":37,"exp":83.36945816747665,"exact":0,"exactN":0},{"h":10,"n":187,"obs":24,"exp":41.459400001462235,"exact":0,"exactN":0},{"h":20,"n":187,"obs":14,"exp":12.31914282596387,"exact":0,"exactN":0},{"h":40,"n":187,"obs":8,"exp":1.4510805610880397,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":202,"kind":"random","a":0.8,"dt":0.02,"T":240,"attempts":2,"initErr":1.8503717077085943e-16,"maxErr":0.00012729485080242853,"maxP":1.021405182655144e-13,"first":{"samples":1,"pos":0.40625,"pred":0.3655664127528522,"geo":0.5251836044338344},"W":[{"samples":119,"pos":0.36554621848739494,"pred":0.3610879088755085,"geo":0.5704368502131042},{"samples":121,"pos":0.2512913223140496,"pred":0.356429790633205,"geo":0.5368799245592082}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":172,"obs":165,"exp":125.26031894027342,"exact":0,"exactN":0},{"h":5,"n":172,"obs":31,"exp":82.1076093718749,"exact":0,"exactN":0},{"h":10,"n":172,"obs":23,"exp":44.72779676781342,"exact":0,"exactN":0},{"h":20,"n":172,"obs":16,"exp":16.151992517216044,"exact":0,"exactN":0},{"h":40,"n":172,"obs":12,"exp":2.8341892340793917,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":303,"kind":"random","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00024668737117298595,"maxP":1.538769112130467e-13,"first":{"samples":1,"pos":0.25,"pred":0.36315087091572534,"geo":0.48493900350202745},"W":[{"samples":119,"pos":0.3597689075630252,"pred":0.35625659579845453,"geo":0.538206639281086},{"samples":121,"pos":0.38455578512396693,"pred":0.35224303236701915,"geo":0.4608517641382402}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":161,"obs":155,"exp":112.79433329166392,"exact":0,"exactN":0},{"h":5,"n":161,"obs":32,"exp":70.17276137179408,"exact":0,"exactN":0},{"h":10,"n":161,"obs":17,"exp":35.060610515146735,"exact":0,"exactN":0},{"h":20,"n":161,"obs":10,"exp":10.379631450796989,"exact":0,"exactN":0},{"h":40,"n":161,"obs":4,"exp":1.2290766974149008,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":404,"kind":"random","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0001414999835578727,"maxP":4.8627768478581856e-14,"first":{"samples":1,"pos":0.46875,"pred":0.36756547181448856,"geo":0.578245111422596},"W":[{"samples":119,"pos":0.39206932773109243,"pred":0.3591213508787911,"geo":0.5553746123617196},{"samples":121,"pos":0.368801652892562,"pred":0.35905271373472364,"geo":0.5712642292832394}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":237,"obs":211,"exp":164.28132023265027,"exact":0,"exactN":0},{"h":5,"n":237,"obs":30,"exp":99.83038598066283,"exact":0,"exactN":0},{"h":10,"n":237,"obs":19,"exp":48.83106750789458,"exact":0,"exactN":0},{"h":20,"n":237,"obs":11,"exp":15.27355171181034,"exact":0,"exactN":0},{"h":40,"n":237,"obs":7,"exp":2.3907296759108276,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":505,"kind":"random","a":0.8,"dt":0.02,"T":240,"attempts":3,"initErr":1.8503717077085943e-16,"maxErr":0.00019235526096746577,"maxP":8.254161243392844e-14,"first":{"samples":1,"pos":0.40625,"pred":0.3517497615690649,"geo":0.4505998273384201},"W":[{"samples":119,"pos":0.4527310924369748,"pred":0.35481683914252443,"geo":0.454697187009234},{"samples":121,"pos":0.40547520661157027,"pred":0.3497557848504066,"geo":0.40952602055922843}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":108,"obs":92,"exp":82.12356109768656,"exact":0,"exactN":0},{"h":5,"n":108,"obs":24,"exp":54.96125900139564,"exact":0,"exactN":0},{"h":10,"n":108,"obs":16,"exp":28.95059498753903,"exact":0,"exactN":0},{"h":20,"n":108,"obs":9,"exp":9.112813018783754,"exact":0,"exactN":0},{"h":40,"n":108,"obs":6,"exp":1.5064384849278096,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":606,"kind":"random","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00016073892243247587,"maxP":3.219646771412954e-14,"first":{"samples":1,"pos":0.4375,"pred":0.35756989962218994,"geo":0.4454522446431111},"W":[{"samples":119,"pos":0.3539915966386555,"pred":0.35675376032022166,"geo":0.4778862709431662},{"samples":121,"pos":0.41451446280991733,"pred":0.35895689751734156,"geo":0.5234259639954035}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":185,"obs":183,"exp":137.65771443445684,"exact":0,"exactN":0},{"h":5,"n":185,"obs":43,"exp":91.97867252869038,"exact":0,"exactN":0},{"h":10,"n":185,"obs":29,"exp":51.49175685283347,"exact":0,"exactN":0},{"h":20,"n":185,"obs":14,"exp":20.014471396163835,"exact":0,"exactN":0},{"h":40,"n":185,"obs":8,"exp":3.9562657910173926,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":101,"kind":"random","a":0,"dt":0.02,"T":240,"attempts":2,"initErr":0,"maxErr":0.00013332864793047516,"maxP":3.8191672047105385e-14,"first":{"samples":1,"pos":0.5,"pred":0.5,"geo":0.416102652586583},"W":[{"samples":119,"pos":0.5462184873949579,"pred":0.5,"geo":0.41607215537625825},{"samples":121,"pos":0.5464876033057852,"pred":0.5,"geo":0.4160726392865544}],"periodChecks":341,"maxIntervalErr":0.019400372389640097,"periodViolations":0,"survival":[{"h":2,"n":117,"obs":117,"exp":66.05251542486131,"exact":117,"exactN":117},{"h":5,"n":117,"obs":0,"exp":28.02145743811427,"exact":0,"exactN":117},{"h":10,"n":117,"obs":0,"exp":6.713497055658925,"exact":0,"exactN":117},{"h":20,"n":117,"obs":0,"exp":0.38576347221067864,"exact":0,"exactN":117},{"h":40,"n":117,"obs":0,"exp":0.0012789857365856747,"exact":0,"exactN":117}]},{"N":32,"e":1.2,"seed":202,"kind":"random","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":5.551115123125783e-16,"maxErr":0.00016107386388408695,"maxP":6.439293542825908e-14,"first":{"samples":1,"pos":0.4375,"pred":0.5,"geo":0.5532270023870517},"W":[{"samples":119,"pos":0.5929621848739496,"pred":0.5,"geo":0.5532296451521354},{"samples":121,"pos":0.5942665289256198,"pred":0.5,"geo":0.5532324847818243}],"periodChecks":876,"maxIntervalErr":0.0203452206673691,"periodViolations":0,"survival":[{"h":2,"n":316,"obs":316,"exp":161.24346004492944,"exact":316,"exactN":316},{"h":5,"n":316,"obs":0,"exp":60.52227623600396,"exact":0,"exactN":316},{"h":10,"n":316,"obs":0,"exp":12.624506499853213,"exact":0,"exactN":316},{"h":20,"n":316,"obs":0,"exp":0.6448879311772233,"exact":0,"exactN":316},{"h":40,"n":316,"obs":0,"exp":0.002147221343302839,"exact":0,"exactN":316}]},{"N":32,"e":1.2,"seed":303,"kind":"random","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":0,"maxErr":0.0001616604103373461,"maxP":4.374278717023117e-14,"first":{"samples":1,"pos":0.40625,"pred":0.5,"geo":0.5214385345666667},"W":[{"samples":119,"pos":0.3894432773109244,"pred":0.5,"geo":0.5214352176259364},{"samples":121,"pos":0.3912706611570248,"pred":0.5,"geo":0.5214310747542955}],"periodChecks":544,"maxIntervalErr":0.020479147003062748,"periodViolations":0,"survival":[{"h":2,"n":200,"obs":155,"exp":95.23338543889929,"exact":155,"exactN":200},{"h":5,"n":200,"obs":0,"exp":33.32305097120504,"exact":0,"exactN":200},{"h":10,"n":200,"obs":0,"exp":6.519777022660238,"exact":0,"exactN":200},{"h":20,"n":200,"obs":0,"exp":0.3252089097565432,"exact":0,"exactN":200},{"h":40,"n":200,"obs":0,"exp":0.0013767441842760316,"exact":0,"exactN":200}]},{"N":32,"e":1.2,"seed":404,"kind":"random","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00015833081858929177,"maxP":5.4567461660326444e-14,"first":{"samples":1,"pos":0.625,"pred":0.5,"geo":0.5285559046234243},"W":[{"samples":119,"pos":0.6255252100840336,"pred":0.5,"geo":0.5285500206919646},{"samples":121,"pos":0.625,"pred":0.5,"geo":0.5285511818698659}],"periodChecks":559,"maxIntervalErr":0.0194614452034223,"periodViolations":0,"survival":[{"h":2,"n":221,"obs":177,"exp":107.23559136008157,"exact":177,"exactN":221},{"h":5,"n":221,"obs":13,"exp":38.16132020074292,"exact":13,"exactN":221},{"h":10,"n":221,"obs":0,"exp":8.180696452848053,"exact":0,"exactN":221},{"h":20,"n":221,"obs":0,"exp":0.7290517891795738,"exact":0,"exactN":221},{"h":40,"n":221,"obs":0,"exp":0.013848568703486058,"exact":0,"exactN":221}]},{"N":32,"e":1.2,"seed":505,"kind":"random","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00015295396806539835,"maxP":5.972999872483342e-14,"first":{"samples":1,"pos":0.53125,"pred":0.5,"geo":0.4740566610301988},"W":[{"samples":119,"pos":0.5477941176470589,"pred":0.5,"geo":0.47406297105290973},{"samples":121,"pos":0.5462293388429752,"pred":0.5,"geo":0.4740698085204028}],"periodChecks":316,"maxIntervalErr":0.017672719583968544,"periodViolations":0,"survival":[{"h":2,"n":107,"obs":65,"exp":43.585943457424634,"exact":65,"exactN":107},{"h":5,"n":107,"obs":0,"exp":11.551319122325268,"exact":0,"exactN":107},{"h":10,"n":107,"obs":0,"exp":1.3202359667144206,"exact":0,"exactN":107},{"h":20,"n":107,"obs":0,"exp":0.019346624071610256,"exact":0,"exactN":107},{"h":40,"n":107,"obs":0,"exp":0.000005021667486781778,"exact":0,"exactN":107}]},{"N":32,"e":1.2,"seed":606,"kind":"random","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":5.551115123125783e-16,"maxErr":0.00014895537401619457,"maxP":4.2521541843143495e-14,"first":{"samples":1,"pos":0.59375,"pred":0.5,"geo":0.46710050017444116},"W":[{"samples":119,"pos":0.5769432773109243,"pred":0.5,"geo":0.4671094135650811},{"samples":121,"pos":0.5769628099173554,"pred":0.5,"geo":0.4671090427346888}],"periodChecks":631,"maxIntervalErr":0.019763867519329903,"periodViolations":0,"survival":[{"h":2,"n":224,"obs":176,"exp":98.16414150573034,"exact":183,"exactN":224},{"h":5,"n":224,"obs":11,"exp":30.289115239697058,"exact":11,"exactN":224},{"h":10,"n":224,"obs":0,"exp":5.002998466247196,"exact":0,"exactN":224},{"h":20,"n":224,"obs":0,"exp":0.20263715698804036,"exact":0,"exactN":224},{"h":40,"n":224,"obs":0,"exp":0.0005168941371510619,"exact":0,"exactN":224}]},{"N":32,"e":0.6,"seed":101,"kind":"power","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00009729791557759142,"maxP":5.755118603900655e-14,"first":{"samples":1,"pos":0.25,"pred":0.3510724889823253,"geo":0.45453217719262134},"W":[{"samples":119,"pos":0.27363445378151263,"pred":0.34297274660285454,"geo":0.4264533067713542},{"samples":121,"pos":0.28615702479338845,"pred":0.3443865947590141,"geo":0.44286439326346827}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":50,"obs":50,"exp":37.09157071231048,"exact":0,"exactN":0},{"h":5,"n":50,"obs":12,"exp":24.79676058854056,"exact":0,"exactN":0},{"h":10,"n":50,"obs":6,"exp":13.929386605558598,"exact":0,"exactN":0},{"h":20,"n":50,"obs":3,"exp":5.342695932492542,"exact":0,"exactN":0},{"h":40,"n":50,"obs":2,"exp":0.9980612726002229,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":202,"kind":"power","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00014552271889308374,"maxP":3.316791286067655e-14,"first":{"samples":1,"pos":0.3125,"pred":0.34231583169219426,"geo":0.48294774607036456},"W":[{"samples":119,"pos":0.35241596638655465,"pred":0.3475648996865212,"geo":0.48898555407406047},{"samples":121,"pos":0.33212809917355374,"pred":0.34784080744534074,"geo":0.5348273086753161}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":62,"obs":62,"exp":51.19748401027886,"exact":0,"exactN":0},{"h":5,"n":62,"obs":15,"exp":38.66450428224148,"exact":0,"exactN":0},{"h":10,"n":62,"obs":12,"exp":24.52672423352112,"exact":0,"exactN":0},{"h":20,"n":62,"obs":9,"exp":10.182863953547328,"exact":0,"exactN":0},{"h":40,"n":62,"obs":6,"exp":1.8923449488176902,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":303,"kind":"power","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":0,"maxErr":0.00017413940451090534,"maxP":1.7430501486614958e-14,"first":{"samples":1,"pos":0.1875,"pred":0.3476163323446555,"geo":0.49579520898056173},"W":[{"samples":119,"pos":0.18434873949579833,"pred":0.34574448481359044,"geo":0.4819256783347182},{"samples":121,"pos":0.1665805785123967,"pred":0.34311502070391386,"geo":0.445602840061489}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":47,"obs":47,"exp":32.86176698915001,"exact":0,"exactN":0},{"h":5,"n":47,"obs":9,"exp":19.990123439719,"exact":0,"exactN":0},{"h":10,"n":47,"obs":7,"exp":9.480446171090469,"exact":0,"exactN":0},{"h":20,"n":47,"obs":6,"exp":2.58159757129868,"exact":0,"exactN":0},{"h":40,"n":47,"obs":4,"exp":0.27010919839891595,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":404,"kind":"power","a":0.8,"dt":0.02,"T":240,"attempts":3,"initErr":1.8503717077085943e-16,"maxErr":0.0001870162722552212,"maxP":5.934142066621462e-14,"first":{"samples":1,"pos":0.40625,"pred":0.35684436873217124,"geo":0.6133974091568936},"W":[{"samples":119,"pos":0.3939075630252101,"pred":0.3493224762548016,"geo":0.5813019283570866},{"samples":121,"pos":0.4065082644628099,"pred":0.3510328791000538,"geo":0.6253157605964691}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":83,"obs":83,"exp":57.13565027431679,"exact":0,"exactN":0},{"h":5,"n":83,"obs":7,"exp":34.64359164994653,"exact":0,"exactN":0},{"h":10,"n":83,"obs":4,"exp":17.64582204475744,"exact":0,"exactN":0},{"h":20,"n":83,"obs":2,"exp":7.656449259159687,"exact":0,"exactN":0},{"h":40,"n":83,"obs":1,"exp":4.310081164942457,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":505,"kind":"power","a":0.8,"dt":0.02,"T":240,"attempts":2,"initErr":1.8503717077085943e-16,"maxErr":0.00017414879691405688,"maxP":4.9432680171435095e-14,"first":{"samples":1,"pos":0.21875,"pred":0.34207537938226174,"geo":0.5054734745804181},"W":[{"samples":119,"pos":0.2266281512605042,"pred":0.3445977004502513,"geo":0.44145643500311216},{"samples":121,"pos":0.22443181818181818,"pred":0.34492379477933877,"geo":0.44992410773502406}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":25,"obs":25,"exp":20.445089244938746,"exact":0,"exactN":0},{"h":5,"n":25,"obs":7,"exp":15.503948722845136,"exact":0,"exactN":0},{"h":10,"n":25,"obs":7,"exp":10.381089569620968,"exact":0,"exactN":0},{"h":20,"n":25,"obs":7,"exp":5.465074418321525,"exact":0,"exactN":0},{"h":40,"n":25,"obs":5,"exp":1.9681599763135098,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":606,"kind":"power","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0001248100000152593,"maxP":4.0523140398818214e-14,"first":{"samples":1,"pos":0.375,"pred":0.3519255915651551,"geo":0.5225729664659514},"W":[{"samples":119,"pos":0.39285714285714285,"pred":0.35073568278890044,"geo":0.5498719803085332},{"samples":121,"pos":0.41141528925619836,"pred":0.34935684619678137,"geo":0.5153670976916016}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":93,"obs":93,"exp":66.44771488771386,"exact":0,"exactN":0},{"h":5,"n":93,"obs":16,"exp":41.18922651382126,"exact":0,"exactN":0},{"h":10,"n":93,"obs":6,"exp":19.81094915205525,"exact":0,"exactN":0},{"h":20,"n":93,"obs":4,"exp":5.548580348015652,"exact":0,"exactN":0},{"h":40,"n":93,"obs":3,"exp":0.643961629663127,"exact":0,"exactN":0}]},{"N":32,"e":0.6,"seed":101,"kind":"power","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00012605719431198667,"maxP":5.523359547510154e-14,"first":{"samples":1,"pos":0.53125,"pred":0.5,"geo":0.43775244255550194},"W":[{"samples":119,"pos":0.49711134453781514,"pred":0.5,"geo":0.4377831924497372},{"samples":121,"pos":0.49767561983471076,"pred":0.5,"geo":0.43778143735107394}],"periodChecks":293,"maxIntervalErr":0.01873260982358982,"periodViolations":0,"survival":[{"h":2,"n":101,"obs":101,"exp":54.571847738979486,"exact":101,"exactN":101},{"h":5,"n":101,"obs":0,"exp":21.674044832478106,"exact":0,"exactN":101},{"h":10,"n":101,"obs":0,"exp":4.651144493743337,"exact":0,"exactN":101},{"h":20,"n":101,"obs":0,"exp":0.21419206229334703,"exact":0,"exactN":101},{"h":40,"n":101,"obs":0,"exp":0.0004542612618139325,"exact":0,"exactN":101}]},{"N":32,"e":0.6,"seed":202,"kind":"power","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00012219478572494946,"maxP":4.951594689828198e-14,"first":{"samples":1,"pos":0.375,"pred":0.5,"geo":0.5138395618352911},"W":[{"samples":119,"pos":0.3907563025210084,"pred":0.5,"geo":0.5138577476554457},{"samples":121,"pos":0.3902376033057851,"pred":0.5,"geo":0.5138569848643467}],"periodChecks":188,"maxIntervalErr":0.015248899435051477,"periodViolations":0,"survival":[{"h":2,"n":77,"obs":77,"exp":39.488784611507185,"exact":77,"exactN":77},{"h":5,"n":77,"obs":14,"exp":15.138968026885129,"exact":14,"exactN":77},{"h":10,"n":77,"obs":0,"exp":3.3594174363072185,"exact":0,"exactN":77},{"h":20,"n":77,"obs":0,"exp":0.20086792868314018,"exact":0,"exactN":77},{"h":40,"n":77,"obs":0,"exp":0.0008803241324498867,"exact":0,"exactN":77}]},{"N":32,"e":0.6,"seed":303,"kind":"power","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":3.7007434154171886e-16,"maxErr":0.00011306804927927831,"maxP":3.11972669919669e-14,"first":{"samples":1,"pos":0.375,"pred":0.5,"geo":0.47856271408449763},"W":[{"samples":119,"pos":0.3747373949579832,"pred":0.5,"geo":0.47859172409000406},{"samples":121,"pos":0.3752582644628099,"pred":0.5,"geo":0.47859192670221595}],"periodChecks":217,"maxIntervalErr":0.01879774890918373,"periodViolations":0,"survival":[{"h":2,"n":88,"obs":88,"exp":51.22081046280768,"exact":88,"exactN":88},{"h":5,"n":88,"obs":14,"exp":22.745332126096184,"exact":14,"exactN":88},{"h":10,"n":88,"obs":0,"exp":5.878986731564993,"exact":0,"exactN":88},{"h":20,"n":88,"obs":0,"exp":0.39275763342465103,"exact":0,"exactN":88},{"h":40,"n":88,"obs":0,"exp":0.0017529760522496543,"exact":0,"exactN":88}]},{"N":32,"e":0.6,"seed":404,"kind":"power","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":0,"maxErr":0.00017152957265823926,"maxP":2.4313884239290928e-14,"first":{"samples":1,"pos":0.53125,"pred":0.5,"geo":0.5660936918080127},"W":[{"samples":119,"pos":0.5632878151260504,"pred":0.5,"geo":0.5660818962153018},{"samples":121,"pos":0.5619834710743802,"pred":0.5,"geo":0.5660799924204862}],"periodChecks":297,"maxIntervalErr":0.014397035680416614,"periodViolations":0,"survival":[{"h":2,"n":101,"obs":101,"exp":53.60719441225568,"exact":101,"exactN":101},{"h":5,"n":101,"obs":0,"exp":21.140205449989878,"exact":0,"exactN":101},{"h":10,"n":101,"obs":0,"exp":4.72043186232652,"exact":0,"exactN":101},{"h":20,"n":101,"obs":0,"exp":0.2771040669985986,"exact":0,"exactN":101},{"h":40,"n":101,"obs":0,"exp":0.001343142050576685,"exact":0,"exactN":101}]},{"N":32,"e":0.6,"seed":505,"kind":"power","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0001308565226123178,"maxP":3.6443070783320763e-14,"first":{"samples":1,"pos":0.34375,"pred":0.5,"geo":0.48777791841627766},"W":[{"samples":119,"pos":0.3122373949579832,"pred":0.5,"geo":0.4878040525282261},{"samples":121,"pos":0.3125,"pred":0.5,"geo":0.48780797096483264}],"periodChecks":165,"maxIntervalErr":0.014262728499980337,"periodViolations":0,"survival":[{"h":2,"n":56,"obs":56,"exp":28.294023472075782,"exact":56,"exactN":56},{"h":5,"n":56,"obs":0,"exp":10.176865270910803,"exact":0,"exactN":56},{"h":10,"n":56,"obs":0,"exp":1.8588260415846025,"exact":0,"exactN":56},{"h":20,"n":56,"obs":0,"exp":0.06295765629964242,"exact":0,"exactN":56},{"h":40,"n":56,"obs":0,"exp":0.00007656130962983216,"exact":0,"exactN":56}]},{"N":32,"e":0.6,"seed":606,"kind":"power","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00015915735474529108,"maxP":3.241851231905457e-14,"first":{"samples":1,"pos":0.375,"pred":0.5,"geo":0.6005947556664651},"W":[{"samples":119,"pos":0.3592436974789916,"pred":0.5,"geo":0.6005573573982256},{"samples":121,"pos":0.3600206611570248,"pred":0.5,"geo":0.6005550796537298}],"periodChecks":221,"maxIntervalErr":0.018762568255056955,"periodViolations":0,"survival":[{"h":2,"n":75,"obs":75,"exp":40.57342055093119,"exact":75,"exactN":75},{"h":5,"n":75,"obs":0,"exp":16.1440616186086,"exact":0,"exactN":75},{"h":10,"n":75,"obs":0,"exp":3.47509355037412,"exact":0,"exactN":75},{"h":20,"n":75,"obs":0,"exp":0.16102019187586752,"exact":0,"exactN":75},{"h":40,"n":75,"obs":0,"exp":0.00034572741538964856,"exact":0,"exactN":75}]},{"N":32,"e":1.2,"seed":101,"kind":"power","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00015365175262386604,"maxP":1.0891287871572786e-13,"first":{"samples":1,"pos":0.28125,"pred":0.3632076082287711,"geo":0.5435993218452572},"W":[{"samples":119,"pos":0.31538865546218486,"pred":0.35699744055364974,"geo":0.5195440314312958},{"samples":121,"pos":0.2572314049586777,"pred":0.3562238484137682,"geo":0.4871678919122169}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":178,"obs":156,"exp":129.73990124692693,"exact":0,"exactN":0},{"h":5,"n":178,"obs":34,"exp":83.89480211732385,"exact":0,"exactN":0},{"h":10,"n":178,"obs":27,"exp":44.69364514283431,"exact":0,"exactN":0},{"h":20,"n":178,"obs":17,"exp":17.420118644006024,"exact":0,"exactN":0},{"h":40,"n":178,"obs":10,"exp":6.354226208187766,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":202,"kind":"power","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0001043469863087898,"maxP":3.019806626980426e-14,"first":{"samples":1,"pos":0.34375,"pred":0.3568039480974204,"geo":0.479859956031752},"W":[{"samples":119,"pos":0.3757878151260504,"pred":0.35325859352856576,"geo":0.4592249002116611},{"samples":121,"pos":0.3809400826446281,"pred":0.3527444027589119,"geo":0.4402500949696584}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":173,"obs":157,"exp":126.50140066171258,"exact":0,"exactN":0},{"h":5,"n":173,"obs":31,"exp":83.51167898433972,"exact":0,"exactN":0},{"h":10,"n":173,"obs":20,"exp":46.19176072626994,"exact":0,"exactN":0},{"h":20,"n":173,"obs":11,"exp":17.395401188369142,"exact":0,"exactN":0},{"h":40,"n":173,"obs":9,"exp":3.8976654725234354,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":303,"kind":"power","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0001774068496973591,"maxP":1.2922996006636822e-13,"first":{"samples":1,"pos":0.28125,"pred":0.36050102603731626,"geo":0.49609844905878925},"W":[{"samples":119,"pos":0.2539390756302521,"pred":0.35243585828535035,"geo":0.4720721014540256},{"samples":121,"pos":0.20196280991735538,"pred":0.35231340042504544,"geo":0.4477804972673065}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":164,"obs":158,"exp":113.49940041827126,"exact":0,"exactN":0},{"h":5,"n":164,"obs":23,"exp":67.232374407679,"exact":0,"exactN":0},{"h":10,"n":164,"obs":15,"exp":29.779721446447475,"exact":0,"exactN":0},{"h":20,"n":164,"obs":9,"exp":6.712772527514864,"exact":0,"exactN":0},{"h":40,"n":164,"obs":8,"exp":0.45536740034328943,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":404,"kind":"power","a":0.8,"dt":0.02,"T":240,"attempts":3,"initErr":0,"maxErr":0.00015202011736733154,"maxP":8.010259122670504e-14,"first":{"samples":1,"pos":0.40625,"pred":0.372823740735401,"geo":0.4790757568576703},"W":[{"samples":119,"pos":0.4487920168067227,"pred":0.3575898135008559,"geo":0.4751341412215048},{"samples":121,"pos":0.40134297520661155,"pred":0.35343333031413654,"geo":0.5023796380167787}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":228,"obs":176,"exp":173.8689720523746,"exact":0,"exactN":0},{"h":5,"n":228,"obs":28,"exp":117.75658580610695,"exact":0,"exactN":0},{"h":10,"n":228,"obs":17,"exp":63.651030105980354,"exact":0,"exactN":0},{"h":20,"n":228,"obs":9,"exp":20.289188586571896,"exact":0,"exactN":0},{"h":40,"n":228,"obs":3,"exp":2.5172088656869245,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":505,"kind":"power","a":0.8,"dt":0.02,"T":240,"attempts":3,"initErr":1.8503717077085943e-16,"maxErr":0.0002516936875435194,"maxP":4.063416270128073e-14,"first":{"samples":1,"pos":0.28125,"pred":0.35970103692964606,"geo":0.5612106580052949},"W":[{"samples":119,"pos":0.27258403361344535,"pred":0.36013494705254784,"geo":0.5853636246274952},{"samples":121,"pos":0.3465909090909091,"pred":0.35984521200836017,"geo":0.5747839981044904}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":205,"obs":189,"exp":147.54785887342067,"exact":0,"exactN":0},{"h":5,"n":205,"obs":33,"exp":93.48961719973983,"exact":0,"exactN":0},{"h":10,"n":205,"obs":20,"exp":47.358860322201224,"exact":0,"exactN":0},{"h":20,"n":205,"obs":13,"exp":14.765563298354342,"exact":0,"exactN":0},{"h":40,"n":205,"obs":8,"exp":1.99821210992074,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":606,"kind":"power","a":0.8,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.0003263472126482,"maxP":5.984102102729594e-14,"first":{"samples":1,"pos":0.375,"pred":0.3626565272462336,"geo":0.5124541224295136},"W":[{"samples":119,"pos":0.38918067226890757,"pred":0.35604989105513146,"geo":0.5174392970242638},{"samples":121,"pos":0.4390495867768595,"pred":0.3571263534599979,"geo":0.5521174553120747}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":229,"obs":187,"exp":153.78595422138386,"exact":0,"exactN":0},{"h":5,"n":229,"obs":33,"exp":92.48151777659733,"exact":0,"exactN":0},{"h":10,"n":229,"obs":13,"exp":44.7397046781419,"exact":0,"exactN":0},{"h":20,"n":229,"obs":7,"exp":13.059432443932272,"exact":0,"exactN":0},{"h":40,"n":229,"obs":5,"exp":1.5782427771669592,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":101,"kind":"power","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":0,"maxErr":0.0001497828211436773,"maxP":5.1958437552457326e-14,"first":{"samples":1,"pos":0.4375,"pred":0.5,"geo":0.5298597587501246},"W":[{"samples":119,"pos":0.4842436974789916,"pred":0.5,"geo":0.5298346745610776},{"samples":121,"pos":0.484504132231405,"pred":0.5,"geo":0.5298321298097531}],"periodChecks":459,"maxIntervalErr":0.019794832825795527,"periodViolations":0,"survival":[{"h":2,"n":155,"obs":155,"exp":70.8692806649599,"exact":155,"exactN":155},{"h":5,"n":155,"obs":0,"exp":22.292266436846866,"exact":0,"exactN":155},{"h":10,"n":155,"obs":0,"exp":3.402271236674128,"exact":0,"exactN":155},{"h":20,"n":155,"obs":0,"exp":0.0936870182323975,"exact":0,"exactN":155},{"h":40,"n":155,"obs":0,"exp":0.0001065840596835386,"exact":0,"exactN":155}]},{"N":32,"e":1.2,"seed":202,"kind":"power","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00017364739367586868,"maxP":5.906386491005833e-14,"first":{"samples":1,"pos":0.375,"pred":0.5,"geo":0.49816505339943995},"W":[{"samples":119,"pos":0.4382878151260504,"pred":0.5,"geo":0.49813771566043674},{"samples":121,"pos":0.4377582644628099,"pred":0.5,"geo":0.49814327904437394}],"periodChecks":513,"maxIntervalErr":0.016175494678751345,"periodViolations":0,"survival":[{"h":2,"n":208,"obs":163,"exp":105.78421626090285,"exact":163,"exactN":208},{"h":5,"n":208,"obs":15,"exp":41.144807935352496,"exact":15,"exactN":208},{"h":10,"n":208,"obs":0,"exp":9.721672623291559,"exact":0,"exactN":208},{"h":20,"n":208,"obs":0,"exp":0.6807100514232981,"exact":0,"exactN":208},{"h":40,"n":208,"obs":0,"exp":0.004360244712541014,"exact":0,"exactN":208}]},{"N":32,"e":1.2,"seed":303,"kind":"power","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.000128041978816514,"maxP":5.570544026056723e-14,"first":{"samples":1,"pos":0.3125,"pred":0.5,"geo":0.5154283619310359},"W":[{"samples":119,"pos":0.3429621848739496,"pred":0.5,"geo":0.5154237125219127},{"samples":121,"pos":0.34633264462809915,"pred":0.5,"geo":0.5154268607790307}],"periodChecks":886,"maxIntervalErr":0.021531750024404772,"periodViolations":0,"survival":[{"h":2,"n":301,"obs":301,"exp":161.4899652961989,"exact":301,"exactN":301},{"h":5,"n":301,"obs":15,"exp":64.03654597226672,"exact":15,"exactN":301},{"h":10,"n":301,"obs":0,"exp":14.022511887363141,"exact":0,"exactN":301},{"h":20,"n":301,"obs":0,"exp":0.7237567236041944,"exact":0,"exactN":301},{"h":40,"n":301,"obs":0,"exp":0.002324317759912783,"exact":0,"exactN":301}]},{"N":32,"e":1.2,"seed":404,"kind":"power","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00030228327137060695,"maxP":3.0031532816110484e-14,"first":{"samples":1,"pos":0.5,"pred":0.5,"geo":0.5387409264247978},"W":[{"samples":119,"pos":0.4789915966386555,"pred":0.5,"geo":0.538873310193706},{"samples":121,"pos":0.4896694214876033,"pred":0.5,"geo":0.5388733270152131}],"periodChecks":695,"maxIntervalErr":0.019671582418204547,"periodViolations":0,"survival":[{"h":2,"n":235,"obs":181,"exp":100.55732240381586,"exact":181,"exactN":235},{"h":5,"n":235,"obs":0,"exp":29.604581647632305,"exact":0,"exactN":235},{"h":10,"n":235,"obs":0,"exp":4.280657127968944,"exact":0,"exactN":235},{"h":20,"n":235,"obs":0,"exp":0.11017528993823061,"exact":0,"exactN":235},{"h":40,"n":235,"obs":0,"exp":0.0000916563788976129,"exact":0,"exactN":235}]},{"N":32,"e":1.2,"seed":505,"kind":"power","a":0,"dt":0.02,"T":240,"attempts":2,"initErr":1.8503717077085943e-16,"maxErr":0.00010507340206633575,"maxP":7.779887845060784e-14,"first":{"samples":1,"pos":0.34375,"pred":0.5,"geo":0.4295044059721882},"W":[{"samples":119,"pos":0.4220063025210084,"pred":0.5,"geo":0.42952509381671833},{"samples":121,"pos":0.4214876033057851,"pred":0.5,"geo":0.4295279321396988}],"periodChecks":520,"maxIntervalErr":0.018492811266514142,"periodViolations":0,"survival":[{"h":2,"n":245,"obs":245,"exp":141.84349790410909,"exact":245,"exactN":245},{"h":5,"n":245,"obs":44,"exp":62.51301911157351,"exact":44,"exactN":245},{"h":10,"n":245,"obs":0,"exp":15.973487398063178,"exact":0,"exactN":245},{"h":20,"n":245,"obs":0,"exp":1.0469673096510501,"exact":0,"exactN":245},{"h":40,"n":245,"obs":0,"exp":0.00455524503855101,"exact":0,"exactN":245}]},{"N":32,"e":1.2,"seed":606,"kind":"power","a":0,"dt":0.02,"T":240,"attempts":1,"initErr":1.8503717077085943e-16,"maxErr":0.00018195753977268136,"maxP":7.693845560652335e-14,"first":{"samples":1,"pos":0.46875,"pred":0.5,"geo":0.5020101594107121},"W":[{"samples":119,"pos":0.5162815126050421,"pred":0.5,"geo":0.502066247626261},{"samples":121,"pos":0.5160123966942148,"pred":0.5,"geo":0.5020522063315918}],"periodChecks":578,"maxIntervalErr":0.017851370753330542,"periodViolations":0,"survival":[{"h":2,"n":213,"obs":130,"exp":99.46136066345848,"exact":130,"exactN":213},{"h":5,"n":213,"obs":15,"exp":32.90500008560605,"exact":15,"exactN":213},{"h":10,"n":213,"obs":0,"exp":5.689385551780498,"exact":0,"exactN":213},{"h":20,"n":213,"obs":0,"exp":0.21901187230396776,"exact":0,"exactN":213},{"h":40,"n":213,"obs":0,"exp":0.0005398348373299523,"exact":0,"exactN":213}]},{"N":32,"e":1.2,"seed":101,"kind":"uniform","a":0.8,"dt":0.01,"T":240,"attempts":2,"initErr":1.8503717077085943e-16,"maxErr":0.00004881611154842573,"maxP":8.93729534823251e-14,"first":{"samples":1,"pos":0.25,"pred":0.3570898182198673,"geo":0.4963680505863332},"W":[{"samples":119,"pos":0.30987394957983194,"pred":0.35278060590942184,"geo":0.47607555747109837},{"samples":121,"pos":0.37112603305785125,"pred":0.35551315256258964,"geo":0.5009407187884795}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":136,"obs":96,"exp":94.70898508103492,"exact":0,"exactN":0},{"h":5,"n":136,"obs":26,"exp":56.70660293220941,"exact":0,"exactN":0},{"h":10,"n":136,"obs":16,"exp":25.91525779961223,"exact":0,"exactN":0},{"h":20,"n":136,"obs":13,"exp":6.531874290012691,"exact":0,"exactN":0},{"h":40,"n":136,"obs":7,"exp":0.5490631819829559,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":101,"kind":"uniform","a":0.8,"dt":0.005,"T":240,"attempts":2,"initErr":1.8503717077085943e-16,"maxErr":0.000009965105555361417,"maxP":1.5970558209232877e-13,"first":{"samples":1,"pos":0.25,"pred":0.3570898182198673,"geo":0.4963680505863332},"W":[{"samples":119,"pos":0.3248424369747899,"pred":0.35363025747332955,"geo":0.4776834913186613},{"samples":121,"pos":0.31637396694214875,"pred":0.3543557180408386,"geo":0.5119945698085665}],"periodChecks":0,"maxIntervalErr":0,"periodViolations":0,"survival":[{"h":2,"n":209,"obs":171,"exp":145.15826327945135,"exact":0,"exactN":0},{"h":5,"n":209,"obs":23,"exp":85.39463801462288,"exact":0,"exactN":0},{"h":10,"n":209,"obs":16,"exp":36.734753469518104,"exact":0,"exactN":0},{"h":20,"n":209,"obs":9,"exp":7.685081777444521,"exact":0,"exactN":0},{"h":40,"n":209,"obs":4,"exp":0.43375207561798396,"exact":0,"exactN":0}]},{"N":32,"e":1.2,"seed":101,"kind":"uniform","a":0,"dt":0.01,"T":240,"attempts":1,"initErr":0,"maxErr":0.00003992315742088841,"maxP":6.039613253960852e-14,"first":{"samples":1,"pos":0.5625,"pred":0.5,"geo":0.6101811455200664},"W":[{"samples":119,"pos":0.5141806722689075,"pred":0.5,"geo":0.6101925448768858},{"samples":121,"pos":0.5144628099173554,"pred":0.5,"geo":0.6101924008264131}],"periodChecks":728,"maxIntervalErr":0.010102189374635806,"periodViolations":0,"survival":[{"h":2,"n":266,"obs":266,"exp":127.86833127089405,"exact":266,"exactN":266},{"h":5,"n":266,"obs":0,"exp":42.61725326890547,"exact":0,"exactN":266},{"h":10,"n":266,"obs":0,"exp":6.827955205035685,"exact":0,"exactN":266},{"h":20,"n":266,"obs":0,"exp":0.17526905504749227,"exact":0,"exactN":266},{"h":40,"n":266,"obs":0,"exp":0.00011549177945712875,"exact":0,"exactN":266}]},{"N":32,"e":1.2,"seed":101,"kind":"uniform","a":0,"dt":0.005,"T":240,"attempts":1,"initErr":0,"maxErr":0.000010143069983370445,"maxP":9.126033262418787e-14,"first":{"samples":1,"pos":0.5625,"pred":0.5,"geo":0.6101811455200664},"W":[{"samples":119,"pos":0.5141806722689075,"pred":0.5,"geo":0.6101839956872354},{"samples":121,"pos":0.5142045454545454,"pred":0.5,"geo":0.6101839594996868}],"periodChecks":728,"maxIntervalErr":0.004897810625364762,"periodViolations":0,"survival":[{"h":2,"n":266,"obs":266,"exp":127.87144592987107,"exact":266,"exactN":266},{"h":5,"n":266,"obs":0,"exp":42.61985216197172,"exact":0,"exactN":266},{"h":10,"n":266,"obs":0,"exp":6.8287899378484065,"exact":0,"exactN":266},{"h":20,"n":266,"obs":0,"exp":0.17531211096369168,"exact":0,"exactN":266},{"h":40,"n":266,"obs":0,"exp":0.00011554905410655946,"exact":0,"exactN":266}]}]
```
