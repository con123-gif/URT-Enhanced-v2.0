# PCT98 — finite-pulse visibility of logarithmic bound modes
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped linear model); P1/G1 OPEN. Manager handoff: no notification; log response alone fails to produce an observable arithmetic hierarchy. Preserve PCT97 (9e43374c5738e8f253e61a7d9a04c8faee0f92fe) and prior evidence. Root AGENTS, research state/log/protocol/continuity openings, BOARD and CRITICAL_THRESHOLD openings read. Current Cathedral CI PASS ee73420 unrelated. Archive directory listing inspected; exhaustive auxiliary archive search not completed (second listing returned incomplete JSON). No edits to gates, board, workflows, schedules or other lanes.

Hypothesis: logarithmic susceptibility might create a physically accessible shallow mode. Test actual energy deposited by a finite-duration local drive, independently of arithmetic. Same positive conservative spring model as PCT97: in q=pi/2 longitudinal channel, bulk diagonal bare stiffness A+E, line A-delta (A=2), contact k=1. In bulk Fourier basis the contact is rank-one k vv^T with v=(1,-sqrt(w_j)), w_j local spectral weights. Degenerate bulk modes orthogonal to v do not couple to line. All eigenvalues positive; units time sqrt(m/k0), stiffness k0, energy k0 times displacement squared. No prime/zeta inputs. Controls: chain, square lattice, generic power-law local spectral densities and random empirical uniform spectral distributions. Last two diagnostic baths, not claims of microscopic locality. Detunings, sizes, pulse lengths and coefficients investigator chosen.

For a unit-mass normal coordinate with zero initial displacement/velocity, force f(t) times line component u_j deposits E_j=|u_j|² |integral f(t) exp(i omega_j t) dt|²/2 after forcing, from Duhamel's solution. No damping; after excitation energy conserved. Gaussian carrier pulse (infinite tails, finite rms envelope duration tau) centered at lowest bright finite-system frequency; f(t)=2 exp(-t²/(2 tau²)) cos(omega_b t)/(sqrt(2pi) tau (1+exp(-2 tau² omega_b²))). Normalize F(omega_b)=1 exactly. E_b=Z/2 regardless of duration: improved frequency purity cannot restore oscillator strength at fixed resonant Fourier amplitude. More generally |F|<=integral |f| implies E_b<=Z (integral |f|)^2/2 for any integrable drive in this linear medium. For continuum square lattice PCT97 predicts Z~4pi epsilon/delta² and epsilon~32 exp[-4pi(1/delta-1)]. Thus bounded force impulse cannot excite a finite fraction of a fixed energy scale into shallow pole as delta->0. To retain nonzero captured energy impulse must grow at least as Z^(-1/2); frequency gap epsilon/(sqrt(A)+sqrt(A-epsilon)), so conventional Fourier bandwidth resolution from edge requires duration of order gap^-1 (not universal bound for all discriminators). This is measurable amplitude/duration tradeoff, not RH proof or novel fundamental law. Finite-system drive optimally tuned to known mode, not blind detection. Not longitudinally localized packet; measures deposited energy, not spatial flux. Finite bath discretization can exaggerate residue/selectivity. High purity can describe tiny absolute energy.

Executed local V8: 36 configurations, 180 pulse calculations, rank-one secular roots interlacing bare poles; weights from normalized eigenvectors. Checks zeroth, first and second moments against <line|K^j|line> (j=0,1,2), positivity, square lattice below-edge root and exact pulse energy. Initial run incorrectly required every finite control to have a below-nominal-edge pole; corrected by labeling lowest bright mode and recording belowNominalEdge separately. All final assertions passed. Spectral sum includes above-band pole and all bright finite modes. Dark modes zero overlap. No independent CI replay or laboratory validation; finite baths and fixed longitudinal q. Gaussian energy is exact frequency-domain solution of linear forced dynamics, not time-stepping. No arithmetic selectivity. Next: discontinue marginal linear bath as unique arithmetic selector; investigate whether reciprocal coupling of multiple line defects generates stable collective spectral weights without preselecting arithmetic geometry, after checking overlap with other lanes.

