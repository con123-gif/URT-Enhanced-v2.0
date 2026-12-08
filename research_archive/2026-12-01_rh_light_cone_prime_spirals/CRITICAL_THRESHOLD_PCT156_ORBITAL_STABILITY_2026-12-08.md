# PCT156 — energy–momentum orbital stability of reciprocal traveling probe
2026-12-08. Manager handoff, threshold moving-port lane; P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic result and local numerical check. PCT155 e138f6d4730db59af8897674db8fe07912ea5ffb derived existence of arbitrary subsonic dressed traveling solutions but explicitly left stability open. PCT154 externally driven lattice aliases are not the same model. Read AGENTS, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD head/tail M158, unrelated CI 48016234294 PASS. Full historical archive/registry not inspected; no literature novelty claimed. No protected files, board, gates or schedules changed.

Hypothesis: a dressed autonomous probe may possess an intrinsic instability even below sound speed. Test by deriving exact nonlinear stability, not a spectral fit. Uniform periodic string and translation-invariant Fourier Galerkin generalizations. Density normalized to one; units of length L and time L/c_ref can be restored; v has units speed, K_j speed squared, q displacement, p velocity, g length, h inverse length. Fourier coordinates in orthonormal real basis. H = M V²/2 + sum_j [|p_j|² + K_j|q_x,j-g h_j(X)|²]/2. K_j>0 (constant K is local string, mode-varying K is a nonlocal translation-invariant elastic operator). Mean displacement and mean velocity omitted; conserved constant mode is irrelevant. Continuous translation X→X+a, q(x)→q(x-a) gives P=M V - sum_j p_j·q_x,j by Noether; both H and P are conserved for reciprocal force, unlike a prescribed moving boundary. For target v, complete squares exactly:
H-vP = C(v) + M(V-v)²/2 + sum_j [|p_j+v q_x,j|²+(K_j-v²)|q_x,j-g K_j h_j(X)/(K_j-v²)|²]/2,
C(v)=-Mv²/2 - sum_j g² K_j v² |h_j|²/[2(K_j-v²)] independent of X because each cosine/sine pair rotates. Thus when |v|<min_j sqrt(K_j), D=H-vP-C(v) is conserved, nonnegative, vanishes precisely on the translating profile (modulo position and constant displacement). This is nonlinear orbital Lyapunov stability in velocity and energy norm, not just linear stability: |V-v|≤sqrt(2D/M), and the field deviations are bounded by the remaining squares and positive coercivity. For uniform continuum K, Parseval gives the same inequality for finite-energy periodic solutions, conditional on existence/conservation; not a global continuum well-posedness theorem. Finite Galerkin smooth Hamiltonian positive H bounds momenta and nonzero modes, hence global existence. Equality at sound speed cannot be inferred by continuity: the square degenerates and a nonzero resonant h coefficient prevents a finite dressed solution. For v above the minimum phase speed, loss of coercivity alone does not prove instability. No RH inputs, prime labels, half exponent, or zeta amplitudes.

Falsifiable bench prediction: independently calibrate mass, sound speed and strain coupling, initialize a co-moving subsonic field, add disturbances with known D determined by independent energy and momentum measurements; the speed deviation cannot exceed the square-root bound under the ideal reciprocal translation-invariant model. For a uniform string the energy of the exact dressed state is E(v)=Mv²/2+g²||h||²(v²K²+Kv⁴)/(2(K-v²)²), diverging as the sound speed is approached for fixed nonzero coupling. A finite available energy therefore imposes a material/preparation-dependent maximum dressed speed, not a universal numerical fraction. This divergence concerns steady dressed states, not a proof of a universal barrier for arbitrary transient motion. Nonreciprocal comparison freezes probe acceleration (externally imposed motion); field dynamics remain driven, P and H of the probe+field need not conserve. Uniform, mode-dependent generic power-law and random positive stiffness controls, random and power-law momentum perturbations at matched perturbation norm, no arithmetic inputs. Mode-dependent materials are nonlocal controls, not literal spatially disordered local strings. The perturbation includes a fixed +.015 velocity shift; D is matched by construction in these preparations, not tuned to a desired outcome. Dressed positive controls deliberately prepare exact orbit. Reference time and material scales investigator-selected. Finite modes, one PRNG stream, duration 32, two Verlet steps, no continuum convergence in this run, no independent solver, lab or CI. Standard energy–momentum method, not a new fundamental physical law. No arithmetic spectrum established. Numerical identity check is algebraically dependent on same Hamiltonian; not independent verification of physical model. Manager can independently audit completion-of-squares and Noether sign. Next: introduce translation-breaking weak spatial modulation with matched energy and measure loss of conserved momentum, radiation and boundedness versus this reference, distinguish physical instability from loss of a sufficient criterion.

