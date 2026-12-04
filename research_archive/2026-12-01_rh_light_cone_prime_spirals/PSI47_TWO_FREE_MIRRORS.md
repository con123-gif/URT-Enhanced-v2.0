# PSI47 — 2026-12-04 — two free mirrors: invariant-mass controlled logarithmic clock

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this ideal relativistic ray model. P1/G1 OPEN. No fundamental physical discovery notification. Manager handoff at end.

Preflight: AGENTS 8db0201d, continuity 61459cfd, research state d5399d3e, log 65e391bc, protocol ca67d897, BOARD 10d97b0b (M57 tail, spiral lane retains continuum branching/return flux), main SPIRAL_INTERACTIONS 63cdcb79, PSI46 full diff at 9686801826dc1d7997a6780a90255f2dcb633998. PSI46 fixed wall supplies momentum; remove that premise here. Current board's chiral wave force exclusion is a different mechanism. Full historic conversations, auxiliary peer notes and latest CI verdict not exhaustively recovered. No exhaustive literature novelty claim. User's separate-project instruction overrides Cathedral queue/registry changes. No protected files, schedules or prior results changed.

## 1. Closed system and independently generated delays

Use c=1 (mass quantities stand for rest energy; positions in light travel time units). Two finite rest masses m (left), r (right), positive massless ray energy e. Perfect elastic, instantaneous, one-dimensional specular collisions; no other forces, photon production, finite bandwidth or external momentum reservoir. Work in total center-of-momentum frame. At the nth right collision immediately before reflection, let p,q be the right and left signed mechanical momenta, a=(sqrt(r²+p²)+p)/r, b=(sqrt(m²+q²)-q)/m, L>0 the simultaneous separation. Photon is rightward. Total energy H=sqrt(r²+p²)+sqrt(m²+q²)+e and total momentum p+q+e=0. Hence the light-cone conservation laws are

    r a + m/b + 2e = H,
    r/a + m b = H.

