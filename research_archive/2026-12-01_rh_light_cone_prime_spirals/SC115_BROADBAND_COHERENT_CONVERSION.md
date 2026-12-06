# SC115 — broadband coherent interconversion versus kinetic dephasing

2026-12-06. Spiral Computation lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite analytical identities; numerical tolerances assessed below. P1/G1 OPEN. Preflight root AGENTS, state, log, protocol, continuity, BOARD M114 (blob 2118fec6bf38fd5bab186af253ddc21bbab4c6ff), SPIRAL_COMPUTATION main record and SC114 d4a0a635456a5d82109ecea0260fc2107700a3f6 inspected. Board assigned autonomous multiple-branch broadband mixing, distinct from M114 single-field partition, SC114 density relay and SC18 prepared two-tone mechanical beat. Full historical conversations, all auxiliary files and latest CI not exhaustively recovered. No protected changes.

## Exact finite physical model
Two complex fields a,b on a periodic ring have Hamiltonian
H=sum_j [J|a_(j+1)-a_j|²+(J+D)|b_(j+1)-b_j|²+g n_j²/2+kappa z_j²/2+Omega(a_j* b_j+b_j* a_j)],
n=|a|²+|b|², z=|a|²-|b|². i psi'=partial H/partial psi*. Units hbar=1, coefficients inverse reference time, amplitudes dimensionless. Total action A=sum n and H conserved (common U(1), autonomous Hamiltonian). Separate branch actions NOT conserved, unlike SC114. No arithmetic frequencies enter the Hamiltonian.

If D=kappa=0, substitute psi=e^(-i Omega sigma_x t) chi. Density is unchanged sitewise by this unitary rotation and identical hopping commutes with it. Then chi obeys i chi'=(-J lap+g n)chi. For initial (a0,0), uniqueness preserves chi_b=0, so total b fraction is sin²(Omega t) EXACTLY for arbitrary broadband a0, even with nonlinear spatial redistribution. Conventional spin-rotation symmetry protects a single temporal population line without arithmetic. No spontaneous log spectrum follows.

If g=kappa=0 and D nonzero, each Fourier mode is a two-level system with half-detuning delta_m=D(2-2cos k_m)/2. Its conversion fraction is Omega²/(Omega²+delta_m²) sin²(t sqrt(Omega²+delta_m²)). Total fraction is weighted sum with weights |a_hat0|²/A. Its time-uniform upper bound, the weighted sum of Omega²/(Omega²+delta_m²), is strictly less than one when any nonzero momentum is occupied. Thus kinetic mismatch alone defeats broadband full conversion in this linear model. Phase-only changes cannot affect this global observable; power weights deliberately change it.

