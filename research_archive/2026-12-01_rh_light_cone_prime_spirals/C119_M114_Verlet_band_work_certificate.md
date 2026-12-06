# C119 — M114 exact discrete band-work defect
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite identity; P1/G1 OPEN.
Preflight: AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD tail M114, OBLIGATIONS e8600f2c, CERTIFICATION 70b71074, C118 read. Cathedral CI summary 3b37df83 run 47650580325 PASS predates this certificate, not an independent replay. M114 explicitly requests discrete Verlet work residual; C117 two-mode midpoint ledger and C114 alias checks are antecedents, not this formula. Historical search incomplete. No gates, old records, schedules, workflows or other lanes edited; dedicated RH handoff embedded here per board precedent, not registered as a Cathedral gate.

## Physical hypothesis and exact numerical discriminator
Apparent early nonlinear high-band population can be a time integration artifact even with excellent global energy conservation. Use M114's pinned periodic Hamiltonian H=1/2(p^2+q.Lq)+g sum q^4/4, L=3I-shift-shift^-1, g>=0. No arithmetic inputs. For either orthogonal Fourier projector P commuting with L, write a=Pq,u=Pp,F=Pf where f=-Lq-gq^3, C=P(q^3)-a^3 (componentwise powers). Band energy H_P=(u.u+a.La)/2+g sum a^4/4 has continuous rate r=-g u.C. All variables nondimensional as M114; h in calibrated time units.

