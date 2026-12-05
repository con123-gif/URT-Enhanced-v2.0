# PCT84 — responsive reciprocal coupling splits energetic thresholds
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped constrained-energy criterion and executed finite-model tests. P1/G1 OPEN. Manager handoff M84/PCT84. No notification.

Preflight: latest PCT83 commit 1a84ff71d4fdbcfe4e5a20d8cb2a00039716440b, AGENTS, research state/log/protocol/continuity excerpts, BOARD latest M84 handoff, CRITICAL_THRESHOLD main tail and Cathedral CI 47486206592 PASS (unrelated to this model) inspected. Full auxiliary history and gate registry not inspected. PCT83 kept inter-ring spring fixed and found a port-dependent dynamical accessibility. Here internal spring is responsive, with independent restoring force and reciprocal work; not a named Cathedral operator, no old evidence modified. This independent RH lane is distinct from Cathedral native gate work.

Hypothesis: a physically compliant internal gap/contact coordinate can split the global energy-selection threshold from the local small-amplitude threshold without imposed arithmetic. Two rings on angular coordinate x, zero mean as in PCT83, normalized field inertia and rotor inertia I=1. Let z be dimensionless separation in units of a coupling-decay length, with effective inertia M and spring energy K z²/2. Inter-ring stiffness k(z)=k0 exp(-z) is a chosen positive constitutive law (e.g. linearized elastic interaction mediated by an evanescent field); it is not derived microscopically here. Positive bending and tension provide a bounded model. Potential is average[(c1 u1_x²+c2 u2_x²+b1 u1_xx²+b2 u2_xx²+k(z)(u1-u2)²)/2]+K z²/2. Energy E includes rotor kinetic, field kinetic and M zdot²/2. No arithmetic frequencies, amplitudes, or half threshold inserted. z is uniform around the ring (a collective mechanical separation degree of freedom, not a locally propagating gap field). Normalized units, physical x corresponds to arc R x, omega measured in inverse time units; K in energy units per normalized z², M in energy times time², k in inverse time² under field-mass normalization. Coefficients investigator selected, not claimed as universal constants.

At fixed z the minimum squared phase speed d(z)=min_m lambda_lower(m,z)/m², w(z)=sqrt(d(z)), where lambda_lower=(a+d+2k-hypot(a-d,2k))/2 and a=c1 m²+b1 m⁴, d=c2 m²+b2 m⁴ in the two-ring mode matrix. J=I Omega-average(p dot u_x), S=average(|u_x|²). Cauchy-Schwarz and Parseval yield E >= J²/[2(I+S)]+w(z)² S/2+K z²/2; equality for zdot=0 and a single lower-eigenvector traveling harmonic with p=-Omega u_x, Omega=J/(I+S). At J>=0, minimize S>=0: S=(J/w-I)_+. Therefore exact reduced energy difference from rotating field-free rest at z=0 is
E_min(z)-J²/(2I) = K z²/2 - (J-I w(z))_+²/(2I).
Global onset for a strictly lower-energy state is J > J_g = inf_z [I w(z)+sqrt(I K)|z|]. At equality there may be coexistence, not necessarily a strict lower state. Because increasing k adds a positive-semidefinite relative spring matrix, w is nondecreasing with k and the minimizer can be taken z>=0. With K>0 and baseline positive bending, the continuous infimum is attained; beyond z=(w(0)-w_uncoupled)*sqrt(I/K) it cannot improve the z=0 candidate. For baseline all m>=7 have w>=sqrt(.16+.01*49)>.596..., so they cannot reduce either onset or the J=.55 equilibrium energy relative to the rest; random controls are finite Fourier only. Grid optima are approximations, not interval-certified global minimizers.

Exact local threshold: near z=0 and zero field, quadratic constrained energy has z block K and field block with minimum phase speed w(0); the coupling change is order z*field², so the rest is a strict local constrained-energy minimum for J<I w(0) and not a local minimum above it. In finite truncation, the strict minimum implies local Lyapunov stability for the energy-nonincreasing dynamics on the fixed-J surface (modulo cyclic rotor angle). It does NOT prove spectral growth above threshold. This separates J_g from J_local without changing the linearized material at rest. A sufficient strict coexistence witness is ANY z with I w(z)+sqrt(I K) z<J<I w(0). For K=.0005 and z=4, w=.4337685359488538, the candidate is .5232112550488454<.55<.5960039338206279. At fixed J=.55 an explicit prepared lower-energy configuration cannot reach field-free rest while E is nonincreasing. This is energetic obstruction, not proof of spontaneous nucleation or hysteresis under a sweep. Symmetric identical rings and k0=0 have constant lower phase speed, hence J_g=J_local exactly. No universal numeric threshold.

