# X72 — Cold assembly is not a stationary resonator: transient tangent growth versus relaxed spectrum (2026-12-04)

Research Synthesis / exposition lane; manager handoff only. M70 BOARD blob 35125ca1, X71 commit 34680722b184b6e304973e354ffa1bee43f08f11, OBLIGATIONS f1b44be5, EXPOSITION 920416bc, AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity read, latest unrelated Cathedral CI PASS 16:43:28Z run 47375247864. M70 explicitly asks exposition to contrast equilibrium eigenmodes with transient assembly/contact CV. M70's static homogeneous bond length and equilibrium two-branch spectrum are prior results; not re-claimed. X71 is a separate rotor model. Main board and exposition searched for instantaneous Hessian/tangent/curvature language; some other models address curvature but the present M70 cold-contact diagnostic was not recovered. Auxiliary records not exhaustively searched, no literature novelty claim.

## Hypothesis and exact prediction

A transient connected cluster is not generally a stationary resonator, even when every internal spring starts fully relaxed. Test the native M70 1D cold-release Hamiltonian with finite-range bonds: dimensionless H=1/2 sum xdot_i² + 1/2 sum ydot_j² + sum [h_j V(r_j) + k/2 (y_j-f(r_j))²], r_j=x_(j+1)-x_j, V'= (r-1)(R-r)²/(r^p D_p) for 0<r<R, V=0 outside, depth normalization D_p>0, f=c(R-r)^3 inside and zero outside. Native p=3,R=1.8,k=1,c=.7,h=1. Unit masses, consistent M70 units. Controls p=2,4, disconnected internal reservoir c=0, random positive depths h. No arithmetic inputs.

