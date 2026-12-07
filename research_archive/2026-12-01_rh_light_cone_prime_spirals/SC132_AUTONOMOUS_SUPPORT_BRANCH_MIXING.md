# SC132 — autonomous support field: stability and conservation do not select prime-log density

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped continuum equilibrium and linear spectral asymptotic; finite-time discrete nonlinear dynamics executed. P1/G1 OPEN. Manager handoff: extends SC131 from a prescribed static support profile to a reciprocal autonomous two-field Hamiltonian. The logarithmic count and half-exponent threshold remain generic and material-dependent. Weak wave excitation couples to the support at second order and returns at third order, not a new linear branch. No fundamental arithmetic-specific discovery; no user notification warranted.

## Continuity
Read root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (opening sections), BOARD 525ad66e through M133 tail and topic matches, SPIRAL_COMPUTATION b5cf0ec0, SC131 blob 70b6b642, commit cd61e115219519274a2055fd561db62035ef09bb. SC131 already derives count for prescribed static support; this is the dynamic material and branch-coupling continuation, not another prescribed profile claim. M133 assigns autonomous broadband branch mixing; this is a test of reciprocal nonlinear coupling, not simple-wave shock. Other auxiliary records and full historical conversations not exhaustively recovered. No claim of literature novelty or native Cathedral CI verification. Separate-lane directive controls; no old gates, queues, workflows, other owners' files or schedules modified.

## Autonomous physical model
Dimensionless length x measured in L, time in L/c, fields in a common normalized amplitude, energy in E0; all coefficients set to unity in these units as a model choice (equal wave speeds and field kinetic/gradient coefficients, not physically universal). For real support field G and transverse field q on the half-line, choose smooth positive F(G) on G>=0 and U(G)=F(G)^2/2. Hamiltonian
H=1/2 integral [G_t^2+G_x^2+F(G)^2+q_t^2+q_x^2+G^2 q^2] dx.
Equations G_tt-G_xx+F F'+G q^2=0; q_tt-q_xx+G^2 q=0. Each is a local hyperbolic field with principal speed c. Energy density obeys local continuity with flux -(G_t G_x+q_t q_x) in scaled units; no boundary work under static Dirichlet ends and suitable decay. G is a dynamical scalar constitutive degree of freedom, not a prescribed spacetime coordinate, and the material potential is an investigator-chosen family. For noninteger exponents restrict to G>-1 and consider the sector G>=0 at equilibrium, or smoothly extend away from this sector; local small perturbations need not be positive. No arithmetic data enter the dynamical equations.

Fix G(0)=0, q(0)=0, choose the asymptotic sector G->infinity and q=0. For F>0 with integral_0^infty 1/F=infinity and integral_0^infty F<infinity, G_0'=F(G_0) has a unique global increasing solution, x=integral_0^G dz/F(z). It solves the second-order static field equation G_0''=F'F. Its finite energy equals integral_0^infty F(z) dz. Complete the square: H_static at q=0 =1/2 integral (G_x-F(G))^2 dx + integral_0^infty F(z) dz, for configurations with these endpoints and well-defined integrals. Thus every such constitutive law has an energy-minimizing equilibrium in this sector. This is NOT spontaneous self-assembly from an unprepared finite uniform field: the boundary/asymptotic sector is selected. For compactly supported or fixed-boundary perturbations, G linear stiffness is (d_x-F'(G_0))^*(d_x-F'(G_0)) >=0, since d_x F'(G_0)=F''F. q stiffness is -d_x^2+G_0^2 >=0. The linear branches decouple exactly at q=0. Positivity is not a claim of a uniform spectral gap or asymptotic nonlinear stability. Conservation and this equilibrium stability permit the entire family, and do not select its constitutive law.