Executed JavaScript certificate in sandbox (54 reciprocal runs plus driven control); replay with Node by copying the following block:
```js
function certificate(){
 const L=32,M=2,g=.4,s=.65,N=24,T=32,ks=Array.from({length:N},(_,i)=>2*Math.PI*(i+1)/L),amp=ks.map(k=>Math.sqrt(2/L)*Math.exp(-s*s*k*k/2));
 let seed=156;function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;}
 const materials={uniform:ks.map(()=>1),power:ks.map((k,i)=>.8+.6*((i+1)/N)**1.5),random:ks.map(()=>.7+.6*rnd())};
 function run(K,v,kind,dt,reciprocal=true){
 const qc=new Float64Array(N),qs=new Float64Array(N),pc=new Float64Array(N),ps=new Float64Array(N),fc=new Float64Array(N),fs=new Float64Array(N);
 let X=0,V=v,F=0,Delta=0;
 for(let i=0;i<N;i++){const k=ks[i],d=K[i]-v*v;qs[i]=g*K[i]*amp[i]/(k*d);pc[i]=-v*k*qs[i];}
 function invariants(){
 let H=M*V*V/2,P=M*V,D=M*(V-v)**2/2;
 for(let i=0;i<N;i++){let k=ks[i],C=K[i],d=C-v*v,hc=amp[i]*Math.cos(k*X),hs=amp[i]*Math.sin(k*X),xc=k*qs[i],xs=-k*qc[i],rc=xc-g*hc,rs=xs-g*hs;
 H+=(pc[i]**2+ps[i]**2+C*(rc*rc+rs*rs))/2;
 P-=pc[i]*xc+ps[i]*xs;
 D+=((pc[i]+v*xc)**2+(ps[i]+v*xs)**2+d*((xc-g*C*hc/d)**2+(xs-g*C*hs/d)**2))/2;
 }return [H,P,D];}
 if(kind!=="dressed"){
 let a=ks.map((k,i)=>(2*rnd()-1)*(kind==="power"?1/(i+1):1));
 let b=ks.map((k,i)=>(2*rnd()-1)*(kind==="power"?1/(i+1):1));
 let norm=Math.sqrt(a.reduce((z,x,i)=>z+x*x+b[i]*b[i],0));
 for(let i=0;i<N;i++){pc[i]+=.08*a[i]/norm;ps[i]+=.08*b[i]/norm;}
 V+=.015;
 }
 function force(){F=0;for(let i=0;i<N;i++){let k=ks[i],C=K[i],hc=amp[i]*Math.cos(k*X),hs=amp[i]*Math.sin(k*X),rc=k*qs[i]-g*hc,rs=-k*qc[i]-g*hs;fc[i]=C*k*rs;fs[i]=-C*k*rc;F+=g*C*k*(-rc*hs+rs*hc);}if(!reciprocal)F=0;}
 let [H0,P0,D0]=invariants(),maxH=0,maxP=0,maxD=0,maxV=0,maxQ=0,maxIdentity=0; force();
 let n=Math.round(T/dt);
 for(let j=0;j<n;j++){
 V+=dt*F/(2*M); X+=dt*V;
 for(let i=0;i<N;i++){pc[i]+=dt*fc[i]/2;ps[i]+=dt*fs[i]/2;qc[i]+=dt*pc[i];qs[i]+=dt*ps[i];}
 force(); V+=dt*F/(2*M);
 for(let i=0;i<N;i++){pc[i]+=dt*fc[i]/2;ps[i]+=dt*fs[i]/2;}
 let [H,P,D]=invariants();
 maxH=Math.max(maxH,Math.abs(H-H0));maxP=Math.max(maxP,Math.abs(P-P0));maxD=Math.max(maxD,Math.abs(D-D0));maxV=Math.max(maxV,Math.abs(V-v));maxIdentity=Math.max(maxIdentity,Math.abs(D-D0-(H-H0)+v*(P-P0)));
 }
 return {v,kind,dt,reciprocal,H0,P0,D0,maxH,maxP,maxD,maxV,maxIdentity,bound:Math.sqrt(2*Math.max(0,D0)/M)};
 }
 const out=[];
 for(const [material,K] of Object.entries(materials)){
 let c=Math.sqrt(Math.min(...K));for(const ratio of [.3,.7,.95])for(const kind of ["dressed","random","power"]){const saved=seed;let a=run(K,c*ratio,kind,.01);seed=saved;let b=run(K,c*ratio,kind,.005);out.push({material,c,ratio,coarse:a,fine:b});}
 }
 const driven=run(materials.uniform,.7,"random",.005,false);
 const energies=[.3,.7,.9,.95,.98,.99].map(v=>({v,E: M*v*v/2+amp.reduce((z,a,i)=>z+g*g*a*a*(v*v+v**4)/(2*(1-v*v)**2),0)}));
 let check=(b,m)=>{if(!b)throw Error(m)};
 let f=out.map(x=>x.fine);check(f.every(x=>x.maxIdentity<1e-10),"square identity");check(f.every(x=>x.maxV<=Math.sqrt(2*(x.D0+x.maxD)/M)+1e-10),"coercive bound");check(f.every(x=>x.maxH/Math.max(1,x.H0)<.0001),"energy error");check(f.every(x=>x.maxP/Math.max(1,Math.abs(x.P0))<.0001),"momentum error");
 return {configurationCount:out.length*2+1,materials,energies,driven,summary:{maxRelativeH:Math.max(...f.map(x=>x.maxH/Math.max(1,x.H0))),maxRelativeP:Math.max(...f.map(x=>x.maxP/Math.max(1,Math.abs(x.P0)))),maxSquareResidual:Math.max(...f.map(x=>x.maxIdentity)),maxPerturbedBoundFraction:Math.max(...f.filter(x=>x.kind!=="dressed").map(x=>x.maxV/x.bound)),maxDressedDeviation:Math.max(...f.filter(x=>x.kind==="dressed").map(x=>x.maxV)),maxCoarseDressedDeviation:Math.max(...out.filter(x=>x.coarse.kind==="dressed").map(x=>x.coarse.maxV))},out};
}
console.log(JSON.stringify(certificate(),null,2));
```

