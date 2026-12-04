# PCT55 — outgoing continuum, radiation onset and finite footprint

2026-12-04. Manager handoff. Model-specific falsifiable prediction / numerical certificate, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Not a fundamental discovery; no notification.

Preflight: AGENTS.md, research state/log/protocol/continuity excerpts, BOARD M55 (critical-threshold continuum footprint lane; no phase-slip duplication), latest Cathedral summary PASS 47237151743 (unrelated to this calculation), PCT54 commit a52761cfb654e796c4eb604929ead25b9fdfe0ba (bare sonic sector fails under conservative displacement coupling), PCT49 ring obstruction and PCT52 finite footprint recovered from history. Other specialists' full auxiliary archives not exhaustively checked. This experiment changes from closed finite bath to initially quiescent infinite-line field and smooth pulse. It is a prescribed-speed diagnostic, NOT an autonomous mobile contact solution; no arithmetic inputs.

Hypothesis: radiation is absent below a physically determined propagation threshold, and finite contact width can hide the onset. Test linear real field u on R with u_tt+g^2 u-c^2 u_xx+b u_xxxx=f, g,c>0,b>=0, source f=A h(t) a_sigma(x-Vt) with Gaussian normalized spatial profile a_sigma, h=sin^2(pi t/T) on [0,T], zero outside. A=1 in nondimensional units. With length ell and time tau, g in tau^-1, c in ell/tau, b in ell^4/tau^2, sigma in ell; V in ell/tau. If u has displacement units U, A has U ell/tau^2. Unit mass per length absorbed in energy normalization. Positive energy E=1/2 integral (u_t^2+g^2u^2+c^2u_x^2+b u_xx^2) dx, exact dE/dt=integral f u_t dx by integration by parts, and no dissipation other than outgoing transport. The prescribed speed and switching require external work, no claim of autonomous energy/momentum conservation for the field alone. b>0 is a dispersive effective model without a finite signal front; b=0 has finite characteristic speed c (Gaussian source itself has tails).

Fourier convention uhat(k)=integral u exp(-ikx) dx. Omega=sqrt(g^2+c^2 k^2+b k^4). F(k)=A exp(-sigma^2 k^2/2). Exact retarded solution from zero initial field gives final free energy E(T)=1/(4pi) integral_0^infinity |F(k)|^2 (|I_T(Omega-kV)|^2+|I_T(Omega+kV)|^2) dk, where I_T(w)=integral_0^T h(t) exp(iwt)dt. Its magnitude equals absolute value of T[.5 sinc(x)+.25 sinc(x+pi)+.25 sinc(x-pi)], x=wT/2. Parseval yields integral |I_T|^2 dw/(2pi)=3T/8; for nondegenerate isolated positive roots of Omega=kV, the approximate identity |I_T|^2/(3T/8) -> 2pi delta. Thus the steady pulse-normalized deposited power P=A^2/2 sum_roots exp(-sigma^2 k^2)/|Omega'(k)-V|, and P=0 below min positive phase velocity. Away from tangencies this is a weak-limit result (Gaussian decay and no nonintegrable off-resonance terms); at the tangency formula not asserted. For b=0, Vcrit=c (infimum at infinity), k*=g/sqrt(V^2-c^2) above threshold, P=A^2 V/[2(V^2-c^2)] exp[-sigma^2 g^2/(V^2-c^2)]. At positive width the onset is exponentially suppressed, not a universal square-root law. For b>0, Vcrit=sqrt(c^2+2g sqrt(b)), finite minimizing k=(g^2/b)^(1/4), two real positive roots above threshold; roots squared solve b y^2-(V^2-c^2)y+g^2=0. Independent observable: at fixed V>c and b=0, log(P(sigma1)/P(sigma2))=-(sigma1^2-sigma2^2)g^2/(V^2-c^2); calibrate g,c and widths independently, measure pulse work or outgoing field energy after source off. Conventional wave-radiation prediction, not a claim that all emitted energy is irreversible; no 1/2 threshold or zeta input.

