# PA70 — transverse prestress trace obstruction to planar frustrated self-assembly
2026-12-04. Exact scoped result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. P1/G1 OPEN. Manager handoff: audit M70 and proposed 2D competing geometry. No claim of literature novelty (standard central-force prestress/virial reasoning). No arithmetic inputs.

Preflight: root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 643f236a (16:43:28Z PASS, unrelated to this certificate); BOARD 35125ca1 M70, AUDIT_PA69 1a41934f, AUDIT e667c91f, PRIME_GEOMETRY c633efb8, CERTIFICATION 70b71074 and OBLIGATIONS f1b44be5 inspected for overlap. Prior PA69 is exact prepared bistable-chain degeneracy; PA66/67 concern dynamic ring buckling with internal wave energy, not static central-force stress trace. Main-file keyword search and recent discussion excerpts are not exhaustive historical recovery. No old gate/queue/registry/workflow changed. PA70 absent on intake.

M70 audit: accept equilibrium end-force recursion and native branch product. At a stationary configuration the internal coordinate is relaxed, so the effective force is h_i V'(r_i); free ends force each engaged link to its sole stationary length. The quadratic mass-normalized matrix has determinant lambda a k/mu, positive trace; at fixed j, n->infinity acoustic omega_- ~ sqrt(a) pi j/n. No full replay of M70 trajectories; finite contact time averages and reported coarse/fine discrepancies (up to .17936 in the board) cannot establish stationary self-assembly. M70 correctly distinguishes this.

## General exact obstruction
N free equal point masses m, pair energies V_ij(r) C² at the configuration, central forces, no boundary or angular constraints, embedded in dimension D. At all active pairs assume a common independently calibrated relaxed length l>0 and (r-l)V'_ij(r)>0 whenever V'_ij(r)!=0. Allow arbitrary positive stiffness, different power-law radial force profiles, and finite-range disengaged pairs V'=0. No coincident particles. Internal local harmonic reservoirs of M70 form may be added if each is at its own force-free minimum and has positive mass; eliminate them statically. At a stationary configuration lying in a strict affine subspace of dimension d<D, choose perpendicular coordinate z. Write w_ij=V'_ij(r_ij)/r_ij, L_w the signed weighted Laplacian (diagonal sum of weights, off-diagonal -w). Linear transverse dynamics m z''=-L_w z: transverse first derivatives of pair distances vanish and second derivatives produce w. Internal relaxed harmonic reservoirs do not couple at this order (first distance variation zero); no claim for preloaded mediators or independent angular forces.

Stationarity gives sum_ij w_ij r_ij²=0, summing unordered pairs: dot each force balance with its position and sum. Thus exactly
    tr(L_w) = 2 sum w_ij = -(2/l²) sum w_ij (r_ij²-l²).
Each term on RHS before the minus sign is nonnegative and strictly positive for every nonzero force. If any pair carries stress, tr L_w<0, hence a negative transverse squared frequency necessarily exists. The d independent centered coordinate vectors and the constant vector are in ker L_w. Thus if N>d+1, max growth rate squared is at least -tr(L_w)/(m (N-d-1)); if N<=d+1 no stressed equilibrium is possible. The bound is on linear instability (smooth finite-dimensional Hamiltonian equilibrium then unstable), not a claim of universal nonlinear outcome. For unequal positive masses the inertia-normalized matrix is congruent to L_w, so negative direction persists though equal-mass trace formula no longer gives that rate bound. Dimensions: w force/length, tr/m time^-2. If all forces vanish, L_w=0 and the transverse harmonic test is neutral, not evidence of nonlinear instability or stability. Hard-core contact constraints, externally imposed planar confinement, multiple relaxed lengths, angle-dependent interactions, noncentral forces, full-dimensional equilibria and prestressed mediators can evade the assumptions. Does not exclude 2D physical systems where motion is intrinsically planar.

Physical prediction: for any calibrated frustrated coplanar self-bound cluster of this type, release perpendicular confinement with zero perpendicular prestress from the support and measure signed sum of transverse squared normal-mode frequencies (unstable modes enter as -growth_rate²). It is negative, exactly determined by independently measured bond forces and distances; no fit to frequency data. Compare unstressed multi-rest-length square and independently varied material stiffness/power. This is a falsifiable restriction on the manager's proposed geometric frustration route in actual 3D, not on all geometric assembly.