## Executed JavaScript
```javascript
function experiment(){
const A=2,k=1,pi=Math.PI,taus=[1,10,100,1000,10000],ds=[.4,.5,.6,.8];
let seed=981205;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function lattice(N,dim){let e=Array.from({length:N},(_,i)=>4*Math.sin(pi*i/N)**2),v=[];if(dim===1)return e;for(let x of e)for(let y of e)v.push(x+y);return v}
function spectrum(es,d){
const D=[A-d],w=[1],n=es.length;
for(let x of es.slice().sort((a,b)=>a-b)){let p=A+x,last=D.length-1;if(Math.abs(p-D[last])<1e-12)w[last]+=1/n;else{D.push(p);w.push(1/n)}}
let m=D.length;
function sec(l){let s=1/k;for(let j=0;j<m;j++)s+=w[j]/(D[j]-l);return s}
let roots=[];
for(let j=0;j<m;j++){
let l=D[j],h=j+1<m?D[j+1]:D[j]+2*k+1;
for(let z=0;z<70;z++){let mid=(l+h)/2;if(mid===l||mid===h)break;if(sec(mid)>0)h=mid;else l=mid}
let x=(l+h)/2;
if(!(x>D[j]&&x<(j+1<m?D[j+1]:D[j]+2*k+1)))throw Error("unresolved pole");
let norm=0;for(let i=0;i<m;i++)norm+=w[i]/(D[i]-x)**2;
roots.push({x,Z:1/((D[0]-x)**2*norm)});
}
let sum=roots.reduce((s,v)=>s+v.Z,0),moment=roots.reduce((s,v)=>s+v.x*v.Z,0),moment2=roots.reduce((s,v)=>s+v.x*v.x*v.Z,0),mu=A-d+k;
let err=Math.max(Math.abs(sum-1),Math.abs(moment-mu),Math.abs(moment2-mu*mu-k*k));
if(err>2e-8||roots[0].x<=0)throw Error("spectral check "+err);
return {roots,err,m};
}
function agm(a,b){for(let j=0;j<60;j++){let x=(a+b)/2,y=Math.sqrt(a*b);if(Math.abs(x-y)<1e-15*x)return x;a=x;b=y}throw Error("agm")}
function G(e){let z=e*(e+8),D=z+16;return 1/(Math.sqrt(D)*agm(1,Math.sqrt(z/D)))}
function continuum(d){let l=1e-20,h=d;for(let j=0;j<90;j++){let e=Math.sqrt(l*h);if(e+1/(1+G(e))>d)h=e;else l=e}let e=Math.sqrt(l*h),der=-(G(e*1.0001)-G(e*.9999))/(.0002*e),Z=1/(1+(1/(1+G(e)))**2*der);return {e,Z,inverseGap:(Math.sqrt(A)+Math.sqrt(A-e))/e}}
function measure(es,d,label){
let {roots,err,m}=spectrum(es,d),b=roots[0],om=Math.sqrt(b.x),gap=Math.sqrt(A)-om;
if(label.startsWith("square")&&gap<=0)throw Error("square bound");
let rows=taus.map(tau=>{
let den=1+Math.exp(-2*tau*tau*om*om),energies=roots.map(({x,Z})=>{let w=Math.sqrt(x);let F=(Math.exp(-.5*tau*tau*(w-om)**2)+Math.exp(-.5*tau*tau*(w+om)**2))/den;return .5*Z*F*F});
let total=energies.reduce((s,v)=>s+v,0),lowest=energies[0];
if(Math.abs(lowest-b.Z/2)>1e-12||total<lowest||!Number.isFinite(total))throw Error("pulse");
return {tau,lowest,total,purity:lowest/total};
});
return {label,d,m,e:A-b.x,Z:b.Z,gap,belowNominalEdge:gap>0,err,rows};
}
let rows=[];
for(let d of ds){for(let N of [16,32,64])rows.push(measure(lattice(N,2),d,"square_"+N));rows.push(measure(lattice(512,1),d,"chain_512"));for(let a of [.5,1,1.5])rows.push(measure(Array.from({length:512},(_,i)=>8*((i+.5)/512)**(1/a)),d,"power_"+a));}
for(let i=0;i<4;i++){let e=Array.from({length:512},()=>8*rng());for(let d of [.4,.6])rows.push(measure(e,d,"random_"+i))}
return {rows,cont:ds.map(d=>({d,...continuum(d)})),maxMomentError:Math.max(...rows.map(x=>x.err))};
}
console.log(JSON.stringify(experiment(),null,2));
```

