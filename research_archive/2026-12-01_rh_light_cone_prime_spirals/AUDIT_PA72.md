# PA72 — permanent cluster certificate and M72 near-threshold audit
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact scoped result); numerical model evidence only. P1/G1 OPEN. No arithmetic input or fundamental discovery notification.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary d1a3b35f (18:38:55Z PASS unrelated to this certificate), BOARD ad7652bf section M72, PA71 1170441e, PA70 9f8b74c7, AUDIT e667c91f and CERTIFICATION 70b71074 inspected. Dedicated AGENTS and PA72 not found on intake. Prior conversation excerpts available; exhaustive historical recovery not completed. M72 specifically assigns independent escape guard audit; certification lane handles full replay and radial quadrature. No changes to other lanes, prior project, gates, registry or workflows.

## M72 audit
Accept exact energy, frequency and escape identities. Differentiating V with x=r²/2 yields V'/r = V_x and V''(1)=4k(k+1)w, reduced mass 1/2. For isolated pair at e<0, r cannot reach cutoff R; D>2R and outward relative dot product ensure spectator stays outside cutoffs by first-contact contradiction. No need to assume pair has converged to circular orbit. M72's sampled total energy drift and step agreement do NOT bound state error or establish exact capture for a particular numerical preparation. A fixed -0.005 threshold is not a validated error enclosure. The k6 marginal capture independently checked below with RK4 at successively refined steps; this is empirical robustness, not validated integration.

## Exact extension required for next manager experiment: cluster dissociation threshold
Let a cluster C have n>=2 equal point masses m with autonomous central pair potentials V_ij(r) >= -w_ij, w_ij>=0, and V_ij(r)=0 for r>=R. All smooth enough for unique global finite-energy dynamics (M72 compact smooth-in-position law satisfies this). Work in cluster COM frame. Internal energy e_C=sum_i m|v_i-v_CM|²/2+sum_internal V_ij. Define B_C=max over all nontrivial cuts A|C\\A of (sum_{i<j in A} w_ij + sum_{i<j in C\\A} w_ij). It has energy units. Equivalently B_C=total depth minus minimum weighted cut. If the instantaneous interaction graph (edge if r<R) disconnects then cross-cut potentials vanish; kinetic energy nonnegative gives e_C>=-B_C. Therefore if isolated and e_C<-B_C, it remains graph-connected forever. For n=2 B_C=0 (M72), for n=3 B_C=max individual depth, not zero. This is sufficient, not necessary; actual subsystem ground energies can improve the crude cut bound. Higher partitions can also bound number of components, but no hierarchy is inferred.

Connected graph means graph distances at most (n-1)R, and each particle lies within b_C=(n-1)R/2 of COM for equal masses. Proof: from a fixed root the sum of shortest-path edge counts is at most n(n-1)/2 (sort distances, the kth non-root distance <=k because every path to distance k contains all intermediate distances); apply triangle inequality and average distances. Unequal masses use conservative b_C=(n-1)R. This bound is valid at all times, not a prescribed cluster geometry.

Two clusters C,D with the same cutoff, each satisfying its own strict dissociation inequality (singleton has radius 0 and no internal binding requirement), and initial COM separation D0>R+b_C+b_D, relative dot product positive: each remains internally confined and the two stay isolated for all future time. Proof by first possible cross-contact: before contact each internal energy is conserved, COM velocities constant, distance nondecreasing, and every cross-pair distance >= COM distance minus radii >R. For trimer plus spectator the guard is e_trimer < -max(w_ij), COM distance >2R, outward dot product >0. For n=3+1 equal masses and total P=0, H=e_trimer+3m|u|²/8. Thus sufficient permanent trimer capture at this separation requires measured recoil energy > H+max(w_ij). Strict inequality is sufficient for the guarantee, not a necessary condition for actual capture; do not confuse them. A measured negative trimer energy alone cannot distinguish dimer + departing particle from true bound trimer. This is an exact physical discriminator for next M73-style sequential growth experiments, independent of orbital period or prime labels.

