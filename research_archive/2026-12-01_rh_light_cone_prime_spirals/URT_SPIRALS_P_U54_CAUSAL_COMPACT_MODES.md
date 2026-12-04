# P-U54 — Causal wave-mediated oscillator interference and compact radiation cancellation
2026-12-04. Manager handoff; P1/G1 OPEN. Resume P-U53 (fedc62c50755dcc5a10f0f0c877054b13b732f0f), U52, U51: instantaneous electrostatic modes and correlations did not select a universal scale. Read root AGENTS, leading RESEARCH_STATE/RESEARCH_LOG, protocol/continuity, BOARD d2a59d12 (M60), leading URT_SPIRALS, SPIRAL_INTERACTIONS and SPIRAL_COMPUTATION. Local AGENTS absent; auxiliary file coverage incomplete. Latest preflight Cathedral CI PASS 47276360974 on 4c4c48f, unrelated to this independent model. User's latest physics-first mission supersedes Cathedral queue. One additive research note, no gate/registry/schedule/workflow/board change. Board suggests reciprocal screened optics; this is a simpler causal scalar wave surrogate, NOT a calculation of optical relative force or mobile charges. No direct RH/golden spiral test; the golden distance is only an explicitly prescribed comparison control.

## Physical hypothesis and exact prediction
Can a passive, local, reciprocal wave mediator create a nonradiating collective resonance spontaneously from a localized oscillator excitation, and is its spatial scale intrinsically golden or logarithmic? Use an infinite string displacement u(x,t) and two identical attached displacements q1,q2 at x=0,d. Hamiltonian H = (rho/2) integral [u_t^2 + c^2 u_x^2 + mu^2 u^2] dx + sum [m qdot_i^2/2 + kappa(q_i-u(x_i))^2/2]. Here rho mass per length, c speed, mu frequency, kappa force per displacement, m mass. H positive, local reciprocal coupling; dH/dt is boundary flux rho c^2 u_t u_x (zero for compact or finite-energy closed dynamics). Equations rho u_tt = rho c^2 u_xx - rho mu^2 u + sum kappa(q_i-u_i) delta(x-x_i); m qddot_i=-kappa(q_i-u_i). Hyperbolic continuum domain of dependence speed c; no instantaneous action between probes. Static massive Green function is screened on length c/mu; propagating waves require frequency omega>mu, with k_wave=sqrt(omega^2-mu^2)/c.

A compact nonzero time-harmonic mode, vanishing outside [0,d], requires by continuity u(0)=u(d)=0. Nonzero oscillator motion then requires omega=omega0=sqrt(kappa/m); nonzero interior wave requires omega0>mu. Thus u=A sin(k_wave x), k_wave d=n pi (positive integer n). The derivative jump rho c^2 [u_x]=-kappa q at each attachment fixes q1=-rho c^2 A k_wave/kappa and q2=-(-1)^n q1. Conversely those fields solve all equations exactly. For omega0<=mu the homogeneous interval Dirichlet solution is trivial, so no such nonzero compact mode. If bare oscillator frequencies differ, both endpoints cannot support the nonzero jumps at a single frequency; exact compact cancellation fails. Scope: compact single-frequency modes in this model, not all bound states, transient resonances or nonlinear mechanisms. Crucially distances d_n=n pi c/sqrt(omega0^2-mu^2) are arithmetic multiples of a material-dependent scale, not a geometric or prime-log ladder. A ratio phi between successive distances is impossible in this exact family since ratios of integer n are rational. This does not exclude golden approximants or other physical models. This is familiar interference/BIC physics, not a claim of literature novelty.

An initial displacement of oscillator 1 only (q1=1, all else zero) has exact energy kappa/2. For a normalized compact mode, the mass inner product determines projection. In units rho=c=m=1 (unless stated), the compact energy fraction is Q^2/(2Q^2+d/2), Q=-k_wave/kappa. At omega0=1, mu=0, d=pi, fraction=1/(2+pi/2)=0.2800495768. This is an exact projection fraction in the infinite continuum, not an assertion all other energy must leave a finite local window by a finite time. On a uniform grid h the exact compact mode requires kappa=mu^2+4 sin^2(n pi/(2J))/h^2, d=Jh, Q=-sin(n pi/J)/(h kappa). The finite-grid mass norm uses h sum sin^2. Standard velocity Verlet tracks this eigenmode with numerical frequency 2 asin(dt sqrt(kappa)/2)/dt. Initial displacement of one probe is not a prepared standing wave, whereas the compact controls explicitly prepare the eigenmode to check the code. No prime/zeta data or golden coefficient enters the baseline dynamics.

