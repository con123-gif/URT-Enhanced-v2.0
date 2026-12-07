# PCT145 — conservative nonlinear mode conversion and local retention
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact symmetry and scaling identities; finite-time numerical experiment only for the remaining observations. Manager handoff: independently audit these results; no notification unless significance independently established.

Preflight: read root AGENTS.md, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, dedicated BOARD.md and previous PCT144 actual note (97af82da4c0dd4cbc585f1c17842721d77b5cce6). Latest unrelated Cathedral CI PASS 47906281352. PCT144 established the passive uniform-loss cutoff, not a universal arithmetic threshold. This run follows its explicit next step, removes all damping, preserves previous files, gates and schedules, and does not edit the board owned by manager. Full historical archive search incomplete. Dedicated RH lane not a replacement for native Cathedral operators.

Physical hypothesis: independently generated hardening nonlinearities in a local reciprocal network might stabilize energy without externally imposed damping, and produce a robust onset of spectral trapping. Compare random, power-law-distributed onsite frequencies, regular materials, exact equal-pair dark symmetry and a harmonic control. No zeta or prime frequencies or prescribed critical exponent. N=12 cells, one pinned backbone and two side masses per cell, all masses unity, nearest backbone springs k, side springs b=.22, backbone pin frequency .8 and side pin frequencies 1.05+.4*u. Quartic onsite energy g*q^4/4 on sides only. Frequencies/material parameters chosen for experiment, not fitted or derived constants. H=sum(v_i^2+w_i^2 q_i^2)/2 + sum_side(g q_i^4/4) + sum_edges(b_ij(q_i-q_j)^2/2). Force is negative gradient, H conserved exactly in continuous dynamics. Nondimensionalized by reference time, mass, length. Physical g has units inverse time squared per length squared; k inverse time squared. Initial velocities +/-sqrt(E) at middle cell side masses, q=0, energy E. Local cell energy partitions intercell springs equally. Retention and inverse concentration (participation number) averaged over last half of run, no claim of convergence or irreversible equilibration. Angular frequency estimated from upward zero crossings of local antisymmetric coordinate; not a full spectral decomposition. Gershgorin bound on all harmonic eigenfrequencies included as comparison, not a nonlinear band edge.

Exact: equal side onsite frequencies at the excited cell give invariant subspace q_a=-q_b, all other q=0; both side restoring forces are odd, forces on backbone cancel. Thus full energy remains in that cell at arbitrary positive E and g, not evidence of universal onset. For arbitrary disorder, scaling q=sqrt(E)*Q and v=sqrt(E)*V gives normalized energy 1 and equations with nonlinear coefficient g*E. Thus every normalized trajectory observable depends on energy and quartic stiffness via their product (for fixed remaining parameters), so an absolute universal threshold cannot be selected by this model. For a dimensionless parameter use g*E/w_ref^4, with mass=1 and fixed reference frequency. A harmonic control has exactly energy-independent normalized trajectories. These conclusions are exact, not numerical fits.

Executed 39 configurations in JavaScript V8 sandbox, velocity Verlet. Initial syntax error from unary minus preceding exponentiation fixed before full execution; no failed numerical assertion in final run. Numerical checks below. Limitations: finite pinned lattice, one preparation, four pseudorandom seeds and one regular/power control, finite time, no thermodynamic limit, no full spectral or zeta mapping, no independent CI or lab. Nonlinear frequency estimates from zero crossings can mix modes; high-frequency retention is consistent with detuning, not proof of asymptotic localized periodic motion. No substantial new fundamental discovery. Laboratory discriminator: vary onsite hardening stiffness at fixed initial energy, then change energy inversely; predict identical normalized trajectories under the stated model. Next: examine energy transport and spectral statistics across larger conservative networks with multiple initial preparations, testing whether dimensionless onset survives varying coupling or topology.

