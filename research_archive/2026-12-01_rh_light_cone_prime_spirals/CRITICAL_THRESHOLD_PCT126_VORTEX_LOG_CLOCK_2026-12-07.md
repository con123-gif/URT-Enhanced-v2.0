# PCT126 — autonomous vortex logarithmic clock and core obstruction
2026-12-07; Critical Threshold lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal/softened three-vortex identities. P1/G1 OPEN. No new fundamental law or RH proof.

Preflight: AGENTS a45bff80; research state/log/protocol excerpts, continuity 61459cfd, CI summary run 47719986600 PASS for unrelated 5dbd19b; BOARD M126 and keyword scan, CRITICAL_THRESHOLD.md prior vortex entries and PCT125 06c505c0 read. Earlier PCT7/10/11 concern bounded/periodic vortex equilibria and PCT125 geometry feedback; manager M121/122 study second-order logarithmic central-force mechanics, not first-order vortex collapse. Full auxiliary history not exhaustively retrieved. Established prior art: Aref, Self-similar motion of three point vortices, Phys Fluids 22 057104 (2010), https://orbit.dtu.dk/en/publications/self-similar-motion-of-three-point-vortices/ ; near-collapse literature https://doi.org/10.1063/1.870440 . No priority claim. This test distinguishes actual autonomous logarithmic rotation, an ordinary square-root similarity exponent and a material-dependent spiral pitch from arithmetic-specific selection.

Physical hypothesis: an autonomous conserved interacting geometry can produce a logarithmic clock without a prescribed drive, but may not select the golden angle or a discrete arithmetic hierarchy. Ideal planar incompressible Euler point vortices; dimensional circulation Gamma_i=Gamma0*g_i, lengths L, tau=Gamma0*t/(2pi L^2), Gamma0>0. Equations z_i'=i sum_{j != i} g_j (z_i-z_j)/(|z_i-z_j|^2+e^2), where e=core radius/L, zero for ideal point vortices. Positive e is an investigator-selected smooth pair-kernel control, not a claimed exact finite-core Euler solution. Hamiltonian H=-1/2 sum_{i<j} g_i g_j log(d_ij^2+e^2); physical energy per unit mass density in planar idealization scales as Gamma0^2/(2pi). Translation and rotation invariance yield P=sum g_i z_i and I=sum_{i<j}g_i g_j d_ij^2 conserved; latter follows from I=G sum g_i |z_i|^2-|P|^2, G=sum g_i. Direct pair cancellation verifies derivatives, also for e>0. V=sum pair products is constant by definition.

Exact ideal similarity: any shrinking nondegenerate fixed-shape solution with all d_ij proportional to R must have V=0 (H=H0-V log R) and I=0 (I=R^2 I0). Conversely at V=I=0 and non-equilateral, noncollinear configuration, gradients of H and I in the three squared distances are independent, because their components are respectively -g_i g_j/(2d_ij^2) and g_i g_j. Both annihilate the distance vector itself. Thus all distance derivatives are parallel to the distance vector; ratios stay fixed locally and throughout the noncollision similarity solution. With G nonzero, center P/G is fixed. Evaluate complex relative velocity of pair 12 at initial shape, (z2'-z1')/(z2-z1)=a+i b. Homogeneity of velocity and rotational covariance imply z_i(t)-P/G=R exp(i theta)(z_i(0)-P/G), R^2=1+2a tau, theta=(b/(2a)) log(1+2a tau) for a!=0. For a<0 the physical collapse time is 2pi L^2/(Gamma0*(-2a)). The log clock is s=int d tau/R^2=log(1+2a tau)/(2a), not an externally driven phase. The sqrt exponent comes from inverse-length velocity homogeneity, not RH. Spiral pitch a/b and contraction per full rotation exp(2pi a/|b|) vary with shape and circulation. No golden or prime data enter. The special circulation relation is g3=-g1*g2/(g1+g2); equal positive circulations produce a magnitude of one-half, but unequal ones do not. Initial impulse zero and V zero are deliberately prepared; no attraction from generic initial data claimed. Reflection picks the collapsing branch.

