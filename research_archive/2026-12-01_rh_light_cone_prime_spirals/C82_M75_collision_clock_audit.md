# C82 — M75 independent billiard derivative and physical-time sampling audit (2026-12-04)

Physical hypothesis: multiplicative stretching under autonomous, conservative elastic collisions might create a logarithmic physical clock. Audit M75 and measure a separate observable: the difference between collision-triggered and physical-time-triggered observations of flight segments.

Preflight: root AGENTS, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, unrelated Cathedral CI 47429092842 PASS (not this certificate), BOARD M75, OBLIGATIONS and C81 read. Historical auxiliary search incomplete. Follow M75 explicit assignment; no capture sweep, unrelated queue, physical gates or schedules changed. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN.

Exact audit: for finite stationary invariant collision probability mu, positive integrable flight roof L, Birkhoff gives S_n/n -> E_mu[L|I] a.e. If the conditional expectation vanished on an invariant positive-measure set B, then integral_B L=0, contradicting L>0 a.e. Thus clock time is asymptotically linear on almost every orbit, even when tangent growth is exponential. Physical units R/v. This argument excludes neither exceptional trajectories nor nonstationary escaping sectors nor transient logarithmic dwell. The map derivative follows by differentiating the boundary intersection and projecting onto the next normal: dL=-n'·(dq+L du)/c'; ds'=t'·(dq+L du)-(p'/c') n'·(dq+L du), dp'=t'·du-k' c' ds'. Generating chord length implies canonical area preservation. The extra observable follows from the suspension measure dmu dt/E_mu[L], 0<=t<L: the measured full flight duration at a uniformly sampled physical time has law L dmu/E[L], hence its mean E[L²]/E[L]. In the unit circle uniform collision p gives L=2 sqrt(1-p²), event mean pi/2 and time-weighted mean 16/(3pi); in nonergodic circle these are stationary ensemble means, not single-trajectory means. This is standard length-biased sampling, not a new fundamental law. Distinguish actual dwell from a selected observation measure.

Executed independent signed-distance bisection to intersect the capsule boundary, rather than M75's explicit candidate intersections; finite-difference check at two perturbation sizes off curvature joins; reverse-map and determinant checks; 256 trajectories, 524288 collisions; independent iid empirical flight and finite-mean Pareto controls; pooled time sampling of flight segments, not per-trajectory equal sampling. No prime or zeta data in model. Numerical receipt below; all assertions succeeded. Model, sizes, seed, thresholds and sampling chosen by investigator. Grazing and joins excluded in finite-difference checks; no rigorous shadowing of chaotic paths. Circle sampling fluctuation remains, no claim of numerical asymptotic proof. No wave or quantum spectrum, laboratory data or independent CI replay. Generic power-law comparison is timing only, not conservative dynamics. Manager handoff: M75 derivative, positivity proof and clock obstruction supported; distinguish sampling bias from dynamics. Advance to autonomous nonstationary conservative geometry as M75 directs; do not repeat stationary billiard sweep. No substantial fundamental discovery or decisive broad falsification.

