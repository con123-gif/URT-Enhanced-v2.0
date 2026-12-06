# PCT117 — causal radiation memory and breakdown of fixed-speed approximation at the lower band edge
2026-12-06 | Critical Threshold lane | manager handoff | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact memory reduction and local numerical results; P1/G1 OPEN. No user-facing notification recommended.

Preflight: AGENTS, RESEARCH_STATE, RESEARCH_LOG and protocol/continuity heads, board P-M117 tail (moving-contact work remains this lane), CI summary run 47665727061 PASS (predates this result), PCT116 exact source 610461dcfb935c4bd32c7bf3a1668016759f3728, PCT115 provenance from PCT116. Prior ledger: PCT115 radiation band and conservation; PCT116 fixed-J dressed minimizer, deficit scale g^(4/3) and noncommuting limits. Board M117 addresses spectral degeneracy from junctions, not this dynamical memory calculation. Directory API capped at 1000 entries; full auxiliary/archive duplication check incomplete. No prior records, gates, schedules or other lanes modified. This is a model experiment, not native Cathedral work.

Hypothesis: waveguide edge memory, rather than an instantaneous friction law, produces a physical time scale for departure from bare threshold and subsequent feedback. Use same Hamiltonian and mass-normalized units as PCT116: H=P^2/2+(||zdot||^2+z*Az)/2-g Re(exp(-iq) z0), J=P+Im(z*zdot), qdot=P, Pdot=g Im(exp(-iq)z0). Cold preparation q=0, P=m, field and velocity zero, hence H=m^2/2 and J=m regardless of spring profile. The operating point is chosen at the independently defined band edge, not dynamically selected. No arithmetic inputs.

Exact finite-chain Duhamel reduction: G(u)=e0^T A^(-1/2) sin(A^(1/2)u)e0 is real and causal. With zero initial field, z0(t)=g integral_0^t G(t-s) exp(iq(s)) ds. Consequently qddot(t)=-g^2 integral_0^t G(t-s) sin(q(t)-q(s)) ds. No Markov, damping or instantaneous-power assumption. A includes onsite m^2 and positive bonds with fixed fictitious endpoints. Exact uniform finite-chain eigenfrequencies w_j=sqrt(m^2+4K sin^2(k_j/2)), k_j=pi j/(N+1), boundary weights b_j=2 sin^2(k_j)/(N+1). For prescribed q=mt the reaction impulse deficit is exactly
D_fixed(t)=g^2 sum_j b_j/(2w_j) [(1-cos((w_j-m)t))/(w_j-m)^2-(1-cos((w_j+m)t))/(w_j+m)^2].
This is NOT the autonomous deficit except at leading order at fixed t as g->0: continuous dependence and q-mt=O(g^2) on finite intervals gives O(g^4) error there. External fixed-speed controller must supply opposite torque; check H+m integral torque and J+integral torque are constant (rotor itself fixed), rather than falsely demand closed-system conservation.

Semi-infinite uniform guide: take continuum k measure (2/pi)sin^2 k dk BEFORE long-time limit. Near k=0, w-m~a k^2, a=K/(2m). Counterrotating term and region bounded away from edge contribute O(g^2). Rescale x=k sqrt(at) in the resonant term; dominated convergence follows from (1-cos y)<=min(y^2/2,2), w-m comparable to k^2 on [0,pi], and bounded sin(k)/k. The leading integral is integral_0^infty (1-cos x^2)/x^2 dx=sqrt(pi/2), by integration by parts and Fresnel integral (or Gaussian regulator). Thus D_fixed(t)~ [2 sqrt(m)/(sqrt(pi) K^(3/2))] g^2 sqrt(t). This is an impulse response, not a steady friction coefficient; growth stops being predictive for the autonomous system when phase feedback is order one (estimated by integral D_fixed dt~g^2 t^(3/2)). The predicted time scale is g^(-4/3), matching the reciprocal of PCT116 equilibrium deficit scale delta0=g^(4/3) m^(1/3)/(2K). Set s=delta0 t; D_fixed/delta0~2^(5/2)/sqrt(pi) sqrt(s). The exponent and coefficient follow from boundary geometry and dimensional mass-normalized dispersion, not an inserted arithmetic half. The asymptotic is for prescribed motion; it is NOT a proven autonomous scaling limit or an RH connection. No novelty claim; causal response and stationary-phase edge methods are established physics.