## Executable replay (Node.js)
~~~js
function experiment(){
  function random(seed){return ()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}}
  function run({n=12,seed=145,kind="random",E=1,g=1,k=.6,T=600,dt=.02}={}){
    const m=3*n, c=Math.floor(n/2), r=random(seed), w=new Float64Array(m), q=new Float64Array(m),v=new Float64Array(m),a=new Float64Array(m),local=new Float64Array(n); 
    for(let i=0;i<n;i++){w[i]=.8;for(let j=0;j<2;j++){let u=r(); if(kind==="power")u=u**3;if(kind==="regular")u=(2*i+j)/(2*n-1);w[n+2*i+j]=1.05+.4*u}if(kind==="equal")w[n+2*i+1]=w[n+2*i]}
    const edges=[];for(let i=0;i<n;i++){for(let j=0;j<2;j++)edges.push([i,n+2*i+j,.22,i,i]);if(i+1<n)edges.push([i,i+1,k,i,i+1])}
    const force=()=>{for(let i=0;i<m;i++)a[i]=-(w[i]**2)*q[i]-(i<n?0:g*q[i]**3);for(const [i,j,b] of edges){const f=b*(q[j]-q[i]);a[i]+=f;a[j]-=f}}
    const energy=()=>{local.fill(0);for(let i=0;i<m;i++){const x=q[i];local[i<n?i:Math.floor((i-n)/2)]+=(v[i]**2+w[i]**2*x*x)/2+(i<n?0:g*x**4/4)}for(const [i,j,b,ci,cj] of edges){const e=b*(q[j]-q[i])**2/4;local[ci]+=e;local[cj]+=e}return local.reduce((a,b)=>a+b,0)}
    v[n+2*c]=Math.sqrt(E);v[n+2*c+1]=-Math.sqrt(E);
    let sum=0,pr=0,count=0,err=0,prev=0,first=null,last=null,ncross=0;
    const rows=Array.from(w,x=>x*x);for(const [i,j,b] of edges){rows[i]+=2*b;rows[j]+=2*b}
    const bandUpper=Math.sqrt(Math.max(...rows));force();
    const steps=Math.round(T/dt),stride=Math.max(1,Math.round(.5/dt));
    for(let s=1;s<=steps;s++){for(let i=0;i<m;i++){v[i]+=dt*a[i]/2;q[i]+=dt*v[i]}force();for(let i=0;i<m;i++)v[i]+=dt*a[i]/2;
      let cur=q[n+2*c]-q[n+2*c+1];if(s*dt>=T/2&&prev<0&&cur>=0){const t=(s-1+(-prev)/(cur-prev))*dt;if(first===null)first=t;last=t;ncross++}prev=cur;
      if(s%stride===0||s===steps){const e=energy();err=Math.max(err,Math.abs(e/E-1));if(s*dt>=T/2){sum+=local[c]/e;pr+=e*e/local.reduce((a,b)=>a+b*b,0);count++}}
    }
    return {n,seed,kind,E,g,k,T,dt,ret:sum/count,pr:pr/count,freq:ncross>1?2*Math.PI*(ncross-1)/(last-first):null,bandUpper,err};
  }
  const results=[];
  for(const kind of ["random","regular","power","equal"])for(const E of [.01,.1,1,10])results.push(run({kind,E}));
  for(const seed of [146,147,148])for(const E of [.1,1,10])results.push(run({seed,E}));
  for(const k of [.2,1.4])for(const E of [.1,1,10])results.push(run({k,E}));
  for(const E of [.1,1,10])results.push(run({E,g:0}));
  const scaled=run({E:10,g:.1});results.push(scaled);
  const base=results.find(x=>x.kind==="random"&&x.seed===145&&x.E===1&&x.g===1&&x.k===.6);
  const refinements=[run({E:1,dt:.01}),run({E:10,dt:.01}),run({E:10,dt:.005}),run({E:10,T:1200,dt:.01})];results.push(...refinements);
  const eq=results.filter(x=>x.kind==="equal");
  const checks={maxEnergyError:Math.max(...results.map(x=>x.err)),maxDarkLeak:Math.max(...eq.map(x=>Math.abs(1-x.ret))),scalingError:Math.max(Math.abs(scaled.ret-base.ret),Math.abs(scaled.pr-base.pr),Math.abs(scaled.freq-base.freq)),linearRange:Math.max(...results.filter(x=>x.g===0).map(x=>x.ret))-Math.min(...results.filter(x=>x.g===0).map(x=>x.ret))};
  if(checks.maxEnergyError>.005||checks.maxDarkLeak>1e-10||checks.scalingError>1e-7||checks.linearRange>1e-8)throw Error(JSON.stringify(checks));
  return {results,checks};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Complete executed results
