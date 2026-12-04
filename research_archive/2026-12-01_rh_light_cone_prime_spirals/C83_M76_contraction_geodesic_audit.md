# C83 — M76 unequal-mass contraction and free geodesic control (2026-12-04)

Physical hypothesis: autonomous conservative particle dilation might sustain normalized shape rotation and thus a physical spiral clock without imposed arithmetic frequencies. Independently audit M76, specifically the initially contracting sector and unequal masses; compare against free ballistic geometry and generic positive inverse powers.

Preflight: root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD fcf94893 (M76 last section), OBLIGATIONS f1b44be5, C82 commit dfb5b62e. Cathedral CI run 47438920668 PASS unrelated to this experiment. Auxiliary/historical retrieval incomplete; no claim of external novelty. Latest explicit physics-only directive governs. No changes to other owners' files, physical gates, workflows, or schedules. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the restricted result only. P1/G1 OPEN.

Independent analytic audit: for physical COM-centered positions x_i, use q_i=sqrt(m_i)x_i, R=||q||, n=q/R. In mass-weighted coordinates K=||qdot||²/2 and E=K+U, U=sum_j g_j r_j^(-s_j), g_j,s_j>0. Energy conservation yields r_j >= (g_j/E)^(1/s_j); each physical speed bounded by sqrt(2E/m_i). Hence the smooth autonomous flow continues for all finite times. Put w=Rdot, K_a=R²||ndot||²/2. Euler homogeneity yields q·F=sum s_j U_j, R Rddot=2K_a+sum s_j U_j. Thus w increases strictly, and theta=acos(w/sqrt(2E)) decreases, with -theta_dot=(2K_a+sum s_j U_j)/(R sqrt(2(K_a+U))). This identity holds for negative as well as positive w. Ratio ||ndot||/(-theta_dot) <= 2 sqrt(x)/(s+(2-s)x), x=K_a/(K_a+U), s=min s_j. Differentiation gives derivative proportional to s-(2-s)x; max is 1 for s>=1, or 1/sqrt(s(2-s)) for 0<s<1. Integrating proves path bound C(s)(theta0-theta(t)), and C(s)theta0 for the whole future. Finite variation on the unit sphere makes n Cauchy as t→infinity. Normalized shape oscillations of nonvanishing amplitude cannot persist. The pi/2 budget for s>=1 applies to zero initial radial speed, not contracting starts; global bound is pi. Neither result constrains microscopic waves, vanishing-amplitude oscillations, attractive particles, RH, nor radiation.

Independent control and sharpness: for U=0 and noncollinear q0,v0 the normalized path follows a great-circle arc, since q(t)=q0+t v0 remains in their plane and its oriented angle is monotone (nonzero constant wedge q0∧v0). K_a>0 at finite time, so the same ratio is identically one: L(t)=theta0-theta(t), theta(t)→0. The total angle equals theta0 and can approach pi from below for nearly inward radial starts with nonzero transverse velocity. This explains why the normalized angular budget can be larger than pi/2 without an arithmetic mechanism. For any noncolliding free finite segment, positive couplings tending to zero recover the segment by smooth ODE continuous dependence; generic noncollinear preparations without pair encounters allow path approaching pi even with strictly positive couplings, so the universal pi bound for s>=1 cannot be improved without extra initial-data restrictions. This is a model-specific analytic sharpness observation, not a new fundamental law. No physical time change imposed: t is Newtonian time; z=log(1+t) only indexes integration steps.

Inverse-square cross-check: I=R², I''=4E; b=R/R0, tau_dot=b^-2, q=b y. Homogeneity -3 of force gives y_tau_tau=F(y)-b³ bddot y, and from the exact quadratic I, b³ bddot=(2EI0-D0²)/I0²=omega²>0. Thus H_y=||y_tau||²/2+U(y)+omega²||y||²/2=omega² I0 using ||y||²=I0 and the energy identity. The remaining comoving time is finite even with initial contraction. This is a conformal-mechanics identity, not a demonstrated physical oscillator clock; the transformed H_y test below is algebraically correlated with the physical invariants and is not an independent integration in tau.

