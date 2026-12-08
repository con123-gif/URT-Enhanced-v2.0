# PCT154 — moving-source lattice radiation and alias-resolved thresholds
2026-12-08. Manager handoff, P1/G1 OPEN. Scoped model result only; no fundamental discovery. Preflight: AGENTS, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, CI summary 47999066329 (unrelated PASS), BOARD M156 tail, PCT153 a7eb385b. Prior PCT153 established reciprocal moving probe work and exact quiescent no-force state. This is a distinct driven small-amplitude nonzero source positive control for wave emission; it is NOT autonomous or a proof of stopping. M156 retains threshold moving-port lane. Historical archive and full registry not inspected; no novelty claim. No modifications to existing notes, gates, workflow or schedules.

Hypothesis: a moving source has a sharp universal velocity onset of energy radiation. Test independently calibrated dispersion of a nearest-neighbor elastic chain and spatial sampling. Unit mass, lattice spacing and mean spring stiffness; physical speed unit a sqrt(K/m). Hamiltonian of medium H=Σ(p_j²+K_j(q_{j+1}-q_j)²)/2. External force f_j(t)=W(t) g'(j-X), X=.37+vt, g normalized Gaussian width s, W=sin²(pi t/T). Periodize and remove instantaneous spatial mean so no translation zero mode. Then dH/dt=Σ f_j p_j. No primes, zeta or target exponent inputs. In uniform chain ω(k)=2|sin(k/2)|. Poisson sampling gives force mode Σ_m i(k+2πm) exp[-s²(k+2πm)²/2] exp[-i(k+2πm)X] W(t). Exact final energy from rest equals Σ_{k≠0}|∫fhat_k(t)e^{iωt}dt|²/(2N), obtained by Duhamel and real-field conjugacy. The no-alias m=0 continuum-interpolated force admits resonant positive speeds in [2/π,1] (unit lattice), while lattice aliases m≠0 admit lower velocities: each positive m gives a continuous ratio ω/(k+2πm) from zero at k=0 to a positive maximum. Gaussian weights suppress higher aliases but do not vanish. Thus sub-band radiation is physically possible without changing material, via spatial sampling. Finite time gives broadened resonance, not a sharp cutoff. For a generic nonuniform spring distribution no Bloch k is conserved. Bench prediction: vary contact width and translation speed on calibrated elastic lattice; measure deposited wave energy after smooth turn-off, verify work ledger; narrower force profile permits extra reciprocal-lattice radiation. External drive, not spontaneous energy extraction. Compare uniform, shuffled power-law, random springs at matched arithmetic mean; not matched effective acoustic speed, force norm across widths, or material impedance. One disorder seed, selected parameters, finite time/size, numerical aliases truncated, no long-time convergence, no lab/CI. Real-space force evaluation and modal formulas independently implemented but share model. No arbitrary half imposed.