For F_b(z)=exp(-z)(1+z)^b, b>=0, the turning point X(w)=integral_0^w dz/F_b(z) ~ exp(w) w^-b (by l'Hopital), so G_0(x)=log x+b log log x+o(1). The q operator is the positive half-line Dirichlet realization, compact resolvent since G_0^2->infinity. SC131's exact monotone Dirichlet/Neumann bracketing applies: N(w)=W(w)+O(sqrt(w X(w))) with W=(1/pi) integral_0^w sqrt(w^2-z^2)/F(z) dz, taking ceil(sqrt(w X(w))) equal spatial cells. For b fixed, v=w-z yields W/[exp(w) w^(1/2-b)] -> 1/sqrt(2pi). On v<=w/2 use bound sqrt(2v)2^b exp(-v), on v>w/2 the polynomial factor is at most O(w^b), yielding exponentially small tail. Thus N_b(w)~exp(w) w^(1/2-b)/sqrt(2pi), with the bracketing error relatively vanishing. The same exponent of the log-log correction and wrong prefactor arise as SC131 even though the support now obeys its own reciprocal field dynamics. Prime mean count exp(w)/w requires b=3/2 plus separately fixed length normalization, neither selected by stability or conservation. This comparison only uses primes AFTER deriving dynamics.

Additional exact discriminant: define trace Z(beta)=sum_j exp(-beta w_j) over q branch only (not an equilibrium field energy). Integration by parts or Tonelli gives Z(beta)=beta integral_0^infty exp(-beta w) N(w) dw, beta>0. Its abscissa is beta=1 for every b, independent of the prime-specific correction; at beta=1 convergence iff b>3/2. For a squared-amplitude spectral sum with beta=2 sigma, the apparent threshold sigma=1/2 is therefore generic in this whole stable family and is not an RH mechanism. At b=3/2 the trace diverges logarithmically; this is not the user's weighted prime-power energy sum. It is a counting observable, with dimensional inverse frequency scale set by L/c; not a physical temperature without a quantization and energy identification. Power-law controls F=(1+G)^-a, a>1, also have finite equilibrium energy, but X~w^(a+1)/(a+1), W~w^(a+2)/pi integral_0^1 z^a sqrt(1-z^2) dz, and Z converges for every positive beta. For the random bounded-modulation controls F=exp(-G+0.25 sin(G+phase)), X and W are between exp(-.25) and exp(.25) times the b=0 quantities, up to the same asymptotically negligible bracketing error for counts. Their abscissa is also 1 with divergence there. The potential modulation and phase are selected controls, not predictions.

## Nonlinear reciprocal mixing
At rest let q=A q1+..., G=G_0+..., G_t initially zero, q and q_t proportional to A. The sign symmetry q->-q plus smooth finite-dimensional flow implies on a fixed finite interval G-G_0=O(A^2), q-q_frozen=O(A^3), with q_frozen the q solution on fixed G_0. Coefficients satisfy g2_tt+L_G g2=-G_0 q1^2 and q3_tt+L_q q3=-2G_0 g2 q1, with zero correction initial data. This follows by differentiating the finite lattice flow at A=0; formal continuum expansion requires regularity estimates, not proved here. A broadband wave packet drives sum/difference temporal frequencies in G through q1^2, then feedback to q; no new universal temporal line is forced by the coupling. These orders can be tested with independently calibrated excitation amplitude, support motion and transmitted q response, with identical initial profiles and frozen-support controls. No claim of long-time or continuum nonlinear scaling. No spectral extraction from these finite-time runs.

## Executed tests
Two actual JavaScript sandbox executions of identical experiment. 48 normalized phase-integral rows per execution, Simpson 2048/4096 subintervals with v=t^2 substitution; exponential profiles omit v>60 for w>60 (exponentially small for this finite set, not interval-certified). These are semiclassical phase integrals, not resolved eigenvalues. The exact count asymptotic follows separately from bracketing. 36 velocity-Verlet reciprocal runs each with parallel frozen q control; 12 constitutive preparations (five b, three power, four seeded bounded modulation profiles). Golden b and golden initial phase, generic non-golden and randomized phase controls; random profile and phase varied together, not independent phase-factorial design. Static chain 64 cells h=.1, fixed ends, T=8, two amplitudes .02/.01 and timestep refinement .005/.0025. Discrete support energy is the midpoint discretization of the square-completed continuum energy (constant endpoint term omitted); its exact discrete minimizer is obtained by bisection per cell, not the ordinary centered discretization of U. Discrete equations are gradients of that chosen discrete Hamiltonian and include reciprocal -G q^2 and -G^2 q. Initial energies differ between preparations; amplitude scaling only compares identical preparation. Peak metrics are sampled sup norms, not scattering rates. Summary:
{
  "n": 48,
  "simulations": 36,
  "maxQuad": 6.444844657949034e-12,
  "maxDrift": 0.00007666135301109822,
  "maxRef": 0.000010395705354548923,
  "gRange": [
    3.9983811580152744,
    4.0013077134565265
  ],
  "qRange": [
    7.989353683197092,
    8.00254550787218
  ]
}
All programmed assertions passed in both executions. At w=300 normalized exponential-family phase integrals within .00213 of their respective asymptotic coefficient, not of prime density; four bounded-modulation ratios .93708–1.10364. Halving amplitude reduces support displacement by about four and q feedback by about eight. Max relative sampled energy drift 7.67e-5; timestep refinement of support peak 1.04e-5. No independent integrator, spatial grid refinement, interval arithmetic, laboratory data, or long-time stability test. Finite 6.4-length chain cannot reproduce infinite-line exponential density. Random controls are few and joint; no statistical claims or prime/zero correlations established. No arbitrary parameter fit, but explicit potential family, units and boundary sector are selected rather than derived from microscopic material laws. This is a scoped falsification of selection by conservation plus quadratic stability alone, not a decisive falsification of the broad RH physics hypothesis.

## Replay (node, standalone)
~~~javascript
function experiment(){
const phi=(1+Math.sqrt(5))/2;
const specs=[0,1,1.5,phi,2].map(b=>({name:"exp-"+b,b,F:z=>Math.exp(-z)*(1+z)**b,D:z=>-1+b/(1+z)}));
for(const a of [1.5,2,3])specs.push({name:"power-"+a,a,F:z=>(1+z)**(-a),D:z=>-a/(1+z)});
let seed=20261207;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
for(let i=0;i<4;i++){const phase=2*Math.PI*rnd();specs.push({name:"random-"+i,phase,b:0,F:z=>Math.exp(-z+.25*Math.sin(z+phase)),D:z=>-1+.25*Math.cos(z+phase)});}
function simp(f,a,b,n){let s=f(a)+f(b);for(let j=1;j<n;j++)s+=(j%2?4:2)*f(a+(b-a)*j/n);return s*(b-a)/(3*n);}
const spectral=[],runs=[];
for(const s of specs){
 for(const w of [10,30,100,300]){
  const isPower=s.a!==undefined;
  const f=t=>{const v=t*t,z=Math.max(0,w-v);return 2*t*Math.sqrt(Math.max(0,v*(2*w-v)))/s.F(z)/Math.PI/(isPower?w**(s.a+2):Math.exp(w)*w**(.5-s.b)/Math.sqrt(2*Math.PI));};
  const end=Math.sqrt(isPower?w:Math.min(w,60));
  const a=simp(f,0,end,2048),b=simp(f,0,end,4096);
  if(Math.abs(a-b)>2e-6*Math.max(1,b))throw Error("quadrature");
  if(w===300&&!isPower&&s.phase===undefined&&Math.abs(b-1)>.02)throw Error("asymptotic "+s.name+" "+b);
  spectral.push({name:s.name,w,ratio:b,refine:Math.abs(a-b)});
 }
}
function simulate(s,A,phase,dt){
 const n=64,h=.1,T=8,steps=Math.round(T/dt);
 const g0=new Float64Array(n+1);
 for(let j=0;j<n;j++){let l=g0[j],r=l+2*h;for(let k=0;k<60;k++){let z=(l+r)/2;if((z-g0[j])/h-s.F((z+g0[j])/2)>0)r=z;else l=z;}g0[j+1]=(l+r)/2;if(Math.abs((g0[j+1]-g0[j])/h-s.F((g0[j+1]+g0[j])/2))>1e-12)throw Error("static");}
 const g=g0.slice(),q=new Float64Array(n+1),p=q.slice(),v=q.slice();
 for(let j=1;j<n;j++){const x=Math.PI*j/n;q[j]=A*(Math.cos(phase)*Math.sin(x)+.5*Math.cos(2*phase)*Math.sin(3*x));p[j]=A*(Math.sin(phase)*Math.sin(x)+.5*Math.sin(2*phase)*Math.sin(3*x));}
 const qf=q.slice(),pf=p.slice();
 function force(g,q,freeze){const ag=new Float64Array(n+1),aq=new Float64Array(n+1);for(let j=0;j<n;j++){const z=(g[j]+g[j+1])/2,F=s.F(z),D=F*s.D(z),r=(g[j+1]-g[j])/h-F;ag[j]+=r*(1/h+D/2);ag[j+1]-=r*(1/h-D/2);}for(let j=1;j<n;j++){ag[j]-=g[j]*q[j]**2;aq[j]=(q[j-1]-2*q[j]+q[j+1])/(h*h)-g[j]**2*q[j];}return [ag,aq];}
 function energy(){let E=0;for(let j=0;j<n;j++){let z=(g[j]+g[j+1])/2;E+=((g[j+1]-g[j])/h-s.F(z))**2+((q[j+1]-q[j])/h)**2;}for(let j=1;j<n;j++)E+=v[j]**2+p[j]**2+g[j]**2*q[j]**2;return E*h/2;}
 const E0=energy();let drift=0,peakG=0,peakQ=0;
 let [ag,aq]=force(g,q),[,af]=force(g0,qf);
 for(let t=0;t<steps;t++){
  for(let j=1;j<n;j++){v[j]+=dt*ag[j]/2;p[j]+=dt*aq[j]/2;pf[j]+=dt*af[j]/2;g[j]+=dt*v[j];q[j]+=dt*p[j];qf[j]+=dt*pf[j];}
  [ag,aq]=force(g,q);[,af]=force(g0,qf);
  for(let j=1;j<n;j++){v[j]+=dt*ag[j]/2;p[j]+=dt*aq[j]/2;pf[j]+=dt*af[j]/2;peakG=Math.max(peakG,Math.abs(g[j]-g0[j]));peakQ=Math.max(peakQ,Math.abs(q[j]-qf[j]));}
  drift=Math.max(drift,Math.abs(energy()/E0-1));
 }
 return {E0,drift,peakG,peakQ};
}
for(const s of specs){const phase=s.phase??(s.b===phi?2*Math.PI/phi**2:.73);
 const a=simulate(s,.02,phase,.005),b=simulate(s,.01,phase,.005),c=simulate(s,.01,phase,.0025);
 const rG=a.peakG/b.peakG,rQ=a.peakQ/b.peakQ,ref=Math.abs(b.peakG/c.peakG-1);
 if(Math.abs(rG-4)>.03||Math.abs(rQ-8)>.1||ref>.002||c.drift>.0001)throw Error(JSON.stringify({s:s.name,rG,rQ,ref,a,b,c}));
 runs.push({name:s.name,phase,a,b,c,rG,rQ,ref});
}
return {spectral,runs};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Complete second execution receipt
~~~json
{
  "spectral": [
    {
      "name": "exp-0",
      "w": 10,
      "ratio": 0.9610940283843434,
      "refine": 3.6637359812630166e-15
    },
    {
      "name": "exp-0",
      "w": 30,
      "ratio": 0.9873658034497065,
      "refine": 2.1094237467877974e-15
    },
    {
      "name": "exp-0",
      "w": 100,
      "ratio": 0.9962381772405277,
      "refine": 1.9984014443252818e-15
    },
    {
      "name": "exp-0",
      "w": 300,
      "ratio": 0.9987486941010023,
      "refine": 2.6645352591003757e-15
    },
    {
      "name": "exp-1",
      "w": 10,
      "ratio": 1.0292787798852912,
      "refine": 1.2234657731369225e-13
    },
    {
      "name": "exp-1",
      "w": 30,
      "ratio": 1.00549736906476,
      "refine": 1.1102230246251565e-15
    },
    {
      "name": "exp-1",
      "w": 100,
      "ratio": 1.0013603889484657,
      "refine": 7.549516567451064e-15
    },
    {
      "name": "exp-1",
      "w": 300,
      "ratio": 1.0004286793750365,
      "refine": 1.7763568394002505e-15
    },
    {
      "name": "exp-1.5",
      "w": 10,
      "ratio": 1.078250375909527,
      "refine": 1.0134115768778429e-12
    },
    {
      "name": "exp-1.5",
      "w": 30,
      "ratio": 1.015432629899978,
      "refine": 6.661338147750939e-16
    },
    {
      "name": "exp-1.5",
      "w": 100,
      "ratio": 1.0039903359448636,
      "refine": 8.881784197001252e-16
    },
    {
      "name": "exp-1.5",
      "w": 300,
      "ratio": 1.0012760780282453,
      "refine": 2.6645352591003757e-15
    },
    {
      "name": "exp-1.618033988749895",
      "w": 10,
      "ratio": 1.0919565310376056,
      "refine": 1.5865087021893487e-12
    },
    {
      "name": "exp-1.618033988749895",
      "w": 30,
      "ratio": 1.0178683617267863,
      "refine": 5.551115123125783e-15
    },
    {
      "name": "exp-1.618033988749895",
      "w": 100,
      "ratio": 1.0046179953438068,
      "refine": 1.7763568394002505e-15
    },
    {
      "name": "exp-1.618033988749895",
      "w": 300,
      "ratio": 1.001476846113336,
      "refine": 0
    },
    {
      "name": "exp-2",
      "w": 10,
      "ratio": 1.1439854313792435,
      "refine": 6.444844657949034e-12
    },
    {
      "name": "exp-2",
      "w": 30,
      "ratio": 1.0259972821197267,
      "refine": 4.440892098500626e-16
    },
    {
      "name": "exp-2",
      "w": 100,
      "ratio": 1.0066671751040186,
      "refine": 3.3306690738754696e-15
    },
    {
      "name": "exp-2",
      "w": 300,
      "ratio": 1.0021284483883626,
      "refine": 4.440892098500626e-16
    },
    {
      "name": "power-1.5",
      "w": 10,
      "ratio": 0.10410160274022269,
      "refine": 2.969846590872294e-14
    },
    {
      "name": "power-1.5",
      "w": 30,
      "ratio": 0.08732363139185122,
      "refine": 1.1227130336521896e-13
    },
    {
      "name": "power-1.5",
      "w": 100,
      "ratio": 0.08179618990764813,
      "refine": 5.972028427336795e-13
    },
    {
      "name": "power-1.5",
      "w": 300,
      "ratio": 0.08025326889295924,
      "refine": 2.890854222670214e-12
    },
    {
      "name": "power-2",
      "w": 10,
      "ratio": 0.08622065907892013,
      "refine": 9.534040223968532e-15
    },
    {
      "name": "power-2",
      "w": 30,
      "ratio": 0.06985133080408486,
      "refine": 9.2148511043888e-15
    },
    {
      "name": "power-2",
      "w": 100,
      "ratio": 0.06464706590789256,
      "refine": 8.965050923848139e-15
    },
    {
      "name": "power-2",
      "w": 300,
      "ratio": 0.06321013308040903,
      "refine": 8.923417560424696e-15
    },
    {
      "name": "power-3",
      "w": 10,
      "ratio": 0.0646244170196763,
      "refine": 6.25888230132432e-15
    },
    {
      "name": "power-3",
      "w": 30,
      "ratio": 0.04905425506841279,
      "refine": 8.174017018802715e-15
    },
    {
      "name": "power-3",
      "w": 100,
      "ratio": 0.04434839914645666,
      "refine": 8.916478666520788e-15
    },
    {
      "name": "power-3",
      "w": 300,
      "ratio": 0.043069864193610474,
      "refine": 8.743006318923108e-15
    },
    {
      "name": "random-0",
      "w": 10,
      "ratio": 1.0399668119604693,
      "refine": 5.551115123125783e-15
    },
    {
      "name": "random-0",
      "w": 30,
      "ratio": 0.9140981692818754,
      "refine": 4.9960036108132044e-15
    },
    {
      "name": "random-0",
      "w": 100,
      "ratio": 0.8662371513476587,
      "refine": 1.7763568394002505e-15
    },
    {
      "name": "random-0",
      "w": 300,
      "ratio": 0.9466842467107406,
      "refine": 2.6645352591003757e-15
    },
    {
      "name": "random-1",
      "w": 10,
      "ratio": 0.9237205616883243,
      "refine": 1.3322676295501878e-15
    },
    {
      "name": "random-1",
      "w": 30,
      "ratio": 1.113560182342024,
      "refine": 1.0880185641326534e-14
    },
    {
      "name": "random-1",
      "w": 100,
      "ratio": 1.1631599750237898,
      "refine": 2.4424906541753444e-15
    },
    {
      "name": "random-1",
      "w": 300,
      "ratio": 1.103637386737247,
      "refine": 2.220446049250313e-16
    },
    {
      "name": "random-2",
      "w": 10,
      "ratio": 0.8329514483428956,
      "refine": 1.7763568394002505e-15
    },
    {
      "name": "random-2",
      "w": 30,
      "ratio": 0.9504783341473443,
      "refine": 2.886579864025407e-15
    },
    {
      "name": "random-2",
      "w": 100,
      "ratio": 1.0917516004428571,
      "refine": 0
    },
    {
      "name": "random-2",
      "w": 300,
      "ratio": 0.9370808104741198,
      "refine": 6.661338147750939e-16
    },
    {
      "name": "random-3",
      "w": 10,
      "ratio": 0.8458378698567605,
      "refine": 1.7763568394002505e-15
    },
    {
      "name": "random-3",
      "w": 30,
      "ratio": 1.0070283073229116,
      "refine": 6.439293542825908e-15
    },
    {
      "name": "random-3",
      "w": 100,
      "ratio": 1.1358947014241751,
      "refine": 2.4424906541753444e-15
    },
    {
      "name": "random-3",
      "w": 300,
      "ratio": 0.9903749415289077,
      "refine": 1.1102230246251565e-15
    }
  ],
  "runs": [
    {
      "name": "exp-0",
      "phase": 0.73,
      "a": {
        "E0": 0.0012565657025466698,
        "drift": 0.00000768219762881106,
        "peakG": 0.0008146311230690095,
        "peakQ": 0.000048342496415992343
      },
      "b": {
        "E0": 0.00031414142563666745,
        "drift": 0.000007683165303529194,
        "peakG": 0.00020369088018834525,
        "peakQ": 0.000006042825012252898
      },
      "c": {
        "E0": 0.00031414142563666745,
        "drift": 0.0000019207974026880237,
        "peakG": 0.00020369008971110603,
        "peakQ": 0.000006042761581747259
      },
      "rG": 3.9993500068130245,
      "rQ": 7.999982842125887,
      "ref": 0.0000038807839908283626
    },
    {
      "name": "exp-1",
      "phase": 0.73,
      "a": {
        "E0": 0.0020765000646294006,
        "drift": 0.000023320222363842902,
        "peakG": 0.0010439861422852914,
        "peakQ": 0.0000634019413274841
      },
      "b": {
        "E0": 0.0005191250161573501,
        "drift": 0.000023321199571380014,
        "peakG": 0.00026101573374681664,
        "peakQ": 0.000007925738631345096
      },
      "c": {
        "E0": 0.0005191250161573501,
        "drift": 0.00000583031562773062,
        "peakG": 0.00026101475230122517,
        "peakQ": 0.00000792565426526717
      },
      "rG": 3.9997057928237782,
      "rQ": 7.999499387569888,
      "ref": 0.0000037601154065924902
    },
    {
      "name": "exp-1.5",
      "phase": 0.73,
      "a": {
        "E0": 0.0030026487765135597,
        "drift": 0.000042091567510671446,
        "peakG": 0.001231553047225109,
        "peakQ": 0.00009061427649991426
      },
      "b": {
        "E0": 0.0007506621941283899,
        "drift": 0.000042092529663695366,
        "peakG": 0.0003079052186731879,
        "peakQ": 0.000011329903179388076
      },
      "c": {
        "E0": 0.0007506621941283899,
        "drift": 0.000010523314503685377,
        "peakG": 0.0003079043190226116,
        "peakQ": 0.000011329608546749477
      },
      "rG": 3.9997797131599953,
      "rQ": 7.997797956893776,
      "ref": 0.0000029218511097273137
    },
    {
      "name": "exp-1.618033988749895",
      "phase": 2.399963229728653,
      "a": {
        "E0": 0.003274334127877093,
        "drift": 0.00004843873811954946,
        "peakG": 0.001325552715646161,
        "peakQ": 0.00009360212739021901
      },
      "b": {
        "E0": 0.0008185835319692732,
        "drift": 0.00004843904214546502,
        "peakG": 0.00033137103218017216,
        "peakQ": 0.00001169972050869822
      },
      "c": {
        "E0": 0.0008185835319692732,
        "drift": 0.000012110527576658647,
        "peakG": 0.00033137020741325074,
        "peakQ": 0.000011699603304714886
      },
      "rG": 4.000206979243241,
      "rQ": 8.000372942296357,
      "ref": 0.000002488959185198425
    },
    {
      "name": "exp-2",
      "phase": 0.73,
      "a": {
        "E0": 0.004722215515448859,
        "drift": 0.0000766604140850502,
        "peakG": 0.0015581568641676036,
        "peakQ": 0.0001302444255540673
      },
      "b": {
        "E0": 0.0011805538788622148,
        "drift": 0.00007666135301109822,
        "peakG": 0.000389411906244419,
        "peakQ": 0.000016275374557501066
      },
      "c": {
        "E0": 0.0011805538788622148,
        "drift": 0.00001916725269135444,
        "peakG": 0.00038940785807506373,
        "peakQ": 0.000016275253661417774
      },
      "rG": 4.0013077134565265,
      "rQ": 8.00254550787218,
      "ref": 0.000010395705354548923
    },
    {
      "name": "power-1.5",
      "phase": 0.73,
      "a": {
        "E0": 0.001247699032083656,
        "drift": 0.000007707223976916033,
        "peakG": 0.0008842853487873725,
        "peakQ": 0.000052412758098287215
      },
      "b": {
        "E0": 0.000311924758020914,
        "drift": 0.000007708096072422954,
        "peakG": 0.00022110502338446025,
        "peakQ": 0.00000655181634067999
      },
      "c": {
        "E0": 0.000311924758020914,
        "drift": 0.000001927030277570907,
        "peakG": 0.00022110422967891452,
        "peakQ": 0.000006551777303189735
      },
      "rG": 3.999390584852366,
      "rQ": 7.999729444926333,
      "ref": 0.000003589734790976351
    },
    {
      "name": "power-2",
      "phase": 0.73,
      "a": {
        "E0": 0.0010429228451579078,
        "drift": 0.000005172191060998088,
        "peakG": 0.0008428661057866549,
        "peakQ": 0.000057722739472271245
      },
      "b": {
        "E0": 0.00026073071128947695,
        "drift": 0.000005172349627935446,
        "peakG": 0.00021074073861737652,
        "peakQ": 0.0000072167489474383485
      },
      "c": {
        "E0": 0.00026073071128947695,
        "drift": 0.0000012930663695343014,
        "peakG": 0.000210739885355693,
        "peakQ": 0.000007216683616067827
      },
      "rG": 3.9995404368254253,
      "rQ": 7.998440834326163,
      "ref": 0.000004048885582808026
    },
    {
      "name": "power-3",
      "phase": 0.73,
      "a": {
        "E0": 0.0008351237912480315,
        "drift": 0.000005345998297823229,
        "peakG": 0.0007991464794465664,
        "peakQ": 0.000037689044096749294
      },
      "b": {
        "E0": 0.00020878094781200788,
        "drift": 0.000005346221594315637,
        "peakG": 0.00019986750834011247,
        "peakQ": 0.000004717408390119901
      },
      "c": {
        "E0": 0.00020878094781200788,
        "drift": 0.0000013365639028872778,
        "peakG": 0.0001998665907521069,
        "peakQ": 0.000004717370718721782
      },
      "rG": 3.9983811580152744,
      "rQ": 7.989353683197092,
      "ref": 0.000004591002438880665
    },
    {
      "name": "random-0",
      "phase": 3.2422327247841465,
      "a": {
        "E0": 0.0018191109465057948,
        "drift": 0.000014927166512967993,
        "peakG": 0.001258025763228643,
        "peakQ": 0.00006888283435455998
      },
      "b": {
        "E0": 0.0004547777366264487,
        "drift": 0.000014928728722662932,
        "peakG": 0.00031460161854157676,
        "peakQ": 0.000008610881968537524
      },
      "c": {
        "E0": 0.0004547777366264487,
        "drift": 0.0000037322024020181033,
        "peakG": 0.00031460211405565097,
        "peakQ": 0.000008610878534573473
      },
      "rG": 3.998789863385227,
      "rQ": 7.999509760584846,
      "ref": 0.0000015750500460542938
    },
    {
      "name": "random-1",
      "phase": 0.2526962313209048,
      "a": {
        "E0": 0.0022644231426102355,
        "drift": 0.000020509263815471357,
        "peakG": 0.0012882506020015505,
        "peakQ": 0.00011858534227631725
      },
      "b": {
        "E0": 0.0005661057856525589,
        "drift": 0.00002051015504000997,
        "peakG": 0.0003221037192684406,
        "peakQ": 0.000014826316019733233
      },
      "c": {
        "E0": 0.0005661057856525589,
        "drift": 0.000005127545669614264,
        "peakG": 0.00032210393223519596,
        "peakQ": 0.00001482620163134851
      },
      "rG": 3.9994899932463213,
      "rQ": 7.9983012717714175,
      "ref": 6.611740311912584e-7
    },
    {
      "name": "random-2",
      "phase": 5.4036797244932435,
      "a": {
        "E0": 0.0011534613999028423,
        "drift": 0.000007869100892898828,
        "peakG": 0.0010223504811057715,
        "peakQ": 0.00007013088860926024
      },
      "b": {
        "E0": 0.0002883653499757106,
        "drift": 0.0000078737643998128,
        "peakG": 0.0002556110792699684,
        "peakQ": 0.000008768061570382617
      },
      "c": {
        "E0": 0.0002883653499757106,
        "drift": 0.000001968402049801199,
        "peakG": 0.00025561043665045524,
        "peakQ": 0.000008768009260476319
      },
      "rG": 3.999632895513097,
      "rQ": 7.998448465069332,
      "ref": 0.0000025140581956240027
    },
    {
      "name": "random-3",
      "phase": 5.78025475572626,
      "a": {
        "E0": 0.001681320825854416,
        "drift": 0.000016823562664969316,
        "peakG": 0.0012630620963656192,
        "peakQ": 0.00010304411150232197
      },
      "b": {
        "E0": 0.000420330206463604,
        "drift": 0.000016833826719242495,
        "peakG": 0.00031578659115027996,
        "peakQ": 0.000012882894293562573
      },
      "c": {
        "E0": 0.000420330206463604,
        "drift": 0.000004208451357845533,
        "peakG": 0.0003157861559901498,
        "peakQ": 0.00001288283603927381
      },
      "rG": 3.9997331481517513,
      "rQ": 7.998521850312152,
      "ref": 0.0000013780215564196396
    }
  ]
}
~~~

## Resume here
Seek a microscopic, independently constrained material constitutive law or natural geometric branch mixing with actual temporal spectrum and energy-matched controls. In particular investigate whether feedback can create or stabilize multiple discrete recurrence scales with no selected exponential constitutive law, while separating finite-size resonances, spatial Fourier modes and temporal port spectrum. Do not select b=3/2 to match arithmetic, and do not interpret the generic trace threshold as RH. Manager independently audit square-completion sector and count/trace asymptotic. No notification unless broad significant physical result.
