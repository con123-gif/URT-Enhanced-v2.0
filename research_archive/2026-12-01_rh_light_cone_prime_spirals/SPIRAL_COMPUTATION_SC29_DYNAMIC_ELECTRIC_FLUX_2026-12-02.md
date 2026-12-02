# SC29 — Gauss-constrained dynamical electric flux: exact spectral-count obstruction and autonomous charge motion

2026-12-02. Spiral Computation lane. Preflight root AGENTS.md blob 8db0201d, CONTINUITY_PROTOCOL.md 61459cfd, BOARD.md 8872d454 (M26 tail), main SPIRAL_COMPUTATION.md b5cf0ec0, SC28_GAUGE_PAIR ac5b5ecf, SC28_FLUX_PAIR_BROADBAND 34a7d96f and SC27_TOPOLOGICAL_WINDING e3ceba4a read. SC28 used externally fixed phases; this run replaces them with dynamical quantized link electric fields and exact Gauss constraints. Full older conversation transcripts and all peer files not recovered. No Cathedral gate or prior work modified. Related established lattice-gauge physics: https://doi.org/10.1103/PRXQuantum.4.020330 (quantum link implementation and Gauss law); this is a fixed-number distinguishable-particle model, not the full staggered-fermion Schwinger model. No claim of literature novelty.

## Model and exact reduction

N>=3 cyclic sites, one distinguishable +1 charge at x and one -1 at y, integer electric flux e_i on link i->i+1. Physical basis obeys e_i-e_(i-1)=delta_(i,x)-delta_(i,y). Hamiltonian H = (G/2) sum_i e_i² plus nearest-neighbor hopping -Ja,-Jb for the two species, with + charge right hop lowering e_x by one and - charge right hop raising e_y by one; reverse hops are adjoints. G>0, Ja,Jb>=0 have energy units; e is dimensionless, time in hbar/energy, distance in lattice spacing. Hopping preserves each Gauss law exactly. No magnetic plaquette exists in this one-dimensional geometry; electric field is dynamical because charge transport changes it, including integer global winding flux. Particle numbers, norm and total energy conserved; translation commutes with H. No external flux or primes encoded.

Every physical basis vector is uniquely described by y mod N and r=-sum_i e_i in Z. Let d=r mod N in {0,...,N-1}, q=(r-d)/N, x=y+d mod N. Then e_i=-q-1 on the d links starting at y, -q elsewhere. This satisfies Gauss and fixes the integer integration constant. Positive right/negative left hops increase r by one; opposite hops decrease r by one. Positive right does not change y; negative left changes y by -1. Fourier transform in y yields a Jacobi operator on the full Z, with complex nearest-neighbor hopping coefficient of modulus t_K=|Ja+Jb exp(iK)|, K=2pi m/N. Its constant phase can be removed on Z, with no residual seam. Electric potential is exactly

V(r)=G/2 [N q²+(2q+1)d] = G/2 [r²/N+d(1-d/N)].

Hence H_K=V-t_K(S+S*) and V between G r²/(2N) and G r²/(2N)+GN/8. This is not a guessed confinement potential; it follows from the complete Gauss sector with winding retained. Compact resolvent since V tends to infinity and hopping is bounded. H_K self-adjoint on the domain of V; H_K>=-2t_K. H_K+2t_K positive with no effect on dynamics.

## Exact physical obstruction and observable

For any E, min-max gives N_V(E-2t_K)<=N_H(E)<=N_V(E+2t_K), using strict counts below E. The two quadratic bounds on V give at fixed N,G,t_K and E->infinity

N_H(E)=2 sqrt(2 N E/G)+O(1).

Full N momentum blocks have count 2N sqrt(2NE/G)+O(N) for fixed N. This excludes an asymptotic E log E counting law for this entire fixed-pair, finite-ring, homogeneous dynamical-electric gauge mechanism, independently of hopping ratio or phase. It does not exclude different scaling limits N->infinity jointly with E, additional charges, magnetic plaquettes, continuum QFT, local transition weights, or other physical models. The spectrum is energy, not spatial wave number; spectroscopy uses angular frequency (E-E_reference)/hbar with constant shift. At energies below GN/2 the exact potential has V(r)=G|r|/2 for |r|<=N; the count can instead show a finite linear regime. The crossover is at a physical flux-winding energy, not a zeta threshold.

