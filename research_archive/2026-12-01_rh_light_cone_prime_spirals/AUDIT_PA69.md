# PA69 — exact free finite-range ground-state degeneracy and nonlinear geometry readout
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities. P1/G1 OPEN. No fundamental discovery notification.

Preflight: root AGENTS a45bff80, state/log/protocol/continuity inspected; unrelated CI summary c0f8bdc0 (15:44Z PASS, not this test). BOARD 6f69335a M69, PA67 799dda99, OBLIGATIONS ec392df8, CERTIFICATION 70b71074. Searched main peer and audit records for bistable, cubic and bond-length terms. M45 already establishes prepared substrate sign states with identical spectra; integration's bistable cells compare acoustic delay; PA56 concerns local visibility of isospectral chains. PA68 b28a48f8 is a distinct continuum scalar no-go. Here the potential is free all-pair finite-range, no prescribed graph or substrate, with nonlinear discriminator. No exhaustive historical recovery or novelty claim. Initial attempted PA68 file write found existing file; inspected it, preserved it, switched to PA69. First PA69 write hit a concurrent branch conflict; reread target (still absent) and board (unchanged), retry new-file write only. No protected files/gates/schedules changed.

M69 analytical audit: accept rank acceleration (N-1-2i)/N, gap second derivative -2/N, event root and exchange of velocities/tags at crossing. Uniform cold signed scale a''=-sign(a) a.e., period 4 sqrt(2), Fourier coefficients 32(-1)^m/[pi^3(2m+1)^3] from square-wave acceleration. Homogeneous scaling follows by differentiation and gradient degree p-1; virial follows from bounded I' and I''=4K-2pU. Static cusp test-orbit exponent gamma/2 follows by rescaling period integral; not justified for moving density. No independent event replay or strict causality claim. M68 certification assigned elsewhere.

## Exact ground-state restriction
N identical masses M on a line, all-pair potential V supported within R with hard exclusion r>=r0. Choose r0<a<b<R<2r0, d=b-a. V>=-E0 with equality exactly at a,b; near wells V=-E0+k(r-a)^2(r-b)^2/(2d^2), k>0. Smooth cutoff 0<=chi<=1 equal to 1 near wells, zero for r>=R, multiplying polynomial-minus-E0 extends V preserving bound. Only adjacent sorted pairs can lie within R, because 2r0>R. Therefore H>=-(N-1)E0; every sequence of a,b with zero momenta attains lower bound; conversely all ground states have these gaps up to translation and label permutations. Each strict local minimum modulo translation. No claim of relaxation to ground states. For span (N-1)a+jd there are binomial(N-1,j) ordered sequences modulo translation (reflection may identify pairs). At j/(N-1)->f in (0,1), log multiplicity per bond tends to -f log f-(1-f)log(1-f). Count only, not thermal probabilities. Ground-energy selection does not select geometric order. No prime/golden inputs, no exclusion of other many-body or longer-range routes.
Hessian k D^T D independent of gap sequence, (Dy)_j=y_(j+1)-y_j, since V''(a)=V''(b)=k. Eigenvectors v_m(j)=sqrt(2/N)cos(pi m(j+1/2)/N), j=0..N-1, m=1..N-1, plus constant translation. omega_m=2 sqrt(k/M) sin(pi m/(2N)). All linear labeled-receiver dynamics exactly identical. Mode-1 period ~2N sqrt(M/k); physical distance per index step depends on gap length, but native time does not. No density-only arithmetic clock. Local Newtonian model does not imply strict relativistic causal fronts.