## Numerical receipt
```json
{
  "rows": [
    {
      "label": "square_16",
      "d": 0.4,
      "m": 42,
      "e": 0.0037643255507671114,
      "Z": 0.02250260391229839,
      "gap": 0.0013315168897387597,
      "belowNominalEdge": true,
      "err": 1.7763568394002505e-15,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.011251301956149195,
          "total": 0.4661593396538084,
          "purity": 0.02413617190316284
        },
        {
          "tau": 10,
          "lowest": 0.011251301956149195,
          "total": 0.16656052302366398,
          "purity": 0.06755083228545503
        },
        {
          "tau": 100,
          "lowest": 0.011251301956149195,
          "total": 0.011251302486334729,
          "purity": 0.9999999528778526
        },
        {
          "tau": 1000,
          "lowest": 0.011251301956149195,
          "total": 0.011251301956149195,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.011251301956149195,
          "total": 0.011251301956149195,
          "purity": 1
        }
      ]
    },
    {
      "label": "square_32",
      "d": 0.4,
      "m": 146,
      "e": 0.0010724046141352694,
      "Z": 0.0073125452138951726,
      "gap": 0.00037920312662920175,
      "belowNominalEdge": true,
      "err": 1.0658141036401503e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.0036562726069475863,
          "total": 0.4663410019134178,
          "purity": 0.007840341278047046
        },
        {
          "tau": 10,
          "lowest": 0.0036562726069475863,
          "total": 0.1689196847186534,
          "purity": 0.021645035704615144
        },
        {
          "tau": 100,
          "lowest": 0.0036562726069475863,
          "total": 0.00746994895036439,
          "purity": 0.48946420266623514
        },
        {
          "tau": 1000,
          "lowest": 0.0036562726069475863,
          "total": 0.0036562726069475863,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.0036562726069475863,
          "total": 0.0036562726069475863,
          "purity": 1
        }
      ]
    },
    {
      "label": "square_64",
      "d": 0.4,
      "m": 546,
      "e": 0.00030670123491383094,
      "Z": 0.0023920209827908295,
      "gap": 0.00010843941897542564,
      "belowNominalEdge": true,
      "err": 7.283063041541027e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.0011960104913954148,
          "total": 0.46639245961264125,
          "purity": 0.0025643864233756103
        },
        {
          "tau": 10,
          "lowest": 0.0011960104913954148,
          "total": 0.1695611683068875,
          "purity": 0.007053563639233508
        },
        {
          "tau": 100,
          "lowest": 0.0011960104913954148,
          "total": 0.0089240727633925,
          "purity": 0.13402070143371955
        },
        {
          "tau": 1000,
          "lowest": 0.0011960104913954148,
          "total": 0.0011963456226782904,
          "purity": 0.9997198708495917
        },
        {
          "tau": 10000,
          "lowest": 0.0011960104913954148,
          "total": 0.0011960104913954148,
          "purity": 1
        }
      ]
    },
    {
      "label": "chain_512",
      "d": 0.4,
      "m": 258,
      "e": 0.06337220307535585,
      "Z": 0.35850428468620804,
      "gap": 0.02258581152711403,
      "belowNominalEdge": true,
      "err": 4.529709940470639e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.17925214234310402,
          "total": 0.45463891881450674,
          "purity": 0.3942736420597532
        },
        {
          "tau": 10,
          "lowest": 0.17925214234310402,
          "total": 0.23119067299775045,
          "purity": 0.7753433130273737
        },
        {
          "tau": 100,
          "lowest": 0.17925214234310402,
          "total": 0.17925631197352837,
          "purity": 0.9999767392825477
        },
        {
          "tau": 1000,
          "lowest": 0.17925214234310402,
          "total": 0.17925214234310402,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.17925214234310402,
          "total": 0.17925214234310402,
          "purity": 1
        }
      ]
    },
    {
      "label": "power_0.5",
      "d": 0.4,
      "m": 513,
      "e": 0.06771794385039209,
      "Z": 0.36506402492382317,
      "gap": 0.02414807609210423,
      "belowNominalEdge": true,
      "err": 6.394884621840902e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.18253201246191159,
          "total": 0.4552398587140972,
          "purity": 0.4009578883920763
        },
        {
          "tau": 10,
          "lowest": 0.18253201246191159,
          "total": 0.2277254692900377,
          "purity": 0.8015441269304557
        },
        {
          "tau": 100,
          "lowest": 0.18253201246191159,
          "total": 0.1825336864102884,
          "purity": 0.9999908293728696
        },
        {
          "tau": 1000,
          "lowest": 0.18253201246191159,
          "total": 0.18253201246191159,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.18253201246191159,
          "total": 0.18253201246191159,
          "purity": 1
        }
      ]
    },
    {
      "label": "power_1",
      "d": 0.4,
      "m": 513,
      "e": -0.004821556127390991,
      "Z": 0.026003849858436005,
      "gap": -0.0017036513535375608,
      "belowNominalEdge": false,
      "err": 1.687538997430238e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.013001924929218003,
          "total": 0.4659483518527796,
          "purity": 0.027904219164028878
        },
        {
          "tau": 10,
          "lowest": 0.013001924929218003,
          "total": 0.19639403043409268,
          "purity": 0.06620325933776934
        },
        {
          "tau": 100,
          "lowest": 0.013001924929218003,
          "total": 0.02375599577046787,
          "purity": 0.5473113000542487
        },
        {
          "tau": 1000,
          "lowest": 0.013001924929218003,
          "total": 0.013001924929218266,
          "purity": 0.9999999999999797
        },
        {
          "tau": 10000,
          "lowest": 0.013001924929218003,
          "total": 0.013001924929218003,
          "purity": 1
        }
      ]
    },
    {
      "label": "power_1.5",
      "d": 0.4,
      "m": 513,
      "e": -0.07610430614462516,
      "Z": 0.015473737473338653,
      "gap": -0.026655725988838475,
      "belowNominalEdge": false,
      "err": 6.483702463810914e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.007736868736669326,
          "total": 0.47326994228619657,
          "purity": 0.016347686690803352
        },
        {
          "tau": 10,
          "lowest": 0.007736868736669326,
          "total": 0.20349631511562308,
          "purity": 0.03801969943422991
        },
        {
          "tau": 100,
          "lowest": 0.007736868736669326,
          "total": 0.0077414785574665395,
          "purity": 0.9994045296692365
        },
        {
          "tau": 1000,
          "lowest": 0.007736868736669326,
          "total": 0.007736868736669326,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.007736868736669326,
          "total": 0.007736868736669326,
          "purity": 1
        }
      ]
    },
    {
      "label": "square_16",
      "d": 0.5,
      "m": 42,
      "e": 0.00714991555011002,
      "Z": 0.050509467825924935,
      "gap": 0.0025301401959094694,
      "belowNominalEdge": true,
      "err": 4.1744385725905886e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.025254733912962467,
          "total": 0.47106327054299346,
          "purity": 0.05361219074425268
        },
        {
          "tau": 10,
          "lowest": 0.025254733912962467,
          "total": 0.24802066356648778,
          "purity": 0.10182512033394485
        },
        {
          "tau": 100,
          "lowest": 0.025254733912962467,
          "total": 0.02525501492150652,
          "purity": 0.9999888731586607
        },
        {
          "tau": 1000,
          "lowest": 0.025254733912962467,
          "total": 0.025254733912962467,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.025254733912962467,
          "total": 0.025254733912962467,
          "purity": 1
        }
      ]
    },
    {
      "label": "square_32",
      "d": 0.5,
      "m": 146,
      "e": 0.0023359061371488465,
      "Z": 0.021626586877314214,
      "gap": 0.0008261088194521093,
      "belowNominalEdge": true,
      "err": 8.704148513061227e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.010813293438657107,
          "total": 0.47133881036654024,
          "purity": 0.02294165725552722
        },
        {
          "tau": 10,
          "lowest": 0.010813293438657107,
          "total": 0.2525705053395198,
          "purity": 0.04281296988387957
        },
        {
          "tau": 100,
          "lowest": 0.010813293438657107,
          "total": 0.023848709018426756,
          "purity": 0.45341210839975415
        },
        {
          "tau": 1000,
          "lowest": 0.010813293438657107,
          "total": 0.010813293438657107,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.010813293438657107,
          "total": 0.010813293438657107,
          "purity": 1
        }
      ]
    },
    {
      "label": "square_64",
      "d": 0.5,
      "m": 546,
      "e": 0.0008016379092792292,
      "Z": 0.010082047974966795,
      "gap": 0.0002834502067543543,
      "belowNominalEdge": true,
      "err": 4.973799150320701e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.0050410239874833975,
          "total": 0.4714258284803273,
          "purity": 0.010693143402289763
        },
        {
          "tau": 10,
          "lowest": 0.0050410239874833975,
          "total": 0.25396332495675106,
          "purity": 0.019849417187863105
        },
        {
          "tau": 100,
          "lowest": 0.0050410239874833975,
          "total": 0.02726968293136994,
          "purity": 0.1848581811592832
        },
        {
          "tau": 1000,
          "lowest": 0.0050410239874833975,
          "total": 0.005050195424135136,
          "purity": 0.9981839442078008
        },
        {
          "tau": 10000,
          "lowest": 0.0050410239874833975,
          "total": 0.0050410239874833975,
          "purity": 1
        }
      ]
    },
    {
      "label": "chain_512",
      "d": 0.5,
      "m": 258,
      "e": 0.10438904584614539,
      "Z": 0.45990188186574266,
      "gap": 0.03740168192106519,
      "belowNominalEdge": true,
      "err": 3.019806626980426e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.22995094093287133,
          "total": 0.45738535156430277,
          "purity": 0.5027509957335026
        },
        {
          "tau": 10,
          "lowest": 0.22995094093287133,
          "total": 0.2631670616318402,
          "purity": 0.8737831380074575
        },
        {
          "tau": 100,
          "lowest": 0.22995094093287133,
          "total": 0.22995094113253206,
          "purity": 0.9999999991317247
        },
        {
          "tau": 1000,
          "lowest": 0.22995094093287133,
          "total": 0.22995094093287133,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.22995094093287133,
          "total": 0.22995094093287133,
          "purity": 1
        }
      ]
    },
    {
      "label": "power_0.5",
      "d": 0.5,
      "m": 513,
      "e": 0.10901097712907282,
      "Z": 0.4590025544942887,
      "gap": 0.03908119679117528,
      "belowNominalEdge": true,
      "err": 1.1723955140041653e-13,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.22950127724714434,
          "total": 0.4579904743588344,
          "purity": 0.5011049139579499
        },
        {
          "tau": 10,
          "lowest": 0.22950127724714434,
          "total": 0.2581547964667497,
          "purity": 0.8890064426004344
        },
        {
          "tau": 100,
          "lowest": 0.22950127724714434,
          "total": 0.22950127729400965,
          "purity": 0.999999999795795
        },
        {
          "tau": 1000,
          "lowest": 0.22950127724714434,
          "total": 0.22950127724714434,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.22950127724714434,
          "total": 0.22950127724714434,
          "purity": 1
        }
      ]
    },
    {
      "label": "power_1",
      "d": 0.5,
      "m": 513,
      "e": 0.0006152934054122206,
      "Z": 0.10356558861118068,
      "gap": 0.00021755580356175308,
      "belowNominalEdge": true,
      "err": 4.618527782440651e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.05178279430559034,
          "total": 0.4706376604850879,
          "purity": 0.11002688193761975
        },
        {
          "tau": 10,
          "lowest": 0.05178279430559034,
          "total": 0.26877274345470986,
          "purity": 0.1926638603304509
        },
        {
          "tau": 100,
          "lowest": 0.05178279430559034,
          "total": 0.07045933166811828,
          "purity": 0.7349316702222031
        },
        {
          "tau": 1000,
          "lowest": 0.05178279430559034,
          "total": 0.05178279430559034,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.05178279430559034,
          "total": 0.05178279430559034,
          "purity": 1
        }
      ]
    },
    {
      "label": "power_1.5",
      "d": 0.5,
      "m": 513,
      "e": -0.07365764822751864,
      "Z": 0.0384166407508392,
      "gap": -0.025806454233451515,
      "belowNominalEdge": false,
      "err": 5.1514348342607263e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.0192083203754196,
          "total": 0.47751200450658,
          "purity": 0.04022583766300877
        },
        {
          "tau": 10,
          "lowest": 0.0192083203754196,
          "total": 0.3027771551357438,
          "purity": 0.0634404546367045
        },
        {
          "tau": 100,
          "lowest": 0.0192083203754196,
          "total": 0.019242600967473652,
          "purity": 0.9982185052783665
        },
        {
          "tau": 1000,
          "lowest": 0.0192083203754196,
          "total": 0.0192083203754196,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.0192083203754196,
          "total": 0.0192083203754196,
          "purity": 1
        }
      ]
    },
    {
      "label": "square_16",
      "d": 0.6,
      "m": 42,
      "e": 0.01632822154994029,
      "Z": 0.15876997235530957,
      "gap": 0.0057847290804577955,
      "belowNominalEdge": true,
      "err": 1.0658141036401503e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.07938498617765478,
          "total": 0.4750368326507516,
          "purity": 0.16711332831746722
        },
        {
          "tau": 10,
          "lowest": 0.07938498617765478,
          "total": 0.3272248342225072,
          "purity": 0.2426007377046278
        },
        {
          "tau": 100,
          "lowest": 0.07938498617765478,
          "total": 0.07954565093140945,
          "purity": 0.9979802195107662
        },
        {
          "tau": 1000,
          "lowest": 0.07938498617765478,
          "total": 0.07938498617765478,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.07938498617765478,
          "total": 0.07938498617765478,
          "purity": 1
        }
      ]
    },
    {
      "label": "square_32",
      "d": 0.6,
      "m": 146,
      "e": 0.008254857821907269,
      "Z": 0.1413738199605207,
      "gap": 0.0029215507121163053,
      "belowNominalEdge": true,
      "err": 6.661338147750939e-15,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.07068690998026035,
          "total": 0.47541816015063865,
          "purity": 0.1486836555798854
        },
        {
          "tau": 10,
          "lowest": 0.07068690998026035,
          "total": 0.3331497784448051,
          "purity": 0.21217756863065562
        },
        {
          "tau": 100,
          "lowest": 0.07068690998026035,
          "total": 0.11276649998857682,
          "purity": 0.6268431669637782
        },
        {
          "tau": 1000,
          "lowest": 0.07068690998026035,
          "total": 0.07068690998026035,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.07068690998026035,
          "total": 0.07068690998026035,
          "purity": 1
        }
      ]
    },
    {
      "label": "square_64",
      "d": 0.6,
      "m": 546,
      "e": 0.006098759405946286,
      "Z": 0.16504035145302354,
      "gap": 0.002157883373837821,
      "belowNominalEdge": true,
      "err": 3.1086244689504383e-15,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.08252017572651177,
          "total": 0.47551817451225975,
          "purity": 0.17353737490928275
        },
        {
          "tau": 10,
          "lowest": 0.08252017572651177,
          "total": 0.334625569388279,
          "purity": 0.24660451344876286
        },
        {
          "tau": 100,
          "lowest": 0.08252017572651177,
          "total": 0.11740692954081869,
          "purity": 0.7028560924746959
        },
        {
          "tau": 1000,
          "lowest": 0.08252017572651177,
          "total": 0.08252232470906437,
          "purity": 0.9999739587734571
        },
        {
          "tau": 10000,
          "lowest": 0.08252017572651177,
          "total": 0.08252017572651177,
          "purity": 1
        }
      ]
    },
    {
      "label": "chain_512",
      "d": 0.6,
      "m": 258,
      "e": 0.1548803499595932,
      "Z": 0.5473231712322345,
      "gap": 0.05586174857800663,
      "belowNominalEdge": true,
      "err": 1.687538997430238e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.27366158561611725,
          "total": 0.4594423679915722,
          "purity": 0.5956385494276775
        },
        {
          "tau": 10,
          "lowest": 0.27366158561611725,
          "total": 0.292351184859777,
          "purity": 0.936071409279138
        },
        {
          "tau": 100,
          "lowest": 0.27366158561611725,
          "total": 0.27366158561611725,
          "purity": 1
        },
        {
          "tau": 1000,
          "lowest": 0.27366158561611725,
          "total": 0.27366158561611725,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.27366158561611725,
          "total": 0.27366158561611725,
          "purity": 1
        }
      ]
    },
    {
      "label": "power_0.5",
      "d": 0.6,
      "m": 513,
      "e": 0.1591055997300006,
      "Z": 0.5406767853187107,
      "gap": 0.05741792548815905,
      "belowNominalEdge": true,
      "err": 4.085620730620576e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.27033839265935533,
          "total": 0.4600739242411351,
          "purity": 0.5875977281374132
        },
        {
          "tau": 10,
          "lowest": 0.27033839265935533,
          "total": 0.28649604051952965,
          "purity": 0.943602543927399
        },
        {
          "tau": 100,
          "lowest": 0.27033839265935533,
          "total": 0.27033839265935533,
          "purity": 1
        },
        {
          "tau": 1000,
          "lowest": 0.27033839265935533,
          "total": 0.27033839265935533,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.27033839265935533,
          "total": 0.27033839265935533,
          "purity": 1
        }
      ]
    },
    {
      "label": "power_1",
      "d": 0.6,
      "m": 513,
      "e": 0.022574631209504314,
      "Z": 0.3601422478375213,
      "gap": 0.008003987384183509,
      "belowNominalEdge": true,
      "err": 6.128431095930864e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.18007112391876065,
          "total": 0.4739244170433508,
          "purity": 0.37995747305479977
        },
        {
          "tau": 10,
          "lowest": 0.18007112391876065,
          "total": 0.3258118103940356,
          "purity": 0.552684458249022
        },
        {
          "tau": 100,
          "lowest": 0.18007112391876065,
          "total": 0.1835594759418289,
          "purity": 0.980996066777976
        },
        {
          "tau": 1000,
          "lowest": 0.18007112391876065,
          "total": 0.18007112391876065,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.18007112391876065,
          "total": 0.18007112391876065,
          "purity": 1
        }
      ]
    },
    {
      "label": "power_1.5",
      "d": 0.6,
      "m": 513,
      "e": -0.06553757183116016,
      "Z": 0.161294515866436,
      "gap": -0.022984256937510494,
      "belowNominalEdge": false,
      "err": 3.730349362740526e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.080647257933218,
          "total": 0.4808269602570258,
          "purity": 0.167726156391289
        },
        {
          "tau": 10,
          "lowest": 0.080647257933218,
          "total": 0.38692630635096964,
          "purity": 0.20843053731287325
        },
        {
          "tau": 100,
          "lowest": 0.080647257933218,
          "total": 0.08272037863884742,
          "purity": 0.974938210635126
        },
        {
          "tau": 1000,
          "lowest": 0.080647257933218,
          "total": 0.080647257933218,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.080647257933218,
          "total": 0.080647257933218,
          "purity": 1
        }
      ]
    },
    {
      "label": "square_16",
      "d": 0.8,
      "m": 42,
      "e": 0.10966144859434834,
      "Z": 0.7209077470610551,
      "gap": 0.03931772944405032,
      "belowNominalEdge": true,
      "err": 2.220446049250313e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.36045387353052755,
          "total": 0.4786893009110605,
          "purity": 0.753001733785354
        },
        {
          "tau": 10,
          "lowest": 0.36045387353052755,
          "total": 0.4006663331177432,
          "purity": 0.8996360406068895
        },
        {
          "tau": 100,
          "lowest": 0.36045387353052755,
          "total": 0.3604538736325852,
          "purity": 0.9999999997168635
        },
        {
          "tau": 1000,
          "lowest": 0.36045387353052755,
          "total": 0.36045387353052755,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.36045387353052755,
          "total": 0.36045387353052755,
          "purity": 1
        }
      ]
    },
    {
      "label": "square_32",
      "d": 0.8,
      "m": 146,
      "e": 0.10900009812950584,
      "Z": 0.732254418211388,
      "gap": 0.03907724117781308,
      "belowNominalEdge": true,
      "err": 3.8191672047105385e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.366127209105694,
          "total": 0.47871549721676265,
          "purity": 0.7648116913581167
        },
        {
          "tau": 10,
          "lowest": 0.366127209105694,
          "total": 0.40083690361343677,
          "purity": 0.9134069388450908
        },
        {
          "tau": 100,
          "lowest": 0.366127209105694,
          "total": 0.366127209705903,
          "purity": 0.9999999983606545
        },
        {
          "tau": 1000,
          "lowest": 0.366127209105694,
          "total": 0.366127209105694,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.366127209105694,
          "total": 0.366127209105694,
          "purity": 1
        }
      ]
    },
    {
      "label": "square_64",
      "d": 0.8,
      "m": 546,
      "e": 0.10899779124503839,
      "Z": 0.7323341036732665,
      "gap": 0.039076402394149,
      "belowNominalEdge": true,
      "err": 4.707345624410664e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.36616705183663323,
          "total": 0.4787155884550661,
          "purity": 0.7648947739895938
        },
        {
          "tau": 10,
          "lowest": 0.36616705183663323,
          "total": 0.4008373289878351,
          "purity": 0.9135053682780776
        },
        {
          "tau": 100,
          "lowest": 0.36616705183663323,
          "total": 0.36616705203222044,
          "purity": 0.9999999994658525
        },
        {
          "tau": 1000,
          "lowest": 0.36616705183663323,
          "total": 0.36616705183663323,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.36616705183663323,
          "total": 0.36616705183663323,
          "purity": 1
        }
      ]
    },
    {
      "label": "chain_512",
      "d": 0.8,
      "m": 258,
      "e": 0.27823320655667594,
      "Z": 0.6767849274875342,
      "gap": 0.1020524467156756,
      "belowNominalEdge": true,
      "err": 6.217248937900877e-15,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.3383924637437671,
          "total": 0.4621480257449604,
          "purity": 0.7322166165230171
        },
        {
          "tau": 10,
          "lowest": 0.3383924637437671,
          "total": 0.3422659130755517,
          "purity": 0.9886829240546382
        },
        {
          "tau": 100,
          "lowest": 0.3383924637437671,
          "total": 0.3383924637437671,
          "purity": 1
        },
        {
          "tau": 1000,
          "lowest": 0.3383924637437671,
          "total": 0.3383924637437671,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.3383924637437671,
          "total": 0.3383924637437671,
          "purity": 1
        }
      ]
    },
    {
      "label": "power_0.5",
      "d": 0.8,
      "m": 513,
      "e": 0.2805179166509175,
      "Z": 0.6653286078902816,
      "gap": 0.10292332625102185,
      "belowNominalEdge": true,
      "err": 2.398081733190338e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.3326643039451408,
          "total": 0.4628400630888295,
          "purity": 0.718745697433921
        },
        {
          "tau": 10,
          "lowest": 0.3326643039451408,
          "total": 0.3360882399822754,
          "purity": 0.9898123896351888
        },
        {
          "tau": 100,
          "lowest": 0.3326643039451408,
          "total": 0.3326643039451408,
          "purity": 1
        },
        {
          "tau": 1000,
          "lowest": 0.3326643039451408,
          "total": 0.3326643039451408,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.3326643039451408,
          "total": 0.3326643039451408,
          "purity": 1
        }
      ]
    },
    {
      "label": "power_1",
      "d": 0.8,
      "m": 513,
      "e": 0.13768155664952042,
      "Z": 0.718856908479055,
      "gap": 0.04954567480832961,
      "belowNominalEdge": true,
      "err": 4.263256414560601e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.3594284542395275,
          "total": 0.47667936172221276,
          "purity": 0.7540256262426277
        },
        {
          "tau": 10,
          "lowest": 0.3594284542395275,
          "total": 0.38394555292575905,
          "purity": 0.9361443347906878
        },
        {
          "tau": 100,
          "lowest": 0.3594284542395275,
          "total": 0.3594284542395289,
          "purity": 0.9999999999999961
        },
        {
          "tau": 1000,
          "lowest": 0.3594284542395275,
          "total": 0.3594284542395275,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.3594284542395275,
          "total": 0.3594284542395275,
          "purity": 1
        }
      ]
    },
    {
      "label": "power_1.5",
      "d": 0.8,
      "m": 513,
      "e": 0.04784464952089218,
      "Z": 0.8244619232026513,
      "gap": 0.01701803186238382,
      "belowNominalEdge": true,
      "err": 3.197442310920451e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.41223096160132566,
          "total": 0.4832294382239949,
          "purity": 0.8530750177729056
        },
        {
          "tau": 10,
          "lowest": 0.41223096160132566,
          "total": 0.4373083553774987,
          "purity": 0.9426551231692671
        },
        {
          "tau": 100,
          "lowest": 0.41223096160132566,
          "total": 0.4122309616048279,
          "purity": 0.9999999999915041
        },
        {
          "tau": 1000,
          "lowest": 0.41223096160132566,
          "total": 0.41223096160132566,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.41223096160132566,
          "total": 0.41223096160132566,
          "purity": 1
        }
      ]
    },
    {
      "label": "random_0",
      "d": 0.4,
      "m": 513,
      "e": -0.0323801372465482,
      "Z": 0.091329778931466,
      "gap": -0.011402142242474822,
      "belowNominalEdge": false,
      "err": 3.019806626980426e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.045664889465733,
          "total": 0.46755479762353136,
          "purity": 0.09766745993803648
        },
        {
          "tau": 10,
          "lowest": 0.045664889465733,
          "total": 0.2216032908074249,
          "purity": 0.20606593566074868
        },
        {
          "tau": 100,
          "lowest": 0.045664889465733,
          "total": 0.06201434675146094,
          "purity": 0.736360082107246
        },
        {
          "tau": 1000,
          "lowest": 0.045664889465733,
          "total": 0.04566488950425738,
          "purity": 0.9999999991563676
        },
        {
          "tau": 10000,
          "lowest": 0.045664889465733,
          "total": 0.045664889465733,
          "purity": 1
        }
      ]
    },
    {
      "label": "random_0",
      "d": 0.6,
      "m": 513,
      "e": 0.021822222305478256,
      "Z": 0.47228291653108845,
      "gap": 0.007736481971668319,
      "belowNominalEdge": true,
      "err": 8.79296635503124e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.23614145826554422,
          "total": 0.4737945420000584,
          "purity": 0.4984047669031931
        },
        {
          "tau": 10,
          "lowest": 0.23614145826554422,
          "total": 0.32418655150586523,
          "purity": 0.7284122588326182
        },
        {
          "tau": 100,
          "lowest": 0.23614145826554422,
          "total": 0.236163402346744,
          "purity": 0.9999070809406466
        },
        {
          "tau": 1000,
          "lowest": 0.23614145826554422,
          "total": 0.23614145826554422,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.23614145826554422,
          "total": 0.23614145826554422,
          "purity": 1
        }
      ]
    },
    {
      "label": "random_1",
      "d": 0.4,
      "m": 513,
      "e": 0.0000711696766746428,
      "Z": 0.018486083200978252,
      "gap": 0.000025162504348807957,
      "belowNominalEdge": true,
      "err": 1.5987211554602254e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.009243041600489126,
          "total": 0.46577724457843633,
          "purity": 0.0198443391300809
        },
        {
          "tau": 10,
          "lowest": 0.009243041600489126,
          "total": 0.1865032596842258,
          "purity": 0.04955967856078652
        },
        {
          "tau": 100,
          "lowest": 0.009243041600489126,
          "total": 0.01162636801184897,
          "purity": 0.7950067975716161
        },
        {
          "tau": 1000,
          "lowest": 0.009243041600489126,
          "total": 0.009243041600489126,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.009243041600489126,
          "total": 0.009243041600489126,
          "purity": 1
        }
      ]
    },
    {
      "label": "random_1",
      "d": 0.6,
      "m": 513,
      "e": 0.020519745273833045,
      "Z": 0.32755048935605935,
      "gap": 0.007273529988570671,
      "belowNominalEdge": true,
      "err": 6.217248937900877e-15,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.16377524467802967,
          "total": 0.4741912389741389,
          "purity": 0.3453780483847394
        },
        {
          "tau": 10,
          "lowest": 0.16377524467802967,
          "total": 0.32095886832292037,
          "purity": 0.5102686382644319
        },
        {
          "tau": 100,
          "lowest": 0.16377524467802967,
          "total": 0.1771101041911038,
          "purity": 0.9247086462176903
        },
        {
          "tau": 1000,
          "lowest": 0.16377524467802967,
          "total": 0.16377524467802967,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.16377524467802967,
          "total": 0.16377524467802967,
          "purity": 1
        }
      ]
    },
    {
      "label": "random_2",
      "d": 0.4,
      "m": 513,
      "e": 0.0013973949672738684,
      "Z": 0.019372642347940023,
      "gap": 0.0004941400573634791,
      "belowNominalEdge": true,
      "err": 2.6645352591003757e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.009686321173970011,
          "total": 0.4653717897205361,
          "purity": 0.020814156310993447
        },
        {
          "tau": 10,
          "lowest": 0.009686321173970011,
          "total": 0.20131188685965198,
          "purity": 0.04811599218044683
        },
        {
          "tau": 100,
          "lowest": 0.009686321173970011,
          "total": 0.014576885874703828,
          "purity": 0.6644986629674644
        },
        {
          "tau": 1000,
          "lowest": 0.009686321173970011,
          "total": 0.009686321173970011,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.009686321173970011,
          "total": 0.009686321173970011,
          "purity": 1
        }
      ]
    },
    {
      "label": "random_2",
      "d": 0.6,
      "m": 513,
      "e": 0.02362356200234217,
      "Z": 0.35027983617388303,
      "gap": 0.008377000749498098,
      "belowNominalEdge": true,
      "err": 5.329070518200751e-15,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.17513991808694152,
          "total": 0.47369962217285894,
          "purity": 0.36972779772036796
        },
        {
          "tau": 10,
          "lowest": 0.17513991808694152,
          "total": 0.328402733306854,
          "purity": 0.5333083446759674
        },
        {
          "tau": 100,
          "lowest": 0.17513991808694152,
          "total": 0.18536056699321593,
          "purity": 0.9448607162134518
        },
        {
          "tau": 1000,
          "lowest": 0.17513991808694152,
          "total": 0.17513991808694152,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.17513991808694152,
          "total": 0.17513991808694152,
          "purity": 1
        }
      ]
    },
    {
      "label": "random_3",
      "d": 0.4,
      "m": 513,
      "e": -0.016471223388787593,
      "Z": 0.023861754273511053,
      "gap": -0.005811516063475075,
      "belowNominalEdge": false,
      "err": 8.348877145181177e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.011930877136755526,
          "total": 0.46689161116326805,
          "purity": 0.025553847727162095
        },
        {
          "tau": 10,
          "lowest": 0.011930877136755526,
          "total": 0.20057310592761138,
          "purity": 0.05948393271160435
        },
        {
          "tau": 100,
          "lowest": 0.011930877136755526,
          "total": 0.01797509351249227,
          "purity": 0.663744927305321
        },
        {
          "tau": 1000,
          "lowest": 0.011930877136755526,
          "total": 0.011930877136758111,
          "purity": 0.9999999999997834
        },
        {
          "tau": 10000,
          "lowest": 0.011930877136755526,
          "total": 0.011930877136755526,
          "purity": 1
        }
      ]
    },
    {
      "label": "random_3",
      "d": 0.6,
      "m": 513,
      "e": 0.008654857145154793,
      "Z": 0.35679740461216175,
      "gap": 0.003063271704222048,
      "belowNominalEdge": true,
      "err": 3.552713678800501e-14,
      "rows": [
        {
          "tau": 1,
          "lowest": 0.17839870230608088,
          "total": 0.4747805850233197,
          "purity": 0.3757497840761928
        },
        {
          "tau": 10,
          "lowest": 0.17839870230608088,
          "total": 0.3350428342957471,
          "purity": 0.5324653567985453
        },
        {
          "tau": 100,
          "lowest": 0.17839870230608088,
          "total": 0.1830077773514518,
          "purity": 0.974814867913949
        },
        {
          "tau": 1000,
          "lowest": 0.17839870230608088,
          "total": 0.17839870230608088,
          "purity": 1
        },
        {
          "tau": 10000,
          "lowest": 0.17839870230608088,
          "total": 0.17839870230608088,
          "purity": 1
        }
      ]
    }
  ],
  "cont": [
    {
      "d": 0.4,
      "e": 2.083936806056814e-7,
      "Z": 0.00001636694333596542,
      "inverseGap": 13572518.33571572
    },
    {
      "d": 0.5,
      "e": 0.0001109563451540104,
      "Z": 0.005547980542128393,
      "inverseGap": 25490.99730424764
    },
    {
      "d": 0.6,
      "e": 0.005935856921675385,
      "Z": 0.17378241974791508,
      "inverseGap": 476.14471848448613
    },
    {
      "d": 0.8,
      "e": 0.10899779120111149,
      "Z": 0.7323341060957607,
      "inverseGap": 25.590892178919397
    }
  ],
  "maxMomentError": 1.1723955140041653e-13
}
```
