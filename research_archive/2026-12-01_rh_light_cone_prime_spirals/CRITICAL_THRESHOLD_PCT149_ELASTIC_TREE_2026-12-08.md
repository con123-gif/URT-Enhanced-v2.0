# PCT149 — local elastic equilibrium generates adjustable hierarchy, not a universal scale
2026-12-08. Independent physics-discovery threshold lane; manager handoff. OPEN for physical/arithmetic identification; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING only for the specified finite elastic-tree theorem and executed model controls. PCT148 commit 8ee20b48de8d35beb12db7186d996c6005e58c62 inspected; it prescribed lengths and found non-golden controls comparable. AGENTS, leading state/log/protocol, continuity, latest board tail and unrelated CI summary read (47958144835 PASS, not this certificate). Board retains reciprocal compliant contact assignment; this is a compliant distributed elastic-link network, extending our prior waveguide work, not an implementation of the manager's specific microscopic contact model. No changes to protected files, gates, registry, board or schedules. Historical archives not exhaustively searched.
 
Hypothesis: local mechanical energy minimization rather than a prescribed geometric progression might spontaneously generate a preferred logarithmic hierarchy, visible in causal waves. Model: binary tree topology selected as a test geometry, root pinned at (0,0), 2^D terminal positions at height H=1, horizontal positions uniform, randomly permuted or independently randomized. Internal nodes minimize positive zero-rest spring energy U=sum_i w_i |r_i-r_parent|^2/2, w_i>0 in force/length units. For a network with fixed boundaries this quadratic is strictly convex on free nodes: a zero quadratic perturbation would be constant along edges and vanish at pinned boundaries. Exact series/parallel spring elimination gives unique minimizer without fitting or specifying lengths. Test w_i proportional to 2^[-a(depth-1)] for four exponents a=0,.5,1,1.5 plus edge-randomized stiffness controls. This is investigator-selected power-law weighting by downstream terminal count, not an inferred microscopic law. Neither phi nor 1/2 appears as a target in the dynamics (the exponent .5 is one generic control, not a fitted target). For layer-uniform stiffness, vertical geometry is independent of terminal horizontal positions: all nodes of a layer have common height, and 2^j w_j dy_j is constant by force balance. Thus dy_j/dy_(j+1)=2^(1-a), an exact continuous family, not universal; a golden vertical ratio would require selecting a=1-log_2(phi) after the fact. Actual Euclidean edge lengths include horizontal displacement and need not have a constant ratio. Falsifiable prediction: change stiffness exponent by Delta a, keep terminal heights/topology fixed; the ratio of consecutive vertical increments is multiplied by 2^(-Delta a). This is a narrow obstruction to scale selection from this elastic equilibrium, not a general no-go for geometry or RH. Static energy has dimensions of energy and no reference to zeta.

Wave model: use the equilibrium geometry as a prestressed network, tension F_i=w_i L_i, independently chosen line density F_i/c^2 to give common speed c; small transverse motion at massless junctions, terminal in-plane anchors free in transverse motion (ideal sliding guides). Root is attached to a uniform two-sided lead rather than fixed in transverse direction. This is an idealized acoustic realization, not nonlinear spring dynamics or a derivation of material densities. Characteristic impedance Z_i=F_i/c; match sum of two root branch impedances to lead impedance for comparison. With k=omega/c, dimensionless outgoing force admittance B=sum child admittances, edge input B_i=Z_i(B cos(kL_i)+Z_i sin(kL_i))/(Z_i cos(kL_i)-B sin(kL_i)), free terminal B=0. Lead power T=4/(4+B_root^2), R=1-T, in lead impedance units. Passive, amplitude-independent, causal, no dissipation; reduction in transmission is reflection, not loss. At low k, B_root/k tends to sum Z_i L_i by recursion; independent two-stub analytic check. Flux check is algebraically dependent on the formulas and not an independent integration. A critical energy cannot be selected in this linear model. Compare log-transmission correlation at ratios 1.4,phi,2 on common k window [.1,100], descriptive only; no fit or zeta amplitudes. Additional shuffled lengths preserving length multiset and power-law lengths preserving sum, both synthetic acoustic controls, not realizable embeddings of same planar equilibrium. Refinement doubles grid only. No prime statistics or independent arithmetic observable mapping; correlations are not evidence of RH. One seed per D, finite depths, fixed binary topology, imposed weights, chosen density and lead impedance, ideal junctions and guide constraints, no continuum nonlinear or laboratory/CI validation. No substantial new fundamental discovery or decisive falsification of the broader hypothesis. Next: pursue manager's reciprocal compliant contact assignment directly, with autonomous local material stiffness rather than prescribed depth-dependent weights, testing nonlinear saturation with independent physical observables.
 
## Reproduce
Save code as pct149.js and run node pct149.js. Executed in JS sandbox. Assertions throw on failure. Full output follows.