Core obstruction: for e>0 smooth vector field is globally Lipschitz at fixed nonzero e, so distinct initial state cannot hit the coincident equilibrium in finite time (uniqueness). Let W=sum |g_i g_j|, Dmax=max d_ij. Since H+V log e=-1/2 sum g_i g_j log(1+d_ij^2/e^2), Dmax>=e sqrt(exp(2|H+V log e|/W)-1). For I=0, the linear term in log(1+x) cancels, and 0<=x-log(1+x)<=x^2/2 for x>=0 yields the stronger Dmax>=e(4|H+V log e|/W)^(1/4). When V=0, this uses H directly. Bound is for largest pair separation, not each pair. Nonzero initial H rules out complete collapse even asymptotically in this softened model. A laboratory discriminator would track three independently calibrated circulation strengths and intervortex spacings in a quasi-2D fluid, test angular phase vs log remaining ideal collapse time and pitch dependence under varied initial shape; repeat with varied finite vortex core radius. Real finite-core deformation, compressibility, sound radiation and dissipation not represented. No causal relativistic wave interpretation, equilibrium-attractor or arithmetic spectrum asserted.

Executed local JS RK4: five prepared ideal profiles at two resolutions, five circulation/shape/sign controls including generic inverse-power and one fixed pseudorandom-like coefficient choice, six regularized cases at two resolutions. Ideal integration reparameterizes via ds=d tau/R^2 for numerical conditioning but evolves all coordinates and physical time directly, without imposing shape/rotation; controls integrate in physical tau using distance-dependent steps. The ideal phase comparison is against the independent initial-velocity analytic law. The controls stop at reference ideal collapse time, or 1.25 times that time for softened runs, so no long-time exclusion inferred from numerics. No energy matching across differing profiles, no ensemble of random draws, no independent CI/lab validation. The first JS submission had an exponentiation syntax error before any execution; corrected below. All assertions in the executed final batch passed. Note that control output a,b,tc,pitch refer to the unperturbed reference, not a fit of control motion.