Reproduction (Node.js; JS executed in tool session, not CI):
~~~javascript
function experiment(){
 let seed=821204;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const pi=Math.PI,dot=(a,b)=>a[0]*b[0]+a[1]*b[1],add=(a,b,k=1)=>[a[0]+k*b[0],a[1]+k*b[1]],scale=(a,k)=>a.map(x=>x*k),tangent=n=>[-n[1],n[0]],mod=(x,p)=>((x%p)+p)%p;
 function geom(a,s){let P=2*pi+4*a;s=mod(s,P);if(s<pi){let h=s-pi/2,n=[Math.cos(h),Math.sin(h)];return {q:add([a,0],n),n,k:1}}if(s<pi+2*a)return {q:[a-(s-pi),1],n:[0,1],k:0};if(s<2*pi+2*a){let h=s-2*a-pi/2,n=[Math.cos(h),Math.sin(h)];return {q:add([-a,0],n),n,k:1}}return {q:[-a+s-(2*pi+2*a),-1],n:[0,-1],k:0}}
 function ray(a,s,p){let {q,n,k}=geom(a,s),t=tangent(n),c=Math.sqrt(1-p*p),u=add(scale(t,p),n,-c),P=2*pi+4*a;
  // Independent intersection: signed squared distance to horizontal segment, convex 1D root.
  let lo=0,hi=2*a+2.00001;for(let j=0;j<49;j++){let l=(lo+hi)/2,x=q[0]+l*u[0],y=q[1]+l*u[1],dx=x-Math.max(-a,Math.min(a,x));if(dx*dx+y*y<1)lo=l;else hi=l}
  let L=(lo+hi)/2,Q=add(q,u,L),cx=Math.max(-a,Math.min(a,Q[0])),N=[Q[0]-cx,Q[1]],norm=Math.hypot(...N);N=scale(N,1/norm);let h=Math.atan2(N[1],N[0]),S,K;
  if(Q[0]>a){S=h+pi/2;K=1}else if(Q[0]<-a){S=mod(h+pi/2,2*pi)+2*a;K=1}else if(Q[1]>0){S=pi+a-Q[0];K=0}else{S=2*pi+3*a+Q[0];K=0}
  S=mod(S,P);let T=tangent(N),p2=dot(u,T),c2=dot(u,N);if(!(L>0&&c2>0&&Math.abs(p2)<1))throw Error("grazing");
  function d(dq,du){let w=add(dq,du,L),ds=dot(T,w)-p2/c2*dot(N,w);return [ds,dot(T,du)-K*c2*ds]}
  return {s:S,p:p2,L,c2,A:d(t,add(scale(n,-k*p),t,-k*c)),B:d([0,0],add(t,n,p/c)),norm}
 }
 let rows=[],maxFD=0,maxFine=0,maxDet=0,maxRev=0,maxBoundary=0,fdCount=0;
 for(let a of [0,.35,1,2]){let P=2*pi+4*a,truth=pi*(pi+4*a)/P,wrap=x=>mod(x+P/2,P)-P/2,near=s=>Math.min(...[0,pi,pi+2*a,2*pi+2*a,P].map(v=>Math.abs(s-v)));
  for(let i=0;i<400;i++){let s=rng()*P,p=(2*rng()-1)*.94,z=ray(a,s,p);if(z.c2<.15||near(s)<.03||near(z.s)<.03)continue;fdCount++;let det=z.A[0]*z.B[1]-z.A[1]*z.B[0];maxDet=Math.max(maxDet,Math.abs(det-1));let rev=ray(a,z.s,-z.p);maxRev=Math.max(maxRev,Math.abs(wrap(rev.s-s)),Math.abs(rev.p+p));
   for(let h of [1e-4,1e-5])for(let j=0;j<2;j++){let plus=ray(a,s+(j===0?h:0),p+(j===1?h:0)),minus=ray(a,s-(j===0?h:0),p-(j===1?h:0)),d=[wrap(plus.s-minus.s)/(2*h),(plus.p-minus.p)/(2*h)],pred=j===0?z.A:z.B,e=Math.max(...d.map((x,k)=>Math.abs(x-pred[k])/(1+Math.abs(pred[k]))));if(h===1e-4)maxFD=Math.max(maxFD,e);else maxFine=Math.max(maxFine,e)}
  }
  let M=64,N=2048,all=[],clock=[0,0,0],g=[],bias=[],total=0,sq=0;
  for(let i=0;i<M;i++){let s=rng()*P,p=2*rng()-1,S=0,G=0,w=[1,0],ls=[];for(let j=1;j<=N;j++){let z=ray(a,s,p);maxBoundary=Math.max(maxBoundary,Math.abs(z.norm-1));s=z.s;p=z.p;S+=z.L;ls.push(z.L);total+=z.L;sq+=z.L*z.L;let x=add(scale(z.A,w[0]),z.B,w[1]),v=Math.hypot(...x);G+=Math.log(v);w=scale(x,1/v);if(j===N/4)clock[0]+=S/j/M;if(j===N/2)clock[1]+=S/j/M;if(j===N)clock[2]+=S/j/M}
   g.push(G/N);all.push(...ls);bias.push({ls,S});
  }
  // Independent physical-time sample of the stationary pooled flight segments.
  let cum=[],sum=0;for(let x of all){sum+=x;cum.push(sum)}
  let timeMean=0,iid=0,power=0,Q=50000;for(let j=0;j<Q;j++){let x=rng()*sum,l=0,r=cum.length-1;while(l<r){let m=(l+r)>>1;if(cum[m]>x)r=m;else l=m+1}timeMean+=all[l]/Q;iid+=all[Math.floor(rng()*all.length)]/Q;power+=truth/2/Math.sqrt(1-rng())/Q}
  g.sort((a,b)=>a-b);let row={a,M,N,clock,truth,medianStretch:g[M/2],eventMean:total/all.length,physicalTimeMean:timeMean,physicalTimePrediction:sq/total,iid,power,physicalTimeBias:timeMean/(total/all.length)};rows.push(row)
 }
 if(fdCount<1000||maxFine>2e-5||maxDet>1e-7||maxRev>1e-7||maxBoundary>1e-9||rows.some(r=>Math.abs(r.eventMean/r.truth-1)>.08||Math.abs(r.physicalTimeMean/r.physicalTimePrediction-1)>.025)||rows[0].medianStretch>1e-5||rows.slice(1).some(r=>r.medianStretch<.1))throw Error(JSON.stringify({fdCount,maxFD,maxFine,maxDet,maxRev,maxBoundary,rows}));
 return {seed:821204,fdCount,maxFD,maxFine,maxDet,maxRev,maxBoundary,rows}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Executed receipt:
~~~json
{
  "seed": 821204,
  "fdCount": 1530,
  "maxFD": 0.000044224365445962204,
  "maxFine": 4.421661392727168e-7,
  "maxDet": 2.842170943040401e-14,
  "maxRev": 1.7763568394002505e-14,
  "maxBoundary": 5.662137425588298e-15,
  "rows": [
    {
      "a": 0,
      "M": 64,
      "N": 2048,
      "clock": [
        1.612016126625521,
        1.6120161266255015,
        1.6120161266254867
      ],
      "truth": 1.5707963267948966,
      "medianStretch": 1.0134579807307599e-13,
      "eventMean": 1.6120161266245407,
      "physicalTimeMean": 1.7481687176072795,
      "physicalTimePrediction": 1.7456987851162187,
      "iid": 1.6161953130377937,
      "power": 1.5462023630202297,
      "physicalTimeBias": 1.0844610601184455
    },
    {
      "a": 0.35,
      "M": 64,
      "N": 2048,
      "clock": [
        1.8405497147446575,
        1.8563518553127138,
        1.8583044428843993
      ],
      "truth": 1.857020694630706,
      "medianStretch": 0.8383813029115933,
      "eventMean": 1.8583044428843807,
      "physicalTimeMean": 2.031237941566713,
      "physicalTimePrediction": 2.030994814627888,
      "iid": 1.8596128671766794,
      "power": 1.8440775097649538,
      "physicalTimeBias": 1.093059831689318
    },
    {
      "a": 1,
      "M": 64,
      "N": 2048,
      "clock": [
        2.1694601949363226,
        2.16698051478225,
        2.171000252589236
      ],
      "truth": 2.181811797146554,
      "medianStretch": 0.9447607143229295,
      "eventMean": 2.1710002525892436,
      "physicalTimeMean": 2.4742088015579258,
      "physicalTimePrediction": 2.475671477540291,
      "iid": 2.1730516289891884,
      "power": 2.1554830387466573,
      "physicalTimeBias": 1.1396630648048338
    },
    {
      "a": 2,
      "M": 64,
      "N": 2048,
      "clock": [
        2.458165548959959,
        2.4671960153673718,
        2.46385931783054
      ],
      "truth": 2.4505980197717814,
      "medianStretch": 0.878246924414429,
      "eventMean": 2.4638593178305683,
      "physicalTimeMean": 2.993222012605563,
      "physicalTimePrediction": 2.9871767900432236,
      "iid": 2.4699133412334757,
      "power": 2.4515123956923275,
      "physicalTimeBias": 1.2148510229232972
    }
  ]
}
~~~