## Executed model and controls
19 local time-domain Hamiltonian runs, JS tool sandbox. Fixed outer endpoints more than 105 units from either probe, T=75, c=1, dt=.35h; continuum reflected fronts cannot return within the window. Monitor ordinary physical discrete H (not an exact time-discrete invariant), local H between probes plus an 8-unit margin, late time average t>=55, and receiver threshold 1e-4. Pre-front diagnostic samples t<d/c_max-0.5; finite-difference precursors are not a continuum causality violation. Spatially varying squared wave speed control is 1+.5(x/d)^2 between probes (generic power law, no prime data). Three seeded random receiver mass controls, uncoupled receiver, detuned distances, golden distance (comparison only), second harmonic, screened and screened-retuned controls, compact eigenmode and resolution checks. Baseline continuum tuning kappa=1; exact-lattice tuning explicitly performed as a numerical certificate rather than a discovery. All final assertions executed. A preliminary 14-run version used adjacent LCG seeds with almost identical first draws; replaced with separated seeds and eight discarded draws; preliminary baseline reproduced in final run. Three random masses are limited controls, not a statistical ensemble. Energy in a fixed local window includes transient radiation and possible noncompact/gapped or lattice-localized bound modes; cannot identify it solely with compact projection. No empirical test, no spectral statistics at high energy, no two-dimensional spiral geometry, no mobile sites, no nonlinear generation of geometry. The screened case can support additional bound modes below its gap; no assertion of pure compact trapping there.

