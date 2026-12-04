# PA58 — Shotwise-energy-matched classical closure counterexample; acoustic finite-size audit

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped finite Hamiltonian and homogeneous acoustic limit). P1/G1 OPEN. Read root AGENTS, RESEARCH_STATE opening cb6b54a1, RESEARCH_LOG tail 8b070977, protocol ca67d897, continuity 61459cfd, BOARD through M58 (43b1464a), OBLIGATIONS I57 cbfbea49, CERTIFICATION C64 60b9c88b, AUDIT_PA57 (fd77998b25a6ca4841bf5b7b09e873c0cf13c92a). PA58 absent on preflight. Latest native CI separate PASS 04:35:47 UTC run 47264772643, not this result. Board keyword check for microcanonical/singular vectors/shot energy found M58 mean-energy limitation and unrelated earlier state counting; historical and auxiliary source recovery incomplete (I54/C60/X59 not newly recovered). User-supplied recovered project directions honored; no literature novelty claim.

## M58 review — ACCEPT scoped, strengthen energy match

M58 covariance follows from independent binary signs: any two distinct simple edges leave at least two unpaired signs, even if sharing a vertex. First-order covariance of initial force is diagonal, and q=p=0 makes leading mechanical energy t² sum F_e²/2. At quadrature the fixed C-real invariant from M57 kills all force. The mean energy match is correct, NOT a match of shotwise energy in the original construction. No quantum decomposition/signaling inference: the model is nonlinear classical wave mechanics. Quantum density operators under the same linear channel evolve identically.

New exact construction removes that loophole without tuning any material coupling. Consider any real bipartite hopping matrix H(q)=[0 L(q); L(q)^T 0], equally sized partitions d>=2, one independent harmonic mechanical coordinate per existing edge, unit mechanical masses, action one, positive constant carrier above bounded hopping norm, q=p=0 initially. Let L(0)=U diag(s) V^T be any real SVD (including zero/repeated singular values); columns u_i,v_j. Prepare psi=(u_i, sign exp(i theta) v_j)/sqrt(2), with (i,j) uniform over ordered distinct indices and sign independent uniform ±1. Same preparations for every theta; all individual site intensities unchanged, not necessarily equal between sites. Every shot has exactly zero off-diagonal wave energy because u_i^T L v_j=s_j delta_ij=0. Thus total energy matches shot by shot, even across the whole ensemble (carrier only). Each marginal index is uniform; averaging signs kills cross terms, yielding complete coherence I/(2d) independently of theta. Wave norm is one. Quadrature is C-real and keeps mechanics exactly at rest. In-phase force on e=(a,b) is -sign D_e u_i[a] v_j[b] cos(theta), D_e=L'_ab(0); for all theta mean force vanishes. Variance is D_e² cos²(theta)/(d(d-1)) times [1-sum_i u_i[a]² v_i[b]²], by orthogonality. The mechanical work leading coefficient is one half sum of these variances. It is positive whenever some edge derivative and some off-diagonal singular-vector overlap are nonzero. Not universal positivity (diagonal disjoint dimers or certain zero derivatives can fail). No claim of matching all higher moments; they are the physical discriminator. The two ensembles differ in preparation, not autonomous formation. This establishes insufficiency of first-order coherence, site intensities, full reference spectrum AND exact total energy for predicting work in this classical class. For a generic positive 2x2 hopping matrix its leading singular vectors have both components nonzero and so do their orthogonal partners; any nonzero derivative suffices. SVD is a choice of experimental excitation profiles obtained from independently calibrated frozen couplings, not a fitted arithmetic target. In physical units restore action J in force, mechanical mass m_e in denominator of energy coefficient; phase is dimensionless, force units energy/length, frequency carrier rad/time. No zeta data or prime labels.

Lab falsifier: calibrate a reciprocal four-resonator bipartite device with four variable real bonds, determine its frozen SVD, prepare complementary singular mode pairs with binary relative sign and controllable A/B phase, verify shotwise action and initial total energy, and then release identical rested mechanics. Measure acceleration variance and mean mechanical work versus short physical time; quadrature/intermediate/in-phase predictions 0:1/4:1 at fixed slopes. Control wave-off, constant carrier, loss, onsite forces, unequal detector gains and phase noise. No laboratory data. Unlike M58, this is a same-energy-per-shot classical test but not equal uniform intensity over sites. Avoid claiming it constrains quantum mixtures or a universal RH law.