After right reflection, a'=a+2e/r and leftward energy f=e/(a a'). After left reflection, b'=b+2f/m and rightward energy e'=f/(b b'). These follow directly by conserving both light-cone components at each collision; neither boundary is fixed. At next right collision the state is (a',b',e'). Between collisions both mirrors move inertially. The right velocity is (a'²-1)/(a'²+1), the old left velocity (1-b²)/(1+b²), and the new left velocity (1-b'²)/(1+b'²). Null interception yields the two-flight times and gap:

    t1=L(1+b²)/2,
    L1=L a'²(1+b²)/(1+a'²),
    t2=L1(1+a'²)/2,
    D=t1+t2=L(1+b²)(1+a'²)/2,
    L'=L (a'b')²(1+b²)/(1+b'²).

D is the actual COM clock interval between right collision events, not a prescribed log coordinate. Products of the positive gap factors ensure all subsequent collisions occur in finite time and correct order, even when one mirror initially approaches. Restoring units, D=L_physical(1+b²)(1+a'²)/(2c).

Combining the recoil and flight maps gives the exact invariant

    I = e L (1+b²)/(ab),
    e D = I ab(1+a'²)/2.

I has dimensions energy times time. Both factors are experimentally distinguishable; e is incident ray energy, D the following full roundtrip duration. The sum of mechanical energy gains on that roundtrip is exactly e-e'; no outgoing radiated flux, because perfect reflection traps the ray. Work is supplied only by the decaying ray energy.

## 2. Invariant mass fixes the scaling parameter, not a golden selector

Eliminate b=(H-r/a)/m. The closed return map is

    a'= ((H²-m²)a-Hr)/(r(Ha-r)).

Its two fixed points A and A^-1 satisfy A+A^-1=(H²+r²-m²)/(rH). Since H>m+r and e>0, the sum exceeds 2 and A>1. The allowed a lies strictly between A^-1 and A: denominator Ha-r>0 from b>0, and a'-a>0 from e>0, so the quadratic sign gives the interval. The derivative of this map is m²/(Ha-r)²; set B=(H-r/A)/m, R=AB>1. At the limit both mirrors separate, with equal and opposite momenta in the COM frame. The invariant-mass relation is

    R+R^-1=(H²-r²-m²)/(rm).

Proof: at zero ray energy the two massive momenta have relative rapidity log R, so squaring their summed four-momentum gives the identity; also follows by multiplying the two limiting light-cone equations. B>1 because p_R>0 and p_L=-p_R at the upper root. Define z=(a-A)/(a-A^-1), lambda=R^-2, ell=2 log R. The fractional-linear map fixes A and A^-1, hence z'=lambda z by conjugation and the derivative at A. Thus z_n=z_0 lambda^n<0,

    a_n=A+(A-A^-1)z_n/(1-z_n),
    e_n=(r/2)(A-A^-1)(z_(n+1)-z_n)/[(1-z_n)(1-z_(n+1))].

Both are exact, and b_n is a smooth rational function of a_n near A. No collision accumulation: e_n~C lambda^n, L_n~C_L lambda^-n, D_n~C_D lambda^-n by the invariant (positive constants); the times sum to infinity. Specifically D_(n+1)/D_n -> R² and e_(n+1)/e_n -> R^-2. The invariant extends PSI46 to a system conserving BOTH total energy and total momentum. The exponent is independent of the mass ratio in this ideal model, whereas the log ladder spacing is not: ell=2 arcosh((H²-r²-m²)/(2rm)). If both masses are held fixed, ell increases continuously from zero to infinity with H. The golden ratio is obtained only by preparing H²=r²+m²+2rm cosh(log(phi)/2); no dynamically preferred value. No primes were used.

## 3. Signed cross terms and the observable-dependent pole line

Let y_n=log(D_n/D_0). From the exact solution y_n=n ell+c0+O(lambda^n), e_n/e_0=C0 lambda^n(1+O(lambda^n)). Thus the normalized readout A_N(w)=N^-1 sum exp(i w y_n) differs from the phase-shifted geometric comb by O_w(N^-1); the bound follows by summing the absolute exponential corrections. Its limit is exp(i w c0) if w ell is an integer multiple of 2pi, zero otherwise. For two preparations the signed cross term is 2 Re(A_N,1 conjugate(A_N,2)); it vanishes asymptotically unless both combs resonate. For a continuum of initial invariant masses with a density and fixed masses, the exceptional H at each w!=0 are countable. The ensemble mean of the comb and the mean squared normalized comb both tend to zero by dominated convergence (|A_N|<=1). This statement concerns the normalized logarithmic readout, not a claim that physical radiation power vanishes. Continuous initial conditions do not robustly retain the discrete comb in an unconditioned ensemble.

For any chosen measurement exponent alpha>0,

    F_alpha(s)=sum (e_n/e_0)^alpha exp(s y_n)
              = C0^alpha exp(s c0)/(1-exp((s-alpha)ell)) + analytic remainder

on Re(s)<alpha+1, initially defined by an absolutely convergent sum for Re(s)<alpha. Proof: subtract the leading geometric term; the local uniform remainder is O_K(exp((Re(s)-alpha-1)n ell)), so converges normally. Poles on Re(s)=alpha are simple, residues nonzero. In particular the energy norm sqrt(e) yields Re(s)=1/2; energy yields 1, and energy per interval yields exponent 2. A closed relativistic system with no external momentum source therefore produces both a log clock and an observable-dependent half-line without arithmetic. This is a model-specific counterexample to inferring RH from those features alone, not a disproof of RH or a new universal physical law. The comb is in log of measured intervals, not the temporal Fourier spectrum of a classical optical field. The energy norm is not a calibrated electric-field peak.

## 4. Executed numerical certificate

JS tool runtime: 16 preparations at 80 and 160 full roundtrips (32 trajectories) and two additional 160-roundtrip readout evaluations. Total 8320 individual collision events. Update actual mechanical momentum with both impulses and null-ray flight intersections; compare with cross-ratio solution, measured interval, conservation, invariant. Two masses genuinely free; unequal masses, opposite initial momentum, eight seeded random preparations, two deliberately golden-prepared masses and 20% energy detuning. Synthetic receiver nulls: generic power-law gaps and randomly perturbed log increments (not autonomous alternate dynamics). No fitted constants. All programmed assertions passed.

Maximum errors (in code order): energy/COM momentum normalized 3.5295955671584263e-16; invariant relative 1.0103029524088925e-13; exact energy/rapidity relative 5.508926648190027e-13; flight formula 9.992007221626409e-16; intermediate energy/momentum 3.915941524588959e-16; energy-delay identity relative 1.0147438445073931e-13. At N=160, generic equal masses e0=.12 ratio 4.133016257419578, energy ratio .24195404462898099; unequal masses (m,r)=(2,1) ratio 3.3592346965054776 and (1,2) ratio 3.417633123590039 (different H). Golden prepared equal/unequal both 1.618033988749896 within floating point; detuned equal masses 1.6946112600420868. Eight random controls ratio range [2.8810767730579188,5.58203305979653]. At golden log frequency the golden amplitude .9577928643479948, detuned .030553818823501055, random-walk .08548682038112085, power-law .06336950501089567. Absolute signed golden/detuned cross term bounded by twice their amplitude product. Finite readouts only; analytic asymptotics above independent of finite fits.

Exact executed reproduction (replace final text(run()) with console.log(JSON.stringify(run())) in Node):
~~~javascript
function run(){
const phi=(1+Math.sqrt(5))/2;
function simulate(m,r,e,p,N){
 let q=-p-e,H=Math.hypot(r,p)+Math.hypot(m,q)+e;
 let C=(H*H-r*r-m*m)/(2*r*m),R=C+Math.sqrt((C-1)*(C+1)),ell=2*Math.log(R),lam=1/(R*R);
 let K=(H*H+r*r-m*m)/(r*H),A=(K+Math.sqrt((K-2)*(K+2)))/2,B=(H-r/A)/m;
 let a0=(Math.hypot(r,p)+p)/r,b0=(Math.hypot(m,q)-q)/m,e0=e;
 let z0=(a0-A)/(a0-1/A),I=e*(1+b0*b0)/(a0*b0),L=1,ys=[],err=[0,0,0,0,0,0],last=0,firstD=0,lastE=e;
 for(let n=0;n<N;n++){
   let gr=Math.hypot(r,p),gl=Math.hypot(m,q),a=(gr+p)/r,b=(gl-q)/m,z=z0*Math.exp(-ell*n),zp=z*lam;
   let ae=A+(A-1/A)*z/(1-z),ee=r/2*(A-1/A)*(zp-z)/((1-z)*(1-zp));
   err[0]=Math.max(err[0],Math.abs(gr+gl+e-H)/H,Math.abs(p+q+e)/H);
   err[1]=Math.max(err[1],Math.abs(e*L*(1+b*b)/(a*b)/I-1));
   err[2]=Math.max(err[2],Math.abs(e/ee-1),Math.abs(a/ae-1));
   let ap=a+2*e/r,ep=e/(a*ap),pp=p+e+ep,vr=pp/Math.hypot(r,pp),vl=q/gl;
   let t1=L/(1+vl),L1=L+(vr-vl)*t1;
   let bp=b+2*ep/m,epp=ep/(b*bp),qp=q-ep-epp,vlp=qp/Math.hypot(m,qp);
   let t2=L1/(1-vr),L2=L1+(vr-vlp)*t2,D=t1+t2;
   if(n===0)firstD=D;
   ys.push(Math.log(D/firstD));
   err[3]=Math.max(err[3],Math.abs(D/(L*(1+b*b)*(1+ap*ap)/2)-1),Math.abs(L2/L/(ap*ap*bp*bp*(1+b*b)/(1+bp*bp))-1));
   err[4]=Math.max(err[4],Math.abs(Math.hypot(r,pp)+gl+ep-H)/H,Math.abs(pp+q-ep)/H);
   err[5]=Math.max(err[5],Math.abs(e*D/(I*a*b*(1+ap*ap)/2)-1));
   last=L2/L;lastE=epp/e;p=pp;q=qp;e=epp;L=L2;
 }
 function amp(w,arr=ys){let a=0,b=0;for(const y of arr){a+=Math.cos(w*y);b+=Math.sin(w*y)}return Math.hypot(a,b)/arr.length}
 if(Math.max(...err)>1e-8||Math.abs(last/(R*R)-1)>1e-8||Math.abs(lastE/lam-1)>1e-8)throw Error(JSON.stringify({m,r,e0,N,err,last,R,lastE,lam}));
 return {m,r,e0,N,H,R,ell,ratio:last,energyRatio:lastE,on:amp(2*Math.PI/ell),off:amp(.73*2*Math.PI/ell),gold:amp(2*Math.PI/Math.log(phi)),err,ys,amp};
}
let seed=471204;function rng(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
function prep(m,r,L){let H=Math.sqrt(r*r+m*m+2*r*m*Math.cosh(L/2)),x=H-r;return (x*x-m*m)/(2*x)}
let sets=[[1,1,.12,0],[2,1,.12,0],[1,2,.12,0],[1,1,.1,-.35],[1,1,.1,.35],[1,1,prep(1,1,Math.log(phi)),0],[2,1,prep(2,1,Math.log(phi)),0],[1,1,1.2*prep(1,1,Math.log(phi)),0]];
for(let k=0;k<8;k++)sets.push([.5+2*rng(),.5+2*rng(),.03+.2*rng(),-.35+.7*rng()]);
let rows=[];for(let N of [80,160])for(let v of sets){let {ys,amp,...row}=simulate(...v,N);rows.push(row)}
let g=simulate(...sets[5],160),d=simulate(...sets[7],160),w=2*Math.PI/Math.log(phi),rand=[],z=0;
for(let i=0;i<160;i++){rand.push(z);z+=Math.log(phi)*(.5+rng())}
return {count:rows.length,events:rows.reduce((s,r)=>s+2*r.N,0)+640,maxErr:Array.from({length:6},(_,j)=>Math.max(...rows.map(r=>r.err[j]))),selected:rows.slice(16,24),randomRatioRange:[Math.min(...rows.slice(24).map(r=>r.ratio)),Math.max(...rows.slice(24).map(r=>r.ratio))],control:{gold:g.gold,detuned:d.gold,randomWalk:g.amp(w,rand),power:g.amp(w,rand.map((_,i)=>1.37*Math.log(i+1)))}};
}
console.log(JSON.stringify(run()));
~~~

## 5. Manager handoff / next

Falsifiable prediction: measure H in COM, independent mirror rest masses and successive return intervals/energies. Test D_(n+1)/D_n -> exp(2 arcosh((H²-r²-m²)/(2rm))) and the exact energy-delay invariant, while detuning H. This is a no-fit kinematic prediction conditional on ideal elastic point-ray reflections. A realistic detector cannot repeatedly absorb the trapped ray; laboratory comparison would need non-destructive measurements, finite pulse width, reflection loss, relativistically relevant recoil and controls. No lab validation, independent audit or exhaustive novelty check. Both physical and synthetic controls are investigator-selected; the golden ratio is deliberately prepared only as a control. No prime statistics, no RH amplitudes and no fundamental discovery. The removal of the external momentum reservoir does not cure the continuously variable comb or observable-dependent half-line, so retire this proposed unique-selection mechanism. No notification warranted.

RESUME HERE: next distinct model should admit physically measured escape/return flux (not perfect reflection): add a partially transmitting boundary with energy/momentum-conserving recoil for each outgoing/incoming packet, accounting for transmission and wave/photon number assumptions, and ask whether branching changes the continuously variable scaling. Do not repeat fixed-wall or two-free-mirror perfect reflection. Manager board unchanged; this file is the lane handoff.