An independent dynamical consequence: any finite-energy state obeys <r²> <= (2N/G)(<H_K>+2t_K) at every time by the quadratic-form inequality. r is total signed electric flux, not shortest geometric separation on the ring. Measure site charges and all link fluxes, or energy-resolved state count including winding sectors, at fixed independently calibrated N,G,Ja,Jb. A sustained increase of RMS total flux past this bound at fixed total energy would falsify this ideal Hamiltonian. No initial state selection or RH assumption. Arbitrary phase scrambling on a sparse support with no adjacent sites leaves mean energy unchanged but does not change the bound.

## Executed experiment

Standalone JS below actually executed in local V8. Exact integer Gauss-law, energy and native hopping checks for every y and r in [-2N,2N] on four rings. Spectral counts in K=0 by tridiagonal Sturm recurrence on [-R,R] with R chosen above the diagonal energy upper support; repeated with R+20 and compared to exact diagonal min-max brackets. Finite count equality at two cutoffs is not a uniform certification of infinite spectrum; the asymptotic is analytical. Controls include golden, reciprocal golden, ordinary, zero hopping, six seeded random physical parameters and three power-law choices of G. Autonomous real-time evolution via symmetric potential/even-bond/odd-bond/even-bond/potential unitary splitting. Physical initial superposition of r=-4,0,4 with equal amplitudes and phases recorded, not prepared resonant pairs; for N>=5 expectation G*4/3, independent of phases. Dynamics tested at two cutoffs/timesteps, plus 12 phase-scrambled controls with identical energy and coefficients. Norm drift, absolute energy drift, edge probability, flux bound and final second moment refinement asserted. Energy not exactly conserved by the time-discrete approximation; drift reported. Phase-dependent responses not interpreted as a discovery. No independent lab measurements or CI verification. All parameters are controls in a dimensionless energy unit, not fitted arithmetic constants.

Summary:
```json
{
  "checks": 2843,
  "spectralModels": 14,
  "counts": 56,
  "dynamicRuns": 34,
  "maxNorm": 3.852473895449293e-13,
  "maxDrift": 0.00009521931055755939,
  "maxEdge": 3.550374500424685e-76,
  "maxRefinement": 0.0007232844370932412,
  "highEnergyRatios": [
    [
      "equal",
      1.000152504572069
    ],
    [
      "golden",
      1.0002517212167545
    ],
    [
      "inverse-golden",
      0.9997880554728094
    ],
    [
      "non-golden",
      1.0005207464254755
    ],
    [
      "no-hop",
      0.9999256133345052
    ],
    [
      "random0",
      0.9996894265354456
    ],
    [
      "random1",
      1.0002367787947444
    ],
    [
      "random2",
      0.9994246607735401
    ],
    [
      "random3",
      1.0000528458040965
    ],
    [
      "random4",
      0.9998421571091344
    ],
    [
      "random5",
      0.9992867557320885
    ],
    [
      "power0.5",
      0.9997646280767322
    ],
    [
      "power1",
      0.99975217015691
    ],
    [
      "power2",
      0.9999036827418136
    ]
  ],
  "phaseFinal": [
    31.902661242118157,
    32.548630702490904,
    35.35526811022695,
    35.269918841232894,
    32.05862495411889,
    32.078532565830045,
    33.58754526900158,
    35.32451873534713,
    34.60650881492656,
    34.20237924428355,
    34.11831816630362,
    33.04407355228549
  ]
}
```

