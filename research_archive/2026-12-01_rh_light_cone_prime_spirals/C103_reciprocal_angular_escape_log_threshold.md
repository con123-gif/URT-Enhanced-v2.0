# C103 — reciprocal escape with geometric angular stiffness: exact logarithmic oscillation threshold
2026-12-05 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped asymptotic mechanics; P1/G1 OPEN.
Manager handoff: continue M95 via C102 (c158cabb869792a07c92e26b58a0ed8667a793c8), which proved escape and residual drift for m>2, excluding the marginal m=2 from its tail theorem. Root AGENTS, research state/log/protocol/continuity, BOARD latest M98 inspected. Latest Cathedral CI PASS run 47565768736 at 8ebc40f, not a replay. Targeted board keyword review found M60/61 inverse-square potential, M62 field propagation and M89 angular polarization; these are distinct from reciprocal two-body release with an angular restoring potential. Not exhaustive auxiliary/history review; no literature novelty claim. Preserve prior results, schedules and protected gates.

Physical hypothesis: a bounded relative angle with ordinary angular stiffness, rather than a prescribed physical-time oscillator, can give an inverse-square transverse stiffness from geometry. Test whether reciprocal release generates a log clock and a sharp threshold without any arithmetic inputs, and whether the threshold is universal. Use angular potential and its small-slope surrogate, random positive material profiles, and m=1.8,2.2 power-law controls.

Model: two equal masses M (set M=1 in simulation), relative coordinates r>0 along a fixed axis, d transverse, u=rdot, w=ddot (first derivative of d), kinetic M(u²+w²)/4. U(r)=D(1-exp(-a(r-1)))², initial length unit 1. Total energy H=M(u²+w²)/4+U+F(d/r), where F(y)=k0 atan(y)²/2 is a conventional angular potential with reference axis, or F=k0 y²/2. Fixed reference axis is investigator-selected, not a rotationally invariant isolated central interaction. Relative potential preserves translation and both total linear momenta, but angular momentum need not be conserved (reaction torque at reference). No time-dependent drive. The angular potential is quadratic in actual angle, not in d; transverse small-angle stiffness k0/r² follows by geometry. k0 has energy units, g=2k0/(M v_inf²) dimensionless. Use M=1 below. General comparison W=k0 r^(-m)d²/2; all units restored via initial length, mass and energy scales (for m≠2, k0 units energy*length^(m-2)).
For angular/slope model, W=w²/4+F(y), y=d/r, equations r''=-2U'+2y F'(y)/r, d''=-2F'(y)/r. Wdot=-u y F'(y)/r. Assume initial r=1, u=V>2sqrt(D), W(0)=E>0, E<k0*pi²/8 for angle case. On outward branch W nonincreasing, longitudinal energy >=V²/4 and rdot>=b=sqrt(V²-4D). Thus no first turning point; bounded speeds and r>=1 give global solution. y bounded from W<=E and F coercive (slope) or E below angular saturation. Set s=log r. Exact equations y_s=w/u-y, w_s=-2F'(y)/u, (u²)_s=4yF'(y)-4rU'(r). Since u bounded and integral rU' ds=D, integral yF'(y) ds finite. On bounded y, yF'(y)>=c y² for some c>0. y_s bounded hence y→0 by uniform continuity plus square integrability. y_ss bounded (w,u derivatives bounded), so y_s→0 because y converges. Then w→0. Energy implies terminal u∞=v=sqrt(V²+4E-4D)>0, r/t→v. Thus *all* internal energy disappears asymptotically in this marginal model, unlike C102's m>2 residual energy. No fitted terminal speed.
Asymptotic threshold: linearization in (y,w) at zero and u=v has eigenvalues -1/2±sqrt(1/4-g), g=2k0/v². Both strictly stable for g>0. For a rigorous exponential bound, write x_s=(A∞+B(s))x, x=(y,w), using F'(y)/y continuously extended at zero; B→0. Positive definite Lyapunov matrix for Hurwitz A∞ gives exponential decay after sufficiently large s. Then u-v=O(|x|²)+superexponentially small U-D by energy, and F'(y)/y-k0=O(y²) for the angular case. Consequently B(s) exponentially decays. Define z=e^(s/2)y=d/sqrt(r), p=e^(s/2)w. In (z,p) the limiting matrix C=A∞+I/2 has eigenvalues ±sqrt(1/4-g). For g>1/4, exp(±Cs) bounded; for g=1/4, at most linear growth. In either case transform h=e^(-Cs)(z,p); coefficient e^(-Cs)B(s)e^(Cs) integrable with exponential tail times polynomial. Fundamental matrix and inverse converge (Gronwall, integrate their derivatives), invertible limit; nonzero initial x implies nonzero asymptotic vector. Thus for g>1/4, z=A cos(omega s)+B sin(omega s)+o(1), omega=sqrt(g-1/4), A,B not both zero (first-row derivative couples p). At g=1/4 z=A+B s+o(1), with a possible zero slope. For 0<g<1/4, write z''+(u_s/u)z'+[2 F'(y)/(u² y)-1/4+u_s/(2u)]z=0. Removing first derivative with Z=sqrt(u)z gives Z''+Q(s)Z=0 with Q→g-1/4<0 (u_s,u_ss→0 by differentiated equations). Two zeros in that late interval would contradict integration by parts of Z Z'', so at most one late zero. At critical, nonzero asymptotic vector excludes infinitely many zeros (if slope zero, intercept nonzero).
Physical time s=log(vt)+o(1). In oscillatory regime d/sqrt(r) has asymptotic log-phase, successive zero-crossing separations in s tend to pi/omega (derivative convergence follows from p relation; isolated simple crossings). Independently measurable terminal critical velocity v_c=sqrt(8 k0/M). The 1/4 is the dilation/kinematic discriminant, not a universal physical energy value, and not RH. Coefficient depends continuously on material and release energy. Angle potential has an independently calibratable stiffness (torque vs angle); launch at fixed E, vary initial outward speed, measure r,d and terminal v; plot normalized displacement versus log(r/r0), compare frequency and threshold with no fit. Test angle support reaction torque and translation invariance. A genuine scale-invariant angular coupling is imposed; spontaneous formation, quantization, logarithmic arithmetic spectrum, and critical-line identification remain open.

