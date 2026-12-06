# SC110 — autonomous phase-sensitive common-density generation, not a logarithmic spectrum
2026-12-06. Spiral Computation lane. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact initial-acceleration identity and its quadratic expansion; numerical evidence only for finite-time evolution. No fundamental RH claim; no user notification. Manager handoff via this separate owned file.

Preflight: root AGENTS.md read; opening RESEARCH_STATE and RESEARCH_LOG, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL inspected, BOARD.md initial ledger and latest M108 handoff read. Full SC109 source at commit 8848ab0ee05c0c0391161d3a281d8062584a5b70 recovered. The legacy SPIRAL_COMPUTATION.md fetch was incomplete in chronological coverage (tail SC18); the separate SC109 note is the authoritative immediate precursor. SC108 alternate guessed filename failed; SC109 contains the equations needed here. Full historical transcripts, other peer records, and latest Cathedral CI verdict not recovered; no CI claim, no edits to other lanes, queue, registry or physical gates. Prior SC109 phase blindness is exact only in linearized global transfer. This cycle tests nonlinear transfer to new spatial wavevectors, not temporal arithmetic statistics.

## Derivation and experimental discriminator
Use the SC109 autonomous reciprocal ring Hamiltonian with hopping J=1, u=1, v=g=1/2, c=2, dimensionless hbar and mass 1. H=sum(|D a|²+|D b|²+u(n-1)²/2+v s²/2+g e s+c e²/2+p²/2), n=|a|²+|b|², s=|a|²-|b|²; D forward difference, e=D displacement. Positive since v-g²/c>0. i adot=-L a+[u(n-1)+v s+g e]a, i bdot=-L b+[u(n-1)-v s-g e]b, edot=D p, pdot=stress_i-stress_(i-1), stress=c e+g s. L is periodic discrete Laplacian. Hamiltonian and each branch action exactly conserved in continuous time. No drive after initialization.

Initial a=z/sqrt(2), b=conj(z)/sqrt(2), z=exp(i theta/2), e=p=0. Then n=1,s=0, ndot=0. The potential vanishes initially; its time derivative contributes only an imaginary multiple to a''/a or b''/b and so drops out of n''. Direct differentiation gives exact n''=2(|Lz|²-Re(conj(z)L²z)). Expanding even in theta gives n''=1/2[(Ltheta)²+(1/2)L²(theta²)-theta L²theta]+O(||theta||^4) for fixed ring and small amplitude. Define d_k=4sin²(pi*k/N), Fourier hats normalized by 1/N. Then n''_q=sum_(k+l=q mod N) [d_q²-(d_k-d_l)²] theta_hat_k theta_hat_l/4 + O(||theta||^4). For physical modes 3,7,11 on 64-site ring and target q=4, only the two difference pairs (7,-3),(11,-7) and their reversals contribute. With theta_i=A sum_j r_j cos(2pi*m_j*i/64+phi_j), the result is A²/8 times [C73 r7 r3 exp(i(phi7-phi3))+C117 r11 r7 exp(i(phi11-phi7))], Cmn=d_(m-n)²-(d_m-d_n)². Thus the phase closure phi11-2phi7+phi3 controls genuine new density mode generation, not just interference in a receiver. In particular the quadratic target vanishes for closure pi when r11/r3=C73/C117=0.32915033233601837; closure zero maximizes it. This amplitude ratio is a deliberately derived calibration of a positive/null diagnostic, NOT a fitted arithmetic constant or a prediction of a preferred spectrum. Prediction is an initially quadratic-in-time density mode whose curvature scales with preparation energy at small amplitude, with a phase-controllable null at leading order; no all-time exact dark subspace asserted. In physical units time is t0, dimensionless n is normalized branch density, physical wavevector is 2pi*4/(64 ell), and the curvature is multiplied by reference density/t0². Read out a spatial Fourier component of density by an array; not a local energy peak alone.