Measurement uncertainty: for each pair relative velocity measured d with individual velocity errors <=eta_v, kinetic uncertainty of m|d|²/(2n) <= m(2|d|eta_v+2eta_v²)/n (use sum over unordered pairs for e_C). Potential uncertainty <=2L_ij eta_q with calibrated global Lipschitz bound L_ij on V. Sum yields deterministic upper error envelope for e_C. For M72 choose L_ij=R B max(|-ka-1|, |k+1-ka-1|) where a=(k-1)/(2k), B=2k 2^k w; factor (1-x)^(k-1)<=1. For position/velocity COM measurements use conservative error <=2eta each for relative COM differences; dot error <=2eta_q|u|+2eta_v|d|+4eta_q eta_v. Verify all three strict margins with these bounds and uncertain depth upper bounds. This certifies measured instantaneous state if uncertainty bounds are valid; does not turn numerical convergence into rigorous trajectory enclosure. Assumes isolated Hamiltonian, no thermal environment, dissipation, many-body forces, unobserved energy stores or long-range tail.

## Executed checks
Independent RK4 (not Verlet) on M72 k6 original 32 incoming preparations at dt=.002; marginal captured case replayed at .001,.0005,.00025 to t=24. Only k6 family checked, avoiding full certification-lane replay. Also 18 four-particle 3D controlled preparations at two resolutions, with genuine all-pair compact dynamics. Nine equilateral trimer preparations below cut threshold and outward spectator; nine negative-energy but disconnected dimer + third controls, outward fourth. Uniform, power-depth and seeded randomized well depths, k=2,4,6. No assembly claim: clusters deliberately prepared to distinguish classification criteria. Check conserved internal energy, Jacobi ledger, graph connectivity, radius, separation. All assertions passed in JS sandbox. Finite sampled energy drift, not validated numerical enclosure or laboratory test. No universal arithmetic law or independent CI.

