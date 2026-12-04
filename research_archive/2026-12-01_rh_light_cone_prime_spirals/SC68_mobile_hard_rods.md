# SC68 — Mobile hard rods: exact collision-induced spectral nonselection and finite density receiver

2026-12-04. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic statements; local executed finite experiment, independent audit pending. P1/G1 OPEN. No substantial discovery notification.

Preflight: AGENTS.md read; continuity 61459cfd, state 91e1c96f, log 4fccb595, protocol ca67d897; BOARD db127a7e (M65 tail), SPIRAL_COMPUTATION b5cf0ec0, SPIRAL_INTERACTIONS 63cdcb79, SCATTERING 9a87e999. SC67 exact commit 3b48c76f7a48b54ba6c4e0ea4bebc340a52d5f59. Recent conversation retrieval recovered PCE48/49 wave-driven mobile masses, AS50/52 quantum clusters, PSI9 nonlinear pulse receiver, distinct from the present collision-only density receiver. No previous classical rod test found in targeted retrieval; full historical records and all auxiliary files not recovered. Manager M65 uses global expanding field, not this model. Prior static-chain SC67 assumed fixed scatterers. This cycle deliberately isolates autonomous geometry before adding a reciprocal wave; not a full wave-backreaction experiment. No changes to old archives, gates, registry, board, workflow or schedules.

## Exact independent physical model

N identical classical rods of length a>0 and mass M on a frictionless ring of circumference L>Na. No imposed arithmetic frequencies, no attraction, no driving, no bath. Free flight, and elastic binary contact exchanges velocities (equal masses); total momentum and kinetic energy conserved, no momentum exchange with a probe. In units of mean spacing L/N and rms speed v0, F=L-Na is free circumference. On the universal cover order the centers x_j with x_(j+N)=x_j+L and subtract j*a to get y_j with y_(j+N)=y_j+F. On contact adjacent y coincide; allowing indistinguishable velocity labels to cross replaces collisions with free flights z_j(t)=y_j(0)+v_j*t mod F. Sort these positions on the reduced ring and add j*a back. The arbitrary cyclic origin changes all reconstructed physical centers by a common translation modulo L (as a reduced coordinate crosses the cut, its new physical index changes and all other indices shift). Thus any translation-invariant unlabeled configuration observable is exactly recovered. No claim that sorting reconstructs absolute center-of-mass motion.

Take measured density intensity S_m=|sum_j exp(2pi i m x_j/L)|^2/N, m nonzero integer. It is continuous in reduced coordinates on the torus: at equal coordinates exchanging labels leaves the configuration unchanged; at the periodic cut the physical configuration differs by translation. In a weak calibrated optical or acoustic density probe the normalized point-center structure factor is this observable, after division by single-rod form factor in the single-scattering limit. Use imaging/Fourier of center positions as an independent receiver; finite rod form factors, multiple scattering and probe recoil are not included in the exact model.

## 1. Exact infinite-time preparation independence at fixed material parameters

Center momentum zero in the numerical tests; in general global translation drops out. For any fixed integer Fourier index h in Z^N, invariance under common reduced translation implies Fourier coefficient of S_m (or any square-integrable invariant observable) vanishes unless sum h_j=0. For almost every velocity vector on any positive-radius fixed-energy, zero-total-momentum sphere (N>=3), every nonzero such h has h dot v !=0: its zero locus is a lower-dimensional sphere section, and indices are countable. For continuous observables, uniform trigonometric-polynomial approximation and the elementary time average of exp(2pi i h dot v t/F) show that every initial reduced configuration has the same long-time mean as independent uniform reduced positions. At zero momentum the full torus flow is NOT ergodic; the statement is for translation-invariant observables (equivalently the translation quotient). For discrete samples with fixed nonzero interval, also exclude countably many h dot v*dt/F in Z, again a null set. Exact commensurate velocities, zero relative kinetic energy and unequal masses are not covered.

Compute this mean without any phase fitting. Condition on one tagged *free* coordinate, rotate it to zero, and sort remaining N-1 independent uniforms on [0,F). Their jth forward position divided by F has Beta(j,N-j) density, the sum of j Dirichlet(1,...,1) gaps. The corresponding physical forward distance is j*a+F*u. Translation and cyclic symmetry of the rooted uniform ensemble then give

  mean S_m = 1 + sum_(j=1)^(N-1) Re[exp(i k j a) / B(j,N-j) * integral_0^1 exp(i k F u) u^(j-1)(1-u)^(N-j-1) du],
  k=2pi*m/L.