Reciprocal equations: PCT83 moving coordinates q(x)=u(x+theta), p(x)=u_t(x+theta), D skew Fourier derivative, e evaluation vector of one ring at the contact, r=e·p+Omega e·Dq. qdot=p+Omega Dq; pdot=-grad_q V+Omega Dp-eta r e; I Omegadot=-eta r e·Dq. M zddot=k(z)||q1-q2||²/2-K z-zeta zdot. E_dot=-eta r²-zeta zdot², J_dot=0 by translation symmetry of potential and reciprocal contact torque; heat H_dot=-E_dot. In fixed geometry controls z is clamped (no velocity, hence no clamp work). This is phenomenological drag with exact accounting, not explicit radiation field, and J is translation Noether charge rather than a claimed lab angular momentum without an embedding. In particular no energy is fed from a prescribed z trajectory.

Executed twice in local V8: 20 equilibrium scans (six K, three power, eight random positive Fourier dispersion, identical, disconnected, refinement) and nine autonomous RK4 runs with five harmonics per ring. Baseline J_g grid .5231452576572735 versus .5231452537545558 at fourfold finer z grid and double cutoff; J_local .5960039338206279. J_g rises from .47012856 at K=.0001 to .59600393 at K=.01 and .1; at fixed .55 the energy-preferred finite branch disappears at K=.002 in the scan. Random controls J_g=.4596182–.5424291; power-law dispersion p=1.5 gives .4942642 and p=2.5 gives .5231453. Random disorder is diagonal in Fourier, not a real-space material microstructure. For baseline J=.55 rest E=.15125, relaxed grid E=.14845800249 at z=4.182, S=.27818381, harmonic 1. Small initial field near rest decays S=.0000255670 to .00000201898, z=.000678842. Prepared wave with 90% of predicted S and gap already prepared at z=4.182 evolves S=.25036543 to .28025369 and z=4.18910532, final E=.14846351998. It starts below rest energy (E=.14851529997); cannot return to rest under passive dynamics, independent of finite time. This is NOT a spontaneous emergence test from unbiased starts. Clamped soft geometry gives similar wave retention, so dynamic softening alone is not established as necessary for retention of a prepared wave; clamped unsoftened geometry preserves near-rest behavior. Second contact yields S=.25546989 with much slower heat loss. Conservative control has zero heat. Above local energy threshold J=.65, small perturbation only grows to S=.0000643379 by T=240, so no fast nucleation or measured linear onset claimed. Max relative E+H and J discrepancies 1.8930536804515225e-8 and 3.809241298459763e-9; max final-state refinement difference 1.0058065491591606e-12. Assertions passed twice; no CI independent replay or interval-certified quadrature. No lab validation, no emergent logarithmic arithmetic spectrum, no fundamental discovery. Model is a conventional nonlinear structural bifurcation mechanism, not an RH proof or broad falsification.

Physical discriminator: measure inter-ring stiffness as a function of collective spacing, spacing restoring stiffness K, free ring dispersion and contact impedance before rotation. At fixed independently measured angular charge compare a weak-field preparation and a pre-deformed finite-wave preparation in the predicted interval J_g<J<J_local. Measure total energy, gap, strain, rotor speed and heat separately. For a controlled ramp, distinguish static energetic onset from finite-rate transition; the model predicts the former, not a dynamical hysteresis loop yet. Changing K should shift global onset but leave local quadratic threshold at the same unstrained k(0). Identical-ring and uncoupled controls should eliminate the split. If physical measured k(z) differs, substitute that measured law into the threshold; no claimed exponential law universality.

Manager audit: check constrained kinetic minimization, local Lyapunov scope, signs of reciprocal z and contact work, and distinction between gap-prepared and spontaneously nucleated waves. Next distinct experiment: replace global phenomenological spacing coordinate by a local reciprocal mediator with independent propagation/energy flux, or measure the small-amplitude contact spectral instability and nonlinear basin crossing under unbiased preparation; avoid another prescribed stiffness sweep and avoid manager M84 attenuation lane. Existing auxiliary archive review incomplete; no direct agent execution/dispatch claimed. This shared note is manager handoff.