## Explicit discriminating experiment
Four particles in square of side a, all six pairs engaged. Dimensionless l=m=1, V'=k(r-l)r^p in calibrated range [.5,1.5], p=0,1,2. Smooth finite-range extension possible outside window; no assertion about global assembly. Side and diagonal strengths ke,kd positive. Square balance V'_e(a)+V'_d(sqrt(2)a)/sqrt(2)=0 implies w_d=-w_e, a in (1/sqrt(2),1), transverse eigenvalues 0,0,0,4w_e<0 with alternating checkerboard eigenvector (1,-1,1,-1). For p=0 and ke=kd=1, a=(2+sqrt(2))/4, ev=4(1-1/a)=-.686291501..., growth 0.828427124746 (sqrt exact ev, dimensionless). Stress-free control uses l_e=1,l_d=sqrt(2), so all w=0; this deliberately violates common-rest-length premise but matches geometry class. Start full 3D with tiny alternating vertical displacement A and zero velocities; expected normalized readout cosh(rate*T) at fixed T as A->0, with T=2/rate for stressed cases, T=2 for controls. No imposed in-plane evolution; all 12 coordinates integrated. Uniform, power-weight and seeded random side/diagonal weights; random preserves square symmetry intentionally, not arbitrary disorder. Independently finite-difference vertical Hessian and full momentum/angular momentum/energy measurements. Energy error absolute in chosen units, not relative to tiny perturbation energy. Finite difference and trajectory tolerances are empirical. No laboratory test, no independent CI, no evidence of autonomous prime spectrum or RH law. Only scoped no-go, no substantial broader discovery.

