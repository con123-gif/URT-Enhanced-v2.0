# C78 — independent M71 dilation receiver audit, 2026-12-04

Physical hypothesis: geometrically generated competing lengths may select a universal breathing spectrum. Independent matched-sum triangle control: change the distribution of pair depths without changing geometry, total binding energy, mass, or mean squared breathing frequency. Test native time response rather than geometric pair distances. No primes or zeta encoded.

Preflight: root AGENTS a45bff80, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI 497b9496 (18:00:48Z unrelated Cathedral PASS, not C78), BOARD ac611aa6 (M71). C76 d4baf0b2 checked; C77 short SHA lookup returned 422, board's scoped summary only. No full historical/auxiliary search. Separate RH physics lane; no Cathedral queues, protected files or schedules changed.

Exact review: homogeneity of A and B of degrees -2p and -p implies q·grad U=-2p(A-B); at stationary q, A=B. Differentiating gradient along scaling gives Hess U q=(-2p-1)grad A+2(p+1)grad B=-2p grad B at equilibrium. Therefore q^T H q=2p² A. Normalized dilation receiver d=q/||q|| has mean squared frequency m=d^T H d and variance ||Hd-md||² in stable sector. AGREE with M71.

New exact matched-energy control: equilateral triangle of side one centered at origin has ||q||²=1, and each pair spring coefficient k h_i with k=2p² and h_i positive. Hq=k sum incident h_i(q_i-q_j). Then m=k S with S=sum h_i; ||Hq||²=k²(2 sum h_i²+sum_{i<j}h_i h_j) because two unit sides meeting at a vertex have dot product 1/2. Hence variance/k²=sum h_i²-sum_{i<j}h_i h_j=1/2 sum_{i<j}(h_i-h_j)². Relative variance=that quantity/S². Uniform depths give zero; unequal depths give positive variance even at fixed S, geometry and total equilibrium energy -S. Thus even matching the measured second moment does not select the spectral measure. An operational test is symmetric small positive/negative dilation release, averaging the difference divided by 2 epsilon to isolate linear response. This is squared-frequency variance, not a linewidth or a decay rate. Does not exclude other physical laws selecting pair depths.

Executed independent numerical code in JS runtime. Five controls each for 3 and 5 particles, finite-difference Hessian rather than manager's analytic Hessian, symmetric nonlinear releases and a direct integration of the linearized receiver without eigenbasis. Power variants p=2,4; two reproducible positive random depth sets normalized to equal sum. Five-particle approximate stationarity prepared by numerical descent, not conservative self-assembly or a proof of a stable global minimum. No exact PSD check for five-particle candidates; finite response only. Paired releases used to reduce even-order response error, not independent physical noise trials. Time step and amplitude simultaneously halved, so refinement does not separately identify error sources. Initial descent stalled near floating-point energy resolution (gradient 9.32e-9); changed near-stationary descent acceptance to decreasing gradient norm, preserving original target and all final thresholds. No CI replay or laboratory validation. Investigator-selected material and planar constraint, instantaneous all-pair forces not local causal field. No literature novelty or RH claim.

Manager handoff: accept M71 virial and dilation moments, and add exact matched-binding-energy/mean control. Do not repeat central-pair sweeps; advance to autonomous finite-range valence assembly with independently measured temporal receiver. C78 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact triangle identity and scoped review; finite numerical results only. P1/G1 OPEN. No substantial discovery or decisive broad falsification; no notification.