At a cold preparation y=f(r), Hessian quadratic form on perturbation (u,v) is sum [h V''(r)(u_(j+1)-u_j)^2 + k(v_j-f'(r)(u_(j+1)-u_j))²]. On zero-mean external displacements the bond-difference map is bijective, so changing coordinates to the differences and relaxed-spring residual is invertible. Sylvester inertia then gives exactly one negative instantaneous Hessian eigenvalue per negative active V'', regardless of the reservoir stiffness, and one translational zero mode plus any inactive/inflection zeros. This is instantaneous curvature, not a dynamical Lyapunov spectrum. At equilibrium r=1 every curvature is positive; near R the attractive force tends to zero with negative slope. Thus connectivity and stored energy alone cannot identify stable resonant modes.

Prediction with independently calibrated force slope: choose a mean-zero step displacement across one bond j, and internal displacement v_j=f'(r_j), all others zero; normalize whole perturbation to unit Euclidean norm. Its curvature is h V''(r_j)/[ (j+1)(N-j-1)/N + f'(r_j)^2 ], for zero-based j. For paired cold releases displaced by ±epsilon along this direction, the infinitesimal response satisfies delta q''=-Hess U(q(t)) delta q, delta qdot(0)=0. The squared separation normalized by (2epsilon)^2 is 1 + g t² + O(t⁴) in the infinitesimal limit, g = minus this curvature. Time reversal of the base cold trajectory gives the even expansion locally, away from cutoff and zero separation. Finite epsilon introduces O(epsilon²) errors; finite integration adds numerical errors. Positive g indicates initial amplification, not persistent exponential growth, and cannot predict final cluster formation or spectral lines. Independent measurement: force slope, bond lengths, internal equilibrium shift, and imaging of paired trajectories; compare with relaxed cluster, whose same perturbation initially contracts. This is not a count of actual observed frequencies and not a proof that there is no possible transient coherence.

## Executed certificate

160 velocity-Verlet trajectories (40 configurations, two paired preparations at each of two step/amplitude resolutions), four time samples each. Controls and sizes in code. Conservation residuals sampled only, per-bond energy 5.535223932943851e-7, total external momentum 1.4183099139586375e-14. Maximum two-resolution squared-separation discrepancy 0.000008414620830343722. Maximum extrapolated initial curvature discrepancy 0.00011496807940059028. Final assertions passed. Initial extrapolation at .02,.04 failed the 2e-4 threshold: first equilibrium case prediction -14.525041606810829 versus -14.521724244604636; reduced early measurement times to .005,.01, retained threshold. Random controls are single seeded preparations, not ensemble statistics. Actual instantaneous Hessian eigenvalues not independently diagonalized; inertia follows exact congruence. No rigorous numerical error enclosure, long-time stability, arithmetic spectrum, laboratory or independent audit. No CI claim. Finite nonlinear cold-release experiment only. Investigator-selected material and profiles; normalized comparison uses paired model preparations, not spontaneous physical observations.

Reproduce with Node.js:
~~~javascript
function experiment(){
 const R=1.8,k=1,c=.7,eps=1e-5,ts=[.005,.01,.1,.5],rows=[];let seed=721204;
 const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const primitive=(r,p)=>[1,-(2*R+1),R*R+2*R,-R*R].reduce((s,a,i)=>{let n=4-i-p;return s+a*(n===0?Math.log(r):r**n/n)},0);
 const make=(p,cc)=>{const depth=primitive(R,p)-primitive(1,p);return r=>{
 if(r<=0)throw Error("crossing");if(r>=R)return [0,0,0,0,0];
 const d=(r-1)*(R-r)**2/r**p/depth;
 const dd=((R-r)**2-2*(r-1)*(R-r)-p*(r-1)*(R-r)**2/r)/r**p/depth;
 return [(primitive(r,p)-primitive(R,p))/depth,d,dd,cc*(R-r)**3,-3*cc*(R-r)**2]}};
 const dot=(a,b)=>a.reduce((s,z,i)=>s+z*b[i],0);
 function run(q0,mat,h,dt){
  let n=h.length+1,x=q0.slice(),v=x.map(()=>0),a=v.slice(),maxE=0,maxP=0,frames=[];
  function force(){a.fill(0);let U=0;for(let j=0;j<n-1;j++){
   let r=x[j+1]-x[j], [V,d,dd,f,b]=mat(r),z=x[n+j]-f,D=h[j]*d-k*z*b;
   a[j]+=D;a[j+1]-=D;a[n+j]=-k*z;U+=h[j]*V+.5*k*z*z}
   return U;}
  let U=force(),E=U,steps=Math.round(ts.at(-1)/dt),ti=0;
  for(let i=0;i<=steps;i++){
   if(i===Math.round(ts[ti]/dt)){
    maxE=Math.max(maxE,Math.abs(U+.5*dot(v,v)-E)/(n-1));maxP=Math.max(maxP,Math.abs(v.slice(0,n).reduce((s,z)=>s+z,0)));
    frames.push(x.slice());ti++;
   }
   if(i===steps)break;
   for(let j=0;j<x.length;j++){v[j]+=.5*dt*a[j];x[j]+=dt*v[j]}
   U=force();for(let j=0;j<x.length;j++)v[j]+=.5*dt*a[j];
  }
  return {frames,maxE,maxP};
 }
 let maxE=0,maxP=0,maxRef=0,maxPred=0,tests=0;
 for(let n of [12,24])for(let profile of ["equilibrium","stretched","mixed","random"]){
  let gaps=Array.from({length:n-1},(_,i)=>profile==="equilibrium"?1:profile==="stretched"?1.65:profile==="mixed"?(i%2?1.12:1.65):1.06+.65*rnd());
  let disorder=gaps.map(()=>.75+.5*rnd());
  for(let [model,p,cc,h] of [["native",3,c,gaps.map(()=>1)],["bare",3,0,gaps.map(()=>1)],["power2",2,c,gaps.map(()=>1)],["power4",4,c,gaps.map(()=>1)],["random-depth",3,c,disorder]]){
   let mat=make(p,cc),j0=gaps.reduce((j,r,i)=>mat(r)[2]*h[i]<mat(gaps[j])[2]*h[j]?i:j,0);
   let x=[0];for(let r of gaps)x.push(x.at(-1)+r);let mean=x.reduce((s,z)=>s+z,0)/n;x=x.map(z=>z-mean);let q=x.concat(gaps.map(r=>mat(r)[3]));
   let u=x.map((_,i)=>(i>j0?1:0)-(n-j0-1)/n).concat(gaps.map((r,i)=>i===j0?mat(r)[4]:0));
   let norm=Math.sqrt(dot(u,u));u=u.map(z=>z/norm);
   let pred=-h[j0]*mat(gaps[j0])[2]/norm**2;
   let negative=gaps.filter((r,i)=>h[i]*mat(r)[2]<0).length;
   const measure=(dt,ep)=>{
    const a=run(q.map((z,i)=>z+ep*u[i]),mat,h,dt),b=run(q.map((z,i)=>z-ep*u[i]),mat,h,dt);
    maxE=Math.max(maxE,a.maxE,b.maxE);maxP=Math.max(maxP,a.maxP,b.maxP);tests+=2;
    return a.frames.map((v,j)=>{let d=v.map((z,i)=>(z-b.frames[j][i])/(2*ep));return dot(d,d)});
   };
   let A=measure(.0005,eps),B=measure(.00025,eps/2);
   let g1=(B[0]-1)/ts[0]**2,g2=(B[1]-1)/ts[1]**2, extrap=(4*g1-g2)/3;
   maxPred=Math.max(maxPred,Math.abs(extrap-pred));maxRef=Math.max(maxRef,...A.map((z,j)=>Math.abs(z-B[j])));
   if(Math.abs(extrap-pred)>2e-4 || (Math.abs(pred)>1e-4 && Math.sign(B[0]-1)!==Math.sign(pred)))throw Error(JSON.stringify({n,profile,model,pred,extrap,A,B}));
   rows.push({n,profile,model,j0,gap:gaps[j0],negative,pred,extrap,coarse:A,fine:B});
  }
 }
 if(maxE>1e-5||maxP>1e-9||maxRef>1e-5)throw Error(JSON.stringify({maxE,maxP,maxRef,maxPred}));
 return {seed:721204,ts,tests,maxE,maxP,maxRef,maxPred,rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Executed output:
~~~json
{
  "seed": 721204,
  "ts": [
    0.005,
    0.01,
    0.1,
    0.5
  ],
  "tests": 160,
  "maxE": 5.535223932943851e-7,
  "maxP": 1.4183099139586375e-14,
  "maxRef": 0.000008414620830343722,
  "maxPred": 0.00011496807940059028,
  "rows": [
    {
      "n": 12,
      "profile": "equilibrium",
      "model": "native",
      "j0": 0,
      "gap": 1,
      "negative": 0,
      "pred": -14.525041606810829,
      "extrap": -14.525025476738543,
      "coarse": [
        0.9996371126951266,
        0.9985513180879709,
        0.8881826060191927,
        0.6786284578550548
      ],
      "fine": [
        0.9996371132774555,
        0.99855132008231,
        0.8881826884163334,
        0.6786283659218033
      ]
    },
    {
      "n": 12,
      "profile": "equilibrium",
      "model": "bare",
      "j0": 0,
      "gap": 1,
      "negative": 0,
      "pred": -43.147338576862026,
      "extrap": -43.14732142461586,
      "coarse": [
        0.9989220255072488,
        0.9956966209983977,
        0.668423268789692,
        0.441315742891955
      ],
      "fine": [
        0.9989220268757096,
        0.9956966264387389,
        0.6684235181388491,
        0.4413154644589588
      ]
    },
    {
      "n": 12,
      "profile": "equilibrium",
      "model": "power2",
      "j0": 0,
      "gap": 1,
      "negative": 0,
      "pred": -11.487077556217878,
      "extrap": -11.48707812062999,
      "coarse": [
        0.9997129723519474,
        0.9988536835428145,
        0.9066086875221021,
        0.6793287335073289
      ],
      "fine": [
        0.9997129725624463,
        0.9988536844353296,
        0.9066087489211021,
        0.6793287245548169
      ]
    },
    {
      "n": 12,
      "profile": "equilibrium",
      "model": "power4",
      "j0": 0,
      "gap": 1,
      "negative": 0,
      "pred": -18.118823162237675,
      "extrap": -18.11882305534085,
      "coarse": [
        0.9995474008599852,
        0.9981940633611447,
        0.8692196055389768,
        0.681891912157919
      ],
      "fine": [
        0.9995474011998948,
        0.9981940661149195,
        0.8692197057136652,
        0.6818918834298124
      ]
    },
    {
      "n": 12,
      "profile": "equilibrium",
      "model": "random-depth",
      "j0": 3,
      "gap": 1,
      "negative": 0,
      "pred": -6.71586075014985,
      "extrap": -6.71586576110661,
      "coarse": [
        0.9998321871421322,
        0.9993297560743429,
        0.9446079011418098,
        0.5995699785074833
      ],
      "fine": [
        0.9998321873091889,
        0.9993297566753541,
        0.9446079324715506,
        0.5995699443508686
      ]
    },
    {
      "n": 12,
      "profile": "stretched",
      "model": "native",
      "j0": 0,
      "gap": 1.65,
      "negative": 11,
      "pred": 2.980692587705198,
      "extrap": 2.9807266927280494,
      "coarse": [
        1.0000745211018685,
        1.0002981268456472,
        1.0303925478876381,
        2.23074634423113
      ],
      "fine": [
        1.0000745215613052,
        1.0002981269730642,
        1.0303925524415172,
        2.230746595967017
      ]
    },
    {
      "n": 12,
      "profile": "stretched",
      "model": "bare",
      "j0": 0,
      "gap": 1.65,
      "negative": 11,
      "pred": 2.9879521322455678,
      "extrap": 2.9879748019519723,
      "coarse": [
        1.0000747022014718,
        1.000298852837137,
        1.03046663150121,
        2.234014465497696
      ],
      "fine": [
        1.0000747028470092,
        1.000298853111561,
        1.0304666330893821,
        2.2340147148726426
      ]
    },
    {
      "n": 12,
      "profile": "stretched",
      "model": "power2",
      "j0": 0,
      "gap": 1.65,
      "negative": 11,
      "pred": 3.716333256795815,
      "extrap": 3.7163425127991387,
      "coarse": [
        1.0000929140696826,
        1.0003717228281541,
        1.0380707795577548,
        2.732815451794212
      ],
      "fine": [
        1.0000929141584818,
        1.0003717237818688,
        1.038070783061012,
        2.732815925811964
      ]
    },
    {
      "n": 12,
      "profile": "stretched",
      "model": "power4",
      "j0": 0,
      "gap": 1.65,
      "negative": 11,
      "pred": 2.3537635466042732,
      "extrap": 2.3537806841981515,
      "coarse": [
        1.0000588467148286,
        1.0002354130735969,
        1.0239038183581004,
        1.874963553614296
      ],
      "fine": [
        1.000058846741848,
        1.00023541366431,
        1.0239038239143774,
        1.8749636808893781
      ]
    },
    {
      "n": 12,
      "profile": "stretched",
      "model": "random-depth",
      "j0": 10,
      "gap": 1.65,
      "negative": 11,
      "pred": 3.651953603966665,
      "extrap": 3.6519519440614268,
      "coarse": [
        1.0000913043172903,
        1.000365283566676,
        1.0374166930658473,
        2.7120357862263353
      ],
      "fine": [
        1.0000913043674815,
        1.0003652842964856,
        1.0374166997617107,
        2.7120362985272948
      ]
    },
    {
      "n": 12,
      "profile": "mixed",
      "model": "native",
      "j0": 0,
      "gap": 1.65,
      "negative": 6,
      "pred": 2.980692587705198,
      "extrap": 2.9806961509322902,
      "coarse": [
        1.0000745183568653,
        1.0002980881266252,
        1.0299859027823033,
        1.7631681664424155
      ],
      "fine": [
        1.0000745185769002,
        1.0002980883851238,
        1.0299858995619318,
        1.7631682534449074
      ]
    },
    {
      "n": 12,
      "profile": "mixed",
      "model": "bare",
      "j0": 0,
      "gap": 1.65,
      "negative": 6,
      "pred": 2.9879521322455678,
      "extrap": 2.9879603534917663,
      "coarse": [
        1.0000747000212422,
        1.0002988142476548,
        1.0300585021525734,
        1.759418032400419
      ],
      "fine": [
        1.0000747001410637,
        1.0002988141509717,
        1.0300584948292542,
        1.7594180933239045
      ]
    },
    {
      "n": 12,
      "profile": "mixed",
      "model": "power2",
      "j0": 0,
      "gap": 1.65,
      "negative": 6,
      "pred": 3.716333256795815,
      "extrap": 3.716334632426488,
      "coarse": [
        1.0000929115027564,
        1.0003716870246535,
        1.037690582719719,
        2.1043940541829187
      ],
      "fine": [
        1.000092911715082,
        1.0003716870515853,
        1.0376905819878026,
        2.104394186358984
      ]
    },
    {
      "n": 12,
      "profile": "mixed",
      "model": "power4",
      "j0": 0,
      "gap": 1.65,
      "negative": 6,
      "pred": 2.3537635466042732,
      "extrap": 2.3537615099870437,
      "coarse": [
        1.0000588437763096,
        1.000235372735775,
        1.0234947081707328,
        1.5343968868717104
      ],
      "fine": [
        1.0000588438805207,
        1.0002353736353349,
        1.0234947037975457,
        1.5343969420112302
      ]
    },
    {
      "n": 12,
      "profile": "mixed",
      "model": "random-depth",
      "j0": 0,
      "gap": 1.65,
      "negative": 6,
      "pred": 3.574951416428487,
      "extrap": 3.574961708414648,
      "coarse": [
        1.0000893764855805,
        1.0003575363030608,
        1.0361452199396026,
        1.9957644754586166
      ],
      "fine": [
        1.0000893765280454,
        1.0003575359362022,
        1.0361452170255459,
        1.9957645755034665
      ]
    },
    {
      "n": 12,
      "profile": "random",
      "model": "native",
      "j0": 6,
      "gap": 1.3446980386879295,
      "negative": 9,
      "pred": 2.176541872571099,
      "extrap": 2.176539750631997,
      "coarse": [
        1.0000544198307089,
        1.000217753718715,
        1.0227818575696406,
        2.291179814137569
      ],
      "fine": [
        1.0000544197253145,
        1.0002177536798424,
        1.0227818627337462,
        2.2911797051351983
      ]
    },
    {
      "n": 12,
      "profile": "random",
      "model": "bare",
      "j0": 6,
      "gap": 1.3446980386879295,
      "negative": 9,
      "pred": 2.31796384896018,
      "extrap": 2.317964073494938,
      "coarse": [
        1.0000579556637994,
        1.0002319020488302,
        1.024260631782345,
        2.3828689063455917
      ],
      "fine": [
        1.0000579557193314,
        1.0002319022872543,
        1.024260636779131,
        2.382868746731047
      ]
    },
    {
      "n": 12,
      "profile": "random",
      "model": "power2",
      "j0": 8,
      "gap": 1.4368037772504614,
      "negative": 8,
      "pred": 2.7023286658839454,
      "extrap": 2.702333812587554,
      "coarse": [
        1.0000675652011497,
        1.0002703445243566,
        1.0281532115730636,
        2.284063934677583
      ],
      "fine": [
        1.0000675653045945,
        1.0002703447297359,
        1.0281532176687207,
        2.284063666642297
      ]
    },
    {
      "n": 12,
      "profile": "random",
      "model": "power4",
      "j0": 5,
      "gap": 1.3179233903088607,
      "negative": 10,
      "pred": 2.354500772358001,
      "extrap": 2.3544995339682315,
      "coarse": [
        1.000058869905231,
        1.0002355692854261,
        1.0247653841519193,
        1.8130426983135801
      ],
      "fine": [
        1.0000588699506452,
        1.0002355693501326,
        1.0247653901168081,
        1.8130385934068731
      ]
    },
    {
      "n": 12,
      "profile": "random",
      "model": "random-depth",
      "j0": 10,
      "gap": 1.3374164026603104,
      "negative": 9,
      "pred": 7.423785956399201,
      "extrap": 7.423791214039206,
      "coarse": [
        1.0001856193026997,
        1.0007427746466564,
        1.0782603719673645,
        3.0114939465917003
      ],
      "fine": [
        1.0001856195300936,
        1.000742775117285,
        1.0782603886649154,
        3.01148553197087
      ]
    },
    {
      "n": 24,
      "profile": "equilibrium",
      "model": "native",
      "j0": 0,
      "gap": 1,
      "negative": 0,
      "pred": -14.306132943972377,
      "extrap": -14.306102298996166,
      "coarse": [
        0.99964258175683,
        0.9985731515108502,
        0.8898678196718744,
        0.6834718879047809
      ],
      "fine": [
        0.9996425826687318,
        0.9985731533894084,
        0.88986790054603,
        0.6834717959509032
      ]
    },
    {
      "n": 24,
      "profile": "equilibrium",
      "model": "bare",
      "j0": 0,
      "gap": 1,
      "negative": 0,
      "pred": -41.27136733438969,
      "extrap": -41.27137324557051,
      "coarse": [
        0.9989688939942243,
        0.995883724584574,
        0.6828396485800813,
        0.4656063607221447
      ],
      "fine": [
        0.9989688948507222,
        0.9958837295852256,
        0.6828398884105984,
        0.4656060965137237
      ]
    },
    {
      "n": 24,
      "profile": "equilibrium",
      "model": "power2",
      "j0": 0,
      "gap": 1,
      "negative": 0,
      "pred": -11.313954417859767,
      "extrap": -11.31393742669721,
      "coarse": [
        0.9997172981401952,
        0.99887095972627,
        0.9080161993036153,
        0.6841616095153306
      ],
      "fine": [
        0.9997172987586824,
        0.998870961366928,
        0.9080162583629576,
        0.6841616014871649
      ]
    },
    {
      "n": 24,
      "profile": "equilibrium",
      "model": "power4",
      "j0": 0,
      "gap": 1,
      "negative": 0,
      "pred": -17.845752181925167,
      "extrap": -17.845723774171002,
      "coarse": [
        0.9995542217381307,
        0.9982212808885365,
        0.8711906131737664,
        0.6866861574788997
      ],
      "fine": [
        0.9995542229524932,
        0.9982212843721423,
        0.8711907128651574,
        0.6866861295917787
      ]
    },
    {
      "n": 24,
      "profile": "equilibrium",
      "model": "random-depth",
      "j0": 11,
      "gap": 1,
      "negative": 0,
      "pred": -3.8675079784080255,
      "extrap": -3.867496245214541,
      "coarse": [
        0.9999033608260813,
        0.9996140261003947,
        0.9681056496410738,
        0.7620703077185963
      ],
      "fine": [
        0.9999033611117484,
        0.9996140266615384,
        0.9681056674538803,
        0.7620703025363297
      ]
    },
    {
      "n": 24,
      "profile": "stretched",
      "model": "native",
      "j0": 0,
      "gap": 1.65,
      "negative": 23,
      "pred": 2.8513984653274966,
      "extrap": 2.8514354157590147,
      "coarse": [
        1.0000712881783653,
        1.0002851952277447,
        1.0290742001329098,
        2.177360000293131
      ],
      "fine": [
        1.0000712891148398,
        1.0002851952127088,
        1.0290742021816355,
        2.1773602305496946
      ]
    },
    {
      "n": 24,
      "profile": "stretched",
      "model": "bare",
      "j0": 0,
      "gap": 1.65,
      "negative": 23,
      "pred": 2.8580411699740162,
      "extrap": 2.8580994443442678,
      "coarse": [
        1.0000714555142527,
        1.0002858609752676,
        1.0291420018257509,
        2.1803616729854562
      ],
      "fine": [
        1.0000714555048018,
        1.0002858582435257,
        1.0291420034996148,
        2.180361886457044
      ]
    },
    {
      "n": 24,
      "profile": "stretched",
      "model": "power2",
      "j0": 0,
      "gap": 1.65,
      "negative": 23,
      "pred": 3.555129096097575,
      "extrap": 3.555095105720607,
      "coarse": [
        1.0000888837031248,
        1.000355598422777,
        1.0364193729207327,
        2.6576507534366343
      ],
      "fine": [
        1.0000888829177015,
        1.0003555981515075,
        1.0364193780960604,
        2.657651197532086
      ]
    },
    {
      "n": 24,
      "profile": "stretched",
      "model": "power4",
      "j0": 0,
      "gap": 1.65,
      "negative": 23,
      "pred": 2.251663855647171,
      "extrap": 2.2515488875677705,
      "coarse": [
        1.000056293549852,
        1.000225200707647,
        1.0228669377587591,
        1.8370100740766135
      ],
      "fine": [
        1.000056291420202,
        1.000225198056962,
        1.0228669426828483,
        1.8370102204659706
      ]
    },
    {
      "n": 24,
      "profile": "stretched",
      "model": "random-depth",
      "j0": 3,
      "gap": 1.65,
      "negative": 23,
      "pred": 1.0254520367976931,
      "extrap": 1.0254018228753974,
      "coarse": [
        1.0000256373318335,
        1.0001025685639213,
        1.0104960158649499,
        1.468929664764072
      ],
      "fine": [
        1.0000256368252654,
        1.000102568657383,
        1.0104960177445352,
        1.4689298061761848
      ]
    },
    {
      "n": 24,
      "profile": "mixed",
      "model": "native",
      "j0": 0,
      "gap": 1.65,
      "negative": 12,
      "pred": 2.8513984653274966,
      "extrap": 2.851334149482169,
      "coarse": [
        1.0000712856220273,
        1.000285157525552,
        1.0286851975584306,
        1.7300640623832764
      ],
      "fine": [
        1.0000712848063462,
        1.0002851566566948,
        1.0286851979769056,
        1.7300641494733429
      ]
    },
    {
      "n": 24,
      "profile": "mixed",
      "model": "bare",
      "j0": 0,
      "gap": 1.65,
      "negative": 12,
      "pred": 2.8580411699740162,
      "extrap": 2.8579601534447128,
      "coarse": [
        1.0000714522856016,
        1.0002858225308295,
        1.0287516112273132,
        1.7263998556515145
      ],
      "fine": [
        1.000071450484177,
        1.0002858197007987,
        1.028751607872399,
        1.7263999252605706
      ]
    },
    {
      "n": 24,
      "profile": "mixed",
      "model": "power2",
      "j0": 0,
      "gap": 1.65,
      "negative": 12,
      "pred": 3.555129096097575,
      "extrap": 3.555023104659938,
      "coarse": [
        1.0000888815248754,
        1.0003555650224014,
        1.0360556692405944,
        2.056488516597694
      ],
      "fine": [
        1.0000888793347038,
        1.000355562423863,
        1.0360556676554824,
        2.0564886211760776
      ]
    },
    {
      "n": 24,
      "profile": "mixed",
      "model": "power4",
      "j0": 0,
      "gap": 1.65,
      "negative": 12,
      "pred": 2.251663855647171,
      "extrap": 2.251650359162601,
      "coarse": [
        1.0000562913857776,
        1.0002251622605767,
        1.0224755716256209,
        1.511216241053623
      ],
      "fine": [
        1.0000562912044613,
        1.0002251641636315,
        1.0224755719565781,
        1.511216283020042
      ]
    },
    {
      "n": 24,
      "profile": "mixed",
      "model": "random-depth",
      "j0": 4,
      "gap": 1.65,
      "negative": 12,
      "pred": 0.8558065655704212,
      "extrap": 0.85581469481714,
      "coarse": [
        1.0000213945825072,
        1.000085577023967,
        1.0085154937135934,
        1.1414110970954559
      ],
      "fine": [
        1.0000213951468855,
        1.0000855779417226,
        1.0085154914099743,
        1.1414110569963924
      ]
    },
    {
      "n": 24,
      "profile": "random",
      "model": "native",
      "j0": 8,
      "gap": 1.3721034331037663,
      "negative": 19,
      "pred": 1.178223636934842,
      "extrap": 1.1782018840600372,
      "coarse": [
        1.0000294587304999,
        1.0001178755877325,
        1.0123257161295443,
        1.7559513498341397
      ],
      "fine": [
        1.0000294585053238,
        1.0001178755199622,
        1.012325719197929,
        1.7559515534144152
      ]
    },
    {
      "n": 24,
      "profile": "random",
      "model": "bare",
      "j0": 8,
      "gap": 1.3721034331037663,
      "negative": 19,
      "pred": 1.2091906275163988,
      "extrap": 1.2091769709680438,
      "coarse": [
        1.0000302333097284,
        1.0001209740201882,
        1.012650200058405,
        1.7863946369731591
      ],
      "fine": [
        1.0000302329001391,
        1.000120973310936,
        1.012650202686816,
        1.7863948527828906
      ]
    },
    {
      "n": 24,
      "profile": "random",
      "model": "power2",
      "j0": 3,
      "gap": 1.396561990203336,
      "negative": 18,
      "pred": 1.8132061383131206,
      "extrap": 1.8131952258726436,
      "coarse": [
        1.0000453345067994,
        1.0001813938833857,
        1.0188819958583926,
        1.8870567726126075
      ],
      "fine": [
        1.0000453345222726,
        1.0001813937886002,
        1.0188819981097408,
        1.8870557065578741
      ]
    },
    {
      "n": 24,
      "profile": "random",
      "model": "power4",
      "j0": 1,
      "gap": 1.3135701812477782,
      "negative": 20,
      "pred": 3.664218122043599,
      "extrap": 3.664229682964019,
      "coarse": [
        1.000091616895254,
        1.000366605028265,
        1.0385029818320517,
        0.7966485459980086
      ],
      "fine": [
        1.0000916170683094,
        1.0003666041880612,
        1.0385029903646719,
        0.7966493852322045
      ]
    },
    {
      "n": 24,
      "profile": "random",
      "model": "random-depth",
      "j0": 15,
      "gap": 1.3836457305029035,
      "negative": 19,
      "pred": 1.48020908323766,
      "extrap": 1.4801792704714305,
      "coarse": [
        1.000037009892889,
        1.0001481019621898,
        1.0156357028886038,
        1.2227557367551973
      ],
      "fine": [
        1.0000370096985292,
        1.000148101395325,
        1.0156357060592975,
        1.2227538482612186
      ]
    }
  ]
}
~~~

Manager handoff: M70's contact counts and relaxed branch frequencies cannot be treated as spectra of transient connected components. Measure instantaneous force curvature and paired response separately before interpreting any transient peak. Scoped discriminator supports assembly programme, does not establish or decisively falsify RH as a fundamental law. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for analytic inertia and short-time prediction, simulation finite only. Previous evidence, assignments and schedules unchanged. P1/G1 OPEN. No user notification. RESUME: await new manager-specific assignment; do not repeat M70 or X72.
