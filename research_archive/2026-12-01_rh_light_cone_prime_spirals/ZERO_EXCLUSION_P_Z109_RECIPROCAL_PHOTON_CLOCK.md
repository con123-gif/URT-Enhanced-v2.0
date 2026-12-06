# P-Z109 — independent reciprocal photon drive cannot maintain a proper-time logarithmic receiver

2026-12-06. OBSTRUCTION, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the ideal point-ray model below. P1/G1 OPEN. Manager audit requested; no routine notification.

## Continuity

Read AGENTS, continuity/research protocols, leading research state/log, Cathedral CI summary checkpoint 1240 (not a verdict on this work), BOARD through M113, ZERO_EXCLUSION and LOG_TIME tails, exact P-Z108 commit 1b7be6aa04b705d621e672876b37a6db003ae928, PSI46 and PSI47. Retrieved conversation summaries of earlier signed echo work, finite-energy receiver limitations and recoil mirror clocks, not full transcripts or all auxiliary peer notes. No novelty claim. P-Z108 uses a constant laboratory force and absorption; PSI46/47 concern trapped rays and the logarithm of a geometrically expanding return interval, not receiver proper time at externally spaced incoming null fronts. Here replace the force and absorption by independently prepared opposing photon trains, freely coasting constant-rest-mass mirror and reciprocal recoil. No prescribed acceleration, no primes or fitted constants. This is not a claim to refute all physical log clocks. User's separate-project instruction supersedes Cathedral queue/registry; preserve old notes, workflows, gates and schedules.

## Exact conservation and causal constraint

Use c=1, energy units for rest mass m>0, light-travel-time units for position. Mirror initially at rest at x=t=0. Define u=t+x, v=t-x, P=E_m+p, Q=E_m-p=m²/P. Right-going drive rays arrive at v=j delta, j>=1, with lab energies a_j>=0; left-going probe rays at u=n Delta, n>=1, with energies e_n>=0. Both spacings positive, independent of mirror motion. Ray initial positions are fixed by their null fronts, not postselected. Rays pass one another freely; once reflected they escape, with no second reflection. Ideal elastic 1D collisions conserve both total energy and momentum including incident and outgoing rays. The infinite constant-drive train is an ideal limiting illumination, not finite stored energy; each finite train is closed.

At a right-going drive collision P+=2a, Q'=m²/P', and outgoing left energy (Q-Q')/2>=0. At a left-going probe Q+=2e, P'=m²/Q', outgoing right energy (P-P')/2>=0. Between collisions dv/du=m²/P² and d tau/du=m/P. In particular du/dv=P²/m². These follow from four-velocity or null-coordinate mass shell, not arithmetic. Simultaneous collisions may be ordered as probe then drive for the numerical model (physical finite-duration overlap not modeled); the bound holds under either sequential order.

Finite-energy drive: P<=m+2 sum_j a_j=:Pmax if sum finite, independently of probe energy or spacing. Therefore tau(u)>=m u/Pmax. A finite closed fixed-mass mirror with bounded total drive energy cannot produce asymptotically logarithmic proper time along uniform incoming u fronts. Even allowing an infinite train of bounded-energy drive rays at fixed v spacing does not restore log timing, because the accelerating mirror encounters its drive fronts increasingly rarely.

The latter claim has a quantitative universal bound within this model. Suppose 0<=a_j<=A, A>0. For any v'<v the cumulative upward jump of P is at most 2A((v-v')/delta+1); all probe kicks decrease P. Hence P(v')>=P(v)-2A-2A(v-v')/delta (away from jumps; either endpoint convention gives the same integral). If p=P(v)>m+2A, define L=delta(p-2A-m)/(2A)>0. Since P(v)<=m+2A(v/delta+1), L<=v. Integrating du/dv over [v-L,v] gives u>=delta[(p-2A)^3-m³]/(6A m²). For p<=m+2A the same final bound is immediate. Thus for every u>=0,

    P(u) <= 2A + (m³+6 A m² u/delta)^(1/3),
    tau(u) >= integral_0^u m/[2A+(m³+6 A m² w/delta)^(1/3)] dw.