~~~json
{
  "results": [
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 0.01,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.3530711024228184,
      "pr": 5.508295041554951,
      "freq": 1.3792095830503648,
      "bandUpper": 1.9798989873223332,
      "err": 0.0001794501323308939
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 0.1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.33626168579679744,
      "pr": 5.710738852341321,
      "freq": 1.4262242087159664,
      "bandUpper": 1.9798989873223332,
      "err": 0.00018190092757586207
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.36509251321047675,
      "pr": 5.4094592514703965,
      "freq": 1.5202984599959832,
      "bandUpper": 1.9798989873223332,
      "err": 0.00020729712508926745
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 10,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.5148728718542321,
      "pr": 3.3974425021268346,
      "freq": 2.0228425504405125,
      "bandUpper": 1.9798989873223332,
      "err": 0.0002733007658695108
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "regular",
      "E": 0.01,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.7459287105109248,
      "pr": 1.775419171369183,
      "freq": 1.3543882130255367,
      "bandUpper": 1.9798989873223332,
      "err": 0.00018270039751411282
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "regular",
      "E": 0.1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.8848027086388462,
      "pr": 1.2802403934258895,
      "freq": 1.3657198759622682,
      "bandUpper": 1.9798989873223332,
      "err": 0.0001842409820904667
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "regular",
      "E": 1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.2868530154347104,
      "pr": 5.783715259117645,
      "freq": 1.4240128428742054,
      "bandUpper": 1.9798989873223332,
      "err": 0.0002045382943669516
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "regular",
      "E": 10,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.5965997900031509,
      "pr": 2.65073863291946,
      "freq": 2.021006707090228,
      "bandUpper": 1.9798989873223332,
      "err": 0.0003541011410392869
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "power",
      "E": 0.01,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.3075609374238717,
      "pr": 5.54365812873351,
      "freq": 1.36058235167807,
      "bandUpper": 1.9798989873223332,
      "err": 0.00015486871354908338
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "power",
      "E": 0.1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.33014540709220924,
      "pr": 5.278766240069148,
      "freq": 1.299105061447123,
      "bandUpper": 1.9798989873223332,
      "err": 0.0001572312048756519
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "power",
      "E": 1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.22602964098243597,
      "pr": 6.86277485141746,
      "freq": 1.425150461552947,
      "bandUpper": 1.9798989873223332,
      "err": 0.00018471363332395185
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "power",
      "E": 10,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.31508234462161305,
      "pr": 5.919605795325818,
      "freq": 1.7820318851114414,
      "bandUpper": 1.9798989873223332,
      "err": 0.0002773902305679421
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "equal",
      "E": 0.01,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 1,
      "pr": 1,
      "freq": 1.2471694837389304,
      "bandUpper": 1.9798989873223332,
      "err": 0.00015539857830582093
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "equal",
      "E": 0.1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 1,
      "pr": 1,
      "freq": 1.2641053213156,
      "bandUpper": 1.9798989873223332,
      "err": 0.0001582592767155333
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "equal",
      "E": 1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 1,
      "pr": 1,
      "freq": 1.3993491090930934,
      "bandUpper": 1.9798989873223332,
      "err": 0.00018386808346870787
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "equal",
      "E": 10,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 1,
      "pr": 1,
      "freq": 1.9691584434064144,
      "bandUpper": 1.9798989873223332,
      "err": 0.00034127702728925513
    },
    {
      "n": 12,
      "seed": 146,
      "kind": "random",
      "E": 0.1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.29403469030672175,
      "pr": 6.7435054161521215,
      "freq": 1.435325808126389,
      "bandUpper": 1.9798989873223332,
      "err": 0.00017752610187860007
    },
    {
      "n": 12,
      "seed": 146,
      "kind": "random",
      "E": 1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.218021548676131,
      "pr": 7.740172037484298,
      "freq": 1.4983150811907262,
      "bandUpper": 1.9798989873223332,
      "err": 0.00020356542743238393
    },
    {
      "n": 12,
      "seed": 146,
      "kind": "random",
      "E": 10,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.5134028291797382,
      "pr": 3.409105785716293,
      "freq": 2.0112143056054546,
      "bandUpper": 1.9798989873223332,
      "err": 0.00032508400396813464
    },
    {
      "n": 12,
      "seed": 147,
      "kind": "random",
      "E": 0.1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.14031124333044728,
      "pr": 7.907429235015062,
      "freq": 1.2747830760393368,
      "bandUpper": 1.9798989873223332,
      "err": 0.00017314251568167904
    },
    {
      "n": 12,
      "seed": 147,
      "kind": "random",
      "E": 1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.08815497992331714,
      "pr": 7.478267957163233,
      "freq": 1.373839828781501,
      "bandUpper": 1.9798989873223332,
      "err": 0.00019978909017082103
    },
    {
      "n": 12,
      "seed": 147,
      "kind": "random",
      "E": 10,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.5209579712110098,
      "pr": 3.3351120513347183,
      "freq": 2.0160859804548914,
      "bandUpper": 1.9798989873223332,
      "err": 0.0003403513834132621
    },
    {
      "n": 12,
      "seed": 148,
      "kind": "random",
      "E": 0.1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.3011582719675315,
      "pr": 5.981225946421117,
      "freq": 1.2843064155428596,
      "bandUpper": 1.9798989873223332,
      "err": 0.00016875582493458552
    },
    {
      "n": 12,
      "seed": 148,
      "kind": "random",
      "E": 1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.17900882539865814,
      "pr": 7.3403224132194245,
      "freq": 1.3748382152686889,
      "bandUpper": 1.9798989873223332,
      "err": 0.00019597179112973429
    },
    {
      "n": 12,
      "seed": 148,
      "kind": "random",
      "E": 10,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.4685175852363834,
      "pr": 4.070732527826755,
      "freq": 1.9495952209431011,
      "bandUpper": 1.9798989873223332,
      "err": 0.00034760627823571255
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 0.1,
      "g": 1,
      "k": 0.2,
      "T": 600,
      "dt": 0.02,
      "ret": 0.33716004637916924,
      "pr": 4.672823223736725,
      "freq": 1.3335632942181403,
      "bandUpper": 1.5637014110815275,
      "err": 0.00018190240632121046
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 1,
      "g": 1,
      "k": 0.2,
      "T": 600,
      "dt": 0.02,
      "ret": 0.4431228347229895,
      "pr": 3.974645996479761,
      "freq": 1.5529244642280944,
      "bandUpper": 1.5637014110815275,
      "err": 0.00020729845668943092
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 10,
      "g": 1,
      "k": 0.2,
      "T": 600,
      "dt": 0.02,
      "ret": 0.999803357245346,
      "pr": 1.0003934067855769,
      "freq": 2.0146878871553757,
      "bandUpper": 1.5637014110815275,
      "err": 0.00036481950528499674
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 0.1,
      "g": 1,
      "k": 1.4,
      "T": 600,
      "dt": 0.02,
      "ret": 0.36107960297635194,
      "pr": 3.9323269216900694,
      "freq": 1.3288071629452658,
      "bandUpper": 2.6683328128252666,
      "err": 0.00018189844398630584
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 1,
      "g": 1,
      "k": 1.4,
      "T": 600,
      "dt": 0.02,
      "ret": 0.3638005090647694,
      "pr": 4.933359048797301,
      "freq": 1.551351521655342,
      "bandUpper": 2.6683328128252666,
      "err": 0.0002072949086504572
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 10,
      "g": 1,
      "k": 1.4,
      "T": 600,
      "dt": 0.02,
      "ret": 0.32072948975652976,
      "pr": 5.9100855605813125,
      "freq": 1.835086279132435,
      "bandUpper": 2.6683328128252666,
      "err": 0.00025454201267605114
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 0.1,
      "g": 0,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.3542568431897462,
      "pr": 5.496333135342714,
      "freq": 1.37876301446887,
      "bandUpper": 1.9798989873223332,
      "err": 0.0001791813137570486
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 1,
      "g": 0,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.35425684318974515,
      "pr": 5.496333135342738,
      "freq": 1.37876301446887,
      "bandUpper": 1.9798989873223332,
      "err": 0.0001791813137574927
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 10,
      "g": 0,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.35425684318974593,
      "pr": 5.4963331353427085,
      "freq": 1.37876301446887,
      "bandUpper": 1.9798989873223332,
      "err": 0.00017918131375838087
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 10,
      "g": 0.1,
      "k": 0.6,
      "T": 600,
      "dt": 0.02,
      "ret": 0.3650925132104571,
      "pr": 5.409459251470526,
      "freq": 1.520298459995983,
      "bandUpper": 1.9798989873223332,
      "err": 0.00020729712508882336
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 1,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.01,
      "ret": 0.36540274310761245,
      "pr": 5.406328907256652,
      "freq": 1.5202493001961133,
      "bandUpper": 1.9798989873223332,
      "err": 0.00005181421964284283
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 10,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.01,
      "ret": 0.5147776626333656,
      "pr": 3.398582532128058,
      "freq": 2.0224697009372137,
      "bandUpper": 1.9798989873223332,
      "err": 0.00006911787663765878
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 10,
      "g": 1,
      "k": 0.6,
      "T": 600,
      "dt": 0.005,
      "ret": 0.5147592375174467,
      "pr": 3.3988875622658488,
      "freq": 2.0223809025896844,
      "bandUpper": 1.9798989873223332,
      "err": 0.000017328215844880646
    },
    {
      "n": 12,
      "seed": 145,
      "kind": "random",
      "E": 10,
      "g": 1,
      "k": 0.6,
      "T": 1200,
      "dt": 0.01,
      "ret": 0.5108621916794965,
      "pr": 3.447443904456728,
      "freq": 2.021999685978913,
      "bandUpper": 1.9798989873223332,
      "err": 0.00006920249788122668
    }
  ],
  "checks": {
    "maxEnergyError": 0.00036481950528499674,
    "maxDarkLeak": 0,
    "scalingError": 1.2967404927621828e-13,
    "linearRange": 1.0547118733938987e-15
  }
}
~~~