Replay (Node/V8):
~~~javascript
function pct84(){
 const I=1,J=.55,M=.03,eta=.25,zeta=.03,kap=.0005;
 let seed=841205;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 function mat(n,{power=2,equal=false,random=false,k0=1}={}){
  return {k0,a:Array.from({length:n},(_,j)=>{let m=j+1;return (.16*m*m+.01*m**(2*power))*(random?.65+.7*rng():1)}),d:Array.from({length:n},(_,j)=>{let m=j+1;return ((equal?.16:2.25)*m*m+.01*m**(2*power))*(random?.65+.7*rng():1)})}
 }
 function spec(mat,z){let k=mat.k0*Math.exp(-z),best={w:Infinity};for(let i=0;i<mat.a.length;i++){let a=mat.a[i],d=mat.d[i],m=i+1,lo=(a+d+2*k-Math.hypot(a-d,2*k))/2,w=Math.sqrt(lo)/m;if(w<best.w){let v=k===0?(a<=d?[1,0]:[0,1]):[k,a+k-lo],h=Math.hypot(...v);best={m,w,v:v.map(x=>x/h)}}}return best}
 function scan(material,K=kap,j=J,step=.002){
  let w0=spec(material,0).w,wm=spec({...material,k0:0},0).w,maxz=(w0-wm)/Math.sqrt(K)+1;
  let th={j:w0,z:0},eq={E:j*j/2,z:0,S:0,...spec(material,0)};
  for(let i=0;i<=Math.ceil(maxz/step);i++){
   let z=i*step,p=spec(material,z),t=p.w+Math.sqrt(K)*z,S=Math.max(0,j/p.w-1),E=j*j/2-.5*Math.max(0,j-p.w)**2+.5*K*z*z;
   if(t<th.j)th={j:t,z,m:p.m};
   if(E<eq.E)eq={E,z,S,...p};
  }
  return {w0,wm,th,eq,step,maxz}
 }
 let scans=[];
 for(let K of [.0001,.0005,.001,.002,.01,.1])scans.push({tag:"stiffness",K,...scan(mat(12),K)});
 for(let p of [1.5,2,2.5])scans.push({tag:"power",p,...scan(mat(12,{power:p}))});
 for(let i=0;i<8;i++)scans.push({tag:"random",i,...scan(mat(12,{random:true}))});
 scans.push({tag:"equal",...scan(mat(12,{equal:true}))},{tag:"disconnected",...scan(mat(12,{k0:0}))},{tag:"refined",...scan(mat(24),kap,J,.0005)});
 let base=scans[1],fine=scans.at(-1);
 if(!(base.th.j< J&&J<base.w0&&base.eq.E<J*J/2-.002&&Math.abs(base.th.j-fine.th.j)<1e-7&&Math.abs(base.eq.E-fine.eq.E)<1e-8&&Math.abs(scans.at(-3).th.j-scans.at(-3).w0)<1e-12&&Math.abs(scans.at(-2).th.j-scans.at(-2).w0)<1e-12))throw Error("scan");
 function run(tag,{n=5,j=J,K=kap,dt=.01,T=180,init="rest",fixed=false,drag=eta,zd=zeta,port=0}={}){
  const mm=mat(n),pr=scan(mm,K,j),L=4*n,N=2*L+4,Z=2*L+1,V=Z+1,H=Z+2;
  let y=new Float64Array(N),e=new Float64Array(L);
  for(let i=0;i<n;i++)e[2*n*port+2*i]=Math.SQRT2;
  function D(q){return q.map((_,i)=>(((i%(2*n))>>1)+1)*(i%2?-q[i-1]:q[i+1]))}
  if(init==="wave"){
    let b=pr.eq,i=2*(b.m-1),amp=Math.sqrt(.9*b.S)/b.m;y[Z]=b.z;
    y[i]=amp*b.v[0];y[2*n+i]=amp*b.v[1];
    let d=D(y.slice(0,L)),om=j/(1+dot(d,d));for(let i=0;i<L;i++)y[L+i]=-om*d[i];
  } else {
    let s=841205;for(let i=0;i<2*L;i++){s=(Math.imul(s,1664525)+1013904223)>>>0;y[i]=.0005*(2*s/4294967296-1)}
  }
  let d=D(y.slice(0,L));y[2*L]=(j+dot(y.slice(L,2*L),d))/I;
  function pot(q,z,g){let k=Math.exp(-z),P=.5*K*z*z,diff=0;for(let i=0;i<2*n;i++){let a=mm.a[i>>1],b=mm.d[i>>1],x=q[i],u=q[i+2*n],v=x-u;diff+=v*v;P+=.5*(a*x*x+b*u*u+k*v*v);if(g){g[i]=a*x+k*v;g[i+2*n]=b*u-k*v}}return [P,.5*k*diff]}
  function led(y){let q=y.slice(0,L),p=y.slice(L,2*L),d=D(q),om=y[2*L],z=y[Z],v=y[V];return {E:.5*(I*om*om+dot(p,p)+M*v*v)+pot(q,z)[0],J:I*om-dot(p,d),S:dot(d,d),z,om}}
  let g=new Float64Array(L);
  function f(y,o){let q=y.slice(0,L),p=y.slice(L,2*L),d=D(q),dp=D(p),om=y[2*L],z=y[Z],v=y[V],r=dot(e,p)+om*dot(e,d),a=pot(q,z,g)[1];
   for(let i=0;i<L;i++){o[i]=p[i]+om*d[i];o[L+i]=-g[i]+om*dp[i]-drag*r*e[i]}
   o[2*L]=-drag*r*dot(e,d)/I;o[Z]=fixed?0:v;o[V]=fixed?0:(a-K*z-zd*v)/M;o[H]=drag*r*r+(fixed?0:zd*v*v)
  }
  let a=y.slice(),b=y.slice(),c=y.slice(),h=y.slice(),t=y.slice(),initial=led(y),maxE=0,maxJ=0,minZ=y[Z],maxZ=y[Z],minS=initial.S,maxS=initial.S;
  for(let k=0;k<Math.round(T/dt);k++){f(y,a);for(let i=0;i<N;i++)t[i]=y[i]+dt*a[i]/2;f(t,b);for(let i=0;i<N;i++)t[i]=y[i]+dt*b[i]/2;f(t,c);for(let i=0;i<N;i++)t[i]=y[i]+dt*c[i];f(t,h);for(let i=0;i<N;i++)y[i]+=dt*(a[i]+2*b[i]+2*c[i]+h[i])/6;
   if(k%50===0||k===Math.round(T/dt)-1){let l=led(y);maxE=Math.max(maxE,Math.abs(l.E+y[H]-initial.E)/initial.E);maxJ=Math.max(maxJ,Math.abs(l.J-j)/j);minZ=Math.min(minZ,l.z);maxZ=Math.max(maxZ,l.z);minS=Math.min(minS,l.S);maxS=Math.max(maxS,l.S)}}
  return {tag,n,j,K,dt,T,init,fixed,drag,zd,initial,final:led(y),heat:y[H],maxE,maxJ,minZ,maxZ,minS,maxS}
 }
 let rows=[run("rest"),run("wave",{init:"wave"}),run("refined",{init:"wave",dt:.005}),run("conservative",{init:"wave",drag:0,zd:0}),run("fixed-rest",{fixed:true}),run("fixed-soft-wave",{fixed:true,init:"wave"}),run("second-contact",{init:"wave",port:1}),run("above-linear",{j:.65,T:240}),run("stiff-rest",{K:.01})];
 let errE=Math.max(...rows.map(r=>r.maxE)),errJ=Math.max(...rows.map(r=>r.maxJ)),ref=Math.max(...["E","J","S","z","om"].map(k=>Math.abs(rows[1].final[k]-rows[2].final[k])));
 if(!(errE<2e-6&&errJ<2e-6&&ref<2e-5&&rows[0].maxS<.001&&rows[1].initial.E<J*J/2-.001&&rows[1].final.S>.1&&rows[3].heat===0&&rows[4].maxZ===0&&rows[5].maxZ===rows[5].minZ))throw Error("dynamics "+JSON.stringify({errE,errJ,ref,rows}));
 return {scans,rows,errE,errJ,ref}
}
console.log(JSON.stringify(pct84(),null,2));
~~~