Executed 15 trajectories (five uniform autonomous, three uniform prescribed, two heterogeneous pairs, one timestep refinement, one size refinement, one zero-coupling), plus 12 spectral impulse evaluations at three independent material pairs. First execution and replay both passed assertions. At s~1 and m=K=1, autonomous D/delta0 for g=.02,.04,.08 = 1.72314,1.68263,1.61792; exact prescribed comparison =3.04415,2.95765,2.81997. Early-time feedback small; at s~1 fixed-speed overpredicts autonomous deficit by ~75–77% relative to autonomous. Late scaled endpoint spread does NOT prove convergence to a universal curve; at s~.01 spread is large (fast microscopic transient not removed). For g=.04, material variations give 1.64693 and 1.71202. Power-law and one seeded random spring profile give 1.09928 and 2.08153, showing no material-independent collapse under the bare uniform normalization. No zero-coupling drift. Exact prescribed impulse ratio to asymptotic at t=1280 in three materials .97322,.97523,.97816. Maximum normalized fixed-speed numerical-vs-exact discrepancy .0103055; maximum refinement difference .00144528 (nearest sample times not identical); size-refinement difference zero to reported precision for one configuration. Maximum sampled energy/work residual 1.73865e-6 and angular momentum/impulse residual 1.64313e-14. See full output below. The two independent computational routes are mode sum and local Verlet, not independent CI or manager replay.

Falsifiable measurement: independently calibrate m,K,g and rotor inertia, initialize cold rotor with P=m in these units, track applied torque under fixed-speed control and free rotor speed. Compare integrated torque to predicted coefficient over times long compared to microscopic periods but short compared to reflected-wave return time; free motion should depart from that curve near g^(-4/3). Vary termination and coupling separately. No laboratory validation. Investigator-selected g,m,K,bonds, tolerances, seed and operating point; only one heterogeneous random realization, no random-seed convergence, no fine dt/length at weakest coupling, sampled rather than continuous residuals, no direct nonlinear memory-solver replay, finite modal sums and finite time. No independently generated arithmetic spectrum, no universal threshold, no broad falsification of RH as physical law.

RESUME HERE: test the autonomous phase-memory scaling limit with the fast counterrotating response eliminated through a controlled multiple-scale approximation, compare independently solved reduced history equation with weaker-coupling full lattice trajectories; do not infer an attractor or arithmetic law from an edge exponent. If overlap with prior work appears, use independent audit rather than duplication. Manager may audit scoped claims; P1/G1 OPEN.

## Replay (local V8)
~~~javascript
function experiment(){
 const ts=[.01,.025,.05,.1,.25,.5,1];
 const max=(a)=>Math.max(...a);
 function modes(N,m,K){return Array.from({length:N},(_,j)=>{let k=Math.PI*(j+1)/(N+1);return [Math.sqrt(m*m+4*K*Math.sin(k/2)**2),2*Math.sin(k)**2/(N+1)]})}
 function perturb(M,m,g,t){let z=0;for(const [w,b] of M){let a=w-m,c=w+m;z+=b/(2*w)*(2*(Math.sin(a*t/2)/a)**2-2*(Math.sin(c*t/2)/c)**2)}return g*g*z}
 function run({m=1,K=1,g=.04,N=768,dt=.025,kind="uniform",seed=117,fixed=false}={}){
  let h=Float64Array.from({length:N+1},(_,j)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return K*(kind==="power"?1+.5/(j+1)**.7:kind==="random"?.75+.5*seed/4294967296:1)});
  let x=new Float64Array(N),y=x.slice(),u=x.slice(),v=x.slice(),a=x.slice(),b=x.slice(),diag=h.slice(0,N);for(let j=0;j<N;j++)diag[j]=m*m+h[j]+h[j+1];
  let q=0,P=m,tau=0,imp=0;
  const delta=g?g**(4/3)*m**(1/3)/(2*K):.01;
  const steps=ts.map(s=>Math.round(s/delta/dt)),M=modes(4096,m,K),rows=[];
  let eh=0,ej=0;
  function force(){let c=Math.cos(q),s=Math.sin(q);tau=g*(y[0]*c-x[0]*s);for(let j=0;j<N;j++){a[j]=-diag[j]*x[j]+(j?h[j]*x[j-1]:0)+(j+1<N?h[j+1]*x[j+1]:0);b[j]=-diag[j]*y[j]+(j?h[j]*y[j-1]:0)+(j+1<N?h[j+1]*y[j+1]:0)}a[0]+=g*c;b[0]+=g*s}
  function metrics(){let H=P*P/2-g*(x[0]*Math.cos(q)+y[0]*Math.sin(q)),J=P;for(let j=0;j<N;j++){H+=(u[j]**2+v[j]**2+m*m*(x[j]**2+y[j]**2)+h[j]*((x[j]-(j?x[j-1]:0))**2+(y[j]-(j?y[j-1]:0))**2))/2;J+=x[j]*v[j]-y[j]*u[j]}H+=h[N]*(x[N-1]**2+y[N-1]**2)/2;return {H,J}}
  force();let jrow=0;
  for(let i=1;i<=steps.at(-1);i++){
   let old=tau;for(let j=0;j<N;j++){u[j]+=dt*a[j]/2;v[j]+=dt*b[j]/2;x[j]+=dt*u[j];y[j]+=dt*v[j]}
   if(!fixed)P+=dt*tau/2;q+=dt*P;force();if(!fixed)P+=dt*tau/2;
   imp+=dt*(old+tau)/2;
   for(let j=0;j<N;j++){u[j]+=dt*a[j]/2;v[j]+=dt*b[j]/2}
   if(i%Math.round(1/dt)===0||i===steps[jrow]){let z=metrics();eh=Math.max(eh,Math.abs(z.H-m*m/2+(fixed?m*imp:0)));ej=Math.max(ej,Math.abs(z.J-m+(fixed?imp:0)))}
   if(i===steps[jrow]){let t=i*dt;rows.push({s:t*delta,t,D:-imp/delta,exact:kind==="uniform"?perturb(M,m,g,t)/delta:null,asym:2**2.5/Math.sqrt(Math.PI)*Math.sqrt(t*delta)});jrow++}
  }
  return {m,K,g,N,dt,kind,fixed,delta,eh,ej,rows};
 }
 let runs=[];
 for(const g of [.02,.04,.08]){runs.push(run({g}));runs.push(run({g,fixed:true}))}
 for(const [m,K] of [[.7,.6],[1.4,1.8]])runs.push(run({m,K,g:.04}));
 for(const kind of ["power","random"]){runs.push(run({kind}));runs.push(run({kind,fixed:true}))}
 runs.push(run({g:.04,dt:.0125}));runs.push(run({g:.04,N:1536}));runs.push(run({g:0}));
 let edge=[];for(const [m,K] of [[.7,.6],[1,1],[1.4,1.8]]){let M=modes(8192,m,K);for(const t of [20,80,320,1280])edge.push({m,K,t,ratio:perturb(M,m,1,t)/(2*Math.sqrt(m)*Math.sqrt(t)/(Math.sqrt(Math.PI)*K**1.5))})}
 let err=Math.max(...runs.map(r=>r.eh)),jerr=Math.max(...runs.map(r=>r.ej)),fixedError=Math.max(...runs.filter(r=>r.fixed&&r.kind==="uniform").flatMap(r=>r.rows.map(s=>Math.abs(s.D-s.exact))));
 let a=runs[2],b=runs[12],c=runs[13],ref=max(a.rows.map((x,j)=>Math.abs(x.D-b.rows[j].D))),size=max(a.rows.map((x,j)=>Math.abs(x.D-c.rows[j].D)));
 if(err>1e-4||jerr>1e-10||fixedError>.025||ref>.025||size>1e-8||runs.at(-1).rows.some(r=>r.D!==0)||edge.filter(x=>x.t===1280).some(x=>Math.abs(x.ratio-1)>.05))throw Error(JSON.stringify({err,jerr,fixedError,ref,size,edge}));
 return {runs,edge,err,jerr,fixedError,ref,size};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Full replay output
