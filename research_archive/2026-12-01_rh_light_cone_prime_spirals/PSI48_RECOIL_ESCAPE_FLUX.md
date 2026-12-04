# PSI48 — 2026-12-04 — recoil with probabilistic transmission, joint return/escape ledger

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this conditional stochastic ray model; P1/G1 OPEN. No fundamental discovery notification. Manager handoff below.

Preflight: root AGENTS read; RESEARCH_STATE d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cfd, board M58, SPIRAL_INTERACTIONS 63cdcb79, PSI47 full commit diff 8ad623e35ee5fc2c1f6304829cd6686447bf9bfb. Prior PSI47 is the perfectly reflecting two-free-mirror model; PSI46 had external momentum reservoir. Main spiral file's saddle recurrence is distinct. No lane reassignment or old queue/registry edits under user's separate project directive. Full historical conversations, auxiliary peer files, CI and exhaustive novelty search not recovered. No assertion of literature novelty. Directory-local AGENTS lookup returned 404; root rules apply.

## 1. Physical model and assumptions
One massless point ray, two free finite-mass mirrors, c=1, COM initial frame. At an encounter the photon either transmits unchanged (no impulse, leaves forever), or reflects with exact recoil, conserving total energy and momentum in each branch. Assume independent random outcome conditional on current incident energy in mirror's instantaneous rest frame. This is a phenomenological stochastic scattering model, not a derivation of a microscopic coherent beam splitter; one photon only, no simultaneous pulses or interference between histories. Transmission probability law calibrated separately in principle; no prime inputs or fitted constants. In the all-reflection conditional trajectory, use PSI47 variables m,r,e,p,q,L,a,b,ap,bp, f,ep,D:
a=(sqrt(r²+p²)+p)/r, b=(sqrt(m²+q²)-q)/m,
ap=a+2e/r, f=e/(a ap), pp=p+e+f,
bp=b+2f/m, ep=f/(b bp), qp=q-f-ep.
D=L(1+b²)(1+ap²)/2 and L'=L (ap bp)²(1+b²)/(1+bp²).
Mirror rest frame incoming energies are e/a and f/b, by the Lorentz Doppler factors. For physical length use L/c in time expressions, and energies/masses are rest energies. Right and left escape have signs + and - respectively. If transmitted unchanged, other bodies' momenta remain unchanged and photon can never be overtaken; if reflected, prior identities apply. The COM conservation checks below are for reflected trajectories; transmission branch conservation is algebraically trivial given unchanged momenta. No assumption of constant optical field peak from photon energy.

## 2. Exact joint probability and energy ledger
Let S_n be probability of reaching the nth right encounter. Let u_n, v_n be right and left transmission probabilities evaluated along the deterministic surviving branch. Then
    S_(n+1)=S_n(1-u_n)(1-v_n),
    Q_n^+=S_n u_n, Q_n^-=S_n(1-u_n)v_n,
    F_n=Q_n^+ e_n+Q_n^- f_n,
    P_n=Q_n^+ e_n-Q_n^- f_n.
Here F_n is expected escaped energy in the pair of encounters, P_n the signed outgoing momentum in c=1 units (divide by c to restore). The reflected branches deliver mechanical work
    W_n=S_n(1-u_n)(e_n-f_n)+S_n(1-u_n)(1-v_n)(f_n-e_(n+1)).
Work may have either sign in an individual reflection; telescoping gives the exact expected ledger
    F_n+W_n+S_(n+1)e_(n+1)=S_n e_n.
Thus sum over n plus remaining expected ray energy equals e_0. Sum Q plus survival probability equals 1. Each escaped photon carries precisely its signed momentum; final mechanical momentum is its negative, or minus the surviving photon's momentum. Energy and momentum here include the exterior photon, not an open system falsely treated as closed.

## 3. Distinct escape universality classes
By PSI47 along the surviving path, D_n~d exp(n ell), e_n~E exp(-n ell), f_n~E/A² exp(-n ell), a_n→A>1, b_n→B>1, with ell=2 arcosh((H²-r²-m²)/(2rm))>0. H is the conserved total COM energy along the reflection history. Physical elapsed time at the nth right hit is asymptotically D_n/(exp(ell)-1), so the exponents in D are also exponents in elapsed time. The left encounter occurs at an asymptotically fixed positive fraction of the corresponding interval.

Case A: constant independent transmission u,v in [0,1), at least one positive. Then S_n=[(1-u)(1-v)]^n, S_infinity=0, and F_n~C D_n^(-alpha), alpha=1-log((1-u)(1-v))/ell>1. C>0. Probability of escape in a roundtrip bin has exponent alpha-1; dividing the energy by bin width gives exponent alpha+1. Root of expected bin energy yields alpha/2, not generally 1/2. Note this is a bin-averaged quantity, not coherent electric-field amplitude.