## Order-sensitive nonlinear discriminator
s_j=-1 at a,+1 at b. Excess potential k/2 sum[(Dy)^2+2s(Dy)^3/d+(Dy)^4/d^2]. Exact equations M y''=-k D^T[Dy+3s(Dy)^2/d+2(Dy)^3/d^2]. Initial y=A v1,y'=0. At fixed finite N,t, analytic ODE dependence gives y=A v1 cos(omega1 t)+A^2 z+O(A^3), z(0)=z'(0)=0. Projecting,
z2''+omega2^2 z2=B cos^2(omega1 t), B=-3k/(M d) sum_j s_j (Dv2)_j (Dv1)_j^2.
Thus z2=B[(1-cos(omega2 t))/(2 omega2^2)+(cos(2 omega1 t)-cos(omega2 t))/(2(omega2^2-4 omega1^2))].
Nonzero denominator since omega2=2 omega1 cos(pi/(2N)). Even readout [v2 dot y(A)+v2 dot y(-A)]/(2 A^2)=z2+O(A^2). B units 1/(length*time^2), z2 inverse length. Uniform signs B=0 by reflection: Dv1 symmetric, Dv2 antisymmetric. Balanced two-block signs give nonzero B because all nonzero products s Dv2 share sign. Permuting equal histogram/span changes B generically. Nonlinear mode mixing, not new linear eigenfrequency. No uniform-in-N expansion.

