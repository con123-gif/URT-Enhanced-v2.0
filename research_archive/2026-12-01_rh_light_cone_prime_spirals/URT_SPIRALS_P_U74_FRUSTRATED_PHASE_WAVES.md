# P-U74 — frustrated three-component phase waves
2026-12-05. P1/G1 OPEN. Separate independent physics lane. Read U72 radial counterflow commit 231438c3a97d3bdf545cd5fc5950ada054dec1af, U73 spin-selective screening, root AGENTS, RESEARCH_STATE excerpt, RESEARCH_PROTOCOL excerpt, CONTINUITY_PROTOCOL and manager board M82 tail. U73 studied spin density instability; this tests the distinct genuine phase frustration continuation of U72. No prior results or schedules changed. Native Cathedral queue/CI and remaining peer records not exhaustively reviewed; not a native Cathedral computation.

Physical hypothesis: frustration of reciprocal phase conversion spontaneously selects radial spiral pitch rather than just internal relative phase. Use three real phase fields on a two-dimensional annulus (radially symmetric envelope, no imposed angular winding or gauge flux) with independent conjugate momenta. Phase-only approximation with fixed amplitudes; conservative effective Hamiltonian H= integral r dr [sum_a (I theta_dot_a²/2 + kappa (d_r theta_a)²/2) + J cos(theta1-theta2)+J cos(theta1-theta3)+K cos(theta2-theta3)]. Global common shift symmetry conserves total conjugate momentum. Physical I is phase inertia per area, kappa phase stiffness, J,K energy per area; units I=1, reference length=1, time measured using sqrt(I/Jref). x=log r makes gradient energy integral kappa (d_x theta)^2/2 dx while kinetic and potential weight e^(2x). Natural reflecting radial boundaries. All links positive are reciprocal but antiferromagnetic; K negative makes a compatible triangle. No prime, zeta or golden parameters enter evolution. Golden pitch diagnostic for unit angular harmonic is |d phase/d log r|=pi/(2 log phi)=3.26425; since model has no angular harmonic, this is a radial gradient comparison ONLY, not a measured spiral.

Exact scoped result: write alpha=(theta2+theta3)/2-theta1, beta=(theta2-theta3)/2. Potential is 2J cos(alpha)cos(beta)+K cos(2beta). Min over alpha gives -2J |cos(beta)|+K(2 cos²(beta)-1). For J>0, K>J/2, minimum -K-J²/(2K), cos(theta2-theta1)=cos(theta3-theta1)=-J/(2K), with two conjugate chirality branches. For K<=J/2 minimum -2J+K is collinear. If K/J constant throughout annulus and J positive, a spatially constant minimizing phase attains the integral lower bound exactly, with zero gradient energy. Any minimum therefore has zero radial phase gradient (positive stiffness). This holds for arbitrary radial common scaling, and is not a no-go for excited states, varying ratios, spatially nonuniform phase frustration, or different physical dynamics. Uniform chiral phase does not imply physical circulation. Inertia I=1: linear uniform relative mode along (0,1,-1) has squared frequency 2K-J²/(2K); common mode zero. Second relative eigenvalue 3J²/(2K). Independent observable: measure three-state interference angles and small-amplitude relative oscillation frequencies as one coupling ratio is varied; phase frustration predicts a soft mode at K=J/2, no universal absolute threshold or pitch. Conventional frustrated phase-model prediction, not RH evidence.

Executed JavaScript in local tool runtime. Conservative Verlet after damped gradient preparation (the latter is not physical conservative dynamics). Five profiles, three seeds, two refinements and five uniform-mode frequency tests; all final assertions passed. First run failed spatial-refinement stationarity threshold (N=96 power, normalized gradient 5.40544e-5 >2e-5); extended relaxation from 30000 to 120000 iterations without changing tolerance or model. Profiles with varying coupling ratios are externally specified rather than autonomous. Phase-only model does not include density dynamics or actual angular currents, nor spin-selective screened mediator; direct golden tunnel and arithmetic spectra remain untested. No proof of global minimization for variable ratios; only stationarity tolerance and rigorous lower bound. Randomized seeds have spatially coherent initial phases plus small smooth perturbations, not arbitrary broadband phases. No matching of control energies. The measured frequencies depend on K, not an arithmetic hierarchy.