Executed local V8 numerical quadrature, 30 continuum pulse calculations and four independent Fourier-mode Verlet work-ledger simulations (five random material draws, each sub- and super-threshold; quartic power-law dispersion control, subthreshold and width controls). Initial 900-duration experiment failed the 1.5% resolved-power convergence assertion (3.8895% max deviation); increased observation length and quadrature resolution without weakening assertions. All assertions in the refined run succeeded. Relative power comparison only where predicted P>1e-4; tiny powers and exactly tangential roots not certified by that metric. Work ledger and dynamics-to-exact errors normalized by max(1,expected), not relative for near-zero energies. Full output:
```json
{
  "rows": [
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.25,
      "V": 0.72,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [],
      "power": 0,
      "measured": 3.756063440075279e-14
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.25,
      "V": 0.82,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [
        6.111111111111135
      ],
      "power": 1.2261679258256886,
      "measured": 1.2262084307100931
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.25,
      "V": 0.85,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [
        3.8297084310253573
      ],
      "power": 2.059831552685575,
      "measured": 2.0598062415703913
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.25,
      "V": 0.95,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [
        2.1469801604867738
      ],
      "power": 1.3565822481611838,
      "measured": 1.3565793714472234
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.25,
      "V": 1.2,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [
        1.2298373876248847
      ],
      "power": 0.6823494772151778,
      "measured": 0.6823492682940676
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.5,
      "V": 0.72,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [],
      "power": 0,
      "measured": 1.1929240789506965e-14
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.5,
      "V": 0.82,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [
        6.111111111111135
      ],
      "power": 0.0011155351699327454,
      "measured": 0.0011182243097430304
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.5,
      "V": 0.85,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [
        3.8297084310253573
      ],
      "power": 0.13168062560927948,
      "measured": 0.13169366827337742
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.5,
      "V": 0.95,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [
        2.1469801604867738
      ],
      "power": 0.5715992012172437,
      "measured": 0.5715976378212247
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.5,
      "V": 1.2,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [
        1.2298373876248847
      ],
      "power": 0.5138586391548206,
      "measured": 0.5138581762908353
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.8,
      "V": 0.72,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [],
      "power": 0,
      "measured": 3.630785251854722e-15
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.8,
      "V": 0.82,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [
        6.111111111111135
      ],
      "power": 5.273082461879362e-10,
      "measured": 5.370959620295744e-10
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.8,
      "V": 0.85,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [
        3.8297084310253573
      ],
      "power": 0.0004318743834381686,
      "measured": 0.0004323248351928415
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.8,
      "V": 0.95,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [
        2.1469801604867738
      ],
      "power": 0.09470092453199719,
      "measured": 0.09470315945479114
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.8,
      "V": 1.2,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 0.8,
      "roots": [
        1.2298373876248847
      ],
      "power": 0.2848814721385339,
      "measured": 0.28488130663283623
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0.03,
      "s": 0.5,
      "V": 0.95,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 1.0104707703170603,
      "roots": [],
      "power": 0,
      "measured": 5.2538609070465025e-12
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0.03,
      "s": 0.5,
      "V": 1.15,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 1.0104707703170603,
      "roots": [
        1.3921145442049694,
        4.562018971443782
      ],
      "power": 0.6311439387707929,
      "measured": 0.6311437610428012
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0.03,
      "s": 0.5,
      "V": 1.35,
      "T": 3600,
      "dk": 0.000125,
      "vcrit": 1.0104707703170603,
      "roots": [
        1.025326906912952,
        6.193978640633739
      ],
      "power": 0.4636662431006067,
      "measured": 0.4636660713167729
    },
    {
      "g": 1.31390960928984,
      "c": 0.8783699620049447,
      "b": 0.032742416018154474,
      "s": 0.3947287701070309,
      "V": 1.0050361474605933,
      "T": 3600,
      "dk": 0.00012499988349016787,
      "vcrit": 1.1167068305117704,
      "roots": [],
      "power": 0,
      "measured": 2.438255632124173e-13
    },
    {
      "g": 1.31390960928984,
      "c": 0.8783699620049447,
      "b": 0.032742416018154474,
      "s": 0.3947287701070309,
      "V": 1.3400481966141244,
      "T": 3600,
      "dk": 0.00012499988349016787,
      "vcrit": 1.1167068305117704,
      "roots": [
        1.3370675111845327,
        5.430712244006095
      ],
      "power": 0.5665092747276114,
      "measured": 0.5665092721706685
    },
    {
      "g": 0.9507343920413405,
      "c": 1.0212944966275246,
      "b": 0.030401974997948854,
      "s": 0.6268733333796264,
      "V": 1.055184514417369,
      "T": 3600,
      "dk": 0.00012499949834694895,
      "vcrit": 1.172427238241521,
      "roots": [],
      "power": 0,
      "measured": 3.5337391876775053e-13
    },
    {
      "g": 0.9507343920413405,
      "c": 1.0212944966275246,
      "b": 0.030401974997948854,
      "s": 0.6268733333796264,
      "V": 1.4069126858898253,
      "T": 3600,
      "dk": 0.00012499949834694895,
      "vcrit": 1.172427238241521,
      "roots": [
        0.9988212957118292,
        5.459093244609004
      ],
      "power": 0.5427805814347872,
      "measured": 0.5427797960779789
    },
    {
      "g": 0.9945063673425466,
      "c": 0.8106180300470441,
      "b": 0.015669882555957883,
      "s": 0.6779132664203644,
      "V": 0.8566964816029897,
      "T": 3600,
      "dk": 0.0001249991491147496,
      "vcrit": 0.9518849795588774,
      "roots": [],
      "power": 0,
      "measured": 1.7934497355704236e-13
    },
    {
      "g": 0.9945063673425466,
      "c": 0.8106180300470441,
      "b": 0.015669882555957883,
      "s": 0.6779132664203644,
      "V": 1.142261975470653,
      "T": 3600,
      "dk": 0.0001249991491147496,
      "vcrit": 0.9518849795588774,
      "roots": [
        1.260207129989269,
        6.304240386800851
      ],
      "power": 0.4604114246407288,
      "measured": 0.46041057729953916
    },
    {
      "g": 1.0613233192358167,
      "c": 0.882993151107803,
      "b": 0.027572902131360023,
      "s": 0.32669654972851275,
      "V": 0.9576204250185777,
      "T": 3600,
      "dk": 0.00012499977451397036,
      "vcrit": 1.0640226944650863,
      "roots": [],
      "power": 0,
      "measured": 7.123983470464483e-13
    },
    {
      "g": 1.0613233192358167,
      "c": 0.882993151107803,
      "b": 0.027572902131360023,
      "s": 0.32669654972851275,
      "V": 1.2768272333581037,
      "T": 3600,
      "dk": 0.00012499977451397036,
      "vcrit": 1.0640226944650863,
      "roots": [
        1.177519759065711,
        5.427980308901199
      ],
      "power": 0.746756173348627,
      "measured": 0.7467564714591621
    },
    {
      "g": 1.3532960627693682,
      "c": 0.9921016387175768,
      "b": 0.01589322166284546,
      "s": 0.5916051603853703,
      "V": 1.0361658949784343,
      "T": 3600,
      "dk": 0.00012499937591206579,
      "vcrit": 1.151295438864927,
      "roots": [],
      "power": 0,
      "measured": 3.1687883695188764e-14
    },
    {
      "g": 1.3532960627693682,
      "c": 0.9921016387175768,
      "b": 0.01589322166284546,
      "s": 0.5916051603853703,
      "V": 1.3815545266379123,
      "T": 3600,
      "dk": 0.00012499937591206579,
      "vcrit": 1.151295438864927,
      "roots": [
        1.4330519238066801,
        7.490743421386055
      ],
      "power": 0.3918438784547563,
      "measured": 0.39184347217637416
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.25,
      "V": 0.95,
      "T": 1800,
      "dk": 0.0000625,
      "vcrit": 0.8,
      "roots": [
        2.1469801604867738
      ],
      "power": 1.3565822481611838,
      "measured": 1.356570741443563
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.25,
      "V": 0.95,
      "T": 7200,
      "dk": 0.0000625,
      "vcrit": 0.8,
      "roots": [
        2.1469801604867738
      ],
      "power": 1.3565822481611838,
      "measured": 1.3565815289804588
    }
  ],
  "dynamics": [
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.5,
      "V": 0.72,
      "T": 60,
      "dt": 0.01,
      "E": 0.0002607891370711294,
      "W": 0.00026077418867665397,
      "expected": 0.00026119983380130967,
      "maxerr": 0.000013549123106859629
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0,
      "s": 0.5,
      "V": 1.2,
      "T": 60,
      "dt": 0.01,
      "E": 11.525116769329601,
      "W": 11.52480237314147,
      "expected": 11.524611120773189,
      "maxerr": 0.00031439618813067227
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0.03,
      "s": 0.5,
      "V": 1.35,
      "T": 60,
      "dt": 0.01,
      "E": 10.419004591618389,
      "W": 10.418753444488832,
      "expected": 10.418591656392163,
      "maxerr": 0.00025114712955698337
    },
    {
      "g": 1.1,
      "c": 0.8,
      "b": 0.03,
      "s": 0.5,
      "V": 1.35,
      "T": 60,
      "dt": 0.005,
      "E": 10.418694879297364,
      "W": 10.418632097228057,
      "expected": 10.418591656392163,
      "maxerr": 0.00006278206930687702
    }
  ],
  "maxRel": 0.0024106275469981675,
  "maxClosed": 5.2538609070465025e-12,
  "maxWork": 0.00002728041621846754,
  "maxDyn": 0.0000438755417526512
}
```

