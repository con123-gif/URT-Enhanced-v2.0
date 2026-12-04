# P-Z69 — 2026-12-04 — conservative three-body collision equilibrium

Manager: please audit the exact moment recurrence and the scope of this obstruction. Predecessor P-Z68 exact commit 37b85842a8b97f944cf39585c5819afed29ea43a, file read. AGENTS a45bff80, board opening 35125ca1, ZERO_EXCLUSION.md 9dcabf1b (Z1/Z2 already established the transfer and conditional tail equivalence), continuity protocol, research-state/log/protocol openings and CI summary 4f1df60f read. Latest accessible old Cathedral CI summary PASS at a9c18eb, not evidence for this new experiment. Full board and older raw transcripts not recovered. Separate physics lane; old gates and workflows untouched.

## Model and exact obstruction
P-Z68 established a continuous outgoing triple channel in 1D, and a leading nearly angle-independent tree amplitude at fixed nonsingular kinematics. The present **nonrelativistic stochastic control**, not a derivation of that microscopic collision kernel, tests whether unrestricted conservative redistribution alone selects logarithmic ladders. Use equal masses, zero total momentum and dimensionless velocities v=p/p_rms, sum v_i^2=N. The scale p_rms is fixed by kinetic energy and particle count, not fitted. Each step selects a uniformly random unordered triple and a uniformly random rotation of its deviations from its mean. Triple sums and squares are conserved exactly; two-body permutations are a negative control. No external forcing, prime data, zeta values or golden ratio. Related prior work: Ma, J Stat Phys 31 (1983), https://doi.org/10.1007/BF01010924 ; Lepri et al. (2018), https://arxiv.org/abs/1801.09944 (stochastic multiparticle collisions with mass, momentum and energy conservation). No novelty priority claim.

Let V=1^perp and S be its sphere of radius sqrt(N). Each triple rotation is in SO(V); Haar-uniform surface measure is invariant. For each triple, angular averaging P_ijk is an orthogonal projection on L2(S); P is their mean. If Pf=f, the identity <f,(I-P)f>=average ||(I-P_ijk)f||² forces invariance under all triple rotation subgroups. For triples (i,j,N), the infinitesimal generators are nonzero scalar multiples of the wedges (e_i-e_N) wedge (e_j-e_N). These span all skew generators on V because the N-1 difference vectors form a basis. The closure of the subgroup generated is SO(V), which acts transitively on S; hence the only invariant L2 functions are constants. To extend uniqueness to all stationary probability measures, restrict P to each finite-dimensional space of polynomial restrictions of degree <=d, invariant under rotations. It is self-adjoint on that space, with constant kernel of I-P, so every mean-zero polynomial is (I-P)g for a polynomial g. Every stationary measure integrates those to zero, and polynomial density on the compact sphere proves uniqueness. This works for N>=3; no quantitative full mixing rate is claimed. More generally a triple angle kernel invariant under rotations, symmetric under reversal and positive a.e. has the same invariant functions by the Dirichlet form of squared rotation differences. No such claim for an arbitrary amplitude-weighted state-dependent collision kernel.

One marginal is v_i²/(N-1) ~ Beta(1/2,(N-2)/2): the projection of e_i onto V has norm sqrt((N-1)/N); use normalized independent Gaussian coordinates in V. Thus L=log|v_i| is absolutely continuous, with characteristic function
C_N(t)=(N-1)^(it/2) B((1+it)/2,(N-2)/2)/B(1/2,(N-2)/2).
There are no real zeros of C_N (gamma has no zeros and the arguments have positive real part). In the large N limit the Gaussian marginal gives C(t)=2^(it/2) Gamma((1+it)/2)/sqrt(pi), and |C(t)|²=sech(pi*t/2), from gamma reflection. This is a smooth non-arithmetic log-momentum characteristic function, not the temporal power spectrum of a trajectory. For N>=4, the ratio |v_i/v_j| for distinct i,j is also absolutely continuous, by the two-coordinate projection of the sphere; for N=3 its angular representation gives the same non-atomic property. In particular the stationary law assigns zero probability to exact specified ratios, including integers, not only to prime ratios. The continuous limiting distribution is an exact obstruction to a stationary discrete momentum ladder in this collision model. It is not an obstruction to transient structure, temporal frequency resonances, deterministic coherent wave dynamics or RH itself.

