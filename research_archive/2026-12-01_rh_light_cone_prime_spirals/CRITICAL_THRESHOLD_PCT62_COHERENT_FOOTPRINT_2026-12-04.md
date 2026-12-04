# PCT62 — coherent extended radiation port: dark-mode criterion and detuning control
2026-12-04. Scoped CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for analytical model; local executed numerical consistency checks; independent audit outstanding. P1/G1 OPEN. No notification.

Preflight: root AGENTS, state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cf (headers), board e2cadbe7 M62 (tail), PCT61 commit ad3426f49a9b46d0f694e065daa373dc35f11764 (distributed independent radiation ports). Board mentions PCT48 audit of above-gap embedded modes at form-factor zeros; attempted short SHA 8b7907af fetch failed 422, so only manager's scope recovered. PCT54–60 conversation reports checked for overlap; raw files not all retrieved. CI unrelated root verdict PASS at 18bbdc0 run 47294981579, 08:32 UTC. User's current independent physics mandate supersedes Cathedral queue; no edits to other lanes or schedules. Board M62 retains M61 continuum-footprint assignment. This is the coherent-port contrast to PCT61 independent ports and follow-up on PCT48's unresolved embedded modes, not a redo of static fields or isolated damping exponent.

## Physical hypothesis
Can a shared, propagating wave channel cancel its outgoing flux even with positive-width coupling? If so, does that cancellation independently generate an arithmetic spectrum or instead require separate resonance tuning? PCT61 no-dark result used independent ports and local nonnegative losses; it need not apply to a coherent common bath. Known analogous giant-atom waveguide interference: https://doi.org/10.1103/PhysRevResearch.6.013301 and https://doi.org/10.1103/PhysRevResearch.6.013279 ; continuous coupling discussion https://doi.org/10.1103/1d3w-g932 (abstracts/results consulted). No novelty claim.

## Exact conservative model
Use a unit-mass harmonic coordinate q with independent bare frequency Omega>0, a common infinite line u, real nonnegative compact support f on [0,1], integral f=1. Normalize length by physical port width L, time by L/c, line mass density by mu and energy by mu c^2 L; u and q are length coordinates (q rescaled by sqrt(M/(mu L)) for physical oscillator mass M). g is dimensionless velocity coupling in this normalized action. No prime/zeta input, no half threshold. Lagrangian
Lagr = (qdot^2-Omega^2 q^2)/2 + integral (u_t^2-u_x^2)/2 dx + g q integral f u_t dx.
Canonical field momentum u_t+gqf; positive conserved energy E=(qdot^2+Omega^2 q^2)/2+integral(u_t^2+u_x^2)/2 dx (coupling cancels in energy). No spatial momentum claim: fixed footprint selects location. Reciprocal equations:
qddot+Omega^2 q=g integral f u_t dx;
u_tt-u_xx=-g f qdot.
Local energy work cancels the oscillator work; no external driving after initial preparation. On initially quiescent line, q(0)=1,v(0)=0, retarded d'Alembert gives
u_t(x,t)=-g/2 integral f(y) v(t-|x-y|)dy,
u_x(x,t)=g/2 integral sign(x-y) f(y) v(t-|x-y|)dy,
where v(t<0)=0. Thus exact reduced dynamics
qddot+Omega^2 q=-kappa integral integral f(x)f(y) v(t-|x-y|)dxdy,
kappa=g^2/2.
This is causal, not a local damping assumption. A physical energy observer can independently integrate outgoing flux at both ends plus remaining line/oscillator energy.

## Exact embedded-mode criterion
Let K(s)=integral integral f(x) f(y) exp(-s |x-y|)dxdy, D(s)=s^2+Omega^2+kappa s K(s). At real positive frequency omega, Re K(i omega)=|integral f(x)exp(i omega x)dx|^2; hence Im D(i omega)=kappa omega |fhat(omega)|^2. For g nonzero, a localized finite-energy time harmonic with q nonzero exists iff fhat(omega)=0 AND Re D(i omega)=0. Necessity: the free oscillatory exterior on each half-line has infinite energy unless zero there; its outgoing amplitude is proportional to fhat(plus/minus omega). Sufficiency: outgoing Green solution is identically zero outside footprint when both transforms vanish, finite on its compact support, and satisfies oscillator equation if D=0. Complex conjugate generates a real mode. This excludes nonzero-frequency localized modes with q=0 as the free homogeneous line has none. Not a statement about static zero-energy constants or universal convergence rates.

