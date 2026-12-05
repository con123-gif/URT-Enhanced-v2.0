# P-I79 — below the transverse spacing does not isolate a saddle channel (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped scale and classical phase-volume comparison; quantum controls executed but discretized, no independent audit. P1/G1 OPEN. Integration-owned obligation supplement. Read AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 3a0f0f14 (M79 audit I78), manuscript 37db512d, obligations f1b44be5, I78 blob 2b303fbaa9829350ab7995aba013d87c1c6043b6. Cathedral CI a6f1568e PASS run 47461440960 concerns unrelated project; no independent CI replay of this work. Prior I77/I78 distinguish local density from global counting; this addresses their unresolved joint channel-spacing question for the separable control. Full historical transcripts and exhaustive auxiliary specialist files not retrieved. No literature priority claim.

## Native separable dynamics and exact scale condition

Keep I78 units and Dirichlet x in (-1,1), y in R. Take H/V0=-L^(-2)(partial_x²+partial_y²)+1-a²|x|^(2m)+w²y², a,w>0, m positive integer. This autonomous conservative Hamiltonian separates; norm and energy preserved, transverse occupation projector commutes with H. Physical transverse oscillator spacing is V0 Delta with Delta=2w/L. Longitudinal eigenvalues E_n of -L^(-2)d²/dx²+1-a²|x|^(2m) are bounded below by 1-a². The first-channel saddle is at total energy 1+w/L. Exact inclusive window count (open lower, closed upper endpoint) is sum over j>=0 of [N_L(s-j Delta)-N_L(-j Delta)], N_L(z) the longitudinal count at 1+z. This sum terminates once j Delta>s+a². The ground-channel projected count is only j=0. Energy filtering to a window s<Delta DOES NOT project onto transverse ground state: higher transverse occupation can compensate by lower longitudinal energy. This is an exact spectral decomposition, not a claim that every finite such window contains higher-channel modes.

Rescale x=ell_s u with ell_s=(aL)^(-1/(m+1)). Both longitudinal kinetic and potential variation have equal coefficient Q=a^(2/(m+1)) L^(-2m/(m+1)). The exact scaled local ODE is -v''-u^(2m)v=(z/Q)v, walls at ±1/ell_s. Q is the quantum saddle energy scale, not a claim of a spectral gap. A detuning range simultaneously large relative to Q and small relative to Delta (Q/s ->0 and s/Delta ->0) is possible iff Delta/Q -> infinity. For fixed a,w, Delta/Q=2w a^(-2/(m+1)) L^((m-1)/(m+1)). For quadratic m=1 it remains constant: merely increasing cavity scale does not separate these two scales. For m>1 it grows. A controlled stronger transverse stiffness w=L^k w0, 0<k<1, creates such a separation even for m=1, but this varies material/geometry across the family rather than deriving spontaneous stiffness. A convenient detuning is s=sqrt(Q Delta) once Delta/Q is sufficiently large. This is NOT a necessary condition for observing any finite logarithmic pile-up: it is the condition for this particular double scale separation.

## Inclusive phase-volume background (not a joint quantum count theorem)

Define F(z)=(2/pi) integral_0^1 sqrt((z+a²u^(2m))_+)du, the longitudinal count phase volume per L. For v in (0,a²), f(v)=F'(-v)=(1/pi) integral_(a²u^(2m)>v) (a²u^(2m)-v)^(-1/2)du, zero for v>=a². Substitution b=a²u^(2m) gives f(v)=a^(-1/m)/(2m pi) integral_0^(a²-v) (v+t)^(1/(2m)-1)t^(-1/2)dt. Hence f nonincreasing and positive, integrable at zero, and integral_0^infinity f(v)dv=F(0)-F(-a²)=2a/[pi(m+1)] (Tonelli or direct integration). For 0<=r<=s<=Delta/4, Delta sum_(j>=1) f(j Delta-r) -> integral f uniformly as Delta->0. Proof: monotone sum squeeze between f(j Delta) and f((j-1)Delta) for j>=2, with first term bounded by f(3Delta/4); integrability and monotonicity imply Delta f(3Delta/4)->0. Sums have finite support. Therefore the higher-channel phase-volume window contribution is
  B_L(s)=L sum_(j>=1) [F(s-j Delta)-F(-j Delta)]
        ~ (2a/[pi(m+1)]) L s/Delta.