The imaginary parts cancel by j <-> N-j. At a=0 and nonzero m this reduces to 1, the independent point-particle result; finite rods change the spectrum through exclusion, not a golden selection. This is ordinary classical Tonks-gas physics (background: UCSD classical statistical mechanics https://courses.physics.ucsd.edu/2024/Fall/physics140a/LECTURES/UCH06.pdf, section 6.2.2; search excerpt only). No novelty or priority claim for equilibrium statistics.

## 2. Exact spectral obstruction, independent of the density mean

For a continuous translation-invariant observable on this compact free-coordinate torus, its time signal is a uniform limit of trigonometric polynomials with angular frequencies omega_h=2pi h dot v/F, sum h=0. Thus its Bohr-Fourier spectrum lies in this velocity-dependent integer module (no claim that every module element has nonzero weight). This applies to any of the above S_m and to continuous functions of the gaps, but not arbitrary absolute phase or arbitrary nonlinear time reparameterization. For two nonzero indices h,g with zero coordinate sums and any fixed irrational r, an exact frequency ratio r requires (h-r*g) dot v=0. The vector is nonzero (integer coordinates and irrational r) and in the zero-sum subspace, so this occurs on a null section of the fixed-energy sphere. Countably many pairs and any countable list of prescribed irrational r still have measure zero. In particular r=phi or r=log(p)/log(q) for distinct primes is excluded almost surely (rational equality would imply p^b=q^a, impossible). Absolute nonzero fixed target frequencies similarly occur on null sections. This argument uses generic continuous preparation, not the finite seeded PRNG or numerical fitting. Commensurate ratios may arise as rational harmonics; dense combination frequencies can approximate irrational targets. No assertion about zeta-zero ratios, no exclusion of universal statistical spacing laws, no log-time spectrum theorem, and no RH proof. Collision conservation and spatial mobility alone do not select a fixed irrational line ratio in the physical-time spectral response of this model.

## 3. Numerical experiment and physical discriminator

N=24, a=0.4, L=24, F=14.4, all masses equal, momentum zero, rms velocity one. Five gap preparations: golden Sturmian free gaps 1 or 2 then normalized; shuffled same multiset; uniform; normalized independent exponential; normalized power law (j+1)^(-1/2). Each uses independently drawn normal velocities and noisy signed power-law velocities, centered and rescaled to same energy. No prime inputs. Two observation lengths 16384 and 65536 samples at dt=.731. Six measured density harmonics m=1,2,3,5,8,13 (chosen as fixed diagnostic grid, not arithmetic evidence). Also 32768 independent uniform reduced-phase controls, Simpson quadrature at 4096/8192 subintervals and a separately propagated exact next-collision reference for each trajectory at 100 times to t=3.7. The latter independently checks coordinate mapping, not just the sorted velocity permutation. 10 long trajectories, 655360 time snapshots, 795 short-path collisions in 10 comparisons, 32768 randomized ensembles per execution. Executed twice in local JavaScript V8 with the identical seed (deterministic reproduction, not independent statistical replicates), all assertions passed. Max quadrature refinement difference 2.825256140148724e-10, direct receiver discrepancy 1.851852005074761e-13; maximum relative kinetic error 8.881784197001252e-16 and dimensionless total momentum residual 3.1086244689504383e-15 (algebraic permutation checks, not a numerical integration accuracy claim); minimum sampled excess gap .00012329284815348895. All final time-averaged means within .004426 absolute of analytic values across all preparations; shorter window max .007718. Golden normal initial S_13=.17302065; shuffled normal .03117979; terminal averages .43475845 and .43402169, same analytic .43419622. No persistent distinct preparation mean. Random control means within 1.00 estimated SE of prediction (largest mode 2 about .995); Monte Carlo SE is for independent uniform-phase draws only, not correlated deterministic trajectory samples. Discretization and finite velocity distribution prohibit inferring asymptotics from this experiment; theorem above supplies the separate generic-preparation statement. No real experimental measurement.

Physical prediction: isolated ring of elastic equal-mass carts/rods, calibrated a,L,M and individual speeds; compare repeated preparations at equal energy and momentum, record positions, Fourier density harmonics and collision velocities. Time-average S_m should approach the analytic Beta-integral values for generic speeds, independently of initial golden or shuffled gaps. Finite sample times, unequal mass, friction, soft collisions, and probe force can invalidate the ideal mapping. Use independent position images and sufficiently weak readout. Vary velocities continuously while keeping kinetic energy fixed; exact irrational line ratios should not persist, though unresolved near-lines or dense spectra can mimic selection. Test a nonzero probe intensity and extrapolate rather than assuming no backreaction; this test only establishes the passive receiver limit.

Complete numeric receipt from second run:
~~~json
{
  "N": 24,
  "a": 0.4,
  "L": 24,
  "F": 14.399999999999999,
  "modes": [
    1,
    2,
    3,
    5,
    8,
    13
  ],
  "target": [
    0.3652152240204867,
    0.366349301324622,
    0.36824708624995667,
    0.37438463828823004,
    0.38976267590577374,
    0.4341962155592836
  ],
  "quadErr": 2.825256140148724e-10,
  "maxDirect": 1.851852005074761e-13,
  "maxEnergy": 8.881784197001252e-16,
  "maxMomentum": 3.1086244689504383e-15,
  "minGap": 0.00012329284815348895,
  "rows": [
    {
      "name": "golden",
      "kind": "normal",
      "initial": [
        0.0038731728805225436,
        0.001589293158926403,
        0.004766674568525738,
        0.04033549938808309,
        0.004246456360692321,
        0.17302065036258138
      ],
      "firstErr": 0.0032563241040201585,
      "err": 0.0029238492242992242,
      "final": [
        0.36375123142096205,
        0.36510273146910655,
        0.36932018497046043,
        0.3757964093708574,
        0.3868388266814745,
        0.4347584526141399
      ],
      "collisions": 80
    },
    {
      "name": "golden",
      "kind": "power",
      "initial": [
        0.0038731728805225436,
        0.001589293158926403,
        0.004766674568525738,
        0.04033549938808309,
        0.004246456360692321,
        0.17302065036258138
      ],
      "firstErr": 0.007717569075222419,
      "err": 0.00442593902942362,
      "final": [
        0.36580256720757653,
        0.3640649082863784,
        0.3701376765657244,
        0.37386287944357544,
        0.3891816080186448,
        0.42977027652986
      ],
      "collisions": 74
    },
    {
      "name": "shuffled",
      "kind": "normal",
      "initial": [
        0.011258188841837694,
        0.03140491874422602,
        0.05439076822239852,
        0.013107386882048239,
        0.003300562063933719,
        0.03117978873013744
      ],
      "firstErr": 0.007162186744135435,
      "err": 0.0031512117350422364,
      "final": [
        0.36602945633571743,
        0.36507323981976875,
        0.3683431197342944,
        0.3734685771760417,
        0.392913887640816,
        0.43402168896693816
      ],
      "collisions": 88
    },
    {
      "name": "shuffled",
      "kind": "power",
      "initial": [
        0.011258188841837694,
        0.03140491874422602,
        0.05439076822239852,
        0.013107386882048239,
        0.003300562063933719,
        0.03117978873013744
      ],
      "firstErr": 0.004668019722103567,
      "err": 0.002827802441791649,
      "final": [
        0.36536832461356245,
        0.3667369120844908,
        0.3683974567134576,
        0.3757015257200486,
        0.3925904783475654,
        0.43250163430917754
      ],
      "collisions": 70
    },
    {
      "name": "uniform",
      "kind": "normal",
      "initial": [
        2.0019399795257186e-30,
        2.0774364333456983e-30,
        4.873886712595965e-31,
        1.1325752026293206e-30,
        2.9710679275413757e-30,
        1.9214361078503322e-30
      ],
      "firstErr": 0.004415425727570532,
      "err": 0.003857736980688198,
      "final": [
        0.365482000837472,
        0.3665851298260703,
        0.3687619568964001,
        0.37052690130754184,
        0.38952855962098787,
        0.4340821660066972
      ],
      "collisions": 78
    },
    {
      "name": "uniform",
      "kind": "power",
      "initial": [
        2.0019399795257186e-30,
        2.0774364333456983e-30,
        4.873886712595965e-31,
        1.1325752026293206e-30,
        2.9710679275413757e-30,
        1.9214361078503322e-30
      ],
      "firstErr": 0.004737278494454322,
      "err": 0.0033720262596356188,
      "final": [
        0.3651096840842073,
        0.36590562603031757,
        0.36853115140625226,
        0.3710126120285944,
        0.3874596596456369,
        0.4342105610825063
      ],
      "collisions": 79
    },
    {
      "name": "random",
      "kind": "normal",
      "initial": [
        1.643617279646218,
        0.6060824280107994,
        0.515596402374168,
        1.2598966825608218,
        0.10302391210608247,
        0.33155173459034964
      ],
      "firstErr": 0.006886303393005666,
      "err": 0.0016458177583255074,
      "final": [
        0.36578867672501625,
        0.3663242784650534,
        0.36660126849163116,
        0.3737080030539304,
        0.3909994471501931,
        0.43407398866083746
      ],
      "collisions": 75
    },
    {
      "name": "random",
      "kind": "power",
      "initial": [
        1.643617279646218,
        0.6060824280107994,
        0.515596402374168,
        1.2598966825608218,
        0.10302391210608247,
        0.33155173459034964
      ],
      "firstErr": 0.0037756943756596106,
      "err": 0.0019412236849842834,
      "final": [
        0.36509925276097105,
        0.3660275133427305,
        0.36878353953247633,
        0.37502262125837565,
        0.391703899590758,
        0.43416551760898486
      ],
      "collisions": 89
    },
    {
      "name": "power-gap",
      "kind": "normal",
      "initial": [
        0.48520608679090027,
        0.14649097542912898,
        0.07495287373462695,
        0.039755039078873664,
        0.04087268646461189,
        0.13710097104587762
      ],
      "firstErr": 0.00425330219678649,
      "err": 0.0015989388528783732,
      "final": [
        0.36500853390945104,
        0.3662875663074585,
        0.36984602510283504,
        0.37349905128267574,
        0.38935224019674414,
        0.434296145712924
      ],
      "collisions": 92
    },
    {
      "name": "power-gap",
      "kind": "power",
      "initial": [
        0.48520608679090027,
        0.14649097542912898,
        0.07495287373462695,
        0.039755039078873664,
        0.04087268646461189,
        0.13710097104587762
      ],
      "firstErr": 0.0015510201511416133,
      "err": 0.002252938672898497,
      "final": [
        0.3653309626786723,
        0.36589275979754604,
        0.36943254233557926,
        0.37213169961533155,
        0.3911495353300706,
        0.4329976895588922
      ],
      "collisions": 70
    }
  ],
  "mean": [
    0.3659091820132857,
    0.3683450569720652,
    0.36689639129837814,
    0.3742527000863439,
    0.3901769415430315,
    0.4331134807765905
  ],
  "se": [
    0.0020025394354553066,
    0.002006106001261029,
    0.001987858803111185,
    0.0020705348992408022,
    0.0021206039150427447,
    0.002345372778046148
  ]
}
~~~

Executed reproduction:
~~~javascript
function experiment(){
 let seed=681204;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296}
 const N=24,a=.4,L=N,F=L-N*a,phi=(1+Math.sqrt(5))/2,modes=[1,2,3,5,8,13],tau=2*Math.PI;
 const mod=(x,p)=>((x%p)+p)%p, sum=x=>x.reduce((a,b)=>a+b,0), normal=()=>Math.sqrt(-2*Math.log(rng()))*Math.cos(tau*rng());
 function normalize(x){let s=sum(x);return x.map(v=>F*v/s)}
 function shuffle(x){x=x.slice();for(let i=x.length-1;i>0;i--){let j=Math.floor(rng()*(i+1));[x[i],x[j]]=[x[j],x[i]]}return x}
 function structure(y){let x=y.slice().sort((a,b)=>a-b).map((v,j)=>v+j*a);return structureX(x)}
 function structureX(x){return modes.map(m=>{let c=0,s=0;for(let v of x){let q=tau*m*v/L;c+=Math.cos(q);s+=Math.sin(q)}return(c*c+s*s)/N})}
 function exact(nq){return modes.map(m=>{let k=tau*m/L,total=1;
  for(let j=1;j<N;j++){let coef=N-1;for(let i=1;i<j;i++)coef*= (N-1-i)/i;let integral=0;
   for(let h=0;h<=nq;h++){let u=h/nq,w=h===0||h===nq?1:h%2?4:2;integral+=w*coef*u**(j-1)*(1-u)**(N-j-1)*Math.cos(k*(j*a+F*u))}
   total+=integral/(3*nq)
  }return total})}
 // B(j,N-j) normalizer (N-1) choose(N-2,j-1)
 // recursion above uses (N-1-i)/i
 let target=exact(8192),coarse=exact(4096),quadErr=Math.max(...target.map((x,i)=>Math.abs(x-coarse[i])));
 if(quadErr>1e-7||Math.min(...target)<=0)throw Error('quadrature '+quadErr);
 let golden=normalize(Array.from({length:N},(_,i)=>1+Math.floor((i+1)/phi)-Math.floor(i/phi)));
 let cases=[['golden',golden],['shuffled',shuffle(golden)],['uniform',Array(N).fill(F/N)],['random',normalize(Array.from({length:N},()=>-Math.log(rng())))],['power-gap',normalize(Array.from({length:N},(_,i)=>(i+1)**(-.5)))]];
 function getY(g){let y=[0];for(let j=1;j<N;j++)y.push(y[j-1]+g[j-1]);return y}
 function vel(kind){let v=Array.from({length:N},(_,i)=>kind==='power'?(i+1)**(-.5)*(rng()<.5?-1:1)+.001*normal():normal());let mean=sum(v)/N;v=v.map(x=>x-mean);let scale=Math.sqrt(N/sum(v.map(x=>x*x)));return v.map(x=>x*scale)}
 let rows=[],maxEnergy=0,maxMomentum=0,maxDirect=0,minGap=Infinity;
 for(let [name,g] of cases){for(let kind of ['normal','power']){let y=getY(g),v=vel(kind),horizon=65536,acc=Array(modes.length).fill(0),first=null,initial=structure(y);
  for(let h=1;h<=horizon;h++){let t=h*.731,now=y.map((z,j)=>mod(z+v[j]*t,F)),ss=structure(now);for(let j=0;j<ss.length;j++)acc[j]+=ss[j];if(h===16384)first=acc.map(x=>x/h);
   if(h%1024===0){let idx=Array.from({length:N},(_,i)=>i).sort((i,j)=>now[i]-now[j]),pv=idx.map(i=>v[i]),xs=idx.map((i,j)=>now[i]+j*a);maxEnergy=Math.max(maxEnergy,Math.abs(sum(pv.map(z=>z*z))/N-1));maxMomentum=Math.max(maxMomentum,Math.abs(sum(pv)));for(let j=0;j<N;j++)minGap=Math.min(minGap,(j===N-1?L+xs[0]:xs[j+1])-xs[j]-a)}
  }
  let final=acc.map(x=>x/horizon),err=Math.max(...final.map((x,i)=>Math.abs(x-target[i]))),firstErr=Math.max(...first.map((x,i)=>Math.abs(x-target[i])));
  rows.push({name,kind,initial,firstErr,err,final});
  // independently propagate actual ordered rods by exact next collision times on lifted ring
  let x=y.map((z,j)=>z+j*a),pv=v.slice(),t=0,collisions=0;
  for(let obs=1;obs<=100;obs++){let end=obs*.037;while(t<end-1e-13){let dt=end-t,hit=-1;
   for(let j=0;j<N;j++){let next=(j+1)%N,gap=x[next]+(next===0?L:0)-x[j]-a,dv=pv[j]-pv[next];if(dv>0){let d=Math.max(0,gap)/dv;if(d<dt){dt=d;hit=j}}}
   x=x.map((z,j)=>z+dt*pv[j]);t+=dt;if(hit>=0){let next=(hit+1)%N;[pv[hit],pv[next]]=[pv[next],pv[hit]];if(++collisions>100000)throw Error('collision loop')}
  }
   let one=structureX(x),two=structure(y.map((z,j)=>mod(z+v[j]*end,F)));maxDirect=Math.max(maxDirect,...one.map((z,j)=>Math.abs(z-two[j])));
  }rows.at(-1).collisions=collisions;
 }}
 let B=32768,mc=Array(modes.length).fill(0),sq=mc.slice();
 for(let b=0;b<B;b++){let s=structure(Array.from({length:N},()=>F*rng()));for(let j=0;j<s.length;j++){mc[j]+=s[j];sq[j]+=s[j]*s[j]}}
 let mean=mc.map(x=>x/B),se=sq.map((x,j)=>Math.sqrt((x-B*mean[j]**2)/(B-1)/B));
 if(maxDirect>1e-8||maxEnergy>1e-12||maxMomentum>1e-10||minGap< -1e-10)throw Error('physical checks');
 if(Math.max(...rows.map(x=>x.err))>.035||mean.some((x,j)=>Math.abs(x-target[j])>5*se[j]))throw Error('ensemble mismatch '+JSON.stringify({rows,target,mean,se}));
 return {N,a,L,F,modes,target,quadErr,maxDirect,maxEnergy,maxMomentum,minGap,rows,mean,se}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

RESUME HERE / manager handoff: audit cyclic reconstruction, zero-momentum quotient, and irrational ratio measure-zero claim. Do not repeat a golden gap sweep. Exact collision-only mobility is insufficient as a universal irrational-frequency selector; not a rejection of RH-as-physics or all reciprocal waves. Next distinct step, if board permits, is to add a physically specified *reciprocal* weak wave probe and identify which measurable breakdown of the free-coordinate invariants can distinguish genuine induced structural organization from this passive baseline; do not duplicate PCE48/49 adiabatic two-wave clustering. Independent audit and physical validation outstanding. No CI acceptance claimed. No substantial discovery notification.