# X74 — Rotational receiver selection after actual conservative capture (2026-12-04)

Research Synthesis lane, manager handoff only. Preflight BOARD ad7652bf (M72), X73 at ed7c99a391e18a3a5d4c115dbcb019b054e295de, EXPOSITION 920416bc, OBLIGATIONS f1b44be5, AS73 dcf2c801; AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459c; unrelated Cathedral CI summary d1a3b35f PASS run 47396578560. Relevant sections only; no exhaustive archive/literature search. User's dedicated RH physics mission takes precedence over unrelated Cathedral queue. M72 already established capture and radial period; here reuse its exact preparations and dynamics, not a second manager or independent mechanics audit. No claim of novelty.

Physical hypothesis: a stable captured dimer's apparent oscillation spectrum may be dominated by rotation, not internal radial binding, even at identical incoming energy. Independently measured pair positions permit separation without fitting a frequency or prescribing arithmetic. For relative displacement (x,y), define S=x²+y², A=x²-y², B=2xy. A fixed projection squared P_theta=(x cos theta+y sin theta)² = (S+A cos 2theta+B sin 2theta)/2. All have length² units; variance has length⁴. For any time sample or ensemble, average over eight uniformly spaced axes theta=j pi/8 (or continuous angle), the variance is exactly Var(S)/4 + [Var(A)+Var(B)]/8 by orthogonality, with each receiver individually centered. Consequently anisotropic fraction [Var(A)+Var(B)]/[2 Var(S)+Var(A)+Var(B)] is directly measurable from three calibrated axes, using P0+Ppi/2=S, P0-Ppi/2=A, 2Ppi/4-S=B. It is not a fraction of mechanical energy or a spectral linewidth. A+B complex combination A+iB=r² exp(2i theta_pair); its unwrapped phase measures twice the mean rotation rate, not necessarily a resolved Fourier line. For an exact circular orbit in M72's central force V, omega²=2V'(r)/r for unit masses, S constant, quadrupole rotates at 2omega. This is an independently calibratable receiver null: a bright periodic signal without radial energy oscillation. The circular controls below are analytic orbit samples, not additional numerical integrations. Real instruments need position tracking or calibrated orientation-sensitive coupling; no radiation claim.

Executed M72's 32 seeded incoming preparations for k=2,4,6 and randomized well depths (k=4); two resolutions and matched-energy decoupled spectator controls (384 trajectories). All initial separations outside force cutoff, so E0 same per seed across materials. Use M72 sufficient escape guard (not a new rigorous numerical error enclosure). Compute all receiver variances over the last 8 simulation units, or available frames when fewer than 20 samples; sample cadence .02; capture phase winding and radial turning frequencies calculated separately. Exact identity, conservation and refinement checks in code. No prime/zeta input. Results: captured counts {"k2":[7,7,0],"k4":[4,4,0],"k6":[1,1,0],"random":[6,6,0]}; receiver anisotropic fraction range [0.3351318497744279,0.9901281052484231]; maxima {"energy":0.0009189904234525592,"ledger":0.00029238090972905084,"identity":1.6653345369377348e-16,"refinement":0.00015146355294459735,"inputEnergy":0,"angularStep":0.039110957243609766}. Matched-seed comparisons in receipt. These are finite conventional classical mechanics and observation geometry, not evidence of universal arithmetic modes. No independent integrator (same M72 Verlet); chosen material laws, planar preparations, finite window, no physical detector noise, no laboratory test or full archive audit. Circular analytic controls do not establish spontaneous circularization. No physical gate or schedule altered. P1/G1 open. Manager: interpret future nested captures using separate radial trace and shape/rotation channels, not one projection or total incoming energy. No user notification warranted.