~~~json
{
  "runs": [
    {
      "m": 1,
      "K": 1,
      "g": 0.02,
      "N": 768,
      "dt": 0.025,
      "kind": "uniform",
      "fixed": false,
      "delta": 0.0027144176165949073,
      "eh": 1.5329903496619224e-7,
      "ej": 5.662137425588298e-15,
      "rows": [
        {
          "s": 0.009975484740986284,
          "t": 3.6750000000000003,
          "D": 0.16875092274385023,
          "exact": 0.16879238054299953,
          "asym": 0.3187623773298969
        },
        {
          "s": 0.02497264207267315,
          "t": 9.200000000000001,
          "D": 0.3572383790824451,
          "exact": 0.35802132196310843,
          "asym": 0.5043503181198127
        },
        {
          "s": 0.05001314458576117,
          "t": 18.425,
          "D": 0.5623207579257917,
          "exact": 0.5662983330748894,
          "asym": 0.7137434465865081
        },
        {
          "s": 0.10002628917152234,
          "t": 36.85,
          "D": 0.8438561347081133,
          "exact": 0.8618275883104717,
          "asym": 1.0093856622175565
        },
        {
          "s": 0.24999786248839098,
          "t": 92.10000000000001,
          "D": 1.330930654286666,
          "exact": 1.4483954856102788,
          "asym": 1.5957622996411034
        },
        {
          "s": 0.49999572497678196,
          "t": 184.20000000000002,
          "D": 1.673850231536057,
          "exact": 2.1093710248335014,
          "asym": 2.2567486864761275
        },
        {
          "s": 0.9999914499535639,
          "t": 368.40000000000003,
          "D": 1.7231423625259485,
          "exact": 3.044153127002836,
          "asym": 3.1915245992822068
        }
      ]
    },
    {
      "m": 1,
      "K": 1,
      "g": 0.02,
      "N": 768,
      "dt": 0.025,
      "kind": "uniform",
      "fixed": true,
      "delta": 0.0027144176165949073,
      "eh": 2.4507379819786734e-7,
      "ej": 2.512746954952405e-15,
      "rows": [
        {
          "s": 0.009975484740986284,
          "t": 3.6750000000000003,
          "D": 0.1687935251689922,
          "exact": 0.16879238054299953,
          "asym": 0.3187623773298969
        },
        {
          "s": 0.02497264207267315,
          "t": 9.200000000000001,
          "D": 0.35797831458139745,
          "exact": 0.35802132196310843,
          "asym": 0.5043503181198127
        },
        {
          "s": 0.05001314458576117,
          "t": 18.425,
          "D": 0.5661753713173379,
          "exact": 0.5662983330748894,
          "asym": 0.7137434465865081
        },
        {
          "s": 0.10002628917152234,
          "t": 36.85,
          "D": 0.8614793041871415,
          "exact": 0.8618275883104717,
          "asym": 1.0093856622175565
        },
        {
          "s": 0.24999786248839098,
          "t": 92.10000000000001,
          "D": 1.447071365921432,
          "exact": 1.4483954856102788,
          "asym": 1.5957622996411034
        },
        {
          "s": 0.49999572497678196,
          "t": 184.20000000000002,
          "D": 2.1056906156556456,
          "exact": 2.1093710248335014,
          "asym": 2.2567486864761275
        },
        {
          "s": 0.9999914499535639,
          "t": 368.40000000000003,
          "D": 3.0338476341138025,
          "exact": 3.044153127002836,
          "asym": 3.1915245992822068
        }
      ]
    },
    {
      "m": 1,
      "K": 1,
      "g": 0.04,
      "N": 768,
      "dt": 0.025,
      "kind": "uniform",
      "fixed": false,
      "delta": 0.00683990378670679,
      "eh": 4.1749665646850787e-7,
      "ej": 4.6629367034256575e-15,
      "rows": [
        {
          "s": 0.009917860490724847,
          "t": 1.4500000000000002,
          "D": 0.049776946646076674,
          "exact": 0.04975884186248355,
          "asym": 0.31784036466071913
        },
        {
          "s": 0.024965648821479784,
          "t": 3.6500000000000004,
          "D": 0.26555492843442596,
          "exact": 0.2658142563261822,
          "asym": 0.5042796949271615
        },
        {
          "s": 0.04993129764295957,
          "t": 7.300000000000001,
          "D": 0.47026662052060575,
          "exact": 0.4729026965535604,
          "asym": 0.7131591837953587
        },
        {
          "s": 0.1000335928805868,
          "t": 14.625,
          "D": 0.7628672392293763,
          "exact": 0.7773539782868257,
          "asym": 1.0094225131529453
        },
        {
          "s": 0.2499984834041332,
          "t": 36.550000000000004,
          "D": 1.2559934698231656,
          "exact": 1.361665692061793,
          "asym": 1.5957642813246817
        },
        {
          "s": 0.4999969668082664,
          "t": 73.10000000000001,
          "D": 1.6141744664678357,
          "exact": 2.0226304858427957,
          "asym": 2.25675148899992
        },
        {
          "s": 0.9999939336165328,
          "t": 146.20000000000002,
          "D": 1.6826339939414563,
          "exact": 2.957654342342691,
          "asym": 3.1915285626493635
        }
      ]
    },
    {
      "m": 1,
      "K": 1,
      "g": 0.04,
      "N": 768,
      "dt": 0.025,
      "kind": "uniform",
      "fixed": true,
      "delta": 0.00683990378670679,
      "eh": 6.474522611620015e-7,
      "ej": 1.4432899320127035e-15,
      "rows": [
        {
          "s": 0.009917860490724847,
          "t": 1.4500000000000002,
          "D": 0.049779213940380464,
          "exact": 0.04975884186248355,
          "asym": 0.31784036466071913
        },
        {
          "s": 0.024965648821479784,
          "t": 3.6500000000000004,
          "D": 0.265816632915154,
          "exact": 0.2658142563261822,
          "asym": 0.5042796949271615
        },
        {
          "s": 0.04993129764295957,
          "t": 7.300000000000001,
          "D": 0.47286062411935476,
          "exact": 0.4729026965535604,
          "asym": 0.7131591837953587
        },
        {
          "s": 0.1000335928805868,
          "t": 14.625,
          "D": 0.7772094705665132,
          "exact": 0.7773539782868257,
          "asym": 1.0094225131529453
        },
        {
          "s": 0.2499984834041332,
          "t": 36.550000000000004,
          "D": 1.3611178226665983,
          "exact": 1.361665692061793,
          "asym": 1.5957642813246817
        },
        {
          "s": 0.4999969668082664,
          "t": 73.10000000000001,
          "D": 2.021135078150609,
          "exact": 2.0226304858427957,
          "asym": 2.25675148899992
        },
        {
          "s": 0.9999939336165328,
          "t": 146.20000000000002,
          "D": 2.95350688028098,
          "exact": 2.957654342342691,
          "asym": 3.1915285626493635
        }
      ]
    },
    {
      "m": 1,
      "K": 1,
      "g": 0.08,
      "N": 768,
      "dt": 0.025,
      "kind": "uniform",
      "fixed": false,
      "delta": 0.017235477520255074,
      "eh": 0.0000011646225871464466,
      "ej": 5.551115123125783e-15,
      "rows": [
        {
          "s": 0.009910399574146668,
          "t": 0.5750000000000001,
          "D": 0.003108907473932081,
          "exact": 0.0030978005573855855,
          "asym": 0.3177207911601639
        },
        {
          "s": 0.02499144240436986,
          "t": 1.4500000000000002,
          "D": 0.07900517941458685,
          "exact": 0.07898723791722567,
          "asym": 0.5045401292203817
        },
        {
          "s": 0.04998288480873972,
          "t": 2.9000000000000004,
          "D": 0.3239351165130133,
          "exact": 0.324404979924931,
          "asym": 0.7135274935049377
        },
        {
          "s": 0.09996576961747944,
          "t": 5.800000000000001,
          "D": 0.6279101908899721,
          "exact": 0.6368861498977668,
          "asym": 1.0090802584407634
        },
        {
          "s": 0.24991442404369857,
          "t": 14.5,
          "D": 1.1410412276546802,
          "exact": 1.2271872654082205,
          "asym": 1.5954959792920802
        },
        {
          "s": 0.49982884808739714,
          "t": 29,
          "D": 1.5200656929725165,
          "exact": 1.8849623560456232,
          "asym": 2.2563720526266025
        },
        {
          "s": 1.0000885831128008,
          "t": 58.025000000000006,
          "D": 1.6179164656877953,
          "exact": 2.819970984793275,
          "asym": 3.191679598277217
        }
      ]
    },
    {
      "m": 1,
      "K": 1,
      "g": 0.08,
      "N": 768,
      "dt": 0.025,
      "kind": "uniform",
      "fixed": true,
      "delta": 0.017235477520255074,
      "eh": 0.0000017386460189408592,
      "ej": 1.1934897514720433e-15,
      "rows": [
        {
          "s": 0.009910399574146668,
          "t": 0.5750000000000001,
          "D": 0.0031089310036679363,
          "exact": 0.0030978005573855855,
          "asym": 0.3177207911601639
        },
        {
          "s": 0.02499144240436986,
          "t": 1.4500000000000002,
          "D": 0.07901957657511001,
          "exact": 0.07898723791722567,
          "asym": 0.5045401292203817
        },
        {
          "s": 0.04998288480873972,
          "t": 2.9000000000000004,
          "D": 0.32441986520164356,
          "exact": 0.324404979924931,
          "asym": 0.7135274935049377
        },
        {
          "s": 0.09996576961747944,
          "t": 5.800000000000001,
          "D": 0.6368219825779727,
          "exact": 0.6368861498977668,
          "asym": 1.0090802584407634
        },
        {
          "s": 0.24991442404369857,
          "t": 14.5,
          "D": 1.2269627771443072,
          "exact": 1.2271872654082205,
          "asym": 1.5954959792920802
        },
        {
          "s": 0.49982884808739714,
          "t": 29,
          "D": 1.8843532253923079,
          "exact": 1.8849623560456232,
          "asym": 2.2563720526266025
        },
        {
          "s": 1.0000885831128008,
          "t": 58.025000000000006,
          "D": 2.8182799428333984,
          "exact": 2.819970984793275,
          "asym": 3.191679598277217
        }
      ]
    },
    {
      "m": 0.7,
      "K": 0.6,
      "g": 0.04,
      "N": 768,
      "dt": 0.025,
      "kind": "uniform",
      "fixed": false,
      "delta": 0.010121963239585544,
      "eh": 2.5225019531505133e-7,
      "ej": 2.220446049250313e-15,
      "rows": [
        {
          "s": 0.010121963239585544,
          "t": 1,
          "D": 0.007987325229094693,
          "exact": 0.007978267919902114,
          "asym": 0.32109417767372805
        },
        {
          "s": 0.025051859017974222,
          "t": 2.475,
          "D": 0.14656539279954425,
          "exact": 0.14659422153001,
          "asym": 0.5051496219601871
        },
        {
          "s": 0.050103718035948444,
          "t": 4.95,
          "D": 0.40034224763042536,
          "exact": 0.4016774068055238,
          "asym": 0.7143894464037385
        },
        {
          "s": 0.09995438699090724,
          "t": 9.875,
          "D": 0.6808806595380199,
          "exact": 0.6919886829891069,
          "asym": 1.0090228072212641
        },
        {
          "s": 0.25001249201776293,
          "t": 24.700000000000003,
          "D": 1.192428591681276,
          "exact": 1.28797383982814,
          "asym": 1.5958089898601278
        },
        {
          "s": 0.5000249840355259,
          "t": 49.400000000000006,
          "D": 1.5623939170937773,
          "exact": 1.948157746906401,
          "asym": 2.256814716417101
        },
        {
          "s": 1.0000499680710517,
          "t": 98.80000000000001,
          "D": 1.646931201402187,
          "exact": 2.88320146135656,
          "asym": 3.1916179797202555
        }
      ]
    },
    {
      "m": 1.4,
      "K": 1.8,
      "g": 0.04,
      "N": 768,
      "dt": 0.025,
      "kind": "uniform",
      "fixed": false,
      "delta": 0.004250958183938643,
      "eh": 6.505393251865499e-7,
      "ej": 1.6431300764452317e-14,
      "rows": [
        {
          "s": 0.009989751732255811,
          "t": 2.35,
          "D": 0.14902857464279945,
          "exact": 0.14904035743237332,
          "asym": 0.31899024370779366
        },
        {
          "s": 0.024974379330639528,
          "t": 5.875,
          "D": 0.33979175475406725,
          "exact": 0.34051683863769255,
          "asym": 0.5043678607444113
        },
        {
          "s": 0.049948758661279055,
          "t": 11.75,
          "D": 0.5475587906971512,
          "exact": 0.5514475186807324,
          "asym": 0.7132838690898511
        },
        {
          "s": 0.10000379127715658,
          "t": 23.525000000000002,
          "D": 0.8294039536624712,
          "exact": 0.8470706831863817,
          "asym": 1.0092721404161205
        },
        {
          "s": 0.24995634121559224,
          "t": 58.800000000000004,
          "D": 1.3167771774219745,
          "exact": 1.4331359513843676,
          "asym": 1.595629776841753
        },
        {
          "s": 0.5000189563857829,
          "t": 117.625,
          "D": 1.6611623737675916,
          "exact": 2.0942807653068414,
          "asym": 2.256801113767158
        },
        {
          "s": 1.0000379127715657,
          "t": 235.25,
          "D": 1.712024635942285,
          "exact": 3.029079474844073,
          "asym": 3.1915987426682206
        }
      ]
    },
    {
      "m": 1,
      "K": 1,
      "g": 0.04,
      "N": 768,
      "dt": 0.025,
      "kind": "power",
      "fixed": false,
      "delta": 0.00683990378670679,
      "eh": 3.0858402411126917e-7,
      "ej": 2.886579864025407e-15,
      "rows": [
        {
          "s": 0.009917860490724847,
          "t": 1.4500000000000002,
          "D": 0.04453341618185456,
          "exact": null,
          "asym": 0.31784036466071913
        },
        {
          "s": 0.024965648821479784,
          "t": 3.6500000000000004,
          "D": 0.17634578206231194,
          "exact": null,
          "asym": 0.5042796949271615
        },
        {
          "s": 0.04993129764295957,
          "t": 7.300000000000001,
          "D": 0.28607968293336355,
          "exact": null,
          "asym": 0.7131591837953587
        },
        {
          "s": 0.1000335928805868,
          "t": 14.625,
          "D": 0.4323263837367854,
          "exact": null,
          "asym": 1.0094225131529453
        },
        {
          "s": 0.2499984834041332,
          "t": 36.550000000000004,
          "D": 0.7007313025426359,
          "exact": null,
          "asym": 1.5957642813246817
        },
        {
          "s": 0.4999969668082664,
          "t": 73.10000000000001,
          "D": 0.936165309404799,
          "exact": null,
          "asym": 2.25675148899992
        },
        {
          "s": 0.9999939336165328,
          "t": 146.20000000000002,
          "D": 1.0992779267669721,
          "exact": null,
          "asym": 3.1915285626493635
        }
      ]
    },
    {
      "m": 1,
      "K": 1,
      "g": 0.04,
      "N": 768,
      "dt": 0.025,
      "kind": "power",
      "fixed": true,
      "delta": 0.00683990378670679,
      "eh": 3.8214452996974957e-7,
      "ej": 1.2490009027033011e-15,
      "rows": [
        {
          "s": 0.009917860490724847,
          "t": 1.4500000000000002,
          "D": 0.044535358595374795,
          "exact": null,
          "asym": 0.31784036466071913
        },
        {
          "s": 0.024965648821479784,
          "t": 3.6500000000000004,
          "D": 0.17651012221145487,
          "exact": null,
          "asym": 0.5042796949271615
        },
        {
          "s": 0.04993129764295957,
          "t": 7.300000000000001,
          "D": 0.28708092390268586,
          "exact": null,
          "asym": 0.7131591837953587
        },
        {
          "s": 0.1000335928805868,
          "t": 14.625,
          "D": 0.4370941095018592,
          "exact": null,
          "asym": 1.0094225131529453
        },
        {
          "s": 0.2499984834041332,
          "t": 36.550000000000004,
          "D": 0.732612320046982,
          "exact": null,
          "asym": 1.5957642813246817
        },
        {
          "s": 0.4999969668082664,
          "t": 73.10000000000001,
          "D": 1.0575681492375406,
          "exact": null,
          "asym": 2.25675148899992
        },
        {
          "s": 0.9999939336165328,
          "t": 146.20000000000002,
          "D": 1.5113546293818403,
          "exact": null,
          "asym": 3.1915285626493635
        }
      ]
    },
    {
      "m": 1,
      "K": 1,
      "g": 0.04,
      "N": 768,
      "dt": 0.025,
      "kind": "random",
      "fixed": false,
      "delta": 0.00683990378670679,
      "eh": 5.09312199581391e-7,
      "ej": 9.2148511043888e-15,
      "rows": [
        {
          "s": 0.009917860490724847,
          "t": 1.4500000000000002,
          "D": 0.049332454785086084,
          "exact": null,
          "asym": 0.31784036466071913
        },
        {
          "s": 0.024965648821479784,
          "t": 3.6500000000000004,
          "D": 0.2669715654732604,
          "exact": null,
          "asym": 0.5042796949271615
        },
        {
          "s": 0.04993129764295957,
          "t": 7.300000000000001,
          "D": 0.5276560961282566,
          "exact": null,
          "asym": 0.7131591837953587
        },
        {
          "s": 0.1000335928805868,
          "t": 14.625,
          "D": 0.9139665075411096,
          "exact": null,
          "asym": 1.0094225131529453
        },
        {
          "s": 0.2499984834041332,
          "t": 36.550000000000004,
          "D": 1.588216044184271,
          "exact": null,
          "asym": 1.5957642813246817
        },
        {
          "s": 0.4999969668082664,
          "t": 73.10000000000001,
          "D": 1.9595946316619592,
          "exact": null,
          "asym": 2.25675148899992
        },
        {
          "s": 0.9999939336165328,
          "t": 146.20000000000002,
          "D": 2.0815338046071643,
          "exact": null,
          "asym": 3.1915285626493635
        }
      ]
    },
    {
      "m": 1,
      "K": 1,
      "g": 0.04,
      "N": 768,
      "dt": 0.025,
      "kind": "random",
      "fixed": true,
      "delta": 0.00683990378670679,
      "eh": 8.026113755173203e-7,
      "ej": 1.6514567491299204e-15,
      "rows": [
        {
          "s": 0.009917860490724847,
          "t": 1.4500000000000002,
          "D": 0.049334691948318334,
          "exact": null,
          "asym": 0.31784036466071913
        },
        {
          "s": 0.024965648821479784,
          "t": 3.6500000000000004,
          "D": 0.2672145300098099,
          "exact": null,
          "asym": 0.5042796949271615
        },
        {
          "s": 0.04993129764295957,
          "t": 7.300000000000001,
          "D": 0.5304746457308844,
          "exact": null,
          "asym": 0.7131591837953587
        },
        {
          "s": 0.1000335928805868,
          "t": 14.625,
          "D": 0.9310227699623826,
          "exact": null,
          "asym": 1.0094225131529453
        },
        {
          "s": 0.2499984834041332,
          "t": 36.550000000000004,
          "D": 1.7690829424130416,
          "exact": null,
          "asym": 1.5957642813246817
        },
        {
          "s": 0.4999969668082664,
          "t": 73.10000000000001,
          "D": 2.7184205367048384,
          "exact": null,
          "asym": 2.25675148899992
        },
        {
          "s": 0.9999939336165328,
          "t": 146.20000000000002,
          "D": 3.692336712659479,
          "exact": null,
          "asym": 3.1915285626493635
        }
      ]
    },
    {
      "m": 1,
      "K": 1,
      "g": 0.04,
      "N": 768,
      "dt": 0.0125,
      "kind": "uniform",
      "fixed": false,
      "delta": 0.00683990378670679,
      "eh": 1.0444020354105632e-7,
      "ej": 7.771561172376096e-15,
      "rows": [
        {
          "s": 0.010003359288058681,
          "t": 1.4625000000000001,
          "D": 0.0510255402706403,
          "exact": 0.05102282559684957,
          "asym": 0.31920742630145815
        },
        {
          "s": 0.024965648821479784,
          "t": 3.6500000000000004,
          "D": 0.26555321354527295,
          "exact": 0.2658142563261822,
          "asym": 0.5042796949271615
        },
        {
          "s": 0.0500167964402934,
          "t": 7.3125,
          "D": 0.4709353709785908,
          "exact": 0.4735516218128705,
          "asym": 0.7137695041328146
        },
        {
          "s": 0.1000335928805868,
          "t": 14.625,
          "D": 0.7629734090083834,
          "exact": 0.7773539782868257,
          "asym": 1.0094225131529453
        },
        {
          "s": 0.2499984834041332,
          "t": 36.550000000000004,
          "D": 1.256365590160406,
          "exact": 1.361665692061793,
          "asym": 1.5957642813246817
        },
        {
          "s": 0.4999969668082664,
          "t": 73.10000000000001,
          "D": 1.6150190660983268,
          "exact": 2.0226304858427957,
          "asym": 2.25675148899992
        },
        {
          "s": 0.9999939336165328,
          "t": 146.20000000000002,
          "D": 1.6840792691494109,
          "exact": 2.957654342342691,
          "asym": 3.1915285626493635
        }
      ]
    },
    {
      "m": 1,
      "K": 1,
      "g": 0.04,
      "N": 1536,
      "dt": 0.025,
      "kind": "uniform",
      "fixed": false,
      "delta": 0.00683990378670679,
      "eh": 4.1749665646850787e-7,
      "ej": 4.6629367034256575e-15,
      "rows": [
        {
          "s": 0.009917860490724847,
          "t": 1.4500000000000002,
          "D": 0.049776946646076674,
          "exact": 0.04975884186248355,
          "asym": 0.31784036466071913
        },
        {
          "s": 0.024965648821479784,
          "t": 3.6500000000000004,
          "D": 0.26555492843442596,
          "exact": 0.2658142563261822,
          "asym": 0.5042796949271615
        },
        {
          "s": 0.04993129764295957,
          "t": 7.300000000000001,
          "D": 0.47026662052060575,
          "exact": 0.4729026965535604,
          "asym": 0.7131591837953587
        },
        {
          "s": 0.1000335928805868,
          "t": 14.625,
          "D": 0.7628672392293763,
          "exact": 0.7773539782868257,
          "asym": 1.0094225131529453
        },
        {
          "s": 0.2499984834041332,
          "t": 36.550000000000004,
          "D": 1.2559934698231656,
          "exact": 1.361665692061793,
          "asym": 1.5957642813246817
        },
        {
          "s": 0.4999969668082664,
          "t": 73.10000000000001,
          "D": 1.6141744664678357,
          "exact": 2.0226304858427957,
          "asym": 2.25675148899992
        },
        {
          "s": 0.9999939336165328,
          "t": 146.20000000000002,
          "D": 1.6826339939414563,
          "exact": 2.957654342342691,
          "asym": 3.1915285626493635
        }
      ]
    },
    {
      "m": 1,
      "K": 1,
      "g": 0,
      "N": 768,
      "dt": 0.025,
      "kind": "uniform",
      "fixed": false,
      "delta": 0.01,
      "eh": 0,
      "ej": 0,
      "rows": [
        {
          "s": 0.01,
          "t": 1,
          "D": 0,
          "exact": 0,
          "asym": 0.31915382432114625
        },
        {
          "s": 0.025,
          "t": 2.5,
          "D": 0,
          "exact": 0,
          "asym": 0.5046265044040321
        },
        {
          "s": 0.05,
          "t": 5,
          "D": 0,
          "exact": 0,
          "asym": 0.7136496464611086
        },
        {
          "s": 0.1,
          "t": 10,
          "D": 0,
          "exact": 0,
          "asym": 1.0092530088080642
        },
        {
          "s": 0.25,
          "t": 25,
          "D": 0,
          "exact": 0,
          "asym": 1.595769121605731
        },
        {
          "s": 0.5,
          "t": 50,
          "D": 0,
          "exact": 0,
          "asym": 2.2567583341910256
        },
        {
          "s": 1,
          "t": 100,
          "D": 0,
          "exact": 0,
          "asym": 3.191538243211462
        }
      ]
    }
  ],
  "edge": [
    {
      "m": 0.7,
      "K": 0.6,
      "t": 20,
      "ratio": 0.7838304592368376
    },
    {
      "m": 0.7,
      "K": 0.6,
      "t": 80,
      "ratio": 0.8926200127446263
    },
    {
      "m": 0.7,
      "K": 0.6,
      "t": 320,
      "ratio": 0.9463904933273749
    },
    {
      "m": 0.7,
      "K": 0.6,
      "t": 1280,
      "ratio": 0.973218875956731
    },
    {
      "m": 1,
      "K": 1,
      "t": 20,
      "ratio": 0.8025797989661098
    },
    {
      "m": 1,
      "K": 1,
      "t": 80,
      "ratio": 0.9009524110156474
    },
    {
      "m": 1,
      "K": 1,
      "t": 320,
      "ratio": 0.9504604271085118
    },
    {
      "m": 1,
      "K": 1,
      "t": 1280,
      "ratio": 0.9752294014156098
    },
    {
      "m": 1.4,
      "K": 1.8,
      "t": 20,
      "ratio": 0.8253746731384158
    },
    {
      "m": 1.4,
      "K": 1.8,
      "t": 80,
      "ratio": 0.9127369422676117
    },
    {
      "m": 1.4,
      "K": 1.8,
      "t": 320,
      "ratio": 0.9563354270997542
    },
    {
      "m": 1.4,
      "K": 1.8,
      "t": 1280,
      "ratio": 0.9781602650969328
    }
  ],
  "err": 0.0000017386460189408592,
  "jerr": 1.6431300764452317e-14,
  "fixedError": 0.010305492889033374,
  "ref": 0.001445275207954566,
  "size": 0
}
~~~