Velocity Verlet: p_half=p+h f/2, q'=q+h p_half, p'=p_half+h f'/2. Primes denote next time step, not arithmetic primes. Set v=Pp_half and da=a'-a=h v. Expanding kinetic energy about v gives Delta K=h v.(F+F')/2+h^2(||F'||^2-||F||^2)/8. Quadratic potential change is exactly da.L(a+a')/2. The quartic difference identity (y^4-x^4)/4 - (y-x)(x^3+y^3)/2=-(x+y)(y-x)^3/4 supplies the remaining potential defect. Summing and canceling the projected linear and self-quartic forces leaves -gh v.(C+C')/2 plus the force-norm boundary and quartic residual. Substituting u=v-hF/2 and u'=v+hF'/2 yields the exact one-step formula
Delta H_P = h(r+r')/2 + h^2(B'-B) - g sum (a'+a)(da)^3/4,
B=||F||^2/8+g F.C/4.
Summation telescopes the B term over a trajectory; only the explicit cubic-in-displacement quartic residual accumulates. Exact in real arithmetic. For bounded finite-time states, boundary defect O(h^2), accumulated residual O(h^2); no uniform infinite-time guarantee. At g=0, true signed band work identically zero yet numerical band energy changes by h^2 Delta||F||^2/8. Starting at q=0, at short times F=-t PLp0+O(t^3) for the exact solution; in the Verlet trajectory the leading Taylor order is likewise -t PLp0 with errors higher order in t for h<=t. Thus apparent band transfer ~h^2 t^2||PLp0||^2/8 can contaminate the genuine O(t^4) nonlinear onset. At fixed small t, vary h; physical signed work approaches a nonzero coefficient if present, while the linear-control artifact decreases quadratically. Measuring energy difference alone is not sufficient. Corrected ledger is an identity of the discrete scheme, not exact physical energy conservation or proof of trajectory accuracy; independently test phase and timestep convergence. 

## Executed local experiment
JavaScript V8, N=32, energy/site=.1, dense real Fourier projector independently constructed; flat, inverse-square-tail and seeded random Fourier amplitude controls, seeds 119/120/121; 18 long trajectories T=10, 27 short T=.1, two additional phase runs. 47 total, all assertions passed. Max absolute normalized corrected ledger residual 1.6205561401811366e-15; raw trapezoid-vs-energy discrepancy .00025494660959967893; actual total-energy drift .0003379417233815296. For power-profile g=1, predicted continuum early coefficient -0.0118400182283 (normalized by E and t^4). At h=.02, .01, .0025 raw coefficients -0.006359056904,-0.010305365865,-0.011537984139; signed endpoint work coefficients -0.012076790839,-0.011734243680,-0.011627278154; explicitly accounted defects +.005717733935,+.001428877815,+.000089294015. For identical linear control g=0, exact work zero in all runs, raw spurious coefficients +.005744072489,+.001435456779,+.000089705091, first ratio 4.00156422. All six fine nonlinear early-work coefficients within specified 6% scale tolerance. Power g=4 phase seeds 120/121 gave final high changes .04305065095/.04610121490 and signed work .04304607048/.04609635675. Seeds are phase controls with same analytic modal amplitudes and kinetic normalization; direct Fourier magnitude check not independently executed here. This is a discrete-integrator certification, not discovery of an arithmetic spectrum. No independent time integrator, thermodynamic limit, CI replay, or lab data. N, g, seeds, partition, tolerance and observation times investigator-selected. No new fundamental physical discovery or decisive falsification of RH-as-physics.

Manager handoff: M114 initial coarse-step early coefficient failure is explained quantitatively by a boundary force-norm term; require explicit defect and independently converged work before interpreting early detector or band transfer. Do not mistake the corrected ledger for physical exact energy. Next distinct certificate: reciprocal dynamical detector work and measurement backreaction once manager model available.

## Replay (Node.js, no dependencies)
~~~js
function certificate(){
 const N=32, pi=Math.PI, dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), vec=f=>Array.from({length:N},(_,i)=>f(i)), plus=(a,b)=>a.map((x,i)=>x+b[i]), sub=(a,b)=>a.map((x,i)=>x-b[i]), scale=(a,c)=>a.map(x=>x*c), cube=a=>a.map(x=>x*x*x), L=a=>vec(i=>3*a[i]-a[(i+N-1)%N]-a[(i+1)%N]);
 const P=vec(i=>vec(j=>vec(k=>Math.min(k,N-k)>=N/4?Math.cos(2*pi*k*(i-j)/N)/N:0).reduce((s,x)=>s+x,0)));
 const high=a=>P.map(row=>dot(row,a)), low=a=>sub(a,high(a));
 const project=[low,high];
 function rng(seed){return ()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}}
 function setup(profile,seed){let r=rng(seed),ramp=rng(119),amps=Array.from({length:N/2+1},(_,k)=>profile==="flat"?1:profile==="power"?1/(1+(k/4)**2):.4+1.2*ramp()),ph=amps.map((_,k)=>k===0||k===N/2?0:2*pi*r());let p=vec(i=>amps[0]+amps[N/2]*(-1)**i+2*amps.slice(1,-1).reduce((s,a,k)=>s+a*Math.cos(2*pi*(k+1)*i/N+ph[k+1]),0));return scale(p,Math.sqrt(.2*N/dot(p,p)))}
 function run(profile,seed,g,h,T){
 let q=vec(()=>0),p=setup(profile,seed),f=scale(plus(L(q),scale(cube(q),g)),-1);
 const E=dot(p,p)/2, W=[0,0],R=[0,0],max={exact:0,raw:0,total:0};
 function obs(q,p,f){return project.map(P=>{let a=P(q),u=P(p),F=P(f),C=sub(P(cube(q)),cube(a));return {a,u,F,C,H:.5*(dot(u,u)+dot(a,L(a)))+g*dot(cube(a),a)/4,rate:-g*dot(u,C),B:dot(F,F)/8+g*dot(F,C)/4}})}
 const o0=obs(q,p,f);let o=o0, early=null;let pred=-g*dot(high(p),sub(cube(p),cube(high(p))))/(4*E);
 for(let j=1;j<=Math.round(T/h);j++){
   let ph=plus(p,scale(f,h/2)),qn=plus(q,scale(ph,h)),fn=scale(plus(L(qn),scale(cube(qn),g)),-1),pn=plus(ph,scale(fn,h/2)),on=obs(qn,pn,fn);
   for(let b=0;b<2;b++){
    let da=sub(on[b].a,o[b].a);
    W[b]+=h*(o[b].rate+on[b].rate)/2;
    R[b]-=g*dot(plus(on[b].a,o[b].a),cube(da))/4;
    let raw=on[b].H-o0[b].H-W[b], corr=h*h*(on[b].B-o0[b].B)+R[b];
    max.exact=Math.max(max.exact,Math.abs(raw-corr)/E);max.raw=Math.max(max.raw,Math.abs(raw)/E);
   }
   let Et=.5*(dot(pn,pn)+dot(qn,L(qn)))+g*dot(cube(qn),qn)/4;max.total=Math.max(max.total,Math.abs(Et/E-1));
   q=qn;p=pn;f=fn;o=on;
   if(j===Math.round(.1/h))early={pred,raw:(o[1].H-o0[1].H)/E/.1**4,work:W[1]/E/.1**4,defect:(h*h*(o[1].B-o0[1].B)+R[1])/E/.1**4};
 }
 if(max.exact>2e-12)throw Error("ledger "+JSON.stringify(max));
 if(g===0&&Math.max(...W.map(Math.abs))!==0)throw Error("linear work nonzero");
 return {profile,seed,g,h,T,max,early,highChange:(o[1].H-o0[1].H)/E,work:W[1]/E};
 }
 const rows=[];for(const profile of ["flat","power","random"])for(const g of [0,1,4])for(const h of [.02,.01])rows.push(run(profile,119,g,h,10));
 const early=[];for(const profile of ["flat","power","random"])for(const g of [0,1,4])for(const h of [.02,.01,.0025])early.push(run(profile,119,g,h,.1));
 const phase=[run("power",120,4,.01,10),run("power",121,4,.01,10)];
 let all=[...rows,...early,...phase], maxExact=Math.max(...all.map(x=>x.max.exact)), maxRaw=Math.max(...all.map(x=>x.max.raw)), maxTotal=Math.max(...all.map(x=>x.max.total));
 const sample=early.filter(x=>x.profile==="power"&&x.g===1).map(x=>({h:x.h,...x.early}));
 const linear=early.filter(x=>x.profile==="power"&&x.g===0).map(x=>({h:x.h,...x.early}));
 const a=linear[0].raw/linear[1].raw;if(!(a>3.9&&a<4.1))throw Error("linear defect scaling "+a);
 if(!early.filter(x=>x.g>0&&x.h===.0025).every(x=>Math.abs(x.early.work-x.early.pred)<.06*Math.max(Math.abs(x.early.pred),.01)))throw Error("early coefficient discrepancy");
 return {count:all.length,maxExact,maxRaw,maxTotal,linearRatio:a,sample,linear,phase:phase.map(x=>({seed:x.seed,highChange:x.highChange,work:x.work})),earlyFine:early.filter(x=>x.g>0&&x.h===.0025).map(x=>({profile:x.profile,g:x.g,...x.early}))};
}
console.log(JSON.stringify(certificate(),null,2));
~~~