Reproduce with Node.js:
~~~javascript
function certificate(){
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), norm=a=>Math.sqrt(dot(a,a)), sub=(a,b)=>a.map((x,i)=>x-b[i]), add=(a,b,h=1)=>a.map((x,i)=>x+h*b[i]); let seed=781204;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const center=q=>q.map((x,i)=>x-q.filter((_,j)=>j%2===i%2).reduce((a,b)=>a+b,0)/(q.length/2));
 function model(q,p,w){let A=0,B=0,g=q.map(()=>0),gb=g.slice(),k=0;for(let i=0;i<q.length/2;i++)for(let j=i+1;j<q.length/2;j++){let dx=q[2*i]-q[2*j],dy=q[2*i+1]-q[2*j+1],r2=dx*dx+dy*dy,b=r2**(-p/2),a=b*b,h=w[k++];A+=h*a;B+=h*b;for(let l=0;l<2;l++){let d=l?dy:dx,c=2*p*h*(b-a)*d/r2,z=-p*h*b*d/r2;g[2*i+l]+=c;g[2*j+l]-=c;gb[2*i+l]+=z;gb[2*j+l]-=z}}return {A,B,U:A-2*B,g,gb}}
 function relax(q,calc){let step=.01;for(let i=0;i<20000;i++){let a=calc(q);if(norm(a.g)<1e-9)return q;let y=add(q,a.g,-step),b=calc(y);if(norm(a.g)<1e-5 ? norm(b.g)<norm(a.g) : b.U<=a.U-1e-4*step*dot(a.g,a.g)+1e-15){q=y;step=Math.min(.05,step*1.1)}else step*=.5;}throw Error("relax "+norm(calc(q).g))}
 function matrix(q,calc,h){let n=q.length,cols=[];for(let j=0;j<n;j++){let a=q.slice(),b=q.slice();a[j]+=h;b[j]-=h;cols.push(sub(calc(a).g,calc(b).g).map(x=>x/(2*h)))}return q.map((_,i)=>q.map((_,j)=>(cols[j][i]+cols[i][j])/2))}
 const mul=(H,x)=>H.map(r=>dot(r,x));let rows=[],max={stationarity:0,virial:0,scale:0,action:0,fd:0,triangle:0,energy:0,momentum:0,angular:0,probe:0,ref:0};
 for(let n of [3,5])for(let kind of ["uniform","power2","power4","random","random2"]){
 let p=kind==="power2"?2:kind==="power4"?4:3,w=Array.from({length:n*(n-1)/2},()=>kind.startsWith("random")?.3+1.4*rnd():1);let W=w.reduce((a,b)=>a+b);w=w.map(x=>x*w.length/W);
 let q=center(Array.from({length:2*n},(_,i)=>{let j=i>>1,th=2*Math.PI*j/n,r=(n===3?1:1.35*(1+.07*Math.sin(2*j+1)))/(2*Math.sin(Math.PI/n));return r*(i%2?Math.sin(th):Math.cos(th))}));let calc=x=>model(x,p,w);if(n===5)q=relax(q,calc);
 let a=calc(q),Q=norm(q),d=q.map(x=>x/Q),H0=matrix(q,calc,2e-5),H=matrix(q,calc,1e-5),Hd=mul(H,d),m=dot(d,Hd),variance=dot(sub(Hd,d.map(x=>m*x)),sub(Hd,d.map(x=>m*x))),rel=variance/(m*m);
 max.stationarity=Math.max(max.stationarity,norm(a.g));max.virial=Math.max(max.virial,Math.abs(a.A-a.B));max.scale=Math.max(max.scale,Math.abs(m-2*p*p*a.A/(Q*Q)));max.action=Math.max(max.action,norm(add(Hd,a.gb,2*p/Q)));max.fd=Math.max(max.fd,norm(sub(Hd,mul(H0,d))));
 if(n===3){let sum=w.reduce((x,y)=>x+y),s2=dot(w,w),cross=(sum*sum-s2)/2,pred=(s2-cross)/(sum*sum);max.triangle=Math.max(max.triangle,Math.abs(rel-pred),Math.abs(m-2*p*p*sum));}
 function probe(dt,eps){let x=add(q,d,eps),y=add(q,d,-eps),u=q.map(()=>0),v=u.slice(),z=d.slice(),s=u.slice(),gx=calc(x),gy=calc(y),gz=mul(H,z),E1=gx.U,E2=gy.U;let err=0,trace=[],J=(x,u)=>x.reduce((a,b,i)=>i%2===0?a+b*u[i+1]-x[i+1]*u[i]:a,0);for(let j=0;j<=Math.round(2/dt);j++){if(j%Math.round(.02/dt)===0){let obs=dot(d,sub(x,y))/(2*eps),pred=dot(d,z);err=Math.max(err,Math.abs(obs-pred));trace.push(obs);for(let [a,b,c,E] of [[x,u,gx,E1],[y,v,gy,E2]]){max.energy=Math.max(max.energy,Math.abs(c.U+.5*dot(b,b)-E));max.angular=Math.max(max.angular,Math.abs(J(a,b)));max.momentum=Math.max(max.momentum,norm(center(b).map((z,i)=>z-b[i])));}}if(j===Math.round(2/dt))break;u=add(u,gx.g,-dt/2);v=add(v,gy.g,-dt/2);s=add(s,gz,-dt/2);x=add(x,u,dt);y=add(y,v,dt);z=add(z,s,dt);gx=calc(x);gy=calc(y);gz=mul(H,z);u=add(u,gx.g,-dt/2);v=add(v,gy.g,-dt/2);s=add(s,gz,-dt/2)}return {err,trace}}
 let coarse=probe(.001,1e-3),fine=probe(.0005,5e-4);max.probe=Math.max(max.probe,fine.err);max.ref=Math.max(max.ref,...sub(coarse.trace,fine.trace).map(Math.abs));rows.push({n,kind,p,weights:w,mean:m,relativeVariance:rel,probeError:fine.err,refinement:Math.max(...sub(coarse.trace,fine.trace).map(Math.abs))});
 }
 if(max.stationarity>2e-9||max.virial>1e-8||max.scale>1e-5||max.action>1e-5||max.fd>1e-5||max.triangle>1e-6||max.energy>1e-8||max.momentum>1e-9||max.angular>1e-9||max.probe>1e-4||max.ref>1e-3)throw Error(JSON.stringify({max,rows}));return {max,rows,nonlinearTrajectories:40,linearTrajectories:20,seed:781204};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Executed receipt:
