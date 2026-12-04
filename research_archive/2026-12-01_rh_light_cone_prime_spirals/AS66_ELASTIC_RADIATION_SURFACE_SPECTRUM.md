# AS66 — spatial elastic receiver: surface condition selects radiated spectrum (2026-12-04)

Manager handoff: AS65 b43e2bdd89e15deb677934d3ae3bb21352da32c6; manager M61 BOARD.md arithmetic spectrum assignment microscopic collision and measured spectroscopy. Read root AGENTS, research state/log/protocol excerpts, continuity protocol, AS65 full file, board and arithmetic spectrum main file head/tail, directory index. Prior AS65 prescribed-path phase cancellation bound and finite receiver nonpersistence retained. AS64 reciprocal saddle cutoff is precedent, not rediscovered. Prior auxiliary notes not exhaustively recovered. Independent RH mandate takes priority over Cathedral queue; no protected files, board or schedules changed.

Physical hypothesis: an initially resting propagating elastic medium might allow reciprocal energy transfer while retaining a logarithmic saddle clock, or generate arithmetic-specific emitted modes without imposed frequencies. Test a pendulum coupled to the first displacement of a local acoustic chain. Dimensionless energy H=p²/2+1-cos x + sum m_i v_i²/2 + sum bonds (q_i-q_{i+1})²/2 + g q_0 sin² x. Fixed far end; near end either fixed to wall by a unit spring or free. Time unit sqrt(I/V0), displacement unit chosen so spring energy equals V0; m_i dimensionless inertial masses. All starts q=v=x=0, p=sqrt(2(2-d)). No imposed prime, zeta, log frequency, golden constants or post-start driving. Material profile choices are investigator decisions. Four power-law and six random mass profiles at first 12 sites, uniform tail; equal input total energy. This is finite local reciprocal mechanics, not a model of fundamental spacetime.

Analytic prediction independent of reciprocal trajectory: for homogeneous unit chain on a half line, k in (0,pi), omega=2 sin(k/2). Normal modes are sin(k(i+1)) for fixed near end and cos(k(i+1/2)) for free near end, i>=0. Delta-normalized local spectral measure at site zero is (2/pi)sin²k dk or (2/pi)cos²(k/2) dk. Thus dmu/domega=(2/pi)sqrt(1-omega²/4) times omega² (fixed) or 1 (free). Bare outgoing separatrix x_s(t)=pi-4 atan(exp(-t)); f(t)=sin² x_s(t), t>=0. On this prescribed trajectory an initially resting mode gets energy g² |u_0|² |integral f(t) exp(i omega t)dt|²/2 by forced harmonic oscillator solution. Consequently dE/domega=(g²/pi)|F(omega)|² sqrt(1-omega²/4) times omega² or 1; F(0)=4/3 by substituting dx/dt=2cos(x/2). Distinct low-frequency emission power laws 2 and 0 despite identical bulk dispersion. These are ordinary boundary spectral measures, not an emergent log hierarchy, and this weak-coupling source approximation is not an exact solution of reciprocal dynamics. Finite-chain mode weights used below sum to one. At fixed far wall k=j pi/(N+1) (both fixed), or (j-1/2)pi/(N+1/2) (free near), j=1..N. Exact weights in code; the peak reported is a discrete mode bin, not a continuum density peak.

Spatial flux check: define E_R as kinetic energy of i>=b plus bonds from i>=b to i+1 (excluding crossing spring b-1,b); b=5. Direct derivative dE_R/dt=-(q_b-q_{b-1})v_b. Integrate current as additional ODE state; verify equality with independently computed E_R. This is fixed boundary, not previous moving material boundary. Positive integrated flux over a finite interval is genuine transport into this region, not proof of irreversible escape to infinity. At turn 1+cos x=d+E_chain+interaction by conservation.

Executed twice in tool V8 JavaScript, RK4, bisection events. Final 42 trajectories, 36 baseline/profile sweeps, 3 coupling controls, two joint size/time refinements, one finer zero-coupling run. No simulated observation substituted for execution. The coarse uncoupled near-separatrix trajectory has energy error comparable to detuning; its clock is inaccurate. Added h=.002 null and exact bare clock pi/AGM(1,sqrt(d/2)), rather than claiming coarse null accuracy. All final assertions passed. N and step refined together (not independent convergence proof); tail energies tiny on observation horizon, no strict continuum or infinite-time causal statement. Weak-coupling comparison uses turning energy vs asymptotic prescribed pulse; not an exact error bound. Results and full per-run receipts below.

At fixed/free wall g=.03,d=1e-8 the turning energies independently predicted by mode sums agree within 0.044% and 0.024%, respectively. Fixed/free return clocks differ although bulk dispersion identical. At return energy crossing b=5 was 0.00035216469 and 0.00057177429; total chain energy also includes source-near storage. Four power profiles and six random profiles give varied delays and transported energy. The fixed uniform chain turning energy scales approximately as g² for tested couplings. This does not independently select a physical critical energy, nor establish permanent delay saturation as d->0. No arithmetic matching statistic attempted because the independent spectrum is an ordinary continuum band with boundary-dependent weights; no claim about all possible structures.

Falsifiable prediction: calibrated pendulum with local coupling to an elastic chain, compare the same bulk springs/masses with end clamped by one spring vs free, measure mode-resolved injected energy (not displacement power) and the fixed-bond current. Low-frequency energy spectra should differ by omega² in dimensionless units after correcting for pulse spectrum. Test independently measured mass/spring units and g; actual dissipation, force shape, chain finite size, detector weighting and temperature must be controlled. No laboratory, novelty or independent CI claim. Analytic surface spectral measure and flux ledger CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; full coupled results finite numerical evidence. No substantial fundamental discovery or decisive falsification of broad RH-as-physics.

## Reproduction
Save this JS as as66.js and run node as66.js > as66_results.json; no dependencies. Assertions exit nonzero on failure.