In particular liminf tau(u)/u^(2/3) >= (3m/2)(delta/(6A m²))^(1/3) >0. This rules out tau(n Delta)=O(log n), even with arbitrary braking probes and bounded positive random drive fluctuations, without assuming any arithmetic law. The power 2/3 is sharp: transparent probes and constant drive a_j=A give after j drive collisions P_j=m+2Aj, u_j=delta sum_{k=0}^{j-1}P_k²/m², tau_j=delta sum_{k=0}^{j-1}P_k/m. Consequently P(u)~(6Am²u/delta)^(1/3) and tau(u)~(3m/2)(delta/(6Am²))^(1/3)u^(2/3), also between events by the relative vanishing of individual increments. The force in P-Z108 cannot be identified with constant incident lab photon energy flux.

Power-law drive a_j=A j^(-alpha), transparent probes: for 0<=alpha<1, P_j~C j^(1-alpha), C=2A/(1-alpha), u_j~delta C² j^(3-2alpha)/(m²(3-2alpha)), tau_j~delta C j^(2-alpha)/(m(2-alpha)). The proper-time power is (2-alpha)/(3-2alpha) >=2/3. At alpha=1 P_j~2A log j, u_j~delta(2A/m)² j(log j)², tau_j~delta(2A/m)j log j, so tau(u)~m u/(2A log(u/delta)); alpha>1 gives finite drive and linear asymptotics for transparent probes. At no point is the golden ratio or RH inserted. Constant braking probe profile is only a finite numerical control here; no analytic terminal-state theorem asserted.

Physical discriminator: launch independently calibrated, oppositely traveling pulse trains toward a freely moving reflecting body, record arrival count, proper time, incident/reflected energies and mirror momentum. Vary drive spacing and energy envelope without feedback, compare transparent/negligibly coupled probe and strongly reflecting probe. Constant drive with negligible probe recoil predicts tau vs uniform incoming u count power 2/3, not log, with prefactor fixed by measured rest mass, drive spacing, pulse energy. Turning drive off predicts a linear late-time lower bound, exact linear slope with transparent probes. No universal clock exponent beyond the stated class. Finite beam length, transverse escape, finite pulse width, dispersion, deformation, imperfect reflection and internal excitation not modeled; no lab validation. A moving mirror can still exhibit logarithmically growing *logarithms of return gaps*, as PSI46/47 already show, without contradicting this actual proper-time result.

## Executed certificate

JS numerical sandbox. 21 trajectories, each 200000 uniform probe-front events (4.2 million total), with exact inertial flights and exact elastic maps; three drive spacings .4,.7,1.4; Delta=.5, m=1, A=.03. Profiles flat, power .5/1.5, constant braking probes, 1/n braking, 1/n² braking with bounded seeded drive jitter, and 200-drive finite reservoir. These parameters, profile choices and seed are investigator-selected, not fitted. All programmed assertions passed. Maximum normalized null energy/momentum ledger discrepancy 1.5058154889476565e-12 (also includes mass shell); maximum observed ratio P/upper_bound .999156649810632. No independent numerical algorithm, laboratory measurement or CI replay. For the infinite-train cases only the executed finite prefixes are simulated; no assumption of infinite available physical energy. Control input energies are not matched; this is deliberate variation of energy supply/illumination. For random drive Amax=1.5A, otherwise Amax=A; no reliance on randomness for theorem.

At delta=.7 and u=100000 (200000 probes):
| drive / probe | tau | P | drive count | input drive energy | log2[tau(100000)/tau(50000)] |
|---|---:|---:|---:|---:|---:|
| flat / transparent | 5076.613153 | 29.5 | 475 | 14.25 | .667549 |
| n^(-.5) / transparent | 15673.548677 | 8.331543 | 3822 | 3.66577155 | .767404 |
| n^(-1.5) / transparent | 86504.414082 | 1.1563755 | 106900 | .07818775 | .999623 |
| flat / flat | 55277.540199 | 1.831812 | 43657 | 1309.71 | .999876 |
| flat / n^(-1) | 5355.262521 | 27.304954 | 517 | 15.51 | .682124 |
| jittered flat / n^(-2) | 5067.976248 | 29.631227 | 475 | 14.319632 | .664852 |
| 200 drive pulses / transparent | 8015.701231 | 13 | 200 | 6 | .942938 |