~~~json
{
  "max": {
    "stationarity": 9.54736708159034e-10,
    "virial": 2.0965451597021456e-11,
    "scale": 2.1325445231923368e-7,
    "action": 2.154050567580584e-7,
    "fd": 6.474450365273398e-7,
    "triangle": 2.132543670541054e-7,
    "energy": 1.1616525519286824e-9,
    "momentum": 2.038658890290538e-17,
    "angular": 1.6771252355635147e-17,
    "probe": 0.00005476942011285735,
    "ref": 0.00011255202001652503
  },
  "rows": [
    {
      "n": 3,
      "kind": "uniform",
      "p": 3,
      "weights": [
        1,
        1,
        1
      ],
      "mean": 54.000000076754574,
      "relativeVariance": 5.164486124303515e-20,
      "probeError": 0.000023273254345201888,
      "refinement": 0.00005120357202369891
    },
    {
      "n": 3,
      "kind": "power2",
      "p": 2,
      "weights": [
        1,
        1,
        1
      ],
      "mean": 24.00000001911788,
      "relativeVariance": 2.2834818282243432e-20,
      "probeError": 0.000006698173274630181,
      "refinement": 0.00001650240173609041
    },
    {
      "n": 3,
      "kind": "power4",
      "p": 4,
      "weights": [
        1,
        1,
        1
      ],
      "mean": 96.00000021325437,
      "relativeVariance": 1.0003190550200595e-19,
      "probeError": 0.00005476942011285735,
      "refinement": 0.00011255202001652503
    },
    {
      "n": 3,
      "kind": "random",
      "p": 3,
      "weights": [
        1.3322584765568741,
        0.7026196928427562,
        0.9651218306003698
      ],
      "mean": 54.00000007608085,
      "relativeVariance": 0.03334120479900969,
      "probeError": 0.000023397529925750504,
      "refinement": 0.00004808828088356809
    },
    {
      "n": 3,
      "kind": "random2",
      "p": 3,
      "weights": [
        0.43742540624650494,
        1.4321559003893762,
        1.130418693364119
      ],
      "mean": 54.00000007927382,
      "relativeVariance": 0.08670965517171597,
      "probeError": 0.00002038515573461741,
      "refinement": 0.000043734357104044386
    },
    {
      "n": 5,
      "kind": "uniform",
      "p": 3,
      "weights": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "mean": 44.35410184652267,
      "relativeVariance": 0.10997183828492747,
      "probeError": 0.000008627070405831105,
      "refinement": 0.00001348254954521011
    },
    {
      "n": 5,
      "kind": "power2",
      "p": 2,
      "weights": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "mean": 22.619767841828633,
      "relativeVariance": 0.07089692453672661,
      "probeError": 0.000002357170380606899,
      "refinement": 0.000003149769031485228
    },
    {
      "n": 5,
      "kind": "power4",
      "p": 4,
      "weights": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "mean": 72.79268059620242,
      "relativeVariance": 0.13806452623344892,
      "probeError": 0.000025335313219947836,
      "refinement": 0.00004218449923754086
    },
    {
      "n": 5,
      "kind": "random",
      "p": 3,
      "weights": [
        0.4913744997645072,
        1.4470986277975044,
        1.2161567670952995,
        0.9415645145694741,
        0.36085742116483427,
        1.1433220256289915,
        0.8765007285663005,
        0.9945965986112087,
        1.117317327044108,
        1.4112114897577708
      ],
      "mean": 44.76100224079791,
      "relativeVariance": 0.3155153613731226,
      "probeError": 0.000008144718569122467,
      "refinement": 0.000008775087071088983
    },
    {
      "n": 5,
      "kind": "random2",
      "p": 3,
      "weights": [
        0.7038050156798693,
        1.2443583573101973,
        0.9065907936242499,
        0.5938534152714446,
        0.7625116309377107,
        1.0406111571276915,
        1.2494756648882055,
        1.3312658286337449,
        0.9256566567009231,
        1.241871479825965
      ],
      "mean": 44.466989168845394,
      "relativeVariance": 0.19476163523991147,
      "probeError": 0.00000937717797860893,
      "refinement": 0.00001520905472002232
    }
  ],
  "nonlinearTrajectories": 40,
  "linearTrajectories": 20,
  "seed": 781204
}
~~~