~~~js
function experiment(){
 const rng=(()=>{let x=661204;return ()=>{x=(Math.imul(1664525,x)+1013904223)>>>0;return x/4294967296}})();
 const models=[{name:"fixed",free:false},{name:"free",free:true}];
 for(const p of [-1,-.5,.5,1])models.push({name:"power"+p,p});
 for(let i=0;i<6;i++)models.push({name:"random"+i,m:Array.from({length:12},()=>.5+rng())});
 function run(model,d,g,N=96,h=.02){
  const m=Array.from({length:N},(_,i)=>i<12?(model.m?model.m[i]:model.p!==undefined?((i+1)/6.5)**model.p:1):1);
  const b=5,L=2+2*N+1,z=new Float64Array(L),a=new Float64Array(L),tmp=new Float64Array(L),k1=new Float64Array(L),k2=new Float64Array(L),k3=new Float64Array(L),k4=new Float64Array(L);
  z[1]=Math.sqrt(2*(2-d));
  function rhs(y,k){
   const x=y[0],s=Math.sin(x);
   k[0]=y[1];k[1]=-s-g*y[2]*Math.sin(2*x);
   for(let i=0;i<N;i++){
    const q=y[2+i],l=i?y[1+i]:model.free?q:0,r=i+1<N?y[3+i]:0;
    k[2+i]=y[2+N+i];k[2+N+i]=(l+r-2*q-(i===0?g*s*s:0))/m[i];
   }
   k[L-1]=-(y[2+b]-y[1+b])*y[2+N+b];
  }
  function step(y,dt,out){
   rhs(y,k1);for(let i=0;i<L;i++)tmp[i]=y[i]+dt*k1[i]/2;rhs(tmp,k2);
   for(let i=0;i<L;i++)tmp[i]=y[i]+dt*k2[i]/2;rhs(tmp,k3);
   for(let i=0;i<L;i++)tmp[i]=y[i]+dt*k3[i];rhs(tmp,k4);
   for(let i=0;i<L;i++)out[i]=y[i]+dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6;
  }
  function obs(y){
   let E=0,right=0,far=0;
   for(let i=0;i<N;i++){
    const v=y[2+N+i],q=y[2+i],r=i+1<N?y[3+i]:0,ei=.5*(m[i]*v*v+(r-q)**2);
    E+=ei;if(i>=b)right+=ei;if(i>=N-8)far+=ei;
   }
   if(!model.free)E+=y[2]**2/2;
   const x=y[0],interaction=g*y[2]*Math.sin(x)**2,gap=1+Math.cos(x);
   return {E,right,far,interaction,gap,H:y[1]**2/2+1-Math.cos(x)+E+interaction,flux:y[L-1]};
  }
  let t=0,turn=null,ret=null,err=0,ledger=0,maxfar=0;
  while(t<100){
   step(z,h,a);
   for(const [idx,label] of [[1,"turn"],[0,"ret"]]){
    if((label==="turn"&&!turn||label==="ret"&&turn&&!ret)&&z[idx]>0&&a[idx]<=0){
     let lo=0,hi=h;const y=new Float64Array(L);
     for(let i=0;i<32;i++){let mid=(lo+hi)/2;step(z,mid,y);if(y[idx]>0)lo=mid;else hi=mid}
     step(z,(lo+hi)/2,y);const o={t:t+(lo+hi)/2,...obs(y)};if(label==="turn")turn=o;else ret=o;
    }
   }
   z.set(a);t+=h;const o=obs(z);err=Math.max(err,Math.abs(o.H-(2-d)));ledger=Math.max(ledger,Math.abs(o.right-o.flux));maxfar=Math.max(maxfar,o.far);
   if(ret)break;
  }
  if(!turn||!ret)throw Error("missing event "+model.name);
  return {model:model.name,d,g,N,h,turn,ret,err,ledger,maxfar};
 }
 function spectral(free,N=256){
  let E=0,peak=0,peakweight=0,weights=0;
  for(let j=1;j<=N;j++){
   const k=free?(j-.5)*Math.PI/(N+.5):j*Math.PI/(N+1),w=2*Math.sin(k/2);
   const weight=free?4/(2*N+1)*Math.cos(k/2)**2:2/(N+1)*Math.sin(k)**2;
   let re=0,im=0;const h=.01;
   for(let i=0;i<=3000;i++){const t=i*h,x=Math.PI-4*Math.atan(Math.exp(-t)),f=Math.sin(x)**2,sw=i===0||i===3000?1:i%2?4:2;re+=sw*f*Math.cos(w*t);im+=sw*f*Math.sin(w*t)}
   const val=(re*re+im*im)*(h/3)**2/2;
   E+=weight*val;weights+=weight;if(weight*val>peakweight){peakweight=weight*val;peak=w}
  }
  return {Eoverg2:E,peak,weights};
 }
 const rows=[];
 for(const mod of models)for(const d of [1e-4,1e-6,1e-8])rows.push(run(mod,d,.03));
 for(const g of [.015,.0075,0])rows.push(run(models[0],1e-8,g));
 for(const mod of models.slice(0,2))rows.push(run(mod,1e-8,.03,192,.01));
 rows.push(run(models[0],1e-8,0,96,.002));
 const spectra={fixed:spectral(false),free:spectral(true)};
 const baseline=rows.find(r=>r.model==="fixed"&&r.d===1e-8&&r.g===.03),free=rows.find(r=>r.model==="free"&&r.d===1e-8);
 let aa=1,bb=Math.sqrt(1e-8/2);for(let i=0;i<20;i++){const a=(aa+bb)/2;bb=Math.sqrt(aa*bb);aa=a}
 const bare=Math.PI/aa;
 const summary={count:rows.length,spectra,maxerr:Math.max(...rows.map(r=>r.err)),maxledger:Math.max(...rows.map(r=>r.ledger)),maxfar:Math.max(...rows.map(r=>r.maxfar)),baseline,free,bare,bareRefError:Math.abs(rows.at(-1).ret.t-bare),controls:rows.filter(r=>r.d===1e-8&&r.N===96).map(r=>({model:r.model,g:r.g,T:r.ret.t,turnE:r.turn.E,retRight:r.ret.right,retFlux:r.ret.flux})),refinement:rows.slice(-3).map(r=>({model:r.model,T:r.ret.t,turnE:r.turn.E,retRight:r.ret.right})),predictionError:[Math.abs(baseline.turn.E/.03**2/spectra.fixed.Eoverg2-1),Math.abs(free.turn.E/.03**2/spectra.free.Eoverg2-1)]};
 if(summary.maxerr>2e-7||summary.maxledger>1e-8||summary.maxfar>1e-12||summary.predictionError.some(x=>x>.03)||Math.abs(spectra.fixed.weights-1)>1e-10||Math.abs(spectra.free.weights-1)>1e-10||summary.bareRefError>.005)throw Error(JSON.stringify(summary));
 return {summary,rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Executed receipt
~~~json
{
  "summary": {
    "count": 42,
    "spectra": {
      "fixed": {
        "Eoverg2": 0.47423402868544523,
        "peak": 1.1874061804663956,
        "weights": 1
      },
      "free": {
        "Eoverg2": 0.6585896066071301,
        "peak": 0.006123952718269236,
        "weights": 1.0000000000000004
      }
    },
    "maxerr": 3.5718754620717164e-9,
    "maxledger": 6.712206420018962e-12,
    "maxfar": 2.7755626799705218e-248,
    "baseline": {
      "model": "fixed",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.611955566520305,
        "E": 0.0004266246898114246,
        "right": 0.00001688424717086956,
        "far": 0,
        "interaction": -3.0175970342468545e-8,
        "gap": 0.0004266059422630697,
        "H": 1.999999988571578,
        "flux": 0.000016884247199951287
      },
      "ret": {
        "t": 11.224792909331004,
        "E": 0.000818215818697597,
        "right": 0.00035216468658750324,
        "far": 4.546356500132624e-281,
        "interaction": -9.980698396310677e-27,
        "gap": 2,
        "H": 1.9999999897885938,
        "flux": 0.00035216468965852725
      },
      "err": 3.3889016037846886e-9,
      "ledger": 3.101954945076285e-12,
      "maxfar": 7.352182225243375e-281
    },
    "free": {
      "model": "free",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.444764245834639,
        "E": 0.0005928719861425167,
        "right": 0.00001871770324454002,
        "far": 0,
        "interaction": -0.00000141714191954682,
        "gap": 0.0005914662724570974,
        "H": 1.9999999885717659,
        "flux": 0.000018717703340894922
      },
      "ret": {
        "t": 10.889030358202147,
        "E": 0.0011781450057715573,
        "right": 0.0005717742843155808,
        "far": 9.480462029550006e-286,
        "interaction": -1.1654666681402668e-26,
        "gap": 2,
        "H": 1.9999999897618863,
        "flux": 0.0005717742860174182
      },
      "err": 3.3867457727154715e-9,
      "ledger": 1.7448944849771109e-12,
      "maxfar": 1.355711805244406e-285
    },
    "bare": 21.886416671610114,
    "bareRefError": 0.000013166214102966478,
    "controls": [
      {
        "model": "fixed",
        "g": 0.03,
        "T": 11.224792909331004,
        "turnE": 0.0004266246898114246,
        "retRight": 0.00035216468658750324,
        "retFlux": 0.00035216468965852725
      },
      {
        "model": "free",
        "g": 0.03,
        "T": 10.889030358202147,
        "turnE": 0.0005928719861425167,
        "retRight": 0.0005717742843155808,
        "retFlux": 0.0005717742860174182
      },
      {
        "model": "power-1",
        "g": 0.03,
        "T": 12.582414655738797,
        "turnE": 0.00010968973193137116,
        "retRight": 0.000038938501544587415,
        "retFlux": 0.00003893850156680597
      },
      {
        "model": "power-0.5",
        "g": 0.03,
        "T": 11.808290615838324,
        "turnE": 0.00023792693124595002,
        "retRight": 0.00020068795857540887,
        "retFlux": 0.00020068795898741485
      },
      {
        "model": "power0.5",
        "g": 0.03,
        "T": 10.970266048705525,
        "turnE": 0.0005502994879633016,
        "retRight": 0.0003276049106888772,
        "retFlux": 0.0003276049173632926
      },
      {
        "model": "power1",
        "g": 0.03,
        "T": 11.130551247487162,
        "turnE": 0.0004688215353150593,
        "retRight": 0.0002219844507410106,
        "retFlux": 0.0002219844559837684
      },
      {
        "model": "random0",
        "g": 0.03,
        "T": 11.23478980906991,
        "turnE": 0.00042243808456049253,
        "retRight": 0.00020268411630915365,
        "retFlux": 0.00020268411744712718
      },
      {
        "model": "random1",
        "g": 0.03,
        "T": 11.084787431417352,
        "turnE": 0.0004909148610650733,
        "retRight": 0.00023107012873099943,
        "retFlux": 0.00023107013034997167
      },
      {
        "model": "random2",
        "g": 0.03,
        "T": 11.379839390751286,
        "turnE": 0.000365295167451855,
        "retRight": 0.00030226422152483586,
        "retFlux": 0.0003022642231008582
      },
      {
        "model": "random3",
        "g": 0.03,
        "T": 11.346878494114927,
        "turnE": 0.00037752120437646884,
        "retRight": 0.00023103212441734074,
        "retFlux": 0.00023103212561415132
      },
      {
        "model": "random4",
        "g": 0.03,
        "T": 11.380518214253089,
        "turnE": 0.00036509280814003576,
        "retRight": 0.0002807487878146306,
        "retFlux": 0.00028074878931709366
      },
      {
        "model": "random5",
        "g": 0.03,
        "T": 11.397511764180226,
        "turnE": 0.0003588457989991389,
        "retRight": 0.0002829808556343989,
        "retFlux": 0.0002829808567639809
      },
      {
        "model": "fixed",
        "g": 0.015,
        "T": 12.611095029415848,
        "turnE": 0.00010669175077992236,
        "retRight": 0.00009216950735596114,
        "retFlux": 0.00009216950823891824
      },
      {
        "model": "fixed",
        "g": 0.0075,
        "T": 13.997070781311276,
        "turnE": 0.00002667482516192123,
        "retRight": 0.000024372770452549225,
        "retFlux": 0.000024372770722554936
      },
      {
        "model": "fixed",
        "g": 0,
        "T": 21.752458536575638,
        "turnE": 0,
        "retRight": 0,
        "retFlux": 0
      },
      {
        "model": "fixed",
        "g": 0,
        "T": 21.88640350539601,
        "turnE": 0,
        "retRight": 0,
        "retFlux": 0
      }
    ],
    "refinement": [
      {
        "model": "fixed",
        "T": 11.224796023383774,
        "turnE": 0.0004266246981383005,
        "retRight": 0.0003521649152149199
      },
      {
        "model": "free",
        "T": 10.889032599966553,
        "turnE": 0.0005928719901646683,
        "retRight": 0.0005717742868284488
      },
      {
        "model": "fixed",
        "T": 21.88640350539601,
        "turnE": 0,
        "retRight": 0
      }
    ],
    "predictionError": [
      0.00043564052586619884,
      0.00023845602900118834
    ]
  },
  "rows": [
    {
      "model": "fixed",
      "d": 0.0001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.506749671387922,
        "E": 0.0004265948367892281,
        "right": 0.000013332966381766682,
        "far": 0,
        "interaction": -2.362487285551236e-8,
        "gap": 0.000526572640236922,
        "H": 1.9998999985716794,
        "flux": 0.000013332966412180513
      },
      "ret": {
        "t": 11.014374591118976,
        "E": 0.000817381361703275,
        "right": 0.0003376415039951335,
        "far": 5.484981674610756e-284,
        "interaction": -3.644668864591777e-27,
        "gap": 2,
        "H": 1.9998999997877274,
        "flux": 0.0003376415066955615
      },
      "err": 3.3878622129890346e-9,
      "ledger": 2.728819503260843e-12,
      "maxfar": 6.575433161746763e-284
    },
    {
      "model": "fixed",
      "d": 0.000001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.610797467173511,
        "E": 0.0004266244124626823,
        "right": 0.000016841813891041036,
        "far": 0,
        "interaction": -3.013423055864621e-8,
        "gap": 0.00042759570665307223,
        "H": 1.999998998571579,
        "flux": 0.000016841813920129428
      },
      "ret": {
        "t": 11.222476606245468,
        "E": 0.0008181726600628037,
        "right": 0.00035200990209903823,
        "far": 4.2251159038199826e-281,
        "interaction": -4.5146124651763674e-29,
        "gap": 2,
        "H": 1.9999989997884882,
        "flux": 0.0003520099051700028
      },
      "err": 3.388808567095225e-9,
      "ledger": 3.1019163474789446e-12,
      "maxfar": 7.352175357070971e-281
    },
    {
      "model": "fixed",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.611955566520305,
        "E": 0.0004266246898114246,
        "right": 0.00001688424717086956,
        "far": 0,
        "interaction": -3.0175970342468545e-8,
        "gap": 0.0004266059422630697,
        "H": 1.999999988571578,
        "flux": 0.000016884247199951287
      },
      "ret": {
        "t": 11.224792909331004,
        "E": 0.000818215818697597,
        "right": 0.00035216468658750324,
        "far": 4.546356500132624e-281,
        "interaction": -9.980698396310677e-27,
        "gap": 2,
        "H": 1.9999999897885938,
        "flux": 0.00035216468965852725
      },
      "err": 3.3889016037846886e-9,
      "ledger": 3.101954945076285e-12,
      "maxfar": 7.352182225243375e-281
    },
    {
      "model": "free",
      "d": 0.0001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.36691687776006,
        "E": 0.0005929583627854099,
        "right": 0.00001513657024726753,
        "far": 0,
        "interaction": -0.0000016525860892475986,
        "gap": 0.0006913072048446711,
        "H": 1.9998999985718515,
        "flux": 0.000015136570340117401
      },
      "ret": {
        "t": 10.733336270081205,
        "E": 0.0011802777237166237,
        "right": 0.0005724649244116315,
        "far": 5.683480420821474e-288,
        "interaction": -1.0914374036486318e-27,
        "gap": 2,
        "H": 1.9998999997612725,
        "flux": 0.0005724649261108775
      },
      "err": 3.3861800030621225e-9,
      "ledger": 1.7456546191202404e-12,
      "maxfar": 7.085693605743673e-288
    },
    {
      "model": "free",
      "d": 0.000001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.443930780959753,
        "E": 0.0005928728435892752,
        "right": 0.0000186759476069393,
        "far": 0,
        "interaction": -0.0000014194759753324118,
        "gap": 0.0005924547958483517,
        "H": 1.9999989985717654,
        "flux": 0.000018675947703293967
      },
      "ret": {
        "t": 10.887363431888955,
        "E": 0.0011781636589413079,
        "right": 0.0005717780361286387,
        "far": 8.978580889887228e-286,
        "interaction": -6.355840648137528e-28,
        "gap": 2,
        "H": 1.9999989997620369,
        "flux": 0.0005717780378304604
      },
      "err": 3.3867517679198045e-9,
      "ledger": 1.744900664929494e-12,
      "maxfar": 1.3557105346170146e-285
    },
    {
      "model": "free",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.444764245834639,
        "E": 0.0005928719861425167,
        "right": 0.00001871770324454002,
        "far": 0,
        "interaction": -0.00000141714191954682,
        "gap": 0.0005914662724570974,
        "H": 1.9999999885717659,
        "flux": 0.000018717703340894922
      },
      "ret": {
        "t": 10.889030358202147,
        "E": 0.0011781450057715573,
        "right": 0.0005717742843155808,
        "far": 9.480462029550006e-286,
        "interaction": -1.1654666681402668e-26,
        "gap": 2,
        "H": 1.9999999897618863,
        "flux": 0.0005717742860174182
      },
      "err": 3.3867457727154715e-9,
      "ledger": 1.7448944849771109e-12,
      "maxfar": 1.355711805244406e-285
    },
    {
      "model": "power-1",
      "d": 0.0001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.96681891851356,
        "E": 0.00010971271183166238,
        "right": 5.275466833075304e-8,
        "far": 0,
        "interaction": -1.0174141633357195e-7,
        "gap": 0.00020961240297789896,
        "H": 1.9998999985674373,
        "flux": 5.27546688429305e-8
      },
      "ret": {
        "t": 11.934545347399379,
        "E": 0.00020675324778788386,
        "right": 0.00003765260832189302,
        "far": 9.062516572658706e-274,
        "interaction": -2.0593497793562424e-28,
        "gap": 2,
        "H": 1.9998999997966826,
        "flux": 0.00003765260834366551
      },
      "err": 3.3923317488415705e-9,
      "ledger": 2.1916333765165108e-14,
      "maxfar": 1.065662316949179e-273
    },
    {
      "model": "power-1",
      "d": 0.000001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 6.286171644639643,
        "E": 0.00010968994347820095,
        "right": 1.2864830756759085e-7,
        "far": 0,
        "interaction": -4.734103664307652e-8,
        "gap": 0.0001106440350827631,
        "H": 1.9999989985673587,
        "flux": 1.2864830837771212e-7
      },
      "ret": {
        "t": 12.573429896852288,
        "E": 0.00021801273025794747,
        "right": 0.00003888640161549746,
        "far": 9.65662990178664e-266,
        "interaction": -8.184179031246604e-28,
        "gap": 2,
        "H": 1.9999989997968162,
        "flux": 0.000038886401637665116
      },
      "err": 3.3927083364915234e-9,
      "ledger": 2.22186296596448e-14,
      "maxfar": 1.1619618688637882e-265
    },
    {
      "model": "power-1",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 6.2906628283974255,
        "E": 0.00010968973193137116,
        "right": 1.3019228741348873e-7,
        "far": 0,
        "interaction": -4.682641197810911e-8,
        "gap": 0.0001096543381611248,
        "H": 1.999999988567358,
        "flux": 1.3019228822444337e-7
      },
      "ret": {
        "t": 12.582414655738797,
        "E": 0.00021814041402302986,
        "right": 0.000038938501544587415,
        "far": 1.24371502146232e-265,
        "interaction": -1.180450785953099e-28,
        "gap": 2,
        "H": 1.9999999897977923,
        "flux": 0.00003893850156680597
      },
      "err": 3.393387348893384e-9,
      "ledger": 2.2281147467415746e-14,
      "maxfar": 2.0397940366650288e-265
    },
    {
      "model": "power-0.5",
      "d": 0.0001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.728058210916317,
        "E": 0.0002379178481268963,
        "right": 0.000001068694448328441,
        "far": 0,
        "interaction": -1.8557351161434408e-9,
        "gap": 0.0003379174236870508,
        "H": 1.9998999985687047,
        "flux": 0.0000010686944554584027
      },
      "ret": {
        "t": 11.457626311515769,
        "E": 0.00047231755422317244,
        "right": 0.0001754375593679629,
        "far": 5.648033051075063e-279,
        "interaction": -4.207069370508583e-28,
        "gap": 2,
        "H": 1.9998999997921656,
        "flux": 0.00017543755973192787
      },
      "err": 3.3911269348152473e-9,
      "ledger": 3.656401082515609e-13,
      "maxfar": 6.078876614176542e-279
    },
    {
      "model": "power-0.5",
      "d": 0.000001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.901321302272807,
        "E": 0.00023792682128851117,
        "right": 0.000001698743371850123,
        "far": 0,
        "interaction": 9.576769134832231e-9,
        "gap": 0.0002389378294336275,
        "H": 1.999998998568624,
        "flux": 0.0000016987433800853288
      },
      "ret": {
        "t": 11.804140297567775,
        "E": 0.00047078660426387033,
        "right": 0.00020044191050578612,
        "far": 2.2049126446247166e-274,
        "interaction": -6.741473329274796e-28,
        "gap": 2,
        "H": 1.9999989997934597,
        "flux": 0.00020044191091777585
      },
      "err": 3.3918730046877954e-9,
      "ledger": 4.1384758575797875e-13,
      "maxfar": 3.550063760830759e-274
    },
    {
      "model": "power-0.5",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.903396556775514,
        "E": 0.00023792693124595002,
        "right": 0.0000017078771749296483,
        "far": 0,
        "interaction": 9.654528805908741e-9,
        "gap": 0.000237948017150047,
        "H": 1.9999999885686248,
        "flux": 0.0000017078771831648605
      },
      "ret": {
        "t": 11.808290615838324,
        "E": 0.00047078123821813015,
        "right": 0.00020068795857540887,
        "far": 2.4977646146663997e-274,
        "interaction": -6.480512992943649e-27,
        "gap": 2,
        "H": 1.9999999897932819,
        "flux": 0.00020068795898741485
      },
      "err": 3.3917801900429367e-9,
      "ledger": 4.1384219185217064e-13,
      "maxfar": 3.5500670580964127e-274
    },
    {
      "model": "power0.5",
      "d": 0.0001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.401444399601287,
        "E": 0.0005502212272694567,
        "right": 0.00007491588276211298,
        "far": 0,
        "interaction": 1.538190761962729e-7,
        "gap": 0.0006503764748241325,
        "H": 1.9998999985715216,
        "flux": 0.00007491588312286323
      },
      "ret": {
        "t": 10.803468257312057,
        "E": 0.0010692184936060723,
        "right": 0.0003208307610395716,
        "far": 6.5578754157575135e-286,
        "interaction": -1.75000141142769e-26,
        "gap": 2,
        "H": 1.9998999997597342,
        "flux": 0.00032083076732855695
      },
      "err": 3.404271975426809e-9,
      "ledger": 6.343994828159755e-12,
      "maxfar": 1.12886630382352e-285
    },
    {
      "model": "power0.5",
      "d": 0.000001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.4839472193154215,
        "E": 0.000550298699640461,
        "right": 0.0000817376110540991,
        "far": 0,
        "interaction": 1.0695794447537945e-7,
        "gap": 0.0005514070863679166,
        "H": 1.999998998571217,
        "flux": 0.00008173761151113327
      },
      "ret": {
        "t": 10.968470302487113,
        "E": 0.0012065378953310677,
        "right": 0.00032754424489885383,
        "far": 1.4284021127192103e-283,
        "interaction": -1.9303106119105617e-27,
        "gap": 2,
        "H": 1.9999989997643237,
        "flux": 0.0003275442515725566
      },
      "err": 3.400481674020739e-9,
      "ledger": 6.712206420018962e-12,
      "maxfar": 2.0743218377948992e-283
    },
    {
      "model": "power0.5",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.484845074864541,
        "E": 0.0005502994879633016,
        "right": 0.00008180912508902146,
        "far": 0,
        "interaction": 1.064725823218299e-7,
        "gap": 0.0005504173893307041,
        "H": 1.999999988571215,
        "flux": 0.00008180912554606968
      },
      "ret": {
        "t": 10.970266048705525,
        "E": 0.0012079910135290857,
        "right": 0.0003276049106888772,
        "far": 1.5139102218838139e-283,
        "interaction": -1.7663368776389255e-27,
        "gap": 2,
        "H": 1.999999989764052,
        "flux": 0.0003276049173632926
      },
      "err": 3.400415948817681e-9,
      "ledger": 6.712091657219005e-12,
      "maxfar": 2.0743237804031786e-283
    },
    {
      "model": "power1",
      "d": 0.0001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.46857768072511,
        "E": 0.0004686583332675938,
        "right": 0.00008857339411255014,
        "far": 0,
        "interaction": 2.3832136589048326e-7,
        "gap": 0.0005688981520779457,
        "H": 1.9998999985025556,
        "flux": 0.00008857339559309318
      },
      "ret": {
        "t": 10.937374404526638,
        "E": 0.0010957646832431803,
        "right": 0.00021846070151779093,
        "far": 5.686522132798901e-283,
        "interaction": -5.117642697839335e-29,
        "gap": 2,
        "H": 1.9998999996104203,
        "flux": 0.00021846070658266154
      },
      "err": 3.5718754620717164e-9,
      "ledger": 5.472989655875768e-12,
      "maxfar": 6.192180752719319e-283
    },
    {
      "model": "power1",
      "d": 0.000001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.564114619891594,
        "E": 0.00046881992493041545,
        "right": 0.0000868148381545037,
        "far": 0,
        "interaction": 9.808782266549235e-8,
        "gap": 0.0004699195125291711,
        "H": 1.999998998500224,
        "flux": 0.00008681483953434272
      },
      "ret": {
        "t": 11.128443441365231,
        "E": 0.0013191292255965558,
        "right": 0.00022195364833412287,
        "far": 2.6567604760962743e-280,
        "interaction": -4.161020909629164e-27,
        "gap": 2,
        "H": 1.9999989996648142,
        "flux": 0.0002219536535764322
      },
      "err": 3.548958460442009e-9,
      "ledger": 5.469491342040972e-12,
      "maxfar": 3.83975650587343e-280
    },
    {
      "model": "power1",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.5651684393989544,
        "E": 0.0004688215353150593,
        "right": 0.00008680256912880515,
        "far": 0,
        "interaction": 9.669153992930682e-8,
        "gap": 0.0004689297266318171,
        "H": 1.999999988500223,
        "flux": 0.00008680257050862725
      },
      "ret": {
        "t": 11.130551247487162,
        "E": 0.0013209006351342033,
        "right": 0.0002219844507410106,
        "far": 2.841460351646308e-280,
        "interaction": -1.1402382406994198e-26,
        "gap": 2,
        "H": 1.999999989664262,
        "flux": 0.0002219844559837684
      },
      "err": 3.5489480243455773e-9,
      "ledger": 5.46945990017797e-12,
      "maxfar": 3.839760096090661e-280
    },
    {
      "model": "random0",
      "d": 0.0001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.510937029446912,
        "E": 0.0004224158741877909,
        "right": 0.000014522331231292426,
        "far": 0,
        "interaction": -1.7911991526507995e-7,
        "gap": 0.000522238182471102,
        "H": 1.9998999985718013,
        "flux": 0.000014522331258513147
      },
      "ret": {
        "t": 11.02246719977571,
        "E": 0.0007676028783519351,
        "right": 0.0002017827351436678,
        "far": 2.335220408838089e-283,
        "interaction": -5.60637241980015e-27,
        "gap": 2,
        "H": 1.9998999997941485,
        "flux": 0.0002017827362425355
      },
      "err": 3.3869913540485186e-9,
      "ledger": 1.1026328504762373e-12,
      "maxfar": 4.1062250564837577e-283
    },
    {
      "model": "random0",
      "d": 0.000001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.615912166854801,
        "E": 0.00042243790270312623,
        "right": 0.000017938098283339322,
        "far": 0,
        "interaction": -1.712770634430652e-7,
        "gap": 0.000423268053936221,
        "H": 1.9999989985717035,
        "flux": 0.000017938098312350838
      },
      "ret": {
        "t": 11.232450250258985,
        "E": 0.0007098221176933227,
        "right": 0.00020267268264580895,
        "far": 1.8979847982329797e-280,
        "interaction": -1.3378868084338182e-28,
        "gap": 2,
        "H": 1.9999989997924967,
        "flux": 0.00020267268378333138
      },
      "err": 3.388144875771104e-9,
      "ledger": 1.1407051247590977e-12,
      "maxfar": 2.409203475123075e-280
    },
    {
      "model": "random0",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.617081733939672,
        "E": 0.00042243808456049253,
        "right": 0.000017978823861433975,
        "far": 0,
        "interaction": -1.7114551362706177e-7,
        "gap": 0.0004222783673435426,
        "H": 1.9999999885717032,
        "flux": 0.00001797882389051548
      },
      "ret": {
        "t": 11.23478980906991,
        "E": 0.0007092695414393997,
        "right": 0.00020268411630915365,
        "far": 2.0436254577190773e-280,
        "interaction": -8.317994645018444e-27,
        "gap": 2,
        "H": 1.999999989792114,
        "flux": 0.00020268411744712718
      },
      "err": 3.3878180261126545e-9,
      "ledger": 1.1407224177837488e-12,
      "maxfar": 2.409205725692362e-280
    },
    {
      "model": "random1",
      "d": 0.0001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.449216713260365,
        "E": 0.0004909313766447813,
        "right": 0.000009251009984468947,
        "far": 0,
        "interaction": -2.3264670004327534e-7,
        "gap": 0.0005907001566451964,
        "H": 1.9998999985732995,
        "flux": 0.000009251010009112252
      },
      "ret": {
        "t": 10.899480579777013,
        "E": 0.001039234404250113,
        "right": 0.00022410888280571006,
        "far": 1.4674223935359623e-285,
        "interaction": -4.272857020456535e-28,
        "gap": 2,
        "H": 1.9998999997797868,
        "flux": 0.0002241088842332245
      },
      "err": 3.3886389250170623e-9,
      "ledger": 1.4368502047890086e-12,
      "maxfar": 1.4924672965172134e-285
    },
    {
      "model": "random1",
      "d": 0.000001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.540820756254222,
        "E": 0.0004909150273995517,
        "right": 0.000011476924946315553,
        "far": 0,
        "interaction": -1.6814268401752963e-7,
        "gap": 0.0004917483115589594,
        "H": 1.9999989985731566,
        "flux": 0.000011476924969461893
      },
      "ret": {
        "t": 11.082773582094667,
        "E": 0.0011386983772987387,
        "right": 0.00023098146931434723,
        "far": 5.481445789179155e-283,
        "interaction": -1.599009065139074e-26,
        "gap": 2,
        "H": 1.999998999781723,
        "flux": 0.00023098147093328795
      },
      "err": 3.3871550009223483e-9,
      "ledger": 1.6414328934694772e-12,
      "maxfar": 9.51515756570874e-283
    },
    {
      "model": "random1",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.541827229855087,
        "E": 0.0004909148610650733,
        "right": 0.000011503405992016146,
        "far": 0,
        "interaction": -1.6749463659001275e-7,
        "gap": 0.0004907587932719837,
        "H": 1.9999999885731568,
        "flux": 0.000011503406015162446
      },
      "ret": {
        "t": 11.084787431417352,
        "E": 0.0011397111574422483,
        "right": 0.00023107012873099943,
        "far": 5.8468002634609475e-283,
        "interaction": -3.0400443848391346e-27,
        "gap": 2,
        "H": 1.9999999897818161,
        "flux": 0.00023107013034997167
      },
      "err": 3.3872642468679715e-9,
      "ledger": 1.6414495088677705e-12,
      "maxfar": 9.515166466515692e-283
    },
    {
      "model": "random2",
      "d": 0.0001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.568388113502848,
        "E": 0.0003652601631504469,
        "right": 0.000008790009807220029,
        "far": 0,
        "interaction": 7.553710374757368e-8,
        "gap": 0.00046533712978447106,
        "H": 1.9998999985704697,
        "flux": 0.00000879000983234541
      },
      "ret": {
        "t": 11.138083508901616,
        "E": 0.0008499537254545794,
        "right": 0.0002984166713236707,
        "far": 1.944765980393663e-282,
        "interaction": -1.3325768548623798e-28,
        "gap": 2,
        "H": 1.9998999997870894,
        "flux": 0.0002984166727563495
      },
      "err": 3.3874503202468986e-9,
      "ledger": 1.444732083532435e-12,
      "maxfar": 2.067262231369518e-282
    },
    {
      "model": "random2",
      "d": 0.000001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.687933373392992,
        "E": 0.0003652948232976493,
        "right": 0.000011609848711435967,
        "far": 0,
        "interaction": 5.634107451861679e-8,
        "gap": 0.0003663525939907597,
        "H": 1.9999989985703814,
        "flux": 0.000011609848735581294
      },
      "ret": {
        "t": 11.377135056929975,
        "E": 0.0008276752918695956,
        "right": 0.00030219248276631755,
        "far": 3.657191489827801e-279,
        "interaction": -7.9464558754188e-27,
        "gap": 2,
        "H": 1.999998999787521,
        "flux": 0.0003021924843352909
      },
      "err": 3.3874474336670346e-9,
      "ledger": 1.5765718266481932e-12,
      "maxfar": 3.999043673954547e-279
    },
    {
      "model": "random2",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.6892857746896,
        "E": 0.000365295167451855,
        "right": 0.000011645228483747692,
        "far": 0,
        "interaction": 5.6147901566991056e-8,
        "gap": 0.0003653627449723418,
        "H": 1.9999999885703812,
        "flux": 0.000011645228507890704
      },
      "ret": {
        "t": 11.379839390751286,
        "E": 0.0008273619317437726,
        "right": 0.00030226422152483586,
        "far": 3.9790677812476986e-279,
        "interaction": -5.778922336044546e-27,
        "gap": 2,
        "H": 1.9999999897883476,
        "flux": 0.0003022642231008582
      },
      "err": 3.3878184702018643e-9,
      "ledger": 1.5765823434092663e-12,
      "maxfar": 3.9990474046065806e-279
    },
    {
      "model": "random3",
      "d": 0.0001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.555603702838968,
        "E": 0.000377483650879346,
        "right": 0.000012466820459847411,
        "far": 0,
        "interaction": 2.6033731576695646e-8,
        "gap": 0.00047751111383609324,
        "H": 1.9998999985707748,
        "flux": 0.000012466820484013883
      },
      "ret": {
        "t": 11.112077979536114,
        "E": 0.0007690850728571572,
        "right": 0.00022951859003475725,
        "far": 4.061655584227429e-282,
        "interaction": -5.35546747494914e-28,
        "gap": 2,
        "H": 1.9998999997909284,
        "flux": 0.00022951859109840577
      },
      "err": 3.387540470356498e-9,
      "ledger": 1.1797500368108949e-12,
      "maxfar": 5.231074698431853e-282
    },
    {
      "model": "random3",
      "d": 0.000001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.671700695727454,
        "E": 0.00037752084768354885,
        "right": 0.00001609680924689119,
        "far": 0,
        "interaction": 5.498967421074257e-9,
        "gap": 0.0003785277759682515,
        "H": 1.9999989985706828,
        "flux": 0.00001609680926892945
      },
      "ret": {
        "t": 11.344261319867648,
        "E": 0.0007405444490398707,
        "right": 0.00023098883595732062,
        "far": 6.2666677332450566e-279,
        "interaction": -8.878083225167757e-27,
        "gap": 2,
        "H": 1.9999989997923102,
        "flux": 0.00023098883715406333
      },
      "err": 3.3883784666954853e-9,
      "ledger": 1.2094408048841931e-12,
      "maxfar": 1.0250461478596786e-278
    },
    {
      "model": "random3",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.673009330185563,
        "E": 0.00037752120437646884,
        "right": 0.00001614159344703168,
        "far": 0,
        "interaction": 5.312570273184307e-9,
        "gap": 0.0003775379462648276,
        "H": 1.999999988570682,
        "flux": 0.000016141593469053336
      },
      "ret": {
        "t": 11.346878494114927,
        "E": 0.0007401977033282384,
        "right": 0.00023103212441734074,
        "far": 6.801390375928553e-279,
        "interaction": -3.5701408624151027e-28,
        "gap": 2,
        "H": 1.9999999897922236,
        "flux": 0.00023103212561415132
      },
      "err": 3.3883869043904724e-9,
      "ledger": 1.2094559566095536e-12,
      "maxfar": 1.0250471042878875e-278
    },
    {
      "model": "random4",
      "d": 0.0001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.568553250336524,
        "E": 0.00036506293963942707,
        "right": 0.000016016258398929797,
        "far": 0,
        "interaction": 4.467518224636376e-8,
        "gap": 0.00046510904437546685,
        "H": 1.9998999985704462,
        "flux": 0.00001601625842672867
      },
      "ret": {
        "t": 11.138647340803725,
        "E": 0.0009016517877372462,
        "right": 0.00027738628983690135,
        "far": 5.279511375645145e-282,
        "interaction": -8.357625353821303e-27,
        "gap": 2,
        "H": 1.9998999997874385,
        "flux": 0.0002773862912559041
      },
      "err": 3.3867186832736706e-9,
      "ledger": 1.4210096857883436e-12,
      "maxfar": 5.512079264455719e-282
    },
    {
      "model": "random4",
      "d": 0.000001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.688156674660243,
        "E": 0.00036509251595497945,
        "right": 0.000020372188808589258,
        "far": 0,
        "interaction": 3.377394095894655e-8,
        "gap": 0.00036612771953858925,
        "H": 1.9999989985703575,
        "flux": 0.00002037218883780476
      },
      "ret": {
        "t": 11.377812435498774,
        "E": 0.0008499854116490828,
        "right": 0.00028070658896372716,
        "far": 9.954936198112398e-279,
        "interaction": -2.850310875991606e-27,
        "gap": 2,
        "H": 1.99999899978769,
        "flux": 0.0002807065904633072
      },
      "err": 3.3871334625956706e-9,
      "ledger": 1.5024421051897108e-12,
      "maxfar": 1.0657809578480601e-278
    },
    {
      "model": "random4",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.689509825517856,
        "E": 0.00036509280814003576,
        "right": 0.000020425447469186455,
        "far": 0,
        "interaction": 3.366467288968547e-8,
        "gap": 0.00036513790245296107,
        "H": 1.9999999885703599,
        "flux": 0.00002042544749840773
      },
      "ret": {
        "t": 11.380518214253089,
        "E": 0.0008493514948890316,
        "right": 0.0002807487878146306,
        "far": 1.0831485996098711e-278,
        "interaction": -8.556449197673671e-27,
        "gap": 2,
        "H": 1.9999999897886493,
        "flux": 0.00028074878931709366
      },
      "err": 3.3874709703951567e-9,
      "ledger": 1.5087982946360157e-12,
      "maxfar": 1.987627056068746e-278
    },
    {
      "model": "random5",
      "d": 0.0001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.575338078818719,
        "E": 0.0003588094123049268,
        "right": 0.000004767133493918872,
        "far": 0,
        "interaction": 1.0470660702225156e-7,
        "gap": 0.00045891554855481687,
        "H": 1.999899998570357,
        "flux": 0.000004767133514377258
      },
      "ret": {
        "t": 11.151901335853468,
        "E": 0.0006804105744576419,
        "right": 0.0002918589889041964,
        "far": 1.117892144658093e-281,
        "interaction": -4.783669083628352e-27,
        "gap": 2,
        "H": 1.999899999789533,
        "flux": 0.000291858990061819
      },
      "err": 3.3895484197188352e-9,
      "ledger": 1.2215761713806061e-12,
      "maxfar": 1.446540734286653e-281
    },
    {
      "model": "random5",
      "d": 0.000001,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.696786798883662,
        "E": 0.00035884543644934796,
        "right": 0.000006474052289823798,
        "far": 0,
        "interaction": 8.20541079106629e-8,
        "gap": 0.00035992892029124146,
        "H": 1.999998998570266,
        "flux": 0.000006474052310372816
      },
      "ret": {
        "t": 11.394758821546413,
        "E": 0.0006847220347364989,
        "right": 0.0002830703335827379,
        "far": 2.3429539868561147e-278,
        "interaction": -6.567663122712507e-29,
        "gap": 2,
        "H": 1.9999989997888639,
        "flux": 0.000283070334712327
      },
      "err": 3.3894644868581736e-9,
      "ledger": 1.2210769504902852e-12,
      "maxfar": 2.7582726766474037e-278
    },
    {
      "model": "random5",
      "d": 1e-8,
      "g": 0.03,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 5.69816348644203,
        "E": 0.0003588457989991389,
        "right": 0.000006495884910407777,
        "far": 0,
        "interaction": 8.181924274450893e-8,
        "gap": 0.00035893904797879017,
        "H": 1.999999988570263,
        "flux": 0.000006495884930948299
      },
      "ret": {
        "t": 11.397511764180226,
        "E": 0.0006847998377923327,
        "right": 0.0002829808556343989,
        "far": 2.5526801155803653e-278,
        "interaction": -8.17074135341139e-27,
        "gap": 2,
        "H": 1.9999999897887866,
        "flux": 0.0002829808567639809
      },
      "err": 3.38966721358247e-9,
      "ledger": 1.2210722884209435e-12,
      "maxfar": 2.758275249265786e-278
    },
    {
      "model": "fixed",
      "d": 1e-8,
      "g": 0.015,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 6.305420622450719,
        "E": 0.00010669175077992236,
        "right": 0.000013746803655828898,
        "far": 0,
        "interaction": -2.97381046888711e-9,
        "gap": 0.00010670020919856249,
        "H": 1.9999999885677708,
        "flux": 0.0000137468036785851
      },
      "ret": {
        "t": 12.611095029415848,
        "E": 0.00022050755117469475,
        "right": 0.00009216950735596114,
        "far": 9.816959367994564e-264,
        "interaction": -1.7628117337819772e-27,
        "gap": 2,
        "H": 1.9999999897970253,
        "flux": 0.00009216950823891824
      },
      "err": 3.3921809805548264e-9,
      "ledger": 8.872859180242623e-13,
      "maxfar": 1.2605571523105192e-263
    },
    {
      "model": "fixed",
      "d": 1e-8,
      "g": 0.0075,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 6.998502324570375,
        "E": 0.00002667482516192123,
        "right": 0.000005888714184903992,
        "far": 0,
        "interaction": 1.991375704332603e-11,
        "gap": 0.000026686278227772142,
        "H": 1.999999988566848,
        "flux": 0.000005888714210791248
      },
      "ret": {
        "t": 13.997070781311276,
        "E": 0.000052065978254144544,
        "right": 0.000024372770452549225,
        "far": 2.577767918741802e-248,
        "interaction": -8.97719062500094e-29,
        "gap": 2,
        "H": 1.9999999897984955,
        "flux": 0.000024372770722554936
      },
      "err": 3.3932876508657728e-9,
      "ledger": 2.748468702520705e-13,
      "maxfar": 2.7755626799705218e-248
    },
    {
      "model": "fixed",
      "d": 1e-8,
      "g": 0,
      "N": 96,
      "h": 0.02,
      "turn": {
        "t": 10.876229268491592,
        "E": 0,
        "right": 0,
        "far": 0,
        "interaction": 0,
        "gap": 1.1433449853548439e-8,
        "H": 1.9999999885665503,
        "flux": 0
      },
      "ret": {
        "t": 21.752458536575638,
        "E": 0,
        "right": 0,
        "far": 0,
        "interaction": 0,
        "gap": 2,
        "H": 1.9999999897996834,
        "flux": 0
      },
      "err": 3.3934817178504773e-9,
      "ledger": 0,
      "maxfar": 0
    },
    {
      "model": "fixed",
      "d": 1e-8,
      "g": 0.03,
      "N": 192,
      "h": 0.01,
      "turn": {
        "t": 5.611957123394747,
        "E": 0.0004266246981383005,
        "right": 0.00001688430410247369,
        "far": 0,
        "interaction": -3.0176029706762185e-8,
        "gap": 0.00042660460820875823,
        "H": 1.9999999899138996,
        "flux": 0.00001688430410426439
      },
      "ret": {
        "t": 11.224796023383774,
        "E": 0.0008182158992857518,
        "right": 0.0003521649152149199,
        "far": 0,
        "interaction": -1.083153648581013e-27,
        "gap": 2,
        "H": 1.9999999899930945,
        "flux": 0.0003521649154023393
      },
      "err": 2.084139527624984e-10,
      "ledger": 1.8834142145179866e-13,
      "maxfar": 0
    },
    {
      "model": "free",
      "d": 1e-8,
      "g": 0.03,
      "N": 192,
      "h": 0.01,
      "turn": {
        "t": 5.444765366640569,
        "E": 0.0005928719901646683,
        "right": 0.000018717758869335088,
        "far": 0,
        "interaction": -0.0000014171387733451154,
        "gap": 0.0005914649375031722,
        "H": 1.999999989913888,
        "flux": 0.00001871775887534612
      },
      "ret": {
        "t": 10.889032599966553,
        "E": 0.0011781449898360266,
        "right": 0.0005717742868284488,
        "far": 0,
        "interaction": -9.180382115684172e-28,
        "gap": 2,
        "H": 1.9999999899913505,
        "flux": 0.0005717742869318095
      },
      "err": 2.0841994796683139e-10,
      "ledger": 1.0677363940919671e-13,
      "maxfar": 0
    },
    {
      "model": "fixed",
      "d": 1e-8,
      "g": 0,
      "N": 96,
      "h": 0.002,
      "turn": {
        "t": 10.943201752717231,
        "E": 0,
        "right": 0,
        "far": 0,
        "interaction": 0,
        "gap": 1.0000131611676011e-8,
        "H": 1.9999999899998684,
        "flux": 0
      },
      "ret": {
        "t": 21.88640350539601,
        "E": 0,
        "right": 0,
        "far": 0,
        "interaction": 0,
        "gap": 2,
        "H": 1.9999999900000023,
        "flux": 0
      },
      "err": 3.2862601528904634e-13,
      "ledger": 0,
      "maxfar": 0
    }
  ]
}
~~~

RESUME HERE: AS65 finite preload cancellation and AS66 propagating elastic receiver both fail to select arithmetic-specific spectroscopy. Next distinct mechanism: derive a physical multiplicative mechanical hierarchy from local autonomous interactions rather than impose a frequency ladder; first check manager board for overlap. Do not repeat generic collision sweeps unless a discriminating new premise exists. P1/G1 OPEN. No user notification; previous evidence and schedules unchanged.