## Numerical receipt
```json
[
  {
    "name": "continuum-pi",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 3.141592653589793,
    "k": 1,
    "m2": 1,
    "mu": 0,
    "E0": 0.5,
    "projection": null,
    "late": 0.28333852207270893,
    "err": 0.0027375671730643925,
    "early": 3.812276772822895e-7,
    "onset": 3.0695978219450266,
    "leak": 0.7147454712854261,
    "modeerr": null
  },
  {
    "name": "refined-pi",
    "h": 0.06544984694978735,
    "dt": 0.022907446432425572,
    "d": 3.141592653589793,
    "k": 1,
    "m2": 1,
    "mu": 0,
    "E0": 0.5,
    "projection": null,
    "late": 0.2815408371819441,
    "err": 0.0012191485780590483,
    "early": 2.3163227715342627e-9,
    "onset": 3.1841350541071547,
    "leak": 0.7175863533097933,
    "modeerr": null
  },
  {
    "name": "exact-lattice",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 3.141592653589793,
    "k": 0.9985729211479443,
    "m2": 1,
    "mu": 0,
    "E0": 0.49928646057397214,
    "projection": 0.2796973482924457,
    "late": 0.28356009922240233,
    "err": 0.002733474613196285,
    "early": 3.8016630936598933e-7,
    "onset": 3.0695978219450266,
    "leak": 0.7145262247405602,
    "modeerr": null
  },
  {
    "name": "exact-lattice-refined",
    "h": 0.06544984694978735,
    "dt": 0.022907446432425572,
    "d": 3.141592653589793,
    "k": 0.9996430774293315,
    "m2": 1,
    "mu": 0,
    "E0": 0.4998215387146657,
    "projection": 0.27996159696983614,
    "late": 0.2815966817676637,
    "err": 0.0012186923854706766,
    "early": 2.3146934994892816e-9,
    "onset": 3.1841350541071547,
    "leak": 0.7175307655812683,
    "modeerr": null
  },
  {
    "name": "detuned-short",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 2.356194490192345,
    "k": 1,
    "m2": 1,
    "mu": 0,
    "E0": 0.5,
    "projection": null,
    "late": 0.041292483450397724,
    "err": 0.0027375671730643925,
    "early": 1.0205794571093546e-7,
    "onset": 2.3365595361074085,
    "leak": 0.9695191404635874,
    "modeerr": null
  },
  {
    "name": "detuned-long",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 3.926990816987241,
    "k": 1,
    "m2": 1,
    "mu": 0,
    "E0": 0.5,
    "projection": null,
    "late": 0.08270156881085032,
    "err": 0.0027375671730643925,
    "early": 8.917453840959838e-7,
    "onset": 3.848451000647496,
    "leak": 0.9289020589991177,
    "modeerr": null
  },
  {
    "name": "golden-distance",
    "h": 0.13033855621321178,
    "dt": 0.045618494674624116,
    "d": 5.0832036923152595,
    "k": 1,
    "m2": 1,
    "mu": 0,
    "E0": 0.5,
    "projection": null,
    "late": 0.050522159692478814,
    "err": 0.00272332776552342,
    "early": 0.0000026969187012371637,
    "onset": 4.926797424859404,
    "leak": 0.9602549230433505,
    "modeerr": null
  },
  {
    "name": "generic-distance",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 4.71238898038469,
    "k": 1,
    "m2": 1,
    "mu": 0,
    "E0": 0.5,
    "projection": null,
    "late": 0.02181364778645926,
    "err": 0.0027375671730643925,
    "early": 0.0000016415661867389446,
    "onset": 4.581489286485114,
    "leak": 0.9844736981027982,
    "modeerr": null
  },
  {
    "name": "second-harmonic",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 6.283185307179586,
    "k": 0.9985729211479443,
    "m2": 1,
    "mu": 0,
    "E0": 0.49928646057397214,
    "projection": 0.19415265765674564,
    "late": 0.1988731948939394,
    "err": 0.002733474613196285,
    "early": 0.000006055623995291639,
    "onset": 6.093380751025203,
    "leak": 0.7995917996932016,
    "modeerr": null
  },
  {
    "name": "screened",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 3.141592653589793,
    "k": 1,
    "m2": 1,
    "mu": 0.65,
    "E0": 0.5,
    "projection": null,
    "late": 0.23124461280857112,
    "err": 0.0027352339322503916,
    "early": 3.703935680743065e-7,
    "onset": 3.0695978219450266,
    "leak": 0.783749431992575,
    "modeerr": null
  },
  {
    "name": "screened-retuned",
    "h": 0.12918851320641017,
    "dt": 0.04521597962224356,
    "d": 4.1340324226051255,
    "k": 0.999536306503906,
    "m2": 1,
    "mu": 0.65,
    "E0": 0.499768153251953,
    "projection": 0.17897280500455184,
    "late": 0.32451356027449657,
    "err": 0.0026911321466928095,
    "early": 0.0000012394697581091238,
    "onset": 4.024222186379677,
    "leak": 0.6742181994868993,
    "modeerr": null
  },
  {
    "name": "power-law-medium",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 3.141592653589793,
    "k": 1,
    "m2": 1,
    "mu": 0,
    "E0": 0.5,
    "projection": null,
    "late": 0.23697630001811962,
    "err": 0.002735058452517647,
    "early": 1.9889731880934574e-10,
    "onset": 2.8863382504856223,
    "leak": 0.7672046499827027,
    "modeerr": null
  },
  {
    "name": "uncoupled-receiver",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 3.141592653589793,
    "k": 1,
    "m2": 1,
    "mu": 0,
    "E0": 0.5,
    "projection": null,
    "late": 0.003949821159657933,
    "err": 0.0027375671730643925,
    "early": 0,
    "onset": null,
    "leak": 0.9941584592913777,
    "modeerr": null
  },
  {
    "name": "random-mass-1",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 3.141592653589793,
    "k": 1,
    "m2": 1.287037184042856,
    "mu": 0,
    "E0": 0.5,
    "projection": null,
    "late": 0.1840484158325126,
    "err": 0.0027375671730643925,
    "early": 2.9643809627396074e-7,
    "onset": 3.115412714809878,
    "leak": 0.8293609681365965,
    "modeerr": null
  },
  {
    "name": "random-mass-2",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 3.141592653589793,
    "k": 1,
    "m2": 1.0622784853447227,
    "mu": 0,
    "E0": 0.5,
    "projection": null,
    "late": 0.2761868728612011,
    "err": 0.0027375671730643925,
    "early": 3.5895133991111317e-7,
    "onset": 3.0695978219450266,
    "leak": 0.7233764729094279,
    "modeerr": null
  },
  {
    "name": "random-mass-3",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 3.141592653589793,
    "k": 1,
    "m2": 1.2672260760329663,
    "mu": 0,
    "E0": 0.5,
    "projection": null,
    "late": 0.1929876323854043,
    "err": 0.0027375671730643925,
    "early": 3.010595782793636e-7,
    "onset": 3.115412714809878,
    "leak": 0.8196028536162924,
    "modeerr": null
  },
  {
    "name": "compact-mode",
    "h": 0.1308996938995747,
    "dt": 0.045814892864851145,
    "d": 3.141592653589793,
    "k": 0.9985729211479443,
    "m2": 1,
    "mu": 0,
    "E0": 1.779999768974926,
    "projection": null,
    "late": 0.9997383633171903,
    "err": 0.0005239773747717225,
    "early": null,
    "onset": null,
    "leak": 4.745526466622613e-29,
    "modeerr": 1.8512968935624485e-14
  },
  {
    "name": "compact-refined",
    "h": 0.06544984694978735,
    "dt": 0.022907446432425572,
    "d": 3.141592653589793,
    "k": 0.9996430774293315,
    "m2": 1,
    "mu": 0,
    "E0": 1.7840472986852722,
    "projection": null,
    "late": 0.9999341322020293,
    "err": 0.00013114056269447616,
    "early": null,
    "onset": null,
    "leak": 3.6068451751092688e-28,
    "modeerr": 1.509903313490213e-14
  },
  {
    "name": "compact-screened",
    "h": 0.12918851320641017,
    "dt": 0.04521597962224356,
    "d": 4.1340324226051255,
    "k": 0.999536306503906,
    "m2": 1,
    "mu": 0.65,
    "E0": 1.6089429350045839,
    "projection": null,
    "late": 0.9997419768096147,
    "err": 0.000510859435367883,
    "early": null,
    "onset": null,
    "leak": 7.436938336119026e-29,
    "modeerr": 1.3988810110276972e-14
  }
]
```
Exact code to reproduce (save as u54.js; node u54.js):
```js
function experiment(){
 const pi=Math.PI,phi=(1+Math.sqrt(5))/2;
 const configs=[
 {name:"continuum-pi",n:24,J:24},{name:"refined-pi",n:48,J:48},
 {name:"exact-lattice",n:24,J:24,exact:true},{name:"exact-lattice-refined",n:48,J:48,exact:true},
 {name:"detuned-short",n:24,J:18},{name:"detuned-long",n:24,J:30},
 {name:"golden-distance",n:24,J:39,d:phi*pi},{name:"generic-distance",n:24,J:36},
 {name:"second-harmonic",n:24,J:48,harm:2,exact:true},
 {name:"screened",n:24,J:24,mu:.65},{name:"screened-retuned",n:24,J:32,d:pi/Math.sqrt(1-.65**2),mu:.65,exact:true},
 {name:"power-law-medium",n:24,J:24,power:true},{name:"uncoupled-receiver",n:24,J:24,free:true},
 {name:"random-mass-1",n:24,J:24,seed:54},{name:"random-mass-2",n:24,J:24,seed:20261204},{name:"random-mass-3",n:24,J:24,seed:314159},
 {name:"compact-mode",n:24,J:24,exact:true,compact:true},{name:"compact-refined",n:48,J:48,exact:true,compact:true},
 {name:"compact-screened",n:24,J:32,d:pi/Math.sqrt(1-.65**2),mu:.65,exact:true,compact:true}
 ];
 const rows=[];
 for(const cfg of configs){
 const h=cfg.d?cfg.d/cfg.J:pi/cfg.n,dt=.35*h,pad=Math.ceil(105/h),N=2*pad+cfg.J+1,a=pad,b=a+cfg.J,d=cfg.J*h,mu=cfg.mu||0,n=cfg.harm||1,theta=n*pi/cfg.J;
 const k=cfg.exact?mu**2+4/h**2*Math.sin(theta/2)**2:1;
 let seed=cfg.seed||1; const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 for(let j=0;j<8;j++)rng();
 const m2=cfg.seed?.7+.6*rng():1,k2=cfg.free?0:k;
 const u=new Float64Array(N),v=new Float64Array(N),F=new Float64Array(N),c2=new Float64Array(N-1);c2.fill(1);
 if(cfg.power)for(let j=a;j<b;j++)c2[j]=1+.5*((j-a+.5)/cfg.J)**2;
 let q1=1,q2=0,p1=0,p2=0;
 const qdark=-Math.sin(theta)/(h*k), parity=-Math.cos(n*pi);
 let norm=2*qdark*qdark;
 for(let j=1;j<cfg.J;j++)norm+=h*Math.sin(theta*j)**2;
 const projection=qdark*qdark/norm;
 if(cfg.compact){q1=qdark;q2=parity*qdark;for(let j=1;j<cfg.J;j++)u[a+j]=Math.sin(theta*j)}
 function accel(){for(let j=1;j<N-1;j++)F[j]=(c2[j]*(u[j+1]-u[j])-c2[j-1]*(u[j]-u[j-1]))/(h*h)-mu*mu*u[j];
 F[a]+=k*(q1-u[a])/h;F[b]+=k2*(q2-u[b])/h;
 return [-k*(q1-u[a]),-k2*(q2-u[b])/m2]}
 const localpad=Math.ceil(8/h);
 function energy(){let all=(p1*p1+m2*p2*p2+k*(q1-u[a])**2+k2*(q2-u[b])**2)/2,local=all,out=0;
 for(let j=1;j<N-1;j++){const z=h/2*(v[j]*v[j]+mu*mu*u[j]*u[j])+c2[j]/(2*h)*(u[j+1]-u[j])**2;all+=z;if(j>=a-localpad&&j<=b+localpad)local+=z;else out+=z}
 all+=c2[0]*u[1]**2/(2*h);out+=c2[0]*u[1]**2/(2*h);return [all,local,out]}
 let [f1,f2]=accel(),E0=energy()[0],err=0,early=0,onset=null,late=0,num=0,leak=0,modeerr=0;
 const steps=Math.round(75/dt);
 for(let s=1;s<=steps;s++){for(let j=1;j<N-1;j++){v[j]+=.5*dt*F[j];u[j]+=dt*v[j]}p1+=.5*dt*f1;p2+=.5*dt*f2;q1+=dt*p1;q2+=dt*p2;
 [f1,f2]=accel();for(let j=1;j<N-1;j++)v[j]+=.5*dt*F[j];p1+=.5*dt*f1;p2+=.5*dt*f2;
 const t=s*dt;if(t<d/Math.sqrt(cfg.power?1.5:1)-.5)early=Math.max(early,Math.abs(q2));
 if(onset===null&&Math.abs(q2)>1e-4)onset=t;
 if(s%10===0||s===steps){const [e,l,o]=energy();err=Math.max(err,Math.abs(e/E0-1));if(t>=55){late+=l/E0;num++}leak=Math.max(leak,o/E0);
 if(cfg.compact){const omega=2/dt*Math.asin(dt*Math.sqrt(k)/2);modeerr=Math.max(modeerr,Math.abs(q1/qdark-Math.cos(omega*t)),Math.abs(q2/(parity*qdark)-Math.cos(omega*t)))}}
 }
 const row={name:cfg.name,h,dt,d,k,m2,mu,E0,projection:cfg.exact&&!cfg.compact?projection:null,late:late/num,err,early:cfg.compact?null:early,onset:cfg.compact?null:onset,leak,modeerr:cfg.compact?modeerr:null};
 if(!(err<.004))throw Error(JSON.stringify(row));if(cfg.compact&&!(modeerr<1e-10&&leak<1e-12))throw Error(JSON.stringify(row));
 rows.push(row);
 }
 const by=Object.fromEntries(rows.map(r=>[r.name,r]));
 if(!(by["refined-pi"].early<by["continuum-pi"].early/10&&by["uncoupled-receiver"].early===0&&by["uncoupled-receiver"].onset===null&&Math.abs(by["exact-lattice-refined"].late-by["exact-lattice-refined"].projection)<.01&&by["golden-distance"].late<by["exact-lattice"].late))throw Error("control assertion failed");
 return rows;
}
console.log(JSON.stringify(experiment(),null,2));
```

## Interpretation / manager handoff
Causal interference alone is sufficient to store energy in an embedded compact mode with a precisely predictable phase condition; but that condition is set by the externally supplied oscillator frequency, distance, wave speed and mass gap. The golden distance was deliberately tested after the physical derivation, and it is not a resonant distance. Finite-window residuals are not asymptotic lifetimes. No autonomous logarithmic spectrum or critical energy threshold emerges. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact restricted compact-mode classification; simulation locally executed; independent audit and CI replay pending (Markdown embedded code, not registered in unrelated Cathedral CI). No fundamental discovery or general RH-as-physics falsification. Do not count ordinary dark-mode physics as discovery. Next: introduce movable attachment positions with a consistent reciprocal mechanical force and total-energy ledger; test whether wave-mediated motion drives a broad set of initial separations toward a resonance without imposed spacing or driving; compare screened and detuned controls and distinguish conservative trapping from true attraction. Preserve earlier notes.