Receipt (executed):
~~~json
{
  "scans": [
    {
      "tag": "stiffness",
      "K": 0.0001,
      "w0": 0.5960039338206279,
      "wm": 0.41231056256176596,
      "th": {
        "j": 0.47012855957693844,
        "z": 4.766,
        "m": 1
      },
      "eq": {
        "E": 0.14394129529682143,
        "z": 5.644,
        "S": 0.3202982122513143,
        "m": 1,
        "w": 0.41657255527307296,
        "v": [
          0.9999985666313664,
          0.0016931435889335597
        ]
      },
      "step": 0.002,
      "maxz": 19.369337125886194
    },
    {
      "tag": "stiffness",
      "K": 0.0005,
      "w0": 0.5960039338206279,
      "wm": 0.41231056256176596,
      "th": {
        "j": 0.5231452576572735,
        "z": 3.92,
        "m": 1
      },
      "eq": {
        "E": 0.14845800249245378,
        "z": 4.182,
        "S": 0.27818380996128633,
        "m": 1,
        "w": 0.43029804924274423,
        "v": [
          0.999973320686189,
          0.007304650288421007
        ]
      },
      "step": 0.002,
      "maxz": 9.215017303018428
    },
    {
      "tag": "stiffness",
      "K": 0.001,
      "w0": 0.5960039338206279,
      "wm": 0.41231056256176596,
      "th": {
        "j": 0.5461562798877381,
        "z": 2.076,
        "m": 2
      },
      "eq": {
        "E": 0.1509864752627565,
        "z": 2.138,
        "S": 0.14918736759921924,
        "m": 2,
        "w": 0.47859906531083046,
        "v": [
          0.9999006250714797,
          0.014097516861645442
        ]
      },
      "step": 0.002,
      "maxz": 6.808894442529153
    },
    {
      "tag": "stiffness",
      "K": 0.002,
      "w0": 0.5960039338206279,
      "wm": 0.41231056256176596,
      "th": {
        "j": 0.5706667364734466,
        "z": 1.686,
        "m": 2
      },
      "eq": {
        "E": 0.15125000000000002,
        "z": 0,
        "S": 0,
        "m": 3,
        "w": 0.5960039338206279,
        "v": [
          0.9985977237123352,
          0.052939457841409535
        ]
      },
      "step": 0.002,
      "maxz": 5.107508651509214
    },
    {
      "tag": "stiffness",
      "K": 0.01,
      "w0": 0.5960039338206279,
      "wm": 0.41231056256176596,
      "th": {
        "j": 0.5960039338206279,
        "z": 0
      },
      "eq": {
        "E": 0.15125000000000002,
        "z": 0,
        "S": 0,
        "m": 3,
        "w": 0.5960039338206279,
        "v": [
          0.9985977237123352,
          0.052939457841409535
        ]
      },
      "step": 0.002,
      "maxz": 2.8369337125886194
    },
    {
      "tag": "stiffness",
      "K": 0.1,
      "w0": 0.5960039338206279,
      "wm": 0.41231056256176596,
      "th": {
        "j": 0.5960039338206279,
        "z": 0
      },
      "eq": {
        "E": 0.15125000000000002,
        "z": 0,
        "S": 0,
        "m": 3,
        "w": 0.5960039338206279,
        "v": [
          0.9985977237123352,
          0.052939457841409535
        ]
      },
      "step": 0.002,
      "maxz": 1.5808894442529153
    },
    {
      "tag": "power",
      "p": 1.5,
      "w0": 0.4974019039012761,
      "wm": 0.41231056256176596,
      "th": {
        "j": 0.494264235151535,
        "z": 1.068,
        "m": 4
      },
      "eq": {
        "E": 0.1472942929161316,
        "z": 3.0340000000000003,
        "S": 0.2553235883990945,
        "m": 2,
        "w": 0.4381340437499555,
        "v": [
          0.9999834339502228,
          0.005756025114641778
        ]
      },
      "step": 0.002,
      "maxz": 4.805400470635654
    },
    {
      "tag": "power",
      "p": 2,
      "w0": 0.5960039338206279,
      "wm": 0.41231056256176596,
      "th": {
        "j": 0.5231452576572735,
        "z": 3.92,
        "m": 1
      },
      "eq": {
        "E": 0.14845800249245378,
        "z": 4.182,
        "S": 0.27818380996128633,
        "m": 1,
        "w": 0.43029804924274423,
        "v": [
          0.999973320686189,
          0.007304650288421007
        ]
      },
      "step": 0.002,
      "maxz": 9.215017303018428
    },
    {
      "tag": "power",
      "p": 2.5,
      "w0": 0.6786101603389406,
      "wm": 0.41231056256176596,
      "th": {
        "j": 0.5231452576572735,
        "z": 3.92,
        "m": 1
      },
      "eq": {
        "E": 0.14845800249245378,
        "z": 4.182,
        "S": 0.27818380996128633,
        "m": 1,
        "w": 0.43029804924274423,
        "v": [
          0.999973320686189,
          0.007304650288421007
        ]
      },
      "step": 0.002,
      "maxz": 12.90928006021229
    },
    {
      "tag": "random",
      "i": 0,
      "w0": 0.522050651552265,
      "wm": 0.37403981708786166,
      "th": {
        "j": 0.4869491730884579,
        "z": 4.008,
        "m": 1
      },
      "eq": {
        "E": 0.14327235474598116,
        "z": 4.51,
        "S": 0.41618752011959503,
        "m": 1,
        "w": 0.38836664790941905,
        "v": [
          0.9999763821985728,
          0.00687277564408611
        ]
      },
      "step": 0.002,
      "maxz": 7.619245745377492
    },
    {
      "tag": "random",
      "i": 1,
      "w0": 0.5370148343928973,
      "wm": 0.4212254511820493,
      "th": {
        "j": 0.5226112880215553,
        "z": 1.01,
        "m": 4
      },
      "eq": {
        "E": 0.1494404385642275,
        "z": 4.094,
        "S": 0.24870139554698012,
        "m": 1,
        "w": 0.4404575841441088,
        "v": [
          0.9999818659402353,
          0.0060222745441332335
        ]
      },
      "step": 0.002,
      "maxz": 6.178258638644581
    },
    {
      "tag": "random",
      "i": 2,
      "w0": 0.5554187489539653,
      "wm": 0.3571123653103901,
      "th": {
        "j": 0.4711270237593795,
        "z": 4.0600000000000005,
        "m": 1
      },
      "eq": {
        "E": 0.14049313016030654,
        "z": 4.642,
        "S": 0.4852345676885843,
        "m": 1,
        "w": 0.37031187663235227,
        "v": [
          0.9999927283031489,
          0.0038135732357574103
        ]
      },
      "step": 0.002,
      "maxz": 9.86853108398373
    },
    {
      "tag": "random",
      "i": 3,
      "w0": 0.5997313559049192,
      "wm": 0.37789669869357406,
      "th": {
        "j": 0.45961823427722104,
        "z": 2.614,
        "m": 2
      },
      "eq": {
        "E": 0.1411360756974731,
        "z": 3.408,
        "S": 0.41516921968285536,
        "m": 2,
        "w": 0.38864610136394645,
        "v": [
          0.9999900299187607,
          0.004465429775113739
        ]
      },
      "step": 0.002,
      "maxz": 10.920747465798634
    },
    {
      "tag": "random",
      "i": 4,
      "w0": 0.6419056346826822,
      "wm": 0.3940856403611522,
      "th": {
        "j": 0.5059381511304778,
        "z": 3.966,
        "m": 1
      },
      "eq": {
        "E": 0.1461875509836884,
        "z": 4.352,
        "S": 0.3414032348715548,
        "m": 1,
        "w": 0.41001839394897904,
        "v": [
          0.9999854723455702,
          0.0053902780824987406
        ]
      },
      "step": 0.002,
      "maxz": 12.082847069731063
    },
    {
      "tag": "random",
      "i": 5,
      "w0": 0.5564523313745927,
      "wm": 0.3599574298734317,
      "th": {
        "j": 0.47381982742125506,
        "z": 4.054,
        "m": 1
      },
      "eq": {
        "E": 0.14098316421888304,
        "z": 4.622,
        "S": 0.4732589859522063,
        "m": 1,
        "w": 0.3733220060046133,
        "v": [
          0.9999943203185808,
          0.003370360600845678
        ]
      },
      "step": 0.002,
      "maxz": 9.78751913977443
    },
    {
      "tag": "random",
      "i": 6,
      "w0": 0.5265946690275192,
      "wm": 0.41104245817754737,
      "th": {
        "j": 0.47482993237333315,
        "z": 1.726,
        "m": 3
      },
      "eq": {
        "E": 0.14486881204295565,
        "z": 2.5580000000000003,
        "S": 0.2990867626434046,
        "m": 3,
        "w": 0.42337433943276453,
        "v": [
          0.9999951174859092,
          0.003124900693277413
        ]
      },
      "step": 0.002,
      "maxz": 6.1676519682185145
    },
    {
      "tag": "random",
      "i": 7,
      "w0": 0.6212288573429288,
      "wm": 0.4326713124919502,
      "th": {
        "j": 0.5424291117365908,
        "z": 3.872,
        "m": 1
      },
      "eq": {
        "E": 0.15055862795611116,
        "z": 3.958,
        "S": 0.21144854786144762,
        "m": 1,
        "w": 0.4540019474792446,
        "v": [
          0.9999515812230217,
          0.00984048827949028
        ]
      },
      "step": 0.002,
      "maxz": 9.432549759145072
    },
    {
      "tag": "equal",
      "w0": 0.41231056256176596,
      "wm": 0.41231056256176607,
      "th": {
        "j": 0.41231056256176596,
        "z": 0
      },
      "eq": {
        "E": 0.14177080940897133,
        "z": 0,
        "S": 0.3339459376998317,
        "m": 1,
        "w": 0.41231056256176596,
        "v": [
          0.7071067811865475,
          0.7071067811865475
        ]
      },
      "step": 0.002,
      "maxz": 0.999999999999995
    },
    {
      "tag": "disconnected",
      "w0": 0.41231056256176596,
      "wm": 0.41231056256176596,
      "th": {
        "j": 0.41231056256176596,
        "z": 0
      },
      "eq": {
        "E": 0.14177080940897133,
        "z": 0,
        "S": 0.3339459376998317,
        "m": 1,
        "w": 0.41231056256176596,
        "v": [
          1,
          0
        ]
      },
      "step": 0.002,
      "maxz": 1
    },
    {
      "tag": "refined",
      "w0": 0.5960039338206279,
      "wm": 0.41231056256176596,
      "th": {
        "j": 0.5231452537545558,
        "z": 3.9195,
        "m": 1
      },
      "eq": {
        "E": 0.14845800195238287,
        "z": 4.1825,
        "S": 0.2782097690799641,
        "m": 1,
        "w": 0.4302893103343136,
        "v": [
          0.9999733473482587,
          0.0073009994602428055
        ]
      },
      "step": 0.0005,
      "maxz": 9.215017303018428
    }
  ],
  "rows": [
    {
      "tag": "rest",
      "n": 5,
      "j": 0.55,
      "K": 0.0005,
      "dt": 0.01,
      "T": 180,
      "init": "rest",
      "fixed": false,
      "drag": 0.25,
      "zd": 0.03,
      "initial": {
        "E": 0.15127270817101532,
        "J": 0.55,
        "S": 0.00002556701650957431,
        "z": 0,
        "om": 0.5499989612805308
      },
      "final": {
        "E": 0.15126904777958064,
        "J": 0.550000001404101,
        "S": 0.000002018981437719218,
        "z": 0.0006788420946507953,
        "om": 0.5499982613299081
      },
      "heat": 0.000003658075091064534,
      "maxE": 1.5312369593438208e-8,
      "maxJ": 2.5529108120410497e-9,
      "minZ": 0,
      "maxZ": 0.0006867690686494873,
      "minS": 5.58807705645856e-7,
      "maxS": 0.00002565440598072472
    },
    {
      "tag": "wave",
      "n": 5,
      "j": 0.55,
      "K": 0.0005,
      "dt": 0.01,
      "T": 180,
      "init": "wave",
      "fixed": false,
      "drag": 0.25,
      "zd": 0.03,
      "initial": {
        "E": 0.14851529996998783,
        "J": 0.55,
        "S": 0.2503654289651577,
        "z": 4.182,
        "om": 0.43987140659766766
      },
      "final": {
        "E": 0.1484635199848021,
        "J": 0.549999999999997,
        "S": 0.28025369267065947,
        "z": 4.189105324430077,
        "om": 0.429353079066512
      },
      "heat": 0.000051779985187824726,
      "maxE": 1.663294105247179e-14,
      "maxJ": 8.478066733501195e-15,
      "minZ": 4.120393562348909,
      "maxZ": 4.189480315229256,
      "minS": 0.2503654289651577,
      "maxS": 0.2813222535906647
    },
    {
      "tag": "refined",
      "n": 5,
      "j": 0.55,
      "K": 0.0005,
      "dt": 0.005,
      "T": 180,
      "init": "wave",
      "fixed": false,
      "drag": 0.25,
      "zd": 0.03,
      "initial": {
        "E": 0.14851529996998783,
        "J": 0.55,
        "S": 0.2503654289651577,
        "z": 4.182,
        "om": 0.43987140659766766
      },
      "final": {
        "E": 0.1484635199848025,
        "J": 0.5499999999999977,
        "S": 0.28025369266965366,
        "z": 4.189105324430094,
        "om": 0.4293530790663775
      },
      "heat": 0.000051779985184509825,
      "maxE": 9.71812286211835e-15,
      "maxJ": 6.863196879500967e-15,
      "minZ": 4.120392506369181,
      "maxZ": 4.189480598892358,
      "minS": 0.2503654289651577,
      "maxS": 0.28132621590428636
    },
    {
      "tag": "conservative",
      "n": 5,
      "j": 0.55,
      "K": 0.0005,
      "dt": 0.01,
      "T": 180,
      "init": "wave",
      "fixed": false,
      "drag": 0,
      "zd": 0,
      "initial": {
        "E": 0.14851529996998783,
        "J": 0.55,
        "S": 0.2503654289651577,
        "z": 4.182,
        "om": 0.43987140659766766
      },
      "final": {
        "E": 0.14851529996998708,
        "J": 0.5500000000000014,
        "S": 0.25470017977365955,
        "z": 4.156527913650377,
        "om": 0.43987140659766766
      },
      "heat": 0,
      "maxE": 5.045948409176836e-15,
      "maxJ": 3.0278809762504266e-15,
      "minZ": 4.043592438765933,
      "maxZ": 4.182,
      "minS": 0.2487986878520139,
      "maxS": 0.2617131074189155
    },
    {
      "tag": "fixed-rest",
      "n": 5,
      "j": 0.55,
      "K": 0.0005,
      "dt": 0.01,
      "T": 180,
      "init": "rest",
      "fixed": true,
      "drag": 0.25,
      "zd": 0.03,
      "initial": {
        "E": 0.15127270817101532,
        "J": 0.55,
        "S": 0.00002556701650957431,
        "z": 0,
        "om": 0.5499989612805308
      },
      "final": {
        "E": 0.1512690470913018,
        "J": 0.550000001404108,
        "S": 0.000002059817410933546,
        "z": 0,
        "om": 0.5499982610126504
      },
      "heat": 0.000003658763329510107,
      "maxE": 1.531263674088724e-8,
      "maxJ": 2.5529235291411497e-9,
      "minZ": 0,
      "maxZ": 0,
      "minS": 5.515752074307387e-7,
      "maxS": 0.00002565440598072311
    },
    {
      "tag": "fixed-soft-wave",
      "n": 5,
      "j": 0.55,
      "K": 0.0005,
      "dt": 0.01,
      "T": 180,
      "init": "wave",
      "fixed": true,
      "drag": 0.25,
      "zd": 0.03,
      "initial": {
        "E": 0.14851529996998783,
        "J": 0.55,
        "S": 0.2503654289651577,
        "z": 4.182,
        "om": 0.43987140659766766
      },
      "final": {
        "E": 0.14846482740623151,
        "J": 0.5500000000000008,
        "S": 0.2794840011727774,
        "z": 4.182,
        "om": 0.4296090024674538
      },
      "heat": 0.000050472563759876226,
      "maxE": 2.784615973953143e-14,
      "maxJ": 4.037174635000569e-15,
      "minZ": 4.182,
      "maxZ": 4.182,
      "minS": 0.2503654289651577,
      "maxS": 0.2816936692290853
    },
    {
      "tag": "second-contact",
      "n": 5,
      "j": 0.55,
      "K": 0.0005,
      "dt": 0.01,
      "T": 180,
      "init": "wave",
      "fixed": false,
      "drag": 0.25,
      "zd": 0.03,
      "initial": {
        "E": 0.14851529996998783,
        "J": 0.55,
        "S": 0.2503654289651577,
        "z": 4.182,
        "om": 0.43987140659766766
      },
      "final": {
        "E": 0.14850627580747866,
        "J": 0.5500000000000019,
        "S": 0.2554698897476315,
        "z": 4.11332985064297,
        "om": 0.439865701952105
      },
      "heat": 0.00000902416250945008,
      "maxE": 3.5508525842355512e-15,
      "maxJ": 3.83531590325054e-15,
      "minZ": 4.111169186331414,
      "maxZ": 4.182,
      "minS": 0.2498406233670996,
      "maxS": 0.26146384239944204
    },
    {
      "tag": "above-linear",
      "n": 5,
      "j": 0.65,
      "K": 0.0005,
      "dt": 0.01,
      "T": 240,
      "init": "rest",
      "fixed": false,
      "drag": 0.25,
      "zd": 0.03,
      "initial": {
        "E": 0.21127260429906838,
        "J": 0.65,
        "S": 0.00002556701650957431,
        "z": 0,
        "om": 0.6499989612805308
      },
      "final": {
        "E": 0.2112673043327325,
        "J": 0.6500000024760069,
        "S": 0.00006433790783068392,
        "z": 0.0029480513042406506,
        "om": 0.6499645219784083
      },
      "heat": 0.000005295966832082943,
      "maxE": 1.8930536804515225e-8,
      "maxJ": 3.809241298459763e-9,
      "minZ": 0,
      "maxZ": 0.0029480513042406506,
      "minS": 0.000006250731940992774,
      "maxS": 0.00006550686253663895
    },
    {
      "tag": "stiff-rest",
      "n": 5,
      "j": 0.55,
      "K": 0.01,
      "dt": 0.01,
      "T": 180,
      "init": "rest",
      "fixed": false,
      "drag": 0.25,
      "zd": 0.03,
      "initial": {
        "E": 0.15127270817101532,
        "J": 0.55,
        "S": 0.00002556701650957431,
        "z": 0,
        "om": 0.5499989612805308
      },
      "final": {
        "E": 0.15126904713842007,
        "J": 0.5500000014041112,
        "S": 0.000002056911950387543,
        "z": 0.000033156676572088304,
        "om": 0.5499982610429074
      },
      "heat": 0.0000036587162153740877,
      "maxE": 1.531260921882862e-8,
      "maxJ": 2.5529293830443703e-9,
      "minZ": 0,
      "maxZ": 0.00005099264837796065,
      "minS": 5.520402947465332e-7,
      "maxS": 0.00002565440598072472
    }
  ],
  "errE": 1.8930536804515225e-8,
  "errJ": 3.809241298459763e-9,
  "ref": 1.0058065491591606e-12
}
~~~