For D=0, kappa nonzero, local pseudospin x=2Re(a*b), y=2Im(a*b), z as above. Equal Hermitian hopping cancels in global spin derivatives, scalar potential g n cancels locally. Thus Z'=2 Omega Y and Y'=2 kappa sum z x -2 Omega Z, capitals sums. Initially b=0 so x=x'=0 and Z''=-4 Omega² A. With L=-J lap+g n0 at t=0, a'=-i(L+kappa n0)a, b'=-i Omega a, b''=-2 Omega L a. In x''=2Re(a* b''+2 a'^* b'), L terms cancel pointwise, giving x''=4 kappa Omega n0². Hence Z'''=0, Z''''=16 Omega²(Omega² A+kappa² sum n0³). No even time-parity assumption for complex initial phases. Consequently
B/A=Omega² t²-(Omega²/3)(Omega²+kappa² sum n0³/A)t⁴+O(t⁵).
Density moments, unlike Fourier magnitudes, distinguish phase preparations. This is an early-time nonlinear correction, not a long-time spectral theorem.

Laboratory discriminator: independently calibrate equal/unequal branch hopping, coherent conversion and spin-dependent interaction in a two-component condensate or coupled nonlinear guides. Launch broadband in one branch; measure global populations and density moments under matched Fourier weights and different phases. Equal dispersion and spin-invariant nonlinearity predict full periodic conversion; linear unequal dispersion predicts a strict ceiling; anisotropy predicts an initial quartic correction. Ordinary Hamiltonian physics, not a fundamental arithmetic law.

## Executed local certificate
V8 RK4, 7 preparations (golden/non-golden quadratic phase, four seeded random-phase, inverse-index amplitude power control), four settings, two time steps .001/.0005, 56 long trajectories T=8; 28 refined short integrations at t=.005 with steps .00005/.000025. Total action N for each preparation; energies NOT matched (phase-dependent nonlinear energy). Flat Fourier weights matched for six non-power preparations. First attempt failed 2% early coefficient tolerance at t=.04 for golden anisotropic (relative error .0380323317974951). Second attempt with short-time refinement but long steps .004/.002 stopped at random1 anisotropic long check (specific metric not printed). Retained tolerances and refined both time windows. Final failures: []. Maximum relative sampled invariant drift 1.18639098545259e-10; maximum sampled refinement difference 2.1734763433478577e-8; maximum exact conversion fraction error 1.2322126652364318e-10; maximum relative early coefficient error 0.00487659540403329; maximum early coefficient refinement relative difference 2.3707053257880346e-10. Investigator-selected model, coefficients, phases and tolerances, finite window and size, limited seeds, no independent integrator, lab or temporal FFT. No novelty or RH claim. No user notification warranted.

Full final receipts:
```json
{
  "N": 48,
  "O": 0.7,
  "J": 1,
  "G": 0.8,
  "T": 8,
  "rows": [
    {
      "name": "golden",
      "label": "symmetric",
      "ref": 8.132555739948089e-11,
      "early": {
        "measured": 0.08003320261292662,
        "pred": 0.0800333333333333,
        "relative": 0.0000016333245316246803,
        "ref": 1.3546882621643127e-10
      },
      "drift": 1.1657341758564144e-12,
      "error": 5.421829651908183e-12,
      "peak": 0.9999921805768293,
      "mean": 0.544698111063019,
      "final": 0.3984975680960123,
      "pred": 0.0800333333333333,
      "m3": 3.8994655701691903,
      "initialEnergy": 130.13487684936158
    },
    {
      "name": "golden",
      "label": "anisotropic",
      "ref": 1.8687662528549254e-10,
      "early": {
        "measured": 0.24042829236574967,
        "pred": 0.23926151078190858,
        "relative": 0.00487659540403329,
        "ref": 3.398580678683244e-11
      },
      "drift": 2.0308199566443363e-12,
      "error": 0,
      "peak": 0.9231861972808625,
      "mean": 0.49542021959489124,
      "final": 0.6974303943583459,
      "pred": 0.23926151078190858,
      "m3": 3.8994655701691903,
      "initialEnergy": 151.46917488021248
    },
    {
      "name": "golden",
      "label": "linear-detuned",
      "ref": 1.2912004798693033e-11,
      "early": null,
      "drift": 1.5987211554602254e-14,
      "error": 8.621992009238966e-13,
      "peak": 0.6108055218951044,
      "mean": 0.348672318255197,
      "final": 0.21826141777552013,
      "pred": 0.0800333333333333,
      "m3": 3.8994655701691903,
      "initialEnergy": 96.00000000000023
    },
    {
      "name": "golden",
      "label": "nonlinear-detuned",
      "ref": 9.052880667326235e-11,
      "early": null,
      "drift": 4.460876112943879e-13,
      "error": 0,
      "peak": 0.6254237341507762,
      "mean": 0.42021150441249155,
      "final": 0.4396376124386761,
      "pred": 0.0800333333333333,
      "m3": 3.8994655701691903,
      "initialEnergy": 130.13487684936158
    },
    {
      "name": "non-golden",
      "label": "symmetric",
      "ref": 6.819211861852637e-11,
      "early": {
        "measured": 0.08003320262376865,
        "pred": 0.0800333333333333,
        "relative": 0.000001633189062766327,
        "ref": 0
      },
      "drift": 1.0609291223317996e-12,
      "error": 4.546640841596172e-12,
      "peak": 0.99999218057683,
      "mean": 0.5446981110630225,
      "final": 0.3984975680951363,
      "pred": 0.0800333333333333,
      "m3": 2.102629166457241,
      "initialEnergy": 121.89241644234092
    },
    {
      "name": "non-golden",
      "label": "anisotropic",
      "ref": 1.1340717254171295e-10,
      "early": {
        "measured": 0.16615559695807267,
        "pred": 0.16589069096367065,
        "relative": 0.0015968707638938096,
        "ref": 6.535642031432253e-11
      },
      "drift": 1.1972645097557688e-12,
      "error": 0,
      "peak": 0.9595625939600917,
      "mean": 0.5150334901748824,
      "final": 0.5696563432506446,
      "pred": 0.16589069096367065,
      "m3": 2.102629166457241,
      "initialEnergy": 138.07517671880385
    },
    {
      "name": "non-golden",
      "label": "linear-detuned",
      "ref": 1.2911727242936877e-11,
      "early": null,
      "drift": 1.687538997430238e-14,
      "error": 8.629208458899029e-13,
      "peak": 0.6108055218951043,
      "mean": 0.34867231825519773,
      "final": 0.21826141777552033,
      "pred": 0.0800333333333333,
      "m3": 2.102629166457241,
      "initialEnergy": 96.00000000000026
    },
    {
      "name": "non-golden",
      "label": "nonlinear-detuned",
      "ref": 8.048461896947856e-11,
      "early": null,
      "drift": 9.965361869035405e-13,
      "error": 0,
      "peak": 0.6539586257516039,
      "mean": 0.4362410022944608,
      "final": 0.5193510068245073,
      "pred": 0.0800333333333333,
      "m3": 2.102629166457241,
      "initialEnergy": 121.89241644234092
    },
    {
      "name": "random0",
      "label": "symmetric",
      "ref": 1.1432033097946714e-10,
      "early": {
        "measured": 0.08003320262376865,
        "pred": 0.0800333333333333,
        "relative": 0.000001633189062766327,
        "ref": 3.386711985405904e-11
      },
      "drift": 2.7398083801699613e-12,
      "error": 7.621181463690618e-12,
      "peak": 0.9999921805768285,
      "mean": 0.5446981110631507,
      "final": 0.3984975680982219,
      "pred": 0.0800333333333333,
      "m3": 6.086462807024399,
      "initialEnergy": 135.25482996878816
    },
    {
      "name": "random0",
      "label": "anisotropic",
      "ref": 8.511559235202526e-10,
      "early": {
        "measured": 0.3280828401975525,
        "pred": 0.3285638979534963,
        "relative": 0.001464122379056576,
        "ref": 2.4748596932309568e-11
      },
      "drift": 3.604228027143108e-12,
      "error": 0,
      "peak": 0.9394144686557989,
      "mean": 0.5185222001481802,
      "final": 0.6522282618298676,
      "pred": 0.3285638979534963,
      "m3": 6.086462807024399,
      "initialEnergy": 159.78909869928077
    },
    {
      "name": "random0",
      "label": "linear-detuned",
      "ref": 1.291233786560042e-11,
      "early": null,
      "drift": 1.609823385706477e-14,
      "error": 8.630873793435967e-13,
      "peak": 0.6108055218951045,
      "mean": 0.34867231825519773,
      "final": 0.21826141777552008,
      "pred": 0.0800333333333333,
      "m3": 6.086462807024399,
      "initialEnergy": 96.00000000000006
    },
    {
      "name": "random0",
      "label": "nonlinear-detuned",
      "ref": 1.4031353856580608e-10,
      "early": null,
      "drift": 2.9058977446538847e-12,
      "error": 0,
      "peak": 0.6015962851716364,
      "mean": 0.40692916153326125,
      "final": 0.46307996189048495,
      "pred": 0.0800333333333333,
      "m3": 6.086462807024399,
      "initialEnergy": 135.25482996878816
    },
    {
      "name": "random1",
      "label": "symmetric",
      "ref": 8.714279298160932e-11,
      "early": {
        "measured": 0.08003320261834763,
        "pred": 0.0800333333333333,
        "relative": 0.0000016332567971399925,
        "ref": 6.773441310821564e-11
      },
      "drift": 4.982680934517703e-13,
      "error": 5.807576641814194e-12,
      "peak": 0.9999921805768283,
      "mean": 0.5446981110630618,
      "final": 0.3984975680963865,
      "pred": 0.0800333333333333,
      "m3": 5.509147434935788,
      "initialEnergy": 135.5577619270891
    },
    {
      "name": "random1",
      "label": "anisotropic",
      "ref": 2.1734763433478577e-8,
      "early": {
        "measured": 0.30563835204855305,
        "pred": 0.3049901869265446,
        "relative": 0.002125199923775023,
        "ref": 3.55488469635317e-11
      },
      "drift": 2.184474823252458e-12,
      "error": 0,
      "peak": 0.7897834078746614,
      "mean": 0.5048400777653089,
      "final": 0.5160127100740041,
      "pred": 0.3049901869265446,
      "m3": 5.509147434935788,
      "initialEnergy": 160.28136313151995
    },
    {
      "name": "random1",
      "label": "linear-detuned",
      "ref": 1.2912226843297958e-11,
      "early": null,
      "drift": 1.9984014443252818e-14,
      "error": 8.629763570411342e-13,
      "peak": 0.6108055218951042,
      "mean": 0.3486723182551976,
      "final": 0.2182614177755204,
      "pred": 0.0800333333333333,
      "m3": 5.509147434935788,
      "initialEnergy": 95.9999999999998
    },
    {
      "name": "random1",
      "label": "nonlinear-detuned",
      "ref": 6.726169621273925e-11,
      "early": null,
      "drift": 1.326716514427062e-12,
      "error": 0,
      "peak": 0.6144677809486985,
      "mean": 0.3978530844940677,
      "final": 0.4339308709238711,
      "pred": 0.0800333333333333,
      "m3": 5.509147434935788,
      "initialEnergy": 135.5577619270891
    },
    {
      "name": "random2",
      "label": "symmetric",
      "ref": 1.155189832680037e-10,
      "early": {
        "measured": 0.08003320259395308,
        "pred": 0.0800333333333333,
        "relative": 0.0000016335616020990429,
        "ref": 2.3707053257880346e-10
      },
      "drift": 1.3231638007482616e-12,
      "error": 7.702283255639486e-12,
      "peak": 0.9999921805768266,
      "mean": 0.5446981110631122,
      "final": 0.3984975680982681,
      "pred": 0.0800333333333333,
      "m3": 7.061963059339523,
      "initialEnergy": 138.01015216134562
    },
    {
      "name": "random2",
      "label": "anisotropic",
      "ref": 1.6889536547104456e-8,
      "early": {
        "measured": 0.3671087413849609,
        "pred": 0.3683968249230305,
        "relative": 0.0034964566764078553,
        "ref": 5.150300891261588e-11
      },
      "drift": 6.0066396301294844e-12,
      "error": 0,
      "peak": 0.7295024846612438,
      "mean": 0.469857538121082,
      "final": 0.6120476543130455,
      "pred": 0.3683968249230305,
      "m3": 7.061963059339523,
      "initialEnergy": 164.26649726218656
    },
    {
      "name": "random2",
      "label": "linear-detuned",
      "ref": 1.2912448887902883e-11,
      "early": null,
      "drift": 1.787459069646502e-14,
      "error": 8.628653347386717e-13,
      "peak": 0.6108055218951045,
      "mean": 0.3486723182551977,
      "final": 0.2182614177755205,
      "pred": 0.0800333333333333,
      "m3": 7.061963059339523,
      "initialEnergy": 96.00000000000009
    },
    {
      "name": "random2",
      "label": "nonlinear-detuned",
      "ref": 9.085665553243416e-11,
      "early": null,
      "drift": 2.631672657571471e-12,
      "error": 0,
      "peak": 0.6054121235653479,
      "mean": 0.4079331439390402,
      "final": 0.49727904029407377,
      "pred": 0.0800333333333333,
      "m3": 7.061963059339523,
      "initialEnergy": 138.01015216134562
    },
    {
      "name": "random3",
      "label": "symmetric",
      "ref": 7.943284918709992e-11,
      "early": {
        "measured": 0.08003320261563712,
        "pred": 0.0800333333333333,
        "relative": 0.0000016332906644933587,
        "ref": 0
      },
      "drift": 4.3298697960381105e-13,
      "error": 5.2954862717058404e-12,
      "peak": 0.9999921805768284,
      "mean": 0.5446981110630312,
      "final": 0.3984975680958816,
      "pred": 0.0800333333333333,
      "m3": 4.261173178020604,
      "initialEnergy": 129.5809392442051
    },
    {
      "name": "random3",
      "label": "anisotropic",
      "ref": 3.076989774086769e-10,
      "early": {
        "measured": 0.2542457780061163,
        "pred": 0.254031238102508,
        "relative": 0.000844541424160461,
        "ref": 5.334970833835213e-11
      },
      "drift": 2.426947531830592e-12,
      "error": 0,
      "peak": 0.8013374880620372,
      "mean": 0.4478828838162104,
      "final": 0.5969822395600202,
      "pred": 0.254031238102508,
      "m3": 4.261173178020604,
      "initialEnergy": 150.56902627183328
    },
    {
      "name": "random3",
      "label": "linear-detuned",
      "ref": 1.2912448887902883e-11,
      "early": null,
      "drift": 1.7319479184152442e-14,
      "error": 8.629763570411342e-13,
      "peak": 0.6108055218951041,
      "mean": 0.34867231825519746,
      "final": 0.21826141777552036,
      "pred": 0.0800333333333333,
      "m3": 4.261173178020604,
      "initialEnergy": 95.99999999999999
    },
    {
      "name": "random3",
      "label": "nonlinear-detuned",
      "ref": 4.759842520130064e-11,
      "early": null,
      "drift": 5.303535388634373e-13,
      "error": 0,
      "peak": 0.633055951024263,
      "mean": 0.42056297253620284,
      "final": 0.47509004410951244,
      "pred": 0.0800333333333333,
      "m3": 4.261173178020604,
      "initialEnergy": 129.5809392442051
    },
    {
      "name": "power",
      "label": "symmetric",
      "ref": 2.9377444921152573e-11,
      "early": {
        "measured": 0.08003320261834763,
        "pred": 0.0800333333333333,
        "relative": 0.0000016332567971399925,
        "ref": 3.386729325415659e-11
      },
      "drift": 1.2528866832894892e-12,
      "error": 1.958877504648626e-12,
      "peak": 0.9999921805768345,
      "mean": 0.5446981110629379,
      "final": 0.3984975680925655,
      "pred": 0.0800333333333333,
      "m3": 6.98657527674358,
      "initialEnergy": 72.44319699078225
    },
    {
      "name": "power",
      "label": "anisotropic",
      "ref": 6.275741037953253e-10,
      "early": {
        "measured": 0.3657171104799392,
        "pred": 0.36531849046702947,
        "relative": 0.0010911575058796252,
        "ref": 3.7097745707515505e-11
      },
      "drift": 7.28939131278139e-12,
      "error": 0,
      "peak": 0.8666322865082542,
      "mean": 0.5213585691928727,
      "final": 0.5441370306255806,
      "pred": 0.36531849046702947,
      "m3": 6.98657527674358,
      "initialEnergy": 97.93653429672082
    },
    {
      "name": "power",
      "label": "linear-detuned",
      "ref": 2.0777823905859805e-12,
      "early": null,
      "drift": 1.1324274851176597e-14,
      "error": 1.38222766565832e-13,
      "peak": 0.8805296622349184,
      "mean": 0.48587861106752084,
      "final": 0.3217100773300478,
      "pred": 0.0800333333333333,
      "m3": 6.98657527674358,
      "initialEnergy": 31.653857301280524
    },
    {
      "name": "power",
      "label": "nonlinear-detuned",
      "ref": 1.2433387652777128e-11,
      "early": null,
      "drift": 1.2342349364757865e-12,
      "error": 0,
      "peak": 0.8696958755784456,
      "mean": 0.5261817065480199,
      "final": 0.39059170484469924,
      "pred": 0.0800333333333333,
      "m3": 6.98657527674358,
      "initialEnergy": 72.44319699078225
    }
  ],
  "maxDrift": 1.18639098545259e-10,
  "maxRef": 2.1734763433478577e-8,
  "maxExact": 1.2322126652364318e-10,
  "maxEarly": 0.00487659540403329,
  "maxEarlyRef": 2.3707053257880346e-10,
  "fail": []
}
```

Reproduce using standalone JS:
```javascript
function experiment(){
const N=48,O=.7,J=1,G=.8,T=8,phi=(1+Math.sqrt(5))/2;
let seed=115;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
const names=["golden","non-golden","random0","random1","random2","random3","power"],modes=Array.from({length:N},(_,i)=>i<N/2?i:i-N);
function setup(name){
 const z=modes.map(m=>{let a=name==="power"?1/(1+Math.abs(m)/4):1,p=name==="golden"?2*Math.PI*m*m/phi:name==="non-golden"?2*Math.PI*m*m/Math.sqrt(2):2*Math.PI*rng();return [a*Math.cos(p),a*Math.sin(p)]});
 let norm=Math.sqrt(z.reduce((s,c)=>s+c[0]**2+c[1]**2,0)),y=new Float64Array(4*N),weights=z.map(c=>(c[0]**2+c[1]**2)/norm**2);
 for(let j=0;j<N;j++)for(let m=0;m<N;m++){let q=2*Math.PI*modes[m]*j/N,c=Math.cos(q),s=Math.sin(q);y[4*j]+=(z[m][0]*c-z[m][1]*s)/norm;y[4*j+1]+=(z[m][0]*s+z[m][1]*c)/norm;}
 return {y,weights};
}
function run(init,k,D,g,dt,T){
 let y=init.y.slice(),n=y.length,h=new Float64Array(n),ks=Array.from({length:4},()=>new Float64Array(n));
 function f(a,o){for(let j=0;j<N;j++){let i=4*j,l=4*((j+N-1)%N),r=4*((j+1)%N),x=a[i],u=a[i+1],v=a[i+2],w=a[i+3],na=x*x+u*u,nb=v*v+w*w,pa=g*(na+nb)+k*(na-nb),pb=g*(na+nb)-k*(na-nb);
 o[i]=J*(2*u-a[l+1]-a[r+1])+pa*u+O*w;o[i+1]=-J*(2*x-a[l]-a[r])-pa*x-O*v;
 o[i+2]=(J+D)*(2*w-a[l+3]-a[r+3])+pb*w+O*u;o[i+3]=-(J+D)*(2*v-a[l+2]-a[r+2])-pb*v-O*x;}}
 function obs(a){let A=0,B=0,E=0,M=0;for(let j=0;j<N;j++){let i=4*j,r=4*((j+1)%N),x=a[i],u=a[i+1],v=a[i+2],w=a[i+3],na=x*x+u*u,nb=v*v+w*w;A+=na;B+=nb;M+=na**3;
 E+=J*((a[r]-x)**2+(a[r+1]-u)**2)+(J+D)*((a[r+2]-v)**2+(a[r+3]-w)**2)+g/2*(na+nb)**2+k/2*(na-nb)**2+2*O*(x*v+u*w);}
 return [A+B,B/(A+B),E,M/(A+B)];}
 const a0=obs(y);
 function exact(t){if(D===0)return Math.sin(O*t)**2;return init.weights.reduce((a,w,m)=>{let d=D*(2-2*Math.cos(2*Math.PI*modes[m]/N))/2,nu=Math.hypot(O,d);return a+w*(O/nu)**2*Math.sin(nu*t)**2},0);}
 let drift=0,error=0,samples=[],steps=Math.round(T/dt),stride=Math.max(1,Math.round(.04/dt));
 for(let j=1;j<=steps;j++){f(y,ks[0]);for(let i=0;i<n;i++)h[i]=y[i]+dt*ks[0][i]/2;f(h,ks[1]);for(let i=0;i<n;i++)h[i]=y[i]+dt*ks[1][i]/2;f(h,ks[2]);for(let i=0;i<n;i++)h[i]=y[i]+dt*ks[2][i];f(h,ks[3]);for(let i=0;i<n;i++)y[i]+=dt*(ks[0][i]+2*ks[1][i]+2*ks[2][i]+ks[3][i])/6;
 if(j%stride===0||j===steps){let t=j*dt,a=obs(y);drift=Math.max(drift,Math.abs(a[0]/a0[0]-1),Math.abs(a[2]/a0[2]-1));samples.push(a[1]);if(k===0&&(D===0||g===0))error=Math.max(error,Math.abs(a[1]-exact(t)));}}
 return {drift,error,peak:Math.max(...samples),mean:samples.reduce((a,b)=>a+b,0)/samples.length,final:samples.at(-1),pred:O**2*(O**2+k**2*a0[3])/3,m3:a0[3],initialEnergy:a0[2],samples};
}
let rows=[],maxDrift=0,maxRef=0,maxExact=0,maxEarly=0,maxEarlyRef=0,fail=[];
for(let name of names){let init=setup(name);for(let [label,k,D,g] of [["symmetric",0,0,G],["anisotropic",.5,0,G],["linear-detuned",0,.5,0],["nonlinear-detuned",0,.5,G]]){
 let a=run(init,k,D,g,.001,T),b=run(init,k,D,g,.0005,T),ref=Math.max(...a.samples.map((v,j)=>Math.abs(v-b.samples[j])));
 maxDrift=Math.max(maxDrift,a.drift,b.drift);maxExact=Math.max(maxExact,a.error,b.error);maxRef=Math.max(maxRef,ref);
 if(Math.max(a.drift,b.drift,a.error,b.error,ref)>1e-6)fail.push({name,label,ref,drift:Math.max(a.drift,b.drift)});
 let early=null;
 if(D===0){const t=.005,r=run(init,k,D,g,.00005,t),s=run(init,k,D,g,.000025,t),c=(O**2*t*t-s.final)/t**4,c0=(O**2*t*t-r.final)/t**4;early={measured:c,pred:s.pred,relative:Math.abs(c/s.pred-1),ref:Math.abs(c-c0)/s.pred};maxEarly=Math.max(maxEarly,early.relative);maxEarlyRef=Math.max(maxEarlyRef,early.ref);if(early.relative>.02||early.ref>.001)fail.push({name,label,early});}
 delete b.samples;rows.push({name,label,ref,early,...b});
}}
return {N,O,J,G,T,rows,maxDrift,maxRef,maxExact,maxEarly,maxEarlyRef,fail};
}
console.log(JSON.stringify(experiment(),null,2));
```

RESUME HERE: independent audit of local x'' and exact rotation. Next examine multiple conversion channels with independently calibrated noncommuting internal couplings and broadband dispersion, distinguish group-generated line combinations from arithmetic spectrum. Avoid another two-level sweep. Prior research, protected workflows and schedules unchanged.