Executed unequal-mass physical-coordinate velocity-Verlet (manager used mass-weighted RK4) at two resolutions, 4 seeded preparations with initially negative, zero and positive radial speeds, 6 positive interaction sets and a ballistic null; 56 trajectories, 688128 steps per execution. Physical forces applied as equal opposite pair forces divided by the individual masses. Independent polygonal shape length via consecutive unit-vector chord distances, with no quadrature of the manager's angular-speed formula. Matched initial potential .75 only among positive interactions, not the free null. Random masses/strengths and mixed exponents are generic controls; they are not a test of prime statistics. All assertions succeeded twice before commit. Fine energy error 3.6333e-7; angular momentum error 1.3898e-12 (normalized as code); COM residual 4.1522e-14; inverse-square/free moment error 2.1483e-7; transformed invariant error 2.0803e-8; path coarse/fine discrepancy 2.1448e-7; free path equality error 1.9540e-14. No positive theta increment detected. The first contracting case gives free arc 2.7855 rad and Coulomb arc 1.9496 rad, compared with the zero-radial pi/2 bound which is not applicable to these starts. The positive-case energy error drops approximately by four under refinement. Geodesic polygonal lengths approximate and underestimate the continuous path on an exact trajectory; integration errors not rigorously enclosed. Nonuniform time steps, masses, forces, seeds, tolerances, observation horizon and initial state investigator-selected. Instantaneous nonrelativistic interactions, not local causal field dynamics. No laboratory validation, no zeta spectrum, no independent CI replay, no universal physical identification.

Manager handoff: M76 analytic bound, contracting extension, mass weighting and finite comoving time accepted in stated domain; free geodesic equality explains near-pi sharpness without interactions. Retire this family as a sustained normalized-shape clock, not all dynamical geometry. Proceed as M76 recommends with genuinely dynamical local field degrees of freedom and independently measured angular/radiative flux, after overlap check. No substantial fundamental physical discovery or decisive broad falsification; no notification.