Replay: save as pct154.js and run node pct154.js. Executed V8. 
~~~javascript
function experiment(){
const P=Math.PI,N=256,T=80,vs=[.3,.5,.7,.85,1.1,1.4],widths=[.25,.8],rng=s=>()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296);
function exact(v,s,alias){let E=0; const sinc=x=>Math.abs(x)<1e-8?1:Math.sin(x)/x;
for(let n=1;n<N;n++){let k=2*P*(n<=N/2?n:n-N)/N,w=2*Math.abs(Math.sin(k/2)),re=0,im=0;
for(let m=alias?-8:0;m<=(alias?8:0);m++){let K=k+2*P*m,z=(w-K*v)*T/2,A=T*(.5*sinc(z)+.25*sinc(z+P)+.25*sinc(z-P)),B=K*Math.exp(-s*s*K*K/2)*A,phase=z-K*.37;re-=B*Math.sin(phase);im+=B*Math.cos(phase)}
E+=(re*re+im*im)/(2*N)}
return E}
function run(v,s,kind,dt,seed){let r=rng(seed),K=Array.from({length:N},(_,i)=>kind==="uniform"?1:kind==="power"?((i+1)/N)**(-.45):Math.exp(r()-.5));if(kind==="power")for(let i=N-1;i>0;i--){let j=Math.floor(r()*(i+1));[K[i],K[j]]=[K[j],K[i]]}let avg=K.reduce((a,b)=>a+b)/N;K=K.map(x=>x/avg);
let q=new Float64Array(N),p=new Float64Array(N),f=new Float64Array(N),a=new Float64Array(N),b=new Float64Array(N),work=0,prev=0,err=0,peak=0,E=0;
function force(t){f.fill(0);let X=.37+v*t,W=Math.sin(P*t/T)**2,base=Math.floor(X),radius=Math.ceil(9*s)+1,mean=0;for(let j=base-radius;j<=base+radius;j++){let x=j-X,F=-x/(s*s)*Math.exp(-x*x/(2*s*s))/(Math.sqrt(2*P)*s)*W;f[(j%N+N)%N]+=F;mean+=F/N}for(let i=0;i<N;i++){f[i]-=mean;b[i]=K[i]*(q[(i+1)%N]-q[i])}for(let i=0;i<N;i++)a[i]=b[i]-b[(i+N-1)%N]+f[i]}
force(0);for(let n=1;n<=Math.round(T/dt);n++){for(let i=0;i<N;i++){p[i]+=dt*a[i]/2;q[i]+=dt*p[i]}force(n*dt);let pow=0;E=0;for(let i=0;i<N;i++){p[i]+=dt*a[i]/2;pow+=f[i]*p[i];E+=p[i]**2/2+b[i]**2/(2*K[i])}work+=dt*(prev+pow)/2;prev=pow;peak=Math.max(peak,E);err=Math.max(err,Math.abs(E-work))}
if(err/Math.max(peak,1e-12)>.002)throw Error("energy ledger");return {v,s,kind,seed,dt,E,relativeLedger:err/Math.max(peak,1e-12)}}
let spectra=[],rows=[];for(let s of widths)for(let v of vs){let full=exact(v,s,true),noalias=exact(v,s,false);spectra.push({s,v,full,noalias});for(let kind of ["uniform","random","power"])rows.push(run(v,s,kind,.02,154));}
for(let s of widths)for(let v of [.3,.85,1.4])rows.push(run(v,s,"uniform",.01,154));
let uniform=rows.filter(x=>x.kind==="uniform"),maxAbs=Math.max(...uniform.map(x=>Math.abs(x.E-exact(x.v,x.s,true)))),maxRel=Math.max(...uniform.map(x=>Math.abs(x.E-exact(x.v,x.s,true))/Math.max(1,exact(x.v,x.s,true))));if(maxRel>.005)throw Error("modal mismatch "+maxRel);return {spectra,rows,maxAbs,maxRel,maxLedger:Math.max(...rows.map(x=>x.relativeLedger))}}
console.log(JSON.stringify(experiment(),null,2))
~~~
Output:
~~~json
{
  "spectra": [
    {
      "s": 0.25,
      "v": 0.3,
      "full": 82.62904805256854,
      "noalias": 0.052119559865669685
    },
    {
      "s": 0.25,
      "v": 0.5,
      "full": 107.45575810847001,
      "noalias": 0.12936784309535138
    },
    {
      "s": 0.25,
      "v": 0.7,
      "full": 135.57582888888547,
      "noalias": 135.57009785262926
    },
    {
      "s": 0.25,
      "v": 0.85,
      "full": 171.1002210004388,
      "noalias": 171.10021065285164
    },
    {
      "s": 0.25,
      "v": 1.1,
      "full": 8.246691984611095,
      "noalias": 8.246671051946555
    },
    {
      "s": 0.25,
      "v": 1.4,
      "full": 0.23703199911897385,
      "noalias": 0.2370318278994274
    },
    {
      "s": 0.8,
      "v": 0.3,
      "full": 0.052006069268793365,
      "noalias": 0.0517758905311313
    },
    {
      "s": 0.8,
      "v": 0.5,
      "full": 0.15500594255536324,
      "noalias": 0.12726671868109415
    },
    {
      "s": 0.8,
      "v": 0.7,
      "full": 2.0241704613467397,
      "noalias": 2.024155942667797
    },
    {
      "s": 0.8,
      "v": 0.85,
      "full": 28.120678311534824,
      "noalias": 28.12067829113416
    },
    {
      "s": 0.8,
      "v": 1.1,
      "full": 6.937073221683276,
      "noalias": 6.937073222623378
    },
    {
      "s": 0.8,
      "v": 1.4,
      "full": 0.2322263936321389,
      "noalias": 0.23222639367723152
    }
  ],
  "rows": [
    {
      "v": 0.3,
      "s": 0.25,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.02,
      "E": 82.62951083608104,
      "relativeLedger": 0.00010021490868764064
    },
    {
      "v": 0.3,
      "s": 0.25,
      "kind": "random",
      "seed": 154,
      "dt": 0.02,
      "E": 92.60105554876706,
      "relativeLedger": 0.00013501382640726563
    },
    {
      "v": 0.3,
      "s": 0.25,
      "kind": "power",
      "seed": 154,
      "dt": 0.02,
      "E": 73.67715793120615,
      "relativeLedger": 0.0001923395059682189
    },
    {
      "v": 0.5,
      "s": 0.25,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.02,
      "E": 107.4597145329046,
      "relativeLedger": 0.00017954107345476218
    },
    {
      "v": 0.5,
      "s": 0.25,
      "kind": "random",
      "seed": 154,
      "dt": 0.02,
      "E": 118.95669538632872,
      "relativeLedger": 0.00027504594687774464
    },
    {
      "v": 0.5,
      "s": 0.25,
      "kind": "power",
      "seed": 154,
      "dt": 0.02,
      "E": 88.16730033736917,
      "relativeLedger": 0.0002644821421672314
    },
    {
      "v": 0.7,
      "s": 0.25,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.02,
      "E": 135.59195632131622,
      "relativeLedger": 0.00019351695856951017
    },
    {
      "v": 0.7,
      "s": 0.25,
      "kind": "random",
      "seed": 154,
      "dt": 0.02,
      "E": 144.28632188907355,
      "relativeLedger": 0.00023023225587735143
    },
    {
      "v": 0.7,
      "s": 0.25,
      "kind": "power",
      "seed": 154,
      "dt": 0.02,
      "E": 159.05186796875182,
      "relativeLedger": 0.0002057828736919767
    },
    {
      "v": 0.85,
      "s": 0.25,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.02,
      "E": 171.13599850233356,
      "relativeLedger": 0.00012597520828820587
    },
    {
      "v": 0.85,
      "s": 0.25,
      "kind": "random",
      "seed": 154,
      "dt": 0.02,
      "E": 174.37041660305638,
      "relativeLedger": 0.00013056619895418988
    },
    {
      "v": 0.85,
      "s": 0.25,
      "kind": "power",
      "seed": 154,
      "dt": 0.02,
      "E": 135.09316403919453,
      "relativeLedger": 0.00013099677020488536
    },
    {
      "v": 1.1,
      "s": 0.25,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.02,
      "E": 8.24795760580322,
      "relativeLedger": 0.00003281053891006629
    },
    {
      "v": 1.1,
      "s": 0.25,
      "kind": "random",
      "seed": 154,
      "dt": 0.02,
      "E": 9.822639959017092,
      "relativeLedger": 0.00012328234278968236
    },
    {
      "v": 1.1,
      "s": 0.25,
      "kind": "power",
      "seed": 154,
      "dt": 0.02,
      "E": 10.317235451547107,
      "relativeLedger": 0.00019126834924897747
    },
    {
      "v": 1.4,
      "s": 0.25,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.02,
      "E": 0.23703411324915982,
      "relativeLedger": 0.00041866706063008966
    },
    {
      "v": 1.4,
      "s": 0.25,
      "kind": "random",
      "seed": 154,
      "dt": 0.02,
      "E": 1.2156384786448389,
      "relativeLedger": 0.00025079737005603695
    },
    {
      "v": 1.4,
      "s": 0.25,
      "kind": "power",
      "seed": 154,
      "dt": 0.02,
      "E": 1.6938998212816507,
      "relativeLedger": 0.00022762423326687012
    },
    {
      "v": 0.3,
      "s": 0.8,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.02,
      "E": 0.052005972558009504,
      "relativeLedger": 0.000016121166298623083
    },
    {
      "v": 0.3,
      "s": 0.8,
      "kind": "random",
      "seed": 154,
      "dt": 0.02,
      "E": 0.12940208828966152,
      "relativeLedger": 0.00002170710469419959
    },
    {
      "v": 0.3,
      "s": 0.8,
      "kind": "power",
      "seed": 154,
      "dt": 0.02,
      "E": 0.17853380932554047,
      "relativeLedger": 0.0000226294518716838
    },
    {
      "v": 0.5,
      "s": 0.8,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.02,
      "E": 0.15498956711716624,
      "relativeLedger": 0.00004210522826255459
    },
    {
      "v": 0.5,
      "s": 0.8,
      "kind": "random",
      "seed": 154,
      "dt": 0.02,
      "E": 0.5998923680043982,
      "relativeLedger": 0.00005142204486327724
    },
    {
      "v": 0.5,
      "s": 0.8,
      "kind": "power",
      "seed": 154,
      "dt": 0.02,
      "E": 0.8457951703960892,
      "relativeLedger": 0.00005697748175887181
    },
    {
      "v": 0.7,
      "s": 0.8,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.02,
      "E": 2.0232026419291236,
      "relativeLedger": 0.00010994376399452228
    },
    {
      "v": 0.7,
      "s": 0.8,
      "kind": "random",
      "seed": 154,
      "dt": 0.02,
      "E": 7.704863784206807,
      "relativeLedger": 0.00010686020600498923
    },
    {
      "v": 0.7,
      "s": 0.8,
      "kind": "power",
      "seed": 154,
      "dt": 0.02,
      "E": 14.611020151004192,
      "relativeLedger": 0.00008765570166041197
    },
    {
      "v": 0.85,
      "s": 0.8,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.02,
      "E": 28.11201969746899,
      "relativeLedger": 0.00009654512489566994
    },
    {
      "v": 0.85,
      "s": 0.8,
      "kind": "random",
      "seed": 154,
      "dt": 0.02,
      "E": 53.938699381874365,
      "relativeLedger": 0.00007824028039172486
    },
    {
      "v": 0.85,
      "s": 0.8,
      "kind": "power",
      "seed": 154,
      "dt": 0.02,
      "E": 49.236588452300154,
      "relativeLedger": 0.00005806617863983586
    },
    {
      "v": 1.1,
      "s": 0.8,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.02,
      "E": 6.937994857368748,
      "relativeLedger": 0.00001953849633513516
    },
    {
      "v": 1.1,
      "s": 0.8,
      "kind": "random",
      "seed": 154,
      "dt": 0.02,
      "E": 4.449079373853185,
      "relativeLedger": 0.0000686783380085542
    },
    {
      "v": 1.1,
      "s": 0.8,
      "kind": "power",
      "seed": 154,
      "dt": 0.02,
      "E": 3.85691117308166,
      "relativeLedger": 0.00007012951049755642
    },
    {
      "v": 1.4,
      "s": 0.8,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.02,
      "E": 0.23222840003236522,
      "relativeLedger": 0.000008830908435666483
    },
    {
      "v": 1.4,
      "s": 0.8,
      "kind": "random",
      "seed": 154,
      "dt": 0.02,
      "E": 0.6095805531581171,
      "relativeLedger": 0.00009339979492555938
    },
    {
      "v": 1.4,
      "s": 0.8,
      "kind": "power",
      "seed": 154,
      "dt": 0.02,
      "E": 0.6658777667589136,
      "relativeLedger": 0.00013809434987303762
    },
    {
      "v": 0.3,
      "s": 0.25,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.01,
      "E": 82.62916367269646,
      "relativeLedger": 0.00002505270925170681
    },
    {
      "v": 0.85,
      "s": 0.25,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.01,
      "E": 171.10916383945553,
      "relativeLedger": 0.00003148572958592297
    },
    {
      "v": 1.4,
      "s": 0.25,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.01,
      "E": 0.23703252764356472,
      "relativeLedger": 0.00010462795178032137
    },
    {
      "v": 0.3,
      "s": 0.8,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.01,
      "E": 0.05200604508987427,
      "relativeLedger": 0.000004030401171849194
    },
    {
      "v": 0.85,
      "s": 0.8,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.01,
      "E": 28.118514067441748,
      "relativeLedger": 0.000024131816402972434
    },
    {
      "v": 1.4,
      "s": 0.8,
      "kind": "uniform",
      "seed": 154,
      "dt": 0.01,
      "E": 0.2322268952252793,
      "relativeLedger": 0.0000022087215712928715
    }
  ],
  "maxAbs": 0.03577750189475637,
  "maxRel": 0.00047813138077917915,
  "maxLedger": 0.00041866706063008966
}
~~~
RESUME HERE: Test reciprocal free probe with nonzero vertical preload perturbation and calibrated alias coupling; distinguish initial preparation energy from horizontal work. Compare lattice spacing and continuum limit at fixed physical source width. No substantial discovery or broad falsification, no notification. Manager review requested via this note.