Uniform f=1 gives K(s)=2(s-1+exp(-s))/s^2, removable at 0. The form-factor zeros are omega_n=2pi n, n positive integer. There K=2/(i omega_n), so D(i omega_n)=Omega^2-omega_n^2+g^2. Exact tuning condition Omega^2=omega_n^2-g^2>0. An arbitrary oscillator frequency does not self-adjust to this. Every integer n satisfying the inequality is equally eligible (including 1, primes and composites), and for one fixed oscillator at most one n meets it. This is a tunable arithmetic harmonic ladder, not a logarithmic spectrum.

For f(x) proportional to exp(a x), a real nonzero, the transform is proportional to (exp(a+i omega)-1)/(a+i omega), never zero for real omega. For f=2x, integration by parts shows a putative nonzero-frequency zero would require exp(i omega)(1-i omega)=1, impossible by absolute value. Both controls therefore have no embedded nonzero-frequency bound state for any bare frequency, not merely for selected scan points. Positive width alone neither guarantees nor excludes localization: the coherent coupling shape and independent resonance condition matter. Random profile numerical control not asserted zero-free universally.

For uniform tuned case, Laplace q is (s+kappa K(s))/D(s) from initial v=0,q=1. At s=i omega_n the residue is Omega^2/[2(omega_n^2+kappa)] because K'= -4/s^2 there, D'=2s-2kappa/s. The bound-mode cosine amplitude is Omega^2/(omega_n^2+kappa), measured against initial unit displacement. This is a pole contribution, not an independent proof of decay of all remaining terms. The fraction of initial energy in the oscillator is not simply amplitude squared because the dressed frequency differs from the bare frequency. All-pass conservation does not impose half energy.

## Executed time-domain controls
JavaScript method of steps, midpoint quadrature for spatial f (positive point weights on cell centers), RK4 for q and v with linear interpolation of delayed v; instantaneous same-cell weight included in all stages. Reconstruct u_t/u_x directly at final and intermediate times from retarded solution using interleaved receiver grid. Two independent resolutions N=200,400; dimensionless horizon 80; g=2; prepared initial conditions; controls flat n=1,2,3,4, bare stiffness detuning corresponding to omega_n+.35, normalized exponential, power 2x, seeded random 8-cell profile, uncoupled oscillator. 15 integrations per execution, two executions (first inspection then exact replay for archive). The baseline Omega is deliberately tuned analytically, not evidence of spontaneous selection. All assertions passed both executions. Max relative energy ledger discrepancy 0.0019139831893106862, max absolute bound-amplitude discrepancy 0.0008794392361246572, max refinement change in late mean oscillator energy fraction 0.0016016779392147296. Fine uniform n=1 late mean oscillator fraction 0.772845786505311; exponential 0.0000015620758118248812; power 0.00000102248624662674; random 0.45191002338935315; detuned flat 0.5593138832696315. The random and detuned cases have finite-time retention only; no asymptotic claim from those numerics. amp is least-squares at nominal omega_n, not a blind frequency estimate; pred applies only to flat tuned coupled cases, not controls. form likewise at nominal frequency, not necessarily actual oscillator response frequency. Ledger spatial partition outside [0,1] approximates a physical detector; total energy tested at t=10,80 rather than continuously. No independent PDE discretization, formal convergence estimate, CI replay or laboratory test yet.