Reproduction:
```javascript
function experiment(){
 const phi=(1+Math.sqrt(5))/2;let seed=20261202;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const mod=(r,N)=>((r%N)+N)%N;
 const V=(r,N,g)=>{let d=mod(r,N),q=(r-d)/N;return .5*g*(N*q*q+(2*q+1)*d)};
 let checks=0;
 for(let N of [5,8,13,21])for(let y=0;y<N;y++)for(let r=-2*N;r<=2*N;r++){
  const fields=(r,y)=>{let d=mod(r,N),q=(r-d)/N;return Array.from({length:N},(_,i)=>-q-(mod(i-y,N)<d?1:0))};
  let x=mod(y+r,N),e=fields(r,y);
  for(let i=0;i<N;i++)if(e[i]-e[mod(i-1,N)]!==Number(i===x)-Number(i===y))throw Error("Gauss");
  if(e.reduce((s,v)=>s+v,0)!==-r||e.reduce((s,v)=>s+v*v,0)!==2*V(r,N,1))throw Error("energy");
  // + particle right, - particle right; reverse maps are inverses.
  let a=fields(r+1,y),b=fields(r-1,mod(y+1,N));
  for(let i=0;i<N;i++)if(a[i]!==e[i]-Number(i===x)||b[i]!==e[i]+Number(i===y))throw Error("hop");
  checks++;
 }
 function diagCount(N,g,E){if(E<0)return 0;let R=Math.ceil(Math.sqrt(2*N*E/g))+2;let c=0;for(let r=-R;r<=R;r++)if(V(r,N,g)<E)c++;return c}
 function sturm(N,g,t,E,R){let p=V(-R,N,g)-E,c=0;for(let r=-R;r<=R;r++){if(r>-R)p=V(r,N,g)-E-t*t/p;if(Math.abs(p)<1e-12)p=-1e-12;if(p<0)c++}return c}
 let models=[["equal",8,1,1],["golden",13,phi,1],["inverse-golden",13,1/phi,1],["non-golden",13,.7,1],["no-hop",13,1,0],...Array.from({length:6},(_,i)=>["random"+i,5+Math.floor(17*rnd()),.4+1.6*rnd(),.4+1.6*rnd()]),...([.5,1,2].map(p=>["power"+p,13,13**(-p/2),1]))];
 let spectral=[];
 for(let [name,N,g,t] of models){let row=[];for(let E of [12.345,123.45,1234.5,12345]){
   let R=Math.ceil(Math.sqrt(2*N*(E+2*t)/g))+10;
   let n=sturm(N,g,t,E,R),n2=sturm(N,g,t,E,R+20),lo=diagCount(N,g,E-2*t),hi=diagCount(N,g,E+2*t);
   if(n!==n2||n<lo||n>hi)throw Error(JSON.stringify({name,E,n,n2,lo,hi}));
   row.push({E,n,lo,hi,ratio:n/(2*Math.sqrt(2*N*E/g))})
 }spectral.push({name,N,g,t,row})}
 function evolve(N,g,t,phases,dt,R){
  const L=2*R+1, re=new Float64Array(L),im=new Float64Array(L),v=Float64Array.from({length:L},(_,i)=>V(i-R,N,g));
  const C=Float64Array.from(v,x=>Math.cos(dt*x/2)),S=Float64Array.from(v,x=>-Math.sin(dt*x/2));
  for(let j=0;j<3;j++){let i=R+(j-1)*4;re[i]=Math.cos(phases[j])/Math.sqrt(3);im[i]=Math.sin(phases[j])/Math.sqrt(3)}
  function obs(){let n=0,e=0,m=0,edge=0;for(let i=0;i<L;i++){let p=re[i]**2+im[i]**2;n+=p;e+=v[i]*p;m+=(i-R)**2*p;if(i<L-1)e-=2*t*(re[i]*re[i+1]+im[i]*im[i+1]);if(Math.abs(i-R)>R-5)edge+=p}return {n,e,m,edge}}
  function potential(){for(let i=0;i<L;i++){let a=re[i],b=im[i];re[i]=C[i]*a-S[i]*b;im[i]=S[i]*a+C[i]*b}}
  function bonds(par,h){let c=Math.cos(t*h),s=Math.sin(t*h);for(let i=par;i<L-1;i+=2){let a=re[i],b=im[i],d=re[i+1],f=im[i+1];re[i]=c*a-s*f;im[i]=c*b+s*d;re[i+1]=c*d-s*b;im[i+1]=c*f+s*a}}
  let o=obs(),e0=o.e,limit=2*N*(e0+2*t)/g,drift=0,nerr=0,edge=0,maxm=o.m;
  for(let j=0;j<Math.round(8/dt);j++){potential();bonds(0,dt/2);bonds(1,dt);bonds(0,dt/2);potential();if((j+1)%10===0){o=obs();drift=Math.max(drift,Math.abs(o.e-e0));nerr=Math.max(nerr,Math.abs(o.n-1));edge=Math.max(edge,o.edge);maxm=Math.max(maxm,o.m)}}
  if(nerr>1e-10||edge>1e-9||maxm>limit+.01||drift>.005)throw Error(JSON.stringify({N,g,t,dt,drift,nerr,edge,maxm,limit}));
  return {e0,limit,drift,nerr,edge,maxm,final:obs().m}
 }
 let dynamics=[];
 for(let [name,N,g,t] of models.filter(x=>!x[0].startsWith("power"))){
  let phases=[0,2*Math.PI*rnd(),2*Math.PI*rnd()];let a=evolve(N,g,t,phases,.01,64),b=evolve(N,g,t,phases,.005,96);
  if(Math.abs(a.final-b.final)>.03)throw Error("refinement");
  dynamics.push({name,phases,a,b});
 }
 for(let i=0;i<12;i++){let phases=i===0?[0,0,0]:[0,2*Math.PI*rnd(),2*Math.PI*rnd()];let a=evolve(13,1,1,phases,.005,64);if(Math.abs(a.e0-4/3)>1e-12)throw Error("energy matched");dynamics.push({name:"fixed-phase"+i,phases,a})}
 return {checks,spectral,dynamics};
}
console.log(JSON.stringify(experiment(),null,2));
```

