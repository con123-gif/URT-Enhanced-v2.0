# SC49 — oscillatory passive spectral memory: necessary low-frequency impedance law

2026-12-03, Spiral Computation. SC48 (628804036d000daa3c3e14afa4c24b28ca0b0d30; fetched commit diff) used positive relaxation kernels. Current board 658432106d71ba5f5d25c678ebd32267133d892e M46 asks for autonomous broadband transfer without prepared beat; no Abel impedance/log-periodic bath match found. Read AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, state 4b9a3263c102e27fa03dcfda1ebaba8b21c7f654, log cb7e2eb104b239e12ee814a64c06ab7f56ddacf2, protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461, continuity 61459cfddab270c187cf628ed60b84749d290a0c and separate Cathedral CI summary 16:47 UTC run 47150024151 (PASS for Cathedral only). Recovered conversation summaries mention reciprocal echo, prime-delay phases and parameter-dependent baths; full transcripts/raw historical receipts unavailable. No arithmetic law imported.

## Reciprocal continuum

Nondimensional radial mass one, effective potential -A/r² (A>0), constant angular momentum L, theta'=L/r². Link f=log(r/r0), v=f'=p/r, p=r'. Bath states with positive finite spectral measure mu on nonnegative omega, initially zero, satisfy a'=v-omega b, b'=omega a; F=int a dmu, p'=-2A/r³-F/r. For omega>0 realize by spring extension a=f-x, b=x'/omega, x''=omega²(f-x), stiffness dmu and mass dmu/omega². Exact E=p²/2-A/r²+int(a²+b²)dmu/2, radial derivative -vF and bath derivative +vF. Finite measure and smooth motion away from r=0 justify integration by state norm bound int |v| and cancellation of omega terms. Use physical linkage ell0 log(r/r0), stiffness times ell0² and time unit t0 when restoring dimensions. This reversible bath continuum is not asserted to be a literal outgoing string. F=K*v, K(t)=int cos(omega t)dmu can change sign. Laplace impedance Z(s)=int s/(s²+omega²)dmu>=0 for real s>0.

## Exact necessary law, regardless of kernel sign

Assume a globally regular trajectory with q=rp eventually between positive m and M. Then (r²)'=2q, r² comparable to t and v comparable to 1/t eventually. Its Laplace transform V(s)=int exp(-st)v dt is positive and diverges as Theta(log(1/s)) when s decreases to 0. Exact q'=(q²-2A)/r²-F=g(q)v-F on the eventual positive tail, g(q)=q-2A/q strictly increasing. Treat the finite initial interval using (q²-2A)/r² directly to avoid division by q if it vanishes. Laplace transform q'=sQ(s)-q(0)=O(1). Fubini is justified by bounded K and the exponential weighting of v. Hence
Z(s)=[int_tail exp(-st)g(q(t))v(t)dt]/V(s)+O(1/log(1/s)).
The normalized positive tail weight tends to one; each fixed finite interval contributes vanishing mass. Consequently
g(liminf q)<=liminf Z<=limsup Z<=g(limsup q).
Unbounded Z along any sequence to 0 excludes all such bounded positive q trajectories. Convergence q->q*>0 requires Z->g(q*); since Z>=0, q*>=sqrt(2A). If Z has finite distinct limits inferior Z_- and superior Z_+, a bounded q must have liminf q<=G(Z_-), limsup q>=G(Z_+), G(z)=(z+sqrt(z²+8A))/2. Thus the asymptotic radial-product excursion range is at least G(Z_+)-G(Z_-). This is necessary, not sufficient: no existence, attraction, pointwise phase or basin theorem.

## Spectral calibration and controls

Take density k0 exp(-omega)omega^(a-1), a>0. For 0<a<2, substitution omega=su and dominated convergence give Z(s)~k0 pi s^(a-1)/(2 sin(pi a/2)) by beta integral. Subohmic a<1 excludes bounded q; a=1 permits only convergent q*=G(k0 pi/2), 1<a<2 permits only convergent q*=sqrt(2A). Adding a finite positive measure supported away from zero adds O(s), preserving the divergent-impedance obstruction even if the kernel changes sign. No claim for a>=2 from this formula.

For density k0 exp(-omega)[1+epsilon cos(b log omega+phase)], |epsilon|<1, b>0 (physical log(omega/omega0)), dominated convergence gives
Z(s)=k0 pi/2 [1+epsilon sech(pi b/2) cos(b log s+phase)] + o(1).
The complex Mellin coefficient int_0^infty u^(ib)/(1+u²)du=pi/[2 cosh(pi b/2)] by beta integral. Replacing exp(-su) by 1 has error tending to zero uniformly in phase by integrable majorant 2(1+|epsilon|)/(1+u²). For epsilon nonzero the two subsequential limits differ. K changes sign arbitrarily late: eventual fixed sign would imply an extended real Abel limit by monotone convergence on the tail, inconsistent with bounded nonconvergence. This gives a passive sign-changing example excluding convergence to one critical radial product, even with bounded positive impedance. The bound on q excursion is directly testable by independent impedance calibration and radial position/velocity measurements, conditional on the bounded-q hypothesis. The periodic spectral density is explicitly investigator-imposed, not autonomous emergence. Abel oscillation cannot be promoted to a pointwise oscillation of theta. Finite apparatus cannot resolve arbitrarily low s.

## Same-session strengthening — fixed logarithmic shift rigidity (supersedes weaker range-only conclusion)

The necessary law above has a substantially stronger consequence. For any fixed c>0, write N(s)=integral_tail exp(-st)g(q(t))v(t)dt. Because q is bounded away from zero and infinity, g(q) is bounded, and v(t)<=C/t eventually. Then
|N(cs)-N(s)|<=C' integral_0^infinity |exp(-cst)-exp(-st)| dt/t = C' |log c|,
where the integrand has fixed sign and the equality is Frullani's integral (also immediate by writing the exponential difference as an integral over its decay parameter and applying Tonelli). Likewise |V(cs)-V(s)|<=C''|log c|+O(1) including the finite initial interval, and N(s)=O(V(s)), V(s) comparable to log(1/s). Subtract the two quotient representations:
Z(cs)-Z(s)=O_c(1/log(1/s)) -> 0.
This is necessary for EVERY bounded positive q trajectory, whether or not q converges. In the logarithmic variable -log s the allowed impedance can drift slowly, but cannot retain a fixed-period oscillation of nonvanishing amplitude. This is not a statement that Z(s) must converge; e.g. more slowly varying functions are not excluded by the shift condition alone.

For the specified positive log-modulated density choose c=exp(pi/b). Along s_j=exp((-2pi j-phase)/b), s_j->0 and Z(s_j)->Z_+, Z(c s_j)->Z_-, a nonzero difference -2 amp. Contradiction. Thus **no bounded positive q trajectory exists in the exact infinite log-periodically modulated bath**, not merely no constant terminal q. The earlier range-only conclusion is a weaker necessary condition and is superseded for these specific densities. This provides a decisive falsification of the candidate mechanism that a passive material's persistent fixed-frequency log-periodic impedance can sustain the bounded critical expansion. It does not exclude a different notion of logarithmic phase, nonlinear baths, or the broader physical RH hypothesis.

The existing executed subsequence certificate already computes zmax and zmin at reciprocal shift c (s1=s0/c, equivalent to the same limiting difference). Predicted limiting difference magnitude is 0.12783955205392796 for golden modulation and its phase shift; 0.6166453911278788 for nongolden b=.5; 0.527120598226978 for seeded random rate. These are deliberately prescribed material spectra and are not discovered arithmetic frequencies. Direct finite-time RK4 data cannot establish the continuum obstruction, which is analytic. Independent audit pending. Same-session correction saved as a second non-forced commit rather than rewriting history; this is an explicit exception to the one-final-commit preference to preserve the stronger result and prevent the manager relying on the weaker conclusion.