~~~js
function experiment(){
 const phi=(1+Math.sqrt(5))/2;
 function rng(seed){return ()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}}
 function shuffle(a,r){for(let j=a.length-1;j>0;j--){let k=Math.floor(r()*(j+1));[a[j],a[k]]=[a[k],a[j]]}return a}
 function median(a){let b=a.slice().sort((a,b)=>a-b);return (b[(b.length-1)>>1]+b[b.length>>1])/2}
 function mean(a){return a.reduce((s,x)=>s+x,0)/a.length}
 function build(D,a,kind,seed){
  const r=rng(seed),N=2**(D+1),first=2**D, X=Array(N).fill(0),Y=X.slice(),w=X.slice(),K=X.slice(),A=X.slice(),B=X.slice();
  let leaves=Array.from({length:first},(_,i)=>(i+.5)/first-0.5);
  if(kind==="scrambled")shuffle(leaves,r);
  if(kind==="randomTerminals")leaves=leaves.map(()=>r()-.5).sort((a,b)=>a-b);
  for(let i=first;i<N;i++){X[i]=A[i]=leaves[i-first];Y[i]=B[i]=1;K[i]=Infinity}
  for(let i=2;i<N;i++){let d=Math.floor(Math.log2(i));w[i]=2**(-(d-1)*a)*(kind==="randomStiffness"?Math.exp(2*(r()-.5)):1)}
  for(let i=first-1;i>=1;i--){let j=i*2,h=j+1, u=1/(1/w[j]+1/K[j]),v=1/(1/w[h]+1/K[h]);K[i]=u+v;A[i]=(u*A[j]+v*A[h])/K[i];B[i]=(u*B[j]+v*B[h])/K[i]}
  for(let i=2;i<first;i++){let p=i>>1;X[i]=(w[i]*X[p]+K[i]*A[i])/(w[i]+K[i]);Y[i]=(w[i]*Y[p]+K[i]*B[i])/(w[i]+K[i])}
  let L=X.map((x,i)=>i<2?0:Math.hypot(x-X[i>>1],Y[i]-Y[i>>1]));
  function energy(x,y){let e=0;for(let i=2;i<N;i++){let p=i>>1;e+=w[i]*((x[i]-x[p])**2+(y[i]-y[p])**2)/2}return e}
  let residual=0,err=0;for(let i=2;i<first;i++){let p=i>>1,j=2*i,h=j+1;for(let u of [X,Y])residual=Math.max(residual,Math.abs(w[i]*(u[i]-u[p])+w[j]*(u[i]-u[j])+w[h]*(u[i]-u[h])))}
  let e0=energy(X,Y),minIncrease=Infinity;
  for(let t=0;t<4;t++){let x=X.slice(),y=Y.slice();for(let i=2;i<first;i++){x[i]+=.02*(r()-.5);y[i]+=.02*(r()-.5)}minIncrease=Math.min(minIncrease,energy(x,y)-e0)}
  const q=2**(a-1),dy=Array.from({length:D},(_,j)=>q**j),sum=dy.reduce((s,x)=>s+x,0);let levels=[];
  for(let j=1;j<=D;j++){let lens=L.slice(2**j,2**(j+1)),ys=[];for(let i=2**j;i<2**(j+1);i++){ys.push(Y[i]-Y[i>>1]);if(kind!=="randomStiffness")err=Math.max(err,Math.abs(ys.at(-1)-dy[j-1]/sum))}
   levels.push({medianL:median(lens),medianDY:median(ys)})}
  if(!(residual<1e-12&&minIncrease>0&&err<1e-12&&Math.min(...L.slice(2))>0))throw Error("equilibrium");
  return {D,a,kind,seed,N,first,L,w,e0,residual,err,minIncrease,levels}
 }
 function scatter(k,L,z,N,first){
  const B=Array(N).fill(0);
  for(let i=N-1;i>=2;i--){let b=i>=first?0:B[2*i]+B[2*i+1],c=Math.cos(k*L[i]),s=Math.sin(k*L[i]);B[i]=z[i]*(b*c+z[i]*s)/(z[i]*c-b*s)}
  let b=B[2]+B[3],d=4+b*b;return {T:4/d,R:b*b/d,B:b}
 }
 function corr(a,lag){let n=a.length-lag,x=0,y=0,xx=0,yy=0,xy=0;for(let i=0;i<n;i++){let u=a[i],v=a[i+lag];x+=u;y+=v;xx+=u*u;yy+=v*v;xy+=u*v}return (xy-x*y/n)/Math.sqrt((xx-x*x/n)*(yy-y*y/n))}
 function waves(g,control="equilibrium",M=4096){
  let {L,w,N,first,seed}=g;L=L.slice();let r=rng(seed+31),total=L.reduce((s,x)=>s+x,0);
  if(control==="shuffledLengths")L=[0,0,...shuffle(L.slice(2),r)];
  if(control==="powerLawLengths"){let sorted=L.slice(2).sort((a,b)=>a-b),lo=sorted[0],hi=sorted.at(-1),order=Array.from({length:N-2},(_,i)=>i+2).sort((a,b)=>L[a]-L[b]);for(let j=0;j<order.length;j++)L[order[j]]=lo+(hi-lo)*(j/(order.length-1))**2;let s=L.reduce((a,b)=>a+b,0);L=L.map(x=>x*total/s)}
  const z=L.map((l,i)=>l*w[i]),z0=z[2]+z[3];for(let i=2;i<N;i++)z[i]/=z0; // matched total root branch impedance / lead impedance
  let a=[],sum=0,flux=0,span=Math.log(1000),step=span/(M-1);
  for(let i=0;i<M;i++){let k=.1*Math.exp(step*i),v=scatter(k,L,z,N,first);if(!Number.isFinite(v.T))throw Error("scattering nonfinite");sum+=v.T;a.push(-Math.log(Math.max(v.T,1e-20)));flux=Math.max(flux,Math.abs(v.T+v.R-1))}
  let low=scatter(1e-7,L,z,N,first).B/1e-7, mass=L.reduce((s,l,i)=>s+z[i]*l,0),lowError=Math.abs(low/mass-1);
  let lag=Math.round(Math.log(phi)/step),lags=[1.4,phi,2].map(q=>corr(a,Math.round(Math.log(q)/step)));
  if(!(flux<1e-12&&lowError<1e-9))throw Error("wave controls");
  return {control,M,meanT:sum/M,logCorr:lags,flux,lowError,totalLength:L.reduce((s,x)=>s+x,0)}
 }
 let rows=[],refine;
 for(let D of [4,6,8])for(let a of [0,.5,1,1.5])for(let kind of ["ordered","scrambled","randomStiffness","randomTerminals"]){
  let g=build(D,a,kind,149+D),v=waves(g);let l=g.levels;
  rows.push({D,a,kind,seed:g.seed,E:g.e0,residual:g.residual,verticalError:g.err,minIncrease:g.minIncrease,verticalRatios:l.slice(1).map((v,i)=>l[i].medianDY/v.medianDY),lengthRatios:l.slice(1).map((v,i)=>l[i].medianL/v.medianL),...v});
  if(D===6&&a===.5&&kind==="ordered"){refine=waves(g,"equilibrium",8192);for(let control of ["shuffledLengths","powerLawLengths"])rows.push({D,a,kind,seed:g.seed,...waves(g,control)})}
 }
 // independent two identical free stubs at common junction: Z=1/2 each.
 let analyticError=0;
 for(let k of [.1,.4,1,2,4,8]){let v=scatter(k,[0,0,1,1],[0,0,.5,.5],4,2);analyticError=Math.max(analyticError,Math.abs(v.T-4/(4+Math.tan(k)**2)))}
 if(analyticError>1e-12)throw Error("two stub analytic");
 let b=rows.find(x=>x.D===6&&x.a===.5&&x.kind==="ordered"&&x.control==="equilibrium");
 return {rows,refine,refinementMeanDifference:Math.abs(refine.meanT-b.meanT),analyticError,samples:rows.reduce((s,x)=>s+x.M,refine.M),maxForceResidual:Math.max(...rows.map(x=>x.residual??0)),maxVerticalError:Math.max(...rows.map(x=>x.verticalError??0)),maxFlux:Math.max(...rows.map(x=>x.flux)),maxLowError:Math.max(...rows.map(x=>x.lowError))}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Executed results