Complete output:
```json
{
  "configurationCount": 55,
  "materials": {
    "uniform": [
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1
    ],
    "power": [
      0.8051031036307983,
      0.8144337567297407,
      0.8265165042944955,
      0.8408248290463863,
      0.8570544330734549,
      0.875,
      0.8945108018517813,
      0.9154700538379252,
      0.9377837980315538,
      0.9613743060919757,
      0.9861758801062408,
      1.0121320343559643,
      1.0391935234630458,
      1.0673169155390907,
      1.0964635306407855,
      1.1265986323710904,
      1.1576907999003236,
      1.1897114317029973,
      1.2226343474762393,
      1.2564354645876386,
      1.2910925320140798,
      1.326584909265986,
      1.3628933809642225,
      1.4
    ],
    "random": [
      0.8779156908858567,
      0.9570125644095242,
      1.0804145469795912,
      0.9654519878327845,
      0.911688149580732,
      0.8588216516189277,
      1.0513017793651669,
      1.0359385883435606,
      1.2204033490736037,
      1.026257523987442,
      1.0467559810262173,
      1.040958448126912,
      0.7025092320982367,
      0.9211991011165082,
      1.0754267395939676,
      0.8353634329512715,
      1.0598739989567547,
      1.109754275996238,
      1.2778934217523783,
      1.2894831612706183,
      0.9006547598633915,
      0.9058023954741656,
      1.2739674193318933,
      0.9603042034432292
    ]
  },
  "energies": [
    {
      "v": 0.3,
      "E": 0.09381679353808768
    },
    {
      "v": 0.7,
      "E": 0.5804387272347179
    },
    {
      "v": 0.9,
      "E": 2.1184852680786004
    },
    {
      "v": 0.95,
      "E": 6.721858199260658
    },
    {
      "v": 0.98,
      "E": 39.64329054691805
    },
    {
      "v": 0.99,
      "E": 158.8734378188912
    }
  ],
  "driven": {
    "v": 0.7,
    "kind": "random",
    "dt": 0.005,
    "reciprocal": false,
    "H0": 0.6022096983904907,
    "P0": 1.5996289084290871,
    "D0": 0.0034249999999999997,
    "maxH": 0.02672322735561461,
    "maxP": 0.03737517867275231,
    "maxD": 0.0005606022846881167,
    "maxV": 0.015000000000000013,
    "maxIdentity": 1.457167719820518e-15,
    "bound": 0.058523499553598125
  },
  "summary": {
    "maxRelativeH": 1.7476646807512708e-7,
    "maxRelativeP": 1.3906695954135184e-14,
    "maxSquareResidual": 1.4514778268193142e-14,
    "maxPerturbedBoundFraction": 0.39328174684299166,
    "maxDressedDeviation": 0.000006239850367406596,
    "maxCoarseDressedDeviation": 0.00002496032658727554
  },
  "out": [
    {
      "material": "uniform",
      "c": 1,
      "ratio": 0.3,
      "coarse": {
        "v": 0.3,
        "kind": "dressed",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.09381679353808768,
        "P0": 0.6233443029852457,
        "D0": 4.1375967045836516e-34,
        "maxH": 1.0065559497007825e-13,
        "maxP": 2.220446049250313e-15,
        "maxD": 1.002773639264698e-13,
        "maxV": 3.203333875934078e-8,
        "maxIdentity": 2.3942676178211677e-16,
        "bound": 2.0341083315752018e-17
      },
      "fine": {
        "v": 0.3,
        "kind": "dressed",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.09381679353808768,
        "P0": 0.6233443029852457,
        "D0": 4.1375967045836516e-34,
        "maxH": 6.314393452555578e-15,
        "maxP": 9.2148511043888e-15,
        "maxD": 6.267339306652925e-15,
        "maxV": 8.008405272263985e-9,
        "maxIdentity": 2.1486512044053658e-16,
        "bound": 2.0341083315752018e-17
      }
    },
    {
      "material": "uniform",
      "c": 1,
      "ratio": 0.3,
      "coarse": {
        "v": 0.3,
        "kind": "random",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.10702013340939812,
        "P0": 0.6559387692229474,
        "D0": 0.0034250000000000014,
        "maxH": 6.434843056041251e-7,
        "maxP": 2.9976021664879227e-15,
        "maxD": 6.434843061921963e-7,
        "maxV": 0.017812475937701022,
        "maxIdentity": 2.131107790237507e-16,
        "bound": 0.05852349955359814
      },
      "fine": {
        "v": 0.3,
        "kind": "random",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.10702013340939812,
        "P0": 0.6559387692229474,
        "D0": 0.0034250000000000014,
        "maxH": 1.6092112847809759e-7,
        "maxP": 4.884981308350689e-15,
        "maxD": 1.6092112937061281e-7,
        "maxV": 0.017812451132152518,
        "maxIdentity": 2.216109240560371e-16,
        "bound": 0.05852349955359814
      }
    },
    {
      "material": "uniform",
      "c": 1,
      "ratio": 0.3,
      "coarse": {
        "v": 0.3,
        "kind": "power",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.10841418171323143,
        "P0": 0.6605855969023918,
        "D0": 0.003425000000000002,
        "maxH": 3.519382230088297e-8,
        "maxP": 6.439293542825908e-15,
        "maxD": 3.519382390810427e-8,
        "maxV": 0.023016232160416816,
        "maxIdentity": 2.4433580159133327e-16,
        "bound": 0.05852349955359814
      },
      "fine": {
        "v": 0.3,
        "kind": "power",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.10841418171323143,
        "P0": 0.6605855969023918,
        "D0": 0.003425000000000002,
        "maxH": 8.785851379755627e-9,
        "maxP": 5.995204332975845e-15,
        "maxD": 8.7858498388875e-9,
        "maxV": 0.02301622413580412,
        "maxIdentity": 2.845813862339952e-16,
        "bound": 0.05852349955359814
      }
    },
    {
      "material": "uniform",
      "c": 1,
      "ratio": 0.7,
      "coarse": {
        "v": 0.7,
        "kind": "dressed",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.5804387272347179,
        "P0": 1.5734203782065534,
        "D0": 9.784746797572373e-34,
        "maxH": 5.7189031288373826e-11,
        "maxP": 6.217248937900877e-15,
        "maxD": 5.718739414365105e-11,
        "maxV": 0.000002041454029599876,
        "maxIdentity": 1.5761972605354791e-15,
        "bound": 3.128057991401754e-17
      },
      "fine": {
        "v": 0.7,
        "kind": "dressed",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.5804387272347179,
        "P0": 1.5734203782065534,
        "D0": 9.784746797572373e-34,
        "maxH": 3.573807916268379e-12,
        "maxP": 1.7763568394002505e-14,
        "maxD": 3.574408992306983e-12,
        "maxV": 5.10390404162564e-7,
        "maxIdentity": 1.3868846206047227e-15,
        "bound": 3.128057991401754e-17
      }
    },
    {
      "material": "uniform",
      "c": 1,
      "ratio": 0.7,
      "coarse": {
        "v": 0.7,
        "kind": "random",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.602412421249246,
        "P0": 1.5999185125130226,
        "D0": 0.0034250000000000005,
        "maxH": 5.120233929067908e-7,
        "maxP": 1.0880185641326534e-14,
        "maxD": 5.120233988768416e-7,
        "maxV": 0.014999927551970993,
        "maxIdentity": 9.647664611645014e-16,
        "bound": 0.05852349955359813
      },
      "fine": {
        "v": 0.7,
        "kind": "random",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.602412421249246,
        "P0": 1.5999185125130226,
        "D0": 0.0034250000000000005,
        "maxH": 1.2801026161302076e-7,
        "maxP": 1.7319479184152442e-14,
        "maxD": 1.2801026711469626e-7,
        "maxV": 0.01499998220411547,
        "maxIdentity": 1.0398799876742975e-15,
        "bound": 0.05852349955359813
      }
    },
    {
      "material": "uniform",
      "c": 1,
      "ratio": 0.7,
      "coarse": {
        "v": 0.7,
        "kind": "power",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.593565608782955,
        "P0": 1.5872802089897502,
        "D0": 0.003425,
        "maxH": 1.0848787346251498e-7,
        "maxP": 7.327471962526033e-15,
        "maxD": 1.084878714628125e-7,
        "maxV": 0.014999887622121566,
        "maxIdentity": 1.2254086634300165e-15,
        "bound": 0.058523499553598125
      },
      "fine": {
        "v": 0.7,
        "kind": "power",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.593565608782955,
        "P0": 1.5872802089897502,
        "D0": 0.003425,
        "maxH": 2.7098352561871764e-8,
        "maxP": 1.3100631690576847e-14,
        "maxD": 2.7098358181942145e-8,
        "maxV": 0.014999971934943512,
        "maxIdentity": 1.3133591436620405e-15,
        "bound": 0.058523499553598125
      }
    },
    {
      "material": "uniform",
      "c": 1,
      "ratio": 0.95,
      "coarse": {
        "v": 0.95,
        "kind": "dressed",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 6.721858199260659,
        "P0": 8.339569208670756,
        "D0": 3.066428041634131e-32,
        "maxH": 1.7115131534239936e-8,
        "maxP": 1.7763568394002505e-14,
        "maxD": 1.7115129342509796e-8,
        "maxV": 0.00002496032658727554,
        "maxIdentity": 1.3666491981506911e-14,
        "bound": 1.751121937968379e-16
      },
      "fine": {
        "v": 0.95,
        "kind": "dressed",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 6.721858199260659,
        "P0": 8.339569208670756,
        "D0": 3.066428041634131e-32,
        "maxH": 1.0700755836978715e-9,
        "maxP": 1.9539925233402755e-14,
        "maxD": 1.0700783315798576e-9,
        "maxV": 0.000006239850367406596,
        "maxIdentity": 1.3359135498485938e-14,
        "bound": 1.751121937968379e-16
      }
    },
    {
      "material": "uniform",
      "c": 1,
      "ratio": 0.95,
      "coarse": {
        "v": 0.95,
        "kind": "random",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 6.741275874047172,
        "P0": 8.356403603182875,
        "D0": 0.0034249999999999992,
        "maxH": 0.0000027823975239371634,
        "maxP": 1.9539925233402755e-14,
        "maxD": 0.0000027823975198952577,
        "maxV": 0.01499985053203412,
        "maxIdentity": 1.5192534730257278e-14,
        "bound": 0.05852349955359812
      },
      "fine": {
        "v": 0.95,
        "kind": "random",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 6.741275874047172,
        "P0": 8.356403603182875,
        "D0": 0.0034249999999999992,
        "maxH": 6.93212303559676e-7,
        "maxP": 2.4868995751603507e-14,
        "maxD": 6.932123133374449e-7,
        "maxV": 0.014999962370464082,
        "maxIdentity": 1.4514778268193142e-14,
        "bound": 0.05852349955359812
      }
    },
    {
      "material": "uniform",
      "c": 1,
      "ratio": 0.95,
      "coarse": {
        "v": 0.95,
        "kind": "power",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 6.664873401068504,
        "P0": 8.275979947415863,
        "D0": 0.003424999999999998,
        "maxH": 0.0000017317486529222492,
        "maxP": 1.5987211554602254e-14,
        "maxD": 0.0000017317486521849917,
        "maxV": 0.015418897348339788,
        "maxIdentity": 8.196655160164211e-15,
        "bound": 0.058523499553598105
      },
      "fine": {
        "v": 0.95,
        "kind": "power",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 6.664873401068504,
        "P0": 8.275979947415863,
        "D0": 0.003424999999999998,
        "maxH": 4.338455736885294e-7,
        "maxP": 1.7763568394002505e-14,
        "maxD": 4.3384556919386086e-7,
        "maxV": 0.015420509510103986,
        "maxIdentity": 8.987515592862038e-15,
        "bound": 0.058523499553598105
      }
    },
    {
      "material": "power",
      "c": 0.8972753778137447,
      "ratio": 0.3,
      "coarse": {
        "v": 0.2691826133441234,
        "kind": "dressed",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.07548038488565056,
        "P0": 0.5590619224495214,
        "D0": 2.088328707902303e-34,
        "maxH": 4.9710235927591384e-14,
        "maxP": 7.327471962526033e-15,
        "maxD": 4.994287383730547e-14,
        "maxV": 2.1290460561207425e-8,
        "maxIdentity": 1.6621491316319112e-16,
        "bound": 1.445105085418463e-17
      },
      "fine": {
        "v": 0.2691826133441234,
        "kind": "dressed",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.07548038488565056,
        "P0": 0.5590619224495214,
        "D0": 2.088328707902303e-34,
        "maxH": 3.2890357104520263e-15,
        "maxP": 4.551914400963142e-15,
        "maxD": 3.1214185324818097e-15,
        "maxV": 5.322657981032819e-9,
        "maxIdentity": 1.5527269986083612e-16,
        "bound": 1.445105085418463e-17
      }
    },
    {
      "material": "power",
      "c": 0.8972753778137447,
      "ratio": 0.3,
      "coarse": {
        "v": 0.2691826133441234,
        "kind": "random",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.08600822059190132,
        "P0": 0.5854486032904958,
        "D0": 0.003425000000000001,
        "maxH": 5.040531217276323e-7,
        "maxP": 5.218048215738236e-15,
        "maxD": 5.04053121638294e-7,
        "maxV": 0.015384142938552947,
        "maxIdentity": 2.0583567701305938e-16,
        "bound": 0.05852349955359813
      },
      "fine": {
        "v": 0.2691826133441234,
        "kind": "random",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.08600822059190132,
        "P0": 0.5854486032904958,
        "D0": 0.003425000000000001,
        "maxH": 1.2602154900176465e-7,
        "maxP": 8.992806499463768e-15,
        "maxD": 1.2602154902691814e-7,
        "maxV": 0.015384153434060799,
        "maxIdentity": 2.1659944238288898e-16,
        "bound": 0.05852349955359813
      }
    },
    {
      "material": "power",
      "c": 0.8972753778137447,
      "ratio": 0.3,
      "coarse": {
        "v": 0.2691826133441234,
        "kind": "power",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.08728546451033671,
        "P0": 0.5901935008251759,
        "D0": 0.0034249999999999997,
        "maxH": 4.412232892936352e-8,
        "maxP": 3.3306690738754696e-15,
        "maxD": 4.412232909849906e-8,
        "maxV": 0.017938881968150966,
        "maxIdentity": 2.407474087003471e-16,
        "bound": 0.058523499553598125
      },
      "fine": {
        "v": 0.2691826133441234,
        "kind": "power",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.08728546451033671,
        "P0": 0.5901935008251759,
        "D0": 0.0034249999999999997,
        "maxH": 1.1026393464952378e-8,
        "maxP": 1.0436096431476471e-14,
        "maxD": 1.102639341594644e-8,
        "maxV": 0.017938828945044893,
        "maxIdentity": 2.38989798744419e-16,
        "bound": 0.058523499553598125
      }
    },
    {
      "material": "power",
      "c": 0.8972753778137447,
      "ratio": 0.7,
      "coarse": {
        "v": 0.6280927644696213,
        "kind": "dressed",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.45878838148739093,
        "P0": 1.3961177669900184,
        "D0": 6.757544806626898e-34,
        "maxH": 1.980227093412168e-11,
        "maxP": 8.659739592076221e-15,
        "maxD": 1.9797431642687967e-11,
        "maxV": 9.422263753666726e-7,
        "maxIdentity": 7.360182303458709e-16,
        "bound": 2.5995278045496835e-17
      },
      "fine": {
        "v": 0.6280927644696213,
        "kind": "dressed",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.45878838148739093,
        "P0": 1.3961177669900184,
        "D0": 6.757544806626898e-34,
        "maxH": 1.2382872505156683e-12,
        "maxP": 7.327471962526033e-15,
        "maxD": 1.2373824367098199e-12,
        "maxV": 2.355633916817368e-7,
        "maxIdentity": 8.500451488768644e-16,
        "bound": 2.5995278045496835e-17
      }
    },
    {
      "material": "power",
      "c": 0.8972753778137447,
      "ratio": 0.7,
      "coarse": {
        "v": 0.6280927644696213,
        "kind": "random",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.482920682205762,
        "P0": 1.4290863058584087,
        "D0": 0.003425,
        "maxH": 6.991809954337569e-7,
        "maxP": 1.0436096431476471e-14,
        "maxD": 6.991809953253367e-7,
        "maxV": 0.016211061069828836,
        "maxIdentity": 1.0237015825945408e-15,
        "bound": 0.058523499553598125
      },
      "fine": {
        "v": 0.6280927644696213,
        "kind": "random",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.482920682205762,
        "P0": 1.4290863058584087,
        "D0": 0.003425,
        "maxH": 1.7476646807512708e-7,
        "maxP": 1.9095836023552692e-14,
        "maxD": 1.7476646778499458e-7,
        "maxV": 0.0162101864194929,
        "maxIdentity": 9.976440983603426e-16,
        "bound": 0.058523499553598125
      }
    },
    {
      "material": "power",
      "c": 0.8972753778137447,
      "ratio": 0.7,
      "coarse": {
        "v": 0.6280927644696213,
        "kind": "power",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.48789538752650263,
        "P0": 1.437006641200819,
        "D0": 0.0034249999999999997,
        "maxH": 6.808208941055938e-8,
        "maxP": 9.325873406851315e-15,
        "maxD": 6.808208820709497e-8,
        "maxV": 0.018845147005022822,
        "maxIdentity": 1.3583259572508951e-15,
        "bound": 0.058523499553598125
      },
      "fine": {
        "v": 0.6280927644696213,
        "kind": "power",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.48789538752650263,
        "P0": 1.437006641200819,
        "D0": 0.0034249999999999997,
        "maxH": 1.7024693044209727e-8,
        "maxP": 1.9984014443252818e-14,
        "maxD": 1.7024690429547767e-8,
        "maxV": 0.01884463595228425,
        "maxIdentity": 1.352146215734355e-15,
        "bound": 0.058523499553598125
      }
    },
    {
      "material": "power",
      "c": 0.8972753778137447,
      "ratio": 0.95,
      "coarse": {
        "v": 0.8524116089230573,
        "kind": "dressed",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 3.226487975749805,
        "P0": 4.8366893074813015,
        "D0": 1.2555650494008482e-32,
        "maxH": 9.172813619784392e-10,
        "maxP": 3.019806626980426e-14,
        "maxD": 9.172905018868026e-10,
        "maxV": 0.000009801250428709274,
        "maxIdentity": 5.61948439603714e-15,
        "bound": 1.120519990629729e-16
      },
      "fine": {
        "v": 0.8524116089230573,
        "kind": "dressed",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 3.226487975749805,
        "P0": 4.8366893074813015,
        "D0": 1.2555650494008482e-32,
        "maxH": 5.7332805170062784e-11,
        "maxP": 1.1546319456101628e-14,
        "maxD": 5.7336490228804053e-11,
        "maxV": 0.0000024503987221535795,
        "maxIdentity": 6.548094172894106e-15,
        "bound": 1.120519990629729e-16
      }
    },
    {
      "material": "power",
      "c": 0.8972753778137447,
      "ratio": 0.95,
      "coarse": {
        "v": 0.8524116089230573,
        "kind": "random",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 3.242212511952427,
        "P0": 4.8511184120053015,
        "D0": 0.003425000000000001,
        "maxH": 0.0000010202835221129192,
        "maxP": 1.3322676295501878e-14,
        "maxD": 0.000001020283522008402,
        "maxV": 0.014999865561020176,
        "maxIdentity": 5.792543040441777e-15,
        "bound": 0.05852349955359813
      },
      "fine": {
        "v": 0.8524116089230573,
        "kind": "random",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 3.242212511952427,
        "P0": 4.8511184120053015,
        "D0": 0.003425000000000001,
        "maxH": 2.5496343170061664e-7,
        "maxP": 1.509903313490213e-14,
        "maxD": 2.5496343148507725e-7,
        "maxV": 0.014999966722567093,
        "maxIdentity": 6.813936438045232e-15,
        "bound": 0.05852349955359813
      }
    },
    {
      "material": "power",
      "c": 0.8972753778137447,
      "ratio": 0.95,
      "coarse": {
        "v": 0.8524116089230573,
        "kind": "power",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 3.183213574883239,
        "P0": 4.781904271264383,
        "D0": 0.0034249999999999966,
        "maxH": 3.669608306111627e-7,
        "maxP": 3.552713678800501e-14,
        "maxD": 3.6696082718638487e-7,
        "maxV": 0.014999821681302317,
        "maxIdentity": 7.422353996516432e-15,
        "bound": 0.0585234995535981
      },
      "fine": {
        "v": 0.8524116089230573,
        "kind": "power",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 3.183213574883239,
        "P0": 4.781904271264383,
        "D0": 0.0034249999999999966,
        "maxH": 9.182401150553687e-8,
        "maxP": 3.4638958368304884e-14,
        "maxD": 9.182401601191478e-8,
        "maxV": 0.01499995527280018,
        "maxIdentity": 8.050905928266472e-15,
        "bound": 0.0585234995535981
      }
    },
    {
      "material": "random",
      "c": 0.8381582381019927,
      "ratio": 0.3,
      "coarse": {
        "v": 0.2514474714305978,
        "kind": "dressed",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.06571170051024945,
        "P0": 0.5214506846500635,
        "D0": 2.5210506380104123e-34,
        "maxH": 3.406996906818449e-14,
        "maxP": 8.326672684688674e-15,
        "maxD": 3.432556228416991e-14,
        "maxV": 1.7508218874695558e-8,
        "maxIdentity": 2.1914702903327913e-16,
        "bound": 1.5877816720224517e-17
      },
      "fine": {
        "v": 0.2514474714305978,
        "kind": "dressed",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.06571170051024945,
        "P0": 0.5214506846500635,
        "D0": 2.5210506380104123e-34,
        "maxH": 2.6506574712925612e-15,
        "maxP": 5.329070518200751e-15,
        "maxD": 2.1453389590241424e-15,
        "maxV": 4.377079643180792e-9,
        "maxIdentity": 2.2064305264034986e-16,
        "bound": 1.5877816720224517e-17
      }
    },
    {
      "material": "random",
      "c": 0.8381582381019927,
      "ratio": 0.3,
      "coarse": {
        "v": 0.2514474714305978,
        "kind": "random",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.07700725855424438,
        "P0": 0.5527516875959904,
        "D0": 0.0034250000000000023,
        "maxH": 5.899815795906704e-7,
        "maxP": 4.107825191113079e-15,
        "maxD": 5.899815794774797e-7,
        "maxV": 0.017779685347617202,
        "maxIdentity": 1.636099652578609e-16,
        "bound": 0.058523499553598146
      },
      "fine": {
        "v": 0.2514474714305978,
        "kind": "random",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.07700725855424438,
        "P0": 0.5527516875959904,
        "D0": 0.0034250000000000023,
        "maxH": 1.4745559734352653e-7,
        "maxP": 4.440892098500626e-15,
        "maxD": 1.4745559740641026e-7,
        "maxV": 0.017779772873676103,
        "maxIdentity": 1.8222524837987792e-16,
        "bound": 0.058523499553598146
      }
    },
    {
      "material": "random",
      "c": 0.8381582381019927,
      "ratio": 0.3,
      "coarse": {
        "v": 0.2514474714305978,
        "kind": "power",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.07500664438231217,
        "P0": 0.5447952974976932,
        "D0": 0.0034250000000000005,
        "maxH": 7.904296357719165e-8,
        "maxP": 2.55351295663786e-15,
        "maxD": 7.904296336035121e-8,
        "maxV": 0.014999851841159095,
        "maxIdentity": 1.9578376777209234e-16,
        "bound": 0.05852349955359813
      },
      "fine": {
        "v": 0.2514474714305978,
        "kind": "power",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.07500664438231217,
        "P0": 0.5447952974976932,
        "D0": 0.0034250000000000005,
        "maxH": 1.9753579452719272e-8,
        "maxP": 4.551914400963142e-15,
        "maxD": 1.9753579973569996e-8,
        "maxV": 0.014999962949863166,
        "maxIdentity": 1.827227829319921e-16,
        "bound": 0.05852349955359813
      }
    },
    {
      "material": "random",
      "c": 0.8381582381019927,
      "ratio": 0.7,
      "coarse": {
        "v": 0.5867107666713949,
        "kind": "dressed",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.3809873418155711,
        "P0": 1.2655346298262609,
        "D0": 9.340178078913295e-34,
        "maxH": 1.1910417097027448e-11,
        "maxP": 4.6629367034256575e-15,
        "maxD": 1.1912093957903022e-11,
        "maxV": 6.398642771188179e-7,
        "maxIdentity": 8.741156704105493e-16,
        "bound": 3.0561704924485635e-17
      },
      "fine": {
        "v": 0.5867107666713949,
        "kind": "dressed",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.3809873418155711,
        "P0": 1.2655346298262609,
        "D0": 9.340178078913295e-34,
        "maxH": 7.428502257766922e-13,
        "maxP": 5.551115123125783e-15,
        "maxD": 7.445170217307689e-13,
        "maxV": 1.599702821319937e-7,
        "maxIdentity": 9.045136471877372e-16,
        "bound": 3.0561704924485635e-17
      }
    },
    {
      "material": "random",
      "c": 0.8381582381019927,
      "ratio": 0.7,
      "coarse": {
        "v": 0.5867107666713949,
        "kind": "random",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.3998553006241645,
        "P0": 1.2918558764878931,
        "D0": 0.0034250000000000005,
        "maxH": 5.959443231673411e-7,
        "maxP": 7.993605777301127e-15,
        "maxD": 5.959443226993995e-7,
        "maxV": 0.014999778099795358,
        "maxIdentity": 1.0892435064961138e-15,
        "bound": 0.05852349955359813
      },
      "fine": {
        "v": 0.5867107666713949,
        "kind": "random",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.3998553006241645,
        "P0": 1.2918558764878931,
        "D0": 0.0034250000000000005,
        "maxH": 1.489597994397407e-7,
        "maxP": 1.4876988529977098e-14,
        "maxD": 1.4895979890284378e-7,
        "maxV": 0.014999945170661944,
        "maxIdentity": 1.055225323739968e-15,
        "bound": 0.05852349955359813
      }
    },
    {
      "material": "random",
      "c": 0.8381582381019927,
      "ratio": 0.7,
      "coarse": {
        "v": 0.5867107666713949,
        "kind": "power",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.3983426771355681,
        "P0": 1.2892777347960716,
        "D0": 0.0034250000000000005,
        "maxH": 3.1657055865608186e-8,
        "maxP": 6.217248937900877e-15,
        "maxD": 3.165705597619681e-8,
        "maxV": 0.014999923788002745,
        "maxIdentity": 8.076040595510948e-16,
        "bound": 0.05852349955359813
      },
      "fine": {
        "v": 0.5867107666713949,
        "kind": "power",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.3983426771355681,
        "P0": 1.2892777347960716,
        "D0": 0.0034250000000000005,
        "maxH": 7.91225873708612e-9,
        "maxP": 8.43769498715119e-15,
        "maxD": 7.912256978510196e-9,
        "maxV": 0.014999980963601556,
        "maxIdentity": 7.22892828961951e-16,
        "bound": 0.05852349955359813
      }
    },
    {
      "material": "random",
      "c": 0.8381582381019927,
      "ratio": 0.95,
      "coarse": {
        "v": 0.7962503261968931,
        "kind": "dressed",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 0.9822842742524698,
        "P0": 2.10805052198097,
        "D0": 2.444700968384955e-33,
        "maxH": 9.41939193310759e-10,
        "maxP": 1.0658141036401503e-14,
        "maxD": 9.419442062880054e-10,
        "maxV": 0.00000880635541666841,
        "maxIdentity": 2.3684510517415346e-15,
        "bound": 4.9443917405328586e-17
      },
      "fine": {
        "v": 0.7962503261968931,
        "kind": "dressed",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 0.9822842742524698,
        "P0": 2.10805052198097,
        "D0": 2.444700968384955e-33,
        "maxH": 5.888123322250749e-11,
        "maxP": 6.661338147750939e-15,
        "maxD": 5.888067654513155e-11,
        "maxV": 0.0000022017485706848916,
        "maxIdentity": 2.5458079943964415e-15,
        "bound": 4.9443917405328586e-17
      }
    },
    {
      "material": "random",
      "c": 0.8381582381019927,
      "ratio": 0.95,
      "coarse": {
        "v": 0.7962503261968931,
        "kind": "random",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 1.0013585168600463,
        "P0": 2.127704193813448,
        "D0": 0.003425000000000001,
        "maxH": 6.973149266897849e-7,
        "maxP": 6.217248937900877e-15,
        "maxD": 6.973149278815399e-7,
        "maxV": 0.01499976021241034,
        "maxIdentity": 2.115878077002595e-15,
        "bound": 0.05852349955359813
      },
      "fine": {
        "v": 0.7962503261968931,
        "kind": "random",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 1.0013585168600463,
        "P0": 2.127704193813448,
        "D0": 0.003425000000000001,
        "maxH": 1.7436531529746446e-7,
        "maxP": 1.6431300764452317e-14,
        "maxD": 1.743653262296918e-7,
        "maxV": 0.01499993929943133,
        "maxIdentity": 2.1371090643012644e-15,
        "bound": 0.05852349955359813
      }
    },
    {
      "material": "random",
      "c": 0.8381582381019927,
      "ratio": 0.95,
      "coarse": {
        "v": 0.7962503261968931,
        "kind": "power",
        "dt": 0.01,
        "reciprocal": true,
        "H0": 1.0151221945352387,
        "P0": 2.144989810186041,
        "D0": 0.003424999999999998,
        "maxH": 3.848912002446525e-7,
        "maxP": 7.549516567451064e-15,
        "maxD": 3.8489120117533165e-7,
        "maxV": 0.014999842388901397,
        "maxIdentity": 2.1889084867360136e-15,
        "bound": 0.058523499553598105
      },
      "fine": {
        "v": 0.7962503261968931,
        "kind": "power",
        "dt": 0.005,
        "reciprocal": true,
        "H0": 1.0151221945352387,
        "P0": 2.144989810186041,
        "D0": 0.003424999999999998,
        "maxH": 9.631787323272079e-8,
        "maxP": 9.325873406851315e-15,
        "maxD": 9.631786726397099e-8,
        "maxV": 0.014999960527757539,
        "maxIdentity": 2.2841813832234266e-15,
        "bound": 0.058523499553598105
      }
    }
  ]
}
```