Full executed receipt:
```json
{"checks":2843,"spectral":[{"name":"equal","N":8,"g":1,"t":1,"row":[{"E":12.345,"n":27,"lo":25,"hi":29,"ratio":0.9605682552663899},{"E":123.45,"n":89,"lo":87,"hi":89,"ratio":1.001277535510845},{"E":1234.5,"n":281,"lo":281,"hi":281,"ratio":0.9997025175179836},{"E":12345,"n":889,"lo":889,"hi":889,"ratio":1.000152504572069}]},{"name":"golden","N":13,"g":1.618033988749895,"t":1,"row":[{"E":12.345,"n":27,"lo":25,"hi":29,"ratio":0.9585071734996099},{"E":123.45,"n":89,"lo":87,"hi":89,"ratio":0.9991291042456919},{"E":1234.5,"n":281,"lo":281,"hi":281,"ratio":0.9975574657532977},{"E":12345,"n":891,"lo":891,"hi":891,"ratio":1.0002517212167545}]},{"name":"inverse-golden","N":13,"g":0.6180339887498948,"t":1,"row":[{"E":12.345,"n":43,"lo":39,"hi":49,"ratio":0.9434359445327448},{"E":123.45,"n":143,"lo":143,"hi":145,"ratio":0.9921560855837038},{"E":1234.5,"n":455,"lo":455,"hi":455,"ratio":0.9982868715404625},{"E":12345,"n":1441,"lo":1441,"hi":1441,"ratio":0.9997880554728094}]},{"name":"non-golden","N":13,"g":0.7,"t":1,"row":[{"E":12.345,"n":41,"lo":37,"hi":45,"ratio":0.9573498199498685},{"E":123.45,"n":135,"lo":135,"hi":137,"ratio":0.9968287879515807},{"E":1234.5,"n":429,"lo":427,"hi":429,"ratio":1.0017148116060821},{"E":12345,"n":1355,"lo":1355,"hi":1355,"ratio":1.0005207464254755}]},{"name":"no-hop","N":13,"g":1,"t":0,"row":[{"E":12.345,"n":33,"lo":33,"hi":33,"ratio":0.9209832317120011},{"E":123.45,"n":113,"lo":113,"hi":113,"ratio":0.9972779726990211},{"E":1234.5,"n":359,"lo":359,"hi":359,"ratio":1.0019181217715407},{"E":12345,"n":1133,"lo":1133,"hi":1133,"ratio":0.9999256133345052}]},{"name":"random0","N":13,"g":1.338718445599079,"t":1.0983695637434723,"row":[{"E":12.345,"n":29,"lo":27,"hi":31,"ratio":0.9364409670944611},{"E":123.45,"n":97,"lo":97,"hi":99,"ratio":0.9904992275172442},{"E":1234.5,"n":309,"lo":309,"hi":309,"ratio":0.9977939959730638},{"E":12345,"n":979,"lo":979,"hi":979,"ratio":0.9996894265354456}]},{"name":"random1","N":17,"g":1.7742301750928164,"t":1.2599051266908647,"row":[{"E":12.345,"n":27,"lo":23,"hi":33,"ratio":0.8777154506932973},{"E":123.45,"n":97,"lo":95,"hi":97,"ratio":0.9971528010595087},{"E":1234.5,"n":307,"lo":307,"hi":307,"ratio":0.9979949754179344},{"E":12345,"n":973,"lo":973,"hi":973,"ratio":1.0002367787947444}]},{"name":"random2","N":17,"g":1.7786547876894474,"t":1.3381875339895486,"row":[{"E":12.345,"n":27,"lo":21,"hi":33,"ratio":0.8788092018559137},{"E":123.45,"n":97,"lo":95,"hi":97,"ratio":0.9983953871785107},{"E":1234.5,"n":307,"lo":307,"hi":307,"ratio":0.9992386109991316},{"E":12345,"n":971,"lo":971,"hi":971,"ratio":0.9994246607735401}]},{"name":"random3","N":6,"g":1.6966930072754622,"t":1.1056439451873303,"row":[{"E":12.345,"n":17,"lo":15,"hi":19,"ratio":0.9096710853749547},{"E":123.45,"n":59,"lo":59,"hi":59,"ratio":0.9983607090091657},{"E":1234.5,"n":187,"lo":187,"hi":187,"ratio":1.0006381939124502},{"E":12345,"n":591,"lo":591,"hi":591,"ratio":1.0000528458040965}]},{"name":"random4","N":13,"g":0.4073714673519135,"t":1.9694027002900838,"row":[{"E":12.345,"n":55,"lo":45,"hi":63,"ratio":0.9797060193895368},{"E":123.45,"n":177,"lo":175,"hi":181,"ratio":0.9970257003285452},{"E":1234.5,"n":561,"lo":561,"hi":563,"ratio":0.9993001397773277},{"E":12345,"n":1775,"lo":1775,"hi":1775,"ratio":0.9998421571091344}]},{"name":"random5","N":5,"g":0.6239184472709894,"t":1.8311525002121924,"row":[{"E":12.345,"n":27,"lo":23,"hi":31,"ratio":0.95973677121879},{"E":123.45,"n":89,"lo":87,"hi":91,"ratio":1.0004108128251503},{"E":1234.5,"n":281,"lo":281,"hi":281,"ratio":0.9988371581943704},{"E":12345,"n":889,"lo":889,"hi":889,"ratio":0.9992867557320885}]},{"name":"power0.5","N":13,"g":0.5266403878479265,"t":1,"row":[{"E":12.345,"n":49,"lo":43,"hi":53,"ratio":0.9924095713701878},{"E":123.45,"n":157,"lo":155,"hi":157,"ratio":1.0055288059452079},{"E":1234.5,"n":493,"lo":493,"hi":495,"ratio":0.9984855483377604},{"E":12345,"n":1561,"lo":1561,"hi":1561,"ratio":0.9997646280767322}]},{"name":"power1","N":13,"g":0.2773500981126146,"t":1,"row":[{"E":12.345,"n":67,"lo":61,"hi":73,"ratio":0.9847517195595887},{"E":123.45,"n":215,"lo":213,"hi":217,"ratio":0.9992873853265256},{"E":1234.5,"n":681,"lo":679,"hi":681,"ratio":1.000919285104597},{"E":12345,"n":2151,"lo":2151,"hi":2151,"ratio":0.99975217015691}]},{"name":"power2","N":13,"g":0.07692307692307693,"t":1,"row":[{"E":12.345,"n":129,"lo":117,"hi":139,"ratio":0.9985178141856405},{"E":123.45,"n":409,"lo":405,"hi":411,"ratio":1.001127555058511},{"E":1234.5,"n":1291,"lo":1291,"hi":1293,"ratio":0.9992918590028386},{"E":12345,"n":4085,"lo":4085,"hi":4085,"ratio":0.9999036827418136}]}],"dynamics":[{"name":"equal","phases":[0,2.721893375041637,0.6416048644808042],"a":{"e0":1.3333333333333335,"limit":53.333333333333336,"drift":0.00001193381892394818,"nerr":1.8762769116165146e-14,"edge":5.829288249621149e-173,"maxm":24.20759046150931,"final":20.327756061679683},"b":{"e0":1.3333333333333335,"limit":53.333333333333336,"drift":0.000002983423257996165,"nerr":1.517674874662589e-13,"edge":4.599072386e-315,"maxm":24.207556872193056,"final":20.327649766182525}},{"name":"golden","phases":[0,3.2472768004901464,1.907240368376826],"a":{"e0":2.1573786516665265,"limit":66.8044340816612,"drift":0.000020369722577129323,"nerr":8.637535131583718e-14,"edge":5.34554113134718e-171,"maxm":21.570447810041326,"final":9.731634423179935},"b":{"e0":2.1573786516665265,"limit":66.8044340816612,"drift":0.0000050924042076516685,"nerr":8.404388296412435e-14,"edge":4.24417162716e-313,"maxm":21.570502724864724,"final":9.73155728460686}},{"name":"inverse-golden","phases":[0,2.2659403898096495,1.4521158131722747],"a":{"e0":0.8240453183331933,"limit":118.80443408166123,"drift":0.00001468612930644042,"nerr":4.7406523151494184e-14,"edge":4.0634253918836354e-126,"maxm":73.31924950129411,"final":73.02464985228922},"b":{"e0":0.8240453183331933,"limit":118.80443408166123,"drift":0.0000036714812365890026,"nerr":3.2307490016592055e-14,"edge":1.0020131551087219e-241,"maxm":73.319200222013,"final":73.02454660280411}},{"name":"non-golden","phases":[0,6.001360483884477,5.9174828630506076],"a":{"e0":0.9333333333333336,"limit":108.95238095238098,"drift":0.0000048870227398190025,"nerr":3.9968028886505635e-14,"edge":7.495053292215106e-132,"maxm":61.6134413165592,"final":58.871554685722984},"b":{"e0":0.9333333333333336,"limit":108.95238095238098,"drift":0.0000012271473827096813,"nerr":2.0106138975961585e-13,"edge":7.338121618722565e-251,"maxm":61.61788610238302,"final":58.87158842335933}},{"name":"no-hop","phases":[0,1.8981898954797307,4.605907968840297],"a":{"e0":1.3333333333333335,"limit":34.66666666666667,"drift":5.440092820663267e-14,"nerr":2.708944180085382e-14,"edge":0,"maxm":10.666666666666668,"final":10.666666666666233},"b":{"e0":1.3333333333333335,"limit":34.66666666666667,"drift":2.4646951146678475e-14,"nerr":1.2323475573339238e-14,"edge":0,"maxm":10.666666666666668,"final":10.66666666666648}},{"name":"random0","phases":[0,1.9810517903473945,1.8175993608690528],"a":{"e0":1.784957927465439,"limit":77.33076642746543,"drift":0.00002876203137192057,"nerr":9.903189379656396e-14,"edge":1.0320483635254044e-157,"maxm":32.641924698671986,"final":13.317444704235072},"b":{"e0":1.784957927465439,"limit":77.33076642746543,"drift":0.000007277032519237281,"nerr":3.852473895449293e-13,"edge":8.312631641334832e-292,"maxm":32.64212661594846,"final":13.317393865851896}},{"name":"random1","phases":[0,5.652593414347542,3.0343334456989703],"a":{"e0":2.365640233457089,"limit":93.62106387567795,"drift":0.00003986197577310335,"nerr":8.182343691487404e-14,"edge":5.29516306601445e-150,"maxm":27.532273271308537,"final":12.4205017499862},"b":{"e0":2.365640233457089,"limit":93.62106387567795,"drift":0.000010069359017261803,"nerr":3.241851231905457e-14,"edge":1.9848361737874114e-280,"maxm":27.540520003837916,"final":12.420488109349105}},{"name":"random2","phases":[0,5.7023405083194,2.2167636334689287],"a":{"e0":2.371539716919264,"limit":96.49376814120193,"drift":0.000042845051255291366,"nerr":3.5083047578154947e-14,"edge":1.5022926159327654e-147,"maxm":29.210805926486966,"final":14.240819375668801},"b":{"e0":2.371539716919264,"limit":96.49376814120193,"drift":0.000010954673303587015,"nerr":1.1612932837579137e-13,"edge":4.6849645617963816e-276,"maxm":29.211845479145587,"final":14.24071843154237}},{"name":"random3","phases":[0,2.849949710153429,2.8344460598384487],"a":{"e0":2.26225734303395,"limit":31.639514379272644,"drift":0.0000284904204854719,"nerr":8.548717289613705e-14,"edge":2.5821600785846985e-199,"maxm":15.430072625086027,"final":14.127067345278963},"b":{"e0":2.26225734303395,"limit":31.639514379272644,"drift":0.00000712249439693835,"nerr":3.390621117205228e-13,"edge":0,"maxm":15.430058358912676,"final":14.12707821823822}},{"name":"random4","phases":[0,1.6629621041551828,5.042155678685612],"a":{"e0":0.5431619564692182,"limit":286.0562425758134,"drift":0.00008683766646711,"nerr":7.105427357601002e-15,"edge":3.550374500424685e-76,"maxm":207.51979296454954,"final":170.7932368833086},"b":{"e0":0.5431619564692182,"limit":286.0562425758134,"drift":0.000022354940349411656,"nerr":1.20570220474292e-13,"edge":1.5092835767956103e-159,"maxm":207.51978873183666,"final":170.79342447236266}},{"name":"random5","phases":[0,5.757516625871882,2.924197634694653],"a":{"e0":0.831891263027986,"limit":72.03179010189427,"drift":0.00009521931055755939,"nerr":1.156852391659413e-13,"edge":7.124459445776474e-144,"maxm":39.58340880149589,"final":22.04471181424224},"b":{"e0":0.831891263027986,"limit":72.03179010189427,"drift":0.000023804649138425837,"nerr":1.659783421814609e-13,"edge":9.253695086890132e-269,"maxm":39.5865004487628,"final":22.045435098679334}},{"name":"fixed-phase0","phases":[0,0,0],"a":{"e0":1.3333333333333337,"limit":86.66666666666669,"drift":0.0000015554319601207567,"nerr":1.4799272918253337e-13,"edge":5.0985772198962795e-148,"maxm":41.366655580540304,"final":31.902661242118157}},{"name":"fixed-phase1","phases":[0,0.10605081853941302,5.91396823162353],"a":{"e0":1.3333333333333335,"limit":86.66666666666667,"drift":0.0000016036766214977405,"nerr":1.582067810090848e-13,"edge":3.3393274754731724e-148,"maxm":41.77881403557656,"final":32.548630702490904}},{"name":"fixed-phase2","phases":[0,1.351834723056638,4.720706287016753],"a":{"e0":1.333333333333334,"limit":86.66666666666669,"drift":0.0000026672891413337396,"nerr":1.6076029396572267e-13,"edge":1.9956919843315793e-148,"maxm":42.2349401719847,"final":35.35526811022695}},{"name":"fixed-phase3","phases":[0,2.4200525101351955,1.3226644715642912],"a":{"e0":1.3333333333333335,"limit":86.66666666666667,"drift":0.000004489743598679041,"nerr":1.5509815654013437e-13,"edge":3.622205250674956e-148,"maxm":42.39997536932433,"final":35.269918841232894}},{"name":"fixed-phase4","phases":[0,0.280709564771543,0.49619176122423625],"a":{"e0":1.3333333333333335,"limit":86.66666666666667,"drift":0.000002204566344587988,"nerr":1.5443202272535927e-13,"edge":2.908080733208747e-148,"maxm":41.54782983739503,"final":32.05862495411889}},{"name":"fixed-phase5","phases":[0,0.36598183368667536,1.1635185349772355],"a":{"e0":1.3333333333333335,"limit":86.66666666666667,"drift":0.000002552464279936828,"nerr":1.5409895581797173e-13,"edge":4.5371957100903e-148,"maxm":41.76264821128651,"final":32.078532565830045}},{"name":"fixed-phase6","phases":[0,3.266347994516213,3.734304736072833],"a":{"e0":1.3333333333333335,"limit":86.66666666666667,"drift":0.000004683374901448545,"nerr":1.6264767310758543e-13,"edge":2.6766400617029126e-148,"maxm":42.26851976893578,"final":33.58754526900158}},{"name":"fixed-phase7","phases":[0,2.947013215820901,1.6392283927165505],"a":{"e0":1.3333333333333337,"limit":86.66666666666669,"drift":0.000004508137424252823,"nerr":1.5776269179923474e-13,"edge":1.782241879912973e-148,"maxm":42.32366845759075,"final":35.32451873534713}},{"name":"fixed-phase8","phases":[0,2.07214952779096,4.16799944613546],"a":{"e0":1.3333333333333335,"limit":86.66666666666667,"drift":0.0000025727908021799806,"nerr":1.6797674362578618e-13,"edge":1.587182589012488e-148,"maxm":41.812195877735306,"final":34.60650881492656}},{"name":"fixed-phase9","phases":[0,4.62478242525431,3.0590784270553395],"a":{"e0":1.3333333333333337,"limit":86.66666666666669,"drift":0.0000029749629673059275,"nerr":1.7053025658242404e-13,"edge":3.588769981143302e-148,"maxm":43.02559243755498,"final":34.20237924428355}},{"name":"fixed-phase10","phases":[0,1.779558848969041,1.9278634961214474],"a":{"e0":1.3333333333333335,"limit":86.66666666666667,"drift":0.0000046944430034390194,"nerr":1.645350522494482e-13,"edge":1.8326425996743937e-148,"maxm":43.23711807590094,"final":34.11831816630362}},{"name":"fixed-phase11","phases":[0,4.93631638347128,1.554292691512243],"a":{"e0":1.3333333333333335,"limit":86.66666666666667,"drift":0.000002135091615951268,"nerr":1.5876189252139739e-13,"edge":2.8047237221667952e-148,"maxm":40.0157357215269,"final":33.04407355228549}}]}
```

## Manager handoff / resume

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact Gauss reduction, count law and confinement bound. P1 OPEN. No new fundamental physics or arithmetic spectral selection established. Retire this fixed-pair 1D electric-flux mechanism as a universal logarithmic energy-spectrum generator; next distinct question is whether adding an independently dynamical magnetic plaquette (minimal 2D ladder, with positive magnetic energy, charge transport and Gauss-law accounting) changes the count/observable selection in a way not reducible to a generic finite-dimensional rotor. Require a discriminating prediction before further sweeps. No board or other specialist file edited; no schedules, older files, protected workflows or physical gates changed. No user notification warranted; scoped negative result, not broad decisive falsification. Independent audit pending.