Projected phase-volume window G_L(s)=L[F(s)-F(0)] is O(L s log(1/s)) for m=1, O(L s^((m+1)/(2m))) for m>1 by I77. Consequently G_L/B_L ->0 for the fixed-stiffness flatter saddles (m>1) in Q<<s<<Delta: ratio O(Delta s^(-(m-1)/(2m))) <= O(L^(-2/(m+1))) eventually. For m=1 strong transverse w=L^k w0 and Q<<s<<Delta, ratio O(Delta log(1/s))->0. For fixed m=1 and s=Delta/4, ratio also vanishes for the phase-volume prediction (no separated saddle scale). This is a classical phase-volume comparison, not a uniform Weyl error for the exact shrinking-window quantum counts: errors can overwhelm individual small windows. No assumption that measured spectral transition strengths are uniform. This establishes why a full mode receiver can mask a single-channel saddle even below the oscillator spacing. It does not establish any arithmetic law.

Physical discriminator: independent calibration of longitudinal curvature/order and transverse frequency; compare energy-only mode counting with a transverse-ground-state-selective receiver (or initial state and observable preserving the transverse projector). Sweep cavity scale and stiffness separately, use ordinary power-law, golden and random constant controls. In separable model, selection of one transverse occupation is exact; energy-only selection is not. Measured mode strengths depend on drive and detector matrix elements; nonseparable coupling breaks the projector conservation, so this result must not be extrapolated to I78 coupled Hamiltonian without calculating leakage. No physical unit fitted to zeta data.

## Executed numerical controls

Executed in local JavaScript sandbox, 24 model/scale combinations, 16,552 requested longitudinal count evaluations including trivial below-bottom cases (two meshes each; at L=4096 only projected count), and corresponding phase integrals at two Simpson resolutions. Numerov recurrence for y''+L²(z+a²|x|^(2m))y=0 uses d_i=h²L²(z+A_i)/12, z_i=(1+d_i)y_i (z_i here a sequence, not detuning); recurrence z_(i+1)=(2-10d_i)/(1+d_i) z_i-z_(i-1). Dirichlet endpoint inertia of symmetric tridiagonal with this diagonal and offdiag -1, negative pivots count crossings. First pivot must have no subtraction (previous pivot infinity). Initial exploratory execution mistakenly used previous pivot 1, giving a modified left boundary condition; corrected and reran ALL cases before recording final outputs. No continuum enclosure or exact eigenvalue coincidence certification; tiny pivot regularization is numerical. All final programmed invariants and refinement assertions passed. Fine vs coarse projected count discrepancy 0; inclusive discrepancy 0 (finite discrete agreement, NOT rigorous numerical error bound); maximum relative phase integral window discrepancy 3.543564395876887e-10 using denominator max(1,total). At L=1024 (ground, inclusive) counts: quadratic (0,66), strong transverse (9,45), quartic (3,51), sextic (3,23), golden (4,42), random (2,64). Corresponding phase-volume predictions: (.79665,81.99077), (9.21860,46.51659), (2.28532,50.13616), (2.63818,22.62722), (2.72675,40.14129), (2.23210,59.27280). Inclusive discrepancies are real finite-window fluctuations and approximation effects; no convergence claim from these samples. At L=4096 projected counts 0,14,3,3,4,3 respectively. At L=1024 phase-volume background divided by its asymptotic prediction .99640,.91543,.98870,.98121,.98335,.99067 respectively. Random a=1.1477944314479829,w0=1.0204331426881255, one seeded coefficient control, not an ensemble. Golden w0=phi is a deliberately set control. No laboratory or independent CI replay. No prime or zeta input.