## Executed receipt
Local V8 numerical sandbox; full autonomous nonlinear equations RK4, 104 trajectories (13 profiles, 2 energies, 2 ring sizes, 2 timesteps), executed twice; second execution below recorded. Two exact-energy targets per site 1e-4,1e-5; scale adjusted by bisection to match nonlinear initial energy, branch actions exactly equal initially. Phase-only profiles have identical nominal Fourier weights of theta but bisection changes scale slightly; NOT exactly matched full Fourier weights of a,b (exponential phase creates harmonics). Power control changes weights intentionally. Ring 128 repeats same 64-site preparation exactly, testing replication consistency NOT independent finite-size scaling. Random controls use adjacent LCG seeds, potentially correlated and not a statistical ensemble. No confidence intervals, only measured ranges/refinement. At fixed energy 1e-4, bright and dark normalized initial curvature are 0.342587 and 4.44e-13 respectively (roundoff-level dark, no proof of exact nonlinear cancellation); at t=.04 normalized 2*nq/t² magnitudes 0.342538 and 1.26524e-5. Global sampled mechanical kinetic peak fractions 0.668520 and 0.668752; local peaks relative to spatial mean initial energy 0.058956 and 0.351625. Golden curvature 0.252612 is exceeded by random and power controls (0.339888 for power); no unique golden effect. At smaller energy bright/dark global peak difference decreases roughly tenfold (0.0002320 to 0.0000232). Common-density band power at t=8 scales approximately as preparation energy squared, as expected for weak quadratic generation; no temporal line count measured. The substantial bright/dark contrast in a newly generated Fourier observable is a model-specific mixing effect, distinct from SC109 linear local interference, not arithmetic evidence.

Max sampled relative total energy drift 6.027067733782587e-11; max absolute branch-action density discrepancy 1.965094753586527e-14; max early finite-time curvature error divided by energy 0.00004877572166063301; max quadratic approximation error divided by energy 0.00003823201446743116; max timestep refinement discrepancy on sampled n_q/E and global K/E 1.9902242076597076e-9. All programmed assertions succeeded in both runs. Exact n'' and quadratic derivation independent of integrator, not interval-certified long-time solution. No material calibration, no prime/zeta data in dynamics or spectral fit, no new fundamental discovery. Per manager's M108 instruction stop this material family after current closure. RESUME HERE: examine a physically distinct autonomous mode-multiplication mechanism, with no preassigned logarithmic spectrum, measure independent temporal recurrence; check board for overlap first. Independent audit: check n'' signs and ordered-pair factors, validate that phase-energy matching is not exact full spectrum matching, and distinguish target spatial mode from temporal recurrence.