## Replay
```js
function pct126(){
 const add=(x,y,k=1)=>x.map((v,i)=>v+k*y[i]), pairs=[[0,1],[0,2],[1,2]];
 function d2(z,i,j){return (z[2*i]-z[2*j])**2+(z[2*i+1]-z[2*j+1])**2}
 function ledger(z,g,e){let H=0,I=0,S=0,xx=0,yy=0;for(let i=0;i<3;i++){xx+=g[i]*z[2*i];yy+=g[i]*z[2*i+1]}for(let [i,j] of pairs){let d=d2(z,i,j),p=g[i]*g[j];H-=p*Math.log(d+e*e)/2;I+=p*d;S+=p}return [H,I,xx,yy,S]}
 function vel(z,g,e){let f=Array(6).fill(0);for(let [i,j] of pairs){let x=z[2*i]-z[2*j],y=z[2*i+1]-z[2*j+1],r=x*x+y*y+e*e;f[2*i]-=g[j]*y/r;f[2*i+1]+=g[j]*x/r;f[2*j]+=g[i]*y/r;f[2*j+1]-=g[i]*x/r}return f}
 function ab(z,f){let x=z[2]-z[0],y=z[3]-z[1],u=f[2]-f[0],v=f[3]-f[1],r=x*x+y*y;return [(x*u+y*v)/r,(x*v-y*u)/r]}
 function rk(z,h,f){let a=f(z),b=f(add(z,a,h/2)),c=f(add(z,b,h/2)),d=f(add(z,c,h));return z.map((x,i)=>x+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
 function setup(u,v,y){let g=[u,v,-u*v/(u+v)],D=(u+v*y)/(u+v),x=(D+1-y)/(2*Math.sqrt(D)),z=[0,0,Math.sqrt(D),0,x,Math.sqrt(1-x*x)];let a=ab(z,vel(z,g,0))[0];if(a>0)for(let i=1;i<6;i+=2)z[i]=-z[i];let G=g.reduce((x,y)=>x+y),L=ledger(z,g,0);for(let i=0;i<3;i++){z[2*i]-=L[2]/G;z[2*i+1]-=L[3]/G}let [aa,b]=ab(z,vel(z,g,0));if(!(aa<0))throw Error("not collapse");return {g,z,a:aa,b,D,tc:-1/(2*aa)}}
 function run(q,kind,h,e=0){
  let {g,z,a,b,D,tc}=q;g=g.slice();z=z.slice();
  if(kind==="detuned")g[2]*=.93;
  if(kind==="power")g=[1,2**(-1.2),-(3**(-1.2))];
  if(kind==="random")g=[1,.731,-.219];
  if(kind==="shape"){z[4]+=.035;z[5]-=.024}
  if(kind==="positive")g[2]=Math.abs(g[2]);
  const L=ledger(z,g,e),z0=z.slice(),d0=pairs.map(([i,j])=>d2(z,i,j));
  let maxE=0,maxI=0,maxP=0,maxPred=0,minMax=Infinity,minR=Infinity,maxShape=0,steps=0,s=0;
  const ideal=kind==="ideal",target=ideal?Math.log(.003)/a:tc*(e?1.25:.9999),f=(Y)=>{let zz=Y.slice(0,6),F=vel(zz,g,e),k=ideal?d2(zz,0,1)/D:1;return [...F.map(x=>x*k),k,ab(zz,F)[1]*k]};
  let Y=[...z,0,0];
  function measure(){let zz=Y.slice(0,6),L1=ledger(zz,g,e),ds=pairs.map(([i,j])=>d2(zz,i,j)),R=Math.sqrt(ds[0]/D);
   maxE=Math.max(maxE,Math.abs(L1[0]-L[0]));maxI=Math.max(maxI,Math.abs(L1[1]-L[1]));maxP=Math.max(maxP,Math.abs(L1[2]-L[2]),Math.abs(L1[3]-L[3]));minR=Math.min(minR,R);minMax=Math.min(minMax,Math.sqrt(Math.max(...ds)));maxShape=Math.max(maxShape,...ds.map((d,i)=>Math.abs(d/ds[0]-d0[i]/d0[0])));
   if(ideal){let scale=Math.exp(a*s),theta=b*s,c=Math.cos(theta),d=Math.sin(theta);for(let i=0;i<3;i++)maxPred=Math.max(maxPred,Math.hypot(zz[2*i]-scale*(c*z0[2*i]-d*z0[2*i+1]),zz[2*i+1]-scale*(d*z0[2*i]+c*z0[2*i+1]))/scale);maxPred=Math.max(maxPred,Math.abs(Y[7]-theta),Math.abs(Y[6]-tc*(1-scale*scale))/tc)}
  }
  measure();
  while((ideal?s:Y[6])<target-1e-12){let zz=Y.slice(0,6),dt=ideal?Math.min(h,target-s):Math.min(h*(Math.min(...pairs.map(([i,j])=>d2(zz,i,j)))+e*e),target-Y[6]);Y=rk(Y,dt,f);s+=dt;steps++;if(steps>2e6)throw Error("steps");if(steps%10===0)measure()}
  measure();
  let W=pairs.reduce((v,[i,j])=>v+Math.abs(g[i]*g[j]),0),bound=e?e*Math.sqrt(Math.expm1(2*Math.abs(L[0]+L[4]*Math.log(e))/W)):0;
  if(e&&Math.abs(L[4])<1e-12&&Math.abs(L[1])<1e-12){let b4=e*(4*Math.abs(L[0])/W)**.25;bound=Math.max(bound,b4)}
  if(maxE>2e-6||maxI>2e-6||maxP>2e-7||ideal&&maxPred>2e-3||e&&minMax<bound-1e-7)throw Error(JSON.stringify({kind,h,e,maxE,maxI,maxP,maxPred,minMax,bound}));
  return {kind,h,e,g,a,b,tc,pitch:a/b,turnShrink:Math.exp(2*Math.PI*a/Math.abs(b)),initialH:L[0],initialI:L[1],virial:L[4],steps,physicalTime:Y[6],angle:Y[7],minR,minMax,finalR:Math.sqrt(d2(Y,0,1)/D),maxShape,maxPred,maxE,maxI,maxP,bound};
 }
 let profiles=[[1,1,.65],[1,1,1.4],[1,.55,.72],[1,.731,1.55],[1,2**(-1.2),.6]],rows=[];
 for(let x of profiles){let q=setup(...x);for(let h of [.008,.004])rows.push(run(q,"ideal",h))}
 let q=setup(...profiles[0]);for(let kind of ["detuned","shape","power","random","positive"])rows.push(run(q,kind,.004));
 for(let e of [.1,.03,.01])for(let h of [.008,.004])rows.push(run(q,"core",h,e));
 return {profiles,rows,maxima:Object.fromEntries(["maxE","maxI","maxP","maxPred"].map(k=>[k,Math.max(...rows.map(r=>r[k]))]))}
}
console.log(JSON.stringify(pct126(),null,2));
```