Finite-reservoir control had exact measured late interval slope 1/13 to within 1e-10. Flat transparent leading coefficient agreement checked within 4% and exponent within .02 in all three spacings. These finite observations are not substitutes for the analytic inequality. No zeta spectrum or prime amplitudes emerged or were tested as a fit.

Executed replay (use console.log instead of text in Node):
~~~javascript
function run(N,d,D,A,alpha,E,beta,seed=0,K=Infinity) {
 let P=1,Q=1,u=0,v=0,tau=0,j=0,n=0,ain=0,aout=0,ein=0,eout=0,err=0,bd=0,rows={};
 const amax=A*(seed?1.5:1);
 let rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return .5+seed/4294967296};
 while(n<N){
  let V=j<K?(j+1)*d:Infinity,U=(n+1)*D;
  let du=(V-v)*P*P,dp=U-u;
  if(du<dp){
   let dv=V-v;u+=du;v=V;tau+=dv*P;
   j++;let a=A*j**(-alpha)*(seed?rnd():1),q0=Q;
   P+=2*a;Q=1/P;ain+=a;aout+=(q0-Q)/2;
  }else{
   u=U;v+=dp/(P*P);tau+=dp/P;n++;
   let e=E*n**(-beta),p0=P;
   Q+=2*e;P=1/Q;ein+=e;eout+=(p0-P)/2;
   if([1000,10000,100000,N].includes(n))rows[n]={u,v,tau,P,j,ain,ein};
  }
  err=Math.max(err,Math.abs(P-1-2*ain+2*eout)/(1+2*ain+2*eout),Math.abs(Q-1-2*ein+2*aout)/(1+2*ein+2*aout),Math.abs(P*Q-1));
  let bound=2*amax+Math.cbrt(1+6*amax*u/d);
  bd=Math.max(bd,P/bound);
  if(P>bound+1e-8||P>1+2*ain+1e-8)throw Error('boost bound');
 }
 if(err>1e-10)throw Error('ledger '+err);
 return {d,D,A,alpha,E,beta,K:K===Infinity?'inf':K,rows,err,bd};
}
let out=[];
for(let d of [.4,.7,1.4])for(let [alpha,E,beta,seed,K] of [[0,0,0,0,Infinity],[.5,0,0,0,Infinity],[1.5,0,0,0,Infinity],[0,.002,0,0,Infinity],[0,.002,1,0,Infinity],[0,.002,2,109,Infinity],[0,0,0,0,200]])out.push(run(200000,d,.5,.03,alpha,E,beta,seed,K));
for(let z of out){
 let r=z.rows[200000],r0=z.rows[100000],s=Math.log(r.tau/r0.tau)/Math.log(2);
 z.slope=s;
 if(z.alpha===0&&z.E===0&&z.K==='inf'){let pred=1.5*(z.d/(6*z.A))**(1/3)*r.u**(2/3);if(Math.abs(r.tau/pred-1)>.04||Math.abs(s-2/3)>.02)throw Error('flat asymptotic '+JSON.stringify(z));}
 if(z.K===200 && (r.j!==200||Math.abs((r.tau-r0.tau)/(r.u-r0.u)-1/13)>1e-10))throw Error('finite');
}
console.log({count:out.length,maxerr:Math.max(...out.map(x=>x.err)),maxbound:Math.max(...out.map(x=>x.bd)),central:out.filter(x=>x.d===.7)});
~~~

RESUME HERE: manager audit requested for causal bound and scope; coordinate Log Time/Spiral Interactions, do not edit their notes. This is a narrow exclusion of uniform-null-front proper-time log clocks with passive finite-mass receivers and bounded incident drive, not a falsification of RH as physical law. Stop repetitive receiver variants unless a new independently motivated mechanism escapes the bound. Next distinct candidate: local conservative branching dynamics generating multiplicative event-counting rather than a preloaded train or moving clock; check prior branching/return reports first. No user notification, no old work or schedules altered.