## Executed replay (Node.js)
~~~javascript
function certificate(){
 const pi=Math.PI,phi=(1+Math.sqrt(5))/2,base=64,ms=[3,7,11],q0=4,d=m=>4*Math.sin(pi*m/base)**2,C=(m,n)=>d(m-n)**2-(d(m)-d(n))**2,ratio=C(7,3)/C(11,7);
 const configs=[{name:"bright",ph:[0,0,0]},{name:"dark",ph:[0,0,pi]},{name:"golden",ph:ms.map((m,i)=>2*pi*(i+1)**2/phi**2)},{name:"non-golden",ph:ms.map((m,i)=>2*pi*(i+1)**2/Math.sqrt(2))}];
 for(let k=0;k<8;k++){let s=110+k;const rnd=()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/2**32);configs.push({name:"random"+k,ph:ms.map(()=>2*pi*rnd())});}
 configs.push({name:"power",ph:configs[4].ph,amp:[1,1/2,1/3]});
 function run(N,ed,dt,cfg){
  const u=1,v=.5,g=.5,c=2,T=8,amp=cfg.amp||[1,1,ratio],x=Float64Array.from({length:N},(_,i)=>ms.reduce((s,m,j)=>s+amp[j]*Math.cos(2*pi*m*i/base+cfg.ph[j]),0));
  const phaseEnergy=a=>x.reduce((s,w,i)=>s+2*(1-Math.cos(a*(x[(i+1)%N]-w)/2)),0)/N;
  let lo=0,hi=1;for(let i=0;i<55;i++){let a=(lo+hi)/2;if(phaseEnergy(a)>ed)hi=a;else lo=a;}const a=(lo+hi)/2;
  let z=new Float64Array(6*N),tmp=new Float64Array(6*N),ks=Array.from({length:4},()=>new Float64Array(6*N));
  for(let i=0;i<N;i++){let t=a*x[i]/2;z[i]=z[2*N+i]=Math.cos(t)/Math.SQRT2;z[N+i]=Math.sin(t)/Math.SQRT2;z[3*N+i]=-z[N+i];}
  function force(y,out){for(let i=0;i<N;i++){let j=(i+1)%N,l=(i+N-1)%N,ar=y[i],ai=y[N+i],br=y[2*N+i],bi=y[3*N+i],n=ar*ar+ai*ai+br*br+bi*bi,s=ar*ar+ai*ai-br*br-bi*bi,e=y[4*N+i],V=u*(n-1),W=v*s+g*e;out[i]=-(y[N+j]+y[N+l]-2*ai)+(V+W)*ai;out[N+i]=y[j]+y[l]-2*ar-(V+W)*ar;out[2*N+i]=-(y[3*N+j]+y[3*N+l]-2*bi)+(V-W)*bi;out[3*N+i]=y[2*N+j]+y[2*N+l]-2*br-(V-W)*br;out[4*N+i]=y[5*N+j]-y[5*N+i];let sl=y[l]**2+y[N+l]**2-y[2*N+l]**2-y[3*N+l]**2;out[5*N+i]=c*(e-y[4*N+l])+g*(s-sl);}}
  function step(){force(z,ks[0]);for(let k=1;k<4;k++){let f=k===3?dt:dt/2;for(let i=0;i<z.length;i++)tmp[i]=z[i]+f*ks[k-1][i];force(tmp,ks[k]);}for(let i=0;i<z.length;i++)z[i]+=dt*(ks[0][i]+2*ks[1][i]+2*ks[2][i]+ks[3][i])/6;}
  function proj(x,m){let r=0,s=0;for(let i=0;i<N;i++){let q=2*pi*m*i/base;r+=x[i]*Math.cos(q);s-=x[i]*Math.sin(q);}return [r/N,s/N];}
  function lap(x){return Float64Array.from(x,(w,i)=>x[(i+1)%N]+x[(i+N-1)%N]-2*w);}
  let zr=Float64Array.from(x,w=>Math.cos(a*w/2)),zi=Float64Array.from(x,w=>Math.sin(a*w/2)),lr=lap(zr),li=lap(zi),llr=lap(lr),lli=lap(li);
  let acc=Float64Array.from(x,(_,i)=>2*(lr[i]**2+li[i]**2-zr[i]*llr[i]-zi[i]*lli[i])),exact=proj(acc,q0),quad=[0,0];
  for(let j=1;j<3;j++){let w=a*a/8*C(ms[j],ms[j-1])*amp[j]*amp[j-1],ph=cfg.ph[j]-cfg.ph[j-1];quad[0]+=w*Math.cos(ph);quad[1]+=w*Math.sin(ph);}
  let theta=Float64Array.from(x,w=>a*w),linearEnergy=theta.reduce((s,w,i)=>s+(theta[(i+1)%N]-w)**2/4,0)/N;
  function measure(){let E=0,A=0,B=0,K=0,narr=new Float64Array(N),sarr=new Float64Array(N);for(let i=0;i<N;i++){let j=(i+1)%N,aa=z[i]**2+z[N+i]**2,bb=z[2*N+i]**2+z[3*N+i]**2,n=aa+bb,s=aa-bb,e=z[4*N+i],p=z[5*N+i];narr[i]=n-1;sarr[i]=s;A+=aa;B+=bb;K+=p*p/2;E+=(z[j]-z[i])**2+(z[N+j]-z[N+i])**2+(z[2*N+j]-z[2*N+i])**2+(z[3*N+j]-z[3*N+i])**2+u*(n-1)**2/2+v*s*s/2+g*e*s+c*e*e/2+p*p/2;}return {E:E/N,A:A/N,B:B/N,K:K/N/ed,local:z[5*N]**2/2/ed,nq:proj(narr,q0),sq:proj(sarr,q0),newN:[2,4,6,8,10,14,18,22].reduce((s,m)=>s+2*proj(narr,m).reduce((r,w)=>r+w*w,0),0)};}
  const init=measure();let drift=0,act=0,peak=0,local=0,early=null,rows=[];
  for(let j=1;j<=Math.round(T/dt);j++){step();if(j===Math.round(.04/dt)||j%Math.round(.2/dt)===0){let m=measure(),t=j*dt;drift=Math.max(drift,Math.abs(m.E/ed-1));act=Math.max(act,Math.abs(m.A-.5),Math.abs(m.B-.5));peak=Math.max(peak,m.K);local=Math.max(local,m.local);if(j===Math.round(.04/dt))early=m.nq.map(w=>2*w/(t*t));if([1,2,4,8].some(w=>Math.abs(w-t)<dt/2))rows.push({t,...m});}}
  return {N,ed,dt,name:cfg.name,scale:a,initialEnergy:init.E,linearEnergy,exact,quad,early,drift,act,peak,local,rows};
 }
 let rows=[];for(let N of [64,128])for(let ed of [1e-4,1e-5])for(let cfg of configs)for(let dt of [.01,.005])rows.push(run(N,ed,dt,cfg));
 const norm=x=>Math.hypot(...x),diff=(a,b)=>norm(a.map((w,i)=>w-b[i]));
 let maxDrift=Math.max(...rows.map(r=>r.drift)),maxAct=Math.max(...rows.map(r=>r.act)),maxEarly=Math.max(...rows.map(r=>diff(r.exact,r.early)/r.ed)),maxQuad=Math.max(...rows.map(r=>diff(r.exact,r.quad)/r.ed)),maxRef=0,maxSize=0;
 for(let r of rows.filter(r=>r.dt===.01)){let b=rows.find(x=>x.dt===.005&&x.N===r.N&&x.ed===r.ed&&x.name===r.name);for(let j=0;j<r.rows.length;j++)maxRef=Math.max(maxRef,diff(r.rows[j].nq,b.rows[j].nq)/r.ed,Math.abs(r.rows[j].K-b.rows[j].K));}
 for(let r of rows.filter(r=>r.N===64)){let b=rows.find(x=>x.N===128&&x.dt===r.dt&&x.ed===r.ed&&x.name===r.name);maxSize=Math.max(maxSize,Math.abs(r.peak-b.peak),diff(r.exact,b.exact)/r.ed);}
 let selected=rows.filter(r=>r.N===64&&r.dt===.005).map(r=>({ed:r.ed,name:r.name,accPerEnergy:norm(r.exact)/r.ed,quadraticPerEnergy:norm(r.quad)/r.ed,earlyPerEnergy:norm(r.early)/r.ed,globalPeak:r.peak,localPeak:r.local,newN8:r.rows.at(-1).newN}));
 let summary={trajectories:rows.length,ratio,maxDrift,maxAct,maxEarly,maxQuad,maxRef,maxSize,selected};
 if(maxDrift>1e-5||maxAct>1e-8||maxEarly>.02||maxQuad>.02||maxRef>.005||maxSize>1e-7)throw Error(JSON.stringify(summary));
 for(let ed of [1e-4,1e-5]){let bright=selected.find(r=>r.ed===ed&&r.name==="bright"),dark=selected.find(r=>r.ed===ed&&r.name==="dark");if(dark.accPerEnergy>bright.accPerEnergy*.01)throw Error("dark null failed");}
 return {summary,rows};
}
console.log(JSON.stringify(certificate(),null,2));
~~~
## Executed summary (complete rows produced by replay)
~~~json
{
  "trajectories": 104,
  "ratio": 0.32915033233601837,
  "maxDrift": 6.027067733782587e-11,
  "maxAct": 1.965094753586527e-14,
  "maxEarly": 0.00004877572166063301,
  "maxQuad": 0.00003823201446743116,
  "maxRef": 1.9902242076597076e-9,
  "maxSize": 3.2529534621517087e-14,
  "selected": [
    {
      "ed": 0.0001,
      "name": "bright",
      "accPerEnergy": 0.34258706199549593,
      "quadraticPerEnergy": 0.34262135556836093,
      "earlyPerEnergy": 0.3425383055502871,
      "globalPeak": 0.6685196549877203,
      "localPeak": 0.05895620458170753,
      "newN8": 4.801624685327681e-8
    },
    {
      "ed": 0.0001,
      "name": "dark",
      "accPerEnergy": 4.4413326624533014e-13,
      "quadraticPerEnergy": 2.0979286586884886e-17,
      "earlyPerEnergy": 0.000012652409796926885,
      "globalPeak": 0.6687516972536212,
      "localPeak": 0.3516245956413229,
      "newN8": 1.678641063025523e-8
    },
    {
      "ed": 0.0001,
      "name": "golden",
      "accPerEnergy": 0.2526118247926422,
      "quadraticPerEnergy": 0.2526371116855655,
      "earlyPerEnergy": 0.25257587422741956,
      "globalPeak": 0.6686255340985311,
      "localPeak": 0.22395520960502432,
      "newN8": 3.3766310107107044e-8
    },
    {
      "ed": 0.0001,
      "name": "non-golden",
      "accPerEnergy": 0.09121474368852564,
      "quadraticPerEnergy": 0.09122387444631282,
      "earlyPerEnergy": 0.09120176262399701,
      "globalPeak": 0.6687352476523816,
      "localPeak": 1.7781667004068644,
      "newN8": 1.90003108329627e-8
    },
    {
      "ed": 0.0001,
      "name": "random0",
      "accPerEnergy": 0.3271815264981466,
      "quadraticPerEnergy": 0.32721427795026725,
      "earlyPerEnergy": 0.32713496341071363,
      "globalPeak": 0.668540054835406,
      "localPeak": 0.3285516157967812,
      "newN8": 4.5270694970784326e-8
    },
    {
      "ed": 0.0001,
      "name": "random1",
      "accPerEnergy": 0.09777851572651193,
      "quadraticPerEnergy": 0.09778830352988518,
      "earlyPerEnergy": 0.09776460135011161,
      "globalPeak": 0.6687327950625607,
      "localPeak": 1.686373427351001,
      "newN8": 1.9330397236063165e-8
    },
    {
      "ed": 0.0001,
      "name": "random2",
      "accPerEnergy": 0.3294474820794019,
      "quadraticPerEnergy": 0.32948046035734263,
      "earlyPerEnergy": 0.3294005962495404,
      "globalPeak": 0.6685371131533249,
      "localPeak": 0.14146219160483137,
      "newN8": 4.566660695793139e-8
    },
    {
      "ed": 0.0001,
      "name": "random3",
      "accPerEnergy": 0.09014404853866527,
      "quadraticPerEnergy": 0.09015307211813589,
      "earlyPerEnergy": 0.0901312206582682,
      "globalPeak": 0.6687356315624712,
      "localPeak": 0.17198051765753092,
      "newN8": 1.894864180004031e-8
    },
    {
      "ed": 0.0001,
      "name": "random4",
      "accPerEnergy": 0.33153651476138346,
      "quadraticPerEnergy": 0.3315697021552296,
      "earlyPerEnergy": 0.33148933170251615,
      "globalPeak": 0.6685343831603935,
      "localPeak": 0.41796190902560826,
      "newN8": 4.603402820986217e-8
    },
    {
      "ed": 0.0001,
      "name": "random5",
      "accPerEnergy": 0.08246117485417687,
      "quadraticPerEnergy": 0.08246942936424588,
      "earlyPerEnergy": 0.08244944018486475,
      "globalPeak": 0.6687382533839815,
      "localPeak": 1.2503802083079247,
      "newN8": 1.859577918380841e-8
    },
    {
      "ed": 0.0001,
      "name": "random6",
      "accPerEnergy": 0.33344750249638583,
      "quadraticPerEnergy": 0.33348088118377256,
      "earlyPerEnergy": 0.3334000471889534,
      "globalPeak": 0.668531870721273,
      "localPeak": 2.8276817668929235,
      "newN8": 4.6372169491413434e-8
    },
    {
      "ed": 0.0001,
      "name": "random7",
      "accPerEnergy": 0.07473402034485184,
      "quadraticPerEnergy": 0.0747415013533821,
      "earlyPerEnergy": 0.07472338558876886,
      "globalPeak": 0.6687406548940087,
      "localPeak": 0.5626156314146173,
      "newN8": 1.8272566781249045e-8
    },
    {
      "ed": 0.0001,
      "name": "power",
      "accPerEnergy": 0.3398876318996965,
      "quadraticPerEnergy": 0.33992586389734214,
      "earlyPerEnergy": 0.33983917642370165,
      "globalPeak": 0.6466976112271423,
      "localPeak": 0.16446989342008647,
      "newN8": 5.846698785454666e-8
    },
    {
      "ed": 0.00001,
      "name": "bright",
      "accPerEnergy": 0.3426106333909702,
      "quadraticPerEnergy": 0.3426140627387879,
      "earlyPerEnergy": 0.3425618576693105,
      "globalPeak": 0.6688586079037427,
      "localPeak": 0.059016018981947686,
      "newN8": 4.805171913473387e-10
    },
    {
      "ed": 0.00001,
      "name": "dark",
      "accPerEnergy": 2.4987865762990075e-14,
      "quadraticPerEnergy": 2.9808313823543375e-17,
      "earlyPerEnergy": 0.000012646999595196706,
      "globalPeak": 0.6688818095738132,
      "localPeak": 0.35148933237001023,
      "newN8": 1.679764521884691e-10
    },
    {
      "ed": 0.00001,
      "name": "golden",
      "accPerEnergy": 0.25263029708076484,
      "quadraticPerEnergy": 0.25263282577486446,
      "earlyPerEnergy": 0.25259433527810654,
      "globalPeak": 0.6688691945386074,
      "localPeak": 0.22394376839074864,
      "newN8": 3.3790870880775456e-10
    },
    {
      "ed": 0.00001,
      "name": "non-golden",
      "accPerEnergy": 0.09122182220805018,
      "quadraticPerEnergy": 0.09122273528988888,
      "earlyPerEnergy": 0.09120883534930775,
      "globalPeak": 0.6688801647648522,
      "localPeak": 1.7785350820290442,
      "newN8": 1.9013301799952933e-10
    },
    {
      "ed": 0.00001,
      "name": "random0",
      "accPerEnergy": 0.3272043103232508,
      "quadraticPerEnergy": 0.32720758546287315,
      "earlyPerEnergy": 0.32715772806659094,
      "globalPeak": 0.6688606476277552,
      "localPeak": 0.3286932707120685,
      "newN8": 4.5304085682415323e-10
    },
    {
      "ed": 0.00001,
      "name": "random1",
      "accPerEnergy": 0.09778609382673928,
      "quadraticPerEnergy": 0.09778707261320238,
      "earlyPerEnergy": 0.09777216841373136,
      "globalPeak": 0.668879919530298,
      "localPeak": 1.6865667510048183,
      "newN8": 1.934364966028157e-10
    },
    {
      "ed": 0.00001,
      "name": "random2",
      "accPerEnergy": 0.3294703841455906,
      "quadraticPerEnergy": 0.3294736819674454,
      "earlyPerEnergy": 0.3294234869208589,
      "globalPeak": 0.6688603534950961,
      "localPeak": 0.14152678646662184,
      "newN8": 4.570029919811324e-10
    },
    {
      "ed": 0.00001,
      "name": "random3",
      "accPerEnergy": 0.09015104538206524,
      "quadraticPerEnergy": 0.09015194774579408,
      "earlyPerEnergy": 0.09013821342689685,
      "globalPeak": 0.6688802031528844,
      "localPeak": 0.1719852463037434,
      "newN8": 1.8961591600086532e-10
    },
    {
      "ed": 0.00001,
      "name": "random4",
      "accPerEnergy": 0.33155952511230197,
      "quadraticPerEnergy": 0.33156284384548596,
      "earlyPerEnergy": 0.33151232313416756,
      "globalPeak": 0.6688600805315736,
      "localPeak": 0.4191106173486767,
      "newN8": 4.606799935679249e-10
    },
    {
      "ed": 0.00001,
      "name": "random5",
      "accPerEnergy": 0.08246758418848274,
      "quadraticPerEnergy": 0.0824684096444395,
      "earlyPerEnergy": 0.0824558443242734,
      "globalPeak": 0.668880465310218,
      "localPeak": 1.2510538586859161,
      "newN8": 1.8608449472831897e-10
    },
    {
      "ed": 0.00001,
      "name": "random6",
      "accPerEnergy": 0.3334706112902196,
      "quadraticPerEnergy": 0.33347394915137557,
      "earlyPerEnergy": 0.33342313688645203,
      "globalPeak": 0.6688598293191635,
      "localPeak": 2.8299402781690515,
      "newN8": 4.640639641072277e-10
    },
    {
      "ed": 0.00001,
      "name": "random7",
      "accPerEnergy": 0.07473983640726002,
      "quadraticPerEnergy": 0.07474058451285534,
      "earlyPerEnergy": 0.0747291956293682,
      "globalPeak": 0.6688807054388461,
      "localPeak": 0.5633228798477262,
      "newN8": 1.8284981748472157e-10
    },
    {
      "ed": 0.00001,
      "name": "power",
      "accPerEnergy": 0.33991425773902173,
      "quadraticPerEnergy": 0.3399180809318216,
      "earlyPerEnergy": 0.3398657802861503,
      "globalPeak": 0.6471714571144774,
      "localPeak": 0.16448684060914098,
      "newN8": 5.854923361582622e-10
    }
  ]
}
~~~