Case B: low-energy transparency u_n~c_R (e_n/a_n)^beta, v_n~c_L (f_n/b_n)^beta, beta>0, positive constants with units energy^-beta; all finite-hit probabilities strictly below one. Then sum(u_n+v_n)<infinity and infinite product S_infinity>0 (log(1-x)=-x+O(x²) at small x, finite initial factors nonzero). F_n~C D_n^(-(1+beta)), C>0, and Q_n^++Q_n^-~C' D_n^-beta. Thus nonzero probability of infinitely many reflections at unbounded times coexists with zero limiting expected trapped energy. The tail of eventual escape probability after n (subtracting S_infinity) is O(D_n^-beta), whereas surviving photon energy is O(D_n^-1). There is no contradiction with energy conservation: work transfers the ray's energy into mirror kinetic energy. The spectral exponent of escaping energy is 1+beta, different from that of conditional return energy. With the phenomenological delta-barrier-like probability T(x)=x²/(1+x²), x=rest-frame incident energy/g, beta=2, the escaping energy exponent is 3; constant probability controls and generic powers yield other exponents. No derivation of this transmission probability for a finite-mass quantum scatterer is claimed; recoil kinematics and prescribed probability are separate.

In both classes the logarithmic interval spacing remains the continuously initial-energy-dependent ell. Partially transmitting boundaries therefore do not select a fixed arithmetic spacing or half exponent under these hypotheses. A mixture over preparations also retains PSI47's non-universal spacing. This is a scoped obstruction, not a disproof of the overarching physical hypothesis. A genuinely coherent multi-ray interaction with mechanical recoil and interference between histories is still untested.

## 4. Executed certificate
JS tool runtime, 8 preparations (including 4 seeded random, unequal masses, deliberately golden-prepared H and 20% initial photon energy detuning) × 6 laws × 90 roundtrips = 48 conditional trajectories and 8640 encounter updates. 960000 independent pseudorandom draws of first exit from exact finite discrete probability laws, not independent time-integration trajectories. Power-law controls beta=.5,1.3; quadratic low-energy transparency control beta=2; constant .1,.3; opaque control. All programmed assertions passed. No resolution claim beyond exact collision update and finite horizon; asymptotic assertions rely on analytic proof, not fits. Late energy bins are computed directly to avoid subtractive cancellation. The program checks probability conservation, expected energy ledger, and energy and momentum along surviving path. The signed outgoing momentum is recorded, not independently Monte Carlo audited; no claim of such an audit.

Max normalized COM energy/momentum residual 2.951079913470731e-16; energy ledger 1.4067386758699583e-15; probability ledger 9.992007221626409e-16; maximum MC absolute probability discrepancy .007723352544430351. Generic equal masses e0=.12: ell=1.4190074690857546; constant .1/.3 exponents 1.1484988880653444/1.502710453199423; quadratic exponent 3; beta=.5,1.3 exponents 1.5,2.3. Quadratic survival range over 8 preparations [.3152406118922859,.9735121507020942] at 90 cycles, not numerically asserted equal to infinite limit. Golden-prepared ell=.4812118250596038, constant .1/.3 exponents 1.4378966192062141/2.482403072262631; quadratic exponent still 3. Generic quadratic expected escaped fraction .3830530025664212, expected mechanical work .6169469974335784; golden quadratic fractions .02163731259504865/.978362687404951. Golden preparation selected by investigator; no selection by dynamics. No arithmetic observables built in.