## Independent observable: exact fourth moment relaxation
Write M2=sum v_i², M4=sum v_i^4, and for a selected triple S1=a+b+c, Q=a²+b²+c². Deviations have squared radius r²=Q-S1²/3, mean m=S1/3. Angular averaging gives expected outgoing fourth sum 3m^4+6m²r²+r^4/2 = Q²/2+S1² Q/3-7 S1^4/54. In the last equality the odd central moments vanish under a full circle average. Put A=binom(N-1,2), B=N-2, D=binom(N,3). Using sum v=0, summing over triples gives
sum Q²=(A-B)M4+B M2²,
sum S1² Q=(A-3B+2)M4+(B-1)M2²,
sum S1^4=(A-7B+12)M4+(3B-6)M2².
Subtract A M4 and divide by D. Direct simplification (executed independently in SymPy in local sandbox) gives
E[M4_next|v]-M4= -8(N+1)/(9(N-2)(N-1))*M4+8/(3N(N-2))*M2².
Hence for M2=N and k=M4/N,
E[k_j]=k_eq+(k_0-k_eq)(1-alpha)^j,
k_eq=3(N-1)/(N+1), alpha=8(N+1)/(9(N-2)(N-1)).
For N>=4 this is monotone exponential relaxation of the expected fourth moment; N=3 has identically fixed fourth moment (the recurrence is still valid). The predicted fourth-moment rate per N collision events tends to 8/9, in dimensionless collision count, not laboratory seconds. No fitted parameters. Observable distinguishes triple redistribution from equal-mass pair permutations, which conserve M4 exactly. It also permits comparison against physical scattering with measured event rates. No claim that the exact recurrence holds for the previous relativistic field or coherent quantum model.

## Executed numerical certificate
192 independent seeded repetitions per size and preparation; sizes N=16,64,256; 3 initial distributions (binary, paired signed power-law with exponent -0.75, uniform randomized), 16 sweeps of N triple collisions each. Plus direct projected-normal equilibrium reference for each N and pair-exchange controls. The 1728 trajectories use 3,096,576 triple events in total. Model and initial distributions investigator-selected, not fitted. LCG seed 69; Box-Muller Gaussian reference. The following columns are N, preparation, k0, k1, predicted k1, k4, predicted k4, k16, predicted equilibrium:
16 binary 1.000000 2.134170 2.148411 2.572451 2.633222 2.652073 2.647059
16 power 2.575719 2.683661 2.625461 2.638656 2.646459 2.761327 2.647059
16 random 1.968339 2.462981 2.441576 2.653965 2.641357 2.615459 2.647059
64 binary 1.000000 2.153221 2.172681 2.872775 2.865653 2.910591 2.907692
64 power 7.517731 4.733684 4.683887 2.945879 3.009282 2.818262 2.907692
64 random 1.840655 2.450375 2.496575 2.898240 2.884178 2.909060 2.907692
256 binary 1.000000 2.173588 2.176623 2.946095 2.923610 2.962481 2.976654
256 power 25.929236 12.320897 12.266480 3.679928 3.592590 2.981645 2.976654
256 random 1.815815 2.518384 2.506816 2.973693 2.945502 3.002576 2.976654.
For N=256, absolute empirical C at t=(1,2,4,8) respectively:
binary (.630637,.294085,.063063,.009742)
power (.630094,.293099,.065308,.010495)
random (.628946,.292456,.058736,.003222)
direct equilibrium (.633339,.295352,.065865,.003231).
High t has a finite sample noise floor; these empirical estimates are not used to prove the analytic statement. Direct equilibrium k at N=(16,64,256): (2.740199,2.818456,3.001103). Max normalized energy residual 3.3306690738754696e-15, max absolute mean momentum 5.828670879282072e-16, max pair control fourth-moment change 4.618527782440651e-14. Program assertions passed (absolute tolerance .15 on final mean versus equilibrium, .7 on first sweep versus analytic mean, 1e-10 conservation); these are loose deterministic sanity checks, not confidence intervals. No independent replication or physical validation.