Exact corrected replay (JavaScript; run as body of function, print returned object):
~~~javascript
const phi=(1+Math.sqrt(5))/2;
let seed=791205;function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;}
const models=[['quadratic',1,1,0,1],['strong-transverse',1,1,.5,1],['quartic',2,1,0,1],['sextic',3,1,0,1],['golden',2,1,0,phi],['random',2,.8+.4*rnd(),0,.8+.4*rnd()]];
function count(m,a,L,z,ppw){if(z<=-a*a)return 0;let N=2*L*ppw,neg=0,p=Infinity;for(let i=1;i<N;i++){let u=Math.abs(2*i/N-1),d=(z+a*a*u**(2*m))/(12*ppw*ppw);p=(2-10*d)/(1+d)-1/p;if(Math.abs(p)<1e-15)p=-1e-15;if(p<0)neg++;}return neg;}
function phase(m,a,z,n){if(z<=-a*a)return 0;let u0=z<0?(-z/(a*a))**(1/(2*m)):0;let f=(v)=>{let u=z<0?u0+(1-u0)*v*v:v;return Math.sqrt(Math.max(0,z+a*a*u**(2*m)))*(z<0?2*(1-u0)*v:1);};let sum=f(0)+f(1);for(let i=1;i<n;i++)sum+=(i%2?4:2)*f(i/n);return 2/Math.PI*sum/(3*n);}
let rows=[],calls=0,maxProject=0,maxInclusive=0,maxPhaseRef=0;
for(let [name,m,a,k,w0] of models)for(let L of [128,512,1024,4096]){
 let gap=2*w0*L**(k-1),q=a**(2/(m+1))*L**(-2*m/(m+1)),s=Math.min(gap/4,Math.sqrt(gap*q));
 let nJ=L<=1024?Math.floor((a*a+s)/gap):0;let out=[];
 for(let p of [16,32]){
  let ground=count(m,a,L,s,p)-count(m,a,L,0,p),total=ground;calls+=2;
  for(let j=1;j<=nJ;j++){total+=count(m,a,L,s-j*gap,p)-count(m,a,L,-j*gap,p);calls+=2;}
  out.push([ground,total]);
 }
 let ref=[];
 for(let n of [512,1024]){
  let g=L*(phase(m,a,s,n)-phase(m,a,0,n)),tot=g;
  for(let j=1;j<=nJ;j++)tot+=L*(phase(m,a,s-j*gap,n)-phase(m,a,-j*gap,n));
  ref.push([g,tot]);
 }
 maxProject=Math.max(maxProject,Math.abs(out[0][0]-out[1][0]));maxInclusive=Math.max(maxInclusive,Math.abs(out[0][1]-out[1][1]));maxPhaseRef=Math.max(maxPhaseRef,Math.abs(ref[0][1]-ref[1][1])/Math.max(1,ref[1][1]));
 if(s>=gap||out.some(r=>r[0]<0||r[1]<r[0])||ref[1][1]<ref[1][0])throw Error('invariant');
 rows.push({name,L,q,gap,s,gapOverQ:gap/q,sOverQ:s/q,j:nJ,out,ref,backgroundRatio:nJ?(ref[1][1]-ref[1][0])/(L*s/gap*2*a/(Math.PI*(m+1))):null});
}
if(maxProject>1||maxInclusive>5||maxPhaseRef>1e-7)throw Error('refinement');
return {models,rows,calls,maxProject,maxInclusive,maxPhaseRef};
~~~

Manager audit requested: exact scale iff condition, monotone phase-volume Riemann sum, and scope distinction between classical background and discrete quantum counts. RESUME HERE: derive native channel-resolved observable leakage for coupled B(x), with a calibrated perturbation or exact conservation criterion, not another phase density sweep. P1/G1 OPEN. No substantial fundamental discovery or decisive broad falsification; no notification. Previous research, gates, protected workflows and schedules unchanged.