Receipt:
```json
{
  "integrations": 71,
  "maxEnergy": 5.558533577865177e-7,
  "boundary": {
    "index": 26,
    "coarse": {
      "pair": [
        1,
        2
      ],
      "e": -0.009873083228924398,
      "connected": true,
      "mrad": 0.6157619559049651,
      "D": 42.57682306384125,
      "out": 81.02359583854499,
      "recoil": 1.2071983362219316,
      "threshold": 0
    },
    "ref": [
      {
        "dt": 0.001,
        "err": 1.762369272739761e-8,
        "pair": [
          1,
          2
        ],
        "e": -0.009872631510800155,
        "connected": true,
        "mrad": 0.6157542315248513,
        "D": 42.576824515348875,
        "out": 81.02360139602817,
        "recoil": 1.2071984194970984,
        "threshold": 0
      },
      {
        "dt": 0.0005,
        "err": 5.663300939318106e-10,
        "pair": [
          1,
          2
        ],
        "e": -0.009872617222642172,
        "connected": true,
        "mrad": 0.6157539900929327,
        "D": 42.57682456108288,
        "out": 81.02360156919826,
        "recoil": 1.2071984220630616,
        "threshold": 0
      },
      {
        "dt": 0.00025,
        "err": 3.367239820306622e-11,
        "pair": [
          1,
          2
        ],
        "e": -0.00987261676594027,
        "connected": true,
        "mrad": 0.6157539825674168,
        "D": 42.5768245625246,
        "out": 81.0236015745514,
        "recoil": 1.2071984221407905,
        "threshold": 0
      }
    ],
    "bindingRef": 4.5670190199076366e-10
  },
  "guardMin": 1.1997941425522627,
  "maxRadius": 0.5860596094885828,
  "maxClusterEnergyDrift": 3.1515328124953612e-9,
  "maxLedger": 8.326672684688674e-16,
  "maxErr4": 3.151533256584571e-9,
  "failedNaive": 9,
  "rows": [
    {
      "k": 2,
      "kind": "uniform",
      "good": true,
      "e": -2.997068103403661,
      "threshold": -1,
      "gap": 1.9970681034036608,
      "radial": 0.5827961659494577,
      "disconnected": 0
    },
    {
      "k": 2,
      "kind": "uniform",
      "good": false,
      "e": -0.9791666666666667,
      "threshold": -1,
      "gap": -0.02083333333333326,
      "radial": 4.999999999999349,
      "disconnected": 482
    },
    {
      "k": 2,
      "kind": "power-depth",
      "good": true,
      "e": -2.1997941425522627,
      "threshold": -1,
      "gap": 1.1997941425522627,
      "radial": 0.5839647685264433,
      "disconnected": 0
    },
    {
      "k": 2,
      "kind": "power-depth",
      "good": false,
      "e": -0.9791666666666667,
      "threshold": -1,
      "gap": -0.02083333333333326,
      "radial": 4.999999999999349,
      "disconnected": 482
    },
    {
      "k": 2,
      "kind": "random-depth",
      "good": true,
      "e": -3.2728439875316444,
      "threshold": -1.2720910675823687,
      "gap": 2.0007529199492757,
      "radial": 0.5860596094885828,
      "disconnected": 0
    },
    {
      "k": 2,
      "kind": "random-depth",
      "good": false,
      "e": -0.8285124954457085,
      "threshold": -1.1072892182040959,
      "gap": -0.2787767227583874,
      "radial": 4.999999999999325,
      "disconnected": 482
    },
    {
      "k": 4,
      "kind": "uniform",
      "good": true,
      "e": -2.9964176482953575,
      "threshold": -1,
      "gap": 1.9964176482953575,
      "radial": 0.5818006050665326,
      "disconnected": 0
    },
    {
      "k": 4,
      "kind": "uniform",
      "good": false,
      "e": -0.9791666666666667,
      "threshold": -1,
      "gap": -0.02083333333333326,
      "radial": 4.999999999999291,
      "disconnected": 482
    },
    {
      "k": 4,
      "kind": "power-depth",
      "good": true,
      "e": -2.2002857935549027,
      "threshold": -1,
      "gap": 1.2002857935549027,
      "radial": 0.5833885061538168,
      "disconnected": 0
    },
    {
      "k": 4,
      "kind": "power-depth",
      "good": false,
      "e": -0.9791666666666667,
      "threshold": -1,
      "gap": -0.02083333333333326,
      "radial": 4.999999999999291,
      "disconnected": 482
    },
    {
      "k": 4,
      "kind": "random-depth",
      "good": true,
      "e": -3.2526328860613445,
      "threshold": -1.2649741595610977,
      "gap": 1.9876587265002468,
      "radial": 0.5850899625017565,
      "disconnected": 0
    },
    {
      "k": 4,
      "kind": "random-depth",
      "good": false,
      "e": -0.9765574865198383,
      "threshold": -0.9973908198531716,
      "gap": -0.02083333333333326,
      "radial": 4.999999999999309,
      "disconnected": 482
    },
    {
      "k": 6,
      "kind": "uniform",
      "good": true,
      "e": -2.9920105032439963,
      "threshold": -1,
      "gap": 1.9920105032439963,
      "radial": 0.5798712308216011,
      "disconnected": 0
    },
    {
      "k": 6,
      "kind": "uniform",
      "good": false,
      "e": -0.9791666666666665,
      "threshold": -1,
      "gap": -0.02083333333333348,
      "radial": 4.999999999999262,
      "disconnected": 482
    },
    {
      "k": 6,
      "kind": "power-depth",
      "good": true,
      "e": -2.2027339520562217,
      "threshold": -1,
      "gap": 1.2027339520562217,
      "radial": 0.5808055493732469,
      "disconnected": 0
    },
    {
      "k": 6,
      "kind": "power-depth",
      "good": false,
      "e": -0.9791666666666665,
      "threshold": -1,
      "gap": -0.02083333333333348,
      "radial": 4.999999999999262,
      "disconnected": 482
    },
    {
      "k": 6,
      "kind": "random-depth",
      "good": true,
      "e": -3.283915198515542,
      "threshold": -1.2704097402282057,
      "gap": 2.0135054582873364,
      "radial": 0.5800113381579107,
      "disconnected": 0
    },
    {
      "k": 6,
      "kind": "random-depth",
      "good": false,
      "e": -0.6869187639715769,
      "threshold": -0.8014072397258132,
      "gap": -0.11448847575423626,
      "radial": 4.999999999999356,
      "disconnected": 482
    }
  ]
}
```