## Executed local JS receipt

Ten controls, 60 paired Abel quadratures (4096/8192 Simpson in x=log u, [-65,65]), eight additional subsequence quadratures, 60 autonomous finite-bath RK4 trajectories (ten controls, three velocities, two step sizes .02/.01). N=100 log midpoint frequencies [1e-7,14], initially zero bath, A=L=1,k0=.4. Stop at first nonpositive p step endpoint or t=30. Monitor energy, bath energy in omega bands <.1,.1–1,>=1 and accumulated negative radial-to-bath power. Initial attempt failed asymptotic relative target 2e-4 at s=1e-10 (2.065856e-4); extended s to 1e-12 retaining target and reran, rather than lowering criterion. Final checks succeeded. Max paired quadrature relative difference 5.076764101188281e-15; max asymptotic relative error at 1e-12 0.00003557690502543466; energy drift 9.665723532670256e-7; same-horizon absolute refinement max 0.000011853584538812356 over 27 pairs; maximum integrated backflow 0.027416602464935595. Event times not root polished. Golden, inverse golden, generic powers, phase-shifted spectral material and seeded random-rate controls. Phase shifting is of material modulation, not initial oscillator phases (all zero). Weights are not matched across power laws; densities and grid are investigator-selected. Finite bath recurrence and low-frequency cutoff prevent continuum-asymptotic inference from these runs. No lab validation or independent audit. No arithmetic-specific physical law; scoped theorem with physical identification pending.

Executed source (ES2020):
```js
function experiment(){
 const phi=(1+Math.sqrt(5))/2;let seed=491203;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const phase=2*Math.PI*rand(), bRand=.4+rand();
 const C=[["subohmic",.5,0,0,0],["inverse golden",1/phi,0,0,0],["flat",1,0,0,0],["golden power",phi,0,0,0],["generic power",1.5,0,0,0],["golden modulation",1,phi,.65,0],["nongolden modulation",1,.5,.65,0],["phase shifted",1,phi,.65,phase],["random rate",1,bRand,.65,phase],["uncoupled",1,0,0,0]].map(([name,a,b,e,p])=>({name,a,b,e,p}));
 const k0=.4,A=1,L=1;
 function w(c,o){return c.name==="uncoupled"?0:k0*o**(c.a-1)*Math.exp(-o)*(1+c.e*Math.cos(c.b*Math.log(o)+c.p))}
 function abel(c,s,n){let sum=0,d=130/n;for(let j=0;j<=n;j++){let x=-65+j*d;sum+=(j===0||j===n?1:j%2?4:2)*w(c,s*Math.exp(x))/(2*Math.cosh(x))}return sum*d/3}
 function pred(c,s){if(c.name==="uncoupled")return 0;if(c.a!==1)return k0*Math.PI/(2*Math.sin(Math.PI*c.a/2))*s**(c.a-1);return k0*Math.PI/2*(1+c.e/Math.cosh(Math.PI*c.b/2)*Math.cos(c.b*Math.log(s)+c.p))}
 let ab=[],maxQuad=0,maxAsym=0,maxOld=0;
 for(let c of C)for(let s of [.01,1e-4,1e-6,1e-8,1e-10,1e-12]){
  const z=abel(c,s,8192),z0=abel(c,s,4096),p=pred(c,s),ref=Math.abs(z-z0)/Math.max(1e-30,z),rel=Math.abs(z-p)/Math.max(1e-30,p);
  maxQuad=Math.max(maxQuad,ref);if(s===1e-12)maxAsym=Math.max(maxAsym,rel);if(s===1e-10)maxOld=Math.max(maxOld,rel);ab.push({name:c.name,s,z,p,ref,rel});
 }
 if(maxQuad>1e-7||maxAsym>2e-4)throw Error("Abel checks "+maxQuad+" "+maxAsym);
 const oscillations=[];for(let c of C.filter(c=>c.e)){
  const G=z=>(z+Math.sqrt(z*z+8*A))/2, mean=k0*Math.PI/2,amp=mean*c.e/Math.cosh(Math.PI*c.b/2),s0=Math.exp((-2*Math.PI*12-c.p)/c.b),s1=s0*Math.exp(-Math.PI/c.b);
  const zmax=abel(c,s0,8192),zmin=abel(c,s1,8192);
  if(Math.abs(zmax-(mean+amp))>1e-8||Math.abs(zmin-(mean-amp))>1e-8)throw Error("subsequence");
  oscillations.push({name:c.name,mean,amp,zmax,zmin,qLower:G(mean-amp),qUpper:G(mean+amp),minRange:G(mean+amp)-G(mean-amp)});
 }
 function simulate(c,p0,dt){
  const N=100,lo=Math.log(1e-7),hi=Math.log(14),dx=(hi-lo)/N,om=new Float64Array(N),wt=new Float64Array(N);
  for(let j=0;j<N;j++){om[j]=Math.exp(lo+(j+.5)*dx);wt[j]=w(c,om[j])*om[j]*dx}
  const M=4+2*N,Y=new Float64Array(M),tmp=new Float64Array(M),ks=Array.from({length:4},()=>new Float64Array(M));Y[0]=1;Y[1]=p0;
  function force(y){let f=0;for(let j=0;j<N;j++)f+=wt[j]*y[4+j];return f}
  function rhs(y,k){let r=y[0],p=y[1],v=p/r,f=force(y);k[0]=p;k[1]=-2*A/r**3-f/r;k[2]=L/r**2;k[3]=Math.max(0,-v*f);for(let j=0;j<N;j++){k[4+j]=v-om[j]*y[4+N+j];k[4+N+j]=om[j]*y[4+j]}}
  function energy(y){let e=0,band=[0,0,0];for(let j=0;j<N;j++){let a=y[4+j],b=y[4+N+j],z=.5*wt[j]*(a*a+b*b);e+=z;band[om[j]<.1?0:om[j]<1?1:2]+=z}return {total:.5*y[1]**2-A/y[0]**2+e,bath:e,band}}
  let t=0,maxE=0,initial=energy(Y).total,maxF=0;
  for(let i=0;i<Math.round(30/dt);i++){
   rhs(Y,ks[0]);for(let j=0;j<M;j++)tmp[j]=Y[j]+dt*.5*ks[0][j];
   rhs(tmp,ks[1]);for(let j=0;j<M;j++)tmp[j]=Y[j]+dt*.5*ks[1][j];
   rhs(tmp,ks[2]);for(let j=0;j<M;j++)tmp[j]=Y[j]+dt*ks[2][j];
   rhs(tmp,ks[3]);for(let j=0;j<M;j++)Y[j]+=dt/6*(ks[0][j]+2*ks[1][j]+2*ks[2][j]+ks[3][j]);
   t+=dt;maxE=Math.max(maxE,Math.abs(energy(Y).total-initial));maxF=Math.max(maxF,Math.abs(force(Y)));if(Y[1]<=0)break;
  }
  return {t,r:Y[0],p:Y[1],theta:Y[2],q:Y[0]*Y[1],backflow:Y[3],maxE,maxF,...energy(Y)}
 }
 let runs=[],maxE=0,maxRef=0,maxBackflow=0;
 for(let c of C)for(let p0 of [1.5,2,3]){
  const coarse=simulate(c,p0,.02),fine=simulate(c,p0,.01);
  maxE=Math.max(maxE,coarse.maxE,fine.maxE);maxBackflow=Math.max(maxBackflow,fine.backflow);
  const sameHorizon=Math.abs(coarse.t-fine.t)<.005;
  if(sameHorizon)maxRef=Math.max(maxRef,Math.abs(coarse.r-fine.r),Math.abs(coarse.theta-fine.theta),Math.abs(coarse.bath-fine.bath));
  runs.push({name:c.name,p0,coarse,fine,sameHorizon})
 }
 if(maxE>5e-5||maxRef>2e-4)throw Error("dynamics checks "+maxE+" "+maxRef)
 return {phase,bRand,maxQuad,maxAsym,maxOld,oscillations,maxE,maxRef,maxBackflow,ab,runs};
}
console.log(JSON.stringify(experiment(),null,2))
```