## Reproduce (Node.js)
~~~js
function experiment(){
 let seed=721204;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const R=Math.sqrt(2),pairs=[[0,1],[0,2],[1,2]],sum=x=>x.reduce((a,b)=>a+b,0);
 function pot(r2,k,w){let x=r2/2;if(x>=1||w===0)return [0,0];let a=(k-1)/(2*k),B=2*k*2**k*w,y=1-x;return [B*y**k*(a-x),B*y**(k-1)*((k+1)*x-k*a-1)]}
 function run(input,k,w,dt){
  let q=input.q.slice(),v=input.v.slice(),g=Array(6).fill(0),U=0,cap=null,frames=[],err=0,minE=0,ledger=0;
  function force(){g.fill(0);U=0;for(let l=0;l<3;l++){let [i,j]=pairs[l],x=q[2*i]-q[2*j],y=q[2*i+1]-q[2*j+1],[u,f]=pot(x*x+y*y,k,w[l]);U+=u;g[2*i]+=f*x;g[2*i+1]+=f*y;g[2*j]-=f*x;g[2*j+1]-=f*y}}
  const E=()=>U+sum(v.map(z=>z*z/2));force();let E0=E();
  for(let n=0;n<=Math.round(24/dt);n++){
   if(n%20===0)err=Math.max(err,Math.abs(E()-E0));
   for(let l=0;l<3;l++){
    if(!w[l]||(cap&&cap.l!==l))continue;let [i,j]=pairs[l],m=3-i-j,x=q[2*i]-q[2*j],y=q[2*i+1]-q[2*j+1],vx=v[2*i]-v[2*j],vy=v[2*i+1]-v[2*j+1],r2=x*x+y*y,e=(vx*vx+vy*vy)/4+pot(r2,k,w[l])[0],rx=q[2*m]-(q[2*i]+q[2*j])/2,ry=q[2*m+1]-(q[2*i+1]+q[2*j+1])/2,ux=v[2*m]-(v[2*i]+v[2*j])/2,uy=v[2*m+1]-(v[2*i+1]+v[2*j+1])/2;
    minE=Math.min(minE,e);
    if(!cap&&e<-.005&&Math.hypot(rx,ry)>2*R&&rx*ux+ry*uy>0)cap={l,e,ell:(x*vy-y*vx)/2,t:n*dt};
    if(cap&&cap.l===l){ledger=Math.max(ledger,Math.abs(E0-e-(ux*ux+uy*uy)/3));if(n%Math.round(.02/dt)===0)frames.push({t:n*dt,x,y,rd:x*vx+y*vy,e});break}
   }
   if(n===Math.round(24/dt))break;
   for(let i=0;i<6;i++){v[i]-=dt*g[i]/2;q[i]+=dt*v[i]}force();for(let i=0;i<6;i++)v[i]-=dt*g[i]/2;
  }
  if(!cap)return {E0,err,minE,ledger,cap};
  // Matched physical observation window: final 8 units, or remaining interval if shorter.
  let f=frames.filter(z=>z.t>=16),N=f.length;if(N<20)f=frames;N=f.length;
  let s=f.map(z=>z.x*z.x+z.y*z.y),a=f.map(z=>z.x*z.x-z.y*z.y),b=f.map(z=>2*z.x*z.y),mean=z=>sum(z)/N,variance=z=>mean(z.map(x=>(x-mean(z))**2)),vr=variance(s),vq=variance(a)+variance(b),anglePower=0,identity=0;
  // Average fluctuating projected-square receiver power over eight equally spaced orientations.
  for(let j=0;j<8;j++){let th=j*Math.PI/8,proj=f.map(z=>(z.x*Math.cos(th)+z.y*Math.sin(th))**2);anglePower+=variance(proj)/8}
  identity=Math.abs(anglePower-vr/4-vq/8);
  let crosses=[],phase=0,angMax=0;
  for(let j=1;j<N;j++){let z=f[j],p=f[j-1],d=Math.atan2(p.x*z.y-p.y*z.x,p.x*z.x+p.y*z.y);phase+=d;angMax=Math.max(angMax,Math.abs(d));if(p.rd<0&&z.rd>=0)crosses.push(p.t+(z.t-p.t)*(-p.rd)/(z.rd-p.rd))}
  return {E0,err,ledger,minE,cap,N,vr,vq,anglePower,identity,angMax,angular2:2*phase/(f.at(-1).t-f[0].t),radial:crosses.length>=3?2*Math.PI*(crosses.length-1)/(crosses.at(-1)-crosses[0]):null,anisotropicFraction:vq/(2*vr+vq)};
 }
 let inputs=Array.from({length:32},()=>{let b=(rnd()-.5)*1.3,c=(rnd()-.5)*1.4,s=.65+.45*rnd(),h=2.4+1.2*rnd(),third=.65+.5*rnd(),v=[s,0,-s,0,0,-third];for(let d=0;d<2;d++){let m=(v[d]+v[2+d]+v[4+d])/3;for(let i=0;i<3;i++)v[2*i+d]-=m}return {q:[-3,b/2,3,-b/2,c,h],v,w:[.7+.6*rnd(),.7+.6*rnd(),.7+.6*rnd()]}});
 let rows=[],counts={},max={energy:0,ledger:0,identity:0,refinement:0,inputEnergy:0,angularStep:0},matched=[];
 for(let kind of ["k2","k4","k6","random"]){let k=kind==="k2"?2:kind==="k6"?6:4;counts[kind]=[0,0,0];for(let i=0;i<inputs.length;i++){let inp=inputs[i],w=kind==="random"?inp.w:[1,1,1],a=run(inp,k,w,.002),b=run(inp,k,w,.001),c=run(inp,k,[w[0],0,0],.001);for(let [j,z] of [a,b,c].entries()){counts[kind][j]+=+!!z.cap;max.energy=Math.max(max.energy,z.err);max.ledger=Math.max(max.ledger,z.ledger);max.identity=Math.max(max.identity,z.identity??0);max.angularStep=Math.max(max.angularStep,z.angMax??0)}
 max.inputEnergy=Math.max(max.inputEnergy,Math.abs(b.E0-c.E0));if(c.cap||c.minE<-.005||a.cap?.l!==b.cap?.l)throw Error("capture mismatch");
 if(b.cap){max.refinement=Math.max(max.refinement,Math.abs(a.anisotropicFraction-b.anisotropicFraction));rows.push({kind,i,...b,coarseFraction:a.anisotropicFraction})}
 }}
 for(let i=0;i<32;i++){let z=rows.filter(r=>r.i===i);if(z.length>1)matched.push({i,E:z[0].E0,channels:z.map(r=>({kind:r.kind,fraction:r.anisotropicFraction,radial:r.radial,angular2:r.angular2,binding:r.cap.e}))})}
 // Circular controls with fixed radius: exact central orbit when V'(r)>0.
 let circles=[];for(let k of [2,4,6])for(let r of [1.02,1.08]){let [u,der]=pot(r*r,k,1),omega=Math.sqrt(2*der),N=1000,s=Array.from({length:N},(_,i)=>r*r),a=s.map((z,i)=>z*Math.cos(4*Math.PI*i/N)),b=s.map((z,i)=>z*Math.sin(4*Math.PI*i/N));circles.push({k,r,omega,energy:u+r*r*omega*omega/4,radialVariance:0,quadrupoleVariance:sum(a.map((z,i)=>z*z+b[i]*b[i]))/N});}
 if(max.energy>.035||max.ledger>.035||max.identity>1e-10||max.refinement>.025||max.inputEnergy>1e-12||max.angularStep>.5||rows.length!==18||!matched.length)throw Error(JSON.stringify({max,counts,matched}));
 return {seed:721204,integrations:384,counts,max,rows,matched,circles,range:[Math.min(...rows.map(z=>z.anisotropicFraction)),Math.max(...rows.map(z=>z.anisotropicFraction))]};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Executed receipt
~~~json
{
  "seed": 721204,
  "integrations": 384,
  "counts": {
    "k2": [
      7,
      7,
      0
    ],
    "k4": [
      4,
      4,
      0
    ],
    "k6": [
      1,
      1,
      0
    ],
    "random": [
      6,
      6,
      0
    ]
  },
  "max": {
    "energy": 0.0009189904234525592,
    "ledger": 0.00029238090972905084,
    "identity": 1.6653345369377348e-16,
    "refinement": 0.00015146355294459735,
    "inputEnergy": 0,
    "angularStep": 0.039110957243609766
  },
  "rows": [
    {
      "kind": "k2",
      "i": 6,
      "E0": 0.7489260576510454,
      "err": 0.000023799399604063076,
      "ledger": 0.000022859819939435866,
      "minE": -0.9931626091385862,
      "cap": {
        "l": 0,
        "e": -0.9840481535921324,
        "ell": -0.07087362097083268,
        "t": 4.17
      },
      "N": 401,
      "vr": 0.0018208082352933572,
      "vq": 0.3652456703397794,
      "anglePower": 0.04611091085129578,
      "identity": 2.0816681711721685e-17,
      "angMax": 0.0030105134323861913,
      "angular2": -0.28377187084000405,
      "radial": 6.92212581573999,
      "anisotropicFraction": 0.9901281052484231,
      "coarseFraction": 0.990119120830558
    },
    {
      "kind": "k2",
      "i": 7,
      "E0": 1.3942416068694268,
      "err": 0.00006150968834539583,
      "ledger": 0.000028943217363464058,
      "minE": -0.2602789689036627,
      "cap": {
        "l": 0,
        "e": -0.19421450363922055,
        "ell": -0.44583029872060587,
        "t": 3.622
      },
      "N": 401,
      "vr": 0.1251648192571891,
      "vq": 1.3934341398234111,
      "anglePower": 0.2054704722922237,
      "identity": 2.7755575615628914e-17,
      "angMax": 0.028017827465449008,
      "angular2": -1.7593941842577288,
      "radial": 6.254266837364571,
      "anisotropicFraction": 0.8477094812446122,
      "coarseFraction": 0.8476970155717097
    },
    {
      "kind": "k2",
      "i": 9,
      "E0": 0.8947512618672623,
      "err": 0.00003831533872566961,
      "ledger": 0.000010088345002934318,
      "minE": -0.8729323666073994,
      "cap": {
        "l": 0,
        "e": -0.8729317467023814,
        "ell": 0.042804669799058254,
        "t": 3.817
      },
      "N": 401,
      "vr": 0.021785939841084373,
      "vq": 0.17653435333658934,
      "anglePower": 0.027513279127344758,
      "identity": 3.469446951953614e-18,
      "angMax": 0.002118754860943696,
      "angular2": 0.17266406837735765,
      "radial": 6.822107791068294,
      "anisotropicFraction": 0.8020415910781798,
      "coarseFraction": 0.8018901275252353
    },
    {
      "kind": "k2",
      "i": 19,
      "E0": 1.2962176512199406,
      "err": 0.000023930193793653132,
      "ledger": 0.000009979947125815514,
      "minE": -0.6148694221061033,
      "cap": {
        "l": 0,
        "e": -0.234602687162614,
        "ell": 0.8659788384475957,
        "t": 4.204
      },
      "N": 401,
      "vr": 0.009968152823569531,
      "vq": 1.269484012550052,
      "anglePower": 0.1611775397746488,
      "identity": 8.326672684688674e-17,
      "angMax": 0.035300064159061874,
      "angular2": 3.1109558542450926,
      "radial": 7.073887753200277,
      "anisotropicFraction": 0.9845385516531854,
      "coarseFraction": 0.9845429844914366
    },
    {
      "kind": "k2",
      "i": 20,
      "E0": 1.4419116273337877,
      "err": 0.00004107770653183351,
      "ledger": 0.000009999206256994242,
      "minE": -0.8126031375548579,
      "cap": {
        "l": 1,
        "e": -0.4081190114762471,
        "ell": 0.3805576330222404,
        "t": 3.222
      },
      "N": 401,
      "vr": 0.08572974386964038,
      "vq": 1.2292347009581168,
      "anglePower": 0.17508677358717473,
      "identity": 2.7755575615628914e-17,
      "angMax": 0.02244785242606341,
      "angular2": 1.5381469901203135,
      "radial": 6.525285994072441,
      "anisotropicFraction": 0.8775896343949761,
      "coarseFraction": 0.8775863423326816
    },
    {
      "kind": "k2",
      "i": 26,
      "E0": 1.1973258053932474,
      "err": 0.00001965958948280111,
      "ledger": 0.000018869938014143273,
      "minE": -0.20092538723656583,
      "cap": {
        "l": 2,
        "e": -0.11097892238140483,
        "ell": 0.8186924167327979,
        "t": 3.747
      },
      "N": 401,
      "vr": 0.04796633772151115,
      "vq": 1.3459515851516728,
      "anglePower": 0.18023553257433692,
      "identity": 2.7755575615628914e-17,
      "angMax": 0.039110957243609766,
      "angular2": 2.9819923311598644,
      "radial": 6.810193252273545,
      "anisotropicFraction": 0.933467145689311,
      "coarseFraction": 0.9334646879011405
    },
    {
      "kind": "k2",
      "i": 30,
      "E0": 0.9390404055550452,
      "err": 0.0000445288309622871,
      "ledger": 0.00001646676265898428,
      "minE": -0.31265118032110595,
      "cap": {
        "l": 0,
        "e": -0.2968262948373379,
        "ell": -0.2524842059395353,
        "t": 4.0040000000000004
      },
      "N": 401,
      "vr": 0.13000483293175807,
      "vq": 1.3014063219375984,
      "anglePower": 0.1951769984751395,
      "identity": 1.6653345369377348e-16,
      "angMax": 0.01673635420481281,
      "angular2": -1.027122024740819,
      "radial": 6.210992548817191,
      "anisotropicFraction": 0.8334782864432698,
      "coarseFraction": 0.8334853220050895
    },
    {
      "kind": "k4",
      "i": 7,
      "E0": 1.3942416068694268,
      "err": 0.00005321602437424744,
      "ledger": 0.000023980740920359622,
      "minE": -0.3431621405937591,
      "cap": {
        "l": 0,
        "e": -0.09393152186053,
        "ell": -0.35961837246414563,
        "t": 3.434
      },
      "N": 401,
      "vr": 0.06522471876281602,
      "vq": 1.473249117370842,
      "anglePower": 0.2004623193620591,
      "identity": 1.3877787807814457e-16,
      "angMax": 0.01843924216767487,
      "angular2": -1.25524041633645,
      "radial": 8.754574747450967,
      "anisotropicFraction": 0.9186571334573205,
      "coarseFraction": 0.9186503281248314
    },
    {
      "kind": "k4",
      "i": 12,
      "E0": 1.1831783369081148,
      "err": 0.0000726497139225124,
      "ledger": 0.000030203331825573443,
      "minE": -0.33662775083813445,
      "cap": {
        "l": 2,
        "e": -0.06137007681314277,
        "ell": -0.022999569676504072,
        "t": 3.492
      },
      "N": 401,
      "vr": 0.0932930311162932,
      "vq": 0.14364898986439284,
      "anglePower": 0.04127938151212243,
      "identity": 2.7755575615628914e-17,
      "angMax": 0.0012145430559756117,
      "angular2": -0.07553221363877015,
      "radial": 7.100779012719767,
      "anisotropicFraction": 0.4349901349121711,
      "coarseFraction": 0.435068699344414
    },
    {
      "kind": "k4",
      "i": 26,
      "E0": 1.1973258053932474,
      "err": 0.0000793271592645084,
      "ledger": 0.000027531934623015175,
      "minE": -0.13621799943506374,
      "cap": {
        "l": 2,
        "e": -0.13618983182023048,
        "ell": -0.005992413331351861,
        "t": 3.164
      },
      "N": 401,
      "vr": 0.07401551172383002,
      "vq": 0.07738060455461448,
      "anglePower": 0.028176453500284332,
      "identity": 1.734723475976807e-17,
      "angMax": 0.0003131121965390395,
      "angular2": -0.02085560086941113,
      "radial": 8.372028556885471,
      "anisotropicFraction": 0.3432857711929292,
      "coarseFraction": 0.34337782350159457
    },
    {
      "kind": "k4",
      "i": 30,
      "E0": 0.9390404055550452,
      "err": 0.0000627810881845825,
      "ledger": 0.000016543740279040264,
      "minE": -0.4493403461094761,
      "cap": {
        "l": 0,
        "e": -0.2805004833612193,
        "ell": -0.4015480694777831,
        "t": 3.8360000000000003
      },
      "N": 401,
      "vr": 0.03873160404312308,
      "vq": 1.2882994259880456,
      "anglePower": 0.17072032925928654,
      "identity": 8.326672684688674e-17,
      "angMax": 0.01981807138196315,
      "angular2": -1.4845935166890643,
      "radial": 10.33819178383432,
      "anisotropicFraction": 0.9432820856614295,
      "coarseFraction": 0.9432767808336665
    },
    {
      "kind": "k6",
      "i": 26,
      "E0": 1.1973258053932474,
      "err": 0.0001709575216959358,
      "ledger": 0.00007308714907972025,
      "minE": -0.022729883080081496,
      "cap": {
        "l": 2,
        "e": -0.0098694534858331,
        "ell": -0.16643354839846955,
        "t": 3.105
      },
      "N": 401,
      "vr": 0.05571145948295647,
      "vq": 1.5161586022733036,
      "anglePower": 0.20344769015490205,
      "identity": 0,
      "angMax": 0.007945350097933781,
      "angular2": -0.5173034518470665,
      "radial": 6.886767075296042,
      "anisotropicFraction": 0.9315408060905748,
      "coarseFraction": 0.9315499616573701
    },
    {
      "kind": "random",
      "i": 7,
      "E0": 1.3942416068694268,
      "err": 0.00005952159954181191,
      "ledger": 0.000012224413477701646,
      "minE": -0.34007850507541526,
      "cap": {
        "l": 0,
        "e": -0.12568322479462357,
        "ell": -0.37445727224445136,
        "t": 3.447
      },
      "N": 401,
      "vr": 0.050537172701541816,
      "vq": 1.3576632423129704,
      "anglePower": 0.18234219846450678,
      "identity": 2.7755575615628914e-17,
      "angMax": 0.01880758228598642,
      "angular2": -1.3525536914956444,
      "radial": 8.514823421572485,
      "anisotropicFraction": 0.9307110845334864,
      "coarseFraction": 0.9307001474423507
    },
    {
      "kind": "random",
      "i": 12,
      "E0": 1.1831783369081148,
      "err": 0.00006563081587329656,
      "ledger": 0.000026093769698753988,
      "minE": -0.3462739977454131,
      "cap": {
        "l": 2,
        "e": -0.1065787572204791,
        "ell": -0.009890599818766735,
        "t": 3.491
      },
      "N": 401,
      "vr": 0.0794193243718545,
      "vq": 0.0889168868606223,
      "anglePower": 0.030969441950541403,
      "identity": 1.0408340855860843e-17,
      "angMax": 0.0005182363981917894,
      "angular2": -0.033693952866570454,
      "radial": 7.858415520302978,
      "anisotropicFraction": 0.3588896072240488,
      "coarseFraction": 0.35892324225326117
    },
    {
      "kind": "random",
      "i": 19,
      "E0": 1.2962176512199406,
      "err": 0.00008217109558095181,
      "ledger": 0.000027266616866139515,
      "minE": -0.034755619811511984,
      "cap": {
        "l": 0,
        "e": -0.03471296818412653,
        "ell": 0.06377845543226522,
        "t": 3.6350000000000002
      },
      "N": 401,
      "vr": 0.09933763734776217,
      "vq": 0.4673601704375405,
      "anglePower": 0.08325443064163313,
      "identity": 1.3877787807814457e-17,
      "angMax": 0.003377422627409869,
      "angular2": 0.2031276779111413,
      "radial": 6.2678773557478165,
      "anisotropicFraction": 0.7017046522864384,
      "coarseFraction": 0.7017636029973155
    },
    {
      "kind": "random",
      "i": 23,
      "E0": 0.701773272828153,
      "err": 0.00005998551957719922,
      "ledger": 0.00003051525317654402,
      "minE": -0.4812968383153957,
      "cap": {
        "l": 2,
        "e": -0.2223191101030727,
        "ell": 0.002312467279552033,
        "t": 4.056
      },
      "N": 401,
      "vr": 0.06355693325336347,
      "vq": 0.06407271155931604,
      "anglePower": 0.02389832225825538,
      "identity": 6.938893903907228e-18,
      "angMax": 0.00011953397716692951,
      "angular2": 0.008192100629549622,
      "radial": 9.530838673135566,
      "anisotropicFraction": 0.3351318497744279,
      "coarseFraction": 0.33512808149012846
    },
    {
      "kind": "random",
      "i": 26,
      "E0": 1.1973258053932474,
      "err": 0.00008520937441724996,
      "ledger": 0.000026502164602648648,
      "minE": -0.1490873714300287,
      "cap": {
        "l": 2,
        "e": -0.1490601309321559,
        "ell": -0.006521266295687701,
        "t": 3.158
      },
      "N": 401,
      "vr": 0.07199581984980917,
      "vq": 0.0760968092480976,
      "anglePower": 0.027511056118464487,
      "identity": 5.204170427930421e-18,
      "angMax": 0.0003399591138342589,
      "angular2": -0.02263912781851163,
      "radial": 8.506247144316584,
      "anisotropicFraction": 0.345755579685943,
      "coarseFraction": 0.3458625528351105
    },
    {
      "kind": "random",
      "i": 30,
      "E0": 0.9390404055550452,
      "err": 0.00004938376142038514,
      "ledger": 0.00001991936706180475,
      "minE": -0.587602077604712,
      "cap": {
        "l": 0,
        "e": -0.46052849196113643,
        "ell": -0.45113690709753895,
        "t": 3.8160000000000003
      },
      "N": 401,
      "vr": 0.02953671702777074,
      "vq": 1.202939818914195,
      "anglePower": 0.15775165662121715,
      "identity": 8.326672684688674e-17,
      "angMax": 0.021825393832824485,
      "angular2": -1.705327149110298,
      "radial": 12.008382104084557,
      "anisotropicFraction": 0.9531911143432675,
      "coarseFraction": 0.9531952264594838
    }
  ],
  "matched": [
    {
      "i": 7,
      "E": 1.3942416068694268,
      "channels": [
        {
          "kind": "k2",
          "fraction": 0.8477094812446122,
          "radial": 6.254266837364571,
          "angular2": -1.7593941842577288,
          "binding": -0.19421450363922055
        },
        {
          "kind": "k4",
          "fraction": 0.9186571334573205,
          "radial": 8.754574747450967,
          "angular2": -1.25524041633645,
          "binding": -0.09393152186053
        },
        {
          "kind": "random",
          "fraction": 0.9307110845334864,
          "radial": 8.514823421572485,
          "angular2": -1.3525536914956444,
          "binding": -0.12568322479462357
        }
      ]
    },
    {
      "i": 12,
      "E": 1.1831783369081148,
      "channels": [
        {
          "kind": "k4",
          "fraction": 0.4349901349121711,
          "radial": 7.100779012719767,
          "angular2": -0.07553221363877015,
          "binding": -0.06137007681314277
        },
        {
          "kind": "random",
          "fraction": 0.3588896072240488,
          "radial": 7.858415520302978,
          "angular2": -0.033693952866570454,
          "binding": -0.1065787572204791
        }
      ]
    },
    {
      "i": 19,
      "E": 1.2962176512199406,
      "channels": [
        {
          "kind": "k2",
          "fraction": 0.9845385516531854,
          "radial": 7.073887753200277,
          "angular2": 3.1109558542450926,
          "binding": -0.234602687162614
        },
        {
          "kind": "random",
          "fraction": 0.7017046522864384,
          "radial": 6.2678773557478165,
          "angular2": 0.2031276779111413,
          "binding": -0.03471296818412653
        }
      ]
    },
    {
      "i": 26,
      "E": 1.1973258053932474,
      "channels": [
        {
          "kind": "k2",
          "fraction": 0.933467145689311,
          "radial": 6.810193252273545,
          "angular2": 2.9819923311598644,
          "binding": -0.11097892238140483
        },
        {
          "kind": "k4",
          "fraction": 0.3432857711929292,
          "radial": 8.372028556885471,
          "angular2": -0.02085560086941113,
          "binding": -0.13618983182023048
        },
        {
          "kind": "k6",
          "fraction": 0.9315408060905748,
          "radial": 6.886767075296042,
          "angular2": -0.5173034518470665,
          "binding": -0.0098694534858331
        },
        {
          "kind": "random",
          "fraction": 0.345755579685943,
          "radial": 8.506247144316584,
          "angular2": -0.02263912781851163,
          "binding": -0.1490601309321559
        }
      ]
    },
    {
      "i": 30,
      "E": 0.9390404055550452,
      "channels": [
        {
          "kind": "k2",
          "fraction": 0.8334782864432698,
          "radial": 6.210992548817191,
          "angular2": -1.027122024740819,
          "binding": -0.2968262948373379
        },
        {
          "kind": "k4",
          "fraction": 0.9432820856614295,
          "radial": 10.33819178383432,
          "angular2": -1.4845935166890643,
          "binding": -0.2805004833612193
        },
        {
          "kind": "random",
          "fraction": 0.9531911143432675,
          "radial": 12.008382104084557,
          "angular2": -1.705327149110298,
          "binding": -0.46052849196113643
        }
      ]
    }
  ],
  "circles": [
    {
      "k": 2,
      "r": 1.02,
      "omega": 0.9645870411735791,
      "energy": -0.7532310341120001,
      "radialVariance": 0,
      "quadrupoleVariance": 1.0824321600000264
    },
    {
      "k": 2,
      "r": 1.08,
      "omega": 1.8245725417203889,
      "energy": 0.04460733644800041,
      "radialVariance": 0,
      "quadrupoleVariance": 1.360488960000026
    },
    {
      "k": 4,
      "r": 1.02,
      "omega": 1.6899390248345505,
      "energy": -0.24213965119769132,
      "radialVariance": 0,
      "quadrupoleVariance": 1.0824321600000264
    },
    {
      "k": 4,
      "r": 1.08,
      "omega": 2.776887038770118,
      "energy": 1.4442878516624007,
      "radialVariance": 0,
      "quadrupoleVariance": 1.360488960000026
    },
    {
      "k": 6,
      "r": 1.02,
      "omega": 2.3500165546252054,
      "energy": 0.4663529242393747,
      "radialVariance": 0,
      "quadrupoleVariance": 1.0824321600000264
    },
    {
      "k": 6,
      "r": 1.08,
      "omega": 3.3544827794692904,
      "energy": 2.6106988312534565,
      "radialVariance": 0,
      "quadrupoleVariance": 1.360488960000026
    }
  ],
  "range": [
    0.3351318497744279,
    0.9901281052484231
  ]
}
~~~