~~~json
{
  "rows": [
    {
      "D": 4,
      "a": 0,
      "kind": "ordered",
      "seed": 153,
      "E": 0.6027529761904762,
      "residual": 3.3306690738754696e-16,
      "verticalError": 1.6653345369377348e-16,
      "minIncrease": 0.0013949799807586594,
      "verticalRatios": [
        1.9999999999999987,
        2.0000000000000018,
        2.0000000000000036
      ],
      "lengthRatios": [
        1.9391054381919226,
        2.029235234711487,
        1.8469119917002972
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7216095386560049,
      "logCorr": [
        0.07290637306052393,
        0.00975221528983864,
        -0.07504739732109884
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.552713678800501e-15,
      "totalLength": 4.67862067607491
    },
    {
      "D": 4,
      "a": 0,
      "kind": "scrambled",
      "seed": 153,
      "E": 0.9982142857142857,
      "residual": 3.3306690738754696e-16,
      "verticalError": 1.6653345369377348e-16,
      "minIncrease": 0.0012591752603745565,
      "verticalRatios": [
        1.9999999999999987,
        2.0000000000000018,
        2.0000000000000036
      ],
      "lengthRatios": [
        1.9988059281390456,
        1.4293714388714294,
        0.9524716850270796
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.6952092953734499,
      "logCorr": [
        0.10166343982571777,
        -0.01042855500753376,
        -0.057644784502257934
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 1.1102230246251565e-14,
      "totalLength": 7.003647361439275
    },
    {
      "D": 4,
      "a": 0,
      "kind": "randomStiffness",
      "seed": 153,
      "E": 0.4124497428611785,
      "residual": 4.649058915617843e-16,
      "verticalError": 0,
      "minIncrease": 0.001268125530564046,
      "verticalRatios": [
        2.5514720810858558,
        2.258926978784901,
        3.359530816057656
      ],
      "lengthRatios": [
        2.5373256073397137,
        2.1844428969436382,
        2.260482245602153
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7202957214647407,
      "logCorr": [
        0.019250549934413396,
        -0.0036305089073945585,
        -0.06986477668648935
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.440892098500626e-15,
      "totalLength": 4.182004468851807
    },
    {
      "D": 4,
      "a": 0,
      "kind": "randomTerminals",
      "seed": 153,
      "E": 0.6131355429648019,
      "residual": 3.3306690738754696e-16,
      "verticalError": 1.6653345369377348e-16,
      "minIncrease": 0.0012564582988309203,
      "verticalRatios": [
        1.9999999999999987,
        2.0000000000000018,
        2.0000000000000036
      ],
      "lengthRatios": [
        1.9049918206432208,
        2.1197443033322916,
        1.8911325851092518
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7208457251727012,
      "logCorr": [
        0.06465868433873768,
        0.03905165575764597,
        -0.06180340306553067
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.774758283725532e-15,
      "totalLength": 4.779418365930671
    },
    {
      "D": 4,
      "a": 0.5,
      "kind": "ordered",
      "seed": 153,
      "E": 0.4322824411754771,
      "residual": 2.220446049250313e-16,
      "verticalError": 1.6653345369377348e-16,
      "minIncrease": 0.0006802510087026703,
      "verticalRatios": [
        1.4142135623730956,
        1.4142135623730931,
        1.414213562373098
      ],
      "lengthRatios": [
        1.3885243997769188,
        1.4401805541958008,
        1.3568138912962866
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7223861093156674,
      "logCorr": [
        0.024038156498803757,
        -0.004133209629206655,
        -0.07268936116566942
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.774758283725532e-15,
      "totalLength": 6.029299363595621
    },
    {
      "D": 4,
      "a": 0.5,
      "kind": "scrambled",
      "seed": 153,
      "E": 0.5633711401694635,
      "residual": 2.220446049250313e-16,
      "verticalError": 1.6653345369377348e-16,
      "minIncrease": 0.0006649583797072589,
      "verticalRatios": [
        1.4142135623730956,
        1.4142135623730931,
        1.414213562373098
      ],
      "lengthRatios": [
        1.4138508507396002,
        1.2161571597407297,
        0.9376388580554853
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7088223344608096,
      "logCorr": [
        0.04706013269635265,
        0.013955753734930751,
        -0.06338040273654491
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 6.439293542825908e-15,
      "totalLength": 7.734057566140633
    },
    {
      "D": 4,
      "a": 0.5,
      "kind": "randomStiffness",
      "seed": 153,
      "E": 0.31091544059444953,
      "residual": 2.636779683484747e-16,
      "verticalError": 0,
      "minIncrease": 0.0006328925708471989,
      "verticalRatios": [
        1.8053997927319119,
        1.5216221549655302,
        2.49226294251878
      ],
      "lengthRatios": [
        1.8292205181348722,
        1.5180874265449424,
        2.0803712264085203
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7227118258739079,
      "logCorr": [
        0.05203145434184749,
        0.027276355400288353,
        -0.09071917980615879
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.774758283725532e-15,
      "totalLength": 5.141773932208655
    },
    {
      "D": 4,
      "a": 0.5,
      "kind": "randomTerminals",
      "seed": 153,
      "E": 0.43414925036119517,
      "residual": 2.220446049250313e-16,
      "verticalError": 1.6653345369377348e-16,
      "minIncrease": 0.000638486891374912,
      "verticalRatios": [
        1.4142135623730956,
        1.4142135623730931,
        1.414213562373098
      ],
      "lengthRatios": [
        1.3823538749541107,
        1.4475661865819964,
        1.3824018354649392
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7216698233907957,
      "logCorr": [
        0.024866066865108335,
        -0.01100412549935375,
        -0.08033805407452006
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.774758283725532e-15,
      "totalLength": 6.0894708658266525
    },
    {
      "D": 4,
      "a": 1,
      "kind": "ordered",
      "seed": 153,
      "E": 0.27376302083333337,
      "residual": 6.938893903907228e-18,
      "verticalError": 0,
      "minIncrease": 0.00035118619847651633,
      "verticalRatios": [
        1,
        1,
        1
      ],
      "lengthRatios": [
        0.9879016959509875,
        1.011468935821954,
        0.9977035718023547
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7224448385656692,
      "logCorr": [
        0.04495444931559871,
        -0.008364038043723437,
        -0.08463348179616123
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.774758283725532e-15,
      "totalLength": 7.887994723437666
    },
    {
      "D": 4,
      "a": 1,
      "kind": "scrambled",
      "seed": 153,
      "E": 0.3143107096354166,
      "residual": 6.938893903907228e-18,
      "verticalError": 0,
      "minIncrease": 0.00038303942251372014,
      "verticalRatios": [
        1,
        1,
        1
      ],
      "lengthRatios": [
        0.9998915430696823,
        0.9288818164185119,
        0.8076111417074163
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7144979148685437,
      "logCorr": [
        0.05727400586181017,
        -0.012065046752665355,
        -0.05633150470846928
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.6629367034256575e-15,
      "totalLength": 9.013900392987942
    },
    {
      "D": 4,
      "a": 1,
      "kind": "randomStiffness",
      "seed": 153,
      "E": 0.21193510108175334,
      "residual": 6.938893903907228e-17,
      "verticalError": 0,
      "minIncrease": 0.0003542881407900822,
      "verticalRatios": [
        1.2780196322889499,
        1.0182493209720116,
        1.84187195497639
      ],
      "lengthRatios": [
        1.3086659664250768,
        1.007071360369606,
        1.647350535477878
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7226069976916886,
      "logCorr": [
        0.033633062460827645,
        0.00010240156555944561,
        -0.062401234579793845
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.218847493575595e-15,
      "totalLength": 6.608570961607883
    },
    {
      "D": 4,
      "a": 1,
      "kind": "randomTerminals",
      "seed": 153,
      "E": 0.27326399941386426,
      "residual": 6.938893903907228e-18,
      "verticalError": 0,
      "minIncrease": 0.00036542894088864575,
      "verticalRatios": [
        1,
        1,
        1
      ],
      "lengthRatios": [
        0.9881855770884239,
        1.007531799209648,
        0.9916423305482107
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7231006030037155,
      "logCorr": [
        0.05557811532297608,
        0.003717483996108521,
        -0.09833142568523266
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.774758283725532e-15,
      "totalLength": 7.908239498254859
    },
    {
      "D": 4,
      "a": 1.5,
      "kind": "ordered",
      "seed": 153,
      "E": 0.1503578617162613,
      "residual": 2.7755575615628914e-17,
      "verticalError": 5.551115123125783e-17,
      "minIncrease": 0.0001986076896894895,
      "verticalRatios": [
        0.7071067811865477,
        0.7071067811865472,
        0.7071067811865479
      ],
      "lengthRatios": [
        0.7006032805993557,
        0.7128409875453974,
        0.7076707890898924
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7228975721033732,
      "logCorr": [
        0.03239128571484959,
        0.020516181340804077,
        -0.08873622230781691
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.552713678800501e-15,
      "totalLength": 9.946849018574943
    },
    {
      "D": 4,
      "a": 1.5,
      "kind": "scrambled",
      "seed": 153,
      "E": 0.1619445752157076,
      "residual": 2.7755575615628914e-17,
      "verticalError": 5.551115123125783e-17,
      "minIncrease": 0.0002439234458278816,
      "verticalRatios": [
        0.7071067811865477,
        0.7071067811865472,
        0.7071067811865479
      ],
      "lengthRatios": [
        0.7070747081630364,
        0.677133667186074,
        0.6360227307514016
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7176983045862996,
      "logCorr": [
        0.03522873181251674,
        0.03707385586584055,
        -0.059847668072828424
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.440892098500626e-15,
      "totalLength": 10.651731547290389
    },
    {
      "D": 4,
      "a": 1.5,
      "kind": "randomStiffness",
      "seed": 153,
      "E": 0.12720306004305246,
      "residual": 2.42861286636753e-17,
      "verticalError": 0,
      "minIncrease": 0.0002211731027149666,
      "verticalRatios": [
        0.906302455000001,
        0.7144617180509817,
        1.2864667949633914
      ],
      "lengthRatios": [
        0.9299710848815063,
        0.7097754401483215,
        1.184813830767354
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7224377228013356,
      "logCorr": [
        0.036871502552697194,
        0.007436061408527272,
        -0.06630032636729419
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.774758283725532e-15,
      "totalLength": 8.412248557915262
    },
    {
      "D": 4,
      "a": 1.5,
      "kind": "randomTerminals",
      "seed": 153,
      "E": 0.14963468598320026,
      "residual": 2.7755575615628914e-17,
      "verticalError": 5.551115123125783e-17,
      "minIncrease": 0.00023780339885401403,
      "verticalRatios": [
        0.7071067811865477,
        0.7071067811865472,
        0.7071067811865479
      ],
      "lengthRatios": [
        0.7010938837850571,
        0.7150999235646659,
        0.7058749754253498
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7227021445273889,
      "logCorr": [
        0.02260781406171775,
        0.022462935021379762,
        -0.08665998897581322
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.218847493575595e-15,
      "totalLength": 9.937857265929207
    },
    {
      "D": 6,
      "a": 0,
      "kind": "ordered",
      "seed": 155,
      "E": 0.5731664826548898,
      "residual": 5.551115123125783e-16,
      "verticalError": 2.220446049250313e-16,
      "minIncrease": 0.0065615629030219,
      "verticalRatios": [
        1.9999999999999991,
        2.0000000000000027,
        1.9999999999999913,
        2.000000000000014,
        2
      ],
      "lengthRatios": [
        1.94499765496794,
        2.0503711401974596,
        1.8462783793394146,
        2.116222896987371,
        1.7600743289612277
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7212872956033561,
      "logCorr": [
        0.06338739688151217,
        0.004716413609573261,
        -0.03696795099536899
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 5.551115123125783e-15,
      "totalLength": 6.814601584341187
    },
    {
      "D": 6,
      "a": 0,
      "kind": "scrambled",
      "seed": 155,
      "E": 2.325350622439836,
      "residual": 5.551115123125783e-16,
      "verticalError": 2.220446049250313e-16,
      "minIncrease": 0.0053690494538516376,
      "verticalRatios": [
        1.9999999999999991,
        2.0000000000000027,
        1.9999999999999913,
        2.000000000000014,
        2
      ],
      "lengthRatios": [
        1.9908273581996325,
        1.9677281897618244,
        1.8325092255090245,
        0.9579667360823321,
        0.46424144600669753
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.6429989699080817,
      "logCorr": [
        0.06387725836542721,
        -0.02767931011135846,
        -0.06212530425339643
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.8191672047105385e-14,
      "totalLength": 19.25736219891151
    },
    {
      "D": 6,
      "a": 0,
      "kind": "randomStiffness",
      "seed": 155,
      "E": 0.4918043986174999,
      "residual": 1.020884765612351e-15,
      "verticalError": 0,
      "minIncrease": 0.007562570103733235,
      "verticalRatios": [
        3.516071954236582,
        1.3186158751154915,
        3.5674648430014844,
        1.2981014132629027,
        2.6691912560834457
      ],
      "lengthRatios": [
        3.460988534535162,
        1.2468479963535513,
        2.9979118895143677,
        1.4534235843187522,
        2.179479624313068
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7212368637251442,
      "logCorr": [
        0.041998583165814576,
        0.02186686945667199,
        -0.08210420147748375
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.218847493575595e-15,
      "totalLength": 6.149379400196423
    },
    {
      "D": 6,
      "a": 0,
      "kind": "randomTerminals",
      "seed": 155,
      "E": 0.5714708641376923,
      "residual": 5.551115123125783e-16,
      "verticalError": 2.220446049250313e-16,
      "minIncrease": 0.005798496905921491,
      "verticalRatios": [
        1.9999999999999991,
        2.0000000000000027,
        1.9999999999999913,
        2.000000000000014,
        2
      ],
      "lengthRatios": [
        1.9473890766271915,
        2.0653220456830934,
        1.8996549010262636,
        2.014096233519888,
        1.8688326532552357
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.722424897490021,
      "logCorr": [
        0.05335818905540726,
        0.04364621926603862,
        -0.02150574364829408
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.3306690738754696e-15,
      "totalLength": 6.887506869351185
    },
    {
      "D": 6,
      "a": 0.5,
      "kind": "ordered",
      "seed": 155,
      "E": 0.36873770504720665,
      "residual": 1.6653345369377348e-16,
      "verticalError": 2.706168622523819e-16,
      "minIncrease": 0.0019499646339810606,
      "verticalRatios": [
        1.4142135623730951,
        1.4142135623730936,
        1.4142135623730958,
        1.4142135623730943,
        1.4142135623731025
      ],
      "lengthRatios": [
        1.3925654612235132,
        1.4350740199588181,
        1.4076717548082,
        1.406820893714512,
        1.4145208701825767
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7237222701972311,
      "logCorr": [
        0.06369641002756009,
        -0.022007377880143217,
        -0.08886554174432716
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.1086244689504383e-15,
      "totalLength": 12.035405816205238
    },
    {
      "D": 6,
      "a": 0.5,
      "kind": "ordered",
      "seed": 155,
      "control": "shuffledLengths",
      "M": 4096,
      "meanT": 0.6862531070513034,
      "logCorr": [
        0.09732495737460649,
        0.07318801928934165,
        0.049878634226800035
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 5.329070518200751e-15,
      "totalLength": 12.035405816205238
    },
    {
      "D": 6,
      "a": 0.5,
      "kind": "ordered",
      "seed": 155,
      "control": "powerLawLengths",
      "M": 4096,
      "meanT": 0.7009356988550598,
      "logCorr": [
        0.07879778419263225,
        0.024480132177155712,
        -0.07245128748383114
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.1086244689504383e-15,
      "totalLength": 12.035405816205232
    },
    {
      "D": 6,
      "a": 0.5,
      "kind": "scrambled",
      "seed": 155,
      "E": 0.6717313513952641,
      "residual": 1.6653345369377348e-16,
      "verticalError": 2.706168622523819e-16,
      "minIncrease": 0.0015293894308266998,
      "verticalRatios": [
        1.4142135623730951,
        1.4142135623730936,
        1.4142135623730958,
        1.4142135623730943,
        1.4142135623731025
      ],
      "lengthRatios": [
        1.4106627304335058,
        1.4083684014821216,
        1.3920275768262955,
        1.1693040753887345,
        0.5836569600459569
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.6907674578604958,
      "logCorr": [
        0.03963734225128927,
        -0.021280653835414002,
        -0.02602402383911123
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 1.199040866595169e-14,
      "totalLength": 21.909918829963235
    },
    {
      "D": 6,
      "a": 0.5,
      "kind": "randomStiffness",
      "seed": 155,
      "E": 0.3315544424928159,
      "residual": 2.8275992658421956e-16,
      "verticalError": 0,
      "minIncrease": 0.0021291879665932822,
      "verticalRatios": [
        2.4757245135732266,
        0.9797122522294609,
        2.3536259791955345,
        0.9484689800079601,
        1.773584987608414
      ],
      "lengthRatios": [
        2.4113901454733577,
        0.9278356846979318,
        2.1488411441449475,
        1.0611747870634194,
        1.835855097583267
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.722245134566545,
      "logCorr": [
        0.03464577081427132,
        0.02481259024262857,
        -0.10883787944098751
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.3306690738754696e-15,
      "totalLength": 10.623066580396067
    },
    {
      "D": 6,
      "a": 0.5,
      "kind": "randomTerminals",
      "seed": 155,
      "E": 0.36521840770245967,
      "residual": 1.6653345369377348e-16,
      "verticalError": 2.706168622523819e-16,
      "minIncrease": 0.0016268127093953533,
      "verticalRatios": [
        1.4142135623730951,
        1.4142135623730936,
        1.4142135623730958,
        1.4142135623730943,
        1.4142135623731025
      ],
      "lengthRatios": [
        1.3936963317786124,
        1.4481313545591823,
        1.4033011091153957,
        1.417061533633479,
        1.410669416483066
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7221592006136772,
      "logCorr": [
        0.06862403049639,
        -0.004302349877617166,
        -0.07074434730765046
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.440892098500626e-15,
      "totalLength": 12.017611366414844
    },
    {
      "D": 6,
      "a": 1,
      "kind": "ordered",
      "seed": 155,
      "E": 0.18169352213541667,
      "residual": 5.551115123125783e-17,
      "verticalError": 1.3877787807814457e-16,
      "minIncrease": 0.0006984248588881303,
      "verticalRatios": [
        1,
        0.9999999999999997,
        1.0000000000000013,
        0.9999999999999993,
        0.9999999999999993
      ],
      "lengthRatios": [
        0.9901693040492373,
        1.0085157224833792,
        1.0013833231582308,
        0.9992870533799699,
        1.000713455275556
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7221668313403058,
      "logCorr": [
        0.04133271505473237,
        0.03907516384454343,
        -0.08263558837738916
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.6629367034256575e-15,
      "totalLength": 21.994232327847403
    },
    {
      "D": 6,
      "a": 1,
      "kind": "scrambled",
      "seed": 155,
      "E": 0.2295656998952231,
      "residual": 5.551115123125783e-17,
      "verticalError": 1.3877787807814457e-16,
      "minIncrease": 0.0005626105935875314,
      "verticalRatios": [
        1,
        0.9999999999999997,
        1.0000000000000013,
        0.9999999999999993,
        0.9999999999999993
      ],
      "lengthRatios": [
        0.9984014341217702,
        0.9985995995530986,
        0.9979139049087484,
        0.9479494142592783,
        0.7311342071134751
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7094158155930723,
      "logCorr": [
        0.0909701223068664,
        0.01428249455992434,
        -0.04487010389241349
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 6.439293542825908e-15,
      "totalLength": 28.32528937875601
    },
    {
      "D": 6,
      "a": 1,
      "kind": "randomStiffness",
      "seed": 155,
      "E": 0.1725450498802046,
      "residual": 1.0408340855860843e-16,
      "verticalError": 0,
      "minIncrease": 0.0007427534650595591,
      "verticalRatios": [
        1.7293016522925133,
        0.7102010799187722,
        1.5496918926925505,
        0.7359712814760414,
        1.146691853342216
      ],
      "lengthRatios": [
        1.699755883715185,
        0.6932891298901798,
        1.4773804004414979,
        0.7918864839142803,
        1.1899590536568667
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7229545440610364,
      "logCorr": [
        0.039367451503595774,
        -0.004640224075051292,
        -0.07840142980466983
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.6629367034256575e-15,
      "totalLength": 19.664952193970038
    },
    {
      "D": 6,
      "a": 1,
      "kind": "randomTerminals",
      "seed": 155,
      "E": 0.17951822795020622,
      "residual": 5.551115123125783e-17,
      "verticalError": 1.3877787807814457e-16,
      "minIncrease": 0.0005772915063868844,
      "verticalRatios": [
        1,
        0.9999999999999997,
        1.0000000000000013,
        0.9999999999999993,
        0.9999999999999993
      ],
      "lengthRatios": [
        0.990604237044265,
        1.0155387751368834,
        1.0051306681108818,
        0.997413758431862,
        1.002104247564379
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7224051044726557,
      "logCorr": [
        0.06259328898405508,
        0.024923031214908967,
        -0.06724267055453473
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.552713678800501e-15,
      "totalLength": 21.878551724184035
    },
    {
      "D": 6,
      "a": 1.5,
      "kind": "ordered",
      "seed": 155,
      "E": 0.06423839562131634,
      "residual": 6.938893903907228e-18,
      "verticalError": 5.551115123125783e-17,
      "minIncrease": 0.00032516193099033086,
      "verticalRatios": [
        0.7071067811865476,
        0.7071067811865476,
        0.7071067811865479,
        0.7071067811865471,
        0.7071067811865477
      ],
      "lengthRatios": [
        0.7016371987506256,
        0.7114873068936136,
        0.708133844964108,
        0.7071748507759231,
        0.7070779475820641
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7241463289010267,
      "logCorr": [
        0.06742343829171085,
        -0.00735065158151072,
        -0.055088561156462476
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.774758283725532e-15,
      "totalLength": 34.47559307788004
    },
    {
      "D": 6,
      "a": 1.5,
      "kind": "scrambled",
      "seed": 155,
      "E": 0.0709336725584773,
      "residual": 6.938893903907228e-18,
      "verticalError": 5.551115123125783e-17,
      "minIncrease": 0.00028082318920238936,
      "verticalRatios": [
        0.7071067811865476,
        0.7071067811865476,
        0.7071067811865479,
        0.7071067811865471,
        0.7071067811865477
      ],
      "lengthRatios": [
        0.7062208539514387,
        0.7067748517826539,
        0.7068971235490435,
        0.6912720048095039,
        0.6361404947734469
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7164871925160028,
      "logCorr": [
        0.0665920478740494,
        0.005721623696015844,
        -0.02249813662230361
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 5.551115123125783e-15,
      "totalLength": 38.0279335433827
    },
    {
      "D": 6,
      "a": 1.5,
      "kind": "randomStiffness",
      "seed": 155,
      "E": 0.06453877524293906,
      "residual": 1.734723475976807e-17,
      "verticalError": 0,
      "minIncrease": 0.0003308381976073471,
      "verticalRatios": [
        1.2004078625606318,
        0.4988197139148188,
        1.0213868726430997,
        0.5688689404467723,
        0.8391074758006567
      ],
      "lengthRatios": [
        1.1841387457899055,
        0.49125220298709177,
        1.0191918752896327,
        0.5648719058912153,
        0.8681204519871211
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.722924969979193,
      "logCorr": [
        0.06560904002153535,
        -0.005446870466922349,
        -0.0419545696183909
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.218847493575595e-15,
      "totalLength": 31.52551366776792
    },
    {
      "D": 6,
      "a": 1.5,
      "kind": "randomTerminals",
      "seed": 155,
      "E": 0.06341168274827198,
      "residual": 6.938893903907228e-18,
      "verticalError": 5.551115123125783e-17,
      "minIncrease": 0.0002743809210179471,
      "verticalRatios": [
        0.7071067811865476,
        0.7071067811865476,
        0.7071067811865479,
        0.7071067811865471,
        0.7071067811865477
      ],
      "lengthRatios": [
        0.7018453850054004,
        0.7156029503441207,
        0.7098986451223871,
        0.7081853271690586,
        0.7066914379486062
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7214066960737059,
      "logCorr": [
        0.08233035805715161,
        0.030185971794247545,
        -0.056605943595225625
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 2.886579864025407e-15,
      "totalLength": 34.25842301061505
    },
    {
      "D": 8,
      "a": 0,
      "kind": "ordered",
      "seed": 157,
      "E": 0.5653888585089916,
      "residual": 2.220446049250313e-16,
      "verticalError": 1.1102230246251565e-16,
      "minIncrease": 0.02396694260490928,
      "verticalRatios": [
        2,
        2,
        1.9999999999999964,
        2.0000000000000036,
        2.000000000000007,
        2,
        2
      ],
      "lengthRatios": [
        1.9462611757134576,
        2.0537754746659536,
        1.8444716061490918,
        2.1597863256816168,
        1.8378610839162692,
        2.1126077855058676,
        1.7523761487531462
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7219771575429633,
      "logCorr": [
        0.027951901040262208,
        0.019974697287009048,
        -0.05796594817830404
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.6629367034256575e-15,
      "totalLength": 9.133322051737446
    },
    {
      "D": 8,
      "a": 0,
      "kind": "scrambled",
      "seed": 157,
      "E": 5.728155755780893,
      "residual": 2.220446049250313e-16,
      "verticalError": 1.1102230246251565e-16,
      "minIncrease": 0.024788735356570335,
      "verticalRatios": [
        2,
        2,
        1.9999999999999964,
        2.0000000000000036,
        2.000000000000007,
        2,
        2
      ],
      "lengthRatios": [
        1.9985043869704924,
        1.9967277151833769,
        1.9101383730601609,
        1.2540166605800704,
        0.984493388023584,
        0.647652555718053,
        0.6539970188908466
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.589815211682988,
      "logCorr": [
        0.18913078362288852,
        0.06787977278885117,
        0.0021973996811899053
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 1.0680345496894006e-13,
      "totalLength": 59.64033120066916
    },
    {
      "D": 8,
      "a": 0,
      "kind": "randomStiffness",
      "seed": 157,
      "E": 0.40106496838547434,
      "residual": 1.1501216645726231e-15,
      "verticalError": 0,
      "minIncrease": 0.027670701194792147,
      "verticalRatios": [
        1.344298567337879,
        2.8574331231302117,
        3.03094987794639,
        1.373246976755508,
        3.179469001613193,
        1.654835906452125,
        2.246880277127368
      ],
      "lengthRatios": [
        1.3129111961362088,
        2.6356656036103083,
        3.084451869737248,
        1.4077587976796733,
        2.776711013992441,
        1.7464803470006758,
        1.6732915194167555
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7216256134186931,
      "logCorr": [
        0.05305740077116654,
        -0.00997434644743041,
        -0.06692049132547373
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 1.9984014443252818e-15,
      "totalLength": 8.262217127949556
    },
    {
      "D": 8,
      "a": 0,
      "kind": "randomTerminals",
      "seed": 157,
      "E": 0.5719590929108778,
      "residual": 2.7755575615628914e-16,
      "verticalError": 1.1102230246251565e-16,
      "minIncrease": 0.02442977559712256,
      "verticalRatios": [
        2,
        2,
        1.9999999999999964,
        2.0000000000000036,
        2.000000000000007,
        2,
        2
      ],
      "lengthRatios": [
        1.9507638069939672,
        2.0052612192080344,
        1.8997289555764225,
        2.077395473896524,
        1.9082003161468497,
        2.001435156475375,
        1.9381009900063357
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7211558001421535,
      "logCorr": [
        0.04988054857025101,
        0.020156860428029628,
        -0.04066789666899335
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 6.661338147750939e-16,
      "totalLength": 9.291906790701786
    },
    {
      "D": 8,
      "a": 0.5,
      "kind": "ordered",
      "seed": 157,
      "E": 0.34329558239826435,
      "residual": 1.3877787807814457e-16,
      "verticalError": 1.3877787807814457e-16,
      "minIncrease": 0.0037108266867250106,
      "verticalRatios": [
        1.414213562373095,
        1.414213562373096,
        1.4142135623730934,
        1.4142135623730947,
        1.4142135623730954,
        1.4142135623730927,
        1.414213562373103
      ],
      "lengthRatios": [
        1.393920580226131,
        1.4333478728297504,
        1.413903914143665,
        1.4124518296241904,
        1.4097729429107768,
        1.4183531229697246,
        1.4066460157962366
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.723600808351062,
      "logCorr": [
        0.03444776257045008,
        0.02617973295296843,
        -0.06692792528986899
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.774758283725532e-15,
      "totalLength": 24.01580006700229
    },
    {
      "D": 8,
      "a": 0.5,
      "kind": "scrambled",
      "seed": 157,
      "E": 0.8215407732878596,
      "residual": 1.3877787807814457e-16,
      "verticalError": 1.3877787807814457e-16,
      "minIncrease": 0.004009136737751606,
      "verticalRatios": [
        1.414213562373095,
        1.414213562373096,
        1.4142135623730934,
        1.4142135623730947,
        1.4142135623730954,
        1.4142135623730927,
        1.414213562373103
      ],
      "lengthRatios": [
        1.4136704531158877,
        1.41381092562189,
        1.4020637811152779,
        1.3051447554184625,
        1.2596291009216376,
        0.7757026823914589,
        0.6505690737032953
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.6748124698817481,
      "logCorr": [
        0.06730381262456789,
        -0.021668937819353334,
        -0.047600102233456135
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 1.7541523789077473e-14,
      "totalLength": 65.64220903570582
    },
    {
      "D": 8,
      "a": 0.5,
      "kind": "randomStiffness",
      "seed": 157,
      "E": 0.2502635695644483,
      "residual": 1.3877787807814457e-16,
      "verticalError": 0,
      "minIncrease": 0.004302159958707696,
      "verticalRatios": [
        0.9408783567796173,
        1.985875047968587,
        2.329503947181958,
        0.9418932968899613,
        2.207844217299741,
        1.084398486225412,
        1.5611340427031977
      ],
      "lengthRatios": [
        0.9310655786278824,
        1.909436747297977,
        2.3312182332376503,
        0.9957409313928246,
        2.0549419768327315,
        1.1090024778458822,
        1.567528781976868
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7219471829579219,
      "logCorr": [
        0.04148307322536872,
        0.005942850782904319,
        -0.0984421242860898
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.6629367034256575e-15,
      "totalLength": 19.4625810100733
    },
    {
      "D": 8,
      "a": 0.5,
      "kind": "randomTerminals",
      "seed": 157,
      "E": 0.34600288042900373,
      "residual": 1.3877787807814457e-16,
      "verticalError": 1.3877787807814457e-16,
      "minIncrease": 0.003987347037256117,
      "verticalRatios": [
        1.414213562373095,
        1.414213562373096,
        1.4142135623730934,
        1.4142135623730947,
        1.4142135623730954,
        1.4142135623730927,
        1.414213562373103
      ],
      "lengthRatios": [
        1.3974182962622785,
        1.429818494117152,
        1.4038299769250981,
        1.4108810763863027,
        1.4174053160037907,
        1.4111816425268755,
        1.4113547120458634
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7216986993281023,
      "logCorr": [
        0.021033825233423897,
        0.004804094699845288,
        -0.06032662247743089
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.1086244689504383e-15,
      "totalLength": 24.165506212481535
    },
    {
      "D": 8,
      "a": 1,
      "kind": "ordered",
      "seed": 157,
      "E": 0.13598382132394,
      "residual": 5.551115123125783e-17,
      "verticalError": 5.551115123125783e-17,
      "minIncrease": 0.0008378590377602912,
      "verticalRatios": [
        1.0000000000000004,
        0.9999999999999991,
        1.0000000000000004,
        1,
        1,
        1,
        1
      ],
      "lengthRatios": [
        0.9910720497437914,
        1.0074283941672808,
        1.0015280985230084,
        0.9998311599936927,
        1.0002086944725892,
        0.9999921047756006,
        1.0000078952867344
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7221105828662036,
      "logCorr": [
        0.0739111978021741,
        0.006592305148358168,
        -0.08187229339271708
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.774758283725532e-15,
      "totalLength": 66.61135197112506
    },
    {
      "D": 8,
      "a": 1,
      "kind": "scrambled",
      "seed": 157,
      "E": 0.1752708760844098,
      "residual": 5.551115123125783e-17,
      "verticalError": 5.551115123125783e-17,
      "minIncrease": 0.0009559283387547968,
      "verticalRatios": [
        1.0000000000000004,
        0.9999999999999991,
        1.0000000000000004,
        1,
        1,
        1,
        1
      ],
      "lengthRatios": [
        0.9997680382138434,
        0.9999735934903231,
        0.997724717145344,
        0.9871055942880389,
        0.9885170833639892,
        0.8917780871776289,
        0.7598432130910924
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7061888068647096,
      "logCorr": [
        0.035054733344615376,
        0.014149551951598328,
        -0.040265090642231355
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 5.995204332975845e-15,
      "totalLength": 91.56280010220722
    },
    {
      "D": 8,
      "a": 1,
      "kind": "randomStiffness",
      "seed": 157,
      "E": 0.10849906029830024,
      "residual": 2.7755575615628914e-17,
      "verticalError": 0,
      "minIncrease": 0.0009830122236055422,
      "verticalRatios": [
        0.6374259335072742,
        1.4511427727642707,
        1.7131873418040489,
        0.6060008096815831,
        1.664809124730494,
        0.7460649193446737,
        1.1110116216596126
      ],
      "lengthRatios": [
        0.6355896768235193,
        1.4109932300022776,
        1.7213689527749598,
        0.6225322721313383,
        1.5975514648888427,
        0.7863374937818993,
        1.0724610337636782
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7214447918869697,
      "logCorr": [
        0.052644048413405774,
        0.003351370182956316,
        -0.07978305860139774
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.3306690738754696e-15,
      "totalLength": 54.80969307340494
    },
    {
      "D": 8,
      "a": 1,
      "kind": "randomTerminals",
      "seed": 157,
      "E": 0.13687363197359503,
      "residual": 5.551115123125783e-17,
      "verticalError": 5.551115123125783e-17,
      "minIncrease": 0.0009346912351240189,
      "verticalRatios": [
        1.0000000000000004,
        0.9999999999999991,
        1.0000000000000004,
        1,
        1,
        1,
        1
      ],
      "lengthRatios": [
        0.9935651210954293,
        1.0058128241203959,
        0.9966322050551127,
        1.0027298700257985,
        0.9959657862779187,
        1.0028930796420599,
        0.9999198741834134
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7223137301156474,
      "logCorr": [
        0.056217452831203094,
        0.025687458542631707,
        -0.08024640636710358
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 4.218847493575595e-15,
      "totalLength": 66.84906023668648
    },
    {
      "D": 8,
      "a": 1.5,
      "kind": "ordered",
      "seed": 157,
      "E": 0.02994213511380552,
      "residual": 6.938893903907228e-18,
      "verticalError": 5.551115123125783e-17,
      "minIncrease": 0.00029391496748787035,
      "verticalRatios": [
        0.7071067811865474,
        0.7071067811865476,
        0.7071067811865476,
        0.7071067811865475,
        0.707106781186548,
        0.7071067811865472,
        0.7071067811865476
      ],
      "lengthRatios": [
        0.7019829920294836,
        0.7110742261414174,
        0.7080819247073564,
        0.7073053296023668,
        0.7071124675052268,
        0.7071122936110699,
        0.7071041760780766
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7235777292684231,
      "logCorr": [
        0.051661489260323996,
        -0.028119076379300497,
        -0.07355204877490487
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.774758283725532e-15,
      "totalLength": 128.77795966268494
    },
    {
      "D": 8,
      "a": 1.5,
      "kind": "scrambled",
      "seed": 157,
      "E": 0.03258409150089837,
      "residual": 6.938893903907228e-18,
      "verticalError": 5.551115123125783e-17,
      "minIncrease": 0.00036077183547292974,
      "verticalRatios": [
        0.7071067811865474,
        0.7071067811865476,
        0.7071067811865476,
        0.7071067811865475,
        0.707106781186548,
        0.7071067811865472,
        0.7071067811865476
      ],
      "lengthRatios": [
        0.7069755178681806,
        0.7071063280822785,
        0.7062755968258142,
        0.7038480074617894,
        0.7036860806807093,
        0.6856218920659397,
        0.6482802323549546
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7204220354759642,
      "logCorr": [
        0.03637890090163298,
        0.054177056985133136,
        -0.06994904612065307
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 5.551115123125783e-15,
      "totalLength": 140.83257942023735
    },
    {
      "D": 8,
      "a": 1.5,
      "kind": "randomStiffness",
      "seed": 157,
      "E": 0.02690654612570778,
      "residual": 1.0408340855860843e-17,
      "verticalError": 0,
      "minIncrease": 0.00035218193099583947,
      "verticalRatios": [
        0.43192647213550733,
        1.0625832126102737,
        1.1823746243511006,
        0.42677605875963354,
        1.1592832153723025,
        0.5662568834380918,
        0.7684348067335735
      ],
      "lengthRatios": [
        0.4322253485961205,
        1.0347245142808277,
        1.2010458169558869,
        0.4298076056971847,
        1.1722317742918147,
        0.5457051245092237,
        0.7886137201344271
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7213677664965547,
      "logCorr": [
        0.04643573606740987,
        -0.017669955618012757,
        -0.06128010604672824
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.3306690738754696e-15,
      "totalLength": 114.66931840553028
    },
    {
      "D": 8,
      "a": 1.5,
      "kind": "randomTerminals",
      "seed": 157,
      "E": 0.03012500081561706,
      "residual": 6.938893903907228e-18,
      "verticalError": 5.551115123125783e-17,
      "minIncrease": 0.0003291547764885626,
      "verticalRatios": [
        0.7071067811865474,
        0.7071067811865476,
        0.7071067811865476,
        0.7071067811865475,
        0.707106781186548,
        0.7071067811865472,
        0.7071067811865476
      ],
      "lengthRatios": [
        0.703750254817555,
        0.7100703976104975,
        0.7059508525457495,
        0.7080128189913574,
        0.707544641844168,
        0.7068885299741845,
        0.7078683141752955
      ],
      "control": "equilibrium",
      "M": 4096,
      "meanT": 0.7243216669764033,
      "logCorr": [
        0.0526253575537071,
        -0.012013838711493698,
        -0.038079242701386455
      ],
      "flux": 2.220446049250313e-16,
      "lowError": 3.9968028886505635e-15,
      "totalLength": 129.16904060728646
    }
  ],
  "refine": {
    "control": "equilibrium",
    "M": 8192,
    "meanT": 0.7233491985614987,
    "logCorr": [
      0.07471245357512861,
      -0.018321335868858424,
      -0.0807910698461471
    ],
    "flux": 2.220446049250313e-16,
    "lowError": 3.1086244689504383e-15,
    "totalLength": 12.035405816205238
  },
  "refinementMeanDifference": 0.00037307163573241375,
  "analyticError": 1.1102230246251565e-16,
  "samples": 212992,
  "maxForceResidual": 1.1501216645726231e-15,
  "maxVerticalError": 2.706168622523819e-16,
  "maxFlux": 2.220446049250313e-16,
  "maxLowError": 1.0680345496894006e-13
}
~~~