Reproduce using Node.js:
```javascript
function pct55(){
const pi=Math.PI, sinc=x=>Math.abs(x)<1e-8?1-x*x/6:Math.sin(x)/x;
const I=(w,T)=>{let x=w*T/2;return T*(.5*sinc(x)+.25*sinc(x+pi)+.25*sinc(x-pi));};
const omega=(k,g,c,b)=>Math.sqrt(g*g+c*c*k*k+b*k**4);
function pred(g,c,b,s,V){
let d=V*V-c*c, roots=[];
if(b===0){if(d>0)roots=[g/Math.sqrt(d)];}
else if(d>2*g*Math.sqrt(b)){let D=Math.sqrt(d*d-4*b*g*g);roots=[Math.sqrt(2*g*g/(d+D)),Math.sqrt((d+D)/(2*b))];}
return {vcrit:Math.sqrt(c*c+2*g*Math.sqrt(b)),roots,power:roots.reduce((P,k)=>P+Math.exp(-s*s*k*k)/(2*Math.abs((c*c*k+2*b*k**3)/omega(k,g,c,b)-V)),0)};
}
function run(g,c,b,s,V,T,dk=.000125){
let K=10/s,N=Math.ceil(K/dk);dk=K/N;let e=0;
for(let j=0;j<=N;j++){let k=j*dk,o=omega(k,g,c,b),a=I(o-k*V,T),z=I(o+k*V,T);e+=(j===0||j===N?.5:1)*Math.exp(-s*s*k*k)*(a*a+z*z);}
let P=e*dk/(4*pi)/(3*T/8);
return {g,c,b,s,V,T,dk,...pred(g,c,b,s,V),measured:P};
}
let rows=[];
for(let s of [.25,.5,.8])for(let V of [.72,.82,.85,.95,1.2])rows.push(run(1.1,.8,0,s,V,3600));
for(let V of [.95,1.15,1.35])rows.push(run(1.1,.8,.03,.5,V,3600));
let seed=551204;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;}
for(let j=0;j<5;j++){let g=.8+.6*rng(),c=.6+.5*rng(),b=.01+.03*rng(),s=.3+.4*rng(),vc=Math.sqrt(c*c+2*g*Math.sqrt(b));for(let f of [.9,1.2])rows.push(run(g,c,b,s,vc*f,3600));}
for(let T of [1800,7200])rows.push(run(1.1,.8,0,.25,.95,T,.0000625));
function dyn(g,c,b,s,V,T,dt){
const dk=.03,N=401;let a=new Float64Array(N),z=a.slice(),u=a.slice(),v=a.slice(),f=a.slice(),h=a.slice(),o=a.slice(),F=a.slice(),k=a.slice();
for(let j=0;j<N;j++){k[j]=j*dk;o[j]=omega(k[j],g,c,b);F[j]=Math.exp(-.5*s*s*k[j]**2);}
const w=j=>j===0||j===N-1?.5:1;
let W=0,maxerr=0;
function force(t){let env=Math.sin(pi*t/T)**2;for(let j=0;j<N;j++){let ph=k[j]*V*t;f[j]=F[j]*env*Math.cos(ph);h[j]=-F[j]*env*Math.sin(ph);}}
function ledger(){let E=0,p=0;for(let j=0;j<N;j++){E+=w(j)*(u[j]**2+v[j]**2+o[j]**2*(a[j]**2+z[j]**2));p+=w(j)*(u[j]*f[j]+v[j]*h[j]);}return [E*dk/(2*pi),p*dk/pi];}
let steps=Math.round(T/dt);dt=T/steps;force(0);let last=0;
for(let i=0;i<steps;i++){for(let j=0;j<N;j++){u[j]+=.5*dt*(f[j]-o[j]**2*a[j]);v[j]+=.5*dt*(h[j]-o[j]**2*z[j]);a[j]+=dt*u[j];z[j]+=dt*v[j];}
force((i+1)*dt);for(let j=0;j<N;j++){u[j]+=.5*dt*(f[j]-o[j]**2*a[j]);v[j]+=.5*dt*(h[j]-o[j]**2*z[j]);}
let [E,p]=ledger();W+=dt*(last+p)/2;last=p;maxerr=Math.max(maxerr,Math.abs(E-W));}
let expected=0;for(let j=0;j<N;j++)expected+=w(j)*F[j]**2*(I(o[j]-k[j]*V,T)**2+I(o[j]+k[j]*V,T)**2);
expected*=dk/(4*pi);
return {g,c,b,s,V,T,dt,E:ledger()[0],W,expected,maxerr};
}
let dynamics=[dyn(1.1,.8,0,.5,.72,60,.01),dyn(1.1,.8,0,.5,1.2,60,.01),dyn(1.1,.8,.03,.5,1.35,60,.01),dyn(1.1,.8,.03,.5,1.35,60,.005)];
let resolved=rows.filter(r=>r.power>1e-4),maxRel=Math.max(...resolved.map(r=>Math.abs(r.measured/r.power-1))),maxClosed=Math.max(...rows.filter(r=>r.roots.length===0).map(r=>r.measured)),maxWork=Math.max(...dynamics.map(r=>r.maxerr/Math.max(1,r.expected))),maxDyn=Math.max(...dynamics.map(r=>Math.abs(r.E-r.expected)/Math.max(1,r.expected)));
if(maxRel>.015||maxClosed>1e-5||maxWork>.004||maxDyn>.004)throw Error(JSON.stringify({maxRel,maxClosed,maxWork,maxDyn}));
return {rows,dynamics,maxRel,maxClosed,maxWork,maxDyn};
}
console.log(JSON.stringify(pct55(),null,2));
```

Limitations: prescribed source trajectory/amplitude and material parameters, Gaussian tails, linear field, no reciprocal recoil or self-organized logarithmic geometry, effective b>0 dispersion not relativistic, no independent lab validation. Continuum integration truncated at k=10/sigma (Gaussian-suppressed tail), not interval certified. Work test uses a discrete Fourier quadrature and finite duration, not an infinite-time escape measurement. Long-time limit excludes degenerate roots and exact threshold. Random controls vary material constants, not spatially disordered media. No prime statistics or zeta modes are generated, and the threshold is material-dependent. No claim of novel fundamental physics or falsification of the broader hypothesis. Manager audit requested: normalization of spectral power, boundary work and simple-root limit; distinguish external source diagnostic from autonomous PCT54 model. RESUME HERE: test reciprocal recoil with finite-energy moving source and outgoing continuum, checking conserved momentum and whether a dressed state dynamically forms, rather than more prescribed-speed scans; coordinate with scattering and cone-energy lanes. Preserve schedules and prior records. No protected workflow edits.