Exact executed JS reproduction:
~~~javascript
function run(){
let seed=481204;const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
const phi=(1+Math.sqrt(5))/2;let max=[0,0,0,0],rows=[],events=0,samples=0;
function calc(m,r,e,p,kind,g,N){
 let q=-p-e,H=Math.hypot(r,p)+Math.hypot(m,q)+e,e0=e,L=1,S=1,Eout=0,Pout=0,work=0,probs=[],late=[],R0=(H*H-r*r-m*m)/(2*r*m),R=R0+Math.sqrt((R0-1)*(R0+1)),ell=2*Math.log(R);
 function event(E,sgn,a,Ef){let u=E/a/g;let T=kind==="constant"?g:kind==="opaque"?0:kind==="transparent"?u>=1?1/(1+1/u**2):u*u/(1+u*u):u**kind/(1+u**kind);
  let W=S*T;probs.push(W);Eout+=W*E;Pout+=W*sgn*E;work+=S*(1-T)*(E-Ef);S*=1-T;return T}
 for(let n=0;n<N;n++){
  let a=(Math.hypot(r,p)+p)/r,b=(Math.hypot(m,q)-q)/m,ap=a+2*e/r,f=e/(a*ap),pp=p+e+f,bp=b+2*f/m,ep=f/(b*bp),qp=q-f-ep;
  let D=L*(1+b*b)*(1+ap*ap)/2,S0=S,E0=Eout,T1=event(e,1,a,f),T2=event(f,-1,b,ep);
  let flux=Eout-E0;
  flux=S0*(T1*e+(1-T1)*T2*f);
  late.push({D,e,S:S0,flux,T1,T2});
  max[0]=Math.max(max[0],Math.abs(H-Math.hypot(r,pp)-Math.hypot(m,qp)-ep)/H,Math.abs(pp+qp+ep)/H);
  max[1]=Math.max(max[1],Math.abs(Eout+work+S*ep-e0)/e0);
  L*=ap*ap*bp*bp*(1+b*b)/(1+bp*bp);e=ep;p=pp;q=qp;events+=2;
 }
 let l=late.at(-1),k=late.at(-2),slope=l.flux>0&&k.flux>0?-Math.log(l.flux/k.flux)/Math.log(l.D/k.D):null;
 let pred=kind==="constant"?1-2*Math.log(1-g)/ell:kind==="opaque"?null:kind==="transparent"?3:1+kind;
 if(pred!==null&&Math.abs(slope-pred)>1e-7)throw Error(JSON.stringify({kind,slope,pred,m,r,g,ell}));
 let prob=probs.reduce((a,b)=>a+b,0);max[2]=Math.max(max[2],Math.abs(prob+S-1));
 let hits=0;for(let j=0;j<20000;j++){let u=rng(),v=0;for(let w of probs){v+=w;if(u<v){hits++;break}}}samples+=20000;
 let mc=hits/20000;max[3]=Math.max(max[3],Math.abs(mc-prob));if(Math.abs(mc-prob)>0.025)throw Error("MC");
 return {kind,g,m,r,ell,slope,pred,S,Eout:Eout/e0,work:work/e0,mc,prob,Pout};
}
function prep(m,r,L){let H=Math.sqrt(r*r+m*m+2*r*m*Math.cosh(L/2)),x=H-r;return (x*x-m*m)/(2*x)}
let sets=[[1,1,.12,0],[2,1,.12,0],[1,1,prep(1,1,Math.log(phi)),0],[1,1,1.2*prep(1,1,Math.log(phi)),0]];
for(let i=0;i<4;i++)sets.push([.7+rng(),.7+rng(),.08+.1*rng(),-.2+.4*rng()]);
for(let set of sets)for(let [kind,g] of [["opaque",1],["constant",.1],["constant",.3],["transparent",.2],[.5,.2],[1.3,.2]])rows.push(calc(...set,kind,g,90));
if(max[0]>1e-12||max[1]>1e-11||max[2]>1e-12)throw Error(JSON.stringify(max));
return {count:rows.length,events,samples,max,selected:rows.slice(0,6).concat(rows.slice(12,18)),survivalRange:[Math.min(...rows.filter(x=>x.kind==="transparent").map(x=>x.S)),Math.max(...rows.filter(x=>x.kind==="transparent").map(x=>x.S))]};
}
console.log(JSON.stringify(run()));
~~~

## 5. Manager handoff / next
Falsifiable test within stochastic-ray regime: independently calibrate rest-frame transmission against incident frequency, mirror masses and COM initial H, then measure first-exit time and energy per independent reset plus final mechanical kinetic energy. Detune transmission and H; compare escape exponent and surviving-photon return exponent using both observation bins and absolute time; check residual work ledger and signed escape direction. Finite detection window cannot distinguish nonzero infinite survival from arbitrarily long escape without model assumptions. Finite pulse bandwidth, real mirror internal excitations, coherent histories and microscopic recoil-dependent probabilities require a different model. No lab data or independent audit. Result rejects unique half exponent from this joint escape mechanism, but is a conventional conditional consequence of Doppler recoil and survival products, not a substantial new fundamental discovery. No notification warranted.

RESUME HERE: move from incoherent independent escape outcomes to an autonomous coherent scattering model with a movable boundary and two simultaneously incident channels, with energy-resolved outgoing recoil sidebands and signed interference term. Check whether which-path mechanical recoil suppresses cross terms; use a unitary energy/momentum conserving microscopic scattering rule rather than imposing geometric return or fixed transmission probabilities. Compare with incoherent limit and power-law/random geometry. Avoid repeating earlier dark-state or fixed-wall models. Board unchanged; this note is manager handoff. No old gates/workflows/schedules changed.
