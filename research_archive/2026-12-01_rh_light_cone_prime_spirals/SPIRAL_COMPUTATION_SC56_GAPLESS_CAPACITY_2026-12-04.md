# SC56 — Gapless material confinement: spatial dimension controls the charge-clock obstruction

2026-12-04, Spiral Computation lane. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped inequality; finite simulations local JS execution only; P1 OPEN. Preflight root AGENTS, continuity, research protocol, state/log and old CI summary read (old CI not certification of this work). Board 941d34f3 (M53), own SC55 commit 9df4435bce6b1d227f623f1027812e0b6df3b1ae, main computation b5cf0ec0; recovered history includes P-M34 freely receding mirror, P-M48 tunable impedance clock, C28 expanding cavity and C57 reciprocal charged material. No duplication of mirror models. Historical recovery partial; other auxiliary reports not exhaustively checked. SC55 uniform bound singular when material potential vanishes. Here remove that potential entirely and test dimension. Known static literature: Levin and Rubakov, Q-balls with scalar charge, https://arxiv.org/abs/1010.0030; Loiko et al., Q-balls without a potential, https://doi.org/10.1103/PhysRevD.98.045018 (abstracts retrieved). They already identify gradient stabilization in three dimensions, unlike lower dimensions. No literature priority claim. This note extends the *project's* global dynamic clock test, not a new physical law.

## Exact all-time bound without a material gap

Use SC55 units length ell, time ell/c, energy E0; dimensionless complex psi, real chi; chi tends to 1 at infinity. In d spatial dimensions, the autonomous Lagrangian is half the sum of field kinetic-minus-gradient squares minus g² chi² |psi|²/2, g>0. E is integral of the corresponding positive energy density, Q=int Im(conj(psi) psi_t), I=int |psi|². E and Q are conserved for sufficiently smooth finite-energy evolution with no flux at infinity. The real material is strictly gapless in vacuum; charged vacuum frequency is gc/ell. No external boundary or prime inputs.

In d=3 assume chi-1 and psi belong to the homogeneous Sobolev class with vanishing boundary at infinity, psi initially L² and smooth finite-energy evolution (L² remains finite at each finite time by time-integrating the kinetic norm). Let S be any Sobolev constant in ||f||_6 <= S ||grad f||_2, valid also for complex psi by modulus inequality. On A={|chi|<=1/2}, |chi-1|>=1/2; hence |A|<=64||chi-1||_6^6<=64 S^6 (2E)^3. On its complement I_out<=8E/g². By Holder, I_A<=|A|^(2/3)||psi||_6² <=16 S^6 (2E)^3. Therefore

I(t) <= 8E/g² + 128 S^6 E³ for all times.

No symmetry, static ansatz or positive material potential required. In particular with Q nonzero the global charge-weighted phase rate Omega=Q/I is bounded away from zero; signed integrated global phase cannot be asymptotically omega log(t/t0). This is a statement about the whole charge, not local phase, neutral receivers, or charge escaping an aperture. It does not forbid stationary Q-balls at ordinary frequency.

Sharper explicit radial version: Cauchy-Schwarz in r gives |chi(r)-1|²<=E/(2pi r) and |psi(r)|²<=E/(2pi r). For r>=2E/pi, |chi|>=1/2; integrate the psi bound on the inner ball to obtain I<=8E/g²+4E³/pi². This bound is independently applicable to the continuum radial model, not a claim of exact finite-grid Sobolev inequality.

## Dimension control and independent physical prediction