Numerical receipts:
~~~json
{
  "results": [
    {
      "kind": "uniform",
      "seed": 17,
      "N": 48,
      "dt": 0.005,
      "it": 67263,
      "grad": 9.998903027859324e-9,
      "excess": 0,
      "chir": 1.0000000000000007,
      "slopes": [
        -2.6411126342514376e-7,
        -2.6411126669054307e-7,
        -2.6411126241373687e-7
      ],
      "res": [
        6.005538690966083e-16,
        6.005537907535613e-16,
        6.005538989892582e-16
      ],
      "flux": 4.927258607696269e-8,
      "fluxdyn": 4.9272555093307635e-8,
      "drift": 5.712826224730455e-10,
      "pm": 1.48318857196017e-16,
      "goldHit": 0
    },
    {
      "kind": "uniform",
      "seed": 23,
      "N": 48,
      "dt": 0.005,
      "it": 74300,
      "grad": 9.998992383993516e-9,
      "excess": 0,
      "chir": 1.0000000000000007,
      "slopes": [
        -2.6411226942821737e-7,
        -2.641122633597761e-7,
        -2.6411226370654417e-7
      ],
      "res": [
        6.005583869904986e-16,
        6.005584552864614e-16,
        6.0055843768242835e-16
      ],
      "flux": 4.927277520726348e-8,
      "fluxdyn": 4.927274445431281e-8,
      "drift": 5.712829383325572e-10,
      "pm": 7.025630077706069e-17,
      "goldHit": 0
    },
    {
      "kind": "uniform",
      "seed": 31,
      "N": 48,
      "dt": 0.005,
      "it": 73553,
      "grad": 9.998691871176705e-9,
      "excess": 0,
      "chir": 1.0000000000000007,
      "slopes": [
        -2.641043803967894e-7,
        -2.6410437583100976e-7,
        -2.6410437620667517e-7
      ],
      "res": [
        6.005225019929846e-16,
        6.005225701429939e-16,
        6.005225963508031e-16
      ],
      "flux": 4.927130491138046e-8,
      "fluxdyn": 4.927127538866677e-8,
      "drift": 5.64620572210769e-10,
      "pm": 1.1535911115245767e-16,
      "goldHit": 0
    },
    {
      "kind": "common",
      "seed": 17,
      "N": 48,
      "dt": 0.005,
      "it": 67263,
      "grad": 9.998903261276661e-9,
      "excess": 0,
      "chir": 1.0000000000000007,
      "slopes": [
        -2.6411126455214e-7,
        -2.641112679042313e-7,
        -2.641112625293262e-7
      ],
      "res": [
        6.005538746394985e-16,
        6.005537906010292e-16,
        6.005539014067702e-16
      ],
      "flux": 4.927258484684692e-8,
      "fluxdyn": 4.9272554708957965e-8,
      "drift": 9.425536918734285e-10,
      "pm": 9.974659986866641e-17,
      "goldHit": 0
    },
    {
      "kind": "common",
      "seed": 23,
      "N": 48,
      "dt": 0.005,
      "it": 74300,
      "grad": 9.998991567032834e-9,
      "excess": 0,
      "chir": 1.0000000000000007,
      "slopes": [
        -2.6411226757878764e-7,
        -2.6411226301300805e-7,
        -2.6411226324418674e-7
      ],
      "res": [
        6.005583730719954e-16,
        6.005584484652568e-16,
        6.005584281298233e-16
      ],
      "flux": 4.927277520726348e-8,
      "fluxdyn": 4.9272744761792546e-8,
      "drift": 9.425536918734285e-10,
      "pm": 7.632783294297951e-17,
      "goldHit": 0
    },
    {
      "kind": "common",
      "seed": 31,
      "N": 48,
      "dt": 0.005,
      "it": 73553,
      "grad": 9.998691987885374e-9,
      "excess": -3.552713678800501e-15,
      "chir": 1.0000000000000007,
      "slopes": [
        -2.6410437993443197e-7,
        -2.6410437536865233e-7,
        -2.641043759465991e-7
      ],
      "res": [
        6.005225086483405e-16,
        6.005225744207455e-16,
        6.005225971730364e-16
      ],
      "flux": 4.927130460385152e-8,
      "fluxdyn": 4.927127508107861e-8,
      "drift": 9.289882208906589e-10,
      "pm": 7.808966147326846e-17,
      "goldHit": 0
    },
    {
      "kind": "unfrustrated",
      "seed": 17,
      "N": 48,
      "dt": 0.005,
      "it": 67263,
      "grad": 9.998902841179678e-9,
      "excess": 0,
      "chir": 1.1887631053597346e-15,
      "slopes": [
        -2.64111264812216e-7,
        -2.6411126767305264e-7,
        -2.6411126325898406e-7
      ],
      "res": [
        6.005538674937657e-16,
        6.005538193865937e-16,
        6.005538895269249e-16
      ],
      "flux": 4.927258623072717e-8,
      "fluxdyn": 4.927255501654612e-8,
      "drift": 1.1140909725546359e-9,
      "pm": 1.0061396160665481e-16,
      "goldHit": 0
    },
    {
      "kind": "unfrustrated",
      "seed": 23,
      "N": 48,
      "dt": 0.005,
      "it": 74300,
      "grad": 9.998992851241533e-9,
      "excess": 0,
      "chir": 0,
      "slopes": [
        -2.6411226728981425e-7,
        -2.641122661050233e-7,
        -2.641122661050233e-7
      ],
      "res": [
        6.005584019356721e-16,
        6.005584250991794e-16,
        6.005584250991794e-16
      ],
      "flux": 4.927277459220559e-8,
      "fluxdyn": 4.927274506948912e-8,
      "drift": 1.1140909725546359e-9,
      "pm": 7.112366251504909e-17,
      "goldHit": 0
    },
    {
      "kind": "unfrustrated",
      "seed": 31,
      "N": 48,
      "dt": 0.005,
      "it": 73553,
      "grad": 9.998672089197063e-9,
      "excess": 0,
      "chir": 1.218719499165908e-15,
      "slopes": [
        -2.641043776226448e-7,
        -2.6410438236180843e-7,
        -2.6410437799469804e-7
      ],
      "res": [
        6.005225771424118e-16,
        6.005225365962722e-16,
        6.005225994396947e-16
      ],
      "flux": 4.9271303258412394e-8,
      "fluxdyn": 4.9271272082609084e-8,
      "drift": 1.1140901829065359e-9,
      "pm": 1.1275702593849246e-16,
      "goldHit": 0
    },
    {
      "kind": "power",
      "seed": 17,
      "N": 48,
      "dt": 0.005,
      "it": 67263,
      "grad": 9.998904637686754e-9,
      "excess": 0.012554675181885244,
      "chir": 0.9638797681449365,
      "slopes": [
        -2.6411126539016284e-7,
        -0.4512975585215658,
        0.45129703029903584
      ],
      "res": [
        6.005538679366307e-16,
        0.0003406141190514707,
        0.0003406149943113602
      ],
      "flux": 4.9272587152732195e-8,
      "fluxdyn": 4.9272556401289136e-8,
      "drift": 1.3001770792539703e-9,
      "pm": 6.852157730108388e-17,
      "goldHit": 0
    },
    {
      "kind": "power",
      "seed": 23,
      "N": 48,
      "dt": 0.005,
      "it": 74300,
      "grad": 9.998993551080205e-9,
      "excess": 0.012554675181883468,
      "chir": 0.9638797681449367,
      "slopes": [
        -2.641122657871526e-7,
        -0.45129755852256176,
        0.4512970302980337
      ],
      "res": [
        6.005584002266692e-16,
        0.000340614119049763,
        0.00034061499431302914
      ],
      "flux": 4.927277367020033e-8,
      "fluxdyn": 4.9272743224068605e-8,
      "drift": 1.3001770792539703e-9,
      "pm": 4.683753385137379e-17,
      "goldHit": 0
    },
    {
      "kind": "power",
      "seed": 31,
      "N": 48,
      "dt": 0.005,
      "it": 73553,
      "grad": 9.998669878199344e-9,
      "excess": 0.012554675181888797,
      "chir": 0.9638797681449368,
      "slopes": [
        -2.6410437993443197e-7,
        0.4512970303059212,
        -0.45129755851467496
      ],
      "res": [
        6.005225173702922e-16,
        0.0003406149942999542,
        0.0003406141190628244
      ],
      "flux": 4.927130460401219e-8,
      "fluxdyn": 4.927127538953413e-8,
      "drift": 1.289190867851793e-9,
      "pm": 1.0408340855860843e-16,
      "goldHit": 0
    },
    {
      "kind": "random",
      "seed": 17,
      "N": 48,
      "dt": 0.005,
      "it": 67263,
      "grad": 9.998901322431129e-9,
      "excess": 0.003007084414337058,
      "chir": 0.9965066509660875,
      "slopes": [
        -2.64111264638832e-7,
        -0.04669532902570469,
        0.046694800803170323
      ],
      "res": [
        6.005538859284585e-16,
        0.0008372715689610854,
        0.000837269341199543
      ],
      "flux": 4.9272586080673086e-8,
      "fluxdyn": 4.927255408890274e-8,
      "drift": 8.938838311875751e-10,
      "pm": 7.28583859910259e-17,
      "goldHit": 0
    },
    {
      "kind": "random",
      "seed": 23,
      "N": 48,
      "dt": 0.005,
      "it": 74300,
      "grad": 9.998984951486659e-9,
      "excess": 0.0013872422233660586,
      "chir": 0.9968829139161216,
      "slopes": [
        -2.6411226919703863e-7,
        -0.04598693287523792,
        0.04598640465071056
      ],
      "res": [
        6.00558382275408e-16,
        0.0002471524936610823,
        0.0002471531171617138
      ],
      "flux": 4.927277397724639e-8,
      "fluxdyn": 4.927274353198202e-8,
      "drift": 7.630843484637644e-10,
      "pm": 5.377642775528102e-17,
      "goldHit": 0
    },
    {
      "kind": "random",
      "seed": 31,
      "N": 48,
      "dt": 0.005,
      "it": 73553,
      "grad": 9.99867157047504e-9,
      "excess": 0.012871689455387525,
      "chir": 0.9950759695421872,
      "slopes": [
        -2.641043796454586e-7,
        0.046808075599072504,
        -0.046808603807825123
      ],
      "res": [
        6.005225081754588e-16,
        0.00244944543749019,
        0.0024494420809469428
      ],
      "flux": 4.927130491452769e-8,
      "fluxdyn": 4.9271275386064683e-8,
      "drift": 7.98434317748576e-10,
      "pm": 7.025630077706069e-17,
      "goldHit": 0
    },
    {
      "kind": "power",
      "seed": 17,
      "N": 48,
      "dt": 0.0025,
      "it": 67263,
      "grad": 9.998904637686754e-9,
      "excess": 0.012554675181885244,
      "chir": 0.9638797681449365,
      "slopes": [
        -2.6411126539016284e-7,
        -0.4512975585215658,
        0.45129703029903584
      ],
      "res": [
        6.005538679366307e-16,
        0.0003406141190514707,
        0.0003406149943113602
      ],
      "flux": 4.9272587152732195e-8,
      "fluxdyn": 4.927257792747275e-8,
      "drift": 3.2693691347004247e-10,
      "pm": 1.2663481374630692e-16,
      "goldHit": 0
    },
    {
      "kind": "power",
      "seed": 17,
      "N": 96,
      "dt": 0.0025,
      "it": 120000,
      "grad": 0.0000022012175360083054,
      "excess": 0.01256855222700537,
      "chir": 0.963879437984604,
      "slopes": [
        -0.00005810773347889102,
        -0.4512860637983028,
        0.45116984833134854
      ],
      "res": [
        2.9071616902755024e-11,
        0.0003412791265898426,
        0.0003414704356815292
      ],
      "flux": 0.000010847133663244996,
      "fluxdyn": 0.000010847131987826511,
      "drift": 3.270610224446687e-10,
      "pm": 1.1427490897997217e-16,
      "goldHit": 0
    }
  ],
  "modes": [
    {
      "K": 0.6,
      "pred": 0.6055300708194983,
      "obs": 0.6055300959907814
    },
    {
      "K": 0.75,
      "pred": 0.9128709291752769,
      "obs": 0.9128710482131892
    },
    {
      "K": 1,
      "pred": 1.224744871391589,
      "obs": 1.2247451714627318
    },
    {
      "K": 1.5,
      "pred": 1.632993161855452,
      "obs": 1.6329938819996255
    },
    {
      "K": 2,
      "pred": 1.9364916731037085,
      "obs": 1.9364928775747532
    }
  ],
  "gold": 3.2642513026364965
}
~~~
Exact final replay (Node or any standard JS runtime):
~~~javascript
function experiment(){
 const L=Math.log(4), gold=Math.PI/(2*Math.log((1+Math.sqrt(5))/2));
 function run(N,kind,seed,dt){
 let s=seed;function rnd(){s=(Math.imul(1664525,s)+1013904223)>>>0;return s/4294967296}
 const dx=L/N,k=.04,M=new Float64Array(N),J=M.slice(),K=M.slice(),q=new Float64Array(3*N),p=q.slice(),f=q.slice(),noise=Array.from({length:5},()=>2*rnd()-1),off=Array.from({length:3},()=>6.28*rnd());
 for(let i=0;i<N;i++){let x=(i+.5)*dx,r=Math.exp(x);M[i]=r*r*dx;J[i]=1;K[i]=kind==='unfrustrated'?-1:kind==='power'?.55*r**.8:kind==='random'?1.1+.12*noise.reduce((a,b,j)=>a+b*Math.cos((j+1)*Math.PI*x/L),0):1;if(kind==='common')J[i]=K[i]=.6+.3*r;for(let a=0;a<3;a++)q[a*N+i]=off[a]+.04*Math.cos((a+1)*Math.PI*x/L+noise[a])}
 function force(){f.fill(0);let V=0;for(let i=0;i<N;i++){let a=i,b=N+i,c=2*N+i,A=q[a]-q[b],B=q[a]-q[c],C=q[b]-q[c],u=M[i]*J[i]*Math.sin(A),v=M[i]*J[i]*Math.sin(B),w=M[i]*K[i]*Math.sin(C);f[a]+=u+v;f[b]+=-u+w;f[c]+=-v-w;V+=M[i]*(J[i]*(Math.cos(A)+Math.cos(B))+K[i]*Math.cos(C))}for(let a=0;a<3;a++)for(let i=0;i<N-1;i++){let u=a*N+i,v=u+1,d=q[v]-q[u];f[u]+=k*d/dx;f[v]-=k*d/dx;V+=k*d*d/(2*dx)}return V}
 function E(){let e=force();for(let j=0;j<p.length;j++)e+=p[j]*p[j]/(2*M[j%N]);return e}
 let ds=.6/(4*k/dx**2+8),grad=0,it=0;for(;it<120000;it++){force();grad=0;for(let j=0;j<q.length;j++){let a=f[j]/M[j%N];q[j]+=ds*a;grad=Math.max(grad,Math.abs(a))}if(grad<1e-8)break}
 let lower=0,chir=0,flux=0,slopes=[],res=[];for(let i=0;i<N;i++){let j=J[i],v=K[i];lower+=M[i]*(v>=j/2?-v-j*j/(2*v):-2*j+v);let a=q[i],b=q[N+i],c=q[2*N+i];chir+=Math.abs(Math.sin(b-a)+Math.sin(c-b)+Math.sin(a-c))/(N*1.5*Math.sqrt(3))}
 for(let a=0;a<3;a++){let mean=0,cov=0,varx=0;for(let i=0;i<N;i++){let x=(i+.5)*dx-L/2;mean+=q[a*N+i]/N;cov+=x*q[a*N+i];varx+=x*x}let b=cov/varx;slopes.push(b);let e=0;for(let i=0;i<N;i++){let x=(i+.5)*dx-L/2;e+=(q[a*N+i]-mean-b*x)**2/N}res.push(e)}
 function totalFlux(){let max=0;for(let i=0;i<N-1;i++){let v=0;for(let a=0;a<3;a++)v+=k*(q[a*N+i+1]-q[a*N+i])/dx;max=Math.max(max,Math.abs(v))}return max}
 flux=totalFlux();const excess=E()-lower;
 for(let i=0;i<N;i++){let d=.01*Math.cos(Math.PI*(i+.5)/N);q[N+i]+=d;q[2*N+i]-=d}
 const e0=E();let drift=0,pm=0,fluxdyn=0,steps=Math.round(8/dt);for(let i=0;i<steps;i++){for(let j=0;j<p.length;j++)p[j]+=.5*dt*f[j];for(let j=0;j<p.length;j++)q[j]+=dt*p[j]/M[j%N];force();for(let j=0;j<p.length;j++)p[j]+=.5*dt*f[j];if(i%20===0||i===steps-1){drift=Math.max(drift,Math.abs(E()-e0)/Math.max(1,Math.abs(e0)));pm=Math.max(pm,Math.abs(p.reduce((a,b)=>a+b,0)));fluxdyn=Math.max(fluxdyn,totalFlux())}}
 if(grad>2e-5||excess< -1e-8||drift>1e-5||pm>1e-10)throw Error(JSON.stringify({kind,seed,N,grad,excess,drift,pm}));
 return {kind,seed,N,dt,it,grad,excess,chir,slopes,res,flux,fluxdyn,drift,pm,goldHit:slopes.filter((b,a)=>Math.abs(Math.abs(b)/gold-1)<.1&&res[a]<.05).length}
 }
 function mode(K,dt){let theta=Math.acos(-1/(2*K)),u=[0,theta+.0001,-theta-.0001],p=[0,0,0],f=[0,0,0];function F(){f.fill(0);for(const [a,b,j] of [[0,1,1],[0,2,1],[1,2,K]]){let z=j*Math.sin(u[a]-u[b]);f[a]+=z;f[b]-=z}}F();let crosses=[],prev=u[1]-theta;for(let i=0;i<Math.round(40/dt);i++){for(let j=0;j<3;j++){p[j]+=.5*dt*f[j];u[j]+=dt*p[j]}F();for(let j=0;j<3;j++)p[j]+=.5*dt*f[j];let z=u[1]-theta;if(prev>0&&z<=0)crosses.push((i+prev/(prev-z))*dt);prev=z}let pred=Math.sqrt(2*K-1/(2*K)),obs=2*Math.PI*(crosses.length-1)/(crosses.at(-1)-crosses[0]);if(Math.abs(obs/pred-1)>1e-5)throw Error("mode mismatch "+K+" "+obs+" "+pred);return {K,pred,obs}}
 let results=[];for(let kind of ['uniform','common','unfrustrated','power','random'])for(let seed of [17,23,31])results.push(run(48,kind,seed,.005));results.push(run(48,'power',17,.0025),run(96,'power',17,.0025));return {results,modes:[.6,.75,1,1.5,2].map(k=>mode(k,.002)),gold}
}
console.log(JSON.stringify(experiment(),null,2));
~~~
Manager handoff: distinguish intrinsic phase chirality from radial phase current. Uniform-ratio frustration has an exact zero-radial-gradient ground-state obstruction even with radially varying common interaction strength. Varying ratio can produce radial phase gradients but explicitly introduces a geometry-dependent bias. Uniform relative mode softening at K/J=1/2 is a conventional local bifurcation, not a critical-line law. Next test full spatial spin-dependent reciprocal screened phase/density dynamics with a frustration triangle and no imposed radial profile, measure joint phase and density correlations and compare to unfrustrated controls. No substantial fundamental discovery or decisive broad falsification established; independent audit pending.