Replay in Node (executed in JS tool session):
~~~javascript
function experiment(){
 const seed0=831204;let seed=seed0;
 const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const pairs=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)pairs.push([i,j]);
 const dot=(a,b,m)=>a.reduce((s,x,k)=>s+x*b[k]*m[k>>1],0);
 const center=(a,m)=>{let b=[0,0],M=m.reduce((s,x)=>s+x,0);for(let k=0;k<8;k++)b[k%2]+=m[k>>1]*a[k]/M;return a.map((x,k)=>x-b[k%2])};
 function force(q,m,ex,g){let a=Array(8).fill(0),U=0,S=0;
  for(let k=0;k<6;k++){let [i,j]=pairs[k],x=q[2*i]-q[2*j],y=q[2*i+1]-q[2*j+1],r2=x*x+y*y,u=g[k]*r2**(-ex[k]/2),h=ex[k]*u/r2;U+=u;S+=ex[k]*u;for(let d=0;d<2;d++){let f=h*(d?y:x);a[2*i+d]+=f/m[i];a[2*j+d]-=f/m[j]}}
  return {a,U,S}
 }
 function stats(q,v,m,F){let I=dot(q,q,m),R=Math.sqrt(I),D=dot(q,v,m),w=D/R,vt=v.map((x,k)=>x-q[k]*D/I),Ka=dot(vt,vt,m)/2,E=dot(v,v,m)/2+F.U,J=m.reduce((s,mi,i)=>s+mi*(q[2*i]*v[2*i+1]-q[2*i+1]*v[2*i]),0);
 return {I,R,D,w,Ka,E,J,theta:Math.atan2(Math.sqrt(2*(Ka+F.U)),w),n:q.map((x,k)=>x*Math.sqrt(m[k>>1])/R)}}
 function run(q0,v0,m,ex,g,N){
  let q=q0.slice(),v=v0.slice(),F=force(q,m,ex,g),a=stats(q,v,m,F),init=a,free=g.every(x=>x===0),inv=ex.every(x=>x===2)&&!free,s=Math.min(...ex),C=free||s>=1?1:1/Math.sqrt(s*(2-s)),omega2=(2*init.E*init.I-init.D**2)/init.I**2;
  let L=0,maxE=0,maxJ=0,maxI=0,maxHy=0,maxBound=0,maxRatio=0,maxCOM=0,t=0,Z=Math.log(201),lastTheta=a.theta,maxThetaRise=0;
  for(let i=1;i<=N;i++){let t2=Math.expm1(Z*i/N),h=t2-t;
   let vhalf=v.map((x,k)=>x+h*F.a[k]/2),q2=q.map((x,k)=>x+h*vhalf[k]),F2=force(q2,m,ex,g),v2=vhalf.map((x,k)=>x+h*F2.a[k]/2),b=stats(q2,v2,m,F2);
   let chord=Math.hypot(...b.n.map((x,k)=>x-a.n[k]));L+=2*Math.asin(Math.min(1,chord/2));q=q2;v=v2;F=F2;a=b;t=t2;
   maxE=Math.max(maxE,Math.abs(a.E/init.E-1));maxJ=Math.max(maxJ,Math.abs(a.J-init.J)/(1+Math.abs(init.J)));
   maxThetaRise=Math.max(maxThetaRise,a.theta-lastTheta);lastTheta=a.theta;
   maxBound=Math.max(maxBound,L-C*(init.theta-a.theta));let den=2*a.Ka+F.S;if(den>0)maxRatio=Math.max(maxRatio,2*Math.sqrt(a.Ka*(a.Ka+F.U))/den/C);
   for(let d=0;d<2;d++)maxCOM=Math.max(maxCOM,Math.abs(m.reduce((u,mi,j)=>u+mi*q[2*j+d],0))/(1+a.R),Math.abs(m.reduce((u,mi,j)=>u+mi*v[2*j+d],0)));
   if(inv||free)maxI=Math.max(maxI,Math.abs(a.I/(init.I+2*init.D*t+2*init.E*t*t)-1));
   if(inv){let scale=a.R/init.R,bdot=a.w/init.R,yy=q.map(x=>x/scale),vy=v.map((x,k)=>scale*x-bdot*q[k]),Hy=dot(vy,vy,m)/2+force(yy,m,ex,g).U+omega2*dot(yy,yy,m)/2;let Hy0=omega2*init.I;maxHy=Math.max(maxHy,Math.abs(Hy/Hy0-1))}
  }
  return {L,theta0:init.theta,thetaEnd:a.theta,budget:C*init.theta,freeGeodesicError:free?Math.abs(L-(init.theta-a.theta)):0,maxE,maxJ,maxI,maxHy,maxBound,maxRatio,maxCOM,maxThetaRise}
 }
 const rows=[];
 for(let trial=0;trial<4;trial++){
  let m=Array.from({length:4},()=>.5+2*rng()),q=center(Array.from({length:8},(_,k)=>{let ang=(k>>1)*Math.PI/2;return (k%2?Math.sin(ang):Math.cos(ang))+.3*(rng()-.5)}),m),v=center(Array.from({length:8},()=>rng()-.5),m);
  let proj=dot(q,v,m)/dot(q,q,m),radial=[-.8,-.35,0,.4][trial];v=v.map((x,k)=>x+(radial-proj)*q[k]);let weights=pairs.map(()=>.4+rng());
  for(let power of [0,.25,.5,1,2,4,"mixed"]){
   let ex=pairs.map((_,k)=>power==="mixed"?.3+.6*k:power===0?2:power),g=power===0?weights.map(()=>0):weights.map(x=>x*.75/force(q,m,ex,weights).U);
   let a=run(q,v,m,ex,g,8192),b=run(q,v,m,ex,g,16384),ref=Math.abs(a.L-b.L),relImprovement=b.maxE/(a.maxE+1e-30);
   if(b.maxE>1e-5||b.maxJ>1e-8||b.maxI>2e-5||b.maxHy>2e-5||b.maxBound>2e-5||b.maxRatio>1+1e-10||b.maxCOM>1e-8||b.maxThetaRise>1e-8||b.freeGeodesicError>2e-5||ref>2e-5)throw Error(JSON.stringify({trial,power,a,b,ref}));
   rows.push({trial,m,radial,power,...b,ref,relImprovement});
  }
 }
 const maxima=Object.fromEntries(["maxE","maxJ","maxI","maxHy","maxBound","maxRatio","maxCOM","maxThetaRise","freeGeodesicError","ref"].map(k=>[k,Math.max(...rows.map(r=>r[k]))]));
 return {seed:seed0,runs:rows.length*2,steps:rows.length*(8192+16384),maxima,rows:rows.map(({trial,radial,power,m,L,theta0,thetaEnd,budget,ref,relImprovement})=>({trial,radial,power,m,L,theta0,thetaEnd,budget,ref,relImprovement}))}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Executed receipt (second execution):