For d=1,2,3 choose finite-energy initial data: charged profile psi=A_R(1-r/R)_+ with spatially common phase, psi_t=i psi/R, normalize I=QR for fixed Q>0. Set chi=0 in r<=R, harmonic radial interpolant to 1 at 2R, chi=1 beyond; chi_t=0. Profiles in energy class; can smooth the joins. Interaction exactly zero at preparation. Sphere area S_d=2,2pi,4pi. Ratio integral gradient-square to profile-square is (d+1)(d+2)/(2R²). Charged energy Q[1+(d+1)(d+2)/2]/(2R). Material gradient energies are 1/R, pi/log(2), and 4pi R respectively, by radial harmonic capacity (1/2 S_d / integral_R^(2R) r^(1-d)dr). Thus at fixed Q, arbitrarily small global rate 1/R is kinematically possible with uniformly bounded energy in d<=2, but not d=3. The states have different energies, bounded above; if an identical energy is required, add a disjoint neutral kinetic pulse of the missing energy. This is not a dynamical attractor or an evolving logarithmic trajectory; it only distinguishes which dimensional energy class can admit arbitrarily soft charged initial data. A lab analogue with a gapless real medium and charged polarization should test E vs prepared cavity radius at independently calibrated couplings: inverse radius, constant, linear radius material costs for a fixed outer/inner radius ratio. The full nonlinear clock in 1D still requires actual dynamical selection, not just trial data. In 1D a static charged localized state psi=e^(i omega t)f(x), real static chi tending to 1 at both ends, would obey chi''=g² |f|² chi. Negative chi would attain a negative minimum; equivalently integrate against the negative part to prove chi>=0. Then convexity plus equal finite limits forces chi=1, f=0. This excludes static charged bags in that class, not expanding time-dependent bags. The same argument in radial 2D uses (r chi')' >=0, regularity at 0 and finite limit; any positive derivative flux would cause a divergent logarithm. This static distinction is already known.

## Executed autonomous release comparison

d=1 reflection symmetry, half-line Neumann at center; d=3 spherical symmetry with u=r psi and v=r(chi-1), Dirichlet at center, reduced positive radial energy with weight 4pi and no boundary cross term (vanishing at endpoints). Centered differences and velocity Verlet, h=.1,.05, dt=h/10, domain radius 65, t=40. Initial chi=1, smooth charged bump radius 4, I=12 in both dimensions; initial rate .8 times golden or non-golden ratio; seeded smooth spatial phase scramble and frozen-material control. Same I and Q for same named preparations across dimensions but not same E; parameters chosen not fitted. Energy/charge and independent material work integrals sampled every five steps. Frozen control is externally constrained, not autonomous. Finite radius outside continuum causal range; edge monitored. Numerical uncertainty from joint refinement, not proof of continuum convergence. Prepared trial energies are analytic evaluations, distinct from executed dynamic trajectories. No prime or zero values in dynamics. No arithmetic-specific physical discovery. No user notification warranted.

## Reproduction (executed JavaScript)
~~~javascript
function certificate(){
 const phi=(1+Math.sqrt(5))/2,g=1.5;let seed=561204;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const phase=2*Math.PI*rand();
 const cases=[["golden",.8*phi,0,false],["non-golden",1.12,0,false],["scrambled",.8*phi,phase,false],["frozen",.8*phi,0,true]];
 function run(d,c,h){
  const n=Math.round(65/h),dt=h/10,steps=Math.round(40/dt),fac=d===1?2:4*Math.PI,first=d===1?0:1;
  const u=new Float64Array(3*(n+1)),v=new Float64Array(u.length),a=new Float64Array(u.length);
  const bump=x=>x<4?Math.exp(1-1/(1-(x/4)**2)):0;
  let I0=0;
  for(let i=first;i<n;i++){let r=i*h,j=3*i,z=bump(r)*(d===3?r:1),p=c[2]*Math.cos(1.3*r);u[j]=z*Math.cos(p);u[j+1]=z*Math.sin(p);I0+=fac*h*(i===0?.5:1)*z*z}
  const amp=Math.sqrt(12/I0);
  for(let i=first;i<n;i++){let j=3*i;u[j]*=amp;u[j+1]*=amp;v[j]=-c[1]*u[j+1];v[j+1]=c[1]*u[j]}
  function acc(){
   for(let i=first;i<n;i++){let j=3*i,r=d===3?i*h:1,z=1+u[j+2]/r,s=u[j]**2+u[j+1]**2;
    for(let k=0;k<3;k++){let q=j+k,prev=i===0?u[q+3]:u[q-3];a[q]=(u[q+3]+prev-2*u[q])/h**2;}
    a[j]-=g*g*z*z*u[j];a[j+1]-=g*g*z*z*u[j+1];a[j+2]=c[3]?0:a[j+2]-g*g*z*s/r;
   }
  }
  function measure(){let E=0,Q=0,I=0,QA=0,Ec=0,P=0,edge=0,bag=0,minChi=1;
   for(let i=0;i<=n;i++){let j=3*i,r=d===3?i*h:1,w=fac*h*((i===0||i===n)?.5:1),s=u[j]**2+u[j+1]**2,z=r?1+u[j+2]/r:1;
    let q=w*(u[j]*v[j+1]-u[j+1]*v[j]);Q+=q;I+=w*s;if(i*h<=8)QA+=q;
    Ec+=w*v[j+2]**2/2;
    E+=w*(v[j]**2+v[j+1]**2+v[j+2]**2+g*g*z*z*s)/2;
    if(r)P-=w*g*g*z*s*v[j+2]/r;
    if(i>0){let m=fac/(2*h);for(let k=0;k<3;k++)E+=m*(u[j+k]-u[j+k-3])**2;Ec+=m*(u[j+2]-u[j-1])**2;}
    if(i>=n-5)edge=Math.max(edge,Math.abs(u[j]),Math.abs(u[j+1]),Math.abs(u[j+2]));
    if(r&&Math.abs(z)<.5)bag=Math.max(bag,i*h);if(r)minChi=Math.min(minChi,Math.abs(z));
   }return {E,Q,I,QA,Ec,P,edge,bag,minChi}
  }
  acc();let init=measure(),old=init,W=0,e=0,q=0,work=0,edge=0,maxI=init.I,maxBag=0,minChi=1,tail=[];
  const bound=d===3?8*init.E/g**2+4*init.E**3/Math.PI**2:null;
  for(let s=1;s<=steps;s++){
   for(let j=first*3;j<3*n;j++){v[j]+=.5*dt*a[j];u[j]+=dt*v[j]}
   acc();for(let j=first*3;j<3*n;j++)v[j]+=.5*dt*a[j];
   if(s%5===0){let m=measure();W+=5*dt*(old.P+m.P)/2;old=m;e=Math.max(e,Math.abs(m.E/init.E-1));q=Math.max(q,Math.abs(m.Q/init.Q-1));work=Math.max(work,Math.abs(m.Ec-init.Ec-W)/init.E);edge=Math.max(edge,m.edge);maxI=Math.max(maxI,m.I);maxBag=Math.max(maxBag,m.bag);minChi=Math.min(minChi,m.minChi);
    if(Math.abs(s*dt/5-Math.round(s*dt/5))<1e-8)tail.push([s*dt,m.I,m.Q/m.I,m.QA/init.Q,m.bag]);
   }
  }
  if(!(e<.002&&q<1e-9&&work<.005&&edge<1e-8&&(bound===null||maxI<bound)))throw Error(JSON.stringify({d,c,h,e,q,work,edge,bound,maxI}));
  return {d,name:c[0],h,E:init.E,Q:init.Q,e,q,work,edge,maxI,maxBag,minChi,bound,finalI:old.I,finalRate:old.Q/old.I,finalApertureCharge:old.QA/init.Q,materialWork:W/init.E,tail};
 }
 // Prepared exact radial trial family; material annulus spans R to 2R.
 // psi proportional to (1-r/R) on ball, normalized I=Q*R; omega=1/R.
 const trial=[];for(let d of [1,2,3])for(let R of [1,2,4,8,16,32,64]){
  const Q=12,S=[0,2,2*Math.PI,4*Math.PI][d],shapeGrad=(d+1)*(d+2)/2;
  const capacity=d===1?S/(2*R):d===2?S/(2*Math.log(2)):S*R;
  const field=Q*(1+shapeGrad)/(2*R);trial.push({d,R,I:Q*R,Q,rate:1/R,material:capacity,field,E:capacity+field});
 }
 const rows=[];for(let d of [1,3])for(let c of cases)for(let h of [.1,.05])rows.push(run(d,c,h));
 const refinements=[];for(let i=0;i<rows.length;i+=2)refinements.push({d:rows[i].d,name:rows[i].name,charge:Math.abs(rows[i].finalApertureCharge-rows[i+1].finalApertureCharge),Irelative:Math.abs(rows[i].finalI/rows[i+1].finalI-1)});
 return {rows,refinements,trial,phase};
}
console.log(JSON.stringify(certificate(),null,2))
~~~

## Actual receipt
~~~json
{
  "rows": [
    {
      "d": 1,
      "name": "golden",
      "h": 0.1,
      "E": 24.705773665575112,
      "Q": 15.533126291998995,
      "e": 0.00010650478226847948,
      "q": 3.1086244689504383e-15,
      "work": 0.0030074901710633313,
      "edge": 3.7336658224698614e-126,
      "maxI": 191.4612260383578,
      "maxBag": 42,
      "minChi": 5.75491168941511e-7,
      "bound": null,
      "finalI": 162.9845040882778,
      "finalRate": 0.09530431361490527,
      "finalApertureCharge": 0.4241656463022993,
      "materialWork": 0.7667781445969152,
      "tail": [
        [
          5,
          21.443152867445853,
          0.7243863058767247,
          0.9999299591234881,
          7
        ],
        [
          10,
          49.19055698996086,
          0.3157745559817324,
          0.8902199664019261,
          12
        ],
        [
          15,
          45.84937273641346,
          0.33878601527001084,
          0.6409991764698149,
          17
        ],
        [
          20,
          75.50099818536441,
          0.20573405206992368,
          0.5569337367920716,
          22
        ],
        [
          25,
          144.06451588627422,
          0.10782062603299872,
          0.5070963633637103,
          27
        ],
        [
          30,
          187.7334902903788,
          0.08274030524853587,
          0.46444036718623727,
          32
        ],
        [
          35,
          185.3265755553027,
          0.08381488863891422,
          0.43741535961945877,
          37
        ],
        [
          40,
          162.9845040882778,
          0.09530431361490527,
          0.4241656463022993,
          42
        ]
      ]
    },
    {
      "d": 1,
      "name": "golden",
      "h": 0.05,
      "E": 24.70695705080598,
      "Q": 15.533126291998999,
      "e": 0.000026748768816364787,
      "q": 4.551914400963142e-15,
      "work": 0.0007509142589162671,
      "edge": 1.4945257955320473e-250,
      "maxI": 190.4472867256945,
      "maxBag": 42,
      "minChi": 4.553950838648291e-7,
      "bound": null,
      "finalI": 162.10628880970114,
      "finalRate": 0.09582062735538632,
      "finalApertureCharge": 0.3917550291161726,
      "materialWork": 0.7617658266516254,
      "tail": [
        [
          5,
          21.471802027206472,
          0.7234197796867385,
          0.9998812998400414,
          7
        ],
        [
          10,
          49.20531054043783,
          0.3156798752287841,
          0.8873789298767468,
          12
        ],
        [
          15,
          46.12320258287736,
          0.3367746691936235,
          0.6358715747209949,
          17
        ],
        [
          20,
          73.82727633980886,
          0.21039820324000336,
          0.5437988472874529,
          22
        ],
        [
          25,
          140.73155633122377,
          0.11037415272691557,
          0.4876113928459239,
          27
        ],
        [
          30,
          185.73168879625413,
          0.08363207373319395,
          0.44013722382958087,
          32
        ],
        [
          35,
          185.10070295356942,
          0.08391716532754216,
          0.4087803863769549,
          37
        ],
        [
          40,
          162.10628880970114,
          0.09582062735538632,
          0.3917550291161726,
          42
        ]
      ]
    },
    {
      "d": 1,
      "name": "non-golden",
      "h": 0.1,
      "E": 22.178923148775517,
      "Q": 13.440000000000003,
      "e": 0.00008937988046742174,
      "q": 3.9968028886505635e-15,
      "work": 0.002610314375651486,
      "edge": 3.733665817315781e-126,
      "maxI": 113.26934022095908,
      "maxBag": 41.900000000000006,
      "minChi": 0.000001338995843758184,
      "bound": null,
      "finalI": 98.9331379457935,
      "finalRate": 0.13584932489823537,
      "finalApertureCharge": 0.4202154689387134,
      "materialWork": 0.6681446392218963,
      "tail": [
        [
          5,
          17.70368521103661,
          0.7591639729123418,
          0.9999299951307521,
          6.9
        ],
        [
          10,
          35.45690415954395,
          0.37905170568543173,
          0.8906211916652199,
          11.9
        ],
        [
          15,
          35.50187687189022,
          0.3785715343585558,
          0.6223783756286146,
          16.900000000000002
        ],
        [
          20,
          67.84732044399424,
          0.19809183195516603,
          0.5324002262276687,
          21.900000000000002
        ],
        [
          25,
          106.79857676480275,
          0.12584437365301465,
          0.4733314744993817,
          26.900000000000002
        ],
        [
          30,
          110.85351696283946,
          0.12124107893216766,
          0.4404247781289853,
          31.900000000000002
        ],
        [
          35,
          97.22884421237396,
          0.13823058485240716,
          0.42974728290977054,
          36.9
        ],
        [
          40,
          98.9331379457935,
          0.13584932489823537,
          0.4202154689387134,
          41.900000000000006
        ]
      ]
    },
    {
      "d": 1,
      "name": "non-golden",
      "h": 0.05,
      "E": 22.18010653400636,
      "Q": 13.440000000000005,
      "e": 0.000022394360173039196,
      "q": 4.3298697960381105e-15,
      "work": 0.0006518804495542992,
      "edge": 1.494525795531164e-250,
      "maxI": 111.32997461081517,
      "maxBag": 41.95,
      "minChi": 4.7399196367869934e-7,
      "bound": null,
      "finalI": 96.26241960987828,
      "finalRate": 0.1396183479956992,
      "finalApertureCharge": 0.3902178150045618,
      "materialWork": 0.6499856683679913,
      "tail": [
        [
          5,
          17.720195080618822,
          0.7584566613885518,
          0.9998813130562901,
          6.95
        ],
        [
          10,
          35.454642616293356,
          0.37907588423479327,
          0.888792439169833,
          11.950000000000001
        ],
        [
          15,
          35.4696980600826,
          0.3789149819441317,
          0.6174938325814313,
          16.95
        ],
        [
          20,
          66.55197665637951,
          0.2019474202756334,
          0.5202794684868869,
          21.950000000000003
        ],
        [
          25,
          104.87843448011388,
          0.12814836593073284,
          0.45501067428852043,
          26.950000000000003
        ],
        [
          30,
          108.95248025857978,
          0.12335653092157707,
          0.41667115871579996,
          31.950000000000003
        ],
        [
          35,
          95.38714525908777,
          0.14089948874656708,
          0.4023858095912334,
          36.95
        ],
        [
          40,
          96.26241960987828,
          0.1396183479956992,
          0.3902178150045618,
          41.95
        ]
      ]
    },
    {
      "d": 1,
      "name": "scrambled",
      "h": 0.1,
      "E": 129.35588628620016,
      "Q": 15.533126291998999,
      "e": 0.0005707661703995281,
      "q": 1.6653345369377348e-15,
      "work": 0.0003247259673262348,
      "edge": 3.093224108012783e-126,
      "maxI": 12.000000000000002,
      "maxBag": 42,
      "minChi": 0.0000024092532540098688,
      "bound": null,
      "finalI": 9.830590712158104,
      "finalRate": 1.5800806631882456,
      "finalApertureCharge": -0.0023189935672367143,
      "materialWork": 0.06278702749084836,
      "tail": [
        [
          5,
          11.886922912994535,
          1.3067407272422464,
          1.000272089349464,
          6.9
        ],
        [
          10,
          10.903554586495833,
          1.424592885629878,
          -0.03306283243404171,
          12
        ],
        [
          15,
          10.321145100815933,
          1.5049809047613358,
          -0.0032822705348813435,
          17
        ],
        [
          20,
          9.673523441788534,
          1.6057361503769814,
          -0.0030183746603857186,
          22.1
        ],
        [
          25,
          10.153100615282401,
          1.5298899203873362,
          -0.002559157811724718,
          27.1
        ],
        [
          30,
          10.09047698113032,
          1.5393847407854653,
          -0.002228086307943492,
          32.1
        ],
        [
          35,
          9.917110371626768,
          1.5662955951806146,
          -0.0022926274895581824,
          37.1
        ],
        [
          40,
          9.830590712158104,
          1.5800806631882456,
          -0.0023189935672367143,
          42
        ]
      ]
    },
    {
      "d": 1,
      "name": "scrambled",
      "h": 0.05,
      "E": 131.3042121891641,
      "Q": 15.533126291998999,
      "e": 0.00014605825375701986,
      "q": 2.886579864025407e-15,
      "work": 0.00007937282466280445,
      "edge": 1.0268874031812276e-250,
      "maxI": 12.062503591362978,
      "maxBag": 42.150000000000006,
      "minChi": 0.0000014348374262063146,
      "bound": null,
      "finalI": 11.17510458170104,
      "finalRate": 1.3899759217854777,
      "finalApertureCharge": -0.0011586092717844273,
      "materialWork": 0.07593918222013649,
      "tail": [
        [
          5,
          11.964029879784182,
          1.2983189149540322,
          1.0011787256174147,
          6.95
        ],
        [
          10,
          11.079102493399171,
          1.4020202720620654,
          0.0382305516332695,
          12.05
        ],
        [
          15,
          10.57868706715538,
          1.4683415998026965,
          -0.0031727845290793265,
          17.1
        ],
        [
          20,
          11.025664805256499,
          1.4088153926639952,
          -0.0030170390333740505,
          22.1
        ],
        [
          25,
          11.473174202297526,
          1.3538647647212123,
          -0.0018765120449566208,
          27.1
        ],
        [
          30,
          11.515554794785025,
          1.348882148433995,
          -0.0012593477353112466,
          32.15
        ],
        [
          35,
          11.38785764315068,
          1.364007768514875,
          -0.0012494015229835155,
          37.15
        ],
        [
          40,
          11.17510458170104,
          1.3899759217854777,
          -0.0011586092717844273,
          42.150000000000006
        ]
      ]
    },
    {
      "d": 1,
      "name": "frozen",
      "h": 0.1,
      "E": 24.705773665575112,
      "Q": 15.533126291998995,
      "e": 0.000011757261650813255,
      "q": 2.1094237467877974e-15,
      "work": 0,
      "edge": 3.733664245962746e-126,
      "maxI": 12.000000000000002,
      "maxBag": 0,
      "minChi": 1,
      "bound": null,
      "finalI": 10.270703752494281,
      "finalRate": 1.5123721476463308,
      "finalApertureCharge": 0.5372245789371952,
      "materialWork": 0,
      "tail": [
        [
          5,
          8.754225373470003,
          1.7743575963982718,
          0.9999316132057775,
          0
        ],
        [
          10,
          10.937519771894692,
          1.4201689794347407,
          0.9860672963953663,
          0
        ],
        [
          15,
          10.037219164324341,
          1.5475527671258742,
          0.9629645269411965,
          0
        ],
        [
          20,
          9.830382209595372,
          1.580114176724197,
          0.8886638806037538,
          0
        ],
        [
          25,
          10.769896512769957,
          1.4422725672044503,
          0.7806690631715875,
          0
        ],
        [
          30,
          9.639435938942713,
          1.6114144427524157,
          0.683369168064843,
          0
        ],
        [
          35,
          10.443162022785868,
          1.4873968495468475,
          0.6027368754136204,
          0
        ],
        [
          40,
          10.270703752494281,
          1.5123721476463308,
          0.5372245789371952,
          0
        ]
      ]
    },
    {
      "d": 1,
      "name": "frozen",
      "h": 0.05,
      "E": 24.70695705080598,
      "Q": 15.533126291998999,
      "e": 0.000002945867843218153,
      "q": 3.885780586188048e-15,
      "work": 0,
      "edge": 1.494525794556189e-250,
      "maxI": 12.000000000000007,
      "maxBag": 0,
      "minChi": 1,
      "bound": null,
      "finalI": 10.270876933073046,
      "finalRate": 1.5123466470502689,
      "finalApertureCharge": 0.5357000985762178,
      "materialWork": 0,
      "tail": [
        [
          5,
          8.75412706611968,
          1.7743775221307285,
          0.9998822636040334,
          0
        ],
        [
          10,
          10.937123973873769,
          1.4202203732081655,
          0.9858085303114672,
          0
        ],
        [
          15,
          10.037242425888959,
          1.5475491806329746,
          0.9625707613549703,
          0
        ],
        [
          20,
          9.82979404217344,
          1.580208723128494,
          0.8870862698085711,
          0
        ],
        [
          25,
          10.769833102146913,
          1.4422810590168316,
          0.7788349329769514,
          0
        ],
        [
          30,
          9.639234710827253,
          1.6114480825486535,
          0.6815861804316761,
          0
        ],
        [
          35,
          10.442583985003193,
          1.4874791827680216,
          0.6010774202412622,
          0
        ],
        [
          40,
          10.270876933073046,
          1.5123466470502689,
          0.5357000985762178,
          0
        ]
      ]
    },
    {
      "d": 3,
      "name": "golden",
      "h": 0.1,
      "E": 28.155859437917215,
      "Q": 15.533126291998991,
      "e": 0.00002352447113707079,
      "q": 2.55351295663786e-15,
      "work": 0.00009556158861157501,
      "edge": 4.002440745025409e-126,
      "maxI": 20.142220545572833,
      "maxBag": 2.5,
      "minChi": 0.06531048365318659,
      "bound": 9146.318595210603,
      "finalI": 16.79206062340344,
      "finalRate": 0.9250280022423314,
      "finalApertureCharge": 0.9039457441322145,
      "materialWork": 0.3750388661397521,
      "tail": [
        [
          5,
          18.430706984747978,
          0.8427851576639549,
          0.9995966515581147,
          2.2
        ],
        [
          10,
          12.305096192662678,
          1.26233278056462,
          0.9658739717381108,
          2
        ],
        [
          15,
          18.61556408445303,
          0.8344160951303982,
          0.9234966978566104,
          1.8
        ],
        [
          20,
          14.356655250490917,
          1.081946039727313,
          0.902282730038524,
          2.2
        ],
        [
          25,
          17.754962435335766,
          0.8748611183251551,
          0.9038067240725374,
          2.4000000000000004
        ],
        [
          30,
          15.356894450906346,
          1.011475747369107,
          0.9060128843176742,
          2.5
        ],
        [
          35,
          16.09914681433407,
          0.9648415826712547,
          0.904176280035479,
          2.2
        ],
        [
          40,
          16.79206062340344,
          0.9250280022423314,
          0.9039457441322145,
          1.9000000000000001
        ]
      ]
    },
    {
      "d": 3,
      "name": "golden",
      "h": 0.05,
      "E": 28.163752674853455,
      "Q": 15.533126291998993,
      "e": 0.000005914486974512023,
      "q": 3.9968028886505635e-15,
      "work": 0.00002387440309752195,
      "edge": 1.6517411744533715e-250,
      "maxI": 20.136027881043393,
      "maxBag": 2.5500000000000003,
      "minChi": 0.06249220190363569,
      "bound": 9153.956858149342,
      "finalI": 16.826402994696934,
      "finalRate": 0.923140037528784,
      "finalApertureCharge": 0.9036841341514582,
      "materialWork": 0.37473247828353917,
      "tail": [
        [
          5,
          18.42893384920702,
          0.8428662460399123,
          0.9992976490486289,
          2.2
        ],
        [
          10,
          12.3016132634578,
          1.2626901821194836,
          0.9655305302211699,
          2
        ],
        [
          15,
          18.59939632248878,
          0.8351414219405431,
          0.9228570066582563,
          1.8
        ],
        [
          20,
          14.372096257061038,
          1.0807836250308667,
          0.9018063911482693,
          2.25
        ],
        [
          25,
          17.721769673679823,
          0.876499727624189,
          0.9035419104620147,
          2.45
        ],
        [
          30,
          15.38865021514131,
          1.00938848273486,
          0.9058355213199891,
          2.5
        ],
        [
          35,
          16.058940026637867,
          0.9672572577164672,
          0.9039532362939992,
          2.25
        ],
        [
          40,
          16.826402994696934,
          0.923140037528784,
          0.9036841341514582,
          1.9500000000000002
        ]
      ]
    },
    {
      "d": 3,
      "name": "non-golden",
      "h": 0.1,
      "E": 25.629008921117613,
      "Q": 13.440000000000001,
      "e": 0.00003223288895337628,
      "q": 3.1086244689504383e-15,
      "work": 0.00010753560988886419,
      "edge": 4.002440744678112e-126,
      "maxI": 19.254938435816097,
      "maxBag": 2.2,
      "minChi": 0.08194532650608721,
      "bound": 6913.816053943567,
      "finalI": 13.08768844598393,
      "finalRate": 1.026919310882907,
      "finalApertureCharge": 0.9047031042678773,
      "materialWork": 0.3560454754355734,
      "tail": [
        [
          5,
          17.824246971290556,
          0.7540290493981463,
          0.9995966604180533,
          1.8
        ],
        [
          10,
          10.17020061149679,
          1.3215078554897832,
          0.964426941679362,
          1.3
        ],
        [
          15,
          13.413062490831903,
          1.0020083041577221,
          0.9272864183059664,
          0.9
        ],
        [
          20,
          17.71064286149357,
          0.7588657342993029,
          0.9020542115020966,
          1.2000000000000002
        ],
        [
          25,
          9.66655634715887,
          1.3903606948869862,
          0.9019672476747996,
          2
        ],
        [
          30,
          18.66695869071304,
          0.7199887363915656,
          0.9063195634550651,
          2
        ],
        [
          35,
          11.934139592644412,
          1.1261808943716176,
          0.9059528139237296,
          2.1
        ],
        [
          40,
          13.08768844598393,
          1.026919310882907,
          0.9047031042678773,
          1.7000000000000002
        ]
      ]
    },
    {
      "d": 3,
      "name": "non-golden",
      "h": 0.05,
      "E": 25.63690215805386,
      "Q": 13.44,
      "e": 0.000008102216326077993,
      "q": 5.10702591327572e-15,
      "work": 0.000026865300320517154,
      "edge": 1.6517411744533048e-250,
      "maxI": 19.24845744433144,
      "maxBag": 2.25,
      "minChi": 0.07824499393034667,
      "bound": 6920.1498290534355,
      "finalI": 13.026169197920053,
      "finalRate": 1.0317691867648993,
      "finalApertureCharge": 0.9044445332670825,
      "materialWork": 0.3558706537178641,
      "tail": [
        [
          5,
          17.82067307515191,
          0.7541802682380128,
          0.9992976514912763,
          1.8
        ],
        [
          10,
          10.174071676048413,
          1.3210050437958063,
          0.9640633131227737,
          1.35
        ],
        [
          15,
          13.385925134928286,
          1.0040396808234509,
          0.9266250108131174,
          0.9
        ],
        [
          20,
          17.723495646586027,
          0.7583154174548453,
          0.9014622646667787,
          1.25
        ],
        [
          25,
          9.66670732634891,
          1.3903389795785042,
          0.9016074775035853,
          2.0500000000000003
        ],
        [
          30,
          18.633875703509332,
          0.7212670200149949,
          0.9061220318050077,
          2.0500000000000003
        ],
        [
          35,
          11.984561080433298,
          1.1214428221274535,
          0.9057563683573672,
          2.1
        ],
        [
          40,
          13.026169197920053,
          1.0317691867648993,
          0.9044445332670825,
          1.75
        ]
      ]
    },
    {
      "d": 3,
      "name": "scrambled",
      "h": 0.1,
      "E": 120.87973509957263,
      "Q": 15.533126291998991,
      "e": 0.0005720893893905732,
      "q": 3.219646771412954e-15,
      "work": 0.00002306472837850403,
      "edge": 3.317253088826863e-126,
      "maxI": 12,
      "maxBag": 1,
      "minChi": 0.0409612981445886,
      "bound": 716277.6772897969,
      "finalI": 8.123258738254973,
      "finalRate": 1.9121791872575236,
      "finalApertureCharge": 0.04967910940932853,
      "materialWork": 0.07553369136506315,
      "tail": [
        [
          5,
          8.35426456799679,
          1.859305049004879,
          1.0014650051531966,
          0
        ],
        [
          10,
          8.319866874433712,
          1.866992167835165,
          0.2098942054492576,
          0
        ],
        [
          15,
          8.203132704180721,
          1.8935602838757586,
          0.17568798392418122,
          0
        ],
        [
          20,
          8.060231158224374,
          1.9271316153444942,
          0.13942495684990616,
          0
        ],
        [
          25,
          7.9531526149787295,
          1.9530778603121894,
          0.10521661275581747,
          0
        ],
        [
          30,
          7.995046958607767,
          1.9428436596329697,
          0.08026844832409213,
          0
        ],
        [
          35,
          8.124901001224593,
          1.9117926839548929,
          0.06252064040056969,
          0
        ],
        [
          40,
          8.123258738254973,
          1.9121791872575236,
          0.04967910940932853,
          0
        ]
      ]
    },
    {
      "d": 3,
      "name": "scrambled",
      "h": 0.05,
      "E": 122.75419690594373,
      "Q": 15.533126291998993,
      "e": 0.00014638561295210462,
      "q": 1.7763568394002505e-15,
      "work": 0.000005720590985988882,
      "edge": 1.1410588885315238e-250,
      "maxI": 12.000000000000009,
      "maxBag": 1.05,
      "minChi": 0.018567106664030497,
      "bound": 750105.0132898147,
      "finalI": 8.12492826368002,
      "finalRate": 1.9117862691089873,
      "finalApertureCharge": 0.048734215717083265,
      "materialWork": 0.07958703321389461,
      "tail": [
        [
          5,
          8.338218797067649,
          1.8628830293421441,
          1.0065929891987386,
          0
        ],
        [
          10,
          8.301907162468178,
          1.8710310761149216,
          0.28742178746356084,
          0
        ],
        [
          15,
          8.186785569140177,
          1.8973412899136655,
          0.1747415511882812,
          0
        ],
        [
          20,
          8.047852153874269,
          1.9300958808644728,
          0.1381693361373299,
          0
        ],
        [
          25,
          7.951669658207929,
          1.9534421020578092,
          0.10386116281015872,
          0
        ],
        [
          30,
          8.005665866576894,
          1.9402666250222522,
          0.07904030154740853,
          0
        ],
        [
          35,
          8.135502111556239,
          1.9093014885872437,
          0.06143458877985592,
          0
        ],
        [
          40,
          8.12492826368002,
          1.9117862691089873,
          0.048734215717083265,
          0
        ]
      ]
    },
    {
      "d": 3,
      "name": "frozen",
      "h": 0.1,
      "E": 28.155859437917215,
      "Q": 15.533126291998991,
      "e": 0.000023394329909942613,
      "q": 1.6653345369377348e-15,
      "work": 0,
      "edge": 4.002440632120186e-126,
      "maxI": 11.999999999999998,
      "maxBag": 0,
      "minChi": 1,
      "bound": 9146.318595210603,
      "finalI": 9.480747741813097,
      "finalRate": 1.6383862027562446,
      "finalApertureCharge": 0.05815338269354215,
      "materialWork": 0,
      "tail": [
        [
          5,
          9.143900325258343,
          1.6987418650104469,
          0.9995970626062806,
          0
        ],
        [
          10,
          9.708660205031068,
          1.5999248056853057,
          0.9288447083625919,
          0
        ],
        [
          15,
          9.366096820332395,
          1.6584417810286671,
          0.7460068810402972,
          0
        ],
        [
          20,
          9.595585503249435,
          1.6187783733195713,
          0.40294619564510487,
          0
        ],
        [
          25,
          9.489001626351826,
          1.6369610738459648,
          0.22316584820270127,
          0
        ],
        [
          30,
          9.496084093832593,
          1.6357401786371364,
          0.13364641352236306,
          0
        ],
        [
          35,
          9.54739678225644,
          1.6269488580245088,
          0.08583817823715138,
          0
        ],
        [
          40,
          9.480747741813097,
          1.6383862027562446,
          0.05815338269354215,
          0
        ]
      ]
    },
    {
      "d": 3,
      "name": "frozen",
      "h": 0.05,
      "E": 28.163752674853455,
      "Q": 15.533126291998993,
      "e": 0.000005882079921248895,
      "q": 2.4424906541753444e-15,
      "work": 0,
      "edge": 1.6517411743731188e-250,
      "maxI": 12.000000000000007,
      "maxBag": 0,
      "minChi": 1,
      "bound": 9153.956858149342,
      "finalI": 9.48015546942952,
      "finalRate": 1.6384885608773354,
      "finalApertureCharge": 0.05761073506291216,
      "materialWork": 0,
      "tail": [
        [
          5,
          9.143089898472175,
          1.6988924383861301,
          0.9992978305722288,
          0
        ],
        [
          10,
          9.70820178293392,
          1.6000003542679497,
          0.9275871827277916,
          0
        ],
        [
          15,
          9.365474195292734,
          1.6585520357107226,
          0.740647678765154,
          0
        ],
        [
          20,
          9.594974116194422,
          1.6188815210853102,
          0.39921897582449406,
          0
        ],
        [
          25,
          9.488448308529938,
          1.637056533051355,
          0.22107442695571752,
          0
        ],
        [
          30,
          9.495452293948725,
          1.6358490160492891,
          0.1323971126085947,
          0
        ],
        [
          35,
          9.546825945203997,
          1.627046138806198,
          0.08503613485474823,
          0
        ],
        [
          40,
          9.48015546942952,
          1.6384885608773354,
          0.05761073506291216,
          0
        ]
      ]
    }
  ],
  "refinements": [
    {
      "d": 1,
      "name": "golden",
      "charge": 0.0324106171861267,
      "Irelative": 0.005417527506336173
    },
    {
      "d": 1,
      "name": "non-golden",
      "charge": 0.029997653934151602,
      "Irelative": 0.027744143007612188
    },
    {
      "d": 1,
      "name": "scrambled",
      "charge": 0.001160384295452287,
      "Irelative": 0.12031331427041358
    },
    {
      "d": 1,
      "name": "frozen",
      "charge": 0.0015244803609774094,
      "Irelative": 0.000016861323516303983
    },
    {
      "d": 3,
      "name": "golden",
      "charge": 0.0002616099807563055,
      "Irelative": 0.002040981147564236
    },
    {
      "d": 3,
      "name": "non-golden",
      "charge": 0.0002585710007947384,
      "Irelative": 0.004722742897712351
    },
    {
      "d": 3,
      "name": "scrambled",
      "charge": 0.0009448936922452633,
      "Irelative": 0.00020548186653046585
    },
    {
      "d": 3,
      "name": "frozen",
      "charge": 0.0005426476306299929,
      "Irelative": 0.0000624749652564649
    }
  ],
  "trial": [
    {
      "d": 1,
      "R": 1,
      "I": 12,
      "Q": 12,
      "rate": 1,
      "material": 1,
      "field": 24,
      "E": 25
    },
    {
      "d": 1,
      "R": 2,
      "I": 24,
      "Q": 12,
      "rate": 0.5,
      "material": 0.5,
      "field": 12,
      "E": 12.5
    },
    {
      "d": 1,
      "R": 4,
      "I": 48,
      "Q": 12,
      "rate": 0.25,
      "material": 0.25,
      "field": 6,
      "E": 6.25
    },
    {
      "d": 1,
      "R": 8,
      "I": 96,
      "Q": 12,
      "rate": 0.125,
      "material": 0.125,
      "field": 3,
      "E": 3.125
    },
    {
      "d": 1,
      "R": 16,
      "I": 192,
      "Q": 12,
      "rate": 0.0625,
      "material": 0.0625,
      "field": 1.5,
      "E": 1.5625
    },
    {
      "d": 1,
      "R": 32,
      "I": 384,
      "Q": 12,
      "rate": 0.03125,
      "material": 0.03125,
      "field": 0.75,
      "E": 0.78125
    },
    {
      "d": 1,
      "R": 64,
      "I": 768,
      "Q": 12,
      "rate": 0.015625,
      "material": 0.015625,
      "field": 0.375,
      "E": 0.390625
    },
    {
      "d": 2,
      "R": 1,
      "I": 12,
      "Q": 12,
      "rate": 1,
      "material": 4.532360141827194,
      "field": 42,
      "E": 46.5323601418272
    },
    {
      "d": 2,
      "R": 2,
      "I": 24,
      "Q": 12,
      "rate": 0.5,
      "material": 4.532360141827194,
      "field": 21,
      "E": 25.532360141827194
    },
    {
      "d": 2,
      "R": 4,
      "I": 48,
      "Q": 12,
      "rate": 0.25,
      "material": 4.532360141827194,
      "field": 10.5,
      "E": 15.032360141827194
    },
    {
      "d": 2,
      "R": 8,
      "I": 96,
      "Q": 12,
      "rate": 0.125,
      "material": 4.532360141827194,
      "field": 5.25,
      "E": 9.782360141827194
    },
    {
      "d": 2,
      "R": 16,
      "I": 192,
      "Q": 12,
      "rate": 0.0625,
      "material": 4.532360141827194,
      "field": 2.625,
      "E": 7.157360141827194
    },
    {
      "d": 2,
      "R": 32,
      "I": 384,
      "Q": 12,
      "rate": 0.03125,
      "material": 4.532360141827194,
      "field": 1.3125,
      "E": 5.844860141827194
    },
    {
      "d": 2,
      "R": 64,
      "I": 768,
      "Q": 12,
      "rate": 0.015625,
      "material": 4.532360141827194,
      "field": 0.65625,
      "E": 5.188610141827194
    },
    {
      "d": 3,
      "R": 1,
      "I": 12,
      "Q": 12,
      "rate": 1,
      "material": 12.566370614359172,
      "field": 66,
      "E": 78.56637061435917
    },
    {
      "d": 3,
      "R": 2,
      "I": 24,
      "Q": 12,
      "rate": 0.5,
      "material": 25.132741228718345,
      "field": 33,
      "E": 58.132741228718345
    },
    {
      "d": 3,
      "R": 4,
      "I": 48,
      "Q": 12,
      "rate": 0.25,
      "material": 50.26548245743669,
      "field": 16.5,
      "E": 66.76548245743669
    },
    {
      "d": 3,
      "R": 8,
      "I": 96,
      "Q": 12,
      "rate": 0.125,
      "material": 100.53096491487338,
      "field": 8.25,
      "E": 108.78096491487338
    },
    {
      "d": 3,
      "R": 16,
      "I": 192,
      "Q": 12,
      "rate": 0.0625,
      "material": 201.06192982974676,
      "field": 4.125,
      "E": 205.18692982974676
    },
    {
      "d": 3,
      "R": 32,
      "I": 384,
      "Q": 12,
      "rate": 0.03125,
      "material": 402.1238596594935,
      "field": 2.0625,
      "E": 404.1863596594935
    },
    {
      "d": 3,
      "R": 64,
      "I": 768,
      "Q": 12,
      "rate": 0.015625,
      "material": 804.247719318987,
      "field": 1.03125,
      "E": 805.278969318987
    }
  ],
  "phase": 4.59954477405055
}
~~~

RESUME HERE / manager handoff: gapless material does not evade the charge-clock obstruction in ordinary 3D because gradient capacity is enough even for nonradial time-dependent fields. Lower-dimensional release remains physically different but cannot be imported into 3D. Next concrete step: determine whether a *neutral* receiver can maintain a logarithmic beat without relying on global charged carrier softening, e.g. two different conserved populations in the same material, with observable gauge-invariant difference and reciprocal material work. Avoid another parameter sweep or claiming a universal impossibility. Independent audit and laboratory validation outstanding. Previous work, gates, workflows and schedules unchanged.