Numerics: local JS RK4 in exact spatial log coordinate, integrating reciprocal u explicitly rather than deriving it from energy. This is a coordinate change of physical equations, not a prescription of r(t). For m power model z_s=p/u-z/2, p_s=p/2-2k0 exp((2-m)s)z/u, u_s=[m k0 exp((1-m)s)z²-2rU']/u. For angle case replace force by exact atan derivative, not its linearization. Fixed energy phases (cos displacement/angle, sin velocity). s=24 corresponds to r/r0≈2.65e10, large theoretical dynamic range, not a realistic lab span. All final assertions passed; no interval enclosure or independent physical-time solver, no lab/CI replay. First 112-run preliminary slope/power experiment succeeded; final expanded run repeats these and adds angle model. Counts below refer to final experiment, not independent draws. Initial speed selected using predicted v to sample g; material laws, phases, ranges, tolerances and random seed chosen for the experiment, no inferred parameter-free law. Power controls matched initial energy and release speed; not claimed asymptotic theorem for m<2 or m>2 from this finite run. The m=2 angular and slope controls share the same independently derived threshold, while m=1.8 chirps and m=2.2 ceases crossings in finite sampled interval. No arithmetic input, no RH proof. Conventional Euler-Cauchy discriminant in a reciprocal realization, not substantial new fundamental discovery.
Resume: if pursuing this branch, derive scale-invariant angle stiffness from actual local interaction geometry without a fixed preferred external axis and test angular-momentum conserving completion; do not repeat power sweeps. Manager can independently audit Lyapunov and asymptotic integration steps.

Final numerical receipt:
```json
{
  "runs": 192,
  "profiles": [
    [
      0.7,
      0.14,
      1.3,
      0.08
    ],
    [
      1.2056548714637758,
      0.1909444048535079,
      1.1135118988342583,
      0.0464737533335574
    ],
    [
      1.0771350122988226,
      0.26130026890896263,
      1.5865964277647435,
      0.04774965413147584
    ],
    [
      0.5775454953312874,
      0.2511176723521203,
      1.6539275378920137,
      0.06355388385476544
    ]
  ],
  "maxH": 1.9030289696303166e-13,
  "maxRise": 0,
  "maxV": 6.745503482452619e-7,
  "maxRef": 1.8736576647508875e-8,
  "maxFreq": 9.650082777312718e-8,
  "maxCritical": 3.231831822156646e-7,
  "controls": [
    {
      "g": 0.16,
      "m": 2,
      "phase": 0,
      "angular": false,
      "early": null,
      "late": null,
      "roots": 1,
      "u": 2.958037896202969,
      "z": -211.3544836330953,
      "slope": -36.92396691668004,
      "earlySlope": -11.121981885378919
    },
    {
      "g": 0.16,
      "m": 2,
      "phase": 0,
      "angular": true,
      "early": null,
      "late": null,
      "roots": 1,
      "u": 2.9580378978929236,
      "z": -211.26459744632152,
      "slope": -36.90855453093583,
      "earlySlope": -11.117497237884184
    },
    {
      "g": 0.16,
      "m": 2,
      "phase": 0.9,
      "angular": false,
      "early": null,
      "late": null,
      "roots": 0,
      "u": 2.9580380879446024,
      "z": 200.94335123855282,
      "slope": 35.10472529761935,
      "earlySlope": 10.573017563330202
    },
    {
      "g": 0.16,
      "m": 2,
      "phase": 0.9,
      "angular": true,
      "early": null,
      "late": null,
      "roots": 0,
      "u": 2.958037933553846,
      "z": 209.36696644854808,
      "slope": 36.57657757790364,
      "earlySlope": 11.016442144518077
    },
    {
      "g": 0.25,
      "m": 2,
      "phase": 0,
      "angular": false,
      "early": null,
      "late": null,
      "roots": 1,
      "u": 2.366431912591203,
      "z": -5.150607437852082,
      "slope": -0.23348220364497352,
      "earlySlope": -0.2334826022856773
    },
    {
      "g": 0.25,
      "m": 2,
      "phase": 0,
      "angular": true,
      "early": null,
      "late": null,
      "roots": 1,
      "u": 2.3664319125462847,
      "z": -5.324144546954985,
      "slope": -0.24306290548282639,
      "earlySlope": -0.24306282654104916
    },
    {
      "g": 0.25,
      "m": 2,
      "phase": 0.9,
      "angular": false,
      "early": null,
      "late": null,
      "roots": 0,
      "u": 2.3664319132048983,
      "z": 1.21262641677786,
      "slope": 0.03782464762953175,
      "earlySlope": 0.03782465455296308
    },
    {
      "g": 0.25,
      "m": 2,
      "phase": 0.9,
      "angular": true,
      "early": null,
      "late": null,
      "roots": 0,
      "u": 2.3664319131922444,
      "z": 1.412272031998438,
      "slope": 0.04655900501515925,
      "earlySlope": 0.046559002585168374
    },
    {
      "g": 0.45,
      "m": 2,
      "phase": 0,
      "angular": false,
      "early": 0.4504835570477728,
      "late": 0.4472135981469532,
      "roots": 4,
      "u": 1.7638342073671207,
      "z": 0.39183218755564353,
      "slope": 0.26151244667162993,
      "earlySlope": -0.13636113487247084
    },
    {
      "g": 0.45,
      "m": 2,
      "phase": 0,
      "angular": true,
      "early": 0.44808692845225306,
      "late": 0.44721359619263945,
      "roots": 4,
      "u": 1.763834207367125,
      "z": 0.37056506348905627,
      "slope": 0.2650830509594144,
      "earlySlope": -0.1544105876700851
    },
    {
      "g": 0.45,
      "m": 2,
      "phase": 0.9,
      "angular": false,
      "early": null,
      "late": 0.447213623524921,
      "roots": 3,
      "u": 1.7638342073748687,
      "z": -0.3075471791834718,
      "slope": -0.039147827036279934,
      "earlySlope": -0.13095421171271096
    },
    {
      "g": 0.45,
      "m": 2,
      "phase": 0.9,
      "angular": true,
      "early": null,
      "late": 0.44721360240409314,
      "roots": 3,
      "u": 1.7638342073744533,
      "z": -0.33836334845619537,
      "slope": -0.05363548505523133,
      "earlySlope": -0.12893958416549176
    },
    {
      "g": 0.8,
      "m": 2,
      "phase": 0,
      "angular": false,
      "early": 0.7472566600216006,
      "late": 0.7416198666674181,
      "roots": 6,
      "u": 1.3228756555224035,
      "z": 0.5095465827713711,
      "slope": 0.26326707599779664,
      "earlySlope": -0.2760985548163835
    },
    {
      "g": 0.8,
      "m": 2,
      "phase": 0,
      "angular": true,
      "early": 0.7439065762329276,
      "late": 0.7416198559091794,
      "roots": 6,
      "u": 1.3228756555217729,
      "z": 0.5019445916422617,
      "slope": 0.26176582657592107,
      "earlySlope": -0.27918458736699325
    },
    {
      "g": 0.8,
      "m": 2,
      "phase": 0.9,
      "angular": false,
      "early": 0.7420672474891025,
      "late": 0.7416198513877065,
      "roots": 5,
      "u": 1.3228756555307197,
      "z": -0.09264212059821773,
      "slope": -0.029464059673711854,
      "earlySlope": -0.004442742688759043
    },
    {
      "g": 0.8,
      "m": 2,
      "phase": 0.9,
      "angular": true,
      "early": 0.7417970305152015,
      "late": 0.7416198497667479,
      "roots": 5,
      "u": 1.3228756555307601,
      "z": -0.13575752403688693,
      "slope": -0.05080601477688945,
      "earlySlope": 0.01614463157538413
    },
    {
      "g": 1.4,
      "m": 2,
      "phase": 0,
      "angular": false,
      "early": 1.083412042074348,
      "late": 1.0723806329619696,
      "roots": 8,
      "u": 0.9999999999958092,
      "z": 0.25049599304498954,
      "slope": 0.19089892455139734,
      "earlySlope": -0.17093294728557867
    },
    {
      "g": 1.4,
      "m": 2,
      "phase": 0,
      "angular": true,
      "early": 1.0783664439031224,
      "late": 1.0723805855863617,
      "roots": 8,
      "u": 0.9999999999956001,
      "z": 0.3106966602238628,
      "slope": 0.2073538565507624,
      "earlySlope": -0.1584405128268987
    },
    {
      "g": 1.4,
      "m": 2,
      "phase": 0.9,
      "angular": false,
      "early": 1.0746103875918098,
      "late": 1.0723805477526618,
      "roots": 8,
      "u": 0.9999999999943163,
      "z": 0.38662914627534634,
      "slope": 0.1140515763293948,
      "earlySlope": 0.06498658295948781
    },
    {
      "g": 1.4,
      "m": 2,
      "phase": 0.9,
      "angular": true,
      "early": 1.0736047116460707,
      "late": 1.0723805394519978,
      "roots": 8,
      "u": 0.9999999999936733,
      "z": 0.3846894199963228,
      "slope": 0.10114508343069249,
      "earlySlope": 0.08711824557819695
    },
    {
      "g": 0.8,
      "m": 1.8,
      "phase": 0,
      "angular": false,
      "early": 1.638259103176571,
      "late": 5.638101391281227,
      "roots": 28,
      "u": 1.3228756554807282,
      "z": 0.08723982836599393,
      "slope": -0.02357837380730279,
      "earlySlope": 0.09984275715801634
    },
    {
      "g": 0.8,
      "m": 1.8,
      "phase": 0.9,
      "angular": false,
      "early": 1.7933354980362552,
      "late": 5.789600977038748,
      "roots": 28,
      "u": 1.3228756555006878,
      "z": 0.10369590878623354,
      "slope": 0.020733459381085225,
      "earlySlope": 0.02332182164471872
    },
    {
      "g": 0.8,
      "m": 2.2,
      "phase": 0,
      "angular": false,
      "early": null,
      "late": null,
      "roots": 1,
      "u": 1.3228518936462708,
      "z": -980.4546250824666,
      "slope": -210.1827954428865,
      "earlySlope": -29.604799537501073
    },
    {
      "g": 0.8,
      "m": 2.2,
      "phase": 0.9,
      "angular": false,
      "early": null,
      "late": null,
      "roots": 1,
      "u": 1.3228606514996304,
      "z": -779.0919416054604,
      "slope": -167.01644821150995,
      "earlySlope": -23.526368108861917
    }
  ]
}
```
Exact runnable JS (Node or JS engine, no dependencies):
```js

function run(k0,D,a,E,g,m,phase,h,S=24,angular=false){
 const vi2=2*k0/g,V=Math.sqrt(vi2-4*E+4*D);
 if(!(V*V>4*D)||angular&&!(E<k0*Math.PI**2/8))throw Error("escape");
 let z0=Math.sqrt(2*E/k0)*Math.cos(phase);if(angular)z0=Math.tan(z0);
 let Y=[z0,2*Math.sqrt(E)*Math.sin(phase),V],prev=Y[0],roots=[],maxH=0,maxRise=0,lastE=E,samples={};
 const H0=V*V/4+E;
 function f(s,y){let [z,p,u]=y,r=Math.exp(s),b=Math.exp(-a*(r-1)),Up=2*D*a*b*(1-b),j=z*Math.exp(-s/2);
 if(angular){let F=k0*Math.atan(j)/(1+j*j);return [p/u-z/2,p/2-2*Math.exp(s/2)*F/u,(2*j*F-2*r*Up)/u]}
 return [p/u-z/2,p/2-2*k0*Math.exp((2-m)*s)*z/u,(m*k0*Math.exp((1-m)*s)*z*z-2*r*Up)/u]}
 const add=(x,k,t)=>x.map((v,i)=>v+t*k[i]);
 let N=Math.round(S/h);h=S/N;
 for(let n=0;n<N;n++){
  let s=n*h,A=f(s,Y),B=f(s+h/2,add(Y,A,h/2)),C=f(s+h/2,add(Y,B,h/2)),F=f(s+h,add(Y,C,h));
  Y=Y.map((v,i)=>v+h*(A[i]+2*B[i]+2*C[i]+F[i])/6);
  const t=(n+1)*h,[z,p,u]=Y,r=Math.exp(t),U=D*(1-Math.exp(-a*(r-1)))**2;
  let W=p*p*Math.exp(-t)/4+(angular?k0*Math.atan(z*Math.exp(-t/2))**2/2:k0*Math.exp((1-m)*t)*z*z/2);
  maxH=Math.max(maxH,Math.abs((u*u/4+U+W-H0)/H0));maxRise=Math.max(maxRise,W-lastE);lastE=W;
  if(prev*z<0)roots.push(s+h*prev/(prev-z));prev=z;
  for(const T of [8,12,16,20,24])if(Math.abs(t-T)<h/4)samples[T]=Y.slice();
 }
 function freq(lo,hi){let rr=roots.filter(x=>x>=lo&&x<=hi);return rr.length>=2?Math.PI*(rr.length-1)/(rr.at(-1)-rr[0]):null;}
 let [z,p,u]=Y,slope=(samples[24][0]-samples[20][0])/4,earlySlope=(samples[20][0]-samples[16][0])/4;
 return {k0,D,a,E,g,m,phase,h,angular,V,expectedV:Math.sqrt(vi2),u,z,p,roots,maxH,maxRise,late:freq(12,24),early:freq(0,12),slope,earlySlope,samples};
}
function main(){
 let seed=1031205;function rng(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;}
 let profiles=[[.7,.14,1.3,.08],...Array.from({length:3},()=>[.5+.8*rng(),.1+.2*rng(),.7+rng(),.04+.05*rng()])];
 let rows=[],ref=[];
 for(const P of profiles)for(const g of [.16,.25,.45,.8,1.4])for(const phase of [0,.9])for(const angular of [false,true]){
  rows.push(run(...P,g,2,phase,.002,24,angular));ref.push(run(...P,g,2,phase,.001,24,angular));
 }
 for(const P of profiles)for(const m of [1.8,2.2])for(const phase of [0,.9]){
  rows.push(run(...P,.8,m,phase,.002));ref.push(run(...P,.8,m,phase,.001));
 }
 let maxH=0,maxRise=0,maxV=0,maxRef=0,maxFreq=0,maxCritical=0;
 for(let i=0;i<rows.length;i++){
 const x=rows[i],y=ref[i];
 maxH=Math.max(maxH,x.maxH,y.maxH);maxRise=Math.max(maxRise,x.maxRise,y.maxRise);
 maxRef=Math.max(maxRef,Math.abs(x.z-y.z)/(1+Math.abs(y.z)),Math.abs(x.p-y.p)/(1+Math.abs(y.p)),Math.abs(x.u-y.u)/(1+Math.abs(y.u)));
 if(x.m===2){
 maxV=Math.max(maxV,Math.abs(x.u/x.expectedV-1));
 if(x.g>.25){if(x.late===null)throw Error("no late oscillation");maxFreq=Math.max(maxFreq,Math.abs(x.late/Math.sqrt(x.g-.25)-1));}
 if(x.g===.25){maxCritical=Math.max(maxCritical,Math.abs(x.slope-x.earlySlope)/(1+Math.abs(x.slope)));}
 if(x.g<.25&&x.roots.filter(s=>s>12).length>1)throw Error("subcritical zeros");
 }
 }
 const stats={runs:rows.length+ref.length,profiles,maxH,maxRise,maxV,maxRef,maxFreq,maxCritical,controls:rows.filter(x=>x.k0===.7).map(x=>({g:x.g,m:x.m,phase:x.phase,angular:x.angular,early:x.early,late:x.late,roots:x.roots.length,u:x.u,z:x.z,slope:x.slope,earlySlope:x.earlySlope}))};
 if(maxH>1e-8||maxRise>1e-10||maxV>1e-4||maxRef>1e-5||maxFreq>1e-3||maxCritical>1e-4)throw Error(JSON.stringify(stats));
 return {stats,rows,ref};
}

console.log(JSON.stringify(main()));
```