~~~json
{
  "seed": 831204,
  "runs": 56,
  "steps": 688128,
  "maxima": {
    "maxE": 3.6332996011800844e-7,
    "maxJ": 1.3897790661966815e-12,
    "maxI": 2.148330746631899e-7,
    "maxHy": 2.0803104794353544e-8,
    "maxBound": 2.0872192862952943e-14,
    "maxRatio": 1,
    "maxCOM": 4.1522341120980855e-14,
    "maxThetaRise": 0,
    "freeGeodesicError": 1.9539925233402755e-14,
    "ref": 2.1447667353236e-7
  },
  "rows": [
    {
      "trial": 0,
      "radial": -0.8,
      "power": 0,
      "m": [
        1.2423912226222456,
        1.721971238963306,
        0.6486713425256312,
        2.13855342194438
      ],
      "L": 2.7855047597400997,
      "theta0": 2.7875484412555713,
      "thetaEnd": 0.0020436815154913097,
      "budget": 2.7875484412555713,
      "ref": 1.1546319456101628e-14,
      "relImprovement": 0
    },
    {
      "trial": 0,
      "radial": -0.8,
      "power": 0.25,
      "m": [
        1.2423912226222456,
        1.721971238963306,
        0.6486713425256312,
        2.13855342194438
      ],
      "L": 2.693430300437027,
      "theta0": 2.5232639186243717,
      "thetaEnd": 0.2658563273432681,
      "budget": 3.8148164690642328,
      "ref": 4.0935632217298235e-8,
      "relImprovement": 0.2500439687630133
    },
    {
      "trial": 0,
      "radial": -0.8,
      "power": 0.5,
      "m": [
        1.2423912226222456,
        1.721971238963306,
        0.6486713425256312,
        2.13855342194438
      ],
      "L": 2.5083645764688227,
      "theta0": 2.5232639186243717,
      "thetaEnd": 0.13568115530422542,
      "budget": 2.913614205308502,
      "ref": 7.056313489073318e-8,
      "relImprovement": 0.24999686638436464
    },
    {
      "trial": 0,
      "radial": -0.8,
      "power": 1,
      "m": [
        1.2423912226222456,
        1.721971238963306,
        0.6486713425256312,
        2.13855342194438
      ],
      "L": 1.949607328990426,
      "theta0": 2.5232639186243717,
      "thetaEnd": 0.03498838484067018,
      "budget": 2.5232639186243717,
      "ref": 2.1447667353236e-7,
      "relImprovement": 0.25000523030220606
    },
    {
      "trial": 0,
      "radial": -0.8,
      "power": 2,
      "m": [
        1.2423912226222456,
        1.721971238963306,
        0.6486713425256312,
        2.13855342194438
      ],
      "L": 1.265351156558934,
      "theta0": 2.5232639186243717,
      "thetaEnd": 0.002964459135338319,
      "budget": 2.5232639186243717,
      "ref": 5.005101044730509e-8,
      "relImprovement": 0.2499989614947046
    },
    {
      "trial": 0,
      "radial": -0.8,
      "power": 4,
      "m": [
        1.2423912226222456,
        1.721971238963306,
        0.6486713425256312,
        2.13855342194438
      ],
      "L": 0.9851249888131604,
      "theta0": 2.5232639186243717,
      "thetaEnd": 0.001955886931479763,
      "budget": 2.5232639186243717,
      "ref": 3.124537806264982e-8,
      "relImprovement": 0.24999877709026824
    },
    {
      "trial": 0,
      "radial": -0.8,
      "power": "mixed",
      "m": [
        1.2423912226222456,
        1.721971238963306,
        0.6486713425256312,
        2.13855342194438
      ],
      "L": 1.7533101572702994,
      "theta0": 2.5232639186243717,
      "thetaEnd": 0.14349471897292895,
      "budget": 3.5332762119961805,
      "ref": 1.550735142519244e-7,
      "relImprovement": 0.24999875353431056
    },
    {
      "trial": 1,
      "radial": -0.35,
      "power": 0,
      "m": [
        2.4589460440911353,
        1.6361767426133156,
        1.56463437480852,
        1.504864097572863
      ],
      "L": 2.422401561447856,
      "theta0": 2.4295259403271703,
      "thetaEnd": 0.007124378879294954,
      "budget": 2.4295259403271703,
      "ref": 2.531308496145357e-14,
      "relImprovement": 0
    },
    {
      "trial": 1,
      "radial": -0.35,
      "power": 0.25,
      "m": [
        2.4589460440911353,
        1.6361767426133156,
        1.56463437480852,
        1.504864097572863
      ],
      "L": 2.1895034606000694,
      "theta0": 2.1459619557095055,
      "thetaEnd": 0.4007837403181983,
      "budget": 3.244389518750375,
      "ref": 2.0983644599681384e-8,
      "relImprovement": 0.25003339553003145
    },
    {
      "trial": 1,
      "radial": -0.35,
      "power": 0.5,
      "m": [
        2.4589460440911353,
        1.6361767426133156,
        1.56463437480852,
        1.504864097572863
      ],
      "L": 1.9029730702168088,
      "theta0": 2.1459619557095055,
      "thetaEnd": 0.21890034626044785,
      "budget": 2.477943425599158,
      "ref": 5.90411182166406e-8,
      "relImprovement": 0.250006857310597
    },
    {
      "trial": 1,
      "radial": -0.35,
      "power": 1,
      "m": [
        2.4589460440911353,
        1.6361767426133156,
        1.56463437480852,
        1.504864097572863
      ],
      "L": 1.4359480230534678,
      "theta0": 2.1459619557095055,
      "thetaEnd": 0.06496971872006509,
      "budget": 2.1459619557095055,
      "ref": 4.032934586284398e-8,
      "relImprovement": 0.24999960793984466
    },
    {
      "trial": 1,
      "radial": -0.35,
      "power": 2,
      "m": [
        2.4589460440911353,
        1.6361767426133156,
        1.56463437480852,
        1.504864097572863
      ],
      "L": 0.9729212432970276,
      "theta0": 2.1459619557095055,
      "thetaEnd": 0.006548296429297159,
      "budget": 2.1459619557095055,
      "ref": 4.230713113173579e-9,
      "relImprovement": 0.24999989608872453
    },
    {
      "trial": 1,
      "radial": -0.35,
      "power": 4,
      "m": [
        2.4589460440911353,
        1.6361767426133156,
        1.56463437480852,
        1.504864097572863
      ],
      "L": 0.7424397100869419,
      "theta0": 2.1459619557095055,
      "thetaEnd": 0.003118174779756199,
      "budget": 2.1459619557095055,
      "ref": 3.74431142757814e-8,
      "relImprovement": 0.24999984114742432
    },
    {
      "trial": 1,
      "radial": -0.35,
      "power": "mixed",
      "m": [
        2.4589460440911353,
        1.6361767426133156,
        1.56463437480852,
        1.504864097572863
      ],
      "L": 1.2741686532913656,
      "theta0": 2.1459619557095055,
      "thetaEnd": 0.18768815789469415,
      "budget": 3.004947787661819,
      "ref": 7.825065262423436e-9,
      "relImprovement": 0.24999983630012496
    },
    {
      "trial": 2,
      "radial": 0,
      "power": 0,
      "m": [
        1.3025031122379005,
        1.4650337370112538,
        1.7532346029765904,
        1.2996555548161268
      ],
      "L": 1.552406179757815,
      "theta0": 1.5707963267948968,
      "thetaEnd": 0.018390147037082548,
      "budget": 1.5707963267948968,
      "ref": 1.9984014443252818e-15,
      "relImprovement": 0
    },
    {
      "trial": 2,
      "radial": 0,
      "power": 0.25,
      "m": [
        1.3025031122379005,
        1.4650337370112538,
        1.7532346029765904,
        1.2996555548161268
      ],
      "L": 1.241821299579614,
      "theta0": 1.5707963267948966,
      "thetaEnd": 0.5246199577891694,
      "budget": 2.3748208234474517,
      "ref": 1.550022710183896e-8,
      "relImprovement": 0.24999981577722097
    },
    {
      "trial": 2,
      "radial": 0,
      "power": 0.5,
      "m": [
        1.3025031122379005,
        1.4650337370112538,
        1.7532346029765904,
        1.2996555548161268
      ],
      "L": 1.0420357203585715,
      "theta0": 1.5707963267948966,
      "thetaEnd": 0.28078511226580494,
      "budget": 1.813799364234218,
      "ref": 2.0451472293459005e-8,
      "relImprovement": 0.24999999798096306
    },
    {
      "trial": 2,
      "radial": 0,
      "power": 1,
      "m": [
        1.3025031122379005,
        1.4650337370112538,
        1.7532346029765904,
        1.2996555548161268
      ],
      "L": 0.8239095113476851,
      "theta0": 1.5707963267948966,
      "thetaEnd": 0.08555360613811142,
      "budget": 1.5707963267948966,
      "ref": 2.2676188260462027e-8,
      "relImprovement": 0.24999999530389766
    },
    {
      "trial": 2,
      "radial": 0,
      "power": 2,
      "m": [
        1.3025031122379005,
        1.4650337370112538,
        1.7532346029765904,
        1.2996555548161268
      ],
      "L": 0.6671258275713529,
      "theta0": 1.5707963267948966,
      "thetaEnd": 0.008795004872091469,
      "budget": 1.5707963267948966,
      "ref": 1.7621701653425248e-8,
      "relImprovement": 0.24999996784547424
    },
    {
      "trial": 2,
      "radial": 0,
      "power": 4,
      "m": [
        1.3025031122379005,
        1.4650337370112538,
        1.7532346029765904,
        1.2996555548161268
      ],
      "L": 0.5862836302810828,
      "theta0": 1.5707963267948966,
      "thetaEnd": 0.0036472735281308168,
      "budget": 1.5707963267948966,
      "ref": 1.6067395636198967e-8,
      "relImprovement": 0.250000062233961
    },
    {
      "trial": 2,
      "radial": 0,
      "power": "mixed",
      "m": [
        1.3025031122379005,
        1.4650337370112538,
        1.7532346029765904,
        1.2996555548161268
      ],
      "L": 0.8588857281479778,
      "theta0": 1.5707963267948966,
      "thetaEnd": 0.24905799469467807,
      "budget": 2.199554812475247,
      "ref": 1.964645701679757e-8,
      "relImprovement": 0.25000016918982704
    },
    {
      "trial": 3,
      "radial": 0.4,
      "power": 0,
      "m": [
        2.324496049899608,
        2.259595090523362,
        0.990189345087856,
        1.3917683092877269
      ],
      "L": 0.7730215659216293,
      "theta0": 0.779231718153305,
      "thetaEnd": 0.006210152231667647,
      "budget": 0.779231718153305,
      "ref": 5.440092820663267e-15,
      "relImprovement": 0
    },
    {
      "trial": 3,
      "radial": 0.4,
      "power": 0.25,
      "m": [
        2.324496049899608,
        2.259595090523362,
        0.990189345087856,
        1.3917683092877269
      ],
      "L": 0.7551728746844238,
      "theta0": 1.0060561638587755,
      "thetaEnd": 0.36456157898838226,
      "budget": 1.5210139511622671,
      "ref": 2.8229861781525756e-9,
      "relImprovement": 0.250000282381749
    },
    {
      "trial": 3,
      "radial": 0.4,
      "power": 0.5,
      "m": [
        2.324496049899608,
        2.259595090523362,
        0.990189345087856,
        1.3917683092877269
      ],
      "L": 0.7038176127097708,
      "theta0": 1.0060561638587755,
      "thetaEnd": 0.19254753460803292,
      "budget": 1.1616935940474926,
      "ref": 5.705477312822893e-9,
      "relImprovement": 0.25000029217637026
    },
    {
      "trial": 3,
      "radial": 0.4,
      "power": 1,
      "m": [
        2.324496049899608,
        2.259595090523362,
        0.990189345087856,
        1.3917683092877269
      ],
      "L": 0.6015455870462237,
      "theta0": 1.0060561638587755,
      "thetaEnd": 0.055680564389695056,
      "budget": 1.0060561638587755,
      "ref": 7.656763112429132e-9,
      "relImprovement": 0.24999977869361417
    },
    {
      "trial": 3,
      "radial": 0.4,
      "power": 2,
      "m": [
        2.324496049899608,
        2.259595090523362,
        0.990189345087856,
        1.3917683092877269
      ],
      "L": 0.45654449678895903,
      "theta0": 1.0060561638587755,
      "thetaEnd": 0.005630968429972512,
      "budget": 1.0060561638587755,
      "ref": 1.1552622969368542e-8,
      "relImprovement": 0.24999990015672022
    },
    {
      "trial": 3,
      "radial": 0.4,
      "power": 4,
      "m": [
        2.324496049899608,
        2.259595090523362,
        0.990189345087856,
        1.3917683092877269
      ],
      "L": 0.2984083638937577,
      "theta0": 1.0060561638587755,
      "thetaEnd": 0.0010853217296147577,
      "budget": 1.0060561638587755,
      "ref": 1.760577861276147e-8,
      "relImprovement": 0.25000001259575794
    },
    {
      "trial": 3,
      "radial": 0.4,
      "power": "mixed",
      "m": [
        2.324496049899608,
        2.259595090523362,
        0.990189345087856,
        1.3917683092877269
      ],
      "L": 0.7235634591622006,
      "theta0": 1.0060561638587755,
      "thetaEnd": 0.15931079327865172,
      "budget": 1.4087604096650634,
      "ref": 7.654538003443179e-9,
      "relImprovement": 0.2500000825961513
    }
  ]
}
~~~