## I57 independent review — ACCEPT scoped; simultaneous limit

For balanced extension b, exact charge P+epsilon c^T p follows from Dc=b and p_dot=-D^T tau; the clamped impulse variance bound is valid by stationarity and Cauchy-Schwarz, not automatically for released bath. In homogeneous periodic chain with translation excluded, variance formula is k theta/N sum_{j=1}^{N-1}|B(u_j)|² 2(1-cos(w_j t))/w_j². The infinite-N-first result follows from the small-wavenumber acoustic scaling and integrable domination; fixed finite N stays bounded. Independent stronger simultaneous limit: fix tau>=0 and put t=N tau/v with v=sqrt(k/m). Divide variance by N. For fixed positive mode j near either end, N w_j ->2 pi v j and B->B(0). The summands are bounded uniformly by const/min(j,N-j)^2, since sin(pi j/N)>=2 min(j,N-j)/N. Dominated convergence after splitting the two ends gives
Var I(N tau/v)/N -> (m theta |B(0)|²/pi²) sum_{j>=1}(1-cos(2 pi j tau))/j² = m theta |B(0)|² frac(tau)(1-frac(tau)).
The last identity is the standard Fourier series of x(1-x), obtainable by two integrations by parts. At integer tau the extensive term vanishes; NOT a claim of perfect microscopic recurrence (dispersive corrections can survive subextensively). Balanced B(0)=0 gives zero extensive coefficient. Thus long observation at the ring transit scale turns the apparently diffusive second moment into a periodic finite-size scaling envelope, without a logarithmic temporal spectrum. Distinguishes thermodynamic-first from joint scaling; no claim for disordered infinite chains or released nonlinear devices. Independent test below for single bond, m=k=theta=1, no fitting.

## Executed local JS certificate

RK4 for full nonlinear reciprocal 4-site wave/4-bond mechanics, uniform/power-law/random hopping and independent seeded spring control, 3 samples each, four exact preparations each, three phase settings, two steps. All final assertions passed locally. Finite sampled discrepancies, no validated integration enclosure, no independent CI replay. Acoustic sums use direct stable sin² form at increasing ring size. Numerical receipt:
~~~json
{
  "ensembles": 54,
  "trajectories": 216,
  "maxEnergy": 1.0750067502840466e-10,
  "maxNorm": 1.3394618747497589e-11,
  "maxInitial": 4.440892098500626e-15,
  "maxRho": 1.1102230246251565e-16,
  "maxDark": 0,
  "maxForce": 8.326672684688674e-17,
  "maxEarly": 0.0011641345016982774,
  "maxWork": 5.577022177405411e-11,
  "refine": 8.629468667420426e-12,
  "brightRange": [
    0.012963117459869264,
    0.03024360453440587
  ],
  "acoustic": [
    {
      "n": 256,
      "t": 0.2,
      "v": 0.15992643459741918,
      "target": 0.16000000000000003,
      "err": 0.0000735654025808552
    },
    {
      "n": 256,
      "t": 0.5,
      "v": 0.25007184407022043,
      "target": 0.25,
      "err": 0.00007184407022042816
    },
    {
      "n": 256,
      "t": 1,
      "v": 0.006387650311586619,
      "target": 0,
      "err": 0.006387650311586619
    },
    {
      "n": 256,
      "t": 1.2,
      "v": 0.15985199409913123,
      "target": 0.15999999999999998,
      "err": 0.00014800590086874732
    },
    {
      "n": 256,
      "t": 1.5,
      "v": 0.25017527168901976,
      "target": 0.25,
      "err": 0.00017527168901976253
    },
    {
      "n": 1024,
      "t": 0.2,
      "v": 0.15998230608286979,
      "target": 0.16000000000000003,
      "err": 0.00001769391713024593
    },
    {
      "n": 1024,
      "t": 0.5,
      "v": 0.24999287566703282,
      "target": 0.25,
      "err": 0.000007124332967178848
    },
    {
      "n": 1024,
      "t": 1,
      "v": 0.002531683288035326,
      "target": 0,
      "err": 0.002531683288035326
    },
    {
      "n": 1024,
      "t": 1.2,
      "v": 0.1599628199155151,
      "target": 0.15999999999999998,
      "err": 0.000037180084484889075
    },
    {
      "n": 1024,
      "t": 1.5,
      "v": 0.24998084610308086,
      "target": 0.25,
      "err": 0.000019153896919144042
    },
    {
      "n": 4096,
      "t": 0.2,
      "v": 0.16000159864239558,
      "target": 0.16000000000000003,
      "err": 0.0000015986423955449691
    },
    {
      "n": 4096,
      "t": 0.5,
      "v": 0.24999977513200355,
      "target": 0.25,
      "err": 2.2486799644561017e-7
    },
    {
      "n": 4096,
      "t": 1,
      "v": 0.0010096221481542035,
      "target": 0,
      "err": 0.0010096221481542035
    },
    {
      "n": 4096,
      "t": 1.2,
      "v": 0.15999392065002555,
      "target": 0.15999999999999998,
      "err": 0.000006079349974430492
    },
    {
      "n": 4096,
      "t": 1.5,
      "v": 0.24999715361825126,
      "target": 0.25,
      "err": 0.0000028463817487445198
    },
    {
      "n": 16384,
      "t": 0.2,
      "v": 0.15999974323878935,
      "target": 0.16000000000000003,
      "err": 2.567612106818551e-7
    },
    {
      "n": 16384,
      "t": 0.5,
      "v": 0.2500001867652537,
      "target": 0.25,
      "err": 1.8676525370686647e-7
    },
    {
      "n": 16384,
      "t": 1,
      "v": 0.0004007985554571338,
      "target": 0,
      "err": 0.0004007985554571338
    },
    {
      "n": 16384,
      "t": 1.2,
      "v": 0.15999970464071597,
      "target": 0.15999999999999998,
      "err": 2.953592840027053e-7
    },
    {
      "n": 16384,
      "t": 1.5,
      "v": 0.2500002052174614,
      "target": 0.25,
      "err": 2.052174614131097e-7
    }
  ]
}
~~~