Reproduction (Node):
```javascript
function certificate(){
 const R=Math.SQRT2;let seed=721204;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.sqrt(dot(a,a)),sub=(a,b)=>a.map((x,i)=>x-b[i]);
 function pair(r2,k,w){let x=r2/2;if(x>=1)return [0,0];let a=(k-1)/(2*k),B=2*k*2**k*w,y=1-x;return [B*y**k*(a-x),B*y**(k-1)*((k+1)*x-k*a-1)]}
 function calc(q,v,k,w){let n=q.length/3,F=Array(q.length).fill(0),U=0,l=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++,l++){let d=[0,1,2].map(b=>q[3*i+b]-q[3*j+b]),[u,f]=pair(dot(d,d),k,w[l]);U+=u;for(let b=0;b<3;b++){F[3*i+b]-=f*d[b];F[3*j+b]+=f*d[b]}}return {F,E:U+dot(v,v)/2}}
 function diagnostics(q,v,k,w,nc){let Q=[0,0,0],V=[0,0,0];for(let i=0;i<nc;i++)for(let b=0;b<3;b++){Q[b]+=q[3*i+b]/nc;V[b]+=v[3*i+b]/nc}
 let e=0,mrad=0,l=0,adj=Array.from({length:nc},()=>[]),n=q.length/3,depths=[];
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++,l++)if(j<nc){let dx=sub(q.slice(3*i,3*i+3),q.slice(3*j,3*j+3));e+=pair(dot(dx,dx),k,w[l])[0];depths.push(w[l]);if(norm(dx)<R){adj[i].push(j);adj[j].push(i)}}
 for(let i=0;i<nc;i++){e+=dot(sub(v.slice(3*i,3*i+3),V),sub(v.slice(3*i,3*i+3),V))/2;mrad=Math.max(mrad,norm(sub(q.slice(3*i,3*i+3),Q)))}
 let seen=new Set([0]),queue=[0];for(let a of queue)for(let b of adj[a])if(!seen.has(b)){seen.add(b);queue.push(b)}
 let d=sub(q.slice(3*nc,3*nc+3),Q),u=sub(v.slice(3*nc,3*nc+3),V);
 return {e,connected:seen.size===nc,mrad,D:norm(d),out:dot(d,u),recoil:nc/(2*(nc+1))*dot(u,u),threshold:nc===3?-Math.max(...depths):0};
 }
 // RK4, separate from the manager's velocity-Verlet integrator.
 function run(q,v,k,w,dt,T,observe){q=q.slice();v=v.slice();let E0=calc(q,v,k,w).E,err=0;const add=(a,b,t)=>a.map((x,i)=>x+t*b[i]);
 for(let it=0;it<=Math.round(T/dt);it++){
 let a=calc(q,v,k,w);if(it%Math.round(.05/dt)===0||it===Math.round(T/dt)){err=Math.max(err,Math.abs(a.E-E0));if(observe)observe(q,v,a.E,it*dt)}
 if(it===Math.round(T/dt))break;
 let v2=add(v,a.F,dt/2),b=calc(add(q,v,dt/2),v2,k,w),v3=add(v,b.F,dt/2),c=calc(add(q,v2,dt/2),v3,k,w),v4=add(v,c.F,dt),d=calc(add(q,v3,dt),v4,k,w);
 for(let i=0;i<q.length;i++){q[i]+=dt*(v[i]+2*v2[i]+2*v3[i]+v4[i])/6;v[i]+=dt*(a.F[i]+2*b.F[i]+2*c.F[i]+d.F[i])/6}
 }return {q,v,E0,err}}
 let inputs=Array.from({length:32},()=>{let b=(rnd()-.5)*1.3,c=(rnd()-.5)*1.4,s=.65+.45*rnd(),h=2.4+1.2*rnd(),third=.65+.5*rnd(),v=[s,0,0,-s,0,0,0,-third,0];for(let d=0;d<3;d++){let m=(v[d]+v[3+d]+v[6+d])/3;for(let i=0;i<3;i++)v[3*i+d]-=m}let ignored=[rnd(),rnd(),rnd()];return {q:[-3,b/2,0,3,-b/2,0,c,h,0],v}});
 function classify(q,v,k){for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let m=3-i-j,order=[i,j,m],q1=order.flatMap(i=>q.slice(3*i,3*i+3)),v1=order.flatMap(i=>v.slice(3*i,3*i+3)),z=diagnostics(q1,v1,k,[1,1,1],2);if(z.e<-.005&&z.D>2*R&&z.out>0)return {pair:[i,j],...z}}return null}
 let hits=[],maxEnergy=0,integrations=0;
 for(let i=0;i<inputs.length;i++){let {q,v}=inputs[i],a=run(q,v,6,[1,1,1],.002,24);integrations++;maxEnergy=Math.max(maxEnergy,a.err);let z=classify(a.q,a.v,6);if(z)hits.push({i,z})}
 if(hits.length!==1)throw Error("k6 count "+JSON.stringify(hits));
 let index=hits[0].i,ref=[];for(let dt of [.001,.0005,.00025]){let {q,v}=inputs[index],a=run(q,v,6,[1,1,1],dt,24);integrations++;maxEnergy=Math.max(maxEnergy,a.err);let z=classify(a.q,a.v,6);if(!z||z.pair.join()!=hits[0].z.pair.join())throw Error("capture label");ref.push({dt,err:a.err,...z})}
 let bindingRef=Math.abs(ref[1].e-ref[2].e);
 if(bindingRef>1e-7||Math.abs(ref[2].e+.0098694534858331)>.0002)throw Error("k6 binding");
 // Four-particle isolated-trimer guards. Three bonds [01,02,12] are at indices [0,1,3].
 let rows=[],maxClusterEnergyDrift=0,maxLedger=0,maxRadius=0,maxErr4=0,guardMin=Infinity,failedNaive=0;
 seed=723114;
 for(let k of [2,4,6])for(let kind of ["uniform","power-depth","random-depth"])for(let good of [true,false]){
 let w=kind==="uniform"?Array(6).fill(1):kind==="power-depth"?Array.from({length:6},(_,i)=>(i+1)**(-.5)):Array.from({length:6},()=>.7+.6*rnd());
 let q=good?[0,0,0,1,0,0,.5,Math.sqrt(3)/2,0,8,0,0]:[0,0,0,1,0,0,5,0,0,-8,0,0],v=Array.from({length:12},()=>0);
 if(good){for(let j=0;j<9;j++)v[j]=.08*(2*rnd()-1);v[9]=.7}else{v[6]=.25;v[9]=-.7}
 // Trim global centre-of-mass velocity, preserving all relative velocities.
 for(let b=0;b<3;b++){let m=(v[b]+v[3+b]+v[6+b]+v[9+b])/4;for(let i=0;i<4;i++)v[3*i+b]-=m}
 let d0=diagnostics(q,v,k,w,3),gap=d0.threshold-d0.e;
 if(good&&!(gap>0&&d0.D>2*R&&d0.out>0))throw Error("positive preparation");
 if(!good&&!(d0.e<0&&gap<=0&&!d0.connected))throw Error("negative control");
 let radial=0,disconnected=0;
 for(let dt of [.002,.001]){let a=run(q,v,k,w,dt,12,(x,u,E)=>{let z=diagnostics(x,u,k,w,3);maxClusterEnergyDrift=Math.max(maxClusterEnergyDrift,Math.abs(z.e-d0.e));maxLedger=Math.max(maxLedger,Math.abs(E-z.e-z.recoil));radial=Math.max(radial,z.mrad);if(!z.connected)disconnected++;if(good&&(!z.connected||z.e>=z.threshold||z.D<=2*R||z.out<=0||z.mrad>R+1e-8))throw Error("cluster guard");});integrations++;maxErr4=Math.max(maxErr4,a.err)}
 if(good){guardMin=Math.min(guardMin,gap);maxRadius=Math.max(maxRadius,radial)}else{if(disconnected===0)throw Error("false-positive not observed");failedNaive++}
 rows.push({k,kind,good,e:d0.e,threshold:d0.threshold,gap,radial,disconnected})
 }
 if(maxClusterEnergyDrift>1e-5||maxLedger>1e-9||maxErr4>1e-5||failedNaive!==9)throw Error(JSON.stringify({maxClusterEnergyDrift,maxLedger,maxErr4,failedNaive}));
 return {integrations,maxEnergy,boundary:{index,coarse:hits[0].z,ref,bindingRef},guardMin,maxRadius,maxClusterEnergyDrift,maxLedger,maxErr4,failedNaive,rows};
}
console.log(JSON.stringify(certificate(),null,2));
```

Manager handoff: M72 exact certificate accepted; k6 finite replay supports but does not rigorously validate the marginal numerical capture. For sequential dimer-to-trimer experiments use the stricter dissociation cut threshold and cluster radius/outward spectator guard, not negative energy alone. Report unresolved cases separately; do not label them failures to bind. Future work: actual dynamical formation of trimer satisfying this certificate and native measured oscillation modes; manager owns that search. No evidence yet of autonomous arithmetic spectrum. Prior history unchanged.