## Reproduction (JavaScript, executed code sandbox; run with node)
```js
let seed=69;
function U(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296}
function normal(){return Math.sqrt(-2*Math.log(U()))*Math.cos(2*Math.PI*U())}
function norm(p){let m=p.reduce((a,b)=>a+b,0)/p.length;p=p.map(x=>x-m);let z=Math.sqrt(p.reduce((a,b)=>a+b*b,0)/p.length);return p.map(x=>x/z)}
function start(n,k){return norm(Array.from({length:n},(_,i)=>k==='binary'?(i%2?1:-1):k==='power'?(i%2?1:-1)*Math.pow(1+(i>>1),-0.75):2*U()-1))}
function triple(p){let n=p.length,i=Math.floor(n*U()),j,k;do{j=Math.floor(n*U())}while(j===i);do{k=Math.floor(n*U())}while(k===i||k===j);let a=p[i],b=p[j],c=p[k],m=(a+b+c)/3,r=Math.hypot(a-m,b-m,c-m),t=2*Math.PI*U(),x=r*Math.cos(t)/Math.sqrt(2),y=r*Math.sin(t)/Math.sqrt(6);p[i]=m+x+y;p[j]=m-x+y;p[k]=m-2*y}
function stats(p){let n=p.length,q=p.reduce((a,b)=>a+b*b,0)/n,m=p.reduce((a,b)=>a+b,0)/n,k=p.reduce((a,b)=>a+b**4,0)/n;return [m,q,k]}
const ts=[1,2,4,8];function chars(p,out){for(let x of p){let l=Math.log(Math.abs(x));for(let j=0;j<ts.length;j++){out[j][0]+=Math.cos(ts[j]*l);out[j][1]+=Math.sin(ts[j]*l)}}}
function empty(){return ts.map(()=>[0,0])}
let rows=[],maxE=0,maxP=0,maxPair=0;
for(let n of [16,64,256]){let reps=192,steps=16,ref=empty(),ref4=0;for(let r=0;r<reps;r++){let p=norm(Array.from({length:n},normal));chars(p,ref);ref4+=stats(p)[2]/reps}for(let kind of ['binary','power','random']){let series=Array(steps+1).fill(0),ch=empty();for(let r=0;r<reps;r++){let p=start(n,kind),control=p.slice(),base=stats(p)[2];for(let j=0;j<n;j++){let a=Math.floor(n*U()),b=Math.floor(n*U());[control[a],control[b]]=[control[b],control[a]]}maxPair=Math.max(maxPair,Math.abs(stats(control)[2]-base));series[0]+=base/reps;for(let s=1;s<=steps;s++){for(let j=0;j<n;j++)triple(p);let [m,q,k]=stats(p);maxE=Math.max(maxE,Math.abs(q-1));maxP=Math.max(maxP,Math.abs(m));series[s]+=k/reps}chars(p,ch)}let eq=3*(n-1)/(n+1),alpha=8*(n+1)/(9*(n-2)*(n-1)),pred=s=>eq+(series[0]-eq)*Math.pow(1-alpha,n*s);let mag=z=>z.map(([a,b])=>Math.hypot(a,b)/(n*reps));rows.push({n,kind,eq,initial:series[0],at1:series[1],pred1:pred(1),at4:series[4],pred4:pred(4),final:series[steps],reference4:ref4,logMag:mag(ch),referenceLogMag:mag(ref)})}}
let receipt={rows,maxE,maxP,maxPair};console.log(JSON.stringify(receipt));if(maxE>1e-10||maxP>1e-10||maxPair>1e-10||rows.some(r=>Math.abs(r.final-r.eq)>.15||Math.abs(r.at1-r.pred1)>.7))throw Error('certificate tolerance failed');
```

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this model's analytic identities, with manager audit pending. This is a narrow collision-control falsification, not a substantial fundamental discovery or decisive falsification of the user's broader hypothesis. In particular the imposed randomization is an explicit loss of phase coherence, so it cannot test whether phase-coherent scattering generates an arithmetic spectrum. No RH tail estimate improvement. RESUME HERE: next derive a phase-coherent unitary scattering-network control with identical conserved energy/momentum and compare log-coordinate correlations to this incoherent baseline; do not assume stochastic collision averaging for the coherent model. Previous research and schedules unchanged.