~~~javascript
function experiment(){
 const g=2,kappa=g*g/2,T=80;
 function make(N,kind){
  let p=new Float64Array(N),seed=621204;const random=[];
  for(let i=0;i<8;i++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;random.push(.2+2*seed/4294967296);}
  let sum=0;for(let j=0;j<N;j++){let x=(j+.5)/N;p[j]=kind==='exp'?Math.exp(2*x):kind==='power'?2*x:kind==='random'?random[Math.floor(x*8)]:1;sum+=p[j];}
  for(let j=0;j<N;j++)p[j]/=sum;return p;
 }
 function simulate(N,kind,n,detune=0,coupled=true){
  const dt=1/N,M=T*N,p=make(N,kind),w=new Float64Array(N),q=new Float64Array(M+1),v=new Float64Array(M+1);
  const omega=2*Math.PI*n,om2=omega*omega-g*g+(detune?2*omega*detune+detune*detune:0),K=coupled?kappa:0,gg=coupled?g:0;
  for(let j=0;j<N;j++){let s=0;for(let a=0;a<N-j;a++)s+=p[a]*p[a+j];w[j]=j===0?s:2*s;}
  q[0]=1;
  for(let i=0;i<M;i++){
   let A=0,B=0,C=0;
   for(let j=1;j<N;j++){let z=i-j;const a=z>=0?v[z]:0,b=z+1>=0?v[z+1]:0;A+=w[j]*a;B+=w[j]*(a+b)/2;C+=w[j]*b;}
   const acc=(qq,vv,mem)=>-om2*qq-K*(w[0]*vv+mem);
   let a1=v[i],b1=acc(q[i],v[i],A);
   let a2=v[i]+dt*b1/2,b2=acc(q[i]+dt*a1/2,a2,B);
   let a3=v[i]+dt*b2/2,b3=acc(q[i]+dt*a2/2,a3,B);
   let a4=v[i]+dt*b3,b4=acc(q[i]+dt*a3,a4,C);
   q[i+1]=q[i]+dt*(a1+2*a2+2*a3+a4)/6;v[i+1]=v[i]+dt*(b1+2*b2+2*b3+b4)/6;
  }
  const initial=om2/2;
  let late=0,amp=0,ss=0,cc=0,sc=0,ys=0,yc=0;
  for(let i=M-10*N;i<=M;i++){let s=Math.sin(omega*i*dt),c=Math.cos(omega*i*dt);ss+=s*s;cc+=c*c;sc+=s*c;ys+=q[i]*s;yc+=q[i]*c;late+=(v[i]**2+om2*q[i]**2)/(2*initial);}
  amp=Math.hypot((ys*cc-yc*sc)/(ss*cc-sc*sc),(yc*ss-ys*sc)/(ss*cc-sc*sc));
  late/=(10*N+1);
  function ledger(m){
   let E=0,outer=0;
   for(let x=-m;x<=N+m;x++){
    let a=0,b=0;
    for(let j=0;j<N;j++){const d=x-j-.5,z=m-Math.abs(d),lo=Math.floor(z);const vv=lo>=0?(v[lo]+v[lo+1])/2:0;a+=p[j]*vv;b+=p[j]*Math.sign(d)*vv;}
    let en=gg*gg*(a*a+b*b)*dt/8;E+=en;if(x<0||x>N)outer+=en;
   }
   let osc=(v[m]**2+om2*q[m]**2)/2;return {error:Math.abs((E+osc)/initial-1),osc:osc/initial,out:outer/initial,inside:(E-outer)/initial};
  }
  let fr=0,fi=0;for(let j=0;j<N;j++){let z=omega*(j+.5)/N;fr+=p[j]*Math.cos(z);fi+=p[j]*Math.sin(z);}
  return {N,kind,n,detune,coupled,amp,late,form:fr*fr+fi*fi,pred:(omega*omega-g*g)/(omega*omega+kappa),ledger:[ledger(10*N),ledger(M)]};
 }
 let results=[];
 for(const spec of [['flat',1,0,true],['flat',2,0,true],['flat',3,0,true],['flat',4,0,true],['flat',1,.35,true],['exp',1,0,true],['power',1,0,true],['random',1,0,true],['flat',1,0,false]]) {
   results.push(simulate(200,...spec));
 }
 for(const spec of [['flat',1,0,true],['flat',4,0,true],['flat',1,.35,true],['exp',1,0,true],['power',1,0,true],['random',1,0,true]])results.push(simulate(400,...spec));
 const maxLedger=Math.max(...results.flatMap(r=>r.ledger.map(x=>x.error)));
 const maxBoundError=Math.max(...results.filter(r=>r.kind==='flat'&&!r.detune&&r.coupled).map(r=>Math.abs(r.amp-r.pred)));
 const refine=Math.max(...results.filter(r=>r.N===400).map(r=>Math.abs(r.late-results.find(s=>s.N===200&&s.kind===r.kind&&s.n===r.n&&s.detune===r.detune&&s.coupled===r.coupled).late)));
 if(!(maxLedger<.004&&maxBoundError<.015&&refine<.015&&results.find(r=>r.kind==='exp'&&r.N===400).late<.1&&results.find(r=>!r.coupled).late>.999))throw Error(JSON.stringify({maxLedger,maxBoundError,refine,results}));
 return {results,maxLedger,maxBoundError,refine};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Exact replay receipt
~~~json
{
  "results": [
    {
      "N": 200,
      "kind": "flat",
      "n": 1,
      "detune": 0,
      "coupled": true,
      "amp": 0.8553240218665168,
      "late": 0.7727993896110594,
      "form": 1.1013296571640246e-33,
      "pred": 0.855346458555119,
      "ledger": [
        {
          "error": 0.00003422039844735991,
          "osc": 0.7316223294682551,
          "out": 0.14463312618340837,
          "inside": 0.12371032394988922
        },
        {
          "error": 0.00008119086736235737,
          "osc": 0.7315834399849276,
          "out": 0.1446331333630324,
          "inside": 0.12370223578467757
        }
      ]
    },
    {
      "N": 200,
      "kind": "flat",
      "n": 2,
      "detune": 0,
      "coupled": true,
      "amp": 0.9623605881022641,
      "late": 0.938166586141643,
      "form": 3.360016668937912e-32,
      "pred": 0.9624797555810086,
      "ledger": [
        {
          "error": 0.00006455534031468702,
          "osc": 0.9263505981696138,
          "out": 0.03749647584655552,
          "inside": 0.03608837064351591
        },
        {
          "error": 0.0002937743608648624,
          "osc": 0.9261316336850816,
          "out": 0.03749648511708616,
          "inside": 0.03607810683696746
        }
      ]
    },
    {
      "N": 200,
      "kind": "flat",
      "n": 3,
      "detune": 0,
      "coupled": true,
      "amp": 0.982871339904286,
      "late": 0.9715338301172373,
      "form": 2.9578070974034596e-32,
      "pred": 0.983207659383355,
      "ledger": [
        {
          "error": 0.00012328291381347167,
          "osc": 0.9666239741048991,
          "out": 0.016767910377684846,
          "inside": 0.016484832603602582
        },
        {
          "error": 0.0007575114269019467,
          "osc": 0.9660023259643415,
          "out": 0.016767921256867,
          "inside": 0.016472241351889426
        }
      ]
    },
    {
      "N": 200,
      "kind": "flat",
      "n": 4,
      "detune": 0,
      "coupled": true,
      "amp": 0.9896516809882385,
      "late": 0.982532233374084,
      "form": 2.266646981973076e-33,
      "pred": 0.9905311202243632,
      "ledger": [
        {
          "error": 0.000268265271025081,
          "osc": 0.9809349026546753,
          "out": 0.009444226309075224,
          "inside": 0.009352605765224401
        },
        {
          "error": 0.0019139831893106862,
          "osc": 0.9793073582332814,
          "out": 0.009444241049574972,
          "inside": 0.009334417527832907
        }
      ]
    },
    {
      "N": 200,
      "kind": "flat",
      "n": 1,
      "detune": 0.35,
      "coupled": true,
      "amp": 0.4447236995353192,
      "late": 0.5593377956015888,
      "form": 1.1013296571640246e-33,
      "pred": 0.855346458555119,
      "ledger": [
        {
          "error": 0.000040437913191970765,
          "osc": 0.7363662201344955,
          "out": 0.16249357033290365,
          "inside": 0.10109977161940896
        },
        {
          "error": 0.00012268523398428766,
          "osc": 0.5699023784517414,
          "out": 0.4045543428349498,
          "inside": 0.025420593479324446
        }
      ]
    },
    {
      "N": 200,
      "kind": "exp",
      "n": 1,
      "detune": 0,
      "coupled": true,
      "amp": 0.0011462442818501114,
      "late": 0.0000015621652107071877,
      "form": 0.0920072353553827,
      "pred": 0.855346458555119,
      "ledger": [
        {
          "error": 0.00013101453863273438,
          "osc": 0.13298292364725453,
          "out": 0.8405137708060836,
          "inside": 0.026372291008029174
        },
        {
          "error": 0.00015307329647251677,
          "osc": 6.002756941372164e-7,
          "out": 0.9998462483015994,
          "inside": 7.812623390992172e-8
        }
      ]
    },
    {
      "N": 200,
      "kind": "power",
      "n": 1,
      "detune": 0,
      "coupled": true,
      "amp": 0.0008623256541548074,
      "late": 0.000001022155033428144,
      "form": 0.10132951738692075,
      "pred": 0.855346458555119,
      "ledger": [
        {
          "error": 0.0001325101706582954,
          "osc": 0.13283199071142876,
          "out": 0.8520108850732869,
          "inside": 0.015024614044626029
        },
        {
          "error": 0.00015302293018548685,
          "osc": 3.850323609961346e-7,
          "out": 0.9998465448036375,
          "inside": 4.723381602340402e-8
        }
      ]
    },
    {
      "N": 200,
      "kind": "random",
      "n": 1,
      "detune": 0,
      "coupled": true,
      "amp": 0.6536370321158126,
      "late": 0.45191556715152315,
      "form": 0.0041054089206636,
      "pred": 0.855346458555119,
      "ledger": [
        {
          "error": 0.00004298371586164418,
          "osc": 0.6935770764701558,
          "out": 0.19695790327054769,
          "inside": 0.10942203654343499
        },
        {
          "error": 0.00012592939848110607,
          "osc": 0.43694751693017175,
          "out": 0.516223495970369,
          "inside": 0.046703057700978184
        }
      ]
    },
    {
      "N": 200,
      "kind": "flat",
      "n": 1,
      "detune": 0,
      "coupled": false,
      "amp": 0.6052936013193192,
      "late": 0.9999998546472231,
      "form": 1.1013296571640246e-33,
      "pred": 0.855346458555119,
      "ledger": [
        {
          "error": 1.9380369309374146e-8,
          "osc": 0.9999999806196307,
          "out": 0,
          "inside": 0
        },
        {
          "error": 1.550429608032644e-7,
          "osc": 0.9999998449570392,
          "out": 0,
          "inside": 0
        }
      ]
    },
    {
      "N": 400,
      "kind": "flat",
      "n": 1,
      "detune": 0,
      "coupled": true,
      "amp": 0.8553440042930561,
      "late": 0.772845786505311,
      "form": 2.8479994681157464e-33,
      "pred": 0.855346458555119,
      "ledger": [
        {
          "error": 0.000007711449664271619,
          "osc": 0.7316194742428237,
          "out": 0.14464843901026883,
          "inside": 0.12372437529724307
        },
        {
          "error": 0.000013573377910969242,
          "osc": 0.731614540626368,
          "out": 0.14464843945854808,
          "inside": 0.1237234465371729
        }
      ]
    },
    {
      "N": 400,
      "kind": "flat",
      "n": 4,
      "detune": 0,
      "coupled": true,
      "amp": 0.9904587797903308,
      "late": 0.9841339113132987,
      "form": 3.329488566368279e-33,
      "pred": 0.9905311202243632,
      "ledger": [
        {
          "error": 0.000027777465989808903,
          "osc": 0.9811365855343886,
          "out": 0.009462709644742285,
          "inside": 0.00937292735487926
        },
        {
          "error": 0.0001645543258501636,
          "osc": 0.9810012230730452,
          "out": 0.009462710315959251,
          "inside": 0.009371512285145399
        }
      ]
    },
    {
      "N": 400,
      "kind": "flat",
      "n": 1,
      "detune": 0.35,
      "coupled": true,
      "amp": 0.44491797149223433,
      "late": 0.5593138832696315,
      "form": 2.8479994681157464e-33,
      "pred": 0.855346458555119,
      "ledger": [
        {
          "error": 0.00000916717877363915,
          "osc": 0.7363690898441455,
          "out": 0.16252197391767276,
          "inside": 0.10109976905940807
        },
        {
          "error": 0.00002427239657443181,
          "osc": 0.5698521895647483,
          "out": 0.4046754416646348,
          "inside": 0.02544809637404261
        }
      ]
    },
    {
      "N": 400,
      "kind": "exp",
      "n": 1,
      "detune": 0,
      "coupled": true,
      "amp": 0.0011462425924457643,
      "late": 0.0000015620758118248812,
      "form": 0.09200156003870576,
      "pred": 0.855346458555119,
      "ledger": [
        {
          "error": 0.00003221079434045926,
          "osc": 0.13299099832136146,
          "out": 0.840661527705339,
          "inside": 0.026315263178959155
        },
        {
          "error": 0.000037612828088895434,
          "osc": 6.001557935305701e-7,
          "out": 0.999961708715287,
          "inside": 7.830083053831286e-8
        }
      ]
    },
    {
      "N": 400,
      "kind": "power",
      "n": 1,
      "detune": 0,
      "coupled": true,
      "amp": 0.0008623182329801898,
      "late": 0.00000102248624662674,
      "form": 0.10132326700137355,
      "pred": 0.855346458555119,
      "ledger": [
        {
          "error": 0.00003258328444655234,
          "osc": 0.13284104593038462,
          "out": 0.8521087567933728,
          "inside": 0.015017613991796025
        },
        {
          "error": 0.00003760657816320734,
          "osc": 3.8510880410845435e-7,
          "out": 0.9999619609207897,
          "inside": 4.739224287781044e-8
        }
      ]
    },
    {
      "N": 400,
      "kind": "random",
      "n": 1,
      "detune": 0,
      "coupled": true,
      "amp": 0.6536487143454183,
      "late": 0.45191002338935315,
      "form": 0.004105155683608426,
      "pred": 0.855346458555119,
      "ledger": [
        {
          "error": 0.000009830211202932482,
          "osc": 0.6935555117296932,
          "out": 0.19699261205164778,
          "inside": 0.10944204600745591
        },
        {
          "error": 0.000025768195126674165,
          "osc": 0.4370866695581186,
          "out": 0.5163268982901829,
          "inside": 0.04656066395657201
        }
      ]
    }
  ],
  "maxLedger": 0.0019139831893106862,
  "maxBoundError": 0.0008794392361246572,
  "refine": 0.0016016779392147296
}
~~~

## Manager handoff / resume
PCT61 local independent-port obstruction survives but cannot be generalized to a coherent shared line. Here the common bath has an exact geometry-specific bound state even with extended footprint, but independent oscillator resonance tuning is indispensable and generic asymmetric profiles eliminate it. Known interference physics, not a fundamental RH discovery. Independent audit requested: check the sign and factor in retarded kernel, pole residue, compact-support mode condition and no-zero controls. A distinct next test could let the footprint width become a dynamical coordinate with its own kinetic/elastic energy and reciprocal coupling; determine whether radiation selects the tuning condition without adjusting bare frequency or setting the initial width there. Avoid another passive parameter sweep. No arithmetic-specific evidence; broader hypothesis remains open. Preserve all previous results.