## Executed numerical certificate
Local JavaScript full scalar particle velocity-Verlet in polynomial well regions. N=15,31,63; M=k=1,a=1,b=1.5; balanced block, alternating, power-of-two run lengths, seeded random permutations, uniform all-long controls. Four balanced patterns equal span. Three centered measurements per pattern/size, six trajectories, two step resolutions and two amplitudes; 90 final integrations per execution. Gap assertion [0.97,1.53] at force evaluations ensures no beyond-neighbor interaction (r0=.95,R=1.8, cutoff 1 on [0.97,1.53]); no interval enclosure between evaluations. Energy above ground, no projection. Two initial runs stopped on raw asymptotic tolerance 2e-6: amplitudes .04/.02, N=15 power run discrepancy 2.29908656579e-6; .02/.01 random discrepancy 2.30607789013e-6 while extrapolation discrepancy 1.62e-9. Reduced amplitudes to .01/.005, unchanged tolerance. Even extrapolation cancels leading A^2 error, not rigorous enclosure. All final assertions succeeded; repeated exact execution during write retries. Results:
~~~json
{
  "rows": [
    {
      "N": 15,
      "name": "block",
      "totalLength": 17.5,
      "theory": -0.1766711311944651,
      "coarse": -0.17667114423493052,
      "fine": -0.17667113418359032,
      "small": -0.17667113446118457,
      "extrap": -0.17667113455371597
    },
    {
      "N": 15,
      "name": "alternating",
      "totalLength": 17.5,
      "theory": 0.00018469863113373532,
      "coarse": 0.00018468853330521045,
      "fine": 0.00018468852281934914,
      "small": 0.00018469610655550556,
      "extrap": 0.0001846986344675577
    },
    {
      "N": 15,
      "name": "power-runs",
      "totalLength": 17.5,
      "theory": 0.020991453028686633,
      "coarse": 0.020992029331350665,
      "fine": 0.020992028136862365,
      "small": 0.020991597106734868,
      "extrap": 0.020991453430025703
    },
    {
      "N": 15,
      "name": "random",
      "totalLength": 17.5,
      "theory": 0.06429192087371324,
      "coarse": 0.0642896184536361,
      "fine": 0.06428961479582311,
      "small": 0.06429134528748996,
      "extrap": 0.06429192211804557
    },
    {
      "N": 15,
      "name": "uniform",
      "totalLength": 21,
      "theory": -1.7017314681094416e-17,
      "coarse": 4.336808689942018e-15,
      "fine": -5.963111948670274e-15,
      "small": 3.2526065174565133e-15,
      "extrap": 6.3245126728321095e-15
    },
    {
      "N": 31,
      "name": "block",
      "totalLength": 37.5,
      "theory": -0.05923261058368276,
      "coarse": -0.05923261588386657,
      "fine": -0.05923261251435704,
      "small": -0.059232611908791095,
      "extrap": -0.05923261170693578
    },
    {
      "N": 31,
      "name": "alternating",
      "totalLength": 37.5,
      "theory": 0.0000031836288892229556,
      "coarse": 0.000003183607931315016,
      "fine": 0.0000031836077367007262,
      "small": 0.0000031836236674253476,
      "extrap": 0.000003183628977666888
    },
    {
      "N": 31,
      "name": "power-runs",
      "totalLength": 37.5,
      "theory": 0.010157204269652028,
      "coarse": 0.010157219655668279,
      "fine": 0.010157219077848152,
      "small": 0.010157208116138367,
      "extrap": 0.010157204462235106
    },
    {
      "N": 31,
      "name": "random",
      "totalLength": 37.5,
      "theory": 0.004480394223437494,
      "coarse": 0.004480364315730969,
      "fine": 0.004480364060897108,
      "small": 0.004480386746537638,
      "extrap": 0.004480394308417815
    },
    {
      "N": 31,
      "name": "uniform",
      "totalLength": 45,
      "theory": -1.4615335389843118e-18,
      "coarse": -8.673617379884035e-15,
      "fine": -9.215718466126788e-15,
      "small": 1.951563910473908e-14,
      "extrap": 2.90927582950277e-14
    },
    {
      "N": 63,
      "name": "block",
      "totalLength": 77.5,
      "theory": -0.02042707905483787,
      "coarse": -0.020427080676496706,
      "fine": -0.020427079514511157,
      "small": -0.020427079460282483,
      "extrap": -0.02042707944220626
    },
    {
      "N": 63,
      "name": "alternating",
      "totalLength": 77.5,
      "theory": 6.344494989544339e-8,
      "coarse": 6.344490755785977e-8,
      "fine": 6.344490782891031e-8,
      "small": 6.344496190349366e-8,
      "extrap": 6.344497992835478e-8
    },
    {
      "N": 63,
      "name": "power-runs",
      "totalLength": 77.5,
      "theory": 0.0037777949062385617,
      "coarse": 0.0037777955362881593,
      "fine": 0.0037777953214022703,
      "small": 0.0037777950637928525,
      "extrap": 0.003777794977923047
    },
    {
      "N": 63,
      "name": "random",
      "totalLength": 77.5,
      "theory": 0.0027843640374597186,
      "coarse": 0.002784363330787852,
      "fine": 0.002784363172380765,
      "small": 0.0027843638608217682,
      "extrap": 0.0027843640903021023
    },
    {
      "N": 63,
      "name": "uniform",
      "totalLength": 93,
      "theory": 3.2776165622106703e-19,
      "coarse": -1.883801274693564e-14,
      "fine": -2.0328790734103208e-14,
      "small": 2.5207700510287978e-14,
      "extrap": 4.038653092508504e-14
    }
  ],
  "maxEnergy": 4.9375711672938185e-8,
  "maxMom": 1.3769367590565906e-17,
  "maxRef": 1.0051340204597636e-8,
  "maxTheory": 5.755862232809106e-7,
  "maxExtrap": 3.3592508774660246e-9,
  "integrations": 90,
  "seed": 691246
}
~~~
Reproduction:
~~~javascript
function certificate(){
 const pi=Math.PI,d=.5,k=1,a=1,b=1.5;
 let seed=691246;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const sum=x=>x.reduce((s,v)=>s+v,0),dot=(x,y)=>sum(x.map((v,i)=>v*y[i])),diff=x=>x.slice(1).map((v,i)=>v-x[i]);
 const rows=[];let maxEnergy=0,maxMom=0,maxRef=0,maxTheory=0,integrations=0,maxExtrap=0;
 for(const m of [3,4,5]){
  const L=2**m-1,N=2*L+1;
  let block=Array.from({length:2*L},(_,i)=>i<L?-1:1),alt=block.map((_,i)=>i%2?1:-1),random=block.slice(),power=[];
  for(let i=random.length-1;i>0;i--){let j=Math.floor(rng()*(i+1));[random[i],random[j]]=[random[j],random[i]]}
  for(let i=0;i<m;i++)power.push(...Array(2**i).fill(-1),...Array(2**i).fill(1));
  const v1=Array.from({length:N},(_,j)=>Math.sqrt(2/N)*Math.cos(pi*(j+.5)/N)),v2=v1.map((_,j)=>Math.sqrt(2/N)*Math.cos(2*pi*(j+.5)/N));
  const D1=diff(v1),D2=diff(v2),w1=2*Math.sin(pi/(2*N)),w2=2*Math.sin(pi/N),T=pi/(3*w1);
  for(const [name,s] of [["block",block],["alternating",alt],["power-runs",power],["random",random],["uniform",block.map(()=>1)]]){
   const lens=s.map(z=>z<0?a:b),B=-3*k/d*sum(s.map((z,i)=>z*D2[i]*D1[i]**2));
   const theory=B*((1-Math.cos(w2*T))/(2*w2*w2)+(Math.cos(2*w1*T)-Math.cos(w2*T))/(2*(w2*w2-4*w1*w1)));
   const run=(amp,steps)=>{
    integrations++;
    let q=v1.map(x=>amp*x),v=q.map(()=>0),h=T/steps,err=0,pm=0,minR=Infinity,maxR=0;
    function force(q){
     let f=q.map(()=>0),U=0;
     for(let j=0;j<N-1;j++){
      let x=q[j+1]-q[j],z=s[j],r=lens[j]+x;
      minR=Math.min(minR,r);maxR=Math.max(maxR,r);
      let F=k*(x+3*z*x*x/d+2*x*x*x/(d*d));
      U+=k/2*(x*x+2*z*x*x*x/d+x**4/(d*d));
      f[j]+=F;f[j+1]-=F;
     }
     return {f,U};
    }
    let {f,U}=force(q),H0=U;
    for(let j=0;j<steps;j++){
     for(let i=0;i<N;i++){v[i]+=h*f[i]/2;q[i]+=h*v[i]}
     ({f,U}=force(q));
     for(let i=0;i<N;i++)v[i]+=h*f[i]/2;
     err=Math.max(err,Math.abs(U+dot(v,v)/2-H0)/H0);pm=Math.max(pm,Math.abs(sum(v)));
    }
    if(minR<.97||maxR>1.53||err>2e-6||pm>1e-10)throw Error("invariants "+[name,N,minR,maxR,err,pm]);
    maxEnergy=Math.max(maxEnergy,err);maxMom=Math.max(maxMom,pm);
    return dot(q,v2);
   };
   const measure=(A,n)=>(run(A,n)+run(-A,n))/(2*A*A);
   const coarse=measure(.01,2048),fine=measure(.01,4096),small=measure(.005,4096),extrap=(4*small-fine)/3;
   maxRef=Math.max(maxRef,Math.abs(coarse-fine));maxTheory=Math.max(maxTheory,Math.abs(small-theory));maxExtrap=Math.max(maxExtrap,Math.abs(extrap-theory));
   if(Math.abs(small-theory)>2e-6||Math.abs(coarse-fine)>2e-6||Math.abs(extrap-theory)>2e-7)throw Error("response "+[N,name,theory,coarse,fine,small,extrap]);
   rows.push({N,name,totalLength:sum(lens),theory,coarse,fine,small,extrap});
  }
 }
 return {rows,maxEnergy,maxMom,maxRef,maxTheory,maxExtrap,integrations,seed:691246};
}
console.log(JSON.stringify(certificate()));
~~~

Physical prediction: free equal-mass chain with independently calibrated double-minimum forces, prepare same span/histogram different order, measure full linear spectrum and even mode2 displacement after calibrated +/- mode1 initial displacement. Predict identical harmonic frequencies but order-sensitive quadratic transfer. Laboratory temperature, friction, transverse motion, extra neighbors, mismatched curvatures and imperfect preparation can invalidate idealization. Material and prepared hierarchy investigator-selected, no autonomous assembly from disorder, no strict causal front, no lab or independent CI validation. Conventional elasticity and mode mixing; no fundamental discovery or broad RH falsification.

Manager handoff: M69 accepted in scope. Repulsive-core finite-range attraction with multiple preferred lengths does not by ground minimization alone select hierarchy. Nonlinear mode transfer offers separate observable even with identical harmonic spectra. Manager owns assembly dynamics; next audit examine actual selection constraints and phase-space volume accounting, not another bistable sweep. Preserve previous research.