Executed JavaScript sandbox certificate, 36 full trajectories, two time steps and two amplitudes (three per case). All assertions passed. Exact output:
~~~json
{
  "rows": [
    {
      "p": 0,
      "kind": "uniform",
      "ke": 1,
      "kd": 1,
      "a": 0.8535533905932737,
      "trace": -0.6862915010152403,
      "rate": 0.8284271247461902,
      "coarse": 3.762194472015574,
      "fine": 3.7621953787299374,
      "small": 3.7621953863164665,
      "theory": 3.7621956910836314
    },
    {
      "p": 0,
      "kind": "power-weight",
      "ke": 1,
      "kd": 2,
      "a": 0.804737854124365,
      "trace": -0.9705627484771391,
      "rate": 0.985171431009416,
      "coarse": 3.762194472055282,
      "fine": 3.762195378769643,
      "small": 3.762195386326399,
      "theory": 3.7621956910836305
    },
    {
      "p": 0,
      "kind": "random-weight",
      "ke": 0.7416767147369683,
      "kd": 0.6696655249688774,
      "a": 0.8610255644460731,
      "trace": -0.47884340279894894,
      "rate": 0.691985117469263,
      "coarse": 3.7621944719716525,
      "fine": 3.7621953786860405,
      "small": 3.7621953863054958,
      "theory": 3.7621956910836314
    },
    {
      "p": 0,
      "kind": "stress-free",
      "ke": 1,
      "kd": 1,
      "a": 1,
      "trace": 0,
      "rate": 0,
      "coarse": 0.9999999990346328,
      "fine": 0.9999999990346352,
      "small": 0.9999999997586644,
      "theory": 1
    },
    {
      "p": 1,
      "kind": "uniform",
      "ke": 1,
      "kd": 1,
      "a": 0.8284271247461901,
      "trace": -0.6862915010152397,
      "rate": 0.8284271247461902,
      "coarse": 3.762194473091277,
      "fine": 3.762195379805632,
      "small": 3.7621953865854,
      "theory": 3.7621956910836314
    },
    {
      "p": 1,
      "kind": "power-weight",
      "ke": 1,
      "kd": 4,
      "a": 0.7511055241116742,
      "trace": -0.9955779035533023,
      "rate": 0.9977865019899314,
      "coarse": 3.7621944737082247,
      "fine": 3.7621953804226114,
      "small": 3.7621953867396223,
      "theory": 3.7621956910836314
    },
    {
      "p": 1,
      "kind": "random-weight",
      "ke": 1.2440167935565114,
      "kd": 1.2893626249860972,
      "a": 0.8258907794480768,
      "trace": -0.8663791771185078,
      "rate": 0.9307949167880688,
      "coarse": 3.7621944731277606,
      "fine": 3.7621953798421246,
      "small": 3.7621953865945126,
      "theory": 3.7621956910836314
    },
    {
      "p": 1,
      "kind": "stress-free",
      "ke": 1,
      "kd": 1,
      "a": 1,
      "trace": 0,
      "rate": 0,
      "coarse": 0.9999999989726771,
      "fine": 0.999999998972679,
      "small": 0.9999999997431732,
      "theory": 1
    },
    {
      "p": 2,
      "kind": "uniform",
      "ke": 1,
      "kd": 1,
      "a": 0.804737854124365,
      "trace": -0.6285393610547079,
      "rate": 0.7928047433351474,
      "coarse": 3.7621944750354888,
      "fine": 3.76219538174987,
      "small": 3.7621953870714546,
      "theory": 3.7621956910836314
    },
    {
      "p": 2,
      "kind": "power-weight",
      "ke": 1,
      "kd": 8,
      "a": 0.7243357940579271,
      "trace": -0.79869380601759,
      "rate": 0.8936967080713665,
      "coarse": 3.76219447677625,
      "fine": 3.762195383490646,
      "small": 3.7621953875066385,
      "theory": 3.7621956910836314
    },
    {
      "p": 2,
      "kind": "random-weight",
      "ke": 0.5594229563139379,
      "kd": 0.7324264303315431,
      "a": 0.7880498962397202,
      "trace": -0.37375552820203584,
      "rate": 0.6113554843150059,
      "coarse": 3.7621944754480925,
      "fine": 3.76219538216248,
      "small": 3.762195387174614,
      "theory": 3.7621956910836314
    },
    {
      "p": 2,
      "kind": "stress-free",
      "ke": 1,
      "kd": 1,
      "a": 1,
      "trace": 0,
      "rate": 0,
      "coarse": 0.9999999988971343,
      "fine": 0.9999999988971346,
      "small": 0.9999999997242828,
      "theory": 1
    }
  ],
  "maxForce": 1.844858638953436e-15,
  "maxTrace": 1.8858206107807973e-9,
  "maxEnergy": 3.2085110128894977e-15,
  "maxRef": 9.067143960095336e-7,
  "maxGrowth": 3.0477813561802236e-7,
  "maxMomentum": 0,
  "maxAngular": 0,
  "integrations": 36,
  "seed": 701855
}
~~~
Reproduction:
~~~javascript
function certificate(){
 const rt=Math.SQRT2, N=4, pairs=[];for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)pairs.push([i,j,(j-i===2)]);
 const sign=[1,-1,1,-1],seed0=701855;let seed=seed0;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 let rows=[],maxForce=0,maxTrace=0,maxEnergy=0,maxRef=0,maxGrowth=0,maxMomentum=0,maxAngular=0,integrations=0;
 const norm=x=>Math.hypot(...x);
 for(let p of [0,1,2])for(let kind of ["uniform","power-weight","random-weight","stress-free"]){
   let ke=1,kd=1;if(kind==="power-weight")kd=2**(p+1);if(kind==="random-weight"){ke=.5+rng();kd=.5+rng()}
   const der=(x,l,k)=>k*(x-l)*x**p;
   const pot=(x,l,k)=>k*(x**(p+2)/(p+2)-l*x**(p+1)/(p+1));
   let a=1;if(kind!=="stress-free"){let lo=1/rt,hi=1;for(let j=0;j<80;j++){let m=(lo+hi)/2;if(der(m,1,ke)+der(rt*m,1,kd)/rt>0)hi=m;else lo=m}a=(lo+hi)/2}
   let base=[[-a/2,-a/2,0],[a/2,-a/2,0],[a/2,a/2,0],[-a/2,a/2,0]];
   let le=1,ld=kind==="stress-free"?rt:1;
   let we=der(a,le,ke)/a,wd=der(rt*a,ld,kd)/(rt*a),trace=8*we+4*wd,ev=4*we,rate=Math.sqrt(Math.max(0,-ev)),T=rate>0?2/rate:2;
   function forces(q){let F=q.map(()=>[0,0,0]),U=0,minR=Infinity,maxR=0;for(let [i,j,diag] of pairs){let d=q[j].map((x,k)=>x-q[i][k]),s=norm(d),k=diag?kd:ke,l=diag?ld:le;
       if(s<.5||s>1.5)throw Error("outside calibrated force window "+s);
       minR=Math.min(minR,s);maxR=Math.max(maxR,s);let w=der(s,l,k)/s;U+=pot(s,l,k)-pot(diag?rt*a:a,l,k);
       for(let b=0;b<3;b++){F[i][b]+=w*d[b];F[j][b]-=w*d[b]}
     }return {F,U,minR,maxR}}
   let eq=forces(base),res=Math.max(...eq.F.map(norm));maxForce=Math.max(maxForce,res);
   // Independent vertical Hessian from force finite differences and trace.
   let H=Array.from({length:4},()=>Array(4).fill(0)),h=1e-5;
   for(let j=0;j<4;j++){let q1=base.map(x=>x.slice()),q2=base.map(x=>x.slice());q1[j][2]+=h;q2[j][2]-=h;let f1=forces(q1).F,f2=forces(q2).F;for(let i=0;i<4;i++)H[i][j]=-(f1[i][2]-f2[i][2])/(2*h)}
   let trFD=H.reduce((s,x,i)=>s+x[i],0);
   maxTrace=Math.max(maxTrace,Math.abs(trFD-trace),Math.abs(trace-ev),...H.map((x,i)=>Math.abs(x.reduce((s,z,j)=>s+z*sign[j],0)-ev*sign[i])));
   if(res>1e-12||Math.abs(trace-ev)>1e-12||Math.abs(trFD-trace)>1e-6)throw Error("trace");
   if(kind!=="stress-free"&&!(trace<0))throw Error("sign");
   function run(A,steps){integrations++;let q=base.map((x,i)=>[x[0],x[1],A*sign[i]]),v=q.map(()=>[0,0,0]),dt=T/steps;let {F,U}=forces(q),H0=U;
     for(let t=0;t<steps;t++){for(let i=0;i<4;i++)for(let k=0;k<3;k++){v[i][k]+=dt*F[i][k]/2;q[i][k]+=dt*v[i][k]}
      ({F,U}=forces(q));for(let i=0;i<4;i++)for(let k=0;k<3;k++)v[i][k]+=dt*F[i][k]/2;
      let E=U+v.reduce((s,x)=>s+norm(x)**2/2,0),P=[0,0,0],L=[0,0,0];for(let i=0;i<4;i++)for(let k=0;k<3;k++){P[k]+=v[i][k];L[k]+=q[i][(k+1)%3]*v[i][(k+2)%3]-q[i][(k+2)%3]*v[i][(k+1)%3]}
      maxEnergy=Math.max(maxEnergy,Math.abs(E-H0));maxMomentum=Math.max(maxMomentum,norm(P));maxAngular=Math.max(maxAngular,norm(L));
     }return q.reduce((s,x,i)=>s+x[2]*sign[i],0)/(4*A)}
   let A=1e-5,coarse=run(A,1000),fine=run(A,2000),small=run(A/2,2000),theory=Math.cosh(rate*T);
   maxRef=Math.max(maxRef,Math.abs(coarse-fine));maxGrowth=Math.max(maxGrowth,Math.abs(small-theory));
   if(Math.abs(small-theory)>2e-5||Math.abs(coarse-fine)>2e-5)throw Error("growth "+[p,kind,coarse,fine,small,theory]);
   rows.push({p,kind,ke,kd,a,trace,rate,coarse,fine,small,theory})
 }
 if(maxEnergy>1e-9||maxMomentum>1e-10||maxAngular>1e-10||maxTrace>1e-6)throw Error("conservation/hessian");
 return {rows,maxForce,maxTrace,maxEnergy,maxRef,maxGrowth,maxMomentum,maxAngular,integrations,seed:seed0}
}
console.log(JSON.stringify(certificate()));
~~~

Manager handoff: M70 accepted as scoped. This theorem rules out a strictly coplanar stressed static equilibrium of free central-force common-rest-length particles when a perpendicular direction is accessible, even with random pair stiffness or finite range. Intrinsically 2D constraints or genuinely 3D frustrated assemblies remain admissible; measure transverse Hessian rather than infer physical stability from planar assembly alone. Next audit full-dimensional competing valence or angular interactions for genuinely endogenous scale selection; avoid repeating planar power sweeps. Previous evidence unchanged.