Actual output:
```json
{
  "phase": 3.788652891731665,
  "bRand": 0.6401263669598848,
  "maxQuad": 5.076764101188281e-15,
  "maxAsym": 0.00003557690502543466,
  "maxOld": 0.00020658560267383183,
  "oscillations": [
    {
      "name": "golden modulation",
      "mean": 0.6283185307179586,
      "amp": 0.06391977602696398,
      "zmax": 0.6922383067449203,
      "zmin": 0.5643987546909923,
      "qLower": 1.7242938571124045,
      "qUpper": 1.8020719233245874,
      "minRange": 0.07777806621218297
    },
    {
      "name": "nongolden modulation",
      "mean": 0.6283185307179586,
      "amp": 0.3083226955639394,
      "zmax": 0.9366412262818954,
      "zmin": 0.319995835154018,
      "qLower": 1.5832334334453355,
      "qUpper": 1.9580602537133258,
      "minRange": 0.3748268202679903
    },
    {
      "name": "phase shifted",
      "mean": 0.6283185307179586,
      "amp": 0.06391977602696398,
      "zmax": 0.6922383067449202,
      "zmin": 0.5643987546909922,
      "qLower": 1.7242938571124045,
      "qUpper": 1.8020719233245874,
      "minRange": 0.07777806621218297
    },
    {
      "name": "random rate",
      "mean": 0.6283185307179586,
      "amp": 0.263560299113489,
      "zmax": 0.8918788298314443,
      "zmin": 0.3647582316044669,
      "qLower": 1.6083041285153175,
      "qUpper": 1.9287954301024237,
      "minRange": 0.32049130158710626
    }
  ],
  "maxE": 9.665723532670256e-7,
  "maxRef": 0.000011853584538812356,
  "maxBackflow": 0.027416602464935595,
  "ab": [
    {
      "name": "subohmic",
      "s": 0.01,
      "z": 8.80591839308564,
      "p": 8.885765876316732,
      "ref": 1.2103383838726256e-15,
      "rel": 0.008985998994629086
    },
    {
      "name": "subohmic",
      "s": 0.0001,
      "z": 88.84886708388883,
      "p": 88.85765876316732,
      "ref": 3.1988825927931026e-16,
      "rel": 0.00009894115376053984
    },
    {
      "name": "subohmic",
      "s": 0.000001,
      "z": 888.5756999999422,
      "p": 888.5765876316732,
      "ref": 2.9426837438806155e-15,
      "rel": 9.989366626541566e-7
    },
    {
      "name": "subohmic",
      "s": 1e-8,
      "z": 8885.765787468472,
      "p": 8885.765876316733,
      "ref": 1.6376658553041435e-15,
      "rel": 9.998942372161262e-9
    },
    {
      "name": "subohmic",
      "s": 1e-10,
      "z": 88857.658754281,
      "p": 88857.65876316732,
      "ref": 5.076764101188281e-15,
      "rel": 1.0000619341980326e-10
    },
    {
      "name": "subohmic",
      "s": 1e-12,
      "z": 888576.5876307809,
      "p": 888576.5876316732,
      "ref": 4.192424547663006e-15,
      "rel": 1.004216692431396e-12
    },
    {
      "name": "inverse golden",
      "s": 0.01,
      "z": 4.366718209312048,
      "p": 4.420573067617725,
      "ref": 2.033972372675847e-15,
      "rel": 0.012182777545332901
    },
    {
      "name": "inverse golden",
      "s": 0.0001,
      "z": 25.665454858084306,
      "p": 25.66909728358422,
      "ref": 1.3842395151167326e-15,
      "rel": 0.0001418992440472316
    },
    {
      "name": "inverse golden",
      "s": 0.000001,
      "z": 149.0534342483512,
      "p": 149.05365102565716,
      "ref": 1.3347694202156822e-15,
      "rel": 0.0000014543575716494186
    },
    {
      "name": "inverse golden",
      "s": 1e-8,
      "z": 865.5150710662928,
      "p": 865.5150837067606,
      "ref": 1.3135165581987696e-15,
      "rel": 1.4604561008756037e-8
    },
    {
      "name": "inverse golden",
      "s": 1e-10,
      "z": 5025.816911291139,
      "p": 5025.816912025675,
      "ref": 7.238582048061737e-16,
      "rel": 1.4615258143009315e-10
    },
    {
      "name": "inverse golden",
      "s": 1e-12,
      "z": 29183.588025976176,
      "p": 29183.58802601882,
      "ref": 1.3712421804470792e-15,
      "rel": 1.4612455308342885e-12
    },
    {
      "name": "flat",
      "s": 0.01,
      "z": 0.6081756877192949,
      "p": 0.6283185307179586,
      "ref": 3.6509944315221724e-16,
      "rel": 0.03205833031161313
    },
    {
      "name": "flat",
      "s": 0.0001,
      "z": 0.6279332025887813,
      "p": 0.6283185307179586,
      "ref": 1.7680591184668022e-15,
      "rel": 0.000613268764709282
    },
    {
      "name": "flat",
      "s": 0.000001,
      "z": 0.628312835399688,
      "p": 0.6283185307179586,
      "ref": 7.067963358850764e-16,
      "rel": 0.000009064380552570975
    },
    {
      "name": "flat",
      "s": 1e-8,
      "z": 0.6283184553440991,
      "p": 0.6283185307179586,
      "ref": 1.943672538504151e-15,
      "rel": 1.199612231730077e-7
    },
    {
      "name": "flat",
      "s": 1e-10,
      "z": 0.6283185297800141,
      "p": 0.6283185307179586,
      "ref": 1.5902773431057006e-15,
      "rel": 1.4927850349632334e-9
    },
    {
      "name": "flat",
      "s": 1e-12,
      "z": 0.6283185307067363,
      "p": 0.6283185307179586,
      "ref": 1.766974823066847e-15,
      "rel": 1.786093490620529e-11
    },
    {
      "name": "golden power",
      "s": 0.01,
      "z": 0.049879362716140276,
      "p": 0.06461661196773219,
      "ref": 8.346811417855462e-16,
      "rel": 0.22807214434194265
    },
    {
      "name": "golden power",
      "s": 0.0001,
      "z": 0.003600606937569759,
      "p": 0.0037521155591466932,
      "ref": 8.431262105517167e-16,
      "rel": 0.04037951901763666
    },
    {
      "name": "golden power",
      "s": 0.000001,
      "z": 0.00021635791143336265,
      "p": 0.00021787541532231782,
      "ref": 1.503345311437018e-15,
      "rel": 0.006965007441111357
    },
    {
      "name": "golden power",
      "s": 1e-8,
      "z": 0.000012636272014291882,
      "p": 0.000012651448457165337,
      "ref": 1.2065736661361198e-15,
      "rel": 0.001199581449099614
    },
    {
      "name": "golden power",
      "s": 1e-10,
      "z": 7.344843469925575e-7,
      "p": 7.346361122365499e-7,
      "ref": 1.5856979216011317e-15,
      "rel": 0.00020658560267383183
    },
    {
      "name": "golden power",
      "s": 1e-12,
      "z": 4.265685614746935e-8,
      "p": 4.265837380038259e-8,
      "ref": 2.9475086648062628e-15,
      "rel": 0.00003557690502543466
    },
    {
      "name": "generic power",
      "s": 0.01,
      "z": 0.07556252500919233,
      "p": 0.08885765876316731,
      "ref": 9.182983103149475e-16,
      "rel": 0.1496228230524344
    },
    {
      "name": "generic power",
      "s": 0.0001,
      "z": 0.00874485810077974,
      "p": 0.008885765876316731,
      "ref": 1.3885947824304784e-15,
      "rel": 0.015857696173669562
    },
    {
      "name": "generic power",
      "s": 0.000001,
      "z": 0.000887159513127093,
      "p": 0.0008885765876316731,
      "ref": 1.833157661800641e-15,
      "rel": 0.0015947691221046487
    },
    {
      "name": "generic power",
      "s": 1e-8,
      "z": 0.00008884348002093675,
      "p": 0.00008885765876316731,
      "ref": 4.576315724983431e-16,
      "rel": 0.00015956691215949443
    },
    {
      "name": "generic power",
      "s": 1e-10,
      "z": 0.00000888562408089722,
      "p": 0.000008885765876316733,
      "ref": 1.9065243803759289e-16,
      "rel": 0.000015957591217876572
    },
    {
      "name": "generic power",
      "s": 1e-12,
      "z": 8.885751696694794e-7,
      "p": 8.885765876316731e-7,
      "ref": 2.3831212489579488e-15,
      "rel": 0.0000015957681233513032
    },
    {
      "name": "golden modulation",
      "s": 0.01,
      "z": 0.6324594938722584,
      "p": 0.6533665658096235,
      "ref": 5.266217214138594e-16,
      "rel": 0.031998992650408946
    },
    {
      "name": "golden modulation",
      "s": 0.0001,
      "z": 0.5836380689443919,
      "p": 0.5840297390576673,
      "ref": 1.9022457301888867e-16,
      "rel": 0.0006706338514669055
    },
    {
      "name": "golden modulation",
      "s": 0.000001,
      "z": 0.5685541965445372,
      "p": 0.568559885651489,
      "ref": 0,
      "rel": 0.000010006170142019892
    },
    {
      "name": "golden modulation",
      "s": 1e-8,
      "z": 0.6257723950577132,
      "p": 0.6257724699524894,
      "ref": 0,
      "rel": 1.1968371853161843e-7
    },
    {
      "name": "golden modulation",
      "s": 1e-10,
      "z": 0.6860817417167691,
      "p": 0.686081742653621,
      "ref": 3.3982369883198473e-15,
      "rel": 1.3655106543773835e-9
    },
    {
      "name": "golden modulation",
      "s": 1e-12,
      "z": 0.6761355560938428,
      "p": 0.6761355561051254,
      "ref": 1.6420124849506739e-15,
      "rel": 1.668695187803277e-11
    },
    {
      "name": "nongolden modulation",
      "s": 0.01,
      "z": 0.39782953441397323,
      "p": 0.4222968399161863,
      "ref": 2.7907003592897686e-16,
      "rel": 0.057938642181336465
    },
    {
      "name": "nongolden modulation",
      "s": 0.0001,
      "z": 0.5949768919960723,
      "p": 0.5953238450054311,
      "ref": 5.5979805580372975e-16,
      "rel": 0.0005827970982006692
    },
    {
      "name": "nongolden modulation",
      "s": 0.000001,
      "z": 0.8784283652213908,
      "p": 0.878434419162462,
      "ref": 2.4013611471393665e-15,
      "rel": 0.000006891739370821675
    },
    {
      "name": "nongolden modulation",
      "s": 1e-8,
      "z": 0.32705751045671233,
      "p": 0.3270575876680679,
      "ref": 2.8853933658749752e-15,
      "rel": 2.360787778612152e-7
    },
    {
      "name": "nongolden modulation",
      "s": 1e-10,
      "z": 0.7808086755825897,
      "p": 0.7808086764880449,
      "ref": 4.6922326759873285e-15,
      "rel": 1.159637671254404e-9
    },
    {
      "name": "nongolden modulation",
      "s": 1e-12,
      "z": 0.7257911823706714,
      "p": 0.7257911823824242,
      "ref": 3.2123128640079236e-15,
      "rel": 1.6193116179922488e-11
    },
    {
      "name": "phase shifted",
      "s": 0.01,
      "z": 0.5532761158865117,
      "p": 0.5728819402941138,
      "ref": 1.2039807894250973e-15,
      "rel": 0.03422314970783781
    },
    {
      "name": "phase shifted",
      "s": 0.0001,
      "z": 0.6354932343684532,
      "p": 0.6358700153120134,
      "ref": 1.3976205751156235e-15,
      "rel": 0.0005925439704454593
    },
    {
      "name": "phase shifted",
      "s": 0.000001,
      "z": 0.6896678166785503,
      "p": 0.689673472639977,
      "ref": 4.024484678624e-15,
      "rel": 0.000008200926454535905
    },
    {
      "name": "phase shifted",
      "s": 1e-8,
      "z": 0.6688528942190731,
      "p": 0.6688529698812548,
      "ref": 1.1619238310166649e-15,
      "rel": 1.1312229299746348e-7
    },
    {
      "name": "phase shifted",
      "s": 1e-10,
      "z": 0.5987317859830742,
      "p": 0.5987317869246349,
      "ref": 1.8542911043252043e-16,
      "rel": 1.572591833010835e-9
    },
    {
      "name": "phase shifted",
      "s": 1e-12,
      "z": 0.5645959690922656,
      "p": 0.5645959691034622,
      "ref": 3.14624428200613e-15,
      "rel": 1.9831170989626614e-11
    },
    {
      "name": "random rate",
      "s": 0.01,
      "z": 0.7885421310958992,
      "p": 0.8040856266573276,
      "ref": 4.2238314765078894e-16,
      "rel": 0.01933064719244447
    },
    {
      "name": "random rate",
      "s": 0.0001,
      "z": 0.49324805939098043,
      "p": 0.4936426714737132,
      "ref": 1.0128785132944735e-15,
      "rel": 0.0007993881111507492
    },
    {
      "name": "random rate",
      "s": 0.000001,
      "z": 0.7168606763399458,
      "p": 0.7168658429632021,
      "ref": 1.3938562333537812e-15,
      "rel": 0.000007207238714261817
    },
    {
      "name": "random rate",
      "s": 1e-8,
      "z": 0.5892116430025208,
      "p": 0.5892117197511004,
      "ref": 1.1305510043565857e-15,
      "rel": 1.3025636970550294e-7
    },
    {
      "name": "random rate",
      "s": 1e-10,
      "z": 0.6165221190109734,
      "p": 0.6165221198940788,
      "ref": 9.003918840788547e-16,
      "rel": 1.4323985111241822e-9
    },
    {
      "name": "random rate",
      "s": 1e-12,
      "z": 0.6905769396147226,
      "p": 0.6905769396260762,
      "ref": 1.4469071653624889e-15,
      "rel": 1.6440884584818024e-11
    },
    {
      "name": "uncoupled",
      "s": 0.01,
      "z": 0,
      "p": 0,
      "ref": 0,
      "rel": 0
    },
    {
      "name": "uncoupled",
      "s": 0.0001,
      "z": 0,
      "p": 0,
      "ref": 0,
      "rel": 0
    },
    {
      "name": "uncoupled",
      "s": 0.000001,
      "z": 0,
      "p": 0,
      "ref": 0,
      "rel": 0
    },
    {
      "name": "uncoupled",
      "s": 1e-8,
      "z": 0,
      "p": 0,
      "ref": 0,
      "rel": 0
    },
    {
      "name": "uncoupled",
      "s": 1e-10,
      "z": 0,
      "p": 0,
      "ref": 0,
      "rel": 0
    },
    {
      "name": "uncoupled",
      "s": 1e-12,
      "z": 0,
      "p": 0,
      "ref": 0,
      "rel": 0
    }
  ],
  "runs": [
    {
      "name": "subohmic",
      "p0": 1.5,
      "coarse": {
        "t": 3.000000000000002,
        "r": 2.582499659330619,
        "p": -0.0004952707737034745,
        "theta": 0.8163310717673646,
        "q": -0.001279036604365635,
        "backflow": 2.3575904669090346e-7,
        "maxE": 1.156605524132992e-7,
        "maxF": 0.4539819672723932,
        "total": 0.12499988433944759,
        "bath": 0.27494043413226327,
        "band": [
          0.11331007480848482,
          0.14267877088703193,
          0.018951588436746464
        ]
      },
      "fine": {
        "t": 2.99999999999998,
        "r": 2.5825000294411806,
        "p": -0.0004950951579636388,
        "theta": 0.8163309725482732,
        "q": -0.0012785832600172831,
        "backflow": 1.1783241591061979e-7,
        "maxE": 7.22391788054999e-9,
        "maxF": 0.4539868549235159,
        "total": 0.12499999277608212,
        "bath": 0.2749404996784178,
        "band": [
          0.11331010567231938,
          0.14267880472413108,
          0.01895158928196733
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "subohmic",
      "p0": 2,
      "coarse": {
        "t": 14.539999999999779,
        "r": 8.516772116200551,
        "p": -0.0007169744533456785,
        "theta": 0.7599294138783692,
        "q": -0.0061063080322826075,
        "backflow": 2.444612534189681e-7,
        "maxE": 2.5354376753661256e-7,
        "maxF": 0.6643002142724614,
        "total": 0.9999997464562325,
        "bath": 1.0137858599421714,
        "band": [
          0.5689444772299782,
          0.4161961347292967,
          0.028645247982896978
        ]
      },
      "fine": {
        "t": 14.529999999999735,
        "r": 8.516780438766903,
        "p": -0.0003093098536050575,
        "theta": 0.7597913821366077,
        "q": -0.0026343241107014076,
        "backflow": 4.5738550893048904e-8,
        "maxE": 1.578817776515251e-8,
        "maxF": 0.6643002477966352,
        "total": 0.9999999842118222,
        "bath": 1.0137862799436843,
        "band": [
          0.568944931538728,
          0.41619611061514517,
          0.028645237789811383
        ]
      },
      "sameHorizon": false
    },
    {
      "name": "subohmic",
      "p0": 3,
      "coarse": {
        "t": 29.99999999999945,
        "r": 51.812117217587556,
        "p": 1.3957818706543788,
        "theta": 0.3862093062762699,
        "q": 72.3184138925283,
        "backflow": 0,
        "maxE": 8.708716241478953e-7,
        "maxF": 0.9010900246358016,
        "total": 3.499999129128376,
        "bath": 2.526268123377485,
        "band": [
          1.7684481473338993,
          0.7030606941080356,
          0.05475928193555045
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 51.812129071172095,
        "p": 1.3957823074846092,
        "theta": 0.38620918773813184,
        "q": 72.31845307065099,
        "backflow": 0,
        "maxE": 5.43175628919812e-8,
        "maxF": 0.9010900522420473,
        "total": 3.499999945682437,
        "bath": 2.526268330041289,
        "band": [
          1.7684482938156603,
          0.7030607362567413,
          0.05475929996888652
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "inverse golden",
      "p0": 1.5,
      "coarse": {
        "t": 3.860000000000003,
        "r": 2.8464319836379306,
        "p": -0.0007489156475066323,
        "theta": 0.9010238856202378,
        "q": -0.0021317374521097883,
        "backflow": 1.9989586776092027e-7,
        "maxE": 1.1744692413051538e-7,
        "maxF": 0.3530657983493878,
        "total": 0.12499988255307587,
        "bath": 0.2484232501330386,
        "band": [
          0.0851156197842032,
          0.14496825899855836,
          0.01833937135027696
        ]
      },
      "fine": {
        "t": 3.8599999999999617,
        "r": 2.8464325106261392,
        "p": -0.0007487147345016259,
        "theta": 0.9010237583729539,
        "q": -0.0021311659614702463,
        "backflow": 9.991958182651286e-8,
        "maxE": 7.327914830490556e-9,
        "maxF": 0.3530658224360538,
        "total": 0.12499999267208517,
        "bath": 0.248423314701217,
        "band": [
          0.08511564753888903,
          0.14496829551336932,
          0.018339371648958668
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "inverse golden",
      "p0": 2,
      "coarse": {
        "t": 29.99999999999945,
        "r": 18.136161680275535,
        "p": 0.270722245252578,
        "theta": 0.7564883980100772,
        "q": 4.9098624103479604,
        "backflow": 0,
        "maxE": 2.6171097011751243e-7,
        "maxF": 0.5020299587710157,
        "total": 0.9999997382890299,
        "bath": 0.9663947208686929,
        "band": [
          0.5858607499409733,
          0.35019448103677053,
          0.030339489890949166
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 18.136168498156138,
        "p": 0.2707225174851914,
        "theta": 0.7564882343094995,
        "q": 4.909869193356452,
        "backflow": 0,
        "maxE": 1.6133166025333878e-8,
        "maxF": 0.5020299824147472,
        "total": 0.999999983866834,
        "bath": 0.9663948904612105,
        "band": [
          0.5858608794665189,
          0.35019451021766845,
          0.03033950077702312
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "inverse golden",
      "p0": 3,
      "coarse": {
        "t": 29.99999999999945,
        "r": 60.78395614297637,
        "p": 1.8285800830967558,
        "theta": 0.3776219750437524,
        "q": 111.1483315748733,
        "backflow": 0,
        "maxE": 8.806111990722343e-7,
        "maxF": 0.6752379467510076,
        "total": 3.499999119388801,
        "bath": 1.8284172179913074,
        "band": [
          1.1550416570015993,
          0.6157470324851202,
          0.05762852850458744
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 60.78396707299691,
        "p": 1.8285804676873731,
        "theta": 0.3776218602706836,
        "q": 111.14837493823458,
        "backflow": 0,
        "maxE": 5.482981135784826e-8,
        "maxF": 0.6752428552751634,
        "total": 3.4999999451701886,
        "bath": 1.82841734042054,
        "band": [
          1.1550417234426162,
          0.6157470676481798,
          0.057628549329744025
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "flat",
      "p0": 1.5,
      "coarse": {
        "t": 10.779999999999859,
        "r": 4.227233174457851,
        "p": -0.00042649221007348757,
        "theta": 1.293088703200842,
        "q": -0.0018028820190704935,
        "backflow": 1.122450823537181e-8,
        "maxE": 1.222797642030926e-7,
        "maxF": 0.2030147146179678,
        "total": 0.1249998777202358,
        "bath": 0.18096106059558328,
        "band": [
          0.04136023722200083,
          0.1196036006207341,
          0.01999722275284838
        ]
      },
      "fine": {
        "t": 10.769999999999815,
        "r": 4.227238244995977,
        "p": -0.00012507773368499662,
        "theta": 1.2925287049675023,
        "q": -0.0005287333794306393,
        "backflow": 7.523323086433094e-10,
        "maxE": 7.545352301296937e-9,
        "maxF": 0.20301762087539132,
        "total": 0.1249999924546477,
        "bath": 0.18096112420546684,
        "band": [
          0.0413602989545143,
          0.11960359259334237,
          0.019997232657610182
        ]
      },
      "sameHorizon": false
    },
    {
      "name": "flat",
      "p0": 2,
      "coarse": {
        "t": 29.99999999999945,
        "r": 33.79344540207324,
        "p": 1.0288975886564298,
        "theta": 0.66059609030964,
        "q": 34.76999448658587,
        "backflow": 0.0015365867575827241,
        "maxE": 2.729053363292877e-7,
        "maxF": 0.27771187769840866,
        "total": 0.9999997270946637,
        "bath": 0.4715602622027387,
        "band": [
          0.20428563039888525,
          0.23135291257450896,
          0.0359217192293444
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 33.79345099337944,
        "p": 1.0288977843889804,
        "theta": 0.6605959812214984,
        "q": 34.77000685394569,
        "backflow": 0.0015365884519328691,
        "maxE": 1.660650861268209e-8,
        "maxF": 0.27771188918409134,
        "total": 0.9999999833934914,
        "bath": 0.47156031682303307,
        "band": [
          0.2042856472264137,
          0.23135293348739613,
          0.035921736109223217
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "flat",
      "p0": 3,
      "coarse": {
        "t": 29.99999999999945,
        "r": 72.14133093205444,
        "p": 2.3353306753765826,
        "theta": 0.36779232241663995,
        "q": 168.47386308812025,
        "backflow": 0.0032546660494641878,
        "maxE": 9.048742319883729e-7,
        "maxF": 0.3754247098418799,
        "total": 3.499999095125768,
        "bath": 0.7733065596037995,
        "band": [
          0.30590771084534446,
          0.3995513422938652,
          0.06784750646458979
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 72.14134085029458,
        "p": 2.335331010311389,
        "theta": 0.36779221115122884,
        "q": 168.47391041313674,
        "backflow": 0.0032545471375439758,
        "maxE": 5.587467732937057e-8,
        "maxF": 0.3754247200839423,
        "total": 3.4999999441253227,
        "bath": 0.7733066263669363,
        "band": [
          0.30590772202277017,
          0.39955136289613646,
          0.06784754144802968
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "golden power",
      "p0": 1.5,
      "coarse": {
        "t": 29.99999999999945,
        "r": 11.344807513921245,
        "p": 0.2471326101517699,
        "theta": 1.4017285911649615,
        "q": 2.803671892584769,
        "backflow": 0.008833487226099147,
        "maxE": 1.4530650885302698e-7,
        "maxF": 0.14323480587232754,
        "total": 0.12499985469349115,
        "bath": 0.10223231778443119,
        "band": [
          0.013658009468327419,
          0.061558485371750564,
          0.02701582294435323
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 11.344815288814932,
        "p": 0.24713296183739616,
        "theta": 1.4017280931855018,
        "q": 2.803677803823009,
        "backflow": 0.00883351307422216,
        "maxE": 8.280354374390342e-9,
        "maxF": 0.14323480292248605,
        "total": 0.12499999171964563,
        "bath": 0.10223235724795379,
        "band": [
          0.013658016171329994,
          0.061558493342349765,
          0.027015847734274064
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "golden power",
      "p0": 2,
      "coarse": {
        "t": 29.99999999999945,
        "r": 39.46237542073338,
        "p": 1.2629732856517757,
        "theta": 0.6366985336138722,
        "q": 49.83992594474751,
        "backflow": 0.017754350195720955,
        "maxE": 3.024523785866151e-7,
        "maxF": 0.19270014776474945,
        "total": 0.9999996975476214,
        "bath": 0.20309108307344834,
        "band": [
          0.03145993431827322,
          0.12406062218131604,
          0.04757052657385908
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 39.46238066714936,
        "p": 1.2629734677460798,
        "theta": 0.6366984337136985,
        "q": 49.83993975670548,
        "backflow": 0.017754630551159025,
        "maxE": 1.7558453579979982e-8,
        "maxF": 0.1927001438980589,
        "total": 0.9999999824415464,
        "bath": 0.2030911378163723,
        "band": [
          0.03145993629508926,
          0.12406063278569897,
          0.04757056873558412
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "golden power",
      "p0": 3,
      "coarse": {
        "t": 29.99999999999945,
        "r": 76.54928080270113,
        "p": 2.510364105018816,
        "theta": 0.36414613280547276,
        "q": 192.16656679210686,
        "backflow": 0.02741661427289543,
        "maxE": 9.665723532670256e-7,
        "maxF": 0.26437280439666333,
        "total": 3.4999990334276467,
        "bath": 0.3492057180543133,
        "band": [
          0.04473176661277522,
          0.21376009926534068,
          0.09071385217619737
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 76.54929033967058,
        "p": 2.5103644262366185,
        "theta": 0.3641460228342856,
        "q": 192.16661532236745,
        "backflow": 0.027416602464935595,
        "maxE": 5.7870200631526814e-8,
        "maxF": 0.26438952615625,
        "total": 3.4999999421297994,
        "bath": 0.3492058203402503,
        "band": [
          0.04473176798475336,
          0.21376011012512108,
          0.09071394223037585
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "generic power",
      "p0": 1.5,
      "coarse": {
        "t": 29.99999999999945,
        "r": 10.497945444798578,
        "p": 0.20761010360659635,
        "theta": 1.4431640079973445,
        "q": 2.179479541451029,
        "backflow": 0.006954814145723346,
        "maxE": 1.406526826258636e-7,
        "maxF": 0.14755073832987678,
        "total": 0.12499985934731737,
        "bath": 0.11252272721829819,
        "band": [
          0.018428847342725197,
          0.06861109026997805,
          0.025482789605594986
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 10.497953580981545,
        "p": 0.20761048291290723,
        "theta": 1.4431634456460012,
        "q": 2.1794852125448623,
        "backflow": 0.006954739289093106,
        "maxE": 8.136382290135913e-9,
        "maxF": 0.14755073812158429,
        "total": 0.12499999186361771,
        "bath": 0.11252276692178421,
        "band": [
          0.018428857605132465,
          0.06861109871841847,
          0.02548281059823327
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "generic power",
      "p0": 2,
      "coarse": {
        "t": 29.99999999999945,
        "r": 38.93955839791236,
        "p": 1.242925112734516,
        "theta": 0.6387463446884446,
        "q": 48.39895501155748,
        "backflow": 0.014681441904475805,
        "maxE": 2.944091082035527e-7,
        "maxF": 0.19886594528024742,
        "total": 0.9999997055908918,
        "bath": 0.2282277924505745,
        "band": [
          0.04454093443613046,
          0.13874690776927062,
          0.04493995024517342
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 38.939563677634474,
        "p": 1.2429252954521899,
        "theta": 0.638746243979992,
        "q": 48.398968688803194,
        "backflow": 0.014681477055348972,
        "maxE": 1.730960286216998e-8,
        "maxF": 0.19888090878523562,
        "total": 0.9999999826903971,
        "bath": 0.22822784226683648,
        "band": [
          0.04454093730144064,
          0.13874691968299688,
          0.044939985282399036
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "generic power",
      "p0": 3,
      "coarse": {
        "t": 29.99999999999945,
        "r": 76.13772116016507,
        "p": 2.4949689266544293,
        "theta": 0.36445218096800125,
        "q": 189.96124844089127,
        "backflow": 0.022699981909023673,
        "maxE": 9.498422763876135e-7,
        "maxF": 0.2721698258390544,
        "total": 3.4999990501577236,
        "bath": 0.38773658210194845,
        "band": [
          0.06357454807143098,
          0.23862878049841982,
          0.08553325353209772
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 76.13773073848154,
        "p": 2.4949692488481268,
        "theta": 0.3644520708529804,
        "q": 189.9612968695902,
        "backflow": 0.022699770507459194,
        "maxE": 5.7352879778704846e-8,
        "maxF": 0.27219045024405664,
        "total": 3.49999994264712,
        "bath": 0.3877366706846264,
        "band": [
          0.0635745500532116,
          0.23862879258173883,
          0.08553332804967595
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "golden modulation",
      "p0": 1.5,
      "coarse": {
        "t": 12.379999999999825,
        "r": 4.454476064454027,
        "p": -0.0000048323890304247065,
        "theta": 1.37753353677911,
        "q": -0.000021525761270157055,
        "backflow": 7.567665480254413e-11,
        "maxE": 1.202811517608815e-7,
        "maxF": 0.23500576885272823,
        "total": 0.12499987971884824,
        "bath": 0.1753971182790221,
        "band": [
          0.043773828359052004,
          0.10279964676472701,
          0.02882364315524305
        ]
      },
      "fine": {
        "t": 12.37999999999978,
        "r": 4.454478963216883,
        "p": -0.000004422127928359928,
        "theta": 1.377533066510013,
        "q": -0.000019698275829533154,
        "backflow": 3.454710075632089e-11,
        "maxE": 7.458413622818405e-9,
        "maxF": 0.23500577863240132,
        "total": 0.12499999254158638,
        "bath": 0.1753971655114325,
        "band": [
          0.043773864159047805,
          0.10279965350215854,
          0.028823647850226147
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "golden modulation",
      "p0": 2,
      "coarse": {
        "t": 29.99999999999945,
        "r": 34.31382466879729,
        "p": 1.0340274759200865,
        "theta": 0.6628133401529901,
        "q": 35.48143751144086,
        "backflow": 0.00044327656067531546,
        "maxE": 2.643210782471428e-7,
        "maxF": 0.32057577090465245,
        "total": 0.9999997356789218,
        "bath": 0.4662426264129793,
        "band": [
          0.215826915020088,
          0.19875775110003827,
          0.051657960292852925
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 34.313830185657245,
        "p": 1.0340276697626563,
        "theta": 0.6628132314415577,
        "q": 35.481449867506655,
        "backflow": 0.00044326557612469405,
        "maxE": 1.629282397885845e-8,
        "maxF": 0.32057578099383327,
        "total": 0.999999983707176,
        "bath": 0.46624267372957623,
        "band": [
          0.21582693198051625,
          0.198757769204118,
          0.05165797254494198
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "golden modulation",
      "p0": 3,
      "coarse": {
        "t": 29.99999999999945,
        "r": 72.40057781505833,
        "p": 2.3368987600585136,
        "theta": 0.3687640899353552,
        "q": 169.19282052352972,
        "backflow": 0.0011733162024295171,
        "maxE": 8.866407816832123e-7,
        "maxF": 0.43576000450550945,
        "total": 3.4999991133592183,
        "bath": 0.7696419785499846,
        "band": [
          0.31937061458880084,
          0.3529131310781756,
          0.09735823288300809
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 72.40058764724465,
        "p": 2.336899092314239,
        "theta": 0.36876397868518584,
        "q": 169.19286755586353,
        "backflow": 0.0011732603388195431,
        "maxE": 5.5200308324288017e-8,
        "maxF": 0.4357600133632847,
        "total": 3.4999999447996917,
        "bath": 0.7696420334905942,
        "band": [
          0.319370625868802,
          0.3529131506281334,
          0.09735825699365888
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "nongolden modulation",
      "p0": 1.5,
      "coarse": {
        "t": 6.039999999999959,
        "r": 3.2153449183806635,
        "p": -0.0010378642959297882,
        "theta": 1.1031399974871507,
        "q": -0.0033370916898865697,
        "backflow": 1.9560139245364543e-8,
        "maxE": 1.190883484464278e-7,
        "maxF": 0.2989052804658306,
        "total": 0.12499988091165155,
        "bath": 0.22172570677450626,
        "band": [
          0.02699748220451966,
          0.16225951945234324,
          0.032468705117643354
        ]
      },
      "fine": {
        "t": 6.029999999999916,
        "r": 3.2153531741207173,
        "p": -0.0004142353256924592,
        "theta": 1.1021725158940043,
        "q": -0.001331912869298178,
        "backflow": 3.027600886400353e-9,
        "maxE": 7.3663365685039395e-9,
        "maxF": 0.2989052936052866,
        "total": 0.12499999263366343,
        "bath": 0.2217257745736705,
        "band": [
          0.026997595007584654,
          0.16225941122214102,
          0.03246876834394486
        ]
      },
      "sameHorizon": false
    },
    {
      "name": "nongolden modulation",
      "p0": 2,
      "coarse": {
        "t": 29.99999999999945,
        "r": 30.57091447857585,
        "p": 0.9286896679300244,
        "theta": 0.6919329792679997,
        "q": 28.390892415425782,
        "backflow": 0.01045543652983402,
        "maxE": 2.7537394053922526e-7,
        "maxF": 0.4097806034493076,
        "total": 0.9999997246260595,
        "bath": 0.5698374733943489,
        "band": [
          0.1812027280390931,
          0.33062358534621633,
          0.058011160009039366
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 30.570920110430507,
        "p": 0.9286898657037338,
        "theta": 0.6919328597884583,
        "q": 28.39090369179528,
        "backflow": 0.010455366869528443,
        "maxE": 1.653831760428659e-8,
        "maxF": 0.40979443331974436,
        "total": 0.9999999834616824,
        "bath": 0.569837548165316,
        "band": [
          0.18120274563893052,
          0.33062361773345617,
          0.058011184792929237
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "nongolden modulation",
      "p0": 3,
      "coarse": {
        "t": 29.99999999999945,
        "r": 69.21423011926242,
        "p": 2.2427682018025363,
        "theta": 0.3733482156616986,
        "q": 155.23147442372513,
        "backflow": 0.01792195667016158,
        "maxE": 9.085073835457536e-7,
        "maxF": 0.5581266226447342,
        "total": 3.4999990914926165,
        "bath": 0.9852032296837857,
        "band": [
          0.2835963471307756,
          0.5921541109095,
          0.10945277164351021
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 69.21424010981958,
        "p": 2.24276853908731,
        "theta": 0.37334810325851603,
        "q": 155.23152017513837,
        "backflow": 0.01792184531384281,
        "maxE": 5.565310079447272e-8,
        "maxF": 0.5581266357853599,
        "total": 3.499999944346899,
        "bath": 0.9852033260261849,
        "band": [
          0.28359635882965906,
          0.5921541442722502,
          0.10945282292427558
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "phase shifted",
      "p0": 1.5,
      "coarse": {
        "t": 10.23999999999987,
        "r": 4.370287713974713,
        "p": -0.0002630334432412807,
        "theta": 1.2183674578424941,
        "q": -0.001149531825361834,
        "backflow": 4.85667160929708e-9,
        "maxE": 1.243864625327662e-7,
        "maxF": 0.15783789791606076,
        "total": 0.12499987561353747,
        "bath": 0.17735746640062555,
        "band": [
          0.05242077710942958,
          0.10786829518490423,
          0.017068394106291823
        ]
      },
      "fine": {
        "t": 10.239999999999826,
        "r": 4.370289805525402,
        "p": -0.0002627049260740062,
        "theta": 1.2183671361958857,
        "q": -0.0011480966602825337,
        "backflow": 6.683987266168527e-9,
        "maxE": 7.631863419010898e-9,
        "maxF": 0.15784291911496798,
        "total": 0.12499999236813658,
        "bath": 0.17735753312655222,
        "band": [
          0.05242080853161723,
          0.10786832519673285,
          0.01706839939820218
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "phase shifted",
      "p0": 2,
      "coarse": {
        "t": 29.99999999999945,
        "r": 33.68017642211134,
        "p": 1.0260485536651232,
        "theta": 0.6540455043520043,
        "q": 34.55749630509352,
        "backflow": 0.005435682461175871,
        "maxE": 2.8228439308275455e-7,
        "maxF": 0.21742712403701298,
        "total": 0.9999997177156069,
        "bath": 0.474493459275383,
        "band": [
          0.23365952482440483,
          0.21017733098171473,
          0.030656603469263438
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 33.6801820780274,
        "p": 1.026048751897593,
        "theta": 0.654045396762801,
        "q": 34.55750878484369,
        "backflow": 0.005435626444972449,
        "maxE": 1.6937936941907594e-8,
        "maxF": 0.21742712013472057,
        "total": 0.9999999830620631,
        "bath": 0.4744935209296002,
        "band": [
          0.23365954450326126,
          0.21017734957860126,
          0.030656626847737657
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "phase shifted",
      "p0": 3,
      "coarse": {
        "t": 29.99999999999945,
        "r": 72.27854524972801,
        "p": 2.3397778917758623,
        "theta": 0.3662533647690796,
        "q": 169.11574222503486,
        "backflow": 0.009694426753582813,
        "maxE": 9.245555370185343e-7,
        "maxF": 0.290740494468289,
        "total": 3.499999075444463,
        "bath": 0.7629102013264648,
        "band": [
          0.35217713190333133,
          0.3522405281363774,
          0.05849254128675595
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 72.27855521472894,
        "p": 2.3397782288701454,
        "theta": 0.36625325378395235,
        "q": 169.11578990561148,
        "backflow": 0.009694449576260422,
        "maxE": 5.6578596918654966e-8,
        "maxF": 0.2907404973175092,
        "total": 3.499999943421403,
        "bath": 0.7629102805248155,
        "band": [
          0.3521771449250241,
          0.3522405448768253,
          0.0584925907229664
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "random rate",
      "p0": 1.5,
      "coarse": {
        "t": 29.99999999999945,
        "r": 8.477866854857153,
        "p": 0.05077025561702369,
        "theta": 1.4639460293099094,
        "q": 0.4304234673081903,
        "backflow": 0,
        "maxE": 1.3097367279613081e-7,
        "maxF": 0.1016479620550039,
        "total": 0.1249998690263272,
        "bath": 0.13762425282471127,
        "band": [
          0.07459439205752179,
          0.05074516141963741,
          0.01228469934755213
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 8.477875511136173,
        "p": 0.05077069808316143,
        "theta": 1.463945363946329,
        "q": 0.4304276579625225,
        "backflow": 0,
        "maxE": 7.884461736273884e-9,
        "maxF": 0.10165131463469497,
        "total": 0.12499999211553826,
        "bath": 0.1376243250377712,
        "band": [
          0.07459444999766703,
          0.05074516472273887,
          0.01228471031736533
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "random rate",
      "p0": 2,
      "coarse": {
        "t": 29.99999999999945,
        "r": 37.80592448157759,
        "p": 1.1611900562845077,
        "theta": 0.6327775983357395,
        "q": 43.89986357665093,
        "backflow": 0,
        "maxE": 2.7788747769541544e-7,
        "maxF": 0.13760422726706725,
        "total": 0.9999997221125223,
        "bath": 0.32651819779781616,
        "band": [
          0.20547461619907542,
          0.09889636342485855,
          0.02214721817388233
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 37.80592995313829,
        "p": 1.1611902477050629,
        "theta": 0.6327774980408902,
        "q": 43.8998771670049,
        "backflow": 0,
        "maxE": 1.688557249579503e-8,
        "maxF": 0.137609431847862,
        "total": 0.9999999831144275,
        "bath": 0.3265182363215406,
        "band": [
          0.20547463005583233,
          0.09889637154275215,
          0.02214723472295619
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "random rate",
      "p0": 3,
      "coarse": {
        "t": 29.99999999999945,
        "r": 75.60957142134592,
        "p": 2.449273642419813,
        "theta": 0.3625887487357257,
        "q": 185.18853039696094,
        "backflow": 0,
        "maxE": 9.1640433375062e-7,
        "maxF": 0.18629161739531472,
        "total": 3.4999990835956662,
        "bath": 0.5007033186802461,
        "band": [
          0.29385438428458327,
          0.16476406148415748,
          0.04208487291150521
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 75.60958118016131,
        "p": 2.4492739722897743,
        "theta": 0.36258863860400636,
        "q": 185.18857924029987,
        "backflow": 0,
        "maxE": 5.651970180764465e-8,
        "maxF": 0.18629206442937354,
        "total": 3.499999943480298,
        "bath": 0.5007033705778687,
        "band": [
          0.29385439347679704,
          0.16476406919823477,
          0.042084907902837095
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "uncoupled",
      "p0": 1.5,
      "coarse": {
        "t": 29.99999999999945,
        "r": 17.776382425922122,
        "p": 0.5062893155217798,
        "theta": 1.1344113423211912,
        "q": 8.999992490873506,
        "backflow": 0,
        "maxE": 1.2373803087717405e-7,
        "maxF": 0,
        "total": 0.12499987626196979,
        "bath": 0,
        "band": [
          0,
          0,
          0
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 17.77638843377623,
        "p": 0.5062895404116853,
        "theta": 1.1344110989680112,
        "q": 8.999999530316165,
        "backflow": 0,
        "maxE": 7.739609203527564e-9,
        "maxF": 0,
        "total": 0.12499999226039184,
        "bath": 0,
        "band": [
          0,
          0,
          0
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "uncoupled",
      "p0": 2,
      "coarse": {
        "t": 29.99999999999945,
        "r": 43.829208441332185,
        "p": 1.414581419853264,
        "theta": 0.6070935091497373,
        "q": 61.999983907984344,
        "backflow": 0,
        "maxE": 2.656422276592352e-7,
        "maxF": 0,
        "total": 0.9999997343577746,
        "bath": 0,
        "band": [
          0,
          0,
          0
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 43.82921365307551,
        "p": 1.4145815957828785,
        "theta": 0.6070934159729294,
        "q": 61.999998991276286,
        "backflow": 0,
        "maxE": 1.6651645839971252e-8,
        "maxF": 0,
        "total": 0.9999999833483544,
        "bath": 0,
        "band": [
          0,
          0,
          0
        ]
      },
      "sameHorizon": true
    },
    {
      "name": "uncoupled",
      "p0": 3,
      "coarse": {
        "t": 29.99999999999945,
        "r": 80.50464812896102,
        "p": 2.645809292048678,
        "theta": 0.3572552232771933,
        "q": 212.9999460727143,
        "backflow": 0,
        "maxE": 8.922696115298834e-7,
        "maxF": 0,
        "total": 3.499999107730404,
        "bath": 0,
        "band": [
          0,
          0,
          0
        ]
      },
      "fine": {
        "t": 30.00000000000189,
        "r": 80.5046576138586,
        "p": 2.6458096080674918,
        "theta": 0.3572551140980989,
        "q": 212.99999660893084,
        "backflow": 0,
        "maxE": 5.610767850328102e-8,
        "maxF": 0,
        "total": 3.499999943892326,
        "bath": 0,
        "band": [
          0,
          0,
          0
        ]
      },
      "sameHorizon": true
    }
  ]
}
```

## Manager handoff / resume

Sign-changing passive kernels do not evade the necessary Abel impedance law. The fixed-logarithmic-shift strengthening excludes every bounded positive q orbit for the specified log-periodic continuum. Next: test if nonlinear reciprocal mode coupling in smooth independently specified materials generates scale-dependent impedance without encoding modulation. Keep detector weights separate from energy transfer. Previous files, gates, protected workflows, manager board and schedules unchanged.