Exact executed code (save pa58.js, run node pa58.js):
~~~javascript
function experiment(){
 let seed=581205;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),max=a=>Math.max(...a),assert=(x,m)=>{if(!x)throw Error(m)};
 let rows=[],maxEnergy=0,maxNorm=0,maxRho=0,maxInitial=0,maxDark=0,maxForce=0,maxEarly=0,maxWork=0;
 for(let kind of ["uniform","power","random"])for(let r=0;r<3;r++){
  let g=Array.from({length:4},(_,e)=>kind==="uniform"?1:kind==="power"?(1+(e+r)/5)**.7:.65+.7*rnd()),k=g.map(()=>.7+.8*rnd()),a=g[0]**2+g[1]**2,b=g[0]*g[2]+g[1]*g[3],c=g[2]**2+g[3]**2;
  let h=.5*Math.atan2(2*b,a-c),u=[Math.cos(h),Math.sin(h)],v=[g[0]*u[0]+g[2]*u[1],g[1]*u[0]+g[3]*u[1]],nv=Math.hypot(...v);v=v.map(x=>x/nv);
  let U=[u,[-u[1],u[0]]],V=[v,[-v[1],v[0]]];
  function bond(q,e){let z=Math.tanh(q);return kind==="power"?[g[e]*(1+.25*z)**2,.5*g[e]*(1+.25*z)*(1-z*z)]:[g[e]*Math.exp(.4*z),.4*g[e]*Math.exp(.4*z)*(1-z*z)]}
  let D=g.map((_,e)=>bond(0,e)[1]);
  function calc(z,deriv=false){let q=z.slice(0,4),p=z.slice(4,8),x=z.slice(8,12),y=z.slice(12),dp=q.map((a,e)=>-k[e]*a),dx=[0,0,0,0],dy=[0,0,0,0],F=[],N=dot(x,x)+dot(y,y),W=8*N,M=.5*(dot(p,p)+sum(q.map((a,e)=>k[e]*a*a)));
   for(let e=0;e<4;e++){let a=e>>1,b=2+e%2,[j,d]=bond(q[e],e),s=2*(x[a]*x[b]+y[a]*y[b]);F.push(-d*s);dp[e]-=d*s;W+=j*s;dx[a]+=j*y[b];dx[b]+=j*y[a];dy[a]-=j*x[b];dy[b]-=j*x[a]}
   return deriv?[...p,...dp,...dx,...dy]:{N,W,M,E:W+M,F}}
  for(let [co,si] of [[0,1],[.5,Math.sqrt(.75)],[1,0]])for(let dt of [.005,.0025]){
   let R=Array.from({length:4},()=>new Array(4).fill(0)),S=R.map(a=>a.slice()),f2=[0,0,0,0],mEarly=0,mFinal=0,wChange=0;
   for(let i=0;i<2;i++)for(let sign of [-1,1]){
    let j=1-i,x=[...U[i].map(a=>a/Math.sqrt(2)),...V[j].map(a=>sign*co*a/Math.sqrt(2))],y=[0,0,...V[j].map(a=>sign*si*a/Math.sqrt(2))],z=[...new Array(8).fill(0),...x,...y],init=calc(z);
    maxInitial=Math.max(maxInitial,Math.abs(init.E-8));for(let a=0;a<4;a++)for(let b=0;b<4;b++){R[a][b]+=(x[a]*x[b]+y[a]*y[b])/4;S[a][b]+=(y[a]*x[b]-x[a]*y[b])/4}
    for(let e=0;e<4;e++)f2[e]+=init.F[e]**2/4;
    let plus=(a,b,h)=>a.map((x,i)=>x+h*b[i]),steps=Math.round(.5/dt);
    for(let t=0;t<=steps;t++){
     let v=calc(z);maxEnergy=Math.max(maxEnergy,Math.abs(v.E-init.E));maxNorm=Math.max(maxNorm,Math.abs(v.N-1));if(co===0)maxDark=Math.max(maxDark,v.M,...v.F.map(Math.abs));
     if(t===Math.round(.02/dt))mEarly+=v.M/4;if(t===steps){mFinal+=v.M/4;wChange+=(v.W-init.W)/4;break}
     let A=calc(z,true),B=calc(plus(z,A,dt/2),true),C=calc(plus(z,B,dt/2),true),D=calc(plus(z,C,dt),true);z=z.map((x,i)=>x+dt*(A[i]+2*B[i]+2*C[i]+D[i])/6);
    }
   }
   for(let a=0;a<4;a++)for(let b=0;b<4;b++)maxRho=Math.max(maxRho,Math.abs(R[a][b]-(a===b?.25:0)),Math.abs(S[a][b]));
   let pred=D.map((d,e)=>{let a=e>>1,b=e%2;return d*d*co*co/2*(1-U[0][a]**2*V[0][b]**2-U[1][a]**2*V[1][b]**2)});
   maxForce=Math.max(maxForce,...pred.map((x,e)=>Math.abs(x-f2[e])));let target=sum(pred)/2;
   if(target>0)maxEarly=Math.max(maxEarly,Math.abs(mEarly/(.02**2*target)-1));
   maxWork=Math.max(maxWork,Math.abs(mFinal+wChange));rows.push({kind,r,co,dt,mFinal,target});
  }
 }
 let refine=0;for(let i=0;i<rows.length;i+=2)refine=Math.max(refine,Math.abs(rows[i].mFinal-rows[i+1].mFinal));
 let bright=rows.filter(a=>a.co===1).map(a=>a.mFinal);
 assert(maxEnergy<1e-8&&maxNorm<1e-8&&maxInitial<1e-12&&maxRho<1e-12&&maxDark<1e-12&&maxForce<1e-12&&maxEarly<.002&&maxWork<1e-8&&refine<1e-8&&Math.min(...bright)>0,"ensemble");
 let acoustic=[];
 for(let n of [256,1024,4096,16384])for(let t of [.2,.5,1,1.2,1.5]){
  let v=0;for(let j=1;j<n;j++){let w=2*Math.sin(Math.PI*j/n);v+=4*Math.sin(w*n*t/2)**2/(w*w*n*n)}
  let f=t-Math.floor(t),target=f*(1-f);acoustic.push({n,t,v,target,err:Math.abs(v-target)});
 }
 assert(max(acoustic.filter(a=>a.n===16384).map(a=>a.err))<.01,"acoustic");
 return {ensembles:rows.length,trajectories:rows.length*4,maxEnergy,maxNorm,maxInitial,maxRho,maxDark,maxForce,maxEarly,maxWork,refine,brightRange:[Math.min(...bright),max(bright)],acoustic};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Manager handoff: accept M58 and I57 at stated scopes. PA58 removes shotwise total-energy mismatch as a possible explanation, and identifies the acoustic transit-scale recurrence envelope. Neither gives autonomous arithmetic selection nor a fundamental physical discovery. Next audit should target independently generated correlations (rather than further prepared ensembles) and a held-out observable not reducible to a low moment or generic dispersion. Do not repeat M58 sign sweep. No edits to previous records, manager board, physical gates, protected workflows or schedules. No user notification warranted.