## Full results
```json
{
  "profiles": [
    [
      1,
      1,
      0.65
    ],
    [
      1,
      1,
      1.4
    ],
    [
      1,
      0.55,
      0.72
    ],
    [
      1,
      0.731,
      1.55
    ],
    [
      1,
      0.43527528164806206,
      0.6
    ]
  ],
  "rows": [
    {
      "kind": "ideal",
      "h": 0.008,
      "e": 0,
      "g": [
        1,
        1,
        -0.5
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": -0.011509782699385449,
      "initialI": -1.1102230246251565e-16,
      "virial": 0,
      "steps": 3213,
      "physicalTime": 2.211797849014385,
      "angle": 47.45657130127372,
      "minR": 0.0030000000327043926,
      "minMax": 0.0030000000327716474,
      "finalR": 0.0030000000327043926,
      "maxShape": 5.434719341224081e-11,
      "maxPred": 2.0488985890557647e-8,
      "maxE": 3.4833247397614286e-15,
      "maxI": 6.661338147750939e-16,
      "maxP": 9.992007221626409e-16,
      "bound": 0
    },
    {
      "kind": "ideal",
      "h": 0.004,
      "e": 0,
      "g": [
        1,
        1,
        -0.5
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": -0.011509782699385449,
      "initialI": -1.1102230246251565e-16,
      "virial": 0,
      "steps": 6425,
      "physicalTime": 2.2117978469807498,
      "angle": 47.4565713006297,
      "minR": 0.003000000006656741,
      "minMax": 0.003000000005654397,
      "finalR": 0.003000000006656741,
      "maxShape": 8.09974975979344e-10,
      "maxPred": 2.3945473769571525e-9,
      "maxE": 4.371503159461554e-15,
      "maxI": 1.429412144204889e-15,
      "maxP": 9.332812300755222e-16,
      "bound": 0
    },
    {
      "kind": "ideal",
      "h": 0.008,
      "e": 0,
      "g": [
        1,
        1,
        -0.5
      ],
      "a": -0.12140522651411373,
      "b": 1.2619047619047623,
      "tc": 4.118438837901872,
      "pitch": -0.09620791535080707,
      "turnShrink": 0.5463518154141483,
      "initialH": -0.007042719241674003,
      "initialI": -1.1102230246251565e-16,
      "virial": 0,
      "steps": 5982,
      "physicalTime": 4.1184017728274105,
      "angle": 60.38113360201157,
      "minR": 0.0030000000016374216,
      "minMax": 0.0035496478729340635,
      "finalR": 0.0030000000016374216,
      "maxShape": 7.473131002910804e-10,
      "maxPred": 6.30624915361119e-9,
      "maxE": 5.342948306008566e-15,
      "maxI": 1.5543122344752192e-15,
      "maxP": 1.2698175844150228e-15,
      "bound": 0
    },
    {
      "kind": "ideal",
      "h": 0.004,
      "e": 0,
      "g": [
        1,
        1,
        -0.5
      ],
      "a": -0.12140522651411373,
      "b": 1.2619047619047623,
      "tc": 4.118438837901872,
      "pitch": -0.09620791535080707,
      "turnShrink": 0.5463518154141483,
      "initialH": -0.007042719241674003,
      "initialI": -1.1102230246251565e-16,
      "virial": 0,
      "steps": 11963,
      "physicalTime": 4.118401772007309,
      "angle": 60.38113360184883,
      "minR": 0.0029999999965424256,
      "minMax": 0.0035496478665558687,
      "finalR": 0.0029999999965424256,
      "maxShape": 5.174314310352202e-10,
      "maxPred": 1.4897502850510808e-9,
      "maxE": 4.010680676458378e-15,
      "maxI": 2.3869795029440866e-15,
      "maxP": 1.3600232051658168e-15,
      "bound": 0
    },
    {
      "kind": "ideal",
      "h": 0.008,
      "e": 0,
      "g": [
        1,
        0.55,
        -0.3548387096774194
      ],
      "a": -0.11385104264152639,
      "b": 1.3186035883373906,
      "tc": 4.391703302835001,
      "pitch": -0.08634213015079052,
      "turnShrink": 0.5812911065970311,
      "initialH": -0.0032785589807208873,
      "initialI": -1.942890293094024e-16,
      "virial": 0,
      "steps": 6379,
      "physicalTime": 4.391663778607329,
      "angle": 67.28051508794407,
      "minR": 0.0030000000013239133,
      "minMax": 0.0030000000021772047,
      "finalR": 0.0030000000013239133,
      "maxShape": 8.268218332219135e-10,
      "maxPred": 7.658727453798899e-9,
      "maxE": 4.170275236248244e-15,
      "maxI": 5.551115123125783e-16,
      "maxP": 3.5995512126518747e-16,
      "bound": 0
    },
    {
      "kind": "ideal",
      "h": 0.004,
      "e": 0,
      "g": [
        1,
        0.55,
        -0.3548387096774194
      ],
      "a": -0.11385104264152639,
      "b": 1.3186035883373906,
      "tc": 4.391703302835001,
      "pitch": -0.08634213015079052,
      "turnShrink": 0.5812911065970311,
      "initialH": -0.0032785589807208873,
      "initialI": -1.942890293094024e-16,
      "virial": 0,
      "steps": 12757,
      "physicalTime": 4.3916637775687395,
      "angle": 67.28051508871702,
      "minR": 0.0029999999708781,
      "minMax": 0.002999999974310871,
      "finalR": 0.0029999999708781,
      "maxShape": 3.326322772778667e-9,
      "maxPred": 1.061893884409956e-8,
      "maxE": 6.723788192886104e-15,
      "maxI": 2.2065682614424986e-15,
      "maxP": 1.0304257447302234e-15,
      "bound": 0
    },
    {
      "kind": "ideal",
      "h": 0.008,
      "e": 0,
      "g": [
        1,
        0.731,
        -0.4222992489890237
      ],
      "a": -0.12845726655263728,
      "b": 1.0907966552070456,
      "tc": 3.8923450063848084,
      "pitch": -0.11776463187655689,
      "turnShrink": 0.4771439723961692,
      "initialH": -0.008691179172561334,
      "initialI": 0,
      "virial": -5.551115123125783e-17,
      "steps": 5653,
      "physicalTime": 3.8923099757520605,
      "angle": 49.32841802909136,
      "minR": 0.0030000000072966633,
      "minMax": 0.0037349698874245157,
      "finalR": 0.0030000000072966633,
      "maxShape": 7.11523728824659e-10,
      "maxPred": 3.968400548719225e-9,
      "maxE": 2.123301534595612e-15,
      "maxI": 1.1379786002407855e-15,
      "maxP": 5.273559366969494e-16,
      "bound": 0
    },
    {
      "kind": "ideal",
      "h": 0.004,
      "e": 0,
      "g": [
        1,
        0.731,
        -0.4222992489890237
      ],
      "a": -0.12845726655263728,
      "b": 1.0907966552070456,
      "tc": 3.8923450063848084,
      "pitch": -0.11776463187655689,
      "turnShrink": 0.4771439723961692,
      "initialH": -0.008691179172561334,
      "initialI": 0,
      "virial": -5.551115123125783e-17,
      "steps": 11306,
      "physicalTime": 3.8923099753095065,
      "angle": 49.32841802976085,
      "minR": 0.002999999999591269,
      "minMax": 0.0037349698791040416,
      "finalR": 0.002999999999591269,
      "maxShape": 1.4568102280065887e-10,
      "maxPred": 2.3266625188665616e-10,
      "maxE": 6.0923488476305465e-15,
      "maxI": 1.3877787807814457e-15,
      "maxP": 1.887379141862766e-15,
      "bound": 0
    },
    {
      "kind": "ideal",
      "h": 0.008,
      "e": 0,
      "g": [
        1,
        0.43527528164806206,
        -0.30326954502292763
      ],
      "a": -0.157730903073383,
      "b": 1.2750810878760386,
      "tc": 3.169955856826478,
      "pitch": -0.12370264493227066,
      "turnShrink": 0.4596699067577539,
      "initialH": -0.005570918733648501,
      "initialI": -4.163336342344337e-17,
      "virial": -2.7755575615628914e-17,
      "steps": 4604,
      "physicalTime": 3.169927327941423,
      "angle": 46.96053987753972,
      "minR": 0.003000000009689382,
      "minMax": 0.003000000009361199,
      "finalR": 0.003000000009689382,
      "maxShape": 3.4322744646431147e-10,
      "maxPred": 4.906596239701871e-9,
      "maxE": 1.0651202142497596e-15,
      "maxI": 5.342948306008566e-16,
      "maxP": 7.216449660063518e-16,
      "bound": 0
    },
    {
      "kind": "ideal",
      "h": 0.004,
      "e": 0,
      "g": [
        1,
        0.43527528164806206,
        -0.30326954502292763
      ],
      "a": -0.157730903073383,
      "b": 1.2750810878760386,
      "tc": 3.169955856826478,
      "pitch": -0.12370264493227066,
      "turnShrink": 0.4596699067577539,
      "initialH": -0.005570918733648501,
      "initialI": -4.163336342344337e-17,
      "virial": -2.7755575615628914e-17,
      "steps": 9208,
      "physicalTime": 3.1699273272694803,
      "angle": 46.96053987756381,
      "minR": 0.003000000002115409,
      "minMax": 0.0030000000018654263,
      "finalR": 0.003000000002115409,
      "maxShape": 2.614485294927249e-10,
      "maxPred": 7.107638364980276e-10,
      "maxE": 2.598615767013257e-15,
      "maxI": 4.440892098500626e-16,
      "maxP": 6.331740687315346e-16,
      "bound": 0
    },
    {
      "kind": "detuned",
      "h": 0.004,
      "e": 0,
      "g": [
        1,
        1,
        -0.465
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": -0.003971081667767509,
      "initialI": 0.05774999999999986,
      "virial": 0.0699999999999999,
      "steps": 1265,
      "physicalTime": 2.21159657142611,
      "angle": 6.401737328579814,
      "minR": 0.7200865508649766,
      "minMax": 0.6540510902121565,
      "finalR": 0.7932728347821169,
      "maxShape": 0.406788043663174,
      "maxPred": 0,
      "maxE": 1.5661499874752849e-12,
      "maxI": 5.487832410722149e-13,
      "maxP": 1.6653345369377348e-15,
      "bound": 0
    },
    {
      "kind": "shape",
      "h": 0.004,
      "e": 0,
      "g": [
        1,
        1,
        -0.5
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": -0.030215292489451803,
      "initialI": 0.021319197678014823,
      "virial": 0,
      "steps": 1439,
      "physicalTime": 2.21159657142611,
      "angle": 7.0621189533812,
      "minR": 0.6638419474026019,
      "minMax": 0.6029643921354769,
      "finalR": 0.7514202894891717,
      "maxShape": 0.4267978820331737,
      "maxPred": 0,
      "maxE": 2.1764950952629647e-12,
      "maxI": 7.315537065011313e-13,
      "maxP": 1.6653345369377348e-15,
      "bound": 0
    },
    {
      "kind": "power",
      "h": 0.004,
      "e": 0,
      "g": [
        1,
        0.43527528164806206,
        -0.2675805205867436
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": 0.01678046620423706,
      "initialI": 0.01581531557265317,
      "virial": 0.05122357459938859,
      "steps": 2460,
      "physicalTime": 2.21159657142611,
      "angle": 6.834559584599429,
      "minR": 0.41234243445445384,
      "minMax": 0.3745286153056347,
      "finalR": 0.4130001632968226,
      "maxShape": 0.3921530014274237,
      "maxPred": 0,
      "maxE": 1.9614171398174562e-13,
      "maxI": 8.348530200485982e-14,
      "maxP": 7.494005416219807e-16,
      "bound": 0
    },
    {
      "kind": "random",
      "h": 0.004,
      "e": 0,
      "g": [
        1,
        0.731,
        -0.219
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": 0.03583012363548278,
      "initialI": 0.28001714999999994,
      "virial": 0.351911,
      "steps": 968,
      "physicalTime": 2.21159657142611,
      "angle": 4.508367415284178,
      "minR": 0.911721196076015,
      "minMax": 0.8281119006413206,
      "finalR": 0.9913587151776151,
      "maxShape": 0.4862625604291213,
      "maxPred": 0,
      "maxE": 2.4812096821591467e-13,
      "maxI": 1.2179146580137967e-13,
      "maxP": 1.0269562977782698e-15,
      "bound": 0
    },
    {
      "kind": "positive",
      "h": 0.004,
      "e": 0,
      "g": [
        1,
        1,
        0.5
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": 0.2038816753468416,
      "initialI": 1.65,
      "virial": 2,
      "steps": 822,
      "physicalTime": 2.21159657142611,
      "angle": 6.768950564691671,
      "minR": 0.9215205569570113,
      "minMax": 0.9452083097516942,
      "finalR": 1.0225084183346984,
      "maxShape": 0.6527020214923454,
      "maxPred": 0,
      "maxE": 2.11086703671981e-12,
      "maxI": 3.0691005292737827e-12,
      "maxP": 1.5543122344752192e-15,
      "bound": 0
    },
    {
      "kind": "core",
      "h": 0.008,
      "e": 0.1,
      "g": [
        1,
        1,
        -0.5
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": -0.01122950121148357,
      "initialI": -1.1102230246251565e-16,
      "virial": 0,
      "steps": 4555,
      "physicalTime": 2.7647721915017875,
      "angle": 45.18287583690565,
      "minR": 0.06220897380808573,
      "minMax": 0.07718584147603333,
      "finalR": 0.3154436681167177,
      "maxShape": 0.653894357742542,
      "maxPred": 0,
      "maxE": 1.8777965293814702e-11,
      "maxI": 1.568154460451776e-12,
      "maxP": 1.1518563880486e-15,
      "bound": 0.0387121788460957
    },
    {
      "kind": "core",
      "h": 0.004,
      "e": 0.1,
      "g": [
        1,
        1,
        -0.5
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": -0.01122950121148357,
      "initialI": -1.1102230246251565e-16,
      "virial": 0,
      "steps": 9111,
      "physicalTime": 2.7647721915017875,
      "angle": 45.18287586755143,
      "minR": 0.06220863044001484,
      "minMax": 0.07718556527775906,
      "finalR": 0.31544366771941196,
      "maxShape": 0.6539016025447648,
      "maxPred": 0,
      "maxE": 1.1169815072875622e-12,
      "maxI": 9.558846769675e-14,
      "maxP": 1.7486012637846216e-15,
      "bound": 0.0387121788460957
    },
    {
      "kind": "core",
      "h": 0.008,
      "e": 0.03,
      "g": [
        1,
        1,
        -0.5
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": -0.011484126707506925,
      "initialI": -1.1102230246251565e-16,
      "virial": 0,
      "steps": 6917,
      "physicalTime": 2.7647721915017875,
      "angle": 67.76836371410236,
      "minR": 0.018798229765176835,
      "minMax": 0.02332395996279493,
      "finalR": 0.47945826395147373,
      "maxShape": 0.6539006124702424,
      "maxPred": 0,
      "maxE": 1.9849177856912092e-11,
      "maxI": 2.82931122107255e-13,
      "maxP": 1.3010426069826053e-15,
      "bound": 0.011678935166061286
    },
    {
      "kind": "core",
      "h": 0.004,
      "e": 0.03,
      "g": [
        1,
        1,
        -0.5
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": -0.011484126707506925,
      "initialI": -1.1102230246251565e-16,
      "virial": 0,
      "steps": 13835,
      "physicalTime": 2.7647721915017875,
      "angle": 67.76836383222606,
      "minR": 0.018798178361360017,
      "minMax": 0.023323918514350315,
      "finalR": 0.47945826370468925,
      "maxShape": 0.6539041856420809,
      "maxPred": 0,
      "maxE": 1.1849965453336608e-12,
      "maxI": 1.7122479649411826e-14,
      "maxP": 1.9845236565174673e-15,
      "bound": 0.011678935166061286
    },
    {
      "kind": "core",
      "h": 0.008,
      "e": 0.01,
      "g": [
        1,
        1,
        -0.5
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": -0.011506927756925328,
      "initialI": -1.1102230246251565e-16,
      "virial": 0,
      "steps": 8812,
      "physicalTime": 2.7647721915017875,
      "angle": 85.94545986439475,
      "minR": 0.006270091412439813,
      "minMax": 0.007779637721675757,
      "finalR": 0.4971803436623134,
      "maxShape": 0.6539020495980716,
      "maxPred": 0,
      "maxE": 1.994940324046013e-11,
      "maxI": 4.673788211919522e-14,
      "maxP": 5.551115123125783e-16,
      "bound": 0.003894909270829128
    },
    {
      "kind": "core",
      "h": 0.004,
      "e": 0.01,
      "g": [
        1,
        1,
        -0.5
      ],
      "a": -0.2260584079661581,
      "b": 1.846736596736597,
      "tc": 2.21181775320143,
      "pitch": -0.1224096649005766,
      "turnShrink": 0.4634194905614945,
      "initialH": -0.011506927756925328,
      "initialI": -1.1102230246251565e-16,
      "virial": 0,
      "steps": 17623,
      "physicalTime": 2.7647721915017875,
      "angle": 85.94546006968216,
      "minR": 0.006270087658552352,
      "minMax": 0.0077796346817261205,
      "finalR": 0.49718034345703677,
      "maxShape": 0.6539028256410495,
      "maxPred": 0,
      "maxE": 1.187522302714683e-12,
      "maxI": 1.9558194040009136e-15,
      "maxP": 8.881784197001252e-16,
      "bound": 0.003894909270829128
    }
  ],
  "maxima": {
    "maxE": 1.994940324046013e-11,
    "maxI": 3.0691005292737827e-12,
    "maxP": 1.9845236565174673e-15,
    "maxPred": 2.0488985890557647e-8
  }
}
```

Manager handoff: audit conservation, distance-space rank argument, and core bound. Known similarity mechanics produces actual logarithmic winding without arithmetic, but pitch is not universal and collapse is finely prepared. No new fundamental physical discovery or decisive broad RH-as-physics falsification. Avoid repeat similarity sweeps; next consider a physically independently maintained finite-core flow and test an actual observable frequency distribution under generic preparation, or move to a distinct mechanism if no discriminating bridge. No board overwrite, schedule changes or protected workflow/gate edits.
